extends Node
## Farbe und Revier ohne Fenster: Tricks fahren, dann Zahlen ausgeben
var m: Node3D
func _ready() -> void:
	m = load("res://scenes/main.tscn").instantiate(); add_child(m)
	for i in 4: await get_tree().process_frame
	m.start(false); m.sk.spawn(Vector3(5, .05, -7), Vector3.RIGHT); var vor := Vector2(0, -1)
	for i in 50: m.inp.bot = {dir = vor}; await get_tree().process_frame
	for i in 16: m.inp.bot = {dir = vor, jump = true}; await get_tree().process_frame
	for i in 6: m.inp.bot = {dir = vor, flip = true}; await get_tree().process_frame
	for i in 150: m.inp.bot = {dir = vor}; await get_tree().process_frame
	var s0: int = m.combo.score; var f0: int = m.farbe.felder.size(); print("nach Flip: Punkte ", s0, " Felder ", f0, " Kleckse ", m.farbe.nr, " Aufschlag ", m.farbe.aufschlag())
	m.sk.spawn(Vector3(5, .05, -7), Vector3.RIGHT); await get_tree().process_frame; m.sk._start_grind(m.level.rails[0], 1.0)
	for i in 60: m.sk.bal *= .5; m.inp.bot = {x = 1}; await get_tree().process_frame
	print("im Grind: Felder ", m.farbe.felder.size(), " Kleckse ", m.farbe.nr, " Netze ", m.farbe.bloecke.size())
	m.start(false); print("nach Neustart: Felder ", m.farbe.felder.size(), " Netze ", m.farbe.bloecke.size()); get_tree().quit()
