extends Node
## Rendert Kamerastellungen aus /tmp/blick_<level>.txt nach: <level> <zeile> <zeile> …
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var w := a[0]; var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame
	if w != "halle": await m.set_world(w)
	m.hud.menu.visible = false; m.cam.set_process(false); m.sk.active = false; var L := FileAccess.get_file_as_string("/tmp/blick_%s.txt" % w).split("\n")
	for k in a.slice(1):
		var v := L[int(k)].split_floats(","); m.cam.global_transform = Transform3D(Basis(Vector3(v[3], v[4], v[5]), Vector3(v[6], v[7], v[8]), Vector3(v[9], v[10], v[11])), Vector3(v[0], v[1], v[2])); m.cam.fov = v[12]; m.expo = m.level.eye(m.cam.position)[0]; m.sk.position = Vector3(v[13], v[14], v[15])
		for i in 14: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9)
	get_tree().quit()
