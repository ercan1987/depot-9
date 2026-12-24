extends Node
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("ski"); m.start(true); var sk: Skater = m.sk
	for v: float in [8, 12, 16, 20, 24]:
		for ol: bool in [false, true]:
			var g := sk.ray(Vector3(-12, 40, -106), Vector3(-12, 20, -106)); sk.spawn(g.position, Vector3(0, 0, 1)); sk.vel = Vector3(0, 0, v); var top := 0.0; var land := []; var v0 := 0.0; var a := false
			for k in 600:
				var z := sk.position.z; m.inp.bot = {x = 1, jump = ol and z > -98 and z < -86.4}
				await get_tree().physics_frame
				if not a and sk.st == 1 and sk.position.z > -88: a = true; v0 = sk.vel.length(); top = 0
				if a: top = maxf(top, sk.position.y)
				if a and sk.st != 1: land = [sk.position.snappedf(.1), sk.st, sk.surf]; break
			print("v ", v, " Ollie ", ol, " Absprung ", snappedf(v0, .1), " Höhe ", snappedf(top, .1), " Landung ", land)
	get_tree().quit()
