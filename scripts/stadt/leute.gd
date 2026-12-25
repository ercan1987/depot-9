class_name Leute
extends Node3D
## Passanten auf den Gehwegen, Grüppchen auf den Plätzen, Tauben und die Figuren der Geschichte
const N := 48
const AV := Verkehr.AV
const ST := Verkehr.ST
class Mensch:
	var art := 0
	var idx := 0
	var i := 0
	var j := 0
	var sx := 1
	var sz := 1
	var pts: PackedVector3Array
	var k := 0
	var s := 0.0
	var pos := Vector3.ZERO
	var f := Vector3.FORWARD
	var v := 1.3
	var vz := 1.3
	var ph := 0.0
	var seed := 0.0
	var weg := true
	var aus := 0.0
	var aus_z := 0.0
	var pose := 0
	var pose_t := 0.0
	var warte := []
	var ruf := 0.0
var stadt: Stadt
var alle: Array[Mensch] = []
var fest: Array[Dictionary] = []      ## stehende und sitzende Leute: {p, yaw, pose, seed, art, name}
var mm: Array[MultiMesh] = []
var mat: ShaderMaterial
var r := RandomNumberGenerator.new()
var tick := 0
var sperr := {}
func start(s: Stadt) -> void:
	stadt = s; r.seed = 21; mat = ShaderMaterial.new(); mat.shader = load("res://shaders/stadt_mensch.gdshader")
	for a in 3:
		var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_custom_data = true; m.use_colors = true; m.mesh = s.welt.netze["Mensch_%d" % a]; m.instance_count = N / 3; var mi := s.welt._mm(m, mat, 0.0); s.welt.oben.erase(mi); mi.custom_aabb = AABB(Vector3(-600, -10, -500), Vector3(1200, 80, 1000)); mm.append(m)
		for i in N / 3: m.set_instance_color(i, Color.WHITE); m.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ZERO), Vector3(0, -90, 0)))
	for n in N: var q := Mensch.new(); q.art = n % 3; q.idx = n / 3; q.seed = r.randf(); alle.append(q)
	for e: Array in s.welt.info.orte.ueingang:   # Gehwegstücke mit Treppenschacht meiden die Fußgänger
		var x: float = (e[1] + e[4]) * .5; var z: float = (e[3] + e[6]) * .5; sperr[Vector2i(roundi(x / 10.0), roundi(z / 10.0))] = Vector2(x, z)
static func ecke(i: int, j: int, sx: int, sz: int) -> Vector3: return Vector3(AV[i] + sx * 10.6, .16, ST[j] + sz * 7.3)
func _start(q: Mensch, c: Vector3) -> void:
	q.weg = true
	if r.randf() > .3 or c.y < -3.0: return
	q.i = r.randi() % 8; q.j = r.randi() % 11; q.sx = 1 if r.randf() < .5 else -1; q.sz = 1 if r.randf() < .5 else -1; var p := ecke(q.i, q.j, q.sx, q.sz); var d := p.distance_to(c)
	if d > 150.0 or not Verkehr.kreuz(q.i, q.j) or absf(p.x) > 432 or absf(p.z) > 309: return
	q.pos = p; _ziel(q)
	if q.pts.is_empty(): return
	q.k = r.randi() % (q.pts.size() - 1); q.pos = q.pts[q.k].lerp(q.pts[q.k + 1], r.randf()); d = q.pos.distance_to(c)
	if d > 105.0 or d < 14.0 or (d < 60.0 and (q.pos - c).normalized().dot(stadt.blick()) > .5): return
	q.weg = false; q.v = 0.0; q.vz = r.randf_range(1.05, 1.65) if r.randf() < .92 else 3.4; q.pose = 4 if r.randf() < .12 else 0; q.warte = []
## Nächstes Wegstück: am Block entlang oder über den Zebrastreifen
func _ziel(q: Mensch) -> void:
	var o := []
	for t in 4:
		var i := q.i; var j := q.j; var sx := q.sx; var sz := q.sz; var warte := []
		match t:
			0: if not Verkehr.da(i, j, 2 if sz > 0 else 0): continue
			1: if not Verkehr.da(i, j, 1 if sx > 0 else 3): continue
			2: if not (Verkehr.da(i, j, 1) if sx > 0 else Verkehr.da(i, j, 3)): continue
			3: if not (Verkehr.da(i, j, 2) if sz > 0 else Verkehr.da(i, j, 0)): continue
		var a := ecke(i, j, sx, sz); var P := PackedVector3Array()
		if t == 0: j += sz; sz = -sz; var b := ecke(i, j, sx, sz); var x: float = AV[i] + sx * 12.15; var m := signf(b.z - a.z); P = PackedVector3Array([a, Vector3(x, .16, a.z + m * 3.0), Vector3(x, .16, b.z - m * 3.0), b])
		elif t == 1: i += sx; sx = -sx; var b := ecke(i, j, sx, sz); var z: float = ST[j] + sz * 8.0; var m := signf(b.x - a.x); P = PackedVector3Array([a, Vector3(a.x + m * 3.0, .16, z), Vector3(b.x - m * 3.0, .16, z), b])
		elif t == 2: sz = -sz; warte = [i, j, 1]; P = PackedVector3Array([a, ecke(i, j, sx, sz)])
		else: sx = -sx; warte = [i, j, 0]; P = PackedVector3Array([a, ecke(i, j, sx, sz)])
		var ok := true
		for n in P.size() - 1:
			for w: Vector2 in sperr.values():
				var e := Geometry2D.get_closest_point_to_segment(w, Vector2(P[n].x, P[n].z), Vector2(P[n + 1].x, P[n + 1].z)); if e.distance_to(w) < 1.7: ok = false
			if t < 2 and absf((P[n].x + P[n + 1].x) * .5 - (60.0 + ((P[n].z + P[n + 1].z) * .5 + 60.0) * .8)) < 26.0 and P[1].z > -60.0 and P[1].x > 58.0: ok = false   # Breitweg schneidet den Block
		if ok: for w in [3, 3, 1, 1][t]: o.append([i, j, sx, sz, P, warte])
	if o.is_empty(): q.pts = PackedVector3Array(); q.weg = true; return
	var z: Array = o[r.randi() % o.size()]; q.i = z[0]; q.j = z[1]; q.sx = z[2]; q.sz = z[3]; q.pts = z[4]; q.warte = z[5]; q.k = 0
func _physics_process(dt: float) -> void:
	if stadt == null or not stadt.lebt: return
	tick += 1; var c := stadt.ort(); var sp := stadt.tempo(); var tv := sp.length()
	for n in alle.size():
		if (n + tick) % 4: continue
		var q := alle[n]; var h := dt * 4.0
		if q.weg or q.pos.distance_squared_to(c) > 120.0 * 120.0: _start(q, c); continue
		var z := q.vz
		if q.warte:
			if stadt.verkehr.geh(q.warte[0], q.warte[1], q.warte[2]): q.warte = []
			else: z = 0.0
		q.pose_t -= h; q.ruf -= h
		if q.pose_t <= 0 and q.pose in [2, 5]: q.pose = 0
		if q.pose in [2, 5]: z = 0.0
		var b := q.pts[q.k + 1]; var d := b - q.pos; d.y = 0; var e := c - q.pos; var nah := e.length()
		if nah < 7.0 and absf(e.y) < 2.0 and tv > 2.5 and sp.normalized().dot(-e / maxf(nah, .1)) > .75:   # ausweichen
			var quer := Vector3(-q.f.z, 0, q.f.x); q.aus_z = 1.15 * (1.0 if quer.dot(e) < 0 else -1.0); z = maxf(z, 1.6)
			if nah < 2.6 and q.ruf < 0: q.ruf = 6.0; stadt.anruf(q)
		else: q.aus_z = 0.0
		q.aus = move_toward(q.aus, q.aus_z, h * 3.2); q.v = move_toward(q.v, z, h * 3.0); q.ph = fposmod(q.ph + q.v * h * (.62 if q.v < 2.2 else .42), 1.0)
		if nah < .62 and absf(e.y) < 1.4: q.aus = move_toward(q.aus, q.aus + .3, .2)
		if d.length() < .35:
			q.k += 1
			if q.k >= q.pts.size() - 1: _ziel(q); continue
		else: var f := d.normalized(); q.f = q.f.lerp(f, minf(h * 5.0, 1.0)).normalized() if q.f.dot(f) > -.95 else f; q.pos += f * q.v * h
		var y := .16; if absf(q.pos.x - AV[_na(AV, q.pos.x)]) < 8.0 or absf(q.pos.z - ST[_na(ST, q.pos.z)]) < 5.0: y = 0.0
		q.pos.y = move_toward(q.pos.y, y, h * 1.2)
static func _na(L: Array, x: float) -> int:
	var b := 0; for i in L.size(): if absf(L[i] - x) < absf(L[b] - x): b = i
	return b
func _process(_dt: float) -> void:
	if stadt == null: return
	for q in alle:
		var m := mm[q.art]
		if q.weg: m.set_instance_transform(q.idx, Transform3D(Basis.from_scale(Vector3.ZERO), Vector3(0, -90, 0))); continue
		var quer := Vector3(-q.f.z, 0, q.f.x); m.set_instance_transform(q.idx, Transform3D(Basis(quer, Vector3.UP, -q.f), q.pos + quer * q.aus)); m.set_instance_custom_data(q.idx, Color(q.ph, clampf(q.v / 4.2, 0, 1), q.seed, q.pose / 10.0))
	for F in fest: if F.has("blick") and F.blick: var d: Vector3 = stadt.ort() - F.p; if d.length() < 7.0: F.yaw = lerp_angle(F.yaw, atan2(-d.x, -d.z), .08); (F.n as MultiMeshInstance3D).transform = Transform3D(Basis(Vector3.UP, F.yaw), F.p)
## Stehende Gruppen in einem Netz
func gruppe(L: Array) -> void:   ## [Ort, Winkel, Pose, Zufall, Art]
	var J := {}
	for q: Array in L: J.get_or_add([q[4], int((q[0].x + 512) / 128), int((q[0].z + 352) / 128)], []).append(q)
	for k: Array in J:
		var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_custom_data = true; m.use_colors = true; m.mesh = stadt.welt.netze["Mensch_%d" % k[0]]; m.instance_count = J[k].size()
		for i in J[k].size(): var q: Array = J[k][i]; m.set_instance_color(i, Color.WHITE); m.set_instance_transform(i, Transform3D(Basis(Vector3.UP, q[1]), q[0])); m.set_instance_custom_data(i, Color(0, 0, q[3], q[2] / 10.0))
		stadt.welt._mm(m, mat, 120.0)
## Eine benannte Figur
func figur(name_: String, p: Vector3, yaw: float, art: int, seed_: float, pose := 6) -> Dictionary:
	var n := stadt.welt.ding("Mensch_%d" % art, Color.WHITE, mat); n.multimesh.set_instance_custom_data(0, Color(0, 0, seed_, pose / 10.0)); n.transform = Transform3D(Basis(Vector3.UP, yaw), p); n.visibility_range_end = 160.0
	var F := {name = name_, p = p, yaw = yaw, art = art, seed = seed_, pose = pose, n = n, blick = true}; fest.append(F); return F
func pose(F: Dictionary, k: int) -> void: F.pose = k; (F.n as MultiMeshInstance3D).multimesh.set_instance_custom_data(0, Color(0, 0, F.seed, k / 10.0))
## Zuschauer in der Nähe jubeln; liefert die Anzahl
func jubel(c: Vector3, rad: float) -> int:
	var n := 0
	for q in alle: if not q.weg and q.pos.distance_to(c) < rad: q.pose = 5 if r.randf() < .6 else 2; q.pose_t = r.randf_range(1.6, 3.2); n += 1
	return n
