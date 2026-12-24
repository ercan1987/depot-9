extends Node
## Test: Wege durch das Skigebiet. [Start, Richtung, Tempo, Dauer, Ziel-Ebene, Option]
## Optionen: slalom, bob, sessel, mobil, raupe, lawine, z<Höhe> = muss darüber kommen, xy = Zielpunkt ansteuern
const T := {
	"Torlauf": [[17, 53.7, -144.4], [0, 0, 1], 3, 60, "dorf", "slalom"], "Schussfahrt": [[-1, 53.5, -138], [0, 0, 1], 5, 40, "dorf", "schuss"], "Skiflug": [[-46, 62.4, -152], [0, 0, 1], 4, 14, "piste", "flug"], "Big Air": [[-12, 44, -122], [0, 0, 1], 8, 12, "piste", "hoch27"], "Almdach": [[11, 34, -104], [0, 0, 1], 9, 9, "piste", "hoch30"],
	"Superpipe": [[44, 24, -62], [0, 0, 1], 6, 22, "dorf", "pipe"], "Wald": [[-48, 24, -70], [0, 0, 1], 6, 30, "hoehle", "wald"], "Spalte": [[-10, 46, -125], [0, 0, 1], 5, 34, "hoehle"], "Stollen hoch": [[-9, -10, 45.5], [1, 0, 0], 11, 9, "dorf"], "Stollen runter": [[30, 0, 45.5], [-1, 0, 0], 7, 9, "hoehle"], "Eisloch": [[-54, 0, 30], [.9, 0, .7], 5, 9, "hoehle", "eis"],
	"Kanone Alm": [[19.6, 1.2, 0], [0, 0, 1], 4, 7, "alm"], "Kanone Gipfel": [[22.2, 24.3, -70], [0, 0, -1], 4, 7, "gipfel"], "Kanone Wald": [[-33.6, 0, 17], [0, 0, -1], 4, 8, "piste"], "Geysir": [[-12, -10, 34], [0, 0, 1], 4, 6, "dorf"], "Yeti": [[-44, -10, 41], [-.7, 0, .75], 4, 9, "gletscher"], "Aufzug": [[-51.6, 53.5, -149], [0, 0, -1], 3, 14, "gipfel", "lift"], "Raketenritt": [[7.6, 0, 40.4], [1, 0, 0], 3, 9, "dorf", "rakete"],
	"Sessellift": [[26.6, 0, 20], [0, 0, -1], 5, 70, "gipfel", "sessel"], "Bob": [[-18, .85, 24], [-1, 0, 0], 4, 90, "gipfel", "bob"], "Bob ohne Lenken": [[-18, .85, 24], [-1, 0, 0], 4, 90, "gipfel", "bobfrei"], "Bergrennen": [[2, 0, 23], [0, 0, -1], 4, 120, "gipfel", "mobil"], "Raupe": [[53.6, 0, 30], [0, 0, -1], 4, 170, "dorf", "raupe"], "Lawine": [[-9, 53.5, -143], [0, 0, 1], 3, 45, "dorf", "lawine"],
	"Wasser": [[-9, .3, 4], [0, 0, 1], 12, 5, "dorf", "wasser"], "Wasser langsam": [[-9, 0, 9.4], [0, 0, 1], 3, 12, "dorf", "platsch"], "Bus": [[7, 12, -32], [0, 0, 1], 11, 8, "dorf"], "Hotelbalkon": [[22, 0, 50.4], [1, 0, 0], 8, 4, "dorf", "hoch2.9"], "Bahnsteig": [[-14, 0, 23], [-1, 0, 0], 6, 3, "dorf"], "Quarter Dorf": [[8, 0, 50], [0, 0, 1], 11, 4, "dorf", "hoch3.2"], "Quarter Höhle": [[-26, -10, 40], [0, 0, 1], 10, 4, "hoehle", "hoch-7"], "Dorf bergauf": [[-1, 0, 12], [0, 0, -1], 6, 60, "gletscher", "hinauf"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("ski"); m.start(true); var sk: Skater = m.sk; var lv: Ski = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a: continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); lv.race_best = 0.0; lv.bob_best = 0.0; lv.sl_best = 0.0; lv.jump_best = 0.0; m.extra.clear(); sk.boost.clear(); m.combo.reset(); m.got.clear(); m.gap_n.clear(); var p := Vector3(q[0][0], q[0][1] + .03, q[0][2]); var d := Vector3(q[1][0], 0, q[1][2]).normalized()
		for v in lv.vents: v.cool = 0
		await get_tree().physics_frame
		var g0 := sk.ray(p + Vector3.UP * 3.0, p + Vector3.DOWN * 12.0)
		if g0: p = g0.position + Vector3.UP * .03
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1}; var t := 0.0; var bails := 0; var last := -1; var seen := {}; var ex := ""; var top := p.y; var low := p.y; var flag := false; var mv := 0.0; var gi := 0; var wo := []; var still := 0.0
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; seen[lv.floor_of(sk.position)] = true; top = maxf(top, sk.position.y); low = minf(low, sk.position.y); mv = maxf(mv, sk.vel.length())
			var to := Vector3.ZERO; var brems := false; var c := sk.position; still = still + 1.0 / 120 if sk.vel.length() < .5 else 0.0
			match opt:
				"slalom":
					var g := lv.sl_g[clampi(lv.sl_i, 0, lv.sl_g.size() - 1)]; to = g.p - c
					if to.z < 7.0 and lv.sl_i + 1 < lv.sl_g.size(): var n: Vector3 = lv.sl_g[lv.sl_i + 1].p; to = to.lerp(n - c, clampf((7.0 - to.z) / 14.0, 0, .45))
					if lv.sl_best > 0: ex = "Ziel %.1f s" % lv.sl_best; break
					ex = "Tor %d Strafe %.0f t %.1f" % [lv.sl_i, lv.sl_p, lv.sl_t]
				"schuss", "lawine":
					var W := [Vector3(-3, 0, -128), Vector3(-4.6, 0, -117), Vector3(-2.2, 0, -106), Vector3(-2.5, 0, -92), Vector3(-2, 0, -74), Vector3(5, 0, -62), Vector3(13, 0, -52), Vector3(14, 0, -40), Vector3(17, 0, -24), Vector3(16, 0, -10), Vector3(12, 0, 9), Vector3(16, 0, 26)]
					while gi < W.size() - 1 and c.z > W[gi].z - 2.0: gi += 1
					to = W[gi] - c
					if opt == "lawine" and lv.fuse[0].wait <= 0 and lv.law.st == 0 and not flag: to = lv.fuse[0].p - c
					if opt == "lawine" and lv.law.st == 1: flag = true; ex = "Vorsprung %.0f" % (c.z - lv.law.z)
					if opt == "lawine" and lv.law.st == 2: ex = "geschafft" if m.got.has("lawine") else "erwischt %s" % lv.law.hit; break
					if opt == "schuss" and c.z > 14: ex = "%.1f s" % t; break
				"wald": to = Vector3(-49 + 4.6 * sin((c.z + 6.0) / 12.5), 0, c.z + 6.0) - c if c.z < -8 else Vector3(-51, 0, c.z + 6) - c
				"flug": to = Vector3(-46, 0, c.z + 8) - c; ex = "Weite %.1f" % lv.jump_best; m.inp.bot.jump = c.z > -128 and c.z < -122.6
				"pipe":
					var z := sin(t * 1.0); to = Vector3(44 + signf(z) * 7.0, 0, c.z + 9.0) - c if c.z > -46 else Vector3(44, 0, c.z + 6) - c
				"bob", "bobfrei":
					if lv.ride == "bob":
						flag = true; var th_: float = lv.th; m.inp.bot = {x = 1, dir = Vector2(clampf(-(th_ * 2.4 + lv.thv * .5), -1, 1) if opt == "bob" else 0.0, -1)}
						if lv.bob_t >= 0: ex = "t %.1f v %.0f th %.2f" % [lv.bob_t, lv.tv, th_]; wo.append(absf(th_))
					elif flag: ex = "Zeit %.1f, größte Schräge %.2f, Ende %s" % [lv.bob_best, wo.max() if wo else 0.0, c.snappedf(.1)]; break
					elif t > 8: ex = "nicht an Bord %s, Bob %s" % [c.snappedf(.1), lv.bobn.position.snappedf(.1)]; break
				"sessel":
					if lv.ride == "sessel": flag = true
					elif flag and t > 5: ex = "oben nach %.0f s bei %s" % [t, c.snappedf(.1)]; break
					elif not flag: brems = c.z < 9.0; to = Vector3(26.6, 0, 4) - c
				"mobil":
					if lv.ride == "mobil":
						flag = true; var g := lv.gates[lv.gi]; var cp: Vector3 = lv.mb.p; to = g.p - cp
						if to.length() < 8.0 and lv.gi + 1 < lv.gates.size(): to = to.lerp(lv.gates[lv.gi + 1].p - cp, clampf((8.0 - to.length()) / 14.0, 0, .5))
						to.y = 0; var e := angle_difference(lv.mb.a, atan2(to.x, to.z)); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.6, -1, 1), -1.0 if absf(e) < .5 else 0.0)}; ex = "Tor %d %s v %.0f" % [lv.gi, cp.snappedf(.1), lv.mb.v.length()]
						if lv.race_best > 0: ex = "Zeit %.1f" % lv.race_best; break
						to = Vector3.ZERO
					elif flag or t > 8: ex += " nicht mehr an Bord"; break
					else: to = lv.mb.p - c
				"raupe":
					if lv.ride == "raupe":
						flag = true; var cp: Vector3 = lv.rp.p; var bd := 1e9; var z := Vector3.ZERO
						for n in lv.men:
							if n.st == 0 and n.p.y < 1.0 and cp.distance_to(n.p) + (60.0 if n.get("raus", false) else 0.0) < bd: bd = cp.distance_to(n.p); z = n.p
						if lv.platt >= 6 and lv.eis.st == 0:
							z = lv.eis.p
							if not lv.has_meta("tp"): lv.set_meta("tp", 1); lv.rp.p = Vector3(-22, 0, 44)
						to = z - cp; to.y = 0; var e := angle_difference(lv.rp.a, atan2(to.x, to.z)); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.6, -1, 1), -1.0 if absf(e) < .7 else 0.0)}; ex = "%d platt, Eis %d, %s v %.0f" % [lv.platt, lv.eis.st, cp.snappedf(.1), lv.rp.v.length()]; to = Vector3.ZERO
						if int(t / 3.0) != int((t - 1.0 / 120) / 3.0):
							if lv.has_meta("rq") and cp.distance_to(lv.get_meta("rq")) < 4.0:
								lv.set_meta("rueck", t + 1.8)
								for n in lv.men: if n.p == z: n.raus = true
							lv.set_meta("rq", cp)
						if t < float(lv.get_meta("rueck", -1.0)): m.inp.bot = {x = 1, dir = Vector2(.6, 1.0)}
						if lv.eis.st > 0: break
					elif flag or t > 8: ex += " nicht mehr an Bord"; break
				"eis": to = Vector3(-28.6, 0, 42.6) - c if lv.eis.st == 0 and not lv.fuse[3].on else Vector3(-42, 0, 40) - c
				"rakete": to = lv.fuse[1].p - c if not lv.fuse[1].on and not flag else Vector3(14.6, 0, 43.0) - c; flag = flag or lv.fuse[1].on; brems = lv.fuse[1].on and c.distance_to(lv.feuer.position) < 2.6
				"lift":
					if sk.st == Skater.S.GROUND and lv.on_lift(c): sk.vel = Vector3.ZERO; m.inp.bot = {x = 1, dir = Vector2(0, -1)}
				"hinauf":
					var W := [Vector3(-2, 0, 2), Vector3(-2.2, 0, -24), Vector3(0, 0, -40), Vector3(0, 0, -52), Vector3(-11, 0, -61), Vector3(-4.4, 0, -74), Vector3(-2.6, 0, -92), Vector3(2.5, 0, -104), Vector3(2.5, 0, -112), Vector3(14, 0, -122), Vector3(8, 0, -137)]
					while gi < W.size() - 1 and Vector2(c.x - W[gi].x, c.z - W[gi].z).length() < 2.6: gi += 1
					to = W[gi] - c; ex = "%.0f s, Punkt %d %s" % [t, gi, c.snappedf(.1)]
					if c.z < -135: break
			if to != Vector3.ZERO and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
				to.y = 0; var f := Vector3(sk.vel.x, 0, sk.vel.z) if sk.vel.length() > 1.0 else sk.fwd; var e := f.signed_angle_to(to, Vector3.UP); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.2, -1, 1) if sk.st == Skater.S.GROUND else 0.0, 1.0 if brems else 0.0), jump = m.inp.bot.get("jump", false)}
			elif brems: m.inp.bot = {x = 1, dir = Vector2(0, 1)}
			elif lv.ride == "" and opt != "lift": m.inp.bot = {x = 1, jump = m.inp.bot.get("jump", false)}
			if "p" in a and int(t * 120) % 24 == 0: print("   Ring %.1f %s v %s st %d %s %s" % [t, sk.position.snappedf(.1), sk.vel.snappedf(.1), sk.st, sk.surf, ex])
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1; if "b" in a: print("   Ring Sturz %s bei %s v %s" % [sk.fall, sk.position.snappedf(.1), sk.fall_v.snappedf(.1)])
			last = sk.st
		var ok: bool = seen.has(q[4])
		match opt:
			"slalom": ok = lv.sl_best > 0
			"flug": ok = lv.jump_best > 20
			"bob", "bobfrei": ok = lv.bob_best > 0
			"mobil": ok = lv.race_best > 0
			"raupe": ok = lv.platt >= 6 and lv.eis.st > 0
			"lawine": ok = m.got.has("lawine")
			"platsch": ok = bails > 0
			"wasser": ok = bails == 0
			"rakete": ok = top > 9.0
		if opt.begins_with("hoch"): ok = top > float(opt.substr(4)) - .2
		bad += 0 if ok else 1; print("%s %-18s Ziel %-9s Ende %-9s %s y %.1f..%.1f v %.0f Stürze %d Gaps %s %s" % ["ok  " if ok else "FEHLT", k, q[4], lv.floor_of(sk.position), sk.position.snappedf(.1), low, top, mv, bails, m.gap_n.keys().map(func(i: int) -> String: return lv.data.gaps[i].name), ex])
	print("Fehler: ", bad); get_tree().quit()
