extends Node
## Autoload „Sfx“: Einzelgeräusche, Rollen/Grind-Schleifen, Musik

var pool: Array[AudioStreamPlayer] = []
var cache := {}
var loops := {}
var music: AudioStreamPlayer
var track := 0
var music_on := true
const TRACKS := 4

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	for i in 14: var p := AudioStreamPlayer.new(); add_child(p); pool.append(p)
	for n: String in ["roll_concrete", "roll_wood", "roll_asphalt", "roll_metal", "grind_metal", "grind_ledge", "grind_wood", "ambience"]:
		var p := AudioStreamPlayer.new(); var s: AudioStreamWAV = load("res://assets/audio/%s.wav" % n); s.loop_mode = AudioStreamWAV.LOOP_FORWARD; s.loop_begin = 0; s.loop_end = int(s.get_length() * s.mix_rate); p.stream = s; p.volume_db = -60; add_child(p); loops[n] = p
	music = AudioStreamPlayer.new(); music.volume_db = -9; add_child(music); music.finished.connect(next_track); track = randi() % TRACKS

func play(n: String, db := 0.0, pitch := 1.0) -> void:
	if not cache.has(n): cache[n] = load("res://assets/audio/%s.wav" % n)
	for p in pool:
		if not p.playing: p.stream = cache[n]; p.volume_db = db - 3.0; p.pitch_scale = pitch; p.play(); return

func loop(n: String, vol: float, pitch := 1.0) -> void:
	var p: AudioStreamPlayer = loops[n]
	if vol < .01:
		if p.playing: p.stop()
		return
	p.volume_db = linear_to_db(vol); p.pitch_scale = clampf(pitch, .4, 2.5)
	if not p.playing: p.play(randf() * .8)

func quiet() -> void:
	for n: String in loops:
		if n != "ambience": loop(n, 0)

func next_track() -> void:
	track = (track + 1) % TRACKS
	if music_on: music.stream = load("res://assets/audio/music_%d.ogg" % (track + 1)); music.play()

func toggle_music() -> bool:
	music_on = not music_on
	if music_on: next_track()
	else: music.stop()
	return music_on
