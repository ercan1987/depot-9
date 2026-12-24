extends Node
## Schussfahrt ohne Eingaben: warum stürzt man?
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("ski"); m.start(true); var sk: Skater = m.sk; var n := 0; var why := {}
	for i in 150:
		var x := randf_range(-22, 22); var z: float = [-136.0, -128.0, -105.0, -60.0, -50.0, -30.0][i % 6]; var g := sk.ray(Vector3(x, 70, z), Vector3(x, 0, z)); if g.is_empty(): continue
		sk.spawn(g.position + Vector3.UP * .03, Vector3(randf_range(-.4, .4), 0, 1).normalized()); sk.vel = sk.fwd * randf_range(4, 14); m.combo.reset(); m.inp.bot = {x = 1}; var last := []
		for k in 600:
			await get_tree().physics_frame
			if sk.st == Skater.S.BAIL:
				n += 1; var key := "%s %s" % [sk.fall, m.level.floor_of(sk.position)]; why[key] = why.get(key, 0) + 1
				if n < 26: print(sk.position.snappedf(.1), " ", sk.fall, " vor: ", last)
				break
			last = [sk.st, sk.vel.snappedf(.1), sk.up.snappedf(.01), sk.fwd.snappedf(.01), sk.surf]
	print("Stürze ", n, " von 150 ", why); get_tree().quit()
