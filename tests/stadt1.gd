extends Node
## Erster Lauf durch die Stadt: laden, starten, laufen, fahren, Bilder. -- <szene> …
var m: Node3D
var lv: Stadt
func bild(n: String) -> void:
	if DisplayServer.get_name() == "headless": return
	await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/shot_%s.jpg" % n, .9)
func warte(t: float, b := {}) -> void:
	var n := int(t * (60 if DisplayServer.get_name() == "headless" else 20)); b.x = 1
	for i in n: m.inp.bot = b; await get_tree().process_frame
func still() -> void: while lv.gesch.rede: lv.gesch.rede_t = 99.0; lv.gesch.weiter(); await get_tree().process_frame
func an(p: Vector3, d: Vector3, fuss := true) -> void:
	lv.zurueck.call_deferred() if false else null; if lv.wagen: lv.aussteigen(true)
	lv.schwimmt = false; lv.leiter = []; lv.traeger = {}
	lv.sk.spawn(p, d); lv.sk.vel = Vector3.ZERO; m.cam.snap(); if fuss: lv.absteigen()
func _ready() -> void:
	var a := Array(OS.get_cmdline_user_args()); seed(3); m = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; var t0 := Time.get_ticks_msec(); await m.set_world("stadt"); print("Stadt geladen ms ", Time.get_ticks_msec() - t0); lv = m.level; await warte(1.0); if "titel" in a: await bild("titel")
	m.start(true); await warte(1.5); if "start" in a: await bild("start")
	await still(); await warte(.5)
	for k: String in a:
		print("== ", k, " enabled ", m.inp.enabled, " rede ", lv.gesch.rede.size(), " auf ", lv.tafel.auf(), " bl ", lv.tafel.bl_z, " mode ", m.mode, " lebt ", lv.lebt, " st ", lv.sk.st, " p ", lv.sk.position)
		match k:
			"gehen": an(lv.gesch.orte.zuhause, Vector3(1, 0, 0)); await warte(1.0); await warte(1.2, {dir = Vector2(0, -1)}); await bild("gehen1"); await warte(1.0, {dir = Vector2(.3, -1), man = true}); await bild("gehen2")
			"mia": var q: Vector3 = lv.gesch.figuren.Mia.p; an(q + Vector3(-2.2, 0, .6), Vector3(1, 0, -.2)); await warte(.6); await bild("mia1"); await warte(.1, {akt = true}); await warte(1.5); await bild("mia2"); await still()
			"skate": an(Vector3(-300, .1, 150), Vector3(0, 0, -1), false); await warte(2.5); await bild("skate1"); await warte(.4, {jump = true}); await warte(.25, {}); await bild("skate2")
			"auto": an(Vector3(180, .2, 0), Vector3.FORWARD); await warte(1.5); var e: Fahrzeug = lv.verkehr.neu("Sport", Vector3(182.7, 0, 20), 0.0, Color(.8, .1, .08)); lv.einsteigen(e); await warte(3.0, {dir = Vector2(0, -1)}); await bild("auto1"); print("Auto ", e.p, " v ", e.v.length()); await warte(1.5, {dir = Vector2(1, -1)}); await bild("auto2"); print("Auto ", e.p, " v ", e.v.length()); lv.aussteigen(true)
			"heli": var e: Fahrzeug = lv.verkehr.eigene.filter(func(x: Fahrzeug) -> bool: return x.typ == "Heli")[0]; an(Vector3(434, .3, -196), Vector3.FORWARD); await warte(.5); await bild("heli0"); lv.einsteigen(e); await warte(3.0); await warte(5.0, {jump = true}); await warte(5.0, {dir = Vector2(0, -1), jump = true}); await bild("heli1"); print("Heli ", e.p); e.p = Vector3(438, .41, -206); e.v = Vector3.ZERO; await warte(.5); lv.aussteigen(true)
			"boot":
				if OS.has_environment("ST"): lv.stunde = float(OS.get_environment("ST"))
				var e: Fahrzeug = lv.verkehr.eigene[0]; an(Vector3(466, -.9, -57), Vector3.RIGHT); await warte(.4); await bild("boot0"); lv.einsteigen(e); await warte(3.0, {dir = Vector2(0, -1)}); await bild("boot1"); print("Boot ", e.p, e.v.length()); lv.aussteigen(true); await warte(1.5); await bild("boot2")
			"bahn":
				an(Vector3(-289.5, -5.1, 26), Vector3(-1, 0, 0)); await warte(2.0); await bild("bahn1"); var z: Dictionary = lv.bahn.zuege[0]; for i in 60: if z.bf == "" or z.tuer < 1: await warte(1.0)
				var w: Dictionary = lv.bahn.wagen[1]; var p: Vector3 = (w.t as Transform3D) * Vector3(2.4, .97, 0); an(p, -(w.t as Transform3D).basis.x); await warte(.5); await bild("bahn2"); m.cam.yaw = atan2(-(w.t as Transform3D).basis.x.x, -(w.t as Transform3D).basis.x.z); await warte(1.6, {dir = Vector2(0, -1)}); await bild("bahn3"); print("im Zug ", not lv.traeger.is_empty(), " ", z.bf); await warte(16.0); await bild("bahn4"); print("Zug v ", z.v); lv.traeger = {}
			"leiter": var L: Array = lv.welt.info.leiter[40]; var n := Vector3(L[2], 0, L[3]); an(Vector3(L[0], .2, L[1]) + n * 1.6, -n); m.cam.yaw = atan2(-n.x, -n.z); await warte(2.4, {dir = Vector2(0, -1)}); await bild("leiter1"); await warte(9.0, {dir = Vector2(0, -1)}); await bild("leiter2"); print("Leiter bis ", L[5], " jetzt ", lv.sk.position)
			"karte": lv.tafel.gross = true; await warte(.4); await bild("karte"); lv.tafel.gross = false
			"laden": lv.gesch.laden("brett"); await warte(.3); await bild("laden"); lv.tafel.zu()
			"nacht": lv.stunde = 21.5; an(Vector3(172, .2, 109), Vector3(0, 0, -1)); await warte(1.5); await bild("nacht1"); lv.stunde = 10.0
			"nacht2": lv.stunde = 22.0; for q: Array in [["a", Vector3(-240, .2, 57), Vector3(1, 0, 0)], ["b", Vector3(-20, .2, -132), Vector3(0, 0, -1)], ["c", Vector3(300, .2, 100), Vector3(0, 0, 1)], ["d", Vector3(-60, 25, 200), Vector3(.5, 0, -1)]]: an(q[1], q[2]); await warte(1.2); await bild("nacht_" + q[0])
			"abend": for q: Array in [[7.0, "a"], [18.3, "b"], [19.3, "c"]]: lv.stunde = q[0]; an(Vector3(-62, .2, 70), Vector3(0, 0, -1)); await warte(1.4); await bild("abend_" + q[1])
			"kleid": for i in [1, 4, 6]: an(Vector3(-62, .2, 70), Vector3(0, 0, -1)); lv.gesch.stand.an.kleid = i; lv.gesch._anziehen(); m.cam.yaw += PI * .85; await warte(.3); await bild("kleid%d" % i)
			"auftrag": lv.gesch.stand.fertig.clear(); lv.gesch.annehmen(Geschichte.AUF[0]); await warte(1.0); await bild("auf0"); await still(); await warte(.5); an(Vector3(-200, .2, 60), Vector3(1, 0, 0), false); await warte(1.2, {}); await bild("auf1"); lv.gesch.abbrechen(); lv.gesch.annehmen(Geschichte.AUF[12]); await still(); lv.gesch.schritt = 1; lv.gesch._schritt_fertig(); lv.einsteigen(lv.verkehr.eigene.filter(func(x: Fahrzeug) -> bool: return x.typ == "Heli")[0]); lv.wagen.p = Vector3(425, 38, -175); await warte(1.0, {jump = true}); await bild("auf2"); lv.aussteigen(true); lv.gesch.abbrechen(); lv.gesch.annehmen(Geschichte.AUF[1]); await still(); an(Vector3(-240, .2, 118), Vector3(-1, 0, 0)); await warte(.6); await bild("auf3"); lv.gesch.abbrechen()
			"neben": var ko: Array = lv.welt.info.orte.koerbe[0]; an(Vector3(ko[0], .3, ko[2] + 5), Vector3(0, 0, -1)); await warte(.2); lv.gesch._korb(Vector3(ko[0], ko[1], ko[2])); await warte(.4, {jump = true}); await bild("neb1"); await warte(1.5); an(lv.gesch.orte.angeln, Vector3.RIGHT); await warte(.2); lv.gesch._angeln(); await warte(.8); await bild("neb2"); lv.gesch.spiel = {}; var q: Dictionary = lv.gesch.tags[0]; an(q.p, -q.n); await warte(.2); lv.gesch._spray(q); await warte(2.4); await bild("neb3"); await warte(1.5); an(q.p + q.n * 3, -q.n); await warte(.5); await bild("neb4")
			"titelbild":
				m.hud.visible = false; lv.tafel.visible = false; lv.gesch.halt_zeit = true; lv.gesch.stand.an.kleid = 1; lv.gesch._anziehen()
				for q: Array in [["a", Vector3(250, .2, 178), Vector3(-.62, 0, -.78), 12.5], ["b", Vector3(180, .2, 160), Vector3(0, 0, -1), 12.5], ["c", Vector3(-60, .2, 50), Vector3(0, 0, -1), 15.0], ["d", Vector3(180, .2, 100), Vector3(0, 0, 1), 21.0]]:
					lv.stunde = q[3]; an(q[1], q[2], false); m.cam.yaw = atan2(q[2].x, q[2].z); await warte(1.6); await warte(.25, {jump = true}); await warte(.3, {}); await bild("tb_" + q[0])
				m.hud.visible = true; lv.tafel.visible = true
			"meile":
				lv.stunde = 21.0
				m.hud.visible = false; lv.tafel.visible = false; an(Vector3(180, .2, 128), Vector3(0, 0, 1), false); await warte(.5, {}); lv.sk.vel = Vector3(0, 4.6, 7); lv.sk.st = Skater.S.AIR; await warte(.25, {grab = true, dir = Vector2(1, 0)}); var ca := Camera3D.new(); add_child(ca); ca.fov = 68; ca.cull_mask = m.cam.cull_mask; lv.verkehr.visible = false; ca.look_at_from_position(lv.sk.position + Vector3(1.3, .1, -3.3), lv.sk.position + Vector3(-.9, 1.7, 6)); ca.current = true; await bild("ml_0"); ca.look_at_from_position(lv.sk.position + Vector3(2.6, -.4, 3.4), lv.sk.position + Vector3(-1, 1.4, -6)); await get_tree().process_frame; await bild("ml_1"); ca.queue_free(); lv.verkehr.visible = true; m.cam.current = true; m.hud.visible = true; lv.tafel.visible = true
				for q: Array in [["a", Vector3(180, .2, 100), Vector3(0, 0, 1)], ["b", Vector3(180, .2, 140), Vector3(0, 0, -1)], ["c", Vector3(130, .2, 120), Vector3(1, 0, 0)], ["d", Vector3(240, .2, 165), Vector3(-.62, 0, -.78)]]: an(q[1], q[2], false); m.cam.yaw = atan2(q[2].x, q[2].z); await warte(1.4); await bild("ml_" + q[0])
			"leistung":
				for q: Array in [["Markt", Vector3(-60, .2, 70)], ["Meile", Vector3(180, .2, 100)], ["Kiez", Vector3(-240, .2, 60)], ["Hafen", Vector3(420, .2, 0)]]:
					an(q[1], Vector3(0, 0, -1), false); await warte(3.0, {dir = Vector2(0, -1)}); var a1 := 0.0; var a2 := 0.0; var mx := 0.0
					for i in 40: await get_tree().process_frame; var x := Performance.get_monitor(Performance.TIME_PROCESS); a1 += x; mx = maxf(mx, x); a2 += Performance.get_monitor(Performance.TIME_PHYSICS_PROCESS)
					print("Last ", q[0], " Bild ms %.2f max %.2f Physik ms %.2f Aufrufe %d Dreiecke %d" % [a1 * 25, mx * 1000, a2 * 25, RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)])
			"messen":
				an(Vector3(-60, .2, 70), Vector3(0, 0, -1), true); await warte(4.0)
				for q: Array in [["Stadt P", lv, "_process"], ["Stadt Ph", lv, "_physics_process"], ["Verkehr Ph", lv.verkehr, "_physics_process"], ["Verkehr P", lv.verkehr, "_process"], ["Leute Ph", lv.leute, "_physics_process"], ["Leute P", lv.leute, "_process"], ["Bahn Ph", lv.bahn, "_physics_process"], ["Bahn P", lv.bahn, "_process"], ["Gesch Ph", lv.gesch, "_physics_process"], ["Tafel P", lv.tafel, "_process"], ["Hud P", m.hud, "_process"], ["Skater Ph", m.sk, "_physics_process"], ["Rig P", m.rig, "_process"], ["Cam P", m.cam, "_process"], ["Spiel P", m, "_process"], ["Spiel Ph", m, "_physics_process"]]:
					if not q[1].has_method(q[2]): continue
					var tz := Time.get_ticks_usec(); for i in 60: q[1].call(q[2], .008)
					print("Zeit ", q[0], " %.3f ms" % ((Time.get_ticks_usec() - tz) / 60000.0))
			"fuzz":
				var r := RandomNumberGenerator.new(); r.seed = int(OS.get_environment("SEED")) if OS.has_environment("SEED") else 1; var zuletzt := lv.sk.position; var steht := 0; var arten := {}
				for n in 420:
					if n % 14 == 0:
						var W := lv.gesch.orte.values(); var z: Vector3 = W[r.randi() % W.size()]; an(z + Vector3(r.randf_range(-6, 6), .3, r.randf_range(-6, 6)), Vector3(r.randf_range(-1, 1), 0, r.randf_range(-1, 1)).normalized(), r.randf() < .4); if lv.sk.ray(lv.sk.position + Vector3.UP, lv.sk.position - Vector3.UP * 3, 1).is_empty(): an(z + Vector3.UP * .3, Vector3.RIGHT)
						if OS.has_environment("AUTO"): lv.einsteigen(lv.verkehr.neu(["Sport", "Limousine", "Lieferwagen", "Gelaendewagen"][r.randi() % 4], Vector3([-300, -180, -60, 60, 180, 300][r.randi() % 6] + 3, 0, r.randi_range(-4, 4) * 60 + 30), 0.0, Color.RED)) if r.randf() < .75 else lv.einsteigen(lv.verkehr.eigene[r.randi() % 3])
						steht = 0; zuletzt = lv.sk.position
					var b: Dictionary = {dir = Vector2(r.randf_range(-1, 1) if r.randf() < .5 else 0.0, -1.0 if r.randf() < .8 else 1.0)}
					for kn in ["jump", "grind", "flip", "grab", "man"]: b[kn] = r.randf() < .22
					b.akt = r.randf() < (.03 if OS.has_environment("AUTO") else .10); b.brett = r.randf() < .06; await warte(r.randf_range(.3, 1.4), b)
					if lv.gesch.rede: await still()
					if lv.tafel.auf(): lv.tafel.zu()
					var p: Vector3 = lv.ort(); var art: String = lv.ride if lv.ride else ("zug" if lv.traeger else ("schwimmt" if lv.schwimmt else ("leiter" if lv.leiter else str(lv.sk.st)))); arten[art] = arten.get(art, 0) + 1
					if not p.is_finite(): print("Stadt FUZZ NaN"); break
					if p.y < -9.5 or (p.y < -1.2 and p.y > -2.4 and not lv.unterirdisch(p) and absf(p.x) < 440 and absf(p.z) < 310): print("Stadt FUZZ tief ", p, " ", art)
					var innen := lv.sk.ray(p + Vector3.UP * .9, p + Vector3.UP * 200, 1); if innen and innen.normal.y > .5 and lv.ride == "": print("Stadt FUZZ im Haus ", p, " ", art, " ", innen.position.y)
					steht = steht + 1 if p.distance_to(zuletzt) < .15 else 0; zuletzt = p; if steht >= 8: print("Stadt FUZZ steht ", p, " ", art); steht = 0
				print("Stadt FUZZ Arten ", arten)
			"finger":
				m.hud.touch.on = true; an(lv.gesch.figuren.Mia.p + Vector3(1.4, .1, .4), Vector3(-1, 0, 0)); await warte(.6); await bild("fi1"); await warte(.1, {akt = true}); await warte(.8); await bild("fi2"); await still(); await warte(.4); lv.tafel.gross = true; await warte(.3); await bild("fi3"); lv.tafel.gross = false; lv.einsteigen(lv.verkehr.neu("Sport", Vector3(-236, 0, 57), PI / 2, Color(.8, .1, .1))); await warte(1.0, {dir = Vector2(0, -1)}); await bild("fi4"); lv.aussteigen(true); lv.gesch.laden("brett"); await warte(.3); await bild("fi5"); lv.tafel.zu(); an(Vector3(-200, .2, 60), Vector3(1, 0, 0), false); await warte(.8); await bild("fi6"); m.hud.touch.on = false; lv.gesch.abbrechen()
			"kopf":
				m.hud.visible = false; lv.tafel.visible = false; var kc := Camera3D.new(); add_child(kc); kc.fov = 38; kc.cull_mask = m.cam.cull_mask
				for n: String in lv.gesch.figuren: var nd: Node3D = lv.gesch.figuren[n].n; an(lv.gesch.figuren[n].p + Vector3(1.6, .1, 1.6), Vector3(0, 0, 1)); await warte(.3); var bl := -nd.global_basis.z; kc.look_at_from_position(nd.global_position + bl * 1.5 + Vector3(.35, 1.62, .2), nd.global_position + Vector3(0, 1.42, 0)); kc.current = true; await get_tree().process_frame; await bild("k_" + n.left(4).replace(" ", "_").replace("'", "")); m.cam.current = true
				kc.queue_free(); m.hud.visible = true; lv.tafel.visible = true
			"schwimm": an(Vector3(-446, .8, 0), Vector3(-1, 0, 0)); await warte(3.0, {dir = Vector2(0, -1)}); await warte(1.5, {dir = Vector2(0, -1)}); await bild("schwimm"); print("Schwimmt ", lv.schwimmt, lv.sk.position); m.cam.yaw += PI; await warte(8.0, {dir = Vector2(0, -1)}); print("wieder oben? ", lv.schwimmt, lv.sk.position)
	print("fertig"); get_tree().quit()
