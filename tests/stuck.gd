extends Node3D
## Test: Steckt ein Sammelobjekt in einer Wand oder schwebt es unerreichbar hoch?
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame
	for w: String in ["park", "mall", "hafen", "flug", "studio", "ski", "raum", "schloss", "kinder"]:
		if w in OS.get_cmdline_user_args(): await m.set_world(w)
	for i in 5: await get_tree().physics_frame
	var sp := get_world_3d().direct_space_state; var n := 0; var bad := 0; var q := PhysicsShapeQueryParameters3D.new(); var s := SphereShape3D.new(); s.radius = .18; q.shape = s; q.collision_mask = 1
	for p in m.level.pickups:
		var at: Vector3 = p.pos; n += 1; q.transform.origin = at; var hit := sp.intersect_shape(q, 1); var r := PhysicsRayQueryParameters3D.create(at, at + Vector3.DOWN * 40.0, 1); var g := sp.intersect_ray(r); var h: float = at.y - g.position.y if g else 99.0; var near := 99.0
		for rl in m.level.rails:
			for k in rl.pts.size() - 1: near = minf(near, Geometry3D.get_closest_point_to_segment(at, rl.pts[k], rl.pts[k + 1]).distance_to(at))
		for v in m.level.vents: near = minf(near, Vector2(v.pos.x - at.x, v.pos.z - at.z).length())
		if hit or (h > 3.6 and near > 2.2): bad += 1; print("%s %s (%.1f %.1f %.1f) über Boden %.1f, nächste Rail %.1f" % ["WAND" if hit else "HOCH", p.kind, at.x, at.y, at.z, h, near])
	print(n, " Objekte, auffällig ", bad); get_tree().quit()
