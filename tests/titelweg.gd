extends Node
## Prüft die Titelkamera: Wo kommt sie Bauteilen näher als 0,6 m?
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame
	for w: String in (["halle", "park", "mall", "hafen", "flug", "studio", "ski", "raum", "schloss", "kinder"] if OS.get_cmdline_user_args().is_empty() else Array(OS.get_cmdline_user_args())):
		await m.set_world(w); await get_tree().physics_frame; await get_tree().physics_frame; var bad := []; var pp := Vector3.ZERO
		for i in 1600:
			var c: Array = m.level.title_cam(i * .1); var p: Vector3 = c[0]; var hit := false
			for d: Vector3 in [Vector3.UP, Vector3.DOWN, Vector3.LEFT, Vector3.RIGHT, Vector3.FORWARD, Vector3.BACK]: if m.sk.ray(p, p + d * .6, 7): hit = true
			if i > 0 and (m.sk.ray(pp, p, 7) or m.sk.ray(p, pp, 7)): hit = true
			if hit: bad.append([i * .1, p.snapped(Vector3.ONE * .1)])
			pp = p
		print(w, " ", bad.size(), " ", bad.slice(0, 60).filter(func(q: Array) -> bool: return int(q[0] * 10) % 7 == 0))
	get_tree().quit()
