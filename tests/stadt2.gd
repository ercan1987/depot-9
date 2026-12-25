extends "res://tests/stadt1.gd"
## Geschichte von vorn bis hinten: jeder Auftrag über seine echten Auslöser; dazu Orte, Tore, Fundstücke, Nebenspiele, Speichern. -- [pruef] [auf] [neben] [wechsel]
var g: Geschichte
var fehler := 0
func nein(s: String) -> void: fehler += 1; print("FEHLER ", s)
func fest(p: Vector3, r: float) -> bool: var q := PhysicsShapeQueryParameters3D.new(); var s := SphereShape3D.new(); s.radius = r; q.shape = s; q.transform.origin = p; q.collision_mask = 1; return not lv.get_world_3d().direct_space_state.intersect_shape(q, 1).is_empty()
func boden(p: Vector3, tief := 3.0) -> Dictionary: return lv.sk.ray(p + Vector3.UP * 1.2, p - Vector3.UP * tief, 1)
func akt() -> void: await warte(.12); await warte(.1, {akt = true}); await warte(.12)
func ort_ok(n: String, p: Vector3) -> void:
	var b := boden(p)
	if b.is_empty(): nein("%s: kein Boden bei %s" % [n, p]); return
	if fest(b.position + Vector3.UP * .9, .32): nein("%s: steckt in etwas bei %s" % [n, p])
func pruef() -> void:
	for n: String in g.figuren: ort_ok("Figur " + n, g.figuren[n].p)
	for a: Dictionary in Geschichte.AUF: ort_ok("Auftrag %s/%s" % [a.id, a.von], g._platz(a.von, a.get("wo", Geschichte.LEUTE[a.von][0])))
	for n in ["zuhause", "brettladen", "kleider", "taxistand", "rohbau", "anleger", "heli", "angeln", "ubahnpark", "imbiss", "garten", "kreuzung", "bank", "markt", "skatepark"]: ort_ok("Ort " + n, g.orte[n])
	for q in g.rollen:
		if fest(q.p, .25): nein("Rolle %s steckt %s" % [q.id, q.p])
		if boden(q.p, 4.0).is_empty(): nein("Rolle %s schwebt %s" % [q.id, q.p])
	for q in g.tags:
		ort_ok("Wand " + q.id, q.p); var h := lv.sk.ray(q.p + Vector3.UP * 1.6 + q.n * .5, q.p + Vector3.UP * 1.6 - q.n * 2.0, 1); if h.is_empty() or absf(h.position.distance_to(q.p + Vector3.UP * 1.6) - 1.2) > .25: nein("Wand %s: Wandabstand %s" % [q.id, h.get("position", "keine")])
	for q: Array in Geschichte.FAHRTEN: ort_ok("Fahrt %s" % [q], g.tuer(q[0], q[1]))
	var T := []
	for a: Dictionary in Geschichte.AUF: for s: Dictionary in a.s:
		if s.t == "rennen": T.append([a.id, s.tore, s.r])
		if s.t == "sammle": 
				for q: Array in s.get("dach", []): ort_ok("Dose", g.dach(q[0], q[1]))
				for q: Array in s.get("orte", []): ort_ok("Kiste", Vector3(q[0], .16, q[1]))
		if s.t == "grind": if lv.alle_rails.filter(func(R: Level.Rail) -> bool: return R.name == s.name).is_empty(): nein("Kante fehlt: " + s.name)
	for t: Dictionary in Geschichte.TOUR: 
		ort_ok("Tour " + t.id, Vector3(t.p[0], t.p[1], t.p[2]))
		if t.tore: T.append([t.id, t.tore, t.r])
	for t: Array in T:
		for i in t[1].size():
			var p := Vector3(t[1][i][0], t[1][i][1], t[1][i][2])
			if fest(p + Vector3.UP * 1.2, 1.0): nein("Tor %s %d steckt %s" % [t[0], i, p])
			if i > 0: var a := Vector3(t[1][i - 1][0], t[1][i - 1][1], t[1][i - 1][2]); var h := lv.sk.ray(a + Vector3.UP * 1.3, p + Vector3.UP * 1.3, 1); if h: print("  Weg %s %d→%d verstellt bei %s" % [t[0], i - 1, i, h.position])
func hin(z: Vector3) -> void:
	if lv.wagen: lv.wagen.p = z
	else: an(z + Vector3.UP * .3, Vector3.RIGHT, false)
	await warte(.08)
func beweis(s: Dictionary) -> void:
	var n0 := g.schritt; var id: String = g.aktiv.id
	match s.t:
		"rede": var F: Dictionary = g.figuren.get(s.wer, {}); if F: an(F.p + Vector3(1.4, .1, .4), Vector3(-1, 0, 0)); await akt(); if g.rede.is_empty(): nein("%s: %s redet nicht, Angebot %s" % [id, s.wer, lv.angebot.get("text", "-")])
		"geh": an(g.orte[s.wo] + Vector3.UP * .2, Vector3.RIGHT); await warte(.6)
		"liefern", "sammle":
			for i in 5: if g.aktiv and g.schritt == n0 and g.ziele: an(g.ziele[0] + Vector3.UP * .2, Vector3.RIGHT); await warte(.35)
		"fahrzeug":
			if s.typ == "auto": lv.einsteigen(lv.verkehr.neu("Limousine", Vector3(-60, 0, 30), 0.0, Color.RED)); await warte(.3)
			else: var e: Fahrzeug = lv.verkehr.eigene.filter(func(x: Fahrzeug) -> bool: return x.typ == s.typ)[0]; an((g.orte.anleger if s.typ == "Boot" else g.orte.heli) + Vector3.UP * .2, Vector3.RIGHT); await warte(.3); lv.einsteigen(e); await warte(.3)
		"rennen": for i in s.tore.size(): if g.ziele and g.schritt == n0: var z: Vector3 = g.ziele[0]; await hin(z)
		"grind":
			var R: Level.Rail = lv.alle_rails.filter(func(x: Level.Rail) -> bool: return x.name == s.name)[0]; for v in 4: if g.schritt == n0 and g.aktiv: var L := R.length * (.2 if v % 2 == 0 else .7); var a := R.at(L); var d := (R.at(L + .5) - a).normalized() * (1.0 if v < 2 else -1.0); an(a + Vector3.UP * .5, d, false); lv.sk.st = Skater.S.AIR; lv.sk.vel = d * 7.0; await warte(1.3, {grind = true}); await warte(.3)
			if g.schritt == n0 and g.aktiv: nein("%s: Grind %s klappt nicht, st %d" % [id, s.name, lv.sk.st])
		"combo": an(g.orte[s.wo] + Vector3.UP * .2, Vector3.RIGHT, false); await warte(.3); m.combo.banked.emit(s.p, s.p, 1, "Test"); await warte(.2)
		"summe": an(g.orte[s.wo] + Vector3.UP * .2, Vector3.RIGHT, false); await warte(.4); m.combo.banked.emit(s.p, s.p, 1, "Test"); await warte(.3)
		"taxi":
			lv.einsteigen(g.sz.auto); await warte(.3)
			for i in s.n * 2: if g.aktiv and g.schritt == n0: lv.wagen.p = g.ziele[0]; lv.wagen.v = Vector3.ZERO; await warte(1.0)
		"bahn":
			var z: Dictionary = lv.bahn.zuege[0]; for i in 200: if z.bf == "" or z.tuer < 1: await warte(.5)
			var w: Dictionary = lv.bahn.wagen[1]; var p: Vector3 = (w.t as Transform3D) * Vector3(2.4, .97, 0); print("  steige ein: ", z.bf); an(p, -(w.t as Transform3D).basis.x); m.cam.yaw = atan2(-(w.t as Transform3D).basis.x.x, -(w.t as Transform3D).basis.x.z); await warte(1.6, {dir = Vector2(0, -1)}); if lv.traeger.is_empty(): nein("nicht im Zug")
			for i in 500: if not (z.bf == "Banken" and z.tuer >= 1): await warte(.5)
			print("  Station ", z.bf); if lv.traeger: var x: Vector3 = (lv.traeger.t as Transform3D).basis.x; m.cam.yaw = atan2(x.x, x.z); await warte(2.0, {dir = Vector2(0, -1)}); print("  draußen ", lv.traeger.is_empty(), " ", lv.sk.position)
	await still(); await warte(.2)
	if g.aktiv and g.schritt == n0 and g.aktiv.id == id: nein("%s Schritt %d (%s) hängt" % [id, n0, s.t])
func auftraege() -> void:
	for a: Dictionary in Geschichte.AUF:
		if not g.offen(a): nein("nicht offen: " + a.id); continue
		if lv.wagen or lv.bus: lv.aussteigen(true)
		await warte(.2); an(g.figuren[a.von].p + Vector3(1.4, .1, .4), Vector3(-1, 0, 0)); await akt()
		if g.aktiv.is_empty(): nein("%s startet nicht, Angebot %s an %s" % [a.id, lv.angebot.get("text", "-"), lv.sk.position]); g.annehmen(a)
		await still(); await warte(.1)
		for v in 14: if g.aktiv: await beweis(g.aktiv.s[g.schritt])
		print("Auftrag ", a.id, " ", g.stand.fertig.has(a.id), " $", g.stand.geld)
		if not g.stand.fertig.has(a.id): g.abbrechen(); g.stand.fertig[a.id] = true; g._figuren_stellen()
	await warte(2.0); print("Abspann ", lv.tafel.ab_t); if lv.tafel.has_method("zu"): lv.tafel.zu()
func nebenbei() -> void:
	for x in ["pakete", "taxi"]: g.stand.fertig[x] = true
	an(g.orte.imbiss + Vector3(0, .1, 0), Vector3.RIGHT); var a: int = g.stand.geld; g.stand.geld = 50; await akt(); print("Hotdog ", g.stand.geld, " Angebot ", lv.angebot.get("text", "-"))
	var k: Array = lv.welt.info.orte.koerbe[0]; an(Vector3(k[0], .3, k[2]) + Vector3(0, 0, 4.0) * (1 if not fest(Vector3(k[0], 1.2, k[2] + 4), .4) else -1), Vector3.RIGHT); await akt(); print("Korb ", g.spiel.get("art", "-"), " Angebot ", lv.angebot.get("text", "-"))
	if g.spiel.get("art", "") == "korb":
		for i in 5:
			var e := Vector2(k[0] - lv.sk.position.x, k[2] - lv.sk.position.z).length(); var z := clampf(.30 + e * .062, .3, 1.0) / .85; await warte(z, {jump = true}); await warte(2.4)
		print("  Treffer ", g.spiel.get("n", -1)); await akt(); print("  zu Ende ", g.spiel.is_empty())
	an(g.orte.angeln + Vector3(0, .2, 0), Vector3.RIGHT); await akt(); print("Angeln ", g.spiel.get("art", "-")); var g0: int = g.stand.geld
	for i in 400:
		if g.spiel.is_empty() or g.stand.geld != g0: break
		if g.spiel.get("biss", 0) <= 0: await warte(.05)
		else:
			await warte(.1, {akt = true}); await warte(.05)
	print("  gefangen $", g.stand.geld - g0); await warte(.2, {jump = true}); await warte(.2)
	var q: Dictionary = g.tags[0]; an(q.p + Vector3.UP * .1, -q.n); await akt(); await warte(3.6); print("Sprühen ", g.stand.funde.has(q.id))
	an(g.rollen[0].p, Vector3.RIGHT); await warte(.3); print("Rolle ", g.rollen_n())
	an(g.orte.zuhause + Vector3.UP * .1, Vector3.RIGHT); await akt(); print("Zuhause ", lv.tafel.auf(), " ", lv.angebot.get("text", "-")); lv.tafel.zu(); await warte(.2)
	g.stand.geld = 900; g.laden("brett"); g._kauf("brett", 2); g._kauf("kleid", 3); lv.tafel.zu(); print("Kauf $", g.stand.geld, " an ", g.stand.an, " flott ", lv.sk.flott)
	for x: Dictionary in Geschichte.AUF: g.stand.fertig[x.id] = true
	# Bus: an einer Haltestelle warten
	var b: Verkehr.Auto = null
	for i in 600:
		await warte(.25)
		for x in lv.verkehr.autos:
			if x.typ == "Bus" and x.halt > 0 and x.v < .3 and not x.weg: b = x
		if b: break
	if b == null: nein("kein Bus hält")
	else:
		an(b.pos + b.f * 4.4 + Vector3(-b.f.z, 0, b.f.x) * 2.2, Vector3.RIGHT); await akt(); print("Bus ", lv.ride, " Angebot ", lv.angebot.get("text", "-")); var p0 := b.pos; await warte(12.0); print("  gefahren ", b.pos.distance_to(p0))
		for i in 400: if b.v > .3 or b.halt <= 0: await warte(.25)
	await akt(); print("  raus ", lv.ride, " ", lv.sk.position, " Bus ", b.pos if b else "-"); lv.aussteigen(true) if lv.ride != "" else null
	# Taxi mitfahren
	var t: Verkehr.Auto = null
	for i in 200:
		await warte(.1)
		for x in lv.verkehr.autos:
			if x.typ == "Taxi" and not x.weg: t = x
		if t: break
	if t: t.v = 0; an(t.pos + Vector3(-t.f.z, 0, t.f.x) * 2.4, Vector3.RIGHT); await warte(.05, {}); print("Taxi Angebot ", lv.angebot.get("text", "-")); lv.tafel.taxi(t); await warte(.2); print("  Liste ", lv.tafel.li.z[5]); lv.tafel.li.z[5].ruf.call(); await warte(2.5); print("  angekommen ", lv.sk.position, " $", g.stand.geld)
	else: nein("kein Taxi")
	lv.tafel.zu(); g._kurier(); await warte(.3); for i in 6: if g.aktiv and g.ziele: an(g.ziele[0] + Vector3.UP * .2, Vector3.RIGHT); await warte(.4)
	print("Kurier fertig ", g.aktiv.is_empty())
func hoehe(x: float, z: float) -> float: var h := lv.sk.ray(Vector3(x, 250, z), Vector3(x, -12, z), 1); return snappedf(h.position.y, .01) if h else -99.0
func loecher() -> void:
	var n := 0
	for x in range(-448, 449):
		for z in range(-318, 319):
			var X := x + .37; var Z := z + .41
			if hoehe(X, Z) > -90: continue
			n += 1; var N := [hoehe(X + .3, Z), hoehe(X - .3, Z), hoehe(X, Z + .3), hoehe(X, Z - .3)]
			if N.min() < 1.0: print("Loch ", X, " ", Z, " ", N)
	print("Löcher ", n)
## Kommt man ohne Sprung von a nach b? Flutung im 0,5-m-Raster
func flut(n: String, a: Vector3, b: Vector3, weit := 45.0) -> void:
	var Q: Array[Vector3] = [boden(a).get("position", a)]; var da := {Vector3i(roundi(a.x * 2), roundi(Q[0].y), roundi(a.z * 2)): true}; var best := 1e9; var k := 0; var hoch := -99.0
	while k < Q.size() and k < 60000:
		var p := Q[k]; k += 1; best = minf(best, p.distance_to(b)); hoch = maxf(hoch, p.y)
		if best < 1.6: break
		for d: Vector3 in [Vector3(.5, 0, 0), Vector3(-.5, 0, 0), Vector3(0, 0, .5), Vector3(0, 0, -.5)]:
			var q := p + d; if absf(q.x - b.x) > weit or absf(q.z - b.z) > weit: continue
			var h := lv.sk.ray(q + Vector3.UP * .8, q - Vector3.UP * .8, 1); if h.is_empty() or h.normal.y < .7 or absf(h.position.y - p.y) > .42: continue
			var key := Vector3i(roundi(q.x * 2), roundi(h.position.y), roundi(q.z * 2)); if da.has(key): continue
			if lv.sk.ray(p + Vector3.UP * .9, h.position + Vector3.UP * .9, 1): continue
			da[key] = true; Q.append(h.position)
	print("Flut ", n, " erreicht ", best < 1.6, " Rest %.1f Höhe %.1f Punkte %d" % [best, hoch, k])
func _ready() -> void:
	var a := Array(OS.get_cmdline_user_args()); seed(3); m = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await m.set_world("stadt"); lv = m.level; g = lv.gesch; m.extra.erase("stadt"); await warte(.5); m.start(true); await warte(1.5); await still(); await warte(.3)
	if "pruef" in a: pruef()
	if "loch" in a: loecher()
	if "profil" in a:
		for x: float in [217.0, 219.0, 221.0, 247.0, 249.0, 251.0]:
			for y: float in [16.0, 11.8, 7.8, 3.8]:
				var o := []
				for i in 26:
					var h := lv.sk.ray(Vector3(x + .1, y, 248.3 + i), Vector3(x + .1, -1, 248.3 + i), 1)
					o.append("%4.1f" % h.position.y if h else " -- ")
				print("Bau x", x, " y", y, " ", " ".join(o))
	if "flut" in a:
		flut("Rohbau", Vector3(240.13, .5, 238.17), g.orte.rohbau); flut("Brücke", Vector3(440, .5, 240), Vector3(530, 11, 210), 110.0); flut("Anleger", Vector3(420, .5, -40), g.orte.anleger); flut("Heli", Vector3(420, .5, -190), g.orte.heli); flut("Kahn", Vector3(420.13, .5, -40.2), Vector3(470, -1, -57)); flut("Angeln", Vector3(420.13, .5, 28.2), g.orte.angeln, 90.0)
		for b: Array in lv.bahn.bf: var bp := lv.bahn.at(b[1]); print("  Station ", b[0], " ", bp)
		for q: Array in lv.welt.info.orte.ueingang: print("  Eingang ", q)
	if "wand" in a:
		var r := RandomNumberGenerator.new(); r.seed = 5; var C := {}
		for i in 60000:
			var p := Vector3(r.randf_range(-440, 440), 1.8, r.randf_range(-310, 310)); var f := lv.floor_of(p); if C.get(f, []).size() >= 5: continue
			var d: Vector3 = [Vector3.RIGHT, Vector3.LEFT, Vector3.FORWARD, Vector3.BACK][r.randi() % 4]; var t := Vector3(-d.z, 0, d.x); var ok := not lv.sk.ray(p + Vector3.UP * .01, p - Vector3.UP * 2.2, 1).is_empty() and not fest(p, 1.2); var h0 := lv.sk.ray(p, p + d * 5, 1); if not ok or h0.is_empty(): continue
			for o: Vector3 in [t * 2.6, t * -2.6, Vector3.UP * 1.2, Vector3.UP * -1.1, t * 1.3, t * -1.3, t * 1.3 + Vector3.UP * .6, t * -1.3 + Vector3.UP * .6]: var h := lv.sk.ray(p + o, p + o + d * 5.2, 1); if h.is_empty() or h.normal.dot(-d) < .99 or absf((h.position - h0.position).dot(d)) > .02: ok = false; break
			for L: Array in lv.welt.info.laeden: if Vector2(L[0] - h0.position.x, L[1] - h0.position.z).length() < 9.0: ok = false; break
			if ok: C.get_or_add(f, []).append([snapped(h0.position, Vector3.ONE * .01), -d])
		for f: String in C: print("Wände ", f, " ", C[f])
	if "busse" in a:
		for i in 60:
			await warte(3.0); var Z := []
			for x in lv.verkehr.autos: if x.typ == "Bus": Z.append("%s v%.1f h%.1f b%d s%.0f weg%s" % [snapped(x.pos, Vector3.ONE), x.v, x.halt, x.bus, x.s, x.weg])
			print("Bus ", i * 3, " ", Z)
	if "lot" in a:
		for q: Array in [[-167.7, 133.9], [428, -206], [427, -200], [240, 88], [308, 172], [306, 172], [303, 172], [-196, -48], [-196, -46], [-192, -48], [346, -44], [330, -54], [330, -56], [-336, 109], [-330, 100]]:
			var o := []; var y := 120.0
			for k in 8:
				var h := lv.sk.ray(Vector3(q[0], y, q[1]), Vector3(q[0], -12, q[1]), 1)
				if h.is_empty(): break
				o.append(snappedf(h.position.y, .01)); y = h.position.y - .02
			print("Lot ", q, " ", o)
		print("Türen ", g.orte.brettladen, g.orte.zuhause, g.orte.kleider)
		for w: Array in [[346.08, -44], [330, -54.08], [376, -29.92], [-262, 126.92]]:
			for d: Vector3 in [Vector3.RIGHT, Vector3.LEFT, Vector3.FORWARD, Vector3.BACK]: var h := lv.sk.ray(Vector3(w[0], 1.76, w[1]) + d * 4, Vector3(w[0], 1.76, w[1]) - d * 4, 1); print("  Wand ", w, " von ", d, " ", h.get("position", "-"), " ", h.get("normal", "-"))
	if "auf" in a: await auftraege()
	if "neben" in a: await nebenbei()
	if "wechsel" in a:
		g.stand.geld = 777; g.stand.fertig.neu = true; g.sichern(); m.to_title(); await warte(.5); await m.set_world("halle"); await warte(1.0); print("Depot da ", m.level.title(), " world ", RenderingServer.global_shader_parameter_get("world") if false else ""); m.start(true); await warte(2.0, {dir = Vector2(0, -1)}); await bild("depot"); print("Depot läuft ", m.mode, " ", m.sk.position, " flott ", m.sk.flott); m.to_title(); await m.set_world("stadt"); lv = m.level; g = lv.gesch; await warte(.5); m.start(true); await warte(1.0); print("Geld wieder ", g.stand.geld, " fertig ", g.stand.fertig)
	print("fertig, Fehler ", fehler); get_tree().quit()
