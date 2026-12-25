class_name Verkehr
extends Node3D
## Autoverkehr auf dem Straßenraster, Ampeln, Busse, geparkte Leihwagen und feste Körper für alles, was in der Nähe fährt
const AV := [-420.0, -300.0, -180.0, -60.0, 60.0, 180.0, 300.0, 420.0]
const ST := [-300.0, -240.0, -180.0, -120.0, -60.0, 0.0, 60.0, 120.0, 180.0, 240.0, 300.0]
const DIR := [Vector3(0, 0, -1), Vector3(1, 0, 0), Vector3(0, 0, 1), Vector3(-1, 0, 0)]
const N := 44
const FARBE := [Color(.80, .80, .78), Color(.20, .21, .23), Color(.95, .95, .93), Color(.55, .57, .60), Color(.72, .12, .10), Color(.12, .25, .55), Color(.14, .33, .24), Color(.45, .36, .26), Color(.86, .60, .15), Color(.38, .10, .14)]
const HALT := [["Backsteinviertel", -300.0, 90.0, 0], ["Westend", -300.0, -150.0, 0], ["Park Nord", -120.0, -240.0, 1], ["Museum", 180.0, -90.0, 2], ["Große Kreuzung", 180.0, 150.0, 2], ["Bankplatz", 0.0, 240.0, 3], ["Kirchplatz", -240.0, 240.0, 3]]
class Auto:
	var typ := "Limousine"
	var col := Color.WHITE
	var i := 0
	var j := 0
	var d := 0
	var nd := 0
	var a := Vector3.ZERO     ## Stück: Anfang, Kurvenpunkt, Ende
	var c := Vector3.ZERO
	var b := Vector3.ZERO
	var L := 1.0
	var kurve := false
	var s := 0.0
	var v := 0.0
	var vm := 11.0
	var acc := 0.0
	var pos := Vector3.ZERO
	var f := Vector3.FORWARD
	var halt := 0.0
	var idx := 0
	var mv := -1
	var hupe := 0.0
	var steht := 0.0
	var bus := -1            ## nächste Haltestelle
	var weg := false
	func at(x: float) -> Vector3:
		var k := clampf(x / L, 0, 1); return a.lerp(c, k).lerp(c.lerp(b, k), k) if kurve else a.lerp(b, k)
	func rich(x: float) -> Vector3:
		if not kurve: return (b - a) / L
		var k := clampf(x / L, 0, 1); return ((c - a) * (1.0 - k) + (b - c) * k).normalized()
var stadt: Stadt
var autos: Array[Auto] = []
var mm := {}                    ## Typ -> MultiMesh
var tick := 0
var zeit := 0.0
var licht: ShaderMaterial
var park: Array = []            ## [Typ, Ort, Winkel, Farbe, Multimesh, Nummer, weg]
var park_z := {}
var eigene: Array[Fahrzeug] = []
var pool: Array[Dictionary] = []
var r := RandomNumberGenerator.new()
var dichte := 1.0

func start(s: Stadt) -> void:
	stadt = s; r.seed = 9; var W := s.welt
	for t: Array in [["Limousine", 20], ["Taxi", 14], ["Sport", 5], ["Gelaendewagen", 8], ["Lieferwagen", 6], ["Polizei", 3], ["Bus", 3]]:
		var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_custom_data = true; m.use_colors = true; m.mesh = W.netze[t[0]]; m.instance_count = t[1]; mm[t[0]] = m; var mi := W._mm(m, W.dmat, 0.0); mi.custom_aabb = AABB(Vector3(-600, -10, -500), Vector3(1200, 80, 1000))
		for i in t[1]: m.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ZERO), Vector3.ZERO)); m.set_instance_color(i, Color.WHITE)
	var vert := {}; for k: String in mm: vert[k] = 0
	for i in N + 3:
		var q := Auto.new(); q.typ = "Bus" if i >= N else ["Limousine", "Limousine", "Limousine", "Taxi", "Taxi", "Gelaendewagen", "Lieferwagen", "Limousine", "Taxi", "Sport", "Gelaendewagen"][i % 11]
		if i in [7, 29]: q.typ = "Polizei"
		if vert[q.typ] >= mm[q.typ].instance_count: q.typ = "Limousine"; if vert[q.typ] >= 20: continue
		q.idx = vert[q.typ]; vert[q.typ] += 1; q.col = Color(.93, .66, .08) if q.typ == "Taxi" else (Color(.90, .90, .88) if q.typ == "Polizei" else (Color(.10, .28, .60) if q.typ == "Bus" else (Color(.95, .95, .93) if q.typ == "Lieferwagen" else FARBE[r.randi() % 10]))); q.vm = r.randf_range(9.0, 12.5) if q.typ != "Bus" else 9.0
		(mm[q.typ] as MultiMesh).set_instance_custom_data(q.idx, Color(sqrt(q.col.r), sqrt(q.col.g), sqrt(q.col.b), r.randf())); autos.append(q)
		if q.typ == "Bus": q.i = 1; q.j = [9, 1, 5][i - N]; q.d = 0; q.bus = 0; _bus_start(q, i - N)
		else: q.weg = true
	_parker(); _ampeln(); _halte(); _pool()

# ================================================================ Raster
static func da(i: int, j: int, d: int) -> bool:   ## führt von Kreuzung (i, j) eine Straße in Richtung d?
	var i2 = i + [0, 1, 0, -1][d]; var j2 = j + [-1, 0, 1, 0][d]
	if i2 < 0 or i2 > 7 or j2 < 0 or j2 > 10 or not kreuz(i, j) or not kreuz(i2, j2): return false
	if d % 2 == 0 and i == 3 and mini(j, j2) >= 1 and maxi(j, j2) <= 4: return false
	if d % 2 == 1 and (j == 2 or j == 3) and mini(i, i2) >= 2 and maxi(i, i2) <= 4: return false
	return true
static func kreuz(i: int, j: int) -> bool: return not (i == 3 and (j == 2 or j == 3))
static func spur(i: int, j: int, d: int, ende: bool) -> Vector3:   ## Anfang oder Ende der Fahrspur von (i, j) in Richtung d
	var i2: int = i + [0, 1, 0, -1][d]; var j2: int = j + [-1, 0, 1, 0][d]; var x: float = AV[i2 if ende else i]; var z: float = ST[j2 if ende else j]; var g := (10.4 if d % 2 == 0 else 13.4) * (-1.0 if ende else 1.0); var q = Vector3(x, 0, z) + DIR[d] * g; return q + Vector3(-DIR[d].z, 0, DIR[d].x) * (2.7 if d % 2 == 0 else 2.5)
func phase(i: int, j: int) -> float: return fposmod(zeit + i * 3.0 + j * 5.0, 24.0)
func gruen(i: int, j: int, d: int) -> bool: var p := phase(i, j); return p < 9.5 if d % 2 == 0 else (p > 12.0 and p < 21.5)
## Dürfen Fußgänger quer zur Richtung d gehen?
func geh(i: int, j: int, d: int) -> bool: var p := phase(i, j); return p > 12.0 and p < 18.0 if d % 2 == 0 else p < 6.0
func _gerade(q: Auto) -> void: q.kurve = false; q.a = spur(q.i, q.j, q.d, false); q.b = spur(q.i, q.j, q.d, true); q.L = q.a.distance_to(q.b); q.nd = _wahl(q)
func _wahl(q: Auto) -> int:
	var i2: int = q.i + [0, 1, 0, -1][q.d]; var j2: int = q.j + [-1, 0, 1, 0][q.d]
	if q.typ == "Bus": return _bus_wahl(i2, j2, q.d)
	var o: Array[int] = []
	for t: int in [0, 0, 0, 1, 3]: if da(i2, j2, (q.d + t) % 4): o.append((q.d + t) % 4)
	return o[r.randi() % o.size()] if o else (q.d + 2) % 4
func _weiter(q: Auto) -> void:
	if q.kurve: q.d = q.nd; _gerade(q)
	else:
		var i2: int = q.i + [0, 1, 0, -1][q.d]; var j2: int = q.j + [-1, 0, 1, 0][q.d]; q.i = i2; q.j = j2; q.a = q.b; q.b = spur(i2, j2, q.nd, false); q.kurve = true; var f: Vector3 = DIR[q.d]; var g: Vector3 = DIR[q.nd]
		if absf(f.dot(g)) > .9: q.c = (q.a + q.b) * .5
		else: q.c = q.a + f * (q.b - q.a).dot(f)
		q.L = maxf(q.a.distance_to(q.c) * .62 + q.c.distance_to(q.b) * .62, q.a.distance_to(q.b))

# ================================================================ Busse: feste Ringlinie, sieben Haltestellen
func _bus_wahl(i: int, j: int, d: int) -> int:
	if i == 1 and j == 1: return 1
	if i == 5 and j == 1: return 2
	if i == 5 and j == 9: return 3
	if i == 1 and j == 9: return 0
	return d
func _bus_start(q: Auto, k: int) -> void:
	var s0: Array = [[1, 8, 0], [3, 1, 1], [5, 6, 2]][k]; q.i = s0[0]; q.j = s0[1]; q.d = s0[2]; q.s = 0; q.v = 5; _gerade(q)
func _bus_halt(q: Auto) -> float:   ## Strecke bis zur Haltestelle auf diesem Stück, sonst −1
	if q.kurve: return -1.0
	for h in HALT.size():
		var H: Array = HALT[h]
		if H[3] != q.d: continue
		var x := Vector3(H[1], 0, H[2]); var e := (x - q.a).dot(q.f) if q.f.length() > .5 else 0.0; var quer := absf((x - q.a).dot(Vector3(-q.f.z, 0, q.f.x)))
		if quer < 6.0 and e > 0 and e < q.L: q.bus = h; return e - 1.0
	return -1.0
func halt_ort(h: int) -> Vector3: var H: Array = HALT[h]; var d: Vector3 = DIR[H[3]]; return Vector3(H[1], .16, H[2]) + Vector3(-d.z, 0, d.x) * (9.0 if H[3] % 2 == 0 else 6.0)
func _halte() -> void:
	var L := []
	for h in HALT.size(): var d: Vector3 = DIR[HALT[h][3]]; L.append(Transform3D(Basis(Vector3.UP, atan2(-d.x, -d.z)), halt_ort(h) + d * 4.0))
	stadt.welt.streu("Haltestelle", L, 200.0)

# ================================================================ Schritt
func _physics_process(dt: float) -> void:
	if stadt == null or not stadt.lebt: return
	tick += 1; zeit += dt; var c := stadt.ort(); var sp := stadt.tempo()
	for n in autos.size():
		var q := autos[n]; q.acc += dt
		if q.mv >= 0 or (tick + n) % 4 == 0: _schritt(q, q.acc, c, sp); q.acc = 0.0
	for e in eigene:
		if e != stadt.wagen: e.alter += dt; if e.typ != "Boot" and e.typ != "Heli" and e.v.length() > .15: e.fahren(dt, 0, 0, true, false); e.zeigen()
	if tick % 18 == 0: _zuteilen(c)
	for k in pool.size(): _koerper(k, dt)
func _schritt(q: Auto, dt: float, c: Vector3, sp: Vector3) -> void:
	var fern := q.pos.distance_squared_to(c)
	if (q.weg or fern > 240.0 * 240.0) and q.typ != "Bus": _neu(q, c); return
	if q.weg: return
	var ziel := q.vm if not q.kurve else minf(q.vm, 6.5 if q.d != q.nd else 9.0); var platz := 99.0; q.f = q.rich(q.s); q.pos = q.at(q.s); var hl: float = Fahrzeug.ART[q.typ][0]
	if not q.kurve:
		var i2: int = q.i + [0, 1, 0, -1][q.d]; var j2: int = q.j + [-1, 0, 1, 0][q.d]
		if not gruen(i2, j2, q.d): platz = q.L - q.s - hl
		if q.nd != q.d: ziel = minf(ziel, 5.0 + maxf(q.L - q.s, 0) * .45)
		if q.typ == "Bus":
			var e := _bus_halt(q)
			if e > 0 and q.halt >= 0:
				if e - q.s < 60 and e > q.s - 1.0: platz = minf(platz, maxf(e + .25 - q.s, 0.0))
				if absf(e - q.s) < 1.6 and q.v < .5: q.v = 0.0; q.halt += dt; if q.halt > 9.0: q.halt = -1.0; Sfx.play("tuer", -16) 
			elif e > 0 and q.s > e + 4.0: q.halt = 0.0
			elif e < 0: q.halt = 0.0
	var links := Vector3(q.f.z, 0, -q.f.x)
	for o in autos:
		if o == q or o.weg: continue
		var e := o.pos - q.pos; var x := e.dot(q.f)
		if x > 0 and x < 26.0 and absf(e.dot(links)) < 1.9 and o.f.dot(q.f) > -.3: platz = minf(platz, x - hl - Fahrzeug.ART[o.typ][0] - 1.2)
	var im_weg := false; var u := c - q.pos; var ux := u.dot(q.f)
	if ux > 0 and ux < 22.0 and absf(u.dot(links)) < 1.5 + stadt.breite() and u.y < 2.2 and u.y > -1.5: platz = minf(platz, ux - hl - 1.6 - stadt.laenge()); im_weg = true
	for e in eigene:
		if e == stadt.wagen or absf(e.p.y - q.pos.y) > 2.5: continue
		var w := e.p - q.pos; var x := w.dot(q.f)
		if x > 0 and x < 22.0 and absf(w.dot(links)) < 2.0: platz = minf(platz, x - hl - 3.6)
	if platz < 99.0: ziel = minf(ziel, sqrt(maxf(platz, 0.0) * 2.0 * 4.5))
	q.v = move_toward(q.v, ziel, (3.2 if ziel > q.v else 9.0) * dt); q.steht = q.steht + dt if q.v < .3 else 0.0; q.hupe -= dt
	if im_weg and q.v < 3.0 and q.hupe < 0 and platz < 5.0 and stadt.wagen == null: q.hupe = r.randf_range(3.5, 7.0); stadt.klang("hupe", q.pos, -5, r.randf_range(.85, 1.15))
	q.s += q.v * dt
	if q.s >= q.L: q.s -= q.L; _weiter(q)
	q.pos = q.at(q.s); q.f = q.rich(q.s)
## Neu einsetzen: außer Sicht, aber nicht zu weit weg
func _neu(q: Auto, c: Vector3) -> void:
	q.weg = true
	if r.randf() > .25 * dichte or c.y < -3.0: return
	var i := r.randi() % 8; var j := r.randi() % 11; var d := r.randi() % 4
	if not da(i, j, d): return
	q.i = i; q.j = j; q.d = d; q.s = r.randf_range(0, 20); q.v = 7.0; _gerade(q); var p := q.at(q.s); var e := p.distance_to(c)
	if e < 70.0 or e > 215.0: return
	var bl := stadt.blick(); if e < 150.0 and (p - c).normalized().dot(bl) > .55: return
	for o in autos: if o != q and not o.weg and o.pos.distance_squared_to(p) < 140.0: return
	q.weg = false; q.pos = p; q.f = q.rich(q.s)
func _process(_dt: float) -> void:
	if stadt == null: return
	for q in autos:
		var m: MultiMesh = mm[q.typ]
		if q.weg: m.set_instance_transform(q.idx, Transform3D(Basis.from_scale(Vector3.ZERO), Vector3(0, -50, 0))); continue
		var s := q.s + q.v * (q.acc + Engine.get_physics_interpolation_fraction() / 120.0); var f := q.rich(s); m.set_instance_transform(q.idx, Transform3D(Basis(Vector3(-f.z, 0, f.x), Vector3.UP, -f), q.at(s)))
	licht.set_shader_parameter("t", zeit)

# ================================================================ Feste Körper für die nächsten Fahrzeuge
func _pool() -> void:
	for k in 14:
		var m := Level.Mover.new(); m.node = Node3D.new(); m.body = StaticBody3D.new(); add_child(m.node); add_child(m.body); m.body.set_meta("surf", "metal"); m.body.set_meta("mv", stadt.movers.size()); m.fling = 1.0; var sh := []
		for i in 2: var cs := CollisionShape3D.new(); var b := BoxShape3D.new(); cs.shape = b; m.body.add_child(cs); sh.append(cs)
		stadt.movers.append(m); pool.append({m = m, sh = sh, wer = null, typ = "", id = stadt.movers.size() - 1}); m.set_to(Transform3D(Basis.IDENTITY, Vector3(0, -200 - k * 5, 0))); m.set_to(m.t1)
func _zuteilen(c: Vector3) -> void:
	var L := []
	for q in autos: if not q.weg: var e := q.pos.distance_squared_to(c); if e < 3600.0: L.append([e, q])
	for e in eigene: if e != stadt.wagen: var d := e.p.distance_squared_to(c); if d < 3600.0: L.append([d * .5, e])
	for q: Array in parker_nah(c, 34.0): L.append([(q[1] as Vector3).distance_squared_to(c), q])
	for w: Dictionary in stadt.bahn.wagen: var d: float = (w.t as Transform3D).origin.distance_squared_to(c); if d < 4900.0: L.append([d, w])
	L.sort_custom(func(a: Array, b: Array) -> bool: return a[0] < b[0]); L.resize(mini(L.size(), pool.size())); var soll := L.map(func(a: Array) -> Variant: return a[1])
	for P in pool:
		var drin := false
		for w: Variant in soll: if is_same(w, P.wer): drin = true; break
		if P.wer != null and not drin: _los(P)
	for w: Variant in soll:
		var schon := false; for P in pool: if is_same(P.wer, w): schon = true; break
		if schon: continue
		for P in pool:
			if P.wer == null:
				P.wer = w; var ty: String = w.typ if w is Auto or w is Fahrzeug else (w[0] if w is Array else "UWagen"); if w is Auto: w.mv = P.id
				if ty != P.typ: _form(P, ty)
				var t := _lage(w); P.m.set_to(t); P.m.set_to(t); break
func _los(P: Dictionary) -> void:
	if P.wer is Auto: P.wer.mv = -1
	if stadt.sk.mover == P.id: stadt.sk.mover = -1
	P.wer = null; var t := Transform3D(Basis.IDENTITY, Vector3(0, -200, 0)); P.m.set_to(t); P.m.set_to(t)
func _form(P: Dictionary, ty: String) -> void:
	P.typ = ty; var a: CollisionShape3D = P.sh[0]; var b: CollisionShape3D = P.sh[1]
	if ty == "UWagen": (a.shape as BoxShape3D).size = Vector3(2.9, 3.0, 18.0); a.position = Vector3(0, 2.1, 0); (b.shape as BoxShape3D).size = Vector3(2.2, .3, 18.0); b.position = Vector3(0, 3.45, 0); return
	var m: Array = Fahrzeug.ART[ty]; var hoch: bool = ty in ["Bus", "Lieferwagen", "Gelaendewagen"]; var hh: float = (m[2] - .25 if hoch else {Sport = .62, Boot = .9, Heli = 1.6}.get(ty, .74)); (a.shape as BoxShape3D).size = Vector3(m[1] * 2.0, hh, m[0] * 2.0 - (1.6 if ty in ["Lieferwagen", "Gelaendewagen"] else 0.0)); a.position = Vector3(0, .25 + hh * .5, .8 if ty in ["Lieferwagen", "Gelaendewagen"] else 0.0)
	if ty in ["Lieferwagen", "Gelaendewagen"]: (b.shape as BoxShape3D).size = Vector3(m[1] * 2.0, .85, m[0] * 2.0); b.position = Vector3(0, .68, 0)
	elif ty in ["Bus"]: (b.shape as BoxShape3D).size = Vector3(1.8, .2, 4.0); b.position = Vector3(0, 3.1, .5)
	else: (b.shape as BoxShape3D).size = Vector3(m[1] * 1.5, .5, m[0] * .82); b.position = Vector3(0, m[2] - .25, .35)
func _lage(w: Variant) -> Transform3D:
	if w is Auto: return Transform3D(Basis(Vector3(-w.f.z, 0, w.f.x), Vector3.UP, -w.f), w.pos)
	if w is Fahrzeug: return w.pose()
	if w is Array: return Transform3D(Basis(Vector3.UP, w[2]), w[1])
	return w.t
func _koerper(k: int, _dt: float) -> void:
	var P := pool[k]
	if P.wer == null: return
	if P.wer is Array and P.wer[6]: _los(P); return
	if P.wer is Array: return
	P.m.set_to(_lage(P.wer))
func gerammt(id: int, st: float) -> void:
	for P in pool:
		if P.id == id and P.wer is Auto: P.wer.v = 0.0; P.wer.steht = 0.0; if st > 5.0: stadt.klang("hupe", P.wer.pos, -4, .9)

# ================================================================ Geparkte Leihwagen
func _parker() -> void:
	var rr := RandomNumberGenerator.new(); rr.seed = 44; var J := {}
	for i in 8:
		for sd: float in [-1.0, 1.0]:
			for j in 10:
				if not da(i, j, 2): continue
				var z: float = ST[j] + 17.0
				while z < ST[j + 1] - 17.0:
					var x: float = AV[i] + sd * 6.85; var frei := true
					for h: Array in HALT: if h[3] % 2 == 0 and absf(h[1] - AV[i]) < 1 and absf(h[2] - z) < 13.0: frei = false
					if absf(x - (60.0 + (z + 60.0) * .8)) < 15.0: frei = false
					if frei and rr.randf() < .52:
						var ty: String = ["Limousine", "Limousine", "Gelaendewagen", "Limousine", "Sport", "Lieferwagen", "Limousine", "Gelaendewagen"][rr.randi() % 8]; var q := [ty, Vector3(x + rr.randf_range(-.12, .12), 0, z), (0.0 if sd > 0 else PI) + rr.randf_range(-.03, .03), FARBE[rr.randi() % 10] if ty != "Lieferwagen" else Color(.92, .92, .9), null, 0, false]; park.append(q); J.get_or_add([ty, int((x + 512) / 128), int((z + 352) / 128)], []).append(q); park_z.get_or_add(Vector2i(floori(x / 32), floori(z / 32)), []).append(q)
					z += rr.randf_range(6.3, 8.5)
	for k: Array in J:
		var L: Array = J[k]; var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_custom_data = true; m.use_colors = true; m.mesh = stadt.welt.netze[k[0]]; m.instance_count = L.size()
		for n in L.size(): var q: Array = L[n]; q[4] = m; q[5] = n; m.set_instance_transform(n, Transform3D(Basis(Vector3.UP, q[2]), q[1])); m.set_instance_color(n, Color.WHITE); m.set_instance_custom_data(n, Color(sqrt(q[3].r), sqrt(q[3].g), sqrt(q[3].b), rr.randf()))
		stadt.welt._mm(m, stadt.welt.dmat, 190.0)
func parker_nah(c: Vector3, rad: float) -> Array:
	var o := []; var x0 := floori((c.x - rad) / 32); var z0 := floori((c.z - rad) / 32)
	for x in range(x0, floori((c.x + rad) / 32) + 1):
		for z in range(z0, floori((c.z + rad) / 32) + 1):
			for q: Array in park_z.get(Vector2i(x, z), []): if not q[6] and (q[1] as Vector3).distance_squared_to(c) < rad * rad: o.append(q)
	return o
func ausparken(q: Array) -> Fahrzeug:
	q[6] = true; (q[4] as MultiMesh).set_instance_transform(q[5], Transform3D(Basis.from_scale(Vector3.ZERO), Vector3(0, -80, 0)))
	for P in pool: if is_same(P.wer, q): _los(P)
	return neu(q[0], q[1], q[2], q[3])
func neu(ty: String, p: Vector3, yaw: float, col: Color) -> Fahrzeug:
	var e := Fahrzeug.new(); e.typ = ty; e.p = p; e.yaw = yaw; e.col = col; e.stadt = stadt; e.node = stadt.welt.ding(ty, col); e.boden_y = p.y
	if ty == "Heli": e.extra = [stadt.welt.ding("Rotor", col), stadt.welt.ding("Heckrotor", col)]
	e.zeigen(); eigene.append(e); var auto := eigene.filter(func(x: Fahrzeug) -> bool: return not x.typ in ["Boot", "Heli"] and x != stadt.wagen and x != e and not x.bleibt)
	if auto.size() > 5: auto.sort_custom(func(a: Fahrzeug, b: Fahrzeug) -> bool: return a.p.distance_to(stadt.ort()) > b.p.distance_to(stadt.ort())); if auto[0].p.distance_to(stadt.ort()) > 60.0: weg(auto[0])
	return e
func weg(e: Fahrzeug) -> void:
	for P in pool: if is_same(P.wer, e): _los(P)
	e.node.queue_free(); for x in e.extra: x.queue_free()
	eigene.erase(e)

# ================================================================ Ampeln: Lichter als eigene Scheiben, Farbe im Shader
func _ampeln() -> void:
	licht = ShaderMaterial.new(); licht.shader = load("res://shaders/stadt_ampel.gdshader"); var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for z: float in [-3.2, -5.1]:
		for k in 3:
			for w in 8:
				var a := TAU * w / 8; var b := TAU * (w + 1) / 8; var c := Vector3(-.185, 5.44 - k * .265, z)
				for q: Vector3 in [c, c + Vector3(0, sin(a), cos(a)) * .10, c + Vector3(0, sin(b), cos(b)) * .10]: st.set_uv(Vector2(k, 0)); st.add_vertex(q)
	var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_custom_data = true; m.mesh = st.commit(); var f := stadt.welt.moebel; var o: int = stadt.welt.info.moebel.Ampel[0]; var n: int = stadt.welt.info.moebel.Ampel[1]; m.instance_count = n
	for i in n:
		var k := (o + i) * 6; var x := f[k]; var z := f[k + 2]; var ii := 0; var jj := 0
		for t in 8: if absf(AV[t] - x) < absf(AV[ii] - x): ii = t
		for t in 11: if absf(ST[t] - z) < absf(ST[jj] - z): jj = t
		m.set_instance_transform(i, Transform3D(Basis(Vector3.UP, f[k + 3]), Vector3(x, f[k + 1], z))); m.set_instance_custom_data(i, Color(fposmod(ii * 3.0 + jj * 5.0, 24.0) / 24.0, 0, 0, 0))
	var mi := MultiMeshInstance3D.new(); mi.multimesh = m; mi.material_override = licht; add_child(mi)
