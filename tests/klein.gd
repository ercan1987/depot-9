extends Node
## Fährt Kleinkram an und prüft, dass er fliegt, liegen bleibt und nach Neustart wieder steht
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var w: String = a[0] if a else "halle"; var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame
	if w != "halle": await m.set_world(w)
	m.start(true); var sk: Skater = m.sk; var ok := 0; var no := []; var shot := 0; var gl := DisplayServer.get_name() != "headless"
	for i in m.level.small.size():
		var p: Dictionary = m.level.small[i]; var done := false
		for k in 8:
			var d := Vector3(cos(k * PI / 4), 0, sin(k * PI / 4)); var s: Vector3 = p.home - d * 2.2; var g := sk.ray(s + Vector3.UP * .6, s + Vector3.DOWN * (p.h + .7))
			if g.is_empty() or sk.ray(g.position + Vector3.UP * .5, p.home): continue
			m.level.small_reset(); m.rig.stop_ragdoll(); sk.spawn(g.position + Vector3.UP * .02, d); sk.vel = d * 6.0; m.cam.snap(); m.inp.bot = {x = 1}
			for j in 60: await get_tree().physics_frame
			if gl and p.st != 0 and shot < 4 and i % 5 == 0: await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/k_%d.jpg" % shot, .9); shot += 1
			if p.st == 0: continue
			for j in 480:
				await get_tree().physics_frame
				if p.st == 2: break
			done = p.st == 2 and p.n.position.y > p.home.y - 12.0; if not done: no.append([p.t, p.home.snapped(Vector3.ONE * .1), p.st, p.n.position.snapped(Vector3.ONE * .1)])
			else: ok += 1
			break
		if p.st == 0: no.append([p.t, p.home.snapped(Vector3.ONE * .1), "nicht erreicht"])
		if gl and shot >= 4: break
	print("KLEIN ", w, " ok ", ok, " von ", m.level.small.size(), " Rest ", no.slice(0, 12)); get_tree().quit()
