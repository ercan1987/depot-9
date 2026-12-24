extends Node
## Test: Wege durch das Spukschloss. [Start, Richtung, Tempo, Dauer, Ziel-Ebene, Option]
const T := {
	"Zugbrücke in den Saal": [[8.2, 0, 34], [0, 0, -1], 8, 5, "saal"], "Osttor": [[40, 0, -10], [-1, 0, 0], 8, 4, "saal"], "Nordsteg": [[-16, 0, -50], [0, 0, 1], 8, 4, "saal"], "Saaltür Bibliothek": [[-4, 0, -15.4], [-1, 0, 0], 6, 3, "saal"], "Saaltür Ahnengalerie": [[17.5, 0, -15], [0, 0, -1], 6, 3, "saal"], "Nordtür": [[-4, 0, -26], [-1, 0, 0], 6, 3, "saal"],
	"Freitreppe": [[-5.8, 0, 9.6], [0, 0, -1], 11, 5, "galerie"], "Bücherrampe": [[-10, 0, 8.6], [0, 0, -1], 11, 5, "galerie"], "Galerietür West": [[-5.6, 7, -14.5], [-1, 0, 0], 6, 4, "galerie"], "Galerietür Nord": [[-2, 7, -15.4], [0, 0, -1], 5, 3, "galerie"], "Hochbrücke": [[22, 7, -10], [1, 0, 0], 8, 6, "wehr"], "Dachtreppe": [[13.6, 7, -31.8], [-1, 0, 0], 11.5, 6, "dach"], "Außentreppe": [[26.1, 7, -9.6], [0, 0, 1], 11.5, 6, "dach"],
	"Saal-Quarter": [[8, 0, 0], [1, 0, 0], 8, 4, "saal"], "Lesegrube": [[-17, -2.3, -5.8], [1, 0, 0], 6, 6, "saal"], "Bücher-Quarter": [[-18, 0, 2], [0, 0, 1], 6, 4, "saal"], "Thron": [[8.2, 0, -6], [0, 0, -1], 7, 4, "saal"], "Kessel": [[13.5, 0, -3.5], [0, 0, -1], 6, 6, "dach"],
	"Geheimgang": [[-22.75, 0, 8.6], [0, 0, -1], 7, 10, "gruft", "geheim"], "Mausoleum": [[-51.5, 0, 2], [0, 0, -1], 7, 7, "gruft"], "Mausoleum hinauf": [[-51.5, -11, -42], [0, 0, 1], 13.5, 7, "hof"], "Brunnengeist": [[-45.4, -11, 4], [0, 0, 1], 5, 6, "hof", "hoch-.5"], "Schatzkammer": [[-24, -11, -20.4], [-1, 0, 0], 7, 4, "gruft"], "Beinhaus West": [[0, -11, -4.4], [1, 0, 0], 7, 3, "gruft"], "Gruftbecken": [[-12, -13.1, -5.5], [1, 0, 0], 6, 6, "gruft"], "Gruft-Quarter": [[-18, -11, 4], [0, 0, 1], 7, 5, "gruft"], "Sargsprung": [[-14, -11, -39.2], [-1, 0, 0], 10, 4, "gruft"],
	"Ahnenspiegel": [[8.2, 0, -27], [0, 0, -1], 7, 5, "spiegel"], "Bücherspiegel": [[-11.4, 0, 5], [0, 0, 1], 6, 5, "spiegel"], "Spiegel zurück": [[8, -36.6, 7], [0, 0, 1], 6, 4, "saal"], "Bücherspiegel zurück": [[-8, -36.6, -7], [0, 0, -1], 6, 4, "saal"], "Spiegelgewölbe": [[-10, -40, 0], [.2, 0, 1], 8, 7, "spiegel"],
	"Graben Süd": [[20, -2.7, 17.7], [-1, 0, 0], 10, 6, "hof"], "Graben quer": [[-31.7, -2.7, -10], [1, 0, 0], 8, 6, "hof"], "Graben Ecke": [[31.7, -2.7, 0], [0, 0, 1], 10, 5, "hof"], "Rosenschale": [[47.6, -2.5, -26], [1, 0, .2], 6, 6, "hof"], "Riesenkürbis": [[50.6, 0, 40], [0, 0, -1], 8, 4, "hof", "hoch1.5"], "Kirchenschiff": [[16, 0, 38], [1, 0, .2], 8, 7, "hof"], "Kapellenrampe Nord": [[8, 0, 30.6], [1, 0, 0], 10, 4, "hof", "hoch3.3"], "Kapellenrampe Süd": [[8, 0, 45.4], [1, 0, 0], 10, 4, "hof", "hoch3.3"], "Hügelgrab": [[-18, 0, 40.2], [-1, 0, 0], 9, 4, "hof"],
	"Südrampe": [[-15, 0, 51], [-1, 0, 0], 11.5, 6, "wehr"], "Ostrampe": [[55, 0, 25], [0, 0, -1], 11.5, 6, "wehr"], "Wendel": [[-54, 0, -38.6], [1, 0, -.1], 11, 16, "wehr", "wendel"], "Bresche hinauf": [[22.3, 0, -42], [0, 0, -1], 11, 4, "hof", "hoch2.2"], "Über die Bresche": [[8, 7, -55.2], [1, 0, 0], 11, 4, "wehr", "kantex19.0"], "Taufbecken": [[51.5, 4.8, -47.5], [1, 0, 0], 5, 6, "wehr"], "Bastions-Pipe": [[51.7, 7, 48], [0, 0, 1], 7, 6, "wehr"], "Wehrgang Süd": [[30, 7, 55], [-1, 0, 0], 9, 8, "wehr"], "Wehrgang West": [[-59, 7, 30], [0, 0, -1], 9, 8, "wehr"],
	"Loch im Dach": [[-3, 15, -9.5], [1, 0, 0], 12, 4, "dach", "kantex8.6"], "Terrassen-Quarter": [[17, 15, -1], [0, 0, 1], 7, 4, "dach"], "Dachstuhl": [[-16, 15, 8], [0, 0, -1], 7, 5, "dach"], "Satteldach": [[0, 15, -8], [-1, 0, 0], 11, 5, "dach", "hoch18"], "Turmtür": [[17.6, 15, -16], [0, 0, -1], 6, 3, "turm"], "Dampf zum Turm": [[5, 15, -24], [1, 0, 0], 4, 6, "turm", "hoch33.9"], "Uhrwerk-Scheibe": [[17.4, 24.1, -27.6], [1, 0, 0], .5, 13, "turm", "scheibe"], "Turmsprung": [[16, 34, -30], [-1, 0, .1], 8, 7, "turm", "hop"], "Geisterhand": [[-39.6, 0, -33], [0, 0, 1], 4, 6, "wehr", "hoch13.9"], "Aufzug": [[21.8, 0, -28], [0, 0, -1], 3, 60, "turm", "lift"],
	"Orgel": [[36, 0, 38], [1, 0, 0], 5, 4, "hof", "fx orgel"], "Glocke": [[14, 34, -26.6], [0, 0, -1], 4, 5, "turm", "fx glocke"], "Fritz": [[7, 7, -24.6], [1, 0, 0], 4, 9, "galerie", "fx monster"], "Skelette": [[-26.2, 0, 32], [0, 0, 1], 4, 8, "hof", "fx skelette"], "Appell": [[-3.6, 0, -23], [0, 0, -1], 4, 5, "saal", "fx ruestung"], "Gewitter": [[-6, 15, 4], [0, 0, 1], 4, 14, "dach", "fx gewitter"], "Ritter": [[12.6, 0, -26], [0, 0, 1], 8, 5, "saal", "ritter"], "Gespenst": [[0, 0, 0], [0, 0, 1], 5, 6, "saal", "geist"],
	"Kettenritt": [[5.15, .5, 21.8], [0, 0, -1], 7, 6, "hof", "schiene Zugkette"], "Wendelritt": [[0, 0, 0], [0, 0, 1], 7, 12, "hof", "schiene Wendelgeländer"], "Firstspaziergang": [[0, 0, 0], [0, 0, 1], 7, 9, "dach", "schiene Dachfirst"],
	"Kutsche": [[2, 0, 25.4], [-1, 0, 0], 5, 120, "hof", "kutsche"], "Teppich": [[2.6, 15, -4.4], [-1, 0, 0], 5, 120, "dach", "race"], "Teppich Absprung": [[2.6, 15, -4.4], [-1, 0, 0], 5, 70, "dach", "raus"], "Leuchter": [[16.6, 0, -4.2], [-1, 0, 0], 8, 40, "galerie", "leuchter"], "Kanone": [[-51.5, 7, 53.4], [0, 0, -1], 5, 16, "wehr", "kanone"], "Kanone daneben": [[-51.5, 7, 53.4], [0, 0, -1], 5, 14, "wehr", "kanone2"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("schloss"); m.start(true); var sk: Skater = m.sk; var lv: Schloss = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a and a[0] != "v": continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); lv.race_best = 0.0; lv.ren_best = 0.0; lv.schuss_best = 0.0; m.extra.clear(); sk.boost.clear(); m.combo.reset(); m.got.clear(); m.gap_n.clear(); var p := Vector3(q[0][0], q[0][1] + .03, q[0][2]); var d := Vector3(q[1][0], 0, q[1][2]).normalized()
		for v in lv.vents: v.cool = 0
		for z in lv.pads: z.wait = 0.0; z.in_ = false
		for g in lv.geister: g.weg = 0.0 if opt == "geist" else 99.0
		lv.c_cool = 0.0; lv.vor_p = p; lv.last_p = p; lv.hell = 0.0
		if opt == "geist": var g: Dictionary = lv.geister[0]; p = Vector3(g.n.position.x, .03, g.n.position.z - 3.0)
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1}; var t := 0.0; var bails := 0; var last := -1; var seen := {}; var ex := ""; var top := p.y; var low := p.y; var flag := false; var mv := 0.0; var gi := 0; var ok2 := true; var steck := 0; var rw := 0
		if opt.begins_with("schiene"):
			for r: Level.Rail in lv.rails: if r.name == opt.substr(8): sk.spawn(r.at(1.0) + Vector3.UP * .3, r.dir(1.0)); sk.vel = r.dir(1.0) * 7.0; sk._start_grind(r, 1.0); break
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; seen[lv.floor_of(sk.position)] = true; top = maxf(top, sk.position.y); low = minf(low, sk.position.y); mv = maxf(mv, sk.vel.length()); var P := sk.position
			match opt:
				"race", "raus":
					if lv.ride == "teppich":
						flag = true; var g: Dictionary = lv.gates[lv.gi]; var c: Vector3 = lv.sh.p + Vector3.UP * .7; var ad: float = maxf((g.p - c).dot(g.d), 0.0); var to: Vector3 = g.p - g.d * ad * .35 - c; if ad < 7.0: to = g.p + g.d * 7.0 - c
						var e := angle_difference(lv.sh.a, atan2(to.x, to.z)); var el := atan2(to.y, Vector2(to.x, to.z).length()); var dy: float = el - lv.sh.pitch * .8; m.inp.bot = {x = 1, grab = absf(e) < .4, dir = Vector2(clampf(-e * 3.0, -1, 1), -1.0 if dy > .06 else (1.0 if dy < -.06 else 0.0))}
						if lv.gi != gi: gi = lv.gi; if "v" in a: print("   Ring %d t %.1f p %s v %.1f" % [gi, lv.race_t, c.snappedf(.1), lv.sh.v])
						ex = "Ring %d/%d p %s v %.1f" % [lv.gi, lv.gates.size(), c.snappedf(.1), lv.sh.v]; ok2 = false
						if lv.race_best > 0: ex = "Ziel, Bestzeit %.1f" % lv.race_best; ok2 = true; break
						if opt == "raus" and lv.gi >= 6 and lv._im_feld(lv.sh.p) and fmod(t, .5) < .1: m.inp.bot = {x = 1, jump = true}; await get_tree().create_timer(.2).timeout; m.inp.bot = {x = 1}
					elif flag and opt == "raus":
						ex = "Absprung, jetzt %s v %.1f" % [P.snappedf(.1), sk.vel.length()]; ok2 = true; 
						if sk.st == Skater.S.GROUND: await get_tree().create_timer(16.0).timeout; ex += "  Teppich %s" % lv.sh.p.snappedf(.1); ok2 = lv.sh.p.distance_to(lv.sh.home) < 1.0; break
					elif t > 6: ex = "nicht an Bord %s flag %s ride %s st %d" % [P, flag, lv.ride, sk.st]; ok2 = false; break
				"kutsche":
					if lv.ride == "kutsche":
						flag = true; var g: Dictionary = lv.tore[lv.ti]; var c: Vector3 = lv.au.p; var to: Vector3 = g.p + g.d * (3.0 if (g.p - c).dot(g.d) < 6.0 else -2.0) - c; var e := angle_difference(lv.au.a, atan2(to.x, to.z)); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 3.0, -1, 1), -1.0 if absf(e) < .35 else (1.0 if lv.au.v.length() > 11.0 else 0.0))}; steck = steck + 1 if lv.au.v.length() < 1.5 else maxi(steck - 1, 0); if steck > 90: rw = 120; steck = 0
						if rw > 0: rw -= 1; m.inp.bot = {x = 1, dir = Vector2(signf(e), 1)}
						if lv.ti != gi: gi = lv.ti; if "v" in a: print("   Ring %d t %.1f p %s v %.1f" % [gi, lv.ren_t, c.snappedf(.1), lv.au.v.length()])
						ex = "Tor %d/%d t %.0f p %s v %.1f" % [lv.ti, lv.tore.size(), t, c.snappedf(.1), lv.au.v.length()]; ok2 = false; if lv.ren_best > 0: ex = "Ziel, Bestzeit %.1f" % lv.ren_best; ok2 = true; break
					elif t > 6: ex = "nicht an Bord %s flag %s ride %s st %d" % [P, flag, lv.ride, sk.st]; ok2 = false; break
				"leuchter":
					if lv.ride == "leuchter":
						flag = true; var v: Vector3 = lv.le.v; var f := Vector3(sin(lv.le.a), 0, cos(lv.le.a)); var s := v.dot(f); m.inp.bot = {x = 1, dir = Vector2(0, -signf(s) if absf(s) > .15 else -1.0)}; ex = "Schwung %.1f" % mv; ok2 = false; mv = maxf(mv, v.length()); ex = "Schwung %.1f nach %.1f s" % [v.length(), t]
						if v.length() > 8.0 and v.y > -.8 and s < 0:
							m.inp.bot = {x = 1, jump = true}
							for w in 6: await get_tree().physics_frame
							m.inp.bot = {x = 1}
					elif flag: ex += "  gelandet %s" % P.snappedf(.1); ok2 = m.gap_n.size() > 0; if sk.st in [Skater.S.GROUND, Skater.S.BAIL] and (ok2 or P.y < 6): break
					else: m.inp.bot = {x = 1, jump = P.x > 10.9}; ok2 = false; ex = "nicht erreicht %s" % P.snappedf(.1); if t > 6: break
				"kanone", "kanone2":
					if lv.ride == "kanone":
						flag = true; m.inp.bot = {x = 1, dir = Vector2(1 if opt == "kanone2" and t < 3.0 else 0, -1 if lv.kan.e < .72 else 0)}; if t > 4.0: m.inp.bot = {x = 1, jump = fmod(t, .5) < .2}
						ok2 = false
					elif flag:
						m.inp.bot = {x = 1}; ex = "Flug %.0f m, %s" % [lv.schuss_best, P.snappedf(.1)]; ok2 = lv.schuss_best > (15.0 if opt == "kanone2" else 40.0)
						if lv.schuss_p == Vector3.INF and t > 6: break
					elif t > 6: ex = "nicht an Bord %s flag %s ride %s st %d" % [P, flag, lv.ride, sk.st]; ok2 = false; break
				"geheim": ok2 = low < -10.0
				"wendel": var c := Vector2(P.x + 49.0, P.z + 45.0); var w := atan2(c.x, c.y) + .5; var to := Vector3(-49.0 + sin(w) * 5.3 - P.x, 0, -45.0 + cos(w) * 5.3 - P.z); var e := Vector3(sk.fwd.x, 0, sk.fwd.z).signed_angle_to(to, Vector3.UP); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.5, -1, 1), -1.0)}; ok2 = top > 13.5; if ok2: break
				"scheibe": sk.vel *= .9; ok2 = m.gap_n.size() > 0; ex = "Drehung %.1f" % lv.dreh_w; if ok2: break
				"ritter": ok2 = lv.rit_n > 0; ex = "%d Rüstungen" % lv.rit_n
				"geist": ok2 = lv.gei_n > 0; ex = "%d Geister" % lv.gei_n
				"hop": m.inp.bot = {x = 1, jump = fmod(t, 1.4) < .35}
				_ when opt.begins_with("fx "): ok2 = m.extra.get("fx", {}).has(opt.substr(3)); if t > 2.0: sk.vel *= .95
				_ when opt.begins_with("schiene"): sk.boost["Balance"] = 5.0; m.inp.bot = {x = 1, grind = true}; ok2 = m.gap_n.size() > 0; ex = "Schiene %s %.0f" % [sk.rail.name if sk.rail else "-", sk.rail_d]; if ok2: break
				_ when opt.begins_with("kantex"): m.inp.bot = {x = 1, jump = P.x > float(opt.substr(6)) - 3.0 and P.x < float(opt.substr(6))}
				"lift":
					if sk.st == Skater.S.GROUND and lv.on_lift(P): sk.vel = Vector3.ZERO; m.inp.bot = {x = 1, dir = Vector2(0, 1)} if lv.lift_busy else {x = 1, dir = Vector2(0, -1)}
					ok2 = top > 33.0; if ok2: break
			if "p" in a and int(t * 120) % 24 == 0: print("   Ring %.1f %s v %s st %d" % [t, P.snappedf(.01), sk.vel.snappedf(.1), sk.st])
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			last = sk.st
		var ok: bool = seen.has(q[4]) and ok2
		if opt.begins_with("hoch"): ok = top > float(opt.substr(4)) - .2
		bad += 0 if ok else 1; print("%s %-22s Ziel %-7s Ende %-7s %s y %.1f..%.1f v %.0f Stürze %d Gaps %s %s" % ["ok  " if ok else "FEHLT", k, q[4], lv.floor_of(sk.position), sk.position.snappedf(.1), low, top, mv, bails, m.gap_n.keys().map(func(i: int) -> String: return lv.data.gaps[i].name), ex])
	print("Fehler: ", bad); get_tree().quit()
