class_name ChaseCam
extends Camera3D
## Verfolgerkamera im Stil der Klassiker: tief, nah, dreht über dem Coping mit

var sk: Skater
var rig: Rig
var dir := Vector3.RIGHT
var pos := Vector3.ZERO
var foc := Vector3.ZERO
var dist := 4.2
var hgt := 1.75
var title := true
var shake := 0.0
var tt := 0.0

func snap() -> void:
	dir = sk.fwd; dir.y = 0; dir = dir.normalized(); foc = sk.position + Vector3.UP * .95; pos = foc - dir * 4.2 + Vector3.UP * 1.0; title = false

func _process(dt: float) -> void:
	if sk == null: return
	if title:
		tt += dt; var a := tt * .055; var c := Vector3(-4 + sin(a) * 15, 3.6 + sin(a * 1.7) * .9, 6 + cos(a * .8) * 3.0); look_at_from_position(c, Vector3(4 + cos(a) * 9, 1.0, -5)); fov = 66; return
	shake = maxf(0, shake - dt * 2.5); var want := dir; var d := 3.55; var h := 1.45; var fp: Vector3 = sk.vis()[0]; var fup := .95; var rate := 5.0
	match sk.st:
		Skater.S.VERT, Skater.S.LIP: want = -sk.vert_n; d = 4.9; h = 1.3 if sk.vel.y > 0 else 2.3; rate = 3.4; fup = .7
		Skater.S.BAIL: fp = rig.rag_center(); fup = .35; d = 4.6; h = 1.9; rate = 0
		_:
			var v := sk.vel; v.y = 0
			if sk.up.y < .6: v = -Vector3(sk.up.x, 0, sk.up.z) * signf(sk.vel.y + .4) if absf(sk.vel.y) > .8 else dir
			if v.length() > .6: want = v.normalized()
			elif sk.st == Skater.S.GROUND: want = Vector3(sk.fwd.x, 0, sk.fwd.z).normalized()
			if sk.st == Skater.S.AIR: rate = 2.6; d = 4.0; h = 1.55
			if sk.st == Skater.S.GRIND: rate = 3.2; d = 3.9; want = want.rotated(Vector3.UP, .30)
	if _pipe(dt): return
	if want.length() > .1 and rate > 0:
		var an := dir.signed_angle_to(want, Vector3.UP); dir = dir.rotated(Vector3.UP, an * (1.0 - exp(-dt * rate)))
	dist = lerpf(dist, d + clampf(sk.speed() - 7, 0, 5) * .10, 1.0 - exp(-dt * 3.0)); hgt = lerpf(hgt, h, 1.0 - exp(-dt * 3.0)); var tf := fp + Vector3.UP * fup
	foc = foc.lerp(tf, 1.0 - exp(-dt * 16.0)); foc.x = tf.x + clampf(foc.x - tf.x, -.6, .6); foc.z = tf.z + clampf(foc.z - tf.z, -.6, .6)
	var want_p := foc - dir * dist + Vector3.UP * (hgt - .35); var q := sk.ray(foc, want_p + (want_p - foc).normalized() * .25)
	if q: want_p = foc + (want_p - foc).normalized() * maxf(foc.distance_to(q.position) - .28, .7)
	var g := sk.ray(want_p + Vector3.UP * .9, want_p - Vector3.UP * .35)
	if g and g.normal.y > .3 and want_p.y < g.position.y + .35: want_p.y = g.position.y + .35
	if tf.x < 32.0: want_p = want_p.clamp(Vector3(-31.6, -.8, -18.55), Vector3(31.7, 7.7, 18.55))
	else: want_p = want_p.clamp(Vector3(32.75, -2.4, -21.6), Vector3(71.6, 14, 21.6))
	pos = want_p; var look := foc + dir * .8 + Vector3.UP * .12
	if shake > 0: look += Vector3(sin(tt * 91), cos(tt * 77), 0) * shake * .05
	tt += dt
	if pos.distance_to(look) > .2: look_at_from_position(pos, look)
	fov = lerpf(fov, 64 + clampf(sk.speed() - 6, 0, 8) * 1.3, 1.0 - exp(-dt * 4.0))

## Halfpipe: ruhige Seitenansicht mit beiden Copings im Bild (Taste C wechselt)
var pipe := 0.0
var pipe_on := true
func _pipe(dt: float) -> bool:
	var p: Vector3 = sk.vis()[0]; var inside := pipe_on and absf(p.x) < 7.2 and p.z > 9.9 and p.z < 18.2 and (sk.up.y < .97 or sk.st == Skater.S.VERT or absf(sk.vel.x) > absf(sk.vel.z) * 1.4) and sk.st != Skater.S.BAIL
	if sk.st == Skater.S.BAIL and pipe > .5: inside = true; p = rig.rag_center()
	pipe = clampf(pipe + (dt * 2.2 if inside else -dt * 1.8), 0, 1)
	if pipe <= 0: return false
	var w := smoothstep(0, 1, pipe); var side := Vector3(p.x * .62, 1.9 + maxf(p.y - 1.6, 0) * .62, clampf(p.z - 6.6, 5.9, 9.2)); var tgt := Vector3(p.x * .88, clampf(p.y * .84 + .75, 1.1, 6.4), lerpf(14.0, p.z, .6)); foc = foc.lerp(p + Vector3.UP * .9, 1.0 - exp(-dt * 16.0))
	pipe_eye = side if pipe_eye == Vector3.ZERO else pipe_eye.lerp(side, 1.0 - exp(-dt * 6.0)); pipe_tgt = tgt if pipe_tgt == Vector3.ZERO else pipe_tgt.lerp(tgt, 1.0 - exp(-dt * 10.0))
	var back := foc - dir * dist + Vector3.UP * hgt
	if back.z > 9.0 and w < 1.0: back.z = lerpf(back.z, 8.0, w)
	pos = back.lerp(pipe_eye, w); tt += dt; look_at_from_position(pos, (foc + dir * .8).lerp(pipe_tgt, w)); fov = lerpf(fov, 54.0, 1.0 - exp(-dt * 4.0))
	# Verfolgerrichtung schon passend zur Ausfahrt drehen
	var v := Vector3(sk.vel.x, 0, sk.vel.z)
	if v.length() > 1: dir = dir.slerp(v.normalized(), 1.0 - exp(-dt * 2.0)) if dir.dot(v.normalized()) > -.98 else dir.rotated(Vector3.UP, .05)
	return true
var pipe_eye := Vector3.ZERO
var pipe_tgt := Vector3.ZERO
