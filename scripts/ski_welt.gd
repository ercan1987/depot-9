class_name SkiWelt
extends Level
## Level 7, Unterbau: Berg „Frostnase“ – Schneeshader, Alpenkulisse, Bäume, Lichter, Nordlicht, Schneefall, Spur und Gischt

const P := "res://assets/ski/"
## Material: [Relief, Rauheit, Schmutz]
const TEX2 := {"schnee": [1.0, 1, .04], "schneeb": [1.0, 1, .05], "eis": [1, 1, .04], "gletscher": [1, 1, .04], "fels": [1, 1, .1], "blockholz": [1, 1, .12], "schalung": [1, 1, .12], "schindel": [1, 1, .12], "kupfer": [.8, 1, .1], "putz": [1, 1, .16], "concwall": [1, 1, .3], "brett": [1, .95, .12], "brettr": [.9, .9, .12], "brettg": [.9, .9, .12], "brettb": [.9, .9, .12], "brettw": [.9, .9, .12], "planks": [1, 1, .2], "steg": [1, .85, .16], "stahl": [.6, .7, .1], "schwarz": [.6, .9, .1], "alu": [.9, .7, .12], "frot": [.8, .7, .1], "schiene": [.8, .7, .1], "fblau": [.8, .7, .1], "gelb": [.6, .8, .1], "zebra": [.8, .9, .2], "tread": [1, .7, .2], "wellblech": [1, .8, .2]}
const TINT2 := {"putz": Vector3(1.05, 1.02, .96), "planks": Vector3(1.1, 1.05, 1.0), "brett": Vector3(1.1, 1.0, .9), "schalung": Vector3(1.2, 1.2, 1.2), "schwarz": Vector3(1, 1, 1), "concwall": Vector3(1, 1, 1), "gelb": Vector3(1, 1, 1), "stahl": Vector3(1.05, 1.05, 1.05), "tread": Vector3(1, 1, 1), "steg": Vector3(1.15, 1.05, .95)}
const NEO := {"w": Vector3(3.3, 1.9, .75), "k": Vector3(.35, 2.1, 2.7), "p": Vector3(2.2, .55, 2.7), "r": Vector3(3, .3, .2), "g": Vector3(.3, 2.6, .6), "b": Vector3(.3, .9, 3)}
const SUNC := Vector3(.52, .64, .86)       ## Mondlicht
const TAL := Vector3(0, 0, 30)

func in_eis(p: Vector3) -> bool: return p.y < -1.2 and p.x > -60.6 and p.x < -5.9 and p.z > -10.2 and p.z < 52.4 or p.y < -.4 and p.x > -6.1 and p.x < 6.1 and p.z > 42.9 and p.z < 48.1 or p.z > -111.0 and p.z < -5.5 and absf(p.x + 14.0) < 11.6 and p.y < _tun(p.z) + 2.95
static func _tun(z: float) -> float:
	if z < -83.0: return lerpf(33.0, 19.6, clampf((z + 111.0) / 28.0, 0, 1))
	if z < -57.0: return lerpf(19.6, 11.8, (z + 83.0) / 26.0)
	return lerpf(11.8, 2.4, (z + 57.0) / 28.0) if z < -29.0 else lerpf(2.4, -7.2, clampf((z + 29.0) / 23.0, 0, 1))
func in_cellar(p: Vector3) -> bool: return in_eis(p)
func outside(p: Vector3) -> float: return 0.0 if in_eis(p) else 1.0
func on_roof(_p: Vector3) -> bool: return false
func probe_at(p: Vector3) -> Vector3: return p
func snow() -> bool: return true

func tex(n: String, k: String) -> Texture2D:
	var f := "%stex/%s_%s.jpg" % [P, n, k]; return load(f if ResourceLoader.exists(f) else "res://assets/tex/%s_%s.jpg" % [n, k])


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
	q.material = sm
	if not add: var pm := ShaderMaterial.new(); pm.shader = load("res://shaders/puff.gdshader"); pm.set_shader_parameter("tex", Fx.soft_tex()); q.material = pm
	s.mesh = q; s.gravity = Vector3(0, .6, 0); s.spread = 25; s.angle_max = 360; var cv := Curve.new(); cv.add_point(Vector2(0, .4)); cv.add_point(Vector2(1, 1.8)); s.scale_amount_curve = cv; var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .15, 1.0]); g.colors = PackedColorArray([Color(c, 0), c, Color(c, 0)]); s.color_ramp = g; return s

func _fling(to: Vector3, top: float, n: String, v := 5.0) -> void:   ## Wurf in hohem Bogen, wie ein Lüfter
	var p := sk.position; var t1 := sqrt(2.0 * maxf(top - p.y, .5) / Skater.G); var t2 := sqrt(2.0 * maxf(top - to.y, .1) / Skater.G); var T := t1 + t2; sk._to_air(); sk.popped = true; sk.vel = Vector3((to.x - p.x) / T, Skater.G * t1, (to.z - p.z) / T); sk.ghost = T - .22; sk.vent_v = v; sk.position.y += .05; sk.up = Vector3.UP; var h := Vector3(sk.vel.x, 0, sk.vel.z)
	if h.length() > .5: sk.fwd = h.normalized(); sk.switch = false
	sk.event.emit("vent", n)

func _stand(p: Dictionary) -> void: p.st = 0; p.t = 0.0; p.n.transform = Transform3D(Basis(Vector3.UP, p.get("ry", 0.0)), p.home)
func _kick(p: Dictionary, v: Vector3) -> void: p.st = 1; p.t = 0.0; p.v = Vector3(v.x * randf_range(.7, 1.15) + randf_range(-2, 2), randf_range(3.0, 5.5) + v.length() * .12, v.z * randf_range(.7, 1.15) + randf_range(-2, 2)); p.w = Vector3(randf_range(-9, 9), randf_range(-5, 5), randf_range(-9, 9))
func _tumble(p: Dictionary, dt: float, fl: float) -> void:
	p.t += dt; p.v.y -= 15.0 * dt * grav(p.n.position); var n: Node3D = p.n; n.position += p.v * dt
	if n.position.y < fl + .10: n.position.y = fl + .10; p.v = Vector3(p.v.x * .55, -p.v.y * .3, p.v.z * .55); p.w *= .55
	if p.w.length() > .05: var sc := n.scale; n.basis = (Basis(p.w.normalized(), p.w.length() * dt) * n.basis.orthonormalized()).scaled_local(sc)

func _suns(m: MeshInstance3D, p: Vector3) -> void: m.set_instance_shader_parameter("isun", (1.0 if outside(p) > .4 else .45) if _cray(p, p + sun_dir() * 60.0, 1).is_empty() else 0.0)


var walls: Array[StaticBody3D] = []
func _borders() -> void:
	for q: Array in data.borders:
		var b := StaticBody3D.new(); b.set_meta("surf", "wall"); b.collision_layer = 2; var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(q[3], q[4], q[5]); cs.shape = bx; b.add_child(cs); b.position = Vector3(q[0], q[1], q[2]); add_child(b); walls.append(b)


# ================================================================ Stoffe
var zones := {}
var pzones := {}
func _bild(f: String, w: int) -> Image:
	var i: Image = (load(f) as Texture2D).get_image()
	if i.is_compressed(): i.decompress()
	if i.get_width() != w: i.resize(w, w, Image.INTERPOLATE_CUBIC)
	i.clear_mipmaps(); i.convert(Image.FORMAT_RGBA8); return i
func _schnee_material(li: Texture2D, su: Texture2D) -> ShaderMaterial:
	var fa: Array[Image] = []; var re: Array[Image] = []
	for n: String in ["schnee", "piste", "fels", "eis"]:
		var c := _bild(P + "tex/%s_c.jpg" % n, 512); var r := _bild(P + "tex/%s_r.jpg" % n, 512); var cd := c.get_data(); var rd := r.get_data()
		for i in range(0, cd.size(), 4): cd[i + 3] = rd[i + 1]
		c = Image.create_from_data(512, 512, false, Image.FORMAT_RGBA8, cd); c.generate_mipmaps(); fa.append(c); var q := _bild(P + "tex/%s_n.jpg" % n, 512); q.generate_mipmaps(); re.append(q)
	var ta := Texture2DArray.new(); ta.create_from_images(fa); var tr := Texture2DArray.new(); tr.create_from_images(re)
	var m := ShaderMaterial.new(); m.shader = load("res://shaders/schnee.gdshader"); m.set_shader_parameter("farbe", ta); m.set_shader_parameter("relief", tr); m.set_shader_parameter("maske", load(P + "maske.png")); m.set_shader_parameter("light_tex", li); m.set_shader_parameter("sun_tex", su); m.set_shader_parameter("grime_tex", grime); return m
func _materials() -> void:
	var li := []; var su := []; var sh: Shader = load("res://shaders/level.gdshader"); var dsh: Shader = load("res://shaders/decal.gdshader"); var memo := {}
	for g in 3: li.append(load(P + "light%d.png" % g)); su.append(load(P + "sun%d.png" % g))
	for mi: MeshInstance3D in _meshes($Geometry):
		var g := int(String(mi.name).substr(1, 1)); zones.get_or_add(String(mi.name).substr(3), []).append(mi)
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0); var key := n + str(g)
			if not memo.has(key):
				if n == "gelaende": memo[key] = _schnee_material(li[g], su[g])
				else:
					var m := ShaderMaterial.new(); m.shader = sh; memo[key] = m
					if n.begins_with("decal_"): m.shader = dsh; m.set_shader_parameter("albedo_tex", load(P + "decal/%s.png" % n.substr(6)))
					elif n.begins_with("neon_"): m.set_shader_parameter("emit", NEO[n.substr(5)]); m.set_shader_parameter("flick", 0.0)
					else:
						var c: Array = TEX2.get(n, TEX.get(n, [1, 1, .35])); m.set_shader_parameter("albedo_tex", tex(n, "c")); m.set_shader_parameter("normal_tex", tex(n, "n")); m.set_shader_parameter("rough_tex", tex(n, "r"))
						m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT2.get(n, TINT.get(n, Vector3.ONE))); m.set_shader_parameter("metal", .2 if n in ["stahl", "alu", "kupfer"] else 0.0)
					m.set_shader_parameter("light_tex", li[g]); m.set_shader_parameter("sun_tex", su[g])
			mi.set_surface_override_material(i, memo[key])
	var info: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(P + "props.json")); var psh: Shader = load("res://shaders/prop.gdshader"); var tsh: Shader = load("res://shaders/tanne.gdshader")
	for mi: MeshInstance3D in _meshes($Props):
		pzones[String(mi.name)] = mi
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0)
			if not memo.has(n):
				var m := ShaderMaterial.new(); memo[n] = m
				if n in ["tanne", "rinde"]: m.shader = tsh; m.set_shader_parameter("albedo_tex", load(P + "cards/%s.png" % n)); m.set_shader_parameter("schnitt", .42 if n == "tanne" else 0.0)
				else:
					var d: Dictionary = info.get(n, {}); m.shader = psh; m.set_shader_parameter("has_normal", 1.0 if d.has("nor") else 0.0); m.set_shader_parameter("has_arm", 1.0 if d.has("arm") else 0.0)
					for q: Array in [["diff", "albedo_tex"], ["nor", "normal_tex"], ["arm", "arm_tex"]]:
						if d.has(q[0]): m.set_shader_parameter(q[1], load(P + "props/" + d[q[0]]))
					if n.contains("street_lamp") and n.contains("glass"): m.set_shader_parameter("emit", Vector3(9, 5.6, 2.4))
			mi.set_surface_override_material(i, memo[n])

func _item_material(o: BaseMaterial3D) -> ShaderMaterial:
	var x := super._item_material(o); var n := o.resource_name
	if n == "Tannenzweig": x.shader = load("res://shaders/tanne.gdshader"); x.set_shader_parameter("albedo_tex", load(P + "cards/tanne.png")); x.set_shader_parameter("einzeln", 1.0)
	elif n.begins_with("T_"): x.set_shader_parameter("albedo_tex", tex(n.substr(2), "c")); x.set_shader_parameter("tint", Color(1, 1, 1)); x.set_shader_parameter("rough", .16 if n == "T_eis" else (.35 if n == "T_gletscher" else .6))
	elif n == "BrettOben" or n == "BrettUnten": x.set_shader_parameter("albedo_tex", load(P + ("brett_o.png" if n == "BrettOben" else "brett_u.png")))
	var g: Dictionary = {"Birne": Vector3(3.4, 2.4, 1.2), "LichtW": Vector3(3.2, 2.2, 1.0), "LichtR": Vector3(3.0, .35, .2), "LichtB": Vector3(.5, 1.4, 3.0), "LichtP": Vector3(2.8, 1.1, .2), "SternGold": Vector3(1.6, 1.0, .25)}
	if g.has(n): x.set_shader_parameter("glow", g[n])
	if n in ["Fell", "Fell2", "T_schnee"]: x.set_shader_parameter("vao", .55)
	return x

# ================================================================ Alpenkulisse, ferne Tannen, Nordlicht
func _horizon() -> void:
	var f := FileAccess.get_file_as_bytes(P + "fern.bin"); var nv := f.decode_s32(0); var ni := f.decode_s32(4); var o := 8; var fl := func(n: int) -> PackedFloat32Array: var r := f.slice(o, o + n * 4).to_float32_array(); o += n * 4; return r
	var ps: PackedFloat32Array = fl.call(nv * 3); o = 8 + nv * 12; var ns: PackedFloat32Array = f.slice(o, o + nv * 12).to_float32_array(); o += nv * 12; var cs := f.slice(o, o + nv * 12).to_float32_array(); o += nv * 12; var ix := f.slice(o, o + ni * 4).to_int32_array()
	var v := PackedVector3Array(); var n := PackedVector3Array(); var c := PackedColorArray(); v.resize(nv); n.resize(nv); c.resize(nv)
	for i in nv: v[i] = Vector3(ps[i * 3], ps[i * 3 + 1], ps[i * 3 + 2]); n[i] = Vector3(ns[i * 3], ns[i * 3 + 1], ns[i * 3 + 2]); c[i] = Color(cs[i * 3], cs[i * 3 + 1], cs[i * 3 + 2])
	var a := []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = v; a[Mesh.ARRAY_NORMAL] = n; a[Mesh.ARRAY_COLOR] = c; a[Mesh.ARRAY_INDEX] = ix; var am := ArrayMesh.new(); am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a)
	var m := ShaderMaterial.new(); m.shader = load("res://shaders/kulisse.gdshader"); m.set_shader_parameter("grime_tex", grime); var mi := MeshInstance3D.new(); mi.mesh = am; mi.material_override = m; add_child(mi)
	var B: Array = JSON.parse_string(FileAccess.get_file_as_string(P + "fernbaum.json")); var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for q in 2:
		var d := Vector3(.25, 0, 0).rotated(Vector3.UP, q * PI * .5)
		for w: Array in [[-1, 0, 0, 1], [1, 0, 1, 1], [1, 1, 1, 0], [-1, 0, 0, 1], [1, 1, 1, 0], [-1, 1, 0, 0]]: st.set_uv(Vector2(w[2], w[3])); st.set_normal(Vector3.UP); st.add_vertex(d * w[0] + Vector3.UP * float(w[1]))
	var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.albedo_texture = load(P + "cards/fernbaum.png"); sm.albedo_color = Color(.50, .56, .66); sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR; sm.alpha_scissor_threshold = .35; sm.cull_mode = BaseMaterial3D.CULL_DISABLED; sm.vertex_color_use_as_albedo = true; st.set_material(sm)
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; mm.mesh = st.commit(); mm.instance_count = B.size(); var r := RandomNumberGenerator.new(); r.seed = 4
	for i in B.size(): var b: Array = B[i]; mm.set_instance_transform(i, Transform3D(Basis(Vector3.UP, r.randf() * TAU).scaled(Vector3.ONE * float(b[3])), Vector3(b[0], b[1], b[2]))); var k := r.randf_range(.7, 1.1); mm.set_instance_color(i, Color(k, k, k))
	var mt := MultiMeshInstance3D.new(); mt.multimesh = mm; add_child(mt); _aurora()

var polar: Array[MeshInstance3D] = []
func _aurora() -> void:
	for q: Array in [[-2.75, 1.7, 1500.0, 250.0, 620.0, .85], [-1.9, 1.5, 1300.0, 330.0, 560.0, .55], [2.2, 1.3, 1600.0, 220.0, 520.0, .45]]:   # Startwinkel, Breite, Abstand, Fuß, Höhe, Kraft
		var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var N := 48
		for i in N:
			var w: Array = []
			for k in 2: var u := float(i + k) / N; var a: float = q[0] + q[1] * u; var R: float = q[2] * (1.0 + .10 * sin(u * 11.0) + .05 * sin(u * 23.0)); w.append([u, Vector3(sin(a) * R, float(q[3]) + 60.0 * sin(u * 7.0), -cos(a) * R)])
			for e: Array in [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]]: st.set_uv(Vector2(w[e[0]][0] * q[1] / 1.7, 1.0 - e[1])); st.add_vertex(w[e[0]][1] * (1.0 - .10 * e[1]) + Vector3.UP * float(q[4]) * e[1])
		var m := ShaderMaterial.new(); m.shader = load("res://shaders/aurora.gdshader"); m.set_shader_parameter("kraft", q[5]); var mi := MeshInstance3D.new(); mi.mesh = st.commit(); mi.material_override = m; mi.extra_cull_margin = 200.0; add_child(mi); polar.append(mi)

# ================================================================ Lichterketten, Lampenschein, Schneefall
var bulbs: MultiMesh
func _lights() -> void:
	var F := [Color(1, .72, .32, .85), Color(1, .22, .16, .9), Color(.25, 1, .40, .8), Color(1, .80, .42, .85), Color(.35, .60, 1, .9)]; var l := []; var kern := []
	for q: Array in data.lichter: l.append([Vector3(q[0], q[1], q[2]), F[int(q[3])] * Color(1, 1, 1, .55), 1.0]); kern.append([Vector3(q[0], q[1], q[2]), F[int(q[3])].lerp(Color.WHITE, .35), 1.0])
	_halos(l, .46); bulbs = _halos(kern, .13); var H := [Color(1, .92, .78, .75), Color(.35, .85, 1, .8), Color(1, .40, .95, .8), Color(1, .66, .30, .75)]; var g := []
	for q: Array in data.halo: g.append([Vector3(q[0], q[1], q[2]), H[int(q[3])], 1.0 if int(q[3]) < 3 else .8])
	_halos(g, 2.4)
var flocken: CPUParticles3D
func _snowfall() -> void:
	flocken = CPUParticles3D.new(); flocken.amount = 520; flocken.lifetime = 5.0; flocken.preprocess = 5.0; flocken.local_coords = false; var q := QuadMesh.new(); q.size = Vector2(.05, .05); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.albedo_color = Color(.80, .88, 1.0, .75); sm.albedo_texture = Fx.soft_tex(); sm.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; q.material = sm; flocken.mesh = q; flocken.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; flocken.emission_box_extents = Vector3(17, 1.0, 17); flocken.direction = Vector3(.4, -1, .1); flocken.spread = 14; flocken.initial_velocity_min = 1.7; flocken.initial_velocity_max = 2.9; flocken.gravity = Vector3.ZERO; flocken.scale_amount_min = .5; flocken.scale_amount_max = 1.5; add_child(flocken)

# ================================================================ Schneegischt und Spur
var gischt: Array[CPUParticles3D] = []
var spur: MeshInstance3D
var spur_p: Array = []         ## [Ort, Hochachse, Quer, halbe Breite, Tiefe]
var spur_t := 0.0
var spur_on := false
func _powder() -> void:
	for i in 2:
		var s := _puffs([70, 46][i], [.55, .95][i], [.16, .55][i], [Color(.92, .95, 1, .85), Color(.80, .87, .98, .34)][i]); s.gravity = Vector3(0, [-6.5, -1.2][i], 0); s.spread = [26, 34][i]; s.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX; s.emission_box_extents = Vector3(.10, .02, .55); s.emitting = false; add_child(s); gischt.append(s)
	spur = MeshInstance3D.new(); spur.mesh = ArrayMesh.new(); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; m.vertex_color_use_as_albedo = true; m.cull_mode = BaseMaterial3D.CULL_DISABLED; m.no_depth_test = false; m.render_priority = 1; spur.material_override = m; spur.extra_cull_margin = 400.0; add_child(spur)
## auf Schnee: Gischt hinter dem Brett, in der Kurve und beim Bremsen mehr; Spur als Band aus Punkten
func _powder_step(dt: float) -> void:
	var sn := sk.surf in ["snow", "ramp_snow"]; var ic := sk.surf in ["ice", "ramp_ice"]; var sp := sk.speed(); var on := sk.active and sk.st == Skater.S.GROUND and (sn or ic) and sp > 2.5; var carve := absf(sk.steer) * clampf(sp / 9.0, 0, 1.3) + (.9 if sk.down_hold > .1 else 0.0); var tief := sn and sk.land_t < .16 and sk.land_imp > .3
	for i in 2:
		var g := gischt[i]; g.emitting = on and (sn or i == 1 and carve > .4) and (carve > .22 or sp > 8.0 or tief)
		if not g.emitting: continue
		var side := sk.right() * -signf(sk.steer) if absf(sk.steer) > .1 else Vector3.ZERO; g.position = sk.position - sk.fwd * .35 + sk.up * .03 - side * .12; g.basis = Basis(sk.right(), sk.up, -sk.fwd).orthonormalized(); var wd := (-sk.fwd * (.55 - carve * .3) - side * carve + sk.up * (.45 + carve * .35)); g.direction = g.basis.inverse() * wd.normalized(); var v := sp * (.10 + .22 * carve) + (2.2 if tief else .5); g.initial_velocity_min = v * .5; g.initial_velocity_max = v * 1.25
	spur_t -= dt
	if on:
		if not spur_on or spur_t <= 0:
			if not spur_on and spur_p.size(): spur_p.append(null)
			spur_t = .055 if sp > 9.0 else .09; var w := lerpf(.10, .22, clampf(carve, 0, 1)); spur_p.append([sk.position, sk.up, sk.right(), w, (.34 if sn else .16) * clampf(sp / 5.0, .5, 1)])
			if spur_p.size() > 260: spur_p = spur_p.slice(spur_p.size() - 240)
			_spur_mesh()
	spur_on = on
func _spur_mesh() -> void:
	var v := PackedVector3Array(); var c := PackedColorArray(); var ix := PackedInt32Array(); var n := spur_p.size(); var pv := -1
	for i in n:
		if spur_p[i] == null: pv = -1; continue
		var q: Array = spur_p[i]; var o := v.size(); var fade := clampf(float(i) / 60.0, 0, 1) * clampf(float(n - i) / 3.0, .0, 1.0); var b: Vector3 = q[0] + q[1] * .022; var r: Vector3 = q[2]; var w: float = q[3]; var a: float = q[4] * fade
		for e: Array in [[-w - .07, Color(.75, .84, 1.0, 0)], [-w, Color(.80, .90, 1.0, a * .55)], [-w * .7, Color(.05, .10, .22, a)], [w * .7, Color(.05, .10, .22, a)], [w, Color(.80, .90, 1.0, a * .55)], [w + .07, Color(.75, .84, 1.0, 0)]]: v.append(b + r * float(e[0])); c.append(e[1])
		if pv >= 0:
			for k in 5: ix.append_array(PackedInt32Array([pv + k, o + k, o + k + 1, pv + k, o + k + 1, pv + k + 1]))
		pv = o
	var am: ArrayMesh = spur.mesh; am.clear_surfaces()
	if ix.is_empty(): return
	var ar := []; ar.resize(Mesh.ARRAY_MAX); ar[Mesh.ARRAY_VERTEX] = v; ar[Mesh.ARRAY_COLOR] = c; ar[Mesh.ARRAY_INDEX] = ix; am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, ar)
