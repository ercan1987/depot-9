class_name Flug
extends Level
## Level 5: Flughafen „Bodennebel International“ – Terminal, Gepäckkeller, Jumbo, Tower, Hangar.
## Selbst fahren: Propellerflugzeug mit Fallschirm, Gepäckzug. Dazu Gepäckförderband vom Check-in bis zum Karussell, Rollsteige, Strahlschub, Linienflug auf der Piste.

const P := "res://assets/flug/"
## Material: [Relief, Rauheit, Schmutz]
const TEX2 := {"terrazzo": [.7, .75, .2], "teppich2": [1, 1, .15], "decke": [1, 1, .15], "ltweiss": [1, 1, .22], "tiles": [1, .7, .25], "vorfeld": [1, .95, .3], "weg": [1, .95, .3], "hboden": [1, .85, .3], "gras": [1, 1, .2], "wellblech": [1, .8, .2], "alu": [.9, .7, .15], "fweiss": [.8, .7, .12], "fblau": [.8, .75, .12], "frot": [.8, .75, .12], "fgrau": [.9, .85, .2], "orange": [.7, .7, .1], "kran": [.8, .8, .12], "zebra": [.8, .9, .25], "schwarz": [.6, .9, .1], "stahl": [.6, .7, .1], "weissm": [.6, .8, .12], "kabine": [.7, .9, .1], "steg": [1, .85, .2], "gelb": [.6, .8, .12], "markise": [1, 1, .1], "tread": [1, .7, .25]}
const TINT2 := {"terrazzo": Vector3(.80, .77, .72), "teppich2": Vector3(1.25, 1.25, 1.25), "vorfeld": Vector3(.74, .72, .68), "weg": Vector3(1.15, 1.13, 1.10), "ltweiss": Vector3(1.35, 1.32, 1.26), "hboden": Vector3(1.1, 1.08, 1.05), "gras": Vector3(1.25, 1.2, .8), "stahl": Vector3(1.1, 1.1, 1.1), "steg": Vector3(1.2, 1.12, 1.02), "schwarz": Vector3(1, 1, 1), "gelb": Vector3(1, 1, 1), "tiles": Vector3(1, 1, 1)}
const RACE_GOAL := 45.0
const BAG_GOAL := 10
const BAG_TIME := 60.0
const PYL_GOAL := 15
const TC := Vector3(17, 0, -35)        ## Tower

var fenv: Environment
func title() -> String: return "Bodennebel International"
func over_word() -> String: return "LETZTER AUFRUF"
func subtitle() -> String: return "Der Flughafen: selbst fliegen, Koffer jagen, durchs Terminal rasen"
func word() -> String: return "JETLAG"
func floors() -> Dictionary: return {keller = "GEPÄCKKELLER", feld = "VORFELD", halle = "ABFLUGHALLE", jumbo = "JUMBO", dach = "DÄCHER", tower = "TOWER"}
func short_floors() -> Array: return ["Keller", "Vorfeld", "Halle", "Jumbo", "Dächer", "Tower"]
func album() -> Array: return [["ausweis", "Reisepässe"], ["flieger", "Goldflieger"], ["saft", "Tomatensäfte"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Reiseflughöhe", "flug_1"], ["Turbulenzen", "flug_2"], ["Handgepäck", "flug_3"], ["Startbahn West", "flug_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 50.000 Punkte", sc = 50000}, {id = "s2", text = "Pro-Score: 200.000 Punkte", sc = 200000}, {id = "s3", text = "Sick Score: 500.000 Punkte", sc = 500000},
		{id = "letters", text = "J-E-T-L-A-G: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 6 Ebenen in einem Run"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "race", text = "Flugzeug: Ringflug unter 45 s"}, {id = "koffer", text = "Gepäckzug: 10 Koffer in 60 s"}, {id = "bahn", text = "Gepäckband: vom Check-in bis aufs Karussell"}, {id = "schirm", text = "Fallschirm: Punktlandung auf dem H"},
		{id = "dive", text = "Vom Tower aufs Terminaldach"}, {id = "pylonen", text = "Räum 15 Pylonen ab"}, {id = "passe", text = "Finde alle 8 Reisepässe", kind = "ausweis"}, {id = "flieger", text = "Finde alle 6 Goldflieger", kind = "flieger"},
		{id = "saefte", text = "Finde alle 18 Tomatensäfte", kind = "saft"}, {id = "secrets", text = "Entdecke alle 10 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle 28 Gaps", kind = "gap"}]
func gap_goals() -> Dictionary: return {"Vom Tower aufs Terminal": "dive"}
func sun_dir() -> Vector3: return Vector3(-.62, .46, .64).normalized()

func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 4.0); g.call("sun_dir", sun_dir()); g.call("sun_col", Vector3(1.32, .98, .62)); g.call("gate_glow", 0.0)
	for k: Array in [["hall", "halle"], ["yard", "feld"], ["cellar", "keller"], ["roof", "hoch"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", _sky_yaw()); m.set_shader_parameter("gain", 1.15); m.set_shader_parameter("lift", 0.0); e.fog_light_energy = .42; fenv = e
func _sky_yaw() -> float: var s := sun_dir(); return float(data.sun_u) - (atan2(s.z, s.x) / TAU + .5)

func in_cellar(p: Vector3) -> bool: return p.y < -.35 and p.x > -50.2 and p.x < 8.2 and p.z > -40.2 and p.z < -5.8
func in_term(p: Vector3) -> bool: return p.x > -56.1 and p.x < 6.1 and p.z > -50.1 and p.z < -19.8 and p.y > -.4 and p.y < 15.75
func in_cabin(p: Vector3) -> bool: return p.x > -34.0 and p.x < 14.6 and p.y > 4.3 and Vector2(p.y - 5.7, p.z - 16.0).length() < 3.1
func in_hangar(p: Vector3) -> bool: return p.x > 28.1 and p.x < 59.9 and p.z > -49.7 and p.z < -18.3 and p.y < 15.8 - (21.8 - sqrt(maxf(475.2 - (p.x - 44.0) * (p.x - 44.0), 0.0)))
func off_field(p: Vector3) -> bool: return absf(p.x) > 62.6 or p.z < -52.6 or p.z > 60.6
func outside(p: Vector3) -> float: return 0.0 if in_cellar(p) or in_term(p) or in_cabin(p) else (.5 if in_hangar(p) else 1.0)
func on_roof(_p: Vector3) -> bool: return false
func probe_at(p: Vector3) -> Vector3: return p
func ambient(p: Vector3) -> PackedVector3Array:   # Terminal ist sehr hell: Figur und Fahrzeuge sonst überstrahlt
	var a := super.ambient(p)
	if in_term(p) or in_cabin(p):
		for i in 6: a[i] *= .36
	return a
func floor_of(p: Vector3) -> String:
	if p.y < -.9 and p.x < 27.0 and p.z < -5.8: return "keller"
	if p.y > 24.0 and Vector2(p.x - TC.x, p.z - TC.z).length() < 9.0: return "tower"
	if p.x > -46.0 and p.x < 19.0 and absf(p.z - 16.0) < 23.0 and p.y > 3.9: return "jumbo"
	if p.y > 13.0 and p.x < 7.0 and p.z < -19.0 or p.y > 8.6 and p.x > 27.6 and p.z < -17.6: return "dach"
	return "halle" if in_term(p) else "feld"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 6
func floor_entered(g: Node, f: String) -> void:
	if tipp < 3 and ride == "" and f in ["feld", "keller"]: tipp += 1; g.hud.msg("Tipp: Rotes Flugzeug am Ende der Startbahn · gelber Gepäckzug am Vorfeld" if f == "feld" else "Tipp: Das Gepäckband führt durchs Röntgengerät nach oben", Color(1, .9, .6))
var tipp := 0
func floor_stay(_g: Node, _f: String) -> void: pass
func eye(cp: Vector3) -> Array:
	var k := outside(cp)
	if fenv: fenv.fog_light_color = Color(.98, .80, .60) if k > .3 else Color(.42, .36, .29)
	return [lerpf(1.35 if in_cellar(cp) else .64, .98, clampf(k * 1.4, 0, 1)), lerpf(.006, .0013, k), 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_cellar(cp) else 0.0; var h := 1.0 if in_term(cp) or in_cabin(cp) else 0.0; return {amb_cellar = c * .8, amb_halle = h * .8, amb_flug = (1.0 - maxf(c, h)) * .85}
func title_cam(t: float) -> Array: var a := t * .05 + .6; return [Vector3(-10 + sin(a) * 49.0, 17.0 + sin(a * 1.7) * 6.0, 18 + cos(a) * 36), Vector3(-10 + sin(a + 2.7) * 12, 6.0, -4 + cos(a + 2.5) * 8)]
func bounds(p: Vector3) -> Array: return [Vector2(-900, -900), Vector2(900, 900)] if off_field(p) else [Vector2(-61.7, -51.7), Vector2(61.7, 59.7)]
func lost(p: Vector3) -> bool:
	if sk and sk.st == Skater.S.RIDE: return false
	var weg := off_field(p) and (p.y < .4 or sk.st in [Skater.S.GROUND, Skater.S.GRIND])
	if weg and game: game.hud.msg("WIESE! ZURÜCK AUFS ROLLFELD", Color(.7, 1, .6))
	return weg or p.y < -12.0 or p.y > 140.0
func guides() -> Array: return _guides
func halfpipes() -> Array: return _pipes
func wood_lips() -> Array: return ["Halfpipe", "Hallen-Quarter"]
func warm_pos() -> Vector3: return Vector3(-20, 1.4, -10)
var _guides := []
var _pipes := []

func _ready() -> void:
	load_data(P); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); _horizon(); _items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _lift(); lift_parts[-1].visible = false; lift_parts[-2].visible = false
	_panels(); _field(); _lights(); _belts(); _carousel(); _foerder(); _plane(); _tore(); _rings(); _tug(); _pylons(); _dynamics(); _tafel()
	for q: Dictionary in data.halfpipes: _pipes.append([Vector3(q.c[0], q.c[1], q.c[2]), Vector2(q.h[0], q.h[1]), float(q.top)])
	for q: Dictionary in data.guides: _guides.append([Vector3(q.p[0][0], q.p[0][1], q.p[0][2]), Vector2(q.p[1][0], q.p[1][1]), Vector3(q.d[0], q.d[1], q.d[2]), float(q.w)])
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func open_gate() -> bool: return false
func reset_extra() -> void:
	lift_i = 0; lift_y = stops[0]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose(); ride = ""; _race_end(""); _plane_home(); _tug_home(); _bags_home(); _chute_off(); bd_run = false; pyl_n = 0; piep_n = 0
	for p in pyl: _stand(p)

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
				elif n.begins_with("neon_"): m.set_shader_parameter("emit", Vector3(3.0, 2.7, 2.2)); m.set_shader_parameter("flick", 0.0)
				else:
					var c: Array = TEX2.get(n, TEX.get(n, [1, 1, .35])); m.set_shader_parameter("albedo_tex", tex(n, "c")); m.set_shader_parameter("normal_tex", tex(n, "n")); m.set_shader_parameter("rough_tex", tex(n, "r"))
					m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT2.get(n, TINT.get(n, Vector3.ONE))); m.set_shader_parameter("metal", .2 if n in ["steel", "stahl", "alu"] else 0.0)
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
	for q: Array in data.bauten:   # ferne Hallen: nur das Flugzeug kommt hin
		var b := StaticBody3D.new(); b.set_meta("surf", "wall"); b.collision_layer = 4; var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(q[1] - q[0], q[4], q[3] - q[2]); cs.shape = bx; b.add_child(cs); b.position = Vector3((q[0] + q[1]) * .5, q[4] * .5, (q[2] + q[3]) * .5); add_child(b)

func _item_material(o: BaseMaterial3D) -> ShaderMaterial:
	var x := super._item_material(o); var n := o.resource_name
	if n.begins_with("T_"): x.set_shader_parameter("albedo_tex", tex(n.substr(2), "c")); x.set_shader_parameter("tint", Color(1.1, 1.1, 1.1)); x.set_shader_parameter("rough", .5)
	if n == "Birne": x.set_shader_parameter("glow", Vector3(3.4, 2.4, 1.2))
	if n == "LichtG": x.set_shader_parameter("glow", Vector3(.4, 2.8, .8))
	if n == "LichtP": x.set_shader_parameter("glow", Vector3(2.8, 1.1, .2))
	return x

func _part(mesh: String, at: Vector3, parent: Node = self) -> MeshInstance3D:
	var m := MeshInstance3D.new(); m.mesh = item_mesh[mesh]; parent.add_child(m); _lit(m, at); m.set_instance_shader_parameter("isun", 1.0 if outside(at) > .6 else 0.0); return m
func _cray(a: Vector3, b: Vector3, mask := 5) -> Dictionary: var q := PhysicsRayQueryParameters3D.create(a, b, mask); q.hit_back_faces = false; return get_world_3d().direct_space_state.intersect_ray(q)
func _above(p: Vector3) -> float: var h := _cray(p + Vector3.UP * .3, p + Vector3.DOWN * 90.0); return p.y - h.position.y if h else p.y
static func _sec(t: float) -> String: return ("%d:%04.1f" % [int(t) / 60, fmod(t, 60.0)]).replace(".", ",")
static func _turn(v: float, dt: float) -> float: return 1.0 - exp(-dt * v)

# ================================================================ Scheiben, Wiese, Befeuerung
func _panels() -> void:
	for art in 3:
		var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var any := false
		for q: Array in data.glas:
			if int(q[4]) != art: continue
			any = true; var v: Array[Vector3] = []
			for i in 4: v.append(Vector3(q[i][0], q[i][1], q[i][2]))
			var n := (v[1] - v[0]).cross(v[3] - v[0]).normalized()
			for i: int in [0, 1, 2, 0, 2, 3]: st.set_normal(n); st.add_vertex(v[i])
		if not any: continue
		var m := ShaderMaterial.new(); m.shader = load("res://shaders/glas.gdshader"); m.set_shader_parameter("tint", [Color(.55, .85, .82), Color(.35, .5, .62), Color(.55, .65, .85)][art]); m.set_shader_parameter("dens", [.10, .07, .05][art]); var mi := MeshInstance3D.new(); mi.mesh = st.commit(); mi.material_override = m; mi.sorting_offset = -4 + art; add_child(mi)

func _field() -> void:
	var m := ShaderMaterial.new(); m.shader = load("res://shaders/wiese.gdshader"); m.set_shader_parameter("noise_tex", grime); m.set_shader_parameter("sky_tex", load(P + "sky.jpg")); m.set_shader_parameter("sky_yaw", _sky_yaw()); m.set_shader_parameter("sky_gain", 1.15); var bx := PackedVector4Array(); var bh := PackedFloat32Array()
	for q: Array in data.bauten + [[-56.0, 6.0, -50.0, -20.0, 16.0], [28.0, 60.0, -50.0, -18.0, 13.0], [13.0, 21.0, -39.0, -31.0, 28.0]]: bx.append(Vector4(q[0], q[2], q[1], q[3])); bh.append(q[4])
	m.set_shader_parameter("bau", bx); m.set_shader_parameter("bau_h", bh); m.set_shader_parameter("bau_n", bx.size())
	for q: Array in [[-1000, -62, -1000, 1000, 24, 40], [62, 1000, -1000, 1000, 24, 40], [-62, 62, -1000, -52, 4, 24], [-62, 62, 60, 1000, 4, 24]]:
		var mi := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(q[1] - q[0], q[3] - q[2]); pm.subdivide_width = q[4]; pm.subdivide_depth = q[5]; pm.material = m; mi.mesh = pm; mi.position = Vector3((q[0] + q[1]) * .5, -.06, (q[2] + q[3]) * .5); mi.extra_cull_margin = 8.0; add_child(mi)

var lampen: MultiMesh
func _halos(list: Array, size: float) -> MultiMesh:
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; var q := QuadMesh.new(); q.size = Vector2(size, size); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.blend_mode = BaseMaterial3D.BLEND_MODE_ADD; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED; sm.billboard_keep_scale = true; sm.vertex_color_use_as_albedo = true; sm.albedo_texture = Fx.soft_tex(); sm.disable_fog = true; q.material = sm; mm.mesh = q; mm.instance_count = list.size()
	for i in list.size(): mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * float(list[i][2])), list[i][0])); mm.set_instance_color(i, list[i][1])
	var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; add_child(mi); return mm
func _lights() -> void:
	var l := []
	for q: Array in data.lichter:
		var far := 1.0 + clampf((absf(q[0]) - 60.0) / 90.0, 0, 2.4); l.append([Vector3(q[0], q[1] + .1, q[2]), [Color(1, .85, .55, .75), Color(.25, .5, 1, .9), Color(1, .25, .15, .9)][int(q[3])], far])
	lampen = _halos(l, .9)

# ================================================================ Rollsteige und Kofferbänder
var belts: Array[Dictionary] = []
var bags: Array[Dictionary] = []      ## Koffer auf den Bändern
func _belts() -> void:
	for d: Dictionary in data.belts:
		var a := Vector3(d.a[0], d.a[1], d.a[2]); var b := Vector3(d.b[0], d.b[1], d.b[2]); var e := (b - a).normalized(); var s := Vector3(e.x, 0, e.z).normalized().cross(Vector3.UP); var w: float = d.w * .5; var up := Vector3.UP * .02; var L := a.distance_to(b)
		var mv := Mall.Belt.new(); mv.v = e * float(d.v); mv.body = StaticBody3D.new(); mv.body.collision_layer = 4; mv.body.set_meta("surf", "metal"); mv.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); var f := PackedVector3Array(); Park._quad(f, a - s * w + up, b - s * w + up, b + s * w + up, a + s * w + up, Vector3.UP); sh.set_faces(f); cs.shape = sh; mv.body.add_child(cs); add_child(mv.body); movers.append(mv)
		var n := int(round(L / .30)); var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = item_mesh.Band; mm.instance_count = n; var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; mi.custom_aabb = AABB(a, Vector3.ZERO).expand(b).grow(1.4); add_child(mi); var am := amb6((a + b) * .5 + Vector3.UP)
		for i in 6: mi.set_instance_shader_parameter("ia%d" % i, am[i])
		belts.append({a = a, b = b, mm = mm, mi = mi, n = n, gap = L / n, L = L, v = float(d.v), w = float(d.w), e = e, t = 0.0})
		if a.y < -1.0 and b.y < -1.0:
			for i in 5: var q := _part("Koffer_%d" % (i % 4 + 1), a + Vector3.UP); q.scale = Vector3.ONE * .72; bags.append({n = q, b = belts.size() - 1, s = L * i / 5.0, st = 0, v = Vector3.ZERO, w = Vector3.ZERO, t = 0.0, r = .75})
func _roll(dt: float, cp: Vector3) -> void:
	for d in belts:
		d.t = fposmod(d.t + d.v * dt, d.gap); var near: bool = cp.distance_squared_to((d.a + d.b) * .5) < 2300.0; d.mi.visible = near
		if not near: continue
		var mm: MultiMesh = d.mm; var bs := Basis(d.e.cross(Vector3.UP).normalized() * d.w, Vector3.UP, -d.e); bs.y = bs.x.normalized().cross(d.e)
		for i in int(d.n): mm.set_instance_transform(i, Transform3D(bs, d.a + d.e * (i * d.gap + d.t) + Vector3.UP * .015))

# ================================================================ Gepäckkarussell
var disc: Mover
var disc_a := 0.0
var disc_c := Vector3.ZERO
func _carousel() -> void:
	disc_c = Vector3(data.disc.c[0], data.disc.c[1], data.disc.c[2]); var f := PackedVector3Array(); var R := float(data.disc.r)
	Park._disc(f, R, 0.0, 40)
	for i in 16: var a := TAU * i / 16; var b := TAU * (i + 1) / 16; Park._quad(f, Vector3(cos(a), 0, sin(a)) * 1.35, Vector3(cos(b), 0, sin(b)) * 1.35, Vector3(cos(b) * .6, .62, sin(b) * .6), Vector3(cos(a) * .6, .62, sin(a) * .6), Vector3(cos(a), .8, sin(a)))
	disc = Mover.new(); disc.body = StaticBody3D.new(); disc.body.collision_layer = 4; disc.body.set_meta("surf", "metal"); disc.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.set_faces(f); cs.shape = sh; disc.body.add_child(cs); add_child(disc.body); movers.append(disc); disc.node = _part("Karussell", disc_c + Vector3(3, 1, 0)); disc.fling = 1.3
	for i in 5: var a := TAU * i / 5.0 + .3; var k := _part("Koffer_%d" % (i % 4 + 1), disc_c + Vector3.UP, disc.node); k.position = Vector3(cos(a), 0, sin(a)) * 1.85; k.rotation.y = -a + PI / 2; k.scale = Vector3.ONE * .7
	_spin(0); _spin(0)
func _spin(dt: float) -> void: disc_a += dt * 1.25; disc.set_to(Transform3D(Basis(Vector3.UP, -disc_a), disc_c))

# ================================================================ Selbst fahren: gemeinsamer Teil
var ride := ""                 ## "", "flug", "zug"
var c_cool := 0.0
var c_lit := 0.0
var horn_t := 0.0
func on_track() -> bool: return false
func ride_label() -> String: return {flug = "Rundflug", zug = "Gepäckzugfahrt"}.get(ride, "Mitfahrt")
func ride_hint() -> String: return {flug = "FLUGZEUG!  ▲ steigen · ▼ sinken · ◀ ▶ Kurve · Leertaste Absprung mit Schirm", zug = "GEPÄCKZUG!  ▲ Vollgas · ▼ zurück · L Hupe · Leertaste Absprung"}.get(ride, "")
func seat() -> Transform3D:
	match ride:
		"flug": var t: Transform3D = pl.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, 1.62, .66))
		"zug": var t: Transform3D = tug.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, .54, .46))
	return sk.transform
func ride_speed() -> float: return pl.v if ride == "flug" else tug.v.length()
func ride_cam() -> Vector3: return Vector3(9.8, 3.0, 1.0) if ride == "flug" else Vector3(5.6, 2.5, .9)
func leave_ride() -> void:
	if ride == "flug": chute_wait = .30; pl.idle = 0.0; _race_end("RINGFLUG ABGEBROCHEN")
	if ride == "zug": tug.idle = 0.0
	ride = ""; c_cool = 1.8
func _enter(r: String) -> void: ride = r; sk.board_ride(); c_cool = .5
func _face(a: float) -> Vector3: return Vector3(sin(a), 0, cos(a))
func hud_line() -> String:
	match ride:
		"flug":
			if race_t < 0: return "%d m  ·  %d km/h  ·  Start: erster Ring" % [int(pl.p.y), int(pl.v * 7)] + ("  ·  Bestzeit %s" % _sec(race_best) if race_best > 0 else "")
			return "RING %d/%d   %s" % [gi, gates.size(), _sec(race_t)]
		"zug":
			if bag_t < 0: return "Koffer einsammeln: der erste startet die Uhr" + ("  ·  Rekord %d" % bag_best if bag_best > 0 else "")
			return "KOFFER %d/%d   noch %s" % [carts.size(), BAG_GOAL, _sec(maxf(BAG_TIME - bag_t, 0))] if bag_t < BAG_TIME else "KOFFER %d" % carts.size()
	if bd_run and bd_max > 24.0: return "GEPÄCKBAND  %d / %d m   ·   ▼ halten = stehen bleiben und mitfahren" % [int(bd_max), int(bd.L)]
	return "FALLSCHIRM  %d m   ◀ ▶ lenken · ▲ schneller · ▼ bremsen" % int(_above(sk.position)) if chute_on else ""

# ================================================================ Propellerflugzeug „Hummel“
var pl := {}
var prop: MeshInstance3D
var smoke: CPUParticles3D
var warn_t := 0.0
func _plane() -> void:
	var q: Array = data.plane; pl = {n = _part("Flieger", Vector3(q[0], 2, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3])}; prop = _part("Propeller", Vector3(q[0], 2, q[2]), pl.n); prop.position = Vector3(0, 1.42, -2.08); _plane_home()
	var dm := StandardMaterial3D.new(); dm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; dm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; dm.cull_mode = BaseMaterial3D.CULL_DISABLED; dm.albedo_color = Color(.75, .68, .55, .16); var d := MeshInstance3D.new(); var cm := CylinderMesh.new(); cm.top_radius = 1.19; cm.bottom_radius = 1.19; cm.height = .004; cm.radial_segments = 32; cm.rings = 0; cm.material = dm; d.mesh = cm; d.rotation.x = PI / 2; prop.add_child(d); d.name = "Schleier"
	smoke = CPUParticles3D.new(); smoke.amount = 70; smoke.lifetime = 2.2; smoke.local_coords = false; var qm := QuadMesh.new(); qm.size = Vector2(.8, .8); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.vertex_color_use_as_albedo = true; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; sm.albedo_texture = Fx.soft_tex(); qm.material = sm; smoke.mesh = qm; smoke.gravity = Vector3(0, .15, 0); smoke.initial_velocity_max = .3; smoke.spread = 180; smoke.angle_max = 360
	var cv := Curve.new(); cv.add_point(Vector2(0, .35)); cv.add_point(Vector2(1, 2.4)); smoke.scale_amount_curve = cv; var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .1, 1.0]); g.colors = PackedColorArray([Color(1, .95, .9, 0), Color(1, .93, .86, .34), Color(1, .9, .82, 0)]); smoke.color_ramp = g; smoke.emitting = false; add_child(smoke)
func _plane_home() -> void: au_on = false; pl.p = pl.home; pl.a = pl.ha; pl.v = 0.0; pl.vy = 0.0; pl.w = 0.0; pl.pitch = 0.0; pl.roll = 0.0; pl.air = false; pl.idle = 0.0; pl.top = 0.0; pl.n.visible = true; _plane_pose(); _lit(pl.n, pl.p + Vector3.UP * 2.0); pl.n.set_instance_shader_parameter("isun", 1.0)
func _plane_pose() -> void:
	var f := _face(pl.a); pl.n.transform = Transform3D(Basis(f.cross(Vector3.UP), Vector3.UP, -f) * Basis(Vector3.RIGHT, pl.pitch) * Basis(Vector3.BACK, pl.roll), pl.p)
func _fly(dt: float) -> void:
	var on := ride == "flug"; warn_t = maxf(0, warn_t - dt)
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8
	if not on:
		if _linie(dt): return
		pl.idle += dt
		if pl.air:   # führerlos: steigt davon und steht danach wieder am Start
			pl.p += (_face(pl.a) * cos(.25) + Vector3.UP * sin(.25)) * pl.v * dt; pl.pitch = lerpf(pl.pitch, .25, _turn(2, dt)); pl.roll *= exp(-dt * 2.0); _plane_pose()
			if pl.idle > 6.0: _plane_home()
		elif pl.v > .1:
			pl.v = move_toward(pl.v, 0, dt * 9.0); var h := _cray(pl.p + Vector3.UP * 1.0, pl.p + _face(pl.a) * (2.6 + pl.v * dt) + Vector3.UP * 1.0)
			if h: pl.v = 0.0
			else: pl.p += _face(pl.a) * pl.v * dt; _plane_pose()
		elif pl.idle > 12.0 and pl.p.distance_squared_to(pl.home) > 4.0 and (sk == null or sk.position.distance_to(pl.p) > 14.0): _plane_home()
		if sk and sk.active and c_cool <= 0 and ride == "" and not pl.air and pl.v < 1.0 and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = pl.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 2.3 and l.z > -1.9 and l.z < 2.4 and absf(l.y) < 2.6: _enter("flug"); pl.v = maxf(pl.v, 2.0); pl.top = 0.0; Sfx.play("anlasser", -2)
		return
	var tx: float = sk.inp.dir.x; var up: bool = sk.inp.dir.y < -.3; var dn: bool = sk.inp.dir.y > .3; var f := _face(pl.a); var turbo := sk.has("Turbo"); var p: Vector3 = pl.p; pl.top = maxf(pl.top, p.y)
	if not pl.air:
		pl.v = move_toward(pl.v, 0.0 if dn else 24.0, dt * (13.0 if dn else 8.0)); pl.w = lerpf(pl.w, tx * clampf(pl.v / 7.0, 0, 1) * 1.15, _turn(5, dt)); pl.a -= pl.w * dt; pl.pitch = lerpf(pl.pitch, .0, _turn(5, dt)); pl.roll = lerpf(pl.roll, 0.0, _turn(6, dt)); f = _face(pl.a); p += f * pl.v * dt
		var g := _cray(p + Vector3.UP * 1.1, p + Vector3.DOWN * .7)
		if g and g.normal.y > .75: p.y = g.position.y
		elif off_field(p) and p.y < .5: p.y = 0.0
		else: pl.air = true; pl.pitch = -.1
		if pl.v > 15.0 and up or pl.v > 19.0 and not dn: pl.air = true; pl.pitch = maxf(pl.pitch, .06); game.hud.msg("ABGEHOBEN!", Color(.7, .95, 1)); Sfx.play("crowd_1", -6)
	else:
		var tp := .62 if up else (-.62 if dn else 0.0); var gh := _above(p)
		if not up and not dn and gh < 5.0: tp = .10
		if dn: tp = maxf(tp, -clampf((gh - .2) * .16 + .05, .05, .62))   # vor dem Boden abfangen
		if p.y > 56.0: tp = minf(tp, (60.0 - p.y) * .06)
		var d := Vector2(p.x + 5.0, p.z)
		if d.length() > 185.0:
			var e := angle_difference(pl.a, atan2(-d.x, -d.y)); if absf(e) > .3: tx = -signf(e)
			if warn_t <= 0: warn_t = 5.0; game.hud.msg("ENDE DES LUFTRAUMS – UMKEHREN", Color(1, .7, .4))
		pl.pitch = lerpf(pl.pitch, tp, _turn(2.8, dt)); pl.w = lerpf(pl.w, tx * 1.40, _turn(3.6, dt)); pl.a -= pl.w * dt; pl.roll = lerpf(pl.roll, -pl.w * .68, _turn(5, dt)); pl.v = move_toward(pl.v, (29.0 if turbo else 23.0) - 8.0 * sin(pl.pitch), dt * 9.0); f = _face(pl.a); p += (f * cos(pl.pitch) + Vector3.UP * sin(pl.pitch)) * pl.v * dt
		if pl.v < 9.0: p.y -= (9.0 - pl.v) * .5 * dt
		var g := _cray(p + Vector3.UP * 1.3, p - Vector3.UP * .06); var gy := -99.0
		if g and g.normal.y > .7: gy = g.position.y
		elif off_field(p) and p.y < .02: gy = 0.0
		if gy > -90:
			p.y = gy
			if dn and not off_field(p):
				pl.air = false; Sfx.play("quietsch", -4); game.fx.dust(p, .8)
				if pl.top > 12.0: pl.top = 0.0; game.combo.add("Butterweiche Landung" if p.z > 45.0 else "Außenlandung", 1500, true); game.hud.msg("GELANDET", Color(.7, 1, .7))
			else:
				pl.pitch = maxf(pl.pitch, .16); p.y += .05
				if warn_t < 4.0: Sfx.play("quietsch", -10)
	# Hindernisse: Nase, Flügelspitzen, Fahrwerk
	var s := f.cross(Vector3.UP); var fw := f * cos(pl.pitch) + Vector3.UP * sin(pl.pitch); var rb := s.rotated(f, -pl.roll)
	for q: Array in [[Vector3.UP * 1.45, 2.3], [rb * 3.3 + Vector3.UP * 2.0, 1.4], [-rb * 3.3 + Vector3.UP * 2.0, 1.4], [Vector3.UP * 2.6, 1.5], [Vector3.UP * .7, 1.9]]:
		var o: Vector3 = pl.p + q[0]; var e: Vector3 = p + q[0] + fw * q[1]; var h := _cray(o - fw * .6, e)
		if h.is_empty() or h.normal.y > .7 and not pl.air: continue
		var into: float = -fw.dot(h.normal)
		if into > .55 and pl.v > 7.0 or pl.v > 7.0 and h.normal.y < -.6: _crash(h.normal); return
		p += h.normal * (.06 + (e - h.position).dot(-h.normal)) if (e - h.position).dot(-h.normal) > 0 else Vector3.ZERO
		if h.normal.y > .5: pl.pitch = maxf(pl.pitch, .25)
		elif absf(h.normal.y) < .5: pl.a += clampf(angle_difference(pl.a, atan2((f + h.normal * into * 1.3).x, (f + h.normal * into * 1.3).z)), -.12, .12); if pl.v < 7.0: pl.v = minf(pl.v, 2.0)
		if warn_t < 4.4: warn_t = 5.0; Sfx.play("rumms", -6); game.cam.shake = .6
	pl.p = p; _plane_pose()
func _crash(n: Vector3) -> void:
	var c: Vector3 = pl.p + Vector3.UP * 1.5; Sfx.play("krach", 2); game.cam.shake = 1.0; game.fx.burst(c, Color(1, .6, .2)); game.fx.ring(c, Color(1, .6, .2), 6.0)
	for i in 7: game.fx.dust(c + Vector3(randf() - .5, randf() - .5, randf() - .5) * 2.5, 1.0)
	ride = ""; c_cool = 2.5; _race_end(""); game.hud.msg("BRUCHLANDUNG!", Color(1, .4, .3)); sk.position += n * 1.2; sk.vel = Vector3(n.x, 0, n.z) * 4.0 + Vector3.UP * 4.5; sk.bail("hinten"); _plane_home()

# ---------- Ringflug
var gates: Array[Dictionary] = []
var gi := 0
var gs := 0.0
var race_t := -1.0
var race_best := 0.0
var r_now: MeshInstance3D
var r_next: MeshInstance3D
var r_arrow: MeshInstance3D
func _rings() -> void:
	for q: Array in data.ringe: gates.append({p = Vector3(q[0], q[1], q[2]), d = Vector3(q[3], 0, q[4]).normalized(), r = float(q[5])})
	r_now = _part("Ring", gates[0].p); r_next = _part("Ring", gates[1].p); r_arrow = _part("Pfeil", gates[0].p); _ring_to(0); r_now.visible = false; r_next.visible = false; r_arrow.visible = false
func _ring_pose(m: MeshInstance3D, i: int, k: float) -> void:
	var g := gates[i]; var d: Vector3 = g.d; m.transform = Transform3D(Basis(d.cross(Vector3.UP), Vector3.UP, -d).scaled_local(Vector3.ONE * float(g.r) / 4.0 * k), g.p); _lit(m, g.p, Color(1, .75, .25, .8) if k >= 1.0 else Color(.5, .8, 1, .25)); m.set_instance_shader_parameter("isun", 1.0)
func _ring_to(i: int) -> void:
	gi = i; _ring_pose(r_now, i, 1.0); r_next.visible = i + 1 < gates.size() and ride == "flug"
	if i + 1 < gates.size(): _ring_pose(r_next, i + 1, .8)
	gs = (pl.p - gates[i].p).dot(gates[i].d)
func _race_end(t: String) -> void:
	if race_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	race_t = -1.0
	if r_now: _ring_to(0)
func _race(dt: float) -> void:
	var on := ride == "flug"; r_now.visible = on; r_arrow.visible = on; r_next.visible = on and gi + 1 < gates.size()
	if not on: return
	if race_t >= 0: race_t += dt
	var g := gates[gi]; var c: Vector3 = pl.p + Vector3.UP * 1.5; var e: Vector3 = c - g.p; var s := e.dot(g.d); var o := gs; gs = s; var rad: float = (e - g.d * s).length()
	var to: Vector3 = g.p - c; var tn := to.normalized() if to.length() > .5 else Vector3(g.d); r_arrow.position = c + Vector3.UP * 3.6; var sd := tn.cross(Vector3.UP).normalized(); r_arrow.basis = Basis(sd, tn, sd.cross(tn)).orthonormalized().scaled(Vector3.ONE * 1.7); r_now.rotate_object_local(Vector3.BACK, dt * .6)
	if o < 0 and s >= 0 and s < 5.0:
		if rad < g.r + .6:
			if gi == 0 and race_t < 0: race_t = 0.0; game.hud.msg("RINGFLUG LÄUFT!", Color(.5, 1, .7))
			Sfx.play("ring", -2, 1.0 + gi * .035); game.fx.ring(g.p, Color(1, .85, .4), 9.0); game._bonus(250); game.combo.grow(120)
			if gi == gates.size() - 1:
				var t := race_t; race_t = -1.0; var best := race_best <= 0 or t < race_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Ringflug", 6000 if t < RACE_GOAL else 2500, true)
				if best: race_best = t; game.extra.race = t; game._save()
				if t < RACE_GOAL: game.done("race")
				_ring_to(0); return
			_ring_to(gi + 1)
		elif race_t >= 0: game.hud.msg("RING VERPASST – UMKEHREN", Color(1, .6, .4))

# ================================================================ Fallschirm
var chute: Node3D
var chute_on := false
var chute_wait := -1.0
var chute_k := 0.0
var jump_was := false
func _chute_off() -> void: chute_on = false; chute_wait = -1.0; chute_k = 0.0; if chute: chute.visible = false
func _chute(dt: float) -> void:
	if sk == null: return
	var air := sk.st == Skater.S.AIR; var press: bool = sk.inp.jump_down and not jump_was; jump_was = sk.inp.jump_down
	if chute_on:
		if not air:
			chute_on = false; Sfx.play("schirm", -8, .8)
			if sk.st == Skater.S.GROUND: _touchdown()
		else:
			var v := sk.vel; var h := Vector3(v.x, 0, v.z); var sp := h.length(); var d := h / sp if sp > .2 else Vector3(sk.fwd.x, 0, sk.fwd.z).normalized(); d = d.rotated(Vector3.UP, -sk.inp.dir.x * 1.9 * dt); var sink := -3.2 if sk.inp.dir.y > .3 else -2.6; var tgt := 12.0 if sk.inp.dir.y < -.3 else (1.6 if sk.inp.dir.y > .3 else 6.0)
			sp = move_toward(sp, tgt, dt * (9.0 if sp > tgt else 5.0)); var vy := v.y; if vy < sink: vy = move_toward(vy, sink, dt * 48.0)
			sk.vel = Vector3(d.x * sp, vy, d.z * sp); sk.fwd = d; sk.up = Vector3.UP; sk.spin_v = 0.0; sk.spin_acc = 0.0; sk.switch = false; sk.combo.grow(60.0 * dt)
	elif air and sk.ghost <= 0:
		if chute_wait >= 0:
			chute_wait -= dt
			if chute_wait < 0 and _above(sk.position) > 4.0: _open()
		elif press and sk.vel.y < 1.0 and sk.air_t > .35 and _above(sk.position) > 7.5: _open()
	elif not air: chute_wait = -1.0
	chute_k = move_toward(chute_k, 1.0 if chute_on else 0.0, dt * (3.4 if chute_on else 2.4)); chute.visible = chute_k > .01
	if chute.visible:
		var p := sk.position; var k := smoothstep(0, 1, chute_k); var bank: float = sk.inp.dir.x * .22 if chute_on else 0.0; var f := Vector3(sk.fwd.x, 0, sk.fwd.z).normalized(); chute.basis = (Basis(f.cross(Vector3.UP), Vector3.UP, -f) * Basis(Vector3.BACK, -bank)).scaled_local(Vector3(k, .4 + .6 * k, k)) if chute_on else chute.basis.orthonormalized().scaled_local(Vector3(1.0, maxf(k, .05), 1.0))
		chute.position = p + Vector3.UP * (-1.5 * (1.0 - k)) if chute_on else chute.position + Vector3(0, -2.4, 0) * dt
func _open() -> void: chute_wait = -1.0; chute_on = true; chute_k = 0.02; Sfx.play("schirm"); sk.combo.add("Fallschirm", 400); game.hud.msg("FALLSCHIRM!  ◀ ▶ lenken · ▼ bremsen", Color(1, .85, .5)); game.cam.shake = .5; sk.pop_buf = 0.0
func _touchdown() -> void:
	var h: Array = data.heli; var p := sk.position; var d := Vector2(p.x - h[0], p.z - h[2]).length()
	if absf(p.y - h[1]) < .6 and d < h[3]:
		var k: float = 1.0 - d / h[3]; game.combo.add("Punktlandung", 1500 + int(k * 3500), true); game.hud.msg("PUNKTLANDUNG  %s m" % ("%.1f" % d).replace(".", ","), Color(1, .85, .3)); game.done("schirm"); Sfx.play("crowd_3", -2); game.fx.ring(p + Vector3.UP * .2, Color(1, .8, .3), 5.0)
	else: game.combo.add("Sanfte Landung", 300, true)

# ================================================================ Gepäckzug: Schlepper fährt, jeder Koffer hängt einen Karren an
const Z_CRUISE := 9.5
const Z_TOP := 14.0
const Z_L := 2.75
var tug := {}
var carts: Array[Dictionary] = []
var cases: Array[Dictionary] = []
var bag_t := -1.0
var bag_best := 0
func _tug() -> void:
	var q: Array = data.zug; tug = {n = _part("Zugmaschine", Vector3(q[0], 1, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3])}; _tug_home(); var i := 0
	for k: Array in data.koffer:
		var p := Vector3(k[0], k[1], k[2]); var n := _part("Koffer_%d" % (i % 4 + 1), p + Vector3.UP); n.scale = Vector3.ONE * 1.25; n.position = p; var hal := MeshInstance3D.new(); hal.mesh = Fx.halo_mesh(); hal.scale = Vector3.ONE * 3.0; hal.position = p + Vector3.UP * .8; add_child(hal); hal.set_instance_shader_parameter("col", Color(1.0, .7, .25, .28))
		cases.append({n = n, h = hal, home = p, on = -1}); i += 1
func _tug_home() -> void: tug.p = tug.home; tug.a = tug.ha; tug.v = Vector3.ZERO; tug.w = 0.0; tug.vy = 0.0; tug.up = Vector3.UP; tug.idle = 0.0; tug.air = false; _car_pose(tug); _lit(tug.n, tug.p + Vector3.UP)
func _bags_home() -> void:
	for c in carts: c.n.queue_free()
	carts.clear(); bag_t = -1.0
	for k in cases: k.on = -1; k.n.position = k.home; k.n.rotation = Vector3.ZERO; k.h.visible = true; _lit(k.n, k.home + Vector3.UP)
func _car_pose(c: Dictionary) -> void:
	var f := _face(c.a); var u: Vector3 = c.up; f = (f - u * f.dot(u)).normalized(); c.n.transform = Transform3D(Basis(f.cross(u), u, -f), c.p)
func _ground_at(p: Vector3) -> Dictionary: return _cray(p + Vector3.UP * 1.1, p + Vector3.DOWN * 1.2)
func _haul(dt: float) -> void:
	var on := ride == "zug"; var c := tug
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; c.idle = 0.0
	if on:
		if sk.inp.grab_held and horn_t <= 0: Sfx.play("hupe", -3, randf_range(.97, 1.05)); horn_t = .7
		if bag_t >= 0:
			var o := bag_t; bag_t += dt
			if o < BAG_TIME and bag_t >= BAG_TIME and carts.size() < BAG_GOAL: game.hud.msg("ZEIT UM: %d KOFFER" % carts.size(), Color(1, .6, .4)); Sfx.play("ooh", -4); _bags_home()
	else:
		c.idle += dt
		if c.idle > 14.0 and (carts.size() or c.p.distance_squared_to(c.home) > 6.0) and (sk == null or sk.position.distance_to(c.p) > 16.0): _tug_home(); _bags_home()
		if sk and sk.active and c_cool <= 0 and ride == "" and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = c.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.25 and absf(l.z) < 1.8 and absf(l.y - .8) < 1.6: _enter("zug"); c.v = _face(c.a) * maxf(sk.vel.dot(_face(c.a)), 1.5); Sfx.play("hupe", -4); horn_t = 1.0
	_drive_tug(c, dt, on); var pr: Vector3 = c.p - _face(c.a) * 1.42; var py: float = c.p.y
	for i in carts.size():
		var k := carts[i]; var d := Vector3(pr.x - k.p.x, 0, pr.z - k.p.z); var L := d.length()
		if L > .01: d /= L; k.a = atan2(d.x, d.z)
		var np := Vector3(pr.x, k.p.y, pr.z) - d * 1.45; var g := _ground_at(np)
		if g and g.normal.y > .5: np.y = g.position.y; k.up = (k.up as Vector3).lerp(g.normal, _turn(10, dt)).normalized()
		else: np.y = move_toward(k.p.y, py, dt * 6.0)
		k.p = np; _car_pose(k); k.k.on_t += dt; var q: float = clampf(k.k.on_t * 3.0, 0, 1); k.c.position.y = .49 + sin(q * PI) * 1.4 + absf(sin(game.clock * 13.0 + i)) * .02 * clampf(c.v.length() / 8.0, 0, 1); pr = np - d * 1.05; py = np.y
	if not on: return
	for k in cases:
		if k.on >= 0 or absf(k.home.y - c.p.y) > 1.5: continue
		var e: Vector3 = k.home - (c.p + _face(c.a) * .5)
		if Vector2(e.x, e.z).length() < 1.75: _load(k)
func _load(k: Dictionary) -> void:
	if bag_t < 0: bag_t = 0.0; game.hud.msg("KOFFERJAGD: 10 KOFFER IN 60 SEKUNDEN!", Color(1, .85, .4))
	k.on = carts.size(); k.on_t = 0.0; k.h.visible = false; k.n.position = Vector3(0, -50, 0); var last: Dictionary = carts[-1] if carts else tug; var p: Vector3 = last.p - _face(last.a) * 2.7; var n := _part("Karren", last.p + Vector3.UP); var q := MeshInstance3D.new(); q.mesh = k.n.mesh; n.add_child(q); _lit(q, last.p + Vector3.UP); q.set_instance_shader_parameter("isun", 1.0); q.position.y = .5; carts.append({n = n, c = q, k = k, p = p, a = last.a, up = Vector3.UP}); _car_pose(carts[-1])
	Sfx.play("koffer", 0, 1.0 + carts.size() * .03); game.fx.burst(k.home + Vector3.UP * .8, Color(1, .75, .3)); game._bonus(200); game.combo.grow(100); bag_best = maxi(bag_best, carts.size())
	if carts.size() == BAG_GOAL and bag_t < BAG_TIME: game.done("koffer"); game.combo.add("Kofferjagd", 5000, true); game.hud.msg("GEPÄCK KOMPLETT!  %s" % _sec(bag_t), Color(1, .85, .3)); Sfx.play("crowd_3", -2); bag_t = BAG_TIME + 1.0
	elif carts.size() == cases.size(): game.combo.add("Alle Koffer der Welt", 8000, true); game.hud.msg("ALLE %d KOFFER AM HAKEN!" % carts.size(), Color(1, .85, .3)); Sfx.play("goal")
func _drive_tug(c: Dictionary, dt: float, on: bool) -> void:
	var f := _face(c.a); var fw: float = c.v.dot(f); var turn: float = sk.inp.dir.x if on else 0.0; var back: bool = on and sk.inp.dir.y > .3; var tgt := 0.0 if not on else (-3.5 if back else (Z_TOP if sk.inp.dir.y < -.3 or sk.has("Turbo") else Z_CRUISE)); var g := _ground_at(c.p)
	if not c.air:
		c.w = lerpf(c.w, turn * (2.3 - clampf(absf(fw) / 14.0, 0, 1) * .75), _turn(7, dt)); c.a -= c.w * dt * clampf(absf(fw) / 3.5, 0, 1) * (1.0 if fw > -.2 else -1.0); f = _face(c.a); fw = c.v.dot(f); c.v += f * clampf(tgt - fw, -(17.0 if back or not on else 10.0) * dt, 8.0 * dt); var lat: Vector3 = c.v - f * c.v.dot(f); c.v -= lat * _turn(6.5, dt)
		if g and g.normal.y < .97: c.v += Vector3(g.normal.x, 0, g.normal.z) * 8.0 * dt
	var p: Vector3 = c.p + c.v * dt; var s := f.cross(Vector3.UP)
	for q: Vector2 in [Vector2(0, 1), Vector2(.8, 1), Vector2(-.8, 1), Vector2(1, .1), Vector2(-1, .1), Vector2(0, -1)]:
		var d := s * q.x * .75 + f * q.y * 1.42; var o := Vector3(p.x, p.y + .62, p.z) + f * d.dot(f) * .2; var h := _cray(o, Vector3(p.x, p.y + .62, p.z) + d, 7)
		if h.is_empty() or h.normal.y > .5: continue
		if h.collider.has_meta("crate"): smash(int(h.collider.get_meta("crate")), c.v); game.combo.add("Kleinholz", 100, true); game.broken += 1; continue
		var n := Vector3(h.normal.x, 0, h.normal.z).normalized(); var pen: float = (Vector3(p.x, h.position.y, p.z) + d - h.position).dot(-n)
		if pen <= 0: continue
		p += n * minf(pen, .3); var imp: float = -c.v.dot(n)
		if imp > 0:
			c.v += n * imp * 1.25; c.a += clampf(s.dot(n) * imp * .010, -.06, .06) * -signf(q.y + .01)
			if on and imp > 3.0: Sfx.play("rumms", clampf(-14 + imp, -12, 0), randf_range(.95, 1.15)); game.cam.shake = maxf(game.cam.shake, clampf(imp / 11.0, .1, .8))
			if on and imp > 8.5 and carts.size() and bag_t < BAG_TIME: var l: Dictionary = carts.pop_back(); l.k.on = -1; l.k.n.position = l.k.home; l.k.h.visible = true; l.n.queue_free(); game.hud.msg("KOFFER VERLOREN!", Color(1, .5, .4))
	g = _ground_at(p)
	if g and g.normal.y > .45:
		if c.air and c.vy < -4.0: Sfx.play("rumms", -4); game.cam.shake = .5
		c.air = false; c.vy = 0.0; p.y = g.position.y; c.up = (c.up as Vector3).lerp(g.normal, _turn(12, dt)).normalized()
	else:
		c.air = true; c.vy -= 16.0 * dt; p.y += c.vy * dt; var h := _cray(c.p + Vector3.UP * .4, p)
		if h: p.y = h.position.y; c.air = false; c.vy = 0.0
		if p.y < -14.0:
			if on: ride = ""; c_cool = 2.0; sk.spawn(sk.safe_p, Vector3.RIGHT)
			_tug_home(); return
	c.p = p; _car_pose(c)

# ================================================================ Gepäckförderband: Check-in, Sammelband, Rutsche, Röntgen, Steigung, Karussell
class Bandlauf extends Level.Mover:
	var P := PackedVector3Array()
	var ds := .5
	var v := 4.4
	var L := 0.0
	var i0 := 0
	var lv: Level
	## Weg auf dem Band an der Stelle p; sucht erst in der Nähe des letzten Fundes
	func weg(p: Vector3) -> float:
		var b := -1; var d := 9.0
		for q: Array in [[maxi(i0 - 14, 0), mini(i0 + 15, P.size() - 1)], [0, P.size() - 1]]:
			for i in range(q[0], q[1]):
				var e := P[i].distance_squared_to(p)
				if e < d: d = e; b = i
			if b >= 0: break
		if b < 0: return -1.0
		i0 = b; var t := dir(b * ds); return clampf(b * ds + (p - P[b]).dot(t), 0.0, L)
	func at(s: float) -> Vector3: var x := clampf(s / ds, 0.0, P.size() - 1.001); var i := int(x); return P[i].lerp(P[i + 1], x - i)
	func dir(s: float) -> Vector3: return (at(minf(s + .4, L)) - at(maxf(s - .4, 0.0))).normalized()
	func velocity(p: Vector3) -> Vector3: var s := weg(p); return dir(s) * v if s >= 0 else Vector3.ZERO
	func delta() -> Transform3D:
		var p: Vector3 = lv.sk.position; var s := weg(p)
		if s < 0: return Transform3D.IDENTITY
		var a := dir(s); var b := dir(s + v / 120.0); var w := Vector3(a.x, 0, a.z).signed_angle_to(Vector3(b.x, 0, b.z), Vector3.UP); var B := Basis(Vector3.UP, w); return Transform3D(B, p + a * (v / 120.0) - B * p)
var bd: Bandlauf
var bd_id := -1
var bd_teil: Array[Dictionary] = []
var bd_t := 0.0
var bd_run := false            ## unterwegs vom Check-in zum Karussell
var bd_max := 0.0
var bd_off := 0.0
var bd_scan := false
var gut: Array[Dictionary] = []    ## Koffer: st 0 Band, 1 weggekickt, 2 Karussell, 3 wartet hinter der Klappe
var shot: SubViewport
var shot_cam: Camera3D
var roent: MeshInstance3D
func _foerder() -> void:
	bd = Bandlauf.new(); bd.lv = self; bd.ds = float(data.track.ds); bd.v = float(data.track.v)
	for q: Array in data.track.pts: bd.P.append(Vector3(q[0], q[1], q[2]))
	bd.L = bd.ds * (bd.P.size() - 1); var w: float = float(data.track.w) * .5; var f := PackedVector3Array(); var up := Vector3.UP * .02
	for i in bd.P.size() - 1:
		var a := bd.P[i]; var b := bd.P[i + 1]; var sa := _quer(i * bd.ds) * w; var sb := _quer((i + 1) * bd.ds) * w; Park._quad(f, a - sa + up, b - sb + up, b + sb + up, a + sa + up, Vector3.UP)
	bd.body = StaticBody3D.new(); bd.body.collision_layer = 4; bd.body.set_meta("surf", "metal"); bd_id = movers.size(); bd.body.set_meta("mv", bd_id); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.set_faces(f); cs.shape = sh; bd.body.add_child(cs); add_child(bd.body); movers.append(bd)
	var ges := int(bd.L / .30); var i0 := 0
	while i0 < ges:   # Lamellen in Stücken zu 18 m, jedes mit dem Licht seiner Umgebung
		var n := mini(60, ges - i0); var c := bd.at((i0 + n * .5) * .30); var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = item_mesh.Band; mm.instance_count = n; var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; mi.custom_aabb = AABB(c - Vector3(11, 9, 11), Vector3(22, 18, 22)); add_child(mi); var am := amb6(c + Vector3.UP * .8)
		for i in 6: mi.set_instance_shader_parameter("ia%d" % i, am[i])
		bd_teil.append({mi = mi, mm = mm, i0 = i0, n = n, c = c}); i0 += n
	for i in 24: var n := _part("Koffer_%d" % (i % 4 + 1), bd.P[0] + Vector3.UP); n.scale = Vector3.ONE * .78; gut.append({n = n, st = 0, s = bd.L * i / 24.0, v = Vector3.ZERO, w = Vector3.ZERO, t = 0.0, a = 0.0, lit = 0.0, q = randf_range(-.28, .28)})
	shot = SubViewport.new(); shot.size = Vector2i(520, 348); shot.render_target_update_mode = SubViewport.UPDATE_DISABLED; shot.msaa_3d = Viewport.MSAA_2X; shot.positional_shadow_atlas_size = 0; add_child(shot); shot_cam = Camera3D.new(); shot_cam.fov = 50; shot_cam.cull_mask &= ~(1 << 9); shot.add_child(shot_cam)
	roent = MeshInstance3D.new(); roent.mesh = Fx.halo_mesh(); roent.scale = Vector3.ONE * 3.0; roent.position = bd.at(float(data.track.scan)) + Vector3.UP * 1.5; roent.set_instance_shader_parameter("col", Color(.35, 1, .55, .0)); add_child(roent)
func _quer(s: float) -> Vector3: var t := bd.dir(s); return Vector3(t.x, 0, t.z).normalized().cross(Vector3.UP)
## Wer bremst, bleibt auf dem Band stehen und wird getragen
func holds() -> bool: return super.holds() or sk != null and bd_id >= 0 and sk.mover == bd_id and sk.st == Skater.S.GROUND and sk.up_hold <= 0 and not sk.inp.jump_down and sk.vel.length() < 1.6
func _band(dt: float) -> void:
	var on: bool = sk != null and sk.active and sk.mover == bd_id and sk.st == Skater.S.GROUND; var s := bd.weg(sk.position) if on else -1.0
	if on and s >= 0 and sk.vel.length() > 1.6:   # Gummi bremst die Schussfahrt, und wer nicht lenkt, folgt den Kurven
		var d := bd.dir(s); var al: float = sk.vel.dot(d); var sp: float = sk.vel.length()
		if sp > 8.0: sk.vel *= maxf(8.0, sp - 22.0 * dt) / sp
		if absf(sk.inp.dir.x) < .25 and absf(al) > sp * .6:
			var e: Vector3 = bd.at(s) - sk.position; e.y = 0; var f: Vector3 = d * signf(al) * 6.0 + (e - d * e.dot(d)) * 2.2; f = (f - sk.up * f.dot(sk.up)).normalized(); var w := (sk.vel / sk.vel.length()).slerp(f, _turn(9.0, dt)).normalized(); sk.vel = w * sk.vel.length()
			var g: Vector3 = sk.fwd; if g.dot(w) > .3: sk.fwd = g.lerp(w, _turn(9.0, dt)).normalized()
	if on and not bd_run and s < 38.0: bd_run = true; bd_max = s; bd_off = 0.0; bd_scan = false
	if bd_run:
		if on:
			bd_off = 0.0; var sc := float(data.track.scan)
			if s > bd_max + 25.0: bd_run = false   # abgekürzt
			if not bd_scan and s > sc and s < sc + 3.0: bd_scan = true; _photo(); game.combo.add("Durchleuchtet", 800, true); game.hud.msg(["RÖNTGEN: 1 SKATEBOARD, 0 GEFAHRGUT", "RÖNTGEN: VERDÄCHTIG GUT GELAUNT", "RÖNTGEN: KNIE JA, VERNUNFT NEIN"].pick_random(), Color(.5, 1, .7)); Sfx.play("ring", -2, .8)
			bd_max = maxf(bd_max, s)
			if s > bd.L - 3.5: bd_run = false; game.done("bahn"); game.combo.add("Aufgegebenes Gepäck", 4000, true); game.hud.msg("ANGEKOMMEN! BITTE GEPÄCK ENTNEHMEN", Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -4)
		else:
			bd_off += dt
			if bd_off > 2.6: bd_run = false; if bd_max > 60.0 and game: game.hud.msg("VOM BAND GEFALLEN", Color(1, .6, .4))
	# Koffer
	var b: Vector3 = sk.position if sk else Vector3.ZERO; var v: Vector3 = sk.vel if sk else Vector3.ZERO; var frei := 99.0; var disc_n := 0; var alt: Dictionary = {}
	for k in gut:
		if k.st == 0: frei = minf(frei, k.s)
		if k.st == 2: disc_n += 1; if alt.is_empty() or k.a > alt.a: alt = k
	var cam := get_viewport().get_camera_3d()
	for k in gut:
		var n: Node3D = k.n
		match int(k.st):
			0:
				k.s += bd.v * dt
				if k.s >= bd.L - .5: k.st = 2; k.a = 0.0; k.v = disc.t1.affine_inverse() * (bd.at(bd.L) + bd.dir(bd.L) * .7); k.v.y = .02; k.t = atan2(bd.dir(bd.L).x, bd.dir(bd.L).z) + disc_a; _plumps(b.distance_to(n.position)); continue
				var t := bd.dir(k.s); var r := Vector3(t.x, 0, t.z).normalized().cross(Vector3.UP); var u := r.cross(t); n.transform = Transform3D(Basis(r, u, -t) * Basis(Vector3.UP, PI / 2 + k.q), bd.at(k.s) + u * .03 + r * float(k.q) * .6).scaled_local(Vector3.ONE * .78)
				if sk and sk.active and v.length() > 1.5 and absf(b.y - n.position.y) < .9 and Vector2(b.x - n.position.x, b.z - n.position.z).length() < .82 and (sk.mover != bd_id or (v).length() > 2.2): _kick(k, v + t * bd.v); Sfx.play("koffer", -3, randf_range(.8, 1.1)); game.combo.add("Handgepäck", 150, true)
			1:
				_tumble(k, dt, -7.95 if n.position.y < -.5 else 0.0)
				if k.t > 5.0: k.st = 3; n.visible = false
			2:   # dreht auf dem Karussell mit, bis niemand hinschaut
				k.a += dt; n.transform = disc.t1 * Transform3D(Basis(Vector3.UP, float(k.t)).scaled(Vector3.ONE * .78), k.v)
				var weg: bool = cam == null or not cam.is_position_in_frustum(n.position) or cam.global_position.distance_to(n.position) > 34.0
				if k.a > 5.5 and weg or disc_n > 8 and k == alt: k.st = 3; n.visible = false; disc_n -= 1
				elif sk and sk.active and v.length() > 2.0 and absf(b.y - n.position.y) < .9 and Vector2(b.x - n.position.x, b.z - n.position.z).length() < .85: _kick(k, v); Sfx.play("koffer", -3, randf_range(.8, 1.1)); game.combo.add("Handgepäck", 150, true)
			3:
				if frei > 5.0: k.st = 0; k.s = 0.0; k.q = randf_range(-.28, .28); n.visible = true; frei = 0.0
		k.lit -= dt
		if k.lit < 0 and n.visible and cam and cam.global_position.distance_squared_to(n.position) < 1600.0: k.lit = randf_range(.2, .35); _lit(n, n.position + Vector3.UP * .5)
func _plumps(d: float) -> void:
	if d < 18.0: Sfx.play("koffer", -14 - d * .4, .8)
func _band_bild(dt: float, cp: Vector3) -> void:
	bd_t = fposmod(bd_t + bd.v * dt, .30); var w: float = data.track.w
	for q in bd_teil:
		var nah: bool = cp.distance_squared_to(q.c) < 2500.0; q.mi.visible = nah
		if not nah: continue
		for i in int(q.n):
			var x := (int(q.i0) + i) * .30 + bd_t; var t := bd.dir(x); var r := Vector3(t.x, 0, t.z).normalized().cross(Vector3.UP); q.mm.set_instance_transform(i, Transform3D(Basis(r * w, r.cross(t), -t), bd.at(x) + Vector3.UP * .016))
	roent.set_instance_shader_parameter("col", Color(.35, 1, .55, .10 + (.5 if fmod(Time.get_ticks_msec() * .001, 1.6) < .12 else 0.0)))
func _photo() -> void:
	var c := bd.at(float(data.track.scan) + 6.0); shot_cam.look_at_from_position(c + Vector3(0, 1.5, .5), sk.position + Vector3.UP * .9); shot_cam.environment = null; shot.render_target_update_mode = SubViewport.UPDATE_ONCE; Sfx.play("shutter", 0); game.hud.photo(shot.get_texture())

# ================================================================ Schiebetore an den Pistenenden
var tore: Array[Dictionary] = []
func _tore() -> void:
	for x: float in [-62.12, 62.12]:
		for h in 2: var n := _part("Schiebetor", Vector3(x - signf(x), 1.5, 49.5 + 7.0 * h)); n.position = Vector3(x, 0, 49.5 + 7.0 * h); n.rotation.y = PI / 2; tore.append({n = n, x = x, z = 49.5 + 7.0 * h, h = h, k = 0.0})
func _tor(dt: float) -> void:
	var p: Vector3 = pl.p; var live: bool = pl.v > 3.0
	for t in tore:
		var auf: bool = live and p.y < 6.5 and absf(p.z - 53.0) < 14.0 and absf(p.x - t.x) < 62.0 and (signf(t.x - p.x) == signf(_face(pl.a).x) or absf(p.x - t.x) < 9.0); t.k = move_toward(t.k, 1.0 if auf else 0.0, dt * (.9 if auf else .45)); t.n.position.z = t.z + smoothstep(0, 1, t.k) * 7.2 * (1.0 if t.h == 1 else -1.0)

# ================================================================ Linienflug: ohne Pilot startet die Hummel selbst, dreht eine Runde und landet
const RUNDE := [[50, 0, 53], [20, 0, 53], [-8, 0, 53], [-34, 1.6, 53], [-64, 8, 53], [-102, 17, 47], [-134, 25, 18], [-139, 28, -28], [-110, 31, -76], [-50, 33, -106], [20, 34, -108], [84, 32, -88], [127, 27, -48], [150, 21, -12], [152, 15.5, 22], [140, 10, 45], [120, 4.6, 53], [102, .3, 53], [90, 0, 53], [70, 0, 53], [50, 0, 53]]
var au_p := PackedVector3Array()
var au_s := 0.0
var au_on := false
var au_wait := 14.0
func _runde() -> void:
	var c := Curve3D.new(); c.bake_interval = 1.0
	for i in RUNDE.size():
		var a := Vector3(RUNDE[i][0], RUNDE[i][1], RUNDE[i][2]); var v0 := Vector3(RUNDE[maxi(i - 1, 0)][0], RUNDE[maxi(i - 1, 0)][1], RUNDE[maxi(i - 1, 0)][2]); var v1 := Vector3(RUNDE[mini(i + 1, RUNDE.size() - 1)][0], RUNDE[mini(i + 1, RUNDE.size() - 1)][1], RUNDE[mini(i + 1, RUNDE.size() - 1)][2]); var t := (v1 - v0) / 6.0
		if a.y <= 0.0: t.y = 0.0
		c.add_point(a, -t, t)
	au_p = c.get_baked_points()
	for i in au_p.size(): au_p[i].y = maxf(au_p[i].y, 0.0)
func _au_at(s: float) -> Vector3: var x := clampf(s, 0.0, au_p.size() - 1.001); var i := int(x); return au_p[i].lerp(au_p[i + 1], x - i)
func _linie(dt: float) -> bool:
	if au_p.is_empty(): _runde()
	var pn: Vector3 = sk.position if sk else Vector3(0, -99, 0); var dist: float = pn.distance_to(pl.p)
	if not au_on:
		if pl.p.distance_to(pl.home) > .6 or pl.air or pl.v > .2: au_wait = 12.0; return false
		au_wait -= dt * (1.0 if dist > 15.0 else (-.5 if au_wait < 8.0 else 0.0))
		if au_wait > 0: return false
		au_on = true; au_s = 0.0; pl.v = 0.0; if game and game.mode in ["run", "free"] and outside(pn) > .4 and dist < 90.0: game.hud.msg("LINIENFLUG BN 1 STARTET", Color(.8, .92, 1)); Sfx.play("anlasser", clampf(-4 - dist * .25, -30, -4))
	var L := float(au_p.size() - 1); var rest := L - au_s; var z := minf(24.0, sqrt(2.0 * 6.5 * au_s) + 1.0) if au_s < 60.0 else 24.0
	if rest < 190.0: z = minf(z, 17.0)
	z = minf(z, sqrt(2.0 * 2.7 * maxf(rest - .2, 0.0)) + .25); var f := _face(pl.a); var vor: Vector3 = pn - pl.p; var blk: bool = not pl.air and sk and sk.active and vor.dot(f) > -1.0 and vor.dot(f) < 4.0 + pl.v * .9 and absf(vor.dot(f.cross(Vector3.UP))) < 3.0 and absf(vor.y) < 2.5
	pl.v = move_toward(pl.v, 0.0 if blk else z, dt * (16.0 if blk or z < pl.v else 7.5)); var o := pl.a as float
	if blk and warn_t <= 0: warn_t = 3.0; Sfx.play("hupe", -3, .8); game.hud.msg("PISTE FREIMACHEN!", Color(1, .7, .4))
	au_s += pl.v * dt; var p := _au_at(au_s); var d := (_au_at(au_s + 3.0) - _au_at(au_s - 1.0)); if d.length() < .1: d = Vector3.LEFT
	pl.p = p; pl.air = p.y > .12; pl.a = lerp_angle(pl.a, atan2(d.x, d.z), _turn(4, dt)); var w := angle_difference(o, pl.a) / maxf(dt, .001); pl.roll = lerpf(pl.roll, clampf(w * .9, -.7, .7) if pl.air else 0.0, _turn(3, dt)); pl.pitch = lerpf(pl.pitch, asin(clampf(d.normalized().y, -.5, .5)) + (.05 if pl.air and rest < 170.0 else 0.0), _turn(4, dt)); pl.w = 0.0; _plane_pose()
	if sk and sk.active and dist < 2.2 and pl.v > 5.0 and sk.st != Skater.S.BAIL: sk.vel = f * pl.v * .6 + Vector3.UP * 4.0; sk.bail("hinten"); game.hud.msg("VOM LINIENFLUG ERWISCHT!", Color(1, .4, .3))
	if rest < .5 or rest < 3.0 and pl.v < .4 and not blk: au_on = false; au_wait = 26.0; _plane_home(); return false
	return true

## Waldrand und dunstige Höhenzüge statt endloser Wiese
func _horizon() -> void:
	var hz := Vector3(.66, .69, .70); var li := Vector3(1.15, 1.0, .72)
	add_child(Umland.forest(Vector3(-10, -.4, -6), 176, 158, 17, 118, li, hz, 640, .05, 3)); add_child(Umland.forest(Vector3(-10, -1.0, -6), 214, 196, 27, 176, li * .8, hz, 560, .05, 8)); add_child(Umland.forest(Vector3(-10, -2.0, -6), 420, 400, 62, 520, li * .8, hz, 300, .08, 5))

# ================================================================ Pylonen und Koffer zum Umfahren
var pyl: Array[Dictionary] = []
var pyl_n := 0
func _pylons() -> void:
	for q: Array in data.pylonen: var p := Vector3(q[0], q[1], q[2]); var n := _part("Pylone", p + Vector3.UP * .6); n.position = p; pyl.append({n = n, home = p, st = 0, v = Vector3.ZERO, w = Vector3.ZERO, t = 0.0, r = .55})
func _stand(p: Dictionary) -> void: p.st = 0; p.t = 0.0; p.n.transform = Transform3D(Basis.IDENTITY, p.home)
func _kick(p: Dictionary, v: Vector3) -> void: p.st = 1; p.t = 0.0; p.v = Vector3(v.x * randf_range(.7, 1.15) + randf_range(-2, 2), randf_range(3.0, 5.5) + v.length() * .12, v.z * randf_range(.7, 1.15) + randf_range(-2, 2)); p.w = Vector3(randf_range(-12, 12), randf_range(-6, 6), randf_range(-12, 12))
func _tumble(p: Dictionary, dt: float, fl: float) -> void:
	p.t += dt; p.v.y -= 15.0 * dt; var n: Node3D = p.n; n.position += p.v * dt
	if n.position.y < fl + .12: n.position.y = fl + .12; p.v = Vector3(p.v.x * .6, -p.v.y * .38, p.v.z * .6); p.w *= .6
	if p.w.length() > .05: var sc := n.scale; n.basis = (Basis(p.w.normalized(), p.w.length() * dt) * n.basis.orthonormalized()).scaled_local(sc)
func _knock(dt: float, b: Vector3, v: Vector3, r: float) -> void:
	for p in pyl:
		if p.st == 0:
			if absf(b.y - p.home.y) < 1.2 and v.length() > 1.5 and Vector2(b.x - p.home.x, b.z - p.home.z).length() < r:
				_kick(p, v); pyl_n += 1; Sfx.play("pylone", -2, randf_range(.9, 1.15)); game.combo.add("Pylone", 100, true) if ride == "" else game._bonus(100)
				if pyl_n == PYL_GOAL: game.done("pylonen"); game.hud.msg("PISTE GERÄUMT!", Color(1, .85, .3))
				elif pyl_n % 5 == 0: game.hud.msg("PYLONEN %d/%d" % [pyl_n, PYL_GOAL], Color(1, .8, .5))
		else:
			if p.t < 4.0: _tumble(p, dt, p.home.y)
			else: p.t += dt; if p.t > 30.0 and b.distance_squared_to(p.home) > 400.0: _stand(p)
	for p in bags:
		var d := belts[p.b]; var n: Node3D = p.n
		if p.st == 0:
			p.s = fposmod(p.s + d.v * dt, d.L); n.position = d.a + d.e * p.s + Vector3.UP * .02; n.basis = Basis(Vector3.UP, atan2(d.e.x, d.e.z) + PI / 2).scaled_local(Vector3.ONE * .72 * clampf(minf(p.s, d.L - p.s) * 2.0, .05, 1))
			if absf(b.y - n.position.y) < .9 and v.length() > 2.0 and Vector2(b.x - n.position.x, b.z - n.position.z).length() < r + .2: _kick(p, v); Sfx.play("koffer", -3, randf_range(.8, 1.1)); game.combo.add("Handgepäck", 150, true)
		else:
			_tumble(p, dt, -7.95); if p.t > 5.0: p.st = 0; p.s = 0.0

# ================================================================ Strahlschub, Metalldetektoren, Triebwerke, Radar, Verkehr am Himmel
var fans: Array[MeshInstance3D] = []
var radar: MeshInstance3D
var sock: MeshInstance3D
var jet: MeshInstance3D
var jet_t := 20.0
var jet_a := 0.0
var marks: Array[MeshInstance3D] = []   ## Pfeile über den Fahrzeugen
var piep: Array[MeshInstance3D] = []
var piep_t := [0.0, 0.0, 0.0, 0.0]
var piep_n := 0
var last_p := Vector3.ZERO
var blast_t := 0.0
var gong_t := 18.0
const AUFRUF := ["Passagier Kickflip, bitte zu Gate A3", "Unbeaufsichtigte Skateboards werden gefahren", "Der Flug nach Las Palmas fällt aus. Wohin, weiß niemand", "Bitte grinden Sie nur auf den gekennzeichneten Geländern", "Koffer 7 dreht seine letzte Runde", "Der Tower bittet, nicht vom Tower zu springen", "Handgepäck darf höchstens acht Rollen haben", "Letzter Aufruf für alle, die noch sitzen"]
func _dynamics() -> void:
	for q: Array in data.fans: var p := Vector3(q[0], q[1], q[2]); var n := _part("Fan", p + Vector3(3, 0, 0)); n.position = p; n.basis = Basis(Vector3(0, 0, 1), Vector3.UP, Vector3(-1, 0, 0)); fans.append(n)
	radar = _part("Radar", TC + Vector3(0, 34, 0)); radar.position = TC + Vector3(0, 31.6, 0); sock = _part("Windsack", Vector3(-58, 5, 44)); sock.position = Vector3(-58.4, 4.6, 44.4); jet = _part("Jet", Vector3(0, 45, 0)); jet.visible = false; chute = _part("Fallschirm", Vector3(0, 40, 0)); chute.visible = false
	for i in 3: var m := _part("Pfeil", [pl.home, tug.home, bd.at(5.0)][i] + Vector3.UP * 3.0); m.rotation.x = PI; m.scale = Vector3.ONE * 2.2; marks.append(m)
	for q: Array in data.schleusen: var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 1.4; h.position = Vector3(q[0], 2.35, q[2]); add_child(h); h.set_instance_shader_parameter("col", Color(.2, 1, .4, .35)); piep.append(h)
	# Hitzestrahl hinter dem laufenden Triebwerk
	var s := CPUParticles3D.new(); s.amount = 70; s.lifetime = 1.5; var qm := QuadMesh.new(); qm.size = Vector2(1.6, 1.6); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.vertex_color_use_as_albedo = true; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; sm.albedo_texture = Fx.soft_tex(); qm.material = sm; s.mesh = qm; s.direction = Vector3.LEFT; s.spread = 5; s.gravity = Vector3.ZERO; s.initial_velocity_min = 15; s.initial_velocity_max = 20; s.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE; s.emission_sphere_radius = .5; s.angle_max = 360
	var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .12, 1.0]); g.colors = PackedColorArray([Color(1, .8, .5, 0), Color(1, .90, .78, .10), Color(1, .95, .9, 0)]); s.color_ramp = g; s.position = Vector3(-13.6, 2.0, 25.5); add_child(s)
func _blast(dt: float) -> void:
	blast_t = maxf(0, blast_t - dt); var b: Dictionary = data.blast; var p := sk.position
	if sk.st not in [Skater.S.GROUND, Skater.S.AIR] or p.x < b.a[0] or p.x > b.b[0] or p.y < b.a[1] or p.y > b.b[1] or p.z < b.a[2] or p.z > b.b[2]: return
	var d := Vector3(b.d[0], b.d[1], b.d[2]); var s := sk.vel.dot(d)
	if blast_t <= 0: Sfx.play("vent", 2, .7); game.combo.add("Strahlschub", 400, true); game.hud.msg("STRAHLSCHUB!", Color(1, .75, .4)); game.cam.shake = .5
	blast_t = 2.5
	if s < 19.0: sk.vel += d * minf(34.0 * dt, 19.0 - s)
	if sk.st == Skater.S.GROUND and s > -1.0: var f := Vector3(sk.fwd.x, 0, sk.fwd.z).lerp(d, _turn(4.0, dt)).normalized(); f = (f - sk.up * f.dot(sk.up)).normalized(); sk.vel = f * sk.vel.length() * signf(sk.vel.dot(f) + .01); sk.fwd = f; sk.switch = false
func _detect(dt: float) -> void:
	var p := sk.position
	for i in 4:
		var q: Array = data.schleusen[i]
		if (last_p.x - q[0]) * (p.x - q[0]) < 0 and absf(p.z - q[2]) < .95 and p.y < 2.4 and p.y > -.2 and last_p.distance_to(p) < 2.0:
			piep_n += 1; piep_t[i] = 1.4; Sfx.play("piep", -4); game.combo.add("Piep!", 100, true); game.hud.msg("PIEP! %s" % ["Bitte Rollen ausziehen", "Gürtel, Schlüssel, Achsen", "Schon wieder Sie", "Kugellager gefunden"].pick_random(), Color(1, .5, .4))
		piep_t[i] = maxf(0, piep_t[i] - dt); piep[i].set_instance_shader_parameter("col", Color(1, .15, .1, .9 if fmod(piep_t[i], .25) > .12 else .3) if piep_t[i] > 0 else Color(.2, 1, .4, .30))
	last_p = p

# ================================================================ Abflugtafel
var board: SubViewport
var rows: Array = []
var t_row := 0.0
var t_off := 0
const ZIELE := [["12:05", "LAS PALMAS", "A1", "PILOT SKATET NOCH"], ["12:10", "KLABAUTER-HAFEN", "A2", "BOARDING"], ["12:25", "FUNKELTAL", "A3", "NUR MIT LOOPING"], ["12:40", "MIRAMAR MALL", "B9", "RABATTVERSPÄTUNG"], ["12:55", "LOKHALLE", "DEPOT", "AUF GLEIS 9"], ["13:00", "BIELEFELD", "??", "GIBT ES NICHT"], ["13:15", "HAWAII", "A6", "GRINDET EIN"], ["13:20", "NIRGENDWO", "A4", "PÜNKTLICH"], ["13:37", "MATRIX", "0", "FOLGE DEM KOFFER"], ["14:00", "MOND", "H", "MONDSPRUNG NÖTIG"], ["14:05", "ZUHAUSE", "-", "SPÄTER"]]
func _tafel() -> void:
	var W := 1040; var H := 400; board = SubViewport.new(); board.size = Vector2i(W, H); board.disable_3d = true; board.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(board); var bg := ColorRect.new(); bg.color = Color(.012, .014, .02); bg.size = Vector2(W, H); board.add_child(bg); var fa: Font = load("res://assets/fonts/Anton.ttf"); var fb: Font = load("res://assets/fonts/BarlowB.ttf")
	var add := func(p: Vector2, s: int, f: Font, c: Color) -> Label: var l := Label.new(); l.position = p; l.add_theme_font_override("font", f); l.add_theme_font_size_override("font_size", s); l.add_theme_color_override("font_color", c); board.add_child(l); return l
	add.call(Vector2(24, 4), 46, fa, Color(1, .80, .15)).text = "ABFLUG"; add.call(Vector2(620, 14), 30, fb, Color(.7, .75, .8)).text = "GATE"; rows.append([add.call(Vector2(720, 8), 40, fa, Color(.5, 1, .6))])
	for i in 7:
		var y := 70.0 + i * 46.0; var st := ColorRect.new(); st.color = Color(.05, .055, .07) if i % 2 == 0 else Color(.025, .028, .036); st.position = Vector2(12, y); st.size = Vector2(W - 24, 43); board.add_child(st)
		rows.append([add.call(Vector2(26, y - 2), 34, fb, Color(1, .85, .35)), add.call(Vector2(150, y - 2), 34, fb, Color(.95, .95, .92)), add.call(Vector2(620, y - 2), 34, fb, Color(1, .85, .35)), add.call(Vector2(720, y - 2), 32, fb, Color(.55, 1, .65))])
	var q: Array = data.tafel; var mi := MeshInstance3D.new(); var qm := QuadMesh.new(); qm.size = Vector2(q[3], q[4]); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.albedo_texture = board.get_texture(); m.albedo_color = Color(1.5, 1.5, 1.5); m.disable_fog = true; qm.material = m; mi.mesh = qm; mi.position = Vector3(q[0], q[1], q[2]); add_child(mi)
	var bx := MeshInstance3D.new(); var bm := BoxMesh.new(); bm.size = Vector3(q[3] + .3, q[4] + .3, .22); bm.material = _imat("", Color(.05, .05, .055), .5, .2); bx.mesh = bm; bx.position = Vector3(q[0], q[1], q[2] - .13); add_child(bx); _lit(bx, bx.position + Vector3(0, 0, 1)); _tafel_text()
func _tafel_text() -> void:
	var sc: int = game.combo.score if game else 0; var top: int = game.best_score if game else 0; rows[0][0].text = "PUNKTE %s" % _tsd(sc)
	for i in 7:
		var z: Array = ZIELE[(t_off + i) % ZIELE.size()]
		if i == 6: z = ["JETZT", "REKORD SCHLAGEN", "DU", _tsd(top)]
		for j in 4: rows[i + 1][j].text = z[j]
	board.render_target_update_mode = SubViewport.UPDATE_ONCE
static func _tsd(n: int) -> String:
	var s := str(n); var o := ""
	while s.length() > 3: o = "." + s.right(3) + o; s = s.left(-3)
	return s + o

# ================================================================ Ablauf
func _physics_process(dt: float) -> void:
	super._physics_process(dt); c_cool = maxf(0, c_cool - dt); horn_t = maxf(0, horn_t - dt); _spin(dt); _band(dt); _fly(dt); _tor(dt); _race(dt); _haul(dt); _chute(dt)
	if sk == null: return
	var b := sk.position; var v := sk.vel; var r := .62; var out := off_field(b); _blast(dt); _detect(dt)
	for w in walls: w.collision_layer = 0 if out else 2   # wer mit dem Schirm von draußen kommt, darf herein
	if ride != "": var q := pusher(); b = q[0]; v = q[1]; r = q[2]
	_knock(dt, b, v, r)

func pusher() -> Array:
	if ride == "zug": return [tug.p, tug.v, 1.25]
	if ride == "flug": return [pl.p, _face(pl.a) * pl.v, 1.6]
	return super.pusher()

func _process(dt: float) -> void:
	super._process(dt); var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO; var t := Time.get_ticks_msec() * .001; _roll(dt, cp); _band_bild(dt, cp)
	for i in fans.size(): fans[i].rotate_object_local(Vector3.BACK, dt * (19.0 if i == 1 else 2.2))
	radar.rotation.y += dt * 2.1; sock.rotation = Vector3(-.10 + sin(t * 2.3) * .05, 1.1 + sin(t * .7) * .25, 0); prop.rotation.z += dt * (6.0 + (pl.v * 1.6 + 26.0 if ride == "flug" or pl.air or au_on else 0.0)); (prop.get_node("Schleier") as Node3D).visible = ride == "flug" or pl.air or au_on; smoke.emitting = pl.air; smoke.position = pl.p + Vector3.UP * 1.3 - _face(pl.a) * 3.2
	for i in 3:
		var at: Vector3 = [pl.p + Vector3.UP * 4.6, tug.p + Vector3.UP * 3.6, bd.at(5.0) + Vector3.UP * 2.6][i]; marks[i].visible = ride == "" and not (i == 0 and (pl.air or au_on)) and not in_cellar(cp) and (i < 2 or in_term(cp) and not bd_run) and cp.distance_squared_to(at) < 12000.0; marks[i].position = at + Vector3.UP * absf(sin(t * 3.0)) * .5; marks[i].rotation.y = t * 1.5
	jet_t -= dt   # Linienverkehr
	if jet_t < 0:
		if not jet.visible: jet.visible = true; jet_a = randf() * TAU; jet_t = -.001; _lit(jet, Vector3(0, 45, 0)); jet.set_instance_shader_parameter("isun", 1.0)
		var d := _face(jet_a); var s := -520.0 - jet_t * 46.0; jet.position = d * s + d.cross(Vector3.UP) * 70.0 + Vector3.UP * (120.0 + absf(s) * .05); jet.basis = Basis(d.cross(Vector3.UP), Vector3.UP, -d)
		if s > 520.0: jet.visible = false; jet_t = randf_range(25, 60)
	c_lit -= dt
	if c_lit < 0:
		c_lit = .15
		if ride == "flug" or pl.air: _lit(pl.n, pl.p + Vector3.UP * 2.0); _lit(prop, pl.p + Vector3.UP * 2.0); _suns(pl.n, pl.p + Vector3.UP * 2.0); _suns(prop, pl.p + Vector3.UP * 2.0)
		if ride == "zug": _lit(tug.n, tug.p + Vector3.UP * 1.2); _suns(tug.n, tug.p + Vector3.UP * 1.4); for c in carts: _lit(c.n, c.p + Vector3.UP); _lit(c.c, c.p + Vector3.UP); _suns(c.n, c.p + Vector3.UP); _suns(c.c, c.p + Vector3.UP)
		if chute.visible: _lit(chute, sk.position + Vector3.UP * 4.0); _suns(chute, sk.position + Vector3.UP * 5.0)
	t_row -= dt
	if t_row < 0: t_row = 1.5; t_off = int(t / 6.0) % ZIELE.size(); if cp.distance_to(Vector3(-24, 10, -30)) < 45.0: _tafel_text()
	var live: bool = game != null and game.mode in ["run", "free"]; gong_t -= dt
	if gong_t < 0 and live: gong_t = randf_range(38, 65); if in_term(cp) or in_cabin(cp): Sfx.play("gong", -5); game.hud.msg(AUFRUF.pick_random(), Color(.8, .92, 1))
	var deep := in_cellar(cp); var low := cp.y < 24.0 and cp.x > -62.0 and cp.x < 36.0 and cp.z < 12.0
	for z: String in zones:
		var on := true
		match z:
			"Fern", "Tower", "Hangar": on = not deep or cp.x > -2.0
			"Keller": on = deep or low
		for m: MeshInstance3D in zones[z]: m.visible = on
	for n: String in pzones:
		var m: MeshInstance3D = pzones[n]
		if n.begins_with("PropsKeller"): m.visible = deep or low and cp.y < 8.0
		elif n.begins_with("PropsJumbo"): m.visible = in_cabin(cp) or cp.distance_squared_to(Vector3(-8, 6, 16)) < 900.0
		elif n.begins_with("PropsGate") or n.begins_with("PropsHalle"): m.visible = not deep and cp.distance_squared_to(Vector3(-25, 6, -34)) < 4200.0
func _suns(m: MeshInstance3D, p: Vector3) -> void: m.set_instance_shader_parameter("isun", (1.0 if outside(p) > .4 else .45) if _cray(p, p + sun_dir() * 60.0, 1).is_empty() else 0.0)

func check(g: Node) -> void:
	if race_best <= 0 and g.extra.has("race"): race_best = float(g.extra.race)

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0
	Sfx.loop("propeller", (.85 if ride == "flug" else (pow(clampf(1.0 - c.distance_to(pl.p) / 110.0, 0, 1), 1.7) * .75 * (1.0 if outside(c) > .4 else .35) if pl.air or au_on else 0.0)) * q, .70 + pl.v * .018 + pl.pitch * .12)
	Sfx.loop("zug", (.7 if ride == "zug" else 0.0) * q, .7 + tug.v.length() / 20.0)
	var e := pow(clampf(1.0 - c.distance_to(Vector3(-9, 2, 25.5)) / 34.0, 0, 1), 1.6); Sfx.loop("triebwerk", clampf(e * .7 + (.35 if blast_t > 1.5 else 0.0), 0, 1) * q * (1.0 if outside(c) > .4 else .4), .95 + (.25 if blast_t > 1.5 else 0.0))
	var near := 0.0
	for d in belts: near = maxf(near, 1.0 - c.distance_to(d.a + d.e * clampf((c - d.a).dot(d.e), 0, d.L)) / 11.0)
	for i in range(0, bd.P.size(), 10): near = maxf(near, 1.0 - c.distance_to(bd.P[i]) / 11.0)
	near = maxf(near, 1.0 - c.distance_to(disc_c) / 13.0); Sfx.loop("band", clampf(near, 0, 1) * .5 * q)
	var jd := clampf(1.0 - c.distance_to(jet.position) / 420.0, 0, 1) if jet.visible else 0.0; Sfx.loop("jet", jd * jd * .8 * q * (1.0 if outside(c) > .4 else .35), 1.08 - (.16 if (jet.position - c).dot(_face(jet_a)) > 0 else 0.0))
	Sfx.loop("wind", clampf((sk.vel.length() - 6.0) / 20.0, 0, 1) * .5 * q if chute_on or ride == "flug" or sk.st == Skater.S.AIR and sk.vel.y < -9.0 else 0.0)
