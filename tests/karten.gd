extends Node
## Bilder für die Levelkarten: rendert je Level mehrere Blicke nach /tmp/karte_<level>_<n>.jpg
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; var w := OS.get_cmdline_user_args()[0]
	if w != "halle": await m.set_world(w)
	m.hud.visible = false; m.cam.set_process(false); m.sk.active = false; m.sk.position.y += 300
	for i in 6:
		var c: Array = m.level.title_cam(i * 19.0); m.cam.look_at_from_position(c[0], c[1]); m.cam.fov = 66; m.expo = m.level.eye(c[0])[0]
		for j in 25: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/karte_%s_%d.jpg" % [w, i], .92)
	get_tree().quit()
