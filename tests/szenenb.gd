extends Node
## Spielszenen im Spukschloss: fährt, springt, trickst und fotografiert dabei. Aufruf: -- <name> … ("nah" = Kamera dicht an der Figur)
const T := {
	"start": [[8.2, 0, 34], [0, 0, -1], 6, {}, [.5]], "graben": [[20, -2.7, 17.7], [-1, 0, 0], 9, {}, [.8]], "bruecke": [[-14, 0, 27], [.6, 0, -1], 6, {}, [.4]], "friedhof": [[-16, 0, 30], [-1, 0, .6], 6, {}, [.7]], "kapelle": [[16, 0, 38], [1, 0, 0], 6, {}, [.8]], "schale": [[42, 0, -26], [1, 0, 0], 6, {}, [1.0]], "nordhof": [[-10, 0, -49], [1, 0, .1], 7, {}, [.8]], "westhof": [[-46, 0, 20], [0, 0, -1], 6, {}, [.7]],
	"saal": [[8.2, 0, 6], [0, 0, -1], 6, {}, [.8]], "saal2": [[-4, 0, -15], [1, 0, .5], 4, {}, [.6]], "bib": [[-10, 0, 7], [-.4, 0, -1], 5, {}, [.8]], "ahnen": [[-4, 0, -25], [1, 0, 0], 5, {}, [.8]], "galerie": [[22, 7, 6], [0, 0, -1], 5, {}, [.8]], "labor": [[10, 7, -21], [1, 0, -.3], 3, {}, [.8]], "gruft": [[-12, -11, -30], [.2, 0, 1], 5, {}, [.8]], "schatz": [[-24, -11, -20.4], [-1, 0, 0], 6, {}, [1.2]], "gruft2": [[-20, -11, -37], [-1, 0, 0], 6, {}, [.8]], "bein": [[4, -11, -4.4], [1, 0, 0], 4, {}, [.8]],
	"spiegel": [[-10, -36.6, 9], [1, 0, -.5], 5, {}, [.8]], "tor": [[8.2, 0, -28], [0, 0, -1], 4, {}, [.5]], "dach": [[2, 15, 6], [.3, 0, -1], 5, {}, [.8]], "dachstuhl": [[-16, 15, 7], [0, 0, -1], 5, {}, [.8]], "turm": [[14, 24, -24], [.6, 0, -1], 3, {}, [.8]], "turm2": [[15, 34, -25], [.4, 0, -1], 3, {}, [.8]], "wehr": [[30, 7, 55], [-1, 0, 0], 7, {}, [.8]], "wehrw": [[-59, 7, 20], [0, 0, -1], 7, {}, [.8]], "bastion": [[-46, 7, 53], [-1, 0, -.4], 3, {}, [.8]],
	"kutsche": [[2, 0, 25.4], [-1, 0, 0], 5, {ride = "kutsche"}, [1.4]], "teppich": [[2.6, 15, -4.4], [-1, 0, 0], 5, {ride = "teppich"}, [2.2]], "leuchter": [[16.6, 0, -4.2], [-1, 0, 0], 8, {hop = 10.9}, [2.4]], "kanone": [[-51.5, 7, 53.4], [0, 0, -1], 5, {ride = "kanone"}, [2.0]], "blick": [[-20, 15, 11], [.6, 0, .3], 3, {}, [.5]], "west": [[-55, 0, -20], [1, 0, .2], 5, {}, [.4]]}
func _ready() -> void:
	seed(5); var a := Array(OS.get_cmdline_user_args()); var nah := "nah" in a; var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("schloss"); m.start(true); var sk: Skater = m.sk; var lv = m.level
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
