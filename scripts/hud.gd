class_name Hud
extends CanvasLayer
## Anzeige und Menüs (komplett per Code gezeichnet)

var game: Node3D
var fa: Font = load("res://assets/fonts/Anton.ttf")
var fb: Font = load("res://assets/fonts/BarlowB.ttf")
var fs: Font = load("res://assets/fonts/BarlowSB.ttf")
var view: Control
var menu: Control
var msgs: Array[Dictionary] = []
var bank_t := 0.0
var bank_p := 0
var bank_w := ""
var pop_t := 0.0
var grace_max := .4
var lost_t := 0.0
var lost_s := ""
var shown := 0.0
var sel := 0
var opts: Array = []
var page := ""
var touch: TouchPad
var letter_t := 0.0
var fl_t := 0.0
var fl_s := ""
var sg_t := 0.0
var sg_s := ""
const CREAM := Color(.95, .91, .80)
const ORANGE := Color(1.0, .55, .16)
const INK := Color(.07, .06, .055)

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS; view = Control.new(); view.set_anchors_preset(Control.PRESET_FULL_RECT); view.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(view); view.draw.connect(_draw_hud)
	touch = TouchPad.new(); touch.hud = self; add_child(touch); menu = Control.new(); menu.set_anchors_preset(Control.PRESET_FULL_RECT); add_child(menu); menu.draw.connect(_draw_menu); menu.gui_input.connect(_menu_input)

func _process(dt: float) -> void:
	bank_t = maxf(0, bank_t - dt); lost_t = maxf(0, lost_t - dt); pop_t = maxf(0, pop_t - dt * 5.0); letter_t = maxf(0, letter_t - dt); fl_t = maxf(0, fl_t - dt); sg_t = maxf(0, sg_t - dt); shown = lerpf(shown, game.combo.score, 1.0 - exp(-dt * 9.0))
	for m in msgs: m.t -= dt
	msgs = msgs.filter(func(m: Dictionary) -> bool: return m.t > 0); view.queue_redraw(); view.visible = game.mode in ["run", "free", "pause"]; touch.visible = touch.on and game.mode in ["run", "free"]
	if menu.visible: menu.queue_redraw()
	ph_t = maxf(0, ph_t - dt)

func msg(t: String, c := CREAM) -> void:
	if t.contains(" € · ") and msgs and String(msgs[-1].s).contains(" € · "): msgs.pop_back()   # Geldbündel zählen in einer Zeile hoch
	msgs.append({s = t, c = c, t = 2.0})
	if msgs.size() > 4: msgs.pop_front()
func gap(n: String, p: int) -> void: msg("%s  +%d" % [n.to_upper(), p], Color(.6, .9, 1))
var ph_t := 0.0
var ph_tex: Texture2D
var ld_s := ""
var ld_k := 0.0
## Onride-Foto als Sofortbild einblenden
func photo(t: Texture2D) -> void: ph_t = 5.0; ph_tex = t
func loading(s: String, k: float) -> void:
	ld_s = s; ld_k = k
	if s != "": page = "laden"; opts = []; menu.visible = true
	menu.queue_redraw()
func goal(t: String) -> void: msgs.append({s = "ZIEL ERREICHT: " + t, c = ORANGE, t = 3.6})
func special(n: String) -> void: msg(n.to_upper() + "!", Color(1, .85, .25))
func banked(p: int, w := "") -> void: bank_t = 1.9 if w else 1.5; bank_p = p; bank_w = w
func pop() -> void: pop_t = 1.0
func lost() -> void: lost_t = 1.4
func bail() -> void: msg(["ABGANG!", "AUTSCH!", "HINGELEGT!", "DAS TAT WEH!"].pick_random(), Color(1, .35, .25))
func letter() -> void: letter_t = 2.5
func song(s: String) -> void: sg_t = 4.0; sg_s = s
func floor_name(s: String) -> void: fl_t = 2.4; fl_s = s
func start_run() -> void: msgs.clear(); shown = 0; hide_menu(); bank_t = 0; lost_t = 0
func hide_menu() -> void: menu.visible = false; page = ""

func _num(n: int) -> String:
	var s := str(n); var o := ""
	for i in s.length():
		o += s[i]
		if (s.length() - i - 1) % 3 == 0 and i < s.length() - 1: o += "."
	return o

func _txt(c: Control, f: Font, p: Vector2, s: String, sz: int, col: Color, al := 0, out := 0) -> void:
	var w := f.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, sz).x; p.x -= w * al * .5
	if out: c.draw_string_outline(f, p, s, HORIZONTAL_ALIGNMENT_LEFT, -1, sz, out, Color(INK, col.a * .85))
	c.draw_string(f, p, s, HORIZONTAL_ALIGNMENT_LEFT, -1, sz, col)

func _draw_hud() -> void:
	var W := view.size.x; var H := view.size.y; var co: Combo = game.combo; var sk: Skater = game.sk; var small := touch.on
	# Punkte + Special
	_txt(view, fa, Vector2(28, 62), _num(int(round(shown))), 46, CREAM, 0, 10)
	view.draw_rect(Rect2(28, 76, 210, 12), Color(INK, .7)); var full := co.special >= .999; var pul := .75 + .25 * sin(Time.get_ticks_msec() * .012)
	view.draw_rect(Rect2(30, 78, 206 * co.special, 8), Color(1, .84, .2) * pul if full else ORANGE)
	if full: _txt(view, fa, Vector2(246, 90), "SPECIAL", 20, Color(1, .84, .2, pul), 0, 6)
	# Zeit
	if game.mode == "free" or (game.mode == "pause" and game.prev_mode == "free"): _txt(view, fa, Vector2(W / 2, 48), "FREI", 32, CREAM, 1, 8)
	else:
		var t := int(ceil(game.time)); _txt(view, fa, Vector2(W / 2, 58), "%d:%02d" % [t / 60, t % 60], 46, CREAM if t > 10 else Color(1, .35, .25), 1, 10)
	var hl: String = game.level.hud_line()
	if hl != "": _txt(view, fb, Vector2(W / 2, 92), hl, 24, Color(.55, 1, .75), 1, 8)
	# Buchstaben
	var wd: String = game.level.word(); var x := W - 28 - wd.length() * 26 - (64 if small else 0)
	for l: String in wd.split(""): _txt(view, fa, Vector2(x, 56), l, 34, ORANGE if game.letters.has(l) else Color(CREAM, .28), 0, 7); x += 26
	if sg_t > 0: var sk2 := clampf(sg_t * 2.0, 0, 1) * clampf((4.0 - sg_t) * 3.0, 0, 1); _song_line(Vector2(W - 28 + (1.0 - sk2) * 60, H - (300 if small else 26)), sk2)
	# Ebene und laufende Boni
	if fl_t > 0:
		var fk := clampf(fl_t * 2.0, 0, 1) * clampf((2.4 - fl_t) * 5.0, 0, 1); _txt(view, fa, Vector2(28 - (1.0 - fk) * 40, H * .5), fl_s, 58, Color(CREAM, fk), 0, 10); view.draw_rect(Rect2(30, H * .5 + 12, 150 * fk, 6), Color(ORANGE, fk))
	var bx := 30.0
	for k: String in sk.boost:
		if sk.boost[k] > 0:
			var bc: Color = Level.RIM[k]; bc.a = 1.0; var fr: float = sk.boost[k] / game.POWER[k][1]; view.draw_rect(Rect2(bx - 2, 104, 128, 30), Color(INK, .72)); view.draw_rect(Rect2(bx, 126, 124 * fr, 6), bc); _txt(view, fa, Vector2(bx + 6, 123), {X2 = "X2", Turbo = "TURBO", Jump = "MOND", Balance = "BALANCE"}[k], 18, bc.lerp(Color.WHITE, .5)); bx += 136
	# Trickzeile
	var by := H - (150 if small else 74)
	if co.active():
		var s := co.text(); var sz := 26
		while fb.get_string_size(s, 0, -1, sz).x > W * .8:
			var i := s.find(" + ", 4 if s.begins_with("… + ") else 0)
			if i < 0: break
			s = "… + " + s.substr(i + 3)
		_txt(view, fa, Vector2(W / 2, by), "%s × %d" % [_num(co.base()), co.mult()], int(40 + 14 * pop_t * pop_t), Color(1, .84, .3).lerp(Color.WHITE, pop_t * .8), 1, 9); _txt(view, fb, Vector2(W / 2, by + 34), s, sz, CREAM, 1, 7)
		if sk.grace > 0:   # Zeitfenster, in dem die Combo am Boden weiterlebt
			grace_max = maxf(grace_max, sk.grace); var gw := 200.0 * clampf(sk.grace / grace_max, 0, 1); view.draw_rect(Rect2(W / 2 - 103, by + 45, 206, 10), Color(INK, .75)); view.draw_rect(Rect2(W / 2 - gw / 2, by + 47, gw, 6), Color(.6, .95, .5))
		else: grace_max = .4
	elif bank_t > 0:
		var k := clampf(bank_t / .4, 0, 1); var e := clampf(((1.9 if bank_w else 1.5) - bank_t) * 5.0, 0, 1); var ov := 1.0 + .45 * sin(e * PI) * (1.0 - e * .4); _txt(view, fa, Vector2(W / 2, by), "+" + _num(bank_p), int(42 * ov), Color(.65, 1, .55, k), 1, 9)
		if bank_w: _txt(view, fa, Vector2(W / 2, by - 52), bank_w + "!", int((40 + mini(bank_p / 1500, 22)) * (.55 + .45 * e) * ov), Color(1, .80, .28, k), 1, 10)
	# Balance
	if sk.st in [Skater.S.GRIND, Skater.S.LIP]: _balance(Vector2(W / 2, H * .5 - 40), sk.bal, false)
	elif sk.manual: _balance(Vector2(W / 2 + 150, H * .52), sk.bal * sk.manual, true)
	if ph_t > 0 and ph_tex: _photo(W, H)
	var y := H * .20
	for m in msgs: _txt(view, fa, Vector2(W / 2, y), m.s, 28, Color(m.c, clampf(m.t * 2.5, 0, 1)), 1, 8); y += 38

func _photo(W: float, H: float) -> void:
	var k := smoothstep(0, 1, clampf((5.0 - ph_t) * 2.6, 0, 1)) * smoothstep(0, 1, clampf(ph_t * 2.2, 0, 1)); var fl := clampf(1.0 - (5.0 - ph_t) * 4.0, 0, 1)
	if fl > 0: view.draw_rect(Rect2(0, 0, W, H), Color(1, 1, 1, fl * .7))
	view.draw_set_transform(Vector2(W - 176 + (1.0 - k) * 360, H * .40), .07, Vector2.ONE); view.draw_rect(Rect2(-142, -106, 284, 236), Color(.96, .94, .88)); view.draw_texture_rect(ph_tex, Rect2(-130, -94, 260, 174), false); _txt(view, fb, Vector2(0, 112), "Donnerpfeil · Erinnerungsfoto", 19, INK, 1); view.draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)

func _song_line(p: Vector2, k: float) -> void:
	var c := Color(CREAM, k * .95); _txt(view, fb, p, sg_s, 22, c, 2, 7); var x := p.x - fb.get_string_size(sg_s, 0, -1, 22).x - 18; view.draw_circle(Vector2(x, p.y - 3), 4.5, c); view.draw_line(Vector2(x + 4, p.y - 3), Vector2(x + 4, p.y - 18), c, 2.0, true); view.draw_line(Vector2(x + 4, p.y - 18), Vector2(x + 10, p.y - 13), c, 2.5, true)

func _balance(c: Vector2, b: float, vert: bool) -> void:
	var a0 := -PI * .5; var sp := .62; var r := 118.0; var o := c + (Vector2(-r, 0) if vert else Vector2(0, r * .55))
	if vert: a0 = 0
	view.draw_arc(o, r, a0 - sp, a0 + sp, 28, Color(INK, .75), 13, true); view.draw_arc(o, r, a0 - sp, a0 + sp, 28, Color(CREAM, .85), 5, true); view.draw_arc(o, r, a0 - sp * .3, a0 + sp * .3, 12, Color(.5, .9, .45), 5, true)
	var a := a0 + sp * clampf(b, -1, 1); var d := Vector2(cos(a), sin(a)); var col := ORANGE if absf(b) < .65 else Color(1, .25, .2); view.draw_line(o + d * (r - 15), o + d * (r + 15), INK, 9, true); view.draw_line(o + d * (r - 13), o + d * (r + 13), col, 5, true)

# ================================================================ Menüs
func _open(p: String, o: Array) -> void: page = p; opts = o; sel = 0; menu.visible = true
func show_title() -> void: _open("title", ["3-Minuten-Run", "Freies Skaten", "Level: " + game.level.title(), "Ziele", "Album", "Steuerung", "Musik: " + Sfx.pct(Sfx.music_vol), "Effekte: " + Sfx.pct(Sfx.sfx_vol)])
func show_pause() -> void: _open("pause", ["Weiter", "Neu starten", "Ziele", "Album", "Steuerung", "Musik: " + Sfx.pct(Sfx.music_vol), "Effekte: " + Sfx.pct(Sfx.sfx_vol), "Hauptmenü"])
func show_over() -> void: _open("over", ["Nochmal", "Hauptmenü"])

func _choose(i: int) -> void:
	if page == "welten":
		Sfx.play("ui")
		if i < 0 or i >= game.WORLDS.size() or game.WORLDS.keys()[i] == game.world: show_title()
		else: game.set_world(game.WORLDS.keys()[i])
		return
	if page in ["ziele", "steuerung", "album"]:
		Sfx.play("ui")
		if game.mode == "pause": show_pause()
		else: show_title()
		return
	if i < 0 or i >= opts.size(): return
	Sfx.play("ui"); var o: String = opts[i]
	match o:
		"3-Minuten-Run": game.start(false)
		"Freies Skaten": game.start(true)
		"Nochmal": game.start(false)
		"Neu starten": game.start(game.prev_mode == "free")
		"Weiter": game.pause(false)
		"Hauptmenü": game.to_title()
		"Ziele": _open("ziele", ["Zurück"])
		"Steuerung": _open("steuerung", ["Zurück"])
		"Album": _open("album", ["Zurück"])
		_:
			if o.begins_with("Level"): _open("welten", game.WORLDS.values() + ["Zurück"]); sel = game.WORLDS.keys().find(game.world)
			elif o.begins_with("Musik"): Sfx.cycle("music_vol"); opts[i] = "Musik: " + Sfx.pct(Sfx.music_vol)
			elif o.begins_with("Effekte"): Sfx.cycle("sfx_vol"); opts[i] = "Effekte: " + Sfx.pct(Sfx.sfx_vol); Sfx.play("clean")

func _opt_rect(i: int) -> Rect2:
	var H := menu.size.y; var n := opts.size(); var x := 70.0; var st := 54.0 if n < 8 or page == "pause" else 47.0; var y0 := H - (60 if st > 50 else 44) - n * st
	if page in ["ziele", "steuerung", "album"]: y0 = H - 96
	return Rect2(x, y0 + i * st, 380, st - 4)

func _menu_input(e: InputEvent) -> void:
	if e is InputEventMouseMotion:
		for i in opts.size():
			if _opt_rect(i).has_point(e.position): sel = i
	elif e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
		for i in opts.size():
			if _opt_rect(i).has_point(e.position): _choose(i); return

func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventScreenTouch and e.pressed: touch.on = true
	var esc: bool = (e is InputEventKey and e.pressed and not e.echo and e.physical_keycode in [KEY_ESCAPE, KEY_P]) or (e is InputEventJoypadButton and e.pressed and e.button_index == JOY_BUTTON_START)
	if esc and not menu.visible: game.pause(true); return
	if e is InputEventKey and e.pressed and not e.echo and e.physical_keycode == KEY_M: Sfx.toggle_music()
	if e is InputEventKey and e.pressed and not e.echo and e.physical_keycode == KEY_N and Sfx.music_on: Sfx.next_track()
	if e is InputEventKey and e.pressed and not e.echo and e.physical_keycode == KEY_C and game.mode in ["run", "free"]: game.cam.pipe_on = not game.cam.pipe_on; msg("Halfpipe-Kamera: " + ("Seite" if game.cam.pipe_on else "Verfolger"))
	if e is InputEventKey and e.pressed and not e.echo and e.physical_keycode == KEY_R and game.mode in ["run", "free"]: game.start(game.mode == "free"); return
	if not menu.visible: return
	var d := 0; var ok := false
	if e is InputEventKey and e.pressed:
		if e.physical_keycode in [KEY_DOWN, KEY_S]: d = 1
		elif e.physical_keycode in [KEY_UP, KEY_W]: d = -1
		elif e.physical_keycode in [KEY_ENTER, KEY_SPACE, KEY_KP_ENTER] and not e.echo: ok = true
	elif e is InputEventJoypadButton and e.pressed:
		if e.button_index == JOY_BUTTON_DPAD_DOWN: d = 1
		elif e.button_index == JOY_BUTTON_DPAD_UP: d = -1
		elif e.button_index == JOY_BUTTON_A: ok = true
	if d and opts: sel = posmod(sel + d, opts.size()); Sfx.play("ui", -6)
	if ok: _choose(sel)
	elif esc:
		if game.mode == "pause" and page == "pause": game.pause(false)
		elif page in ["ziele", "steuerung", "album"]: _choose(0)
		elif page == "welten": show_title()

func _draw_menu() -> void:
	var W := menu.size.x; var H := menu.size.y
	if page == "title":
		var a := Color(.04, .035, .03, .86); var b := Color(a, 0); menu.draw_polygon(PackedVector2Array([Vector2.ZERO, Vector2(W * .68, 0), Vector2(W * .5, H), Vector2(0, H)]), PackedColorArray([a, b, b, a]))
		_txt(menu, fa, Vector2(66, 172), "DEPOT 9", 148, CREAM, 0, 0); menu.draw_rect(Rect2(72, 192, 372, 9), ORANGE); _txt(menu, fb, Vector2(72, 236), game.level.subtitle(), 27, CREAM)
		if game.best_score > 0: _txt(menu, fs, Vector2(72, 270), "Bestleistung %s · beste Combo %s · Ziele %d/%d · Album %d %%" % [_num(game.best_score), _num(game.best_combo), game.got.size(), game.goals.size(), _album_pct()], 21, Color(CREAM, .8))
	else: menu.draw_rect(Rect2(0, 0, W, H), Color(.04, .035, .03, .74))
	if page == "pause": _txt(menu, fa, Vector2(66, 130), "PAUSE", 92, CREAM)
	if page == "laden":
		_txt(menu, fa, Vector2(W / 2, H * .46), ld_s, 64, CREAM, 1); menu.draw_rect(Rect2(W / 2 - 210, H * .52, 420, 16), Color(INK, .9)); menu.draw_rect(Rect2(W / 2 - 206, H * .52 + 4, 412 * clampf(ld_k, 0, 1), 8), ORANGE)
	if page == "welten":
		_txt(menu, fa, Vector2(66, 130), "LEVEL", 92, CREAM); var inf := {halle = "Fünf Ebenen vom Keller bis zum Dach, Kranbahnen, Halfpipe, Hof mit Pool", park = "Achterbahn zum Mitfahren und Grinden, Geisterbahn, Rutschen, Riesenrad, Tunnel", mall = "Mall bei Nacht: Einkaufswagen-Rennen, Rolltreppen, Bowling, Kino, Schaufenster", hafen = "Trockendock als Halfpipe, Frachter, Containerstapel, Krankatze und Hafenschlepper", flug = "Selbst fliegen mit Fallschirm, Gepäckzug, Kofferbahn mit Looping, Jumbo, Tower, Hangar"}; var ks: Array = game.WORLDS.keys()
		for q in ks.size():   # nur zum markierten Level steht der Text, so passt jede Anzahl
			if q != sel: continue
			var k: String = ks[q]; var w: Dictionary = game.worlds.get(k, {}); _txt(menu, fb, Vector2(72, 200), game.WORLDS[k], 34, ORANGE); _txt(menu, fs, Vector2(72, 242), inf[k], 25, CREAM); _txt(menu, fs, Vector2(72, 280), "Bestleistung %s · Ziele %d/18" % [_num(int(w.get("score", 0))), w.get("got", {}).size()] if w.get("score", 0) > 0 else "Noch nicht gefahren", 22, Color(CREAM, .7))
	if page == "over":
		_txt(menu, fa, Vector2(66, 128), game.level.over_word(), 88, CREAM); _txt(menu, fa, Vector2(70, 222), _num(game.combo.score), 76, ORANGE); var st: Dictionary = game.sk.stats
		_txt(menu, fs, Vector2(72, 266), "Beste Combo %s · %d Tricks · %d m gegrindet · %s s längster Sprung · %d Stürze" % [_num(game.combo_top), st.tricks, int(st.grind_len), ("%.1f" % st.max_air).replace(".", ","), st.bails], 22, CREAM); _goals(Vector2(W * .40 if W > 1000 else 440, 318), 25, W)
	if page == "ziele": _txt(menu, fa, Vector2(66, 112), "ZIELE", 76, CREAM); _goals(Vector2(72, 172), 44, W)
	if page == "album": _album(W, H)
	if page == "steuerung":
		_txt(menu, fa, Vector2(66, 112), "STEUERUNG", 76, CREAM); var y := 158.0
		for r: Array in [["Lenken / in der Luft drehen", "Pfeiltasten oder WASD (zusätzlich Q / E)", "Stick · LB / RB"], ["Ollie", "Leertaste antippen oder halten und loslassen", "A"], ["Fliptrick", "J + Richtung – springt am Boden von selbst ab", "X"], ["Grab", "L + Richtung halten – auch vor der Kante drückbar", "B"], ["Grind, Lip-Trick, Wallride", "K halten – springt von selbst auf die Kante", "Y"], ["Manual / Nose Manual", "Shift oder O  ·  auch hoch-runter / runter-hoch", "RT"], ["Aufzug, Lüfter, Trampolin, Karussell", "drauffahren – der Rest geht von allein", "gleich"], ["Wagen, Schlepper, Gepäckzug", "hineinrollen · hoch = Gas · runter = bremsen · L = Hupe · Leertaste = Absprung", "Stick · B · A"], ["Flugzeug", "hineinrollen · hoch = steigen · runter = landen · Leertaste = Absprung mit Schirm", "Stick · A"], ["Fallschirm", "ab 8 m Höhe in der Luft Leertaste · links / rechts lenken · runter = bremsen", "A · Stick"], ["Achterbahn, Krankatze", "an den vorderen Wagen / auf den Greifer rollen · Kran: Pfeile fahren, heben, senken", "Stick · B · A"], ["Combo weiterführen", "nach der Landung Manual oder Revert (Q / E), solange der Balken läuft", "RT · LB / RB"], ["Aufs Deck statt zurück in die Rampe", "am Coping hoch halten", "Stick"], ["Special (Leiste voll)", "rechts, runter + L  ·  links, rechts + J  ·  hoch, runter + L", "gleich"], ["Pause · Neustart · Musik · Titel · Kamera", "Esc · R · M · N · C", "Start"]]:
			_txt(menu, fb, Vector2(72, y), r[0], 22, ORANGE); _txt(menu, fs, Vector2(430, y), r[1], 22, CREAM); _txt(menu, fs, Vector2(W - 60, y), r[2], 20, Color(CREAM, .7), 2); y += minf(38, (H - 270) / 14.0)
	for i in opts.size():
		var r := _opt_rect(i); var on := i == sel
		if on: menu.draw_colored_polygon(PackedVector2Array([r.position + Vector2(-12, 0), r.position + Vector2(r.size.x, 0), r.position + Vector2(r.size.x - 16, r.size.y), r.position + Vector2(-12, r.size.y)]), ORANGE)
		_txt(menu, fa, r.position + Vector2(4, 38), opts[i], 32, INK if on else CREAM)

func _goals(p: Vector2, dy: float, W: float) -> void:
	var half := ceili(game.goals.size() / 2.0); var p0 := p; var cw := (W - p.x - 30) / 2.0; var fsz := clampi(int(cw / 23.0), 15, 23 if dy > 30 else 18)
	for i: int in game.goals.size():
		var g: Dictionary = game.goals[i]
		if i == half: p = p0 + Vector2(cw, 0)
		var ok: bool = game.got.has(g.id); var c := Vector2(p.x + 9, p.y - 8); var tx: String = g.text
		if g.has("kind") and not ok: tx += "  (%d/%d)" % [game.count_of(g.kind), game.total_of(g.kind)]
		if ok: menu.draw_circle(c, 9, ORANGE); menu.draw_polyline(PackedVector2Array([c + Vector2(-4, 0), c + Vector2(-1, 4), c + Vector2(5, -4)]), INK, 2.5, true)
		else: menu.draw_arc(c, 8, 0, TAU, 20, Color(CREAM, .6), 2, true)
		_txt(menu, fs, p + Vector2(28, 0), tx, fsz, CREAM if ok else Color(CREAM, .82)); p.y += dy

func _album_pct() -> int:
	var a := 0; var b := 0
	for k: Array in game.level.album(): a += game.count_of(k[0]); b += game.total_of(k[0])
	return int(100.0 * a / b)

## Sammelalbum: Stand je Art, wo noch etwas fehlt, Geheimorte und Gaps mit Namen
func _album(W: float, H: float) -> void:
	_txt(menu, fa, Vector2(66, 112), "ALBUM  %d %%" % _album_pct(), 76, CREAM); var fk: Array = game.level.floors().keys(); var fn: Array = game.level.short_floors(); var x0 := 72.0; var cx := x0 + 190; var cw := minf(92.0, (W * .56 - cx) / 6.0); var y := 168.0
	for i in 6: _txt(menu, fs, Vector2(cx + cw * i + cw * .5, y), fn[i], 17, Color(CREAM, .7), 1)
	y += 36
	for k: Array in game.level.album().slice(0, 4):
		_txt(menu, fb, Vector2(x0, y), k[1], 23, ORANGE)
		for i in 6:
			var n := 0; var m := 0
			for p in game.level.pickups:
				if p.kind == k[0] and game.level.floor_of(p.pos) == fk[i]: m += 1; n += int(game.found.has(k[0] + ":" + p.letter))
			_txt(menu, fb, Vector2(cx + cw * i + cw * .5, y), "–" if m == 0 else "%d/%d" % [n, m], 22, Color(CREAM, .3) if m == 0 else (Color(.6, .95, .5) if n == m else CREAM), 1)
		y += 40
	y += 14; _txt(menu, fb, Vector2(x0, y), "Geheimorte %d/%d" % [game.count_of("secret"), game.total_of("secret")], 23, ORANGE); y += 30; var j := 0
	for q: Dictionary in game.level.data.secrets: var ok: bool = game.found.has("secret:" + q.name); _txt(menu, fs, Vector2(x0 + (j % 2) * 250, y + (j / 2) * 27), q.name if ok else "? ? ?", 19, CREAM if ok else Color(CREAM, .4)); j += 1
	var gx := W * .60; var gy := 168.0; _txt(menu, fb, Vector2(gx, gy), "Gaps %d/%d" % [game.count_of("gap"), game.total_of("gap")], 23, ORANGE); gy += 32; var dy := minf(33.0, (H - 230) / 14.0); j = 0; var gw := (W - gx - 24) / 2.0
	for q: Dictionary in game.level.data.gaps: var ok: bool = game.found.has("gap:" + q.name); _txt(menu, fs, Vector2(gx + (j / 14) * gw, gy + (j % 14) * dy), q.name, clampi(int(gw / 13.0), 12, 17), Color(.6, .95, .5) if ok else Color(CREAM, .5)); j += 1
