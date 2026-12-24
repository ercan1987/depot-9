extends Node
## Test: Standbilder vom Flugflug. Aufruf: godot res://tests/flug.tscn -- <liste>
const V := {"bild": [[19, 14, 30], [-13, 4.5, -8]], "bild2": [[24, 9, 58], [-14, 5, 10]], "zaun": [[44, 2, 46], [61, 2.2, 59]], "zaunw": [[-42, 2.2, 30], [-62, 2.2, 42]], "zauno": [[46, 3, 2], [62, 2, -14]], "zauns": [[-10, 6, 44], [10, 1, 62]], "kar": [[-34, 3, -23], [-43, .5, -30]], "band1": [[-20, 2.6, -31], [-32, 1.5, -36]], "start": [[-14, 2.4, -7], [-30, 2, -9]], "luft": [[78, 62, 92], [-4, 0, 0]], "luft2": [[-76, 48, 70], [0, 0, -4]], "nord": [[40, 40, -110], [-10, 5, -20]], "halle": [[-53, 2, -22], [-20, 5, -38]], "halle2": [[-12, 1.8, -26], [-44, 6, -36]], "tafel": [[-27, 7, -25], [-24, 11, -38]], "gate": [[-12, 7.8, -41], [-50, 7, -45]], "gate2": [[4, 8, -46], [-4, 7, -20]], "keller": [[-46, -5.6, -10], [-14, -7, -30]], "keller2": [[4, -5.8, -20], [-30, -7, -26]], "bahn": [[-14, -6, -33.6], [-21, -7, -37.6]], "dach": [[2, 19, -22], [-40, 15, -40]], "welle": [[-24, 2, 10], [-42, 9, -14]], "jumbo": [[30, 3, 38], [-6, 7, 14]], "fluegel": [[-19, 7.2, 34], [-8, 6, 12]], "kabine": [[-31, 6.2, 16], [8, 5.6, 16]], "tower": [[34, 3, -2], [17, 17, -35]], "towero": [[18, 31.8, -31], [-20, 12, 10]], "hangar": [[40, 3, -4], [44, 5, -40]], "hangari": [[56, 3, -22], [34, 3, -46]], "teich": [[56, 3.4, 36], [42, 0, 20]], "piste": [[60, 2.4, 56], [-20, 2, 52]], "schutz": [[-52, 2.6, 38], [-40, 2, 26]], "flieger": [[45, 2.4, 47.5], [50.5, 1.4, 53]], "zug": [[-3, 2.2, 33.4], [2, 0.8, 37.6]], "koffer": [[-20, 1.8, 8], [-28, 1, -4]], "schub": [[-30, 2.4, 31], [-8, 2, 24]], "wiese": [[66, 3, -30], [110, 2, -12]]}
func _ready() -> void:
	var main: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(main); await get_tree().process_frame; await main.set_world("flug"); main.hud.menu.visible = false; main.cam.set_process(false); main.sk.active = false
	var a := OS.get_cmdline_user_args()
	if "linie" in a:
		var lv = main.level; lv.au_wait = .1; var t := 0.0; var n := 0
		for z: float in [3.0, 6.5, 9.0, 14.0, 22.0, 30.0, 36.0, 42.0]:
			while t < z: t += get_process_delta_time(); await get_tree().process_frame
			var q: Vector3 = lv.pl.p; var c := Vector3(q.x * .55, 3.0, 40) if q.y < 9 else q + Vector3(-14, 5, 16); main.cam.look_at_from_position(c, q); main.cam.fov = 60; main.expo = lv.eye(c)[0]
			await get_tree().process_frame; await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_linie%d.jpg" % n, .9); print("shot linie", n, " ", q.snappedf(.1), " v ", snappedf(lv.pl.v, .1)); n += 1
	for k: String in (a if a else V.keys()):
		if not V.has(k): continue
		var v: Array = V[k]; var p := Vector3(v[0][0], v[0][1], v[0][2]); main.cam.look_at_from_position(p, Vector3(v[1][0], v[1][1], v[1][2])); main.cam.fov = 72; main.expo = main.level.eye(p)[0]
		for i in 14: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9); print("shot %s Zeichenaufrufe %d Dreiecke %d" % [k, RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)])
	get_tree().quit()
