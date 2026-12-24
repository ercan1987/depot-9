extends Node
## Rampen-Prüfung: fährt jede Rampenkante eines Levels an und misst Flughöhe, Deckentreffer, Stürze. Aufruf: -- <welt> [namensteil]
func _ready() -> void:
	seed(4); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame
	var a := OS.get_cmdline_user_args(); var w: String = a[0] if a.size() else "halle"
	if w != "halle": await m.set_world(w)
	m.start(true); var sk: Skater = m.sk; var lv: Level = m.level; var sum := [0, 0, 0, 0]; var bad := 0; var ev := {bail = 0}
	sk.event.connect(func(k: String, _v: Variant) -> void:
		if k == "bail": ev.bail += 1; ev.w = [_v, sk.position.snappedf(.1), sk.vel.snappedf(.1)])
	for r: Level.Rail in lv.rails:
		if not r.lip or (a.size() > 1 and not r.name.contains(a[1])): continue
		var n := 0; var hit := 0; var bail := 0; var none := 0; var top := 0.0; var at := []
		for f: float in ([.12, .3, .5, .7, .88] if not r.closed else [0.0, .125, .25, .375, .5, .625, .75, .875]):
			for v: float in [8.0, 11.5]:
				var c: Vector3 = r.at(r.length * f); var q: Vector3 = r.inward(r.length * f); var p := Vector3.ZERO; var run := 0.0
				for k in range(3, 18):   # so weit zurück, wie der Boden eben und frei ist
					var g := sk.ray(c + q * k + Vector3.UP * -.1, c + q * k + Vector3.DOWN * 10.0)
					if g.is_empty() or g.normal.y < .97: 
						if run > 0: break
						continue
					if run > 0 and (absf(g.position.y - p.y) > .05 or not sk.ray(p + Vector3.UP * .5, g.position + Vector3.UP * .5).is_empty()): break
					p = g.position; run = k
				if run == 0: none += 1; continue
				sk.spawn(p + Vector3.UP * .02, -q); sk.vel = -q * v; ev.bail = 0; m.combo.reset(); m.inp.bot = {x = 1, jump = true}; var t := 0.0; var was := 0.0; var h := 0; var hi := -9.0; var vert := false; n += 1
				while t < 5.0:
					await get_tree().physics_frame; t += 1.0 / 120
					if sk.st == Skater.S.GROUND and sk.position.distance_to(c) < 1.1 + absf(sk.vel.y) * .02: m.inp.bot = {x = 1}
					if sk.st == Skater.S.VERT:
						vert = true; hi = maxf(hi, sk.position.y - c.y)
						if was > .8 and sk.vel.y < 0: h = 1
						was = sk.vel.y
					elif vert and sk.st == Skater.S.GROUND: break
					if ev.bail: break
				top = maxf(top, hi); hit += h; bail += ev.bail
				if not vert: none += 1
				if ev.bail or not vert: at.append("%d%%/%d %s" % [int(f * 100), int(v), "Sturz %s" % [ev.w] if ev.bail else "kein Flug, %s" % sk.position.snappedf(.1)])
		var ok := hit == 0 and bail == 0 and none == 0; bad += 0 if ok else 1; sum[0] += n; sum[1] += hit; sum[2] += bail; sum[3] += none
		print("%s %-22s bei %s  %d Fahrten, höchster Flug %.1f, Decke %d, Sturz %d, ohne Flug %d %s" % ["ok" if ok else "!!", r.name, r.at(r.length * .5).snappedf(1), n, top, hit, bail, none, "" if ok else at.slice(0, 4)])
	print("RAMPEN ", w, ": auffällig ", bad, " Fahrten ", sum[0], " Decke ", sum[1], " Sturz ", sum[2], " ohne Flug ", sum[3]); get_tree().quit()
