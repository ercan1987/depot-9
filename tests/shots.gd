extends Node
## Test: Standbilder von festen Kamerapositionen. Aufruf: godot res://tests/shots.tscn -- <liste>
const V := {"i_d": [[-3.6, 4.0, 11.4], [-6.25, 3.95, 13.4]], "i_e": [[-12.6, 1.8, -11.4], [-14, 1.5, -13.5]], "i_p": [[-2.0, 3.0, 1.6], [0, 3.1, 0]], "i_t": [[52, 2.2, -10.6], [50, 2.0, -12.8]], "i_tape": [[51.6, 4.9, 16.2], [53, 4.7, 17.6]], "i_cash": [[-14.9, 1.4, 6.9], [-16, 1.2, 7.6]], "i_crate": [[-17.6, 2.2, -15.4], [-19.4, 1.4, -17.6]], "i_crate2": [[23.4, 1.5, -15.2], [25.6, .4, -17.2]], "start": [[-31.2, 4.9, 1.2], [-18, 1.6, -1]], "over": [[29, 6.5, 17], [0, 1, -3]], "pipe": [[-10, 3.0, -1], [6, 1.5, 16]], "dock": [[-6, 2.4, -6], [-14, 1.4, -19]], "yard": [[34.5, 4.5, 15], [55, 0, -8]], "pool": [[61, 2.2, 4], [48, -1, -8]], "back": [[66, 4.5, -14], [40, 1, 8]], "low": [[-20, 1.1, 3], [0, 1.2, -2]]}
var main: Node3D
func _ready() -> void:
	main = load("res://scenes/main.tscn").instantiate(); add_child(main); await get_tree().process_frame
	main.hud.menu.visible = false; main.cam.set_process(false); main.sk.active = false
	var a := OS.get_cmdline_user_args()
	for k: String in (a if a else V.keys()):
		if not V.has(k): continue
		var v: Array = V[k]; var p := Vector3(v[0][0], v[0][1], v[0][2]); main.cam.look_at_from_position(p, Vector3(v[1][0], v[1][1], v[1][2])); main.cam.fov = 72; main.expo = 0.78 if p.x > 32.5 else 1.9
		for i in 40: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % k, .9); print("shot ", k)
	get_tree().quit()
