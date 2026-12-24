class_name Hafen
extends Level
## Level 4: Hafen „Kap Klabauter“ – Riesen-Trockendock, Containerterminal, Frachter, Leuchtturm; Schlepper und Laufkatze zum Selberfahren.

const P := "res://assets/hafen/"
const WY := -2.2                ## Wasserspiegel
const KRAN := 25.0
## Material: [Relief, Rauheit, Schmutz]
const TEX2 := {"kai": [1, .95, .35], "weg": [1, .95, .3], "dock": [1, .9, .2], "rumpf": [.8, .8, .12], "unter": [.8, .8, .15], "deck": [.8, .85, .2], "dweiss": [.8, .8, .12], "weissm": [.6, .8, .1], "orange": [.7, .7, .1], "kran": [.8, .8, .12], "hblau": [.8, .8, .15], "grau": [.8, .85, .2], "uboot": [.8, .7, .12], "ltrot": [.7, .8, .12], "ltweiss": [1, 1, .25], "zebra": [.8, .9, .3], "backstein": [1, 1, .2], "planke": [1, .9, .2], "mblau": [1, .9, .2], "schwarz": [.6, .9, .1], "gelb": [.6, .8, .12], "rot": [.6, .8, .12], "steg": [1, .85, .2], "pflaster": [1, .9, .3], "markise": [1, 1, .1], "markise2": [1, 1, .1], "markise3": [1, 1, .1], "cr": [1, .85, .1], "cb": [1, .85, .1], "cg": [1, .85, .1], "co": [1, .85, .1], "cw": [1, .85, .12], "ct": [1, .85, .1], "cp": [1, .85, .1]}
const TINT2 := {"dock": Vector3(1.4, 1.35, 1.27), "kai": Vector3(.90, .89, .86), "weg": Vector3(1, .98, .96), "steg": Vector3(1.2, 1.12, 1.02), "backstein": Vector3(1.05, 1, .95), "mblau": Vector3(1.2, 1.2, 1.2), "ltweiss": Vector3(1.02, 1, .96), "pflaster": Vector3(1.2, 1.1, .98), "schwarz": Vector3(1, 1, 1), "rot": Vector3(1, 1, 1), "gelb": Vector3(1, 1, 1)}
const RACE_GOAL := 50.0
const GULL_GOAL := 12

var henv: Environment
func title() -> String: return "Kap Klabauter"
func over_word() -> String: return "FEIERABEND"
func subtitle() -> String: return "Der Hafen: ein Trockendock als Riesenpipe, ein Frachter, ein Kran"
func word() -> String: return "LOTSEN"
func floors() -> Dictionary: return {dock = "TROCKENDOCK", kai = "KAI", stapel = "CONTAINERDÄCHER", deck = "FRACHTER", bruecke = "AUFBAUTEN", kran = "KRANBRÜCKE"}
func short_floors() -> Array: return ["Dock", "Kai", "Container", "Frachter", "Aufbauten", "Kran"]
func album() -> Array: return [["flasche", "Flaschenpost"], ["anker", "Goldanker"], ["fisch", "Clownfische"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Ablandiger Wind", "hafen_1"], ["Klabautermann", "hafen_2"], ["Zwölf Knoten", "hafen_3"], ["Leinen los", "hafen_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 50.000 Punkte", sc = 50000}, {id = "s2", text = "Pro-Score: 200.000 Punkte", sc = 200000}, {id = "s3", text = "Sick Score: 500.000 Punkte", sc = 500000},
		{id = "letters", text = "L-O-T-S-E-N: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 6 Ebenen in einem Run"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "race", text = "Schlepper: Bojenrunde unter 50 s"}, {id = "last", text = "Laufkatze: Setze alle 3 Container ab"}, {id = "moewen", text = "Verscheuche 12 Möwen"}, {id = "dive", text = "Vom Kran ins Dock"},
		{id = "mega", text = "Megasprung: vom Dreierstapel ins Dock"}, {id = "spirale", text = "Grinde 60 m Leuchtturmspirale am Stück"}, {id = "flaschen", text = "Finde alle 8 Flaschenposten", kind = "flasche"}, {id = "anker", text = "Finde alle 6 Goldanker", kind = "anker"},
		{id = "fische", text = "Finde alle 18 Clownfische", kind = "fisch"}, {id = "secrets", text = "Entdecke alle 10 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle 28 Gaps", kind = "gap"}]
func gap_goals() -> Dictionary: return {"Vom Kran ins Dock": "dive", "Megasprung": "mega"}
func sun_dir() -> Vector3: return Vector3(.50, .735, .46).normalized()

func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 3.0); g.call("sun_dir", sun_dir()); g.call("sun_col", Vector3(.96, .85, .67)); g.call("gate_glow", 0.0)
	for k: Array in [["hall", "fracht"], ["yard", "kai"], ["cellar", "pumpe"], ["roof", "hoch"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; var s := sun_dir(); m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", float(data.sun_u) - (atan2(s.z, s.x) / TAU + .5)); m.set_shader_parameter("gain", 1.08); m.set_shader_parameter("lift", 0.0); e.fog_light_energy = .40; henv = e

func in_cellar(p: Vector3) -> bool: return p.y < -2.9 and p.z < -16.9
func in_hold(p: Vector3) -> bool: return p.x > -46.0 and p.x < -27.0 and p.z > 20.3 and p.z < 37.65 and p.y < 4.9 and p.y > -.3
func over_dock(p: Vector3) -> bool: return p.x > -50.4 and p.x < 21.4 and p.z > -17.4 and p.z < 13.4
func on_ship(p: Vector3) -> bool: return p.x < 24.4 and p.z > 19.6 and p.z < 38.4 and p.y > -1.6
func outside(p: Vector3) -> float: return 0.0 if in_cellar(p) or in_hold(p) else 1.0
func on_roof(_p: Vector3) -> bool: return false
func probe_at(p: Vector3) -> Vector3: return p
func floor_of(p: Vector3) -> String:
	if p.y > 20.5 and p.x < 6.0 and p.x > -14.0: return "kran"
	if in_cellar(p) or (p.y < -1.6 and over_dock(p)): return "dock"
	if on_ship(p): return "bruecke" if p.y > 9.2 and p.x < -44.0 else "deck"
	if p.z < -23.6 and p.x < 31.0 and p.y > 2.3: return "stapel"
	return "bruecke" if p.y > 8.0 and p.x > 42.0 and p.z > 32.0 else "kai"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 6
func floor_entered(_g: Node, _f: String) -> void: pass
func floor_stay(_g: Node, _f: String) -> void: pass
func eye(cp: Vector3) -> Array:
	var k := outside(cp)
	if henv: henv.fog_light_color = Color(.62, .76, .92) if k > .5 else Color(.12, .11, .10)
	return [lerpf(1.3 if in_hold(cp) else .66, 1.55, k), lerpf(.012, .0016, k), 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 - outside(cp); return {amb_cellar = c * .9, amb_hafen = (1.0 - c) * .85}
func title_cam(t: float) -> Array: var a := t * .045 + 2.4; return [Vector3(-8 + sin(a) * 44, 15.0 + sin(a * 1.7) * 5.0, 2 + cos(a) * 36), Vector3(-8 + sin(a + 2.7) * 14, 3.5, 4 + cos(a + 2.5) * 10)]
func bounds(_p: Vector3) -> Array: return [Vector2(-61.7, -51.7), Vector2(61.7, 62.0)]
func lost(p: Vector3) -> bool:
	if absf(p.x) > 90 or absf(p.z) > 80 or p.y > 80 or p.y < -11.0: return true
	return p.y < WY - .25 and not over_dock(p) and not in_cellar(p) and not (p.z < -39.0 and p.x < 3.0)
func guides() -> Array: return _guides
func halfpipes() -> Array: return _pipes
func wood_lips() -> Array: return ["Halfpipe", "Ponton-Pipe"]
func warm_pos() -> Vector3: return Vector3(-44, 1.4, -8)
var _guides := []
var _pipes := []

func _ready() -> void:
	load_data(P); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); _horizon(); _items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _lift(); _water(); _tugs(); _race_setup(); _crane(); _gulls(); _beam()
	for q: Dictionary in data.halfpipes: _pipes.append([Vector3(q.c[0], q.c[1], q.c[2]), Vector2(q.h[0], q.h[1]), float(q.top), 5.9])
	for q: Dictionary in data.guides: _guides.append([Vector3(q.p[0][0], q.p[0][1], q.p[0][2]), Vector2(q.p[1][0], q.p[1][1]), Vector3(q.d[0], q.d[1], q.d[2]), float(q.w)])
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func open_gate() -> bool: return false
func reset_extra() -> void:
	lift_i = 0; lift_y = stops[0]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose(); rider = -1; k_on = false; gulls_n = 0; _race_end(""); _tug_home(tugs[0]); _crane_reset()
	for g in gulls: g.st = 0; g.t = 0.0; g.n.position = g.home; g.n.visible = true

func tex(n: String, k: String) -> Texture2D: return load(("%stex/%s_%s.jpg" % [P, n, k]) if TEX2.has(n) else ("res://assets/tex/%s_%s.jpg" % [n, k]))

var zones := {}
func _materials() -> void:
	var li := []; var su := []; var sh: Shader = load("res://shaders/level.gdshader"); var dsh: Shader = load("res://shaders/decal.gdshader"); var memo := {}
	for g in 3: li.append(load(P + "light%d.png" % g)); su.append(load(P + "sun%d.png" % g))
	for mi: MeshInstance3D in _meshes($Geometry):
		var g := int(String(mi.name).substr(1, 1)); zones.get_or_add(String(mi.name).substr(3), []).append(mi)
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0); var key := n + str(g)
			if not memo.has(key):
				var m := ShaderMaterial.new(); m.shader = sh; memo[key] = m
				if n.begins_with("decal_"): m.shader = dsh; m.set_shader_parameter("albedo_tex", load(P + "decal/%s.png" % n.substr(6)))
				elif n.begins_with("neon_"): m.set_shader_parameter("emit", Vector3(3.0, 2.8, 2.3)); m.set_shader_parameter("flick", 1.0)
				else:
					var c: Array = TEX2.get(n, TEX.get(n, [1, 1, .35])); m.set_shader_parameter("albedo_tex", tex(n, "c")); m.set_shader_parameter("normal_tex", tex(n, "n")); m.set_shader_parameter("rough_tex", tex(n, "r"))
					m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT2.get(n, TINT.get(n, Vector3.ONE))); m.set_shader_parameter("metal", .15 if n == "steel" else 0.0); m.set_shader_parameter("spec", 1.0)
				m.set_shader_parameter("light_tex", li[g]); m.set_shader_parameter("sun_tex", su[g])
			mi.set_surface_override_material(i, memo[key])
	var info: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(P + "props.json")); var psh: Shader = load("res://shaders/prop.gdshader"); var ksh: Shader = load("res://shaders/karte.gdshader")
	for mi: MeshInstance3D in _meshes($Props):
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0)
			if not memo.has(n):
				var m := ShaderMaterial.new(); memo[n] = m
				if n.begins_with("karte_"): m.shader = ksh; m.set_shader_parameter("albedo_tex", load(P + "cards/%s.png" % n.substr(6))); m.set_shader_parameter("sway", .20 if n.contains("baum") else .08)
				else:
					var d: Dictionary = info.get(n, {}); m.shader = psh; m.set_shader_parameter("has_normal", 1.0 if d.has("nor") else 0.0); m.set_shader_parameter("has_arm", 1.0 if d.has("arm") else 0.0)
					for q: Array in [["diff", "albedo_tex"], ["nor", "normal_tex"], ["arm", "arm_tex"]]:
						if d.has(q[0]): m.set_shader_parameter(q[1], load(P + "props/" + d[q[0]]))
			mi.set_surface_override_material(i, memo[n])

func _borders() -> void:
	for q: Array in data.borders:
		var b := StaticBody3D.new(); b.set_meta("surf", "wall"); b.collision_layer = 2; var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(q[3], q[4], q[5]); cs.shape = bx; b.add_child(cs); b.position = Vector3(q[0], q[1], q[2]); add_child(b)

func _item_material(o: BaseMaterial3D) -> ShaderMaterial:
	var x := super._item_material(o); var n := o.resource_name
	if n.begins_with("T_"): x.set_shader_parameter("albedo_tex", tex(n.substr(2), "c")); x.set_shader_parameter("tint", Color(1.1, 1.1, 1.1)); x.set_shader_parameter("rough", .6)
	if n == "Birne": x.set_shader_parameter("glow", Vector3(3.4, 2.4, 1.2))
	if n == "LichtG": x.set_shader_parameter("glow", Vector3(.4, 2.8, .8))
	if n == "LichtP": x.set_shader_parameter("glow", Vector3(2.8, 1.1, .2))
	return x

func _part(mesh: String, at: Vector3, parent: Node = self) -> MeshInstance3D:
	var m := MeshInstance3D.new(); m.mesh = item_mesh[mesh]; parent.add_child(m); _lit(m, at); return m
func _cray(a: Vector3, b: Vector3, mask := 3) -> Dictionary: var q := PhysicsRayQueryParameters3D.create(a, b, mask); q.hit_back_faces = false; return get_world_3d().direct_space_state.intersect_ray(q)

# ================================================================ Wasser
static func wave(p: Vector3, t: float) -> float: return sin(p.x * .21 + t * .9) * .05 + sin(p.z * .29 - t * 1.13) * .045 + sin((p.x + p.z) * .47 + t * 1.7) * .02
var wmat: ShaderMaterial
var wtime := 0.0
func _water() -> void:
	wmat = ShaderMaterial.new(); wmat.shader = load("res://shaders/wasser.gdshader"); wmat.set_shader_parameter("noise_tex", grime); var foam := PackedVector4Array()
	for q: Array in data.foam: foam.append(Vector4(q[0], q[1], q[2], q[3]))
	var sd := sun_dir(); wmat.set_shader_parameter("sky_tex", load(P + "sky.jpg")); wmat.set_shader_parameter("sky_yaw", float(data.sun_u) - (atan2(sd.z, sd.x) / TAU + .5)); wmat.set_shader_parameter("sky_gain", 1.08); wmat.set_shader_parameter("land", foam); wmat.set_shader_parameter("land_n", foam.size())
	for q: Array in data.water:
		var m := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(q[2] - q[0], q[3] - q[1]); pm.subdivide_width = int(q[4]); pm.subdivide_depth = int(q[5]); pm.material = wmat; m.mesh = pm; m.position = Vector3((q[0] + q[2]) * .5, WY, (q[1] + q[3]) * .5); m.extra_cull_margin = 1.0; add_child(m)

func splash(p: Vector3, k := 1.0) -> void:
	game.fx.ring(Vector3(p.x, WY + .05, p.z), Color(.8, .95, 1, .8), 1.2 * k); game.fx.burst(Vector3(p.x, WY + .3, p.z), Color(.75, .92, 1))
	for i in 3: game.fx.dust(Vector3(p.x + randf_range(-.6, .6), WY + .2, p.z + randf_range(-.6, .6)), 1.0)
	Sfx.play("platsch", 0 if k > .8 else -8, randf_range(.9, 1.1) / sqrt(k))
var wet := 0.0

# ================================================================ Dampf- und Federkissen
func _vents() -> void:
	super._vents(); var i := 0
	for v: Dictionary in data.vents:
		var e := vents[i]; i += 1
		if v.style == "markise":
			for c: Node in e.node.get_children():
				if (c is MeshInstance3D and (c as MeshInstance3D).mesh is not QuadMesh) or c == e.fan: c.visible = false
			e.steam.emitting = false; e.snd = "boing"; e.r = 1.75; e.arrow = _part("Pfeil", e.pos + Vector3.UP * 1.4, e.node)

# ================================================================ Schlepper „Moppel“
const BL := 4.3
const T_CRUISE := 9.5
const T_TOP := 13.0
var tugs: Array[Dictionary] = []
var rider := -1
var c_cool := 0.0
var c_lit := 0.0
var horn_t := 0.0
var wake: CPUParticles3D
func ride_label() -> String: return "Kranfahrt" if k_on else "Schlepperfahrt"
func ride_hint() -> String: return "LAUFKATZE!  ◀ ▶ fahren · ▲ ▼ heben und senken · Leertaste Absprung" if k_on else "SCHLEPPER!  ▲ volle Kraft · ▼ zurück · L Hupe · Leertaste Absprung"
func _tugs() -> void:
	for q: Array in data.tugs: var c := {n = _part("Schlepper", Vector3(q[0], q[1] + 1.5, q[2])), home = Vector3(q[0], WY, q[2]), ha = deg_to_rad(q[3])}; tugs.append(c); _tug_home(c)
	wake = CPUParticles3D.new(); wake.amount = 60; wake.lifetime = 2.6; wake.local_coords = false; var q := QuadMesh.new(); q.size = Vector2(1.5, 1.5); q.orientation = PlaneMesh.FACE_Y; var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.vertex_color_use_as_albedo = true; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.albedo_texture = Fx.soft_tex(); q.material = sm; wake.mesh = q
	wake.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; wake.emission_box_extents = Vector3(1.3, 0, .4); wake.direction = Vector3.BACK; wake.spread = 25; wake.initial_velocity_min = .3; wake.initial_velocity_max = 1.0; wake.gravity = Vector3.ZERO
	var cv := Curve.new(); cv.add_point(Vector2(0, .5)); cv.add_point(Vector2(1, 2.0)); wake.scale_amount_curve = cv; var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .15, 1.0]); g.colors = PackedColorArray([Color(.85, .95, 1, 0), Color(.85, .95, 1, .5), Color(.8, .95, 1, 0)]); wake.color_ramp = g; wake.emitting = false; add_child(wake)
func _tug_home(c: Dictionary) -> void: c.p = c.home; c.a = c.ha; c.v = Vector3.ZERO; c.w = 0.0; c.idle = 0.0; c.roll = 0.0; c.pitch = 0.0; c.vy = 0.0; _tug_pose(c); _lit(c.n, c.p + Vector3.UP * 3.0)
func _face(c: Dictionary) -> Vector3: return Vector3(sin(c.a), 0, cos(c.a))
func _tug_pose(c: Dictionary) -> void:
	var f := _face(c); var p: Vector3 = c.p; var b := Basis(f.cross(Vector3.UP), Vector3.UP, -f)
	c.n.transform = Transform3D(b * Basis(Vector3.RIGHT, c.pitch) * Basis(Vector3.BACK, c.roll), p)
func seat() -> Transform3D:
	if k_on: return Transform3D(Basis(Vector3.FORWARD, Vector3.UP, Vector3.RIGHT) * Basis(Vector3.BACK, -k_sw * .5), k_spr.position + Vector3(0, .24, 0))
	var t: Transform3D = tugs[rider].n.transform if rider >= 0 else Transform3D.IDENTITY; return Transform3D(t.basis.orthonormalized(), t * Vector3(-.62, 2.62, .30))
func ride_speed() -> float: return absf(k_v.x) if k_on else (tugs[rider].v.length() if rider >= 0 else 0.0)
func ride_cam() -> Vector3: return Vector3(9.5, 3.6, .2) if k_on else Vector3(7.6, 2.7, .5)
func leave_ride() -> void:
	if rider >= 0: tugs[rider].idle = 0.0
	if k_on: _crane_off()
	rider = -1; c_cool = 1.8; _race_end("RENNEN ABGEBROCHEN")
func _sail(dt: float) -> void:
	c_cool = maxf(0, c_cool - dt); horn_t = maxf(0, horn_t - dt)
	if rider >= 0 and (sk == null or sk.st != Skater.S.RIDE): tugs[rider].idle = 0.0; rider = -1; c_cool = 1.8; _race_end("")
	if (rider >= 0 or k_on) and sk.inp.grab_held and horn_t <= 0: Sfx.play("tute", -3, randf_range(.95, 1.08)); horn_t = 2.4; _scare()
	for i in tugs.size():
		var c := tugs[i]
		if i == rider: _boat(c, dt, sk.inp.dir.x, sk.inp.dir.y < -.3 or sk.has("Turbo"), sk.inp.dir.y > .3, false); continue
		_boat(c, dt, 0.0, false, false, true); c.idle += dt
		if c.idle > 14.0 and c.p.distance_squared_to(c.home) > 9.0 and (sk == null or sk.position.distance_to(c.p) > 16.0): _tug_home(c)
		if sk and sk.active and c_cool <= 0 and rider < 0 and not k_on and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = c.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.9 and absf(l.z) < BL + .5 and l.y > .2 and l.y < 3.4: rider = i; c.v = _face(c) * maxf(sk.vel.dot(_face(c)), 2.0); sk.board_ride(); Sfx.play("tute", -4); horn_t = 3.0
func _boat(c: Dictionary, dt: float, turn: float, gas: bool, back: bool, free: bool) -> void:
	var f := _face(c); var fw: float = c.v.dot(f); var tgt := 0.0 if free else (-3.8 if back else (T_TOP if gas else T_CRUISE))
	c.w = lerpf(c.w, turn * (1.25 - clampf(absf(fw) / 30.0, 0, .35)), 1.0 - exp(-dt * 3.2)); c.a -= c.w * dt * clampf(absf(fw) / 3.0 + (.35 if not free else 0.0), 0, 1) * (1.0 if fw > -.3 else -1.0); f = _face(c); fw = c.v.dot(f)
	if free: c.v *= exp(-dt * .8)
	else: c.v += f * clampf(tgt - fw, -6.5 * dt, 5.5 * dt)
	var lat: Vector3 = c.v - f * c.v.dot(f); c.v -= lat * (1.0 - exp(-dt * 1.5)); var p: Vector3 = c.p + c.v * dt; var s := f.cross(Vector3.UP)
	for q: Vector2 in [Vector2(0, 1), Vector2(.55, .72), Vector2(-.55, .72), Vector2(1, .15), Vector2(-1, .15), Vector2(.95, -.55), Vector2(-.95, -.55), Vector2(.5, -1), Vector2(-.5, -1)]:   # Rumpf tastet die Kaimauern ab
		var d := s * q.x * 1.75 + f * q.y * BL; var o := Vector3(p.x, WY - .4, p.z); var h := _cray(o, o + d)
		if h.is_empty() or absf(h.normal.y) > .6: continue
		var n := Vector3(h.normal.x, 0, h.normal.z).normalized(); var pen: float = (o + d - h.position).dot(-n)
		if pen <= 0: continue
		p += n * minf(pen, .35); var imp: float = -c.v.dot(n)
		if imp > 0:
			c.v += n * imp * 1.3; c.a -= clampf(s.dot(n) * imp * .006, -.05, .05) * signf(q.y + .01)
			if not free and imp > 1.2: Sfx.play("rumms", clampf(-16 + imp * 1.8, -14, 0), randf_range(.85, 1.05)); game.cam.shake = maxf(game.cam.shake, clampf(imp / 10.0, .1, .9)); splash(h.position, .5)
	if absf(p.x) > 74 or p.z > 68 or p.z < -14: p.x = clampf(p.x, -74, 74); p.z = clampf(p.z, -14, 68); c.v *= .9
	p.y = lerpf(c.p.y, WY + wave(p, wtime), 1.0 - exp(-dt * 6.0)); c.p = p; var bow := wave(p + f * 3.0, wtime) - wave(p - f * 3.0, wtime)
	c.pitch = lerpf(c.pitch, clampf(bow * .4 + (fw * .006 if gas else fw * .003), -.2, .2), 1.0 - exp(-dt * 3.0)); c.roll = lerpf(c.roll, clampf(-c.w * fw * .012, -.17, .17) + sin(wtime * 1.3 + c.home.x) * .02, 1.0 - exp(-dt * 2.6)); _tug_pose(c)

# ---------- Bojenrunde
var gates: Array[Dictionary] = []
var gi := 0
var race_t := -1.0
var race_best := 0.0
var g_node: Node3D
var g_arrow: MeshInstance3D
var c_arrow: MeshInstance3D
func _race_setup() -> void:
	for q: Array in data.race: gates.append({p = Vector3(q[0], q[1], q[2]), d = Vector3(q[3], 0, q[4]).normalized(), w = float(q[5])})
	g_node = Node3D.new(); add_child(g_node)
	for s: float in [-1, 1]: var b := _part("Torboje", gates[0].p + Vector3.UP * 2, g_node); b.name = "S%d" % int(s); b.scale = Vector3.ONE * 1.7
	g_arrow = _part("Pfeil", gates[0].p + Vector3.UP * 3, g_node); g_arrow.position.y = 3.4; g_arrow.rotation = Vector3(-PI / 2, 0, 0); g_arrow.scale = Vector3.ONE * 3.4; c_arrow = _part("Pfeil", gates[0].p + Vector3.UP * 3); _gate_to(0); g_node.visible = false; c_arrow.visible = false
func _gate_to(i: int) -> void:
	gi = i; var g := gates[i]; g_node.position = g.p; g_node.rotation.y = atan2(-g.d.x, -g.d.z); (g_node.get_node("S-1") as Node3D).position.x = -g.w; (g_node.get_node("S1") as Node3D).position.x = g.w
func hud_line() -> String:
	if k_on: return "LAUFKATZE   Container %d/3   %s" % [loads, "Absetzen: leuchtender Rahmen" if k_load >= 0 else ("Auf einen Container absenken" if loads < 3 else "Alles gelöscht!")]
	if rider < 0: return ""
	if race_t < 0: return "Start: grüne Bojen vor dem Bug" + ("  ·  Bestzeit %s" % _sec(race_best) if race_best > 0 else "")
	return "BOJE %d/%d   %s" % [gi, gates.size() - 1, _sec(race_t)]
static func _sec(t: float) -> String: return ("%d:%04.1f" % [int(t) / 60, fmod(t, 60.0)]).replace(".", ",")
func _race_end(t: String) -> void:
	if race_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	race_t = -1.0
	if g_node: _gate_to(0)
func _race(dt: float) -> void:
	g_node.visible = rider >= 0; c_arrow.visible = rider >= 0
	if rider < 0: return
	if race_t >= 0: race_t += dt
	var c := tugs[rider]; var g := gates[gi]; var e: Vector3 = c.p - g.p; var s := e.dot(g.d); var o: float = c.get("gs", 0.0); c.gs = s; var side := absf(e.dot(g.d.cross(Vector3.UP)))
	for k: String in ["S-1", "S1"]: (g_node.get_node(k) as Node3D).position.y = wave(g.p, wtime) * 1.5
	c_arrow.position = c.p + Vector3.UP * 5.6; var to: Vector3 = g.p - c.p; to.y = 0; to = to.normalized() if to.length() > .1 else g.d; c_arrow.basis = Basis(to.cross(Vector3.UP).normalized(), to, to.cross(Vector3.UP).normalized().cross(to)).orthonormalized().scaled(Vector3.ONE * 1.5); g_arrow.position.y = 3.4 + sin(game.clock * 4.0) * .2
	if o < 0 and s >= 0 and s < 4.0 and side < g.w + 1.4:
		if gi == 0: race_t = 0.0; game.hud.msg("LEINEN LOS!", Color(.5, 1, .7)); Sfx.play("tute", -4)
		else: Sfx.play("glocke", -3, 1.0 + gi * .02)
		if gi == gates.size() - 1:
			var t := race_t; race_t = -1.0; var best := race_best <= 0 or t < race_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Bojenrunde", 5000 if t < RACE_GOAL else 2000, true)
			if best: race_best = t; game.extra.race = t; game._save()
			if t < RACE_GOAL: game.done("race")
			_gate_to(0); c.gs = 0.0; return
		_gate_to(gi + 1); g = gates[gi]; c.gs = (c.p - g.p).dot(g.d)

# ================================================================ Laufkatze: fahren, senken, Container packen und absetzen
var k_on := false
var k_z := 0.0
var k_y := 0.0
var k_v := Vector2.ZERO        ## Fahrt entlang des Auslegers, Hub
var k_sw := 0.0
var k_swv := 0.0
var k_load := -1
var k_idle := 99.0
var loads := 0
var k_cat: MeshInstance3D
var k_spr: MeshInstance3D
var k_ropes: Array[MeshInstance3D] = []
var k_box: Array[Dictionary] = []
var k_goal: Array[Dictionary] = []
var k_frame: Node3D
var k_lit := Vector3.ZERO
func _crane() -> void:
	var d: Dictionary = data.crane; k_cat = _part("Katze", Vector3(d.x, KRAN, 0)); k_spr = _part("Spreader", Vector3(d.x, 3, 0)); var rm := _imat("", Color(.05, .05, .055), .7, .2)
	for i in 4: var m := MeshInstance3D.new(); var c := CylinderMesh.new(); c.top_radius = .025; c.bottom_radius = .025; c.height = 1.0; c.radial_segments = 5; c.rings = 0; c.material = rm; m.mesh = c; add_child(m); _lit(m, Vector3(d.x, 14, 0)); k_ropes.append(m)
	for q: Dictionary in data.last: k_box.append({n = _part("Last_" + q.c.substr(1), Vector3(d.x, 2.0, q.z)), z = float(q.z), y = float(q.y), done = false})
	for q: Array in data.ziel: k_goal.append({z = float(q[0]), y = float(q[1]), done = false})
	for b in k_box:   # stehende Container sind fest
		var s := StaticBody3D.new(); s.collision_layer = 1; s.set_meta("surf", "metal"); var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(6.1, 2.6, 2.46); cs.shape = bx; s.add_child(cs); add_child(s); b.body = s
	k_frame = Node3D.new(); add_child(k_frame); var gm := _imat("", Color(.1, .1, .1), .4, 0); gm.set_shader_parameter("glow", Vector3(.5, 2.9, 1.0))
	for q: Array in [[6.4, .12, 0, 1.3], [6.4, .12, 0, -1.3], [.12, 2.7, 3.2, 0], [.12, 2.7, -3.2, 0]]: var m := MeshInstance3D.new(); var b := BoxMesh.new(); b.size = Vector3(q[0], .08, q[1]); b.material = gm; m.mesh = b; m.position = Vector3(q[2], .06, q[3]); k_frame.add_child(m)
	var ar := _part("Pfeil", Vector3(d.x, 4, 0), k_frame); ar.rotation.x = PI; ar.position.y = 4.2; ar.scale = Vector3.ONE * 3.0; ar.name = "Pfeil"; _crane_reset()
func _crane_reset() -> void:
	k_z = data.crane.home[0]; k_y = data.crane.home[1]; k_v = Vector2.ZERO; k_sw = 0.0; k_swv = 0.0; k_load = -1; loads = 0; k_idle = 99.0
	for i in k_box.size(): var b := k_box[i]; b.done = false; b.z = float(data.last[i].z); b.y = float(data.last[i].y); _box_pose(b)
	for q in k_goal: q.done = false
	k_frame.visible = false; _crane_pose()
func _box_pose(b: Dictionary, held := false) -> void:
	b.n.position = Vector3(data.crane.x, b.y, b.z); b.body.position = b.n.position + Vector3.UP * 1.3; b.body.collision_layer = 0 if held else 1
	if not held: _lit(b.n, b.n.position + Vector3.UP * 2.8)
func _crane_pose() -> void:
	var x: float = data.crane.x; k_cat.position = Vector3(x, KRAN - .16, k_z); var sz := k_z + sin(k_sw) * minf(KRAN - k_y, 8.0) * .35; k_spr.position = Vector3(x, k_y, sz); k_spr.rotation.x = k_sw * .4
	for i in 4:
		var o := Vector3([-1.5, 1.5][i % 2], 0, [-.8, .8][i / 2]); var a := Vector3(x, KRAN, k_z) + o * Vector3(.9, 0, 1); var b := k_spr.position + o + Vector3.UP * .5; var v := a - b; k_ropes[i].transform = Transform3D(Basis(Vector3.RIGHT, v.normalized(), Vector3.RIGHT.cross(v.normalized())).orthonormalized() * Basis.from_scale(Vector3(1, v.length(), 1)), (a + b) * .5)
	if k_spr.position.distance_to(k_lit) > 1.2: k_lit = k_spr.position; _lit(k_spr, k_lit + Vector3.UP * .8); _lit(k_cat, k_cat.position + Vector3.UP * 1.6)
	if k_load >= 0: var b := k_box[k_load]; b.y = k_y - 2.86; b.z = sz; _box_pose(b, true); b.n.rotation.x = k_sw * .4
func _crane_off() -> void:
	k_on = false; k_idle = 0.0; k_frame.visible = false
	if k_load >= 0: var b := k_box[k_load]; b.z = float(data.last[k_load].z); b.y = float(data.last[k_load].y); b.n.rotation.x = 0; _box_pose(b); k_load = -1
func _kran(dt: float) -> void:
	var x: float = data.crane.x
	if k_on and (sk == null or sk.st != Skater.S.RIDE): _crane_off()
	if not k_on:
		k_idle += dt
		if k_idle > 10.0 and k_idle < 90.0 and (sk == null or sk.position.distance_to(k_spr.position) > 14.0): k_z = data.crane.home[0]; k_y = data.crane.home[1]; k_v = Vector2.ZERO; k_idle = 99.0; _crane_pose()
		if sk and sk.active and c_cool <= 0 and rider < 0 and sk.st in [Skater.S.GROUND, Skater.S.AIR, Skater.S.GRIND] and absf(sk.position.x - x) < 2.9 and absf(sk.position.z - k_spr.position.z) < 1.5 and absf(sk.position.y - k_y) < 1.0: k_on = true; sk.board_ride(); Sfx.play("klonk", -2); k_idle = 0.0
		if absf(k_sw) > .002 or absf(k_swv) > .002: k_swv += (-k_sw * 9.0 - k_swv * .8) * dt; k_sw += k_swv * dt; _crane_pose()
		return
	var dx: float = sk.inp.dir.x; var dy: float = sk.inp.dir.y; var tz := -dx * 9.0; var ty := -dy * 5.5; var old := k_v
	k_v.x = move_toward(k_v.x, tz, dt * 9.0); k_v.y = move_toward(k_v.y, ty, dt * 16.0); var low := 2.86 if k_load >= 0 else .30
	# Boden unter Traverse oder Last, Hindernisse voraus
	var z1 := k_z + k_v.x * dt
	if absf(k_v.x) > .05:
		var s := signf(k_v.x); var blocked := false
		for yy: float in ([k_y + .1, k_y - .25] if k_load < 0 else [k_y + .1, k_y - .6, k_y - 1.7, k_y - 2.75]):
			for ox: float in [-2.9, 0.0, 2.9]:
				if _cray(Vector3(x + ox, yy, k_z), Vector3(x + ox, yy, z1 + s * 1.45)): blocked = true
		if blocked: k_v.x = 0.0; z1 = k_z; if absf(old.x) > 1.5: Sfx.play("rumms", -8)
	k_z = clampf(z1, data.crane.z0, data.crane.z1)
	if k_z != z1: k_v.x = 0.0
	var fl := -9.0 if over_dock(Vector3(x, 0, k_z)) else WY - .2
	for ox: float in [-2.9, 0.0, 2.9]:
		for oz: float in [-1.1, 1.1]: var h := _cray(Vector3(x + ox, k_y + .1, k_z + oz), Vector3(x + ox, k_y - 40.0, k_z + oz)); if h: fl = maxf(fl, h.position.y)
	var y1 := k_y + k_v.y * dt; var top: float = KRAN - 2.6
	if y1 < fl + low: y1 = maxf(fl + low, minf(k_y, fl + low + .6)) if k_y >= fl + low else k_y + minf(fl + low - k_y, 4.0 * dt); k_v.y = maxf(k_v.y, 0.0)
	k_y = minf(y1, top); k_swv += (-k_sw * 9.0 - k_swv * 1.3 - (k_v.x - old.x) / dt * .055) * dt; k_sw = clampf(k_sw + k_swv * dt, -.35, .35)
	if k_load < 0:
		for i in k_box.size():
			var b := k_box[i]
			if not b.done and absf(b.z - k_z) < .7 and absf(k_y - (b.y + 2.6 + .30)) < .16 and k_v.y <= 0.0: k_load = i; k_z = b.z; k_v = Vector2.ZERO; Sfx.play("klonk"); game.hud.msg("CONTAINER AM HAKEN", Color(.6, 1, .7)); game.cam.shake = .4
	else:
		for q in k_goal:
			if q.done or absf(q.z - k_z) > .8 or k_y - 2.86 > q.y + .10: continue
			var b := k_box[k_load]; q.done = true; b.done = true; b.y = q.y; b.z = q.z; b.n.rotation.x = 0; _box_pose(b); k_load = -1; loads += 1; k_y += .1; Sfx.play("klonk"); Sfx.play("goal", -4); game.combo.add("Container gelöscht", 1500, true); game.hud.msg("ABGESETZT  %d/3" % loads, Color(1, .85, .3)); game.fx.ring(b.n.position + Vector3.UP * .1, Color(.5, 1, .6), 3.0)
			if loads == 3: game.done("last")
			break
	k_frame.visible = false
	if k_load >= 0:
		for q in k_goal:
			if not q.done: k_frame.visible = true; k_frame.position = Vector3(x, q.y, q.z); k_frame.get_node("Pfeil").position.y = 4.4 + sin(wtime * 4.0) * .3; break
	elif loads < 3:
		for b in k_box:
			if not b.done: k_frame.visible = true; k_frame.position = Vector3(x, b.y + 2.62, b.z); break
	_crane_pose()

# ================================================================ Möwen: sitzen herum, fliegen auf, wenn man zu nah kommt
var gulls: Array[Dictionary] = []
var gulls_n := 0
func _gulls() -> void:
	var i := 0
	for q: Array in data.moewen:
		var n := Node3D.new(); add_child(n); var p := Vector3(q[0], q[1] + .13, q[2]); n.position = p; n.rotation.y = i * 2.4; _part("Moewe", p + Vector3.UP * .6, n); var w := [_part("MoeweFl", p + Vector3.UP * .6, n), _part("MoeweFl", p + Vector3.UP * .6, n)]; w[1].scale.x = -1; n.scale = Vector3.ONE * 1.35; gulls.append({n = n, w = w, home = p, st = 0, t = i * .37, c = Vector3(p.x * .6, 0, p.z * .6), r = 14.0 + (i * 5) % 17, h = 17.0 + (i * 7) % 12, s = 1.0 if i % 2 else -1.0}); i += 1
	for k in 7: var g := {}; var n := Node3D.new(); add_child(n); _part("Moewe", Vector3(0, 12, 0), n); var w := [_part("MoeweFl", Vector3(0, 12, 0), n), _part("MoeweFl", Vector3(0, 12, 0), n)]; w[1].scale.x = -1; n.scale = Vector3.ONE * 1.5; gulls.append({n = n, w = w, home = Vector3(0, -99, 0), st = 2, t = k * 3.1, c = Vector3([-30, 10, 51, -50, 30, 0, -10][k], 0, [30, -10, 41, -30, 40, 50, 0][k]), r = 12.0 + k * 3.0, h = 14.0 + k * 3.2, s = 1.0 if k % 2 else -1.0})
func _scare() -> void:   # die Hupe scheucht alles in der Nähe auf (zählt nicht fürs Ziel)
	for g in gulls:
		if g.st == 0 and g.n.position.distance_to(sk.position) < 22.0: g.st = 1; g.t = 0.0
func _fly(dt: float) -> void:
	for g in gulls:
		g.t += dt; var n: Node3D = g.n
		if g.st == 0:
			for i in 2: g.w[i].rotation.z = [1.15, -1.15][i]
			if sk and sk.active and n.position.distance_squared_to(sk.position) < 7.5:
				g.st = 1; g.t = 0.0; gulls_n += 1; Sfx.play("moewe", -2, randf_range(.9, 1.15)); game.combo.add("Möwenschreck", 150, true)
				if gulls_n >= GULL_GOAL: game.done("moewen")
				elif gulls_n % 4 == 0: game.hud.msg("MÖWEN %d/%d" % [gulls_n, GULL_GOAL], Color(.8, .92, 1))
			continue
		var a: float = g.s * wtime * (6.5 / g.r) + g.r; var tgt := Vector3(g.c.x + cos(a) * g.r, g.h + sin(wtime * .4 + g.r) * 1.6, g.c.z + sin(a) * g.r)
		var o := n.position; var k := 1.0 if g.st == 2 else smoothstep(0.0, 5.0, g.t); n.position = o.lerp(tgt, 1.0 - exp(-dt * (.5 + 5.0 * k))) if g.st == 1 else tgt; var v := n.position - o
		if v.length() > .001 and absf(v.normalized().y) < .98: n.look_at(n.position + v, Vector3.UP); n.rotate_object_local(Vector3.BACK, -g.s * .25 * k)
		var fl := sin(wtime * (15.0 if g.t < 3 and g.st == 1 else 5.5) + g.r) * (.8 if g.t < 3 and g.st == 1 else (.42 if fmod(wtime + g.r, 7.0) < 3.0 else .08)); g.w[0].rotation.z = -fl - .08; g.w[1].rotation.z = fl + .08
		if g.st == 1 and g.t > 45.0 and sk and sk.position.distance_to(g.home) > 25.0: g.st = 0; n.position = g.home

# ================================================================ Leuchtfeuer und Radar
var beam: Node3D
var radar: MeshInstance3D
func _beam() -> void:
	radar = _part("Radar", Vector3(-54.6, 22, 29)); radar.position = Vector3(-54.6, 21.7, 29); beam = Node3D.new(); beam.position = Vector3(51, 22, 41); add_child(beam); var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for s: float in [-1, 1]:
		for a: float in [0.0, PI / 2]:
			var u := Vector3(0, cos(a), sin(a)); var p := [Vector3(s * .6, 0, 0) + u * .35, Vector3(s * .6, 0, 0) - u * .35, Vector3(s * 34, -1.5, 0) - u * 2.8, Vector3(s * 34, -1.5, 0) + u * 2.8]; var c := [Color(1, .95, .8, .20), Color(1, .95, .8, .20), Color(1, .95, .8, 0), Color(1, .95, .8, 0)]; var uv := [0.0, 1.0, 1.0, 0.0]
			for i: int in [0, 1, 2, 0, 2, 3]: st.set_color(c[i]); st.set_uv(Vector2(0, uv[i])); st.add_vertex(p[i])
	var m := MeshInstance3D.new(); m.mesh = st.commit(); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.blend_mode = BaseMaterial3D.BLEND_MODE_ADD; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.cull_mode = BaseMaterial3D.CULL_DISABLED; sm.vertex_color_use_as_albedo = true; m.material_override = sm; beam.add_child(m)
	var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 7; beam.add_child(h); h.set_instance_shader_parameter("col", Color(1, .9, .65, .4))

# ================================================================ Ablauf
func _physics_process(dt: float) -> void:
	super._physics_process(dt); wtime += dt; _sail(dt); _race(dt); _kran(dt)
	if sk == null: return
	wet = maxf(0, wet - dt); var p := sk.position
	if wet <= 0 and sk.st != Skater.S.RIDE and p.y < WY + .1 and p.y > WY - 1.5 and not over_dock(p) and not in_cellar(p) and not (p.z < -17.0 and p.x < 3.0): wet = 1.2; splash(p); game.hud.msg("PLATSCH! ZURÜCK AN LAND", Color(.6, .88, 1))

func _process(dt: float) -> void:
	super._process(dt); var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO; wmat.set_shader_parameter("t", wtime); _fly(dt); radar.rotation.y += dt * 1.9; beam.rotation.y += dt * .5
	for v in vents:
		if v.has("arrow"): v.arrow.position.y = 1.25 + absf(sin(wtime * 2.6)) * .35; v.arrow.rotation.y = wtime * 1.6
	c_lit -= dt
	if c_lit < 0 and rider >= 0: c_lit = .2; _lit(tugs[rider].n, tugs[rider].p + Vector3.UP * 3.2)
	var t := tugs[0]; var sp: float = t.v.length(); wake.emitting = sp > 1.2; wake.position = Vector3(t.p.x, WY + .06, t.p.z) - _face(t) * 4.2; wake.rotation.y = t.a
	var inner := in_cellar(cp) or in_hold(cp)
	for z: String in zones:
		var on := true
		match z:
			"Yard", "Turm", "Ost": on = not inner
			"Aufbau": on = not in_cellar(cp)
		for m: MeshInstance3D in zones[z]: m.visible = on

var g_rail: Rail
var g_len := 0.0
var g_prev := 0.0
func check(g: Node) -> void:
	if race_best <= 0 and g.extra.has("race"): race_best = float(g.extra.race)
	if sk.st == Skater.S.GRIND:
		if sk.rail != g_rail: g_rail = sk.rail; g_len = 0.0; g_prev = sk.rail_d
		var d := absf(sk.rail_d - g_prev); g_prev = sk.rail_d
		if d < 2.0: g_len += d
		if g_rail.name == "Leuchtturmspirale" and g_len > 60.0: g.done("spirale")
	else: g_rail = null

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0; var t := tugs[0]; var sp: float = t.v.length()
	Sfx.loop("schlepper", (.8 if rider >= 0 else clampf(1.0 - c.distance_to(t.p) / 14.0, 0, 1) * .35) * q, .8 + sp / 22.0); Sfx.loop("kran", clampf(k_v.length() / 5.0, 0, 1) * (.7 if k_on else 0.0) * q, .85 + k_v.length() * .03)
	var wd := maxf(absf(c.y - WY) - 2.0, 0.0) + maxf(18.0 - c.z, 0.0) * (0.0 if c.x > 22.0 else 1.0); Sfx.loop("wellen", clampf(1.0 - wd / 16.0, 0, 1) * .5 * q * outside(c)); Sfx.loop("moewen", (.28 + .2 * clampf(c.y / 20.0, 0, 1)) * q * outside(c))

## Hafenbecken statt offenes Meer: Kaimauer, Speicher und Kräne am Gegenufer, dahinter Wald und Hügel
func _horizon() -> void:
	var r := RandomNumberGenerator.new(); r.seed = 7; var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var hz := Vector3(.62, .70, .78); var c0 := Vector3(0, 0, 6); var pal := [Color(.55, .26, .19), Color(.62, .34, .24), Color(.48, .24, .20), Color(.70, .62, .50), Color(.72, .74, .74), Color(.40, .46, .52)]; var bunt := [Color(.62, .16, .12, .5), Color(.12, .30, .55, .5), Color(.80, .45, .10, .5), Color(.14, .42, .32, .5), Color(.75, .75, .72, .5)]
	var n := 120; var RX := 172.0; var RZ := 164.0
	for i in n:   # Kaimauer und Uferstraße
		var a := TAU * (i + .5) / n; var p := c0 + Vector3(cos(a) * (RX + 45), -5, sin(a) * (RZ + 45)); Umland.box(st, p, Vector3(90, 6.6, TAU * (RX + 90) / n + 2), -a, Color(.40, .39, .37, 0))
	var a := 0.0
	while a < TAU:
		var w := r.randf_range(13, 32); var da := w / RX; var m := a + da * .5; var k := r.randf(); var ra := r.randf_range(14, 24)
		var at := func(o: float) -> Vector3: return c0 + Vector3(cos(m) * (RX + o), 1.6, sin(m) * (RZ + o))
		if k < .60:   # Speicherhäuser
			var c: Color = pal[r.randi() % 6] * r.randf_range(.85, 1.1); c.a = 1.0; Umland.box(st, at.call(ra), Vector3(16, r.randf_range(9, 22), w), -m, c, 0.0 if r.randf() < .4 else r.randf_range(3, 6))
			if r.randf() < .3: Umland.box(st, at.call(ra + 16), Vector3(4, r.randf_range(30, 46), 4), -m, Color(.55, .30, .24, 0))
		elif k < .85:   # Containerstapel
			for j in r.randi_range(3, 6): Umland.box(st, at.call(r.randf_range(8, 26)) + Vector3.UP * 2.6 * r.randi_range(0, 3), Vector3(2.5, 2.6, 12.2), -m + (0.0 if r.randf() < .7 else PI / 2), bunt[r.randi() % 5])
			Umland.box(st, at.call(16), Vector3(2.5, 5.2, 12.2), -m, bunt[r.randi() % 5])
		else:   # Containerbrücke
			var kc := Color(.16, .33, .55, 0) if r.randf() < .6 else Color(.75, .30, .12, 0); var u := Vector3(-sin(m), 0, cos(m)); var o := Vector3(cos(m), 0, sin(m)); var q: Vector3 = at.call(8)
			for s: float in [-8.0, 8.0]:
				for v: float in [0.0, 14.0]: Umland.box(st, q + u * s + o * v, Vector3(1.3, 32, 1.3), -m, kc)
				Umland.box(st, q + u * s + o * 2.0 + Vector3.UP * 32, Vector3(58, 1.9, 1.5), -m, kc)
			Umland.box(st, q + o * 7.0 + Vector3.UP * 32, Vector3(3, 2, 17), -m, kc); Umland.box(st, q + o * 14.0 + Vector3.UP * 32, Vector3(1.4, 15, 1.4), -m, kc)
		a += da + r.randf_range(.012, .05)
	add_child(Umland.houses(st, hz, 0.0, 520.0, grime)); add_child(Umland.forest(c0, RX + 62, RZ + 62, 26, 190, Vector3(.85, .95, .85), hz, 430, .04, 4)); add_child(Umland.forest(c0 - Vector3.UP * 3.0, 460, 440, 70, 560, Vector3(.6, .75, .8), hz, 330, .08, 6))
