class_name Mall
extends Level
## Level 3: Einkaufszentrum „Miramar“ bei Nacht – Rolltreppen, Einkaufswagen-Rennen, Schaufenster, Bowling, Wischroboter.

const P := "res://assets/mall/"
## Material: [Relief, Rauheit, Schmutz]
const TEX2 := {"terrazzo": [.7, .75, .25], "karo": [.7, .75, .22], "karo2": [.7, .75, .22], "schach": [.7, .75, .22], "schwarz": [.8, .8, .15], "rosaf": [.8, .8, .2], "weissf": [.8, .8, .2], "teppich": [1, 1, .2], "kinot": [1, 1, .2], "rosa": [.9, .9, .25], "mint": [.9, .9, .25], "creme": [.9, .9, .25], "nacht": [.9, .9, .2], "petrol": [.9, .9, .2], "weiss": [.9, .9, .25], "decke": [1, 1, .2], "messing": [.6, .8, .15], "stahl": [.6, .8, .15], "pink": [.6, .8, .15], "blau": [.6, .8, .15], "gelb": [.6, .8, .15], "gruen": [.6, .8, .15], "rot": [.6, .8, .15], "baelle": [1, .7, .1], "garage": [1, .85, .35], "parkett": [.8, .7, .2], "bahn": [.5, .55, .12], "kletter": [1, 1, .2], "gitter": [1, .8, .3], "rollo": [1, .8, .3], "marmor": [.8, .7, .25], "noppen": [1, .7, .3], "gummi": [.8, 1, .3]}
const TINT2 := {"garage": Vector3(1.25, 1.25, 1.25), "kletter": Vector3(1.25, 1.2, 1.15), "gitter": Vector3(.75, .85, 1), "rollo": Vector3(.95, 1, 1.05), "noppen": Vector3(1.3, 1.35, 1.4), "marmor": Vector3(1.05, 1, .98), "bahn": Vector3(1.25, 1.08, .88), "parkett": Vector3(1.1, 1, .9), "pool": Vector3(1.1, 1.2, 1.25), "teppich": Vector3(1.6, 1.6, 1.6), "kinot": Vector3(1.5, 1.4, 1.4)}
const NEON := {"w": Vector3(2.7, 3.0, 3.2), "p": Vector3(3.2, .65, 1.8), "c": Vector3(.45, 2.7, 3.2), "y": Vector3(3.2, 2.3, .65), "v": Vector3(1.7, .65, 3.2), "g": Vector3(.8, 3.0, 1.3), "r": Vector3(3.2, .5, .4), "b": Vector3(.6, 1.3, 3.2), "o": Vector3(3.2, 1.4, .4)}
## Polierte Böden und Lacke: Rauheitsfaktor (kleiner = spiegelnder)
const GLOSS := {"terrazzo": .5, "karo": .42, "karo2": .42, "schach": .42, "schwarz": .4, "rosaf": .5, "weissf": .5, "parkett": .5, "bahn": .35, "stahl": .6, "messing": .6, "pink": .6, "blau": .6, "gelb": .6, "gruen": .6, "rot": .6}
const WIN_GOAL := 10
const BOT_GOAL := 8

var menv: Environment
func title() -> String: return "Miramar"
func over_word() -> String: return "LADENSCHLUSS"
func subtitle() -> String: return "Die verlassene Mall: sechs Ebenen, ein Einkaufswagen"
func word() -> String: return "KAUFEN"
func floors() -> Dictionary: return {ug = "TIEFGARAGE", eg = "ERDGESCHOSS", og1 = "GALERIE 1", og2 = "GALERIE 2", technik = "TECHNIKGESCHOSS", dach = "PARKDACH"}
func short_floors() -> Array: return ["Garage", "EG", "1. OG", "2. OG", "Technik", "Dach"]
func album() -> Array: return [["vhs", "Videokassetten"], ["ente", "Goldenten"], ["becher", "Slush-Becher"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Neonregen", "mall_1"], ["Ladenschluss", "mall_2"], ["Wagen 13", "mall_3"], ["Glasdach", "mall_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 50.000 Punkte", sc = 50000}, {id = "s2", text = "Pro-Score: 200.000 Punkte", sc = 200000}, {id = "s3", text = "Sick Score: 500.000 Punkte", sc = 500000},
		{id = "letters", text = "K-A-U-F-E-N: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 6 Ebenen in einem Run"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "race", text = "Einkaufswagen: Dach bis Garage unter 70 s"}, {id = "strike", text = "Bowling: Räume alle 10 Kegel einer Bahn ab"}, {id = "robots", text = "Schubse 8 Wischroboter um"}, {id = "windows", text = "Zerschlage 10 Schaufenster"},
		{id = "ring", text = "Grinde einmal ganz um den Neonring"}, {id = "dive", text = "Vom Dach in den Brunnen"}, {id = "vhs", text = "Finde alle 8 Videokassetten", kind = "vhs"}, {id = "enten", text = "Finde alle 6 Goldenten", kind = "ente"},
		{id = "becher", text = "Finde alle 18 Slush-Becher", kind = "becher"}, {id = "secrets", text = "Entdecke alle 10 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle 28 Gaps", kind = "gap"}]
func gap_goals() -> Dictionary: return {"Vom Dach in den Brunnen": "dive"}
func sun_dir() -> Vector3: return Vector3(-.72, .68, .15).normalized()

func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 2.0); g.call("sun_dir", sun_dir()); g.call("sun_col", Vector3(.46, .60, .80)); g.call("gate_glow", 0.0)
	for k: Array in [["hall", "halle"], ["yard", "dach"], ["cellar", "garage"], ["roof", "oben"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; var s := sun_dir(); m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", .6 - (atan2(s.z, s.x) / TAU + .5)); m.set_shader_parameter("gain", 1.25); m.set_shader_parameter("lift", 0.0); e.fog_light_energy = .35; menv = e

func in_cellar(p: Vector3) -> bool: return p.y < -1.2 and p.x < 46.3
func in_tower(p: Vector3) -> bool: return p.x > 46.3
func outside(_p: Vector3) -> float: return 0.0
const ST := 7.5                ## Geschosshöhe
func on_roof(p: Vector3) -> bool: return p.y > ST * 4 - .4
func probe_at(p: Vector3) -> Vector3: return p
func floor_of(p: Vector3) -> String:
	if p.y < -1.2: return "ug"
	if p.y < ST - .6: return "eg"
	if p.y < ST * 2 - .6: return "og1"
	if p.y < ST * 3 - .6: return "og2"
	return "technik" if p.y < ST * 4 - .6 else "dach"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 6
func floor_entered(_g: Node, _f: String) -> void: pass
func floor_stay(_g: Node, _f: String) -> void: pass
func eye(cp: Vector3) -> Array:
	var r := 1.0 if on_roof(cp) else (.7 if in_tower(cp) else 0.0); var c := 1.0 if in_cellar(cp) else 0.0
	if menv: menv.fog_light_color = Color(.36, .26, .46).lerp(Color(.26, .30, .34), c)
	var k := 1.0 if cp.y > ST * 2 and cp.y < ST * 3 + 3.0 and cp.x < -14.0 and cp.z < -11.0 else 0.0
	return [lerpf(lerpf(lerpf(1.52, 1.85, c), 1.70, r), 2.3, k), lerpf(.0035, .010, c) if r < .5 else .0022, 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_cellar(cp) else 0.0; var r := 1.0 if on_roof(cp) or in_tower(cp) else 0.0; return {amb_cellar = c * .8, amb_roof = r * .8, amb_mall = clampf(1.0 - c - r, 0, 1) * .75}
func title_cam(t: float) -> Array: var a := t * .055 + 1.2; return [Vector3(6 + sin(a) * 15.5, 10.6 + sin(a * 1.6) * 1.6, cos(a) * 7.6), Vector3(8 + sin(a + 2.7) * 9, 8.6, cos(a + 2.5) * 5)]
func bounds(p: Vector3) -> Array:
	if p.x > 46.4 and absf(p.z) > 3.9: return [Vector2(46.35, -11.5), Vector2(70.6, 11.5)]
	if absf(p.z) < 4.1 and p.x > 40.0: return [Vector2(-47.7, -11.5 if p.x > 46.4 else -27.7), Vector2(70.6, 11.5 if p.x > 46.4 else 27.7)]
	return [Vector2(-47.7, -27.7), Vector2(45.7, 27.7)]
func lost(p: Vector3) -> bool: return p.y < -ST - 2.5 or absf(p.x) > 90 or absf(p.z) > 50 or p.y > 80
func guides() -> Array: return _guides
func halfpipes() -> Array: return _pipes
func wood_lips() -> Array: return []
func warm_pos() -> Vector3: return Vector3(-36, 1.4, 3)
var _guides := []
var _pipes := []

func _ready() -> void:
	load_data(P); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); _horizon(); _items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _lift(); _belts(); _record(); _panes(); _pins(); _bots(); _carts(); _race_setup(); _panels(); _mill(); _mirrors()
	for q: Dictionary in data.halfpipes: _pipes.append([Vector3(q.c[0], q.c[1], q.c[2]), Vector2(q.h[0], q.h[1]), float(q.top), 5.9])
	for q: Dictionary in data.guides: _guides.append([Vector3(q.p[0][0], q.p[0][1], q.p[0][2]), Vector2(q.p[1][0], q.p[1][1]), Vector3(q.d[0], q.d[1], q.d[2]), float(q.w)])
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func open_gate() -> bool: return false
func reset_extra() -> void:
	lift_i = 1; lift_y = stops[1]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose(); windows = 0; bots_n = 0; rider = -1; _race_end("")
	for p in pins: _pin_up(p)
	for b in bots: b.st = 0; b.n.visible = true; b.p = b.home
	for c in carts: _cart_home(c)

func tex(n: String, k: String) -> Texture2D: return load(("%stex/%s_%s.jpg" % [P, n, k]) if TEX2.has(n) else ("res://assets/tex/%s_%s.jpg" % [n, k]))

const PY := {"UG": 2.0 - ST, "EG": 2.0, "OG1": ST + 2, "OG2": ST * 2 + 2, "TECH": ST * 3 + 2, "DACH": ST * 4 + 2}
var zones := {}                ## Netze je Geschoss, werden je nach Standort ausgeblendet
func _materials() -> void:
	var li := []; var su := []; var sh: Shader = load("res://shaders/level.gdshader"); var dsh: Shader = load("res://shaders/decal.gdshader"); var ssh: Shader = load("res://shaders/schirm.gdshader"); var memo := {}
	for g in 3: li.append(load(P + "light%d.png" % g)); su.append(load(P + "sun%d.png" % g))
	for mi: MeshInstance3D in _meshes($Geometry):
		var g := int(String(mi.name).substr(1, 1)); var z := String(mi.name).get_slice("_", 1); zones.get_or_add(z, []).append(mi)
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0); var key := n + str(g)
			if not memo.has(key):
				var m := ShaderMaterial.new(); m.shader = sh; memo[key] = m
				if n.begins_with("decal_"): m.shader = dsh; m.set_shader_parameter("albedo_tex", load(P + "decal/%s.png" % n.substr(6)))
				elif n.begins_with("schirm_"):
					var q := n.substr(7); m.shader = ssh; m.set_shader_parameter("albedo_tex", load(P + "decal/%s.png" % q)); m.set_shader_parameter("art", 2 if q == "tv2" else (1 if q.begins_with("tv") else (3 if q == "aqua" else (4 if q == "film" else (5 if q.begins_with("spiel") else 0))))); m.set_shader_parameter("flicker", 1.0 if q in ["s_friseur", "s_asia", "s_casino"] else 0.0); m.set_shader_parameter("gain", {"kuehl": 1.3, "film": 1.9, "aqua": 1.7}.get(q, 1.7 if q.begins_with("wand") else 1.35))
				elif n == "birne": m.set_shader_parameter("emit", Vector3(4.2, 2.6, 1.2)); m.set_shader_parameter("flick", 1.0)
				elif n.begins_with("neon_"): m.set_shader_parameter("emit", NEON[n.substr(5)]); m.set_shader_parameter("flick", 1.0)
				else:
					var c: Array = TEX2.get(n, TEX.get(n, [1, 1, .35])); m.set_shader_parameter("albedo_tex", tex(n, "c")); m.set_shader_parameter("normal_tex", tex(n, "n")); m.set_shader_parameter("rough_tex", tex(n, "r"))
					m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT2.get(n, TINT.get(n, Vector3.ONE))); m.set_shader_parameter("metal", {"steel": .15, "stahl": .35, "messing": .35}.get(n, 0.0)); m.set_shader_parameter("spec", 1.5 if n in GLOSS else .7)
					if n in GLOSS: m.set_shader_parameter("rmul", GLOSS[n])
				m.set_shader_parameter("light_tex", li[g]); m.set_shader_parameter("sun_tex", su[g])
			mi.set_surface_override_material(i, memo[key])
	var info: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(P + "props.json")); var psh: Shader = load("res://shaders/prop.gdshader"); var ksh: Shader = load("res://shaders/karte.gdshader")
	for mi: MeshInstance3D in _meshes($Props):
		var z := String(mi.name).trim_prefix("Props")
		if not z.begins_with("k"): zones.get_or_add("P" + z if z in PY else "KARTEN", []).append(mi)
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0)
			if not memo.has(n):
				var m := ShaderMaterial.new(); memo[n] = m
				if n.begins_with("karte_"): m.shader = ksh; m.set_shader_parameter("albedo_tex", load(P + "cards/%s.png" % n.substr(6))); m.set_shader_parameter("sway", .02)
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
	if n == "Birne": x.set_shader_parameter("glow", Vector3(3.4, 2.4, 1.2))
	if n == "LichtC": x.set_shader_parameter("glow", Vector3(.3, 2.2, 2.8))
	if n == "LichtP": x.set_shader_parameter("glow", Vector3(2.8, .5, 1.5))
	if n == "Draht": x.set_shader_parameter("metal", .15); x.set_shader_parameter("tint", Color(1.25, 1.28, 1.35)); x.set_shader_parameter("glow", Vector3(.05, .055, .065))
	if not n in ["Gold", "Enamel"]: x.set_shader_parameter("vao", .62)
	return x

func _part(mesh: String, at: Vector3, parent: Node = self) -> MeshInstance3D:
	var m := MeshInstance3D.new(); m.mesh = item_mesh[mesh]; parent.add_child(m); _lit(m, at); m.set_instance_shader_parameter("isun", 0.0); return m

# ================================================================ Scheiben: Brüstungen, Fassade, Dach (nur sichtbar, Kollision kommt aus dem Level)
func _gmat(tint: Color, dens: float) -> ShaderMaterial:
	var m := ShaderMaterial.new(); m.shader = load("res://shaders/glas.gdshader"); m.set_shader_parameter("tint", tint); m.set_shader_parameter("dens", dens); return m
func _panels() -> void:
	for art in 3:
		var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var any := false
		for q: Array in data.glas:
			if int(q[4]) != art: continue
			any = true; var v: Array[Vector3] = []
			for i in 4: v.append(Vector3(q[i][0], q[i][1], q[i][2]))
			var n := (v[1] - v[0]).cross(v[3] - v[0]).normalized(); st.set_normal(n)
			for i: int in [0, 1, 2, 0, 2, 3]: st.set_normal(n); st.add_vertex(v[i])
		if not any: continue
		var mi := MeshInstance3D.new(); mi.mesh = st.commit(); mi.material_override = _gmat([Color(.55, .85, .82), Color(.35, .5, .62), Color(.55, .65, .85)][art], [.12, .08, .05][art]); mi.sorting_offset = -4 + art; add_child(mi)

# ---------- Spiegelungen der Leuchten im polierten Boden (je Geschoss: Höhe, Stärke, Flächen ohne Spiegelung [x0, z0, x1, z1])
const MIRROR := {"EG": [0.0, 1.0, [[24, -3.2, 43, 3.2], [8.7, -5.3, 19.3, 5.3], [26.3, -15.3, 28.9, -12.7], [-17.8, 17.2, 4.2, 28]]], "OG1": [ST, 1.0, [[-22, -9, -3, 9], [4, -9, 22, 9], [26.3, -15.3, 28.9, -12.7], [2.6, -28, 45.6, -17.2]]], "OG2": [ST * 2, 1.0, [[-13, -11, 24, 11], [26.3, -15.3, 28.9, -12.7], [-44.4, -6, -39.6, 12], [-48, -28, 22.6, -11]]], "UG": [-ST, .35, []]}
const MIRROR_TEX := ["schirm_tv1", "schirm_tv3", "schirm_tv4", "schirm_aqua", "schirm_kuehl", "schirm_wand1", "schirm_wand2", "schirm_bowl"]
func _mirrors() -> void:
	var sh: Shader = load("res://shaders/spiegel.gdshader")
	for z: String in MIRROR:
		var q: Array = MIRROR[z]; var hs := PackedVector4Array()
		for h: Array in q[2]: hs.append(Vector4(h[0], h[1], h[2], h[3]))
		var mk := func(tex_n: String) -> ShaderMaterial:
			var m := ShaderMaterial.new(); m.shader = sh; m.set_shader_parameter("ground", q[0]); m.set_shader_parameter("gain", q[1]); m.set_shader_parameter("holes", hs); m.set_shader_parameter("hole_n", hs.size()); m.set_shader_parameter("grime_tex", grime)
			if tex_n != "": m.set_shader_parameter("use_tex", 1.0); m.set_shader_parameter("albedo_tex", load(P + "decal/%s.png" % tex_n.substr(7)))
			return m
		var vs := PackedVector3Array(); var cs := PackedColorArray(); var uv := PackedVector2Array(); var out := ArrayMesh.new()
		for mi: MeshInstance3D in zones[z]:
			for i in mi.mesh.get_surface_count():
				var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0)
				if n not in MIRROR_TEX: continue
				var a := mi.mesh.surface_get_arrays(i); var b := []; b.resize(Mesh.ARRAY_MAX)
				for k: int in [Mesh.ARRAY_VERTEX, Mesh.ARRAY_TEX_UV, Mesh.ARRAY_INDEX]: b[k] = a[k]
				out.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, b); out.surface_set_material(out.get_surface_count() - 1, mk.call(n))
		for l: Array in data.tubes:   # Röhren als weiche Lichtstreifen: zwei gekreuzte Flächen
			var a := Vector3(l[0], l[1], l[2]); var b := Vector3(l[3], l[4], l[5]); var lo: float = q[0]
			if minf(a.y, b.y) < lo + .4 or maxf(a.y, b.y) > lo + ST - .1 or a.x > 46.2: continue
			var e := (b - a).normalized(); var c: Vector3 = NEON[l[6]] * .30; var s := e.cross(Vector3.UP) if absf(e.y) < .9 else Vector3.RIGHT; s = s.normalized(); a -= e * .25; b += e * .25
			for w: Vector3 in [s * .30, s.cross(e).normalized() * .22]:
				for k: Array in [[a - w, 0, 0], [b - w, 1, 0], [b + w, 1, 1], [a - w, 0, 0], [b + w, 1, 1], [a + w, 0, 1]]: vs.append(k[0]); uv.append(Vector2(k[1], k[2])); cs.append(Color(c.x, c.y, c.z))
		if vs.size() > 0:
			var b := []; b.resize(Mesh.ARRAY_MAX); b[Mesh.ARRAY_VERTEX] = vs; b[Mesh.ARRAY_COLOR] = cs; b[Mesh.ARRAY_TEX_UV] = uv; out.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, b); out.surface_set_material(out.get_surface_count() - 1, mk.call(""))
		var mi := MeshInstance3D.new(); mi.mesh = out; mi.custom_aabb = AABB(Vector3(-48, q[0] - .1, -28), Vector3(94, .3, 56)); mi.sorting_offset = -8; add_child(mi); zones[z].append(mi)

# ---------- Schaufenster: gehen zu Bruch, wenn man schnell genug hineinfährt
var windows := 0
var w_first := 0
var w_msg := ""
func _panes() -> void:
	w_first = crates.size(); var mat := _gmat(Color(.6, .8, .85), .13)
	for d: Dictionary in data.panes:
		var n := MeshInstance3D.new(); var bx := BoxMesh.new(); bx.size = Vector3(d.w, d.h, .02); bx.material = mat; n.mesh = bx; var c := Vector3(d.p[0], d.p[1] + d.h * .5, d.p[2]); n.position = c; add_child(n)
		var sb := StaticBody3D.new(); sb.collision_layer = 2; sb.set_meta("surf", "glass"); sb.set_meta("crate", crates.size()); var cs := CollisionShape3D.new(); var bs := BoxShape3D.new(); bs.size = Vector3(d.w, d.h, .08); cs.shape = bs; sb.add_child(cs); sb.position = c; add_child(sb)
		crates.append({node = n, body = sb, broken = false, pos = c, pane = true, size = Vector3(d.w, d.h, .02)})
func smash(i: int, v: Vector3) -> bool:
	var c := crates[i]; w_msg = ""
	if not c.has("pane"): return super.smash(i, v)
	if c.broken or Vector2(v.x, v.z).length() < 2.2: return false
	c.broken = true; c.node.visible = false; remove_child(c.body); Sfx.play("glas", 0, randf_range(.92, 1.08)); _shards(c.pos, c.size, v); windows += 1; w_msg = "SCHAUFENSTER %d/%d" % [mini(windows, WIN_GOAL), WIN_GOAL]; game.cam.shake = .5
	if windows >= WIN_GOAL: game.done("windows")
	return true
## Trefferereignis einer Kiste: Schaufenster melden sich selbst
func crate_event(g: Node) -> bool:
	if w_msg == "": return false
	g.hud.msg(w_msg, Color(.6, .95, 1)); g.combo.add("Schaufensterbummel", 300, true); return true
var shard_mesh: ArrayMesh
func _shards(p: Vector3, s: Vector3, v: Vector3) -> void:
	if shard_mesh == null:
		var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
		for q: Vector3 in [Vector3(-.5, -.3, 0), Vector3(.45, -.42, 0), Vector3(.1, .55, 0)]: st.set_normal(Vector3.BACK); st.add_vertex(q * .32)
		shard_mesh = st.commit(); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; m.cull_mode = BaseMaterial3D.CULL_DISABLED; m.vertex_color_use_as_albedo = true; m.albedo_color = Color(.75, .95, 1.0, .5); shard_mesh.surface_set_material(0, m)
	var c := CPUParticles3D.new(); c.mesh = shard_mesh; c.amount = 70; c.one_shot = true; c.explosiveness = .97; c.lifetime = 1.3; c.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; c.emission_box_extents = Vector3(s.x * .48, s.y * .46, .02); c.direction = Vector3(v.x, 1.0, v.z).normalized(); c.spread = 42; c.initial_velocity_min = 1.0; c.initial_velocity_max = 2.0 + v.length() * .5; c.gravity = Vector3(0, -12, 0); c.angular_velocity_min = -500; c.angular_velocity_max = 500; c.angle_max = 360; c.particle_flag_rotate_y = true; c.scale_amount_min = .35; c.scale_amount_max = 1.5
	var g := Gradient.new(); g.offsets = PackedFloat32Array([0, .75, 1]); g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, .9), Color(1, 1, 1, 0)]); c.color_ramp = g; c.position = p; add_child(c); c.emitting = true; get_tree().create_timer(2.0).timeout.connect(c.queue_free)

# ================================================================ Rolltreppen, Fahrsteige, Kassenbänder, Laufbänder
class Belt extends Level.Mover:
	var v := Vector3.ZERO
	func delta() -> Transform3D: return Transform3D(Basis.IDENTITY, v / 120.0)
	func velocity(_p: Vector3) -> Vector3: return v
var belts: Array[Dictionary] = []
func _belts() -> void:
	for d: Dictionary in data.belts:
		var a := Vector3(d.a[0], d.a[1], d.a[2]); var b := Vector3(d.b[0], d.b[1], d.b[2]); var e := (b - a).normalized(); var h := Vector3(b.x - a.x, 0, b.z - a.z).normalized(); var s := h.cross(Vector3.UP); var w: float = d.w * .5; var up := Vector3.UP * .025
		var mv := Belt.new(); mv.v = e * float(d.v); mv.body = StaticBody3D.new(); mv.body.collision_layer = 4; mv.body.set_meta("surf", "metal"); mv.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); var f := PackedVector3Array(); Park._quad(f, a - s * w + up, b - s * w + up, b + s * w + up, a + s * w + up, Vector3.UP); sh.set_faces(f); cs.shape = sh; mv.body.add_child(cs); add_child(mv.body); movers.append(mv)
		var steps: bool = d.style == "stufen"; var gap := .40 if steps else .30; var run := Vector2(b.x - a.x, b.z - a.z).length() if steps else a.distance_to(b); var n := int(round(run / gap)); gap = run / n
		var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = item_mesh["Stufe" if steps else "Band"]; mm.instance_count = n; var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; mi.custom_aabb = AABB(a, Vector3.ZERO).expand(b).grow(1.2); add_child(mi)
		var am := amb6((a + b) * .5 + Vector3.UP)
		for i in 6: mi.set_instance_shader_parameter("ia%d" % i, am[i])
		belts.append({a = a, b = b, mm = mm, mi = mi, n = n, gap = gap, run = run, v = float(d.v) * (run / a.distance_to(b) if steps else 1.0), steps = steps, w = float(d.w), h = h, slope = (b.y - a.y) / run, e = e, t = 0.0})
func _roll(dt: float, cp: Vector3) -> void:
	for d in belts:
		d.t = fposmod(d.t + d.v * dt, d.gap); var near: bool = cp.distance_squared_to((d.a + d.b) * .5) < 2300.0; d.mi.visible = near
		if not near: continue
		var mm: MultiMesh = d.mm
		if d.steps:   # Trittkante zeigt immer bergab, Oberseite bleibt waagrecht
			var dn: Vector3 = -d.h if d.slope > 0 else d.h; var bs := Basis(Vector3.UP.cross(dn), Vector3.UP, dn)
			for i in int(d.n): var s: float = i * d.gap + d.t; var p: Vector3 = d.a + d.h * s + Vector3.UP * (d.slope * s); mm.set_instance_transform(i, Transform3D(bs, p - dn * .19 + Vector3.UP * .012))
		else:
			var bs := Basis(d.e.cross(Vector3.UP).normalized() * d.w, Vector3.UP, Vector3.ZERO); bs.y = d.e.cross(bs.x).normalized() * -1.0; bs.z = -d.e
			if bs.y.y < 0: bs.y = -bs.y
			for i in int(d.n): var s: float = i * d.gap + d.t; mm.set_instance_transform(i, Transform3D(bs, d.a + d.e * s + Vector3.UP * .018))

# ================================================================ Riesenplattenspieler
var rec: Mover
var rec_a := 0.0
var rec_c := Vector3.ZERO
func _record() -> void:
	rec_c = Vector3(data.disc.c[0], data.disc.c[1], data.disc.c[2]); var f := PackedVector3Array(); Park._disc(f, float(data.disc.r), 0.0, 40); rec = Mover.new(); rec.body = StaticBody3D.new(); rec.body.collision_layer = 4; rec.body.set_meta("surf", "wood"); rec.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.set_faces(f); cs.shape = sh; rec.body.add_child(cs); add_child(rec.body); movers.append(rec); rec.node = _part("Platte", rec_c + Vector3.UP); rec.fling = 1.3; _spin(0); _spin(0)
func _spin(dt: float) -> void: rec_a += dt * 1.9; rec.set_to(Transform3D(Basis(Vector3.UP, -rec_a), rec_c))
var mill: MeshInstance3D
func _mill() -> void: mill = _part("Fluegel", Vector3(-10.8, ST * 2 + 2.4, 23.6)); mill.position = Vector3(-10.8, ST * 2 + 2.75, 24.22); mill.scale = Vector3.ONE * 1.15

# ================================================================ Betten und Lüfter
func _vents() -> void:
	for v: Dictionary in data.vents:
		var p := Vector3(v.p[0], v.p[1], v.p[2]); var n := Node3D.new(); n.position = p; add_child(n); var bed: bool = v.style == "bett"; var hal := MeshInstance3D.new(); hal.mesh = Fx.halo_mesh(); hal.scale = Vector3.ONE * 2.8; hal.position.y = .5; n.add_child(hal); hal.set_instance_shader_parameter("col", Color(1.0, .35, .75, .22) if bed else Color(.35, .75, 1.0, .25))
		var e := {pos = p, to = Vector3(v.to[0], v.to[1], v.to[2]), top = float(v.top), v = float(v.v), name = v.name, node = n, cool = 0.0, snd = "boing" if bed else "vent", r = 2.25 if bed else .95}
		if bed: e.arrow = _part("Pfeil", p + Vector3.UP * 1.4, n)
		else: var f := _part("Luefter", p + Vector3.UP, n); f.position.y = .05; e.fan = f; _part("Luefterkorb", p + Vector3.UP, n).position.y = .06
		vents.append(e)

# ================================================================ Bowling
var pins: Array[Dictionary] = []
var lane_t := {}
var lane_n := {}
func _pins() -> void:
	for q: Array in data.pins: var p := Vector3(q[0], q[1], q[2]); var n := _part("Kegel", p + Vector3.UP * .5); n.position = p; pins.append({n = n, home = p, lane = int(q[3]), st = 0, v = Vector3.ZERO, w = Vector3.ZERO, t = 0.0})
func _pin_up(p: Dictionary) -> void: p.st = 0; p.t = 0.0; p.n.transform = Transform3D(Basis.IDENTITY, p.home); p.n.visible = true
func _knock(p: Dictionary, v: Vector3) -> void:
	p.st = 1; p.t = 0.0; p.v = Vector3(v.x * randf_range(.5, 1.0) + randf_range(-1.5, 1.5), randf_range(1.0, 3.2), v.z * .6 + randf_range(-2, 2)); p.w = Vector3(randf_range(-12, 12), randf_range(-6, 6), randf_range(-12, 12)); var l: int = p.lane
	if game.clock - lane_t.get(l, -99.0) > 3.0: lane_t[l] = game.clock; lane_n[l] = 0
	lane_n[l] += 1; Sfx.play("kegel", -2, randf_range(.9, 1.15))
	if lane_n[l] == 10: game.done("strike"); game.combo.add("STRIKE", 2000, true); game.hud.msg("STRIKE!", Color(1, .85, .3)); Sfx.play("crowd_3", -3); game.cam.shake = .6
func _bowl(dt: float, b: Vector3, v: Vector3, r: float) -> void:
	if b.distance_squared_to(Vector3(-43.5, ST + .4, 23)) > 900.0 and lane_t.is_empty(): return
	for p in pins:
		if p.st == 0:
			if absf(b.y - p.home.y) < .8 and Vector2(b.x - p.home.x, b.z - p.home.z).length() < r and v.length() > 1.5: _knock(p, v)
		elif p.st == 1:
			p.t += dt; p.v.y -= 14.0 * dt; var n: Node3D = p.n; n.position += p.v * dt; n.position.x = maxf(n.position.x, -46.6)
			if n.position.y < p.home.y + .09: n.position.y = p.home.y + .09; p.v = Vector3(p.v.x * .55, -p.v.y * .35, p.v.z * .55); p.w *= .6
			if p.w.length() > .05: n.basis = (Basis(p.w.normalized(), p.w.length() * dt) * n.basis).orthonormalized()
			if p.t < .5:
				for q in pins:
					if q.st == 0 and q.lane == p.lane and Vector2(q.home.x - n.position.x, q.home.z - n.position.z).length() < .42 and p.v.length() > 1.0: _knock(q, p.v * .85)
			if p.t > 9.0 and b.distance_squared_to(p.home) > 30.0: _pin_up(p)

# ================================================================ Wischroboter
var bots: Array[Dictionary] = []
var bots_n := 0
func _bots() -> void:
	for q: Array in data.robots:
		var p := Vector3((q[1] + q[2]) * .5, q[0], (q[3] + q[4]) * .5); var n := _part("Robot", p + Vector3.UP * .8); bots.append({n = n, p = p, home = p, r = q, a = randf() * TAU, w = 0.0, t = randf() * 2.0, st = 0, v = Vector3.ZERO, k = 0.0})
func _wipe(dt: float, b: Vector3, bv: Vector3, r: float) -> void:
	for d in bots:
		d.t -= dt; var n: MeshInstance3D = d.n
		if d.st == 0:
			if d.t < 0: d.t = randf_range(.8, 2.6); d.w = randf_range(-1.1, 1.1)
			d.a += d.w * dt; d.p += Vector3(sin(d.a), 0, cos(d.a)) * 1.05 * dt; var q: Array = d.r
			if d.p.x < q[1] or d.p.x > q[2] or d.p.z < q[3] or d.p.z > q[4]: d.p.x = clampf(d.p.x, q[1], q[2]); d.p.z = clampf(d.p.z, q[3], q[4]); d.a = atan2(d.home.x - d.p.x, d.home.z - d.p.z) + randf_range(-.6, .6)
			n.position = d.p; n.rotation = Vector3(0, d.a, sin(game.clock * 7.0 + d.home.x) * .02)
			if sk and sk.active and sk.st != Skater.S.BAIL and absf(b.y - d.p.y) < 1.1 and Vector2(b.x - d.p.x, b.z - d.p.z).length() < r + .42 and bv.length() > 1.2:
				d.st = 1; d.k = 0.0; d.v = Vector3(bv.x, 0, bv.z) * .75 + Vector3.UP * 5.0; bots_n += 1; Sfx.play("robot", 0, randf_range(.9, 1.15)); game.fx.burst(d.p + Vector3.UP * .7, Color(.4, .9, 1)); game.cam.shake = .4; game.combo.add("Putzkraft", 250, true); game.hud.msg("ROBOTER %d/%d" % [mini(bots_n, BOT_GOAL), BOT_GOAL], Color(.5, .95, 1))
				if sk.st == Skater.S.GROUND: sk.grace = maxf(sk.grace, .5)
				if bots_n >= BOT_GOAL: game.done("robots")
		elif d.st == 1:
			d.k += dt; d.v.y -= 15.0 * dt; n.position += d.v * dt; n.rotate_object_local(Vector3.RIGHT, dt * 7.0 * exp(-d.k)); n.rotation.y += dt * 9.0 * exp(-d.k)
			if n.position.y < d.p.y + .25 and d.v.y < 0: n.position.y = d.p.y + .25; d.v = Vector3(d.v.x * .5, -d.v.y * .3, d.v.z * .5)
			if d.k > 4.0: n.visible = false; d.st = 2; d.k = 0.0
		else:
			d.k += dt
			if d.k > 25.0 and b.distance_to(d.home) > 14.0: d.st = 0; d.p = d.home; n.visible = true; _lit(n, d.home + Vector3.UP * .8)

# ================================================================ Einkaufswagen
const CRUISE := 9.2
const TOP := 13.2
var carts: Array[Dictionary] = []
var rider := -1
var c_cool := 0.0
var c_lit := 0.0
func ride_label() -> String: return "Wagenfahrt"
func ride_hint() -> String: return "EINKAUFSWAGEN!  ▲ Gas · ▼ driften · L Hände hoch · Leertaste Absprung"
func _carts() -> void:
	for q: Array in data.carts: var c := {n = _part("Wagen", Vector3(q[0], q[1] + .8, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3]), up = Vector3.UP, idle = 0.0}; carts.append(c); _cart_home(c)
func _cart_home(c: Dictionary) -> void: c.p = c.home; c.a = c.ha; c.v = Vector3.ZERO; c.vy = 0.0; c.air = false; c.up = Vector3.UP; c.w = 0.0; c.idle = 0.0; c.tilt = 0.0; c.still = false; _cart_pose(c); _lit(c.n, c.p + Vector3.UP * .8)
func _face(c: Dictionary) -> Vector3: return Vector3(sin(c.a), 0, cos(c.a))
func _cart_pose(c: Dictionary) -> void:
	var u: Vector3 = c.up; var f := _face(c); f = (f - u * f.dot(u)).normalized(); c.n.transform = Transform3D(Basis(f.cross(u), u, -f) * Basis(Vector3.BACK, c.tilt), c.p)
func seat() -> Transform3D: var t: Transform3D = carts[rider].n.transform if rider >= 0 else Transform3D.IDENTITY; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, .44, .10))
func pusher() -> Array: return [carts[rider].p, carts[rider].v, .72] if rider >= 0 else super.pusher()
func ride_speed() -> float: return carts[rider].v.length() if rider >= 0 else 0.0
func leave_ride() -> void:
	if rider >= 0: carts[rider].idle = 0.0
	rider = -1; c_cool = 1.6; _race_end("RENNEN ABGEBROCHEN")

func _board(i: int) -> void:
	var c := carts[i]; rider = i; c.still = false; var v := Vector3(sk.vel.x, 0, sk.vel.z)
	if v.length() > 2.0: c.a = atan2(v.x, v.z)
	c.v = _face(c) * maxf(v.length(), 4.0); sk.board_ride(); Sfx.play("wagen_an", 0)

func _drive(dt: float) -> void:
	c_cool = maxf(0, c_cool - dt)
	if rider >= 0 and (sk == null or sk.st != Skater.S.RIDE): carts[rider].idle = 0.0; rider = -1; c_cool = 1.6; _race_end("")
	for i in carts.size():
		var c := carts[i]
		if i == rider: _cart(c, dt, sk.inp.dir.x, sk.inp.dir.y < -.3 or sk.has("Turbo"), sk.inp.dir.y > .3); continue
		if not c.still:   # rollt allein aus und kehrt später an seinen Platz zurück
			_cart(c, dt, 0.0, false, false, true); c.idle += dt
			if c.v.length() < .05 and not c.air: c.still = c.idle < 14.0
		else: c.idle += dt
		if c.idle > 14.0 and c.p.distance_squared_to(c.home) > .1 and (sk == null or sk.position.distance_to(c.p) > 10.0): _cart_home(c); c.still = true
		if sk and sk.active and c_cool <= 0 and rider < 0 and sk.st in [Skater.S.GROUND, Skater.S.AIR] and absf(sk.position.y - c.p.y) < 1.3 and Vector2(sk.position.x - c.p.x, sk.position.z - c.p.z).length() < 1.0: _board(i)

func _cart(c: Dictionary, dt: float, turn: float, gas: bool, drift: bool, free := false) -> void:
	var sp: float = c.v.length(); var f := _face(c); var on: bool = not c.air
	c.w = lerpf(c.w, turn * lerpf(2.75, 1.85, clampf(sp / 13.0, 0, 1)) * (1.45 if drift else 1.0), 1.0 - exp(-dt * 9.0)); c.a -= c.w * dt * clampf(sp / 2.5, 0, 1) * (1.0 if c.v.dot(f) > -.2 else -1.0); f = _face(c); var u: Vector3 = c.up
	if on:
		var s := Vector3.DOWN - u * Vector3.DOWN.dot(u); c.v += Vector3(s.x, 0, s.z) * 11.0 * dt; var fw: float = c.v.dot(f)
		if free: c.v *= exp(-dt * .9)
		else:
			var tgt := (TOP if gas else CRUISE) * (.72 if drift else 1.0)
			if drift and fw < 1.2: c.v += f * (maxf(-3.6, fw - 7.0 * dt) - fw)   # im Stand: rückwärts heraus
			elif fw < tgt: c.v += f * minf(8.5 * dt, tgt - fw)
			elif fw > tgt: c.v *= exp(-dt * (.9 if drift else .22))
		var lat: Vector3 = c.v - f * c.v.dot(f); c.v -= lat * (1.0 - exp(-dt * (1.7 if drift else 6.0))); c.slip = lat.length()
	c.v = c.v.limit_length(18.0); var st: Vector3 = c.v * dt; var o: Vector3 = c.p + Vector3.UP * .27
	if st.length() > 1e-5:
		var d := st.normalized(); var sd := d.cross(Vector3.UP) * .30
		for q: Vector3 in [Vector3.ZERO, sd, -sd]:
			var h := _cray(o + q, o + q + d * (st.length() + .62))
			if h.is_empty() or h.normal.y > .42 or h.normal.dot(d) > -.05: continue
			if h.collider.has_meta("crate"):
				if smash(h.collider.get_meta("crate"), c.v): sk.event.emit("crate", null)
				continue
			var n := Vector3(h.normal.x, 0, h.normal.z).normalized(); var imp: float = -c.v.dot(n)
			if imp <= 0: continue
			c.v += n * imp * 1.28; c.p += n * .03
			if not free:
				var side: float = c.v.normalized().cross(f).y; c.a -= signf(side) * -minf(imp * .012, .12)
				if imp > 2.0: Sfx.play("wagen_rums", clampf(-14 + imp * 1.6, -12, 2), randf_range(.9, 1.1)); game.cam.shake = maxf(game.cam.shake, clampf(imp / 11.0, 0, .9))
				if imp > 12.7: _throw(c, n); return
			st = c.v * dt
	var p1: Vector3 = c.p + st; var up0: float = .34
	var g := _cray(p1 + Vector3.UP * up0, p1 - Vector3.UP * (.42 if on else maxf(.02, -c.vy * dt + .02)))
	if g and g.normal.y > .4 and (on or c.vy <= 0):
		var nvy: float = (g.position.y - c.p.y) / dt
		if on and c.vy > 1.8 and nvy < c.vy - 2.2: c.air = true; p1.y = c.p.y + c.vy * dt; c.jt = 0.0
		else:
			if c.air:
				c.air = false
				if c.vy < -3.0: Sfx.play("wagen_rums", clampf(-10 - c.vy, -8, 0)); game.cam.shake = maxf(game.cam.shake, clampf(-c.vy / 14.0, .1, .9) if not free else 0.0)
				if not free and c.get("jt", 0.0) > .45: game.combo.add("Wagensprung", int(400 * c.jt), true)
				nvy = 0.0
			p1.y = g.position.y; c.vy = lerpf(c.vy, clampf(nvy, -9.0, 9.0), 1.0 - exp(-dt * 30.0)); c.up = u.lerp(g.normal, 1.0 - exp(-dt * 14.0)).normalized()
			var mi: int = g.collider.get_meta("mv", -1)
			if mi >= 0: p1 += movers[mi].velocity(g.position) * dt
	else:
		if on: c.air = true; c.jt = 0.0; c.vy = clampf(c.vy, -6.0, 9.0)
		c.vy -= 19.0 * dt; p1.y = c.p.y + c.vy * dt; c.jt = c.get("jt", 0.0) + dt; c.up = u.lerp(Vector3.UP, 1.0 - exp(-dt * 2.0)).normalized()
	if not free:   # Mauern halten den Wagen im Haus
		var lim := bounds(p1); p1.x = clampf(p1.x, lim[0].x, lim[1].x); p1.z = clampf(p1.z, lim[0].y, lim[1].y)
	c.p = p1; c.tilt = lerpf(c.tilt, clampf(c.w * sp * .009, -.20, .20), 1.0 - exp(-dt * 8.0)); _cart_pose(c)
	if lost(c.p): _cart_home(c)
	if not free and drift and on and c.get("slip", 0.0) > 2.0: c.dr = c.get("dr", 0.0) + dt; _drift(c)
	elif c.get("dr", 0.0) > 0: c.dr = 0.0; c.dp = false
func _drift(c: Dictionary) -> void:
	if c.dr > .55 and not c.get("dp", false): c.dp = true; game.combo.add("Wagendrift", 350, true); Sfx.play("wagen_drift", -3)
func _cray(a: Vector3, b: Vector3) -> Dictionary: var q := PhysicsRayQueryParameters3D.create(a, b, 7); q.hit_back_faces = false; return get_world_3d().direct_space_state.intersect_ray(q)
func _throw(c: Dictionary, n: Vector3) -> void:
	rider = -1; c_cool = 2.5; c.idle = 0.0; _race_end("RENNEN ABGEBROCHEN"); sk.position = c.p + Vector3.UP * .9 + n * .4; sk.vel = -n * 3.0 + Vector3.UP * 4.5 + c.v * .4; sk.up = Vector3.UP; sk.bail("vorn"); game.hud.msg("SONDERANGEBOT AN DER WAND", Color(1, .5, .4))

# ---------- Rennen: Tore vom Parkdach bis in die Tiefgarage
var gates: Array[Dictionary] = []
var gi := 0
var race_t := -1.0
var race_best := 0.0
var g_node: Node3D
var g_arrow: MeshInstance3D
var c_arrow: MeshInstance3D
func _race_setup() -> void:
	for q: Array in data.race: gates.append({p = Vector3(q[0], q[1], q[2]), d = Vector3(q[3], 0, q[4]).normalized(), w = float(q[5])})
	g_node = Node3D.new(); add_child(g_node); var m := _imat("", Color(.1, .1, .12), .4, .2); m.set_shader_parameter("glow", Vector3(.5, 2.9, 1.3))
	for s: float in [-1, 1]: var b := MeshInstance3D.new(); var x := BoxMesh.new(); x.size = Vector3(.10, 2.9, .10); x.material = m; b.mesh = x; b.position = Vector3(s, 1.45, 0); b.name = "S%d" % int(s); g_node.add_child(b)
	var t := MeshInstance3D.new(); var y := BoxMesh.new(); y.size = Vector3(1, .10, .10); y.material = m; t.mesh = y; t.position = Vector3(0, 2.9, 0); t.name = "T"; g_node.add_child(t); g_arrow = _part("Pfeil", gates[0].p + Vector3.UP * 2, g_node); g_arrow.position.y = 2.1; g_arrow.rotation = Vector3(-PI / 2, 0, 0); g_arrow.scale = Vector3.ONE * 1.7; c_arrow = _part("Pfeil", gates[0].p); c_arrow.scale = Vector3.ONE * .75; _gate_to(0); g_node.visible = false; c_arrow.visible = false
func _gate_to(i: int) -> void:
	gi = i; var g := gates[i]; g_node.position = g.p; g_node.rotation.y = atan2(-g.d.x, -g.d.z); (g_node.get_node("S-1") as Node3D).position.x = -g.w; (g_node.get_node("S1") as Node3D).position.x = g.w; (g_node.get_node("T") as Node3D).scale.x = g.w * 2.0
func hud_line() -> String:
	if rider < 0: return ""
	if race_t < 0: return "Rennstart: Tor am Dachrand Ost" + ("  ·  Bestzeit %s" % _sec(race_best) if race_best > 0 else "")
	return "TOR %d/%d   %s" % [gi, gates.size() - 1, _sec(race_t)]
static func _sec(t: float) -> String: return ("%d:%04.1f" % [int(t) / 60, fmod(t, 60.0)]).replace(".", ",")
func _race_end(t: String) -> void:
	if race_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	race_t = -1.0
	if g_node: _gate_to(0)
func _race(dt: float) -> void:
	g_node.visible = rider >= 0; c_arrow.visible = rider >= 0
	if rider < 0: return
	if race_t >= 0: race_t += dt
	var c := carts[rider]; var g := gates[gi]; var e: Vector3 = c.p - g.p; var s := e.dot(g.d); var o: float = c.get("gs", 0.0); c.gs = s; var side := absf(e.dot(g.d.cross(Vector3.UP)))
	c_arrow.position = c.p + Vector3.UP * 2.45; var to: Vector3 = g.p + Vector3.UP - c.p; to.y *= .4; to = to.normalized() if to.length() > .1 else g.d; c_arrow.basis = Basis(to.cross(Vector3.UP).normalized(), to, to.cross(Vector3.UP).normalized().cross(to)).orthonormalized().scaled(Vector3.ONE * .75)
	g_arrow.position.y = 2.1 + sin(game.clock * 5.0) * .12
	if o < 0 and s >= 0 and s < 3.0 and side < g.w + .9 and absf(e.y) < 2.6:
		if gi == 0: race_t = 0.0; game.hud.msg("LOS! AB IN DIE TIEFGARAGE", Color(.5, 1, .7)); Sfx.play("horn", -8)
		else: Sfx.play("tor", -4, 1.0 + gi * .018)
		if gi == gates.size() - 1:
			var t := race_t; race_t = -1.0; var best := race_best <= 0 or t < race_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Einkaufstour", 5000 if t < 70.0 else 2000, true)
			if best: race_best = t; game.extra.race = t; game._save()
			if t < 70.0: game.done("race")
			_gate_to(0); c.gs = 0.0; return
		_gate_to(gi + 1); g = gates[gi]; c.gs = (c.p - g.p).dot(g.d)

# ================================================================ Ablauf
func _physics_process(dt: float) -> void:
	super._physics_process(dt); _spin(dt); _drive(dt); _race(dt)
	if sk == null: return
	var b := sk.position; var v := sk.vel; var r := .52
	if rider >= 0: b = carts[rider].p; v = carts[rider].v; r = .72
	_bowl(dt, b, v, r - .12); _wipe(dt, b, v, r)

func _process(dt: float) -> void:
	super._process(dt); var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO; _roll(dt, cp); mill.rotation.z += dt * .7; var t := Time.get_ticks_msec() * .001
	for v in vents:
		if v.has("arrow"): v.arrow.position.y = 1.25 + absf(sin(t * 2.6)) * .35; v.arrow.rotation.y = t * 1.6
	c_lit -= dt
	if c_lit < 0 and rider >= 0: c_lit = .12; _lit(carts[rider].n, carts[rider].p + Vector3.UP * .8)
	var tower := cp.x > 40.0; var deep := cp.y < -1.0 and not tower and not (cp.x > 18.0 and absf(cp.z) < 6.0)
	for z: String in zones:
		var on: bool = not PY.has(z.substr(1)) or z == "UG" or z == "EG" or absf(cp.y - PY[z.substr(1)]) < (ST + 3.2 if not tower else ST + 1.0)   # Requisiten nur auf Nachbaretagen
		match z:
			"UG": on = cp.y < ST + 2.0 or tower
			"DACH", "TECH", "OG2": on = not deep
			"OG1": on = not deep or cp.x > 10.0
		for m: MeshInstance3D in zones[z]: m.visible = on

func holds() -> bool: return super.holds()
var g_rail: Rail
var g_len := 0.0
var g_prev := 0.0
func check(g: Node) -> void:
	if race_best <= 0 and g.extra.has("race"): race_best = float(g.extra.race)
	if sk.st == Skater.S.GRIND:
		if sk.rail != g_rail: g_rail = sk.rail; g_len = 0.0; g_prev = sk.rail_d
		var d := absf(sk.rail_d - g_prev); g_prev = sk.rail_d
		if d < 2.0: g_len += d
		if g_rail.name == "Neonring" and g_len > g_rail.length * .97: g.done("ring")
	else: g_rail = null

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0; var near := 0.0
	for d in belts:
		if d.w > 1.0: near = maxf(near, 1.0 - c.distance_to((d.a + d.b) * .5) / 16.0)
	Sfx.loop("rolltreppe", clampf(near, 0, 1) * .55 * q); Sfx.loop("arcade", pow(clampf(1.0 - c.distance_to(Vector3(-7, 1.5, 23)) / 17.0, 0, 1), 1.3) * .5 * q); Sfx.loop("kino", pow(clampf(1.0 - c.distance_to(Vector3(-36, ST * 2 + 3, -20)) / 20.0, 0, 1), 1.3) * .55 * q)
	var sp := ride_speed() if live and rider >= 0 else 0.0; Sfx.loop("wagen", clampf(sp / 10.0, 0, 1) * .85 if sp > .3 and not carts[rider].air else 0.0, .7 + sp / 24.0)
	var ln := pow(clampf(1.0 - c.distance_to(Vector3(27.6, lift_y + 1.2, -14)) / 5.5, 0, 1), .7) * q; Sfx.loop("muzak", ln * .7)
	if ln > .1: Sfx.duck = maxf(Sfx.duck, ln * 14.0)

## Nachbarhäuser rings um das Einkaufszentrum: Blick vom Dach und aus den Fenstern endet in der Stadt
func _horizon() -> void:
	var r := RandomNumberGenerator.new(); r.seed = 21; var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var x0 := -52.0; var x1 := 78.0; var z1 := 33.0; var pal := [Color(.42, .28, .40), Color(.30, .27, .42), Color(.50, .36, .38), Color(.25, .30, .42), Color(.38, .24, .34), Color(.46, .42, .50)]
	for ring in 3:
		var off: float = [24.0, 62.0, 108.0][ring]
		for side in 4:
			var along := x0 - off if side < 2 else -z1 - off; var end := x1 + off if side < 2 else z1 + off
			while along < end:
				var w := r.randf_range(15, 30); var d := r.randf_range(16, 24); var h: float = [r.randf_range(20, 41), r.randf_range(30, 62), r.randf_range(48, 100)][ring]
				if r.randf() < .16: h *= 1.35
				var q := off + d * .5 + r.randf_range(0, 7); var c: Color = pal[r.randi() % 6] * r.randf_range(.75, 1.2); c.a = 1.0; var p := Vector3(along + w * .5, -8, (z1 + q) * (1.0 if side == 0 else -1.0)) if side < 2 else Vector3(x1 + q if side == 2 else x0 - q, -8, along + w * .5)
				Umland.box(st, p, Vector3(w, h + 8, d) if side < 2 else Vector3(d, h + 8, w), 0, c)
				if r.randf() < .5: Umland.box(st, p + Vector3(r.randf_range(-3, 3), h + 8, r.randf_range(-3, 3)), Vector3(6, r.randf_range(2, 6), 5), 0, Color(c.r, c.g, c.b, 0))
				along += w + r.randf_range(1.5, 9.0)
	add_child(Umland.houses(st, Vector3(.20, .09, .24), 1.0, 330.0, grime))
	var g := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(900, 900); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.albedo_color = Color(.035, .025, .06); pm.material = sm; g.mesh = pm; g.position = Vector3(0, -8.6, 0); add_child(g)
