extends Node
## Schreibt die Kamerastellungen einer Zufallsfahrt mit (für die Prüfung: Blicke hinter Wände und ins Leere)
func _ready() -> void:
	var ua := OS.get_cmdline_user_args(); var w: String = ua[1]; var F: GDScript = load("res://tests/fuzz.gd"); var P: Array = {halle = F.SP, park = F.SPP, mall = F.SPM, hafen = F.SPH, flug = F.SPF, studio = F.SPS, ski = F.SPK, raum = F.SPR, schloss = F.SPB, kinder = F.SPZ}[w]
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame
	if w != "halle": await m.set_world(w)
	seed(int(ua[0])); m.start(true); var sk: Skater = m.sk; var t := 0.0; var next := 0.0; var hop := 0.0; var out := FileAccess.open("/tmp/blick_%s.txt" % w, FileAccess.WRITE); var n := 0; var i := 0; var dur := float(ua[2]) if ua.size() > 2 else 300.0
	while t < dur:
		await get_tree().physics_frame; t += 1.0 / 120; m.time = 100.0; n += 1
		if t > next: next = t + randf_range(.15, 1.1); m.inp.bot = {x = 1, dir = Vector2([-1, 0, 0, 1].pick_random(), 0), jump = randf() < .4, flip = randf() < .1, grind = randf() < .5}
		if t > hop:
			hop = t + 7.0
			if sk.st != Skater.S.BAIL and sk.st != Skater.S.RIDE: var h: Array = P[i % P.size()]; i += 1; m.rig.stop_ragdoll(); sk.spawn(Vector3(h[0], h[1] + (roundf(h[1] / 5.0) * (Mall.ST - 5.0) if w == "mall" else 0.0) + .05, h[2]), Vector3(randf_range(-1, 1), 0, randf_range(-1, 1))); sk.vel = sk.fwd * 5.0; m.cam.snap(); n = -40
		if n % 12 == 0 and n > 0 and sk.position.y > -25.0:
			var c: Transform3D = m.cam.global_transform; var b := c.basis; out.store_line(",".join([c.origin.x, c.origin.y, c.origin.z, b.x.x, b.x.y, b.x.z, b.y.x, b.y.y, b.y.z, b.z.x, b.z.y, b.z.z, m.cam.fov, sk.position.x, sk.position.y, sk.position.z, sk.st].map(func(q: Variant) -> String: return "%.4f" % q)))
	out.close(); print("fertig ", w); get_tree().quit()
