extends Node
## Zufallsfahrer: sucht Abstürze, Festhänger und Lücken in der Kollision
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame
	seed(int(OS.get_cmdline_user_args()[0])); m.start(true); var sk: Skater = m.sk; var st := {}; var stuck := 0.0; var lp := Vector3.ZERO; var t := 0.0; var next := 0.0; var b := {x = 1}; var ev := {}; var top := 0.0; var bb := AABB(sk.position, Vector3.ZERO); var best := 0; var was := false; var prev := Vector3.ZERO; var pst := 0
	sk.event.connect(func(k: String, v: Variant) -> void:
		ev[k] = ev.get(k, 0) + 1
		if k == "oob": print("OOB bei ", lp, " v ", sk.vel, " st ", sk.st))
	m.combo.banked.connect(func(p: int, _b: int, _m: int, x: String) -> void: if p > best: best = p; pass)
	while t < 420:
		await get_tree().physics_frame; t += 1.0 / 120; m.time = 100.0
		if t > next:
			next = t + randf_range(.08, .7); b = {x = 1, dir = Vector2(randi_range(-1, 1), randi_range(-1, 1)) if randf() < .55 else Vector2.ZERO, jump = randf() < .5, flip = randf() < .25, grab = randf() < .2, grind = randf() < .5, l = randf() < .1}; m.inp.bot = b
		st[sk.st] = st.get(sk.st, 0.0) + 1.0 / 120; bb = bb.expand(sk.position); top = maxf(top, sk.speed())
		var q := sk.position; var out := q.x < -32.02 or (q.x < 32 and absf(q.z) > 19.02) or q.x > 72.02 or absf(q.z) > 22.02 or q.y < -3
		if out and not was: print("RAUS %.1f " % t, prev, " -> ", q, " v ", sk.vel, " st ", pst, ">", sk.st, " up ", sk.up)
		was = out; prev = q; pst = sk.st
		if not sk.position.is_finite() or not sk.fwd.is_finite(): print("NAN ", t, " ", lp); break
		if sk.position.distance_to(lp) > .6: lp = sk.position; stuck = 0
		else:
			stuck += 1.0 / 120
			if stuck > 12: print("FEST bei ", sk.position, " st ", sk.st, " up ", sk.up, " fwd ", sk.fwd); stuck = 0; sk.spawn(Vector3(randf_range(-20, 25), .1, 5), Vector3.RIGHT)
	print("Zustände ", st, " Ereignisse ", ev, " Raum ", bb, " Tempo ", top, " Punkte ", m.combo.score, " Ziele ", m.got.keys()); get_tree().quit()
