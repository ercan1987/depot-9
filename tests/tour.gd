extends Node
## Test: Sind alle Ebenen erreichbar? Rampen, Lüfter, Aufzug, Fenstersprung, Löcher. Optional: -- <name> für Verlauf
const T := {
	"Abfahrt Keller": [[-27, 0, 16.6], [1, 0, 0], 6, 4.5, "keller"], "Kellerabfahrt hoch": [[-4, -5.2, 10.6], [-1, 0, 0], 0, 0.1, "keller"], "Rampe Keller->Halle": [[-9.6, -5.2, 16.6], [-1, 0, 0], 7, 3.5, "halle"],
	"Tunnel->Hof": [[24, -5.2, -16.8], [1, 0, 0], 7, 6, "hof"], "Hof->Keller": [[56, 0, -16.8], [-1, 0, 0], 7, 5, "keller"],
	"Deck->Galerie West": [[-31.1, 3, -7.2], [0, 0, -1], 5, 2.2, "galerie"], "Deck->Galerie Ost": [[31.1, 3, -7.2], [0, 0, -1], 5, 2.2, "galerie"], "Halle->Podest Südost": [[29, 0, 17.65], [-1, 0, 0], 6.5, 3.4, "galerie"],
	"Stiege West": [[-20, 5, -18], [0, 0, 1], 6, 2.6, "boden"], "Stiege Ost": [[20, 5, -18], [0, 0, 1], 6, 2.6, "boden"], "Fenstersprung": [[22, 8.35, -1.1], [1, 0, 0], 8, 4, "hof"],
	"Lüfter Galerie": [[16, 0, -9.0], [0, 0, -1], 5, 2.6, "galerie"], "Lüfter Halle": [[4, -5.2, -14], [0, 0, 1], 5, 2.6, "halle"], "Lüfter Dach": [[15.5, 8.35, 2], [0, 0, 1], 4, 2.8, "dach"], "Lüfter Hof->Dach": [[38, 0, 13], [-1, 0, 0], 5, 3.2, "dach"], "Lüfter Tank": [[-20, 13.35, -.9], [1, 0, 0], 5, 2.8, "dach"],
	"Aufzug": [[3, 0, -13.5], [0, 0, -1], 5, 14, "dach"], "Schräge->First": [[-20, 10, 12], [0, 0, -1], 7, 2.5, "dach"], "Dach->Hof": [[26, 13.35, .8], [1, 0, 0], 8, 4.5, "hof"], "Abgrund": [[-14, 8.35, -1.8], [1, 0, 0], 9.5, 2.6, "boden"], "Grube": [[-4, 0, -10.8], [1, 0, 0], 6, 2.6, "keller"], "Brücke West": [[-11.8, 5, -14], [0, 0, 1], 6, 4, "galerie"]}
func _ready() -> void:
	seed(2); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; m.start(true); var sk: Skater = m.sk; var a := OS.get_cmdline_user_args(); var bad := 0
	for k: String in T:
		if a and not k in a: continue
		var q: Array = T[k]; m.level.reset(); m.level.open_gate(); m.level.gate_t = 1.0; 
		if m.level.gate_body.get_parent(): m.level.remove_child(m.level.gate_body)
		for v in m.level.vents: v.cool = 0
		sk.boost.clear(); sk.spawn(Vector3(q[0][0], q[0][1] + .03, q[0][2]), Vector3(q[1][0], 0, q[1][2])); sk.vel = sk.fwd * float(q[2]); m.inp.bot = {x = 1}; var t := 0.0; var bails := 0; var last := -1; var mx := -99.0; var seen := {}; var hopped := false
		while t < q[3]:
			await get_tree().physics_frame; t += 1.0 / 120; mx = maxf(mx, sk.position.y); seen[m.level.floor_of(sk.position)] = true
			if k == "Abgrund" and not hopped: m.inp.bot = {x = 1, jump = sk.position.x < -6.9}; hopped = sk.position.x > -6.5
			if sk.st == Skater.S.BAIL and last != Skater.S.BAIL: bails += 1
			if a and (sk.st != last or int(t * 5) != int((t - 1.0 / 120) * 5)): print("   %.2f %s (%.1f %.2f %.1f) v%.1f %s" % [t, Skater.S.keys()[sk.st], sk.position.x, sk.position.y, sk.position.z, sk.vel.length(), m.level.floor_of(sk.position)])
			last = sk.st
		var f: String = m.level.floor_of(sk.position); var ok: bool = seen.has(q[4]); bad += int(not ok); print("%s %-22s Ziel %-8s Ende %-8s (%.1f %.2f %.1f) max y %.1f Stürze %d" % ["ok  " if ok else "FEHLT", k, q[4], f, sk.position.x, sk.position.y, sk.position.z, mx, bails])
	print("Fehler: ", bad); get_tree().quit()
