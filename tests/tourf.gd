extends Node
## Test: Wege durch den Flughafen. [Start, Richtung, Tempo, Dauer, Ziel-Ebene, Option]
const T := {
	"Halle zum Vorfeld": [[-21, 0, -26], [0, 0, 1], 6, 5, "feld"], "Rampe Gates": [[-30, 0, -36.1], [1, 0, 0], 9, 5, "halle", "hoch6"], "Gates zum Dach": [[4.2, 6, -23], [0, 0, -1], 9, 4, "halle", "hoch11"], "Dachrampe": [[.8, 11, -36], [0, 0, 1], 7, 6, "dach"], "Rutsche Keller": [[-12.5, 0, -36], [0, 0, 1], 6, 5, "keller"], "Rampe Keller": [[33, 0, -10], [-1, 0, 0], 7, 6, "keller"], "Keller hinaus": [[6, -8, -10], [1, 0, 0], 11, 6, "feld"], "Steigband": [[-3, -8, -10.6], [0, 0, -1], 5, 8, "halle"], "Kofferkatapult": [[-35.3, -8, -14.4], [0, 0, 1], 4, 5, "feld"],
	"Dachwelle runter": [[-42, 16, -24], [0, 0, 1], 5, 6, "feld"], "Dachwelle hoch": [[-42, 0, 7], [0, 0, -1], 13, 7, "dach", "crouch"], "Karussell": [[-26, 0, -22], [0, 0, -1], 6, 5, "halle", "disc"], "Rollsteig": [[-48, 6, -41.2], [1, 0, 0], 4, 7, "halle"], "Brücke zum Jumbo": [[-2, 6, -22], [0, 0, 1], 7, 7, "jumbo"], "Treppe Jumbo": [[8, 0, 33], [0, 0, -1], 9, 6, "jumbo"], "Notrutsche": [[-30, 4.5, 15.6], [0, 0, -1], 5, 5, "feld"], "Tragfläche": [[-12, 4.5, 16], [0, 0, 1], 6, 6, "jumbo"], "Triebwerksbö": [[-15, 4.6, 20], [0, 0, 1], 5, 5, "jumbo", "hoch9"],
	"Aufzug Tower": [[24.95, 0, -31], [0, 0, -1], 3, 26, "tower", "lift"], "Towersprung": [[13.2, 26, -36], [-1, 0, 0], 4, 7, "dach", "ueber12.05"], "Radarböe": [[14.2, 26, -30], [1, 0, 0], 3, 4, "tower", "hoch29"], "Schirm Tower": [[17, 26, -31.2], [0, 0, 1], 3, 16, "feld", "schirm"], "Punktlandung": [[14, 34, -34], [-1, 0, 0], 8, 25, "dach", "heli"], "Windhose": [[24, 0, -46], [1, 0, 0], 4, 5, "dach"], "Druckluft": [[51, 0, -26], [1, 0, 0], 4, 4, "feld", "hoch4"], "Hangar durch": [[44, 0, -20], [0, 0, -1], 7, 5, "feld"], "Strahlschub": [[-20, 0, 21], [0, 0, 1], 5, 5, "feld", "schub"], "Schleuse": [[-10, 0, -32.4], [1, 0, 0], 6, 3, "halle", "piep"],
	"Oberlicht quer": [[-32, 16, -46], [0, 0, 1], 12, 3, "dach", "kante-35"], "Teichsprung": [[29, 0, 25], [1, 0, 0], 12, 3, "feld", "kantex37.2"], "Pyramide": [[20, 0, 7], [1, 0, 0], 12, 4, "feld"], "Werkstatt": [[38.7, 0, -18.6], [0, 0, -1], 9, 3, "feld"], "Teich": [[36, 0, 25], [1, 0, 0], 7, 7, "feld"], "Gepäckband": [[-44, .45, -45.9], [1, 0, 0], 6, 75, "halle", "bahn"], "Gepäckband stehend": [[-40, .42, -45.9], [1, 0, 0], 3, 75, "halle", "bahnh"], "Pistenende": [[52, 0, 48], [1, 0, 0], 11, 4, "feld"], "Linienflug": [[0, 0, 30], [1, 0, 0], 2, 75, "feld", "linie"], "Gepäckzug": [[2, 0, 33.6], [0, 0, 1], 4, 110, "feld", "zug"], "Flugzeug": [[50, 0, 48.6], [0, 0, 1], 4, 110, "feld", "race"], "Schleudersitz": [[50, 0, 48.6], [0, 0, 1], 4, 40, "feld", "raus"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("flug"); m.start(true); var sk: Skater = m.sk; var lv: Flug = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a: continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); lv.race_best = 0.0; m.extra.clear(); sk.boost.clear(); m.combo.reset(); m.got.clear(); m.gap_n.clear(); var p := Vector3(q[0][0], q[0][1] + .03, q[0][2]); var d := Vector3(q[1][0], 0, q[1][2]).normalized()
		for v in lv.vents: v.cool = 0
		sk.spawn(p, d); sk.vel = d * float(q[2]); m.inp.bot = {x = 1, jump = opt == "crouch" or opt.begins_with("ueber")}; var t := 0.0; var bails := 0; var last := -1; var seen := {}; var ex := ""; var top := p.y; var low := p.y; var gi := 0; var flag := false; var mv := 0.0; var crash := 0
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; seen[lv.floor_of(sk.position)] = true; top = maxf(top, sk.position.y); low = minf(low, sk.position.y); mv = maxf(mv, sk.vel.length())
			if opt.begins_with("ueber") and sk.position.x < float(opt.substr(5)): m.inp.bot = {x = 1}
			match opt:
				"race", "raus":
					if lv.ride == "flug":
						var g := lv.gates[lv.gi]; var c: Vector3 = lv.pl.p + Vector3.UP * 1.5; var ad: float = maxf((g.p - c).dot(g.d), 0.0); var to: Vector3 = g.p - g.d * ad * .30 - c; if ad < 9.0: to = g.p + g.d * 8.0 - c
						var e := angle_difference(lv.pl.a, atan2(to.x, to.z)); var el := atan2(to.y, Vector2(to.x, to.z).length()); var dy: float = el - lv.pl.pitch * .6; m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 3.0, -1, 1), -1.0 if dy > .05 else (1.0 if dy < -.05 else 0.0))}
						if lv.gi != gi: gi = lv.gi; if "v" in a: print("   Ring %d t %.1f p %s v %.1f" % [gi, lv.race_t, lv.pl.p.snappedf(.1), lv.pl.v])
						ex = "Ring %d/%d p %s" % [lv.gi, lv.gates.size(), c.snappedf(.1)]
						if lv.race_best > 0: ex = "Ziel, Bestzeit %.1f" % lv.race_best; break
						if opt == "raus" and lv.gi == 5: m.inp.bot = {x = 1, jump = true}; await get_tree().create_timer(.2).timeout; m.inp.bot = {x = 1}; flag = true
					elif flag: ex = "Absprung, jetzt %s v %s Schirm %s" % [sk.position.snappedf(.1), sk.vel.snappedf(.1), lv.chute_on]; if sk.st == Skater.S.GROUND: break
					elif sk.st == Skater.S.BAIL and last != Skater.S.BAIL: crash += 1; print("   ABSTURZ ", ex); if crash > 2: break
				"zug":
					if lv.ride == "zug":
						var b := {}; var bd := 1e9
						for c in lv.cases:
							if c.on >= 0: continue
							var e2: Vector3 = c.home - lv.tug.p; var w: float = e2.length() + absf(angle_difference(lv.tug.a, atan2(e2.x, e2.z))) * 7.0 + (60.0 if c.get("mal", 0) < 0 else 0.0) + (25.0 if lv._cray(lv.tug.p + Vector3.UP * .62, c.home + Vector3.UP * .62) else 0.0)
							if c.get("mal", 0) < 0: c.mal += 1
							if w < bd: bd = w; b = c
						if b: var to: Vector3 = b.home - lv.tug.p; var e := angle_difference(lv.tug.a, atan2(to.x, to.z)); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.4, -1, 1), -1.0 if absf(e) < .4 else 0.0)}
						if b: b["mal"] = b.get("mal", 0) + 1   # Ziel nach 4 s aufgeben und ein anderes nehmen
						if b and b.mal > 300 and b.mal < 420: m.inp.bot = {x = 1, dir = Vector2(.9, 1)}
						if b and b.mal > 420: b["mal"] = -600
						ex = "%d Koffer (höchstens %d) nach %.1f s bei %s" % [lv.carts.size(), lv.bag_best, lv.bag_t, lv.tug.p.snappedf(.1)]
						if m.got.has("koffer"): ex = "geschafft nach %.1f s seit Start" % t; break
					elif t > 5: ex = "nicht an Bord %s" % sk.position; break
				"bahn", "bahnh":
					var c := sk.position; ex = "s %.0f von %.0f" % [lv.bd_max, lv.bd.L]
					if sk.mover == lv.bd_id:
						var w := lv.bd.weg(c); var to := lv.bd.at(minf(w + 3.0, lv.bd.L)) - c; var e := (Vector3(sk.fwd.x, 0, sk.fwd.z)).signed_angle_to(Vector3(to.x, 0, to.z), Vector3.UP); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2.5, -1, 1), .9 if opt == "bahnh" else 0.0)}
					if m.got.has("bahn"): ex += " fertig nach %.1f s" % t; break
				"linie":
					m.inp.bot = {x = 1, dir = Vector2(0, 1)}
					if lv.au_on: flag = true; ex = "s %.0f p %s v %.0f" % [lv.au_s, lv.pl.p.snappedf(.1), lv.pl.v]
					elif flag: ex = "gelandet nach %.0f s bei %s" % [t, lv.pl.p.snappedf(.1)]; break
				"schirm", "heli":
					if opt == "schirm" and sk.st == Skater.S.GROUND and not flag: m.inp.bot = {x = 1, jump = sk.position.z < -30.1}
					if sk.st == Skater.S.AIR and not lv.chute_on and sk.vel.y < 0: m.inp.bot = {x = 1, jump = int(t * 20) % 2 == 0}
					elif lv.chute_on:
						flag = true; m.inp.bot = {x = 1}
						if opt == "heli":
							var to := Vector3(-50, 16, -32) - sk.position; var e := angle_difference(atan2(sk.fwd.x, sk.fwd.z), atan2(to.x, to.z)); var ds := Vector2(to.x, to.z).length(); m.inp.bot = {x = 1, dir = Vector2(clampf(-e * 2, -1, 1), -1.0 if ds > 14 else 1.0)}
					elif flag: ex = "gelandet %s" % sk.position.snappedf(.1); break
				_ when opt.begins_with("kante"): m.inp.bot = {x = 1, jump = (sk.position.x < float(opt.substr(6)) if opt[5] == "x" else sk.position.z < float(opt.substr(5)))}
				"lift":
					if sk.st == Skater.S.GROUND and lv.on_lift(sk.position): sk.vel = Vector3.ZERO; m.inp.bot = {x = 1, dir = Vector2(0, 1)} if lv.lift_busy else {x = 1, dir = Vector2(0, -1)}
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			last = sk.st
		var ok: bool = seen.has(q[4])
		match opt:
			"race": ok = lv.race_best > 0
			"zug": ok = m.got.has("koffer") or lv.bag_best >= 8
			"bahn", "bahnh": ok = m.got.has("bahn")
			"linie": ok = flag and not lv.au_on
			"heli": ok = m.got.has("schirm")
			"raus": ok = flag and sk.st == Skater.S.GROUND
			"piep": ok = lv.piep_n > 0
			"schub": ok = mv > 14.0
			"schirm": ok = flag
		if opt.begins_with("hoch"): ok = top > float(opt.substr(4)) - .2
		bad += 0 if ok else 1; print("%s %-18s Ziel %-7s Ende %-7s %s y %.1f..%.1f v %.0f Stürze %d Gaps %s %s" % ["ok  " if ok else "FEHLT", k, q[4], lv.floor_of(sk.position), sk.position.snappedf(.1), low, top, mv, bails, m.gap_n.keys().map(func(i: int) -> String: return lv.data.gaps[i].name), ex])
	print("Fehler: ", bad); get_tree().quit()
