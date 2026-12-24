extends Node
## Spielszenen im Skigebiet: fährt, springt, trickst und fotografiert dabei. Aufruf: -- <name> … ("nah" = Kamera dicht an der Figur)
const T := {
	"fahrt": [[-2, 54, -136], [0, 0, 1], 9, {}, [1.2, 2.2]], "kurve": [[4, 40, -118], [.3, 0, 1], 14, {dir = Vector2(1, 0)}, [.5, .9]], "hocke": [[0, 24, -60], [0, 0, 1], 14, {jump = true}, [.7]],
	"back": [[-12, 34, -106], [0, 0, 1], 15, {flip = 0}, [1.75, 1.95, 2.15, 2.35, 2.6]], "grab": [[-12, 34, -106], [0, 0, 1], 15, {grab = 0}, [2.0, 2.3]], "pipe": [[44, 24, -62], [.45, 0, 1], 9, {}, [2.4, 3.0, 3.6]], "sturz": [[0, 24, -60], [0, 0, 1], 14, {bail = 1}, [1.2, 1.7, 3.0]],
	"bob": [[-18, .85, 24], [-1, 0, 0], 4, {ride = "bob"}, [2.0, 3.0]], "mobil": [[2, 0, 20], [0, 0, -1], 5, {ride = "mobil"}, [1.6, 3.2]], "raupe": [[53.6, 0, 30], [0, 0, -1], 4, {ride = "raupe"}, [2.5, 4.0]], "sessel": [[26.6, 0, 20], [0, 0, -1], 5, {ride = "sessel"}, [4.0, 9.0]],
	"lawine": [[7, 53.5, -138], [0, 0, 1], 9, {law = 1}, [2.0, 3.5]], "yeti": [[-46, -10, 40], [-.5, 0, .8], 3, {fuse = 2}, [1.5, 3.4]], "feuerwerk": [[0, 0, 23], [.35, 0, 1], 2, {fuse = 1}, [3.6, 5.0]], "baumshow": [[16, 0, 12], [-.45, 0, 1], 2, {fuse = 5}, [3.0]], "eis": [[-44, 0, 26], [0, 0, 1], 2, {fuse = 3}, [3.0, 3.8]]}
func _ready() -> void:
	seed(5); var a := Array(OS.get_cmdline_user_args()); var nah := "nah" in a; var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("ski"); m.start(true); var sk: Skater = m.sk; var lv = m.level
	for k: String in a:
		if not T.has(k): continue
		var q: Array = T[k]; var o: Dictionary = q[3]; var d := Vector3(q[1][0], 0, q[1][2]).normalized(); var p := Vector3(q[0][0], q[0][1], q[0][2]); var g := sk.ray(p + Vector3.UP * 3, p + Vector3.DOWN * 20); if g: p = g.position + Vector3.UP * .03
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.cam.set_process(true); var t := 0.0; var n := 0; var done := false
		if o.has("fuse"): _fire(lv, o.fuse)
		if o.has("law"): _fire(lv, 0)
		while n < q[4].size():
			var b := {x = 1}
			if o.has("dir"): b.dir = o.dir
			if o.has("jump"): b.jump = true
			if o.has("ride") and lv.ride != "": b.dir = Vector2(0, -1)
			if o.has("flip") or o.has("grab"): b.jump = sk.position.z > -98 and sk.position.z < -86.6
			m.inp.bot = b
			if (o.has("flip") or o.has("grab")) and sk.st == 1 and sk.position.z > -87 and not done: b["flip" if o.has("flip") else "grab"] = true; done = o.has("flip")
			if o.has("bail") and t > 1.0 and not done: done = true; sk.bail("vorn")
			await get_tree().process_frame; t += 1.0 / 60
			if t >= q[4][n]:
				if nah: m.cam.set_process(false); var c := sk.position + Vector3.UP * .8; m.cam.look_at_from_position(c + sk.fwd.cross(Vector3.UP).normalized() * 2.4 + Vector3.UP * .5 + sk.fwd * 1.2, c); m.cam.fov = 50
				get_viewport().scaling_3d_scale = 1.0; await get_tree().process_frame; await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s%d.jpg" % [k, n], .9); print("shot ", k, n, " ", sk.position.snappedf(.1), " st ", sk.st, " ", sk.trick.get("name", ""), " v ", snappedf(sk.vel.length(), .1)); n += 1; m.cam.set_process(true); get_viewport().scaling_3d_scale = .3
	get_tree().quit()
func _fire(lv: Object, i: int) -> void: var z: Dictionary = lv.fuse[i]; z.on = true; z.t = 0.0; lv._ignite(z)
