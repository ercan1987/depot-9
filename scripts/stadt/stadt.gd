class_name Stadt
extends Level
## Adventure „New Fork City“: offene Großstadt mit Skaten, Laufen, Fahren, U-Bahn, Bus, Boot, Hubschrauber und Geschichte
const P := "res://assets/stadt/"
var welt: StadtWelt
var verkehr: Verkehr
var leute: Leute
var bahn: Bahn
var gesch: Geschichte
var tafel: StadtHud
var lebt := false
var stunde := 9.0
var alle_rails: Array[Rail] = []
var rail_t := 0.0
var zeit_t := 0.0
var cam_p := Vector3.ZERO
var ride := ""                 ## "", wagen, boot, heli, bus
var wagen: Fahrzeug
var bus: Verkehr.Auto
var traeger := {}              ## U-Bahn-Wagen, in dem man steht
var tr_l := Vector3.ZERO
var leiter := []
var leiter_z := {}
var luft := 0.0
var fv := 0.0
var schwimmt := false
var drueck := 0.0
var taste := {}                ## akt, brett, karte: in diesem Bild gedrückt
var _alt := {}
var angebot := {}              ## {text, ruf: Callable, r} – was F gerade tut
var himmel_b: PackedFloat32Array
var lampen: Image
var sch: Array[Image] = []
var lampen_b := PackedByteArray()
var fuss_vor := false          ## vor dem Sturz zu Fuß unterwegs
var dreh_v := 0.0
var maus := 0.0
var alt_env := {}
var sicher := Vector3.ZERO

func title() -> String: return "New Fork City"
func subtitle() -> String: return "Adventure: vom Nobody zum Profi"
func word() -> String: return ""
func abenteuer() -> bool: return true
func floors() -> Dictionary: return {backstein = "BACKSTEINVIERTEL", west = "WESTEND", nord = "OBERSTADT", park = "STADTPARK", markt = "MARKTVIERTEL", leucht = "LICHTERMEILE", banken = "BANKENVIERTEL", hafen = "HAFEN", ufer = "UFERPROMENADE", unten = "U-BAHN", wasser = "HAFENBECKEN", luft = "ÜBER DEN DÄCHERN"}
func short_floors() -> Array: return []
func album() -> Array: return []
func goals() -> Array[Dictionary]: return []
func gap_goals() -> Dictionary: return {}
func tracks() -> Array: return [["Erste U-Bahn", "stadt_1"], ["Feuerleiter", "stadt_2"], ["Lichtermeile", "stadt_3"], ["Hydrant offen", "stadt_4"], ["Letzter Bus", "stadt_5"]].filter(func(t: Array) -> bool: return ResourceLoader.exists(P + "audio/%s.ogg" % t[1]))
func audio_dir() -> String: return P + "audio/"
func sun_dir() -> Vector3: return StadtWelt.richtung(clampf(stunde, 6.4, 19.6))
func warm_pos() -> Vector3: return Vector3(-240, 1.2, 56)
func title_cam(t: float) -> Array: var a := t * .021 + 2.2; var m := Vector3(40, 12, 40); return [m + Vector3(cos(a) * 470.0, 96.0 + 34.0 * sin(a * 1.7), sin(a) * 370.0), m]
func bounds(_p: Vector3) -> Array: return [Vector2(-2000, -2000), Vector2(2000, 2000)]
func lost(p: Vector3) -> bool: return p.y < -14.0 or absf(p.x) > 1500 or absf(p.z) > 1300
func guides() -> Array: return [[Vector3(354, 0, 73), Vector2(4.0, 5.0), Vector3.RIGHT, 3.6], [Vector3(120, 0, -270), Vector2(2.6, 6.0), Vector3.RIGHT, 5.0]]
func halfpipes() -> Array: return []
func wood_lips() -> Array: return ["Halfpipe", "Miniramp", "Hof-Quarter", "Rohbau-Quarter", "Pier-Quarter", "Schul-Quarter"]
func counts_as_floor(_f: String) -> bool: return false
func floor_count() -> int: return 99
func outside(p: Vector3) -> float: return 0.0 if unterirdisch(p) else 1.0
func in_cellar(p: Vector3) -> bool: return unterirdisch(p)
func on_roof(_p: Vector3) -> bool: return false
func ambience(cp: Vector3) -> Dictionary: var u := 1.0 if unterirdisch(cp) else 0.0; var pk := clampf(1.0 - Vector2(maxf(absf(cp.x + 60) - 90, 0), maxf(absf(cp.z + 150) - 65, 0)).length() / 40.0, 0, 1); var h := clampf(cp.y / 70.0, 0, .8); return {amb_ubahn = u * .8, amb_strasse = (1.0 - u) * (1.0 - pk * .8) * (1.0 - h) * .75, amb_stadtpark = (1.0 - u) * pk * .7, amb_wasser = (1.0 - u) * clampf((maxf(absf(cp.x) - 425, absf(cp.z) - 300)) / 40.0, 0, .7)}
func eye(cp: Vector3) -> Array: return [1.7 if unterirdisch(cp) else lerpf(lerpf(1.95, 1.06, clampf((_hell(cp) - .25) / .55, 0, 1)), _nachtauge(cp), welt.nz), 0.0, 0.0]   # in Straßenschluchten öffnet sich das Auge
func _nachtauge(p: Vector3) -> float: var c := lampen.get_pixel(clampi(int(p.x + 512), 0, 1023), clampi(int(p.z + 352), 0, 703)); return lerpf(2.6, 1.85, clampf(c.r * 3.5, 0, 1))   # abseits der Lampen sieht man mehr
static func unterirdisch(p: Vector3) -> bool: return p.y < -.9 and p.y > -9.0 and absf(p.x) < 451.0 and absf(p.z) < 321.0 and not (p.y > -2.6 and (Vector2(p.x + 20, p.z + 150).length() < 13 or Vector2(p.x + 128, p.z + 95).length() < 11 or (absf(p.x - 327) < 11 and absf(p.z - 91) < 19) or (p.x > -148 and p.x < -64 and p.z > -204 and p.z < -156)))
func floor_of(p: Vector3) -> String:
	if unterirdisch(p) and p.y < -3.0: return "unten"
	if p.y > 60.0 and ride == "heli": return "luft"
	if absf(p.x) > 454 or absf(p.z) > 324: return "wasser" if p.y < 3 else "ufer"
	if absf(p.x) > 430 or absf(p.z) > 310: return "ufer"
	if p.x > -172 and p.x < 52 and p.z > -235 and p.z < -65: return "park"
	if p.z > 180 and p.x > -180 and p.x < 300: return "banken"
	if p.x > 300: return "hafen"
	if p.x < -180: return "backstein" if p.z > -60 else "west"
	if p.x > 60 and p.z < -60: return "nord"
	return "leucht" if absf(p.x - 180) < 125 and p.z > 40 else "markt"

# ================================================================ Aufbau
func _ready() -> void:
	process_physics_priority = -5; asset_dir = P; more = {klein = []}; grime = load("res://assets/tex/grime.png")
	data = {start = {pos = [-240.0, .2, 57.0], dir = [1, 0, 0]}, yard_start = {pos = [-240.0, .2, 57.0], dir = [1, 0, 0]}, gaps = [], secrets = [], letters = [], cash = []}
	welt = StadtWelt.new(); add_child(welt); var J := welt.info
	var f := FileAccess.get_file_as_bytes(P + "collision.bin").to_vector3_array()
	for s: String in J.collision:
		var q: Array = J.collision[s]; var b := StaticBody3D.new(); b.set_meta("surf", s); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.set_faces(f.slice(int(q[0]) * 3, (int(q[0]) + int(q[1])) * 3)); cs.shape = sh; b.add_child(cs); add_child(b)
	for q: Dictionary in J.rails:
		var R := Rail.new(); R.name = q.name; R.group = q.name + str(alle_rails.size()); R.kind = {coping = "metal"}.get(q.k, q.k); R.lip = q.lip; R.closed = q.c
		for p: Array in q.p: R.pts.append(Vector3(p[0], p[1], p[2]))
		if q.get("out") is Array: R.out = Vector3(q.out[0], 0, q.out[1])
		R.setup()
		if q.get("out") is String: var c := Vector3(q.m[0], 0, q.m[1]); R.pool_sign = 1.0 if R.inward(0).dot(c - R.at(0)) > 0 else -1.0
		alle_rails.append(R)
		if not R.lip and R.kind != "ledge": _fence_add(R)
	for L: Array in J.leiter: leiter_z.get_or_add(Vector2i(floori(L[0] / 8.0), floori(L[1] / 8.0)), []).append(L)
	himmel_b = FileAccess.get_file_as_bytes(P + "himmel.bin").to_float32_array(); lampen = (load(P + "licht/lampen.png") as Texture2D).get_image(); if lampen.is_compressed(): lampen.decompress()
	bahn = Bahn.new(); add_child(bahn); bahn.start(self); verkehr = Verkehr.new(); add_child(verkehr); verkehr.start(self); leute = Leute.new(); add_child(leute); leute.start(self); gesch = Geschichte.new(); add_child(gesch); gesch.start(self); var we := Werbung.new(); add_child(we); we.start(self); welt.oben.append(we)
	verkehr.neu("Boot", Vector3(470, -2.55, -49.5), PI, Color(.85, .16, .10)); verkehr.neu("Boot", Vector3(510, -2.55, 28), PI, Color(.12, .35, .70)); verkehr.neu("Heli", Vector3(438, .41, -206), PI / 2, Color(.90, .42, .06))
func _enter_tree() -> void: lebt = false
func env_setup(e: Environment) -> void:
	alt_env = {e = e, sky = e.sky, tm = e.tonemap_mode, fog = e.fog_enabled, con = e.adjustment_contrast, sat = e.adjustment_saturation}; RenderingServer.global_shader_parameter_set("world", 10.0); welt.zeit(stunde)
	var nt := NoiseTexture2D.new(); nt.seamless = true; nt.width = 512; nt.height = 512; var fn := FastNoiseLite.new(); fn.frequency = .008; fn.fractal_octaves = 5; nt.noise = fn; var m := ShaderMaterial.new(); m.shader = load("res://shaders/stadt_himmel.gdshader"); m.set_shader_parameter("wolken", nt); var s := Sky.new(); s.sky_material = m; s.process_mode = Sky.PROCESS_MODE_QUALITY; s.radiance_size = Sky.RADIANCE_SIZE_32; e.sky = s; e.tonemap_mode = Environment.TONE_MAPPER_AGX; e.fog_enabled = false; e.adjustment_contrast = 1.10; e.adjustment_saturation = 1.16
	tafel = StadtHud.new(); tafel.stadt = self; tafel.game = game; add_child(tafel); gesch.bereit()
func _exit_tree() -> void:
	if alt_env: var e: Environment = alt_env.e; e.sky = alt_env.sky; e.tonemap_mode = alt_env.tm; e.fog_enabled = alt_env.fog; e.adjustment_contrast = alt_env.con; e.adjustment_saturation = alt_env.sat
	RenderingServer.global_shader_parameter_set("nacht", 0.0)
	if sk: sk.flott = 1.0; sk.sprung = 1.0; game.rig.farben(Color.WHITE, Color.WHITE); sk.boost.clear(); game.rig.board.visible = true; game.rig.geh_brett = true
func open_gate() -> bool: return false
func reset() -> void: reset_extra()
func reset_extra() -> void:
	ride = ""; wagen = null; bus = null; traeger = {}; leiter = []; lebt = true; gesch.beginnen()
func holds() -> bool: return false
func pusher() -> Array: return [sk.position, sk.vel, .34]

# ================================================================ Licht für die Figur
func _hell(p: Vector3) -> float:
	var x := clampf((p.x + 512.0) / 2.0 - .5, 0, 510.9); var z := clampf((p.z + 352.0) / 2.0 - .5, 0, 350.9); var ix := int(x); var iz := int(z); var h := [1.5, 9.0, 24.0, 60.0]; var y := clampf(p.y, 1.5, 59.9); var k := 0
	while k < 2 and y > h[k + 1]: k += 1
	var fy: float = (y - h[k]) / (h[k + 1] - h[k]); var o := 0.0
	for a in 2: for b in 2: var i := ((iz + a) * 512 + ix + b) * 4 + k; o += lerpf(himmel_b[i], himmel_b[i + 1], fy) * ((z - iz) if a else 1.0 - z + iz) * ((x - ix) if b else 1.0 - x + ix)
	return o
func ambient(p: Vector3) -> PackedVector3Array:
	var o := PackedVector3Array(); o.resize(6)
	if unterirdisch(p): for i in 6: o[i] = Vector3(.82, .83, .74) * [.7, .7, 1.0, .4, .7, .7][i] * .16
	else:
		var q := pow(_hell(p), .75); var zen := welt.zen; var hor := welt.hor; var so := (1.0 - welt.nz) * maxf(sun_dir().y, 0.0); var lp := Vector3.ZERO
		if welt.nz > .02: var c := lampen.get_pixel(clampi(int(p.x + 512), 0, 1023), clampi(int(p.z + 352), 0, 703)); var kl := smoothstep(150.0, 105.0, absf(p.x - 180.0)) * smoothstep(95.0, 60.0, absf(p.z - 110.0)); var gr := Vector3(.125, .125, .145).lerp(Vector3(.27, .15, .24), kl); lp = Vector3(pow(maxf(c.r, gr.x), 1.5), pow(maxf(c.g, gr.y), 1.5), pow(maxf(c.b, gr.z), 1.5)) * 4.0 * welt.nz * exp(-maxf(p.y, 0) * .20)
		var w := (welt.sonne_f * .16 * so + hor * .16) * (.35 + .65 * q)
		for i in 6:
			var ny: float = [0.0, 0.0, 1.0, -1.0, 0.0, 0.0][i]; var hk := hor.lerp(zen, .22 + .25 * ny); var g := hk.dot(Vector3(.3, .55, .15)); hk = hk.lerp(Vector3.ONE * g, .45); var k := .5 + .5 * ny; o[i] = (((w * 1.15).lerp(hk * q * 1.15 + w * .55, k) + hk * .09) * lerpf(1.3, 1.0, welt.nz) + lp * (.75 + .35 * ny + .25 * (1.0 - absf(ny)))) / 3.1
	return o
func sonne_da(p: Vector3) -> int:
	if unterirdisch(p) or welt.nz > .9: return 0
	var x := clampf((stunde - 6.4) / 13.2, 0, 1) * 15.0; var i := mini(int(x + .5), 15)
	if i != sch_i: sch_i = i; sch_im = (load(P + "licht/schatten_%02d.png" % i) as Texture2D).get_image(); if sch_im.is_compressed(): sch_im.decompress()
	var s := sch_im.get_pixel(clampi(int((p.x + 512) * 2), 0, 2047), clampi(int((p.z + 352) * 2), 0, 1407)).r; if s * s * 200.0 > p.y + .5: return 0
	return -1
var sch_i := -1
var sch_im: Image

# ================================================================ Wo ist der Spieler, wie schnell, wie breit?
func ort() -> Vector3: return wagen.p if wagen else (cam_p if sk == null or not sk.active else sk.position)
func tempo() -> Vector3: return wagen.v if wagen else sk.vel
func breite() -> float: return Fahrzeug.ART[wagen.typ][1] if wagen else .4
func laenge() -> float: return Fahrzeug.ART[wagen.typ][0] if wagen else .3
func blick() -> Vector3: return -game.cam.global_basis.z
func klang(n: String, p: Vector3, db := 0.0, pitch := 1.0) -> void: var d := p.distance_to(ort()); if d < 70.0: Sfx.play(n, db - d * .42, pitch)
func anruf(q: Leute.Mensch) -> void: Sfx.play("hey", -9.0, .82 + q.seed * .5); if randf() < .5: tafel.spruch(q.pos + Vector3.UP * 2.0, ["Hey!", "Vorsicht!", "Mann, pass auf!", "Wow!", "Gehweg ist zum Gehen da!", "Nett!", "Langsam, Junge!", "Cooles Brett!"][randi() % 8])

func _process(dt: float) -> void:
	cam_p = get_viewport().get_camera_3d().global_position if get_viewport().get_camera_3d() else cam_p; welt.ebene(cam_p); near_t -= dt; zeit_t -= dt
	if lebt and not gesch.halt_zeit: stunde = fposmod(stunde + dt * 24.0 / 2400.0, 24.0)
	if zeit_t <= 0:
		zeit_t = .25; welt.zeit(stunde); var d := sun_dir()
		if game and game.sun_dir.dot(d) < .99995: game.sun_dir = d; game.shade_cam.look_at_from_position(d * 2.5, Vector3.ZERO); RenderingServer.global_shader_parameter_set("sh_x", game.shade_cam.basis.x); RenderingServer.global_shader_parameter_set("sh_y", game.shade_cam.basis.y)
	for e in verkehr.eigene: e.zeigen()

func _tasten() -> void:
	var i: Controls = sk.inp; var fr: bool = i.enabled; var pad_akt := Input.is_joy_button_pressed(0, JOY_BUTTON_Y) and (sk.st in [Skater.S.FOOT, Skater.S.RIDE] or sk.speed() < 3.0)
	var b := {akt = fr and (i._key([KEY_F, KEY_ENTER, KEY_KP_ENTER]) or pad_akt or i.touch.get("akt", false) or i.bot.get("akt", false)), brett = fr and (i._key([KEY_B, KEY_X]) or Input.is_joy_button_pressed(0, JOY_BUTTON_LEFT_STICK) or (sk.st == Skater.S.FOOT and Input.is_joy_button_pressed(0, JOY_BUTTON_X)) or i.touch.get("brett", false) or i.bot.get("brett", false))}
	for k: String in b: taste[k] = b[k] and not _alt.get(k, false)
	_alt = b
	dreh_v = lerpf(dreh_v, (-i.spin * 2.3 if sk.st in [Skater.S.FOOT, Skater.S.RIDE] else 0.0) - (Input.get_joy_axis(0, JOY_AXIS_RIGHT_X) * 3.0 if absf(Input.get_joy_axis(0, JOY_AXIS_RIGHT_X)) > .2 else 0.0), .2)

func _physics_process(dt: float) -> void:
	if sk == null or not lebt: return
	_tasten(); rail_t -= dt
	if rail_t <= 0: rail_t = .22; rails.assign(alle_rails.filter(func(R: Rail) -> bool: return R.box.grow(26.0).has_point(sk.position))); if sk.st in [Skater.S.GRIND, Skater.S.VERT, Skater.S.LIP] and not sk.rail in rails: rails.append(sk.rail)
	match ride:
		"wagen": _am_steuer(dt)
		"boot": wagen.schippern(dt, -sk.inp.dir.y, sk.inp.dir.x); _aufprall()
		"heli": wagen.fliegen(dt, -sk.inp.dir.y, sk.inp.dir.x, float(sk.inp.jump_down) - float(sk.inp._prev.get("man", false)) - .55 * float(sk.inp.grab_held)); _aufprall()
	for e in verkehr.eigene: if e.typ == "Heli" and e != wagen and e.rot > 0: e.fliegen(dt, 0, 0, -1.0, false)
	if sk.st == Skater.S.BAIL: pass
	elif fuss_vor and sk.st == Skater.S.GROUND: fuss_vor = false; absteigen()
	if sk.st in [Skater.S.AIR, Skater.S.GROUND] and sk.position.y < -2.9 and (absf(sk.position.x) > 452 or absf(sk.position.z) > 322): _platsch()
	if sk.st in [Skater.S.GROUND, Skater.S.FOOT] and boden_da() and sk.position.y > -8.0 and not schwimmt: sicher = sk.position
	if taste.brett and not gesch.rede: if sk.st == Skater.S.FOOT: aufsteigen()
	elif taste.brett and not gesch.rede and sk.st == Skater.S.GROUND: absteigen()
	_angebote()
	if taste.akt and angebot and not gesch.rede: taste.akt = false; (angebot.ruf as Callable).call()
	_getroffen()
func boden_da() -> bool: return sk.st == Skater.S.GROUND or fuss.boden

# ================================================================ Zu Fuß
func foot_cam() -> Array:
	if ride != "": return [0, 0, 0, 0, dreh_v]
	return [3.1 if traeger.is_empty() else 2.2, 1.25, 1.30, .55 if sk.vel.length() > .8 and absf(dreh_v) < .1 else 0.0, dreh_v]
func absteigen() -> void:
	if sk.st != Skater.S.GROUND or sk.speed() > 10.5: return
	game.combo.bank() if game.combo.active() else null; var v := sk.vel; sk.manual = 0; sk.trick = {}; sk.grace = -1; sk.st = Skater.S.FOOT; sk.vel = v * .55; sk.up = Vector3.UP; sk.fwd = Vector3(sk.nose().x, 0, sk.nose().z).normalized(); sk.switch = false; sk.mover = -1; fv = 0.0; luft = 0.0; fuss = {art = "gehen", dreh = 0.0, h = 0.0, kraft = 0.0, boden = true}; game.rig.geh_brett = true; Sfx.play("board", -8, 1.2)
func aufsteigen() -> void:
	if schwimmt or leiter or traeger or not fuss.boden: return
	var v := Vector3(sk.vel.x, 0, sk.vel.z); var d := v.normalized() if v.length() > .5 else sk.fwd; var p := sk.position; sk.spawn(p, d); sk.vel = d * maxf(v.length(), 1.0); game.rig.board.visible = true; Sfx.play("board", -6)
func foot(dt: float) -> void:
	var i: Controls = sk.inp; var cd := game.cam.dir as Vector3; var w := cd * -i.dir.y + Vector3(-cd.z, 0, cd.x) * i.dir.x; w = w.limit_length(1.0); if gesch.rede: w = Vector3.ZERO
	var p := sk.position; var renn: bool = i._prev.get("man", false); var ziel := w * (6.3 if renn else 3.7); var h2 := Vector3(sk.vel.x, 0, sk.vel.z); fuss.dreh = 0.0
	if not traeger.is_empty(): _im_zug(dt, w); return
	if leiter: _klettern(dt); return
	if schwimmt: _schwimmen(dt, w); return
	h2 = h2.move_toward(ziel, dt * (22.0 if fuss.boden else 7.0)); sk.vel = Vector3(h2.x, sk.vel.y, h2.z)
	if h2.length() > .3: var f := h2.normalized(); fuss.dreh = f.signed_angle_to(sk.fwd, Vector3.UP); sk.fwd = sk.fwd.lerp(f, 1.0 - exp(-dt * 12.0)).normalized() if sk.fwd.dot(f) > -.98 else sk.fwd.rotated(Vector3.UP, .2)
	if fuss.boden and i.jump_down and not gesch.rede and not _sprung: _sprung = true; sk.vel.y = 5.0; fuss.boden = false; luft = 0.0; Sfx.play("step", -6, .8)
	if not i.jump_down: _sprung = false
	# Wände, Pfosten, Geländer
	var d := h2.normalized() if h2.length() > .1 else sk.fwd
	for h: float in [.40, 1.15]:
		for a: float in [0.0, .8, -.8, 1.57, -1.57]:
			var e := d.rotated(Vector3.UP, a); var q := sk.ray(p + Vector3.UP * h, p + Vector3.UP * h + e * .34, 0xFFFFFFF5)
			if q and q.normal.y < .5: var n := Vector3(q.normal.x, 0, q.normal.z).normalized(); p += n * (.34 - p.distance_to(q.position - Vector3.UP * h)) * .9; sk.vel -= n * minf(sk.vel.dot(n), 0.0); drueck = drueck + dt if a == 0.0 and h > 1.0 else drueck
	var fe := fence(p, sk.vel, .30, 1.4, .24) if fuss.boden else Vector3.ZERO
	if fe != Vector3.ZERO: p += fe; var fn := fe.normalized(); sk.vel -= fn * minf(sk.vel.dot(fn), 0.0)
	# Boden
	sk.vel.y -= 14.0 * dt; p += sk.vel * dt; var g := sk.ray(p + Vector3.UP * .55, p - Vector3.UP * (.30 if fuss.boden else .03), 0xFFFFFFF5)
	if g and g.normal.y > .45 and sk.vel.y <= .5:
		if not fuss.boden and luft > .15: Sfx.play("step", clampf(-12.0 - sk.vel.y, -12, 0), .8)
		if sk.vel.y < -11.5: sk.position = g.position; fuss_vor = true; sk.vel *= .6; sk.vel.y = 0; sk.bail("vorn"); return
		p.y = lerpf(p.y, g.position.y, 1.0 - exp(-dt * 26.0)) if fuss.boden else g.position.y; sk.vel.y = 0; fuss.boden = true; luft = 0.0; sk.surf = g.collider.get_meta("surf", "concrete"); var mi: int = g.collider.get_meta("mv", -1)
		if mi >= 0: p += movers[mi].delta() * p - p
	else:
		fuss.boden = false; luft += dt
		var k := sk.ray(p + Vector3.UP * .9, p + Vector3.UP * 1.85, 0xFFFFFFF5); if k and sk.vel.y > 0: sk.vel.y = 0
	fuss.art = "gehen" if fuss.boden or luft < .12 else "luft"; if gesch.rede: fuss.art = "reden"
	sk.position = p; sk.up = Vector3.UP
	if p.y < -3.1 and (absf(p.x) > 452 or absf(p.z) > 322): _platsch(); return
	_leiter_suchen(w); var zg := bahn.offen(p)
	if zg and fuss.boden and w.dot(-(zg.t as Transform3D).basis.x) > .4: traeger = zg; tr_l = (zg.t as Transform3D).affine_inverse() * p
var _sprung := false
func _im_zug(dt: float, w: Vector3) -> void:
	var t: Transform3D = traeger.t; var l := t.basis.inverse() * w * 2.4; tr_l.x += l.x * dt; tr_l.z += l.z * dt; tr_l.y = 1.06; var tuer := false
	for z: float in [-6.0, 0.0, 6.0]: if absf(tr_l.z - z) < .6: tuer = true
	tr_l.z = clampf(tr_l.z, -8.5, 8.5); tr_l.x = clampf(tr_l.x, -.62, .62) if not tuer else clampf(tr_l.x, -1.05, 1.05); var o: float = traeger.z.tuer; var alt := sk.position
	if tuer and o > .75 and l.x > .4 and tr_l.x > 1.0: var q := t * Vector3(2.15, .96, tr_l.z); traeger = {}; sk.position = q; sk.vel = t.basis.x * 2.0; fuss.boden = true; return
	sk.position = t * tr_l; sk.vel = t.basis * l; if l.length() > .3: sk.fwd = sk.fwd.lerp((t.basis * l).normalized(), 1.0 - exp(-dt * 10.0)).normalized() if sk.fwd.dot(t.basis * l.normalized()) > -.98 else sk.fwd.rotated(Vector3.UP, .2)
	else: sk.fwd = (t.basis * ((traeger.t0 as Transform3D).basis.inverse() * sk.fwd)).normalized()
	game.cam.yaw += angle_difference(atan2((traeger.t0 as Transform3D).basis.z.x, (traeger.t0 as Transform3D).basis.z.z), atan2(t.basis.z.x, t.basis.z.z)); fuss.boden = true; fuss.art = "gehen" if not gesch.rede else "reden"
func bahnhof(z: Dictionary) -> void:
	if traeger and is_same(traeger.z, z): game.hud.msg("STATION " + String(z.bf).to_upper(), Color(.7, 1, .75)); Sfx.play("gong", -6)
	elif sk and unterirdisch(sk.position): klang("gong", sk.position, -14)
## Kamera im Zug: drinnen bleiben
func ring_kamera(c: Camera3D) -> void:
	if traeger.is_empty(): return
	var t: Transform3D = (traeger.t0 as Transform3D).interpolate_with(traeger.t, Engine.get_physics_interpolation_fraction()); var l := t.affine_inverse() * c.global_position; l = Vector3(clampf(l.x, -1.12, 1.12), clampf(l.y, 1.5, 3.0), clampf(l.z, -8.6, 8.6)); var a: Vector3 = t * tr_l + Vector3.UP * 1.35; c.global_position = t * l
	if c.global_position.distance_to(a) > .4: c.look_at(a)

## Feuerleitern
func _leiter_suchen(w: Vector3) -> void:
	if w.length() < .4: return
	var p := sk.position
	for x in [-1, 0, 1]: for z in [-1, 0, 1]:
		for L: Array in leiter_z.get(Vector2i(floori(p.x / 8.0) + x, floori(p.z / 8.0) + z), []):
			var n := Vector3(L[2], 0, L[3]); var q := Vector3(L[0], 0, L[1]); var d := p - q; d.y = 0
			if d.length() < .75 and w.dot(-n) > .5 and p.y < L[5] - .8 and p.y > L[4] - .4: leiter = L; fuss.h = p.y; sk.vel = Vector3.ZERO; return
			if absf(p.y - L[5]) < 1.4 and (d + n * .9).length() < .9 and w.dot(n) > .6: leiter = L; p.y = L[5] - .9; sk.position = p; fuss.h = p.y; sk.vel = Vector3.ZERO; return
func _klettern(dt: float) -> void:
	var L := leiter; var n := Vector3(L[2], 0, L[3]); var i: Controls = sk.inp; var r := -i.dir.y; var p := sk.position; var renn := 1.6 if i._prev.get("man", false) else 1.0; p.y += r * 2.3 * renn * dt; p.x = lerpf(p.x, L[0] + n.x * .30, 1.0 - exp(-dt * 12.0)); p.z = lerpf(p.z, L[1] + n.z * .30, 1.0 - exp(-dt * 12.0)); fuss.h = p.y; fuss.art = "klettern"; fuss.boden = false; sk.fwd = -n; sk.vel = Vector3.ZERO
	if int(p.y * 2.0) != int(sk.position.y * 2.0): Sfx.play("leiter", -10, randf_range(.9, 1.1))
	if p.y > L[5] - .55 and r > 0: p = Vector3(L[0], L[5], L[1]) - n * 1.1; var g := sk.ray(p + Vector3.UP * 1.2, p - Vector3.UP * 2.5, 1); if g: p = g.position
	if p.y > L[5] - .5 or (r < 0 and p.y < L[4] + .04) or i.jump_down: leiter = []; fuss.boden = true; if i.jump_down: sk.vel = n * 2.5; fuss.boden = false
	sk.position = p

## Schwimmen
func _platsch() -> void:
	if ride != "": return
	schwimmt = true; sk.rail = null; if sk.st != Skater.S.FOOT: game.combo.fail(); sk.st = Skater.S.FOOT; sk.trick = {}; sk.manual = 0
	sk.vel *= .3; sk.vel.y = 0; sk.switch = false; sk.up = Vector3.UP; sk.fwd = Vector3(sk.fwd.x, 0, sk.fwd.z).normalized() if Vector2(sk.fwd.x, sk.fwd.z).length() > .1 else Vector3.RIGHT; Sfx.play("platsch", 0); game.fx.dust(Vector3(sk.position.x, -2.5, sk.position.z), 1.0); game.hud.msg("PLATSCH!  Schwimm zur Kaimauer und halte darauf zu", Color(.6, .85, 1)); fuss.boden = false; leiter = []
func _schwimmen(dt: float, w: Vector3) -> void:
	var p := sk.position; var v := Vector3(sk.vel.x, 0, sk.vel.z).move_toward(w * (3.4 if sk.inp._prev.get("man", false) else 2.3), dt * 4.0); if v.length() > .2: sk.fwd = sk.fwd.lerp(v.normalized(), 1.0 - exp(-dt * 4.0)).normalized() if sk.fwd.dot(v.normalized()) > -.98 else sk.fwd.rotated(Vector3.UP, .1)
	p += v * dt; p.y = lerpf(p.y, -3.55 + sin(Time.get_ticks_msec() * .002) * .06, 1.0 - exp(-dt * 6.0)); fuss.art = "schwimmen"; sk.vel = v
	for e: Vector3 in [sk.fwd, Vector3.RIGHT, Vector3.LEFT, Vector3.FORWARD, Vector3.BACK]:
		var q := sk.ray(p + Vector3.UP * .6, p + Vector3.UP * .6 + e * .5, 1)
		if q and absf(q.normal.y) < .4:
			var n: Vector3 = q.normal; p += n * maxf(.5 - (p + Vector3.UP * .6).distance_to(q.position), 0); drueck = drueck + dt if w.dot(-n) > .5 else 0.0
			if drueck > .45:
				var z: Vector3 = q.position - n * 1.0; var g := sk.ray(Vector3(z.x, p.y + 4.6, z.z), Vector3(z.x, p.y + .5, z.z), 1)
				if g: p = g.position + Vector3.UP * .02; schwimmt = false; fuss.boden = true; drueck = 0.0; sk.vel = Vector3.ZERO; Sfx.play("step", -4, .8)
	sk.position = p
func zurueck() -> void:
	if wagen: aussteigen(true)
	schwimmt = false; leiter = []; traeger = {}; var zf := sk.st == Skater.S.FOOT; game.rig.stop_ragdoll(); sk.spawn(sicher + Vector3.UP * .1, sk.fwd if absf(sk.fwd.y) < .9 else Vector3.RIGHT); game.cam.snap(); if zf: absteigen()

# ================================================================ Fahrzeuge
func rig_da() -> bool: return ride in ["", "boot"]
func on_track() -> bool: return false
func ride_speed() -> float: return wagen.v.length() if wagen else (bus.v if bus else 0.0)
func ride_cam() -> Vector3:
	match ride:
		"wagen": var L: float = Fahrzeug.ART[wagen.typ][0]; return Vector3(4.2 + L * 1.05, 1.5 + Fahrzeug.ART[wagen.typ][2] * .7, 1.0)
		"boot": return Vector3(9.0, 3.2, 1.0)
		"heli": return Vector3(13.0, 4.0, 1.6)
	return Vector3(13.0, 4.6, 1.6)
func seat() -> Transform3D:
	if bus: return Transform3D(Basis(Vector3(-bus.f.z, 0, bus.f.x), Vector3.UP, -bus.f), bus.pos + Vector3.UP * .6)
	if wagen == null: return Transform3D(Basis.looking_at(sk.fwd), sk.position)
	var t := wagen.pose(); t.origin = t * ({boot = Vector3(-.35, .20, .05), heli = Vector3(0, .9, -.4)}.get(ride, Vector3(0, .35, .1)) as Vector3); return t
func einsteigen(e: Fahrzeug) -> void:
	if sk.st == Skater.S.GROUND: absteigen()
	wagen = e; for q in verkehr.pool: if is_same(q.wer, e): verkehr._los(q)
	ride = {Boot = "boot", Heli = "heli"}.get(e.typ, "wagen"); _sitz(); Sfx.play("tuer", -4); tafel.hilfe({wagen = "HOCH Gas · RUNTER Bremse · LINKS/RECHTS lenken · LEERTASTE Handbremse · L Hupe · F aussteigen", boot = "HOCH Gas · RUNTER zurück · LINKS/RECHTS lenken · F aussteigen", heli = "LEERTASTE steigen · UMSCHALT sinken · PFEILE neigen und drehen · F aussteigen"}[ride])
func _sitz() -> void: sk.st = Skater.S.RIDE; sk.ride_t = 0; sk.hands = 0.0; sk.trick = {}; sk.manual = 0; sk.mover = -1; sk.grace = -1; game.rig.geh_brett = false; game.rig.board.visible = false; game.cam.yaw = atan2(-seat().basis.z.x, -seat().basis.z.z)
func aussteigen(sofort := false) -> void:
	var e := wagen; var p := sk.position; var d := sk.fwd
	if bus:
		if bus.v > .5 and not sofort: game.hud.msg("Erst an der Haltestelle aussteigen", Color(1, .7, .5)); return
		d = bus.f; p = bus.pos + Vector3(-d.z, 0, d.x) * 2.6 + d * 4.4
	elif e:
		if e.v.length() > 5.0 and not sofort: game.hud.msg("Erst langsamer werden", Color(1, .7, .5)); return
		if ride == "heli" and e.boden_y == -INF and not sofort: game.hud.msg("Erst landen", Color(1, .7, .5)); return
		var m: Array = Fahrzeug.ART[e.typ]; var ok := false; d = e.dir()
		for o: Vector3 in [-e.seite() * (m[1] + .55), e.seite() * (m[1] + .55), e.dir() * -(m[0] + .7), e.dir() * (m[0] + .7), e.seite() * -(m[1] + 1.6), e.seite() * (m[1] + 1.6)]:
			var a := e.p + Vector3.UP * 1.1
			if sk.ray(a, a + o + o.normalized() * .25, 1): continue
			var g := sk.ray(a + o, a + o - Vector3.UP * (2.4 if ride != "boot" else -2.0), 1) if ride != "boot" else sk.ray(a + o * 1.3 + Vector3.UP * 3.0, a + o * 1.3 - Vector3.UP * .4, 1)
			if g and g.normal.y > .5: p = g.position; ok = true; break
		if not ok and ride == "boot": wagen = null; ride = ""; sk.position = e.p - e.seite() * 2.2; sk.st = Skater.S.FOOT; _platsch(); _raus(); return
		if not ok: p = e.p + Vector3.UP * (m[2] + .1)
	if e: e.v *= .2; e.zeigen()
	wagen = null; bus = null; ride = ""; sk.spawn(p, d); sk.vel = Vector3.ZERO; absteigen(); _raus(); Sfx.play("tuer", -6, .9)
func _raus() -> void: tafel.hi_t = 0.0; game.rig.geh_brett = true; game.rig.board.visible = true; sk.fall = ""
func _am_steuer(dt: float) -> void:
	var i: Controls = sk.inp; wagen.fahren(dt, -i.dir.y if not gesch.rede else 0.0, i.dir.x, i.jump_down); _aufprall()
	if i.grab_press: i.grab_press = false; Sfx.play("hupe", -4, {Lieferwagen = .8, Sport = 1.15}.get(wagen.typ, 1.0))
	if wagen.nass: wagen.nass = false; var e := wagen; game.hud.msg("Das Auto geht baden …", Color(.6, .85, 1)); wagen = null; ride = ""; sk.st = Skater.S.FOOT; sk.position = e.p + Vector3.UP * .5; _platsch(); _raus(); verkehr.weg(e)
func _aufprall() -> void:
	if wagen and wagen.stoss > 2.2: Sfx.play("rumms", clampf(-14.0 + wagen.stoss, -12, 0), randf_range(.9, 1.1)); game.cam.shake = clampf(wagen.stoss / 9.0, .1, 1.0); gesch.schaden(wagen.stoss)
## Von einem fahrenden Auto oder Zug erwischt?
func _getroffen() -> void:
	if ride != "" or not traeger.is_empty() or sk.st == Skater.S.BAIL or sk.ghost > 0 or treff_t > 0: treff_t -= 1.0 / 120; return
	for q in verkehr.pool:
		var w: Variant = q.wer; var v := 0.0; var t: Transform3D
		if w is Verkehr.Auto: v = w.v; t = verkehr._lage(w)
		elif w is Dictionary: v = w.z.v; t = w.t
		else: continue
		if v < 3.0: continue
		var l := t.affine_inverse() * (sk.position + Vector3.UP * .5); var m: Array = Fahrzeug.ART[w.typ] if w is Verkehr.Auto else [9.0, 1.45, 3.4]
		if absf(l.x) < m[1] + .28 and l.z < .0 and l.z > -m[0] - .35 - v * .02 and l.y < m[2] * .8 and l.y > -.4:
			var f := -t.basis.z; fuss_vor = sk.st == Skater.S.FOOT; sk.rail = null; sk.vel = f * v * .75 + Vector3.UP * 3.0 + t.basis.x * signf(l.x) * 2.5; treff_t = 1.5; if w is Verkehr.Auto: w.v = 0.5
			Sfx.play("rumms", -3); sk.position += t.basis.x * signf(l.x) * .3 + f * .4; sk.bail("seite"); return
var treff_t := 0.0

# ================================================================ Was kann man hier tun? (Taste F)
var _best := 1e9
func _angebote() -> void:
	var p := sk.position; _best = 1e9; angebot = {}; if gesch.rede or sk.st == Skater.S.BAIL: return
	var nimm := func(t: String, d: float, c: Callable) -> void: if d < _best: _best = d; angebot = {text = t, ruf = c}
	if ride != "": angebot = {text = "Aussteigen", ruf = aussteigen}; if ride == "wagen" and wagen.v.length() > 6.0 or ride == "bus" and bus.v > .5 or ride == "heli" and wagen.boden_y == -INF: angebot = {}
	gesch.angebote(nimm)
	if ride != "" or traeger or schwimmt or leiter: return
	if sk.st == Skater.S.FOOT or (sk.st == Skater.S.GROUND and sk.speed() < 6.0):
		for e in verkehr.eigene:
			var d := e.p.distance_to(p) - (1.0 if e.typ != "Heli" else 1.6)
			if d < (2.0 if e.typ != "Boot" else 4.4) and gesch.darf(e.typ): nimm.call({Boot = "Boot fahren", Heli = "Hubschrauber fliegen"}.get(e.typ, "Einsteigen"), d + .4, einsteigen.bind(e))
		for q: Array in verkehr.parker_nah(p, 3.4):
			var t := Transform3D(Basis(Vector3.UP, q[2]), q[1]); var l := t.affine_inverse() * p; var m: Array = Fahrzeug.ART[q[0]]; var d := Vector2(maxf(absf(l.x) - m[1], 0), maxf(absf(l.z) - m[0], 0)).length()
			if d < 1.1 and p.y < 1.4: nimm.call("Leihwagen nehmen", d + .5, func() -> void: einsteigen(verkehr.ausparken(q)))
		for a in verkehr.autos:
			if a.weg or a.v > 3.0: continue
			var d := a.pos.distance_to(p)
			if a.typ == "Taxi" and d < 4.4: nimm.call("Taxi: Wohin?", d - 1.0, tafel.taxi.bind(a))
			elif a.typ == "Bus" and a.halt > 0 and a.v < .3 and (a.pos + a.f * 4.4 + Vector3(-a.f.z, 0, a.f.x) * 1.6).distance_to(p) < 3.6: nimm.call("Bus nehmen (2 $)" if gesch.stand.geld >= 2 else "Bus (kostet 2 $)", 0.2, _bus_ein.bind(a))
func _bus_ein(a: Verkehr.Auto) -> void:
	if gesch.stand.geld < 2: game.hud.msg("Kein Kleingeld für den Bus", Color(1, .7, .5)); return
	if sk.st == Skater.S.GROUND: absteigen()
	gesch.geld(-2); bus = a; ride = "bus"; _sitz(); Sfx.play("tuer", -4); game.hud.msg("LINIE 9 · Aussteigen an jeder Haltestelle mit F", Color(1, .85, .45))

func sounds(live: bool) -> void:
	var v := wagen.v.length() if wagen else 0.0; var an := live and wagen != null
	Sfx.loop("motor", (.35 + v / 60.0) if an and ride == "wagen" else (.3 if live and ride == "bus" else 0.0), .62 + fposmod(v, 11.0) * .055 + v * .008 + (absf(sk.inp.dir.y) * .12 if an else 0.0)); Sfx.loop("bootmotor", .3 + v / 40.0 if an and ride == "boot" else 0.0, .7 + v * .03); var hl := 0.0; var hr := 0.0
	for e in verkehr.eigene: if e.typ == "Heli" and e.rot > .05: hr = e.rot; hl = e.rot * (1.0 if e == wagen else clampf(1.0 - e.p.distance_to(cam_p) / 160.0, 0, 1))
	Sfx.loop("rotor", hl * .7 if live else 0.0, .5 + .5 * hr); Sfx.loop("quietsch_reifen", clampf((wagen.drift - 2.2) / 5.0, 0, .6) if an and ride == "wagen" else 0.0, 1.0); var u := 0.0; var uv := 0.0
	if live and cam_p.y < 4.0: for z: Dictionary in bahn.zuege: var d := bahn.at(z.s).distance_to(cam_p); var k := clampf(1.0 - d / 75.0, 0, 1) * clampf(z.v / 9.0, 0, 1); if k > u: u = k; uv = z.v
	Sfx.loop("zugfahrt", u * .75 if unterirdisch(cam_p) else u * .2, .75 + uv * .02); Sfx.loop("wind", clampf((v - 14.0) / 30.0, 0, .5) if an and ride == "heli" else 0.0, 1.0)
	var nah := 0.0; var pv := 8.0
	if live and not unterirdisch(cam_p): for a in verkehr.autos: if not a.weg and a.mv >= 0: var k := clampf(1.0 - a.pos.distance_to(cam_p) / 26.0, 0, 1) * clampf(a.v / 6.0, .12, 1); if k > nah: nah = k; pv = a.v
	Sfx.loop("vorbei", nah * .5, .6 + pv * .05)
