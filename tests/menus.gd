extends Node
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m)
	for i in 4: await get_tree().process_frame
	for k: String in ["title", "ziele", "steuerung", "over"]:
		if k == "ziele": m.hud._open("ziele", ["Zurück"])
		elif k == "steuerung": m.hud._open("steuerung", ["Zurück"])
		elif k == "over": m.combo.score = 63250; m.got = {s1 = true, crates = true}; m.mode = "over"; m.hud.show_over()
		for i in 2: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/m_%s.jpg" % k, .9)
	get_tree().quit()
