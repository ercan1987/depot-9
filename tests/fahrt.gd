extends Node
## Test: Bilder aus der Spielkamera während der Fahrt im Einkaufswagen
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("mall"); m.start(true); m.hud.menu.visible = false; var sk: Skater = m.sk; var lv: Mall = m.level; var t := 0.0; var k := 0
	var st := [[37.4, 20.03, 4.6, 0], [2.0, 5.03, -13.0, 16], [40.0, .03, 5.6, 23]]
	for q: Array in st:
		m.rig.stop_ragdoll(); sk.st = Skater.S.GROUND; lv.reset(); var c := lv.carts[1]; c.p = Vector3(q[0], q[1], q[2]); lv.c_cool = 0; sk.spawn(c.p + Vector3(.3, 0, 0), Vector3(0, 0, -1) if q[3] == 0 else (Vector3.RIGHT if q[3] == 16 else Vector3.LEFT)); m.cam.snap(); t = 0.0; var shot := [1.0, 2.4, 3.6] if q[3] == 0 else [1.3, 2.6]
		while t < 4.0:
			await get_tree().process_frame; t += 1.0 / 60
			if lv.rider >= 0:
				if lv.gi < q[3]: lv._gate_to(q[3]); lv.race_t = 21.4
				var cc := lv.carts[lv.rider]; var g := lv.gates[lv.gi]; var to: Vector3 = g.p + g.d * 1.5 - cc.p; m.inp.bot = {x = 1, dir = Vector2(clampf(-angle_difference(cc.a, atan2(to.x, to.z)) * 2.4, -1, 1), -1 if q[3] else 0), grab = k == 2}
			if shot and t > shot[0]: shot.pop_front(); k += 1; await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_f%d.jpg" % k, .9)
			if shot.is_empty(): break
	get_tree().quit()
