extends Node
## Absprung aus dem Bob an jeder Stelle der Bahn: wo landet man, welche Gaps zählen?
func _ready() -> void:
	seed(3); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("ski"); m.start(true); var sk: Skater = m.sk; var lv = m.level; var n := {}
	lv._bob_home(1); lv._enter("bob"); lv.docked = false; lv.tv = 3.0; lv.t_wait = 0.0; var i := 0; var td := 0.0; var tv := 3.0
	while i < 120:
		var t := 0.0; m.time = 100.0
		if lv.ride != "bob": lv.t_cool = 0.0; lv.docked = false; lv.td = td; lv.tv = tv; lv.th = 0.0; lv.thv = 0.0; sk.st = Skater.S.GROUND; lv._enter("bob")
		m.inp.bot = {x = 1}
		while t < .7: await get_tree().physics_frame; t += 1.0 / 120
		td = lv.td; tv = lv.tv; var a := sk.position; var v := sk.vel.length()
		if lv.docked: break
		m.inp.bot = {x = 1, jump = true}
		for k in 34: await get_tree().physics_frame
		m.inp.bot = {x = 1}; m.gap_n.clear(); m.gap_cool.clear()
		for k in 700:
			await get_tree().physics_frame

			if sk.launch_ride and sk.st in [Skater.S.GROUND, Skater.S.GRIND, Skater.S.BAIL]: break
			if not sk.launch_ride and k > 60 and sk.st != Skater.S.RIDE: break
		await get_tree().process_frame; await get_tree().process_frame
		if a.y < 14: print("td ", snappedf(td, 1), " ab ", a.snappedf(.1), " v ", snappedf(v, .1), " -> ", sk.position.snappedf(.1), " st ", sk.st, " ", sk.surf, " ", m.gap_n.keys().map(func(q: int) -> String: return lv.data.gaps[q].name))
		i += 1
	get_tree().quit()
