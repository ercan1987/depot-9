extends Node
## Test: Wege durch die Raumstation. [Start, Richtung, Tempo, Dauer, Ziel-Ebene, Option]
const T := {
	"Kernbecken": [[17, 0, 0], [-1, 0, 0], 6, 8, "deck"], "Kernrunde": [[10.4, -2.9, 0], [0, 0, 1], 8, 8, "deck", "kreis"], "Kerninsel": [[-15.6, 0, -4], [1, 0, .26], 13.5, 4, "deck", "sprungr14.9"], "Eckbank": [[-12, 0, -12], [-1, 0, -1], 8, 4, "deck"],
	"Fracht": [[-10, 0, 17], [-1, 0, -.6], 8, 5, "deck"], "Frachtrampe": [[-26.4, 0, -8.9], [-1, 0, 0], 11, 6, "galerie"], "Frachttisch": [[-52, 0, .6], [1, 0, 0], 9.5, 5, "deck"], "Fracht-Quarter": [[-47, 0, 4], [-1, 0, 0], 8, 5, "deck"], "Schleuse raus": [[-32, 0, 5], [0, 0, 1], 6, 5, "huelle"], "Galerie 7": [[-40, 7, -13.4], [1, 0, 0], 8, 6, "galerie"],
	"Hangar": [[17, 0, 0], [1, 0, 0], 8, 5, "deck"], "Hangar-Quarter": [[34, 0, 2], [0, 0, 1], 8, 5, "deck"], "Hangartor": [[44, 0, 9], [1, 0, 0], 8, 4, "huelle"], "Hangar-Rohr": [[21.4, 7, -4], [1, 0, 0], 6, 4, "deck", "rohr"],
	"Laborrampe": [[12, 0, -21.4], [0, 0, -1], 11, 5, "galerie"], "Kellerrampe": [[-12.9, 0, -22], [0, 0, -1], 6, 7, "maschine"], "Keller hinaus": [[-12.9, -8, -51], [0, 0, 1], 11, 7, "deck"], "Scanner": [[-1, 0, -21.4], [0, 0, -1], 7, 3, "deck"], "Zentrifuge": [[3.4, 7, -39.2], [0, 0, -1], 4, 5, "galerie"], "Labor-Quarter": [[-8, 7, -47], [-1, 0, 0], 7, 5, "galerie"],
	"Promenadenrampe": [[-15.4, 0, 22.4], [0, 0, 1], 11, 6, "galerie"], "Kuppelrampe": [[8.5, 7, 53.2], [0, 0, -1], 11.5, 7, "kuppel"], "Spine": [[-1, 0, 23], [0, 0, 1], 8.5, 6, "deck"], "Kuppel zum Kern": [[0, 15, 25], [0, 0, -1], 7, 3, "galerie"], "Podest": [[-4.7, 15, 21.8], [0, 0, 1], 9, 6, "kuppel"], "Kuppel West": [[-14.4, 15, 37.4], [-1, 0, 0], 7, 6, "huelle"],
	"Kerngalerie Nord": [[0, 15, -18.6], [0, 0, -1], 6, 4, "huelle"], "Kerngalerie West": [[-18.6, 15, 0], [-1, 0, 0], 6, 4, "huelle"], "Kerngalerie Ost": [[18.6, 15, 0], [1, 0, 0], 6, 4, "huelle"], "Kernsturz": [[-6, 15, -18.6], [0, 0, 1], 5, 6, "deck"],
	"Abluft Ost": [[44, 0, -22], [0, 0, 1], 4, 5, "huelle", "hoch14.9"], "Abluft West": [[-43, 0, 21.4], [0, 0, -1], 4, 5, "huelle", "hoch14.9"], "Abluft Nord": [[-24, 0, -44], [1, 0, 0], 4, 5, "huelle", "hoch14.9"], "Kernabluft": [[-26, 15, 9], [1, 0, 0], 4, 5, "turm"],
	"Schüssel": [[-41, 0, -24], [0, 0, -1], 7, 8, "huelle"], "Raketenpipe": [[38, 0, 38], [0, 0, 1], 9, 8, "huelle"], "Panel": [[33, 0, -33], [0, 0, -1], 11, 5, "huelle", "kante-40.1"], "Solarfeld": [[-54, 0, 26], [0, 0, 1], 9, 5, "huelle"], "Plateau": [[-46, 0, 39], [1, 0, 0], 9, 5, "huelle"], "Schachtrampe": [[47.5, 0, -24.6], [0, 0, -1], 6, 6, "maschine"], "Schacht hinaus": [[47.5, -8, -52], [0, 0, 1], 12, 7, "huelle"],
	"Dachlücke Fracht": [[-52, 15, -6.6], [1, 0, 0], 10, 4, "huelle"], "Dachlücke Labor": [[-15, 15, -46], [1, 0, 0], 10, 4, "huelle"], "Dach-Quarter": [[-48, 15, 3], [-1, 0, 0], 7, 5, "huelle"], "Kernschacht": [[13, 26, 0], [-1, 0, 0], 6, 8, "deck"], "Kerndach-Quarter": [[-10, 26, 4], [-1, 0, 0], 7, 5, "turm"],
	"Kühlbecken": [[-6, -8, -37], [1, 0, 0], 7, 8, "maschine"], "Turbinenpipe": [[32, -8, -43], [0, 0, -1], 9, 7, "maschine"], "Windkanal": [[52, -8, -20.2], [-1, 0, 0], 4, 4, "maschine", "schub"], "Halfpipe-Aufgang": [[12.4, -8, -51.8], [1, 0, 0], 9, 4, "maschine", "hoch-5.2"],
	"Ringtor Süd": [[0, 0, 49], [0, 0, 1], 7, 4, "ring"], "Ringtor Süd zurück": [[0, -40, -5], [0, 0, -1], 7, 3, "deck"], "Ringtor Nord": [[45, -40, 5], [0, 0, 1], 7, 3, "deck"], "Ringtor Nord zurück": [[0, 0, -50], [0, 0, -1], 7, 3, "ring"], "Ringrunde": [[4, -40, 3.4], [1, 0, 0], 11, 20, "ring", "runde"], "Ringrunde rückwärts": [[4, -40, 3.4], [-1, 0, 0], 11, 20, "ring", "runde-"], "Ringlücke": [[-28, -40, 0], [1, 0, 0], 10.5, 4, "ring"], "Ringbande": [[-14, -40, 0], [.3, 0, 1], 8, 6, "ring"], "Endlosschiene": [[50, -36.6, 0], [1, 0, 0], 9, 9, "ring", "schiene"],
	"Aufzug": [[24, 0, -29], [0, 0, 1], 3, 45, "turm", "lift"], "Liftsteg Dach": [[24, 15, -24], [0, 0, 1], 5, 4, "huelle"], "Liftsteg Kerndach": [[22, 26, -24], [-1, 0, .55], 5, 4, "turm"], "Dockturm": [[20, 42, -20], [1, 0, -.6], 7, 6, "turm"], "Turmsprung": [[17, 42, -20], [-1, 0, .6], 8, 7, "turm", "hop"], "Turmsprung tief": [[27, 42, -30], [.3, 0, -1], 6, 9, "huelle", "hop"],
	"Schwerkraft": [[-13, 0, 8.6], [-1, 0, 0], 4, 4, "deck", "grav"], "Kernimpuls": [[10.4, -2.9, 0], [0, 0, 1], 9, 12, "deck", "impuls"], "Schleuse": [[-32, 0, 4.4], [0, 0, 1], 4, 8, "huelle", "schleuse"], "Meteoriten": [[14, 26, 8], [0, 0, -1], 4, 24, "turm", "meteor"], "Zentrifuge 3": [[3.4, 7, -38.4], [0, 0, -1], 3, 8, "galerie", "zentri"], "Sterne": [[8.6, 0, 26], [0, 0, 1], 4, 4, "deck", "sterne"], "Jetpack": [[-60, 0, -16], [0, 0, 1], 5, 9, "huelle", "jet"],
	"Rohrpost": [[11.4, 0, 37], [0, 0, -1], 5, 40, "deck", "post"], "Shuttle": [[32, 0, 0], [1, 0, 0], 5, 120, "deck", "race"], "Shuttle Absprung": [[32, 0, 0], [1, 0, 0], 5, 60, "deck", "raus"], "Greifarm": [[31.4, 15, 9], [0, 0, 1], 7.5, 90, "huelle", "arm"], "Putzis": [[-19, 0, 2], [-1, 0, 0], 6, 5, "deck"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("raum"); m.start(true); var sk: Skater = m.sk; var lv: Raum = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a: continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); lv.race_best = 0.0; lv.arm_best = 0; lv.run_best = 0.0; m.extra.clear(); sk.boost.clear(); m.combo.reset(); m.got.clear(); m.gap_n.clear(); var p := Vector3(q[0][0], q[0][1] + .03, q[0][2]); var d := Vector3(q[1][0], 0, q[1][2]).normalized()
		for v in lv.vents: v.cool = 0
		for z in lv.pads: z.wait = 0.0; z.in_ = false
		for z in lv.jets: z.wait = 0.0
		lv.kern_n.clear(); lv.post_cool = 0.0; lv.c_cool = 0.0; lv.vor_p = p; lv.last_p = p
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1}; var t := 0.0; var bails := 0; var last := -1; var seen := {}; var ex := ""; var top := p.y; var low := p.y; var flag := false; var mv := 0.0; var gi := 0; var ok2 := true
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; seen[lv.floor_of(sk.position)] = true; top = maxf(top, sk.position.y); low = minf(low, sk.position.y); mv = maxf(mv, sk.vel.length()); var P := sk.position
			match opt:
				"race", "raus":
					if lv.ride == "shuttle":
						flag = true; var g: Dictionary = lv.gates[lv.gi]; var c: Vector3 = lv.sh.p + Vector3.UP * .7; var ad: float = maxf((g.p - c).dot(g.d), 0.0); var to: Vector3 = g.p - g.d * ad * .35 - c; if ad < 8.0: to = g.p + g.d * 8.0 - c
						var e := angle_difference(lv.sh.a, atan2(to.x, to.z)); var el := atan2(to.y, Vector2(to.x, to.z).length()); var dy: float = el - lv.sh.pitch * .8; m.inp.bot = {x = 1, grab = absf(e) < .5, dir = Vector2(clampf(-e * 3.0, -1, 1), -1.0 if dy > .06 else (1.0 if dy < -.06 else 0.0))}
						if lv.gi != gi: gi = lv.gi; if "v" in a: print("   Ring %d t %.1f p %s v %.1f" % [gi, lv.race_t, c.snappedf(.1), lv.sh.v])
						ex = "Ring %d/%d p %s v %.1f" % [lv.gi, lv.gates.size(), c.snappedf(.1), lv.sh.v]; ok2 = false
						if lv.race_best > 0: ex = "Ziel, Bestzeit %.1f" % lv.race_best; ok2 = true; break
						if opt == "raus" and lv.gi in [10, 11, 12] and Raum._im_feld(lv.sh.p) and lv.sh.p.distance_to(Vector3(20, 26, 50)) < 34.0: m.inp.bot = {x = 1, jump = true}; await get_tree().create_timer(.2).timeout; m.inp.bot = {x = 1}
					elif flag and opt == "raus": ex = "Absprung, jetzt %s v %.1f" % [P.snappedf(.1), sk.vel.length()]; ok2 = true; if sk.st == Skater.S.GROUND: await get_tree().create_timer(14.0).timeout; ex += "  Shuttle %s" % lv.sh.p.snappedf(.1); break
					elif t > 6: ex = "nicht an Bord %s" % P; ok2 = false; break
				"arm":
					if lv.ride == "arm":
						flag = true; var g: Vector3 = lv.kr.k.position + Vector3.DOWN * .8; var z: Vector3 = lv.wiege + Vector3.UP * 3.0; var bd := 1e9
						if lv.held < 0:
							for s in lv.sats:
								if s.st == 0 and g.distance_to(s.n.position) < bd: bd = g.distance_to(s.n.position); z = s.n.position
						var da := angle_difference(lv.kr.a, atan2(z.x - lv.kr.b.x, z.z - lv.kr.b.z)); var dy: float = z.y - g.y; m.inp.bot = {x = 1, dir = Vector2(clampf(-da * 4.0, -1, 1), clampf(-dy * .6, -1, 1))}; ex = "%d geborgen in %.1f s, held %d" % [lv.arm_best, lv.arm_t, lv.held]; ok2 = m.got.has("arm")
						if ok2: ex = "Ziel erreicht nach %.1f s" % lv.arm_t; break
					elif t > 12 and not flag: ex = "nicht an Bord %s" % P; ok2 = false; break
				"post":
					if lv.ride == "post":
						flag = true; var z := {}
						for c in lv.zellen: if not c.on and c.s > lv.td and z.is_empty(): z = c
						m.inp.bot = {x = 1, dir = Vector2(clampf(angle_difference(lv.ph, z.w) * 3.0, -1, 1) if z else 0.0, 0)}; ex = "td %.0f v %.1f Zellen %d" % [lv.td, lv.tv, lv.zell_n]; ok2 = false
					elif flag: ex = "zugestellt nach %.1f s mit %d Zellen, %s" % [t, lv.zell_n, P.snappedf(.1)]; ok2 = m.got.has("bahn"); if t > q[3] - 1.0 or sk.st == Skater.S.GROUND and P.x < 9.0: break
				"runde", "runde-":
					var sg := 1.0 if opt == "runde" else -1.0; var y := Vector2(sg, clampf((3.4 - P.z) * .25, -.5, .5)).normalized(); var e := Vector3(sk.fwd.x, 0, sk.fwd.z).signed_angle_to(Vector3(y.x, 0, y.y), Vector3.UP); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.5, -1, 1), -1.0)}; ex = "Runde %.0f m" % lv.run_x; ok2 = lv.run_best > 0; if ok2: ex = "Runde in %.1f s" % lv.run_best; break
				"kreis": var w := atan2(P.z, P.x) + .55; var to := Vector3(cos(w) * 10.4 - P.x, 0, sin(w) * 10.4 - P.z); var e := Vector3(sk.fwd.x, 0, sk.fwd.z).signed_angle_to(to, Vector3.UP); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.5, -1, 1), 0)}
				"impuls": var w := atan2(P.z, P.x) + .5; var to := Vector3(cos(w) * 10.36 - P.x, 0, sin(w) * 10.36 - P.z); var e := Vector3(sk.fwd.x, 0, sk.fwd.z).signed_angle_to(to, Vector3.UP); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.5, -1, 1), 0)}; ok2 = top > 10.0
				"schiene": sk.boost["Balance"] = 5.0; m.inp.bot = {x = 1, grind = true}; ok2 = m.gap_n.size() > 0; ex = "Schiene %s x %.1f" % [sk.rail.name if sk.rail else "-", P.x]
				"rohr": m.inp.bot = {x = 1, grind = true}
				"hop": m.inp.bot = {x = 1, jump = fmod(t, 1.4) < .35}
				"grav": ok2 = lv.gset < 1.0 or flag; if lv.gset < 1.0: flag = true
				"schleuse": ok2 = m.extra.get("fx", {}).has("schleuse")
				"meteor": ok2 = m.extra.get("fx", {}).has("meteor"); if t > 2: sk.vel *= .9
				"zentri": ok2 = m.extra.get("fx", {}).has("zentri")
				"sterne": ok2 = m.extra.get("fx", {}).has("sterne")
				"jet": m.inp.bot = {x = 1, jump = t > 2.2 and (fmod(t, 2.6) < .3 or fmod(t, 2.6) > .5 and fmod(t, 2.6) < 1.9)}; ok2 = top > 6.0
				_ when opt.begins_with("sprungr"): m.inp.bot = {x = 1, jump = Vector2(P.x, P.z).length() > float(opt.substr(7))}
				_ when opt.begins_with("kante"): m.inp.bot = {x = 1, jump = P.z > float(opt.substr(5))}
				"lift":
					if sk.st == Skater.S.GROUND and lv.on_lift(P): sk.vel = Vector3.ZERO; m.inp.bot = {x = 1, dir = Vector2(0, 1)} if lv.lift_busy else {x = 1, dir = Vector2(0, -1)}
			if "p" in a and int(t * 120) % 24 == 0: print("   Ring %.1f %s v %s st %d" % [t, P.snappedf(.01), sk.vel.snappedf(.1), sk.st])
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			last = sk.st
		var ok: bool = seen.has(q[4]) and ok2
		match opt:
			"schub": ok = mv > 13.0
		if opt.begins_with("hoch"): ok = top > float(opt.substr(4)) - .2
		bad += 0 if ok else 1; print("%s %-18s Ziel %-7s Ende %-7s %s y %.1f..%.1f v %.0f Stürze %d Gaps %s %s" % ["ok  " if ok else "FEHLT", k, q[4], lv.floor_of(sk.position), sk.position.snappedf(.1), low, top, mv, bails, m.gap_n.keys().map(func(i: int) -> String: return lv.data.gaps[i].name), ex])
	print("Fehler: ", bad); get_tree().quit()
