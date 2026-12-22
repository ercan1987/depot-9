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
const CREAM := Color(.95, .91, .80)
const ORANGE := Color(1.0, .55, .16)
const INK := Color(.07, .06, .055)

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS; view = Control.new(); view.set_anchors_preset(Control.PRESET_FULL_RECT); view.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(view); view.draw.connect(_draw_hud)
	touch = TouchPad.new(); touch.hud = self; add_child(touch); menu = Control.new(); menu.set_anchors_preset(Control.PRESET_FULL_RECT); add_child(menu); menu.draw.connect(_draw_menu); menu.gui_input.connect(_menu_input)

func _process(dt: float) -> void:
	bank_t = maxf(0, bank_t - dt); lost_t = maxf(0, lost_t - dt); pop_t = maxf(0, pop_t - dt * 5.0); letter_t = maxf(0, letter_t - dt); shown = lerpf(shown, game.combo.score, 1.0 - exp(-dt * 9.0))
	for m in msgs: m.t -= dt
	msgs = msgs.filter(func(m: Dictionary) -> bool: return m.t > 0); view.queue_redraw(); view.visible = game.mode in ["run", "free", "pause"]; touch.visible = touch.on and game.mode in ["run", "free"]
	if menu.visible: menu.queue_redraw()

func msg(t: String, c := CREAM) -> void:
	msgs.append({s = t, c = c, t = 2.0})
	if msgs.size() > 4: msgs.pop_front()
func gap(n: String, p: int) -> void: msg("%s  +%d" % [n.to_upper(), p], Color(.6, .9, 1))
func goal(t: String) -> void: msgs.append({s = "ZIEL ERREICHT: " + t, c = ORANGE, t = 3.6})
func special(n: String) -> void: msg(n.to_upper() + "!", Color(1, .85, .25))
func banked(p: int, w := "") -> void: bank_t = 1.9 if w else 1.5; bank_p = p; bank_w = w
func pop() -> void: pop_t = 1.0
func lost() -> void: lost_t = 1.4
func bail() -> void: msg(["ABGANG!", "AUTSCH!", "HINGELEGT!", "DAS TAT WEH!"].pick_random(), Color(1, .35, .25))
func letter() -> void: letter_t = 2.5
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
	# Buchstaben
	var x := W - 28 - 5 * 26 - (64 if small else 0)
	for l: String in ["D", "E", "P", "O", "T"]: _txt(view, fa, Vector2(x, 56), l, 34, ORANGE if game.letters.has(l) else Color(CREAM, .28), 0, 7); x += 26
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
	var y := H * .20
	for m in msgs: _txt(view, fa, Vector2(W / 2, y), m.s, 28, Color(m.c, clampf(m.t * 2.5, 0, 1)), 1, 8); y += 38

func _balance(c: Vector2, b: float, vert: bool) -> void:
	var a0 := -PI * .5; var sp := .62; var r := 118.0; var o := c + (Vector2(-r, 0) if vert else Vector2(0, r * .55))
	if vert: a0 = 0
	view.draw_arc(o, r, a0 - sp, a0 + sp, 28, Color(INK, .75), 13, true); view.draw_arc(o, r, a0 - sp, a0 + sp, 28, Color(CREAM, .85), 5, true); view.draw_arc(o, r, a0 - sp * .3, a0 + sp * .3, 12, Color(.5, .9, .45), 5, true)
	var a := a0 + sp * clampf(b, -1, 1); var d := Vector2(cos(a), sin(a)); var col := ORANGE if absf(b) < .65 else Color(1, .25, .2); view.draw_line(o + d * (r - 15), o + d * (r + 15), INK, 9, true); view.draw_line(o + d * (r - 13), o + d * (r + 13), col, 5, true)

# ================================================================ Menüs
func _open(p: String, o: Array) -> void: page = p; opts = o; sel = 0; menu.visible = true
func show_title() -> void: _open("title", ["2-Minuten-Run", "Freies Skaten", "Ziele", "Steuerung", "Musik: an" if Sfx.music_on else "Musik: aus"])
func show_pause() -> void: _open("pause", ["Weiter", "Neu starten", "Ziele", "Steuerung", "Musik: an" if Sfx.music_on else "Musik: aus", "Hauptmenü"])
func show_over() -> void: _open("over", ["Nochmal", "Hauptmenü"])

func _choose(i: int) -> void:
	if page in ["ziele", "steuerung"]:
		Sfx.play("ui")
		if game.mode == "pause": show_pause()
		else: show_title()
		return
	if i < 0 or i >= opts.size(): return
	Sfx.play("ui"); var o: String = opts[i]
	match o:
		"2-Minuten-Run": game.start(false)
		"Freies Skaten": game.start(true)
		"Nochmal": game.start(false)
		"Neu starten": game.start(game.prev_mode == "free")
		"Weiter": game.pause(false)
		"Hauptmenü": game.to_title()
		"Ziele": _open("ziele", ["Zurück"])
		"Steuerung": _open("steuerung", ["Zurück"])
		_:
			if o.begins_with("Musik"): opts[i] = "Musik: an" if Sfx.toggle_music() else "Musik: aus"

func _opt_rect(i: int) -> Rect2:
	var H := menu.size.y; var n := opts.size(); var x := 70.0; var y0 := H - 60 - n * 54.0
	if page in ["ziele", "steuerung"]: y0 = H - 96
	return Rect2(x, y0 + i * 54, 380, 50)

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
	if d: sel = posmod(sel + d, opts.size()); Sfx.play("ui", -6)
	if ok: _choose(sel)
	elif esc:
		if game.mode == "pause" and page == "pause": game.pause(false)
		elif page in ["ziele", "steuerung"]: _choose(0)

func _draw_menu() -> void:
	var W := menu.size.x; var H := menu.size.y
	if page == "title":
		var a := Color(.04, .035, .03, .86); var b := Color(a, 0); menu.draw_polygon(PackedVector2Array([Vector2.ZERO, Vector2(W * .68, 0), Vector2(W * .5, H), Vector2(0, H)]), PackedColorArray([a, b, b, a]))
		_txt(menu, fa, Vector2(66, 172), "DEPOT 9", 148, CREAM, 0, 0); menu.draw_rect(Rect2(72, 192, 372, 9), ORANGE); _txt(menu, fb, Vector2(72, 236), "Skaten in der alten Lokhalle", 27, CREAM)
		if game.best_score > 0: _txt(menu, fs, Vector2(72, 270), "Bestleistung %s · beste Combo %s · Ziele %d/10" % [_num(game.best_score), _num(game.best_combo), game.got.size()], 21, Color(CREAM, .8))
	else: menu.draw_rect(Rect2(0, 0, W, H), Color(.04, .035, .03, .74))
	if page == "pause": _txt(menu, fa, Vector2(66, 130), "PAUSE", 92, CREAM)
	if page == "over":
		_txt(menu, fa, Vector2(66, 128), "SCHICHTENDE", 88, CREAM); _txt(menu, fa, Vector2(70, 222), _num(game.combo.score), 76, ORANGE); var st: Dictionary = game.sk.stats
		_txt(menu, fs, Vector2(72, 266), "Beste Combo %s · %d Tricks · %d m gegrindet · %s s längster Sprung · %d Stürze" % [_num(game.combo_top), st.tricks, int(st.grind_len), ("%.1f" % st.max_air).replace(".", ","), st.bails], 22, CREAM); _goals(Vector2(W * .52 if W > 1000 else 480, 330), 26)
	if page == "ziele": _txt(menu, fa, Vector2(66, 112), "ZIELE", 76, CREAM); _goals(Vector2(72, 168), 40)
	if page == "steuerung":
		_txt(menu, fa, Vector2(66, 112), "STEUERUNG", 76, CREAM); var y := 158.0
		for r: Array in [["Lenken / in der Luft drehen", "Pfeiltasten oder WASD (zusätzlich Q / E)", "Stick · LB / RB"], ["Ollie", "Leertaste antippen oder halten und loslassen", "A"], ["Fliptrick", "J + Richtung – springt am Boden von selbst ab", "X"], ["Grab", "L + Richtung halten – auch vor der Kante drückbar", "B"], ["Grind, Lip-Trick, Wallride", "K halten – springt von selbst auf die Kante", "Y"], ["Manual / Nose Manual", "Shift oder O  ·  auch hoch-runter / runter-hoch", "RT"], ["Halfpipe", "zur Wand rollen, Schwung kommt von selbst · Trick drücken", "gleich"], ["Combo weiterführen", "nach der Landung Manual oder Revert (Q / E), solange der Balken läuft", "RT · LB / RB"], ["Aufs Deck statt zurück in die Rampe", "am Coping hoch halten", "Stick"], ["Special (Leiste voll)", "rechts, runter + L  ·  links, rechts + J  ·  hoch, runter + L", "gleich"], ["Pause · Neustart · Musik · Kamera", "Esc · R · M · C", "Start"]]:
			_txt(menu, fb, Vector2(72, y), r[0], 22, ORANGE); _txt(menu, fs, Vector2(430, y), r[1], 22, CREAM); _txt(menu, fs, Vector2(W - 60, y), r[2], 20, Color(CREAM, .7), 2); y += minf(38, (H - 270) / 11.0)
	for i in opts.size():
		var r := _opt_rect(i); var on := i == sel
		if on: menu.draw_colored_polygon(PackedVector2Array([r.position + Vector2(-12, 0), r.position + Vector2(r.size.x, 0), r.position + Vector2(r.size.x - 16, r.size.y), r.position + Vector2(-12, r.size.y)]), ORANGE)
		_txt(menu, fa, r.position + Vector2(4, 38), opts[i], 32, INK if on else CREAM)

func _goals(p: Vector2, dy: float) -> void:
	for g: Dictionary in game.goals:
		var ok: bool = game.got.has(g.id); var c := Vector2(p.x + 9, p.y - 8)
		if ok: menu.draw_circle(c, 9, ORANGE); menu.draw_polyline(PackedVector2Array([c + Vector2(-4, 0), c + Vector2(-1, 4), c + Vector2(5, -4)]), INK, 2.5, true)
		else: menu.draw_arc(c, 8, 0, TAU, 20, Color(CREAM, .6), 2, true)
		_txt(menu, fs, p + Vector2(30, 0), g.text, 23 if dy > 30 else 20, CREAM if ok else Color(CREAM, .82)); p.y += dy
