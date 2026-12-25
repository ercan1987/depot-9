extends Node
## Test: Wege durch das Kinderzimmer. [Start, Richtung, Tempo, Dauer, Ziel-Ebene, Option]
const T := {
	"Start": [[17, 0, 45.6], [-.25, 0, -1], 7, 4, "boden"], "Mauseloch": [[20.5, 0, 47], [0, 0, 1], 7, 3, "maus"], "Wandrampe hinunter": [[21, 0, 57], [1, 0, 0], 8, 6, "maus"], "Wandrampe hinauf": [[49, -12, 57], [-1, 0, 0], 13, 7, "maus", "hoch0"], "Mauseloch hinaus": [[20.5, 0, 57.4], [0, 0, -1], 7, 3, "boden"], "Mausetor": [[49, -12, 57], [0, 0, -1], 7, 4, "maus"],
	"Nussschale": [[2, -12, 29], [1, 0, 0], 8, 6, "maus"], "Käse": [[37, -12, 26], [-1, 0, 0], 9, 4, "maus", "hoch-9.6"], "Mause-Quarter": [[4, -12, 35], [-1, 0, 0], 8, 4, "maus"], "Streichholzschachtel": [[44, -12, 39], [1, 0, 0], 8, 3, "maus", "hoch-10.6"], "Astloch hinab": [[-6, 0, 46.5], [1, 0, 0], 5, 4, "maus"], "Mausefalle": [[1, -12, 40], [0, 0, 1], 5, 6, "boden"],
	"Lineal": [[-33.2, 0, 19], [0, 0, -1], 13, 6, "bett"], "Rutsche": [[-50, 11, 6], [0, 0, 1], 7, 5, "boden"], "Rutsche hinauf": [[-50, 0, 38], [0, 0, -1], 14, 6, "bett"], "Rennbahn": [[-38.4, 11, 6], [0, 0, 1], 8, 6, "regal"], "Rennbahn zurück": [[-38.4, 13, 48], [0, 0, -1], 7, 6, "bett"], "Deckental": [[-52, 11, -8.5], [0, 0, 1], 7, 6, "bett"], "Kissen": [[-54, 11, -22], [0, 0, -1], 8, 4, "bett", "hoch12"], "Springkissen": [[-26, 0, -32.4], [-1, 0, 0], 5, 5, "bett"],
	"Tischrampe": [[37.6, 0, 28], [0, 0, -1], 13, 10, "tisch"], "Heft-Halfpipe": [[52.5, 16, -7.2], [0, 0, 1], 7, 6, "tisch"], "Tastatur": [[43, 16, -32], [1, 0, 0], 8, 4, "tisch", "hoch16.9"], "Buch-Kicker": [[56, 16, 4.2], [-1, 0, 0], 8, 3, "tisch", "hoch16.8"], "Linealbrücke": [[44, 16, -50], [-1, 0, 0], 11, 6, "tisch", "hoch19"], "Fensterbank": [[22, 19, -48], [-1, 0, 0], 8, 6, "tisch"], "Eisstiel hinunter": [[17.2, 19, -47], [0, 0, 1], 5, 5, "puppen"], "Eisstiel hinauf": [[17.2, 14, -30.4], [0, 0, -1], 11, 4, "tisch"],
	"Puppentreppe 1": [[-21, 0, -40], [1, 0, 0], 11, 5, "puppen", "hoch7"], "Puppentreppe 2": [[-5, 7, -40], [1, 0, 0], 11, 5, "puppen", "hoch14"], "Durchs Puppenhaus": [[-14, 0, -31.6], [1, 0, 0], 7, 3, "puppen"], "Puppen-Quarter": [[-10, 0, -34], [-1, 0, 0], 7, 4, "puppen"], "Balkontür": [[-2, 14, -34], [1, 0, 0], 7, 3, "puppen"], "Unterm Bett": [[-30, 0, -10], [-1, 0, 0], 9, 5, "boden"],
	"Buchrampe 1": [[-56, 13, 51.4], [1, 0, 0], 12, 6, "regal", "hoch24"], "Buchrampe 2": [[-20, 24, 45.2], [-1, 0, 0], 12, 6, "regal", "hoch35"], "Regaldach-Pipe": [[-38, 35, 50.7], [1, 0, 0], 8, 7, "regal"], "Regal-Quarter": [[-26, 13, 46], [1, 0, 0], 7, 4, "regal"], "Regal-Quarter 2": [[-48, 24, 46], [-1, 0, 0], 7, 4, "regal"],
	"Kleiderschrank": [[34, 0, 20], [0, 0, 1], 9, 4, "schrank"], "Kleidergasse": [[33.4, .8, 29], [0, 0, 1], 8, 4, "schrank"], "Koffer-Quarter": [[35, 38, 30], [0, 0, 1], 8, 5, "schrank"], "Hutschachtel": [[36, 38, 41.8], [1, 0, 0], 9, 7, "schrank"], "Pustewind": [[56.6, 16, 4.6], [1, 0, 0], 5, 7, "schrank"], "Aufzug": [[56, 0, 16], [0, 0, 1], 3, 60, "schrank", "lift"],
	"Ab ins Bild": [[-11.8, 0, 47], [0, 0, 1], 8, 4, "krakel", "gap"], "Krakel-Ausgang": [[12, -60, 11], [0, 0, 1], 8, 4, "boden"], "Zweites Bild": [[32, 0, -47], [0, 0, -1], 8, 4, "krakel"], "Krakel zurück": [[-11.8, -60, -12], [0, 0, -1], 8, 4, "boden"], "Buntstift-Wellen": [[0, -60, 0], [1, 0, 0], 8, 7, "krakel"], "Regenbogen": [[-13, -60, 5.2], [1, 0, 0], 10, 4, "krakel", "hoch-57.2"], "Krakelkiste": [[-10, -60, -6.5], [1, 0, 0], 9, 3, "krakel", "hoch-59.3"],
	"Planschbecken": [[-5, 0, 33], [0, 0, -1], 9, 6, "boden"], "Teppich": [[-20, 0, 41], [0, 0, -1], 8, 6, "boden"], "Türspalt": [[4, 0, 48], [0, 0, 1], 6, 2, "boden"],
	"Spieluhr": [[15.4, 19, -45.6], [0, 0, -1], 4, 5, "tisch", "fx spieluhr"], "Roboter": [[24, 0, -45], [0, 0, 1], 4, 8, "boden", "fx roboter"], "Domino": [[18.6, 0, -22.8], [0, 0, -1], 4, 11, "boden", "fx domino"], "Springteufel": [[29, 0, -35], [-1, 0, 0], 4, 5, "boden", "fx teufel"], "Licht aus": [[47, 16, -44.5], [1, 0, 0], 4, 5, "tisch", "fx licht"], "Katze wecken": [[-49.6, 11, 2.4], [0, 0, 1], 4, 6, "bett", "fx katze"], "Heizung": [[-10, 0, -44.6], [0, 0, -1], 4, 6, "boden", "fx heizung"], "Zinnsoldat": [[22.4, 0, 20], [0, 0, -1], 8, 3, "boden", "zinn"], "Seifenblase": [[0, 0, 0], [0, 0, 1], 5, 6, "boden", "blase"],
	"Murmelbahn-Grind": [[0, 0, 0], [0, 0, 1], 7, 14, "regal", "schiene Murmelbahnkante"], "Rund ums Zimmer": [[0, 0, 0], [0, 0, 1], 7, 16, "boden", "schiene Spielzeuggleis"], "Gardinenprinz": [[0, 0, 0], [0, 0, 1], 7, 7, "boden", "schiene Gardinenstange"], "Karussell-Stuhl": [[31.2, 7.2, -8.4], [1, 0, 0], .5, 8, "boden", "scheibe"],
	"Auto": [[12, 0, 13], [0, 0, -1], 6, 90, "boden", "auto"], "Flieger": [[36, 38, 35.5], [0, 0, -1], 5, 120, "schrank", "race"], "Flieger Absprung": [[36, 38, 35.5], [0, 0, -1], 5, 70, "schrank", "raus"], "Mobile": [[-45, 11, 5], [0, 0, 1], 9, 60, "bett", "mobile"], "Katapult": [[47, 16, -22.6], [-1, 0, 0], 5, 16, "tisch", "katapult"], "Zug": [[-8, 0, 33], [0, 0, 1], 6, 90, "boden", "zug"], "Zug entgleist": [[-8, 0, 33], [0, 0, 1], 6, 30, "boden", "gleis"], "Murmel": [[-23, 35, 44.6], [1, 0, 0], 5, 50, "regal", "murmel"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("kinder"); m.start(true); var sk: Skater = m.sk; var lv: Kinder = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a and a[0] != "v": continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); lv.race_best = 0.0; lv.ren_best = 0.0; lv.schuss_best = 0.0; lv.zug_best = 0.0; m.extra.clear(); sk.boost.clear(); m.combo.reset(); m.got.clear(); m.gap_n.clear(); var p := Vector3(q[0][0], q[0][1] + .03, q[0][2]); var d := Vector3(q[1][0], 0, q[1][2]).normalized()
		for v in lv.vents: v.cool = 0
		for z in lv.pads: z.wait = 0.0; z.in_ = false
		for g in lv.blasen: g.weg = 0.0 if opt == "blase" else 99.0
		lv.c_cool = 0.0 if opt in ["auto", "race", "raus", "mobile", "katapult", "zug", "gleis", "murmel"] else 999.0; lv.vor_p = p; lv.last_p = p
		if opt == "blase": var g: Dictionary = lv.blasen[12]; p = Vector3(g.n.position.x, .03, g.n.position.z - 3.0)
		if opt in ["zug", "gleis"]: lv.zg.halt = 6.0; var zp: Vector3 = lv.zg.n[0].position; p = zp + Vector3(0, .1 - zp.y, -5)
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1}; var t := 0.0; var bails := 0; var last := -1; var seen := {}; var ex := ""; var top := p.y; var low := p.y; var flag := false; var mv := 0.0; var gi := 0; var ok2 := true; var steck := 0; var rw := 0
		if opt.begins_with("schiene"):
			for r: Level.Rail in lv.rails: if r.name == opt.substr(8): sk.spawn(r.at(1.0) + Vector3.UP * .3, r.dir(1.0)); sk.vel = r.dir(1.0) * 7.0; sk._start_grind(r, 1.0); break
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; seen[lv.floor_of(sk.position)] = true; top = maxf(top, sk.position.y); low = minf(low, sk.position.y); mv = maxf(mv, sk.vel.length()); var P := sk.position
			match opt:
				"race", "raus":
					if lv.ride == "flieger":
						flag = true; var g: Dictionary = lv.gates[lv.gi]; var c: Vector3 = lv.sh.p + Vector3.UP * .7; var ad: float = maxf((g.p - c).dot(g.d), 0.0); var to: Vector3 = g.p - g.d * ad * .35 - c; if ad < 7.0: to = g.p + g.d * 7.0 - c
						var e := angle_difference(lv.sh.a, atan2(to.x, to.z)); var el := atan2(to.y, Vector2(to.x, to.z).length()); var dy: float = el - lv.sh.pitch * .8; m.inp.bot = {x = 1, grab = absf(e) < .4, dir = Vector2(clampf(-e * 3.0, -1, 1), -1.0 if dy > .06 else (1.0 if dy < -.06 else 0.0))}
						if lv.gi != gi: gi = lv.gi; if "v" in a: print("   Ring %d t %.1f p %s v %.1f" % [gi, lv.race_t, c.snappedf(.1), lv.sh.v])
						ex = "Ring %d/%d p %s v %.1f" % [lv.gi, lv.gates.size(), c.snappedf(.1), lv.sh.v]; ok2 = false
						if lv.race_best > 0: ex = "Ziel, Bestzeit %.1f" % lv.race_best; ok2 = true; break
						if opt == "raus" and lv.gi >= 6 and fmod(t, .5) < .1: m.inp.bot = {x = 1, jump = true}; await get_tree().create_timer(.2).timeout; m.inp.bot = {x = 1}
					elif flag and opt == "raus":
						ex = "Absprung, jetzt %s v %.1f" % [P.snappedf(.1), sk.vel.length()]; ok2 = true
						if sk.st == Skater.S.GROUND: await get_tree().create_timer(16.0).timeout; ex += "  Flieger %s" % lv.sh.p.snappedf(.1); ok2 = lv.sh.p.distance_to(lv.sh.home) < 1.0; break
					elif t > 6: ex = "nicht an Bord %s flag %s ride %s st %d" % [P, flag, lv.ride, sk.st]; ok2 = false; break
				"auto":
					if lv.ride == "auto":
						flag = true; var g: Dictionary = lv.tore[lv.ti]; var c: Vector3 = lv.au.p; var to: Vector3 = g.p + g.d * (3.0 if (g.p - c).dot(g.d) < 6.0 else -2.0) - c; var e := angle_difference(lv.au.a, atan2(to.x, to.z)); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 3.0, -1, 1), -1.0 if absf(e) < .35 and not (lv.ti >= 8 and lv.au.v.length() > 10.0) else (1.0 if lv.au.v.length() > 11.0 else 0.0))}; steck = steck + 1 if lv.au.v.length() < 1.5 else maxi(steck - 1, 0); if steck > 90: rw = 120; steck = 0
						if rw > 0: rw -= 1; m.inp.bot = {x = 1, dir = Vector2(signf(e), 1)}
						if lv.ti != gi: gi = lv.ti; if "v" in a: print("   Ring %d t %.1f p %s v %.1f" % [gi, lv.ren_t, c.snappedf(.1), lv.au.v.length()])
						ex = "Tor %d/%d t %.0f p %s v %.1f" % [lv.ti, lv.tore.size(), t, c.snappedf(.1), lv.au.v.length()]; ok2 = false
						if lv.ren_best > 0: ex = "Ziel, Bestzeit %.1f" % lv.ren_best; ok2 = true; break
					elif t > 6: ex = "nicht an Bord %s flag %s ride %s st %d" % [P, flag, lv.ride, sk.st]; ok2 = false; break
				"zug", "gleis":
					if lv.ride == "zug":
						flag = true; ok2 = false; var kv := false
						for w in 9: if absf(lv.gkr[int(fposmod(lv.zg.s + w * 1.6, float(lv.gleis.size())))]) > .05: kv = true
						var y := -1.0 if opt == "gleis" or not kv and lv.zg.v < 21.0 or lv.zg.v < 11.2 else (1.0 if lv.zg.v > 12.6 else 0.0); m.inp.bot = {x = 1, dir = Vector2(0, y)}; ex = "s %.0f v %.1f kipp %.2f Runde %.1f" % [lv.zg.s, lv.zg.v, lv.zg.kipp, lv.zug_t]
						if lv.zug_best > 0: ex = "Rundenzeit %.1f" % lv.zug_best; ok2 = true; break
					elif flag: ex += "  entgleist, Skater %s" % P.snappedf(.1); ok2 = opt == "gleis" and lv.zg.aus > 0; break
					elif t > 6: ex = "nicht an Bord %s ride %s st %d" % [P, lv.ride, sk.st]; ok2 = false; break
				"murmel":
					if lv.ride == "murmel":
						flag = true; ok2 = false; var zi := 0.0
						for s in lv.sterne_m: if s.s > lv.mu.s: zi = s.w * .95; break
						m.inp.bot = {x = 1, dir = Vector2(clampf((zi - lv.mu.ph) * 3.0 - lv.mu.pv * .4 + sin(zi) * .4, -1, 1), 0)}; ex = "s %.0f v %.1f ph %.2f Sterne %d" % [lv.mu.s, lv.mu.v, lv.mu.ph, lv.stern_n]
					elif flag:
						ex += "  Ende %s Sterne %d t %.1f" % [P.snappedf(.1), lv.stern_n, t]; ok2 = lv.stern_n >= 8; m.inp.bot = {x = 1}
						if sk.st == Skater.S.GROUND or sk.st == Skater.S.BAIL: break
					elif t > 6: ex = "nicht an Bord %s ride %s st %d" % [P, lv.ride, sk.st]; ok2 = false; break
				"mobile":
					if lv.ride == "mobile":
						flag = true; var v: Vector3 = lv.le.v; var f := Vector3(sin(lv.le.a), 0, cos(lv.le.a)); var s := v.dot(f); m.inp.bot = {x = 1, dir = Vector2(0, -signf(s) if absf(s) > .15 else -1.0)}; ok2 = false; mv = maxf(mv, v.length()); ex = "Schwung %.1f nach %.1f s, z %.1f" % [v.length(), t, P.z]
						if v.length() > 8.5 and s < 0 and P.z < 26.0:
							m.inp.bot = {x = 1, jump = true}
							for w in 6: await get_tree().physics_frame
							m.inp.bot = {x = 1}
					elif flag: ex += "  gelandet %s" % P.snappedf(.1); ok2 = m.gap_n.size() > 0; if sk.st in [Skater.S.GROUND, Skater.S.BAIL] and (ok2 or P.y < 9): break
					else: m.inp.bot = {x = 1, jump = P.z > 10.5}; ok2 = false; ex = "nicht erreicht %s" % P.snappedf(.1); if t > 6: break
				"katapult":
					if lv.ride == "katapult":
						flag = true; m.inp.bot = {x = 1, dir = Vector2(0, -1 if lv.kan.e < .72 else 0)}; if t > 4.0: m.inp.bot = {x = 1, jump = fmod(t, .5) < .2}
						ok2 = false
					elif flag:
						m.inp.bot = {x = 1}; ex = "Flug %.0f m, %s" % [lv.schuss_best, P.snappedf(.1)]; ok2 = lv.schuss_best > 44.0
						if lv.schuss_p == Vector3.INF and t > 6: break
					elif t > 6: ex = "nicht an Bord %s flag %s ride %s st %d" % [P, flag, lv.ride, sk.st]; ok2 = false; break
				"scheibe": sk.vel *= .9; ok2 = m.gap_n.size() > 0; ex = "Drehung %.1f" % lv.dreh_w; if ok2: break
				"zinn": ok2 = lv.zinn_n > 0; ex = "%d Soldaten" % lv.zinn_n
				"blase": ok2 = lv.blas_n > 0; ex = "%d Blasen" % lv.blas_n
				"gap": ok2 = m.gap_n.size() > 0
				_ when opt.begins_with("fx "): ok2 = m.extra.get("fx", {}).has(opt.substr(3)); if t > 2.0: sk.vel *= .95
				_ when opt.begins_with("schiene"): sk.boost["Balance"] = 5.0; m.inp.bot = {x = 1, grind = true}; ok2 = m.gap_n.size() > 0; ex = "Schiene %s %.0f" % [sk.rail.name if sk.rail else "-", sk.rail_d]; if ok2: break
				"lift":
					if sk.st == Skater.S.GROUND and lv.on_lift(P): sk.vel = Vector3.ZERO; m.inp.bot = {x = 1, dir = Vector2(0, 1)} if lv.lift_busy else {x = 1, dir = Vector2(0, -1)}
					ok2 = top > 37.9; if ok2: break
			if "p" in a and int(t * 120) % 24 == 0: print("   Ring %.1f %s v %s st %d" % [t, P.snappedf(.01), sk.vel.snappedf(.1), sk.st])
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			last = sk.st
		var ok: bool = seen.has(q[4]) and ok2
		if opt.begins_with("schiene"): ok = ok2
		if opt.begins_with("hoch"): ok = top > float(opt.substr(4)) - .2
		bad += 0 if ok else 1; print("%s %-22s Ziel %-7s Ende %-7s %s y %.1f..%.1f v %.0f Stürze %d Gaps %s %s" % ["ok  " if ok else "FEHLT", k, q[4], lv.floor_of(sk.position), sk.position.snappedf(.1), low, top, mv, bails, m.gap_n.keys().map(func(i: int) -> String: return lv.data.gaps[i].name), ex])
	print("Fehler: ", bad); get_tree().quit()
