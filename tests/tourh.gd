extends Node
## Test: Wege durch den Hafen. [Start, Richtung, Tempo, Dauer, Ziel-Ebene, Option]
const T := {
	"Kai ins Dock": [[-30, 0, 16], [0, 0, -1], 6, 5, "dock"], "Dock hoch": [[-30, -8, -2], [0, 0, 1], 10, 5, "kai", "crouch"], "Tunnel": [[-10, -8, -4], [0, 0, -1], 7, 7, "dock"], "Dampfstoß": [[-4, -8, -47], [1, 0, 0], 5, 5, "kai"], "Dockpumpe": [[-29, -8, -3], [0, 0, 1], 5, 4, "kai"], "Dockpumpe Nord": [[-24, -8, -3], [0, 0, -1], 5, 4, "kai"],
	"Rampe A2": [[2.5, 0, -25.75], [-1, 0, 0], 8, 4, "stapel"], "A2-A1": [[-10, 2.6, -25.75], [-1, 0, 0], 7, 4, "stapel"], "A1-B2": [[-31, 2.6, -25], [0, 0, -1], 7, 3, "stapel"], "B2-C3": [[-28, 5.2, -31.5], [0, 0, -1], 7, 3, "stapel"], "Mega": [[-38.6, 7.8, -40], [0, 0, 1], 6, 5, "dock"], "Rampe Ost": [[38, 0, -32.25], [-1, 0, 0], 8, 4, "stapel"], "A2-B3": [[5, 5.2, -25], [0, 0, -1], 7, 3, "stapel"], "Kranwinde": [[-50, 5.2, -46.9], [-1, 0, 0], 5, 4, "stapel"],
	"Gangway": [[11, 0, 18.9], [-1, 0, 0], 7, 6, "kai", "oben"], "Seitenpforte": [[-36, 0, 16], [0, 0, 1], 6, 4, "deck"], "Lukenlüfter": [[-24.9, 5, 29], [-1, 0, 0], 6, 4, "deck"], "Niedergang": [[-33, 5, 21.25], [-1, 0, 0], 8, 4, "bruecke"], "Brückendeck": [[-48.3, 9.5, 37], [0, 0, -1], 8, 4, "bruecke"], "Schornsteinzug": [[-54, 14, 33], [-1, 0, 0], 4, 4, "bruecke"], "Laderaum": [[-14, 5, 21.4], [0, 0, 1], 5, 5, "deck"], "Fontäne": [[-15, -1.5, 45], [0, 0, -1], 5, 4, "deck"],
	"Spirale runter": [[51, 15, 36.2], [1, 0, 0], 5, 22, "kai"], "Nebelhorn": [[53.8, 15, 36.9], [.55, 0, .83], 4, 3, "bruecke", "horn"], "Terrasse": [[36, 0, -43], [1, 0, 0], 7, 4, "kai"], "Fischtreppe": [[52, 1.5, -34], [0, 0, 1], 6, 4, "kai"], "Klappbrücke": [[18, 0, 16], [1, 0, 0], 7, 4, "kai"], "Markise": [[33.8, 2.9, -17.4], [1, 0, 0], 5, 4, "kai"],
	"Aufzug": [[3.1, 0, -20.9], [0, 0, 1], 4, 30, "kran", "lift"], "Kranlauf": [[-8.8, 25, -40], [0, 0, 1], 6, 8, "kran"], "Kransprung": [[-6, 25, -19], [0, 0, 1], 7, 5, "dock"], "Wasser": [[-59, 0, 16], [0, 0, 1], 6, 7, "kai", "nass"], "Möwe": [[-29, 0, 14.5], [0, 0, 1], 3, 2, "kai", "moewe"],
	"Schlepper": [[44, 0, 20], [-1, 0, 0], 5, 150, "kai", "race"], "Laufkatze": [[-6, 0, -20.9], [0, 0, 1], 3, 200, "kai", "crane"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("hafen"); m.start(true); var sk: Skater = m.sk; var lv: Hafen = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a: continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); lv.race_best = 0.0; m.extra.clear(); sk.boost.clear(); m.combo.reset(); m.got.clear(); m.gap_n.clear(); var p := Vector3(q[0][0], q[0][1] + .03, q[0][2]); var d := Vector3(q[1][0], 0, q[1][2])
		for v in lv.vents: v.cool = 0
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1, jump = opt == "crouch"}; var t := 0.0; var bails := 0; var last := -1; var seen := {}; var ex := ""; var top := p.y; var hold := 0.0; var gi := 0
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; seen[lv.floor_of(sk.position)] = true; top = maxf(top, sk.position.y)
			match opt:
				"race":
					if lv.rider >= 0:
						var c := lv.tugs[0]; var g := lv.gates[lv.gi]; var to: Vector3 = g.p + g.d * 2.0 - c.p; var e := angle_difference(c.a, atan2(to.x, to.z)); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.2, -1, 1), -1.0 if absf(e) < .5 else 0.0)}; gi = maxi(gi, lv.gi); ex = "Boje %d/%d bei %s" % [lv.gi, lv.gates.size() - 1, c.p.snappedf(.1)]
						if lv.race_best > 0: ex = "Ziel nach %.1f s, Bestzeit %.1f" % [t, lv.race_best]; break
					elif t > 5: ex = "nicht an Bord, %s" % sk.position; break
				"crane":
					if lv.k_on:   # hinfahren, senken, packen, anheben, zum Ziel, absetzen
						var tz := 0.0; var ty := 0.0
						if lv.k_load < 0:
							for b in lv.k_box:
								if not b.done: tz = b.z; ty = b.y + 2.7; break
						else:
							for g in lv.k_goal:
								if not g.done: tz = g.z; ty = g.y; break
						var dz: float = tz - lv.k_z; var high: float = 14.0; var b := {x = 1}
						if absf(dz) > .35: b.dir = Vector2(0 if lv.k_y < high - .5 else clampf(-dz * .5, -1, 1), -1.0 if lv.k_y < high else 0.0)
						else: b.dir = Vector2(clampf(-dz * .5, -1, 1), 1.0)
						m.inp.bot = b; ex = "%d Container, z %.1f y %.1f" % [lv.loads, lv.k_z, lv.k_y]
						if int(t * 120) % 600 == 0: print("   ", int(t), " ", ex, " Last ", lv.k_load, " v ", lv.k_v)
						if lv.loads == 3: ex = "alle 3 nach %.0f s" % t; break
					elif t > 4: ex = "nicht an Bord %s" % sk.position; break
				"lift":
					if sk.st == Skater.S.GROUND and lv.on_lift(sk.position): sk.vel = Vector3.ZERO; m.inp.bot = {x = 1, dir = Vector2(0, 1)} if lv.lift_busy else {x = 1, dir = Vector2(0, -1)}
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			last = sk.st
		var ok: bool = seen.has(q[4])
		if opt == "race": ok = lv.race_best > 0
		if opt == "crane": ok = lv.loads == 3
		if opt == "horn": ok = top > 20.0
		if opt == "oben": ok = top > 4.95
		if opt == "moewe": ok = lv.gulls_n > 0
		if opt == "nass": ok = sk.position.y > -.1 and sk.position.z < 17.0; ex = "Lage %s" % sk.position.snappedf(.1)
		bad += 0 if ok else 1; print("%s %-18s Ziel %-8s Ende %-8s %s Stürze %d Gaps %s %s" % ["ok  " if ok else "FEHLT", k, q[4], lv.floor_of(sk.position), sk.position.snappedf(.1), bails, m.gap_n.keys(), ex])
	print("Fehler: ", bad); get_tree().quit()
