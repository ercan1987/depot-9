extends Node
## Bilder der Spielanzeige in verschiedenen Lagen
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m)
	for i in 4: await get_tree().process_frame
	var a := OS.get_cmdline_user_args(); var h: Hud = m.hud
	for w: String in ["park", "mall", "hafen", "flug", "studio", "ski", "raum", "schloss", "kinder"]:
		if w in a: await m.set_world(w)
	if "touch" in a: h.touch.on = true
	m.best_score = 30000; m.start(false); m.inp.bot = {x = 1}; m.combo.score = 23480
	for k: String in ["start", "combo", "bank", "balance", "ziel", "knapp"]:
		m.sk.spawn(Vector3(5, .05, -7), Vector3.RIGHT) if "touch" in a or a.is_empty() else null
		match k:
			"combo":
				for q: Array in [["Kickflip", 100, false], ["360 Heelflip", 300, false], ["50-50", 180, false], ["Torsprung", 1000, true], ["Manual", 100, false], ["Melon", 200, false], ["Nosegrind", 260, false], ["Kickflip", 100, false], ["Über die Funbox", 400, true], ["Tailslide", 200, false]]: m.combo.add(q[0], q[1], q[2])
				m.sk.grace = 1.5; h.grace_max = 1.9; m.combo.special = .6; m.letters = {D = true, P = true}; h.gap("Über die Funbox", 400); h.msg("1.350 € · 27/85", Color(.7, 1, .6)); m.sk.boost.Turbo = 9.0; m.sk.boost.X2 = 15.0; m.sk.boost.Jump = 4.0; m.sk.boost.Balance = 12.0
			"bank": m.combo.special = 1.0; m.combo.items.clear(); m.sk.grace = -1; h.msgs.clear(); h.banked(14200, "BRUTAL"); h.goals_t = 0; h.floor_name("GALERIE"); h.song("Kurbelwelle")
			"balance": h.bank_t = 0; m.sk.trick = {}; m.sk._start_grind(m.level.rails[0], 1.0); m.sk.bal = .5
			"ziel": m.sk.st = Skater.S.GROUND; m.done("crates"); h.goal("Zerschlage 10 Holzkisten"); h.goals_t = 5
			"knapp": h.banner.clear(); m.time = 8.4; h.tip_i = 1; h.tip_t = .5; h.goals_t = 0
		for i in (30 if k == "start" else 9): await get_tree().process_frame
		if k == "start": h.tip_t = 2.0; h.tip_i = 0; await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/h_%s.jpg" % k, .92)
	get_tree().quit()
