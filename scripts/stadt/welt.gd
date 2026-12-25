class_name StadtWelt
extends Node3D
## Sichtbare Stadt: Netz je Kachel, Textur-Arrays, Straßenmöbel, Tageslauf
const D := "res://assets/stadt/"
var info: Dictionary
var sonne: Dictionary
var stunde := 10.0
var karten: Array[Texture2D] = []
var karte_i := -1
var mat: ShaderMaterial
var dmat: ShaderMaterial
var himmel: ShaderMaterial
var lmat: ShaderMaterial
var oben: Array[Node3D] = []      ## alles, was man unter der Erde nicht sieht
var unten: Array[Node3D] = []     ## Bahnhöfe und Tunnel
var netze := {}                 ## Name -> Mesh der Möbel und Fahrzeuge
var mms := {}                   ## Name -> [MultiMeshInstance3D je Kachel]
func _ready() -> void: aufbau()
func aufbau() -> void:
	info = JSON.parse_string(FileAccess.get_file_as_string(D + "roh.json")); sonne = JSON.parse_string(FileAccess.get_file_as_string(D + "sonne.json")); var la: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(D + "lagen.json"))
	mat = ShaderMaterial.new(); mat.shader = load("res://shaders/stadt.gdshader"); var A: Array[Image] = []; var N: Array[Image] = []; var Z := PackedFloat32Array(); Z.resize(64)
	for i in la.lagen.size():
		var n: String = la.lagen[i]
		for k: String in ["a", "n"]: var c: Image = load(D + "tex/%s_%s.webp" % [n, k]).duplicate(); c.convert(Image.FORMAT_RGBA8); c.generate_mipmaps(); (A if k == "a" else N).append(c)
		Z[i] = {"g_blau": 4.0, "g_gruen": 5.0, "g_bronze": 4.0, "g_hell": 6.0}.get(n, 2.0)
	var ta := Texture2DArray.new(); ta.create_from_images(A); var tn := Texture2DArray.new(); tn.create_from_images(N); mat.set_shader_parameter("lagen_a", ta); mat.set_shader_parameter("lagen_n", tn); mat.set_shader_parameter("zellen", Z)
	var s: Node3D = (load(D + "stadt.glb") as PackedScene).instantiate(); add_child(s)
	for mi: MeshInstance3D in s.find_children("*", "MeshInstance3D", true, false): (unten if String(mi.name)[0] in ["U", "T"] else oben).append(mi); mi.material_override = mat; mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for i in 16: karten.append(load(D + "licht/schatten_%02d.png" % i))
	RenderingServer.global_shader_parameter_set("st_himmel", load(D + "licht/himmel.png")); RenderingServer.global_shader_parameter_set("st_lampen", load(D + "licht/lampen.png"))
	dmat = ShaderMaterial.new(); dmat.shader = load("res://shaders/stadt_ding.gdshader"); var ds: Node3D = (load(D + "dinge.glb") as PackedScene).instantiate()
	for mi: MeshInstance3D in ds.find_children("*", "MeshInstance3D", true, false): netze[String(mi.name)] = mi.mesh
	ds.free(); lmat = ShaderMaterial.new(); lmat.shader = load("res://shaders/stadt_laub.gdshader"); lmat.set_shader_parameter("laub", load(D + "laub.png")); _moebel(); _umland(); zeit(stunde)
var moebel: PackedFloat32Array
## Einzelnes Ding mit eigenem Knoten (Fahrzeuge, Pakete …)
func ding(n: String, col := Color(.5, .5, .5), m: Material = null) -> MultiMeshInstance3D:
	var q := MultiMesh.new(); q.transform_format = MultiMesh.TRANSFORM_3D; q.use_custom_data = true; q.use_colors = true; q.mesh = netze[n]; q.instance_count = 1; q.set_instance_transform(0, Transform3D.IDENTITY); q.set_instance_color(0, Color.WHITE); q.set_instance_custom_data(0, Color(sqrt(col.r), sqrt(col.g), sqrt(col.b), .5)); var mi := MultiMeshInstance3D.new(); mi.multimesh = q; mi.material_override = m if m else dmat; mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; add_child(mi); return mi
func streu(n: String, L: Array, weit: float) -> MultiMeshInstance3D:
	var q := MultiMesh.new(); q.transform_format = MultiMesh.TRANSFORM_3D; q.use_custom_data = true; q.use_colors = true; q.mesh = netze[n]; q.instance_count = L.size()
	for i in L.size(): q.set_instance_transform(i, L[i]); q.set_instance_color(i, Color.WHITE); q.set_instance_custom_data(i, Color(.5, .5, .5, .5))
	return _mm(q, dmat, weit)
func _moebel() -> void:
	moebel = FileAccess.get_file_as_bytes(D + "moebel.bin").to_float32_array(); var f := moebel
	for t: String in info.moebel:
		var o: int = info.moebel[t][0]; var n: int = info.moebel[t][1]; var je := {}
		for i in n: var k := (o + i) * 6; je.get_or_add(Vector2i(int((f[k] + 512) / 128), int((f[k + 2] + 352) / 128)), []).append(k)
		for z: Vector2i in je:
			var L: Array = je[z]; var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_custom_data = true; mm.use_colors = true; mm.mesh = netze[t]; mm.instance_count = L.size()
			for i in L.size(): var k: int = L[i]; mm.set_instance_transform(i, Transform3D(Basis(Vector3.UP, f[k + 3]).scaled(Vector3.ONE * f[k + 4]), Vector3(f[k], f[k + 1], f[k + 2]))); mm.set_instance_custom_data(i, Color(.5, .5, .5, f[k + 5])); mm.set_instance_color(i, Color.WHITE)
			_mm(mm, dmat, 420.0 if t.begins_with("Baum") else (260.0 if t == "Laterne" or t == "Ampel" else 130.0))
			if t.begins_with("Baum"): var lm := MultiMesh.new(); lm.transform_format = MultiMesh.TRANSFORM_3D; lm.use_custom_data = true; lm.use_colors = true; lm.mesh = netze[t.replace("Baum", "Laub")]; lm.instance_count = L.size(); lm.buffer = mm.buffer; _mm(lm, lmat, 700.0)
func _mm(mm: MultiMesh, m: Material, weit: float) -> MultiMeshInstance3D:
	var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; mi.material_override = m; mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.visibility_range_end = weit; add_child(mi); oben.append(mi); return mi
## Wasser rund um die Insel, Teich, Ufer gegenüber mit Skyline
func _umland() -> void:
	var nt := NoiseTexture2D.new(); nt.seamless = true; nt.width = 256; nt.height = 256; nt.generate_mipmaps = true; var fn := FastNoiseLite.new(); fn.frequency = .02; fn.fractal_octaves = 4; nt.noise = fn
	var wm := ShaderMaterial.new(); wm.shader = load("res://shaders/stadt_wasser.gdshader"); wm.set_shader_parameter("rausch", nt); var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var Y := -2.6; var R := 2600.0
	var xs := [-R, -1200.0, -800.0, -620.0, -520.0, -452.0, -300.0, -150.0, 0.0, 150.0, 300.0, 452.0, 520.0, 620.0, 800.0, 1200.0, R]; var zs := [-R, -1100.0, -700.0, -500.0, -400.0, -322.0, -160.0, 0.0, 160.0, 322.0, 400.0, 500.0, 700.0, 1100.0, R]
	for i in xs.size() - 1:
		for j in zs.size() - 1:
			if xs[i] >= -452.0 and xs[i + 1] <= 452.0 and zs[j] >= -322.0 and zs[j + 1] <= 322.0: continue
			for q: Vector2 in [Vector2(xs[i], zs[j]), Vector2(xs[i + 1], zs[j]), Vector2(xs[i + 1], zs[j + 1]), Vector2(xs[i], zs[j]), Vector2(xs[i + 1], zs[j + 1]), Vector2(xs[i], zs[j + 1])]: st.add_vertex(Vector3(q.x, Y, q.y))
	var wi := MeshInstance3D.new(); wi.mesh = st.commit(); wi.material_override = wm; add_child(wi); oben.append(wi)
	for t: Array in info.wasser:
		var p2 := PackedVector2Array(); for k in t.size() - 1: p2.append(Vector2(t[k][0], t[k][1]))
		var ix := Geometry2D.triangulate_polygon(p2); var s2 := SurfaceTool.new(); s2.begin(Mesh.PRIMITIVE_TRIANGLES)
		for k in ix: s2.add_vertex(Vector3(p2[k].x, float(t[-1]), p2[k].y))
		var tm: ShaderMaterial = wm.duplicate(); tm.set_shader_parameter("teich", 1.0); var ti := MeshInstance3D.new(); ti.mesh = s2.commit(); ti.material_override = tm; add_child(ti); oben.append(ti)
	# gegenüberliegende Ufer
	var hs := SurfaceTool.new(); hs.begin(Mesh.PRIMITIVE_TRIANGLES); var r := RandomNumberGenerator.new(); r.seed = 11
	for i in 260:
		var a := TAU * i / 260.0 + r.randf_range(-.01, .01); var k := r.randf_range(1.0, 1.35); var x := cos(a) * 1150.0 * k; var z := sin(a) * 980.0 * k; var h := r.randf_range(14, 46) * (1.0 + 2.6 * pow(maxf(0.0, sin(a * 2.0 + .7)), 6.0) * r.randf()); var c := Color.from_hsv(r.randf_range(.02, .12), r.randf_range(.05, .35), r.randf_range(.35, .7)); c.a = 1.0
		Umland.box(hs, Vector3(x, -2, z), Vector3(r.randf_range(26, 60), h, r.randf_range(26, 50)), a, c)
	skyl = Umland.houses(hs, Vector3(.6, .7, .8), 0.0, 1500.0, load("res://assets/tex/grime.png")); add_child(skyl); oben.append(skyl)
	var us := SurfaceTool.new(); us.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in 64:
		var a := TAU * i / 64; var b := TAU * (i + 1) / 64; var f := func(w: float, k: float, y: float) -> Vector3: return Vector3(cos(w) * 1100.0 * k, y, sin(w) * 930.0 * k)
		for q: Vector3 in [f.call(a, 1.0, -3), f.call(b, 1.0, -3), f.call(b, 1.0, 1), f.call(a, 1.0, -3), f.call(b, 1.0, 1), f.call(a, 1.0, 1), f.call(a, 1.0, 1), f.call(b, 1.0, 1), f.call(b, 2.2, 6), f.call(a, 1.0, 1), f.call(b, 2.2, 6), f.call(a, 2.2, 6)]: us.set_color(Color(.20, .24, .16, .3)); us.set_normal(Vector3.UP); us.add_vertex(q)
	var um := MeshInstance3D.new(); um.mesh = us.commit(); var m2: ShaderMaterial = dmat.duplicate(); m2.shader = dmat.shader; um.material_override = m2; add_child(um); oben.append(um)
var skyl: MeshInstance3D
## Unter der Erde nur Bahnhöfe und Tunnel zeichnen, oben nur die Stadt
func ebene(p: Vector3) -> void:
	var u := p.y < -3.0; var o := p.y > -4.6 or not u
	for n in unten: n.visible = p.y < 6.0
	if o == ob: return
	ob = o; for n in oben: n.visible = o
var ob := true
var nz := 0.0
var zen := Vector3.ONE
var hor := Vector3.ONE
var sonne_f := Vector3.ONE
static func richtung(st: float) -> Vector3: var a := (st - 6.0) / 14.0 * PI; return Vector3(cos(a), sin(a) * .86, .16 + .5 * sin(a)).normalized()
## Tageszeit setzen: Farben, Sonnenstand, passende Schattenkarten
func zeit(st: float) -> void:
	stunde = fposmod(st, 24.0); var d := richtung(clampf(stunde, 6.4, 19.6)); var h := sin((stunde - 6.0) / 14.0 * PI); var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	var tag := smoothstep(-.10, .30, h); nz = 1.0 - smoothstep(-.02, .22, h); var gold := clampf(1.0 - absf(h - .12) / .38, 0, 1) * tag
	var sc := Vector3(1.45, 1.33, 1.15).lerp(Vector3(1.9, 1.05, .52), gold) * smoothstep(.0, .22, h); g.call("sun_dir", d); g.call("sun_col", sc); g.call("nacht", nz)
	sonne_f = sc; zen = Vector3(.034, .048, .094).lerp(Vector3(.13, .28, .62), tag).lerp(Vector3(.16, .20, .42), gold * .7); hor = Vector3(.080, .090, .140).lerp(Vector3(.62, .74, .88), tag).lerp(Vector3(.95, .56, .34), gold * .75); g.call("st_zenit", zen); g.call("st_horiz", hor)
	var x := clampf((stunde - float(sonne.std[0])) / (float(sonne.std[15]) - float(sonne.std[0])), 0, 1) * 15.0; var i := mini(int(x), 14)
	if i != karte_i: karte_i = i; g.call("st_sch0", karten[i]); g.call("st_sch1", karten[i + 1])
	g.call("st_mix", x - i)
	if skyl: (skyl.material_override as ShaderMaterial).set_shader_parameter("night", nz); (skyl.material_override as ShaderMaterial).set_shader_parameter("haze", Vector3(.040, .045, .080).lerp(Vector3(.62, .74, .88), tag).lerp(Vector3(.95, .56, .34), gold * .75))
