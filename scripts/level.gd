class_name Level
extends Node3D
## Baut die spielbare Welt auf: Materialien, Kollision, Rails, Lichtsonden, Tor, Kisten.

const GATE_X := 32.3
const TEX := {
	"floor": [1.15, 0.8, 0.30], "concrete": [1.0, 1.0, 0.40], "concwall": [1.0, 1.0, 0.4], "brick": [1.0, 1.0, 0.45], "plywood": [0.6, 0.8, 0.35],
	"steel": [0.8, 0.55, 0.3], "girder": [0.8, 0.8, 0.3], "rust": [0.8, 0.8, 0.3], "roof": [1.0, 0.9, 0.4], "asphalt": [1.0, 1.0, 0.35], "pool": [0.8, 0.8, 0.3],
	"tiles": [1.0, 0.6, 0.35], "planks": [1.0, 1.0, 0.3], "cont": [1.0, 0.8, 0.35], "wagon": [0.8, 0.8, 0.3], "tread": [1.0, 0.7, 0.3], "paint": [0.8, 0.8, 0.2]}
const TINT := {"floor": Vector3(1.25, 1.22, 1.18), "concrete": Vector3(1.15, 1.12, 1.08), "steel": Vector3(.75, .72, .7), "plywood": Vector3(1.05, 1, .95), "paint": Vector3(1.0, .78, .25),
	"planks": Vector3(1.35, 1.25, 1.15), "asphalt": Vector3(1.2, 1.2, 1.2)}

class Rail:
	var name := ""
	var pts: PackedVector3Array
	var kind := "metal"
	var lip := false
	var closed := false
	var cum: PackedFloat32Array
	var length := 0.0
	var out := Vector3.ZERO     ## Richtung zur Wand (nur Copings), Null = lokal berechnen
	func setup() -> void:
		cum = PackedFloat32Array([0.0])
		var n := pts.size() if closed else pts.size() - 1
		for i in n:
			length += pts[i].distance_to(pts[(i + 1) % pts.size()]); cum.append(length)
	func seg(d: float) -> int:
		for i in cum.size() - 1:
			if d <= cum[i + 1]: return i
		return cum.size() - 2
	func at(d: float) -> Vector3:
		if closed: d = fposmod(d, length)
		var i := seg(d); var l := cum[i + 1] - cum[i]
		return pts[i].lerp(pts[(i + 1) % pts.size()], clampf((d - cum[i]) / maxf(l, 1e-5), 0, 1))
	func dir(d: float) -> Vector3:
		if closed: d = fposmod(d, length)
		var i := seg(d); return (pts[(i + 1) % pts.size()] - pts[i]).normalized()
	func nearest(p: Vector3, flat := false) -> Array:
		var best := [1e9, 0.0, Vector3.ZERO]
		for i in cum.size() - 1:
			var a := pts[i]; var b := pts[(i + 1) % pts.size()]; var q := p
			if flat: q.y = a.y
			var ab := b - a; var t := clampf((q - a).dot(ab) / ab.length_squared(), 0, 1); var c := a + ab * t; var e := c.distance_to(q)
			if e < best[0]: best = [e, cum[i] + t * (cum[i + 1] - cum[i]), c]
		return best
	## Waagrechte Richtung von der Wand weg in die Rampe hinein
	func inward(d: float) -> Vector3:
		if out != Vector3.ZERO: return -out
		var t := dir(d); return Vector3(t.z, 0, -t.x).normalized() * pool_sign
	var pool_sign := 1.0

var rails: Array[Rail] = []
var data: Dictionary
var probes: PackedFloat32Array
var pinfo: Dictionary
var gate: Node3D
var gate_body: StaticBody3D
var gate_open := false
var gate_t := 0.0
var gate_light: OmniLight3D
var crates: Array[Dictionary] = []
var pickups: Array[Dictionary] = []
var grime: Texture2D
var dyn_shader: Shader = preload("res://shaders/dyn.gdshader")

func _ready() -> void:
	data = JSON.parse_string(FileAccess.get_file_as_string("res://assets/level.json"))
	pinfo = JSON.parse_string(FileAccess.get_file_as_string("res://assets/probes.json"))
	probes = FileAccess.get_file_as_bytes("res://assets/probes.bin").to_float32_array()
	grime = load("res://assets/tex/grime.png")
	_materials()
	_collision()
	_rails()
	_gate()
	_crates()
	_pickups()
	_rays()
	_glass()
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func _materials() -> void:
	var light: Texture2D = load("res://assets/light.png"); var sun: Texture2D = load("res://assets/sun.png")
	var sh: Shader = load("res://shaders/level.gdshader"); var dsh: Shader = load("res://shaders/decal.gdshader"); var psh: Shader = load("res://shaders/prop.gdshader")
	for mi: MeshInstance3D in _meshes($Geometry):
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0); var m := ShaderMaterial.new()
			if n.begins_with("decal_"):
				m.shader = dsh; m.set_shader_parameter("albedo_tex", load("res://assets/decal/%s.png" % n.substr(6)))
			else:
				m.shader = sh; var c: Array = TEX.get(n, [1, 1, .35])
				m.set_shader_parameter("albedo_tex", load("res://assets/tex/%s_c.jpg" % n)); m.set_shader_parameter("normal_tex", load("res://assets/tex/%s_n.jpg" % n)); m.set_shader_parameter("rough_tex", load("res://assets/tex/%s_r.jpg" % n))
				m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT.get(n, Vector3.ONE))
				m.set_shader_parameter("metal", 0.55 if n == "steel" else 0.0)
			m.set_shader_parameter("light_tex", light); m.set_shader_parameter("sun_tex", sun); mi.set_surface_override_material(i, m)
	var info: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://assets/props.json"))
	for mi: MeshInstance3D in _meshes($Props):
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0); var d: Dictionary = info.get(n, {}); var m := ShaderMaterial.new(); m.shader = psh
			if d.has("diff"): m.set_shader_parameter("albedo_tex", load("res://assets/props/" + d.diff))
			m.set_shader_parameter("has_normal", 1.0 if d.has("nor") else 0.0); m.set_shader_parameter("has_arm", 1.0 if d.has("arm") else 0.0)
			if d.has("nor"): m.set_shader_parameter("normal_tex", load("res://assets/props/" + d.nor))
			if d.has("arm"): m.set_shader_parameter("arm_tex", load("res://assets/props/" + d.arm))
			if n == "hanging_industrial_lamp_glass": m.set_shader_parameter("emit", Vector3(9, 6.2, 3.4))
			mi.set_surface_override_material(i, m)

func _meshes(n: Node) -> Array:
	return n.find_children("*", "MeshInstance3D", true, false)

func _collision() -> void:
	var f := FileAccess.get_file_as_bytes("res://assets/collision.bin").to_float32_array()
	for s: String in data.collision:
		var r: Array = data.collision[s]; var fa := PackedVector3Array(); fa.resize(int(r[1]) * 3); var o := int(r[0]) * 9
		for i in fa.size(): fa[i] = Vector3(f[o + i * 3], f[o + i * 3 + 1], f[o + i * 3 + 2])
		# Jolt/Godot erwarten im Uhrzeigersinn -> Reihenfolge drehen
		for i in range(0, fa.size(), 3): var t := fa[i + 1]; fa[i + 1] = fa[i + 2]; fa[i + 2] = t
		var b := StaticBody3D.new(); b.name = "Solid_" + s; b.set_meta("surf", s); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.set_faces(fa); cs.shape = sh; b.add_child(cs); add_child(b)

	# Unsichtbare Begrenzung: Fensterflächen, Giebel und Luftraum über den Hofmauern
	for q: Array in [[0, 8.7, -19.26, 65, 10.6, .5], [0, 8.7, 19.26, 65, 10.6, .5], [-32.26, 8.7, 0, .5, 10.6, 39], [32.26, 9.8, 0, .5, 10.6, 39], [32.26, 9.8, -21, .5, 13, 3], [32.26, 9.8, 21, .5, 13, 3],
			[52, 11, -22.25, 41, 15.4, .5], [52, 11, 22.25, 41, 15.4, .5], [72.25, 11, 0, .5, 15.4, 45]]:
		var b := StaticBody3D.new(); b.set_meta("surf", "wall"); var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(q[3], q[4], q[5]); cs.shape = bx; b.add_child(cs); b.position = Vector3(q[0], q[1], q[2]); add_child(b)

func _rails() -> void:
	for r: Dictionary in data.rails:
		var R := Rail.new(); R.name = r.name; R.kind = r.kind; R.lip = r.lip; R.closed = r.closed
		for p: Array in r.pts: R.pts.append(Vector3(p[0], p[1], p[2]))
		if r.out is Array: R.out = Vector3(r.out[0], 0, r.out[1])
		R.setup()
		if r.out is String:
			var c := Vector3(50, 0, -7); var q := R.at(0); R.pool_sign = 1.0 if R.inward(0).dot(c - q) > 0 else -1.0
		rails.append(R)

func dyn_material(tex: Texture2D, rough := 0.8) -> ShaderMaterial:
	var m := ShaderMaterial.new(); m.shader = dyn_shader; m.set_shader_parameter("albedo_tex", tex); m.set_shader_parameter("rough", rough); return m

# ---------- Lichtsonden: 6-Richtungs-Umgebungslicht an beliebiger Stelle
func ambient(p: Vector3) -> PackedVector3Array:
	var nx := int(pinfo.nx); var ny := int(pinfo.ny); var nz := int(pinfo.nz); var ys: Array = pinfo.ys
	var fx := clampf((p.x - pinfo.x0) / pinfo.dx, 0, nx - 1.001); var fz := clampf((p.z - pinfo.z0) / pinfo.dz, 0, nz - 1.001); var iy := 0
	while iy < ny - 2 and p.y > ys[iy + 1]: iy += 1
	var fy := clampf((p.y - ys[iy]) / (ys[iy + 1] - ys[iy]), 0, 1); var ix := int(fx); var iz := int(fz); fx -= ix; fz -= iz
	var out := PackedVector3Array(); out.resize(6)
	for a in 2:
		for b in 2:
			for c in 2:
				var w := (fy if a else 1.0 - fy) * (fz if b else 1.0 - fz) * (fx if c else 1.0 - fx)
				if w < 0.001: continue
				var o := (((iy + a) * nz + iz + b) * nx + ix + c) * 18
				for d in 6: out[d] += Vector3(probes[o + d * 3], probes[o + d * 3 + 1], probes[o + d * 3 + 2]) * w
	return out

# ---------- Rolltor
func _gate() -> void:
	gate = Node3D.new(); add_child(gate); var mi := MeshInstance3D.new(); var q := QuadMesh.new(); q.size = Vector2(8, 4.55); q.subdivide_width = 2; mi.mesh = q
	var m := ShaderMaterial.new(); m.shader = dyn_shader; m.set_shader_parameter("albedo_tex", load("res://assets/tex/shutter_c.jpg")); m.set_shader_parameter("normal_tex", load("res://assets/tex/shutter_n.jpg")); m.set_shader_parameter("has_normal", 1.0); m.set_shader_parameter("rough", 0.6)
	q.material = m; gate.position = Vector3(GATE_X, 2.27, 0); mi.rotation.y = -PI / 2; gate.add_child(mi)
	gate_body = StaticBody3D.new(); gate_body.set_meta("surf", "metal"); var cs := CollisionShape3D.new(); var b := BoxShape3D.new(); b.size = Vector3(.12, 4.6, 8); cs.shape = b; gate_body.add_child(cs); gate_body.position = Vector3(GATE_X, 2.3, 0); add_child(gate_body)
	gate_light = OmniLight3D.new(); gate_light.position = Vector3(31.0, 2.6, 0); gate_light.omni_range = 13; gate_light.light_color = Color(.85, .93, 1); gate_light.light_energy = 0; gate_light.visible = false; add_child(gate_light)

func open_gate() -> bool:
	if gate_open: return false
	gate_open = true; gate_light.visible = true; Sfx.play("gate"); return true

func reset() -> void:
	gate_open = false; gate_t = 0; gate.position.y = 2.27; gate_light.visible = false
	if gate_body.get_parent() == null: add_child(gate_body)
	for c in crates:
		if c.broken: c.broken = false; c.node.visible = true; add_child(c.body)
	for p in pickups: p.taken = false; p.k = 0.0; p.node.scale = Vector3.ONE; p.node.position = p.pos; p.node.visible = true

func _process(dt: float) -> void:
	if gate_open and gate_t < 1.0:
		gate_t = minf(gate_t + dt / 3.2, 1.0); gate.position.y = 2.27 + 4.4 * smoothstep(0, 1, gate_t); gate_light.light_energy = gate_t * 0.55
		gate.visible = gate_t < 1.0
		if gate_t > 0.55 and gate_body.get_parent(): remove_child(gate_body)
	elif not gate_open: gate.visible = true
	var t := Time.get_ticks_msec() * 0.001; var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO   # Buchstaben und Kassette schwingen um die Blickrichtung, bleiben also lesbar
	for p in pickups:
		if not p.taken: p.node.rotation = Vector3(0, t * 2.1 + p.pos.x if p.kind == "cash" else atan2(cp.x - p.pos.x, cp.z - p.pos.z) + sin(t * 1.5 + p.pos.x) * .85, sin(t * 1.7 + p.pos.x) * .10); p.node.position.y = p.pos.y + sin(t * 2.4 + p.pos.z) * 0.07
		elif p.node.visible:   # Einsammeln: kurz aufblähen, wirbeln, nach oben wegschrumpfen
			p.k += dt / .42; var k: float = p.k; p.node.rotation.y += dt * 26.0; p.node.position.y += dt * 2.4 * k; p.node.scale = Vector3.ONE * maxf(1.0 + sin(minf(k * 2.2, 1.0) * PI) * .55 if k < .45 else (1.0 - (k - .45) / .55) * 1.05, .01)
			if k >= 1.0: p.node.visible = false

# ---------- Holzkisten zum Zerschlagen
var item_mesh := {}
var item_mat := {}
func _items() -> void:
	var g: Node = (load("res://assets/items.glb") as PackedScene).instantiate()
	for n: MeshInstance3D in g.find_children("*", "MeshInstance3D", true, false):
		var m: Mesh = n.mesh
		for i in m.get_surface_count():
			var o: BaseMaterial3D = m.surface_get_material(i) as BaseMaterial3D
			if o == null: continue
			if not item_mat.has(o.resource_name):
				var x := ShaderMaterial.new(); x.shader = load("res://shaders/item.gdshader"); x.set_shader_parameter("albedo_tex", o.albedo_texture); x.set_shader_parameter("tint", o.albedo_color if o.resource_name != "Wood" else Color(1.55, 1.30, 1.02)); x.set_shader_parameter("rough", o.roughness); x.set_shader_parameter("metal", o.metallic); item_mat[o.resource_name] = x
			m.surface_set_material(i, item_mat[o.resource_name])
		item_mesh[String(n.name)] = m
	g.free()

## Sondenlicht eines festen Ortes, gleiche Aufhellung wie bei der Figur
func amb6(p: Vector3) -> PackedVector3Array:
	var a := ambient(p); var yd := smoothstep(31.8, 33.5, p.x)
	for i in 6: a[i] = a[i] * lerpf(2.8 * pow(maxf(a[i].dot(Vector3(.3, .5, .2)), 1e-4), -.30), 3.1, yd) + Vector3(.03, .029, .027)
	return a
func _lit(n: MeshInstance3D, p: Vector3, rim := Color(0, 0, 0, 0)) -> void:
	var a := amb6(p)
	for i in 6: n.set_instance_shader_parameter("ia%d" % i, a[i])
	n.set_instance_shader_parameter("irim", rim)

func _crates() -> void:
	_items(); var bm := ShaderMaterial.new(); bm.shader = load("res://shaders/blob.gdshader"); bm.set_shader_parameter("k", 1.25); var pm := PlaneMesh.new(); pm.size = Vector2(1.9, 1.9); pm.material = bm
	for c: Array in data.crates:
		var n := MeshInstance3D.new(); n.mesh = item_mesh.Crate; var p := Vector3(c[0], c[1] + .415, c[2]); n.position = p; n.rotation.y = p.x; add_child(n); _lit(n, p + Vector3.UP * .5)
		var sh := MeshInstance3D.new(); sh.mesh = pm; sh.position.y = -.395; n.add_child(sh)
		var sb := StaticBody3D.new(); sb.set_meta("surf", "crate"); sb.set_meta("crate", crates.size()); var cs := CollisionShape3D.new(); var bs := BoxShape3D.new(); bs.size = Vector3.ONE * .82 * 1.05; cs.shape = bs; sb.add_child(cs); sb.position = p; sb.rotation.y = p.x; add_child(sb)
		crates.append({node = n, body = sb, broken = false, pos = p})

func smash(i: int, v: Vector3) -> bool:
	var c := crates[i]
	if c.broken: return false
	c.broken = true; c.node.visible = false; remove_child(c.body); Sfx.play("crate")
	for k in 14:
		var s := MeshInstance3D.new(); var b := BoxMesh.new(); b.size = Vector3(randf_range(.2, .8), .025, randf_range(.05, .14)); b.material = item_mat.Wood; s.mesh = b; add_child(s); _lit(s, c.pos + Vector3.UP * .4); s.position = c.pos + Vector3(randf() - .5, randf() - .3, randf() - .5) * .6
		var vel := v * .5 + Vector3(randf() - .5, randf() * .8 + .3, randf() - .5) * 5.0; var end: Vector3 = s.position + Vector3(vel.x, 0, vel.z) * .8; end.y = c.pos.y - .39; var tw := create_tween(); tw.set_parallel()
		tw.tween_property(s, "position:x", end.x, .8); tw.tween_property(s, "position:z", end.z, .8); tw.tween_property(s, "position:y", s.position.y + vel.y * .15, .22).set_ease(Tween.EASE_OUT); tw.tween_property(s, "position:y", end.y, .45).set_delay(.22).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
		tw.tween_property(s, "rotation", Vector3(TAU * randi_range(-1, 1), randf() * 9, 0), .67); tw.chain().tween_interval(2.0); tw.chain().tween_property(s, "scale", Vector3.ZERO, .3); tw.chain().tween_callback(s.queue_free)
	return true

# ---------- Sammelobjekte
func _pickups() -> void:
	for l: Array in data.letters: _pick("letter", l[1], l[0])
	_pick("tape", data.tape, "")
	for c: Array in data.cash: _pick("cash", c, "")

const RIM := {letter = Color(1.0, .62, .18, .85), tape = Color(1.0, .45, .20, .85), cash = Color(.35, 1.0, .42, .5)}
func _pick(kind: String, p: Array, letter: String) -> void:
	var n := Node3D.new(); add_child(n); var pos := Vector3(p[0], p[1], p[2]); n.position = pos; var t := MeshInstance3D.new(); t.mesh = item_mesh["Letter_" + letter if kind == "letter" else ("Tape" if kind == "tape" else "Cash")]; n.add_child(t); _lit(t, pos, RIM[kind])
	if kind == "tape": t.scale = Vector3.ONE * 1.25
	var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * (2.5 if kind != "cash" else 1.25); var c: Color = RIM[kind]; c.a = .22 if kind != "cash" else .15; n.add_child(h); h.set_instance_shader_parameter("col", c)
	pickups.append({kind = kind, letter = letter, pos = pos, node = n, mesh = t, taken = false, k = 0.0})

# ---------- Staubige Lichtbahnen
func _rays() -> void:
	var sun := Vector3(-.284, .703, .652).normalized(); var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for bay in 8:
		for k in 5:
			var x0 := -32.0 + bay * 8 + 1.0 + k * 1.5; var a := Vector3(x0, 13 - 5 * 4.3 / 19, 4.3); var b := Vector3(x0, 13 - 5 * 10.4 / 19, 10.4); var c := b - sun * (b.y / sun.y); var d := a - sun * (a.y / sun.y)
			var v := [a, b, c, d]; var uv := [Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 1)]
			for i: int in [0, 1, 2, 0, 2, 3]: st.set_uv(uv[i]); st.add_vertex(v[i])
	var mi := MeshInstance3D.new(); mi.mesh = st.commit(); var m := ShaderMaterial.new(); m.shader = load("res://shaders/ray.gdshader"); m.set_shader_parameter("grime_tex", grime); mi.material_override = m; mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.sorting_offset = 5; add_child(mi)

# ---------- Verschmutzte Scheiben in Fenstern und Oberlichtern
func _glass() -> void:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var q := func(a: Vector3, b: Vector3, c: Vector3, d: Vector3) -> void:
		for v: Vector3 in [a, b, c, a, c, d]: st.add_vertex(v)
	for i in 8:
		var x := -32.0 + i * 8
		for z: float in [-19.25, 19.25]: q.call(Vector3(x + 1.4, 3.4, z), Vector3(x + 6.6, 3.4, z), Vector3(x + 6.6, 7, z), Vector3(x + 1.4, 7, z))
		for s: float in [-1, 1]: q.call(Vector3(x, 13 - 5 * 4.2 / 19 + .06, 4.2 * s), Vector3(x + 8, 13 - 5 * 4.2 / 19 + .06, 4.2 * s), Vector3(x + 8, 13 - 5 * 10.5 / 19 + .06, 10.5 * s), Vector3(x, 13 - 5 * 10.5 / 19 + .06, 10.5 * s))
	for x: float in [-32.25, 32.25]: q.call(Vector3(x, 6, -4), Vector3(x, 6, 4), Vector3(x, 10, 4), Vector3(x, 10, -4))
	var mi := MeshInstance3D.new(); mi.mesh = st.commit(); var m := ShaderMaterial.new(); m.shader = load("res://shaders/glass.gdshader"); m.set_shader_parameter("grime_tex", grime); mi.material_override = m; mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.sorting_offset = -5; add_child(mi)
