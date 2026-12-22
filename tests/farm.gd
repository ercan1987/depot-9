extends Node
## Test: immer wieder dieselbe Schiene grinden darf sich nicht lohnen
func _ready() -> void:
	seed(4); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; m.start(true); var sk: Skater = m.sk; var last := 0
	sk.spawn(Vector3(-10.5, .02, 7.4), Vector3(1, 0, 0)); sk.vel = sk.fwd * 7.0
	for round_ in 12:   # Grind drücken, sobald möglich; danach zurücksetzen auf den Anfang der Stange, Combo läuft weiter
		for i in 260:
			await get_tree().physics_frame; m.inp.bot = {x = 1, grind = i % 24 < 6, dir = Vector2(-signf(sk.bal), 0) if sk.st == Skater.S.GRIND and absf(sk.bal) > .3 else Vector2.ZERO}
			if sk.st == Skater.S.GRIND and sk.rail_d > 6.5: sk.rail_d = .5
		print("nach %4.1f s: Punkte gebankt %6d, offen %6d x%d  (%s)" % [(round_ + 1) * 260 / 120.0, m.combo.score, m.combo.base(), m.combo.mult(), m.combo.text().right(60)])
	print("--- runterspringen und sofort wieder drauf"); m.combo.reset(); sk.spawn(Vector3(-18.8, .02, 7.6), Vector3(1, 0, 0)); sk.vel = sk.fwd * 5.0; var t := 0; var n := {g = 0}
	sk.event.connect(func(k: String, _v: Variant) -> void: n.g += int(k == "grind"))
	for i in 120 * 40:
		await get_tree().physics_frame; t += 1; m.inp.bot = {x = 1, grind = (t % 30) < 10, jump = sk.st == Skater.S.GRIND and sk.trick.t > .25, dir = Vector2.ZERO}
		if sk.position.x > -12.6: sk.position.x = -18.6; sk._snap_vis()
		if i % 600 == 599: print("nach %2d s: %d Grinds, gebankt %d, offen %d x%d" % [(i + 1) / 120, n.g, m.combo.score, m.combo.base(), m.combo.mult()])
	get_tree().quit()
