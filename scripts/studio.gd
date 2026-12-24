class_name Studio
extends Level
## Level 6: Filmstudio „Nebelglanz“ – Mondhalle mit wenig Schwerkraft, Monsterhalle mit Riesenfrosch, Westernstadt, Stuntplatz, Fundus, Wasserturm.
## Selbst fahren: Stuntauto, Kamerakran, Studio-Express. Sechs Zünder lösen Spezialeffekte aus.

const P := "res://assets/studio/"
## Material: [Relief, Rauheit, Schmutz]
const TEX2 := {"mond": [1, 1, .1], "sterne": [.4, 1, .05], "wueste": [1, 1, .15], "fels": [1, 1, .1], "frosch": [1, .8, .05], "bauch": [1, .9, .05], "zunge": [1, .7, .05], "haus1": [.8, 1, .1], "haus2": [.8, 1, .1], "haus3": [.8, 1, .1], "stadt1": [.6, 1, .1], "stadt2": [.6, 1, .1], "stadt3": [.6, 1, .1], "strasse2": [1, .95, .3], "samt": [1, 1, .05], "rteppich": [1, 1, .15], "folie": [1, .8, .05], "brett": [1, .95, .15], "brettr": [.9, .9, .15], "brettg": [.9, .9, .15], "brettb": [.9, .9, .15], "brettw": [.9, .9, .15], "sperr": [.8, 1, .2], "backstein": [1, 1, .2], "ltweiss": [1, 1, .22], "tiles": [1, .7, .25], "vorfeld": [1, .95, .3], "hboden": [1, .85, .3], "wellblech": [1, .8, .2], "alu": [.9, .7, .15], "fblau": [.8, .75, .12], "frot": [.8, .75, .12], "schiene": [.8, .75, .12], "fgrau": [.9, .85, .2], "orange": [.7, .7, .1], "zebra": [.8, .9, .25], "schwarz": [.6, .9, .1], "stahl": [.6, .7, .1], "weissm": [.6, .8, .12], "steg": [1, .85, .2], "gelb": [.6, .8, .12], "tread": [1, .7, .25]}
const TINT2 := {"vorfeld": Vector3(.80, .76, .74), "ltweiss": Vector3(1.25, 1.16, 1.02), "hboden": Vector3(1.1, 1.08, 1.05), "stahl": Vector3(1.1, 1.1, 1.1), "brett": Vector3(1.1, 1.0, .9), "backstein": Vector3(1.15, 1.05, 1.0), "strasse2": Vector3(.9, .9, .95), "steg": Vector3(1.15, 1.05, .95), "schwarz": Vector3(1, 1, 1), "gelb": Vector3(1, 1, 1), "tiles": Vector3(1, 1, 1)}
const RACE_GOAL := 28.0
const JUMP_GOAL := 18.0
const SHOOT_TIME := 25.0
const FROG := Vector3(30, 0, -42.6)
const LOWG := .45              ## Schwerkraft in der Mondhalle

var fenv: Environment
func title() -> String: return "Nebelglanz"
func over_word() -> String: return "UND... SCHNITT!"
func subtitle() -> String: return "Das Filmstudio: Stuntauto, Kamerakran, Riesenfrosch und wenig Schwerkraft"
func word() -> String: return "ACTION"
func floors() -> Dictionary: return {fundus = "FUNDUS", hof = "STUDIOGELÄNDE", halle = "FILMHALLEN", galerie = "GALERIEN", dach = "DÄCHER", turm = "WASSERTURM"}
func short_floors() -> Array: return ["Fundus", "Gelände", "Hallen", "Galerien", "Dächer", "Turm"]
func album() -> Array: return [["rolle", "Filmrollen"], ["mops", "Goldmöpse"], ["popcorn", "Popcorntüten"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Zwölf Uhr Mittags", "studio_1"], ["Mondsüchtig", "studio_2"], ["Quakor!", "studio_3"], ["Abspann", "studio_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 50.000 Punkte", sc = 50000}, {id = "s2", text = "Pro-Score: 200.000 Punkte", sc = 200000}, {id = "s3", text = "Sick Score: 500.000 Punkte", sc = 500000},
		{id = "letters", text = "A-C-T-I-O-N: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 6 Ebenen in einem Run"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "race", text = "Stuntauto: Rundkurs unter %d s" % int(RACE_GOAL)}, {id = "weit", text = "Stuntauto: 18 m weit durch den Feuerring"}, {id = "kran", text = "Kamerakran: 5 Klappen in 25 s"}, {id = "bahn", text = "Studio-Express: freihändig durch den Looping"},
		{id = "fx", text = "Löse alle 6 Spezialeffekte aus"}, {id = "pappen", text = "Fahr 15 Pappkameraden um"}, {id = "rollen", text = "Finde alle 8 Filmrollen", kind = "rolle"}, {id = "moepse", text = "Finde alle 6 Goldmöpse", kind = "mops"},
		{id = "popcorn", text = "Finde alle 18 Popcorntüten", kind = "popcorn"}, {id = "secrets", text = "Entdecke alle 10 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle 28 Gaps", kind = "gap"}]
func gap_goals() -> Dictionary: return {}
func sun_dir() -> Vector3: return Vector3(-.80, .345, .49).normalized()

func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 5.0); g.call("sun_dir", sun_dir()); g.call("sun_col", SUNC); g.call("gate_glow", 0.0)
	for k: Array in [["hall", "monster"], ["yard", "hof"], ["cellar", "fundus"], ["roof", "mond"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", _sky_yaw()); m.set_shader_parameter("gain", 1.15); m.set_shader_parameter("lift", 0.0); e.fog_light_energy = .42; fenv = e
const SUNC := Vector3(1.25, .74, .50)
func _sky_yaw() -> float: var s := sun_dir(); return float(data.sun_u) - (atan2(s.z, s.x) / TAU + .5)

func in_cellar(p: Vector3) -> bool: return p.y < -.35 and p.x > -10.2 and p.x < 46.2 and p.z > -46.2 and p.z < -5.8
func in_mond(p: Vector3) -> bool: return p.x > -56.1 and p.x < -13.9 and p.z > -50.1 and p.z < -17.9 and p.y > -3.2 and p.y < 15.75
func in_monster(p: Vector3) -> bool: return p.x > -2.1 and p.x < 42.1 and p.z > -50.1 and p.z < -17.9 and p.y > -.35 and p.y < 15.75
func in_haus(p: Vector3) -> bool: return p.x > -42.0 and p.x < -32.0 and p.z > -7.0 and p.z < 2.0 and p.y < 6.4 or p.x > -45.0 and p.x < -32.0 and p.z > 18.0 and p.z < 28.0 and p.y < 10.9 - absf(p.x + 38.5) * .49
func outside(p: Vector3) -> float: return 0.0 if in_cellar(p) or in_mond(p) or in_monster(p) else (.45 if in_haus(p) else 1.0)
func grav(p: Vector3) -> float: return LOWG if in_mond(p) else 1.0
func on_roof(_p: Vector3) -> bool: return false
func probe_at(p: Vector3) -> Vector3: return p
func floor_of(p: Vector3) -> String:
	if p.y > 24.0 and Vector2(p.x - 53.0, p.z + 36.0).length() < 9.0: return "turm"
	if in_mond(p): return "galerie" if p.y > 7.4 else "halle"
	if in_monster(p): return "galerie" if p.y > 7.4 else "halle"
	if p.y < -.9 and p.x > -24.0: return "fundus"
	if p.y > 15.2 and p.z < -17.0: return "dach"
	return "hof"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 6
var tipp := {}
func floor_entered(g: Node, f: String) -> void:
	var t: Array = {hof = ["Tipp: Stuntauto · Kamerakran · Express am Bahnhof", 1], fundus = ["Tipp: Hinter der Tür im Nordosten liegt das Filmarchiv", 1], dach = ["Tipp: Roter Zünder oben am Canyon – aber dann nichts wie weg", 1]}.get(f, [])
	if t and ride == "" and not tipp.has(f): tipp[f] = 1; g.hud.msg(t[0], Color(1, .9, .6))
func floor_stay(_g: Node, _f: String) -> void: pass
func eye(cp: Vector3) -> Array:
	var k := outside(cp)
	if fenv: fenv.fog_light_color = Color(.72, .50, .66) if k > .3 else Color(.16, .15, .20)
	return [lerpf(1.35 if in_cellar(cp) else (1.12 if in_mond(cp) else 1.06), 1.12, clampf(k * 1.4, 0, 1)), lerpf(.005, .0016, k), 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_cellar(cp) else 0.0; var m := 1.0 if in_mond(cp) else 0.0; var f := 1.0 if in_monster(cp) else 0.0; return {amb_cellar = c * .8, amb_mond = m * .9, amb_monster = f * .9, amb_hof = (1.0 - maxf(c, maxf(m, f))) * .85}
func title_cam(t: float) -> Array: var a := t * .05 + 2.2; return [Vector3(2 + sin(a) * 50, 21.0 - cos(a) * 3.6, 14 + cos(a) * 40), Vector3(-2 + sin(a + 2.7) * 14, 6.0, -2 + cos(a + 2.5) * 8)]
func bounds(_p: Vector3) -> Array: return [Vector2(-61.7, -51.7), Vector2(61.7, 59.7)]
func lost(p: Vector3) -> bool: return not (sk and sk.st == Skater.S.RIDE) and (p.y < -12.0 or p.y > 140.0)
func guides() -> Array: return _guides
func halfpipes() -> Array: return _pipes
func wood_lips() -> Array: return ["Scheunen-Halfpipe", "Studio-Quarter", "Horizont-Quarter", "Kulissen-Spine"]
func warm_pos() -> Vector3: return Vector3(8, 1.4, 20)
var _guides := []
var _pipes := []

func _ready() -> void:
	load_data(P); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); _horizon(); track = Track.new(); track.setup(data.track); _coaster_rail(); _items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _lift(); lift_parts[-1].visible = false; lift_parts[-2].visible = false
	_lights(); _cones(); _train(); _car(); _crane(); _frog(); _fuses(); _bank(); _rocket(); _barrels(); _rain(); _boulder(); _shark(); _extras(); _tafel()
	for q: Dictionary in data.halfpipes: _pipes.append([Vector3(q.c[0], q.c[1], q.c[2]), Vector2(q.h[0], q.h[1]), float(q.top)])
	for q: Dictionary in data.guides: _guides.append([Vector3(q.p[0][0], q.p[0][1], q.p[0][2]), Vector2(q.p[1][0], q.p[1][1]), Vector3(q.d[0], q.d[1], q.d[2]), float(q.w)])
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func open_gate() -> bool: return false
func reset_extra() -> void:
	lift_i = 1; lift_y = stops[1]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose(); ride = ""; _race_end(""); _car_home(); _crane_home(); td = float(data.track.dock) * track.ds; tv = 0.0; docked = true; t_wait = 8.0; _place_train(); pap_n = 0
	for p in pap: _stand(p)
	for z in fuse: z.t = 0.0; z.on = false; z.wait = 0.0
	_bank_home(); _rocket_home(); _barrels_home(); _rock_home(); rain_t = 0.0

func tex(n: String, k: String) -> Texture2D:
	var f := "%stex/%s_%s.jpg" % [P, n, k]; return load(f if ResourceLoader.exists(f) else "res://assets/tex/%s_%s.jpg" % [n, k])

var zones := {}
var pzones := {}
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
				elif n.begins_with("neon_"): m.set_shader_parameter("emit", Vector3(3.2, 2.5, 1.5)); m.set_shader_parameter("flick", 0.0)
				else:
					var c: Array = TEX2.get(n, TEX.get(n, [1, 1, .35])); m.set_shader_parameter("albedo_tex", tex(n, "c")); m.set_shader_parameter("normal_tex", tex(n, "n")); m.set_shader_parameter("rough_tex", tex(n, "r"))
					m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT2.get(n, TINT.get(n, Vector3.ONE))); m.set_shader_parameter("metal", .2 if n in ["steel", "stahl", "alu", "folie"] else 0.0)
				m.set_shader_parameter("light_tex", li[g]); m.set_shader_parameter("sun_tex", su[g])
			mi.set_surface_override_material(i, memo[key])
	var info: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(P + "props.json")); var psh: Shader = load("res://shaders/prop.gdshader"); var ksh: Shader = load("res://shaders/karte.gdshader")
	for mi: MeshInstance3D in _meshes($Props):
		pzones[String(mi.name)] = mi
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

var walls: Array[StaticBody3D] = []
func _borders() -> void:
	for q: Array in data.borders:
		var b := StaticBody3D.new(); b.set_meta("surf", "wall"); b.collision_layer = 2; var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(q[3], q[4], q[5]); cs.shape = bx; b.add_child(cs); b.position = Vector3(q[0], q[1], q[2]); add_child(b); walls.append(b)

var coaster: Rail
func _coaster_rail() -> void:
	for r in rails:
		if r.name != "Achterbahn": continue
		for d: Dictionary in data.rails:
			if d.name == "Achterbahn":
				for u: Array in d.ups: r.ups.append(Vector3(u[0], u[1], u[2]))
		var k := r.length / track.pts.size(); r.lift = Vector2(data.track.lift[0], data.track.lift[1]) * k; r.loop = Vector2(data.track.loop[0], data.track.loop[1]) * k; coaster = r

func _item_material(o: BaseMaterial3D) -> ShaderMaterial:
	var x := super._item_material(o); var n := o.resource_name
	if n.begins_with("T_"): x.set_shader_parameter("albedo_tex", tex(n.substr(2), "c")); x.set_shader_parameter("tint", Color(1.1, 1.1, 1.1)); x.set_shader_parameter("rough", .5)
	if n == "Birne": x.set_shader_parameter("glow", Vector3(3.4, 2.4, 1.2))
	if n == "Fensterlicht": x.set_shader_parameter("glow", Vector3(1.9, 1.2, .5))
	if n == "LichtG": x.set_shader_parameter("glow", Vector3(.4, 2.8, .8))
	if n == "LichtP": x.set_shader_parameter("glow", Vector3(2.8, 1.1, .2))
	return x

func _part(mesh: String, at: Vector3, parent: Node = self) -> MeshInstance3D:
	var m := MeshInstance3D.new(); m.mesh = item_mesh[mesh]; parent.add_child(m); _lit(m, at); m.set_instance_shader_parameter("isun", 1.0 if outside(at) > .6 else 0.0); return m
func _cray(a: Vector3, b: Vector3, mask := 5) -> Dictionary: var q := PhysicsRayQueryParameters3D.create(a, b, mask); q.hit_back_faces = false; return get_world_3d().direct_space_state.intersect_ray(q)
func _above(p: Vector3) -> float: var h := _cray(p + Vector3.UP * .3, p + Vector3.DOWN * 90.0); return p.y - h.position.y if h else p.y
static func _sec(t: float) -> String: return ("%d:%04.1f" % [int(t) / 60, fmod(t, 60.0)]).replace(".", ",")
static func _turn(v: float, dt: float) -> float: return 1.0 - exp(-dt * v)
func _face(a: float) -> Vector3: return Vector3(sin(a), 0, cos(a))

# ================================================================ Lichterketten, Lichtkegel
func _halos(list: Array, size: float) -> MultiMesh:
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; var q := QuadMesh.new(); q.size = Vector2(size, size); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.blend_mode = BaseMaterial3D.BLEND_MODE_ADD; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED; sm.billboard_keep_scale = true; sm.vertex_color_use_as_albedo = true; sm.albedo_texture = Fx.soft_tex(); sm.disable_fog = true; q.material = sm; mm.mesh = q; mm.instance_count = list.size()
	for i in list.size(): mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * float(list[i][2])), list[i][0])); mm.set_instance_color(i, list[i][1])
	var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; add_child(mi); return mm
var bulbs: MultiMesh
func _lights() -> void:
	var l := []
	for q: Array in data.lichter: l.append([Vector3(q[0], q[1], q[2]), [Color(1, .35, .15, .7), Color(1, .75, .35, .85), Color(1, .35, .30, .85), Color(.45, .75, 1, .85)][int(q[3])], 1.0 if int(q[3]) else .8])
	bulbs = _halos(l, .8)
## Nachbarviertel und Hügel im Abenddunst: von den Dächern aus endet die Stadt nicht an der Studiomauer
func _horizon() -> void:
	var r := RandomNumberGenerator.new(); r.seed = 12; var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var hz := Vector3(.46, .27, .34); var pal := [Color(.62, .46, .42), Color(.50, .34, .34), Color(.44, .42, .50), Color(.70, .58, .50), Color(.38, .32, .42), Color(.58, .38, .30)]
	for ring in 6:
		var rad: float = [168.0, 204.0, 244.0, 292.0, 350.0, 420.0][ring]; var a := r.randf()
		while a < TAU + .3:
			var w := r.randf_range(13, 26); var da := w / rad; var m := a + da * .5; var p := Vector3(cos(m) * rad * 1.05, -.6, 4 + sin(m) * rad) + Vector3(cos(m), 0, sin(m)) * r.randf_range(-9, 9); var c: Color = pal[r.randi() % 6] * r.randf_range(.75, 1.15); c.a = 1.0; var hoch := r.randf() < .10 + ring * .03; var h := r.randf_range(24, 46) if hoch else r.randf_range(7, 16)
			Umland.box(st, p, Vector3(r.randf_range(12, 18), h, w), -m, c, 0.0 if hoch or r.randf() < .5 else r.randf_range(2.5, 4.5)); a += da + r.randf_range(.5, 5.0) / rad
	add_child(Umland.houses(st, hz, .72, 330.0, grime)); add_child(Umland.forest(Vector3(0, -1, 4), 156, 150, 11, 90, Vector3(.62, .40, .42), hz, 420, .05, 4)); add_child(Umland.forest(Vector3(0, -1, 4), 226, 220, 13, 110, Vector3(.55, .36, .42), hz, 420, .05, 9))
	var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.albedo_color = Color(.20, .145, .20)
	for q: Rect2 in [Rect2(-800, -800, 1600, 749), Rect2(-800, 59, 1600, 741), Rect2(-800, -51, 739, 110), Rect2(61, -51, 739, 110)]:   # rund ums Gelände, innen bleibt der Boden offen für Krater, Becken und Keller
		var g := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = q.size; pm.subdivide_width = 12; pm.subdivide_depth = 12; pm.material = sm; g.mesh = pm; g.position = Vector3(q.get_center().x, -.9, q.get_center().y); add_child(g)
func _cones() -> void:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for q: Array in data.spots:
		var a := Vector3(q[0], q[1], q[2]); var d := (Vector3(q[3], q[4], q[5]) - a).normalized(); var u := d.cross(Vector3.UP).normalized() if absf(d.y) < .95 else Vector3.RIGHT; var v := d.cross(u); var c := Color(q[6], q[7], q[8]); var L := 5.0 if outside(a) > .5 else 8.0
		for i in 20:
			var b0 := TAU * i / 20; var b1 := TAU * (i + 1) / 20; var p0 := a + (u * cos(b0) + v * sin(b0)) * .26; var p1 := a + (u * cos(b1) + v * sin(b1)) * .26; var e0 := a + d * L + (u * cos(b0) + v * sin(b0)) * L * .30; var e1 := a + d * L + (u * cos(b1) + v * sin(b1)) * L * .30; var n := (u * cos(b0) + v * sin(b0))
			for w: Array in [[p0, .09], [p1, .09], [e1, 0.0], [p0, .09], [e1, 0.0], [e0, 0.0]]: st.set_color(Color(c.r, c.g, c.b, w[1])); st.set_normal(n); st.add_vertex(w[0])
	var m := ShaderMaterial.new(); m.shader = load("res://shaders/kegel.gdshader"); var mi := MeshInstance3D.new(); mi.mesh = st.commit(); mi.material_override = m; mi.sorting_offset = 3; add_child(mi)

# ================================================================ Selbst fahren: gemeinsamer Teil
var ride := ""                 ## "", "auto", "kran", "bahn"
var c_cool := 0.0
var c_lit := 0.0
var horn_t := 0.0
func on_track() -> bool: return ride == "bahn"
func ride_label() -> String: return {auto = "Stuntfahrt", kran = "Kamerafahrt"}.get(ride, "Studio-Express")
func ride_hint() -> String: return {auto = "STUNTAUTO!  ▲ Vollgas · ▼ bremsen · ◀ ▶ lenken · L Hupe · Leertaste Absprung", kran = "KAMERAKRAN!  ◀ ▶ drehen · ▲ ▼ heben und senken · Leertaste Abwurf"}.get(ride, "STUDIO-EXPRESS!  L = Hände hoch · Leertaste = Absprung")
func seat() -> Transform3D:
	match ride:
		"auto": var t: Transform3D = au.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(-.36, .34, .56))
		"kran": var t := _tip(); return Transform3D(t.basis, t * Vector3(0, .39, .39))
	var f := track.frame(td); return Transform3D(f.basis, f * Vector3(0, .20, .56))
func ride_speed() -> float: return au.v.length() if ride == "auto" else (kr.tv.length() if ride == "kran" else tv)
func ride_pos() -> float: return td
func ride_cam() -> Vector3: return Vector3(7.6, 2.9, 1.0) if ride == "auto" else Vector3(6.4, 2.4, .9)
func leave_ride() -> void:
	if ride == "auto": au.idle = 0.0; _race_end("RUNDKURS ABGEBROCHEN")
	if ride == "kran": kr.idle = 0.0; kr.throw = 1; _shoot_end("")
	if ride == "bahn": t_cool = 3.0
	ride = ""; c_cool = 1.8
func _enter(r: String) -> void: ride = r; sk.board_ride(); c_cool = .5
func hud_line() -> String:
	match ride:
		"auto":
			if race_t < 0: return "%d km/h  ·  Rundkurs: durchs erste Tor" % int(au.v.length() * 6.0) + ("  ·  Bestzeit %s" % _sec(race_best) if race_best > 0 else "")
			return "TOR %d/%d   %s" % [gi, gates.size(), _sec(race_t)]
		"kran":
			if shoot_t < 0: return "Fahr mit der Kamera durch die Klappen" + ("  ·  Rekord %s" % _sec(shoot_best) if shoot_best > 0 else "")
			return "KLAPPEN %d/%d   noch %s" % [shots, motifs.size(), _sec(maxf(SHOOT_TIME - shoot_t, 0))]
	return "REGEN! Noch %d s Unwetter" % int(rain_t) if rain_t > 0 and sk and in_town(sk.position) else ""

# ================================================================ Stuntauto
const A_CRUISE := 13.0
const A_TOP := 22.0
var au := {}
var wheels: Array[MeshInstance3D] = []
func _car() -> void:
	var q: Array = data.auto; au = {n = _part("Stuntauto", Vector3(q[0], 1, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3])}
	for i in 4: var w := _part("Rad", Vector3(q[0], 1, q[2]), au.n); w.position = Vector3([-.86, .86][i % 2], .36, -1.42 if i < 2 else 1.38); wheels.append(w)
	_car_home(); _gates()
func _car_home() -> void: au.p = au.home; au.a = au.ha; au.v = Vector3.ZERO; au.w = 0.0; au.vy = 0.0; au.vs = 0.0; au.up = Vector3.UP; au.idle = 0.0; au.air = false; au.spin = 0.0; au.nick = 0.0; au.from = Vector3.ZERO; au.ring = false; _car_pose(au); _lit(au.n, au.p + Vector3.UP); for w in wheels: _lit(w, au.p + Vector3.UP)
func _car_pose(c: Dictionary) -> void:
	var f := _face(c.a); var u: Vector3 = c.up; f = (f - u * f.dot(u)).normalized(); c.n.transform = Transform3D(Basis(f.cross(u), u, -f) * Basis(Vector3.RIGHT, c.nick), c.p)
func _ground_at(p: Vector3) -> Dictionary: return _cray(p + Vector3.UP * 1.1, p + Vector3.DOWN * 1.2)
func _drive_car(dt: float) -> void:
	var on := ride == "auto"; var c := au
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; c.idle = 0.0; _race_end("")
	if on:
		if sk.inp.grab_held and horn_t <= 0: Sfx.play("hupe", -3, randf_range(.97, 1.05)); horn_t = .7
	else:
		c.idle += dt
		if c.idle > 14.0 and c.p.distance_squared_to(c.home) > 6.0 and (sk == null or sk.position.distance_to(c.p) > 16.0): _car_home()
		if sk and sk.active and c_cool <= 0 and ride == "" and c.v.length() < 6.0 and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = c.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.45 and absf(l.z) < 2.7 and absf(l.y - .8) < 1.6: _enter("auto"); c.v = _face(c.a) * maxf(sk.vel.dot(_face(c.a)), 1.5); Sfx.play("anlasser", -3)
	var f := _face(c.a); var fw: float = c.v.dot(f); var turn: float = sk.inp.dir.x if on else 0.0; var back: bool = on and sk.inp.dir.y > .3; var gas: bool = on and (sk.inp.dir.y < -.3 or sk.has("Turbo")); var tgt := 0.0 if not on else (-5.0 if back else (A_TOP if gas else A_CRUISE)); var g := _ground_at(c.p); var py: float = c.p.y
	if not c.air:
		c.w = lerpf(c.w, turn * (2.15 - clampf(absf(fw) / A_TOP, 0, 1) * .75), _turn(8, dt)); c.a -= c.w * dt * clampf(absf(fw) / 4.5, 0, 1) * (1.0 if fw > -.2 else -1.0); f = _face(c.a); fw = c.v.dot(f); c.v += f * clampf(tgt - fw, -(24.0 if back or not on else 9.0) * dt, (13.0 if gas else 9.0) * dt); var lat: Vector3 = c.v - f * c.v.dot(f); c.v -= lat * _turn(4.2, dt)
		if on and lat.length() > 3.4 and skid_t <= 0: Sfx.play("reifen", -9); skid_t = .9
		if g and g.normal.y < .97: c.v += Vector3(g.normal.x, 0, g.normal.z) * 7.0 * dt
	elif on: c.a -= turn * .9 * dt
	skid_t = maxf(0, skid_t - dt)
	var p: Vector3 = c.p + c.v * dt; var s := f.cross(Vector3.UP)
	for q: Vector2 in [Vector2(0, 1), Vector2(.85, 1), Vector2(-.85, 1), Vector2(1, .1), Vector2(-1, .1), Vector2(0, -1)]:
		var d := s * q.x * 1.0 + f * q.y * 2.15; var o := Vector3(p.x, p.y + .75, p.z) + f * d.dot(f) * .2; var h := _cray(o, Vector3(p.x, p.y + .75, p.z) + d, 7)
		if h.is_empty() or h.normal.y > .5: continue
		if h.collider.has_meta("crate"): smash(int(h.collider.get_meta("crate")), c.v); game.combo.add("Kleinholz", 100, true); game.broken += 1; continue
		var n := Vector3(h.normal.x, 0, h.normal.z).normalized(); var pen: float = (Vector3(p.x, h.position.y, p.z) + d - h.position).dot(-n)
		if pen <= 0: continue
		p += n * minf(pen, .4); var imp: float = -c.v.dot(n)
		if imp > 0:
			c.v += n * imp * 1.25; c.a += clampf(s.dot(n) * imp * .010, -.06, .06) * -signf(q.y + .01)
			if on and imp > 3.0: Sfx.play("rumms", clampf(-14 + imp, -12, 0), randf_range(.95, 1.15)); game.cam.shake = maxf(game.cam.shake, clampf(imp / 11.0, .1, .8))
		var tg: Vector3 = f - n * f.dot(n)   # an der Wand entlang ausrichten statt festzuhängen
		if q.y > .5 and on and tg.length() > .12 and fw > 0: c.a += clampf(angle_difference(c.a, atan2(tg.x, tg.z)), -3.2 * dt, 3.2 * dt); c.v = c.v.lerp(tg.normalized() * c.v.length(), _turn(5, dt))
	g = _ground_at(p); var hit: bool = not g.is_empty() and g.normal.y > .45
	if hit and not c.air and c.vs > 2.6 and g.position.y < p.y - .30: hit = false      # Schanze: über die Kante abheben
	if hit and c.air and c.vy > 1.0 and p.y > g.position.y + .05: hit = false
	if hit:
		if c.air: _car_down(p)
		c.air = false; c.vy = 0.0; c.vs = lerpf(c.vs, (g.position.y - py) / dt, _turn(26, dt)); p.y = g.position.y; c.up = (c.up as Vector3).lerp(g.normal, _turn(12, dt)).normalized(); c.nick = lerpf(c.nick, 0.0, _turn(10, dt))
	else:
		if not c.air: c.air = true; c.vy = clampf(c.vs, -6.0, 12.0); c.from = p; c.ring = false; c.t0 = 0.0
		c.t0 += dt; c.vy -= 16.0 * dt; p.y += c.vy * dt; c.up = (c.up as Vector3).lerp(Vector3.UP, _turn(3, dt)).normalized(); c.nick = lerpf(c.nick, clampf(atan2(c.vy, maxf(c.v.length(), 4.0)) * .8, -.6, .6), _turn(5, dt)); var h := _cray(c.p + Vector3.UP * .5, p)
		if h and h.normal.y > .3: p.y = h.position.y; _car_down(p); c.air = false; c.vy = 0.0; c.vs = 0.0
		if p.y < -14.0:
			if on: ride = ""; c_cool = 2.0; sk.spawn(sk.safe_p, Vector3.RIGHT)
			_car_home(); return
	_ring_check(c.p + Vector3.UP * .8, p + Vector3.UP * .8, on); c.p = p; _car_pose(c); c.spin -= c.v.dot(f) / .36 * dt
	for i in 4: wheels[i].basis = Basis(Vector3.UP, -c.w * .22 if i < 2 else 0.0) * Basis(Vector3.RIGHT, c.spin)
var skid_t := 0.0
func _car_down(p: Vector3) -> void:
	var c := au; var L := Vector2(p.x - c.from.x, p.z - c.from.z).length()
	if ride != "auto": return
	if c.vy < -4.0: Sfx.play("rumms", -4); game.cam.shake = clampf(-c.vy * .06, .2, .8); game.fx.dust(p, 1.4)
	if L > 6.0 and c.t0 > .45:
		game.combo.add("Autosprung %d m" % int(L), int(L * 80), true); game.hud.msg("SPRUNG  %s m%s" % [("%.1f" % L).replace(".", ","), "  DURCHS FEUER" if c.ring else ""], Color(1, .8, .35)); jump_best = maxf(jump_best, L)
		if L >= JUMP_GOAL and c.ring: game.done("weit"); Sfx.play("crowd_3", -2)
var jump_best := 0.0

# ---------- Rundkurs
var gates: Array[Dictionary] = []
var gi := 0
var gs := 0.0
var race_t := -1.0
var race_best := 0.0
var flags: Array[MeshInstance3D] = []
var r_arrow: MeshInstance3D
func _gates() -> void:
	for q: Array in data.tore: gates.append({p = Vector3(q[0], q[1], q[2]), d = Vector3(q[3], 0, q[4]).normalized(), w = float(q[5])})
	for i in 4: flags.append(_part("Fahne", gates[0].p + Vector3.UP))
	r_arrow = _part("Pfeil", gates[0].p + Vector3.UP); _gate_to(0); _gate_show(false)
func _gate_show(on: bool) -> void:
	r_arrow.visible = on
	for i in 4: flags[i].visible = on and gates[mini(gi + i / 2, gates.size() - 1)].p.y < 1.0 and gi + i / 2 < gates.size()
func _gate_to(i: int) -> void:
	gi = i
	for k in 4:
		var j := mini(i + k / 2, gates.size() - 1); var g := gates[j]; var d: Vector3 = g.d; var s := d.cross(Vector3.UP) * (1.0 if k % 2 else -1.0); var m := flags[k]; m.position = Vector3(g.p.x, 0, g.p.z) + s * float(g.w); m.basis = Basis(Vector3.UP, atan2(-s.z, s.x)); _lit(m, m.position + Vector3.UP * 2.0, Color(1, .75, .25, .8) if k < 2 else Color(.5, .8, 1, .25)); _suns(m, m.position + Vector3.UP * 2.0)
	gs = (au.p - gates[i].p).dot(gates[i].d)
func _race_end(t: String) -> void:
	if race_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	race_t = -1.0
	if flags: _gate_to(0)
func _race(dt: float) -> void:
	var on := ride == "auto"; _gate_show(on)
	if not on: return
	if race_t >= 0: race_t += dt
	var g := gates[gi]; var e: Vector3 = au.p - g.p; var s := e.dot(g.d); var o := gs; gs = s; var off := absf(e.dot((g.d as Vector3).cross(Vector3.UP)))
	var to: Vector3 = g.p - au.p; to.y = 0; var tn := to.normalized() if to.length() > .5 else Vector3(g.d); r_arrow.position = au.p + Vector3.UP * 3.4; var sd := tn.cross(Vector3.UP).normalized(); r_arrow.basis = Basis(sd, tn, sd.cross(tn)).orthonormalized().scaled(Vector3.ONE * 1.8)
	if o < 0 and s >= 0 and s < 5.0 and absf(e.y) < 9.0:
		if off < g.w + .5:
			if gi == 0 and race_t < 0: race_t = 0.0; game.hud.msg("KAMERA LÄUFT ... UND ACTION!", Color(.5, 1, .7)); Sfx.play("klappe")
			Sfx.play("ring", -4, 1.0 + gi * .035); game._bonus(250); game.combo.grow(120)
			if gi == gates.size() - 1:
				var t := race_t; race_t = -1.0; var best := race_best <= 0 or t < race_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Rundkurs", 6000 if t < RACE_GOAL else 2500, true)
				if best: race_best = t; game.extra.race = t; game._save()
				if t < RACE_GOAL: game.done("race")
				_gate_to(0); return
			_gate_to(gi + 1)
		elif race_t >= 0: game.hud.msg("TOR VERPASST – WENDEN", Color(1, .6, .4))

# ================================================================ Feuerring
var ring_p := Vector3.ZERO
var ring_r := 3.0
var ring_t := 0.0
var flames: Array[CPUParticles3D] = []
func _ring_check(a: Vector3, b: Vector3, car: bool) -> void:
	if ring_t > 0 or (a.x - ring_p.x) * (b.x - ring_p.x) > 0 or a.distance_to(b) > 3.0: return
	if Vector2(b.y - ring_p.y, b.z - ring_p.z).length() > ring_r - .1: return
	ring_t = 2.0; Sfx.play("feuerring", 1); game.fx.ring(ring_p, Color(1, .6, .2), 7.0); game.cam.shake = .4
	if car: au.ring = true; game.combo.add("Durch den Feuerring", 1500, true)
	elif ride == "": game.combo.add("Durch den Feuerring", 2500, true); game.hud.msg("DURCH DEN FEUERRING!", Color(1, .7, .3))

# ================================================================ Kamerakran
const KL := 15.0
var kr := {}
var motifs: Array[Dictionary] = []
var shots := 0
var shoot_t := -1.0
var shoot_best := 0.0
func _crane() -> void:
	var q: Dictionary = data.kran; var b := Vector3(q.p[0], q.p[1], q.p[2]); kr = {b = b, h = float(q.h), ha = deg_to_rad(125.0), he = deg_to_rad(-13.4), s = _part("Kransaeule", b + Vector3.UP * 2.0), m = _part("Ausleger", b + Vector3.UP * 5.0), k = _part("Krankorb", b + Vector3.UP * 5.0), tv = Vector3.ZERO, idle = 99.0, throw = 0, a = 0.0, e = 0.0, wa = 0.0, we = 0.0}
	kr.s.position = b
	for z: Array in data.motive: var p := Vector3(z[0][0], z[0][1], z[0][2]); var n := _part("Klappe", p); n.position = p; n.scale = Vector3.ONE * 1.35; var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 4.0; h.position = p; add_child(h); h.set_instance_shader_parameter("col", Color(1.0, .75, .3, .35)); motifs.append({n = n, h = h, p = p, on = false, name = z[1]})
	_crane_home()
func _crane_home() -> void: kr.a = kr.ha; kr.e = kr.he; kr.wa = 0.0; kr.we = 0.0; kr.tv = Vector3.ZERO; kr.idle = 99.0; kr.throw = 0; _crane_pose(); _shoot_end("")
func _dir(a: float, e: float) -> Vector3: return Vector3(sin(a) * cos(e), sin(e), cos(a) * cos(e))
func _tip_at(a: float, e: float) -> Vector3: return kr.b + Vector3.UP * float(kr.h) + _dir(a, e) * KL
func _tip() -> Transform3D: var f := _face(kr.a); return Transform3D(Basis(f.cross(Vector3.UP), Vector3.UP, -f), _tip_at(kr.a, kr.e) + f * .55)
func _crane_pose() -> void:
	var f := _face(kr.a); kr.s.basis = Basis(f.cross(Vector3.UP), Vector3.UP, -f); var d := _dir(kr.a, kr.e); var r := f.cross(Vector3.UP); kr.m.transform = Transform3D(Basis(r, r.cross(d), -d), kr.b + Vector3.UP * float(kr.h)); kr.k.transform = _tip()
func _swing(dt: float) -> void:
	var on := ride == "kran"
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; kr.idle = 0.0; _shoot_end("")
	if kr.throw > 0 and sk and sk.st == Skater.S.AIR:   # Abwurf: Schwung des Auslegers mitnehmen
		kr.throw = 0; var v: Vector3 = kr.tv; sk.vel = Vector3(v.x * 1.1, maxf(v.y, 0.0) + 7.5, v.z * 1.1); var h := Vector3(v.x, 0, v.z)
		if h.length() > 2.0: sk.fwd = h.normalized(); sk.switch = false
	var ta := 0.0; var te := 0.0
	if on: ta = -sk.inp.dir.x * 1.05; te = -sk.inp.dir.y * .62; kr.idle = 0.0
	else:
		kr.idle += dt
		if kr.idle > 9.0 and (sk == null or sk.position.distance_to(kr.k.position) > 5.0): var da := wrapf(kr.ha - kr.a, -PI, PI); var up_: float = .35 if absf(da) > .15 else kr.he; ta = clampf(da * 1.5, -.5, .5) if kr.e > .28 or absf(da) < .15 else 0.0; te = clampf((up_ - kr.e) * 1.5, -.35, .35)
		if sk and sk.active and c_cool <= 0 and ride == "" and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = kr.k.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.2 and absf(l.z) < 1.3 and l.y > -.7 and l.y < 1.7: _enter("kran"); Sfx.play("lift_go", -5)
	kr.wa = lerpf(kr.wa, ta, _turn(1.7, dt)); kr.we = lerpf(kr.we, te, _turn(3.0, dt)); var o := _tip_at(kr.a, kr.e); var na: float = kr.a + kr.wa * dt; var ne: float = clampf(kr.e + kr.we * dt, deg_to_rad(-14.0), deg_to_rad(64.0)); var p := _tip_at(na, ne)
	if (p - o).length() > .0005:
		var f := _face(na); var free := true
		for q: Vector3 in [Vector3(0, .5, 0), f * 1.0 + Vector3(0, .5, 0), f.cross(Vector3.UP) * .9 + Vector3(0, .5, 0), -f.cross(Vector3.UP) * .9 + Vector3(0, .5, 0), f * .5 + Vector3(0, 1.6, 0), f * .5 + Vector3(0, -.12, 0)]:
			if _cray(o + q, p + q + (p - o).normalized() * .25, 3): free = false; break
		if not free:
			if on and absf(kr.wa) > .3: Sfx.play("rumms", -10); game.cam.shake = .3
			kr.wa *= -.3; kr.we *= -.3; na = kr.a; ne = kr.e; p = o
	kr.tv = (p - o) / dt; kr.a = na; kr.e = ne; _crane_pose()
	if not on: return
	if shoot_t >= 0:
		shoot_t += dt
		if shoot_t > SHOOT_TIME: game.hud.msg("KASSETTE VOLL: %d KLAPPEN" % shots, Color(1, .6, .4)); Sfx.play("ooh", -4); _shoot_end("")
	for z in motifs:
		if z.on or (kr.k.position + Vector3.UP * 1.0).distance_to(z.p) > 2.5: continue
		if shoot_t < 0: shoot_t = 0.0; game.hud.msg("5 KLAPPEN IN %d SEKUNDEN!" % int(SHOOT_TIME), Color(1, .85, .4))
		z.on = true; z.n.visible = false; z.h.visible = false; shots += 1; Sfx.play("klappe", 0, 1.0 + shots * .04); Sfx.play("motiv", -4, .9 + shots * .08); game.fx.burst(z.p, Color(1, .85, .5)); game.combo.add("Einstellung: %s" % z.name, 400, true)
		if shots == motifs.size():
			var t := shoot_t; game.hud.msg("ALLES IM KASTEN!  %s" % _sec(t), Color(1, .85, .3)); Sfx.play("crowd_3", -2); game.combo.add("Kamerafahrt", 4000, true); game.done("kran")
			if shoot_best <= 0 or t < shoot_best: shoot_best = t; game.extra.kran = t; game._save()
			_shoot_end("")
func _shoot_end(_t: String) -> void:
	shoot_t = -1.0; shots = 0
	for z in motifs: z.on = false; z.n.visible = true; z.h.visible = true

# ================================================================ Quakor: Augen folgen dem Skater, Maul spuckt aus, Modellflieger kreisen
var eyes: Array[MeshInstance3D] = []
var lids: Array[MeshInstance3D] = []
var blink := 3.0
var lid := 0.0
var mad := 0.0
var planes: Array[MeshInstance3D] = []
var nose_steam: Array[CPUParticles3D] = []
func _frog() -> void:
	for e: Array in data.frosch.augen: var p := Vector3(e[0], e[1], e[2]); var n := _part("Auge", p + Vector3(0, .6, 2.0)); n.position = p; eyes.append(n); var l := _part("Lid", p + Vector3(0, .6, 2.0)); l.position = p; lids.append(l)
	for i in 3: planes.append(_part("Modellflieger", FROG + Vector3(0, 12, 6)))
	for s: float in [-1, 1]:
		var j := _puffs(34, 1.5, .7, Color(.75, .85, .7, .30)); j.position = FROG + Vector3(s * 1.1, 7.6, 6.0); j.direction = Vector3(s * .3, .1, 1); j.initial_velocity_min = 3.0; j.initial_velocity_max = 5.0; j.emitting = false; add_child(j); nose_steam.append(j)
func _puffs(n: int, life: float, size: float, c: Color, add := false) -> CPUParticles3D:
	var s := CPUParticles3D.new(); s.amount = n; s.lifetime = life; s.local_coords = false; var q := QuadMesh.new(); q.size = Vector2(size, size); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.vertex_color_use_as_albedo = true; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; sm.albedo_texture = Fx.soft_tex(); sm.disable_fog = true
	if add: sm.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	q.material = sm; s.mesh = q; s.gravity = Vector3(0, .6, 0); s.spread = 25; s.angle_max = 360; var cv := Curve.new(); cv.add_point(Vector2(0, .4)); cv.add_point(Vector2(1, 1.8)); s.scale_amount_curve = cv; var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .15, 1.0]); g.colors = PackedColorArray([Color(c, 0), c, Color(c, 0)]); s.color_ramp = g; return s
func _frog_step(dt: float, cp: Vector3) -> void:
	mad = maxf(0, mad - dt); var near := cp.distance_squared_to(FROG) < 5200.0 and in_monster(cp)
	for m in eyes + lids + planes: m.visible = near
	if not near: return
	blink -= dt
	if blink < 0: blink = randf_range(2.0, 5.5)
	lid = move_toward(lid, 1.0 if blink > 0 and blink < .14 else (.0 if mad > 0 else .16), dt * 9.0); var t := Time.get_ticks_msec() * .001
	var to := (sk.position + Vector3.UP if sk else cp)
	for i in 2:
		var d := (to - eyes[i].position).normalized(); d.z = maxf(d.z, .25); d.y = clampf(d.y, -.75, .5); d = d.normalized(); var b := Basis.looking_at(d, Vector3.UP); eyes[i].basis = eyes[i].basis.slerp(b, _turn(7, dt)); lids[i].basis = Basis(Vector3.RIGHT, lerpf(-.75, .95, lid) - (.3 if mad > 0 else 0.0)) * Basis(Vector3.BACK, 0.0)
	for i in 3:
		var a := t * (1.0 + (.9 if mad > 0 else 0.0)) * .9 + TAU * i / 3.0; var r := 6.2; planes[i].position = FROG + Vector3(cos(a) * r, 12.7 + sin(t * 1.3 + i * 2.0) * .5, sin(a) * r * .95 + .3); planes[i].basis = Basis(Vector3.UP, -a + PI) * Basis(Vector3.BACK, -.45)

# ================================================================ Zünder für sechs Spezialeffekte
var fuse: Array[Dictionary] = []
func _fuses() -> void:
	for q: Dictionary in data.zuender: var p := Vector3(q.p[0], q.p[1], q.p[2]); var n := _part("Zuender", p + Vector3.UP); n.position = p; var g := _part("Griff", p + Vector3.UP); g.position = p + Vector3.UP * .62; var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 2.6; h.position = p + Vector3.UP * .7; add_child(h); h.set_instance_shader_parameter("col", Color(1.0, .25, .15, .45)); fuse.append({id = q.id, name = q.name, p = p, n = n, g = g, h = h, t = 0.0, on = false, wait = 0.0, in_ = false})
func _fuse_step(dt: float) -> void:
	var c: Vector3 = au.p if ride == "auto" else sk.position; var r := 1.7 if ride == "auto" else 1.05
	for z in fuse:
		z.wait = maxf(0, z.wait - dt); z.g.position.y = move_toward(z.g.position.y, z.p.y + (.34 if z.on or z.wait > 0 else .62), dt * 3.0)
		var near: bool = absf(c.y - z.p.y) < 1.3 and Vector2(c.x - z.p.x, c.z - z.p.z).length() < r and sk.active and sk.st != Skater.S.BAIL
		if near and not z.in_ and not z.on and z.wait <= 0: z.on = true; z.t = 0.0; _ignite(z)
		z.in_ = near
		if z.on: z.t += dt; _effect(z, dt)
		z.h.visible = not z.on and z.wait <= 0
func _ignite(z: Dictionary) -> void:
	Sfx.play("klappe", -2); game.combo.add("Effekt: %s" % z.name, 500, true); var got: Dictionary = game.extra.get_or_add("fx", {})
	if not got.has(z.id): got[z.id] = true; game._save(); game.hud.msg("%s!  SPEZIALEFFEKT %d/6" % [z.name.to_upper(), got.size()], Color(1, .7, .3))
	else: game.hud.msg("%s!" % z.name.to_upper(), Color(1, .7, .3))
	if got.size() >= 6: game.done("fx")
	match z.id:
		"bank": Sfx.play("knarren", 1)
		"fass": Sfx.play("lunte", 0)
		"regen": rain_t = 26.0; Sfx.play("donner", 0)
		"fels": Sfx.play("knarren", 0, .7); rock.st = 1; rock.d = 0.0; rock.v = 1.0; rock.near = 0.0
		"rakete": Sfx.play("countdown", 0)
		"quakor": mad = 6.0; Sfx.play("quakor", 1); game.cam.shake = .5; for j in nose_steam: j.emitting = true
func _over(z: Dictionary, cool: float) -> void: z.on = false; z.wait = cool
func _effect(z: Dictionary, dt: float) -> void:
	match z.id:
		"bank": if _bank_step(z.t, dt): _over(z, 2.0)
		"rakete": if _rocket_step(z.t, dt): _over(z, 2.0)
		"quakor":
			if z.t > .75 and z.t - dt <= .75: _tongue()
			if z.t > 2.2: for j in nose_steam: j.emitting = false
			if z.t > 7.0: _over(z, 1.0)
		"fass": if _boom_step(z.t, dt): _over(z, 1.0)
		"regen": if rain_t <= 0: _over(z, 2.0)
		"fels": if rock.st == 0 and z.t > 2.0: _over(z, 1.0)
func _fling(to: Vector3, top: float, n: String, v := 5.0) -> void:   ## Wurf in hohem Bogen, wie ein Lüfter
	var p := sk.position; var t1 := sqrt(2.0 * maxf(top - p.y, .5) / Skater.G); var t2 := sqrt(2.0 * maxf(top - to.y, .1) / Skater.G); var T := t1 + t2; sk._to_air(); sk.popped = true; sk.vel = Vector3((to.x - p.x) / T, Skater.G * t1, (to.z - p.z) / T); sk.ghost = T - .22; sk.vent_v = v; sk.position.y += .05; sk.up = Vector3.UP; var h := Vector3(sk.vel.x, 0, sk.vel.z)
	if h.length() > .5: sk.fwd = h.normalized(); sk.switch = false
	sk.event.emit("vent", n)
func _tongue() -> void:
	var b: Array = data.frosch.zunge; var p := sk.position; Sfx.play("maul", 2); game.cam.shake = .6
	if ride != "" or not in_monster(p) or sk.st == Skater.S.BAIL: return
	if p.x > b[0] and p.x < b[3] and p.z > b[2] and p.z < b[5] and p.y < b[4]: _fling(Vector3(18.5, 8.0, -28.0), 12.4, "Zungenschnalzer"); game.hud.msg("ZUNGENSCHNALZER!", Color(.6, 1, .4))
	elif sk.st == Skater.S.GROUND and p.y < 7.0: sk._to_air(); sk.vel.y = 6.5; game.combo.add("Quakor-Beben", 400)

# ---------- Bankfassade kippt auf die Straße und wird zur Schanze
var bank := {}
func _bank() -> void:
	var q: Dictionary = data.bank; var c := Vector3((q.x[0] + q.x[1]) * .5, 0, q.z); var m := Mover.new(); m.body = StaticBody3D.new(); m.body.collision_layer = 4; m.body.set_meta("surf", "wood"); m.body.set_meta("mv", movers.size()); var f := PackedVector3Array(); var w: Array = q.fenster; var hh: float = q.h
	for r: Array in [[-3.98, 3.98, 0.0, w[2]], [-3.98, w[0], w[2], w[3]], [w[1], 3.98, w[2], w[3]], [-3.98, 3.98, w[3], hh]]:
		Park._quad(f, Vector3(r[0], r[2], .13), Vector3(r[1], r[2], .13), Vector3(r[1], r[3], .13), Vector3(r[0], r[3], .13), Vector3.BACK); Park._quad(f, Vector3(r[0], r[2], -.13), Vector3(r[1], r[2], -.13), Vector3(r[1], r[3], -.13), Vector3(r[0], r[3], -.13), Vector3.FORWARD)
	var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.set_faces(f); cs.shape = sh; m.body.add_child(cs); add_child(m.body); movers.append(m); m.node = _part("Bankfassade", c + Vector3(0, 5, 3)); bank = {m = m, c = c, a = 0.0, w = 0.0, max = deg_to_rad(float(q.w)), win = w, seen = false, st = 0}; _bank_home()
func _bank_pose() -> void: bank.m.set_to(Transform3D(Basis(Vector3.RIGHT, bank.a), bank.c)); _suns(bank.m.node, bank.c + Vector3(0, 4, 1.5))
func _bank_home() -> void: bank.a = 0.0; bank.w = 0.0; bank.st = 0; bank.m.body.collision_layer = 4; _bank_pose(); _bank_pose()
func _bank_step(t: float, dt: float) -> bool:
	var b := bank
	if t < .8: b.a = sin(t * 26.0) * .012; b.st = 1
	elif b.st == 1:   # fällt
		b.m.body.collision_layer = 0; b.w += (sin(b.a) * 4.6 + .5) * dt; b.a += b.w * dt; var l: Vector3 = (Transform3D(Basis(Vector3.RIGHT, b.a), b.c)).affine_inverse() * (sk.position + Vector3.UP * .8)
		if b.a >= b.max:
			b.a = b.max; b.st = 2; b.m.body.collision_layer = 4; Sfx.play("fassade", 3); game.cam.shake = 1.0
			for i in 5: game.fx.dust(b.c + Vector3(-3.6 + i * 1.8, .4, 6.5 + (i % 2) * 2.5), 2.2)
			if absf(l.x) < 4.2 and l.y > .3 and l.y < 9.6 and l.z < 1.2 and l.z > -1.6 and ride == "" and sk.st != Skater.S.BAIL:
				var w: Array = b.win
				if l.x > w[0] - .15 and l.x < w[1] + .15 and l.y > w[2] - .35 and l.y < w[3] + .35: game.hud.msg("FENSTERPLATZ! NICHT MAL DEN HUT VERLOREN", Color(1, .85, .3)); game.combo.add("Fensterplatz", 4000, true); Sfx.play("crowd_3", 0); sk.position.y = maxf(sk.position.y, 0.0)
				else: sk.bail("vorn"); game.hud.msg("VON DER BANK PLATT GEMACHT!", Color(1, .4, .3)); sk.position += Vector3(0, .2, 0)
	elif b.st == 2:
		var p: Vector3 = au.p if ride == "auto" else sk.position
		if t > 17.0 and not (absf(p.x - b.c.x) < 6.0 and p.z > 2.0 and p.z < 15.5 and p.y < 9.0): b.st = 3; b.m.body.collision_layer = 0; Sfx.play("knarren", -2)
	else:
		b.a = move_toward(b.a, 0.0, dt * .55)
		if b.a <= 0.0: _bank_home(); return true
	_bank_pose(); return false

# ---------- Rakete
var rak := {}
func _rocket() -> void:
	var q: Array = data.rakete; var p := Vector3(q[0], q[1] + .3, q[2]); var n := _part("Rakete", p + Vector3(0, 3, 0)); var bd := StaticBody3D.new(); bd.collision_layer = 4; bd.set_meta("surf", "wall"); var cs := CollisionShape3D.new(); var c := CylinderShape3D.new(); c.radius = .95; c.height = 7.0; cs.shape = c; cs.position.y = 3.6; bd.add_child(cs); add_child(bd); var s := _puffs(120, 2.6, 1.6, Color(.85, .82, .80, .42)); s.position = p + Vector3.UP * .3; s.direction = Vector3.UP; s.spread = 88; s.initial_velocity_min = 3; s.initial_velocity_max = 7; s.emitting = false; add_child(s); var fl := _puffs(60, .5, .9, Color(1, .55, .18, .8), true); fl.direction = Vector3.DOWN; fl.spread = 9; fl.initial_velocity_min = 8; fl.initial_velocity_max = 13; fl.gravity = Vector3.ZERO; fl.emitting = false; add_child(fl); rak = {n = n, p = p, b = bd, s = s, f = fl, y = 0.0, v = 0.0, cnt = 0}; _rocket_home()
func _rocket_home() -> void: rak.y = 0.0; rak.v = 0.0; rak.cnt = 0; rak.n.visible = true; rak.n.position = rak.p; rak.b.position = rak.p; rak.b.collision_layer = 4; rak.s.emitting = false; rak.f.emitting = false; _lit(rak.n, rak.p + Vector3(0, 3, 0))
func _rocket_step(t: float, dt: float) -> bool:
	var r := rak
	if t < 3.0:
		if int(t) != r.cnt: r.cnt = int(t); Sfx.play("countdown", 0); game.hud.msg(str(3 - r.cnt), Color(1, .8, .4))
		return false
	if t - dt < 3.0:
		Sfx.play("raketenstart", 3); r.s.emitting = true; r.f.emitting = true; r.b.collision_layer = 0; game.hud.msg("ZÜNDUNG!", Color(1, .7, .3)); var p := sk.position
		if ride == "" and sk.st != Skater.S.BAIL and p.y < 3.0 and Vector2(p.x - r.p.x, p.z - r.p.z).length() < 3.3: sk.position = Vector3(clampf(p.x, r.p.x - 1.8, r.p.x + 1.8), p.y, clampf(p.z, r.p.z - 1.8, r.p.z + 1.6)); _fling(Vector3(-25.4, 16.0, -34.6), 23.5, "Raketenstart"); game.combo.add("Per Rakete aufs Dach", 1500)
	if t < 8.0:
		r.v += (6.0 + r.v * 1.2) * dt; r.y += r.v * dt; r.n.position = r.p + Vector3.UP * r.y; r.f.position = r.n.position + Vector3.UP * .1; r.n.visible = r.y < 150.0; game.cam.shake = maxf(game.cam.shake, .35 * clampf(1.0 - sk.position.distance_to(r.p) / 30.0, 0, 1) * (1.0 if t < 5.0 else 0.0))
		if t > 5.4: r.s.emitting = false; r.f.emitting = false
		return false
	if t < 12.0: r.n.visible = true; var k := smoothstep(0, 1, (t - 8.0) / 4.0); r.n.position = r.p + Vector3.UP * 18.0 * (1.0 - k); return false
	_rocket_home(); return true

# ---------- Fässer
var fass: Array[Dictionary] = []
var fire: CPUParticles3D
var smoke: CPUParticles3D
func _barrels() -> void:
	for q: Array in data.faesser: var p := Vector3(q[0], q[1], q[2]); var n := _part("Fass", p + Vector3.UP); n.position = p; fass.append({n = n, home = p, st = 0, v = Vector3.ZERO, w = Vector3.ZERO, t = 0.0, r = .6})
	fire = _puffs(70, .9, 2.6, Color(1, .52, .16, .9), true); fire.one_shot = true; fire.explosiveness = .92; fire.spread = 80; fire.direction = Vector3.UP; fire.initial_velocity_min = 5; fire.initial_velocity_max = 13; fire.gravity = Vector3(0, 2, 0); fire.emitting = false; add_child(fire)
	smoke = _puffs(60, 3.2, 2.6, Color(.16, .13, .12, .55)); smoke.one_shot = true; smoke.explosiveness = .8; smoke.spread = 60; smoke.direction = Vector3.UP; smoke.initial_velocity_min = 3; smoke.initial_velocity_max = 8; smoke.gravity = Vector3(0, 1.2, 0); smoke.emitting = false; add_child(smoke)
func _barrels_home() -> void: for f in fass: _stand(f)
func _boom_at(p: Vector3) -> void: fire.position = p; smoke.position = p + Vector3.UP; fire.restart(); smoke.restart(); Sfx.play("bumm", 4); game.cam.shake = 1.0 * clampf(1.4 - sk.position.distance_to(p) / 40.0, .1, 1.0); game.fx.ring(p, Color(1, .6, .25), 12.0)
func _boom_step(t: float, dt: float) -> bool:
	var c: Vector3 = fass[0].home + Vector3(.9, .5, 0)
	if t >= 1.7 and t - dt < 1.7:
		_boom_at(c)
		for f in fass: f.st = 1; f.t = 0.0; var d: Vector3 = (f.home - c) * Vector3(1, 0, 1); f.v = d.normalized() * randf_range(2, 6) + Vector3(randf_range(-3, 3), randf_range(9, 15), randf_range(-3, 3)); f.w = Vector3(randf_range(-9, 9), randf_range(-5, 5), randf_range(-9, 9))
		var p := sk.position; var q: Array = data.fassziel; var e := Vector2(p.x - c.x, p.z - c.z).length()
		if ride == "" and sk.st != Skater.S.BAIL and p.y < 3.0 and e < 4.2: _fling(Vector3(q[0], q[1], q[2]), 14.4, "Explosion"); game.hud.msg("ABFLUG MIT KNALLEFFEKT!", Color(1, .7, .3)); game.combo.add("Knalleffekt", 1500)
		elif ride == "" and sk.st == Skater.S.GROUND and e < 9.0: sk._to_air(); sk.vel += Vector3(p.x - c.x, 0, p.z - c.z).normalized() * 5.0 + Vector3.UP * 6.0; game.combo.add("Druckwelle", 600)
	if t > 1.7: for f in fass: if f.t < 5.0: _tumble(f, dt, 0.0)
	if t > 11.0 and sk.position.distance_to(c) > 7.0 or t > 25.0: _barrels_home(); return true
	return false

# ---------- Regen über Staubloch
var rain: CPUParticles3D
var rain_t := 0.0
var bolt := 5.0
var bolt_k := 0.0
func in_town(p: Vector3) -> bool: return p.x > -47.0 and p.x < -11.0 and p.z > -9.0 and p.z < 31.0 and p.y < 14.0
func _rain() -> void:
	rain = CPUParticles3D.new(); rain.amount = 900; rain.lifetime = .8; rain.preprocess = .8; rain.local_coords = false; var q := QuadMesh.new(); q.size = Vector2(.018, .62); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.albedo_color = Color(.78, .82, .95, .34); sm.billboard_mode = BaseMaterial3D.BILLBOARD_FIXED_Y; sm.billboard_keep_scale = true; q.material = sm; rain.mesh = q; rain.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; rain.emission_box_extents = Vector3(12, .5, 12); rain.direction = Vector3.DOWN; rain.spread = 1.5; rain.initial_velocity_min = 17; rain.initial_velocity_max = 21; rain.gravity = Vector3.ZERO; rain.emitting = false; rain.visible = false; add_child(rain)
func _rain_step(dt: float, cp: Vector3) -> void:
	rain_t = maxf(0, rain_t - dt); var on := rain_t > 0 and cp.x > -52.0 and cp.x < -6.0 and cp.z > -14.0 and cp.z < 36.0; rain.visible = on; rain.emitting = on
	if on: rain.position = Vector3(clampf(cp.x, -36.0, -22.0), cp.y + 9.0, clampf(cp.z, 3.0, 19.0))
	if rain_t > 0:
		bolt -= dt
		if bolt < 0: bolt = randf_range(4.0, 8.0); bolt_k = 1.0; Sfx.play("donner", -3 if on else -14)
	if bolt_k > 0 or rain_t > 0 and rain_t < .1:
		bolt_k = maxf(0, bolt_k - dt * 3.2); var k := (1.0 if bolt_k > .8 or bolt_k > .45 and bolt_k < .62 else bolt_k * .4) if bolt_k > 0 else 0.0; RenderingServer.global_shader_parameter_set("sun_col", SUNC.lerp(Vector3(3.4, 3.8, 5.2), k))

# ---------- Felsbrocken
var rock := {}
func _boulder() -> void:
	var c := PackedVector3Array()
	for q: Array in data.fels: c.append(Vector3(q[0], q[1], q[2]))
	var cu := PackedFloat32Array([0.0])
	for i in range(1, c.size()): cu.append(cu[i - 1] + c[i].distance_to(c[i - 1]))
	var bd := StaticBody3D.new(); bd.collision_layer = 4; bd.set_meta("surf", "wall"); var cs := CollisionShape3D.new(); var sp := SphereShape3D.new(); sp.radius = 1.7; cs.shape = sp; bd.add_child(cs); add_child(bd); rock = {n = _part("Felsbrocken", c[0] + Vector3.UP * 3.0), c = c, cu = cu, b = bd, d = 0.0, v = 0.0, st = 0, near = 0.0, t = 0.0}; _rock_home()
func _rock_at(d: float) -> Vector3:
	var i := clampi(rock.cu.bsearch(d) - 1, 0, rock.cu.size() - 2); return rock.c[i].lerp(rock.c[i + 1], clampf((d - rock.cu[i]) / (rock.cu[i + 1] - rock.cu[i]), 0, 1)) + Vector3.UP * 1.72
func _rock_home() -> void: rock.st = 0; rock.d = 0.0; rock.v = 0.0; rock.n.visible = true; rock.n.transform = Transform3D(Basis.IDENTITY, _rock_at(0.0)); rock.b.position = rock.n.position; rock.b.collision_layer = 4; _lit(rock.n, rock.n.position + Vector3.UP); _suns(rock.n, rock.n.position + Vector3.UP * 2.0)
func _rock_step(dt: float) -> void:
	var r := rock
	if r.st == 0: return
	if r.st == 1:
		r.b.collision_layer = 0; var a := _rock_at(r.d); var L: float = r.cu[-1]; var sl := (_rock_at(r.d + .6) - a).normalized().y; r.v = clampf(r.v + (-sl * 11.0 + (1.6 if r.d < 3.0 else 0.0) - (.9 if sl > -.1 else 0.0)) * dt, 1.5, 13.5); r.d += r.v * dt; var p := _rock_at(r.d); p.y += absf(sin(r.d * .9)) * .16 * clampf(r.v / 10.0, 0, 1); var d := p - a; r.n.position = p; var ax := Vector3.UP.cross(d.normalized())
		if ax.length() > .1: r.n.basis = (Basis(ax.normalized(), d.length() / 1.72) * r.n.basis).orthonormalized()
		var s := sk.position; var e := s + Vector3.UP * .8 - p
		if s.distance_to(p) < 14.0 and e.dot(d) > 0: r.near += dt; game.cam.shake = maxf(game.cam.shake, .12)
		if e.length() < 2.1 and ride == "" and sk.st not in [Skater.S.BAIL, Skater.S.RIDE] and sk.ghost <= 0: sk.vel = d.normalized() * r.v * .7 + Vector3.UP * 4.0; sk.bail("vorn"); r.near = -99.0; game.hud.msg("ÜBERROLLT! WAR DOCH NUR PAPPMACHÉ", Color(1, .5, .4))
		if r.d >= L:
			r.st = 2; r.t = 0.0; r.n.visible = false; Sfx.play("fassade", 0, 1.2); for i in 5: game.fx.dust(p + Vector3(randf_range(-1.5, 1.5), 0, randf_range(-1.5, 1.5)), 2.2)
			if r.near > 2.0: game.combo.add("Felsenflucht", 3000, true); game.hud.msg("DEM FELSEN ENTKOMMEN!", Color(1, .85, .3)); Sfx.play("crowd_3", -3)
	else:
		r.t += dt
		if r.t > 5.0: _rock_home()

# ================================================================ Hai im trockenen Wassertank, Windmaschine, Steppenläufer, Pappkameraden
var hai: MeshInstance3D
var hai_a := 0.0
var hai_t := 0.0
var fans: Array[MeshInstance3D] = []
var weeds: Array[Dictionary] = []
var pap: Array[Dictionary] = []
var pap_n := 0
var marks: Array[MeshInstance3D] = []
var last_p := Vector3.ZERO
var blast_t := 0.0
var gong_t := 18.0
var lowg := false
const DURCHSAGE := ["Ruhe am Set! Wir drehen. Irgendwas.", "Der Stuntman kommt später. Bitte übernehmen Sie.", "Quakor möchte vor 14 Uhr nicht geweckt werden", "Wer hat die Schwerkraft in Halle 1 ausgemacht?", "Szene 37, Klappe 312. Diesmal bitte mit Hose", "Das Catering bittet, nicht durchs Buffet zu grinden", "Die Diva dreht nur noch von links", "Requisite an Halle 2: Der Mops ist weg", "Explosion in drei ... ach, schon passiert"]
func _shark() -> void: hai = _part("Haiflosse", Vector3(data.hai[0], -1.6, data.hai[2]))
func _extras() -> void:
	ring_p = Vector3(data.ring[0], data.ring[1], data.ring[2]); ring_r = float(data.ring[3])
	for i in 2:
		var f := _puffs([90, 60][i], [.55, .9][i], [.85, .5][i], [Color(1, .50, .14, .75), Color(1, .75, .35, .5)][i], true); f.emission_shape = CPUParticles3D.EMISSION_SHAPE_RING; f.emission_ring_axis = Vector3.RIGHT; f.emission_ring_radius = ring_r + .1; f.emission_ring_inner_radius = ring_r - .1; f.emission_ring_height = .2; f.direction = Vector3.UP; f.spread = 14; f.initial_velocity_min = 1.0; f.initial_velocity_max = 2.4; f.gravity = Vector3(0, 2.5, 0); f.position = ring_p; add_child(f); flames.append(f)
	for q: Array in data.fans: var p := Vector3(q[0], q[1], q[2]); var n := _part("Fan", p + Vector3(-2, 0, 0)); n.position = p; n.basis = Basis(Vector3(0, 0, 1), Vector3.UP, Vector3(-1, 0, 0)); fans.append(n)
	for q: Array in data.pappen:
		var p := Vector3(q[0], q[1], q[2]); var n := _part("Pappe_%d" % (int(q[4]) + 1), p + Vector3.UP); n.position = p; pap.append({n = n, home = p, ry = deg_to_rad(q[3]), st = 0, v = Vector3.ZERO, w = Vector3.ZERO, t = 0.0, r = .62}); _stand(pap[-1]); _suns(n, p + Vector3.UP)
	for i in 3: var n := _part("Steppenlaeufer", Vector3(-20, 1, 10)); weeds.append({n = n, x = -14.0 - i * 9.0, z = 8.0 + i * 1.6, v = 3.0 + i * .7, st = 0, t = 0.0, w = Vector3.ZERO, home = Vector3(-20, 0, 10)}); n.scale = Vector3.ONE * (.9 + .2 * i)
	for i in 3: var m := _part("Pfeil", [au.p, kr.k.position, track.at(td)][i] + Vector3.UP * 3.0); m.rotation.x = PI; m.scale = Vector3.ONE * 2.2; marks.append(m)
	var wind := _puffs(60, 1.7, .5, Color(1, .92, .85, .10)); wind.position = Vector3(data.blast.b[0] - .6, 1.9, 51.1); wind.direction = Vector3.LEFT; wind.spread = 4; wind.initial_velocity_min = 14; wind.initial_velocity_max = 19; wind.gravity = Vector3.ZERO; wind.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE; wind.emission_sphere_radius = 1.0; add_child(wind)
func _stand(p: Dictionary) -> void: p.st = 0; p.t = 0.0; p.n.transform = Transform3D(Basis(Vector3.UP, p.get("ry", 0.0)), p.home)
func _kick(p: Dictionary, v: Vector3) -> void: p.st = 1; p.t = 0.0; p.v = Vector3(v.x * randf_range(.7, 1.15) + randf_range(-2, 2), randf_range(3.0, 5.5) + v.length() * .12, v.z * randf_range(.7, 1.15) + randf_range(-2, 2)); p.w = Vector3(randf_range(-9, 9), randf_range(-5, 5), randf_range(-9, 9))
func _tumble(p: Dictionary, dt: float, fl: float) -> void:
	p.t += dt; p.v.y -= 15.0 * dt * grav(p.n.position); var n: Node3D = p.n; n.position += p.v * dt
	if n.position.y < fl + .10: n.position.y = fl + .10; p.v = Vector3(p.v.x * .55, -p.v.y * .3, p.v.z * .55); p.w *= .55
	if p.w.length() > .05: var sc := n.scale; n.basis = (Basis(p.w.normalized(), p.w.length() * dt) * n.basis.orthonormalized()).scaled_local(sc)
func _knock(dt: float, b: Vector3, v: Vector3, r: float) -> void:
	for p in pap:
		if p.st == 0:
			if absf(b.y - p.home.y) < 1.6 and v.length() > 1.5 and Vector2(b.x - p.home.x, b.z - p.home.z).length() < r:
				_kick(p, v); pap_n += 1; Sfx.play("pappe", 0, randf_range(.9, 1.15))
				if ride == "": game.combo.add("Statist", 150, true)
				else: game._bonus(150)
				if pap_n == 15: game.done("pappen"); game.hud.msg("ALLE STATISTEN ENTLASSEN!", Color(1, .85, .3))
				elif pap_n % 5 == 0: game.hud.msg("PAPPKAMERADEN %d/15" % pap_n, Color(1, .8, .5))
		else:
			if p.t < 4.0: _tumble(p, dt, p.home.y)
			else: p.t += dt; if p.t > 34.0 and b.distance_squared_to(p.home) > 400.0: _stand(p)
	for w in weeds:
		var n: Node3D = w.n
		if w.st == 0:
			w.x -= w.v * dt * (1.8 if rain_t > 0 else 1.0); if w.x < -45.0: w.x = -10.0; w.z = randf_range(6.6, 11.0)
			var y := absf(sin(w.x * .8 + w.z)) * .55; n.position = Vector3(w.x, .46 * n.scale.x + y, w.z + sin(w.x * .3) * .8); var sc := n.scale; n.basis = (Basis(Vector3.BACK, w.v / .5 * dt) * n.basis.orthonormalized()).scaled_local(sc)
			if b.distance_to(n.position) < r + .5 and v.length() > 2.0: w.v0 = w.v; _kick(w, v); game.combo.add("Steppenläufer", 200, true); Sfx.play("pappe", -8, 1.5)
		else:
			_tumble(w, dt, .4); if w.t > 4.0: w.st = 0; w.v = 3.0 + randf(); w.x = -10.0
func _blast(dt: float) -> void:
	blast_t = maxf(0, blast_t - dt); var b: Dictionary = data.blast; var p := sk.position
	if sk.st not in [Skater.S.GROUND, Skater.S.AIR] or p.x < b.a[0] or p.x > b.b[0] or p.y < b.a[1] or p.y > b.b[1] or p.z < b.a[2] or p.z > b.b[2]: return
	var d := Vector3(b.d[0], b.d[1], b.d[2]); var s := sk.vel.dot(d)
	if blast_t <= 0: Sfx.play("vent", 2, .7); game.combo.add("Windmaschine", 400, true); game.hud.msg("RÜCKENWIND STÄRKE 12!", Color(.75, .9, 1)); game.cam.shake = .4
	blast_t = 2.5
	if s < 18.0: sk.vel += d * minf(26.0 * dt, 18.0 - s)
	if sk.st == Skater.S.GROUND and s > -1.0: var f := Vector3(sk.fwd.x, 0, sk.fwd.z).lerp(d, _turn(3.0, dt)).normalized(); f = (f - sk.up * f.dot(sk.up)).normalized(); sk.vel = f * sk.vel.length() * signf(sk.vel.dot(f) + .01); sk.fwd = f; sk.switch = false
func _shark_step(dt: float) -> void:
	hai_a += dt * .85; hai_t = maxf(0, hai_t - dt); var h: Array = data.hai; var p := Vector3(h[0] + cos(hai_a) * h[3], h[1], h[2] + sin(hai_a) * h[4]); var d := Vector3(-sin(hai_a) * h[3], 0, cos(hai_a) * h[4]).normalized(); hai.transform = Transform3D(Basis(d.cross(Vector3.UP), Vector3.UP, -d) * Basis(Vector3.BACK, sin(hai_a * 5.0) * .10), p)
	if hai_t <= 0 and ride == "" and sk.st in [Skater.S.GROUND, Skater.S.AIR] and Vector2(sk.position.x - p.x, sk.position.z - p.z).length() < 1.1 and sk.position.y < p.y + 1.4: hai_t = 2.0; sk._to_air(); sk.vel = Vector3(sk.vel.x, 9.0, sk.vel.z); game.combo.add("Haifischhopser", 800); game.hud.msg("SCHNAPP! DANEBEN.", Color(.6, .85, 1)); Sfx.play("maul", -2, 1.4)

# ================================================================ Studio-Express
const GAPC := 3.35
var cars: Array[MeshInstance3D] = []
var td := 0.0
var tv := 0.0
var t_wait := 5.0
var docked := true
var gone := 0.0
var t_cool := 0.0
var loop_hands := false
var hint := 0.0
var shot: SubViewport
var shot_cam: Camera3D
func _train() -> void:
	td = float(data.track.dock) * track.ds
	for i in 3: cars.append(_part("Bahn_%d" % (i + 1), track.at(td) + Vector3.UP))
	shot = SubViewport.new(); shot.size = Vector2i(520, 348); shot.render_target_update_mode = SubViewport.UPDATE_DISABLED; shot.msaa_3d = Viewport.MSAA_2X; shot.positional_shadow_atlas_size = 0; add_child(shot); shot_cam = Camera3D.new(); shot_cam.fov = 44; shot_cam.cull_mask &= ~(1 << 9); shot.add_child(shot_cam); _place_train()
func _place_train() -> void:
	for i in cars.size(): cars[i].transform = track.frame(td - i * GAPC)
func _ahead(a: float, b: float) -> float: return fposmod(b - a, track.length)
func _drive(dt: float) -> void:
	var on := ride == "bahn"; var dock := float(data.track.dock) * track.ds; var l0 := float(data.track.lift[0]) * track.ds; var l1 := float(data.track.lift[1]) * track.ds; var br := float(data.track.brake) * track.ds; t_cool = maxf(0, t_cool - dt)
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; t_cool = 3.0
	if docked:
		tv = 0
		if on or sk == null or sk.position.distance_to(track.at(dock)) > 30.0: t_wait -= dt   # wartet, solange jemand in der Nähe ist
		if on and t_wait > 1.4: t_wait = 1.4
		if t_wait <= 0: docked = false; tv = .3; gone = 0.0; Sfx.play("lift_go", -4)
	else:
		var rest := _ahead(td, dock); var sl := track.dir(td - GAPC).y; var last := td > br or td < dock
		if td > l0 - 14.0 and td < l1: tv = move_toward(tv, 8.0, dt * (4.0 if tv < 8.0 else 7.0))
		elif last: tv = move_toward(tv, minf(9.0, sqrt(2.0 * 2.0 * maxf(rest, 0.0)) + .25), dt * 15.0)
		else: tv = clampf(tv + (-sl * 9.81 - .08 - .0009 * tv * tv) * dt, 8.0, 24.0)
		if td >= dock and td <= l0 - 14.0: tv = move_toward(tv, 6.0, dt * 3.0)
		var od := td; var go := tv * dt * (3.0 if not on and rest > 25.0 and sk and sk.position.x < -44.0 and sk.position.z > 8.0 else 1.0); gone += go; td = fposmod(td + go, track.length)   # leer kommt er schneller zurück
		if gone > 40.0 and _ahead(od, dock) < 2.0 and (_ahead(td, dock) > 3.0 or rest < .06):
			td = dock; docked = true; t_wait = 8.0; tv = 0; Sfx.play("brake", -4)
			if on: ride = ""; t_cool = 4.0; sk.alight(Vector3(-56.0, .97, track.at(dock).z), Vector3(.5, 0, -.86)); return
		if on:
			var dr := float(data.track.drop) * track.ds
			if od < dr and td >= dr: _photo()
			var la := float(data.track.loop[0]) * track.ds; var lb := float(data.track.loop[1]) * track.ds
			if od < la and td >= la: loop_hands = true
			if td > la and td < lb and sk.hands < .6: loop_hands = false
			if od < lb and td >= lb and loop_hands: loop_hands = false; game.done("bahn"); game.combo.add("Looping freihändig", 1500, true); Sfx.play("crowd_3", -3)
	_place_train(); _touch_train(dt)
func _touch_train(dt: float) -> void:
	hint = maxf(0, hint - dt)
	if ride != "" or sk == null or not sk.active or sk.st in [Skater.S.BAIL, Skater.S.RIDE]: return
	var c := sk.position + sk.up * .5; var s: Vector3 = track.frame(td).origin
	if docked and hint <= 0 and t_cool <= 0 and c.distance_to(s) < 10.0 and sk.position.y < 5.0: hint = 25.0; game.hud.msg("EINSTEIGEN: vorn zur Lok rollen", Color(1, .85, .4))
	if t_cool <= 0 and c_cool <= 0 and c.distance_to(s) < (2.9 if docked else 1.7) and (docked or tv < 8.5 or sk.st == Skater.S.GRIND) and (sk.st != Skater.S.GRIND or sk.rail_sign > 0): loop_hands = false; _enter("bahn"); return
	if t_cool > 0 or docked: return
	for i in 3:
		if c.distance_to(cars[i].position + cars[i].basis.y * .5) < 1.15: sk.vel = track.dir(td) * tv * .7 + Vector3.UP * 4.0; sk.bail("hinten"); t_cool = 1.5; game.hud.msg("VOM EXPRESS ERWISCHT!", Color(1, .4, .3)); return
func _photo() -> void:
	var f := track.frame(td + 1.0); shot_cam.look_at_from_position(f * Vector3(1.5, 1.4, -3.8), f * Vector3(0, .8, .3), Vector3.UP.lerp(f.basis.y, .6).normalized()); shot_cam.environment = null; shot.render_target_update_mode = SubViewport.UPDATE_ONCE; Sfx.play("shutter", 0); game.hud.photo(shot.get_texture())

# ================================================================ Drehplan
var board: SubViewport
var rows: Array = []
var t_row := 0.0
var t_off := 0
const PLAN := [["09:00", "STAUBLOCH 2", "STRASSE", "GRINDEN AM MITTAG"], ["09:30", "QUAKOR KEHRT HEIM", "HALLE 2", "ER HAT HUNGER"], ["10:15", "MONDSÜCHTIG", "HALLE 1", "SCHWERELOS"], ["11:00", "DAS BRETT", "ÜBERALL", "DU BIST DRAN"], ["11:45", "DER HAI OHNE MEER", "TANK", "WASSER FEHLT"], ["12:30", "MITTAGESSEN", "KANTINE", "BOHNEN"], ["13:00", "FAST FERTIG", "SCHNITT", "SEIT 1987"], ["14:20", "PAPPE: DAS DRAMA", "TOR", "STATISTEN UMGEFALLEN"], ["15:00", "EXPLOSION 4", "PLATZ", "BITTE ABSTAND"], ["16:10", "KRAN KRAN KRAN", "HOF", "SCHWINDELFREI"]]
func _tafel() -> void:
	var W := 1040; var H := 400; board = SubViewport.new(); board.size = Vector2i(W, H); board.disable_3d = true; board.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(board); var bg := ColorRect.new(); bg.color = Color(.012, .014, .02); bg.size = Vector2(W, H); board.add_child(bg); var fa: Font = load("res://assets/fonts/Anton.ttf"); var fb: Font = load("res://assets/fonts/BarlowB.ttf")
	var add := func(p: Vector2, s: int, f: Font, c: Color) -> Label: var l := Label.new(); l.position = p; l.add_theme_font_override("font", f); l.add_theme_font_size_override("font_size", s); l.add_theme_color_override("font_color", c); board.add_child(l); return l
	add.call(Vector2(24, 4), 46, fa, Color(1, .80, .15)).text = "DREHPLAN"; add.call(Vector2(620, 14), 30, fb, Color(.7, .75, .8)).text = "ORT"; rows.append([add.call(Vector2(720, 8), 40, fa, Color(.5, 1, .6))])
	for i in 7:
		var y := 70.0 + i * 46.0; var st := ColorRect.new(); st.color = Color(.05, .055, .07) if i % 2 == 0 else Color(.025, .028, .036); st.position = Vector2(12, y); st.size = Vector2(W - 24, 43); board.add_child(st)
		rows.append([add.call(Vector2(26, y - 2), 34, fb, Color(1, .85, .35)), add.call(Vector2(150, y - 2), 34, fb, Color(.95, .95, .92)), add.call(Vector2(620, y - 2), 34, fb, Color(1, .85, .35)), add.call(Vector2(720, y - 2), 32, fb, Color(.55, 1, .65))])
	var q: Array = data.tafel; var mi := MeshInstance3D.new(); var qm := QuadMesh.new(); qm.size = Vector2(q[3], q[4]); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.albedo_texture = board.get_texture(); m.albedo_color = Color(1.5, 1.5, 1.5); m.disable_fog = true; qm.material = m; mi.mesh = qm; mi.position = Vector3(q[0], q[1], q[2]); add_child(mi)
	var bx := MeshInstance3D.new(); var bm := BoxMesh.new(); bm.size = Vector3(q[3] + .3, q[4] + .3, .22); bm.material = _imat("", Color(.05, .05, .055), .5, .2); bx.mesh = bm; bx.position = Vector3(q[0], q[1], q[2] - .13); add_child(bx); _lit(bx, bx.position + Vector3(0, 0, 1)); _tafel_text()
func _tafel_text() -> void:
	var sc: int = game.combo.score if game else 0; var top: int = game.best_score if game else 0; rows[0][0].text = "PUNKTE %s" % _tsd(sc)
	for i in 7:
		var z: Array = PLAN[(t_off + i) % PLAN.size()]
		if i == 6: z = ["JETZT", "REKORD SCHLAGEN", "DU", _tsd(top)]
		for j in 4: rows[i + 1][j].text = z[j]
	board.render_target_update_mode = SubViewport.UPDATE_ONCE
static func _tsd(n: int) -> String:
	var s := str(n); var o := ""
	while s.length() > 3: o = "." + s.right(3) + o; s = s.left(-3)
	return s + o

# ================================================================ Ablauf
func _physics_process(dt: float) -> void:
	super._physics_process(dt); c_cool = maxf(0, c_cool - dt); horn_t = maxf(0, horn_t - dt); ring_t = maxf(0, ring_t - dt); _drive(dt)
	if sk == null or game == null: return
	_drive_car(dt); _race(dt); _swing(dt); _fuse_step(dt); _rock_step(dt); _shark_step(dt); _blast(dt)
	var b := sk.position; var v := sk.vel; var r := .62; var q := pusher(); b = q[0]; v = q[1]; r = maxf(q[2], .62); _knock(dt, b, v, r); _ring_check(last_p + Vector3.UP * .8, sk.position + Vector3.UP * .8, false); last_p = sk.position
	var m := in_mond(sk.position)
	if m and not lowg and sk.active: game.hud.msg("SCHWERKRAFT: 45 %  ·  SPRING!", Color(.6, .85, 1)); Sfx.play("motiv", -8, .6)
	lowg = m

func pusher() -> Array:
	if ride == "auto": return [au.p, au.v, 1.5]
	return super.pusher()

func _process(dt: float) -> void:
	super._process(dt); var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO; var t := Time.get_ticks_msec() * .001; _frog_step(dt, cp); _rain_step(dt, cp)
	for f in fans: f.rotate_object_local(Vector3.BACK, dt * 17.0)
	for f in flames: f.emitting = cp.distance_squared_to(ring_p) < 6400.0 and outside(cp) > .4; f.visible = f.emitting
	for z in motifs: z.n.rotation.y = t * .8; z.h.visible = z.n.visible and ride == "kran" or z.n.visible and cp.distance_squared_to(z.p) < 1600.0
	for i in 3: var at: Vector3 = [au.p + Vector3.UP * 3.4, kr.k.position + Vector3.UP * 3.2, cars[0].position + Vector3.UP * 2.7][i]; marks[i].visible = ride == "" and outside(cp) > .4 and (docked if i == 2 else true) and cp.distance_squared_to(at) < 12000.0; marks[i].position = at + Vector3.UP * absf(sin(t * 3.0)) * .5; marks[i].rotation.y = t * 1.5
	c_lit -= dt
	if c_lit < 0:
		c_lit = .15
		if ride == "auto" or au.v.length() > .3:
			_lit(au.n, au.p + Vector3.UP * 1.2); _suns(au.n, au.p + Vector3.UP * 1.4)
			for w in wheels: _lit(w, au.p + Vector3.UP); _suns(w, au.p + Vector3.UP)
		if ride == "kran" or kr.tv.length() > .1: for n: MeshInstance3D in [kr.m, kr.k]: _lit(n, kr.k.position + Vector3.UP); _suns(n, kr.k.position + Vector3.UP)
		if rock.st == 1: _lit(rock.n, rock.n.position + Vector3.UP); _suns(rock.n, rock.n.position + Vector3.UP * 2.0)
		if not docked and cp.distance_to(cars[0].position) < 90.0:
			for c in cars: _lit(c, c.position + c.basis.y); _suns(c, c.position + c.basis.y)
	t_row -= dt
	if t_row < 0: t_row = 1.5; t_off = int(t / 6.0) % PLAN.size(); if cp.distance_to(Vector3(4, 10, -10)) < 55.0: _tafel_text()
	var live: bool = game != null and game.mode in ["run", "free"]; gong_t -= dt
	if gong_t < 0 and live: gong_t = randf_range(38, 65); Sfx.play("gong", -8); game.hud.msg(DURCHSAGE.pick_random(), Color(.8, .92, 1))
	var deep := in_cellar(cp); var mo := in_mond(cp); var fr := in_monster(cp)
	for z: String in zones:
		var on := true
		match z:
			"Fern", "West", "Turm": on = not deep or cp.x < 0.0
			"Keller": on = deep or cp.y < 36.0 and cp.x > -40.0 and (cp.z < 30.0 or cp.x > 14.0) and not mo
			"Mond": on = mo or cp.x < 26.0 and not deep
			"Monster": on = fr or not deep and (cp.x > -34.0 or cp.y > 14.0)
		for m: MeshInstance3D in zones[z]: m.visible = on
	for n: String in pzones:
		var m: MeshInstance3D = pzones[n]
		if n.begins_with("PropsKeller"): m.visible = deep or cp.distance_squared_to(Vector3(30, 0, -4)) < 900.0
		elif n.begins_with("PropsMond"): m.visible = mo or not deep and cp.distance_squared_to(Vector3(-35, 6, -30)) < 2500.0
		elif n.begins_with("PropsMonster"): m.visible = fr or not deep and cp.distance_squared_to(Vector3(20, 6, -30)) < 2500.0
func _suns(m: MeshInstance3D, p: Vector3) -> void: m.set_instance_shader_parameter("isun", (1.0 if outside(p) > .4 else .45) if _cray(p, p + sun_dir() * 60.0, 1).is_empty() else 0.0)

const SEILE := {"Lichterkette zum Tor": "Lichterkette komplett", "Wäscheleine": "Wäscheleine"}
var g_rail: Rail
var g_a := 0.0
var g_b := 0.0
var g_ok := false
func check(g: Node) -> void:
	if race_best <= 0 and g.extra.has("race"): race_best = float(g.extra.race)
	if shoot_best <= 0 and g.extra.has("kran"): shoot_best = float(g.extra.kran)
	if sk.st == Skater.S.GRIND:   # Seile der ganzen Länge nach
		if sk.rail != g_rail: g_rail = sk.rail; g_a = sk.rail_d; g_b = sk.rail_d; g_ok = false
		g_a = minf(g_a, sk.rail_d); g_b = maxf(g_b, sk.rail_d)
		if not g_ok and SEILE.has(g_rail.name) and g_b - g_a > g_rail.length * .72:
			g_ok = true
			for i in data.gaps.size(): if data.gaps[i].name == SEILE[g_rail.name]: g.gap_done(i)
	else: g_rail = null

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0; var ein: float = 1.0 if outside(c) > .4 else .35; var av: float = au.v.length()
	Sfx.loop("motor", (.85 if ride == "auto" else 0.0) * q, .62 + fmod(av, 7.5) / 7.5 * .45 + av * .022 + (.18 if au.air else 0.0))
	Sfx.loop("kran", clampf(absf(kr.wa) * .7 + absf(kr.we), 0, .8) * q * clampf(1.2 - c.distance_to(kr.k.position) / 40.0, 0, 1), .85 + absf(kr.wa) * .3)
	var e := clampf(1.0 - c.distance_to(ring_p) / 26.0, 0, 1); Sfx.loop("feuer", e * e * .8 * q * ein)
	e = clampf(1.0 - c.distance_to(Vector3(57, 2, 51)) / 32.0, 0, 1); Sfx.loop("windmaschine", clampf(e * e * .8 + (.35 if blast_t > 1.5 else 0.0), 0, 1) * q * ein)
	Sfx.loop("fels", (clampf(1.3 - c.distance_to(rock.n.position) / 40.0, 0, 1) * .95 * clampf(rock.v / 8.0, .3, 1) if rock.st == 1 else 0.0) * q, .8 + rock.v * .02)
	Sfx.loop("regen", (.75 if rain.visible else (.15 if rain_t > 0 else 0.0)) * q * (1.0 if ein > .5 else .4))
	var bn := clampf(1.0 - c.distance_to(cars[1].position) / 40.0, 0, 1); var l0 := float(data.track.lift[0]) * track.ds; Sfx.loop("bahn", bn * bn * clampf(tv / 17.0, 0, 1) * q if not docked else 0.0, .75 + tv * .028); Sfx.loop("kette", bn * bn * .7 * q if td > l0 - 8.0 and td < float(data.track.lift[1]) * track.ds and not docked else 0.0)
	Sfx.loop("wind", clampf((sk.vel.length() - 6.0) / 20.0, 0, 1) * .5 * q if sk.st == Skater.S.AIR and sk.vel.y < -9.0 or ride == "kran" else 0.0)
