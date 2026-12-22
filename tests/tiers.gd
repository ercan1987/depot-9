extends Node
## Test: Combo-Einblendungen und Touch-Knöpfe als Standbild
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; m.start(true)
	for i in 40: await get_tree().process_frame
	m.hud.touch.on = true; var n := 0
	for v: Array in [[3, 300.0], [6, 700.0], [9, 1200.0]]:
		for i in v[0]: m.combo.add("Kickflip" if i % 2 else "Tailslide", v[1]); m.combo.used.clear()
		m.combo.bank()
		for i in 14: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/tier_%d.jpg" % n, .9); n += 1
	# Touch: Knopf und Richtungsfeld wirklich drücken
	var hit := {}
	for k: String in TouchPad.B:
		var e := InputEventScreenTouch.new(); e.index = 1; e.pressed = true; e.position = m.hud.touch._bp(k); Input.parse_input_event(e); await get_tree().process_frame; await get_tree().process_frame; hit[k] = m.inp.touch.get(k, false)
		if k == "man": await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/touch.jpg", .9)
		e = e.duplicate(); e.pressed = false; Input.parse_input_event(e); await get_tree().process_frame
	var d := InputEventScreenTouch.new(); d.index = 2; d.pressed = true; d.position = m.hud.touch._sc() + Vector2(70, 0); Input.parse_input_event(d); await get_tree().process_frame; await get_tree().process_frame; print("TOUCH ", hit, " Stick ", m.inp.touch.get("dir"))
	get_tree().quit()
