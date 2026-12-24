extends Node
## Test: Wege durch das Filmstudio. [Start, Richtung, Tempo, Dauer, Ziel-Ebene, Option]
const T := {
	"Rutsche Fundus": [[-9, 0, -12], [1, 0, 0], 6, 6, "fundus"], "Rampe Fundus": [[39, 0, 19], [0, 0, -1], 7, 6, "fundus"], "Fundus hinaus": [[39.5, -8, -10], [0, 0, 1], 11, 6, "hof"], "Graben hinaus": [[-6, -8, -12.4], [-1, 0, 0], 12, 6, "hof"], "Kulissenlift": [[26.3, -8, -14], [0, 0, 1], 4, 5, "hof"], "Archiv": [[33, -8, -41], [1, 0, 0], 5, 3, "fundus"],
	"Mondgalerie": [[-49.7, 0, -48], [0, 0, 1], 11, 7, "galerie"], "Sauerstoff": [[-52.5, 0, -21], [0, 0, -1], 3, 6, "galerie", "hoch8"], "Mondsprung": [[-30, 0, -27], [-1, 0, 0], 8, 5, "halle", "mond"], "Krater": [[-50, 0, -33], [1, 0, 0], 7, 8, "halle"], "Rakete": [[-22.6, 0, -34.6], [0, 0, -1], 4.5, 8, "dach", "rakete"], "Zunge": [[30, 0, -26], [0, 0, -1], 7, 6, "halle", "hoch2"], "Rülpser": [[30, 2.3, -36.8], [0, 0, -1], 3, 5, "galerie"], "Zungenschnalzer": [[24.6, 0, -29.6], [0, 0, -1], 3, 4, "halle", "schnalz"], "Hochstraße": [[21.8, 0, -33.9], [-1, 0, 0], 10.5, 6, "halle", "hoch2.5"], "Monstergalerie": [[40.4, 0, -48.4], [0, 0, 1], 11, 7, "galerie"], "Auf den Kopf": [[17.6, 8, -42.2], [1, 0, 0], 8.5, 4, "galerie", "kopf"],
	"Canyon": [[-50, 16, -21], [0, 0, 1], 5, 6, "hof"], "Canyon hoch": [[-50, 0, 10], [0, 0, -1], 13.5, 7, "dach", "crouch"], "Vordach": [[-1, 0, 3.4], [-1, 0, 0], 8, 4, "hof", "hoch3"], "Westernaufgang": [[-.5, 0, -8.5], [-1, 0, 0], 12, 5, "hof", "hoch6"], "Saloon": [[-37, 0, 10], [0, 0, -1], 7, 4, "hof"], "Scheune": [[-38.5, 0, 14], [0, 0, 1], 7, 4, "hof"], "Bahnsteig": [[-46, 0, 24], [-1, 0, 0], 6, 2, "hof"],
	"Aufzug": [[44.25, 0, -17], [0, 0, -1], 3, 26, "dach", "lift"], "Turmsteg": [[18.4, 16, -35], [1, 0, 0], 13, 8, "turm", "crouch"], "Dampfventil": [[50, 26, -30.8], [1, 0, 0], 3, 4, "turm", "hoch33"], "Turmsprung": [[48.6, 26, -38.4], [-1, 0, .0], 5, 7, "dach"], "Gassensprung": [[-24, 16, -28], [1, 0, 0], 11, 3, "dach", "kantexx-12.6"], "Kabelbrücke": [[-17, 16, -38.8], [1, 0, 0], 7, 4, "dach"], "Oberlicht": [[1.2, 16, -25.4], [1, 0, 0], 3, 4, "halle", "kantexx2.6"],
	"Schanze zu Fuß": [[2, 0, 34], [1, 0, 0], 12, 5, "hof"], "Tribüne": [[57.8, 0, 40], [0, 0, -1], 8, 5, "hof"], "Wohnwagen": [[-20, 0, 44.75], [1, 0, 0], 9, 5, "hof", "hoch3"], "Tank": [[-34, 0, 34], [0, 0, 1], 6, 8, "hof"], "Horizont": [[-30, 0, 50], [0, 0, 1], 9, 4, "hof", "hoch2.5"], "Windmaschine": [[54, 0, 51], [-1, 0, 0], 4, 4, "hof", "schub"], "Explosion": [[16.4, 0, 23.4], [-.0, 0, -1], 4, 7, "hof", "fass"], "Regen": [[-9, 0, 13.2], [-1, 0, 0], 4, 5, "hof", "regen"], "Felsen": [[-53.2, 16, -20.4], [0, 0, -1], 3, 14, "dach", "fels"], "Bankraub": [[-34, 0, 5.6], [1, 0, 0], 4, 24, "hof", "bank"], "Fensterplatz": [[-34, 0, 5.6], [1, 0, 0], 4, 5, "hof", "fenster"], "Bankschanze": [[-26, 0, 2.0], [0, 0, 1], 5, 6, "hof", "schanze"],
	"Express": [[-52, .96, 22], [-1, 0, 0], 4, 120, "hof", "bahn"], "Stuntauto": [[-1, 0, 38.4], [0, 0, -1], 4, 150, "hof", "race"], "Kran": [[9, 0, 15.4], [0, 0, 1], 4, 130, "hof", "kran"], "Kranwurf": [[9, 0, 15.4], [0, 0, 1], 4, 40, "hof", "wurf"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("studio"); m.start(true); var sk: Skater = m.sk; var lv: Studio = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a: continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); lv.race_best = 0.0; lv.shoot_best = 0.0; m.extra.clear(); sk.boost.clear(); m.combo.reset(); m.got.clear(); m.gap_n.clear(); var p := Vector3(q[0][0], q[0][1] + .03, q[0][2]); var d := Vector3(q[1][0], 0, q[1][2]).normalized()
		for v in lv.vents: v.cool = 0
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1, jump = opt == "crouch" or opt.begins_with("ueber")}; var t := 0.0; var bails := 0; var last := -1; var seen := {}; var ex := ""; var top := p.y; var low := p.y; var gi := 0; var flag := false; var mv := 0.0; var crash := 0
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; seen[lv.floor_of(sk.position)] = true; top = maxf(top, sk.position.y); low = minf(low, sk.position.y); mv = maxf(mv, sk.vel.length())
			if opt.begins_with("ueber") and sk.position.x < float(opt.substr(5)): m.inp.bot = {x = 1}
			match opt:
				"race":
					if lv.ride == "auto":
						var g := lv.gates[lv.gi]; var c: Vector3 = lv.au.p; var ad: float = maxf((g.p - c).dot(g.d), 0.0); var to: Vector3 = g.p - g.d * minf(ad * .35, 8.0) - c; if ad < 9.0: to = g.p + g.d * 6.0 - c
						to.y = 0; var e := angle_difference(lv.au.a, atan2(to.x, to.z)); var sp: float = lv.au.v.length(); var br: bool = (absf(e) > .5 and sp > 11.0 or absf(e) > .25 and sp > 17.0); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.6, -1, 1), 1.0 if br else (-1.0 if absf(e) < .35 else 0.0))}
						if sp < 1.0 and t > 6 and int(t * 2) % 4 < 2: m.inp.bot = {x = 1, dir = Vector2(.8, 1)}
						if lv.gi != gi: gi = lv.gi; if "v" in a: print("   Ring %d t %.1f p %s v %.1f" % [gi, lv.race_t, lv.au.p.snappedf(.1), sp])
						if "v" in a and int(t * 120) % 60 == 0 and lv.gi > 2: print("   Ring .. t %.1f p %s v %.1f a %.2f" % [lv.race_t, c.snappedf(.1), sp, lv.au.a])
						ex = "Tor %d/%d p %s v %.1f Sprung %.1f" % [lv.gi, lv.gates.size(), c.snappedf(.1), sp, lv.jump_best]
						if lv.race_best > 0: ex = "Ziel, Bestzeit %.1f, weitester Sprung %.1f" % [lv.race_best, lv.jump_best]; break
					elif t > 5 and sk.st != Skater.S.RIDE and lv.au.idle > 3: ex = "nicht an Bord %s" % sk.position; break
				"kran", "wurf":
					if lv.ride == "kran":
						flag = true; var z := {}; var bd := 1e9; var tp: Vector3 = lv.kr.k.position + Vector3.UP
						for c in lv.motifs:
							var w: float = absf(angle_difference(lv.kr.a, atan2(c.p.x - lv.kr.b.x, c.p.z - lv.kr.b.z)))
							if not c.on and w < bd: bd = w; z = c
						if z:
							var da := angle_difference(lv.kr.a, atan2(z.p.x - lv.kr.b.x, z.p.z - lv.kr.b.z)); var dy: float = z.p.y - tp.y; m.inp.bot = {x = 1, dir = Vector2(clampf(-da * 3.0, -1, 1), clampf(-dy * .6, -1, 1))}
						ex = "%d Klappen %.1f s, Korb %s" % [lv.shots, lv.shoot_t, tp.snappedf(.1)]
						if opt == "wurf" and lv.kr.tv.length() > 11.0 and tp.y > 6.0: m.inp.bot = {x = 1, jump = true}; await get_tree().create_timer(.25).timeout; m.inp.bot = {x = 1}; mv = 0.0
						if lv.shoot_best > 0: ex = "fertig in %.1f s" % lv.shoot_best; break
					elif flag and opt == "wurf": ex = "Abwurf, jetzt %s v %.1f" % [sk.position.snappedf(.1), sk.vel.length()]; if sk.st == Skater.S.GROUND: break
					elif t > 8 and not flag: ex = "nicht an Bord %s" % sk.position; break
				"rakete": if t > 1.4 and sk.st == Skater.S.GROUND and sk.position.y < 2.0: sk.vel *= .9; if lv.fuse[1].on and lv.fuse[1].t < 2.5: sk.spawn(Vector3(-19.2, .33, -40.9), Vector3.RIGHT)
				"fass": if lv.fuse[3].on and lv.fuse[3].t < 1.4 and lv.fuse[3].t > .8 and not flag: flag = true; sk.spawn(Vector3(13.6, 0, 16.4), Vector3.LEFT)
				"schnalz": if lv.fuse[2].on and not flag: flag = true; sk.spawn(Vector3(30, 1.7, -34.6), Vector3.FORWARD)
				"fenster": if lv.fuse[0].on and lv.fuse[0].t < 1.0: sk.spawn(Vector3(-26, 0, 9.8), Vector3.RIGHT); sk.vel = Vector3.ZERO
				"schanze": if not flag: flag = true; lv.bank.a = lv.bank.max; lv.bank.st = 2; lv._bank_pose(); lv._bank_pose(); lv.fuse[0].on = true; lv.fuse[0].t = 3.0; sk.spawn(Vector3(-28, 0, 2.6), Vector3.BACK); sk.vel = Vector3(0, 0, 11)
				"fels": if lv.fuse[5].on and t < 4: sk.spawn(Vector3(-54.6, 16, -30), Vector3.RIGHT); sk.vel = Vector3.ZERO
				"mond": m.inp.bot = {x = 1, jump = fmod(t, 1.4) < .4}
				"bahn":
					if lv.ride == "bahn": flag = true; m.inp.bot = {x = 1, grab = true}; ex = "td %.0f v %.1f" % [lv.td, lv.tv]
					elif flag: ex = "ausgestiegen bei %s" % sk.position.snappedf(.1); break
				_ when opt.begins_with("kante"): m.inp.bot = {x = 1, jump = (sk.position.x < float(opt.substr(7)) if opt[5] == "x" else sk.position.z < float(opt.substr(5)))}
				"lift":
					if sk.st == Skater.S.GROUND and lv.on_lift(sk.position): sk.vel = Vector3.ZERO; m.inp.bot = {x = 1, dir = Vector2(0, 1)} if lv.lift_busy else {x = 1, dir = Vector2(0, -1)}
			if "p" in a and int(t * 120) % 24 == 0: print("   Ring %.1f %s v %s st %d" % [t, sk.position.snappedf(.01), sk.vel.snappedf(.1), sk.st])
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			last = sk.st
		var ok: bool = seen.has(q[4])
		match opt:
			"race": ok = lv.race_best > 0
			"kran": ok = m.got.has("kran")
			"wurf": ok = flag and sk.st == Skater.S.GROUND
			"bahn": ok = m.got.has("bahn")
			"mond": ok = top > 2.6
			"schnalz": ok = top > 11.0
			"kopf": ok = top > 9.0 and sk.position.x > 23.0
			"fass": ok = top > 12.0; ex = "oben %.1f" % top
			"regen": ok = lv.rain_t > 0
			"fels": ok = lv.rock.st == 0 and lv.rock.d == 0.0 or lv.rock.d > 60.0; ex = "Fels d %.0f v %.1f" % [lv.rock.d, lv.rock.v]
			"bank": ok = lv.bank.st == 0 and not lv.fuse[0].on; ex = "Winkel %.2f" % lv.bank.a
			"fenster": ok = bails == 0 and lv.bank.st == 2
			"schanze": ok = top > 2.3
			"schub": ok = mv > 13.0
		if opt.begins_with("hoch"): ok = top > float(opt.substr(4)) - .2
		bad += 0 if ok else 1; print("%s %-18s Ziel %-7s Ende %-7s %s y %.1f..%.1f v %.0f Stürze %d Gaps %s %s" % ["ok  " if ok else "FEHLT", k, q[4], lv.floor_of(sk.position), sk.position.snappedf(.1), low, top, mv, bails, m.gap_n.keys().map(func(i: int) -> String: return lv.data.gaps[i].name), ex])
	print("Fehler: ", bad); get_tree().quit()
