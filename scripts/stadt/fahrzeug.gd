class_name Fahrzeug
extends RefCounted
## Selbst gesteuerte Fahrzeuge: Autos, Boot, Hubschrauber. Eigene Bewegung auf Strahlen-Basis, passend zur Skate-Physik
const ART := {Limousine = [2.25, .91, 1.44, 26.0, 8.0], Taxi = [2.35, .92, 1.47, 27.0, 8.5], Polizei = [2.35, .92, 1.47, 32.0, 10.5], Sport = [2.15, .95, 1.17, 38.0, 13.0], Gelaendewagen = [2.4, 1.0, 1.84, 25.0, 8.0], Lieferwagen = [2.9, 1.04, 2.6, 21.0, 6.0], Bus = [5.9, 1.27, 3.2, 17.0, 4.0], Boot = [3.0, 1.1, 1.1, 21.0, 6.0], Heli = [2.2, 1.0, 2.9, 30.0, 9.0]}   ## halbe Länge, halbe Breite, Höhe, Spitze, Antrieb
var typ := "Limousine"
var p := Vector3.ZERO
var yaw := 0.0
var v := Vector3.ZERO
var up := Vector3.UP
var lenk := 0.0
var node: MultiMeshInstance3D
var extra: Array[MultiMeshInstance3D] = []
var col := Color(.5, .5, .5)
var stadt: Stadt
var drift := 0.0
var stoss := 0.0               ## Aufprall dieses Schritts (für Klang und Kamera)
var rot := 0.0                 ## Rotordrehzahl 0..1
var nick := 0.0
var roll := 0.0
var bv := 0.0
var alter := 0.0
var bleibt := false            ## Auftragsfahrzeug: wird nicht aufgeräumt
func maße() -> Array: return ART[typ]
func dir() -> Vector3: return Vector3(-sin(yaw), 0, -cos(yaw))
func seite() -> Vector3: return Vector3(cos(yaw), 0, -sin(yaw))
func pose() -> Transform3D:
	var f := dir(); f = (f - up * f.dot(up)).normalized(); return Transform3D(Basis(f.cross(up), up, -f) * Basis(Vector3.RIGHT, nick) * Basis(Vector3.BACK, roll), p)
func zeigen() -> void:
	node.transform = pose()
	if typ == "Heli" and extra.size() == 2: var t := pose(); extra[0].transform = t * Transform3D(Basis(Vector3.UP, rot_a), Vector3(0, 3.1, -.1)); extra[1].transform = t * Transform3D(Basis(Vector3.RIGHT, rot_a * 1.4), Vector3(.18, 2.35, 5.4))
var rot_a := 0.0
func ray(a: Vector3, b: Vector3) -> Dictionary: return stadt.sk.ray(a, b, 1)

## Ein Schritt am Steuer: gas −1..1, lenkung −1..1, Handbremse
func fahren(dt: float, gas: float, st: float, hb: bool, besetzt := true) -> void:
	var m := maße(); var f := dir(); var s := seite(); var vf := v.dot(f); var vs := v.dot(s); stoss = 0.0; alter = 0.0
	if not besetzt: gas = 0.0; st = 0.0
	lenk = lerpf(lenk, st, 1.0 - exp(-dt * (6.0 if absf(st) > .1 else 9.0))); var boden := boden_y != -INF
	if boden:
		if gas > 0: vf += (m[4] * gas * clampf(1.0 - vf / m[3], 0, 1) + (7.0 if vf < 0 else 0.0)) * dt
		elif gas < 0: vf += (-16.0 if vf > .5 else -m[4] * .6 * clampf(1.0 + vf / 8.0, 0, 1)) * -gas * dt
		else: vf = move_toward(vf, 0.0, (1.4 + absf(vf) * .05 + (8.0 if not besetzt else 0.0)) * dt)
		if hb: vf = move_toward(vf, 0.0, 9.0 * dt)
		var grip := 9.0 if not hb else 2.0; if absf(vs) > 5.0: grip *= .7
		vs *= exp(-dt * grip); drift = absf(vs)
		var w := lenk * clampf(absf(vf) / 5.0, 0, 1) * lerpf(2.1, .95, clampf(absf(vf) / m[3], 0, 1)) * (1.45 if hb else 1.0) * (1.0 if m[0] < 4 else .55); yaw -= w * dt * signf(vf + .001)
	f = dir(); s = seite(); v = f * vf + s * vs + Vector3.UP * v.y
	# Räder tasten den Boden ab
	var hs := 0.0; var n := 0; var q := []; v.y -= 14.0 * dt
	for o: Vector2 in [Vector2(-1, -1), Vector2(1, -1), Vector2(-1, 1), Vector2(1, 1)]:
		var a = p + s * o.x * m[1] * .82 - f * o.y * m[0] * .62; var h := ray(a + Vector3.UP * .75, a - Vector3.UP * .55)
		if h and h.normal.y > .5: hs += h.position.y; n += 1; q.append(h.position)
		else: q.append(a)
	if n >= 2:
		var ziel := hs / n; boden_y = ziel; if p.y <= ziel + .10: v.y = maxf(v.y, (ziel - p.y) * 14.0); p.y = lerpf(p.y, ziel, 1.0 - exp(-dt * 18.0))
		var nn: Vector3 = ((q[1] - q[2]) as Vector3).cross(q[0] - q[3]); if nn.y < 0: nn = -nn
		if n == 4 and nn.length() > .01: up = up.lerp(nn.normalized(), 1.0 - exp(-dt * 9.0)).normalized()
	else: boden_y = -INF; up = up.lerp(Vector3.UP, 1.0 - exp(-dt * 1.2)).normalized()
	nick = lerpf(nick, clampf(-gas * .025, -.04, .04) * float(n >= 2), 1.0 - exp(-dt * 5.0)); roll = lerpf(roll, -lenk * clampf(vf / 14.0, -1, 1) * .045, 1.0 - exp(-dt * 6.0))
	_waende(dt, m, .5, 1.05 if m[2] > 1.3 else .8); p += v * dt
	if p.y < -3.4: p.y = -3.4; v *= exp(-dt * 3.0); v.y = 0; nass = true
var boden_y := 0.0
var nass := false

## Kasten gegen Wände, Pfosten und andere Wagen: Strahlen aus den Ecken, zurückschieben und abprallen
func _waende(dt: float, m: Array, h0: float, h1: float) -> void:
	var f := dir(); var s := seite(); var schritt := Vector3(v.x, 0, v.z) * dt
	for h: float in [h0, h1]:
		for o: Array in [[-1.0, f, m[0]], [0.0, f, m[0]], [1.0, f, m[0]], [-1.0, -f, m[0]], [0.0, -f, m[0]], [1.0, -f, m[0]]]:
			var a: Vector3 = p + up * h + s * o[0] * m[1] * .92; var d: Vector3 = o[1]; var L: float = o[2] + maxf(schritt.dot(d), 0.0); var r := ray(a, a + d * L)
			if r and r.normal.y < .55: _prall(r, d, L - a.distance_to(r.position))
		for o: Array in [[-.8, s], [0.0, s], [.8, s], [-.8, -s], [0.0, -s], [.8, -s]]:
			var a: Vector3 = p + up * h + f * o[0] * m[0]; var d: Vector3 = o[1]; var L: float = m[1] + maxf(schritt.dot(d), 0.0); var r := ray(a, a + d * L)
			if r and r.normal.y < .55: _prall(r, d, L - a.distance_to(r.position))
func _prall(r: Dictionary, d: Vector3, tief: float) -> void:
	var n: Vector3 = r.normal; n.y = 0; n = n.normalized() if n.length() > .1 else -d; p += n * minf(tief, .25) * maxf(-n.dot(d), .2); var vn := v.dot(n)
	if vn < 0: stoss = maxf(stoss, -vn); v -= n * vn * 1.25; var dreh = (r.position - p).cross(n).y * -vn * .010; yaw += clampf(dreh, -.03, .03)
	if r.collider.has_meta("mv") and stoss > 1.0: stadt.verkehr.gerammt(int(r.collider.get_meta("mv")), stoss)

## Boot: gleitet auf dem Wasser, wippt, Kaimauern halten es auf
func schippern(dt: float, gas: float, st: float) -> void:
	var m := maße(); var f := dir(); var s := seite(); var vf := v.dot(f); var vs := v.dot(s); stoss = 0.0; lenk = lerpf(lenk, st, 1.0 - exp(-dt * 4.0))
	vf += (m[4] * gas * clampf(1.0 - vf * signf(gas) / (m[3] if gas > 0 else 5.0), 0, 1) - vf * .16) * dt; vs *= exp(-dt * 1.4); yaw -= lenk * dt * clampf(absf(vf) / 4.0, .15, 1) * 1.15 * (1.0 if vf > -.3 else -1.0); f = dir(); s = seite(); v = f * vf + s * vs; var t := Time.get_ticks_msec() * .001
	p.y = -2.55 + .07 * sin(t * 1.7 + p.x * .1) + .05 * sin(t * 2.3 + p.z * .13); nick = lerpf(nick, clampf(vf / 21.0, 0, 1) * .13 + sin(t * 1.5) * .02, 1.0 - exp(-dt * 2.5)); roll = lerpf(roll, -lenk * clampf(vf / 14.0, 0, 1) * .28 + sin(t * 1.1) * .03, 1.0 - exp(-dt * 3.0)); up = Vector3.UP
	_waende(dt, m, .4, .7); p += v * dt; var r := Vector2(p.x / 1060.0, p.z / 890.0)   # Fahrwasser endet an den Bojen vor dem anderen Ufer
	if r.length() > 1.0: var n := -Vector3(r.x / 1060.0, 0, r.y / 890.0).normalized(); v += n * dt * 40.0

## Hubschrauber: steigen, sinken, neigen, drehen
func fliegen(dt: float, vor: float, st: float, hoch: float, an := true) -> void:
	var m := maße(); rot = move_toward(rot, 1.0 if an else 0.0, dt * .5); rot_a = fmod(rot_a + rot * 34.0 * dt, TAU * 10.0); stoss = 0.0; lenk = lerpf(lenk, st, 1.0 - exp(-dt * 4.0)); var h := ray(p + Vector3.UP * 1.0, p - Vector3.UP * .25); boden_y = h.position.y if h else -INF
	if rot < .95 or not an: v = v.move_toward(Vector3.ZERO, dt * 6.0) if h else v + Vector3.DOWN * dt * 6.0
	else:
		var f := dir(); var am: float = 0.0 if h and hoch <= 0.0 else 1.0; var z = f * vor * (m[3] if vor > 0 else 12.0) * am + Vector3.UP * hoch * (9.5 if hoch > 0 else 7.5); v = v.lerp(z, 1.0 - exp(-dt * 1.15)); yaw -= lenk * dt * 1.25 * am
	nick = lerpf(nick, -vor * .30 * float(boden_y == -INF), 1.0 - exp(-dt * 2.0)); roll = lerpf(roll, -lenk * .28 * float(boden_y == -INF), 1.0 - exp(-dt * 2.4)); up = Vector3.UP; _waende(dt, m, 1.0, 2.6); p += v * dt
	h = ray(p + Vector3.UP * 1.4, p - Vector3.UP * .02)
	if h and h.normal.y > .5: if v.y < -4.0: stoss = -v.y
	if h and h.normal.y > .5: p.y = h.position.y; v.y = maxf(v.y, 0); v.x *= exp(-dt * 5.0); v.z *= exp(-dt * 5.0)
	if ray(p + Vector3.UP * 1.5, p + Vector3.UP * 3.4): v.y = minf(v.y, 0)
	p.y = clampf(p.y, -2.2, 210.0); p.x = clampf(p.x, -900, 900); p.z = clampf(p.z, -760, 760)
