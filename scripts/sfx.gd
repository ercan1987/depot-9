extends Node
## Autoload „Sfx“: Einzelgeräusche mit Varianten, Rollen/Grind-Schleifen, Umgebungsklang je Ebene, Musik mit Titelanzeige

signal track_changed(title: String)
const LOOPS := ["roll_concrete", "roll_wood", "roll_asphalt", "roll_metal", "grind_metal", "grind_ledge", "grind_wood", "lift", "ambience", "amb_cellar", "amb_roof"]
const AMB := ["ambience", "amb_cellar", "amb_roof", "amb_park", "amb_geist", "amb_mall", "amb_hafen", "amb_flug", "amb_halle", "amb_hof", "amb_mond", "amb_monster", "amb_dorf", "amb_berg", "amb_hoehle", "amb_burghof", "amb_schloss", "amb_gruft", "amb_spiegel", "amb_zimmer", "amb_maus", "amb_krakel", "amb_schrank", "amb_strasse", "amb_ubahn", "amb_stadtpark", "amb_wasser"]
const PARK := ["bahn", "kette", "orgel", "scooter", "amb_park", "amb_geist"]   ## Schleifen, die erst mit dem Freizeitpark geladen werden
const HAFEN := ["amb_hafen", "schlepper", "kran", "wellen", "moewen"]
const FLUG := ["amb_flug", "amb_halle", "propeller", "zug", "triebwerk", "band", "jet", "wind"]
const STUDIO := ["amb_hof", "amb_mond", "amb_monster", "motor", "kran", "fels", "feuer", "windmaschine", "regen", "bahn", "kette", "wind"]
const RAUM := ["amb_station", "amb_all", "amb_maschine", "amb_ring", "amb_kuppel", "triebwerk", "kran", "kern", "rohr", "windmaschine", "zentrifuge", "jet", "wind"]
const KINDER := ["amb_zimmer", "amb_maus", "amb_krakel", "amb_schrank", "rcmotor", "zug", "murmelroll", "papier", "schnurren", "spieluhrwerk", "wind"]
const SCHLOSS := ["amb_burghof", "amb_schloss", "amb_gruft", "amb_spiegel", "kutsche", "teppich", "uhrwerk", "orgelspiel", "feuer", "wind"]
const SKI := ["amb_dorf", "amb_berg", "amb_hoehle", "roll_schnee", "roll_eis", "mobil", "raupe", "bob", "kette", "seilbahn", "lawine", "wind"]
const STADT := ["amb_strasse", "amb_ubahn", "amb_stadtpark", "amb_wasser", "motor", "bootmotor", "rotor", "quietsch_reifen", "zugfahrt", "vorbei", "spruehen", "wind"]
const MALL := ["amb_mall", "rolltreppe", "arcade", "kino", "wagen", "muzak"]
var titles: Array = []         ## je Level: [Titel, Datei]
var mdir := ""
const STEPS := [1.0, .75, .5, .25, 0.0]
var pool: Array[AudioStreamPlayer] = []
var cache := {}                ## Name -> Liste der Varianten
var last_i := {}
var last_t := {}
var loops := {}
var loop_v := {}
var music: AudioStreamPlayer
var order: Array = []
var track := -1
var music_vol := 1.0
var sfx_vol := 1.0
var duck := 0.0                ## Musik tritt bei großen Momenten kurz zurück
var music_on: bool:
	get: return music_vol > 0.0

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	for i in 22: var p := AudioStreamPlayer.new(); add_child(p); pool.append(p)
	for n: String in LOOPS: _mk_loop(n, "res://assets/audio/")
	music = AudioStreamPlayer.new(); add_child(music); music.finished.connect(next_track)
	var c := ConfigFile.new()
	if c.load("user://klang.cfg") == OK: music_vol = c.get_value("v", "music", 1.0); sfx_vol = c.get_value("v", "sfx", 1.0)

func _mk_loop(n: String, dir: String) -> void:
	var s: AudioStreamWAV = load(dir + n + ".wav") if ResourceLoader.exists(dir + n + ".wav") else null
	if s == null: return
	var p := AudioStreamPlayer.new(); s.loop_mode = AudioStreamWAV.LOOP_FORWARD; s.loop_begin = 0; s.loop_end = int(s.get_length() * s.mix_rate); p.stream = s; p.volume_db = -60; add_child(p); loops[n] = p; loop_v[n] = 0.0

## Musik und Zusatzklänge des Levels
func use(t: Array, dir: String) -> void:
	if titles == t: return
	titles = t; mdir = dir; order.clear(); track = -1; music.stop()
	for i in titles.size(): order.append(i)
	if not dir.ends_with("assets/audio/"):
		for n: String in (PARK if dir.contains("park") else (MALL if dir.contains("mall") else (FLUG if dir.contains("flug") else (STUDIO if dir.contains("studio") else (SKI if dir.contains("ski") else (RAUM if dir.contains("raum") else (SCHLOSS if dir.contains("schloss") else (KINDER if dir.contains("kinder") else (STADT if dir.contains("stadt") else HAFEN))))))))):
			if not loops.has(n): _mk_loop(n, dir)
	cache.clear()
func now() -> String: return titles[order[track % order.size()]][0]

func _variants(n: String) -> Array:
	if cache.has(n): return cache[n]
	var a := []
	for d: String in ["res://assets/audio/", mdir]:
		var f := "%s%s.wav" % [d, n]
		if ResourceLoader.exists(f): a.append(load(f)); break
		for i in range(1, 7):
			f = "%s%s_%d.wav" % [d, n, i]
			if not ResourceLoader.exists(f): break
			a.append(load(f))
		if a: break
	cache[n] = a; return a

func play(n: String, db := 0.0, pitch := 1.0) -> void:
	if sfx_vol <= 0: return
	var a := _variants(n); var now := Time.get_ticks_msec()
	if a.is_empty() or now - last_t.get(n, -999) < 35: return
	last_t[n] = now; var i := randi() % a.size()
	if a.size() > 1 and i == last_i.get(n, -1): i = (i + 1) % a.size()
	last_i[n] = i
	for p in pool:
		if not p.playing: p.stream = a[i]; p.volume_db = db + linear_to_db(sfx_vol) - 1.0; p.pitch_scale = pitch; p.play(); return

## Musik kurz absenken, damit Belohnungen durchkommen
func punch(amount := 6.0) -> void: duck = maxf(duck, amount)

func loop(n: String, vol: float, pitch := 1.0) -> void:
	if not loops.has(n): return
	var p: AudioStreamPlayer = loops[n]; vol *= sfx_vol; loop_v[n] = vol
	if vol < .01:
		if p.playing: p.stop()
		return
	p.volume_db = linear_to_db(vol); p.pitch_scale = clampf(pitch, .4, 2.5)
	if not p.playing: p.play(randf() * .8)

func quiet() -> void:
	for n: String in loops:
		if not n.begins_with("amb"): loop(n, 0)

func _process(dt: float) -> void:
	duck = maxf(0, duck - dt * 9.0)
	if music.playing and music_vol > 0: music.volume_db = -5.5 + linear_to_db(music_vol) - duck

func next_track() -> void:
	if order.is_empty(): return
	if track < 0 or track % order.size() == order.size() - 1:
		var l: int = order[-1] if track >= 0 else -1; order.shuffle()
		if order[0] == l: order.reverse()
	track += 1
	if not music_on: return
	var i: int = order[track % order.size()]; music.stream = load(mdir + titles[i][1] + ".ogg"); music.volume_db = -5.5 + linear_to_db(music_vol); music.play(); track_changed.emit(titles[i][0])

func toggle_music() -> bool: music_vol = 0.0 if music_on else 1.0; _apply(); return music_on

func _apply() -> void:
	if not music_on: music.stop()
	elif not music.playing: next_track()
	var c := ConfigFile.new(); c.set_value("v", "music", music_vol); c.set_value("v", "sfx", sfx_vol); c.save("user://klang.cfg")

## Lautstärke stufenweise ändern: nächste Stufe, nach „aus“ wieder 100 %
func cycle(which: String) -> void:
	var v: float = get(which); var i := 0
	for k in STEPS.size():
		if absf(STEPS[k] - v) < .02: i = k
	set(which, STEPS[(i + 1) % STEPS.size()]); _apply()
static func pct(v: float) -> String: return "aus" if v <= 0 else "%d %%" % int(round(v * 100))
