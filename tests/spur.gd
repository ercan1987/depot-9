extends Node
## Test: Spur eines einzelnen Wegs. Aufruf: -- <x y z dx dz tempo sekunden [jump-Zeiten …]>
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("flug"); m.start(true); var a: Array = Array(OS.get_cmdline_user_args()).map(func(s: String) -> float: return float(s)); var sk: Skater = m.sk
	sk.spawn(Vector3(a[0], a[1] + .03, a[2]), Vector3(a[3], 0, a[4]).normalized()); sk.vel = Vector3(a[3], 0, a[4]).normalized() * a[5]; var t := 0.0; var i := 0
	while t < a[6]:
		await get_tree().physics_frame; t += 1.0 / 120; var j := false
		for k in range(7, a.size()): j = j or (t > a[k] and t < a[k] + .12)
		m.inp.bot = {x = 1, jump = j}
		if i % 30 == 0: print("%.2f %s v %s st %d %s lüftet %.1f Schirm %s press %s" % [t, sk.position.snappedf(.1), sk.vel.snappedf(.1), sk.st, sk.rail.name if sk.st == Skater.S.GRIND else "", sk.air_t, m.level.chute_on, sk.inp.jump_down])
		i += 1
	get_tree().quit()
