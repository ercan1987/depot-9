extends Node
## Kachelbilder fürs Levelmenü: -- <welt>; schreibt /tmp/d_<n>.jpg aus mehreren Blickwinkeln
const V := [[Vector3(34, 38, 40), Vector3(-20, 4, -30), 62.0], [Vector3(20, 9, 34), Vector3(-18, 9, -30), 68.0], [Vector3(-30, 30, 38), Vector3(20, 6, -30), 66.0], [Vector3(4, 5, 30), Vector3(-6, 14, -40), 74.0]]
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world(OS.get_cmdline_user_args()[0]); m.start(true)
	for i in 30: await get_tree().process_frame
	for c in m.find_children("*", "CanvasLayer", true, false): c.visible = false
	var cam := Camera3D.new(); add_child(cam); m.process_mode = Node.PROCESS_MODE_DISABLED
	for i in V.size():
		cam.look_at_from_position(V[i][0], V[i][1]); cam.fov = V[i][2]; cam.far = 1000; cam.current = true
		for k in 6: await get_tree().process_frame
		get_viewport().get_texture().get_image().save_jpg("/tmp/d_%d.jpg" % i, .92)
	get_tree().quit()
