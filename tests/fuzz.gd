extends Node
## Zufallsfahrer: sucht Abstürze, Festhänger und Lücken in der Kollision
const SPP := [[0, 0, 20], [-14, 0, -4], [30, 0, 20], [-24, 0, -20], [10, 0, -30], [-50, 0, 20], [40, 0, -30], [-34, 0, 4], [-32, 5.5, 2], [0, 5.5, -19], [30, 5.5, -18], [-20, 5.5, 0], [-36, 9, 4], [-30, 4.9, 26], [24, 12, -19], [47, 24.4, -32], [0, -5, 4], [-36, -5, 6], [30, -5, 5.8], [30, -2.6, -5], [16, .01, 26], [50, 1.1, 12], [18, .3, 17], [27, 2.95, 29], [0, 4.3, 38], [-3, 2.3, -24.8]]
const SP := [[-20, 0, 5], [5, 0, -7], [-26, -5.2, 0], [20, -5.2, 0], [0, -5.2, 9], [0, -4.25, 16], [-12, 5, -17], [20, 5, -17], [-11.8, 5, 5], [11.8, 5, 0], [-15, 8.35, -2], [12, 8.35, -2], [-20, 13.35, 0], [5, 13.35, 0], [24, 13.35, 0], [-10, 9.8, 14], [12, 9.8, -14], [40, 0, 4], [35, -5.2, -16.8]]
func _ready() -> void:
	var fl := {}; var hop := 0.0
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; var ua := OS.get_cmdline_user_args(); var pk := "park" in ua
	if pk: await m.set_world("park")
	var dur := 420.0 if not pk else 480.0; var lastr := -1; var rides := 0; seed(int(ua[0]) if ua.size() else 1); m.start(true); var sk: Skater = m.sk; var st := {}; var stuck := 0.0; var lp := Vector3.ZERO; var t := 0.0; var next := 0.0; var b := {x = 1}; var ev := {}; var top := 0.0; var bb := AABB(sk.position, Vector3.ZERO); var best := 0; var was := false; var prev := Vector3.ZERO; var pst := 0
	sk.event.connect(func(k: String, v: Variant) -> void:
		ev[k] = ev.get(k, 0) + 1
		if k == "oob": print("OOB bei ", lp, " v ", sk.vel, " st ", sk.st))
	m.combo.banked.connect(func(p: int, _b: int, _m: int, x: String) -> void: if p > best: best = p; pass)
	while t < dur:
		await get_tree().physics_frame; t += 1.0 / 120; m.time = 100.0
		if t > next:
			next = t + randf_range(.08, .7); b = {x = 1, dir = Vector2(randi_range(-1, 1), randi_range(-1, 1)) if randf() < .55 else Vector2.ZERO, jump = randf() < .5, flip = randf() < .25, grab = randf() < .2, grind = randf() < .5, l = randf() < .1}; m.inp.bot = b
		st[sk.st] = st.get(sk.st, 0.0) + 1.0 / 120; bb = bb.expand(sk.position); top = maxf(top, sk.speed())
		fl[m.level.floor_of(sk.position)] = fl.get(m.level.floor_of(sk.position), 0.0) + 1.0 / 120
		if t > hop:   # alle 12 s auf eine andere Ebene setzen
			hop = t + 12.0
			if sk.st != Skater.S.BAIL and sk.st != Skater.S.RIDE: var h: Array = (SPP if pk else SP).pick_random(); m.rig.stop_ragdoll(); sk.spawn(Vector3(h[0], h[1] + .05, h[2]), Vector3(randf_range(-1, 1), 0, randf_range(-1, 1))); sk.vel = sk.fwd * 5.0; prev = sk.position; lp = prev; stuck = 0; was = false
		var q := sk.position; var roof := q.y > 7.5
		var out := q.x < -32.6 or (q.x < 32 and absf(q.z) > (20.1 if roof else 19.02)) or q.x > 72.02 or absf(q.z) > 22.02 or q.y < -7.1 or (q.y < -.4 and q.y > -1.4 and sk.st == Skater.S.GROUND and q.x < 32 and not (q.x > 12 and absf(q.z) < 5.1) and not (q.z > 14.8 and q.x < -9.9) and not (absf(q.x - 3) < 2.2 and q.z < -15))
		if pk and sk.st == Skater.S.RIDE and lastr != Skater.S.RIDE: rides += 1
		lastr = sk.st
		if pk and q.y < -.45 and sk.st == Skater.S.GROUND and q.y > -1.5 and not m.level.in_cellar(q) and not (q.x > 18 and q.x < 42 and q.z > -13 and q.z < 3) and Vector2(q.x, q.z - 8).length() > 7 and not (absf(q.x - 43.7) < 2.5 and q.z > 5) and not (q.x < -29 and q.z > 10.8) : print("UNTER ", q)
		was = out; prev = q; pst = sk.st
		if not sk.position.is_finite() or not sk.fwd.is_finite(): print("NAN ", t, " ", lp); break
		if sk.position.distance_to(lp) > .6: lp = sk.position; stuck = 0
		else:
			stuck += 1.0 / 120
			if sk.st == Skater.S.RIDE or sk.mover >= 0: stuck = 0
			if stuck > 12: print("FEST bei ", sk.position, " st ", sk.st, " up ", sk.up, " fwd ", sk.fwd); stuck = 0; sk.spawn(Vector3(randf_range(-20, 25), .1, 5) if not pk else Vector3(0, .1, 22), Vector3.RIGHT)
	print("Fahrten ", rides, " Ebenen ", fl, " Zustände ", st, " Ereignisse ", ev, " Raum ", bb, " Tempo ", top, " Punkte ", m.combo.score, " Ziele ", m.got.keys()); get_tree().quit()
