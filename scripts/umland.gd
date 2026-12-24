class_name Umland
extends RefCounted
## Schließt den Horizont: Waldrand oder Häuserzeilen rings um die Spielfläche statt leerer Weite

## Waldstreifen als Ellipse; h = Höhe in m, stretch = Meter je Bildbreite
static func forest(c: Vector3, rx: float, rz: float, h: float, stretch: float, light: Vector3, haze: Vector3, dist := 640.0, wob := .06, sd := 1) -> MeshInstance3D:
	var r := RandomNumberGenerator.new(); r.seed = sd; var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var n := 96; var u := 0.0; var pp := Vector3.ZERO; var ph := h; var a0 := r.randf() * TAU
	for i in n + 1:
		var a := TAU * i / n; var k := 1.0 + wob * (sin(a * 3.0 + a0) * .6 + sin(a * 7.0 + a0 * 2.0) * .4); var p := c + Vector3(cos(a) * rx * k, 0, sin(a) * rz * k); var hh := h * (1.0 + .16 * sin(a * 5.0 + a0) + .10 * sin(a * 11.0 + a0 * 3.0))
		if i == n: p = c + Vector3(rx * (1.0 + wob * (sin(a0) * .6 + sin(a0 * 2.0) * .4)), 0, 0); hh = h * (1.0 + .16 * sin(a0) + .10 * sin(a0 * 3.0))
		if i > 0:
			var v := u + p.distance_to(pp) / stretch
			for q: Array in [[pp, 0.0, u, ph], [p, 0.0, v, hh], [p, 1.0, v, hh], [pp, 0.0, u, ph], [p, 1.0, v, hh], [pp, 1.0, u, ph]]: st.set_uv(Vector2(q[2], .995 - q[1] * .99)); st.add_vertex(q[0] + Vector3.UP * (q[1] * q[3]))
			u = v
		pp = p; ph = hh
	var m := ShaderMaterial.new(); m.shader = load("res://shaders/fern.gdshader"); m.set_shader_parameter("tex", load("res://assets/fern/wald.png")); m.set_shader_parameter("light", light); m.set_shader_parameter("haze", haze); m.set_shader_parameter("dist", dist)
	return _mi(st.commit(), m)

static func _mi(mesh: Mesh, m: Material) -> MeshInstance3D: var x := MeshInstance3D.new(); x.mesh = mesh; x.material_override = m; x.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; return x

## Quader mit Fassaden-UV in Metern; gable > 0 setzt ein Satteldach auf
static func box(st: SurfaceTool, p: Vector3, s: Vector3, yaw: float, col: Color, gable := 0.0) -> void:
	var b := Basis(Vector3.UP, yaw); var h := s * .5; var P := func(x: float, y: float, z: float) -> Vector3: return p + b * Vector3(x * h.x, 0, z * h.z) + Vector3.UP * y
	var quad := func(a: Vector3, c: Vector3, d: Vector3, e: Vector3, w: float, t: float, y0: float) -> void:
		var n := (d - a).cross(c - a).normalized()
		for q: Array in [[a, 0.0, y0], [c, w, y0], [d, w, y0 + t], [a, 0.0, y0], [d, w, y0 + t], [e, 0.0, y0 + t]]: st.set_color(col); st.set_normal(n); st.set_uv(Vector2(q[1], q[2])); st.add_vertex(q[0])
	quad.call(P.call(1, 0, 1), P.call(-1, 0, 1), P.call(-1, s.y, 1), P.call(1, s.y, 1), s.x, s.y, 0.0); quad.call(P.call(-1, 0, -1), P.call(1, 0, -1), P.call(1, s.y, -1), P.call(-1, s.y, -1), s.x, s.y, 0.0)
	quad.call(P.call(-1, 0, 1), P.call(-1, 0, -1), P.call(-1, s.y, -1), P.call(-1, s.y, 1), s.z, s.y, 0.0); quad.call(P.call(1, 0, -1), P.call(1, 0, 1), P.call(1, s.y, 1), P.call(1, s.y, -1), s.z, s.y, 0.0)
	var rc := Color(col.r * .55, col.g * .5, col.b * .5, 0.0)
	if gable <= 0.0: var k := col; col = Color(k.r * .8, k.g * .8, k.b * .85, 0.0); quad.call(P.call(1, s.y, 1), P.call(-1, s.y, 1), P.call(-1, s.y, -1), P.call(1, s.y, -1), s.x, s.z, 0.0); return
	var gc := col; col = rc; quad.call(P.call(1, s.y, 1), P.call(-1, s.y, 1), P.call(-1, s.y + gable, 0), P.call(1, s.y + gable, 0), s.x, s.z * .6, 0.0); quad.call(P.call(-1, s.y, -1), P.call(1, s.y, -1), P.call(1, s.y + gable, 0), P.call(-1, s.y + gable, 0), s.x, s.z * .6, 0.0); col = Color(gc, 0.0)
	for sx: float in [-1.0, 1.0]:
		var a: Vector3 = P.call(sx, s.y, -sx); var c: Vector3 = P.call(sx, s.y, sx); var d: Vector3 = P.call(sx, s.y + gable, 0); var n := (d - a).cross(c - a).normalized()
		for v: Vector3 in [a, c, d]: st.set_color(col); st.set_normal(n); st.set_uv(Vector2(0, s.y)); st.add_vertex(v)

static func houses(st: SurfaceTool, haze: Vector3, night: float, dist: float, noise: Texture2D) -> MeshInstance3D:
	var m := ShaderMaterial.new(); m.shader = load("res://shaders/fassade.gdshader"); m.set_shader_parameter("haze", haze); m.set_shader_parameter("night", night); m.set_shader_parameter("dist", dist); m.set_shader_parameter("noise_tex", noise); return _mi(st.commit(), m)
