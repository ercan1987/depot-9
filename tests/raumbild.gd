extends Node
## Test: Standbilder vom Flugflug. Aufruf: godot res://tests/flug.tscn -- <liste>
const V := {"bild": [[46, 21, 52], [2, 9, 4]], "bild2": [[-50, 17, -52], [4, 9, 4]], "bild3": [[17, 5, 17], [-4, 4.5, -4]], "bild4": [[58, 12, 30], [10, 12, -4]]}
func _ready() -> void:
	var main: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(main); await get_tree().process_frame; await main.set_world("raum"); main.hud.menu.visible = false; main.cam.set_process(false); main.sk.active = false
	var a := OS.get_cmdline_user_args()
	for k: String in (a if a else V.keys()):
		if not V.has(k): continue
		var v: Array = V[k]; var p := Vector3(v[0][0], v[0][1], v[0][2]); main.cam.look_at_from_position(p, Vector3(v[1][0], v[1][1], v[1][2])); main.cam.fov = 72; main.expo = main.level.eye(p)[0]
		for i in 14: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9); print("shot %s Zeichenaufrufe %d Dreiecke %d" % [k, RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)])
	get_tree().quit()
