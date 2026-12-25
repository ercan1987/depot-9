class_name Bahn
extends Node3D
## U-Bahn: vier Züge auf der Ringlinie, zwei je Richtung, mit Halt, Türen und begehbaren Wagen
const VM := 17.0
var stadt: Stadt
var pts: PackedVector3Array
var cum: PackedFloat32Array
var len := 0.0
var bf: Array = []              ## [Name, Strecke]
var zuege: Array[Dictionary] = []
var wagen: Array[Dictionary] = []
var mw: MultiMesh
var mt: MultiMesh
func start(s: Stadt) -> void:
	stadt = s; var O: Dictionary = s.welt.info.orte
	for p: Array in O.ulinie: pts.append(Vector3(p[0], -6.16, p[1]))
	cum.append(0.0)
	for i in pts.size(): len += pts[i].distance_to(pts[(i + 1) % pts.size()]); cum.append(len)
	for b: Array in O.ubf: bf.append([b[0], naechste(Vector3(b[1], 0, b[2]))])
	bf.sort_custom(func(a: Array, b: Array) -> bool: return a[1] < b[1])
	for k in 4: zuege.append({r = 1 if k < 2 else -1, s = fposmod(float(bf[[0, 3, 1, 4][k]][1]) + 60.0 * (-1 if k < 2 else 1), len), v = 0.0, halt = 0.0, tuer = 0.0, bf = "", naechst = ""})
	for z in zuege: for n in 3: wagen.append({z = z, n = n, t = Transform3D.IDENTITY, t0 = Transform3D.IDENTITY})
	mw = MultiMesh.new(); mw.transform_format = MultiMesh.TRANSFORM_3D; mw.use_custom_data = true; mw.use_colors = true; mw.mesh = s.welt.netze.UWagen; mw.instance_count = 12; mt = MultiMesh.new(); mt.transform_format = MultiMesh.TRANSFORM_3D; mt.use_custom_data = true; mt.use_colors = true; mt.mesh = s.welt.netze.UTuer; mt.instance_count = 144
	for i in 12: mw.set_instance_color(i, Color.WHITE); mw.set_instance_custom_data(i, Color(.5, .5, .5, .5))
	for i in 144: mt.set_instance_color(i, Color.WHITE); mt.set_instance_custom_data(i, Color(.5, .5, .5, .5))
	for m: MultiMesh in [mw, mt]: var mi := MultiMeshInstance3D.new(); mi.multimesh = m; mi.material_override = s.welt.dmat; mi.custom_aabb = AABB(Vector3(-600, -10, -500), Vector3(1200, 12, 1000)); add_child(mi); s.welt.unten.append(mi)
	for w in wagen: _stelle(w); w.t0 = w.t
func naechste(p: Vector3) -> float:
	var b := 1e9; var o := 0.0
	for i in pts.size():
		var a := pts[i]; var ab := pts[(i + 1) % pts.size()] - a; var q := Vector3(p.x, a.y, p.z) - a; var t := clampf(q.dot(ab) / ab.length_squared(), 0, 1); var d := (q - ab * t).length()
		if d < b: b = d; o = cum[i] + t * ab.length()
	return o
func at(d: float) -> Vector3: d = fposmod(d, len); var i := clampi(cum.bsearch(d) - 1, 0, pts.size() - 1); return pts[i].lerp(pts[(i + 1) % pts.size()], (d - cum[i]) / maxf(cum[i + 1] - cum[i], 1e-4))
func _stelle(w: Dictionary) -> void:
	var z: Dictionary = w.z; var s: float = z.s - (w.n - 1) * 18.7 * z.r; var a := at(s + 6.2 * z.r); var b := at(s - 6.2 * z.r); var f := (a - b).normalized(); var r := Vector3(-f.z, 0, f.x); w.t0 = w.t; w.t = Transform3D(Basis(r, Vector3.UP, -f), (a + b) * .5 + r * 2.1)
func _physics_process(dt: float) -> void:
	if stadt == null or not stadt.lebt: return
	for z in zuege:
		if z.halt > 0.0:
			z.halt -= dt; z.v = 0.0; z.tuer = move_toward(z.tuer, 1.0 if z.halt > 1.6 and z.halt < 13.4 else 0.0, dt * 1.1)
			if z.halt <= 0.0: z.bf = ""; z.los = 25.0
			continue
		var best := 1e9; z.los = maxf(z.get("los", 0.0) - z.v * dt, 0.0)
		for b: Array in bf:
			var e := fposmod((float(b[1]) - z.s) * z.r, len)
			if z.los > 0 and e > len - 40.0 or z.los > 0 and e < 20.0: continue
			if e < best: best = e; z.naechst = b[0]
		var ziel := minf(VM, sqrt(maxf(best, 0.0) * 2.0 * 1.5) + .12); z.v = move_toward(z.v, ziel, (1.7 if ziel > z.v else 3.0) * dt); z.s = fposmod(z.s + z.v * z.r * dt, len)
		if best < .25: z.halt = 15.0; z.bf = z.naechst; z.v = 0.0; stadt.bahnhof(z)
	for w in wagen: _stelle(w)
func _process(_dt: float) -> void:
	if stadt == null or not stadt.lebt or stadt.cam_p.y > 8.0: return
	var k := Engine.get_physics_interpolation_fraction()
	for i in 12:
		var t: Transform3D = (wagen[i].t0 as Transform3D).interpolate_with(wagen[i].t, k); mw.set_instance_transform(i, t); var o: float = wagen[i].z.tuer; var j := 0
		for x: float in [-1.0, 1.0]:
			var q := .33 + (.62 * smoothstep(0, 1, o) if x > 0 else 0.0)
			for z: float in [-6.0, 0.0, 6.0]:
				for s: float in [-1.0, 1.0]: mt.set_instance_transform(i * 12 + j, t * Transform3D(Basis.IDENTITY, Vector3(x * 1.44, 0, z + s * q))); j += 1
## Steht p vor einer offenen Tür? Liefert den Wagen
func offen(p: Vector3) -> Dictionary:
	for w in wagen:
		if w.z.tuer < .75: continue
		var l: Vector3 = (w.t as Transform3D).affine_inverse() * p
		if l.x > .5 and l.x < 2.05 and l.y > .4 and l.y < 1.9:
			for z: float in [-6.0, 0.0, 6.0]: if absf(l.z - z) < .72: return w
	return {}
