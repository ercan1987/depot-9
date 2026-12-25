extends Node
## Spielszenen im Kinderzimmer: fährt, springt, trickst und fotografiert dabei. Aufruf: -- <name> … ("nah" = Kamera dicht an der Figur)
const T := {
	"start": [[17, 0, 45.6], [-.25, 0, -1], 6, {}, [.8]], "teppich": [[12, 0, 20], [-.5, 0, -1], 6, {}, [.8]], "burg": [[32, 0, 4], [-.6, 0, -1], 5, {}, [.8]], "bettrand": [[-26, 0, 16], [-.5, 0, -1], 5, {}, [.8]], "unter": [[-37, 0, 8], [-.5, 0, -1], 5, {}, [.8]], "haus": [[-8, 0, -22], [0, 0, -1], 4, {}, [.6]], "haus2": [[-20, 7, -31], [1, 0, -.2], 5, {}, [.7]], "first": [[-10, 14, -33], [1, 0, .4], 5, {}, [.7]],
	"bett": [[-40, 11, 8], [-.5, 0, -1], 5, {}, [.8]], "katze": [[-46, 11, -2], [-.9, 0, .6], 5, {}, [.8]], "teddy": [[-46, 11, -28], [.2, 0, -1], 5, {}, [.8]], "tisch": [[40, 16, 6], [.6, 0, -1], 6, {}, [.8]], "tisch2": [[43, 16, -18], [.6, 0, -1], 6, {}, [.8]], "bank": [[22, 19, -48], [-1, 0, .1], 6, {}, [.8]], "regal": [[-20, 13, 46], [-1, 0, 0], 5, {}, [.8]], "regal2": [[-30, 24, 46], [-1, 0, 0], 5, {}, [.8]], "regal3": [[-24, 35, 46], [-.6, 0, -1], 5, {}, [.5]],
	"schrank": [[34, 0, 18], [0, 0, 1], 6, {}, [.8]], "kleider": [[33.4, .8, 28], [0, 0, 1], 6, {}, [.8]], "hut": [[36, 38, 34], [1, 0, .4], 6, {}, [.8]], "blick": [[30, 38, 28], [-.6, 0, -1], 1, {}, [.4]], "loch": [[21, 0, 57], [1, 0, 0], 6, {}, [1.2]], "maus": [[49, -12, 48], [-.5, 0, -1], 6, {}, [.8]], "maus2": [[0, -12, 40], [.6, 0, -1], 6, {}, [.8]], "tor": [[-11.8, 0, 46], [0, 0, 1], 5, {}, [.5]], "krakel": [[-11.8, -60, -12], [.4, 0, 1], 6, {}, [.8]], "krakel2": [[8, -60, -2], [-1, 0, .4], 6, {}, [.8]],
	"auto": [[12, 0, 13], [0, 0, -1], 6, {ride = "auto"}, [2.2]], "flieger": [[36, 38, 35.5], [0, 0, -1], 5, {ride = "flieger"}, [2.6]], "zug": [[-8, 0, 33], [0, 0, 1], 6, {ride = "zug"}, [4.0]], "murmel": [[-23, 35, 44.6], [1, 0, 0], 5, {ride = "murmel"}, [4.5]], "katapult": [[47, 16, -22.6], [-1, 0, 0], 5, {ride = "katapult"}, [2.0]], "stuhl": [[31.2, 7.2, -8.4], [-1, 0, .5], 3, {}, [.4]],
	"nacht": [[53.5, 16, -41], [0, 0, -1], 4, {}, [3.0]], "robo": [[24, 0, -45], [0, 0, 1], 4, {}, [3.0]], "domino": [[18.6, 0, -22.8], [0, 0, -1], 4, {}, [2.6]], "teufel": [[29, 0, -35], [-1, 0, 0], 4, {}, [1.3]], "miau": [[-49.6, 11, 2.4], [0, 0, 1], 3, {}, [3.0]], "walzer": [[15.4, 19, -45.6], [0, 0, -1], 4, {}, [2.2]]}
func _ready() -> void:
	seed(5); var a := Array(OS.get_cmdline_user_args()); var nah := "nah" in a; var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("kinder"); m.start(true); var sk: Skater = m.sk; var lv = m.level
	for k: String in a:
		if not T.has(k): continue
		var q: Array = T[k]; var o: Dictionary = q[3]; var d := Vector3(q[1][0], 0, q[1][2]).normalized(); var p := Vector3(q[0][0], q[0][1], q[0][2]); var g := sk.ray(p + Vector3.UP * 3, p + Vector3.DOWN * 20); if g: p = g.position + Vector3.UP * .03
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.cam.set_process(true); var t := 0.0; var n := 0; var done := false
		while n < q[4].size():
			var b := {x = 1}
			if o.has("dir"): b.dir = o.dir
			if o.has("jump"): b.jump = true
			if o.has("ride") and lv.ride != "": b.dir = Vector2(0, -1) 
			if o.has("hop"): b.jump = sk.position.x > o.hop and lv.ride == ""
			if o.has("flip") or o.has("grab"): b.jump = sk.position.z > -98 and sk.position.z < -86.6
			m.inp.bot = b
			if (o.has("flip") or o.has("grab")) and sk.st == 1 and sk.position.z > -87 and not done: b["flip" if o.has("flip") else "grab"] = true; done = o.has("flip")
			if o.has("bail") and t > 1.0 and not done: done = true; sk.bail("vorn")
			await get_tree().process_frame; t += 1.0 / 60
			if t >= q[4][n]:
				if nah: m.cam.set_process(false); var c := sk.position + Vector3.UP * .8; m.cam.look_at_from_position(c + sk.fwd.cross(Vector3.UP).normalized() * 2.4 + Vector3.UP * .5 + sk.fwd * 1.2, c); m.cam.fov = 50
				get_viewport().scaling_3d_scale = 1.0; await get_tree().process_frame; await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s%d.jpg" % [k, n], .9); print("shot ", k, n, " ", sk.position.snappedf(.1), " st ", sk.st, " ", sk.trick.get("name", ""), " v ", snappedf(sk.vel.length(), .1)); n += 1; m.cam.set_process(true); get_viewport().scaling_3d_scale = .3
	get_tree().quit()
