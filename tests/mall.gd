extends Node
## Test: Standbilder aus der Mall. Aufruf: godot res://tests/mall.tscn -- <liste>
const V := {"start": [[-46.6, 2.2, -2], [-20, 1.5, 2]], "atrium": [[-20, 2.4, 7], [14, 4, -2]], "oben": [[21, 12.6, -9.5], [-12, 2, 4]], "treppe": [[-6, 2.2, 5.5], [-20, 3.5, 0]], "ost": [[25.5, 2.1, 14], [44, 1, -8]], "og1": [[2, 7.2, -14], [20, 5.5, 8]], "og2": [[-15, 12.4, 14], [12, 10, -8]], "garage": [[-20, -2.8, 12], [20, -4.6, -6]], "spirale": [[49.5, 1.8, 3], [60, 1, 12]], "dach": [[30, 23.4, 18], [-20, 20, -8]], "schild": [[-30, 21.8, 8], [-47, 23, -2]],
	"markt": [[-18.6, 1.9, -18.2], [-44, 1, -26]], "tele": [[3, 1.9, -18.2], [-14, 1.4, -26]], "spielzeug": [[21.4, 2.1, -18], [6, 1.2, -27]], "aqua": [[44.6, 2, -18], [26, 1.4, -27]], "moebel": [[-20, 2.2, 18.4], [-44, 1, 25]], "spiel": [[2.6, 1.9, 18.2], [-16, 1.2, 26]], "platten": [[21, 2.3, 18], [14, .6, 25]], "sport": [[-18, 7.2, -18], [-44, 6, -27]], "kinder": [[5, 7.4, -18], [40, 6, -26]], "bowling": [[-30, 6.4, 21], [-46, 5.6, 23]], "fitness": [[44, 7.2, 18], [18, 6, 26]],
	"kino": [[-15.5, 14.6, -13], [-47, 12.6, -20]], "casino": [[21, 12.2, -18], [-10, 11, -26]], "food": [[26, 12.4, 14], [44, 11, -10]], "golf": [[4, 12.4, 18.4], [-20, 11.2, 25.4]], "technik": [[22, 17.4, -16], [-10, 16, -22]], "wagen": [[40.4, 21.8, 4.8], [37.4, 20.6, 2]], "roboter": [[-32.4, 1.5, -8.4], [-29, .6, -11]], "laden": [[-28, 2.2, -12], [-44, 1.6, -18]], "sterne": [[-6, 25, 9], [12, 19, 0]]}
func _h(y: float) -> float: return floorf(y / 5.0) * Mall.ST + fposmod(y, 5.0)   # Höhen sind in 5-m-Etagen notiert
func _ready() -> void:
	var main: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(main); await get_tree().process_frame; await main.set_world("mall"); main.hud.menu.visible = false; main.cam.set_process(false); main.sk.active = false
	var a := OS.get_cmdline_user_args()
	for k: String in (a if a else V.keys()):
		if not V.has(k): continue
		var v: Array = V[k]; var p := Vector3(v[0][0], _h(v[0][1]), v[0][2]); main.cam.look_at_from_position(p, Vector3(v[1][0], _h(v[1][1]), v[1][2])); main.cam.fov = 72; main.expo = main.level.eye(p)[0]
		for i in 14: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9); print("shot %s Zeichenaufrufe %d Dreiecke %d" % [k, RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)])
	get_tree().quit()
