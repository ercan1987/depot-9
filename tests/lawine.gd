extends Node
## Blick bergauf auf Lawine und Feuerwerk
func _ready() -> void:
	seed(5); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("ski"); m.start(true); var lv = m.level; m.hud.visible = false
	m.cam.set_process(false); get_viewport().scaling_3d_scale = .3
	var z: Dictionary = lv.fuse[0]; z.on = true; z.t = 0.0; lv._ignite(z); var y: Dictionary = lv.fuse[1]; y.on = true; y.t = 0.0; lv._ignite(y); m.expo = 1.5
	for i in 6:
		for k in 45: await get_tree().process_frame
		var a := Vector3(0, 24, 62) if i % 2 else Vector3(-6, lv.law.z * 0 + 0, 0)
		if i % 2 == 0: var g: Dictionary = m.sk.ray(Vector3(-6, 80, lv.law.z + 24), Vector3(-6, 0, lv.law.z + 24)); a = g.position + Vector3.UP * 5
		m.cam.look_at_from_position(a, Vector3(12, 12, 41) if i % 2 else Vector3(0, a.y + 3, lv.law.z)); m.cam.fov = 70
		get_viewport().scaling_3d_scale = 1.0; await get_tree().process_frame; await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%d.jpg" % i, .9); print("shot ", i, " z ", lv.law.z, " st ", lv.law.st); get_viewport().scaling_3d_scale = .3
	get_tree().quit()
