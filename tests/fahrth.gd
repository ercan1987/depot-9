extends Node
## Test: Bilder aus der Spielkamera im Hafen: Schlepper, Kranfahrt, Flug im Dock, Kai, Schiff
func snap(k: String) -> void:
	await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9)
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("hafen"); m.start(true); m.hud.menu.visible = false; var sk: Skater = m.sk; var lv: Hafen = m.level; var t := 0.0
	sk.spawn(Vector3(38.6, .03, 19.6), Vector3(1, 0, 0)); sk.vel = Vector3(4, 0, 0); m.cam.snap(); var shot := [2.0, 6.0, 12.0]; var n := 0
	while shot and t < 20:
		await get_tree().process_frame; t += get_process_delta_time()
		if lv.rider >= 0: var c := lv.tugs[0]; var g := lv.gates[lv.gi]; var to: Vector3 = g.p + g.d * 2.0 - c.p; var e := angle_difference(c.a, atan2(to.x, to.z)); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.2, -1, 1), -1.0 if absf(e) < .5 else 0.0)}
		if t > shot[0]: shot.pop_front(); n += 1; await snap("s%d" % n); print("s", n, " Rig ", m.rig.global_position, " sichtbar ", m.rig.is_visible_in_tree(), " sk ", sk.position, " Boot ", lv.tugs[0].p, " Kamera ", m.cam.global_position, " ghost ", sk.ghost, " ", sk.st)
	if "nur" in OS.get_cmdline_user_args(): m.cam.set_process(false); m.cam.look_at_from_position(sk.position + Vector3(4, 2, 1), sk.position); m.cam.fov = 60; await get_tree().process_frame; await snap("s4"); get_tree().quit(); return
	sk.st = Skater.S.GROUND; lv.reset(); lv.c_cool = 0; var z: float = lv.k_spr.position.z; sk.spawn(Vector3(-6, .05, z - 1.0), Vector3(0, 0, 1)); sk.position.y = lv.k_y + .1; sk.vel = Vector3(0, 0, 2); m.inp.bot = {x = 1}; m.cam.snap(); t = 0; n = 0; shot = [1.5, 4.5, 9.0]
	while shot and t < 20:
		await get_tree().process_frame; t += get_process_delta_time()
		if lv.k_on:
			var b: Dictionary = lv.k_box[0]; var dz: float = b.z - lv.k_z
			if lv.k_load < 0: m.inp.bot = {x = 1, dir = Vector2(0 if lv.k_y < 13.5 and absf(dz) > .35 else clampf(-dz * .5, -1, 1), (-1.0 if lv.k_y < 14 else 0.0) if absf(dz) > .35 else 1.0)}
			else: m.inp.bot = {x = 1, dir = Vector2(0, -1)}
		if t > shot[0]: shot.pop_front(); n += 1; await snap("k%d" % n)
	print("Kran ", lv.k_on, " Last ", lv.k_load)
	var ST := {"d1": [[-20, -7.97, -2], [0, 0, 1], 11, 1.0, true], "d2": [[-20, -7.97, -2], [0, 0, 1], 11, 1.5, true], "q1": [[-50, .03, 15.4], [1, 0, 0], 7, 1.2, false], "w1": [[-14, 5.03, 21.6], [1, 0, 0], 6, 1.2, false], "y1": [[-34, 2.63, -25.7], [1, 0, 0], 7, .8, false], "p1": [[-10, -7.97, -20], [0, 0, -1], 7, 1.0, false]}
	for k: String in ST:
		var q: Array = ST[k]; sk.st = Skater.S.GROUND; m.rig.stop_ragdoll(); lv.reset(); var d := Vector3(q[1][0], q[1][1], q[1][2]); sk.spawn(Vector3(q[0][0], q[0][1], q[0][2]), d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1, jump = q[4]}; m.cam.snap(); t = 0
		while t < q[3]:
			await get_tree().process_frame; t += get_process_delta_time()
			if q[4] and sk.st == Skater.S.VERT: m.inp.bot = {x = 1, grab = true, dir = Vector2(0, 1)}
		await snap(k)
	get_tree().quit()
