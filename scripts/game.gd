extends Node3D
## Spielablauf: Titel, 2-Minuten-Run, Ziele, Gaps, Sammeln, Licht am Skater

const RUN := 120.0
@onready var level: Level = $Level
@onready var cam: ChaseCam = $Cam
@onready var sun: DirectionalLight3D = $Sun
@onready var env: WorldEnvironment = $Env
var hud: Hud
var inp := Controls.new()
var combo := Combo.new()
var sk := Skater.new()
var rig := Rig.new()
var fx := Fx.new()
var blob: MeshInstance3D
var mode := "title"           ## title, run, free, over, pause
var prev_mode := "run"
var time := RUN
var goals: Array[Dictionary] = []
var got := {}
var letters := {}
var cash := 0
var broken := 0
var gap_a := {}
var gap_cool := {}
var amb := PackedVector3Array()
var sun_vis := 1.0
var expo := 2.2
var count := 0.0
var sun_dir := Vector3(-.284, .703, .652).normalized()
var combo_top := 0
var ended := false
var q_t := 0.0
var q_n := 0
var q_lvl := 0
var q_bad := 0

func _ready() -> void:
	randomize(); process_mode = Node.PROCESS_MODE_ALWAYS
	for n: Node in [inp, sk, rig, level, fx]: n.process_mode = Node.PROCESS_MODE_PAUSABLE
	add_child(inp); sk.level = level; sk.combo = combo; sk.inp = inp; add_child(sk); add_child(rig); rig.setup(sk, level); add_child(fx); cam.sk = sk; cam.rig = rig
	sk.event.connect(_event); combo.banked.connect(_banked); combo.lost.connect(_lost); combo.added.connect(_added)
	hud = Hud.new(); hud.game = self; add_child(hud); amb.resize(6)
	blob = MeshInstance3D.new(); var q := PlaneMesh.new(); q.size = Vector2(1.25, 1.25); var m := ShaderMaterial.new(); m.shader = load("res://shaders/blob.gdshader"); q.material = m; blob.mesh = q; blob.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; add_child(blob)
	goals = [
		{id = "s1", text = "Highscore: 15.000 Punkte", sc = 15000}, {id = "s2", text = "Pro-Score: 50.000 Punkte", sc = 50000}, {id = "s3", text = "Sick Score: 120.000 Punkte", sc = 120000},
		{id = "letters", text = "Sammle D-E-P-O-T"}, {id = "tape", text = "Finde das versteckte Mixtape"}, {id = "crates", text = "Zerschlage 5 Holzkisten"},
		{id = "crane", text = "Grinde die Kranbahn West (öffnet Tor 1)"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "gap", text = "Zugdach: spring aufs Dach des Güterwagens"}, {id = "cash", text = "Hol dir alle Scheine"}]
	sun.look_at_from_position(sun_dir * 20, Vector3.ZERO); _load(); _sun_items(); fx.warm.call_deferred(Vector3(4, 1.2, -4)); _spawn(false); Sfx.loop("ambience", .35); sk.active = false; hud.show_title()

func _spawn(yard: bool) -> void:
	var s: Dictionary = level.data["yard_start" if yard else "start"]; rig.stop_ragdoll(); sk.spawn(Vector3(s.pos[0], s.pos[1], s.pos[2]), Vector3(s.dir[0], 0, s.dir[2]))

func start(free: bool) -> void:
	get_tree().paused = false; mode = "free" if free else "run"; time = RUN; ended = false; combo.reset(); sk.reset_stats(); level.reset(); letters.clear(); cash = 0; broken = 0; gap_a.clear(); combo_top = 0; _spawn(false); cam.snap(); sk.active = true; inp.enabled = true; count = 0; hud.start_run(); Sfx.play("horn", -8)
	if Sfx.music_on and not Sfx.music.playing: Sfx.next_track()
	if free: level.open_gate()

func pause(on: bool) -> void:
	if on and mode in ["run", "free"]: prev_mode = mode; mode = "pause"; get_tree().paused = true; Sfx.quiet(); hud.show_pause()
	elif not on and mode == "pause": mode = prev_mode; get_tree().paused = false; hud.hide_menu()

func to_title() -> void:
	get_tree().paused = false; mode = "title"; sk.active = false; cam.title = true; Sfx.quiet(); hud.show_title()

func _over() -> void:
	mode = "over"; sk.active = false; Sfx.quiet(); Sfx.play("horn", -6); _save(); hud.show_over()

func done(id: String) -> void:
	for g in goals:
		if g.id == id and not got.has(id):
			got[id] = true; hud.goal(g.text); Sfx.play("goal"); _save()

func _process(dt: float) -> void:
	if mode in ["run", "free"]:
		if mode == "run" and not ended:
			var o := int(time); time = maxf(0, time - dt)
			if time < 10 and int(time) != o: Sfx.play("beep", -4)
			if time <= 0: ended = true; hud.msg("ZEIT!", Color(1, .75, .2))
		if ended and (not combo.active() and sk.st in [Skater.S.GROUND, Skater.S.BAIL]): _over()
		_pick(); _gaps(); _check()
	_light(dt); _audio(); _quality(dt); _sparks()
	_expo(dt)

func _expo(dt: float) -> void:
	# Auge gewöhnt sich beim Wechsel Halle <-> Hof an die Helligkeit
	var k := smoothstep(29.5, 35.5, cam.global_position.x); expo = lerpf(expo, lerpf(1.9, .80, k), 1.0 - exp(-dt * 2.6)); env.environment.tonemap_exposure = expo; env.environment.fog_density = lerpf(.0045, .0015, k)

func _light(dt: float) -> void:
	var c: Vector3 = (rig.rag_center() if rig.rag_on else sk.vis()[0] + sk.up * .8); var a := level.ambient(c); var k := 1.0 - exp(-dt * 10.0)
	var yd := smoothstep(31.8, 33.5, c.x)
	for i in 6:
		var y := maxf(a[i].dot(Vector3(.3, .5, .2)), 1e-4); amb[i] = amb[i].lerp(a[i] * lerpf(2.8 * pow(y, -.30), 3.1, yd) + Vector3(.03, .029, .027), k)
	for i in 6: RenderingServer.global_shader_parameter_set(["amb_px", "amb_nx", "amb_py", "amb_ny", "amb_pz", "amb_nz"][i], amb[i])
	var v := 0.0
	for o: Vector3 in [Vector3.ZERO, Vector3(.15, .4, 0), Vector3(-.15, -.3, 0)]:
		var h := sk.ray(c + o, c + o + sun_dir * 40)
		if (not h or h.collider.get_meta("surf", "") == "wall") and not _roof_blocks(c + o): v += 1.0 / 3
	sun_vis = lerpf(sun_vis, v, 1.0 - exp(-dt * 16.0)); RenderingServer.global_shader_parameter_set("sun_vis", sun_vis)
	var g := sk.ray(c + Vector3.UP * .2, c - Vector3.UP * 5) if sk.up.y > .5 else sk.ray(c, c - sk.up * 3)
	blob.visible = not g.is_empty()
	if g:
		var n: Vector3 = g.normal; blob.position = g.position + n * .012; var x := n.cross(Vector3(.1, .2, 1)).normalized(); blob.basis = Basis(x, n, x.cross(n)); var d: float = c.distance_to(g.position); (blob.mesh as PlaneMesh).material.set_shader_parameter("k", clampf(.72 - (d - .8) * .22, .06, .72) * (1.0 - .55 * sun_vis)); blob.scale = Vector3.ONE * clampf(.9 + (d - .8) * .12, .85, 1.5)

## Dach und Fensterfronten sind nicht kollidierbar -> rechnerisch prüfen
func _roof_blocks(p: Vector3) -> bool:
	if p.x > 32.3: return false
	var t := (19.0 - p.z) / sun_dir.z; var y := p.y + sun_dir.y * t; var x := p.x + sun_dir.x * t; var on := func(q: float) -> bool: var f := fposmod(q + 32.0, 8.0); return f > 1.4 and f < 6.6
	if y < 7.0: return not (y > 3.4 and on.call(x))
	# Schnitt mit Dachfläche z>0: y = 13 - 5 z / 19
	var tr := (13.0 - 5.0 * p.z / 19.0 - p.y) / (sun_dir.y + 5.0 / 19.0 * sun_dir.z); var z := p.z + sun_dir.z * tr
	if z < 0: tr = (13.0 + 5.0 * p.z / 19.0 - p.y) / (sun_dir.y - 5.0 / 19.0 * sun_dir.z); z = p.z + sun_dir.z * tr
	return not (absf(z) > 4.25 and absf(z) < 10.45)

func _audio() -> void:
	var sp := sk.speed(); var live := mode in ["run", "free"]; var gr := live and sk.st == Skater.S.GROUND and sp > .25; var sf := "roll_asphalt" if sk.surf == "asphalt" else ("roll_wood" if sk.surf in ["wood", "ramp_wood"] else ("roll_metal" if sk.surf == "metal" else "roll_concrete"))
	for n: String in ["roll_concrete", "roll_wood", "roll_asphalt", "roll_metal"]: Sfx.loop(n, clampf(sp / 11.0, .05, 1) * .75 if gr and n == sf else 0.0, .62 + sp / 15.0)
	var gn := ""
	if live and (sk.st == Skater.S.GRIND or sk.st == Skater.S.WALL): gn = "grind_wood" if sk.st == Skater.S.WALL else ("grind_ledge" if sk.rail.kind == "ledge" else ("grind_wood" if sk.rail.kind == "wood" else "grind_metal"))
	for n: String in ["grind_metal", "grind_ledge", "grind_wood"]: Sfx.loop(n, .62 if n == gn else 0.0, .8 + sp / 24.0)

func _pick() -> void:
	var c := sk.position + sk.up * .7
	for p in level.pickups:
		if p.taken or c.distance_to(p.pos) > (1.25 if p.kind != "cash" else 1.35): continue
		p.taken = true; var pc: Color = level.RIM[p.kind]; fx.burst(p.pos, pc); fx.ring(p.pos, pc, 2.6 if p.kind != "cash" else 1.6)
		match p.kind:
			"letter":
				letters[p.letter] = true; Sfx.play("letter"); hud.letter()
				if letters.size() == 5: done("letters")
			"tape": Sfx.play("tape"); done("tape"); hud.msg("MIXTAPE GEFUNDEN", Color(1, .75, .2))
			"cash":
				cash += 1; Sfx.play("cash", -4); hud.msg("50 € · %d/%d" % [cash, level.data.cash.size()], Color(.7, 1, .6))
				if cash == level.data.cash.size(): done("cash")

func _in(b: Array) -> bool:
	var p := sk.position; return p.x > b[0][0] and p.y > b[0][1] - .05 and p.z > b[0][2] and p.x < b[1][0] and p.y < b[1][1] and p.z < b[1][2]

var _was_air := false
func _gaps() -> void:
	var air := sk.st in [Skater.S.AIR, Skater.S.VERT]; var now := Time.get_ticks_msec()
	if air and not _was_air:
		gap_a.clear()
		for i in level.data.gaps.size():
			var g: Dictionary = level.data.gaps[i]
			if g.get("rail", false) and not sk.launch_rail and g.name != "Halfpipe-Ausstieg": continue
			if _in(g.a): gap_a[i] = "b"
			elif g.both and _in(g.b): gap_a[i] = "a"
	elif _was_air and not air and sk.st != Skater.S.BAIL:
		for i: int in gap_a:
			var g: Dictionary = level.data.gaps[i]
			if g.name == "Halfpipe-Ausstieg" and sk.st != Skater.S.GRIND: continue
			if _in(g[gap_a[i]]) and now - gap_cool.get(i, -9999) > 1500:
				gap_cool[i] = now; combo.add(g.name, g.pts, true); hud.gap(g.name, int(g.pts)); Sfx.play("gap")
				if sk.st == Skater.S.GROUND: sk.grace = maxf(sk.grace, .16)
				if g.name == "Zugdach": done("gap")
	_was_air = air

func _check() -> void:
	for g in goals:
		if g.has("sc") and combo.score >= g.sc: done(g.id)
	if sk.st == Skater.S.GRIND and sk.rail.name == "Kranbahn West" and sk.trick.t > .45:
		done("crane")
		if level.open_gate(): hud.msg("TOR 1 ÖFFNET SICH – DER HOF IST FREI", Color(.7, .95, 1)); cam.shake = 1.0

const TIER := [[500, "SAUBER"], [2000, "STARK"], [5000, "FETT"], [12000, "BRUTAL"], [30000, "WAHNSINN"], [80000, "LEGENDÄR"]]
const PENTA := [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24]
func _added(g: bool) -> void:
	# jeder weitere Trick der Combo klingt einen Ton höher
	hud.pop(); Sfx.play("trick", -9.0 if g else -6.0, pow(2.0, PENTA[mini(combo.items.size() - 1, 10)] / 12.0))

func _banked(p: int, _b: int, m: int, _t: String) -> void:
	var w := ""
	for t: Array in TIER:
		if p >= t[0]: w = t[1]
	hud.banked(p, w); combo_top = maxi(combo_top, p)
	if p < 1500: Sfx.play("bank_1", -8.0 if p < 500 else -5.0, 1.0 + minf(m - 1, 4) * .04)
	elif p < 12000: Sfx.play("bank_2", -3); Sfx.play("crowd_1" if p < 5000 else "crowd_2", -11 if p < 5000 else -7, randf_range(.96, 1.05))
	else: Sfx.play("bank_3", 0); Sfx.play("crowd_3", -4, randf_range(.97, 1.03)); cam.shake = .5
	if p >= 5000: rig.on_event("cheer", p >= 20000); var c := sk.position + sk.up * .9; fx.burst(c, Color(1, .75, .25)); fx.ring(c, Color(1, .75, .25), 3.6)
	if p >= 20000: done("combo")

func _lost(p: int) -> void:
	hud.lost()
	if p >= 1500: Sfx.play("ooh", -7, randf_range(.95, 1.05))

func _sparks() -> void:
	var on := sk.st == Skater.S.GRIND and sk.rail.kind != "wood" and sk.speed() > 2.0 and not get_tree().paused
	fx.grind(on, sk.vis()[0] + Vector3.UP * .03, sk.vel); fx.lux = clampf((amb[2].x + amb[2].y + amb[0].x + amb[4].x) * .30, .12, 1.6)

func _event(k: String, v: Variant) -> void:
	rig.on_event(k, v)
	match k:
		"land":
			if float(v) > 7: cam.shake = .6
			if float(v) > 2: fx.dust(sk.position + sk.up * .06, clampf(float(v) / 7.0, .25, 1.0))
		"landed":
			if v: Sfx.play("clean", -5, randf_range(.97, 1.04))
		"revert": fx.dust(sk.position + sk.up * .06, .8)
		"bail": rig.start_ragdoll(sk.vel); cam.shake = 1.0; hud.bail()
		"recover": var p := rig.rag_center(); rig.stop_ragdoll(); sk.get_up(p); cam.foc = sk.position + Vector3.UP; rig.set_blink(.45); get_tree().create_timer(.7).timeout.connect(func() -> void: rig.set_blink(0))
		"oob": var y := sk.position.x > 32; _spawn(y); cam.snap(); combo.fail()
		"special": hud.special(String(v)); cam.shake = .5
		"crate":
			broken += 1; hud.msg("KISTE %d/5" % broken, Color(1, .85, .5)); combo.add("Kleinholz", 100, true); sk.grace = maxf(sk.grace, .2) if sk.st == Skater.S.GROUND else sk.grace
			if broken >= 5: done("crates")
		"sloppy": hud.msg("wacklig", Color(1, .6, .4))

func _save() -> void:
	var f := FileAccess.open("user://depot9.json", FileAccess.WRITE)
	if f: best_score = maxi(best_score, combo.score); best_combo = maxi(best_combo, combo_top); f.store_string(JSON.stringify({got = got, score = best_score, combo = best_combo}))
var best_score := 0
var best_combo := 0
func _load() -> void:
	if not FileAccess.file_exists("user://depot9.json"): return
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string("user://depot9.json"))
	if d is Dictionary: got = d.get("got", {}); best_score = int(d.get("score", 0)); best_combo = int(d.get("combo", 0))

## Passt die Auflösung an, wenn das Gerät nicht mitkommt
func _quality(dt: float) -> void:
	if not OS.has_feature("web") or mode == "pause": return
	q_t += dt; q_n += 1
	if q_t < 2.5: return
	var fps := q_n / q_t; q_t = 0; q_n = 0
	if fps < 9: q_bad = 0; return   # Tab im Hintergrund: der Browser drosselt selbst, kein Grund für weniger Schärfe
	q_bad = q_bad + 1 if fps < 48 else 0
	if q_bad >= 2 and q_lvl < 4:
		q_bad = 0
		q_lvl += 1; var v := get_viewport(); v.scaling_3d_scale = [1.0, .85, .72, .60, .50][q_lvl]
		if q_lvl == 1: v.msaa_3d = Viewport.MSAA_2X
		if q_lvl == 3: v.msaa_3d = Viewport.MSAA_DISABLED; env.environment.glow_enabled = false

## Einmalig: Welche Kisten und Sammelobjekte liegen in direkter Sonne?
func _sun_items() -> void:
	await get_tree().physics_frame; await get_tree().physics_frame
	for a: Array in [level.crates, level.pickups]:
		for c: Dictionary in a:
			var p: Vector3 = c.pos + Vector3.UP * (.55 if c.has("body") else 0.0); var h := sk.ray(p, p + sun_dir * 40); var v := 1.0 if (not h or h.collider.get_meta("surf", "") == "wall") and not _roof_blocks(p) else 0.0
			(c.node if c.has("body") else c.mesh).set_instance_shader_parameter("isun", v)
