class_name Kinder
extends Level
## Level 10: Riesiges Kinderzimmer Kuddelmuddel – 1 m im Zimmer sind 20 m im Spiel. Mausgang unter den Dielen, Spielteppich, Puppenhaus, Bett,
## Schreibtisch mit Fensterbank, Regal, Kleiderschrank und hinter den Kinderzeichnungen das gemalte Krakelland

const P := "res://assets/kinder/"
## Material: [Relief, Rauheit, Schmutz]
const TEX2 := {"diele": [1, .75, .12], "tapete": [1, 1, .05], "putz": [1, 1, .05], "leiste": [1, .8, .06], "ziegel": [1, 1, .1], "daemm": [1, 1, .1], "staub": [1, 1, .15], "teppich": [1, 1, .05], "rand": [1, 1, .05], "holzw": [1, .8, .08], "buche": [1, .7, .08], "kiefer": [1, .85, .08], "schrankw": [1, .85, .1], "balken": [1, .9, .15], "klr": [1, .8, .06], "klb": [1, .8, .06], "klg": [1, .8, .06], "klw": [1, .85, .06], "eisen": [1, .7, .1], "stahl": [1, .7, .1], "gold": [1, .7, .1], "samt": [1, 1, .05], "kreide": [1, 1, .05], "lineal": [1, .7, .06], "laken": [1, 1, .03], "decke": [1, 1, .03], "kissen": [1, 1, .03], "papier": [1, .9, .03], "seiten": [1, 1, .05], "pappe": [1, 1, .06], "wolle": [1, 1, .03], "rot": [1, .9, .05], "blau": [1, .9, .05], "gelb": [1, .9, .05], "gruen": [1, .9, .05], "lila": [1, .9, .05], "tuerk": [1, .9, .05], "weiss": [1, .9, .05], "schwarz": [1, .9, .05], "nopr": [1, .9, .04], "nopb": [1, .9, .04], "nopy": [1, .9, .04], "nopg": [1, .9, .04], "kr_g": [1, 1, .0], "kr_b": [1, 1, .0], "kr_p": [1, 1, .0], "kr_y": [1, 1, .0], "kr_r": [1, 1, .0]}
const TINT2 := {"teppich": Vector3(.42, .86, .40), "rand": Vector3(.95, .55, .20), "leiste": Vector3(1, .98, .94), "holzw": Vector3(.98, .96, .92), "kiefer": Vector3(1.05, .92, .74), "buche": Vector3(1.02, .94, .82), "putz": Vector3(1.05, 1.03, 1), "staub": Vector3(.72, .62, .52), "ziegel": Vector3(.95, .82, .72), "stahl": Vector3(.85, .87, .9), "eisen": Vector3(.3, .3, .33), "schrankw": Vector3(.95, 1.02, 1.1), "wolle": Vector3(1, .92, .85), "diele": Vector3(1.02, .92, .80)}
const RENN_ZIEL := 13.0
const RACE_GOAL := 20.0
const ZUG_ZIEL := 24.0
const SCHUSS_ZIEL := 45.0
const FR := -60.0              ## Boden im Krakelland

var fenv: Environment
func title() -> String: return "Kinderzimmer Kuddelmuddel"
func over_word() -> String: return "SCHLAFENSZEIT"
func subtitle() -> String: return "Klein wie eine Spielfigur im riesigen Kinderzimmer"
func word() -> String: return "TEDDYBÄR"
func floors() -> Dictionary: return {maus = "MAUSGANG", boden = "ZIMMERBODEN", puppen = "PUPPENHAUS", bett = "BETT", tisch = "SCHREIBTISCH", regal = "REGAL", schrank = "KLEIDERSCHRANK", krakel = "KRAKELLAND"}
func short_floors() -> Array: return ["Mausgang", "Boden", "Puppen", "Bett", "Tisch", "Regal", "Schrank", "Krakel"]
func album() -> Array: return [["quietsch", "Quietscheenten"], ["gstein", "Goldbausteine"], ["murmel", "Murmeln"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Kuddelmuddel", "kinder_1"], ["Aufziehpunk", "kinder_2"], ["Murmeln im Kopf", "kinder_3"], ["Gute Nacht, Halfpipe", "kinder_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 50.000 Punkte", sc = 50000}, {id = "s2", text = "Pro-Score: 200.000 Punkte", sc = 200000}, {id = "s3", text = "Sick Score: 500.000 Punkte", sc = 500000},
		{id = "letters", text = "T-E-D-D-Y-B-Ä-R: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 8 Ebenen in einem Run"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "rc", text = "Ferngesteuertes Auto: Runde auf dem Straßenteppich unter %d s" % int(RENN_ZIEL)}, {id = "ringe", text = "Papierflieger: Ringflug unter %d s" % int(RACE_GOAL)}, {id = "zug", text = "Eisenbahn: Runde unter %d s, ohne zu entgleisen" % int(ZUG_ZIEL)}, {id = "murmelbahn", text = "Glasmurmel: Sammle alle 9 Sterne in einer Fahrt"}, {id = "schuss", text = "Lineal-Katapult: Flieg mindestens %d m weit" % int(SCHUSS_ZIEL)},
		{id = "fx", text = "Löse alle 7 Kinderzimmer-Streiche aus"}, {id = "zinn", text = "Wirf 12 Zinnsoldaten um"}, {id = "quietsch", text = "Finde alle 8 Quietscheenten", kind = "quietsch"},
		{id = "gstein", text = "Finde alle 6 Goldbausteine", kind = "gstein"}, {id = "murmel", text = "Finde alle 18 Murmeln", kind = "murmel"}, {id = "secrets", text = "Entdecke alle 12 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle %d Gaps" % (data.gaps.size() if data else 0), kind = "gap"}]
func gap_goals() -> Dictionary: return {}
func sun_dir() -> Vector3: return Vector3(-.27, .50, -.82).normalized()

const SUNC := Vector3(2.75, 2.35, 1.75)
func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 9.0); g.call("sun_dir", sun_dir()); g.call("sun_col", SUNC); g.call("gate_glow", 0.0); g.call("ringw", Vector4(0, FR, 20, 0)); g.call("nacht", 0.0)
	for k: Array in [["hall", "zimmer"], ["yard", "unten"], ["cellar", "maus"], ["roof", "krakel"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", _sky_yaw()); m.set_shader_parameter("gain", 1.25); m.set_shader_parameter("lift", 0.0); m.set_shader_parameter("roll", 0.0); e.fog_light_energy = .6; e.fog_light_color = Color(.75, .66, .52); fenv = e; himmel = m
var himmel: ShaderMaterial
func _sky_yaw() -> float: var s := sun_dir(); return float(data.sun_u) - (atan2(s.z, s.x) / TAU + .5)

static func in_krakel(p: Vector3) -> bool: return p.y < -30.0
func in_cellar(p: Vector3) -> bool: return p.y > -30.0 and (p.y < -2.7 or p.z > 54.3 and p.x > 17.4 and p.x < 52.6 and p.y < 5.0)
## Nischen im Zimmer: Haus (Puppenhaus), Schrank (innen), Unter (unterm Bett), Fach (Regalböden) oder leer
static func raum(p: Vector3) -> String:
	if p.y < -2.7: return ""
	if p.x > -22.5 and p.x < 14.5 and p.z > -42.5 and p.z < -28.0 and p.y < 13.8: return "Haus"
	if p.x > 24.6 and p.x < 44.8 and p.z > 26.4 and p.y < 34.8: return "Schrank"
	if p.x < -36.4 and p.z < 14.0 and p.z > -49.0 and p.y < 7.0: return "Unter"
	return "Fach" if p.x > -60.5 and p.x < -15.5 and p.z > 42.0 and p.y > 12.0 and p.y < 34.6 else ""
func outside(_p: Vector3) -> float: return 0.0
func grav(_p: Vector3) -> float: return gset
func lid_y(p: Vector3) -> float:
	if in_krakel(p): return FR + 18.6
	if in_cellar(p): return 3.6 if p.z > 54.0 else -4.2
	return {Haus = 5.4 if p.y < 6.8 else 12.4, Schrank = 32.0, Unter = 5.8, Fach = 22.4 if p.y < 23.4 else 33.4}.get(raum(p), 50.4)
func on_roof(_p: Vector3) -> bool: return false
func probe_at(p: Vector3) -> Vector3: return p
func floor_of(p: Vector3) -> String:
	if in_krakel(p): return "krakel"
	if in_cellar(p): return "maus"
	if p.x > 23.0 and p.z > 21.6 and (p.y > 37.0 or raum(p) == "Schrank"): return "schrank"
	if p.y > 37.4 and p.x > 53.4 and p.z > 18.6: return "schrank"
	if p.x > -61.4 and p.x < -14.6 and p.z > 41.6 and p.y > 12.4: return "regal"
	if p.x > -23.8 and p.x < 20.2 and p.z > -44.4 and p.z < -26.2 and p.y < 24.0 and (p.y > 6.4 or raum(p) == "Haus"): return "puppen"
	if p.y > 15.4 and p.x > 35.2 and p.z < 19.0 or p.y > 16.6 and p.z < -45.0 and p.x > -30.0: return "tisch"
	return "bett" if p.x < -30.4 and p.z > -49.4 and p.z < 14.6 and p.y > 10.2 else "boden"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 8
var tipp := {}
func floor_entered(g: Node, f: String) -> void:
	var t: Array = {boden = ["Tipp: Das ferngesteuerte Auto wartet auf dem Straßenteppich"], maus = ["Tipp: Die Mausefalle schleudert dich durchs Astloch zurück ins Zimmer"], puppen = ["Tipp: Vom Balkon führt ein Eisstiel auf die Fensterbank"], bett = ["Tipp: Am Fußende kannst du dich ans Mobile hängen"], tisch = ["Tipp: Das Lineal auf dem Radiergummi ist ein Katapult"], regal = ["Tipp: Ganz oben startet die Murmelbahn"], schrank = ["Tipp: Auf dem Schrank steht ein Papierflieger bereit"], krakel = ["DAS HAST DU ABER SCHÖN GEMALT"]}.get(f, [])
	if t and ride == "" and not tipp.has(f): tipp[f] = 1; g.hud.msg(t[0], Color(1, .9, .6))
func floor_stay(_g: Node, _f: String) -> void: pass
const EXPO := {Haus = 1.15, Schrank = 1.45, Unter = 1.5, Fach = 1.15}
func eye(cp: Vector3) -> Array:
	if in_krakel(cp): return [.84, .0008, 0.0]
	return [1.5 if in_cellar(cp) else float(EXPO.get(raum(cp), 1.05)) * lerpf(1.0, 1.5, nacht), .0014, 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_cellar(cp) else 0.0; var s := 1.0 if in_krakel(cp) else 0.0; var i := 1.0 if raum(cp) == "Schrank" else 0.0; return {amb_maus = c * .85, amb_krakel = s * .7, amb_schrank = i * .7, amb_zimmer = (1.0 - maxf(maxf(c, s), i * .7)) * .8}
func title_cam(t: float) -> Array: var a := t * .055 + .5; return [Vector3(sin(a) * 22.0 - 4.0, 34.0 + sin(a * .7) * 2.0, cos(a) * 20.0 + 4.0), Vector3(-sin(a) * 34.0, 8.0, -cos(a) * 30.0)]
func bounds(p: Vector3) -> Array:
	if in_krakel(p): return [Vector2(-25.7, -18.8), Vector2(25.7, 18.8)]
	return [Vector2(-63.7, -55.2), Vector2(63.7, 59.0 if in_cellar(p) or p.y < 4.6 and p.x > 17.4 and p.x < 23.6 else 54.4)]
func lost(p: Vector3) -> bool: return not (sk and sk.st == Skater.S.RIDE) and (p.y < -16.5 and p.y > -30.0 or p.y < FR - 3.0 or p.y > 80.0)
func guides() -> Array: return _guides
func halfpipes() -> Array: return _pipes
func wood_lips() -> Array: return []
func warm_pos() -> Vector3: return Vector3(17, 1.4, 45)
var _guides := []
var _pipes := []

func _ready() -> void:
	load_data(P); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); track = Track.new(); track_cam = Vector3(3.6, .55, .1); _items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _vent_kleid(); _lift(); lift_parts[-1].visible = false; lift_parts[-2].visible = false
	_bilder(); _flammen(); _auto(); _flieger(); _rings(); _mobile(); _katapult(); _zug(); _murmel(); _stuhl(); _pads(); _zinn(); _blasen(); _roboter(); _teufel(); _domino(); _katze(); _spieluhr(); _sterne(); _extras(); _umgebung(); _tafel()
	for q: Dictionary in data.halfpipes: _pipes.append([Vector3(q.c[0], q.c[1], q.c[2]), Vector2(q.h[0], q.h[1]), float(q.top)])
	for q: Dictionary in data.guides: _guides.append([Vector3(q.p[0][0], q.p[0][1], q.p[0][2]), Vector2(q.p[1][0], q.p[1][1]), Vector3(q.d[0], q.d[1], q.d[2]), float(q.w)])
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func open_gate() -> bool: return false
func reset_extra() -> void:
	lift_i = 1; lift_y = stops[1]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose(); ride = ""; _rennen_ende(""); _race_end(""); _car_home(); _flieger_home(); le.t = Vector2.ZERO; le.w = Vector2.ZERO; kan.a = kan.ha; kan.e = .7; schuss_p = Vector3.INF; zinn_n = 0; blas_n = 0; gset = 1.0; gset_t = 0.0; heiz_t = 0.0; nacht_t = 0.0; teuf_t = 0.0; rob_t = 0.0; katz_t = 0.0; dreh_w = 0.0; _zug_home(); _mu_home(); _domino_auf()
	for r in zinn: _zinn_home(r)
	for g in blasen: g.weg = 0.0
	for s in robs: _rob_home(s)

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
				elif n.begins_with("neon_"): m.set_shader_parameter("emit", {"neon_birne": Vector3(3.2, 2.3, 1.2), "neon_lamp": Vector3(3.4, 2.6, 1.5), "neon_kerze": Vector3(3.2, 1.6, .5), "neon_tuer": Vector3(2.6, 2.0, 1.2), "neon_l1": Vector3(3.0, .5, .4), "neon_l2": Vector3(3.0, 2.2, .4), "neon_l3": Vector3(.5, 2.6, .7), "neon_l4": Vector3(.5, 1.0, 3.0)}.get(n, Vector3(3, 3, 3))); m.set_shader_parameter("flick", 0.0)
				else:
					var c: Array = TEX2.get(n, TEX.get(n, [1, 1, .35])); m.set_shader_parameter("albedo_tex", tex(n, "c")); m.set_shader_parameter("normal_tex", tex(n, "n")); m.set_shader_parameter("rough_tex", tex(n, "r"))
					m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT2.get(n, TINT.get(n, Vector3.ONE))); m.set_shader_parameter("metal", .35 if n in ["eisen", "stahl", "gold"] else 0.0)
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
func _part(mesh: String, at: Vector3, parent: Node = self) -> MeshInstance3D:
	var m := MeshInstance3D.new(); m.mesh = item_mesh[mesh]; parent.add_child(m); _lit(m, at); m.set_instance_shader_parameter("isun", 1.0 if outside(at) > .6 else 0.0); return m
func _cray(a: Vector3, b: Vector3, mask := 5) -> Dictionary: var q := PhysicsRayQueryParameters3D.create(a, b, mask); q.hit_back_faces = false; return get_world_3d().direct_space_state.intersect_ray(q)
func _above(p: Vector3) -> float: var h := _cray(p + Vector3.UP * .3, p + Vector3.DOWN * 90.0); return p.y - h.position.y if h else p.y
static func _sec(t: float) -> String: return ("%d:%04.1f" % [int(t) / 60, fmod(t, 60.0)]).replace(".", ",")
static func _turn(v: float, dt: float) -> float: return 1.0 - exp(-dt * v)
func _face(a: float) -> Vector3: return Vector3(sin(a), 0, cos(a))
func _halos(list: Array, size: float) -> MultiMesh:
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; var q := QuadMesh.new(); q.size = Vector2(size, size); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.blend_mode = BaseMaterial3D.BLEND_MODE_ADD; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED; sm.billboard_keep_scale = true; sm.vertex_color_use_as_albedo = true; sm.albedo_texture = Fx.soft_tex(); sm.disable_fog = true; q.material = sm; mm.mesh = q; mm.instance_count = list.size()
	for i in list.size(): mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * float(list[i][2])), list[i][0])); mm.set_instance_color(i, list[i][1])
	var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; add_child(mi); return mm
func _puffs(n: int, life: float, size: float, c: Color, add := false) -> CPUParticles3D:
	var s := CPUParticles3D.new(); s.amount = n; s.lifetime = life; s.local_coords = false; var q := QuadMesh.new(); q.size = Vector2(size, size); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.vertex_color_use_as_albedo = true; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; sm.albedo_texture = Fx.soft_tex(); sm.disable_fog = true
	if add: sm.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	q.material = sm; s.mesh = q; s.gravity = Vector3(0, .6, 0); s.spread = 25; s.angle_max = 360; var cv := Curve.new(); cv.add_point(Vector2(0, .4)); cv.add_point(Vector2(1, 1.8)); s.scale_amount_curve = cv; var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .15, 1.0]); g.colors = PackedColorArray([Color(c, 0), c, Color(c, 0)]); s.color_ramp = g; return s
func _quad_mesh(list: Array, uv := false) -> ArrayMesh:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for v: Array in list:
		var n: Vector3 = ((v[1] as Vector3) - (v[0] as Vector3)).cross((v[3] as Vector3) - (v[0] as Vector3)).normalized()
		for i: int in [0, 1, 2, 0, 2, 3]:
			st.set_normal(n)
			if uv: st.set_uv([Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 1)][i])
			st.add_vertex(v[i])
	return st.commit()

func _item_material(o: BaseMaterial3D) -> ShaderMaterial:
	var x := super._item_material(o); var n := o.resource_name
	if n.begins_with("T_"):
		x.set_shader_parameter("albedo_tex", tex(n.substr(2), "c")); x.set_shader_parameter("tint", Color(1.05, 1.05, 1.05)); x.set_shader_parameter("rough", .85 if n in ["T_papier", "T_pappe", "T_wolle", "T_klw", "T_lineal"] else .30); x.set_shader_parameter("metal", .75 if n in ["T_stahl", "T_gold"] else 0.0)
	if n == "LichtP": x.set_shader_parameter("glow", Vector3(2.6, 1.5, .4))
	if n == "LichtG": x.set_shader_parameter("glow", Vector3(.4, 2.6, .9))
	if n == "KatzAuge": x.set_shader_parameter("glow", Vector3(.10, .30, .05))
	return x
func _vent_kleid() -> void:
	for i in vents.size():
		var v := vents[i]; var art: String = data.vents[i].style; v.fan.visible = false
		for k: Node in v.node.get_children():
			if k is MeshInstance3D and (k.mesh is TorusMesh or k.mesh is CylinderMesh): k.visible = false
			elif k is MeshInstance3D: k.set_instance_shader_parameter("col", Color({falle = Color(1, .6, .2), fan = Color(.5, .9, 1), kissen = Color(1, .4, .4)}[art], .30)); k.scale = Vector3.ONE * 3.2; k.position.y = .8
		v.steam.visible = art == "fan"; var p: Vector3 = v.pos; var n := _part({falle = "Mausefalle", fan = "Ventilator", kissen = "Springkissen"}[art], p + Vector3.UP); n.position = p + (Vector3.DOWN * .02 if art != "falle" else Vector3.ZERO); _suns(n, p + Vector3.UP * 1.5)
		if art == "fan": n.scale = Vector3(1, .9, 1); fluegel = _part("Fluegelrad", p + Vector3.UP); fluegel.position = p + Vector3.UP * .72
var fluegel: MeshInstance3D

# ================================================================ Kerzen, Zeichnungen, Versetzen
func _flammen() -> void:
	var F: Array = data.kerzen; var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; var q := QuadMesh.new(); q.size = Vector2(1, 1); q.center_offset = Vector3(0, .5, 0); var m := ShaderMaterial.new(); m.shader = load("res://shaders/flamme.gdshader"); q.material = m; mm.mesh = q; mm.instance_count = F.size(); var h := []
	for i in F.size(): var p := Vector3(F[i][0], F[i][1], F[i][2]); mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3(.30, .56, 1)), p - Vector3.UP * .2)); mm.set_instance_color(i, Color(1.0, .55, .18)); h.append([p + Vector3.UP * .1, Color(1.0, .55, .18, .3), 1.3])
	var f := MultiMeshInstance3D.new(); f.multimesh = mm; f.sorting_offset = 1; add_child(f); _halos(h, 1.7)
var portale: Array[Dictionary] = []
var portal_t := 0.0
var vor_p := Vector3.ZERO
var bilder: Array[MeshInstance3D] = []
func _bilder() -> void:
	for q: Dictionary in data.portale:
		var a := Vector3(q.a[0], q.a[1], q.a[2]); var b := Vector3(q.b[0], q.b[1], q.b[2]); portale.append({name = q.name, a = a, b = b, w = float(q.w) * .5, h = float(q.h)})
		for p: Vector3 in [a, b]:
			var pm := PlaneMesh.new(); pm.orientation = PlaneMesh.FACE_Z; pm.size = Vector2(q.w, q.h); var m := ShaderMaterial.new(); m.shader = load("res://shaders/bild.gdshader"); m.set_shader_parameter("bild", load(P + "decal/%s.png" % ("p_tor" if not in_krakel(p) else "p_zimmer"))); pm.material = m; var mi := MeshInstance3D.new(); mi.mesh = pm; mi.position = p + Vector3.UP * float(q.h) * .5 + Vector3(0, 0, .04 if p.z < 0 else -.04); if p.z > 0: mi.rotation.y = PI
			add_child(mi); bilder.append(mi)
func _versetzen(off: Vector3) -> void:
	sk.position += off; sk.launch_pos += off; sk.fall_v = sk.fall_v; sk._p0 += off; sk._p1 += off; vor_p += off; last_p += off
	var c: ChaseCam = game.cam; c.pos += off; c.foc += off; c.fy += off.y; c.pipe_eye += off; c.pipe_tgt += off; c.tr_eye += off; c.tr_at += off; c.global_position += off

func _portal_step(dt: float) -> void:
	portal_t = maxf(0, portal_t - dt); var p := sk.position
	if sk.st in [Skater.S.BAIL, Skater.S.RIDE] or p.distance_to(vor_p) > 3.0: vor_p = p; return
	for q in portale:
		var a: Vector3 = q.a; var b: Vector3 = q.b; var off := b - a; var c := p + Vector3.UP * .5
		if absf(p.x - a.x) < q.w and c.y > a.y and c.y < a.y + q.h and vor_p.z <= a.z and p.z > a.z: _durch(q, off); return
		if absf(p.x - b.x) < q.w and c.y > b.y and c.y < b.y + q.h and vor_p.z >= b.z and p.z < b.z: _durch(q, -off); return
	vor_p = sk.position
func _durch(q: Dictionary, off: Vector3) -> void:
	_versetzen(off); sk.safe_p = Vector3(sk.position.x, sk.position.y, sk.position.z + signf(sk.vel.z) * .6); game.cam.cd = .3; vor_p = sk.position
	if sk.mover >= 0: sk.mover = -1
	Sfx.play("papierriss", 0); game.cam.shake = .3
	if in_krakel(sk.position): game_gap("Ab ins Bild")
	if portal_t <= 0: game.hud.msg("%s  ·  %s" % [q.name.to_upper(), "KRAKELLAND" if in_krakel(sk.position) else "ZURÜCK IM KINDERZIMMER"], Color(1, .8, .4)); portal_t = 6.0

# ================================================================ Selbst fahren: gemeinsamer Teil
var ride := ""                 ## "", "auto", "flieger", "mobile", "katapult", "zug", "murmel"
var c_cool := 0.0
var c_lit := 0.0
var horn_t := 0.0
var rumms_t := 0.0
func on_track() -> bool: return false
func ride_label() -> String: return {auto = "RC-Auto", flieger = "Papierflug", mobile = "Mobile-Schaukel", zug = "Eisenbahnfahrt", murmel = "Murmel-Balance"}.get(ride, "Lineal-Katapult")
func ride_hint() -> String: return {auto = "FERNGESTEUERTES AUTO!  ▲ Gas · ▼ bremsen · ◀ ▶ lenken · L hupen · Leertaste Absprung", flieger = "PAPIERFLIEGER!  ▲ steigen · ▼ sinken · ◀ ▶ Kurve · L schneller · Leertaste Absprung", mobile = "MOBILE!  ▲ ▼ ◀ ▶ im Takt drücken und Schwung holen · Leertaste = abspringen", zug = "EISENBAHN!  ▲ Dampf · ▼ bremsen (vor den Kurven!) · L tuten · Leertaste Absprung", murmel = "GLASMURMEL!  ◀ ▶ balancieren · ▲ schneller · ▼ langsamer · Leertaste Absprung"}.get(ride, "KATAPULT!  ◀ ▶ drehen · ▲ ▼ zielen · Leertaste = ABSCHUSS")
func seat() -> Transform3D:
	match ride:
		"auto": var t: Transform3D = au.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, 1.58, .25))
		"flieger": var t: Transform3D = sh.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, .17, .25))
		"mobile": var f := _face(le.a); var u: Vector3 = le.n.basis.y; f = (f - u * f.dot(u)).normalized(); return Transform3D(Basis(f.cross(u), u, -f), le.n.position + u * .10)
		"zug": var t: Transform3D = zg.n[0].transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, 2.50, 1.25))
		"murmel": var u: Vector3 = mu.u; var t: Vector3 = mu.t; return Transform3D(Basis(t.cross(u), u, -t), mu.p + u * MU_R)
	var b := kan.l.transform as Transform3D; return Transform3D(b.basis * Basis(Vector3.RIGHT, -float(kan.w)), b * (Vector3(0, .62, 0) + Basis(Vector3.RIGHT, float(kan.w)) * Vector3(0, .12, 2.35)))
func ride_speed() -> float: return {auto = au.v.length(), flieger = sh.v, mobile = le.v.length(), zug = zg.v, murmel = mu.v}.get(ride, 0.0)
func ride_pos() -> float: return 0.0
func ride_cam() -> Vector3: return {auto = Vector3(7.4, 2.8, 1.2), flieger = Vector3(7.0, 2.4, 1.0), mobile = Vector3(7.6, 2.4, .8), zug = Vector3(9.4, 3.0, 1.0), murmel = Vector3(6.4, 2.6, .9)}.get(ride, Vector3(6.8, 2.8, 1.4))
func leave_ride() -> void:
	match ride:
		"auto": au.idle = 0.0; _rennen_ende("RENNEN ABGEBROCHEN")
		"flieger": sh.idle = 0.0; _race_end("RINGFLUG ABGEBROCHEN")
		"mobile": le.wurf = 1
		"katapult": kan.wurf = 1
		"zug": zug_t = -1.0
		"murmel": mu.st = 2
	ride = ""; c_cool = 1.8
func _enter(r: String) -> void: ride = r; sk.board_ride(); c_cool = .5
func hud_line() -> String:
	match ride:
		"auto":
			if ren_t < 0: return "%d km/h  ·  Straßenteppich: durchs erste Stifttor" % int(au.v.length() * 6.0) + ("  ·  Bestzeit %s" % _sec(ren_best) if ren_best > 0 else "")
			return "TOR %d/%d   %s" % [ti, tore.size(), _sec(ren_t)]
		"flieger":
			if race_t < 0: return "%d m hoch  ·  Start: Ring vor dem Schrank" % int(maxf(sh.p.y, 0)) + ("  ·  Bestzeit %s" % _sec(race_best) if race_best > 0 else "")
			return "RING %d/%d   %s" % [gi, gates.size(), _sec(race_t)]
		"mobile": return "SCHWUNG %d %%" % int(clampf(le.v.length() / 14.0, 0, 1) * 100)
		"katapult": return "WINKEL %d°  ·  Rekord %d m" % [int(rad_to_deg(kan.e)), int(schuss_best)]
		"zug":
			var k := "   KIPPT!" if zg.kipp > .25 else ("   KURVE – BREMSEN!" if zg.v > 14.0 and _kurve_naht() else ""); return ("%d km/h" % int(zg.v * 6.0)) + (("   RUNDE %s" % _sec(zug_t)) if zug_t >= 0 else "   Runde startet am Bahnhof") + ("  ·  Bestzeit %s" % _sec(zug_best) if zug_best > 0 and zug_t < 0 else "") + k
		"murmel": return "%d km/h  ·  STERNE %d/%d" % [int(mu.v * 6.0), stern_n, sterne_m.size()]
	if schuss_p != Vector3.INF: return "FLUG  %d m" % int(Vector2(sk.position.x - schuss_p.x, sk.position.z - schuss_p.z).length())
	if gset_t > 0: return "SPIELUHR-WALZER  ·  leicht wie eine Feder  ·  noch %d s" % int(ceilf(gset_t))
	if nacht_t > 0: return "LICHT AUS!  Such die Leuchtsterne  ·  noch %d s" % int(ceilf(nacht_t))
	return ""
func _dir(a: float, e: float) -> Vector3: return Vector3(sin(a) * cos(e), sin(e), cos(a) * cos(e))

# ================================================================ Ferngesteuertes Auto
const A_CRUISE := 13.0
const A_TOP := 21.0
var au := {}
var wheels: Array[MeshInstance3D] = []
func _auto() -> void:
	var q: Array = data.auto; au = {n = _part("Buggy", Vector3(q[0], 1, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3])}
	for i in 4: var w := _part("Buggyrad", Vector3(q[0], 1, q[2]), au.n); w.position = Vector3([-.98, .98][i % 2], .54, -1.14 if i < 2 else 1.14); wheels.append(w)
	_car_home(); _tore()
func _car_home() -> void: au.p = au.home; au.a = au.ha; au.v = Vector3.ZERO; au.w = 0.0; au.vy = 0.0; au.vs = 0.0; au.up = Vector3.UP; au.idle = 0.0; au.air = false; au.spin = 0.0; au.nick = 0.0; au.from = Vector3.ZERO; au.ring = false; _car_pose(au); _lit(au.n, au.p + Vector3.UP); for w in wheels: _lit(w, au.p + Vector3.UP)
func _car_pose(c: Dictionary) -> void:
	var f := _face(c.a); var u: Vector3 = c.up; f = (f - u * f.dot(u)).normalized(); c.n.transform = Transform3D(Basis(f.cross(u), u, -f) * Basis(Vector3.RIGHT, c.nick), c.p)
## Durchs Astloch in den Mausgang gefallen: zurück ans letzte Tor
var tief := 0.0
func _aus_dem_loch(c: Dictionary, dt: float, on: bool) -> void:
	tief = tief + dt if c.p.y < -2.0 else 0.0
	if tief < 6.0: return
	tief = 0.0
	if not on: _car_home(); return
	var g := tore[maxi(ti - 1, 0)]; c.p = g.p + Vector3.UP * .05; c.a = atan2(g.d.x, g.d.z); c.v = g.d * 5.0; c.vy = 0.0; c.vs = 0.0; c.air = false; c.up = Vector3.UP; ts = -1.0; Sfx.play("quietsch", 0); game.fx.dust(c.p, 1.4); game.hud.msg("DIE MAUS SCHIEBT DICH WIEDER RAUF", Color(.9, .85, .7))
var skid_t := 0.0
var tore: Array[Dictionary] = []
var ti := 0
var ts := 0.0
var ren_t := -1.0
var ren_best := 0.0
var flags: Array[MeshInstance3D] = []
var k_pfeil: MeshInstance3D
func _ground_at(p: Vector3) -> Dictionary: return _cray(p + Vector3.UP * 1.1, p + Vector3.DOWN * 1.2)
func _drive_car(dt: float) -> void:
	var on := ride == "auto"; var c := au
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; c.idle = 0.0; _rennen_ende("")
	if on:
		if sk.inp.grab_held and horn_t <= 0: Sfx.play("hupe", -3, randf_range(.97, 1.05)); horn_t = .7
	else:
		c.idle += dt
		if c.idle > 14.0 and c.p.distance_squared_to(c.home) > 6.0 and (sk == null or sk.position.distance_to(c.p) > 16.0): _car_home()
		if sk and sk.active and c_cool <= 0 and ride == "" and c.v.length() < 6.0 and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = c.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.45 and absf(l.z) < 2.7 and absf(l.y - .8) < 1.6: _enter("auto"); c.v = _face(c.a) * maxf(sk.vel.dot(_face(c.a)), 1.5); Sfx.play("rcstart", -2)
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
	c.p = p; _aus_dem_loch(c, dt, on); _car_pose(c); c.spin -= c.v.dot(f) / .54 * dt
	for i in 4: wheels[i].basis = Basis(Vector3.UP, -c.w * .22 if i < 2 else 0.0) * Basis(Vector3.RIGHT, c.spin)
func _car_down(p: Vector3) -> void:
	var c := au; var L := Vector2(p.x - c.from.x, p.z - c.from.z).length()
	if ride != "auto": return
	if c.vy < -4.0: Sfx.play("rumms", -4); game.cam.shake = clampf(-c.vy * .06, .2, .8); game.fx.dust(p, 1.4)
	if L > 6.0 and c.t0 > .45:
		game.combo.add("RC-Sprung %d m" % int(L), int(L * 80), true); game.hud.msg("SPRUNG  %s m%s" % [("%.1f" % L).replace(".", ","), ""], Color(1, .8, .35)); jump_best = maxf(jump_best, L)
func _tore() -> void:
	for q: Array in data.tore: tore.append({p = Vector3(q[0], q[1], q[2]), d = Vector3(q[3], 0, q[4]).normalized(), w = float(q[5])})
	for i in 4: flags.append(_part("Stiftfahne", tore[0].p + Vector3.UP))
	k_pfeil = _part("Pfeil", tore[0].p + Vector3.UP); _tor_zu(0); _tor_zeigen(false)
func _tor_zeigen(on: bool) -> void:
	k_pfeil.visible = on
	for i in 4: flags[i].visible = on and tore[mini(ti + i / 2, tore.size() - 1)].p.y < 1.0 and ti + i / 2 < tore.size()
func _tor_zu(i: int) -> void:
	ti = i
	for k in 4:
		var j := mini(i + k / 2, tore.size() - 1); var g := tore[j]; var d: Vector3 = g.d; var s := d.cross(Vector3.UP) * (1.0 if k % 2 else -1.0); var m := flags[k]; m.position = Vector3(g.p.x, g.p.y, g.p.z) + s * float(g.w); m.basis = Basis(Vector3.UP, atan2(-s.z, s.x)); _lit(m, m.position + Vector3.UP * 2.0, Color(1, .75, .25, .8) if k < 2 else Color(.5, .8, 1, .25)); _suns(m, m.position + Vector3.UP * 2.0)
	ts = (au.p - tore[i].p).dot(tore[i].d)
func _rennen_ende(t: String) -> void:
	if ren_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	ren_t = -1.0
	if flags: _tor_zu(0)
func _rennen(dt: float) -> void:
	var on := ride == "auto"; _tor_zeigen(on)
	if not on: return
	if ren_t >= 0: ren_t += dt
	var g := tore[ti]; var e: Vector3 = au.p - g.p; var s := e.dot(g.d); var o := ts; ts = s; var off := absf(e.dot((g.d as Vector3).cross(Vector3.UP)))
	var to: Vector3 = g.p - au.p; to.y = 0; var tn := to.normalized() if to.length() > .5 else Vector3(g.d); k_pfeil.position = au.p + Vector3.UP * 3.4; var sd := tn.cross(Vector3.UP).normalized(); k_pfeil.basis = Basis(sd, tn, sd.cross(tn)).orthonormalized().scaled(Vector3.ONE * 1.8)
	if o < 0 and s >= 0 and s < 5.0 and absf(e.y) < 9.0:
		if off < g.w + .5:
			if ti == 0 and ren_t < 0: ren_t = 0.0; game.hud.msg("AUF DIE PLÄTZE, FERTIG, BATTERIE!", Color(.5, 1, .7)); Sfx.play("pfeife")
			Sfx.play("ring", -4, 1.0 + ti * .035); game._bonus(250); game.combo.grow(120)
			if ti == tore.size() - 1:
				var t := ren_t; ren_t = -1.0; var best := ren_best <= 0 or t < ren_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Teppich-Grand-Prix", 6000 if t < RENN_ZIEL else 2500, true)
				if best: ren_best = t; game.extra.rc = t; game._save()
				if t < RENN_ZIEL: game.done("rc")
				_tor_zu(0); return
			_tor_zu(ti + 1)
		elif ren_t >= 0: game.hud.msg("TOR VERPASST – WENDEN", Color(1, .6, .4))

var jump_best := 0.0

# ================================================================ Papierflieger
var sh := {}
var funken: CPUParticles3D
var warn_t := 0.0
func _flieger() -> void:
	var q: Array = data.papierflieger; sh = {n = _part("Papierflieger", Vector3(q[0], q[1] + 1.5, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3]) + PI}; _flieger_home()
	funken = _puffs(26, 1.3, .16, Color(1, .95, .75, .7), true); funken.gravity = Vector3(0, -.3, 0); funken.spread = 180; funken.initial_velocity_max = .4; funken.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; funken.emission_box_extents = Vector3(1.2, .05, .2); funken.emitting = false; add_child(funken)
func _flieger_home() -> void: sh.p = sh.home; sh.a = sh.ha; sh.v = 0.0; sh.w = 0.0; sh.pitch = 0.0; sh.roll = 0.0; sh.idle = 99.0; _flieger_pose(); _lit(sh.n, sh.p + Vector3.UP * 1.5)
func _flieger_pose() -> void: var f := _face(sh.a); sh.n.transform = Transform3D(Basis(f.cross(Vector3.UP), Vector3.UP, -f) * Basis(Vector3.RIGHT, sh.pitch) * Basis(Vector3.BACK, sh.roll), sh.p + Vector3.UP * (.46 + (.05 * sin(Time.get_ticks_msec() * .0024) if sh.v > .5 else 0.0)))
static func _im_feld(_p: Vector3) -> bool: return true
func _fly(dt: float) -> void:
	var on := ride == "flieger"; warn_t = maxf(0, warn_t - dt)
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; sh.idle = 0.0; _race_end("")
	funken.emitting = on and sh.v > 2.0; funken.position = sh.n.transform * Vector3(0, .1, 1.7)
	if not on:
		sh.idle += dt
		if sh.p.distance_squared_to(sh.home) > .01 and sh.idle > 1.2:   # Autopilot: steigt, kommt von Osten durchs Tor zurück und setzt auf
			var hz0 := Vector2(sh.p.x - sh.home.x, sh.p.z - sh.home.z).length(); var ziel: Vector3 = sh.home if hz0 < 2.0 else (Vector3(sh.home.x, 46, sh.home.z) if sh.p.y > 44.0 else Vector3(sh.p.x, 47, sh.p.z))
			var d: Vector3 = ziel - sh.p; var l := d.length(); sh.v = move_toward(sh.v, minf(26.0, l * 1.6 + .6), dt * 20.0); sh.p += d / maxf(l, .001) * minf(sh.v * dt, l); var hz := Vector2(d.x, d.z)
			if hz.length() > 2.0 and ziel != sh.home: sh.a = lerp_angle(sh.a, atan2(d.x, d.z), _turn(3, dt))
			elif ziel == sh.home: sh.a = lerp_angle(sh.a, sh.ha, _turn(2, dt))
			sh.pitch = lerpf(sh.pitch, 0.0, _turn(3, dt)); sh.roll = lerpf(sh.roll, 0.0, _turn(3, dt)); _flieger_pose()
			if sh.p.distance_to(sh.home) < .05: _flieger_home()
			return
		if sk and sk.active and c_cool <= 0 and ride == "" and sh.p.distance_squared_to(sh.home) < .01 and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = sh.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.6 and absf(l.z) < 2.0 and absf(l.y - .1) < 1.5: _enter("flieger"); sh.v = 1.0; Sfx.play("papierstart", -1)
		return
	var tx: float = sk.inp.dir.x; var hoch: bool = sk.inp.dir.y < -.3; var tief: bool = sk.inp.dir.y > .3; var schub: bool = sk.inp.grab_held or sk.has("Turbo"); var p: Vector3 = sh.p; var im := _im_feld(p)
	if not im and sk.crouch_t > 0: sk.crouch_t = 0.0; if warn_t <= 0: warn_t = 3.0; game.hud.msg("HIER NICHT", Color(1, .6, .4))
	var gh := minf(_above(p), 40.0) if im else 30.0; var tp := .60 if hoch else (-.60 if tief else (.25 if gh < 1.6 else 0.0))
	if tief: tp = maxf(tp, -clampf((gh - 1.0) * .2, 0, .6))
	if p.y > 45.5: tp = minf(tp, (48.0 - p.y) * .08)
	if not im and p.y < 3.0: tp = maxf(tp, (3.0 - p.y) * .3)
	var d := Vector2(p.x, p.z)
	if d.length() > 118.0:
		var e := angle_difference(sh.a, atan2(-d.x, -d.y)); if absf(e) > .3: tx = -signf(e)
		if warn_t <= 0: warn_t = 5.0; game.hud.msg("UMKEHREN", Color(1, .7, .4))
	sh.v = move_toward(sh.v, 23.0 if schub else 14.5, dt * (16.0 if schub else 9.0)); sh.w = lerpf(sh.w, tx * 1.55, _turn(4.5, dt)); sh.a -= sh.w * dt; sh.pitch = lerpf(sh.pitch, tp, _turn(3.2, dt)); sh.roll = lerpf(sh.roll, -sh.w * .55, _turn(5, dt))
	var f := _face(sh.a) * cos(sh.pitch) + Vector3.UP * sin(sh.pitch); var st := f * float(sh.v) * dt; var s := f.cross(Vector3.UP).normalized(); var c := p + Vector3.UP * .6
	for q: Vector3 in [f * 2.0, f * 1.5 + s * 1.0, f * 1.5 - s * 1.0, s * 1.25, -s * 1.25, Vector3.DOWN * .75, Vector3.UP * 1.6]:
		var h := _cray(c + st, c + st + q)
		if h.is_empty(): continue
		var n: Vector3 = h.normal; var pen := q.length() - (c + st).distance_to(h.position); p += n * minf(pen, .5); var im2 := -(f * float(sh.v)).dot(n)
		if im2 > 3.0:
			var fl := Vector3(n.x, 0, n.z)
			if fl.length() > .3: var tg := _face(sh.a) - fl.normalized() * _face(sh.a).dot(fl.normalized()); if tg.length() > .1: sh.a = lerp_angle(sh.a, atan2(tg.x, tg.z), _turn(9, dt))
			sh.v = maxf(sh.v - im2 * dt * 12.0, 5.0)
			if im2 > 7.0 and rumms_t <= 0: rumms_t = .6; Sfx.play("rumms", -4); game.cam.shake = .5
	sh.p = p + st; _flieger_pose()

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
	var g := gates[i]; var d: Vector3 = g.d; m.transform = Transform3D(Basis(d.cross(Vector3.UP), Vector3.UP, -d).scaled_local(Vector3.ONE * float(g.r) / 3.4 * k), g.p); _lit(m, g.p, Color(1, .75, .25, .8) if k >= 1.0 else Color(.5, .8, 1, .25)); m.set_instance_shader_parameter("isun", 1.0)
func _ring_to(i: int) -> void:
	gi = i; _ring_pose(r_now, i, 1.0); r_next.visible = i + 1 < gates.size() and ride == "flieger"
	if i + 1 < gates.size(): _ring_pose(r_next, i + 1, .8)
	gs = (sh.p - gates[i].p).dot(gates[i].d)
func _race_end(t: String) -> void:
	if race_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	race_t = -1.0
	if r_now: _ring_to(0)
func _race(dt: float) -> void:
	var on := ride == "flieger"; r_now.visible = on; r_arrow.visible = on; r_next.visible = on and gi + 1 < gates.size()
	if not on: return
	if race_t >= 0: race_t += dt
	var g := gates[gi]; var c: Vector3 = sh.p + Vector3.UP * .7; var e: Vector3 = c - g.p; var s := e.dot(g.d); var o := gs; gs = s; var rad: float = (e - g.d * s).length()
	var to: Vector3 = g.p - c; var tn := to.normalized() if to.length() > .5 else Vector3(g.d); r_arrow.position = c + Vector3.UP * 3.0; var sd := tn.cross(Vector3.UP).normalized(); r_arrow.basis = Basis(sd, tn, sd.cross(tn)).orthonormalized().scaled(Vector3.ONE * 1.7); r_now.rotate_object_local(Vector3.BACK, dt * .6)
	if o < 0 and s >= 0 and s < 5.0:
		if rad < g.r + .6:
			if gi == 0 and race_t < 0: race_t = 0.0; game.hud.msg("FREIGABE FÜR FLUG A4!", Color(.5, 1, .7))
			Sfx.play("ring", -2, 1.0 + gi * .035); game.fx.ring(g.p, Color(1, .85, .4), 9.0); game._bonus(250); game.combo.grow(120)
			if gi == gates.size() - 1:
				var t := race_t; race_t = -1.0; var best := race_best <= 0 or t < race_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Papier-Ringflug", 6000 if t < RACE_GOAL else 2500, true)
				if best: race_best = t; game.extra.ringe = t; game._save()
				if t < RACE_GOAL: game.done("ringe")
				_ring_to(0); return
			_ring_to(gi + 1)
		elif race_t >= 0: game.hud.msg("RING VERPASST – UMKEHREN", Color(1, .6, .4))

# ================================================================ Mobile am Fußende: Riesenpendel an der Zimmerdecke
var le := {}
var seil: MeshInstance3D
func _mobile() -> void:
	var q: Dictionary = data.mobile; le = {p = Vector3(q.p[0], q.p[1], q.p[2]), l = float(q.l), t = Vector2.ZERO, w = Vector2.ZERO, a = 0.0, v = Vector3.ZERO, wurf = 0, flug = false, n = _part("Mobile", Vector3(q.p[0], q.p[1] - q.l, q.p[2]))}
	seil = MeshInstance3D.new(); var cm := CylinderMesh.new(); cm.top_radius = .05; cm.bottom_radius = .05; cm.height = 1.0; cm.radial_segments = 6; cm.material = _imat("", Color(.92, .9, .84), .8, .0); seil.mesh = cm; add_child(seil); _lit(seil, le.p - Vector3.UP * 20); _mobile_pose()
func _mobile_pose() -> void:
	var u := Vector3(-sin(le.t.x), cos(le.t.x) * cos(le.t.y), -sin(le.t.y)).normalized(); var x := Vector3.UP.cross(Vector3.BACK).normalized(); x = (x - u * x.dot(u)).normalized(); le.n.transform = Transform3D(Basis(x, u, x.cross(u)), le.p - u * float(le.l)); var o: Vector3 = le.n.position + u * 1.85; var c: Vector3 = (o + le.p) * .5; seil.transform = Transform3D(Basis(x, u, x.cross(u)).scaled_local(Vector3(1, o.distance_to(le.p), 1)), c)
func _mobile_step(dt: float) -> void:
	var on := ride == "mobile"
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8
	if le.wurf > 0 and sk and sk.st == Skater.S.AIR:
		le.wurf = 0; var v: Vector3 = le.v; sk.vel = Vector3(v.x * 1.15, maxf(v.y, 0.0) + 10.6, v.z * 1.15); var h := Vector3(v.x, 0, v.z); le.flug = true
		if h.length() > 1.5: sk.fwd = h.normalized(); sk.switch = false
	if le.flug and sk.st == Skater.S.GROUND:
		le.flug = false
		if sk.position.y > 10.2: game_gap("Mobile-Schwung")
	elif sk.st == Skater.S.BAIL: le.flug = false
	var acc: Vector2 = -le.t * 1.55 - le.w * (.04 if on else .16)
	if on:
		var f := _face(le.a); var s := f.cross(Vector3.UP); var d: Vector3 = f * -sk.inp.dir.y + s * sk.inp.dir.x; var pu := Vector2(d.x, d.z)
		if pu.length() > .1: acc += pu.normalized() * (.17 if le.w.dot(pu) >= -.02 else .07)
	le.w += acc * dt; le.t += le.w * dt
	if le.t.x > .06: le.t.x = .06; le.w.x = -absf(le.w.x) * .5
	if le.t.x < -.28: le.t.x = -.28; le.w.x = absf(le.w.x) * .5
	if absf(le.t.y) > .275: le.t.y = clampf(le.t.y, -.275, .275); le.w.y *= -.5
	var o: Vector3 = le.n.position; _mobile_pose(); le.v = (le.n.position - o) / dt
	if on:
		if le.v.length() < .6 and le.t.length() > .1 and horn_t <= 0: horn_t = 1.2; Sfx.play("glockenspiel", -8, randf_range(.9, 1.2))
		return
	if sk and sk.active and c_cool <= 0 and ride == "" and sk.st == Skater.S.AIR:
		var d: Vector3 = sk.position - le.n.position
		if Vector2(d.x, d.z).length() < 2.5 and d.y > -3.2 and d.y < 1.8:
			var h := Vector3(sk.vel.x, 0, sk.vel.z); le.a = atan2(h.x, h.z) if h.length() > .5 else 0.0; le.w += Vector2(h.x, h.z) * .013; _enter("mobile"); Sfx.play("glockenspiel", -1); game.combo.add("Ans Mobile gehängt", 500, true)

# ================================================================ Lineal-Katapult
var kan := {}
var schuss_p := Vector3.INF
var schuss_best := 0.0
var bogen: MultiMesh
var bogen_n: Node3D
const KRUH := -.215            ## Ruhelage: Löffelende liegt auf dem Tisch
func _katapult() -> void:
	var q: Array = data.katapult; var p := Vector3(q[0], q[1], q[2]); kan = {p = p, ha = deg_to_rad(float(q[3])) + PI * .5, a = 0.0, e = .7, wurf = 0, w = KRUH, wv = 0.0, los = 0.0}; kan.a = kan.ha; kan.l = _part("Radierer", p + Vector3.UP * 1.5); kan.r = _part("Linealarm", p + Vector3.UP * 1.5)
	var l := []
	for i in 26: l.append([p, Color(1, .8, .3, .8), .5])
	bogen = _halos(l, .9); bogen_n = get_child(get_child_count() - 1); bogen_n.visible = false; _katapult_pose()
func _katapult_pose() -> void:
	var f := _face(kan.a); var s := f.cross(Vector3.UP); kan.l.transform = Transform3D(Basis(s, Vector3.UP, -f), kan.p); kan.r.transform = kan.l.transform * Transform3D(Basis(Vector3.RIGHT, float(kan.w)), Vector3(0, .64, 0))
func _muendung() -> Vector3: return kan.p + Vector3.UP * 2.6 - _face(kan.a) * 1.2
func _katapult_step(dt: float) -> void:
	var on := ride == "katapult"; kan.los = maxf(0, kan.los - dt)
	if kan.los > 0: kan.wv += ((.62 - kan.w) * 900.0 - kan.wv * 9.0) * dt
	else: kan.wv += ((KRUH - kan.w) * 40.0 - kan.wv * 9.0) * dt
	kan.w += kan.wv * dt
	if kan.w < KRUH: kan.w = KRUH; kan.wv = 0.0
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8
	if kan.wurf > 0 and sk and sk.st == Skater.S.AIR:
		kan.wurf = 0; var d := _dir(kan.a, kan.e); var m := _muendung(); sk.position = m; sk.vel = d * 29.5; sk.fwd = _face(kan.a); sk.switch = false; sk.up = Vector3.UP; sk.ghost = .2; schuss_p = m; c_cool = 2.5; kan.los = .55; Sfx.play("lineal", 2); game.cam.shake = .8; game.fx.dust(kan.p + Vector3.UP * .4, 1.2); game.combo.add("Vom Lineal geschnippt", 700)
	if schuss_p != Vector3.INF and sk:
		if sk.st == Skater.S.BAIL and sk.position.distance_to(schuss_p) > 3.0 or sk.st in [Skater.S.GROUND, Skater.S.GRIND, Skater.S.VERT, Skater.S.RIDE]:
			var L := Vector2(sk.position.x - schuss_p.x, sk.position.z - schuss_p.z).length(); var heil: bool = sk.st != Skater.S.BAIL; schuss_p = Vector3.INF
			if L > 6.0:
				var neu: bool = heil and L > schuss_best; game.hud.msg("KATAPULTFLUG  %d m%s" % [int(L), "  REKORD" if neu else ("" if heil else "  (Landung üben)")], Color(1, .8, .35))
				if heil: game.combo.add("Katapultflug %d m" % int(L), int(L * 60), true)
				if neu: schuss_best = L; game.extra.schuss = L; game._save()
				if heil and L >= SCHUSS_ZIEL: game.done("schuss"); Sfx.play("crowd_3", -2)
	bogen_n.visible = on
	if on:
		kan.a = kan.a - sk.inp.dir.x * dt * .95; kan.e = clampf(kan.e - sk.inp.dir.y * dt * .7, .25, 1.25); _katapult_pose(); var m := _muendung(); var v := _dir(kan.a, kan.e) * 29.5; var zu := false
		for i in 26:   # gepunktete Flugbahn bis zum ersten Hindernis
			var t := .10 + i * .14; var p := m + v * t + Vector3.DOWN * Skater.G * .5 * t * t; var o := m + v * (t - .14) + Vector3.DOWN * Skater.G * .5 * (t - .14) * (t - .14)
			if not zu and i > 1 and _cray(o, p, 1): zu = true
			bogen.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * (.5 + i * .02)), p)); bogen.set_instance_color(i, Color(0, 0, 0, 0) if zu else Color(1, .75, .25, .75))
		if absf(sk.inp.dir.x) + absf(sk.inp.dir.y) > .3 and horn_t <= 0: horn_t = .5; Sfx.play("holz", -14, 1.3)
		return
	_katapult_pose()
	if sk and sk.active and c_cool <= 0 and ride == "" and schuss_p == Vector3.INF and kan.los <= 0 and sk.st in [Skater.S.GROUND, Skater.S.AIR] and absf(sk.position.y - kan.p.y) < 1.5:
		var l: Vector3 = kan.l.transform.affine_inverse() * sk.position
		if absf(l.x) < 1.1 and l.z > -2.2 and l.z < 3.4: _enter("katapult"); Sfx.play("holz", -2)

# ================================================================ Spielzeugeisenbahn: fährt von allein im Kreis, lässt sich kapern und kann entgleisen
var zg := {}
var gleis := PackedVector3Array()
var gkr := PackedFloat32Array()   ## Krümmung je Punkt
var gb := 0.0
var zug_t := -1.0
var zug_best := 0.0
var dampf: CPUParticles3D
const ZL := [0.0, 4.15, 8.0]      ## Abstand der Wagenmitten zur Lok
func _gp(s: float) -> Vector3: var n := gleis.size(); var x := fposmod(s, float(n)); var i := int(x); return gleis[i].lerp(gleis[(i + 1) % n], x - i)
func _zug() -> void:
	for q: Array in data.gleis.p: gleis.append(Vector3(q[0], q[1], q[2]))
	var n := gleis.size(); gb = float(data.gleis.bhf)
	for i in n: var a := gleis[(i + 2) % n] - gleis[i]; var b := gleis[i] - gleis[(i - 2 + n) % n]; gkr.append(b.signed_angle_to(a, Vector3.UP) / 2.0)
	zg = {n = [_part("Lok", gleis[0] + Vector3.UP), _part("Waggon_1", gleis[0] + Vector3.UP), _part("Waggon_2", gleis[0] + Vector3.UP)]}
	dampf = _puffs(34, 1.5, .8, Color(.95, .95, .97, .6)); dampf.direction = Vector3.UP; dampf.initial_velocity_min = 1.6; dampf.initial_velocity_max = 2.8; add_child(dampf); _zug_home()
func _zug_home() -> void: zg.s = gb; zg.v = 0.0; zg.kipp = 0.0; zg.halt = 3.0; zg.aus = 0.0; zg.meld = 0.0; zug_t = -1.0; _zug_pose()
func _zug_pose() -> void:
	for i in 3:
		var s: float = zg.s - ZL[i]; var a := _gp(s + 1.0); var b := _gp(s - 1.0); var f := (a - b).normalized(); var u := Vector3.UP; var k := clampf(float(zg.kipp), 0, 1.4) * .32 * signf(zg.get("ks", 1.0)); u = u.rotated(f, k); zg.n[i].transform = Transform3D(Basis(f.cross(u).normalized(), u, -f).orthonormalized(), (a + b) * .5 + Vector3.UP * (.04 + absf(k) * .5))
func _kurve_naht() -> bool:
	for d: float in [0.0, 3.0, 6.0, 9.0, 12.0]: if absf(gkr[int(fposmod(zg.s + d, float(gleis.size())))]) > .05: return true
	return false
func _zug_step(dt: float) -> void:
	var on := ride == "zug"
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; zug_t = -1.0
	if zg.aus > 0:   # entgleist: Wagen purzeln, dann setzt jemand den Zug zurück aufs Gleis
		zg.aus -= dt
		for i in 3:
			var n: MeshInstance3D = zg.n[i]; var v: Vector3 = zg.ev[i]; v.y -= 14.0 * dt; n.position += v * dt; if n.position.y < .7: n.position.y = .7; v = Vector3(v.x * .9, absf(v.y) * .3, v.z * .9)
			zg.ev[i] = v; if v.length() > .5: n.rotate(Vector3(v.z, 0, -v.x).normalized(), v.length() * .22 * dt)
		if zg.aus <= 0: _zug_home(); game.fx.dust(zg.n[0].position, 1.0)
		return
	var tgt := 5.5; var acc := 3.0
	if on:
		tgt = 22.0 if sk.inp.dir.y < -.3 or sk.has("Turbo") else (2.0 if sk.inp.dir.y > .3 else 9.0); acc = 6.5 if tgt > zg.v else (15.0 if tgt < 5.0 else 2.6)
		if sk.inp.grab_held and horn_t <= 0: horn_t = 1.1; Sfx.play("tuten", -2, randf_range(.97, 1.04))
	elif zg.halt > 0: tgt = 0.0; acc = 6.0; zg.halt -= dt; if zg.halt <= 0: Sfx.play("tuten", -10 if game and game.cam.global_position.distance_to(zg.n[0].position) < 50 else -30)
	zg.v = move_toward(zg.v, tgt, acc * dt); var so: float = zg.s; zg.s += zg.v * dt; var N := float(gleis.size()); var kr := gkr[int(fposmod(zg.s, N))]
	if absf(kr) > .05 and zg.v > 12.2: zg.ks = signf(kr); zg.kipp += (zg.v - 12.2) * .42 * dt
	else: zg.kipp = maxf(0, zg.kipp - dt * 1.6)
	if zg.kipp > .15 and horn_t <= 0: horn_t = .5; Sfx.play("quietsch_rad", -6)
	if fposmod(zg.s - gb, N) < fposmod(so - gb, N):   # am Bahnhof vorbei
		if on:
			if zug_t > 5.0:
				var t := zug_t; var best := zug_best <= 0 or t < zug_best; game.hud.msg("RUNDE! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); game.combo.add("Zugrunde", 6000 if t < ZUG_ZIEL else 2500, true)
				if best: zug_best = t; game.extra.zug = t; game._save()
				if t < ZUG_ZIEL: game.done("zug"); Sfx.play("crowd_3", -2)
			else: game.hud.msg("ABFAHRT! RUNDE LÄUFT", Color(.5, 1, .7)); Sfx.play("pfeife", -2)
			zug_t = 0.0
		else: zg.halt = 4.0; zg.s = gb
	if on and zug_t >= 0: zug_t += dt
	_zug_pose()
	dampf.emitting = zg.v > 1.0; dampf.position = zg.n[0].transform * Vector3(0, 2.95, -1.18); dampf.speed_scale = .7 + zg.v * .05
	if zg.kipp > 1.0:
		zg.aus = 3.4; zg.ev = []; zg.kipp = 0.0
		for i in 3: var f: Vector3 = -zg.n[i].transform.basis.z; zg.ev.append(f * zg.v * .8 + f.cross(Vector3.UP) * float(zg.ks) * 4.0 + Vector3.UP * (5.0 + i))
		Sfx.play("rumms", 1); Sfx.play("blech", 0); game.cam.shake = .9; game.fx.dust(zg.n[0].position, 2.0)
		if on: zug_t = -1.0; ride = ""; c_cool = 4.0; sk.st = Skater.S.AIR; sk.vel = zg.ev[0] + Vector3.UP * 2.0; sk.bail("vorn"); game.hud.msg("ENTGLEIST! IN DEN KURVEN BREMSEN", Color(1, .5, .4))
		return
	if on: _anstupsen(); return
	if sk == null or not sk.active or c_cool > 0 or ride != "" or sk.st not in [Skater.S.GROUND, Skater.S.AIR, Skater.S.GRIND]: return
	for i in 3:
		var l: Vector3 = zg.n[i].transform.affine_inverse() * sk.position
		if absf(l.x) < 1.2 and absf(l.z) < 2.2 and l.y > -1.0 and l.y < 3.6:
			var f: Vector3 = -zg.n[i].transform.basis.z
			zg.v = clampf(sk.vel.dot(f), 3.0, 14.0); if sk.st == Skater.S.GRIND: sk._to_air()
			_enter("zug"); Sfx.play("tuten", -2); game.combo.add("Zug gekapert", 500, true); return
	_anstupsen()
## Der Zug schiebt das Auto vom Gleis
func _anstupsen() -> void:
	for i in 3:
		var d: Vector3 = au.p - zg.n[i].position; d.y = 0
		if d.length() < 2.6 and absf(au.p.y - zg.n[i].position.y) < 1.5:
			var s: Vector3 = zg.n[i].transform.basis.x; s = s * (1.0 if d.dot(s) > 0 else -1.0); au.p += s * .10; au.v += s * 1.2; au.idle = 0.0
			if rumms_t <= 0: rumms_t = .7; Sfx.play("rumms", -8, 1.3)

# ================================================================ Glasmurmel: auf ihr balancierst du die Murmelbahn hinunter
const MU_R := .80
var mu := {}
var mbahn := PackedVector3Array()
var sterne_m: Array[Dictionary] = []
var stern_n := 0
func _mp(s: float) -> Vector3: var x := clampf(s, 0, mbahn.size() - 1.001); var i := int(x); return mbahn[i].lerp(mbahn[i + 1], x - i)
func _mframe(s: float) -> Basis:   ## x = quer, y = Bahnnormale, z = -Fahrtrichtung
	var t := (_mp(s + .8) - _mp(s - .8)).normalized(); var q := t.cross(Vector3.UP).normalized(); return Basis(q, q.cross(t), -t)
func _murmel() -> void:
	for q: Array in data.murmelbahn.p: mbahn.append(Vector3(q[0], q[1], q[2]))
	var n := MeshInstance3D.new(); var s := SphereMesh.new(); s.radius = MU_R; s.height = MU_R * 2.0; s.radial_segments = 40; s.rings = 20; var m := ShaderMaterial.new(); m.shader = load("res://shaders/blase.gdshader"); m.set_shader_parameter("zittern", 0.0); m.set_shader_parameter("dicke", .34); m.set_shader_parameter("wirbel", 1.0); m.set_shader_parameter("ton", Color(.35, .75, 1.0)); s.material = m; n.mesh = s; n.sorting_offset = 1; add_child(n); mu = {n = n}; _mu_home()
	for i in 9:
		var S := 14.0 + i * 19.0; var w: float = [0.0, -1.0, 1.0, -1.0, 0.0, 1.0, -1.0, 1.0, 0.0][i]; var b := _mframe(S); var p := _mp(S) + b.y * (1.95 - .15 * absf(w)) + b.x * w * 1.0; var h := MeshInstance3D.new(); h.mesh = item_mesh["Goldbaustein"]; h.scale = Vector3.ONE * 1.35; h.position = p; add_child(h); _lit(h, p, Color(1, .8, .3, .9)); var g := MeshInstance3D.new(); g.mesh = Fx.halo_mesh(); g.scale = Vector3.ONE * 1.9; g.position = p; add_child(g); g.set_instance_shader_parameter("col", Color(1, .8, .25, .45)); sterne_m.append({s = S, w = w, h = h, g = g, on = false})
func _mu_home() -> void: mu.s = 1.6; mu.v = 0.0; mu.ph = 0.0; mu.pv = 0.0; mu.st = 0; mu.t2 = 0.0; mu.roll = Basis.IDENTITY; mu.fv = Vector3.ZERO; _mu_pose(0.0)
func _mu_pose(dt: float) -> void:
	var b := _mframe(mu.s); var r := float(data.murmelbahn.r); var ax := _mp(mu.s) + b.y * r; var d: Vector3 = -b.y * cos(mu.ph) + b.x * sin(mu.ph); mu.p = ax + d * (r - MU_R); mu.t = -b.z; mu.u = (-d * .45 + b.y * .55 + b.x * sin(mu.ph) * -.25).normalized(); mu.u = (mu.u - mu.t * (mu.u as Vector3).dot(mu.t)).normalized(); mu.roll = (Basis(b.x, -mu.v * dt / MU_R) * Basis(b.z, mu.pv * dt * .9) * mu.roll).orthonormalized(); mu.n.transform = Transform3D(mu.roll, mu.p)
func _mu_step(dt: float) -> void:
	var on := ride == "murmel"
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; mu.st = 2
	for q in sterne_m: if q.h.visible: q.h.rotation.y += dt * 2.5
	if mu.st == 0:
		if sk and sk.active and c_cool <= 0 and ride == "" and sk.st in [Skater.S.GROUND, Skater.S.AIR, Skater.S.GRIND] and (sk.position + Vector3.UP * .4).distance_to(mu.p) < 1.5:
			if sk.st == Skater.S.GRIND: sk._to_air()
			mu.st = 1; mu.v = 3.0; stern_n = 0; _enter("murmel"); Sfx.play("glockenspiel", -2, .8); game.combo.add("Auf die Murmel", 500, true)
			for q in sterne_m: q.on = false; q.h.visible = true; q.g.visible = true
		return
	if mu.st == 3:   # unten: rollt über den Boden aus und liegt dann wieder oben
		mu.t2 += dt; var v: Vector3 = mu.fv; v.y -= 14.0 * dt; mu.p += v * dt
		var h := _cray(mu.p + Vector3.UP * .4, mu.p + Vector3.DOWN * (MU_R + .05), 1)
		if h: mu.p.y = h.position.y + MU_R; v.y = maxf(v.y, -v.y * .4 if v.y < -2.0 else 0.0)
		var w := _cray(mu.p, mu.p + Vector3(v.x, 0, v.z).normalized() * (MU_R + .1), 1); if w: v = v.bounce(w.normal) * .6
		mu.fv = v * (1.0 - .5 * dt); var hv := Vector3(v.x, 0, v.z); if hv.length() > .1: mu.roll = (Basis(Vector3.UP.cross(hv.normalized()), hv.length() * dt / MU_R) * mu.roll).orthonormalized()
		mu.n.transform = Transform3D(mu.roll, mu.p); if mu.t2 > 5.0: game.fx.burst(mu.p, Color(.5, .85, 1)); _mu_home()
		return
	var b := _mframe(mu.s); var sl := -(b * Vector3(0, 0, -1)).y; var th: float = sk.inp.dir.y if on else 0.0; mu.v += (Skater.G * sl * 1.25 + (3.2 if th < -.3 else (-4.5 if th > .3 else 0.0)) + (1.4 if mu.v < 5.0 else 0.0) - .0135 * mu.v * mu.v) * dt; mu.v = maxf(mu.v, 2.4)
	var t0 := _mp(mu.s + 2.0) - _mp(mu.s); var t1 := _mp(mu.s) - _mp(mu.s - 2.0); var kr := Vector2(t1.x, t1.z).angle_to(Vector2(t0.x, t0.z)) / 2.0; mu.pv += ((sk.inp.dir.x if on else 0.0) * 12.0 - sin(mu.ph) * 5.0 - kr * mu.v * mu.v * .22 - mu.pv * 2.6) * dt; mu.ph += mu.pv * dt
	if absf(mu.ph) > 1.32: mu.ph = clampf(mu.ph, -1.32, 1.32); mu.pv *= -.35
	var so: float = mu.s; mu.s += mu.v * dt; _mu_pose(dt)
	if on:
		for q in sterne_m:
			if q.on or so > q.s or mu.s < q.s: continue
			if absf(mu.ph - q.w * .95) < .55: q.on = true; stern_n += 1; q.h.visible = false; q.g.visible = false; Sfx.play("ring", -2, 1.0 + stern_n * .05); game.fx.burst(q.h.position, Color(1, .85, .3)); game.combo.add("Goldstein", 300, true); game._bonus(100)
	if mu.s > mbahn.size() - 1.6:
		mu.st = 3; mu.t2 = 0.0; mu.fv = (mu.t as Vector3) * mu.v
		if on:
			ride = ""; c_cool = 2.0; var d := Vector3(mu.t.x, 0, mu.t.z).normalized(); sk.alight(mu.p + Vector3(0, .15, 0) + d * 1.4, d); sk._to_air(); sk.vel = d * maxf(mu.v, 9.0) + Vector3.UP * 3.0; game.hud.msg("MURMELBAHN GESCHAFFT!  %d/%d" % [stern_n, sterne_m.size()], Color(1, .85, .3)); game.combo.add("Murmelbahn", 2500, true); Sfx.play("clean")
			if stern_n >= sterne_m.size(): game.done("murmelbahn"); Sfx.play("crowd_3", -3); game.combo.add("Alle Goldsteine", 4000, true)

# ================================================================ Drehstuhl: dreht sich langsam, Lehne ist fest
var disc: Mover
var disc_a := 0.0
var disc_c := Vector3.ZERO
var dreh_w := 0.0
func _stuhl() -> void:
	disc_c = Vector3(data.disc.c[0], data.disc.c[1], data.disc.c[2]); var f := PackedVector3Array(); Park._disc(f, float(data.disc.r), 0.0, 40)
	for i in 8:
		var a := lerpf(-.62, .62, i / 8.0); var b := lerpf(-.62, .62, (i + 1) / 8.0); var q := func(w: float, r: float, y: float) -> Vector3: return Vector3(sin(w) * r, y, cos(w) * r)
		for R: Array in [[5.2, 0.0], [5.9, 0.0]]: Park._quad(f, q.call(a, R[0], 2.6), q.call(b, R[0], 2.6), q.call(b, R[0], 11.0), q.call(a, R[0], 11.0), Vector3(-sin(a), 0, -cos(a)) * (1.0 if R[0] < 5.5 else -1.0))
		Park._quad(f, q.call(a, 5.2, 11.0), q.call(b, 5.2, 11.0), q.call(b, 5.9, 11.0), q.call(a, 5.9, 11.0), Vector3.UP)
	disc = Mover.new(); disc.body = StaticBody3D.new(); disc.body.collision_layer = 4; disc.body.set_meta("surf", "wood"); disc.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sp := ConcavePolygonShape3D.new(); sp.set_faces(f); cs.shape = sp; disc.body.add_child(cs); add_child(disc.body); movers.append(disc); disc.node = _part("Sitz", disc_c + Vector3(0, 1.5, 0)); disc.fling = 1.4; _drehen(0); _drehen(0)
func _drehen(dt: float) -> void: disc_a += dt * .80; disc.set_to(Transform3D(Basis(Vector3.UP, -disc_a), disc_c))
func _stuhl_step(dt: float) -> void:
	_drehen(dt); if sk == null or game == null: return
	if sk.mover >= 0 and movers[sk.mover] == disc:
		dreh_w += dt * .80
		if dreh_w > PI: dreh_w = -99.0; game_gap("Karussell-Stuhl")
	elif sk.st == Skater.S.GROUND: dreh_w = 0.0

# ================================================================ Knöpfe und die sieben Kinderzimmer-Streiche
var gset := 1.0                ## Schwerkraft: beim Spieluhr-Walzer leichter
var gset_t := 0.0
var rob_t := 0.0
var teuf_t := 0.0
var nacht_t := 0.0
var katz_t := 0.0
var heiz_t := 0.0
var pads: Array[Dictionary] = []
const PADC := {spieluhr = Color(1.0, .55, .85), roboter = Color(.35, 1.0, .75), domino = Color(.9, .9, 1.0), teufel = Color(1.0, .30, .25), licht = Color(.35, .55, 1.0), katze = Color(1.0, .60, .20), heizung = Color(1.0, .85, .30)}
func _pads() -> void: for q: Array in data.schalter: _pad(Vector3(q[0], q[1], q[2]), q[3])
func _pad(p: Vector3, id: String) -> void:
	var n := _part("Taster", p + Vector3.UP); n.position = p; var c := _part("Tasterkappe", p + Vector3.UP); c.position = p; var m := (c.mesh.surface_get_material(0) as ShaderMaterial).duplicate() as ShaderMaterial; var col: Color = PADC[id]; m.set_shader_parameter("tint", col); m.set_shader_parameter("glow", Vector3(col.r, col.g, col.b) * 1.3); c.set_surface_override_material(0, m)
	var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 2.8; h.position = p + Vector3.UP * .7; add_child(h); h.set_instance_shader_parameter("col", Color(col, .30)); pads.append({id = id, p = p, n = n, c = c, h = h, in_ = false, wait = 0.0})
func _pad_step(dt: float) -> void:
	for z in pads:
		z.wait = maxf(0, z.wait - dt); var an: bool = z.wait > 0; z.c.position.y = move_toward(z.c.position.y, z.p.y + (-.12 if an or z.in_ else .02), dt * 1.2); z.h.visible = not an
		var near: bool = absf(sk.position.y - z.p.y) < .9 and Vector2(sk.position.x - z.p.x, sk.position.z - z.p.z).length() < 1.05 and sk.active and sk.st not in [Skater.S.BAIL, Skater.S.RIDE]
		if near and not z.in_ and z.wait <= 0: _press(z)
		z.in_ = near
func _ereignis(id: String, name_: String) -> void:
	var got: Dictionary = game.extra.get_or_add("fx", {}); game.combo.add(name_, 400, true)
	if not got.has(id): got[id] = true; game._save(); game.hud.msg("%s!   STREICH %d/7" % [name_.to_upper(), got.size()], Color(1, .8, .35))
	else: game.hud.msg("%s!" % name_.to_upper(), Color(1, .8, .35))
	if got.size() >= 7: game.done("fx")
func _press(z: Dictionary) -> void:
	Sfx.play("knopf", 0)
	match z.id:
		"spieluhr": z.wait = 27.0; gset = .55; gset_t = 25.0; Sfx.play("spieluhr", 0); _ereignis("spieluhr", "Spieluhr-Walzer"); if sk.st == Skater.S.GROUND: sk._to_air(); sk.vel.y = 3.4
		"roboter":
			z.wait = 24.0; rob_t = 22.0; Sfx.play("robo", 0); _ereignis("roboter", "Roboter-Disco")
			for s in robs: if s.st != 0: _rob_home(s)
		"domino": z.wait = 26.0; _domino_auf(); dom[0].on = true; _ereignis("domino", "Domino Day")
		"teufel": z.wait = 7.0; teuf_t = 5.0; Sfx.play("feder", 1); Sfx.play("teufel", -2); _ereignis("teufel", "Springteufel")
		"licht": z.wait = 27.0; nacht_t = 25.0; Sfx.play("klick", 0); _ereignis("licht", "Licht aus")
		"katze": z.wait = 16.0; katz_t = 14.0; Sfx.play("miau", 1); _ereignis("katze", "Katze geweckt")
		"heizung": z.wait = 15.0; heiz_t = 12.6; heiz_i = 0; heiz_n = 0.0; _ereignis("heizung", "Heizungskonzert")

# ---------- Zinnsoldaten: umfahren, Tschako fliegt extra
var zinn: Array[Dictionary] = []
var zinn_n := 0
func _zinn() -> void:
	for q: Array in data.zinn: var p := Vector3(q[0], q[1], q[2]); var r := {n = _part("Zinnsoldat", p + Vector3.UP), h = _part("Tschako", p + Vector3.UP * 1.7), home = p, a = deg_to_rad(q[3]) + PI, st = 0}; zinn.append(r); _zinn_home(r); _suns(r.n, p + Vector3.UP * 1.4); _suns(r.h, p + Vector3.UP * 1.7)
func _zinn_home(r: Dictionary) -> void: r.st = 0; r.t = 0.0; r.n.transform = Transform3D(Basis(Vector3.UP, r.a), r.home); r.h.transform = Transform3D(Basis(Vector3.UP, r.a), r.home + Vector3.UP * 1.74)
func _zinn_step(dt: float) -> void:
	var b := sk.position; var v := sk.vel; var i := 0; var auto_ := ride == "auto"
	for r in zinn:
		i += 1
		if r.st == 0:
			if gset_t > 0:   # Walzer: Soldaten drehen sich im Dreivierteltakt
				r.n.rotation.y += dt * 2.6; r.h.rotation.y = r.n.rotation.y; r.h.position.y = r.home.y + 1.74 + maxf(sin(gset_t * 7.0 + i), 0.0) * .3
			elif r.h.position.y > r.home.y + 1.75: r.h.position.y = r.home.y + 1.74
			var q: Vector3 = au.p if auto_ else b; var w: Vector3 = au.v if auto_ else v
			if absf(q.y - r.home.y - .3) < 1.6 and w.length() > 1.5 and Vector2(q.x - r.home.x, q.z - r.home.z).length() < (1.9 if auto_ else .78) and (auto_ or sk.st != Skater.S.RIDE):
				r.st = 1; r.t = 0.0; r.v = Vector3(w.x, 0, w.z) * .75 + Vector3.UP * 2.2; r.hv = Vector3(w.x * 1.1 + randf_range(-2, 2), 6.5 + w.length() * .2, w.z * 1.1 + randf_range(-2, 2)); var h := Vector3(w.x, 0, w.z).normalized(); r.w = Vector3.UP.cross(h) * (3.5 + w.length() * .3); r.hw = Vector3(randf_range(-9, 9), randf_range(-6, 6), randf_range(-9, 9)); zinn_n += 1
				Sfx.play("zinn", 1, randf_range(.9, 1.15)); game.combo.add("Zinnsoldat gefallen", 200, true); game.cam.shake = maxf(game.cam.shake, .2)
				if zinn_n == 12: game.done("zinn")
				elif zinn_n < 12: game.hud.msg("ZINNSOLDATEN %d/12" % zinn_n, Color(.85, .88, 1))
		else:
			r.t += dt; _fall(r, "n", "v", "w", .20, dt); _fall(r, "h", "hv", "hw", .14, dt)
			if r.t > 30.0 and b.distance_squared_to(r.home) > 260.0: _zinn_home(r)
func _fall(r: Dictionary, n: String, v: String, w: String, hoch: float, dt: float) -> void:
	if r.t > 9.0: return
	var k: MeshInstance3D = r[n]; r[v].y -= 14.0 * dt; var st: Vector3 = r[v] * dt; var h := _cray(k.position + Vector3.UP * .3, k.position + Vector3.UP * .3 + st + st.normalized() * (.3 + hoch if st.y < 0 and absf(st.y) > Vector2(st.x, st.z).length() else .45), 1)
	if h:
		if h.normal.y > .6: k.position.y = h.position.y + hoch; if r[v].y < -2.5: Sfx.play("zinn", -14, randf_range(1.0, 1.4))
		r[v] = (r[v] as Vector3).bounce(h.normal) * Vector3(.62, .32, .62); st = Vector3.ZERO; r[w] *= .6
		if absf(r[v].y) < .6 and h.normal.y > .6: r[v].y = 0.0; r[v] *= .8
	k.position += st; var ww: Vector3 = r[w]
	if n == "n" and k.basis.y.y < .12: r[w] = ww * .8   # liegt flach
	if ww.length() > .2: k.basis = (Basis(ww.normalized(), ww.length() * dt) * k.basis).orthonormalized()

# ---------- Seifenblasen treiben durchs Zimmer; hindurchfahren und platzen lassen
var blasen: Array[Dictionary] = []
var blas_n := 0
func _blasen() -> void:
	var sh_: Shader = load("res://shaders/blase.gdshader"); var s := SphereMesh.new(); s.radius = .5; s.height = 1.0; s.radial_segments = 28; s.rings = 14; var m := ShaderMaterial.new(); m.shader = sh_; s.material = m
	for q: Array in data.blasen:
		for i in 2 if int(q[5]) else 1:
			var n := MeshInstance3D.new(); n.mesh = s; n.sorting_offset = 1; add_child(n); blasen.append({n = n, c = Vector3(q[0], q[1], q[2]), r = Vector2(q[3], q[4]) * (1.0 if i == 0 else .6), t = randf() * TAU + i * PI, z = randf() * 9.0, weg = 0.0, da = 1.0, g = randf_range(1.5, 2.3) * (1.0 if i == 0 else .6), k = 1.0})
func _blas_step(dt: float) -> void:
	for g in blasen:
		g.weg = maxf(0, g.weg - dt); g.k = move_toward(g.k, 0.0 if g.weg > 0 else 1.0, dt * (9.0 if g.weg > 0 else .7)); g.n.visible = g.k > .02; g.t += dt * .9 / maxf(g.r.x + g.r.y, 3.0); g.z += dt
		var p: Vector3 = g.c + Vector3(cos(g.t) * g.r.x, sin(g.z * .7) * .7, sin(g.t) * g.r.y); g.n.transform = Transform3D(Basis.from_scale(Vector3.ONE * float(g.g) * (float(g.k) if g.weg <= 0 else 1.25)), p)
		if g.weg <= 0 and g.k > .8 and sk.active and sk.st != Skater.S.BAIL and (sk.position + Vector3.UP * .9).distance_to(p) < 1.0 + g.g * .5:
			g.weg = 26.0; g.k = .3; blas_n += 1; Sfx.play("plopp", 0, randf_range(.85, 1.25)); game.fx.burst(p, Color(.7, .9, 1)); game.combo.add("Seifenblase", 250, true); game.combo.grow(60)
			if blas_n == 10: game.hud.msg("ZEHN SEIFENBLASEN!  SAUBERE SACHE", Color(.7, .95, 1)); game.combo.add("Schaumparty", 3000, true); Sfx.play("crowd_3", -6)
			elif blas_n < 10: game.hud.msg("PLOPP   %d/10" % blas_n, Color(.7, .95, 1))

# ---------- Aufziehroboter: stehen herum; auf Knopfdruck marschieren und tanzen sie
var robs: Array[Dictionary] = []
func _roboter() -> void:
	for q: Array in data.roboter:
		var p := Vector3(q[0], q[1], q[2]); var n := _part("Roboter", p + Vector3.UP); var s := {n = n, b = [], home = p, a = randf() * TAU, st = 0, t = 0.0}
		for i in 2: var b := _part("Robotbein", p + Vector3.UP, n); b.position = Vector3([-.20, .20][i], 0, 0); s.b.append(b)
		robs.append(s); _rob_home(s); _suns(n, p + Vector3.UP * 1.4)
func _rob_home(s: Dictionary) -> void: s.st = 0; s.t = 0.0; s.n.transform = Transform3D(Basis(Vector3.UP, s.a), s.home)
func _rob_step(dt: float) -> void:
	rob_t = maxf(0, rob_t - dt); var i := 0; var takt := rob_t * 7.4
	for s in robs:
		i += 1; var n: MeshInstance3D = s.n
		if s.st == 0:
			var an := rob_t > 0; var k := sin(takt + i * PI)
			for j in 2: s.b[j].position.y = maxf(0, k * (1.0 if j else -1.0)) * .16 if an else 0.0
			if an:   # im Kreis marschieren, dann auf der Stelle drehen
				var w := i * TAU / robs.size() + rob_t * .35; var c := Vector3(27, 0, -40); var z := c + Vector3(cos(w), 0, sin(w)) * 3.6; var d := z - n.position; d.y = 0; n.position += d.limit_length(dt * 1.7); n.rotation = Vector3(0, lerp_angle(n.rotation.y, atan2(-d.x, -d.z) if d.length() > .3 else n.rotation.y + dt * 4.0, _turn(6, dt)), sin(takt * .5 + i) * .10); n.position.y = s.home.y + absf(k) * .05
			elif n.position.distance_to(s.home) > .05: var d: Vector3 = s.home - n.position; n.position += d.limit_length(dt * 1.2); n.rotation = Vector3(0, atan2(-d.x, -d.z), 0)
			if sk.active and sk.st in [Skater.S.GROUND, Skater.S.AIR] and absf(sk.position.y - n.position.y) < 1.7 and Vector2(sk.position.x - n.position.x, sk.position.z - n.position.z).length() < .85 and sk.vel.length() > 1.5:
				s.st = 1; s.t = 0.0; s.v = Vector3(sk.vel.x, 0, sk.vel.z) * .7 + Vector3.UP * 3.0; s.w = Vector3.UP.cross(s.v.normalized()) * 5.0; Sfx.play("zinn", 0, .7); Sfx.play("robo_aus", -3, randf_range(.9, 1.2)); game.combo.add("Roboter umgeworfen", 250, true)
		else:
			s.t += dt; _fall(s, "n", "v", "w", .45, dt)
			for j in 2: s.b[j].position.y = maxf(0, sin(s.t * 14.0) * (1.0 if j else -1.0)) * .16 * clampf(4.0 - s.t, 0, 1)
			if s.t > 16.0 and sk.position.distance_squared_to(s.n.position) > 120.0: _rob_home(s)

# ---------- Springteufel: wirft jeden hoch, der zu nah steht
var tkiste: MeshInstance3D
var tdeck: MeshInstance3D
var teufel: MeshInstance3D
var tk := 0.0
var tkv := 0.0
var tzu := 0.0
func _teufel() -> void:
	var q: Array = data.kiste; var p := Vector3(q[0], q[1], q[2]); var b := Basis(Vector3.UP, deg_to_rad(q[3])); tkiste = _part("Teufelskiste", p + Vector3.UP * 2.6); tkiste.transform = Transform3D(b, p); teufel = _part("Springteufel", p + Vector3.UP * 4.0); tdeck = _part("Kistendeckel", p + Vector3.UP * 3.0)
	var sb := StaticBody3D.new(); sb.collision_layer = 1; sb.set_meta("surf", "wood"); var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(2.4, 2.3, 2.4); cs.shape = bx; sb.add_child(cs); sb.transform = Transform3D(b, p + Vector3.UP * 1.15); add_child(sb); _teufel_pose()
func _teufel_pose() -> void:
	var t := tkiste.transform; var k := maxf(tk, .02); teufel.transform = Transform3D(t.basis * Basis(Vector3.RIGHT, sin(tk * 9.0) * .06) * Basis.from_scale(Vector3(.9, k, .9)), t * Vector3(0, .15, 0)); teufel.visible = tk > .06; tdeck.transform = Transform3D(t.basis * Basis(Vector3.RIGHT, clampf(tk * 3.2, 0, 1) * 2.0), t * Vector3(0, 2.2, 1.2))
func _teufel_step(dt: float) -> void:
	teuf_t = maxf(0, teuf_t - dt); tzu = maxf(0, tzu - dt)
	if teuf_t <= 0 and tk < .05:   # wer auf der Kiste landet, löst ihn auch aus
		var l: Vector3 = tkiste.transform.affine_inverse() * sk.position
		if tzu <= 0 and sk.st == Skater.S.GROUND and absf(l.x) < 1.3 and absf(l.z) < 1.3 and absf(l.y - 2.3) < .5: teuf_t = 4.0; tzu = 6.0; Sfx.play("feder", 1); Sfx.play("teufel", -2)
	var an := teuf_t > 0; tkv += (((1.0 if an else 0.0) - tk) * (150.0 if an else 50.0) - tkv * (7.0 if an else 12.0)) * dt; tk = clampf(tk + tkv * dt, 0, 1.35); _teufel_pose()
	if an and tkv > 2.0 and sk.active and sk.st in [Skater.S.GROUND, Skater.S.AIR] and sk.position.y < 6.0:
		var d := sk.position - tkiste.position; d.y = 0
		if d.length() < 3.6 and sk.vel.y < 6.0:
			if sk.st == Skater.S.GROUND: sk._to_air()
			sk.vel = Vector3(sk.vel.x, 17.5, sk.vel.z) + d.normalized() * 2.0; game.cam.shake = .6; game.combo.add("Vom Teufel geschleudert", 800, true)

# ---------- Dominosteine
var dom: Array[Dictionary] = []
var dom_n := 0
var dom_t := 0.0
func _domino() -> void:
	var D: Array = data.domino
	for i in D.size(): var p := Vector3(D[i][0], D[i][1], D[i][2]); var a := p if i + 1 < D.size() else Vector3(D[i - 1][0], 0, D[i - 1][2]); var b := Vector3(D[i + 1][0], 0, D[i + 1][2]) if i + 1 < D.size() else p; var d := b - a; d.y = 0; d = d.normalized(); dom.append({n = _part("Domino", p + Vector3.UP), p = p, d = d, w = 0.0, v = 0.0, on = false, g = false})
	_domino_auf()
func _domino_auf() -> void:
	dom_n = 0; dom_t = 0.0
	for z in dom: z.w = 0.0; z.v = 0.0; z.on = false; z.g = false; _dom_pose(z)
func _dom_pose(z: Dictionary) -> void:
	var d: Vector3 = z.d; var s := d.cross(Vector3.UP); var b := Basis(s, Vector3.UP, -d); var h := .14; z.n.transform = Transform3D(b, z.p + d * h) * Transform3D(Basis(Vector3.RIGHT, -float(z.w)), Vector3.ZERO) * Transform3D(Basis.IDENTITY, Vector3(0, 0, h))
func _dom_step(dt: float) -> void:
	for i in dom.size():
		var z := dom[i]
		if not z.on:
			if sk.active and sk.st in [Skater.S.GROUND, Skater.S.AIR] and absf(sk.position.y - z.p.y) < 1.6 and Vector2(sk.position.x - z.p.x, sk.position.z - z.p.z).length() < .75 and sk.vel.length() > 1.0: z.on = true; z.v = 1.5
			continue
		var letzt := i == dom.size() - 1; var ende := 1.42 if letzt or dom[i + 1].w > 1.35 else 1.10
		if z.w < ende: z.v += (sin(maxf(z.w, .06)) * 16.0 + 1.0) * dt; z.w = minf(z.w + z.v * dt, ende); _dom_pose(z)
		if z.w > .46 and not z.g:
			z.g = true; dom_n += 1; Sfx.play("domino", -5 if game.cam.global_position.distance_to(z.p) < 30 else -20, .9 + i * .025)
			if not letzt: dom[i + 1].on = true
			elif dom_n >= dom.size(): game.combo.add("Alle Steine gefallen", 2500, true); Sfx.play("crowd_3", -3); game.hud.msg("DOMINO DAY!  ALLE %d STEINE" % dom.size(), Color(1, .85, .3)); _konfetti(z.p + Vector3.UP * 1.0)
	if dom_n > 0:
		dom_t += dt; if dom_t > 24.0 and sk.position.distance_to(dom[13].p) > 9.0: _domino_auf()
var konf: CPUParticles3D
func _konfetti(p: Vector3) -> void:
	if konf == null:
		konf = CPUParticles3D.new(); konf.amount = 130; konf.lifetime = 3.6; konf.one_shot = true; konf.explosiveness = .95; konf.direction = Vector3.UP; konf.spread = 38; konf.initial_velocity_min = 8; konf.initial_velocity_max = 17; konf.gravity = Vector3(0, -7, 0); konf.damping_min = 2; konf.damping_max = 4; konf.angular_velocity_max = 500; konf.angle_max = 360; var q := QuadMesh.new(); q.size = Vector2(.24, .15); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.vertex_color_use_as_albedo = true; m.cull_mode = BaseMaterial3D.CULL_DISABLED; m.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; q.material = m; konf.mesh = q; var g := Gradient.new(); g.colors = PackedColorArray([Color(1, .2, .2), Color(1, .85, .2), Color(.2, .8, .4), Color(.3, .5, 1), Color(.9, .3, .9)]); g.offsets = PackedFloat32Array([0, .25, .5, .75, 1]); konf.color_initial_ramp = g; add_child(konf)
	konf.position = p; konf.restart(); Sfx.play("konfetti", 0)

# ---------- Die Katze: atmet, schnurrt, und wehe, man weckt sie
var kz := {}
func _katze() -> void:
	var q: Array = data.katze; var p := Vector3(q[0], q[1], q[2]); kz = {p = p, n = _part("Katze", p + Vector3.UP * 3.4), k = _part("Katzenkopf", p + Vector3(2.7, 2.6, -3.0)), o = _part("Katzenaugen", p + Vector3(2.7, 2.6, -3.0)), s = _part("Katzenschwanz", p + Vector3.UP * 2.0), wach = 0.0, kr = 0.0, a = 0.0, b = 0.0}
	for n: String in ["n", "k", "o", "s"]: _suns(kz[n], p + Vector3.UP * 4.0)
func _katz_step(dt: float) -> void:
	katz_t = maxf(0, katz_t - dt); kz.kr = maxf(0, kz.kr - dt); var d := sk.position - (kz.p as Vector3)
	if kz.kr <= 0 and sk.st == Skater.S.GROUND and d.y > 1.2 and d.y < 4.0 and Vector2(d.x / 5.0, d.z / 4.4).length() < 1.0: kz.kr = 12.0; Sfx.play("miau_leise", -4); game.combo.add("Katze gekrault", 600, true); game.hud.msg("SCHNURR ...", Color(1, .8, .5))
func _katz_pose(dt: float, t: float) -> void:
	kz.wach = move_toward(kz.wach, 1.0 if katz_t > 0 else 0.0, dt * 1.4); var w := smoothstep(0, 1, kz.wach); var at := sin(t * 1.5) * .5 + .5; var p: Vector3 = kz.p; kz.n.transform = Transform3D(Basis.from_scale(Vector3(1.0, .97 + .04 * at, 1.0)), p)
	var hp := p + Vector3(2.7, 1.35 + 1.5 * w + .05 * at, -3.2); var a := .35; var b := -.12
	if sk and w > 0: var d := sk.position + Vector3.UP - hp; a = lerpf(a, clampf(wrapf(atan2(-d.x, -d.z), -PI, PI), -1.3, 1.3), w); b = lerpf(b, clampf(atan2(d.y, Vector2(d.x, d.z).length()), -.6, .5), w)
	kz.a = lerp_angle(kz.a, a, _turn(5, dt)); kz.b = lerpf(kz.b, b, _turn(5, dt)); var bs := Basis(Vector3.UP, kz.a) * Basis(Vector3.RIGHT, kz.b) * Basis(Vector3.BACK, .16 * (1.0 - w)); kz.k.transform = Transform3D(bs, hp); kz.o.transform = Transform3D(bs, hp); kz.o.visible = w > .3 and fmod(t, 3.7) > .12; kz.s.transform = Transform3D(Basis(Vector3.UP, sin(t * (1.2 + 5.0 * w)) * (.05 + .16 * w)), p + Vector3.UP * .05)

# ---------- Spieluhr, Heizungskonzert, Leuchtsterne
var taenz: MeshInstance3D
func _spieluhr() -> void:
	var q: Array = data.spieluhr; var p := Vector3(q[0], q[1], q[2]); var n := _part("Spieluhr", p + Vector3.UP * 1.6); n.position = p; _suns(n, p + Vector3.UP * 2.0); taenz = _part("Taenzerin", p + Vector3.UP * 2.0); taenz.position = p + Vector3.UP * 1.1; _suns(taenz, p + Vector3.UP * 2.6)
	var sb := StaticBody3D.new(); sb.collision_layer = 1; sb.set_meta("surf", "wood"); var cs := CollisionShape3D.new(); var cy := CylinderShape3D.new(); cy.radius = 1.62; cy.height = 1.1; cs.shape = cy; sb.add_child(cs); sb.position = p + Vector3.UP * .55; add_child(sb)
const LIED := [0, 2, 4, 5, 7, 7, 9, 9, 7, 9, 11, 7, 5, 5, 4, 4, 2, 4, 5, 2, 0, 4, 7, 12]
const LEITER := [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19, 21, 23, 24, 26, 28, 29, 31]
var heiz_l: MultiMesh
var heiz_g := PackedFloat32Array()
var heiz_i := 0
var heiz_n := 0.0
var heiz_a := -1
func _rippe(i: int, laut := 0.0) -> void:
	if i < 0 or i >= heiz_g.size() or heiz_g[i] > .7: return
	heiz_g[i] = 1.0; Sfx.play("rippe", laut, pow(2.0, (LEITER[i % LEITER.size()] - 12) / 12.0))
func _heiz_step(dt: float) -> void:
	if heiz_t > 0:
		heiz_t -= dt; heiz_n -= dt
		if heiz_n <= 0: heiz_n = .26; var k := LEITER.find(LIED[heiz_i % LIED.size()] + (12 if heiz_i % 48 >= 24 else 0)); heiz_i += 1; heiz_g[maxi(k, 0)] = 0.0; _rippe(maxi(k, 0), -2 if game.cam.global_position.z < -20 else -9)
	var H: Array = data.heizung; var p := sk.position; var i := -1
	if p.z < -48.6 and p.y > 7.6 and p.y < 10.6 and sk.st in [Skater.S.GROUND, Skater.S.GRIND]: i = clampi(roundi((p.x - float(H[0][0])) / 2.25), 0, H.size() - 1)
	if i != heiz_a: heiz_a = i; if i >= 0: _rippe(i)
var sternh: MultiMesh
var sternc: PackedColorArray
var nacht := 0.0
func _sterne() -> void:
	var l := []; var r := RandomNumberGenerator.new(); r.seed = 7
	for i in 90:   # Decke und obere Wände voller Leuchtsterne
		var p := Vector3(r.randf_range(-60, 60), 51.7, r.randf_range(-50, 50)) if i < 66 else (Vector3([-63.6, 63.6][i % 2], r.randf_range(38, 50), r.randf_range(-40, 40))); l.append([p, Color(0, 0, 0, 0), r.randf_range(.7, 1.9)]); sternc.append(Color(.55, 1.0, .55).lerp(Color(.6, .9, 1.0), r.randf()))
	sternh = _halos(l, 1.6)
	var hl := []
	for q: Array in data.heizung: hl.append([Vector3(q[0], q[1] - .9, q[2] + 1.3), Color(0, 0, 0, 0), 1.0]); heiz_g.append(0.0)
	heiz_l = _halos(hl, 2.6)

# ================================================================ Markierungen, Sonnenstaub, Garten
var marks: Array[MeshInstance3D] = []
var last_p := Vector3.ZERO
var gong_t := 18.0
const DURCHSAGE := ["Mama ruft: Das Zimmer wird HEUTE aufgeräumt. Heute. Nicht morgen", "Der Teddy hat alles gesehen und sagt nichts", "Achtung: Der Boden ist Lava. Seit eben", "Vermisst: eine Socke. Zuletzt gesehen unterm Bett", "Wer auf einen Baustein tritt, darf laut schreien", "Die Maus beschwert sich über Rollgeräusche an der Decke", "Hausaufgabe für morgen: Kickflip in Schönschrift", "Die Katze wünscht, nicht gestört zu werden. Bis Donnerstag", "Der Papierflieger war einmal eine Mathearbeit. Es war besser so", "Noch fünf Minuten! Es sind immer noch fünf Minuten"]
func _extras() -> void:
	for i in 6: marks.append(_part("Pfeil", Vector3(8, 3, 30))); marks[i].rotation.x = PI
	var s := CPUParticles3D.new(); s.amount = 170; s.lifetime = 14.0; s.preprocess = 14.0; s.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; s.emission_box_extents = Vector3(24, 13, 26); s.position = Vector3(2, 17, -18); s.direction = Vector3(.3, .2, .4); s.spread = 180; s.gravity = Vector3.ZERO; s.initial_velocity_min = .1; s.initial_velocity_max = .5; var q := QuadMesh.new(); q.size = Vector2(.11, .11); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.blend_mode = BaseMaterial3D.BLEND_MODE_ADD; m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; m.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; m.vertex_color_use_as_albedo = true; m.albedo_texture = Fx.soft_tex(); m.disable_fog = true; q.material = m; s.mesh = q; var g := Gradient.new(); g.offsets = PackedFloat32Array([0, .2, .8, 1]); g.colors = PackedColorArray([Color(1, .9, .65, 0), Color(1, .9, .65, .6), Color(1, .9, .65, .6), Color(1, .9, .65, 0)]); s.color_ramp = g; add_child(s); staub = s
var staub: CPUParticles3D
var garten: Array[Node3D] = []
func _umgebung() -> void:   # vor dem Fenster: Rasen, Hecke, Bäume und Nachbarhäuser, alles zwanzigmal so groß wie der Skater es kennt
	var hz := Vector3(.62, .72, .82); var gs_ := SurfaceTool.new(); gs_.begin(Mesh.PRIMITIVE_TRIANGLES); var R0 := [0.0, 200.0, 420.0, 800.0, 1500.0, 2600.0]; var ga := Color(.20, .34, .08)
	for i in 5:
		for k in 24:
			var a := PI + PI * k / 24; var b := PI + PI * (k + 1) / 24; var c0 := ga.lerp(Color(hz.x, hz.y, hz.z), [0.0, .06, .16, .4, .75, 1.0][i]); var c1 := ga.lerp(Color(hz.x, hz.y, hz.z), [0.0, .06, .16, .4, .75, 1.0][i + 1]); var o := Vector3(0, -66, -58); var p0: Vector3 = o + Vector3(cos(a), 0, sin(a)) * R0[i]; var p1: Vector3 = o + Vector3(cos(b), 0, sin(b)) * R0[i]; var p2: Vector3 = o + Vector3(cos(b), 0, sin(b)) * R0[i + 1]; var p3: Vector3 = o + Vector3(cos(a), 0, sin(a)) * R0[i + 1]
			for q: Array in [[p0, c0], [p1, c0], [p2, c1], [p0, c0], [p2, c1], [p3, c1]]: gs_.set_color(q[1]); gs_.add_vertex(q[0])
	var gm := StandardMaterial3D.new(); gm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; gm.vertex_color_use_as_albedo = true; gm.vertex_color_is_srgb = false; gm.cull_mode = BaseMaterial3D.CULL_DISABLED; gm.disable_fog = true; var gi_ := MeshInstance3D.new(); gi_.mesh = gs_.commit(); gi_.material_override = gm; garten.append(gi_)
	garten.append(Umland.forest(Vector3(0, -68, 0), 560, 520, 120, 420, Vector3(.78, 1.08, .5), hz, 2400, .16, 3)); garten.append(Umland.forest(Vector3(0, -66, 0), 900, 860, 190, 640, Vector3(.8, 1.05, .66), hz, 2400, .12, 8))
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var r := RandomNumberGenerator.new(); r.seed = 5
	for q: Array in [[-300.0, -640.0, .1], [60.0, -700.0, -.1], [400.0, -620.0, .25]]: var c := Color(.92, .84, .72) * r.randf_range(.85, 1.05); c.a = 1.0; Umland.box(st, Vector3(q[0], -66, q[1]), Vector3(190, 112, 150), q[2], c, 70.0)
	garten.append(Umland.houses(st, hz, 0.0, 2600.0, grime))
	for n in garten:
		var mm := (n as MeshInstance3D).material_override as ShaderMaterial
		if mm: var sh := Shader.new(); sh.code = mm.shader.code.replace("render_mode unshaded,", "render_mode unshaded, fog_disabled,"); mm.shader = sh   # der Zimmerstaub gehört nicht in den Garten
		add_child(n)

# ================================================================ Stundenplan über dem Mauseloch
var board: SubViewport
var rows: Array = []
var t_row := 0.0
var t_off := 0
const PLAN := [["07:00", "AUFSTEHEN", "BETT", "NOCH 5 MINUTEN"], ["07:30", "ZÄHNE PUTZEN", "BAD", "NA GUT"], ["08:00", "MATHE", "SCHREIBTISCH", "FLIEGT GLEICH"], ["10:00", "GROSSE PAUSE", "TEPPICH", "ENDLICH"], ["11:00", "KUNST", "KRAKELLAND", "NOTE 1"], ["12:30", "KRÜMEL FÜR DIE MAUS", "MAUSGANG", "GEHEIM"], ["14:00", "ZUG FAHREN", "BAHNHOF", "PÜNKTLICH"], ["15:00", "ZIMMER AUFRÄUMEN", "ÜBERALL", "FÄLLT AUS"], ["16:00", "KATZE KRAULEN", "BETT", "VORSICHTIG"], ["19:30", "SKATEN", "REGAL", "NUR NOCH EINMAL"]]
func _tafel() -> void:
	var W := 1040; var H := 400; board = SubViewport.new(); board.size = Vector2i(W, H); board.disable_3d = true; board.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(board); var bg := ColorRect.new(); bg.color = Color(.012, .014, .02); bg.size = Vector2(W, H); board.add_child(bg); var fa: Font = load("res://assets/fonts/Anton.ttf"); var fb: Font = load("res://assets/fonts/BarlowB.ttf")
	var add := func(p: Vector2, s: int, f: Font, c: Color) -> Label: var l := Label.new(); l.position = p; l.add_theme_font_override("font", f); l.add_theme_font_size_override("font_size", s); l.add_theme_color_override("font_color", c); board.add_child(l); return l
	add.call(Vector2(24, 4), 46, fa, Color(1, .80, .15)).text = "STUNDENPLAN"; add.call(Vector2(620, 14), 30, fb, Color(.7, .75, .8)).text = "ORT"; rows.append([add.call(Vector2(720, 8), 40, fa, Color(.5, 1, .6))])
	for i in 7:
		var y := 70.0 + i * 46.0; var st := ColorRect.new(); st.color = Color(.04, .06, .075) if i % 2 == 0 else Color(.025, .028, .036); st.position = Vector2(12, y); st.size = Vector2(W - 24, 43); board.add_child(st)
		rows.append([add.call(Vector2(26, y - 2), 34, fb, Color(1, .85, .35)), add.call(Vector2(150, y - 2), 34, fb, Color(.95, .95, .92)), add.call(Vector2(620, y - 2), 34, fb, Color(1, .85, .35)), add.call(Vector2(720, y - 2), 32, fb, Color(.55, 1, .65))])
	var q: Array = data.tafel; var mi := MeshInstance3D.new(); var qm := QuadMesh.new(); qm.size = Vector2(q[3], q[4]); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.albedo_texture = board.get_texture(); m.albedo_color = Color(1.5, 1.5, 1.5); m.disable_fog = true; qm.material = m; mi.mesh = qm; mi.position = Vector3(q[0], q[1], q[2]); mi.rotation.y = PI; add_child(mi)
	var bx := MeshInstance3D.new(); var bm := BoxMesh.new(); bm.size = Vector3(q[3] + .3, q[4] + .3, .22); bm.material = _imat("", Color(.05, .05, .055), .5, .2); bx.mesh = bm; bx.position = Vector3(q[0], q[1], q[2] + .13); add_child(bx); _lit(bx, bx.position - Vector3(0, 0, 1)); _tafel_text()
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
func game_gap(n: String) -> void:
	for i in data.gaps.size(): if data.gaps[i].name == n: game.gap_done(i)
func _physics_process(dt: float) -> void:
	if sk != null and game != null: _portal_step(dt)
	super._physics_process(dt); c_cool = maxf(0, c_cool - dt); rumms_t = maxf(0, rumms_t - dt); horn_t = maxf(0, horn_t - dt); _stuhl_step(dt)
	if sk == null or game == null: return
	gset_t = maxf(0, gset_t - dt); nacht_t = maxf(0, nacht_t - dt)
	if gset_t <= 0 and gset < 1.0: gset = 1.0; game.hud.msg("DIE SPIELUHR IST ABGELAUFEN", Color(.8, .85, 1))
	_drive_car(dt); _rennen(dt); _fly(dt); _race(dt); _mobile_step(dt); _katapult_step(dt); _zug_step(dt); _mu_step(dt); _pad_step(dt); _zinn_step(dt); _blas_step(dt); _rob_step(dt); _teufel_step(dt); _dom_step(dt); _katz_step(dt); _heiz_step(dt)
	last_p = sk.position

var nacht_an := -1.0
func _process(dt: float) -> void:
	super._process(dt); var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO; var t := Time.get_ticks_msec() * .001
	for i in 6:
		var at: Vector3 = [au.p + Vector3.UP * 4.2, sh.p + Vector3.UP * 2.4, le.n.position + Vector3.UP * 2.8, kan.p + Vector3.UP * 2.4, zg.n[0].position + Vector3.UP * 4.0, mu.p + Vector3.UP * 2.0][i]; marks[i].visible = ride == "" and cp.distance_squared_to(at) < 3600.0 and in_cellar(cp) == in_cellar(at) and not in_krakel(cp); marks[i].position = at + Vector3.UP * absf(sin(t * 3.0)) * .5; marks[i].rotation.y = t * 1.5; marks[i].scale = Vector3.ONE * 1.4
	fluegel.rotation.y = t * 9.0; taenz.rotation.y += dt * (3.0 if gset_t > 0 else .0); _katz_pose(dt, t)
	# Licht aus: das ganze Zimmer wird blau, die Leuchtsterne gehen an
	nacht = move_toward(nacht, 1.0 if nacht_t > 0 else 0.0, dt * (3.0 if nacht_t > 0 else .9))
	if nacht != nacht_an:
		nacht_an = nacht; RenderingServer.global_shader_parameter_set("nacht", nacht); RenderingServer.global_shader_parameter_set("sun_col", SUNC * (1.0 - .97 * nacht)); himmel.set_shader_parameter("gain", 1.25 * (1.0 - .95 * nacht)); staub.visible = nacht < .3
		for n in garten: n.visible = nacht < .5
	if nacht > 0: for i in sternc.size(): sternh.set_instance_color(i, Color(sternc[i], 1.0) * nacht * (.75 + .25 * sin(t * 2.0 + i)))
	elif sternh.get_instance_color(0).a > 0: for i in sternc.size(): sternh.set_instance_color(i, Color(0, 0, 0, 0))
	for i in heiz_g.size(): if heiz_g[i] > 0: heiz_g[i] = maxf(0, heiz_g[i] - dt * 2.4); heiz_l.set_instance_color(i, Color.from_hsv(fmod(i * .052, 1.0), .7, 1.0) * heiz_g[i])
	c_lit -= dt
	if c_lit < 0:
		c_lit = .15
		if au.v.length() > .1: _lit(au.n, au.p + Vector3.UP * 1.6); _suns(au.n, au.p + Vector3.UP * 2.0); for w in wheels: _lit(w, au.p + Vector3.UP)
		if sh.v > .1: _lit(sh.n, sh.p + Vector3.UP); _suns(sh.n, sh.p + Vector3.UP * 1.0)
		if ride == "mobile": _lit(le.n, le.n.position + Vector3.UP * .8); _suns(le.n, le.n.position + Vector3.UP)
		if ride == "katapult": for n: MeshInstance3D in [kan.l, kan.r]: _suns(n, kan.p + Vector3.UP * 2.0)
		if zg.v > .1: for n: MeshInstance3D in zg.n: _lit(n, n.position + Vector3.UP * 2.4); _suns(n, n.position + Vector3.UP * 3.0)
		_suns(disc.node, disc_c + Vector3.UP * 3.0)
		for r in zinn:
			if r.st == 1 and r.t < 5.0: for n: MeshInstance3D in [r.n, r.h]: _lit(n, n.position + Vector3.UP * .4); _suns(n, n.position + Vector3.UP * .5)
		if rob_t > 0: for s in robs: _lit(s.n, s.n.position + Vector3.UP); _suns(s.n, s.n.position + Vector3.UP * 1.5)
	t_row -= dt
	if t_row < 0: t_row = 1.5; t_off = int(t / 6.0) % PLAN.size(); if cp.distance_to(Vector3(data.tafel[0], data.tafel[1], data.tafel[2])) < 55.0: _tafel_text()
	var live: bool = game != null and game.mode in ["run", "free"]; gong_t -= dt
	if gong_t < 0 and live: gong_t = randf_range(40, 70); Sfx.play("durchsage", -10); game.hud.msg(DURCHSAGE.pick_random(), Color(1, .92, .75))
	_sicht(cp)

## Nur zeigen, was man von hier sehen kann
func _sicht(cp: Vector3) -> void:
	var kr := in_krakel(cp); var tief_ := in_cellar(cp); var loch := tief_ and (cp.z > 54.0 or Vector2(cp.x - 1.0, cp.z - 46.5).length() < 17.0 or Vector2(cp.x - 56.0, cp.z - 20.5).length() < 9.0); var m := raum(cp)
	for z: String in zones:
		var on := not kr and (not tief_ or loch)
		match z:
			"Krakel": on = kr
			"Maus": on = not kr and (tief_ or cp.y < 22.0)
			"Raum", "Boden": on = not kr
			"Tisch": on = on and m != "Schrank"
		for k: MeshInstance3D in zones[z]: k.visible = on
	for n: String in pzones:
		var k: MeshInstance3D = pzones[n]
		k.visible = kr if n.begins_with("PropsKrakel") else ((not kr and (tief_ or cp.y < 14.0 and cp.z > 20.0)) if n.begins_with("PropsMaus") else not kr and (not tief_ or loch))
func _suns(m: MeshInstance3D, p: Vector3) -> void: m.set_instance_shader_parameter("isun", (1.0 if outside(p) > .4 else .35) if _cray(p, p + sun_dir() * 60.0, 1).is_empty() else 0.0)

const SEILE := {"Murmelbahnkante": ["Murmelbahn-Grind", 55.0], "Spielzeuggleis": ["Rund ums Zimmer gegrindet", 50.0], "Gardinenstange": ["Gardinenprinz", 16.0]}
var g_name := ""
var g_a := 0.0
var g_ok := false
func check(g: Node) -> void:
	if ren_best <= 0 and g.extra.has("rc"): ren_best = float(g.extra.rc)
	if race_best <= 0 and g.extra.has("ringe"): race_best = float(g.extra.ringe)
	if schuss_best <= 0 and g.extra.has("schuss"): schuss_best = float(g.extra.schuss)
	if zug_best <= 0 and g.extra.has("zug"): zug_best = float(g.extra.zug)
	if sk.st == Skater.S.GRIND:
		if sk.rail.name != g_name: g_name = sk.rail.name; g_a = 0.0; g_ok = false
		g_a += absf(sk.rail_v) * (get_physics_process_delta_time() if Engine.is_in_physics_frame() else get_process_delta_time())
		if not g_ok and SEILE.has(g_name) and g_a > float(SEILE[g_name][1]): g_ok = true; game_gap(SEILE[g_name][0])
	elif sk.st in [Skater.S.GROUND, Skater.S.BAIL]: g_name = ""

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0
	Sfx.loop("rcmotor", clampf(.15 + au.v.length() / 16.0, 0, 1) * .55 * q * clampf(1.2 - c.distance_to(au.p) / 34.0, 0, 1) if au.v.length() > .3 or ride == "auto" else 0.0, .6 + au.v.length() * .045)
	Sfx.loop("zug", clampf(zg.v / 9.0, 0, 1) * .8 * q * clampf(1.2 - c.distance_to(zg.n[0].position) / 42.0, 0, 1), .55 + zg.v * .055)
	Sfx.loop("murmelroll", clampf(mu.v / 9.0, 0, 1) * .8 * q * clampf(1.2 - c.distance_to(mu.p) / 36.0, 0, 1) if mu.st in [1, 2] else 0.0, .6 + mu.v * .05)
	Sfx.loop("papier", (.6 if ride == "flieger" else 0.0) * q, .8 + sh.v * .02)
	Sfx.loop("schnurren", clampf(1.0 - c.distance_to(kz.p) / 17.0, 0, 1) * .8 * q * (.4 if katz_t > 0 else 1.0))
	Sfx.loop("spieluhrwerk", clampf(gset_t * .5, 0, 1) * clampf(1.5 - c.distance_to(taenz.position) / 60.0, .3, 1) * .8 * q)
	Sfx.loop("wind", clampf((sk.vel.length() - 6.0) / 20.0, 0, 1) * .5 * q if sk.st == Skater.S.AIR and (sk.vel.y < -9.0 or schuss_p != Vector3.INF) else 0.0)

func ambient(p: Vector3) -> PackedVector3Array:
	var a := super.ambient(p)
	if nacht > 0 and not in_cellar(p) and not in_krakel(p): for i in a.size(): a[i] = a[i] * (1.0 - .78 * nacht)
	return a
