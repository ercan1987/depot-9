extends Node
## Fliegt eine Kante gezielt mit verschiedenen Tempi und Linien an und meldet Gaps. Aufruf: -- <welt> x0 x1 y z dirx dirz
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world(a[0]); m.start(true); var sk: Skater = m.sk; Engine.time_scale = 4.0; Engine.physics_ticks_per_second = 480; Engine.max_physics_steps_per_frame = 64
	var d := Vector3(float(a[5]), 0, float(a[6])).normalized()
	for x: float in [float(a[1]), (float(a[1]) + float(a[2])) / 2, float(a[2])]:
		for v: float in [8.0, 11.0, 14.0, 17.0]:
			for j: float in [99.0, .25, .5, .8, 1.1, 1.4]:
				var p := Vector3(x, float(a[3]), float(a[4])); var g := sk.ray(p + Vector3.UP * 3, p + Vector3.DOWN * 6); if g: p = g.position + Vector3.UP * .03
				sk.spawn(p, d); sk.vel = d * v; var t := 0.0; var top := -99.0; var n: int = m.gaps_done.size() if "gaps_done" in m else 0; var land := Vector3.ZERO; var air := false; m.gap_n.clear(); m.gap_cool.clear(); m.gap_a.clear(); m.combo.reset()
				while t < 4.5:
					m.inp.bot = {x = 1, dir = Vector2(0, -1), jump = t > j - .3 and t < j}
					await get_tree().physics_frame; t += 1.0 / 120; top = maxf(top, sk.position.y)
					if sk.st == 1: air = true
					elif air and t > .4 and land == Vector3.ZERO and sk.st == 0: land = sk.position
				print("%s x %.0f v %.0f j %.2f top %.1f land %s end %s st %d" % [m.gap_n.keys().map(func(i: int) -> String: return m.level.data.gaps[i].name), x, v, j, top, land.snapped(Vector3.ONE * .1), sk.position.snapped(Vector3.ONE * .1), sk.st])
	get_tree().quit()
