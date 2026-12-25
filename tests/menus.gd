extends Node
func _ready() -> void:
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m)
	for i in 4: await get_tree().process_frame
	for w: String in ["park", "mall", "hafen", "flug", "studio", "ski", "raum", "schloss", "kinder", "stadt"]:
		if w in OS.get_cmdline_user_args(): await m.set_world(w)
	for k: String in ["title", "ziele", "steuerung", "steuerung1", "album", "album2", "pause", "over", "welten", "optionen", "laden"]:
		if k == "steuerung1": m.hud.menu.tab = 2; m.hud.menu.t = 9.0
		elif k == "album2": m.hud.menu.tab = 2; m.hud.menu.t = 9.0
		elif k == "optionen": m.hud._open("optionen")
		elif k == "ziele": m.hud._open("ziele", ["Zurück"])
		elif k == "steuerung": m.hud._open("steuerung", ["Zurück"])
		elif k == "album":
			for i in 40: m.found["cash:%d" % i] = true
			for q: String in ["tape:0", "tape:4", "wheel:1", "can:3", "can:8", "secret:Vogelnest", "gap:Torsprung", "gap:Kanalsprung"]: m.found[q] = true
			m.hud._open("album", ["Zurück"])
		elif k == "welten": m.hud._open("welten", m.WORLDS.values() + ["Zurück"])
		elif k == "laden": m.hud.loading("Lädt …", .62)
		elif k == "pause": m.hud.show_pause()
		elif k == "over": m.combo.score = 63250; m.got = {s1 = true, crates = true}; m.mode = "over"; m.hud.show_over(); m.hud.fresh.assign(["Zerschlage 10 Holzkisten", "Highscore: 25.000 Punkte"])
		m.hud.menu.t = 5.0; m.hud.menu.over_n = 63250.0
		for i in 3: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/m_%s.jpg" % k, .9)
	get_tree().quit()
