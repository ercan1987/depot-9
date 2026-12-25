extends Node
## Sind alle Gaps schaffbar? Setzt den Skater zufällig im Absprungbereich ab, zielt auf den Landebereich und zählt Treffer.
## godot --headless --fixed-fps 60 res://tests/gaps.tscn -- studio [Versuche] [Namensteil] [ab Nummer]
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var n: int = int(a[1]) if a.size() > 1 else 250; seed(5)
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world(a[0]); m.start(true); var sk: Skater = m.sk; var lv: Level = m.level; var miss := 0
	for i in lv.data.gaps.size():
		var g: Dictionary = lv.data.gaps[i]
		if g.get("ride", false) or g.has("special") or a.size() > 2 and a[2] != "" and not String(g.name).contains(a[2]) or a.size() > 3 and i < int(a[3]): continue
		var ok := 0; var first := ""; var tries := 0
		while tries < n and ok < 3:
			tries += 1; var A: Array = g.a; var B: Array = g.b
			if g.both and randf() < .5: A = g.b; B = g.a
			var e := 4.0 if randf() < .5 else 0.0; var lo := Vector3(A[0][0] - e, A[0][1], A[0][2] - e); var hi := Vector3(A[1][0] + e, A[1][1], A[1][2] + e)
			var p := Vector3(randf_range(lo.x, hi.x), randf_range(lo.y + .5, hi.y), randf_range(lo.z, hi.z)); var h: Dictionary = sk.ray(p, p - Vector3(0, hi.y - lo.y + 2.5, 0), 1)
			if h.is_empty() or h.normal.y < .3: continue
			var q := Vector3(randf_range(B[0][0], B[1][0]), 0, randf_range(B[0][2], B[1][2])); var c := Vector3(clampf(p.x, B[0][0], B[1][0]), 0, clampf(p.z, B[0][2], B[1][2])); if randf() < .5: q = c
			var d := q - p; d.y = 0; d = d.normalized() if d.length() > .3 else Vector3.RIGHT.rotated(Vector3.UP, randf() * TAU); var sn := lv.snow(); var v := randf_range(5, 13.5) if not sn else randf_range(6, 20); var rel := randf_range(.05, 1.1); var gr := randf() < .4; var rot := randf() < .15; var hold := randf() < .3; if randf() < .25: v = randf_range(11, 13.5) * (1.4 if sn else 1.0); d = (Vector3(signf(d.x), 0, 0) if absf(d.x) > absf(d.z) else Vector3(0, 0, signf(d.z)))
			if rot: d = Vector3.RIGHT.rotated(Vector3.UP, randf() * TAU)
			m.combo.reset(); m.gap_n.clear(); m.gap_cool.clear(); m.gap_a.clear(); sk.spawn(h.position + Vector3.UP * .03, d); sk.vel = (d - h.normal * d.dot(h.normal)).normalized() * v; var t := 0.0
			while t < 6.0:
				await get_tree().physics_frame; t += 1.0 / 120; m.time = 100.0; m.inp.bot = {x = 1, jump = t < rel, grind = gr and t > rel, dir = Vector2(0, -1) if hold else Vector2.ZERO}
				if m.gap_n.has(i): ok += 1; first = "%s Richtung %s v %.1f Absprung %.2f%s" % [h.position.snappedf(.1), d.snappedf(.1), v, rel, (" Grind" if gr else "") + (" hoch gehalten" if hold else "")] if first == "" else first; break
				if sk.st == Skater.S.BAIL: break
		if ok == 0: miss += 1
		print("%s %-32s %d in %d  %s" % ["ok  " if ok else "NIE ", g.name, ok, tries, first])
	if a[0] in ["studio", "ski", "raum", "schloss", "kinder"]:
		for r: Level.Rail in lv.rails:
			if not lv.get_script().get_script_constant_map().get("SEILE", {}).has(r.name): continue
			m.gap_n.clear(); m.combo.reset(); sk.spawn(r.at(1.0) + Vector3.UP * .3, r.dir(1.0)); sk.vel = r.dir(1.0) * 7.0; sk._start_grind(r, 1.0); var t := 0.0; var far := 0.0
			while t < 14.0 and m.gap_n.is_empty():
				await get_tree().physics_frame; t += 1.0 / 120; m.time = 100.0; if sk.st == Skater.S.GRIND: far = maxf(far, sk.rail_d)
				m.inp.bot = {x = 1, grind = true, dir = Vector2(clampf(-sk.get("bal") * 3.0, -1, 1), 0) if sk.get("bal") != null else Vector2.ZERO}
			print("%s Seil %s bis %.0f von %.0f m" % ["ok  " if not m.gap_n.is_empty() else "NIE ", r.name, far, r.length])
	print("Gaps nie geschafft: ", miss); get_tree().quit()
