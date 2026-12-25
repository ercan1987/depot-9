class_name ChaseCam
extends Camera3D
## Verfolgerkamera im Stil der Klassiker: tief, nah, dreht über dem Coping mit

const VIEW := 11               ## Wände, Glas und reine Sichtsperren
var sk: Skater
var rig: Rig
var level: Level
var tr := 0.0                  ## Anteil der Achterbahnkamera
var tr_eye := Vector3.ZERO
var tr_at := Vector3.ZERO
var tr_up := Vector3.UP
var dir := Vector3.RIGHT
var pos := Vector3.ZERO
var foc := Vector3.ZERO
var dist := 4.2
var hgt := 1.75
var title := true
var shake := 0.0
var tt := 0.0

var yaw := 0.0                 ## Blickrichtung als Winkel mit eigener Geschwindigkeit (weich, ohne Ruck)
var yv := 0.0
var fy := 0.0
var fyv := 0.0
var cd := 1.0                  ## Anteil des freien Abstands (Wände)
var roll := 0.0
var lead := 0.0
var lift := 0.0

func snap() -> void:
	dir = sk.fwd; dir.y = 0; dir = dir.normalized(); yaw = atan2(dir.x, dir.z); yv = 0; foc = sk.position + Vector3.UP * .95; fy = foc.y; fyv = 0; cd = .4; block_t = 0; swing = 0; swing_to = 0; swing_t = 0; pipe_k = 1.0; pos = foc - dir * 4.2 + Vector3.UP * 1.0; title = false; pipe = 0; pipe_eye = Vector3.ZERO; pipe_tgt = Vector3.ZERO

func _process(dt: float) -> void:
	if sk == null: return
	if title:
		tt += dt; _title_skip(); var tc := level.title_cam(tt); look_at_from_position(tc[0], tc[1]); fov = 66; return
	dt = minf(dt, .05); shake = maxf(0, shake - dt * 2.5); tt += dt; var want := dir; var d := 3.6; var h := 1.45; var fp: Vector3 = sk.vis()[0]; var fup := .95; var rate := 4.6
	match sk.st:
		Skater.S.VERT, Skater.S.LIP: want = -sk.vert_n; d = 4.9; h = 1.3 if sk.vel.y > 0 else 2.3; rate = 3.4; fup = .7
		Skater.S.BAIL: fp = rig.rag_center(); fup = .30; d = 4.3; h = 1.7; rate = 0
		_:
			var v := sk.vel; v.y = 0
			if sk.up.y < .6: v = -Vector3(sk.up.x, 0, sk.up.z) * signf(sk.vel.y + .4) if absf(sk.vel.y) > .8 else dir
			if v.length() > .6: want = v.normalized()
			elif sk.st == Skater.S.GROUND: want = Vector3(sk.fwd.x, 0, sk.fwd.z).normalized()
			if sk.st == Skater.S.AIR: rate = 3.0; d = 4.1 if sk.ghost <= 0 else 5.6; h = 1.55
			if sk.st == Skater.S.RIDE and not level.on_track(): var rc := level.ride_cam(); rate = 5.6; d = rc.x; h = rc.y; fup = rc.z
			if sk.st == Skater.S.FOOT: var fc: Array = level.foot_cam(); d = fc[0]; h = fc[1]; fup = fc[2]; rate = fc[3]; yaw += fc[4] * dt
			if sk.st == Skater.S.RIDE and level.abenteuer(): yaw += level.foot_cam()[4] * dt
			if sk.st == Skater.S.GRIND: rate = 3.2; d = 3.9; want = want.rotated(Vector3.UP, .30)
	var pw := _pipe(dt)
	# Kamera schaut leicht in die Kurve
	lead = lerpf(lead, sk.steer if sk.st == Skater.S.GROUND else 0.0, 1.0 - exp(-dt * 4.0)); want = want.rotated(Vector3.UP, -lead * .16)
	if want.length() > .1:
		var e := angle_difference(yaw, atan2(want.x, want.z)); var w := rate * 1.55; yv += (e * w * w * float(rate > 0) - yv * 2.0 * w) * dt if rate > 0 else -yv * minf(dt * 6.0, 1.0); yv = clampf(yv, -5.5, 5.5); yaw += yv * dt
	dir = Vector3(sin(yaw), 0, cos(yaw))
	dist = lerpf(dist, d * [.80, 1.0, 1.28][Opt.cam] + clampf(sk.speed() - 7, 0, 6) * .10, 1.0 - exp(-dt * 2.6)); hgt = lerpf(hgt, h * [.88, 1.0, 1.2][Opt.cam], 1.0 - exp(-dt * 2.6)); var tf := fp + Vector3.UP * fup
	# Höhe federt nach, seitlich bleibt der Skater fest im Bild
	var wy := 11.0; fyv += ((tf.y - fy) * wy * wy - fyv * 2.0 * wy) * dt; fy += fyv * dt; fy = clampf(fy, tf.y - .9, tf.y + .9)
	if sk.st == Skater.S.BAIL: foc = foc.lerp(tf, 1.0 - exp(-dt * 9.0)); fy = foc.y
	else: foc = Vector3(tf.x, fy, tf.z)
	var free_ride: bool = (sk.mover >= 0 and level.movers[sk.mover].hold) or tr > .6   # in Gondel, Schiff und Achterbahn stören vorbeiziehende Streben nicht
	# Blickpunkt, der sicher vor jeder Wand liegt: Hüfte des Skaters, etwas von der Fläche weg
	var hip: Vector3 = fp + sk.vis()[1] * .40 + Vector3.UP * .30 if sk.st != Skater.S.BAIL else foc
	if not free_ride: var hd := sk.ray(hip, hip + Vector3.UP * .55, VIEW); hip.y += .45 if hd.is_empty() else maxf(hip.distance_to(hd.position) - .15, 0.0)
	_choose_side(dt, hip, free_ride); var cdir := dir.rotated(Vector3.UP, swing); var up_k := smoothstep(.55, .18, cd)   # wird es eng, schaut die Kamera von oben
	var want_p := foc - cdir * dist + Vector3.UP * (hgt - .35 + up_k * .9); var full := hip.distance_to(want_p); var u := (want_p - hip) / full
	var free := _clear(hip, want_p) / full if not free_ride else 1.0; block_t = block_t + dt if free < cd - .06 else 0.0
	cd = lerpf(cd, free, 1.0 - exp(-dt * (16.0 if free < cd else 2.6)))
	if block_t > .03: cd = minf(cd, lerpf(cd, free, 1.0 - exp(-dt * 80.0)))   # echte Wand: sofort davor; ein einzelnes Bild lang verdeckt (Stange, Kiste) zählt nicht
	want_p = hip + u * full * cd
	var g := sk.ray(want_p + Vector3.UP * .55, want_p - Vector3.UP * .45, VIEW); var need := 0.0
	if g and g.normal.y > .3: need = clampf(g.position.y + .38 - want_p.y, 0.0, .75)
	lift = lerpf(lift, need, 1.0 - exp(-dt * (13.0 if need > lift else 4.0))); want_p.y += lift
	if not free_ride: want_p = _nudge(want_p, cdir)
	pos = want_p; var look := foc + cdir * .8 + Vector3.UP * .12
	if shake > 0 and Opt.shake: look += Vector3(sin(tt * 91), cos(tt * 77), 0) * shake * .05
	pos = pos.lerp(pipe_eye, pw); look = look.lerp(pipe_tgt, pw); var tw := _coaster(dt)
	# letzte Sicherung: zwischen Skater und Kamera darf keine Wand stehen (Halfpipe-Seitenblick, angehobene Kamera)
	var ql := hip.distance_to(pos); var qf := clampf(_clear(hip, pos) / ql, 0, 1) if not free_ride and tw <= 0.0 and (pw > 0.0 or lift > .01) and ql > .1 else 1.0; block2_t = block2_t + dt if qf < pipe_k - .06 else 0.0
	pipe_k = lerpf(pipe_k, qf, 1.0 - exp(-dt * (80.0 if block2_t > .03 else (14.0 if qf < pipe_k else 3.5)))); pos = hip + (pos - hip) * pipe_k
	rig.visible = (tw > .3 or pos.distance_to(hip) > .62) and level.rig_da(); pos = pos.lerp(tr_eye, tw); look = look.lerp(tr_at, tw); var cu := Vector3.UP.lerp(tr_up, tw).normalized() if tw > 0 else Vector3.UP
	if pos.distance_to(look) > .2 and absf((look - pos).normalized().dot(cu)) < .995: look_at_from_position(pos, look, cu)
	roll = lerpf(roll, -lead * .035 * clampf(sk.speed() / 8.0, 0, 1), 1.0 - exp(-dt * 5.0)); rotate_object_local(Vector3.BACK, roll * (1.0 - pw))
	fov = lerpf(fov, lerpf(lerpf(63 + clampf(sk.speed() - 6, 0, 9) * 1.4, 54.0, pw), 66.0 + clampf(sk.speed() - 6, 0, 16) * 1.3, tw), 1.0 - exp(-dt * 3.0)); level.ring_kamera(self)

## Titelfahrt: führt die Bahn gleich durch ein Bauteil, wird auf die nächste freie Stelle geschnitten
func _title_skip() -> void:
	if not _title_hit(tt + .5): return
	for i in 60:
		tt += .5
		if not _title_hit(tt) and not _title_hit(tt + .5) and not _title_hit(tt + 1.5) and not _title_hit(tt + 3.0): return
func _title_hit(t: float) -> bool:
	var p: Vector3 = level.title_cam(t)[0]
	for d: Vector3 in [Vector3.UP, Vector3.DOWN, Vector3.LEFT, Vector3.RIGHT, Vector3.FORWARD, Vector3.BACK]:
		if sk.ray(p, p + d * .7, 7): return true
	return not sk.ray(level.title_cam(t - .4)[0], p, 7).is_empty()

var block_t := 0.0
var block2_t := 0.0
var swing := 0.0               ## seitliches Ausweichen, wenn hinter dem Skater eine Wand steht
var swing_to := 0.0
var swing_t := 0.0
var pipe_k := 1.0

## Freie Strecke von a nach b. Dünne Stangen zählen nicht: links und rechts daneben ist dann frei
func _clear(a: Vector3, b: Vector3) -> float:
	var l := a.distance_to(b)
	if l < .05: return l
	var d := (b - a) / l; var h := sk.ray(a, b + d * .25, VIEW)
	if h.is_empty(): return l
	var x := a.distance_to(h.position); var s := d.cross(Vector3.UP)
	if s.length() > .2:
		s = s.normalized() * .20; var e := a + d * minf(x + .6, l + .25); var b0 := a + d * minf(.3, x * .5)
		if sk.ray(b0 + s, e + s, VIEW).is_empty() and sk.ray(b0 - s, e - s, VIEW).is_empty() and sk.ray(a, b0 + s, VIEW).is_empty() and sk.ray(a, b0 - s, VIEW).is_empty():
			var k := sk.ray(a + d * (x + .12), b + d * .25, VIEW)   # hinter der Stange weiterschauen
			if k.is_empty(): return l if absf(l - x) > .3 else maxf(x - .2, .1)
			return clampf(a.distance_to(k.position) - .28, .1, l)
	return clampf(x - .28, .1, l)

## Abstand zu Wänden, Decke und Boden rund um die Kamera halten (sonst schneidet das Bild in die Wand)
func _nudge(p: Vector3, d: Vector3) -> Vector3:
	var s := d.cross(Vector3.UP).normalized()
	for v: Vector3 in [s, -s, Vector3.UP, Vector3.DOWN, -d]:
		var h := sk.ray(p, p + v * .26, VIEW)
		if h: p -= v * (.26 - p.distance_to(h.position))
	return p

## Hinter dem Skater zu wenig Platz? Dann den Blickwinkel wählen, der am weitesten frei ist
func _choose_side(dt: float, hip: Vector3, off: bool) -> void:
	swing_t -= dt
	if off: swing_to = 0.0
	elif swing_t <= 0.0:
		swing_t = .08; var best := -9.0; var pick := 0.0
		for a: float in [0.0, .45, -.45, .9, -.9, 1.4, -1.4, 2.0, -2.0]:
			var w := foc - dir.rotated(Vector3.UP, a) * dist + Vector3.UP * (hgt - .35); var l := hip.distance_to(w); var r := minf(_clear(hip, w) / l, .85) - absf(a) * .16 + (.12 if absf(a - swing_to) < .01 else 0.0)
			if r > best: best = r; pick = a
			if a == 0.0 and r > .70: break
		swing_to = pick
	swing = lerpf(swing, swing_to, 1.0 - exp(-dt * (5.0 if absf(swing_to) > absf(swing) else 2.4)))

## Halfpipe: ruhige Seitenansicht mit beiden Copings im Bild (Taste C wechselt); liefert das Mischgewicht
## Achterbahn (Mitfahrt oder Grind): Kamera läuft auf derselben Kurve hinterher und legt sich mit in die Kurve
func _coaster(dt: float) -> float:
	var on := level.track != null and ((sk.st == Skater.S.RIDE and level.on_track()) or (sk.st == Skater.S.GRIND and not sk.rail.ups.is_empty())); tr = clampf(tr + (dt * 2.6 if on else -dt * 2.2), 0, 1)
	if on:
		var sg := 1.0 if sk.st == Skater.S.RIDE else sk.rail_sign; var d := level.ride_pos() if sk.st == Skater.S.RIDE else sk.rail_d / sk.rail.length * level.track.length; var tc := level.track_cam; var back := tc.x if sk.st == Skater.S.RIDE else 4.4; var hi := tc.y if sk.st == Skater.S.RIDE else 2.25; var k := level.track; var u := k.up(d - sg * back * .5)
		tr_eye = k.at(d - sg * back) + k.up(d - sg * back) * hi; tr_at = k.at(d + sg * 3.2) + k.up(d + sg * 3.2) * tc.z; tr_up = u
	return smoothstep(0, 1, tr)

var pipe_c := Vector3.ZERO
var pipe_z := 0.0              ## fester Kameraabstand auf der offenen Seite, wo hinten eine Wand steht (0 = Normalfall)
var pipe := 0.0
var pipe_eye := Vector3.ZERO
var pipe_tgt := Vector3.ZERO
func _pipe(dt: float) -> float:
	var p: Vector3 = sk.vis()[0]; var hc := Vector3.ZERO; var hp := false
	for q: Array in level.halfpipes():
		var e: Vector3 = p - q[0]
		if e.y > -.5 and e.y < q[2] and absf(e.x) < q[1].x and absf(e.z) < q[1].y: hp = true; hc = q[0]; pipe_z = q[3] if q.size() > 3 else 0.0
	if not hp: hc = pipe_c
	pipe_c = hc; var inside := Opt.pipe and hp and (sk.up.y < .97 or sk.st == Skater.S.VERT or absf(sk.vel.x) > absf(sk.vel.z) * 1.4) and sk.st != Skater.S.BAIL
	if sk.st == Skater.S.BAIL and pipe > .5: inside = true; p = rig.rag_center()
	pipe = clampf(pipe + (dt * 1.9 if inside else -dt * 1.6), 0, 1)
	if pipe <= 0: pipe_eye = Vector3.ZERO; return 0.0
	p -= hc; var side := hc + Vector3(p.x * .62, 1.9 + maxf(p.y - 1.6, 0) * .62, clampf(p.z - 6.6, -8.1, -4.8) if pipe_z == 0.0 else pipe_z); var tgt := hc + Vector3(p.x * .88, clampf(p.y * .84 + .75, 1.1, 6.4), p.z * .6)
	if pipe_eye == Vector3.ZERO: pipe_eye = side; pipe_tgt = tgt
	pipe_eye = pipe_eye.lerp(side, 1.0 - exp(-dt * 6.0)); pipe_tgt = pipe_tgt.lerp(tgt, 1.0 - exp(-dt * 10.0)); return smoothstep(0, 1, pipe)
