extends Node
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; m.start(false); m.time = 1.0
	for i in 400: await get_tree().process_frame
	print("Modus ", m.mode, " Seite ", m.hud.page); m.start(false); m.sk.spawn(Vector3(-20, 3.6, 13.4), Vector3.RIGHT); m.inp.bot = {x = 1, grind = true}
	for i in 260: await get_tree().process_frame
	print("Tor ", m.level.gate_open, " Ziele ", m.got.keys()); get_tree().quit()
