extends Node
## Spielszenen im Skigebiet: fährt, springt, trickst und fotografiert dabei. Aufruf: -- <name> … ("nah" = Kamera dicht an der Figur)
const T := {
	"start": [[17.4, 0, 9], [-1, 0, -.35], 4, {}, [.6]], "kern": [[14, 0, -12], [-1, 0, .1], 5, {}, [1.0]], "ring": [[-6, -40, 2.4], [1, 0, 0], 9, {}, [1.0, 3.0]], "naht": [[48, -40, 2.4], [1, 0, 0], 9, {}, [1.2, 1.75, 2.3]], "tor": [[0, 0, 46.5], [0, 0, 1], 6, {}, [.5, 1.4]], "ringtor": [[0, -40, -1], [0, 0, -1], 6, {}, [.4]],
	"feld": [[-24, 0, 50], [-1, 0, .2], 8, {}, [1.0]], "sprung": [[-30, 0, 27], [-.2, 0, 1], 10, {jump = true}, [1.4]], "dach": [[-46, 15, 6], [1, 0, -.2], 7, {}, [1.0]], "turm": [[26, 42, -26], [-1, 0, .7], 3, {}, [.6]], "kuppel": [[12, 15, 48], [-.8, 0, -.7], 4, {}, [.8]], "keller": [[50, -8, -24], [-1, 0, -.5], 5, {}, [1.0]], "schuessel": [[-28, 0, -37], [-1, 0, 0], 7, {}, [1.0, 2.0]], "rakete": [[52, 0, 37], [-1, 0, 0], 6, {}, [1.0]],
	"shuttle": [[46, 0, 0], [1, 0, 0], 4, {ride = "shuttle"}, [2.5, 6.0]], "arm": [[31.4, 15, 9], [0, 0, 1], 5, {ride = "arm"}, [3.0]], "post": [[-10, 15, 4], [-1, 0, 0], 5, {ride = "post"}, [3.0]], "jet": [[-60, 0, -17], [0, 0, 1], 5, {jet = 1}, [3.4]], "zentri": [[8, 0, -44], [-1, 0, 0], 5, {}, [1.6]], "labor": [[14, 0, -26], [-.5, 0, -1], 5, {}, [1.0]], "hangar": [[26, 0, -10], [.8, 0, .6], 5, {}, [1.0]], "fracht": [[-24, 0, -4], [-1, 0, .3], 5, {}, [1.0]], "prom": [[15, 0, 30], [-1, 0, .5], 5, {}, [1.0]], "galerie": [[17, 7, 16], [-1, 0, 0], 4, {}, [.8]]}
func _ready() -> void:
	seed(5); var a := Array(OS.get_cmdline_user_args()); var nah := "nah" in a; var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("raum"); m.start(true); var sk: Skater = m.sk; var lv = m.level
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
			if o.has("ride") and lv.ride != "": b.dir = Vector2(0, -1) if o.ride != "arm" else Vector2(.5, 0)
			if o.has("jet"): b.jump = t > 1.6 and (t < 1.8 or t > 2.0)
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
