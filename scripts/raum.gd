class_name Raum
extends Level
## Level 8: Raumstation „Schraube locker“ – Reaktorkern, vier Module, Maschinendeck, Außenhaut, Gewächskuppel, Dockturm und Wohnring.
## Der Ring ist flach gebaut; Grafik und Kamera biegen ihn zum Rad (ring_bend in env.gdshaderinc), an der Naht wird unmerklich versetzt.

const P := "res://assets/raum/"
## Material: [Relief, Rauheit, Schmutz]
const TEX2 := {"labor": [1, .8, .15], "hex": [1, .85, .2], "kachel": [1, 1, .1], "schale": [.8, .8, .12], "schalet": [.8, .8, .12], "gras": [1, 1, .1], "erde": [1, 1, .1], "kies": [1, 1, .1], "huelle": [1, .9, .15], "deck": [1, .9, .2], "dunkel": [1, .85, .2], "wand": [1, .85, .12], "wandt": [1, .8, .12], "wandd": [1, .8, .15], "wand0": [1, .85, .12], "wandt0": [1, .8, .12], "wandd0": [1, .8, .15], "solar": [.7, .7, .05], "oranger": [.8, .8, .15], "weissr": [.8, .8, .15], "petrol": [.8, .8, .15], "kupfer": [1, .7, .15], "gitter": [1, .8, .25], "parkett": [.8, .6, .1], "teppichr": [1, 1, .15], "folie": [1, .8, .05], "fels": [1, 1, .1], "stahl": [1, .8, .15], "zebra": [1, .9, .15], "schwarz": [1, .8, .1], "gelb": [1, .9, .2]}
const TINT2 := {"gelb": Vector3(1, 1, 1), "stahl": Vector3(1.1, 1.1, 1.1), "gras": Vector3(1.25, 1.25, .85), "erde": Vector3(.55, .42, .32), "kies": Vector3(1.5, 1.42, 1.3), "gitter": Vector3(.50, .60, .78), "fels": Vector3(1.7, 1.6, 1.5), "parkett": Vector3(1.05, 1.0, .95), "teppichr": Vector3(1.35, .75, .45), "schwarz": Vector3(1, 1, 1)}
const RACE_GOAL := 32.0
const ARM_TIME := 50.0
const ARM_GOAL := 4
const ROUND_GOAL := 13.0
const FR := -40.0              ## Bodenhöhe des Rings
const RR := 20.0
const RC := TAU * RR
const DRAUSSEN := .40          ## Schwerkraft auf der Außenhaut

var fenv: Environment
func title() -> String: return "Schraube locker"
func over_word() -> String: return "BODENKONTAKT"
func subtitle() -> String: return "Die Raumstation: Wohnring rundherum, Schwerkraft-Schalter, Shuttle, Greifarm und Rohrpost"
func word() -> String: return "ORBITAL"
func floors() -> Dictionary: return {maschine = "MASCHINENDECK", deck = "HAUPTDECK", galerie = "GALERIEN", kuppel = "GEWÄCHSKUPPEL", huelle = "AUSSENHAUT", turm = "DOCKTURM", ring = "WOHNRING"}
func short_floors() -> Array: return ["Maschinen", "Hauptdeck", "Galerien", "Kuppel", "Außenhaut", "Turm", "Ring"]
func album() -> Array: return [["kristall", "Datenkristalle"], ["glibber", "Goldglibber"], ["tube", "Astrotuben"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Umlaufbahn", "raum_1"], ["Kernsummen", "raum_2"], ["Glibbertanz", "raum_3"], ["T minus Jetzt", "raum_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 50.000 Punkte", sc = 50000}, {id = "s2", text = "Pro-Score: 200.000 Punkte", sc = 200000}, {id = "s3", text = "Sick Score: 500.000 Punkte", sc = 500000},
		{id = "letters", text = "O-R-B-I-T-A-L: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 7 Ebenen in einem Run"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "race", text = "Shuttle: Ringflug unter %d s" % int(RACE_GOAL)}, {id = "arm", text = "Greifarm: %d Satelliten in %d s bergen" % [ARM_GOAL, int(ARM_TIME)]}, {id = "bahn", text = "Rohrpost: 9 Energiezellen in einer Fahrt"}, {id = "runde", text = "Wohnring: volle Runde unter %d s" % int(ROUND_GOAL)},
		{id = "fx", text = "Löse alle 6 Stationsereignisse aus"}, {id = "pappen", text = "Fahr 12 Putzroboter um"}, {id = "kristalle", text = "Finde alle 8 Datenkristalle", kind = "kristall"}, {id = "glibber", text = "Finde alle 6 Goldglibber", kind = "glibber"},
		{id = "tuben", text = "Finde alle 18 Astrotuben", kind = "tube"}, {id = "secrets", text = "Entdecke alle 10 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle 27 Gaps", kind = "gap"}]
func gap_goals() -> Dictionary: return {}
func sun_dir() -> Vector3: return Vector3(-.62, .545, .565).normalized()

func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 7.0); g.call("sun_dir", sun_dir()); g.call("sun_col", SUNC); g.call("gate_glow", 0.0); g.call("ringw", Vector4(0, FR, RR, 0))
	for k: Array in [["hall", "kern"], ["yard", "aussen"], ["cellar", "keller"], ["roof", "ring"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", _sky_yaw()); m.set_shader_parameter("gain", 1.0); m.set_shader_parameter("lift", 0.0); m.set_shader_parameter("roll", 0.0); e.fog_light_energy = .20; e.fog_light_color = Color(.10, .13, .20); fenv = e; himmel = m
const SUNC := Vector3(1.55, 1.44, 1.30)
var himmel: ShaderMaterial
func _sky_yaw() -> float: var s := sun_dir(); return float(data.sun_u) - (atan2(s.z, s.x) / TAU + .5)

static func in_ring(p: Vector3) -> bool: return p.y < -25.0
func in_cellar(p: Vector3) -> bool: return p.y < -.45 and p.y > -25.0 and p.x > -18.2 and p.x < 54.2 and p.z > -54.2 and p.z < -17.8
func in_kuppel(p: Vector3) -> bool: return p.y > 14.8 and p.y < 27.4 and Vector2(p.x, p.z - 37.4).length() < 16.6
static func modul(p: Vector3) -> String:
	if absf(p.x) < 20.3 and absf(p.z) < 20.3: return "Kern" if p.y < 25.4 else ""
	if p.y > 14.9: return ""
	if p.x < -20.2 and p.x > -58.2 and absf(p.z) < 16.3: return "Fracht"
	if p.x > 20.2 and p.x < 52.3 and absf(p.z) < 16.3: return "Hangar"
	if absf(p.x) < 18.3 and p.z < -20.2 and p.z > -55.8: return "Labor"
	if absf(p.x) < 18.3 and p.z > 20.2 and p.z < 55.8: return "Prom"
	return ""
func outside(p: Vector3) -> float: return 0.0 if in_ring(p) or in_cellar(p) or modul(p) != "" else (.75 if in_kuppel(p) else 1.0)
func grav(p: Vector3) -> float: return minf(DRAUSSEN if outside(p) > .9 else 1.0, gset)
func lid_y(p: Vector3) -> float:
	if in_ring(p): return FR + 6.6
	if in_cellar(p): return -2.4
	var m := modul(p); return 23.4 if m == "Kern" else (12.2 if m != "" else (24.0 if in_kuppel(p) else p.y + 14.0))
func on_roof(_p: Vector3) -> bool: return false
func probe_at(p: Vector3) -> Vector3: return p
func floor_of(p: Vector3) -> String:
	if in_ring(p): return "ring"
	if in_cellar(p) and p.y < -1.0: return "maschine"
	if p.y > 25.6: return "turm"
	if in_kuppel(p): return "kuppel"
	if modul(p) != "": return "galerie" if p.y > 6.4 else "deck"
	return "huelle"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 7
var tipp := {}
func floor_entered(g: Node, f: String) -> void:
	var t: Array = {deck = ["Tipp: Lila Taster schalten die Schwerkraft um", 1], huelle = ["Draußen gelten 40 % Schwerkraft – spring!", 1], ring = ["WOHNRING: immer geradeaus, und du bist wieder da", 1], galerie = ["Tipp: Aus 15 Metern in den Kern ist erlaubt", 1], maschine = ["Tipp: Im Süden bläst der Windkanal", 1]}.get(f, [])
	if t and ride == "" and not tipp.has(f): tipp[f] = 1; g.hud.msg(t[0], Color(1, .9, .6))
func floor_stay(_g: Node, _f: String) -> void: pass
const EXPO := {Kern = .84, Fracht = .95, Hangar = .95, Labor = .78, Prom = .64}
func eye(cp: Vector3) -> Array:
	var k := outside(cp); return [lerpf(1.25 if in_cellar(cp) else (.70 if in_ring(cp) else float(EXPO.get(modul(cp), .85))), 1.05, clampf(k * 1.2, 0, 1)), 0.0008 if k > .5 else .0022, 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_cellar(cp) else 0.0; var r := 1.0 if in_ring(cp) else 0.0; var k := 1.0 if in_kuppel(cp) else 0.0; var o := 1.0 if outside(cp) > .9 else 0.0; var i := 1.0 - maxf(maxf(c, r), maxf(k, o)); return {amb_maschine = c * .85, amb_ring = r * .8, amb_kuppel = k * .8, amb_all = o * .7, amb_station = i * .8}
func title_cam(t: float) -> Array: var a := t * .05 + .9; return [Vector3(sin(a) * 56, 30.0 + cos(a * .7) * 4.0, cos(a) * 54), Vector3(-sin(a) * 6, 8.0, -cos(a) * 6)]
func bounds(p: Vector3) -> Array:
	if in_ring(p): return [Vector2(-RC * .5 - 3.0, -10.4), Vector2(RC * .5 + 3.0, 10.4)]
	return [Vector2(-61.7, -57.7), Vector2(61.7, 57.7)]
func lost(p: Vector3) -> bool: return not (sk and sk.st == Skater.S.RIDE) and (p.y < -13.0 and p.y > -30.0 or p.y < FR - 4.0 or p.y > 150.0)
func guides() -> Array: return _guides
func halfpipes() -> Array: return _pipes
func wood_lips() -> Array: return []
func warm_pos() -> Vector3: return Vector3(16, 1.4, 9)
var _guides := []
var _pipes := []

func _ready() -> void:
	load_data(P); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); track = Track.new(); track.setup(data.track); track_cam = Vector3(3.6, .55, .1); _items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _lift(); lift_parts[-1].visible = false; lift_parts[-2].visible = false
	_panels(); _curtains(); _lights(); _shuttle(); _rings(); _arm(); _zentrifuge(); _pads(); _robots(); _aliens(); _tube(); _jets(); _wheels(); _meteors(); _extras(); _tafel()
	for q: Dictionary in data.halfpipes: _pipes.append([Vector3(q.c[0], q.c[1], q.c[2]), Vector2(q.h[0], q.h[1]), float(q.top)])
	for q: Dictionary in data.guides: _guides.append([Vector3(q.p[0][0], q.p[0][1], q.p[0][2]), Vector2(q.p[1][0], q.p[1][1]), Vector3(q.d[0], q.d[1], q.d[2]), float(q.w)])
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for m: MeshInstance3D in zones.get("Ring", []) + ([pzones.PropsRing] if pzones.has("PropsRing") else []): m.extra_cull_margin = 60.0

func open_gate() -> bool: return false
func reset_extra() -> void:
	lift_i = 1; lift_y = stops[1]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose(); ride = ""; _race_end(""); _shuttle_home(); _arm_home(); pap_n = 0; gset = 1.0; gset_t = 0.0; zen_t = 0.0; saug_t = 0.0; met_t = 0.0; stern_t = 0.0; jet_t = 0.0; run_x = -1.0; kern_n.clear()
	for p in putz: _putz_home(p)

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
				elif n.begins_with("neon_"): m.set_shader_parameter("emit", {"neon_kern": Vector3(1.0, 2.7, 3.2), "neon_w": Vector3(3.0, 3.1, 3.2), "neon_warm": Vector3(3.2, 2.6, 1.8), "neon_o": Vector3(3.2, 1.6, .55), "neon_t": Vector3(.6, 2.6, 2.3)}.get(n, Vector3(3, 3, 3))); m.set_shader_parameter("flick", 0.0)
				else:
					var c: Array = TEX2.get(n, TEX.get(n, [1, 1, .35])); m.set_shader_parameter("albedo_tex", tex(n, "c")); m.set_shader_parameter("normal_tex", tex(n, "n")); m.set_shader_parameter("rough_tex", tex(n, "r"))
					m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT2.get(n, TINT.get(n, Vector3.ONE))); m.set_shader_parameter("metal", .35 if n in ["steel", "stahl", "kupfer", "folie"] else 0.0)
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

func _item_material(o: BaseMaterial3D) -> ShaderMaterial:
	var x := super._item_material(o); var n := o.resource_name
	if n.begins_with("T_"): x.set_shader_parameter("albedo_tex", tex(n.substr(2), "c")); x.set_shader_parameter("tint", Color(1.1, 1.1, 1.1)); x.set_shader_parameter("rough", .5)
	if n == "Birne": x.set_shader_parameter("glow", Vector3(3.4, 2.4, 1.2))
	if n == "LichtT": x.set_shader_parameter("glow", Vector3(.4, 2.6, 2.4))
	if n == "LichtR": x.set_shader_parameter("glow", Vector3(3.0, .25, .15))
	if n == "Kristall": x.set_shader_parameter("glow", Vector3(.12, .75, .85))
	if n == "Glibber": x.set_shader_parameter("glow", Vector3(.10, .30, .02))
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

# ================================================================ Leuchtpunkte
func _halos(list: Array, size: float) -> MultiMesh:
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; var q := QuadMesh.new(); q.size = Vector2(size, size); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.blend_mode = BaseMaterial3D.BLEND_MODE_ADD; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED; sm.billboard_keep_scale = true; sm.vertex_color_use_as_albedo = true; sm.albedo_texture = Fx.soft_tex(); sm.disable_fog = true; q.material = sm; mm.mesh = q; mm.instance_count = list.size()
	for i in list.size(): mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * float(list[i][2])), list[i][0])); mm.set_instance_color(i, list[i][1])
	var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; add_child(mi); return mm
func _puffs(n: int, life: float, size: float, c: Color, add := false) -> CPUParticles3D:
	var s := CPUParticles3D.new(); s.amount = n; s.lifetime = life; s.local_coords = false; var q := QuadMesh.new(); q.size = Vector2(size, size); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.vertex_color_use_as_albedo = true; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; sm.albedo_texture = Fx.soft_tex(); sm.disable_fog = true
	if add: sm.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	q.material = sm; s.mesh = q; s.gravity = Vector3(0, .6, 0); s.spread = 25; s.angle_max = 360; var cv := Curve.new(); cv.add_point(Vector2(0, .4)); cv.add_point(Vector2(1, 1.8)); s.scale_amount_curve = cv; var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .15, 1.0]); g.colors = PackedColorArray([Color(c, 0), c, Color(c, 0)]); s.color_ramp = g; return s

# ================================================================ Scheiben, Energievorhänge, Schutzfeld, Lampen
func _quad_mesh(list: Array, uv := false) -> ArrayMesh:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for v: Array in list:
		var n: Vector3 = ((v[1] as Vector3) - (v[0] as Vector3)).cross((v[3] as Vector3) - (v[0] as Vector3)).normalized()
		for i: int in [0, 1, 2, 0, 2, 3]:
			st.set_normal(n)
			if uv: st.set_uv([Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 1)][i])
			st.add_vertex(v[i])
	return st.commit()
func _panels() -> void:
	var inn := []; var rng := []
	for q: Array in data.glas:
		var v := []
		for i in 4: v.append(Vector3(q[i][0], q[i][1], q[i][2]))
		(rng if in_ring(v[0]) else inn).append(v)
	for k in 2:
		var m := ShaderMaterial.new(); m.shader = load("res://shaders/glas.gdshader"); m.set_shader_parameter("tint", Color(.55, .78, .85)); m.set_shader_parameter("dens", .06); var mi := MeshInstance3D.new(); mi.mesh = _quad_mesh([inn, rng][k]); mi.material_override = m; mi.sorting_offset = -4; add_child(mi); glaeser.append(mi)
		if k == 1: mi.extra_cull_margin = 60.0
var glaeser: Array[MeshInstance3D] = []
var vor_ring: Array[MeshInstance3D] = []
var vor_innen: Array[MeshInstance3D] = []
var feld: MeshInstance3D
func _curtain(c: Vector3, w: float, h: float, ax: String, col: Color, dicht: float) -> MeshInstance3D:
	var s := Vector3(1, 0, 0) if ax == "x" else Vector3(0, 0, 1); var pm := PlaneMesh.new(); pm.orientation = PlaneMesh.FACE_Z; pm.size = Vector2(w, h); pm.subdivide_width = 6; pm.subdivide_depth = 2; var m := ShaderMaterial.new(); m.shader = load("res://shaders/vorhang.gdshader"); m.set_shader_parameter("ton", col); m.set_shader_parameter("dicht", dicht); m.set_shader_parameter("mass", Vector2(w, h)); pm.material = m
	var mi := MeshInstance3D.new(); mi.mesh = pm; mi.position = c + Vector3.UP * h * .5; mi.basis = Basis(s, Vector3.UP, s.cross(Vector3.UP)); mi.sorting_offset = 2; add_child(mi); return mi
func _curtains() -> void:
	for q: Dictionary in data.portale:
		var a := Vector3(q.a[0], q.a[1], q.a[2]); var b := Vector3(q.b[0], q.b[1], q.b[2]); portale.append({name = q.name, a = a, b = b, w = float(q.w) * .5, h = float(q.h)})
		for p: Vector3 in [a, b]:
			var m := _curtain(p, q.w, q.h, "x", Color(.30, .95, 1.0), .93); (vor_ring if in_ring(p) else vor_innen).append(m)
			if in_ring(p): m.extra_cull_margin = 60.0
	for q: Array in data.vorhang: vor_innen.append(_curtain(Vector3(q[0], q[1], q[2]), q[3], q[4], q[5], Color(.45, .75, 1.0), .30))
	var P0: Array = data.pfosten; var l := []
	for i in P0.size() - 1:
		var a := Vector3(P0[i][0], .8, P0[i][1]); var b := Vector3(P0[i + 1][0], .8, P0[i + 1][1])
		if a.distance_to(b) < 7.0 and a.distance_to(b) > 1.0: l.append([a, b, b + Vector3.UP * 3.6, a + Vector3.UP * 3.6])
	feld = MeshInstance3D.new(); feld.mesh = _quad_mesh(l, true); var fm := ShaderMaterial.new(); fm.shader = load("res://shaders/feld.gdshader"); feld.material_override = fm; feld.sorting_offset = 1; add_child(feld)
var bulbs: MultiMesh
func _lights() -> void:
	var l := []
	for q: Array in data.lichter: l.append([Vector3(q[0], q[1], q[2]), Color(1, .55, .22, .8), 1.0])
	bulbs = _halos(l, .8)

# ================================================================ Tore zum Wohnring, Naht des Rings
var portale: Array[Dictionary] = []
var portal_t := 0.0
var vor_p := Vector3.ZERO
var run_x := -1.0              ## gefahrene Strecke der laufenden Runde
var run_t := 0.0
var run_dir := 0.0
var run_best := 0.0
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
	if in_ring(p):
		if absf(p.x) > RC * .5 + .2:
			var off := Vector3(-signf(p.x) * RC, 0, 0); _versetzen(off)
			if sk.st == Skater.S.GRIND and sk.rail.name == "Endlosschiene": sk.rail_d += -signf(p.x) * RC
			if sk.safe_p.distance_to(sk.position) > 60.0: sk.safe_p += off
			for r: Dictionary in game.fx.rings: r.n.position += off
	vor_p = sk.position
func _durch(q: Dictionary, off: Vector3) -> void:
	var hin := off.y < 0; _versetzen(off); sk.safe_p = Vector3(sk.position.x, sk.position.y, sk.position.z + signf(sk.vel.z) * .6); game.cam.cd = .3; vor_p = sk.position
	if sk.mover >= 0: sk.mover = -1
	Sfx.play("vorhang", 0); game.cam.shake = .25; run_x = -1.0
	if portal_t <= 0: game.hud.msg("%s  ·  %s" % [q.name.to_upper(), "WOHNRING" if hin == in_ring(sk.position) else "STATION"], Color(.5, .95, 1)); portal_t = 6.0
## Eine Runde zählt, sobald der ganze Umfang ohne Umkehren gefahren ist
func _runde(dt: float) -> void:
	if not in_ring(sk.position) or sk.st == Skater.S.BAIL: run_x = -1.0; return
	var vx: float = sk.vel.x + (movers[sk.mover].velocity(sk.position).x if sk.mover >= 0 else 0.0)
	if run_x < 0:
		if absf(vx) > 3.0: run_x = 0.0; run_t = 0.0; run_dir = signf(vx)
		return
	run_t += dt; run_x += vx * run_dir * dt
	if vx * run_dir < -1.0 or run_t > 60.0: run_x = -1.0; return
	if run_x >= RC:
		var t := run_t; run_x = 0.0; run_t = 0.0; var best := run_best <= 0 or t < run_best; Sfx.play("goal"); game.combo.add("Volle Runde", 3000 if t < ROUND_GOAL else 1500, true); game.hud.msg("VOLLE RUNDE  %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); game.fx.ring(sk.position + Vector3.UP, Color(.5, .95, 1), 5.0)
		if best: run_best = t; game.extra.runde = t; game._save()
		if t < ROUND_GOAL: game.done("runde"); Sfx.play("crowd_3", -2)

# ================================================================ Selbst fahren: gemeinsamer Teil
var ride := ""                 ## "", "shuttle", "arm", "post"
var c_cool := 0.0
var c_lit := 0.0
func on_track() -> bool: return ride == "post"
func ride_label() -> String: return {shuttle = "Shuttleflug", arm = "Greifarm"}.get(ride, "Rohrpost")
func ride_hint() -> String: return {shuttle = "SHUTTLE!  ▲ steigen · ▼ sinken · ◀ ▶ Kurve · L Schub · Leertaste Absprung", arm = "GREIFARM!  ◀ ▶ drehen · ▲ ▼ heben und senken · Leertaste Abwurf"}.get(ride, "ROHRPOST!  ◀ ▶ an der Röhre hochfahren · Leertaste = auf die andere Seite")
func seat() -> Transform3D:
	match ride:
		"shuttle": var t: Transform3D = sh.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, .81, 1.35))
		"arm": var t := _tip(); return Transform3D(t.basis, t * Vector3(0, .11, .10))
	var f := track.frame(td); var n := (f.basis.x * sin(ph) - f.basis.y * cos(ph)); return Transform3D(Basis((-f.basis.z).cross(-n), -n, f.basis.z), f.origin + n * 1.42)
func ride_speed() -> float: return sh.v if ride == "shuttle" else (kr.tv.length() if ride == "arm" else tv)
func ride_pos() -> float: return td
func ride_cam() -> Vector3: return Vector3(10.4, 3.2, 1.0) if ride == "shuttle" else Vector3(6.8, 2.6, .9)
func leave_ride() -> void:
	if ride == "shuttle": sh.idle = 0.0; _race_end("RINGFLUG ABGEBROCHEN")
	if ride == "arm": kr.idle = 0.0; kr.throw = 1; _arm_end("")
	ride = ""; c_cool = 1.8
func _enter(r: String) -> void: ride = r; sk.board_ride(); c_cool = .5
func hud_line() -> String:
	match ride:
		"shuttle":
			if race_t < 0: return "%d m  ·  %d km/h  ·  Start: Ring vor dem Hangar" % [int(sh.p.y), int(sh.v * 9)] + ("  ·  Bestzeit %s" % _sec(race_best) if race_best > 0 else "")
			return "RING %d/%d   %s" % [gi, gates.size(), _sec(race_t)]
		"arm":
			if arm_t < 0: return "Satelliten greifen und in die Ladewiege bringen" + ("  ·  Rekord %d" % arm_best if arm_best > 0 else "")
			return "GEBORGEN %d/%d   noch %s%s" % [geb, ARM_GOAL, _sec(maxf(ARM_TIME - arm_t, 0)), "   ·   ab in die Wiege!" if held >= 0 else ""]
		"post": return "ENERGIEZELLEN %d/%d" % [zell_n, zellen.size()]
	var s := ""
	if gset_t > 0: s = "SCHWERKRAFT %d %%  ·  noch %d s" % [int(gset * 100), int(ceilf(gset_t))]
	elif saug_t > 0: s = "DRUCKVERLUST!  Ab nach draußen"
	elif met_t > 0 and outside(sk.position) > .5: s = "METEORITENSCHAUER!  noch %d s" % int(ceilf(met_t))
	elif run_x > 20.0: s = "RUNDE  %d / %d m   %s" % [int(run_x), int(RC), _sec(run_t)]
	elif jet_t > 0: s = "JETPACK  noch %d s   ·   Sprung in der Luft halten = Schub" % int(ceilf(jet_t))
	return s

# ================================================================ Shuttle „Hornisse“
var sh := {}
var flammen: Array[CPUParticles3D] = []
var warn_t := 0.0
func _shuttle() -> void:
	var q: Array = data.shuttle; sh = {n = _part("Shuttle", Vector3(q[0], 2, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3])}; _shuttle_home()
	for s: float in [-1, 1]:
		var f := _puffs(40, .5, .8, Color(.35, .95, 1.0, .55), true); f.gravity = Vector3.ZERO; f.spread = 5; f.emitting = false; add_child(f); flammen.append(f)
func _shuttle_home() -> void: sh.p = sh.home; sh.a = sh.ha; sh.v = 0.0; sh.w = 0.0; sh.pitch = 0.0; sh.roll = 0.0; sh.idle = 99.0; sh.auto = false; _shuttle_pose(); _lit(sh.n, sh.p + Vector3.UP * 1.5)
func _shuttle_pose() -> void: var f := _face(sh.a); sh.n.transform = Transform3D(Basis(f.cross(Vector3.UP), Vector3.UP, -f) * Basis(Vector3.RIGHT, sh.pitch) * Basis(Vector3.BACK, sh.roll), sh.p)
static func _im_feld(p: Vector3) -> bool: return absf(p.x) < 61.0 and absf(p.z) < 57.0
func _fly(dt: float) -> void:
	var on := ride == "shuttle"; warn_t = maxf(0, warn_t - dt)
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; sh.idle = 0.0; _race_end("")
	for i in 2: flammen[i].emitting = on and sh.v > 1.0; flammen[i].position = sh.n.transform * Vector3([-1.18, 1.18][i], .72, 2.95); flammen[i].direction = sh.n.transform.basis.z; flammen[i].initial_velocity_min = sh.v * .4; flammen[i].initial_velocity_max = sh.v * .7 + 2.0
	if not on:
		sh.idle += dt
		if sh.p.distance_squared_to(sh.home) > .01 and sh.idle > 1.2:   # Autopilot: steigt, kommt von Osten durchs Tor zurück und setzt auf
			var ziel: Vector3 = sh.home if sh.p.x < 66.0 and absf(sh.p.z) < 4.0 and sh.p.y < 6.0 or sh.p.distance_to(sh.home) < 18.0 else (Vector3(64, 5, 0) if sh.p.x > 60.0 and sh.p.distance_to(Vector3(64, 5, 0)) < 30.0 else Vector3(84, 14, clampf(sh.p.z, -8, 8)) if sh.p.x > 54.0 else Vector3(sh.p.x, 46, sh.p.z) if sh.p.y < 44.0 and sh.p.x < 60.0 else Vector3(84, 46, 0))
			var d: Vector3 = ziel - sh.p; var l := d.length(); sh.v = move_toward(sh.v, minf(26.0, l * 1.6 + .6), dt * 20.0); sh.p += d / maxf(l, .001) * minf(sh.v * dt, l); var hz := Vector2(d.x, d.z)
			if hz.length() > 2.0 and ziel != sh.home: sh.a = lerp_angle(sh.a, atan2(d.x, d.z), _turn(3, dt))
			elif ziel == sh.home: sh.a = lerp_angle(sh.a, sh.ha, _turn(2, dt))
			sh.pitch = lerpf(sh.pitch, 0.0, _turn(3, dt)); sh.roll = lerpf(sh.roll, 0.0, _turn(3, dt)); _shuttle_pose()
			if sh.p.distance_to(sh.home) < .05: _shuttle_home()
			return
		if sk and sk.active and c_cool <= 0 and ride == "" and sh.p.distance_squared_to(sh.home) < .01 and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = sh.n.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.9 and l.z > -2.2 and l.z < 3.3 and absf(l.y - .4) < 1.8: _enter("shuttle"); sh.v = 1.0; Sfx.play("anlasser", -2)
		return
	var tx: float = sk.inp.dir.x; var hoch: bool = sk.inp.dir.y < -.3; var tief: bool = sk.inp.dir.y > .3; var schub: bool = sk.inp.grab_held or sk.has("Turbo"); var p: Vector3 = sh.p; var im := _im_feld(p)
	if not im and sk.crouch_t > 0: sk.crouch_t = 0.0; if warn_t <= 0: warn_t = 3.0; game.hud.msg("HIER NICHT AUSSTEIGEN – ERST ÜBER DIE STATION", Color(1, .6, .4))
	var gh := minf(_above(p), 40.0) if im else 30.0; var tp := .60 if hoch else (-.60 if tief else (.25 if gh < 1.6 else 0.0))
	if tief: tp = maxf(tp, -clampf((gh - 1.0) * .2, 0, .6))
	if p.y > 62.0: tp = minf(tp, (66.0 - p.y) * .08)
	if not im and p.y < 3.0: tp = maxf(tp, (3.0 - p.y) * .3)
	var d := Vector2(p.x, p.z)
	if d.length() > 118.0:
		var e := angle_difference(sh.a, atan2(-d.x, -d.y)); if absf(e) > .3: tx = -signf(e)
		if warn_t <= 0: warn_t = 5.0; game.hud.msg("FUNKBEREICH VERLASSEN – UMKEHREN", Color(1, .7, .4))
	sh.v = move_toward(sh.v, 25.0 if schub else 16.0, dt * (16.0 if schub else 9.0)); sh.w = lerpf(sh.w, tx * 1.55, _turn(4.5, dt)); sh.a -= sh.w * dt; sh.pitch = lerpf(sh.pitch, tp, _turn(3.2, dt)); sh.roll = lerpf(sh.roll, -sh.w * .55, _turn(5, dt))
	var f := _face(sh.a) * cos(sh.pitch) + Vector3.UP * sin(sh.pitch); var st := f * float(sh.v) * dt; var s := f.cross(Vector3.UP).normalized(); var c := p + Vector3.UP * .6
	for q: Vector3 in [f * 3.4, f * 2.4 + s * 2.4, f * 2.4 - s * 2.4, s * 2.9, -s * 2.9, Vector3.DOWN * .95, Vector3.UP * 1.9]:
		var h := _cray(c + st, c + st + q)
		if h.is_empty(): continue
		var n: Vector3 = h.normal; var pen := q.length() - (c + st).distance_to(h.position); p += n * minf(pen, .5); var im2 := -(f * float(sh.v)).dot(n)
		if im2 > 3.0:
			var fl := Vector3(n.x, 0, n.z)
			if fl.length() > .3: var tg := _face(sh.a) - fl.normalized() * _face(sh.a).dot(fl.normalized()); if tg.length() > .1: sh.a = lerp_angle(sh.a, atan2(tg.x, tg.z), _turn(9, dt))
			sh.v = maxf(sh.v - im2 * dt * 12.0, 5.0)
			if im2 > 7.0 and rumms_t <= 0: rumms_t = .6; Sfx.play("rumms", -4); game.cam.shake = .5
	sh.p = p + st; _shuttle_pose()
var rumms_t := 0.0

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
	gi = i; _ring_pose(r_now, i, 1.0); r_next.visible = i + 1 < gates.size() and ride == "shuttle"
	if i + 1 < gates.size(): _ring_pose(r_next, i + 1, .8)
	gs = (sh.p - gates[i].p).dot(gates[i].d)
func _race_end(t: String) -> void:
	if race_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	race_t = -1.0
	if r_now: _ring_to(0)
func _race(dt: float) -> void:
	var on := ride == "shuttle"; r_now.visible = on; r_arrow.visible = on; r_next.visible = on and gi + 1 < gates.size()
	if not on: return
	if race_t >= 0: race_t += dt
	var g := gates[gi]; var c: Vector3 = sh.p + Vector3.UP * .7; var e: Vector3 = c - g.p; var s := e.dot(g.d); var o := gs; gs = s; var rad: float = (e - g.d * s).length()
	var to: Vector3 = g.p - c; var tn := to.normalized() if to.length() > .5 else Vector3(g.d); r_arrow.position = c + Vector3.UP * 3.0; var sd := tn.cross(Vector3.UP).normalized(); r_arrow.basis = Basis(sd, tn, sd.cross(tn)).orthonormalized().scaled(Vector3.ONE * 1.7); r_now.rotate_object_local(Vector3.BACK, dt * .6)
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

# ================================================================ Greifarm: Satelliten fangen und in die Ladewiege setzen
const KL := 15.0
var kr := {}
var sats: Array[Dictionary] = []
var held := -1
var geb := 0
var arm_t := -1.0
var arm_best := 0
var wiege := Vector3.ZERO
var wiege_h: MeshInstance3D
func _arm() -> void:
	var q: Dictionary = data.kran; var b := Vector3(q.p[0], q.p[1], q.p[2]); wiege = Vector3(data.wiege[0], data.wiege[1], data.wiege[2]); kr = {b = b, h = float(q.h), ha = deg_to_rad(-34.0), he = deg_to_rad(-7.6), s = _part("Kransaeule", b + Vector3.UP * 2.0), m = _part("Ausleger", b + Vector3.UP * 5.0), k = _part("Krankorb", b + Vector3.UP * 5.0), tv = Vector3.ZERO, idle = 99.0, throw = 0, a = 0.0, e = 0.0, wa = 0.0, we = 0.0}
	kr.s.position = b; wiege_h = MeshInstance3D.new(); wiege_h.mesh = Fx.halo_mesh(); wiege_h.scale = Vector3.ONE * 8.0; wiege_h.position = wiege + Vector3.UP * 1.4; add_child(wiege_h); wiege_h.set_instance_shader_parameter("col", Color(.3, 1.0, .9, .30))
	for z: Array in data.sats: var p := Vector3(z[0], z[1] + .6, z[2]); var n := _part("Satellit", p); n.position = p; var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 4.6; h.position = p; add_child(h); h.set_instance_shader_parameter("col", Color(1.0, .7, .3, .30)); sats.append({n = n, h = h, p = p, st = 0, t = randf() * 9.0})
	_arm_home()
func _arm_home() -> void: kr.a = kr.ha; kr.e = kr.he; kr.wa = 0.0; kr.we = 0.0; kr.tv = Vector3.ZERO; kr.idle = 99.0; kr.throw = 0; _crane_pose(); _arm_end("")
func _dir(a: float, e: float) -> Vector3: return Vector3(sin(a) * cos(e), sin(e), cos(a) * cos(e))
func _tip_at(a: float, e: float) -> Vector3: return kr.b + Vector3.UP * float(kr.h) + _dir(a, e) * KL
func _tip() -> Transform3D: var f := _face(kr.a); return Transform3D(Basis(f.cross(Vector3.UP), Vector3.UP, -f), _tip_at(kr.a, kr.e) + f * .55)
func _crane_pose() -> void:
	var f := _face(kr.a); kr.s.basis = Basis(f.cross(Vector3.UP), Vector3.UP, -f); var d := _dir(kr.a, kr.e); var r := f.cross(Vector3.UP); kr.m.transform = Transform3D(Basis(r, r.cross(d), -d), kr.b + Vector3.UP * float(kr.h)); kr.k.transform = _tip()
func _swing(dt: float) -> void:
	var on := ride == "arm"; var emin := deg_to_rad(-7.6)
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; kr.idle = 0.0; _arm_end("")
	if kr.throw > 0 and sk and sk.st == Skater.S.AIR:   # Abwurf: Schwung des Auslegers mitnehmen
		kr.throw = 0; var v: Vector3 = kr.tv; sk.vel = Vector3(v.x * 1.1, maxf(v.y, 0.0) + 5.5, v.z * 1.1); var h := Vector3(v.x, 0, v.z)
		if h.length() > 2.0: sk.fwd = h.normalized(); sk.switch = false
	var ta := 0.0; var te := 0.0
	if on: ta = -sk.inp.dir.x * 1.10; te = -sk.inp.dir.y * .66; kr.idle = 0.0
	else:
		kr.idle += dt
		if kr.idle > 7.0 and (sk == null or sk.position.distance_to(kr.k.position) > 4.0): var da := wrapf(kr.ha - kr.a, -PI, PI); var up_: float = .35 if absf(da) > .10 else kr.he; ta = clampf(da * 1.5, -.7, .7) if kr.e > .28 or absf(da) < .10 else 0.0; te = clampf((up_ - kr.e) * 1.5, -.35, .35)
		if sk and sk.active and c_cool <= 0 and ride == "" and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var l: Vector3 = kr.k.transform.affine_inverse() * sk.position
			if absf(l.x) < 1.35 and absf(l.z) < 1.35 and l.y > -.7 and l.y < 1.7: _enter("arm"); Sfx.play("lift_go", -5)
	kr.wa = lerpf(kr.wa, ta, _turn(2.0, dt)); kr.we = lerpf(kr.we, te, _turn(3.0, dt)); var o := _tip_at(kr.a, kr.e); var na: float = kr.a + kr.wa * dt; var ne: float = clampf(kr.e + kr.we * dt, emin, deg_to_rad(66.0)); var p := _tip_at(na, ne)
	if (p - o).length() > .0005 and on:
		var f := _face(na); var free := true
		for q: Vector3 in [Vector3(0, .5, 0), f * 1.2 + Vector3(0, .5, 0), f.cross(Vector3.UP) * 1.1 + Vector3(0, .5, 0), -f.cross(Vector3.UP) * 1.1 + Vector3(0, .5, 0), f * .5 + Vector3(0, 1.6, 0)]:
			if _cray(o + q, p + q + (p - o).normalized() * .25, 3): free = false; break
		if not free:
			if absf(kr.wa) > .3: Sfx.play("rumms", -10); game.cam.shake = .3
			kr.wa *= -.3; kr.we *= -.3; na = kr.a; ne = kr.e; p = o
	kr.tv = (p - o) / dt; kr.a = na; kr.e = ne; _crane_pose(); var g: Vector3 = kr.k.position + Vector3.DOWN * 1.3; var i := 0
	for z in sats:
		z.t += dt
		match int(z.st):
			0: z.n.position = z.p + Vector3(sin(z.t * .5) * .25, sin(z.t * .7) * .35, cos(z.t * .4) * .25); z.n.rotation = Vector3(sin(z.t * .3) * .3, z.t * .35, .3); z.h.position = z.n.position
			1: z.n.position = z.n.position.lerp(g + Vector3.DOWN * .55, _turn(14, dt)); z.n.rotation = Vector3(0, kr.a, 0)
			2:   # gleitet in die Wiege und wird verladen
				z.n.position = z.n.position.lerp(wiege + Vector3.UP * (1.1 - z.k * 1.4), _turn(5, dt)); z.k += dt * .7; z.n.scale = Vector3.ONE * maxf(1.0 - maxf(z.k - .5, 0.0) * 2.0, .01)
				if z.k > 1.0: z.n.visible = false
		if on and held < 0 and z.st == 0 and (g + Vector3.UP * .5).distance_to(z.n.position) < 2.6:
			z.st = 1; held = i; z.h.visible = false; Sfx.play("greifer", 0); game.fx.burst(z.n.position, Color(.5, 1, .95)); game.combo.add("Satellit gefangen", 500, true)
			if arm_t < 0: arm_t = 0.0; game.hud.msg("%d SATELLITEN IN %d SEKUNDEN – AB IN DIE WIEGE!" % [ARM_GOAL, int(ARM_TIME)], Color(1, .85, .4))
		i += 1
	wiege_h.set_instance_shader_parameter("col", Color(.3, 1.0, .9, (.45 + .25 * sin(Time.get_ticks_msec() * .008)) if held >= 0 else .16))
	if not on: return
	if arm_t >= 0: arm_t += dt
	if held >= 0 and Vector2(g.x - wiege.x, g.z - wiege.z).length() < 3.0 and g.y < wiege.y + 6.0:
		var z := sats[held]; z.st = 2; z.k = 0.0; held = -1; geb += 1; Sfx.play("motiv", 0, .9 + geb * .08); game.fx.ring(wiege + Vector3.UP, Color(.4, 1, .9), 7.0); game.combo.add("Satellit geborgen", 900, true); game.hud.msg("GEBORGEN: %d" % geb, Color(.5, 1, .8))
		if geb > arm_best: arm_best = geb; game.extra.arm = geb; game._save()
		if geb == ARM_GOAL and arm_t < ARM_TIME: game.done("arm"); Sfx.play("crowd_3", -2); game.combo.add("Bergungsprofi", 5000, true)
	if arm_t > ARM_TIME and geb < ARM_GOAL or geb == sats.size(): game.hud.msg("SCHICHT VORBEI: %d SATELLITEN" % geb, Color(1, .8, .4)); _arm_end("neu")
func _arm_end(_t: String) -> void:
	arm_t = -1.0; geb = 0; held = -1
	for z in sats: z.st = 0; z.n.visible = true; z.n.scale = Vector3.ONE; z.n.position = z.p; z.h.visible = true

# ================================================================ Rohrpost: durch die Glasröhre um die Station, rundherum an der Wand
var td := 0.0
var tv := 0.0
var ph := 0.0
var ph_v := 0.0
var ph_ziel := 0.0
var zellen: Array[Dictionary] = []
var zell_n := 0
var post_cool := 0.0
var jump_w := false
var roehre: MeshInstance3D
func _tube() -> void:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var n := int(track.pts.size() / 2.0) - 1; var R := float(data.track.r); var S := 14
	for i in n:
		var a := track.frame(i * 2 * track.ds) if i else track.frame(.4); var b := track.frame(minf((i + 1) * 2 * track.ds, track.length - 1.5))
		for k in S:
			var w0 := TAU * k / S; var w1 := TAU * (k + 1) / S; var d0a := a.basis.x * cos(w0) + a.basis.y * sin(w0); var d1a := a.basis.x * cos(w1) + a.basis.y * sin(w1); var d0b := b.basis.x * cos(w0) + b.basis.y * sin(w0); var d1b := b.basis.x * cos(w1) + b.basis.y * sin(w1)
			for v: Array in [[a.origin, d0a], [a.origin, d1a], [b.origin, d1b], [a.origin, d0a], [b.origin, d1b], [b.origin, d0b]]: st.set_normal(v[1]); st.add_vertex(v[0] + v[1] * R)
	roehre = MeshInstance3D.new(); roehre.mesh = st.commit(); var m := ShaderMaterial.new(); m.shader = load("res://shaders/glas.gdshader"); m.set_shader_parameter("tint", Color(.45, .85, .95)); m.set_shader_parameter("dens", .05); roehre.material_override = m; roehre.sorting_offset = -2; add_child(roehre)
	for q: Array in data.zellen:
		var s := float(q[0]) * track.ds; var f := track.frame(s); var w := deg_to_rad(float(q[1])); var u := f.basis.x * sin(w) - f.basis.y * cos(w); var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 1.5; h.position = f.origin + u * .85; add_child(h); h.set_instance_shader_parameter("col", Color(.4, 1.0, .75, .9)); var k := _part("Kristall", h.position); k.position = h.position; k.scale = Vector3.ONE * .8; zellen.append({s = s, w = w, h = h, k = k, on = false})
func _post(dt: float) -> void:
	post_cool = maxf(0, post_cool - dt); var on := ride == "post"; var press: bool = sk.inp.jump_down and not jump_w; jump_w = sk.inp.jump_down
	if on and sk.st != Skater.S.RIDE: ride = ""; on = false; post_cool = 2.0
	if not on:
		if post_cool <= 0 and ride == "" and sk.active and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var c := sk.position + Vector3.UP * .9; var a := track.at(.8); var d := track.dir(.8)
			if c.distance_to(a) < 1.35 and sk.vel.dot(d) > -.5:
				td = .8; tv = maxf(sk.vel.dot(d), 5.0); ph = 0.0; ph_v = 0.0; ph_ziel = 0.0; zell_n = 0; _enter("post"); Sfx.play("rohrpost", 0); game.cam.shake = .4
				for z in zellen: z.on = false; z.h.visible = true; z.k.visible = true
		return
	sk.crouch_t = 0.0   # die Sprungtaste wirft hier nicht ab, sondern wechselt die Seite
	tv = move_toward(tv, 23.0 if not sk.has("Turbo") else 28.0, dt * 11.0); var od := td; td += tv * dt
	if press and absf(ph_ziel) < .1: ph_ziel = PI; Sfx.play("ollie", -4, 1.2)
	if absf(ph_ziel) > .01: var st := minf(absf(ph_ziel), dt * 11.0) * signf(ph_ziel); ph += st; ph_ziel -= st
	ph_v = lerpf(ph_v, sk.inp.dir.x * 3.9 - (sin(ph) * 1.1 if absf(sk.inp.dir.x) < .2 else 0.0), _turn(8, dt)); ph += ph_v * dt
	for z in zellen:
		if z.on or od > z.s or td < z.s: continue
		if absf(angle_difference(ph, z.w)) < .62: z.on = true; zell_n += 1; z.h.visible = false; z.k.visible = false; Sfx.play("ring", -2, 1.0 + zell_n * .05); game.fx.burst(z.h.position, Color(.4, 1, .8)); game.combo.add("Energiezelle", 300, true); game._bonus(100)
	if od < float(data.track.drop) * track.ds and td >= float(data.track.drop) * track.ds: game.hud.msg("SCHÖNE AUSSICHT, ODER?", Color(.7, .9, 1))
	if td > track.length - 3.2:
		var e := track.at(track.length - 2.0); var d := track.dir(track.length - 3.0); ride = ""; post_cool = 2.5; ph = 0.0; sk.alight(Vector3(e.x, .02, e.z), Vector3(d.x, 0, d.z)); sk.vel = Vector3(d.x, 0, d.z) * 10.0; Sfx.play("vorhang", -2); game.fx.dust(sk.position, 1.0)
		if zell_n >= 9: game.done("bahn"); Sfx.play("crowd_3", -3); game.combo.add("Eilzustellung", 4000, true)
		game.hud.msg("ZUGESTELLT!  %d/%d ZELLEN" % [zell_n, zellen.size()], Color(1, .85, .3))

# ================================================================ Zentrifuge
var disc: Mover
var disc_a := 0.0
var disc_v := 0.0
var disc_c := Vector3.ZERO
var zen_t := 0.0
var wurf := false
var wurf_p := Vector3.ZERO
func _zentrifuge() -> void:
	disc_c = Vector3(data.disc.c[0], data.disc.c[1], data.disc.c[2]); var f := PackedVector3Array(); var R := float(data.disc.r); Park._disc(f, R, 0.0, 40)
	for i in 16: var a := TAU * i / 16; var b := TAU * (i + 1) / 16; Park._quad(f, Vector3(cos(a), 0, sin(a)) * 1.25, Vector3(cos(b), 0, sin(b)) * 1.25, Vector3(cos(b) * .5, .66, sin(b) * .5), Vector3(cos(a) * .5, .66, sin(a) * .5), Vector3(cos(a), .8, sin(a)))
	disc = Mover.new(); disc.body = StaticBody3D.new(); disc.body.collision_layer = 4; disc.body.set_meta("surf", "metal"); disc.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sh_ := ConcavePolygonShape3D.new(); sh_.set_faces(f); cs.shape = sh_; disc.body.add_child(cs); add_child(disc.body); movers.append(disc); disc.node = _part("Zentrifuge", disc_c + Vector3(3, 1, 0)); disc.fling = 1.5; _spin(0); _spin(0)
func _spin(dt: float) -> void:
	zen_t = maxf(0, zen_t - dt); disc_v = lerpf(disc_v, 3.3 if zen_t > 0 else 1.0, _turn(1.4, dt)); disc_a += dt * disc_v; disc.set_to(Transform3D(Basis(Vector3.UP, -disc_a), disc_c))
	if sk == null or game == null: return
	var auf: bool = sk.mover >= 0 and movers[sk.mover] == disc
	if auf: wurf = true; wurf_p = sk.position
	elif wurf and sk.st == Skater.S.GROUND: 
		wurf = false
		if sk.position.distance_to(wurf_p) > 5.0: game_gap("Zentrifugenwurf")
	elif sk.st == Skater.S.BAIL: wurf = false

# ================================================================ Taster: Schwerkraft, Schleuse, Meteoriten, Zentrifuge, Sterne, Reaktor
var gset := 1.0                ## eingestellte Schwerkraft
var gset_t := 0.0
var pads: Array[Dictionary] = []
var kern_n := {}
var kern_t := 0.0
var puls := -1.0
var puls_n: MeshInstance3D
var puls_h := false
const PADC := {grav = Color(.70, .40, 1.0), schleuse = Color(1.0, .55, .2), meteor = Color(1.0, .25, .15), zentri = Color(.3, 1.0, .9), sterne = Color(.5, .7, 1.0), kern = Color(.3, .95, 1.0)}
func _pads() -> void:
	for q: Array in data.schalter: _pad(Vector3(q[0], q[1], q[2]), q[3])
	for q: Array in data.kernpads: _pad(Vector3(q[0], q[1], q[2]), "kern")
	puls_n = _part("Impuls", Vector3(0, 2, 0)); puls_n.visible = false
func _pad(p: Vector3, id: String) -> void:
	var n := _part("Taster", p + Vector3.UP); n.position = p; var c := _part("Tasterkappe", p + Vector3.UP); c.position = p; var m := (c.mesh.surface_get_material(0) as ShaderMaterial).duplicate() as ShaderMaterial; var col: Color = PADC[id]; m.set_shader_parameter("tint", col); m.set_shader_parameter("glow", Vector3(col.r, col.g, col.b) * 1.6); c.set_surface_override_material(0, m)
	var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 2.8; h.position = p + Vector3.UP * .7; add_child(h); h.set_instance_shader_parameter("col", Color(col, .35)); pads.append({id = id, p = p, n = n, c = c, h = h, in_ = false, wait = 0.0, m = m, col = col})
	if in_ring(p): for k: MeshInstance3D in [n, c, h]: k.extra_cull_margin = 30.0
func _pad_step(dt: float) -> void:
	kern_t = maxf(0, kern_t - dt); if kern_t <= 0 and not kern_n.is_empty(): kern_n.clear()
	for i in pads.size():
		var z := pads[i]; z.wait = maxf(0, z.wait - dt); var an: bool = z.wait > 0 or z.id == "kern" and kern_n.has(i); z.c.position.y = move_toward(z.c.position.y, z.p.y + (-.09 if an or z.in_ else .02), dt * 1.2); z.h.visible = not an
		var near: bool = absf(sk.position.y - z.p.y) < .9 and Vector2(sk.position.x - z.p.x, sk.position.z - z.p.z).length() < .95 and sk.active and sk.st not in [Skater.S.BAIL, Skater.S.RIDE]
		if near and not z.in_ and z.wait <= 0: _press(z, i)
		z.in_ = near
func _ereignis(id: String, name_: String) -> void:
	var got: Dictionary = game.extra.get_or_add("fx", {}); game.combo.add(name_, 400, true)
	if not got.has(id): got[id] = true; game._save(); game.hud.msg("%s!   EREIGNIS %d/6" % [name_.to_upper(), got.size()], Color(1, .8, .35))
	else: game.hud.msg("%s!" % name_.to_upper(), Color(1, .8, .35))
	if got.size() >= 6: game.done("fx")
func _press(z: Dictionary, i: int) -> void:
	Sfx.play("taster", 0)
	match z.id:
		"grav":
			z.wait = .8; gset = .40 if gset > .9 else (.14 if gset > .3 else 1.0); gset_t = 30.0 if gset < 1.0 else 0.0; Sfx.play("schwerkraft", 0, 1.0 if gset < 1.0 else .7); _ereignis("grav", "Schwerkraft %d %%" % int(gset * 100)); game.fx.ring(z.p + Vector3.UP, PADC.grav, 6.0)
			if sk.st == Skater.S.GROUND and gset < 1.0: sk._to_air(); sk.vel.y = 3.6
		"schleuse": z.wait = 12.0; saug_t = 5.5; Sfx.play("alarm", -2); Sfx.play("schleuse", 1); game.cam.shake = .6; _ereignis("schleuse", "Schleuse offen")
		"meteor": z.wait = 26.0; met_t = 20.0; met_n = 1.2; Sfx.play("alarm", 0, .85); _ereignis("meteor", "Meteoritenschauer")
		"zentri": z.wait = 12.0; zen_t = 11.0; Sfx.play("schwerkraft", -2, 1.4); _ereignis("zentri", "Zentrifuge Stufe 3")
		"sterne": z.wait = 22.0; stern_t = 21.0; Sfx.play("spieluhr", 0); _ereignis("sterne", "Sternenprojektor")
		"kern":
			if kern_n.has(i): return
			kern_n[i] = true; kern_t = 16.0; Sfx.play("ring", 0, .8 + kern_n.size() * .12); game.combo.add("Reaktorkontakt %d/4" % kern_n.size(), 200, true)
			if kern_n.size() == 4:
				kern_n.clear()
				for o in pads: if o.id == "kern": o.wait = 30.0
				puls = 0.0; puls_h = false; Sfx.play("kernimpuls", 2); game.cam.shake = 1.0; _ereignis("kern", "Kernimpuls")
			else: game.hud.msg("REAKTORKONTAKT  %d/4  ·  alle vier im Becken treffen" % kern_n.size(), Color(.5, .95, 1))
func _impuls(dt: float) -> void:
	puls_n.visible = puls >= 0.0
	if puls < 0: return
	puls += dt; var k := puls / 1.7; puls_n.position = Vector3(0, -2.4 + k * 30.0, 0); puls_n.scale = Vector3(1.0 + sin(k * PI) * 2.2, 1.0, 1.0 + sin(k * PI) * 2.2)
	if not puls_h and puls > .25:
		puls_h = true; var r := Vector2(sk.position.x, sk.position.z).length()
		if r < 16.0 and sk.position.y < 3.0 and sk.st in [Skater.S.GROUND, Skater.S.AIR, Skater.S.VERT, Skater.S.GRIND] and modul(sk.position) == "Kern":
			sk._to_air(); var a := Vector3(sk.position.x, 0, sk.position.z).normalized(); sk.vel = a * 3.0 + Vector3.UP * 25.0; sk.up = Vector3.UP; sk.fwd = Vector3(sk.fwd.x, .0001, sk.fwd.z).normalized(); game.combo.add("Vom Kern geschossen", 2500); game.hud.msg("KERNIMPULS!", Color(.5, .95, 1)); sk.ghost = .15
	if k > 1.0: puls = -1.0

# ---------- Schleuse auf: der Druck reißt alles nach draußen
var saug_t := 0.0
var saug_fx: CPUParticles3D
func _saug(dt: float) -> void:
	var was := saug_t; saug_t = maxf(0, saug_t - dt); saug_fx.emitting = saug_t > .4
	if saug_t <= 0 or was > 5.0: return
	var q: Dictionary = data.schleuse; var p := sk.position; var tor := Vector3(q.tor[0], q.tor[1], q.tor[2] + 4.0)
	if sk.st not in [Skater.S.GROUND, Skater.S.AIR] or p.x < q.a[0] or p.x > q.b[0] or p.y > q.b[1] or p.z < q.a[2] or p.z > q.b[2]: return
	var d := tor - p; d.y = 0; var l := d.length(); d = d / maxf(l, .1); var s := sk.vel.dot(d)
	if s < 17.0: sk.vel += d * minf(20.0 * dt, 17.0 - s)
	if sk.st == Skater.S.GROUND and s > -1.0: var f := Vector3(sk.fwd.x, 0, sk.fwd.z).lerp(d, _turn(3.0, dt)).normalized(); f = (f - sk.up * f.dot(sk.up)).normalized(); sk.vel = f * sk.vel.length(); sk.fwd = f; sk.switch = false
	if p.z > float(q.tor[2]) - .5 and s > 8.0: saug_t = 0.0; if sk.st == Skater.S.GROUND: sk._to_air(); sk.vel.y = 5.5; game.combo.add("Rausgeblasen", 1500, true); Sfx.play("crowd_1", -4)
	for r in putz: if r.st == 0 and r.n.position.distance_to(tor) < 40.0 and modul(r.n.position) == "Fracht": _kick(r, (tor - r.n.position).normalized() * 12.0)

# ---------- Windkanal im Maschinendeck
var blast_t := 0.0
func _blast(dt: float) -> void:
	blast_t = maxf(0, blast_t - dt); var b: Dictionary = data.blast; var p := sk.position
	if sk.st not in [Skater.S.GROUND, Skater.S.AIR] or p.x < b.a[0] or p.x > b.b[0] or p.y < b.a[1] or p.y > b.b[1] or p.z < b.a[2] or p.z > b.b[2]: return
	var d := Vector3(b.d[0], b.d[1], b.d[2]); var s := sk.vel.dot(d)
	if blast_t <= 0: Sfx.play("vent", 2, .7); game.combo.add("Windkanal", 400, true); game.hud.msg("WINDKANAL: STUFE 12!", Color(.75, .9, 1)); game.cam.shake = .4
	blast_t = 2.5
	if s < 18.0: sk.vel += d * minf(26.0 * dt, 18.0 - s)
	if sk.st == Skater.S.GROUND and s > -1.0: var f := Vector3(sk.fwd.x, 0, sk.fwd.z).lerp(d, _turn(3.0, dt)).normalized(); f = (f - sk.up * f.dot(sk.up)).normalized(); sk.vel = f * sk.vel.length() * signf(sk.vel.dot(f) + .01); sk.fwd = f; sk.switch = false

# ---------- Meteoriten: erst der rote Kreis, dann der Einschlag, danach federt der Krater
var met_t := 0.0
var met_n := 0.0
var mets: Array[Dictionary] = []
func _meteors() -> void:
	for i in 5:
		var n := _part("Meteorit", Vector3(-40, 3, 30)); n.visible = false; var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); add_child(h); h.visible = false; var t := _puffs(50, .9, 1.5, Color(1.0, .55, .2, .8), true); t.gravity = Vector3.ZERO; t.emitting = false; add_child(t); var r := MeshInstance3D.new(); var tm := TorusMesh.new(); tm.inner_radius = 2.0; tm.outer_radius = 2.35; tm.rings = 40; tm.ring_segments = 6; var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.albedo_color = Color(3.0, .3, .12); tm.material = m; r.mesh = tm; r.scale.y = .12; r.visible = false; add_child(r); mets.append({n = n, h = h, f = t, r = r, st = 0, t = 0.0, p = Vector3.ZERO, cool = 0.0})
func _met_step(dt: float) -> void:
	met_t = maxf(0, met_t - dt); met_n -= dt
	if met_t > 1.0 and met_n < 0:
		met_n = .85
		for m in mets:
			if m.st != 0: continue
			var P0: Array = data.meteor; var best: Array = P0.pick_random(); var bd := 1e9
			for q: Array in P0:   # meist in der Nähe des Skaters, nie genau auf ihn
				var d := Vector3(q[0], q[1], q[2]).distance_to(sk.position) + randf() * 40.0
				if d < bd and mets.all(func(o: Dictionary) -> bool: return o.st == 0 or o.p.distance_to(Vector3(q[0], q[1], q[2])) > 4.0): bd = d; best = q
			m.p = Vector3(best[0], best[1], best[2]); m.st = 1; m.t = 0.0; m.r.position = m.p + Vector3.UP * .06; m.r.visible = true; m.n.scale = Vector3.ONE * .9; break
	for m in mets:
		if m.st == 0: continue
		m.t += dt; m.cool = maxf(0, m.cool - dt); var n: MeshInstance3D = m.n; var von := Vector3(-34, 62, 26)
		if m.st == 1:
			var k: float = clampf((m.t - .7) / 1.1, 0, 1); n.visible = k > 0; n.position = m.p + von * (1.0 - k) + Vector3.UP * .5; n.rotation += Vector3(3, 2, 1) * dt; m.h.visible = k > 0; m.h.position = n.position; m.h.scale = Vector3.ONE * 5.0; m.h.set_instance_shader_parameter("col", Color(1.0, .5, .2, .8)); m.f.position = n.position; m.f.emitting = k > 0; m.r.scale = Vector3(1.6 - .6 * k, .12, 1.6 - .6 * k)
			if k >= 1.0:
				m.st = 2; m.t = 0.0; m.f.emitting = false; var d := sk.position.distance_to(m.p); Sfx.play("einschlag", clampf(2.0 - d * .35, -26, 2), randf_range(.85, 1.1)); game.fx.dust(m.p, 1.6); game.fx.ring(m.p + Vector3.UP * .4, Color(1, .6, .25), 8.0); game.cam.shake = maxf(game.cam.shake, clampf(1.3 - d * .05, 0, 1)); n.position = m.p + Vector3.DOWN * .35
				if d < 2.3 and sk.st in [Skater.S.GROUND, Skater.S.AIR, Skater.S.GRIND]: sk.vel = (sk.position - m.p).normalized() * 7.0 + Vector3.UP * 5.0; sk.bail("hinten"); game.hud.msg("DIREKTER TREFFER. SORRY.", Color(1, .4, .3))
		else:
			m.h.scale = Vector3.ONE * (5.0 - m.t * .3); m.h.set_instance_shader_parameter("col", Color(1.0, .45, .15, .55 * clampf(1.4 - m.t * .15, 0, 1)))
			if m.cool <= 0 and sk.position.distance_to(m.p) < 2.1 and sk.st in [Skater.S.GROUND, Skater.S.AIR] and m.t > .3: m.cool = 1.2; sk._to_air(); sk.vel.y = 10.0; sk.position.y += .1; game.combo.add("Kraterhüpfer", 600, true); Sfx.play("vent", -2, 1.3)
			if m.t > 9.0: n.position.y -= dt * .5; m.r.visible = false
			if m.t > 11.0: m.st = 0; n.visible = false; m.h.visible = false

# ---------- Sternenprojektor in der Promenade
var stern_t := 0.0
var sterne: MultiMesh
var sterne_mi: MultiMeshInstance3D
func _stern_step(dt: float, t: float) -> void:
	stern_t = maxf(0, stern_t - dt); sterne_mi.visible = stern_t > 0
	if stern_t <= 0: return
	var k := smoothstep(0, 1.5, stern_t) * smoothstep(21.0, 19.0, stern_t)
	for i in sterne.instance_count:
		var a := t * .35 + i * 2.39996; var y := 1.0 - 2.0 * (i + .5) / sterne.instance_count; var r := sqrt(1.0 - y * y); sterne.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * (.35 + .25 * sin(t * 3.0 + i)) * k), Vector3(clampf(cos(a) * r * 19.0, -17.4, 17.4), clampf(5.0 + y * 10.0, .3, 13.6), 37.0 + clampf(sin(a) * r * 18.0, -16.0, 16.6))))

# ================================================================ Putzroboter, Glibber, Jetpack, Wohnräder
var putz: Array[Dictionary] = []
var pap_n := 0
func _robots() -> void:
	for q: Array in data.putzis:
		var p := Vector3(q[0], q[1], q[2]); var n := _part("Putzi", p + Vector3.UP * .6); putz.append({n = n, home = p, r = float(q[3]), a = randf() * TAU, st = 0, t = 0.0, v = Vector3.ZERO, w = Vector3.ZERO})
		if in_ring(p): n.extra_cull_margin = 30.0
func _putz_home(p: Dictionary) -> void: p.st = 0; p.t = 0.0; p.n.visible = true; p.n.scale = Vector3.ONE; p.n.position = p.home + Vector3(cos(p.a) * p.r, 0, sin(p.a) * p.r); p.n.basis = Basis(Vector3.UP, -p.a)
func _kick(p: Dictionary, v: Vector3) -> void: p.st = 1; p.t = 0.0; p.v = Vector3(v.x * randf_range(.7, 1.15) + randf_range(-2, 2), randf_range(3.0, 5.0) + v.length() * .12, v.z * randf_range(.7, 1.15) + randf_range(-2, 2)); p.w = Vector3(randf_range(-9, 9), randf_range(-5, 5), randf_range(-9, 9))
func _robot_step(dt: float) -> void:
	var b := sk.position; var v := sk.vel
	for p in putz:
		var n: Node3D = p.n
		if p.st == 0:
			p.a += dt * 1.1 / p.r; n.position = p.home + Vector3(cos(p.a) * p.r, sin(p.a * 7.0) * .01 + (.35 + .2 * sin(p.a * 3.0) if gset < .9 else 0.0), sin(p.a) * p.r); n.basis = Basis(Vector3.UP, -p.a) * Basis(Vector3.BACK, .25 if gset < .9 else 0.0)
			if absf(b.y - n.position.y) < 1.4 and v.length() > 1.5 and Vector2(b.x - n.position.x, b.z - n.position.z).length() < .85 and sk.st != Skater.S.RIDE:
				_kick(p, v); pap_n += 1; Sfx.play("putzi", 0, randf_range(.9, 1.2)); game.combo.add("Putzi", 150, true); if pap_n == 12: game.done("pappen")
				if pap_n < 12: game.hud.msg("PUTZROBOTER %d/12" % pap_n, Color(.8, .92, 1))
		else:
			p.t += dt; p.v.y -= 15.0 * dt * maxf(grav(n.position), .3); var st: Vector3 = p.v * dt; var h := _cray(n.position + Vector3.UP * .2, n.position + Vector3.UP * .2 + st + st.normalized() * .35, 1)
			if h: p.v = p.v.bounce(h.normal) * .5; p.w *= .6; st = Vector3.ZERO
			n.position += st
			if p.v.length() > 1.0: n.basis = (Basis(p.w.normalized(), p.w.length() * dt) * n.basis).orthonormalized()
			if p.t > 24.0 and b.distance_squared_to(p.home) > 200.0: _putz_home(p)
var glib: Array[Dictionary] = []
func _aliens() -> void:
	for q: Array in data.tanks:
		var c := Vector3(q[0], q[1], q[2]); var n := _part("Glibber", c + Vector3(-2, 2, 0)); var g := MeshInstance3D.new(); var cm := CylinderMesh.new(); cm.top_radius = q[3]; cm.bottom_radius = q[3]; cm.height = float(q[4]) - .9; cm.radial_segments = 20; cm.cap_top = false; cm.cap_bottom = false; var m := ShaderMaterial.new(); m.shader = load("res://shaders/vorhang.gdshader"); m.set_shader_parameter("ton", Color(.25, 1.0, .75)); m.set_shader_parameter("dicht", .26); m.set_shader_parameter("mass", Vector2(5, 2.5)); cm.material = m; g.mesh = cm; g.position = c + Vector3.UP * (.5 + cm.height * .5); add_child(g); glib.append({n = n, c = c + Vector3.UP * 1.75, t = randf() * 9.0, g = g})
func _alien_step(dt: float, cp: Vector3) -> void:
	for g in glib:
		var nah: bool = cp.distance_squared_to(g.c) < 1600.0 and modul(cp) in ["Labor", "Kern"]; g.n.visible = nah; g.g.visible = nah
		if not nah: continue
		g.t += dt; g.n.position = g.c + Vector3(sin(g.t * .6) * .12, sin(g.t * .9) * .32, cos(g.t * .5) * .12); var d: Vector3 = sk.position - g.n.position; g.n.rotation = Vector3(sin(g.t * .7) * .12, lerp_angle(g.n.rotation.y, atan2(-d.x, -d.z), _turn(3, dt)), sin(g.t * 1.1) * .1); g.n.scale = Vector3(1.0 + .05 * sin(g.t * 3.1), 1.0 - .06 * sin(g.t * 3.1), 1.0 + .05 * sin(g.t * 3.1)) * 1.15
var jets: Array[Dictionary] = []
var jet_t := 0.0
var jet_f := 1.0
var jet_an := false
var jet_press := false
var jet_n: MeshInstance3D
var jet_fx: CPUParticles3D
func _jets() -> void:
	for q: Array in data.jet: var p := Vector3(q[0], q[1], q[2]); var s := _part("Jetstand", p + Vector3.UP); s.position = p; var j := _part("Jetpack", p + Vector3.UP); j.position = p + Vector3(0, .95, .05); j.scale = Vector3.ONE * 1.25; var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 3.0; h.position = j.position; add_child(h); h.set_instance_shader_parameter("col", Color(.4, 1.0, .9, .35)); jets.append({p = p, j = j, h = h, wait = 0.0})
	jet_n = _part("Jetpack", Vector3(16, 2, 9)); jet_n.visible = false; jet_fx = _puffs(40, .45, .5, Color(.4, .95, 1.0, .7), true); jet_fx.gravity = Vector3.ZERO; jet_fx.spread = 9; jet_fx.direction = Vector3.DOWN; jet_fx.initial_velocity_min = 4.0; jet_fx.initial_velocity_max = 7.0; jet_fx.emitting = false; add_child(jet_fx)
func _jet_step(dt: float) -> void:
	_helm_step(dt)
	for j in jets:
		j.wait = maxf(0, j.wait - dt); j.j.visible = j.wait <= 0; j.h.visible = j.wait <= 0
		if j.wait <= 0 and sk.active and sk.st in [Skater.S.GROUND, Skater.S.AIR] and sk.position.distance_to(j.p) < 1.6: j.wait = 45.0; jet_t = 40.0; jet_f = 1.0; Sfx.play("token" if false else "goal", -4, 1.2); game.hud.msg("JETPACK!  In der Luft Sprung halten = Schub", Color(.5, 1, .9)); game.combo.add("Jetpack", 300, true)
	jet_t = maxf(0, jet_t - dt); var an := false
	if sk.st == Skater.S.AIR and jet_t > 0:
		if not sk.inp.jump_down: jet_press = true
		if jet_press and sk.inp.jump_down and jet_f > 0 and sk.ghost <= 0:
			an = true; jet_f -= dt / 1.7; var g := grav(sk.position); sk.vel.y = minf(sk.vel.y + (9.0 + 15.0 * g) * dt, 7.5); var h := Vector3(sk.fwd.x, 0, sk.fwd.z).normalized() * 3.0 * dt; if Vector2(sk.vel.x, sk.vel.z).length() < 13.0: sk.vel += h
			if sk.position.y > lid_y(sk.position): sk.vel.y = minf(sk.vel.y, 0.0)
	else:
		jet_press = false
		if sk.st == Skater.S.GROUND: jet_f = minf(jet_f + dt * 1.3, 1.0)
	if an and not jet_an: Sfx.play("vent", -4, 1.5)
	jet_an = an; jet_fx.emitting = an; jet_n.visible = jet_t > 0 and sk.st not in [Skater.S.BAIL, Skater.S.RIDE]
	if jet_n.visible:
		if Engine.get_physics_frames() % 15 == 0: _lit(jet_n, sk.position + Vector3.UP); jet_n.set_instance_shader_parameter("isun", 1.0 if outside(sk.position) > .6 else 0.0)
		var rig: Rig = game.rig; var sp := rig.jet_punkt(); jet_fx.position = sp * Vector3(0, -.3, 0); jet_fx.direction = -sp.basis.y
# ---- Glashelm: klappt draußen zu, innen auf
var helm: Node3D
var helm_k := 0.0
func _helm() -> void:
	helm = Node3D.new(); add_child(helm); var k := MeshInstance3D.new(); var sm := SphereMesh.new(); sm.radius = .205; sm.height = .41; sm.radial_segments = 32; sm.rings = 16; k.mesh = sm; var m := ShaderMaterial.new(); m.shader = load("res://shaders/helm.gdshader"); m.render_priority = 2; k.material_override = m; k.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; helm.add_child(k)
	var r := MeshInstance3D.new(); var t := TorusMesh.new(); t.inner_radius = .125; t.outer_radius = .175; t.rings = 28; t.ring_segments = 10; r.mesh = t; r.position = Vector3(0, -.155, -.01); var rm := StandardMaterial3D.new(); rm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; rm.albedo_color = Color(.62, .24, .05); r.material_override = rm; r.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; helm.add_child(r)
func _helm_step(dt: float) -> void:
	if not helm.get_parent() is BoneAttachment3D: game.rig.anhaengen(helm, "head", Vector3(0, .10, .015)); helm_s = helm.scale; game.rig.anhaengen(jet_n, "spine_03", Vector3(0, -.02, -.17))
	var an: bool = outside(sk.position) > .9 and game.mode != "title"; var v := helm_k; helm_k = move_toward(helm_k, 1.0 if an else 0.0, dt * 5.0); helm.visible = helm_k > .01
	if an and v == 0.0 and helm_k > 0.0: Sfx.play("vent", -12, 2.2)
	if helm.visible: helm.scale = helm_s * helm_k * (1.0 + .35 * sin(helm_k * PI))
var helm_s := Vector3.ONE
func _notification(w: int) -> void:   # Level wird gewechselt: Anbauten an der Figur mit abräumen
	if w == NOTIFICATION_PREDELETE or w == NOTIFICATION_EXIT_TREE:
		for n: Variant in [helm, jet_n]: if is_instance_valid(n) and n.get_parent() is BoneAttachment3D and not n.get_parent().is_queued_for_deletion(): n.get_parent().queue_free()

var raeder: Array[MeshInstance3D] = []
func _wheels() -> void:
	_helm()
	for q: Array in data.raeder: var p := Vector3(q[0], q[1], q[2]); var n := _part("Wohnrad", Vector3(0, 30, q[2] * .6)); n.position = p; n.set_instance_shader_parameter("isun", 1.0); raeder.append(n)

# ================================================================ Kleinkram: Gebläse, Sterne, Markierungen
var fans: Array[MeshInstance3D] = []
var marks: Array[MeshInstance3D] = []
var last_p := Vector3.ZERO
var gong_t := 18.0
const DURCHSAGE := ["Bitte die Schwerkraft nach Gebrauch wieder einschalten", "Wer hat die Schraube 4711 gesehen? Sie war gestern noch fest", "In der Mensa gibt es heute Tube. Wie gestern. Wie morgen", "Glibber Nummer drei hat wieder gezwinkert. Bitte nicht zurückzwinkern", "Der Reaktor summt in B-Dur. Alles in Ordnung", "Skaten in der Rohrpost ist nur als Paket erlaubt", "Im Wohnring bitte rechts rollen. Oder links. Es ist ein Ring", "Verloren: ein Schraubenschlüssel. Gefunden: ein sehr kleines Loch", "Nächster Sonnenaufgang in 45 Minuten. Danach alle 90", "Putzi 7 bittet um etwas mehr Respekt"]
func _extras() -> void:
	for q: Array in data.fans: var n := _part("Fan", Vector3(q[0], q[1], q[2])); n.position = Vector3(q[0], q[1], q[2]); n.rotation.y = PI / 2; fans.append(n)
	var l := []
	for i in 150: l.append([Vector3(0, 5, 37), [Color(1, .9, .6, .9), Color(.5, .8, 1, .9), Color(1, .55, .75, .9)][i % 3], 1.0])
	sterne = _halos(l, 1.2); sterne_mi = get_child(get_child_count() - 1); sterne_mi.visible = false; sterne_mi.custom_aabb = AABB(Vector3(-20, 0, 18), Vector3(40, 16, 40))
	for i in 3: marks.append(_part("Pfeil", Vector3(30, 3, 0))); marks[i].rotation.x = PI
	saug_fx = _puffs(70, 1.1, .7, Color(.8, .9, 1.0, .35)); saug_fx.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; saug_fx.emission_box_extents = Vector3(12, 2, 8); saug_fx.position = Vector3(-34, 2.5, 6); saug_fx.direction = Vector3(.1, 0, 1); saug_fx.spread = 8; saug_fx.gravity = Vector3.ZERO; saug_fx.initial_velocity_min = 9.0; saug_fx.initial_velocity_max = 15.0; saug_fx.emitting = false; add_child(saug_fx)

# ================================================================ Bordcomputer über dem Kernbecken
var board: SubViewport
var rows: Array = []
var t_row := 0.0
var t_off := 0
const PLAN := [["08:00", "SONNENAUFGANG", "FENSTER", "1 VON 16"], ["08:45", "SONNENUNTERGANG", "FENSTER", "SCHON WIEDER"], ["09:30", "TUBE ZUM FRÜHSTÜCK", "MENSA", "GESCHMACK: JA"], ["10:15", "SCHRAUBE SUCHEN", "ÜBERALL", "DRINGEND"], ["11:00", "GLIBBER FÜTTERN", "LABOR", "NICHT!"], ["12:20", "KERN STREICHELN", "REAKTOR", "VERBOTEN"], ["13:00", "RUNDE DREHEN", "WOHNRING", "125 METER"], ["14:42", "SATELLIT FANGEN", "HANGARDACH", "GREIFARM"], ["15:30", "FENSTER PUTZEN", "AUSSEN", "MIT HELM"], ["16:10", "SKATEN", "HIER", "DU BIST DRAN"]]
func _tafel() -> void:
	var W := 1040; var H := 400; board = SubViewport.new(); board.size = Vector2i(W, H); board.disable_3d = true; board.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(board); var bg := ColorRect.new(); bg.color = Color(.012, .014, .02); bg.size = Vector2(W, H); board.add_child(bg); var fa: Font = load("res://assets/fonts/Anton.ttf"); var fb: Font = load("res://assets/fonts/BarlowB.ttf")
	var add := func(p: Vector2, s: int, f: Font, c: Color) -> Label: var l := Label.new(); l.position = p; l.add_theme_font_override("font", f); l.add_theme_font_size_override("font_size", s); l.add_theme_color_override("font_color", c); board.add_child(l); return l
	add.call(Vector2(24, 4), 46, fa, Color(1, .80, .15)).text = "BORDPLAN"; add.call(Vector2(620, 14), 30, fb, Color(.7, .75, .8)).text = "ORT"; rows.append([add.call(Vector2(720, 8), 40, fa, Color(.5, 1, .6))])
	for i in 7:
		var y := 70.0 + i * 46.0; var st := ColorRect.new(); st.color = Color(.04, .06, .075) if i % 2 == 0 else Color(.025, .028, .036); st.position = Vector2(12, y); st.size = Vector2(W - 24, 43); board.add_child(st)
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
func game_gap(n: String) -> void:
	for i in data.gaps.size(): if data.gaps[i].name == n: game.gap_done(i)
func _physics_process(dt: float) -> void:
	if sk != null and game != null: _portal_step(dt)
	super._physics_process(dt); c_cool = maxf(0, c_cool - dt); rumms_t = maxf(0, rumms_t - dt); _spin(dt)
	if sk == null or game == null: return
	gset_t = maxf(0, gset_t - dt)
	if gset_t <= 0 and gset < 1.0: gset = 1.0; Sfx.play("schwerkraft", -3, .6); game.hud.msg("SCHWERKRAFT WIEDER NORMAL", Color(.8, .85, 1))
	_fly(dt); _race(dt); _swing(dt); _post(dt); _pad_step(dt); _impuls(dt); _saug(dt); _blast(dt); _met_step(dt); _robot_step(dt); _runde(dt); _special()
	last_p = sk.position
var scan_t := 0.0
func _special() -> void:
	# Ganzkörperscan: durch den stehenden Ring im Labor
	var p := sk.position + Vector3.UP * .9; var q := last_p + Vector3.UP * .9
	if (p.z + 24.6) * (q.z + 24.6) < 0 and p.distance_to(q) < 2.0 and Vector2(p.x + 1.0, p.y - 2.45).length() < 2.3: Sfx.play("ring", -2, 1.4); if sk.st == Skater.S.AIR: game_gap("Ganzkörperscan"); game.hud.msg(["SCAN: 206 KNOCHEN, 3 DAVON SCHIEF", "SCAN: 71 % KOFFEIN", "SCAN: MUT GEFUNDEN"].pick_random(), Color(.4, 1, .9))
	if insel == 0 and sk.st in [Skater.S.GROUND, Skater.S.VERT, Skater.S.GRIND] and Vector2(sk.position.x, sk.position.z).length() > 13.9 and modul(sk.position) == "Kern" and sk.position.y < 1.0: insel = 1
	elif insel == 1:
		if sk.st == Skater.S.GROUND and sk.position.y < -.4 or sk.st == Skater.S.BAIL: insel = 0
		elif sk.st == Skater.S.GROUND and Vector2(sk.position.x, sk.position.z).length() < 6.1 and absf(sk.position.y) < .3: insel = 0; game_gap("Sprung auf die Kerninsel")
var insel := 0

func _process(dt: float) -> void:
	super._process(dt); var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO; var t := Time.get_ticks_msec() * .001; var ring := in_ring(cp)
	if sk and game: _alien_step(dt, cp); _jet_step(dt); _stern_step(dt, t)
	RenderingServer.global_shader_parameter_set("ringw", Vector4(ring_x0(), FR, RR, 1.0 if ring else 0.0)); if himmel: himmel.set_shader_parameter("roll", ring_x0() / RR if ring else 0.0)
	for f in fans: f.rotate_object_local(Vector3.BACK, dt * 17.0)
	for i in raeder.size(): raeder[i].rotate_object_local(Vector3.BACK, dt * .06 * (1 if i else -1)); raeder[i].visible = not ring
	for i in 3:
		var at: Vector3 = [sh.p + Vector3.UP * 3.2, kr.k.position + Vector3.UP * 3.0, track.at(.8) + Vector3.UP * 2.6][i]; marks[i].visible = ride == "" and not ring and (sh.idle > 20.0 if i == 0 else true) and cp.distance_squared_to(at) < 3600.0 and (outside(cp) > .4 or i != 1); marks[i].position = at + Vector3.UP * absf(sin(t * 3.0)) * .5; marks[i].rotation.y = t * 1.5
	c_lit -= dt
	if c_lit < 0:
		c_lit = .15
		if sh.v > .1: _lit(sh.n, sh.p + Vector3.UP * 1.4); _suns(sh.n, sh.p + Vector3.UP * 2.2)
		if ride == "arm" or kr.tv.length() > .1: for n: MeshInstance3D in [kr.m, kr.k]: _lit(n, kr.k.position + Vector3.UP); _suns(n, kr.k.position + Vector3.UP * 2.0)
		if jet_n.visible: _lit(jet_n, jet_n.position); _suns(jet_n, jet_n.position + Vector3.UP)
		for p in putz: if p.n.position.distance_squared_to(cp) < 900.0: _lit(p.n, p.n.position + Vector3.UP * .5); _suns(p.n, p.n.position + Vector3.UP * .5)
		for m in mets: if m.n.visible: _lit(m.n, m.n.position + Vector3.UP); m.n.set_instance_shader_parameter("isun", 1.0)
	t_row -= dt
	if t_row < 0: t_row = 1.5; t_off = int(t / 6.0) % PLAN.size(); if cp.distance_to(Vector3(9, 11, -20)) < 48.0 and modul(cp) == "Kern": _tafel_text()
	var live: bool = game != null and game.mode in ["run", "free"]; gong_t -= dt
	if gong_t < 0 and live: gong_t = randf_range(38, 65); Sfx.play("gong", -8); game.hud.msg(DURCHSAGE.pick_random(), Color(.8, .92, 1))
	_sicht(cp, ring)
## Mitte der Ringbiegung: die Stelle des Skaters, im Titelbild und in Tests die der Kamera
func ring_x0() -> float:
	if sk and game and game.mode in ["run", "free", "pause"] and in_ring(sk.position): return sk.vis()[0].x
	var c := get_viewport().get_camera_3d(); return c.global_position.x if c else 0.0
func ring_kamera(c: Camera3D) -> void:   # Kamera auf denselben Kreis legen, auf den die Grafik gebogen wird
	if not in_ring(c.position): return
	var x0 := ring_x0(); var a := (c.position.x - x0) / RR; var r := RR - (c.position.y - FR); c.transform = Transform3D(Basis(Vector3.BACK, a) * c.basis, Vector3(x0 + sin(a) * r, FR + RR - cos(a) * r, c.position.z))
func _sicht(cp: Vector3, ring: bool) -> void:
	var deep := in_cellar(cp); var m := modul(cp); var aus := m == "" and not deep and not ring
	for z: String in zones:
		var on := true
		match z:
			"Ring": on = ring
			"Keller": on = deep or not ring and (m == "Labor" and cp.x < 4.0 or aus and cp.x > 18.0 and cp.z < 0.0 and cp.y < 20.0)
			"Labor": on = m in ["Labor", "Kern"] or deep and cp.x < 6.0
			"Fracht": on = m in ["Fracht", "Kern"] or aus and cp.x < -8.0 and cp.z > 12.0 and cp.y < 26.0
			"Hangar": on = m in ["Hangar", "Kern"] or aus and cp.x > 44.0
			"Prom": on = m in ["Prom", "Kern"] or in_kuppel(cp) or aus and absf(cp.x) > 17.0 and cp.z > 14.0 and cp.y < 20.0
			"Kern": on = not ring and not deep
			_: on = not ring and (not deep or z == "Feld" and cp.x > 14.0)
		for k: MeshInstance3D in zones[z]: k.visible = on
	for n: String in pzones:
		var k: MeshInstance3D = pzones[n]; var on := not ring and not deep
		if n.begins_with("PropsRing"): on = ring
		elif n.begins_with("PropsKeller"): on = deep
		elif n.begins_with("PropsLabor"): on = m == "Labor" or m == "Kern" and cp.z < 4.0
		elif n.begins_with("PropsFracht"): on = m == "Fracht" or m == "Kern" and cp.x < 4.0 or aus and cp.z > 14.0 and cp.x < -14.0 and cp.y < 14.0
		elif n.begins_with("PropsHangar"): on = m == "Hangar" or m == "Kern" and cp.x > -4.0 or aus and cp.x > 50.0 and cp.y < 14.0
		elif n.begins_with("PropsProm"): on = m == "Prom" or m == "Kern" and cp.z > -4.0
		elif n.begins_with("PropsKuppel"): on = on and (in_kuppel(cp) or cp.y > 6.0)
		k.visible = on
	glaeser[0].visible = not ring and not deep; glaeser[1].visible = ring; feld.visible = aus or m == "Hangar"; roehre.visible = not ring and not deep
	for v in vor_ring: v.visible = ring
	for v in vor_innen: v.visible = not ring and not deep
func _suns(m: MeshInstance3D, p: Vector3) -> void: m.set_instance_shader_parameter("isun", (1.0 if outside(p) > .4 else .35) if _cray(p, p + sun_dir() * 60.0, 1).is_empty() else 0.0)

const SEILE := {"Hangar-Rohr": ["Hangar-Rohr komplett", 6.5], "Endlosschiene": ["Endlosschiene", 45.0], "Rohrpost-Rücken": ["Rohrpost-Ritt", 20.0]}
var g_rail: Rail
var g_a := 0.0
var g_ok := false
func check(g: Node) -> void:
	if race_best <= 0 and g.extra.has("race"): race_best = float(g.extra.race)
	if arm_best <= 0 and g.extra.has("arm"): arm_best = int(g.extra.arm)
	if run_best <= 0 and g.extra.has("runde"): run_best = float(g.extra.runde)
	if sk.st == Skater.S.GRIND:
		if sk.rail != g_rail: g_rail = sk.rail; g_a = 0.0; g_ok = false
		g_a += absf(sk.rail_v) * (get_physics_process_delta_time() if Engine.is_in_physics_frame() else get_process_delta_time())
		if not g_ok and SEILE.has(g_rail.name) and g_a > float(SEILE[g_rail.name][1]): g_ok = true; game_gap(SEILE[g_rail.name][0])
	else: g_rail = null

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0; var ein: float = 1.0 if outside(c) > .4 else .45; var dun := outside(c) > .9
	Sfx.loop("triebwerk", (.85 if ride == "shuttle" else (.25 * ein if sh.v > 1.0 else 0.0)) * q, .75 + sh.v * .022)
	Sfx.loop("kran", clampf(absf(kr.wa) * .7 + absf(kr.we), 0, .8) * q * clampf(1.2 - c.distance_to(kr.k.position) / 40.0, 0, 1), .85 + absf(kr.wa) * .3)
	var e := clampf(1.0 - Vector2(c.x, c.z).length() / 26.0, 0, 1) if modul(c) == "Kern" else 0.0; Sfx.loop("kern", (.25 + e * .55) * q if e > 0 else 0.0, 1.0 + (.5 if puls >= 0 else 0.0))
	Sfx.loop("rohr", .9 * q if ride == "post" else 0.0, .7 + tv * .018)
	e = clampf(1.0 - c.distance_to(Vector3(53, -6, -20)) / 34.0, 0, 1) if in_cellar(c) else 0.0; Sfx.loop("windmaschine", clampf(e * e * .8 + (.35 if blast_t > 1.5 else 0.0) + (.9 if saug_t > .3 and modul(c) == "Fracht" else 0.0), 0, 1) * q)
	e = clampf(1.0 - c.distance_to(disc_c) / 24.0, 0, 1) if modul(c) == "Labor" else 0.0; Sfx.loop("zentrifuge", e * .6 * q, .6 + disc_v * .28)
	Sfx.loop("jet", .8 * q if jet_an else 0.0, 1.2)
	Sfx.loop("wind", clampf((sk.vel.length() - 6.0) / 20.0, 0, 1) * .5 * q if sk.st == Skater.S.AIR and sk.vel.y < -9.0 and not dun else 0.0)
