extends Node
## Test: Bilder von der Fahrt und den Fahrgeschäften
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("park"); m.start(true); var sk: Skater = m.sk; var lv: Park = m.level; var n := 0
	lv.docked = true; lv.t_wait = 3.0; sk.spawn(Vector3(50.3, 1.13, 16), Vector3(0, 0, -1)); sk.vel = sk.fwd * 4.0; m.inp.bot = {x = 1}; var marks := [8.0, 9.5, 45, 90, 108, 184, 200, 250, 262, 280, 330, 9999]; var hit := 0
	while hit < marks.size() - 1:
		await get_tree().process_frame
		if sk.st == Skater.S.RIDE: m.inp.bot = {grab = lv.td > 80 and lv.td < 290}
		if (hit == 0 and sk.position.z < 15) or (hit > 0 and sk.st == Skater.S.RIDE and lv.td > float(marks[hit]) * (.5 if false else 1.0)):
			await _shot("r%02d" % hit); hit += 1
	get_tree().quit()
func _shot(k: String) -> void: await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9); print("shot ", k)
