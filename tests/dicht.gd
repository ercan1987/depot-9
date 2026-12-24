extends Node
## Dichtheit: schickt von vielen Punkten waagerechte Strahlen los und meldet Glas, das von innen nicht hält. Aufruf: -- <welt>
func _ready() -> void:
	var w: String = OS.get_cmdline_user_args()[0]; var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world(w); m.start(true); await get_tree().physics_frame; await get_tree().physics_frame
	var sk: Skater = m.sk; var bad := 0; var n := 0
	for g in m.level.data.glas:
		var a := Vector3(g[0][0], g[0][1], g[0][2]); var b := Vector3(g[1][0], g[1][1], g[1][2]); var c := Vector3(g[2][0], g[2][1], g[2][2]); var no := (b - a).cross(c - a).normalized(); var mi := (a + c) * .5
		for s in [1.0, -1.0]:
			n += 1; var h := sk.ray(mi + no * s * .3, mi - no * s * .3)
			if h.is_empty(): bad += 1; if bad < 12: print("offen ", mi.snappedf(.1), " von ", (no * s).snappedf(.1))
	print("GLAS ", w, ": ", bad, " von ", n); get_tree().quit()
