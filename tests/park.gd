extends Node
## Test: Standbilder aus dem Freizeitpark. Aufruf: godot res://tests/park.tscn -- <liste>
const V := {"start": [[0, 6.2, 42.4], [0, 3.2, 10]], "platz": [[14, 7, 28], [-14, 1, -12]], "nord": [[10, 9, -2], [-14, 6, -36]], "ost": [[22, 9, 26], [50, 8, -20]], "pool": [[10, 8, 8], [32, 0, -10]], "geist": [[-14, 5, 10], [-30, 4, 2]], "gang": [[-29.5, 2.2, 4], [-44, 1.5, 3]], "oben": [[-29, 7.4, -6], [-40, 6, 8]], "tunnel": [[-9, -2.6, 2], [12, -4.6, 11]], "gang2": [[15, -2.6, 5.8], [40, -4, 5.6]], "luft": [[-60, 46, 60], [0, 0, -4]], "buden": [[22, 3.4, 20], [38, 1.6, 29]], "rad": [[-14, 6, -8], [-36, 8, -24]], "scoot": [[-12, 4, 24], [-30, 2.4, 27]], "gipfel": [[44, 26.6, -34.6], [10, 3, 0]], "bahnhof": [[45, 3.0, 21], [53, 1.6, 9]], "schiff": [[-14, 4.6, -18], [-2, 3, -28]], "karussell": [[8, 3.2, 21], [18, 2, 13]], "rutsche": [[25, 14.2, -17.4], [20, 9, -6]], "kulisse": [[-31, -2.8, 3], [-45, -4, 12]], "kar2": [[26, 2.6, 20], [18, 2.2, 14]], "gespenst": [[-40, 1.9, 4.5], [-44, 1.0, 1]], "auto": [[-24, 1.9, 24], [-30, .5, 27]], "gondel": [[-29, 3.2, -17.4], [-33, 1.6, -22]], "boot": [[-9, 4.6, -21.5], [-3, 3.2, -27.7]], "zug": [[49.6, 2.4, 15], [52, 1.7, 11]], "tramp": [[20, 7.2, -18.6], [22.6, 5.6, -21.4]], "mauer": [[-46, 2.5, -14], [-57, 2, -40]]}
func _ready() -> void:
	var main: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(main); await get_tree().process_frame; await main.set_world("park"); main.hud.menu.visible = false; main.cam.set_process(false); main.sk.active = false
	var a := OS.get_cmdline_user_args()
	if "gespenst" in a:
		for i in 3: var g: Dictionary = main.level.ghosts[i]; g.n.visible = true; g.n.position = Vector3(-43.6 + i * 1.5, .12, .4 + i * .9); g.n.rotation.y = .7
	for k: String in (a if a else V.keys()):
		if not V.has(k): continue
		var v: Array = V[k]; var p := Vector3(v[0][0], v[0][1], v[0][2]); main.cam.look_at_from_position(p, Vector3(v[1][0], v[1][1], v[1][2])); main.cam.fov = 72; main.expo = main.level.eye(p)[0]
		for i in 14: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9); print("shot %s Zeichenaufrufe %d Dreiecke %d" % [k, RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)])
	get_tree().quit()
