extends Node
## Test: Bilder aus der Spielkamera am Flughafen: Flugzeug, Fallschirm, Gepäckzug, Kofferbahn, Hallenfahrt
func snap(k: String) -> void:
	await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9); print("shot ", k)
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("flug"); m.start(true); m.hud.menu.visible = false; var sk: Skater = m.sk; var lv: Flug = m.level; var t := 0.0; var a := OS.get_cmdline_user_args()
	if "flug" in a:
		sk.spawn(Vector3(50, .03, 48.6), Vector3(0, 0, 1)); sk.vel = Vector3(0, 0, 4); m.cam.snap(); var shot := [1.2, 4.5, 8.0, 19.6, 24.0]; var n := 0
		while shot and t < 40:
			await get_tree().process_frame; t += get_process_delta_time()
			if lv.ride == "flug":
				var g := lv.gates[lv.gi]; var c: Vector3 = lv.pl.p + Vector3.UP * 1.5; var ad: float = maxf((g.p - c).dot(g.d), 0.0); var to: Vector3 = g.p - g.d * ad * .30 - c; if ad < 9.0: to = g.p + g.d * 8.0 - c
				var e := angle_difference(lv.pl.a, atan2(to.x, to.z)); var dy: float = atan2(to.y, Vector2(to.x, to.z).length()) - lv.pl.pitch * .6; m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 3.0, -1, 1), -1.0 if dy > .05 else (1.0 if dy < -.05 else 0.0))}
			if t > shot[0]: shot.pop_front(); n += 1; await snap("f%d" % n)
		m.inp.bot = {x = 1, jump = true}; for i in 12: await get_tree().process_frame
		m.inp.bot = {x = 1}; t = 0
		while t < 1.8: await get_tree().process_frame; t += get_process_delta_time()
		await snap("f6")
	if "zug" in a:
		lv.reset(); sk.st = Skater.S.GROUND; sk.spawn(Vector3(2, .03, 33.6), Vector3(0, 0, 1)); sk.vel = Vector3(0, 0, 4); lv.c_cool = 0; m.cam.snap(); t = 0; var shot := [3.0, 9.0, 16.0]; var n := 0
		while shot and t < 40:
			await get_tree().process_frame; t += get_process_delta_time()
			if lv.ride == "zug":
				var b := {}; var bd := 1e9
				for c in lv.cases:
					if c.on >= 0: continue
					var e2: Vector3 = c.home - lv.tug.p; var w: float = e2.length() + absf(angle_difference(lv.tug.a, atan2(e2.x, e2.z))) * 7.0
					if w < bd: bd = w; b = c
				if b: var to: Vector3 = b.home - lv.tug.p; var e := angle_difference(lv.tug.a, atan2(to.x, to.z)); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.4, -1, 1), -1.0 if absf(e) < .4 else 0.0)}
			if t > shot[0]: shot.pop_front(); n += 1; await snap("z%d" % n)
	if "bahn" in a:
		lv.reset(); sk.st = Skater.S.GROUND; sk.spawn(Vector3(-23, -7.97, -35), Vector3(1, 0, -.5)); sk.vel = Vector3(3, 0, -1.5); lv.c_cool = 0; lv.t_cool = 0; m.inp.bot = {x = 1}; m.cam.snap(); t = 0; var shot := [2.0, 14.0, 21.0, 24.0, 32.0]; var n := 0
		while shot and t < 70:
			await get_tree().process_frame; t += get_process_delta_time()
			if lv.ride == "bahn": m.inp.bot = {x = 1, grab = t > 20}
			if t > shot[0]: shot.pop_front(); n += 1; await snap("b%d" % n); print("  td ", lv.td, " v ", lv.tv, " ", lv.ride)
	get_tree().quit()
