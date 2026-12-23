extends Node
## Test Ruckeln auf bewegten Flächen: Figur relativ zur Fläche (Riesenrad, Karussell, Schiff) und während der Fahrt
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("park"); m.start(true); var sk: Skater = m.sk; var lv: Park = m.level
	for c: Array in [["Riesenrad", 0, Vector3(0, -2.1, 0), 40.0], ["Karussell", 10, Vector3(3.2, .05, 0), 12.0], ["Schiff", 11, Vector3(0, -7.2, 0), 14.0], ["Fahrt", -1, Vector3.ZERO, 34.0]]:
		m.rig.stop_ragdoll(); var ca := []; var fi := []; var t := 0.0; var cp: Array[Vector3] = []; var sp: Array[Vector3] = []; var on := 0; var n := 0; m.inp.bot = {}
		if c[1] >= 0: var T: Transform3D = lv.movers[c[1]].t1; sk.spawn(T * (c[2] as Vector3) + Vector3.UP * .05, Vector3(0, 0, -1)); sk.vel = Vector3.ZERO
		else: lv.docked = true; lv.rider = false; lv.td = float(lv.data.track.dock) * lv.track.ds; lv.t_cool = 0; lv.t_wait = 1.0; sk.spawn(Vector3(50.3, 1.13, 13), Vector3(0, 0, -1))
		m.cam.snap()
		while t < c[3]:
			await get_tree().process_frame; t += 1.0 / 60; n += 1; on += int(sk.mover == c[1] if c[1] >= 0 else sk.st == Skater.S.RIDE)
			if t < 1.5: continue
			cp.append(m.cam.global_position); sp.append(sk.vis()[0]); var i := cp.size() - 1
			if i > 2 and (cp[i] - 2 * cp[i - 1] + cp[i - 2]).length() > .06 and ca.size() < 4000: print('  Ruck t%.2f %.0f mm Figur %s mv %d Kamera %s' % [t, (cp[i] - 2 * cp[i - 1] + cp[i - 2]).length() * 1000, sk.position.snapped(Vector3.ONE * .1), sk.mover, cp[i].snapped(Vector3.ONE * .1)])
			if i > 2: ca.append((cp[i] - 2 * cp[i - 1] + cp[i - 2]).length() * 1000); fi.append((sp[i] - 2 * sp[i - 1] + sp[i - 2]).length() * 1000)
		ca.sort(); fi.sort(); print("%-10s auf der Fläche %.0f %%  Kamera Median %.2f 99%% %.2f max %.1f | Figur Median %.2f 99%% %.2f max %.1f  Ende %s %s" % [c[0], 100.0 * on / n, ca[ca.size() / 2], ca[int(ca.size() * .99)], ca[-1], fi[fi.size() / 2], fi[int(fi.size() * .99)], fi[-1], Skater.S.keys()[sk.st], sk.position.snapped(Vector3.ONE * .1)])
	get_tree().quit()
