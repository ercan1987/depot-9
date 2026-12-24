extends Node
## Eistunnel: hunderte Fahrten mit Sprüngen in alle Richtungen, meldet jedes Durchbrechen der Wand
func _ready() -> void:
	seed(9); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("ski")
	m.start(true); var sk: Skater = m.sk; var P := [[-10., 33., -111.], [-10., 29.6, -105.], [-11.6, 24.6, -95.], [-13.6, 19.6, -83.], [-9., 15.4, -70.], [-6.6, 11.8, -57.], [-10.4, 7.4, -43.], [-17., 2.4, -29.], [-21.4, -2.9, -16.5]]; var weg := 0; var n := 0
	for r in 500:
		var i := randi_range(1, 7); var f := randf(); var a := Vector3(P[i][0], P[i][1], P[i][2]).lerp(Vector3(P[i + 1][0], P[i + 1][1], P[i + 1][2]) if i < 8 else Vector3.ZERO, f)
		var h := sk.ray(a, a + Vector3.DOWN * 5)
		if h.is_empty(): continue
		var d := (Vector3(P[i + 1][0], P[i + 1][1], P[i + 1][2]) - Vector3(P[i][0], P[i][1], P[i][2])).normalized() * (1 if randf() < .6 else -1); d = d.rotated(Vector3.UP, randf_range(-.9, .9))
		sk.spawn(h.position + Vector3.UP * .02, Vector3(d.x, 0, d.z).normalized()); sk.vel = d * randf_range(4, 24); m.combo.reset(); n += 1
		var H := []
		for k in 240:
			m.inp.bot = {x = 1, jump = int(k / 14) % 2 == 0, dir = Vector2(sin(k * .05 + r), 0)}
			await get_tree().physics_frame
			var q := sk.position + Vector3.UP * .3
			if q.z < -103 or q.z > -14: break
			var best := 99.0; var y := 0.0
			for j in 8:
				var A := Vector3(P[j][0], P[j][1], P[j][2]); var B := Vector3(P[j + 1][0], P[j + 1][1], P[j + 1][2]); var g := Geometry3D.get_closest_point_to_segment(q, A, B); best = minf(best, g.distance_to(q))
			H.append([sk.position.snappedf(.01), sk.st, sk.vel.snappedf(.1), sk.up.snappedf(.01), snappedf(best, .01)])
			if best > 4.6 and weg < 5: print(H.filter(func(e: Array) -> bool: return e[4] > 2.2).slice(0, 14))
			if best > 4.6: weg += 1; print("WEG ", sk.position.snappedf(.1), " st ", sk.st, " v ", sk.vel.snappedf(.1)); break
	print("TUNNEL ", n, " Fahrten, draußen ", weg); get_tree().quit()
