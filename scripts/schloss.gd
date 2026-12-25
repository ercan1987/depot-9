class_name Schloss
extends Level
## Level 9: Spukschloss Knarzenstein – Gruft, Burghof mit Burggraben-Halfpipe, Säle, Galerien, Wehrgang, Dächer, Uhrturm
## und hinter den Spiegeln ein Saal, der auf dem Kopf steht

const P := "res://assets/schloss/"
## Material: [Relief, Rauheit, Schmutz]
const TEX2 := {"mauer": [1, 1, .1], "bruch": [1, 1, .1], "quader": [1, 1, .1], "putz": [1, 1, .12], "gruftw": [1, .85, .1], "gruftb": [1, .8, .1], "kopf": [1, .75, .08], "pflast": [1, .85, .1], "erde2": [1, 1, .05], "gras": [1, 1, .05], "schiefer": [1, .7, .1], "schach": [.6, .8, .15], "glatt": [.7, .85, .1], "glattm": [.7, .8, .1], "knochen": [1, 1, .1], "kuerbis": [.8, .8, .05], "eisen": [1, .7, .1], "gold": [1, .7, .15], "stahl": [1, .7, .15], "schwarz": [1, .9, .1], "diele": [1, .75, .12], "parkett": [1, .65, .12], "eiche": [1, .9, .1], "taefer": [1, .7, .1], "torholz": [1, .9, .1], "buch": [1, .9, .05], "teppich": [1, 1, .1], "samt": [1, 1, .08]}
const TINT2 := {"mauer": Vector3(.92, .96, 1.06), "bruch": Vector3(.80, .84, .92), "quader": Vector3(.95, .96, 1.0), "putz": Vector3(.92, .90, .88), "gruftw": Vector3(.80, .86, .88), "gruftb": Vector3(.92, .95, .98), "kopf": Vector3(.88, .92, 1.02), "pflast": Vector3(.90, .92, .98), "erde2": Vector3(.85, .85, .85), "gras": Vector3(.75, .90, .70), "schiefer": Vector3(.72, .76, .92), "eisen": Vector3(.22, .22, .25), "stahl": Vector3(.75, .78, .85), "schwarz": Vector3(.35, .33, .34), "teppich": Vector3(.95, .55, .55), "eiche": Vector3(.95, .90, .85), "gold": Vector3(1, 1, 1)}
const RENN_ZIEL := 28.0
const RACE_GOAL := 32.0
const SCHUSS_ZIEL := 45.0
const FR := -40.0              ## Boden des Spiegelsaals

var fenv: Environment
func title() -> String: return "Schloss Knarzenstein"
func over_word() -> String: return "GEISTERSTUNDE"
func subtitle() -> String: return "Das Spukschloss: Burggraben-Halfpipe, Gruft, Geisterkutsche, fliegender Teppich und ein Saal hinter den Spiegeln"
func word() -> String: return "GESPENST"
func floors() -> Dictionary: return {gruft = "GRUFT", hof = "BURGHOF", saal = "SÄLE", galerie = "GALERIEN", wehr = "WEHRGANG", dach = "DÄCHER", turm = "UHRTURM", spiegel = "SPIEGELSAAL"}
func short_floors() -> Array: return ["Gruft", "Burghof", "Säle", "Galerien", "Wehrgang", "Dächer", "Uhrturm", "Spiegel"]
func album() -> Array: return [["fleder", "Plüschfledermäuse"], ["schaedel", "Goldschädel"], ["kuerbis", "Kürbislaternen"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Knarzende Dielen", "schloss_1"], ["Gruftrutscher", "schloss_2"], ["Dreizehn Schläge", "schloss_3"], ["Fledermaustango", "schloss_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 50.000 Punkte", sc = 50000}, {id = "s2", text = "Pro-Score: 200.000 Punkte", sc = 200000}, {id = "s3", text = "Sick Score: 500.000 Punkte", sc = 500000},
		{id = "letters", text = "G-E-S-P-E-N-S-T: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 8 Ebenen in einem Run"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "kutsche", text = "Geisterkutsche: Runde um den Graben unter %d s" % int(RENN_ZIEL)}, {id = "ringe", text = "Fliegender Teppich: Ringflug unter %d s" % int(RACE_GOAL)}, {id = "schuss", text = "Burgkanone: Flieg mindestens %d m weit" % int(SCHUSS_ZIEL)}, {id = "luester", text = "Schwing dich vom Kronleuchter auf die Galerie"},
		{id = "fx", text = "Löse alle 6 Spukereignisse aus"}, {id = "ritter", text = "Wirf 12 Ritterrüstungen um"}, {id = "geister", text = "Fahr durch 10 Gespenster"}, {id = "fleder", text = "Finde alle 8 Plüschfledermäuse", kind = "fleder"},
		{id = "schaedel", text = "Finde alle 6 Goldschädel", kind = "schaedel"}, {id = "kuerbis", text = "Finde alle 18 Kürbislaternen", kind = "kuerbis"}, {id = "secrets", text = "Entdecke alle 12 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle %d Gaps" % (data.gaps.size() if data else 0), kind = "gap"}]
func gap_goals() -> Dictionary: return {}
func sun_dir() -> Vector3: return Vector3(.55, .62, .56).normalized()

func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 8.0); g.call("sun_dir", sun_dir()); g.call("sun_col", SUNC); g.call("gate_glow", 0.0); g.call("ringw", Vector4(0, FR, 20, 0))
	for k: Array in [["hall", "saal"], ["yard", "aussen"], ["cellar", "gruft"], ["roof", "spiegel"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", _sky_yaw()); m.set_shader_parameter("gain", 1.15); m.set_shader_parameter("lift", 0.0); m.set_shader_parameter("roll", 0.0); e.fog_light_energy = .5; e.fog_light_color = Color(.16, .26, .30); fenv = e; himmel = m
const SUNC := Vector3(.42, .52, .72)
var himmel: ShaderMaterial
func _sky_yaw() -> float: var s := sun_dir(); return float(data.sun_u) - (atan2(s.z, s.x) / TAU + .5)

static func in_spiegel(p: Vector3) -> bool: return p.y < -25.0
func in_cellar(p: Vector3) -> bool: return p.y < -3.2 and p.y > -25.0 and p.x > -54.4 and p.x < 26.4 and p.z > -44.4 and p.z < 12.4
## Räume: Saal, Bib, Nord (Ahnengalerie), Kueche, Stuhl (Dachstuhl), Turm oder leer
static func raum(p: Vector3) -> String:
	if p.y < -3.3 or p.y > 33.5: return ""
	if p.y < 14.95:
		if absf(p.x) > 24.4 or p.z < -34.4 or p.z > 10.4: return ""
		if p.x < -7.85: return "Bib"
		if p.z > -18.25: return "Saal"
		return "Nord" if p.y < 6.8 else "Kueche"
	if p.x > 11.9 and p.x < 24.1 and p.z > -34.1 and p.z < -21.9: return "Turm"
	return "Stuhl" if p.x > -24.2 and p.x < -7.8 and p.z > -34.2 and p.z < 3.7 and p.y < 21.4 - .72 * absf(p.x + 16.0) else ""
func outside(p: Vector3) -> float: return 0.0 if in_spiegel(p) or in_cellar(p) or raum(p) != "" else 1.0
func grav(_p: Vector3) -> float: return gset
func lid_y(p: Vector3) -> float:
	if in_spiegel(p): return FR + 12.6
	if in_cellar(p): return -5.4
	return {Saal = 40.0 if p.x > 9.5 and p.x < 17.5 and p.z > -13.5 and p.z < -5.5 else 12.6, Bib = 12.6, Nord = 5.4, Kueche = 12.6, Stuhl = 19.6, Turm = 32.0 if p.y > 23.9 else 22.4}.get(raum(p), p.y + 14.0)
func on_roof(_p: Vector3) -> bool: return false
func probe_at(p: Vector3) -> Vector3: return p
func floor_of(p: Vector3) -> String:
	if in_spiegel(p): return "spiegel"
	if in_cellar(p): return "gruft"
	var r := raum(p)
	if r == "Turm" or p.y > 23.4 and p.x > 11.0 and p.z < -21.0: return "turm"
	if r == "Stuhl" or p.y > 14.6: return "dach" if p.x > -27.0 and p.x < 28.0 and p.z > -37.0 and p.z < 13.0 else "wehr"
	if r != "": return "galerie" if p.y > 6.4 else "saal"
	return "wehr" if p.y > 6.3 else "hof"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 8
var tipp := {}
func floor_entered(g: Node, f: String) -> void:
	var t: Array = {hof = ["Tipp: Der Burggraben ist eine Halfpipe rund ums Schloss"], saal = ["Tipp: Der Hexenkessel schleudert dich durchs Dach"], galerie = ["Tipp: Auf den großen Leuchter kann man aufspringen und schaukeln"], spiegel = ["HIER STEHT ALLES KOPF – AUSSER DIR"], gruft = ["Tipp: Der Brunnengeist wirft dich wieder nach oben"], wehr = ["Tipp: Im Südwesten steht die Burgkanone"], dach = ["Tipp: Auf der Terrasse parkt ein fliegender Teppich"]}.get(f, [])
	if t and ride == "" and not tipp.has(f): tipp[f] = 1; g.hud.msg(t[0], Color(1, .9, .6))
func floor_stay(_g: Node, _f: String) -> void: pass
const EXPO := {Saal = .95, Bib = 1.05, Nord = 1.05, Kueche = 1.0, Stuhl = 1.1, Turm = .95}
func eye(cp: Vector3) -> Array:
	var k := outside(cp); return [lerpf(1.25 if in_cellar(cp) else (1.0 if in_spiegel(cp) else float(EXPO.get(raum(cp), .95))), 1.35, k), .0034 if k > .5 else .0016, 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_cellar(cp) else 0.0; var s := 1.0 if in_spiegel(cp) else 0.0; var o := outside(cp); return {amb_gruft = c * .85, amb_spiegel = s * .8, amb_burghof = o * .8 + (.15 if raum(cp) != "" else 0.0), amb_schloss = (1.0 - maxf(maxf(c, s), o)) * .8}
func title_cam(t: float) -> Array: var a := t * .05 + .55; return [Vector3(sin(a) * 70, 40.0 + cos(a * .7) * 4.0, cos(a) * 68), Vector3(-sin(a) * 4, 7.0, -cos(a) * 4 - 2.0)]
func bounds(p: Vector3) -> Array:
	if in_spiegel(p): return [Vector2(-17.8, -11.8), Vector2(17.8, 11.8)]
	return [Vector2(-61.3, -57.3), Vector2(61.3, 57.3)]
func lost(p: Vector3) -> bool: return not (sk and sk.st == Skater.S.RIDE) and (p.y < -15.5 and p.y > -25.0 or p.y < FR - 3.0 or p.y > 130.0)
func guides() -> Array: return _guides
func halfpipes() -> Array: return _pipes
func wood_lips() -> Array: return []
func warm_pos() -> Vector3: return Vector3(8.2, 1.4, 40)
var _guides := []
var _pipes := []

func _ready() -> void:
	load_data(P); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); track = Track.new(); track_cam = Vector3(3.6, .55, .1); _items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _vent_kleid(); _lift(); lift_parts[-1].visible = false; lift_parts[-2].visible = false
	_spiegel(); _flammen(); _kutsche(); _teppich(); _rings(); _leuchter(); _kanone(); _uhrwerk(); _pads(); _ritter(); _spuk(); _skelette(); _fritz(); _regal(); _fledermaeuse(); _gewitter(); _extras(); _umgebung(); _tafel()
	for q: Dictionary in data.halfpipes: _pipes.append([Vector3(q.c[0], q.c[1], q.c[2]), Vector2(q.h[0], q.h[1]), float(q.top)])
	for q: Dictionary in data.guides: _guides.append([Vector3(q.p[0][0], q.p[0][1], q.p[0][2]), Vector2(q.p[1][0], q.p[1][1]), Vector3(q.d[0], q.d[1], q.d[2]), float(q.w)])
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func open_gate() -> bool: return false
func reset_extra() -> void:
	lift_i = 1; lift_y = stops[1]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose(); ride = ""; _rennen_ende(""); _race_end(""); _car_home(); _teppich_home(); le.t = Vector2.ZERO; le.w = Vector2.ZERO; kan.a = kan.ha; kan.e = .6; schuss_p = Vector3.INF; rit_n = 0; gei_n = 0; gset = 1.0; gset_t = 0.0; orgel_t = 0.0; gew_t = 0.0; fritz_t = 0.0; skel_t = 0.0; appell_t = 0.0; regal_t = 0.0; dreh_w = 0.0
	for r in ritter: _ritter_home(r)
	for g in geister: g.weg = 0.0
	for s in skel: s.st = 0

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
				elif n.begins_with("neon_"): m.set_shader_parameter("emit", {"neon_fen": Vector3(2.6, 1.55, .62), "neon_g": Vector3(.55, 2.6, .5), "neon_v": Vector3(1.4, .7, 2.8), "neon_o": Vector3(3.2, 1.2, .3)}.get(n, Vector3(3, 3, 3))); m.set_shader_parameter("flick", 0.0)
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
	if n in ["Geist", "Geistauge"]:
		var g := ShaderMaterial.new(); g.shader = load("res://shaders/geist.gdshader"); g.set_shader_parameter("dunkel", 1.0 if n == "Geistauge" else 0.0); return g
	if n.begins_with("T_"): x.set_shader_parameter("albedo_tex", tex(n.substr(2), "c")); x.set_shader_parameter("tint", {"T_eisen": Color(.26, .26, .30), "T_stahl": Color(.95, .97, 1.05), "T_taefer": Color(.9, .75, .75), "T_eiche": Color(1.0, .92, .85)}.get(n, Color(1.05, 1.05, 1.05))); x.set_shader_parameter("rough", .32 if n in ["T_eisen", "T_stahl", "T_gold"] else .6); x.set_shader_parameter("metal", .75 if n in ["T_stahl", "T_gold"] else 0.0)
	if n == "Birne" or n == "Flamme": x.set_shader_parameter("glow", Vector3(3.4, 2.0, .7))
	if n == "KuerbisGlut": x.set_shader_parameter("glow", Vector3(3.2, 1.7, .35))
	if n == "Kuerbis": x.set_shader_parameter("glow", Vector3(.16, .04, .0))
	if n == "Rune": x.set_shader_parameter("glow", Vector3(.5, 2.8, .6))
	if n == "LichtG": x.set_shader_parameter("glow", Vector3(.4, 2.8, .6))
	if n == "LichtP": x.set_shader_parameter("glow", Vector3(2.6, 1.3, .35))
	if n in ["Pluesch", "PlueschHell"]: x.set_shader_parameter("fluegel", .55)
	return x
## Vorhandene Lüfter heißen hier anders: Kessel und Geisterwirbel statt Blech und Propeller
func _vent_kleid() -> void:
	for i in vents.size():
		var v := vents[i]; var art: String = data.vents[i].style; var c: Color = {kessel = Color(.35, 1.0, .35), geist = Color(.45, 1.0, .85), dampf = Color(.85, .92, 1.0)}[art]; v.fan.visible = false
		for k: Node in v.node.get_children():
			if k is MeshInstance3D and (k.mesh is TorusMesh or k.mesh is CylinderMesh): k.visible = art == "dampf"
			elif k is MeshInstance3D: k.set_instance_shader_parameter("col", Color(c, .42)); k.scale = Vector3.ONE * 3.6; k.position.y = .9
		var w := _puffs(26, 2.0, .9, Color(c, .30), true); w.position = v.pos + Vector3.UP * .2; w.direction = Vector3.UP; w.initial_velocity_min = 1.4; w.initial_velocity_max = 3.2; w.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE; w.emission_sphere_radius = .8; add_child(w)

# ================================================================ Flammen, Spiegel, Versetzen
var flammen: MultiMeshInstance3D
func _flammen() -> void:
	var F: Array = data.fackeln; var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; var q := QuadMesh.new(); q.size = Vector2(1, 1); q.center_offset = Vector3(0, .5, 0); var m := ShaderMaterial.new(); m.shader = load("res://shaders/flamme.gdshader"); q.material = m; mm.mesh = q; mm.instance_count = F.size(); var h := []
	for i in F.size():
		var a := int(F[i][3]); var p := Vector3(F[i][0], F[i][1], F[i][2]); var s: Vector2 = [Vector2(.46, .82), Vector2(.46, .82), Vector2(.13, .24), Vector2(.95, 1.25)][a]; mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3(s.x, s.y, 1)), p - Vector3.UP * .06)); var c: Color = [Color(1.0, .42, .10), Color(.25, 1.0, .25), Color(1.0, .55, .18), Color(1.0, .36, .08)][a]; mm.set_instance_color(i, c); h.append([p + Vector3.UP * s.y * .4, Color(c, .34 if a != 2 else .20), [1.0, 1.0, .35, 1.8][a]])
	flammen = MultiMeshInstance3D.new(); flammen.multimesh = mm; flammen.sorting_offset = 1; add_child(flammen); _halos(h, 1.7)
var portale: Array[Dictionary] = []
var portal_t := 0.0
var vor_p := Vector3.ZERO
var spiegel: Array[MeshInstance3D] = []
func _spiegel() -> void:
	for q: Dictionary in data.portale:
		var a := Vector3(q.a[0], q.a[1], q.a[2]); var b := Vector3(q.b[0], q.b[1], q.b[2]); portale.append({name = q.name, a = a, b = b, w = float(q.w) * .5, h = float(q.h)})
		for p: Vector3 in [a, b]:
			var pm := PlaneMesh.new(); pm.orientation = PlaneMesh.FACE_Z; pm.size = Vector2(q.w, q.h); var m := ShaderMaterial.new(); m.shader = load("res://shaders/zauberspiegel.gdshader"); m.set_shader_parameter("mass", Vector2(q.w, q.h)); m.set_shader_parameter("saalseite", 0.0 if in_spiegel(p) else 1.0); pm.material = m; var mi := MeshInstance3D.new(); mi.mesh = pm; mi.position = p + Vector3.UP * float(q.h) * .5 + Vector3(0, 0, .03 if p.z < 0 else -.03); add_child(mi); spiegel.append(mi)
## Skater und Kamera gemeinsam versetzen, ohne dass Tempo oder Bild springt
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
	Sfx.play("spiegel", 0); game.cam.shake = .3
	if in_spiegel(sk.position): game_gap("Durch den Spiegel")
	if portal_t <= 0: game.hud.msg("%s  ·  %s" % [q.name.to_upper(), "KOPFSTEHENDER SAAL" if in_spiegel(sk.position) else "ZURÜCK IM SCHLOSS"], Color(.75, .65, 1)); portal_t = 6.0

# ================================================================ Selbst fahren: gemeinsamer Teil
var ride := ""                 ## "", "kutsche", "teppich", "leuchter", "kanone"
var c_cool := 0.0
var c_lit := 0.0
var horn_t := 0.0
var rumms_t := 0.0
func on_track() -> bool: return false
func ride_label() -> String: return {kutsche = "Kutschfahrt", teppich = "Teppichflug", leuchter = "Leuchterschaukel"}.get(ride, "Kanonenflug")
func ride_hint() -> String: return {kutsche = "GEISTERKUTSCHE!  ▲ Galopp · ▼ bremsen · ◀ ▶ lenken · L wiehern · Leertaste Absprung", teppich = "FLIEGENDER TEPPICH!  ▲ steigen · ▼ sinken · ◀ ▶ Kurve · L schneller · Leertaste Absprung", leuchter = "LEUCHTER!  ▲ ▼ ◀ ▶ im Takt drücken und Schwung holen · Leertaste = abspringen"}.get(ride, "KANONE!  ◀ ▶ drehen · ▲ ▼ zielen · Leertaste = FEUER")
func seat() -> Transform3D:
	match ride:
		"kutsche": var t: Transform3D = au.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, 1.36 + absf(sin(gal * 2.0)) * .03, -1.40))
		"teppich": var t: Transform3D = sh.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, .06 + sin(Time.get_ticks_msec() * .004) * .04, .15))
		"leuchter": var f := _face(le.a); var u: Vector3 = le.n.basis.y; f = (f - u * f.dot(u)).normalized(); return Transform3D(Basis(f.cross(u), u, -f), le.n.position + u * .06)
	var d := _dir(kan.a, kan.e); var s := _face(kan.a).cross(Vector3.UP); return Transform3D(Basis(s, d, s.cross(d)), kan.p + Vector3.UP * 1.05 + d * .35)
func ride_speed() -> float: return {kutsche = au.v.length(), teppich = sh.v, leuchter = le.v.length()}.get(ride, 0.0)
func ride_pos() -> float: return 0.0
func ride_cam() -> Vector3: return {kutsche = Vector3(8.6, 3.4, 1.4), teppich = Vector3(6.6, 2.4, 1.0), leuchter = Vector3(7.0, 2.2, .8)}.get(ride, Vector3(6.4, 2.6, 1.4))
func leave_ride() -> void:
	match ride:
		"kutsche": au.idle = 0.0; _rennen_ende("RENNEN ABGEBROCHEN")
		"teppich": sh.idle = 0.0; _race_end("RINGFLUG ABGEBROCHEN")
		"leuchter": le.wurf = 1
		"kanone": kan.wurf = 1
	ride = ""; c_cool = 1.8
func _enter(r: String) -> void: ride = r; sk.board_ride(); c_cool = .5
func hud_line() -> String:
	match ride:
		"kutsche":
			if ren_t < 0: return "%d km/h  ·  Runde um den Graben: durchs erste Fackeltor" % int(au.v.length() * 6.0) + ("  ·  Bestzeit %s" % _sec(ren_best) if ren_best > 0 else "")
			return "TOR %d/%d   %s" % [ti, tore.size(), _sec(ren_t)]
		"teppich":
			if race_t < 0: return "%d m hoch  ·  Start: Ring über der Terrasse" % int(maxf(sh.p.y, 0)) + ("  ·  Bestzeit %s" % _sec(race_best) if race_best > 0 else "")
			return "RING %d/%d   %s" % [gi, gates.size(), _sec(race_t)]
		"leuchter": return "SCHWUNG %d %%" % int(clampf(le.v.length() / 10.0, 0, 1) * 100)
		"kanone": return "WINKEL %d°  ·  Rekord %d m" % [int(rad_to_deg(kan.e)), int(schuss_best)]
	if schuss_p != Vector3.INF: return "FLUG  %d m" % int(Vector2(sk.position.x - schuss_p.x, sk.position.z - schuss_p.z).length())
	if gset_t > 0: return "GEISTERSTUNDE  ·  leicht wie ein Laken  ·  noch %d s" % int(ceilf(gset_t))
	if gew_t > 0 and outside(sk.position) > .5: return "GEWITTER!  noch %d s" % int(ceilf(gew_t))
	return ""
func _dir(a: float, e: float) -> Vector3: return Vector3(sin(a) * cos(e), sin(e), cos(a) * cos(e))

# ================================================================ Geisterkutsche mit zwei Geisterpferden
const A_CRUISE := 12.5
const A_TOP := 20.0
var au := {}
var wheels: Array[MeshInstance3D] = []
var pferde: Array[MeshInstance3D] = []
var gal := 0.0
var gei_mat: ShaderMaterial
func _kutsche() -> void:
	var q: Array = data.kutsche; au = {n = _part("Kutsche", Vector3(q[0], 1, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3])}
	for i in 4: var w := _part("Kutschradk" if i < 2 else "Kutschrad", Vector3(q[0], 1, q[2]), au.n); w.position = Vector3([-.98, .98][i % 2], .50 if i < 2 else .62, -1.45 if i < 2 else 1.25); wheels.append(w)
	gei_mat = ShaderMaterial.new(); gei_mat.shader = load("res://shaders/geist.gdshader"); gei_mat.set_shader_parameter("unten", .15); gei_mat.set_shader_parameter("hoch", .9); gei_mat.set_shader_parameter("wogen", .04); gei_mat.set_shader_parameter("ton", Color(.55, .95, 1.0))
	for s: float in [-1, 1]: var h := _part("Geisterpferd", Vector3(q[0], 1, q[2]), au.n); h.position = Vector3(s * .55, .1, -3.5); h.material_override = gei_mat; pferde.append(h)
	_car_home(); _tore()
func _car_home() -> void: au.p = au.home; au.a = au.ha; au.v = Vector3.ZERO; au.w = 0.0; au.vy = 0.0; au.vs = 0.0; au.up = Vector3.UP; au.idle = 0.0; au.air = false; au.spin = 0.0; au.nick = 0.0; au.from = Vector3.ZERO; au.ring = false; _car_pose(au); _lit(au.n, au.p + Vector3.UP); for w in wheels: _lit(w, au.p + Vector3.UP)
func _car_pose(c: Dictionary) -> void:
	var f := _face(c.a); var u: Vector3 = c.up; f = (f - u * f.dot(u)).normalized(); c.n.transform = Transform3D(Basis(f.cross(u), u, -f) * Basis(Vector3.RIGHT, c.nick), c.p); var v: float = c.v.length() if c.has("v") else 0.0; gal += get_physics_process_delta_time() * (1.2 + v * .55)
	for i in pferde.size(): var k := gal * 2.0 + i * .9; pferde[i].position.y = .10 + absf(sin(k)) * (.05 + v * .018); pferde[i].rotation = Vector3(cos(k) * (.02 + v * .012), 0, 0)
## In den Burggraben gefallen: die Pferde ziehen den Wagen ans letzte Tor zurück
var tief := 0.0
func _aus_dem_graben(c: Dictionary, dt: float, on: bool) -> void:
	tief = tief + dt if c.p.y < -.8 else 0.0
	if tief < 2.2: return
	tief = 0.0
	if not on: _car_home(); return
	var g := tore[maxi(ti - 1, 0)]; c.p = g.p + Vector3.UP * .05; c.a = atan2(g.d.x, g.d.z); c.v = g.d * 5.0; c.vy = 0.0; c.vs = 0.0; c.air = false; c.up = Vector3.UP; ts = -1.0; Sfx.play("wiehern", 0); Sfx.play("zauber", -4); game.fx.dust(c.p, 1.4); game.hud.msg("DIE PFERDE ZIEHEN DICH RAUS", Color(.6, .95, 1))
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
	var on := ride == "kutsche"; var c := au
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; c.idle = 0.0; _rennen_ende("")
	if on:
		if sk.inp.grab_held and horn_t <= 0: Sfx.play("wiehern", -3, randf_range(.95, 1.08)); horn_t = 1.4
	else:
		c.idle += dt
		if c.idle > 14.0 and c.p.distance_squared_to(c.home) > 6.0 and (sk == null or sk.position.distance_to(c.p) > 16.0): _car_home()
		if sk and sk.active and c_cool <= 0 and ride == "" and c.v.length() < 6.0 and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = c.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.45 and absf(l.z) < 2.7 and absf(l.y - .8) < 1.6: _enter("kutsche"); c.v = _face(c.a) * maxf(sk.vel.dot(_face(c.a)), 1.5); Sfx.play("wiehern", -2)
	var f := _face(c.a); var fw: float = c.v.dot(f); var turn: float = sk.inp.dir.x if on else 0.0; var back: bool = on and sk.inp.dir.y > .3; var gas: bool = on and (sk.inp.dir.y < -.3 or sk.has("Turbo")); var tgt := 0.0 if not on else (-5.0 if back else (A_TOP if gas else A_CRUISE)); var g := _ground_at(c.p); var py: float = c.p.y
	if not c.air:
		c.w = lerpf(c.w, turn * (2.15 - clampf(absf(fw) / A_TOP, 0, 1) * .75), _turn(8, dt)); c.a -= c.w * dt * clampf(absf(fw) / 4.5, 0, 1) * (1.0 if fw > -.2 else -1.0); f = _face(c.a); fw = c.v.dot(f); c.v += f * clampf(tgt - fw, -(24.0 if back or not on else 9.0) * dt, (13.0 if gas else 9.0) * dt); var lat: Vector3 = c.v - f * c.v.dot(f); c.v -= lat * _turn(4.2, dt)
		if on and lat.length() > 3.4 and skid_t <= 0: Sfx.play("knarren", -8); skid_t = .9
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
	c.p = p; _aus_dem_graben(c, dt, on); _car_pose(c); c.spin -= c.v.dot(f) / .56 * dt
	for i in 4: wheels[i].basis = Basis(Vector3.UP, -c.w * .18 if i < 2 else 0.0) * Basis(Vector3.RIGHT, c.spin)
func _car_down(p: Vector3) -> void:
	var c := au; var L := Vector2(p.x - c.from.x, p.z - c.from.z).length()
	if ride != "kutsche": return
	if c.vy < -4.0: Sfx.play("rumms", -4); game.cam.shake = clampf(-c.vy * .06, .2, .8); game.fx.dust(p, 1.4)
	if L > 6.0 and c.t0 > .45:
		game.combo.add("Kutschsprung %d m" % int(L), int(L * 80), true); game.hud.msg("SPRUNG  %s m%s" % [("%.1f" % L).replace(".", ","), ""], Color(1, .8, .35)); jump_best = maxf(jump_best, L)
func _tore() -> void:
	for q: Array in data.tore: tore.append({p = Vector3(q[0], q[1], q[2]), d = Vector3(q[3], 0, q[4]).normalized(), w = float(q[5])})
	for i in 4: flags.append(_part("Kuerbisfackel", tore[0].p + Vector3.UP))
	k_pfeil = _part("Pfeil", tore[0].p + Vector3.UP); _tor_zu(0); _tor_zeigen(false)
func _tor_zeigen(on: bool) -> void:
	k_pfeil.visible = on
	for i in 4: flags[i].visible = on and tore[mini(ti + i / 2, tore.size() - 1)].p.y < 1.0 and ti + i / 2 < tore.size()
func _tor_zu(i: int) -> void:
	ti = i
	for k in 4:
		var j := mini(i + k / 2, tore.size() - 1); var g := tore[j]; var d: Vector3 = g.d; var s := d.cross(Vector3.UP) * (1.0 if k % 2 else -1.0); var m := flags[k]; m.position = Vector3(g.p.x, 0, g.p.z) + s * float(g.w); m.basis = Basis(Vector3.UP, atan2(d.x, d.z)); _lit(m, m.position + Vector3.UP * 2.0, Color(1, .75, .25, .8) if k < 2 else Color(.5, .8, 1, .25)); _suns(m, m.position + Vector3.UP * 2.0)
	ts = (au.p - tore[i].p).dot(tore[i].d)
func _rennen_ende(t: String) -> void:
	if ren_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	ren_t = -1.0
	if flags: _tor_zu(0)
func _rennen(dt: float) -> void:
	var on := ride == "kutsche"; _tor_zeigen(on)
	if not on: return
	if ren_t >= 0: ren_t += dt
	var g := tore[ti]; var e: Vector3 = au.p - g.p; var s := e.dot(g.d); var o := ts; ts = s; var off := absf(e.dot((g.d as Vector3).cross(Vector3.UP)))
	var to: Vector3 = g.p - au.p; to.y = 0; var tn := to.normalized() if to.length() > .5 else Vector3(g.d); k_pfeil.position = au.p + Vector3.UP * 3.4; var sd := tn.cross(Vector3.UP).normalized(); k_pfeil.basis = Basis(sd, tn, sd.cross(tn)).orthonormalized().scaled(Vector3.ONE * 1.8)
	if o < 0 and s >= 0 and s < 5.0 and absf(e.y) < 9.0:
		if off < g.w + .5:
			if ti == 0 and ren_t < 0: ren_t = 0.0; game.hud.msg("HÜ! DIE PFERDE SIND SCHON TOT, ALSO GIB ALLES", Color(.5, 1, .7)); Sfx.play("peitsche")
			Sfx.play("ring", -4, 1.0 + ti * .035); game._bonus(250); game.combo.grow(120)
			if ti == tore.size() - 1:
				var t := ren_t; ren_t = -1.0; var best := ren_best <= 0 or t < ren_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Kutschrennen", 6000 if t < RENN_ZIEL else 2500, true)
				if best: ren_best = t; game.extra.kutsche = t; game._save()
				if t < RENN_ZIEL: game.done("kutsche")
				_tor_zu(0); return
			_tor_zu(ti + 1)
		elif ren_t >= 0: game.hud.msg("TOR VERPASST – WENDEN", Color(1, .6, .4))

var jump_best := 0.0

# ================================================================ Fliegender Teppich
var sh := {}
var funken: CPUParticles3D
var warn_t := 0.0
func _teppich() -> void:
	var q: Array = data.teppich; sh = {n = _part("Teppich", Vector3(q[0], q[1] + 1.5, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3])}; _teppich_home()
	for i in sh.n.mesh.get_surface_count(): var m := (sh.n.mesh.surface_get_material(i) as ShaderMaterial).duplicate() as ShaderMaterial; m.set_shader_parameter("welle", .07); sh.n.set_surface_override_material(i, m); if String(m.get_shader_parameter("albedo_tex").resource_path).contains("teppichm"): m.set_shader_parameter("tint", Color(1.3, 1.2, 1.15)); m.set_shader_parameter("rough", .9)
	funken = _puffs(46, .9, .32, Color(.75, .55, 1.0, .9), true); funken.gravity = Vector3(0, -.8, 0); funken.spread = 180; funken.initial_velocity_max = .9; funken.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; funken.emission_box_extents = Vector3(.8, .05, .3); funken.emitting = false; add_child(funken)
func _teppich_home() -> void: sh.p = sh.home; sh.a = sh.ha; sh.v = 0.0; sh.w = 0.0; sh.pitch = 0.0; sh.roll = 0.0; sh.idle = 99.0; _teppich_pose(); _lit(sh.n, sh.p + Vector3.UP * 1.5)
func _teppich_pose() -> void: var f := _face(sh.a); sh.n.transform = Transform3D(Basis(f.cross(Vector3.UP), Vector3.UP, -f) * Basis(Vector3.RIGHT, sh.pitch) * Basis(Vector3.BACK, sh.roll), sh.p + Vector3.UP * (.22 + .06 * sin(Time.get_ticks_msec() * .0022)))
static func _im_feld(p: Vector3) -> bool: return absf(p.x) < 60.5 and absf(p.z) < 56.5
func _fly(dt: float) -> void:
	var on := ride == "teppich"; warn_t = maxf(0, warn_t - dt)
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; sh.idle = 0.0; _race_end("")
	funken.emitting = on and sh.v > 2.0; funken.position = sh.n.transform * Vector3(0, .1, 1.7)
	if not on:
		sh.idle += dt
		if sh.p.distance_squared_to(sh.home) > .01 and sh.idle > 1.2:   # Autopilot: steigt, kommt von Osten durchs Tor zurück und setzt auf
			var hz0 := Vector2(sh.p.x - sh.home.x, sh.p.z - sh.home.z).length(); var ziel: Vector3 = sh.home if hz0 < 2.0 else (Vector3(sh.home.x, 42, sh.home.z) if sh.p.y > 40.0 else Vector3(sh.p.x, 44, sh.p.z))
			var d: Vector3 = ziel - sh.p; var l := d.length(); sh.v = move_toward(sh.v, minf(26.0, l * 1.6 + .6), dt * 20.0); sh.p += d / maxf(l, .001) * minf(sh.v * dt, l); var hz := Vector2(d.x, d.z)
			if hz.length() > 2.0 and ziel != sh.home: sh.a = lerp_angle(sh.a, atan2(d.x, d.z), _turn(3, dt))
			elif ziel == sh.home: sh.a = lerp_angle(sh.a, sh.ha, _turn(2, dt))
			sh.pitch = lerpf(sh.pitch, 0.0, _turn(3, dt)); sh.roll = lerpf(sh.roll, 0.0, _turn(3, dt)); _teppich_pose()
			if sh.p.distance_to(sh.home) < .05: _teppich_home()
			return
		if sk and sk.active and c_cool <= 0 and ride == "" and sh.p.distance_squared_to(sh.home) < .01 and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = sh.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.35 and absf(l.z) < 1.9 and absf(l.y - .1) < 1.5: _enter("teppich"); sh.v = 1.0; Sfx.play("zauber", -2)
		return
	var tx: float = sk.inp.dir.x; var hoch: bool = sk.inp.dir.y < -.3; var tief: bool = sk.inp.dir.y > .3; var schub: bool = sk.inp.grab_held or sk.has("Turbo"); var p: Vector3 = sh.p; var im := _im_feld(p)
	if not im and sk.crouch_t > 0: sk.crouch_t = 0.0; if warn_t <= 0: warn_t = 3.0; game.hud.msg("HIER GEHT ES TIEF RUNTER – ERST ÜBER DIE BURG", Color(1, .6, .4))
	var gh := minf(_above(p), 40.0) if im else 30.0; var tp := .60 if hoch else (-.60 if tief else (.25 if gh < 1.6 else 0.0))
	if tief: tp = maxf(tp, -clampf((gh - 1.0) * .2, 0, .6))
	if p.y > 62.0: tp = minf(tp, (66.0 - p.y) * .08)
	if not im and p.y < 3.0: tp = maxf(tp, (3.0 - p.y) * .3)
	var d := Vector2(p.x, p.z)
	if d.length() > 118.0:
		var e := angle_difference(sh.a, atan2(-d.x, -d.y)); if absf(e) > .3: tx = -signf(e)
		if warn_t <= 0: warn_t = 5.0; game.hud.msg("DER TEPPICH WILL NACH HAUSE – UMKEHREN", Color(1, .7, .4))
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
	sh.p = p + st; _teppich_pose()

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
	gi = i; _ring_pose(r_now, i, 1.0); r_next.visible = i + 1 < gates.size() and ride == "teppich"
	if i + 1 < gates.size(): _ring_pose(r_next, i + 1, .8)
	gs = (sh.p - gates[i].p).dot(gates[i].d)
func _race_end(t: String) -> void:
	if race_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	race_t = -1.0
	if r_now: _ring_to(0)
func _race(dt: float) -> void:
	var on := ride == "teppich"; r_now.visible = on; r_arrow.visible = on; r_next.visible = on and gi + 1 < gates.size()
	if not on: return
	if race_t >= 0: race_t += dt
	var g := gates[gi]; var c: Vector3 = sh.p + Vector3.UP * .7; var e: Vector3 = c - g.p; var s := e.dot(g.d); var o := gs; gs = s; var rad: float = (e - g.d * s).length()
	var to: Vector3 = g.p - c; var tn := to.normalized() if to.length() > .5 else Vector3(g.d); r_arrow.position = c + Vector3.UP * 3.0; var sd := tn.cross(Vector3.UP).normalized(); r_arrow.basis = Basis(sd, tn, sd.cross(tn)).orthonormalized().scaled(Vector3.ONE * 1.7); r_now.rotate_object_local(Vector3.BACK, dt * .6)
	if o < 0 and s >= 0 and s < 5.0:
		if rad < g.r + .6:
			if gi == 0 and race_t < 0: race_t = 0.0; game.hud.msg("HALT DICH AN DEN FRANSEN FEST!", Color(.5, 1, .7))
			Sfx.play("ring", -2, 1.0 + gi * .035); game.fx.ring(g.p, Color(1, .85, .4), 9.0); game._bonus(250); game.combo.grow(120)
			if gi == gates.size() - 1:
				var t := race_t; race_t = -1.0; var best := race_best <= 0 or t < race_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Teppichflug", 6000 if t < RACE_GOAL else 2500, true)
				if best: race_best = t; game.extra.ringe = t; game._save()
				if t < RACE_GOAL: game.done("ringe")
				_ring_to(0); return
			_ring_to(gi + 1)
		elif race_t >= 0: game.hud.msg("RING VERPASST – UMKEHREN", Color(1, .6, .4))

# ================================================================ Großer Leuchter im Rittersaal: ein Pendel zum Mitfahren
var le := {}
var seil: MeshInstance3D
func _leuchter() -> void:
	var q: Dictionary = data.leuchter; le = {p = Vector3(q.p[0], q.p[1], q.p[2]), l = float(q.l), t = Vector2.ZERO, w = Vector2.ZERO, a = 0.0, v = Vector3.ZERO, wurf = 0, flug = false, n = _part("Leuchter", Vector3(q.p[0], q.p[1] - q.l, q.p[2]))}
	seil = MeshInstance3D.new(); var cm := CylinderMesh.new(); cm.top_radius = .035; cm.bottom_radius = .035; cm.height = 1.0; cm.radial_segments = 6; cm.material = _imat("", Color(.05, .05, .055), .5, .3); seil.mesh = cm; add_child(seil); _lit(seil, le.p - Vector3.UP * 3); _leuchter_pose()
	var h := []
	for i in 12: var a := deg_to_rad(15 + 30 * i); h.append([Vector3(cos(a) * 1.7, .47, sin(a) * 1.7), Color(1, .6, .22, .5), .7])
	var mm := _halos(h, .9); var mi: Node = get_child(get_child_count() - 1); remove_child(mi); le.n.add_child(mi); mm.visible_instance_count = -1
func _leuchter_pose() -> void:
	var u := Vector3(-sin(le.t.x), cos(le.t.x) * cos(le.t.y), -sin(le.t.y)).normalized(); var s := u.cross(Vector3.BACK).normalized(); if s.length() < .1: s = Vector3.RIGHT
	var x := Vector3.UP.cross(Vector3.BACK).normalized(); x = (x - u * x.dot(u)).normalized(); le.n.transform = Transform3D(Basis(x, u, x.cross(u)), le.p - u * float(le.l)); var o: Vector3 = le.n.position + u * 1.85; var c: Vector3 = (o + le.p) * .5; seil.transform = Transform3D(Basis(x, u, x.cross(u)).scaled_local(Vector3(1, o.distance_to(le.p), 1)), c)
func _leuchter_step(dt: float) -> void:
	var on := ride == "leuchter"
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8
	if le.wurf > 0 and sk and sk.st == Skater.S.AIR:
		le.wurf = 0; var v: Vector3 = le.v; sk.vel = Vector3(v.x * 1.25, maxf(v.y, 0.0) + 10.2, v.z * 1.25); var h := Vector3(v.x, 0, v.z); le.flug = true
		if h.length() > 1.5: sk.fwd = h.normalized(); sk.switch = false
	if le.flug and sk.st == Skater.S.GROUND:
		le.flug = false
		if sk.position.y > 6.6 and raum(sk.position) == "Saal":
			game_gap("Leuchterschwung"); game.done("luester")
	elif sk.st == Skater.S.BAIL: le.flug = false
	var acc: Vector2 = Vector2(sin(le.t.x), sin(le.t.y)) * (-9.81 / float(le.l)) - le.w * (.05 if on else .22)
	if on:
		var f := _face(le.a); var s := f.cross(Vector3.UP); var d: Vector3 = f * -sk.inp.dir.y + s * sk.inp.dir.x; var pu := Vector2(d.x, d.z)
		if pu.length() > .1: acc += pu.normalized() * (.62 if le.w.dot(pu) >= -.02 else .25)
	le.w += acc * dt; le.t += le.w * dt
	if le.t.length() > .74: le.t = le.t.normalized() * .74; le.w = le.w.slide(le.t.normalized()) * .9
	var o: Vector3 = le.n.position; _leuchter_pose(); le.v = (le.n.position - o) / dt
	if on:
		if le.v.length() > 4.0 and horn_t <= 0 and le.w.length() < .15: horn_t = .9
		if le.v.length() < .4 and le.t.length() > .3 and horn_t <= 0: horn_t = 1.2; Sfx.play("knarren", -6, randf_range(.9, 1.1))
		return
	if sk and sk.active and c_cool <= 0 and ride == "" and sk.st == Skater.S.AIR:
		var d: Vector3 = sk.position - le.n.position
		if Vector2(d.x, d.z).length() < 2.2 and d.y > -3.0 and d.y < 1.6:
			var h := Vector3(sk.vel.x, 0, sk.vel.z); le.a = atan2(h.x, h.z) if h.length() > .5 else 0.0; le.w += Vector2(h.x, h.z) * .10 / 1.4; _enter("leuchter"); Sfx.play("leuchter", -2); game.combo.add("Auf den Leuchter", 500, true)

# ================================================================ Burgkanone
var kan := {}
var schuss_p := Vector3.INF
var schuss_best := 0.0
var rauch: CPUParticles3D
var blitz_h: MeshInstance3D
func _kanone() -> void:
	var q: Array = data.kanone; var p := Vector3(q[0], q[1] + .18, q[2]); kan = {p = p, ha = deg_to_rad(float(q[3])) + PI * .5, a = 0.0, e = .6, wurf = 0, zeit = 0.0, k = 0.0}; kan.a = kan.ha; kan.l = _part("Lafette", p + Vector3.UP * 1.5); kan.r = _part("Kanonenrohr", p + Vector3.UP * 1.5); _kanone_pose()
	rauch = _puffs(50, 1.7, 1.5, Color(.62, .66, .72, .5)); rauch.one_shot = true; rauch.explosiveness = .95; rauch.initial_velocity_min = 3; rauch.initial_velocity_max = 11; rauch.damping_min = 4; rauch.damping_max = 7; rauch.emitting = false; add_child(rauch); blitz_h = MeshInstance3D.new(); blitz_h.mesh = Fx.halo_mesh(); blitz_h.visible = false; add_child(blitz_h); blitz_h.set_instance_shader_parameter("col", Color(1, .65, .25, 1))
func _kanone_pose() -> void:
	var f := _face(kan.a); var s := f.cross(Vector3.UP); kan.l.transform = Transform3D(Basis(s, Vector3.UP, -f), kan.p); var d := _dir(kan.a, kan.e); kan.r.transform = Transform3D(Basis(s, s.cross(d), -d), kan.p + Vector3.UP * 1.05 - d * float(kan.k))
func _kanone_step(dt: float) -> void:
	var on := ride == "kanone"; kan.k = lerpf(kan.k, 0.0, _turn(4, dt)); kan.zeit = maxf(0, kan.zeit - dt); blitz_h.visible = kan.zeit > 0; blitz_h.scale = Vector3.ONE * (3.0 + 12.0 * kan.zeit)
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8
	if kan.wurf > 0 and sk and sk.st == Skater.S.AIR:
		kan.wurf = 0; var d := _dir(kan.a, kan.e); var m: Vector3 = kan.p + Vector3.UP * 1.05 + d * 1.9; sk.position = m; sk.vel = d * 29.0; sk.fwd = _face(kan.a); sk.switch = false; sk.up = Vector3.UP; sk.ghost = .2; schuss_p = m; c_cool = 2.5; kan.k = .6; kan.zeit = .16; blitz_h.position = m; rauch.position = m; rauch.direction = d; rauch.restart(); Sfx.play("kanone", 2); game.cam.shake = 1.0; game.combo.add("Kanonenkugel", 700)
	if schuss_p != Vector3.INF and sk:
		if sk.st == Skater.S.BAIL and sk.position.distance_to(schuss_p) > 3.0 or sk.st in [Skater.S.GROUND, Skater.S.GRIND, Skater.S.VERT, Skater.S.RIDE]:
			var L := Vector2(sk.position.x - schuss_p.x, sk.position.z - schuss_p.z).length(); var heil: bool = sk.st != Skater.S.BAIL; schuss_p = Vector3.INF
			if L > 6.0:
				var neu: bool = heil and L > schuss_best; game.hud.msg("KANONENFLUG  %d m%s" % [int(L), "  REKORD" if neu else ("" if heil else "  (Landung üben)")], Color(1, .8, .35))
				if heil: game.combo.add("Kanonenflug %d m" % int(L), int(L * 60), true)
				if neu: schuss_best = L; game.extra.schuss = L; game._save()
				if heil and L >= SCHUSS_ZIEL: game.done("schuss"); Sfx.play("crowd_3", -2)
	if on:
		kan.a = kan.a - sk.inp.dir.x * dt * .95; kan.e = clampf(kan.e - sk.inp.dir.y * dt * .7, .15, 1.25); _kanone_pose()
		if absf(sk.inp.dir.x) + absf(sk.inp.dir.y) > .3 and horn_t <= 0: horn_t = .6; Sfx.play("knarren", -10, .8)
		return
	_kanone_pose()
	if sk and sk.active and c_cool <= 0 and ride == "" and schuss_p == Vector3.INF and sk.st in [Skater.S.GROUND, Skater.S.AIR] and absf(sk.position.y - kan.p.y) < 1.4 and Vector2(sk.position.x - kan.p.x, sk.position.z - kan.p.z).length() < 1.35: _enter("kanone"); Sfx.play("knarren", -3); Sfx.play("lunte", -4)

# ================================================================ Uhrwerk: Drehscheibe, Zahnräder, Pendel, Zeiger, Glocke
var disc: Mover
var disc_a := 0.0
var disc_c := Vector3.ZERO
var dreh_w := 0.0
var raeder: Array = []
var pendel: MeshInstance3D
var zeiger: Array = []
var glocke: MeshInstance3D
var kloeppel: MeshInstance3D
var gl_w := 0.0
var gl_n := 0
func _uhrwerk() -> void:
	disc_c = Vector3(data.disc.c[0], data.disc.c[1], data.disc.c[2]); var f := PackedVector3Array(); Park._disc(f, float(data.disc.r), 0.0, 40); disc = Mover.new(); disc.body = StaticBody3D.new(); disc.body.collision_layer = 4; disc.body.set_meta("surf", "metal"); disc.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sp := ConcavePolygonShape3D.new(); sp.set_faces(f); cs.shape = sp; disc.body.add_child(cs); add_child(disc.body); movers.append(disc); disc.node = _part("Zahnrad", disc_c + Vector3(0, 1, 0)); _drehen(0); _drehen(0)
	for q: Array in [[Vector3(12.10, 29.0, -28.4), Vector3.RIGHT, 1.0], [Vector3(12.14, 30.6, -30.5), Vector3.RIGHT, -1.0], [Vector3(23.9, 29.4, -25.0), Vector3.LEFT, 1.0], [Vector3(14.0, 29.6, -33.9), Vector3.BACK, -1.0], [Vector3(17.6, 30.3, -22.1), Vector3.FORWARD, 1.0]]:
		var n := _part("Zahnradk", q[0] + q[1]); var u: Vector3 = q[1]; var x := u.cross(Vector3.UP).normalized(); raeder.append([n, Transform3D(Basis(x, u, x.cross(u)), q[0]), q[2]])
	pendel = _part("Pendel", Vector3(16.4, 21.5, -28)); pendel.position = Vector3(16.4, 23.5, -28.2)
	for q: Array in data.uhren:
		for i in 2: var n := _part(["ZeigerG", "ZeigerK"][i], Vector3(q[0], q[1], q[2])); n.set_instance_shader_parameter("isun", .6); zeiger.append([n, Transform3D(Basis(Vector3.UP, deg_to_rad(float(q[3]))), Vector3(q[0], q[1], q[2])), i])
	var g: Array = data.glocke; glocke = _part("Glocke", Vector3(g[0], g[1], g[2])); glocke.position = Vector3(g[0], 37.95, g[2]); kloeppel = _part("Kloeppel", Vector3(g[0], g[1], g[2]))
	for n: MeshInstance3D in [glocke, kloeppel]: _suns(n, Vector3(g[0], g[1], g[2]))
	kloeppel.position = glocke.position
func _drehen(dt: float) -> void: disc_a += dt * .95; disc.set_to(Transform3D(Basis(Vector3.UP, -disc_a), disc_c))
func _uhr_step(dt: float) -> void:
	_drehen(dt); if sk == null or game == null: return
	if sk.mover >= 0 and movers[sk.mover] == disc:
		dreh_w += dt * .95
		if dreh_w > PI: dreh_w = -99.0; game_gap("Am Zeiger gedreht")
	elif sk.st == Skater.S.GROUND: dreh_w = 0.0

# ================================================================ Runenplatten und die sechs Spukereignisse
var gset := 1.0                ## Schwerkraft: in der Geisterstunde leichter
var gset_t := 0.0
var orgel_t := 0.0
var gew_t := 0.0
var fritz_t := 0.0
var skel_t := 0.0
var appell_t := 0.0
var regal_t := 0.0
var pads: Array[Dictionary] = []
const PADC := {orgel = Color(.65, .35, 1.0), glocke = Color(1.0, .75, .25), monster = Color(.35, 1.0, .35), skelette = Color(.85, .95, 1.0), ruestung = Color(1.0, .45, .25), gewitter = Color(.35, .6, 1.0), geheim = Color(.9, .2, .35)}
func _pads() -> void: for q: Array in data.schalter: _pad(Vector3(q[0], q[1], q[2]), q[3])
func _pad(p: Vector3, id: String) -> void:
	var n := _part("Taster", p + Vector3.UP); n.position = p; var c := _part("Tasterkappe", p + Vector3.UP); c.position = p; var m := (c.mesh.surface_get_material(0) as ShaderMaterial).duplicate() as ShaderMaterial; var col: Color = PADC[id]; m.set_shader_parameter("tint", col); m.set_shader_parameter("glow", Vector3(col.r, col.g, col.b) * 1.5); c.set_surface_override_material(0, m)
	var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 2.8; h.position = p + Vector3.UP * .7; add_child(h); h.set_instance_shader_parameter("col", Color(col, .35)); pads.append({id = id, p = p, n = n, c = c, h = h, in_ = false, wait = 0.0})
func _pad_step(dt: float) -> void:
	for z in pads:
		z.wait = maxf(0, z.wait - dt); var an: bool = z.wait > 0; z.c.position.y = move_toward(z.c.position.y, z.p.y + (-.09 if an or z.in_ else .02), dt * 1.2); z.h.visible = not an
		var near: bool = absf(sk.position.y - z.p.y) < .9 and Vector2(sk.position.x - z.p.x, sk.position.z - z.p.z).length() < .95 and sk.active and sk.st not in [Skater.S.BAIL, Skater.S.RIDE]
		if near and not z.in_ and z.wait <= 0: _press(z)
		z.in_ = near
func _ereignis(id: String, name_: String) -> void:
	var got: Dictionary = game.extra.get_or_add("fx", {}); game.combo.add(name_, 400, true)
	if not got.has(id): got[id] = true; game._save(); game.hud.msg("%s!   SPUK %d/6" % [name_.to_upper(), got.size()], Color(1, .8, .35))
	else: game.hud.msg("%s!" % name_.to_upper(), Color(1, .8, .35))
	if got.size() >= 6: game.done("fx")
func _press(z: Dictionary) -> void:
	Sfx.play("rune", 0)
	match z.id:
		"geheim": z.wait = 9.0; regal_t = 8.0; Sfx.play("steintor", -2); game.hud.msg("DAS REGAL DREHT SICH ...", Color(1, .8, .5)); game.combo.add("Geheimtür", 200, true)
		"orgel": z.wait = 17.0; orgel_t = 15.0; Sfx.play("orgel", 1); _ereignis("orgel", "Orgelkonzert"); bat_t = 0.0
		"glocke": z.wait = 28.0; gset = .55; gset_t = 26.0; gl_n = 5; gl_w = 0.0; Sfx.play("glocke", 2); _ereignis("glocke", "Geisterstunde"); game.cam.shake = .5; if sk.st == Skater.S.GROUND: sk._to_air(); sk.vel.y = 3.4
		"monster": z.wait = 24.0; fritz_t = 22.0; Sfx.play("strom", 1); _ereignis("monster", "Fritz lebt")
		"skelette": z.wait = 26.0; skel_t = 24.0; Sfx.play("knochen", 0); Sfx.play("spieluhr", -3); _ereignis("skelette", "Knochentanz")
		"ruestung": z.wait = 18.0; appell_t = 14.0; Sfx.play("blech", 0, .8); _ereignis("ruestung", "Ritterappell"); for r in ritter: if r.st != 0: _ritter_home(r)
		"gewitter": z.wait = 26.0; gew_t = 22.0; gew_n = .8; Sfx.play("donner", 0); _ereignis("gewitter", "Gewitter")

# ---------- Ritterrüstungen: umfahren, Helm fliegt extra
var ritter: Array[Dictionary] = []
var rit_n := 0
func _ritter() -> void:
	for q: Array in data.ruestungen: var p := Vector3(q[0], q[1], q[2]); var r := {n = _part("Ruestung", p + Vector3.UP), h = _part("Helm", p + Vector3.UP * 1.7), home = p, a = deg_to_rad(q[3]) + PI, st = 0}; ritter.append(r); _ritter_home(r); _suns(r.n, p + Vector3.UP * 1.4); _suns(r.h, p + Vector3.UP * 1.7)
func _ritter_home(r: Dictionary) -> void: r.st = 0; r.t = 0.0; r.n.visible = true; r.h.visible = true; r.n.transform = Transform3D(Basis(Vector3.UP, r.a), r.home); r.h.transform = Transform3D(Basis(Vector3.UP, r.a), r.home + Vector3.UP * 1.72)
func _ritter_step(dt: float) -> void:
	appell_t = maxf(0, appell_t - dt); var b := sk.position; var v := sk.vel; var i := 0
	for r in ritter:
		i += 1
		if r.st == 0:
			if appell_t > 0:   # Appell: Rüstungen drehen sich zum Skater, Helme hüpfen im Takt
				var d := b - (r.home as Vector3); var z := lerp_angle(r.n.rotation.y, atan2(-d.x, -d.z), _turn(4, dt)); r.n.rotation.y = z; r.h.rotation.y = z; r.h.position.y = r.home.y + 1.72 + maxf(sin(appell_t * 9.0 + i * .7), 0.0) * .42
			elif r.h.position.y > r.home.y + 1.73: r.h.position.y = r.home.y + 1.72
			if absf(b.y - r.home.y - .3) < 1.6 and v.length() > 1.5 and Vector2(b.x - r.home.x, b.z - r.home.z).length() < .78 and sk.st != Skater.S.RIDE:
				r.st = 1; r.t = 0.0; r.v = Vector3(v.x, 0, v.z) * .75 + Vector3.UP * 2.2; r.hv = Vector3(v.x * 1.1 + randf_range(-2, 2), 6.5 + v.length() * .2, v.z * 1.1 + randf_range(-2, 2)); var h := Vector3(v.x, 0, v.z).normalized(); r.w = Vector3.UP.cross(h) * (3.5 + v.length() * .3); r.hw = Vector3(randf_range(-9, 9), randf_range(-6, 6), randf_range(-9, 9)); rit_n += 1
				Sfx.play("blech", 1, randf_range(.9, 1.15)); game.combo.add("Ritter gelegt", 200, true); game.cam.shake = maxf(game.cam.shake, .25)
				if rit_n == 12: game.done("ritter")
				elif rit_n < 12: game.hud.msg("RITTERRÜSTUNGEN %d/12" % rit_n, Color(.85, .88, 1))
		else:
			r.t += dt; _fall(r, "n", "v", "w", .16, dt); _fall(r, "h", "hv", "hw", .14, dt)
			if r.t > 30.0 and b.distance_squared_to(r.home) > 260.0: _ritter_home(r)
func _fall(r: Dictionary, n: String, v: String, w: String, hoch: float, dt: float) -> void:
	var k: MeshInstance3D = r[n]; r[v].y -= 14.0 * dt; var st: Vector3 = r[v] * dt; var h := _cray(k.position + Vector3.UP * .3, k.position + Vector3.UP * .3 + st + st.normalized() * (.3 + hoch if st.y < 0 and absf(st.y) > Vector2(st.x, st.z).length() else .45), 1)
	if h:
		if h.normal.y > .6: k.position.y = h.position.y + hoch; if r[v].y < -2.5: Sfx.play("blech", -14, randf_range(1.0, 1.4))
		r[v] = (r[v] as Vector3).bounce(h.normal) * Vector3(.62, .32, .62); st = Vector3.ZERO; r[w] *= .6
		if absf(r[v].y) < .6 and h.normal.y > .6: r[v].y = 0.0; r[v] *= .8
	k.position += st; var ww: Vector3 = r[w]
	if n == "n" and k.basis.y.y < .12: r[w] = ww * .8   # liegt flach
	if ww.length() > .2: k.basis = (Basis(ww.normalized(), ww.length() * dt) * k.basis).orthonormalized()

# ---------- Gespenster ziehen ihre Runden; wer hindurchfährt, sammelt sie ein
var geister: Array[Dictionary] = []
var gei_n := 0
func _spuk() -> void:
	for q: Array in data.geister: var p := Vector3(q[0], q[1], q[2]); var n := _part("Gespenst", p); n.scale = Vector3.ONE * 1.25; var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 3.4; add_child(h); h.set_instance_shader_parameter("col", Color(.4, 1.0, .8, .16)); geister.append({n = n, h = h, c = p, r = Vector2(q[3], q[4]), t = randf() * TAU, weg = 0.0, da = 1.0, z = 0.0})
func _geist_step(dt: float) -> void:
	for g in geister:
		g.weg = maxf(0, g.weg - dt); g.da = move_toward(g.da, 0.0 if g.weg > 0 else 1.0, dt * 1.6); g.n.visible = g.da > .02; g.h.visible = g.da > .3; g.t += dt * (2.4 if gset_t > 0 else 1.0) * 1.9 / maxf(g.r.x + g.r.y, 3.0); g.z += dt
		var p: Vector3 = g.c + Vector3(cos(g.t) * g.r.x, sin(g.z * 1.1) * .45, sin(g.t) * g.r.y); var d := p - (g.n.position as Vector3); g.n.position = p; g.h.position = p; var s := sk.position + Vector3.UP - p; var nah := s.length()
		var ziel := atan2(-s.x, -s.z) if nah < 7.0 else atan2(-d.x, -d.z); g.n.rotation = Vector3(-.12, lerp_angle(g.n.rotation.y, ziel, _turn(3, dt)), sin(g.z * 1.7) * .08); g.n.set_instance_shader_parameter("da", g.da)
		if nah < 1.7 and g.weg <= 0 and sk.st not in [Skater.S.BAIL] and sk.active:
			g.weg = 32.0; gei_n += 1; Sfx.play("buh", 0, randf_range(.9, 1.2)); game.fx.burst(p, Color(.5, 1, .85)); game.combo.add("Durchs Gespenst", 350, true); game.combo.grow(80); game.cam.shake = maxf(game.cam.shake, .2)
			if gei_n == 10: game.done("geister"); Sfx.play("crowd_3", -4)
			elif gei_n < 10: game.hud.msg(["BUH! ... ACH, DU BIST ES", "KALT ERWISCHT", "DAS WAR TANTE ADELHEID", "HUHUUU"].pick_random() + "   %d/10" % gei_n, Color(.6, 1, .85))

# ---------- Skelette tanzen auf dem Friedhof
var skel: Array[Dictionary] = []
func _skelette() -> void: for q: Array in data.skelette: var p := Vector3(q[0], q[1], q[2]); var n := _part("Skelett", p + Vector3.UP); n.scale = Vector3.ONE * 1.05; n.position = p + Vector3.DOWN * 2.2; n.visible = false; n.set_instance_shader_parameter("isun", 1.0); skel.append({n = n, home = p, k = 0.0, st = 0, t = 0.0, home2 = p})
func _skel_step(dt: float) -> void:
	skel_t = maxf(0, skel_t - dt); var i := 0
	for s in skel:
		i += 1
		if s.st == 1:
			s.t += dt; s.v.y -= 13.0 * dt; s.n.position += s.v * dt; s.n.basis = (Basis(s.w.normalized(), s.w.length() * dt) * s.n.basis).orthonormalized().scaled(Vector3.ONE * 1.05)
			if s.t > 1.8: s.st = 2; s.n.visible = false
			continue
		s.k = move_toward(s.k, 1.0 if skel_t > 0 and s.st == 0 else 0.0, dt * (1.1 if skel_t > 0 else .8)); s.n.visible = s.k > .01
		if skel_t <= 0 and s.k <= 0: s.st = 0
		if not s.n.visible: continue
		var b := skel_t * 5.4 + (i % 2) * PI; s.n.position = s.home + Vector3(sin(b * .5) * .22, -2.2 * (1.0 - smoothstep(0, 1, s.k)) + absf(sin(b)) * .16 * s.k, 0); s.n.basis = (Basis(Vector3.UP, PI + sin(b * .25) * 1.1 + i) * Basis(Vector3.BACK, sin(b) * .20)).scaled(Vector3.ONE * 1.05)
		if s.k > .7 and sk.vel.length() > 1.5 and absf(sk.position.y - .3) < 1.5 and Vector2(sk.position.x - s.home.x, sk.position.z - s.home.z).length() < .95 and sk.st != Skater.S.RIDE:
			s.st = 1; s.t = 0.0; s.v = Vector3(sk.vel.x * .9, 6.0, sk.vel.z * .9); s.w = Vector3(randf_range(-9, 9), randf_range(-9, 9), randf_range(-9, 9)); Sfx.play("knochen", 1, randf_range(.9, 1.2)); game.combo.add("Klappergestell", 400, true); game.fx.dust(s.home, 1.0)

# ---------- Flickmonster Fritz: Strom an, aufsetzen, winken
var fritz: MeshInstance3D
var beine: MeshInstance3D
var fri_k := 0.0
var fri_five := 0.0
var boegen: MeshInstance3D
var bogen_t := 0.0
func _fritz() -> void:
	var a: Array = data.apparat; var p := Vector3(a[0], a[1], a[2]); beine = _part("Flickbein", p + Vector3.UP); beine.transform = Transform3D(Basis(Vector3.UP, PI * .5), p + Vector3(-.25, .02, 0)); fritz = _part("Flick", p + Vector3.UP * 1.2); boegen = MeshInstance3D.new(); var m := ShaderMaterial.new(); m.shader = load("res://shaders/blitz.gdshader"); m.set_shader_parameter("ton", Color(.35, 1.0, .5)); boegen.material_override = m; add_child(boegen); _fritz_pose()
func _fritz_pose() -> void: var a: Array = data.apparat; var k := smoothstep(0, 1, fri_k); fritz.transform = Transform3D(Basis(Vector3.BACK, -PI * .5 * (1.0 - k) * .94 + sin(fritz_t * 5.0) * .07 * k) * Basis(Vector3.UP, PI * .5 + sin(fritz_t * 1.6) * .5 * k), Vector3(a[0] + .1, a[1] + lerpf(.46, .02, k), a[2]))
func _fritz_step(dt: float) -> void:
	fritz_t = maxf(0, fritz_t - dt); fri_five = maxf(0, fri_five - dt); var auf := fritz_t > 0 and fritz_t < 19.2; var alt := fri_k; fri_k = move_toward(fri_k, 1.0 if auf else 0.0, dt * (1.4 if auf else .8)); _fritz_pose()
	if alt == 0.0 and fri_k > 0.0: Sfx.play("fritz", 0); game.cam.shake = maxf(game.cam.shake, .3)
	bogen_t -= dt; boegen.visible = fritz_t > 18.6 or fritz_t > 0 and fmod(fritz_t, 3.4) < .35
	if boegen.visible and bogen_t < 0:
		bogen_t = .05; var S: Array = data.spulen; var a := Vector3(S[0][0], S[0][1], S[0][2]); var b := Vector3(S[1][0], S[1][1], S[1][2]); var mi := fritz.position + Vector3(.5, .5, 0); boegen.mesh = _zickzack([[a, b, .35], [a, mi, .3], [b, mi, .3]], .05)
	if fri_k > .9 and fri_five <= 0 and raum(sk.position) == "Kueche" and sk.st in [Skater.S.GROUND, Skater.S.AIR, Skater.S.GRIND] and sk.position.distance_to(fritz.position) < 2.7: fri_five = 6.0; Sfx.play("klatsch", 1); Sfx.play("fritz", -4, 1.3); game.combo.add("High Five mit Fritz", 1000, true); game.fx.burst(sk.position + Vector3.UP * 1.4, Color(.5, 1, .5))
## Blitzbänder: [von, nach, Streuung]
func _zickzack(L: Array, br: float) -> ArrayMesh:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var c := get_viewport().get_camera_3d(); var cp := c.global_position if c else Vector3.ZERO
	for q: Array in L:
		var a: Vector3 = q[0]; var b: Vector3 = q[1]; var n := maxi(5, int(a.distance_to(b) / (br * 8.0))); n = mini(n, 26); var p := a; var side := (b - a).cross(cp - a).normalized() * br
		for i in n:
			var f := float(i + 1) / n; var r := a.lerp(b, f) + (Vector3(randf_range(-1, 1), randf_range(-1, 1), randf_range(-1, 1)) * float(q[2]) if i < n - 1 else Vector3.ZERO)
			for v: Array in [[p - side, 0.0], [p + side, 1.0], [r + side, 1.0], [p - side, 0.0], [r + side, 1.0], [r - side, 0.0]]: st.set_uv(Vector2(v[1], f)); st.add_vertex(v[0])
			p = r
	return st.commit()

# ---------- Drehregal vor dem Geheimgang
var regal: Mover
var reg_k := 0.0
func _regal() -> void:
	var q: Array = data.geheim; var f := PackedVector3Array(); var w := float(q[3]) * .5; var h := float(q[4])
	for z: float in [-.18, .18]: Park._quad(f, Vector3(-w, 0, z), Vector3(w, 0, z), Vector3(w, h, z), Vector3(-w, h, z), Vector3(0, 0, signf(z)))
	for x: float in [-w, w]: Park._quad(f, Vector3(x, 0, -.18), Vector3(x, 0, .18), Vector3(x, h, .18), Vector3(x, h, -.18), Vector3(signf(x), 0, 0))
	regal = Mover.new(); regal.body = StaticBody3D.new(); regal.body.collision_layer = 4; regal.body.set_meta("surf", "wood"); regal.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sp := ConcavePolygonShape3D.new(); sp.set_faces(f); cs.shape = sp; regal.body.add_child(cs); add_child(regal.body); movers.append(regal); regal.node = _part("Drehregal", Vector3(q[0], 1.6, q[2] + 1.0)); _regal_step(0); _regal_step(0)
func _regal_step(dt: float) -> void:
	regal_t = maxf(0, regal_t - dt); var frei: bool = sk == null or Vector2(sk.position.x - data.geheim[0], sk.position.z - data.geheim[2] + 1.0).length() > 3.4 or regal_t > 0; if frei: reg_k = move_toward(reg_k, 1.0 if regal_t > 0 else 0.0, dt * 2.2)
	var q: Array = data.geheim; var b := Basis(Vector3.UP, smoothstep(0, 1, reg_k) * PI * .47); regal.set_to(Transform3D(b, Vector3(q[0] - float(q[3]) * .5, q[1], q[2]) + b.x * float(q[3]) * .5))

# ---------- Fledermausschwarm: kreist um den Turm, bei Orgelmusik bricht er durchs Rosenfenster
var bats: MultiMeshInstance3D
var bat_t := 99.0
func _fledermaeuse() -> void:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var W := [Vector3(0, 0, -.10), Vector3(.18, .02, -.16), Vector3(.42, .0, -.10), Vector3(.36, 0, .02), Vector3(.24, 0, .0), Vector3(.12, 0, .10), Vector3(0, 0, .14)]
	for s: float in [-1, 1]:
		for i in range(1, W.size() - 1):
			for v: Vector3 in [W[0], W[i], W[i + 1]]: st.add_vertex(Vector3(v.x * s, v.y, v.z))
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_custom_data = true; mm.mesh = st.commit(); mm.instance_count = 54; var m := ShaderMaterial.new(); m.shader = load("res://shaders/bats.gdshader"); bats = MultiMeshInstance3D.new(); bats.multimesh = mm; bats.material_override = m; bats.custom_aabb = AABB(Vector3(-70, -5, -70), Vector3(140, 70, 140)); add_child(bats)
	for i in 54: mm.set_instance_custom_data(i, Color(randf(), randf(), 0, 0))
func _bat_step(dt: float, t: float) -> void:
	bat_t += dt; var mm := bats.multimesh; var O := Vector3(43.6, 3.0, 38.0)
	for i in mm.instance_count:
		var a := t * (.35 + .10 * sin(i * 1.7)) * (1.0 if i % 3 else -1.0) + i * 2.399; var r := 9.0 + 7.0 * absf(sin(i * 2.1)) + 2.0 * sin(t * .6 + i); var p := Vector3(17.8 + cos(a) * r, 36.0 + 6.0 * sin(i * 3.1) + 2.0 * sin(t * .9 + i), -28.0 + sin(a) * r); var d := Vector3(-sin(a), .1 * cos(t + i), cos(a)) * (1.0 if i % 3 else -1.0)
		var u := bat_t - i * .06
		if u >= 0.0 and u < 13.0:   # aus der Orgel, durch das Schiff, in einer weiten Schleife zum Turm
			var k := u / 13.0; var w := Vector3(sin(i * 5.1), sin(i * 2.7), sin(i * 3.9)) * (.8 + 3.0 * smoothstep(.1, .4, k)); var K := [O, Vector3(30, 6, 38), Vector3(12, 12, 40), Vector3(-10, 20, 26), Vector3(-6, 34, -6), p]; var s := minf(k * 5.0, 4.999); var j := int(s); var q: Vector3 = (K[j] as Vector3).lerp(K[j + 1], smoothstep(0, 1, s - j)) + w * (1.0 - smoothstep(.85, 1.0, k)); d = ((K[j + 1] as Vector3) - (K[j] as Vector3)).normalized(); p = q
		var x := d.cross(Vector3.UP).normalized(); mm.set_instance_transform(i, Transform3D(Basis(x, x.cross(d).normalized(), -d) if x.length() > .1 else Basis.IDENTITY, p))

# ---------- Gewitter: erst knistert der Boden, dann schlägt es ein
var gew_n := 0.0
var gew_l: Array[Dictionary] = []
var hell := 0.0
func _gewitter() -> void:
	for i in 3:
		var n := MeshInstance3D.new(); var m := ShaderMaterial.new(); m.shader = load("res://shaders/blitz.gdshader"); n.material_override = m; n.visible = false; add_child(n); var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.visible = false; add_child(h); h.set_instance_shader_parameter("col", Color(.5, .65, 1, .9)); gew_l.append({n = n, h = h, m = m, st = 0, t = 0.0, p = Vector3.ZERO})
func _gew_step(dt: float) -> void:
	gew_t = maxf(0, gew_t - dt); gew_n -= dt; hell = maxf(0, hell - dt * 3.4)
	if gew_t > 1.0 and gew_n < 0:
		gew_n = randf_range(.8, 1.7)
		for g in gew_l:
			if g.st != 0: continue
			var s := sk.position + sk.vel * .7; var a := randf() * TAU; var r := randf_range(1.0, 13.0); var p := Vector3(clampf(s.x + cos(a) * r, -56, 56), 60, clampf(s.z + sin(a) * r, -52, 52)); var h := _cray(p, p + Vector3.DOWN * 70.0, 1)
			if h.is_empty(): break
			g.p = h.position; g.st = 1; g.t = 0.0; g.h.position = g.p + Vector3.UP * .4; g.h.visible = true; break
	for g in gew_l:
		if g.st == 0: continue
		g.t += dt
		if g.st == 1:
			g.h.scale = Vector3.ONE * (1.0 + g.t * 3.0 + randf() * .6)
			if g.t > .75:
				g.st = 2; g.t = 0.0; var o: Vector3 = g.p + Vector3(randf_range(-9, 9), 58, randf_range(-9, 9)); var mi: Vector3 = (g.p as Vector3).lerp(o, .45) + Vector3(randf_range(-3, 3), 0, randf_range(-3, 3)); g.n.mesh = _zickzack([[o, g.p, 1.3], [mi, mi + Vector3(randf_range(-14, 14), -12, randf_range(-14, 14)), 1.0]], .16); g.n.visible = true; hell = 1.0; var d := sk.position.distance_to(g.p); Sfx.play("donner", clampf(3.0 - d * .2, -14, 3), randf_range(.85, 1.15)); game.cam.shake = maxf(game.cam.shake, clampf(1.2 - d * .05, 0, 1)); game.fx.ring(g.p + Vector3.UP * .3, Color(.6, .75, 1), 5.0)
				if d < 3.4 and sk.st in [Skater.S.GROUND, Skater.S.AIR, Skater.S.GRIND]: sk._to_air(); sk.vel.y = 12.5; sk.position.y += .1; game.combo.add("Vom Blitz geküsst", 1200, true); game.hud.msg("ZZZAPP!  FRISUR SITZT", Color(.7, .85, 1))
		else:
			g.m.set_shader_parameter("kraft", maxf(0.0, 1.6 - g.t * 5.0) * (1.0 if fmod(g.t, .09) < .06 else .3)); g.h.scale = Vector3.ONE * 7.0 * maxf(0.0, 1.0 - g.t * 2.5)
			if g.t > .4: g.st = 0; g.n.visible = false; g.h.visible = false

# ================================================================ Markierungen, Nebel, Umland
var marks: Array[MeshInstance3D] = []
var pfeifen: MultiMesh
var last_p := Vector3.ZERO
var gong_t := 18.0
const DURCHSAGE := ["Der Hausgeist bittet, die Türen NICHT zu schließen. Er kommt sonst so schlecht durch", "Heute Nacht: Vollmond. Wie gestern. Wie morgen", "Verloren: ein Kopf. Bitte beim Ritter in der Galerie abgeben", "Fritz Flicken sucht seinen linken Hausschuh", "Der Burggraben ist trocken. Das Krokodil ist trotzdem beleidigt", "Bitte nicht aus dem Kessel trinken. Der Kessel trinkt sonst zurück", "Tante Adelheid schaut heute wieder besonders streng", "Die Uhr schlägt dreizehn. Das ist kein Fehler, das ist Tradition", "Wer die Kanone benutzt, räumt danach bitte den Landeplatz auf", "Skaten in der Gruft nur leise. Manche schlafen seit 1313"]
func _extras() -> void:
	for i in 4: marks.append(_part("Pfeil", Vector3(8, 3, 30))); marks[i].rotation.x = PI
	var l := []
	for q: Array in data.pfeifen: l.append([Vector3(q[0] - .1, q[1] + .1, q[2]), Color(.6, .4, 1, 1), 1.0])
	pfeifen = _halos(l, 1.0)
	for i in l.size(): pfeifen.set_instance_color(i, Color(0, 0, 0, 0))
	for q: Array in [[-34.0, .42, 40.0, 46.0, 26.0, .62], [0.0, -2.15, 17.7, 72.0, 9.4, .5], [0.0, -2.15, -41.7, 72.0, 9.4, .5], [-31.7, -2.15, -12.0, 9.4, 50.0, .5], [31.7, -2.15, -12.0, 9.4, 50.0, .5], [48.0, .4, 20.0, 18.0, 30.0, .4], [-14.0, -10.4, -20.0, 78.0, 46.0, .42]]:
		var pm := PlaneMesh.new(); pm.size = Vector2(q[3], q[4]); var m := ShaderMaterial.new(); m.shader = load("res://shaders/nebel.gdshader"); m.set_shader_parameter("noise_tex", grime); m.set_shader_parameter("dicht", q[5]); if q[1] < -9.0: m.set_shader_parameter("ton", Color(.20, .40, .28))
		pm.material = m; var mi := MeshInstance3D.new(); mi.mesh = pm; mi.position = Vector3(q[0], q[1], q[2]); mi.sorting_offset = 2; add_child(mi)
var bann: MeshInstance3D
func _umgebung() -> void:
	var B: Array = data.bann; var v := []; var y0 := 7.9; var y1 := 14.0
	for q: Array in [[Vector3(B[0], y0, B[2]), Vector3(B[1], y0, B[2])], [Vector3(B[1], y0, B[2]), Vector3(B[1], y0, B[3])], [Vector3(B[1], y0, B[3]), Vector3(B[0], y0, B[3])], [Vector3(B[0], y0, B[3]), Vector3(B[0], y0, B[2])]]: v.append([q[0], q[1], (q[1] as Vector3) + Vector3.UP * (y1 - y0), (q[0] as Vector3) + Vector3.UP * (y1 - y0)])
	bann = MeshInstance3D.new(); bann.mesh = _quad_mesh(v, true); var bm := ShaderMaterial.new(); bm.shader = load("res://shaders/bann.gdshader"); bann.material_override = bm; bann.sorting_offset = 3; add_child(bann)
	# Hügelland: dunkler Boden, Tannenwald in drei Tiefen, ein Dorf mit Licht in den Fenstern
	var hz := Vector3(.110, .185, .200); var r := RandomNumberGenerator.new(); r.seed = 31; var gs_ := SurfaceTool.new(); gs_.begin(Mesh.PRIMITIVE_TRIANGLES); var R0 := [84.0, 120.0, 170.0, 240.0, 340.0, 480.0, 800.0]; var hh := func(a: float, i: int) -> float: return -10.0 + [0.0, .6, 2.5, 9.0, 24.0, 44.0, 60.0][i] * (.55 + .45 * sin(a * 3.0 + 1.0) * cos(a * 2.0 - .6))
	for i in 6:
		for k in 72:
			var a := TAU * k / 72; var b := TAU * (k + 1) / 72; var p0 := Vector3(cos(a) * R0[i], hh.call(a, i), sin(a) * R0[i]); var p1 := Vector3(cos(b) * R0[i], hh.call(b, i), sin(b) * R0[i]); var p2 := Vector3(cos(b) * R0[i + 1], hh.call(b, i + 1), sin(b) * R0[i + 1]); var p3 := Vector3(cos(a) * R0[i + 1], hh.call(a, i + 1), sin(a) * R0[i + 1])
			var f0: float = [.05, .12, .28, .5, .72, .9, 1.0][i]; var f1: float = [.05, .12, .28, .5, .72, .9, 1.0][i + 1]; var g0 := Color(.020, .034, .032).lerp(Color(hz.x, hz.y, hz.z), f0); var g1 := Color(.020, .034, .032).lerp(Color(hz.x, hz.y, hz.z), f1)
			for q: Array in [[p0, g0], [p1, g0], [p2, g1], [p0, g0], [p2, g1], [p3, g1]]: gs_.set_color(q[1]); gs_.add_vertex(q[0])
	for k in 72:   # innerer Rand bis an die Mauer
		var a := TAU * k / 72; var b := TAU * (k + 1) / 72; var e := func(w: float) -> Vector3: var m := maxf(absf(cos(w)) / 61.0, absf(sin(w)) / 57.0); return Vector3(cos(w) / m, -9.0, sin(w) / m)
		for q: Vector3 in [e.call(a), e.call(b), Vector3(cos(b) * 84, -10, sin(b) * 84), e.call(a), Vector3(cos(b) * 84, -10, sin(b) * 84), Vector3(cos(a) * 84, -10, sin(a) * 84)]: gs_.set_color(Color(.020, .034, .032)); gs_.add_vertex(q)
	var gm := StandardMaterial3D.new(); gm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; gm.vertex_color_use_as_albedo = true; gm.vertex_color_is_srgb = false; gm.cull_mode = BaseMaterial3D.CULL_DISABLED; gm.disable_fog = true; var gi_ := MeshInstance3D.new(); gi_.mesh = gs_.commit(); gi_.material_override = gm; add_child(gi_)
	add_child(Umland.forest(Vector3(0, -10.5, 0), 112, 108, 15, 96, Vector3(.10, .16, .17), hz, 420, .10, 3)); add_child(Umland.forest(Vector3(0, -9.0, 0), 168, 160, 20, 130, Vector3(.09, .145, .16), hz, 420, .10, 8)); add_child(Umland.forest(Vector3(0, -2.0, 0), 262, 250, 32, 210, Vector3(.08, .13, .15), hz, 420, .08, 5))
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in 26: var a := -2.3 + r.randf_range(-.34, .34); var d := r.randf_range(128, 156); var c := Color(.30, .27, .26) * r.randf_range(.7, 1.1); c.a = 1.0; Umland.box(st, Vector3(cos(a) * d, -10.0, sin(a) * d), Vector3(r.randf_range(7, 10), r.randf_range(4, 6.5), r.randf_range(7, 11)), r.randf() * TAU, c, r.randf_range(3.5, 5.5))
	Umland.box(st, Vector3(cos(-2.3) * 140, -10, sin(-2.3) * 140), Vector3(6, 17, 6), .4, Color(.3, .28, .27), 9.0); add_child(Umland.houses(st, hz, 1.0, 420.0, grime))

# ================================================================ Burgplan am Tor
var board: SubViewport
var rows: Array = []
var t_row := 0.0
var t_off := 0
const PLAN := [["21:00", "SARGDECKEL LÜFTEN", "GRUFT", "MUFFIG"], ["21:13", "KESSEL UMRÜHREN", "RITTERSAAL", "ER ZWINKERT"], ["22:00", "BÜCHER ABSTAUBEN", "BIBLIOTHEK", "SIE NIESEN"], ["22:45", "RITTER ZÄHLEN", "GALERIE", "WIEDER EINER WEG"], ["23:13", "KUTSCHE ANSPANNEN", "BURGHOF", "BLASSE PFERDE"], ["23:30", "TEPPICH AUSROLLEN", "DACH", "FLIEGT SCHON"], ["00:00", "GEISTERSTUNDE", "ÜBERALL", "13 SCHLÄGE"], ["00:30", "KNOCHENTANZ", "FRIEDHOF", "PAARWEISE"], ["01:00", "FRITZ WECKEN", "HEXENKÜCHE", "VORSICHTIG"], ["03:13", "SKATEN", "BURGGRABEN", "DU BIST DRAN"]]
func _tafel() -> void:
	var W := 1040; var H := 400; board = SubViewport.new(); board.size = Vector2i(W, H); board.disable_3d = true; board.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(board); var bg := ColorRect.new(); bg.color = Color(.012, .014, .02); bg.size = Vector2(W, H); board.add_child(bg); var fa: Font = load("res://assets/fonts/Anton.ttf"); var fb: Font = load("res://assets/fonts/BarlowB.ttf")
	var add := func(p: Vector2, s: int, f: Font, c: Color) -> Label: var l := Label.new(); l.position = p; l.add_theme_font_override("font", f); l.add_theme_font_size_override("font_size", s); l.add_theme_color_override("font_color", c); board.add_child(l); return l
	add.call(Vector2(24, 4), 46, fa, Color(1, .80, .15)).text = "BURGPLAN"; add.call(Vector2(620, 14), 30, fb, Color(.7, .75, .8)).text = "ORT"; rows.append([add.call(Vector2(720, 8), 40, fa, Color(.5, 1, .6))])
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
	super._physics_process(dt); c_cool = maxf(0, c_cool - dt); rumms_t = maxf(0, rumms_t - dt); horn_t = maxf(0, horn_t - dt); _uhr_step(dt)
	if sk == null or game == null: return
	gset_t = maxf(0, gset_t - dt)
	if gset_t <= 0 and gset < 1.0: gset = 1.0; Sfx.play("glocke", -6, .8); game.hud.msg("DIE GEISTERSTUNDE IST VORBEI", Color(.8, .85, 1))
	_drive_car(dt); _rennen(dt); _fly(dt); _race(dt); _leuchter_step(dt); _kanone_step(dt); _pad_step(dt); _ritter_step(dt); _geist_step(dt); _skel_step(dt); _fritz_step(dt); _regal_step(dt); _gew_step(dt)
	last_p = sk.position

func _process(dt: float) -> void:
	super._process(dt); var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO; var t := Time.get_ticks_msec() * .001
	if outside(cp) > .5: _bat_step(dt, t)
	else: bat_t += dt
	for i in 4:
		var at: Vector3 = [au.p + Vector3.UP * 3.9, sh.p + Vector3.UP * 2.0, le.n.position + Vector3.UP * 2.4, kan.p + Vector3.UP * 3.0][i]; marks[i].visible = ride == "" and cp.distance_squared_to(at) < 2500.0 and ((outside(cp) > .4) == (outside(at) > .4)); marks[i].position = at + Vector3.UP * absf(sin(t * 3.0)) * .5; marks[i].rotation.y = t * 1.5
	# Uhrwerk
	for q: Array in raeder: q[0].transform = (q[1] as Transform3D) * Transform3D(Basis(Vector3.UP, t * .9 * float(q[2])), Vector3.ZERO)
	pendel.rotation = Vector3(0, 0, sin(t * 1.55) * .42)
	for q: Array in zeiger: q[0].transform = (q[1] as Transform3D) * Transform3D(Basis(Vector3.BACK, -t * (.10 if q[2] == 0 else .012) - (0.0 if q[2] == 0 else 1.1) + (0.0 if gset_t <= 0 else t * 4.0)), Vector3(0, 0, .10 if q[2] == 0 else .06))
	gl_w += dt; var sw := sin(gl_w * 3.0) * .62 * clampf(gset_t / 14.0 - .3, 0, 1); glocke.rotation = Vector3(0, 0, sw); kloeppel.rotation = Vector3(0, 0, -sw * .7)
	if gset_t > 0 and gl_n > 0 and gl_w > (6 - gl_n) * 2.1: gl_n -= 1; Sfx.play("glocke", -1 if outside(cp) > .4 else -8)
	# Orgel: Pfeifen leuchten im Takt
	var an := orgel_t > 0; orgel_t = maxf(0, orgel_t - dt)
	if an or orgel_t > 0: for i in pfeifen.instance_count: pfeifen.set_instance_color(i, Color.from_hsv(fmod(i * .067 + t * .1, 1.0), .6, 1.0) * (maxf(0.0, sin(t * 6.0 + i * 1.9)) * .9 if orgel_t > 0 else 0.0))
	if hell > 0 or gew_t > 0 or hell_an: hell_an = hell > .01; RenderingServer.global_shader_parameter_set("sun_col", SUNC * (1.0 + 5.0 * hell * hell)); himmel.set_shader_parameter("gain", 1.15 + 1.3 * hell * hell); if not hell_an: RenderingServer.global_shader_parameter_set("sun_col", SUNC)
	c_lit -= dt
	if c_lit < 0:
		c_lit = .15
		if au.v.length() > .1: _lit(au.n, au.p + Vector3.UP * 1.6); _suns(au.n, au.p + Vector3.UP * 2.6); for w in wheels: _lit(w, au.p + Vector3.UP)
		if sh.v > .1: _lit(sh.n, sh.p + Vector3.UP); _suns(sh.n, sh.p + Vector3.UP * 1.4)
		if ride == "leuchter": _lit(le.n, le.n.position + Vector3.UP * .8)
		if ride == "kanone": for n: MeshInstance3D in [kan.l, kan.r]: _suns(n, kan.p + Vector3.UP * 2.0)
		for r in ritter:
			if r.st == 1 and r.t < 5.0: for n: MeshInstance3D in [r.n, r.h]: _lit(n, n.position + Vector3.UP * .4); _suns(n, n.position + Vector3.UP * .5)
	t_row -= dt
	if t_row < 0: t_row = 1.5; t_off = int(t / 6.0) % PLAN.size(); if cp.distance_to(Vector3(data.tafel[0], data.tafel[1], data.tafel[2])) < 48.0 and outside(cp) > .5: _tafel_text()
	var live: bool = game != null and game.mode in ["run", "free"]; gong_t -= dt
	if gong_t < 0 and live: gong_t = randf_range(40, 70); Sfx.play("eule", -8); game.hud.msg(DURCHSAGE.pick_random(), Color(.8, .92, 1))
	_sicht(cp)
var hell_an := false
func _sicht(cp: Vector3) -> void:
	var sp := in_spiegel(cp); var deep := in_cellar(cp); var m := raum(cp); var aus := m == "" and not deep and not sp; var hoch := cp.y > 14.9
	for z: String in zones:
		var on := not sp and not deep
		match z:
			"Spiegel": on = sp
			"Gruft": on = deep or m == "Bib" and cp.x < -12.0 or aus and cp.x < -36.0 and cp.y < 12.0 or m == "Nord"
			"Saal": on = on and (m in ["Saal", "Bib", "Nord", "Kueche"] or aus)
			"Bib": on = m in ["Saal", "Bib", "Nord", "Kueche"] or deep and cp.x < -10.0 and cp.z < -8.0 or aus and cp.z < -34.0 and cp.y < 8.0
			"Nord": on = m in ["Saal", "Bib", "Nord", "Kueche"] or deep and cp.x > 14.0 and cp.z < -26.0 or aus and hoch
			"Stuhl": on = m in ["Stuhl", "Kueche"] or aus and hoch
			"Hof": on = not sp and (not deep or cp.x < -38.0)
		for k: MeshInstance3D in zones[z]: k.visible = on
	for n: String in pzones:
		var k: MeshInstance3D = pzones[n]; var on := not sp and not deep
		if n.begins_with("PropsSpiegel"): on = sp
		elif n.begins_with("PropsGruft"): on = deep
		elif n.begins_with("PropsSaal"): on = m in ["Saal", "Bib", "Nord", "Kueche"] or aus and hoch and cp.x > -6.0 or aus and cp.z > 9.0 and cp.y < 9.0 and absf(cp.x - 8.0) < 16.0
		elif n.begins_with("PropsBib"): on = m in ["Saal", "Bib", "Nord", "Kueche"]
		elif n.begins_with("PropsNord"): on = m in ["Saal", "Bib", "Nord", "Kueche"]
		elif n.begins_with("PropsStuhl"): on = m == "Stuhl" or aus and hoch and cp.z > -2.0
		elif n.begins_with("PropsTurm"): on = m == "Turm" or aus and hoch
		k.visible = on
	bann.visible = aus or m in ["Turm", "Stuhl"]; bats.visible = outside(cp) > .5; spiegel[0].visible = sp; spiegel[2].visible = not sp and not deep; spiegel[1].visible = not sp and not deep; spiegel[3].visible = sp
	if portale[0].a.y > -25.0: spiegel[0].visible = not sp; spiegel[1].visible = sp
func _suns(m: MeshInstance3D, p: Vector3) -> void: m.set_instance_shader_parameter("isun", (1.0 if outside(p) > .4 else .35) if _cray(p, p + sun_dir() * 60.0, 1).is_empty() else 0.0)

const SEILE := {"Zugkette": ["Kettenritt", 6.0], "Wendelgeländer": ["Wendelritt", 14.0], "Dachfirst": ["Firstspaziergang", 22.0]}
var g_rail: Rail
var g_a := 0.0
var g_ok := false
func check(g: Node) -> void:
	if ren_best <= 0 and g.extra.has("kutsche"): ren_best = float(g.extra.kutsche)
	if race_best <= 0 and g.extra.has("ringe"): race_best = float(g.extra.ringe)
	if schuss_best <= 0 and g.extra.has("schuss"): schuss_best = float(g.extra.schuss)
	if sk.st == Skater.S.GRIND:
		if sk.rail != g_rail: g_rail = sk.rail; g_a = 0.0; g_ok = false
		g_a += absf(sk.rail_v) * (get_physics_process_delta_time() if Engine.is_in_physics_frame() else get_process_delta_time())
		if not g_ok and SEILE.has(g_rail.name) and g_a > float(SEILE[g_rail.name][1]): g_ok = true; game_gap(SEILE[g_rail.name][0])
	else: g_rail = null

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0
	Sfx.loop("kutsche", clampf(au.v.length() / 12.0, 0, 1) * .8 * q * clampf(1.2 - c.distance_to(au.p) / 40.0, 0, 1), .7 + au.v.length() * .03)
	Sfx.loop("teppich", (.6 if ride == "teppich" else 0.0) * q, .8 + sh.v * .02)
	var e := clampf(1.0 - c.distance_to(Vector3(17.8, 27, -28)) / 20.0, 0, 1); Sfx.loop("uhrwerk", e * .7 * q)
	e = clampf(1.0 - c.distance_to(Vector3(-2.2, 1, -17)) / 13.0, 0, 1) if raum(c) == "Saal" else clampf(1.0 - c.distance_to(Vector3(-7.4, .6, 47.4)) / 12.0, 0, 1); Sfx.loop("feuer", e * .6 * q)
	Sfx.loop("wind", clampf((sk.vel.length() - 6.0) / 20.0, 0, 1) * .5 * q if sk.st == Skater.S.AIR and (sk.vel.y < -9.0 or schuss_p != Vector3.INF) else 0.0)
	Sfx.loop("orgelspiel", clampf(orgel_t * .5, 0, 1) * clampf(1.4 - c.distance_to(Vector3(43, 4, 38)) / 60.0, .12, 1) * .9 * q)
