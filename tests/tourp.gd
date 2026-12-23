extends Node
## Test: Wege durch den Freizeitpark. [Start, Richtung, Tempo, Dauer, Ziel-Ebene, Option]
const T := {
	"Start->Platz": [[0, 4.3, 38.4], [0, 0, -1], 5, 5, "platz"], "Stegrampe hoch": [[17, 0, -15.75], [-1, 0, 0], 7, 5, "steg"], "Stegrampe runter": [[-10, 5.5, -15.75], [1, 0, 0], 5, 5, "platz"],
	"Podiumsrampe": [[49.25, 0, 34], [0, 0, -1], 6, 3, "platz"], "Tunnelrampe hoch": [[43.7, -5, 10], [0, 0, 1], 7, 5, "platz"], "Tunnelrampe runter": [[43.7, 0, 30], [0, 0, -1], 6, 4, "tunnel"],
	"Geist Rampe hoch": [[-44, 0, -6.28], [1, 0, 0], 6.5, 4, "geist"], "Geist in Tunnel": [[-28.6, 0, 12.4], [-1, 0, 0], 5, 4, "tunnel"], "Tunnel in Geist": [[-45, -5, 12.4], [1, 0, 0], 7, 4, "geist"],
	"Abfluss": [[0, 0, 16.5], [0, 0, -1], 4, 3, "tunnel"], "Hafenmole": [[-18, 0, -24.75], [1, 0, 0], 6, 2.5, "platz"],
	"Hau den Lukas": [[0, 0, 1.5], [0, 0, -1], 7, 4, "steg"], "Turmsprung": [[22.2, 5.5, -17.6], [0, 0, -1], 4, 3.5, "turm"], "Gipfelstürmer": [[46.2, 5.5, -18.5], [0, 0, 1], 5, 4.5, "gipfel"], "Bahnhofshüpfer": [[46.4, 0, 7], [0, 0, -1], 4, 3, "steg"], "Scootersprung": [[-14, 0, 18.4], [-1, 0, 0], 5, 3, "steg"], "Dachwechsel": [[-34.4, 4.9, 24], [0, 0, -1], 4, 3, "turm"], "Geisterschleuder": [[-34, 0, 6], [0, 0, 1], 4, 3.5, "turm"], "Fontäne": [[-3, -5, 8], [1, 0, 0], 4, 3, "platz"],
	"Kurvenrutsche": [[22.4, 12, -17.5], [0, 0, 1], 3, 7, "platz"], "Rutsche Turm 2": [[26, 12, -21.5], [1, 0, -.4], 4, 6, "platz"],
	"Karussell auf": [[18, 0, 23], [0, 0, -1], 5, 6, "platz"], "Schiff auf": [[-14, 0, -24.75], [1, 0, 0], 6, 1.2, "platz"],
	"Einsteigen": [[50.3, 1.1, 24], [0, 0, -1], 4, 75, "gipfel", "ride"], "Hände hoch": [[50.3, 1.1, 24], [0, 0, -1], 4, 75, "gipfel", "hands"], "Abspringen": [[50.3, 1.1, 24], [0, 0, -1], 4, 26, "gipfel", "leap"],
	"Riesenrad": [[-26.6, 0, -22], [-1, 0, 0], 3.0, 60, "gipfel", "wheel"], "Gipfel-Köpper": [[47, 24.4, -33.5], [-.42, 0, .9], 7, 7, "platz", "jump"], "Geist hoch->Steg": [[-33, 5.5, -2], [1, 0, 0], 5, 2, "steg"], "Riesenhandlauf": [[47, 24.4, -33.5], [0, 0, 1], 5, 1, "gipfel"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; await m.set_world("park"); m.start(true); var sk: Skater = m.sk; var lv: Park = m.level; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a: continue
		var q: Array = T[k]; var opt: String = q[5] if q.size() > 5 else ""; lv.reset(); sk.boost.clear(); m.combo.reset(); lv.docked = true; lv.rider = false; lv.td = float(lv.data.track.dock) * lv.track.ds; lv.tv = 0; lv.t_cool = 0; lv.t_wait = 6.0 if opt else 999.0
		for v in lv.vents: v.cool = 0
		if opt == "wheel": lv.wa = TAU * .70
		sk.spawn(Vector3(q[0][0], q[0][1] + .03, q[0][2]), Vector3(q[1][0], 0, q[1][2]).normalized()); sk.vel = sk.fwd * float(q[2]); m.inp.bot = {x = 1}; var t := 0.0; var bails := 0; var last := -1; var mx := -99.0; var seen := {}; var ex := ""; var rmax := 0.0; var on_mv := 0.0; var lt := 0.0
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; mx = maxf(mx, sk.position.y); seen[lv.floor_of(sk.position)] = true
			if opt in ["ride", "hands", "leap"]:
				if sk.st == Skater.S.RIDE: rmax = maxf(rmax, lv.tv); m.inp.bot = {grab = true} if opt == "hands" else {}
				elif rmax > 0 and opt != "leap": ex = "ausgestiegen %.1fs bei (%.1f %.1f %.1f)" % [t, sk.position.x, sk.position.y, sk.position.z]; break
				else: m.inp.bot = {x = 1} if rmax <= 0 else {}
				if opt == "leap" and sk.st == Skater.S.RIDE and lv.td > 200 * lv.track.ds: m.inp.bot = {jump = int(t * 20) % 2 == 0}
			if opt == "wheel": m.inp.bot = {} if sk.mover >= 0 or lv.w_stop <= 0 and sk.position.x < -27.0 and mx < 5 else {x = 1}; on_mv += 1.0 / 120 if sk.mover >= 0 else 0.0
			if opt == "jump": m.inp.bot = {x = 1, jump = sk.position.z < -30.2}
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			if a and (sk.st != last or (t - lt) > (.25 if q[3] < 20 else 2.0)): lt = t; print("   %.2f %s (%.1f %.2f %.1f) v%.1f %s mv%d zug %.0f/%.1f" % [t, Skater.S.keys()[sk.st], sk.position.x, sk.position.y, sk.position.z, sk.vel.length(), lv.floor_of(sk.position), sk.mover, lv.td, lv.tv])
			last = sk.st
		var f: String = lv.floor_of(sk.position); var ok: bool = seen.has(q[4]) and (opt not in ["ride", "hands", "leap"] or rmax > 0); bad += int(not ok); print("%s %-18s Ziel %-7s Ende %-7s (%.1f %.2f %.1f) max y %.1f Stürze %d %s %s" % ["ok  " if ok else "FEHLT", k, q[4], f, sk.position.x, sk.position.y, sk.position.z, mx, bails, ex, ("vmax %.1f" % rmax) if rmax > 0 else (("Gondel %.0fs" % on_mv) if opt == "wheel" else "")])
	if not a or "Looping" in a:   # Grind durch den Looping, in beide Richtungen mit etwas Balance-Hilfe
		for sg: float in [1.0, -1.0]:
			lv.docked = true; lv.t_wait = 999; lv.td = float(lv.data.track.dock) * lv.track.ds; var R: Level.Rail = lv.coaster; var d0 := R.loop.x - 12.0 if sg > 0 else R.loop.y + 12.0; sk.st = Skater.S.AIR; sk.spawn(R.at(d0), R.dir(d0) * sg); sk.vel = R.dir(d0) * sg * 9.0; sk._start_grind(R, d0); var t := 0.0; var mn := 99.0; var hy := 0.0; m.inp.bot = {}
			while t < 9 and sk.st == Skater.S.GRIND: await get_tree().physics_frame; t += 1.0 / 120; sk.bal = 0; mn = minf(mn, sk.vel.length()); hy = maxf(hy, sk.position.y)
			print("Looping %+d: %.1fs bis d=%.0f (Looping %s) min v %.1f, Höhe %.1f, Ende %s Gaps %s" % [int(sg), t, sk.rail_d, R.loop, mn, hy, Skater.S.keys()[sk.st], m.found.keys().filter(func(q: String) -> bool: return q.begins_with("gap"))])
	print("Fehler: ", bad, "  Ziele: ", m.got.keys()); get_tree().quit()
