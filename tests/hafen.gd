extends Node
## Test: Standbilder aus dem Hafen. Aufruf: godot res://tests/hafen.tscn -- <liste>
const V := {"f1": [[48, 3, 26], [57, 1.5, 49]], "f2": [[46, 2.6, 38], [42.5, 1, 50]], "f3": [[37.9, 3.3, 18.2], [44, 2, 40]], "start": [[-52, 2.6, -9], [-30, -3, -1]], "luft": [[62, 46, 70], [-6, 0, -2]], "luft2": [[-60, 40, 50], [0, 0, -4]], "dock": [[-44, 1.8, 9], [10, -7, -6]], "boden": [[-34, -6.4, 1], [8, -5.6, -3]], "schiff": [[-30, 3.4, 15.4], [12, 7, 26]], "deck": [[-1, 8.6, 24], [-40, 7, 31]], "lade": [[-6.4, 5.8, 23], [-20, 0, 32]], "yard": [[-44, 9.8, -39.8], [-8, 3, -24]], "gasse": [[-22, 1.7, -29], [8, 2, -29.4]], "markt": [[56, 3.6, -29], [38, 1.4, -12]], "pipe": [[52, 2.4, 10], [40, 1.6, -6]], "turm": [[47, 2.2, 13], [51, 9, 41]], "kran": [[-3.3, 26.8, -30], [-7, 24, 30]], "pumpe": [[-10, -6.2, -20], [-12, -6, -46]], "fracht": [[-34, 1.8, 21.4], [-43, 1.6, 34]], "ponton": [[-2, 2.4, 56], [-24, 1, 38]], "bruecke": [[-44.8, 12.6, 37], [-56, 14, 27]], "wasser": [[40, 1.4, 30], [20, 1, 60]], "moppel": [[36.4, 1.2, 26], [42, -1, 20]], "katze": [[2, 18, -12], [-6, 14, -19]]}
func _ready() -> void:
	var main: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(main); await get_tree().process_frame; await main.set_world("hafen"); main.hud.menu.visible = false; main.cam.set_process(false); main.sk.active = false
	var a := OS.get_cmdline_user_args()
	for k: String in (a if a else V.keys()):
		if not V.has(k): continue
		var v: Array = V[k]; var p := Vector3(v[0][0], v[0][1], v[0][2]); main.cam.look_at_from_position(p, Vector3(v[1][0], v[1][1], v[1][2])); main.cam.fov = 72; main.expo = main.level.eye(p)[0]
		for i in 14: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9); print("shot %s Zeichenaufrufe %d Dreiecke %d" % [k, RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)])
	get_tree().quit()
