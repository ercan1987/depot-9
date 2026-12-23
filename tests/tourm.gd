extends Node
## Test: Wege durch die Mall. [Start (Höhe in 5er-Geschossen), Richtung, Tempo, Dauer, Ziel-Ebene, Option]
const T := {
	"Rolltreppe hoch": [[-4, 0, 2.4], [-1, 0, 0], 4, 7, "og1"], "Rolltreppe runter": [[-24, 5, -2.4], [1, 0, 0], 4, 6, "eg"], "Obere hoch": [[3, 5, 2.4], [-1, 0, 0], 4, 7, "og2"], "Obere runter": [[-15, 10, -2.4], [1, 0, 0], 4, 6, "og1"],
	"Mittelrampe hoch": [[-3, 0, 0], [-1, 0, 0], 11, 4, "og1"], "Fahrsteig runter": [[22, 0, -2.4], [1, 0, 0], 4, 7, "ug"], "Fahrsteig hoch": [[45, -5, 2.4], [-1, 0, 0], 4, 8, "eg"], "Garagenrampe": [[22, 0, 0], [1, 0, 0], 5, 5, "ug"],
	"Westrampe": [[-42, 10, -9], [0, 0, 1], 5, 6, "og1"], "Westrampe hoch": [[-42, 5, 15], [0, 0, -1], 8, 6, "og2"],
	"Matratzensprung": [[-43, 0, 23], [0, 0, 1], 5, 4, "og1"], "Bettgeflüster": [[-36.4, 0, 23], [0, 0, 1], 5, 4, "eg"], "Daunenflug": [[-29.8, 0, 23], [0, 0, 1], 5, 4, "og1"], "Bällebad": [[35.5, 5, -15], [0, 0, -1], 6, 5, "og2", "hop"], "Boxring": [[23.6, 5, 17.6], [0, 0, 1], 6, 5, "og2", "jump"],
	"Lüfter West": [[-30, 15, 16.5], [0, 0, 1], 5, 4, "dach"], "Lüfter Ost": [[33, 15, -16.5], [0, 0, -1], 5, 4, "dach"],
	"Schaufenster": [[-45.7, 0, -13], [0, 0, -1], 6, 3, "eg", "pane"], "Bowling": [[-20, 5, 18.75], [-1, 0, 0], 9, 6, "og1", "strike"], "Kinosprung": [[-11, 15, -19.5], [-1, 0, 0], 7, 4, "og2"], "Brunnensturz": [[4, 0, 0], [1, 0, 0], 6, 6, "eg", "dive"],
	"Platte": [[17.6, .5, 26], [0, 0, -1], 2, 3, "eg"], "Aufzug": [[27.6, 0, -11], [0, 0, -1], 4, 60, "dach", "lift"], "Roboter": [[0, 0, 0], [1, 0, 0], 7, 3, "eg", "robot"],
	"Rennen": [[37.4, 20, 5], [0, 0, -1], 3, 130, "ug", "race"], "Wagensprung": [[37.4, 20, 5], [0, 0, -1], 3, 19, "og2", "leap"], "Neonring": [[14, 10, 4.3], [1, 0, 0], 7, 14, "og2", "ring"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("mall"); m.start(true); var sk: Skater = m.sk; var lv: Mall = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a: continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); lv.race_best = 0.0; m.extra.clear(); sk.boost.clear(); m.combo.reset(); m.got.clear(); var fl := roundf(q[0][1] / 5.0); var p := Vector3(q[0][0], q[0][1] + fl * (Mall.ST - 5.0) + .03, q[0][2]); var d := Vector3(q[1][0], 0, q[1][2])
		for v in lv.vents: v.cool = 0
		if opt == "robot": p = lv.bots[0].home + Vector3(-3, .03, 0)
		if opt == "dive":
			for r in lv.rails:
				if r.name == "Glasdach-First": p = Vector3(-6, r.at(0).y - .06, 0)
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1}; var t := 0.0; var bails := 0; var last := -1; var seen := {}; var lt := 0.0; var ex := ""; var mg := 0; var vm := 0.0; var hits := 0; var rev := 0.0
		if opt == "ring":
			for r in lv.rails:
				if r.name == "Neonring": sk.st = Skater.S.AIR; sk.vel = r.dir(1.0) * 8.0; sk.position = r.at(1.0); sk._start_grind(r, 1.0)
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; seen[lv.floor_of(sk.position)] = true
			match opt:
				"race", "leap":
					if lv.rider >= 0 and sk.vel.length() < 1.0 and t > 4: hits += 1
					if hits > 60 and t < rev: pass
					elif hits > 60: hits = 0; rev = t + 1.0
					if hits == 240: hits += 1; print("   klemmt bei ", sk.position, " Tor ", lv.gi)
					if lv.rider >= 0:
						var c := lv.carts[lv.rider]; var g := lv.gates[lv.gi]; var to: Vector3 = g.p + g.d * 1.5 - c.p; var e := angle_difference(c.a, atan2(to.x, to.z)); var b := {x = 1, dir = Vector2(clampf(-e * 2.4, -1, 1), .5 if absf(e) > 1.1 and c.v.length() > 5.0 else 0.0)}; vm = maxf(vm, c.v.length())
						if t < rev: b = {dir = Vector2(clampf(e * 2.4, -1, 1), 1)}
						if opt == "leap" and lv.gi > 7: b.jump = int(t * 8) % 2 == 0
						m.inp.bot = b; mg = maxi(mg, lv.gi)
						if lv.race_best > 0: ex = "Ziel nach %.1f s, Bestzeit %.1f" % [t, lv.race_best]; seen["ug"] = true; break
					elif t > 3 and opt == "race" and mg > 0: ex = "Tor %d/%d, abgebrochen bei %s" % [mg, lv.gates.size() - 1, sk.position]; break
				"jump": m.inp.bot = {x = 1, jump = sk.position.z > 18.4 and sk.position.z < 19.4}
				"hop": m.inp.bot = {x = 1, jump = sk.position.z > -18.6 and sk.position.z < -17.4}
				"dive": m.inp.bot = {x = 1}
				"lift": m.inp.bot = {}
				"ring": sk.bal = 0
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			if a and (sk.st != last or (t - lt) > (.25 if q[3] < 20 else 1.0)): lt = t; print("   %.2f %s (%.1f %.2f %.1f) v%.1f %s mv%d tor %d" % [t, Skater.S.keys()[sk.st], sk.position.x, sk.position.y, sk.position.z, sk.vel.length(), lv.floor_of(sk.position), sk.mover, lv.gi])
			last = sk.st
		var ok: bool = seen.has(q[4])
		match opt:
			"race": ok = lv.race_best > 0; ex += " Tor %d vmax %.1f" % [mg, vm]
			"strike": ok = m.got.has("strike"); ex = "umgefallen %s" % [lv.lane_n]
			"pane": ok = lv.windows > 0
			"robot": ok = lv.bots_n > 0
			"ring": ok = m.got.has("ring"); ex = "%.1f von %.1f" % [lv.g_len, lv.g_rail.length if lv.g_rail else 0.0]
			"dive": ok = m.got.has("dive")
		bad += int(not ok); print("%s %-18s Ziel %-7s Ende %-7s (%.1f %.2f %.1f) Stürze %d %s" % ["ok  " if ok else "FEHLT", k, q[4], lv.floor_of(sk.position), sk.position.x, sk.position.y, sk.position.z, bails, ex])
	print("Fehler: ", bad); get_tree().quit()
