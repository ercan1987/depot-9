class_name Hud
extends CanvasLayer
## Anzeige im Spiel: Punkte, Zeit, Combo, Ziele, Meldungen, Tipps. Die Menüs stehen in menu.gd

var game: Node3D
var view: Control
var menu: Menu
var touch: TouchPad
var page: String:
	get: return menu.page
var msgs: Array[Dictionary] = []
var banner: Array[Dictionary] = []      ## erreichte Ziele und Rekorde, eins nach dem anderen
var bank_t := 0.0
var bank_p := 0
var bank_w := ""
var pop_t := 0.0
var grace_max := .4
var lost_t := 0.0
var lost_p := 0
var shown := 0.0
var letter_t := 0.0
var fl_t := 0.0
var fl_s := ""
var sg_t := 0.0
var sg_s := ""
var ph_t := 0.0
var ph_tex: Texture2D
var goals_t := 0.0             ## so lange bleibt die Zielliste sichtbar
var goals_a := 0.0
var hold_tab := false
var fresh: Array[String] = []  ## in diesem Run erreichte Ziele
var old_best := 0
var rec_done := false
var pad := false               ## zuletzt mit Gamepad gespielt
var tip_i := 0
var tip_t := 0.0
var tip_ok := 0.0
const CREAM := Ui.CREAM
const ORANGE := Ui.ORANGE
const INK := Ui.INK

func _ready() -> void:
	Opt.read(); process_mode = Node.PROCESS_MODE_ALWAYS; view = Control.new(); view.set_anchors_preset(Control.PRESET_FULL_RECT); view.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(view); view.draw.connect(_draw_hud)
	touch = TouchPad.new(); touch.hud = self; add_child(touch); menu = Menu.new(); menu.hud = self; menu.game = game; add_child(menu)

func _process(dt: float) -> void:
	bank_t = maxf(0, bank_t - dt); lost_t = maxf(0, lost_t - dt); pop_t = maxf(0, pop_t - dt * 5.0); letter_t = maxf(0, letter_t - dt); fl_t = maxf(0, fl_t - dt); sg_t = maxf(0, sg_t - dt); ph_t = maxf(0, ph_t - dt); goals_t = maxf(0, goals_t - dt)
	shown = lerpf(shown, game.combo.score, 1.0 - exp(-dt * 9.0)); hold_tab = Input.is_physical_key_pressed(KEY_TAB) or Input.is_joy_button_pressed(0, JOY_BUTTON_BACK); goals_a = move_toward(goals_a, 0.0 if _wide() and not hold_tab else 1.0 if goals_t > 0 or hold_tab else 0.0, dt * 5.0)
	for m in msgs: m.t -= dt; m.a += dt
	msgs = msgs.filter(func(m: Dictionary) -> bool: return m.t > 0)
	if banner: banner[0].t -= dt; if banner[0].t <= 0: banner.pop_front()
	if game.mode in ["run", "free"]: _tips(dt); _record()
	view.queue_redraw(); view.visible = game.mode in ["run", "free"]; touch.visible = touch.on and game.mode in ["run", "free"]

func _record() -> void:
	if not rec_done and old_best > 5000 and game.mode == "run" and game.combo.score > old_best: rec_done = true; banner.append({s = "NEUER REKORD", u = "Bisher " + Ui.num(old_best), t = 3.0, c = Ui.GOLD}); Sfx.play("goal", -3)

# ================================================================ Meldungen aus dem Spiel
var rev_zeit := -9.0
func msg(t: String, c := CREAM) -> void:
	if t.contains(" € · ") and msgs and String(msgs[-1].s).contains(" € · "): msgs[-1].s = t; msgs[-1].t = 1.8; return   # Geldbündel zählen in einer Zeile hoch
	if msgs and msgs[-1].s == t: msgs[-1].t = 1.8; return
	msgs.append({s = t, c = c, t = maxf(2.2, t.length() * .055), a = 0.0})
	if msgs.size() > 3: msgs.pop_front()
func gap(n: String, p: int) -> void: msg("%s  +%s" % [n.to_upper(), Ui.num(p)], Ui.BLUE)
func photo(t: Texture2D) -> void: ph_t = 5.0; ph_tex = t   ## Onride-Foto als Sofortbild
func loading(s: String, k: float) -> void: menu.loading(s, k)
func goal(t: String) -> void: banner.append({s = "ZIEL ERREICHT", u = t, t = 3.4, c = ORANGE}); fresh.append(t); goals_t = maxf(goals_t, 4.5)
func special(n: String) -> void: msg(n.to_upper() + "!", Ui.GOLD)
func banked(p: int, w := "") -> void: bank_t = 1.9 if w else 1.5; bank_p = p; bank_w = w
func pop() -> void: pop_t = 1.0
func lost() -> void: lost_t = 1.4
func bail() -> void: msg(["ABGANG!", "AUTSCH!", "HINGELEGT!", "DAS TAT WEH!"].pick_random(), Ui.RED)
func letter() -> void: letter_t = 2.5
func song(s: String) -> void: sg_t = 4.0; sg_s = s
func floor_name(s: String) -> void: fl_t = 2.4; fl_s = s
func start_run() -> void: msgs.clear(); banner.clear(); fresh.clear(); shown = 0; hide_menu(); bank_t = 0; lost_t = 0; goals_t = 7.0; old_best = game.best_score; rec_done = false; tip_i = 0; tip_t = -2.0; tip_ok = 0.0
func hide_menu() -> void: menu.close()
func _open(p: String, _o: Array = []) -> void: menu.open(p)
func show_title() -> void: menu.open("title")
func show_pause() -> void: menu.open("pause")
func show_over() -> void: menu.open("over")
func _txt(c: Control, f: Font, p: Vector2, s: String, sz: int, col: Color, al := 0, out := 0) -> void: Ui.txt(c, f, p, s, sz, col, al, out)

## Fortschritt eines Ziels: [Stand, Ganzes]
func progress(g: Dictionary) -> Array:
	if game.got.has(g.id): return [1, 1]
	if g.has("kind"): return [game.count_of(g.kind), game.total_of(g.kind)]
	if g.has("sc"): return [mini(game.combo.score, g.sc), g.sc]
	match g.id:
		"crates": return [mini(game.broken, 10), 10]
		"letters": return [game.letters.size(), game.level.word().length()]
		"floors": return [game.floors.size(), game.level.floor_count()]
		"combo": return [mini(game.combo_top, 20000), 20000]
		"combo2": return [mini(game.combo_top, 75000), 75000]
	return [0, 1]
## Offene Ziele, die am weitesten sind, zuerst
func next_goals(n: int) -> Array:
	var o: Array = game.goals.filter(func(g: Dictionary) -> bool: return not game.got.has(g.id)); var k := {}
	for i in o.size(): var p := progress(o[i]); k[o[i].id] = float(p[0]) / p[1] - i * .004
	o.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return k[a.id] > k[b.id]); return o.slice(0, n)

# ================================================================ Bild
func _draw_hud() -> void:
	var W := view.size.x; var H := view.size.y; var co: Combo = game.combo; var sk: Skater = game.sk; var small := touch.on; var now := Time.get_ticks_msec() * .001
	if not game.level.abenteuer():
		_score(co, now); _clock(W, now); _letters(W, small, now)
		if goals_a > 0: _tracker(W, small)
	_boosts(sk)
	if sg_t > 0: var k := clampf(sg_t * 2.0, 0, 1) * clampf((4.0 - sg_t) * 3.0, 0, 1); _song_line(Vector2(W - 28 + (1.0 - k) * 60, H - (320 if small else 28)), k)
	if fl_t > 0:
		var k := clampf(fl_t * 2.0, 0, 1) * clampf((2.4 - fl_t) * 5.0, 0, 1); var x := (28 if not (small and game.level.abenteuer()) else 186) - (1.0 - k) * 40; Ui.txt(view, Ui.fa, Vector2(x, H * .5), fl_s, 56, Color(CREAM, k), 0, 10); Ui.box(view, Rect2(x + 2, H * .5 + 13, 150 * k, 6), Color(ORANGE, k), 0, 3)
	_combo(W, H, co, sk, small)
	if sk.st in [Skater.S.GRIND, Skater.S.LIP]: _balance(Vector2(W / 2, H * .5 - 40), sk.bal, false)
	elif sk.manual: _balance(Vector2(W / 2 + 150, H * .52), sk.bal * sk.manual, true)
	if ph_t > 0 and ph_tex: _photo(W, H)
	_toasts(W, H)
	if banner: _banner(W, H)
	elif tip_on(): _tip(H, small)

func _score(co: Combo, now: float) -> void:
	var s := Ui.num(int(round(shown))); var wd := maxf(Ui.w(Ui.fa, s, 42) + 44, 236); Ui.box(view, Rect2(24, 20, wd, 86), Color(INK, .62), .12, 8); Ui.box(view, Rect2(24, 20, 7, 86), ORANGE, .12, 3)
	Ui.txt(view, Ui.fa, Vector2(46, 68), s, 42, CREAM)
	var fe: int = game.farbe.felder.size()
	if fe > 0:   # Revier: markierte Felder und Aufschlag auf Combos, pulst bei jedem neuen Feld
		var pu := clampf(1.0 - (now - rev_zeit) * 2.5, 0, 1); var rt := "REVIER %d   +%d %%" % [fe, int(round(game.farbe.aufschlag() * 100.0))]; var rw := Ui.w(Ui.fa, rt, 20) + 46
		Ui.box(view, Rect2(24 + wd + 10, 20, rw, 34), Color(INK, .62).lerp(Color("ff2d95"), pu * .8), .12, 8); Ui.box(view, Rect2(24 + wd + 22, 30, 14, 14), Farbe.FARBEN[fe % 6], 0, 7); Ui.txt(view, Ui.fa, Vector2(24 + wd + 44, 45), rt, 20, CREAM)
	var full := co.special >= .999; var n := 12; var sw := (wd - 44) / n
	for i in n:   # Special-Leiste in Kästchen
		var on := co.special * n >= i + .5 or full; Ui.box(view, Rect2(44 + i * sw, 82, sw - 4, 11), (Ui.GOLD.lerp(Color.WHITE, .5 + .5 * sin(now * 11.0 - i * .6)) if full else ORANGE.lerp(Ui.GOLD, float(i) / n)) if on else Color(1, 1, 1, .13), .25, 2)
	if full: Ui.txt(view, Ui.fa, Vector2(34 + wd, 98), "SPECIAL", 22, Color(Ui.GOLD, .75 + .25 * sin(now * 11.0)), 0, 6)

func _clock(W: float, now: float) -> void:
	var c := Vector2(W / 2, 48)
	if game.mode == "free": Ui.box(view, Rect2(c.x - 78, 24, 156, 42), Color(INK, .62), .12, 8); Ui.txt(view, Ui.fa, Vector2(c.x, 56), "FREIES SKATEN", 22, CREAM, 1)
	else:
		var t := int(ceil(game.time)); var hot := t <= 10; var p := 1.0 + (.10 * maxf(0.0, 1.0 - fposmod(-game.time, 1.0) * 3.0) if hot else 0.0); Ui.box(view, Rect2(c.x - 74, 18, 148, 60), Color(INK, .62) if not hot else Color(.45, .08, .05, .75), .12, 8)
		Ui.txt(view, Ui.fa, Vector2(c.x, 63), "%d:%02d" % [t / 60, t % 60], int(40 * p), CREAM if not hot else Color(1, .72, .62), 1); Ui.bar(view, Rect2(c.x - 62, 70, 124, 4), game.time / game.RUN, ORANGE if not hot else Ui.RED)
	var hl: String = game.level.hud_line()
	if hl != "": var hw := Ui.w(Ui.fb, hl, 22) + 32; Ui.box(view, Rect2(c.x - hw / 2, 86, hw, 34), Color(INK, .72), .12, 7); Ui.txt(view, Ui.fb, Vector2(c.x, 110), hl, 22, Color(.55, 1, .75), 1)

func _letters(W: float, small: bool, now: float) -> void:
	var wd: String = game.level.word(); var n := wd.length(); var x := W - 26 - n * 33 - (70 if small else 0)
	for i in n:
		var on: bool = game.letters.has(wd[i]); var hop := sin(clampf((letter_t - 1.6) * 2.2 - i * .12, 0, 1) * PI) * 10.0 if letter_t > 0 else 0.0
		Ui.box(view, Rect2(x, 22 - hop, 29, 36), ORANGE if on else Color(INK, .55), .12, 5, 0 if on else 1, Color(CREAM, .18)); Ui.txt(view, Ui.fa, Vector2(x + 14.5, 50 - hop), wd[i], 24, INK if on else Color(CREAM, .38), 1); x += 33

func _boosts(sk: Skater) -> void:
	var x := 52.0
	for k: String in sk.boost:
		if sk.boost[k] <= 0: continue
		var bc: Color = Level.RIM[k]; bc.a = 1.0; var fr: float = sk.boost[k] / game.POWER[k][1]; var c := Vector2(x, 140); view.draw_circle(c, 25, Color(INK, .7), true, -1, true); Ui.ring(view, c, 22, fr, bc, 5)
		Ui.txt(view, Ui.fa, c + Vector2(0, 7), {X2 = "×2", Turbo = "»»", Jump = "↑", Balance = "="}[k] if k in ["X2", "Turbo"] else "", 19, bc.lerp(Color.WHITE, .5), 1)
		if k == "Jump": Ui.arrow(view, c - Vector2(0, 1), 10, -PI * .5, bc.lerp(Color.WHITE, .4))
		elif k == "Balance": view.draw_line(c + Vector2(-10, 0), c + Vector2(10, 0), bc.lerp(Color.WHITE, .4), 4, true); view.draw_circle(c, 5, bc.lerp(Color.WHITE, .4), true, -1, true)
		x += 60

## Die drei Ziele, die am nächsten sind (am Anfang, bei Erfolgen und mit Tab)
func _tracker(W: float, small: bool) -> void:
	var a := Ui.ease_out(goals_a); var L := next_goals(3 if not hold_tab else 6); var wd := 312.0; var x := W - 26 - wd + (1.0 - a) * 60; var y := 72.0 + (24 if small else 0); Ui.box(view, Rect2(x, y, wd, 40 + L.size() * 44), Color(INK, .66 * a), 0, 8)
	Ui.txt(view, Ui.fb, Vector2(x + 16, y + 27), "NÄCHSTE ZIELE", 17, Color(ORANGE, a)); Ui.txt(view, Ui.fb, Vector2(x + wd - 16, y + 27), "%d/%d" % [game.got.size(), game.goals.size()], 17, Color(CREAM, .7 * a), 2); y += 52
	for g: Dictionary in L:
		var p := progress(g); var s: String = g.text; var many: bool = p[1] > 1; Ui.txt(view, Ui.fs, Vector2(x + 16, y + 6), s, Ui.fit(Ui.fs, s, 18, wd - 32), Color(CREAM, a)); Ui.bar(view, Rect2(x + 16, y + 14, wd - 32 - (62 if many and p[1] < 1000 else 0), 5), float(p[0]) / p[1], Color(ORANGE, a))
		if many and p[1] < 1000: Ui.txt(view, Ui.fb, Vector2(x + wd - 16, y + 21), "%d/%d" % p, 15, Color(CREAM, .75 * a), 2)
		y += 44

func _combo(W: float, H: float, co: Combo, sk: Skater, small: bool) -> void:
	var by := H - (176 if small else 104)
	if co.active():
		var b := Ui.num(co.base()); var m := "×%d" % co.mult(); var sz := int(44 + 12 * pop_t * pop_t); var bw := Ui.w(Ui.fa, b, sz); var mw := Ui.w(Ui.fa, m, sz) + 26; var x := W / 2 - (bw + mw + 12) / 2
		Ui.txt(view, Ui.fa, Vector2(x, by + 14), b, sz, CREAM, 0, 9); Ui.box(view, Rect2(x + bw + 12, by - 32, mw, 54), ORANGE.lerp(Ui.GOLD, pop_t), .12, 7); Ui.txt(view, Ui.fa, Vector2(x + bw + 12 + mw / 2, by + 13), m, 40, INK, 1)
		# Tricks als Schildchen, die ältesten fallen links heraus
		var maxw := minf(W * (.44 if small else .74), 980); var tot := 0.0; var first := co.items.size()
		while first > 0:
			var tw := Ui.w(Ui.fb, co.items[first - 1].name, 19) + 28
			if tot + tw > maxw - 50: break
			tot += tw; first -= 1
		var pre := "+%d" % first if first > 0 else ""; if pre: tot += Ui.w(Ui.fb, pre, 19) + 14
		x = W / 2 - tot / 2; var y := by + 34
		if pre: Ui.txt(view, Ui.fb, Vector2(x, y + 21), pre, 19, Color(CREAM, .8), 0, 6); x += Ui.w(Ui.fb, pre, 19) + 14
		for i in range(first, co.items.size()):
			var it: Dictionary = co.items[i]; var tw := Ui.w(Ui.fb, it.name, 19) + 22; var last := i == co.items.size() - 1; var dead: bool = it.m == 0 and not it.gap; Ui.box(view, Rect2(x, y - (4 * pop_t if last else 0.0), tw, 30), Color(.13, .32, .46, .92) if it.gap else Color(INK, .80 if not dead else .5), .12, 6, 1 if last else 0, Color(ORANGE, .9)); Ui.txt(view, Ui.fb, Vector2(x + tw / 2, y + 21.5 - (4 * pop_t if last else 0.0)), it.name, 19, Color(CREAM, .45) if dead else (Color(.80, .93, 1) if it.gap else CREAM), 1); x += tw + 6
		if sk.grace > 0: grace_max = maxf(grace_max, sk.grace); Ui.bar(view, Rect2(W / 2 - 110, by + 72, 220, 8), sk.grace / grace_max, Ui.GREEN, Color(INK, .75))   # so lange lebt die Combo am Boden weiter
		else: grace_max = .4
	elif bank_t > 0:
		var k := clampf(bank_t / .4, 0, 1); var e := clampf(((1.9 if bank_w else 1.5) - bank_t) * 5.0, 0, 1); var ov := 1.0 + .45 * sin(e * PI) * (1.0 - e * .4); Ui.txt(view, Ui.fa, Vector2(W / 2, by + 22), "+" + Ui.num(bank_p), int(44 * ov), Color(Ui.GREEN, k), 1, 9)
		if bank_w: Ui.txt(view, Ui.fa, Vector2(W / 2, by - 34), bank_w + "!", int((40 + mini(bank_p / 1500, 22)) * (.55 + .45 * e) * ov), Color(Ui.GOLD, k), 1, 10)
	elif lost_t > 0: var k := clampf(lost_t * 2.0, 0, 1); Ui.txt(view, Ui.fa, Vector2(W / 2, by + 22 + (1.4 - lost_t) * 26), "COMBO WEG", 32, Color(Ui.RED, k), 1, 8)

## Breite Meldung: die Zielliste macht solange Platz
func _wide() -> bool: return msgs.any(func(m: Dictionary) -> bool: return String(m.s).length() > 44)

func _toasts(W: float, H: float) -> void:
	var y := H * .205 + (58 if banner else 0)
	for m in msgs:
		var k := Ui.ease_out(m.a * 6.0) * clampf(m.t * 3.0, 0, 1); var sz := Ui.fit(Ui.fa, m.s, 25, W * .7); var wd := Ui.w(Ui.fa, m.s, sz) + 44; Ui.box(view, Rect2(W / 2 - wd / 2, y - 29 + (1.0 - k) * 10, wd, 41), Color(INK, .66 * k), .12, 7); Ui.box(view, Rect2(W / 2 - wd / 2, y - 29 + (1.0 - k) * 10, 5, 41), Color(m.c, k), .12, 2); Ui.txt(view, Ui.fa, Vector2(W / 2 + 2, y + (1.0 - k) * 10), m.s, sz, Color(m.c, k), 1); y += 47

func _banner(W: float, H: float) -> void:
	var b := banner[0]; var full := 3.4 if b.s.begins_with("ZIEL") else 3.0; var k := Ui.ease_out((full - b.t) * 4.0) * clampf(b.t * 3.0, 0, 1); var sz := Ui.fit(Ui.fb, b.u, 24, 560); var wd := maxf(Ui.w(Ui.fb, b.u, sz) + 120, 330); var y := H * .125 - (1.0 - k) * 30; var x := W / 2 - wd / 2
	Ui.box(view, Rect2(x, y, wd, 74), Color(b.c, k), .12, 9, 0, Color.WHITE, 8); view.draw_circle(Vector2(x + 46, y + 37), 21, Color(INK, k), true, -1, true); view.draw_polyline(PackedVector2Array([Vector2(x + 36, y + 38), Vector2(x + 43, y + 46), Vector2(x + 57, y + 28)]), Color(b.c, k), 5, true)
	Ui.txt(view, Ui.fa, Vector2(x + 82, y + 33), b.s, 24, Color(INK, k)); Ui.txt(view, Ui.fb, Vector2(x + 82, y + 60), b.u, sz, Color(INK, .85 * k))

func _photo(W: float, H: float) -> void:
	var k := smoothstep(0, 1, clampf((5.0 - ph_t) * 2.6, 0, 1)) * smoothstep(0, 1, clampf(ph_t * 2.2, 0, 1)); var fl := clampf(1.0 - (5.0 - ph_t) * 4.0, 0, 1)
	if fl > 0: view.draw_rect(Rect2(0, 0, W, H), Color(1, 1, 1, fl * .7))
	view.draw_set_transform(Vector2(W - 176 + (1.0 - k) * 360, H * .46), .07, Vector2.ONE); Ui.box(view, Rect2(-142, -106, 284, 236), Color(.96, .94, .88), 0, 3, 0, Color.WHITE, 10); view.draw_texture_rect(ph_tex, Rect2(-130, -94, 260, 174), false); Ui.txt(view, Ui.fb, Vector2(0, 112), "Erinnerungsfoto", 19, INK, 1); view.draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)

func _song_line(p: Vector2, k: float) -> void:
	var c := Color(CREAM, k * .95); var tw := Ui.w(Ui.fb, sg_s, 20); Ui.box(view, Rect2(p.x - tw - 50, p.y - 27, tw + 62, 38), Color(INK, .6 * k), .12, 7); Ui.txt(view, Ui.fb, p, sg_s, 20, c, 2); var x := p.x - tw - 26; view.draw_circle(Vector2(x, p.y - 2), 4.5, Color(ORANGE, k), true, -1, true); view.draw_line(Vector2(x + 4, p.y - 2), Vector2(x + 4, p.y - 17), Color(ORANGE, k), 2.0, true); view.draw_line(Vector2(x + 4, p.y - 17), Vector2(x + 10, p.y - 12), Color(ORANGE, k), 2.5, true)

func _balance(c: Vector2, b: float, vert: bool) -> void:
	var a0 := 0.0 if vert else -PI * .5; var sp := .66; var r := 126.0; var o := c + (Vector2(-r, 0) if vert else Vector2(0, r * .55)); var hot := clampf((absf(b) - .45) * 2.2, 0, 1)
	view.draw_arc(o, r, a0 - sp - .03, a0 + sp + .03, 32, Color(INK, .72), 18, true); view.draw_arc(o, r, a0 - sp, a0 + sp, 32, Color(Ui.RED, .85), 8, true); view.draw_arc(o, r, a0 - sp * .68, a0 + sp * .68, 28, Color(Ui.GOLD, .95), 8, true); view.draw_arc(o, r, a0 - sp * .32, a0 + sp * .32, 16, Ui.GREEN, 8, true)
	var a := a0 + sp * clampf(b, -1, 1); var d := Vector2(cos(a), sin(a)); var j := Vector2(randf_range(-1, 1), randf_range(-1, 1)) * hot * 2.0; view.draw_line(o + d * (r - 17) + j, o + d * (r + 17) + j, INK, 11, true); view.draw_line(o + d * (r - 14) + j, o + d * (r + 14) + j, Color.WHITE.lerp(Ui.RED, hot), 6, true)

# ================================================================ Tipps für die ersten Minuten
const TIPS := [[["Leertaste"], ["A"], "OLLIE", "Halten und loslassen: springen", "jump"], [["J", "+", "←", "→", "↑", "↓"], ["X"], "FLIP", "Fliptrick, springt von selbst ab", "flip"], [["K"], ["Y"], "GRIND", "Halten nahe einer Kante oder Stange", "grind"], [["L", "+", "←", "→"], ["B"], "GRAB", "In der Luft halten, vor der Landung loslassen", "grab"], [["Shift"], ["RT"], "MANUAL", "Nach der Landung: Combo weiterführen", "man"], [["Tab"], ["Back"], "", "Halten: nächste Ziele ansehen", "tab"]]
func tip_on() -> bool: return Opt.tips and not game.level.abenteuer() and tip_i < TIPS.size() and tip_t > 0.0 and game.best_score < 40000 and not (touch.on and tip_i == 5)
func _tips(dt: float) -> void:
	if not Opt.tips or tip_i >= TIPS.size(): return
	tip_t += dt; var k: String = TIPS[tip_i][4]; var s: Controls = game.inp; var hit: bool = {jump = s.jump_down, flip = s._prev.get("flip", false), grind = s.grind_held, grab = s.grab_held, man = s._prev.get("man", false), tab = hold_tab}[k]
	if tip_t > .5 and hit: tip_ok += dt
	if (tip_ok > .12 and tip_t > 1.6) or tip_t > 11.0: tip_i += 1; tip_t = -1.6; tip_ok = 0.0
func _tip(H: float, small: bool) -> void:
	var t: Array = TIPS[tip_i]; var k := Ui.ease_out(tip_t * 4.0); var y := H - (264.0 if small else 196.0); var x := 28.0 - (1.0 - k) * 40; var ks: Array = ([t[2]] if small else (t[1] if pad else t[0])); var kw := 0.0
	for s: String in ks: kw += (Ui.w(Ui.fb, s, 20) + 7 if s in ["+", "/"] else Ui.key_w(s, 34) + 5)
	var wd := kw + Ui.w(Ui.fs, t[3], 20) + 44; Ui.box(view, Rect2(x, y, wd, 54), Color(INK, .7 * k), 0, 9); Ui.keys(view, Vector2(x + 14, y + 9), ks, 34, pad, k); Ui.txt(view, Ui.fs, Vector2(x + 24 + kw, y + 34), t[3], 20, Color(CREAM, k) if tip_ok <= 0 else Color(Ui.GREEN, k))

# ================================================================ Tasten
func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventScreenTouch and e.pressed: touch.on = true; pad = false
	elif e is InputEventJoypadButton or (e is InputEventJoypadMotion and absf(e.axis_value) > .5): pad = true
	elif e is InputEventKey: pad = false; if e.pressed and touch.on and not OS.has_feature("web_android") and not OS.has_feature("web_ios"): touch.on = false
	if menu.visible: menu.key_input(e); return
	if (e is InputEventKey and e.pressed and not e.echo and e.physical_keycode in [KEY_ESCAPE, KEY_P]) or (e is InputEventJoypadButton and e.pressed and e.button_index == JOY_BUTTON_START): game.pause(true); get_viewport().set_input_as_handled(); return
	if not (e is InputEventKey and e.pressed and not e.echo) or not game.mode in ["run", "free"]: return
	match e.physical_keycode:
		KEY_M: msg("MUSIK AN" if Sfx.toggle_music() else "MUSIK AUS")
		KEY_N: if Sfx.music_on: Sfx.next_track()
		KEY_C: Opt.pipe = not Opt.pipe; Opt.write(); msg("HALFPIPE-KAMERA: " + ("SEITE" if Opt.pipe else "VERFOLGER"))
		KEY_R:
			if game.level.abenteuer(): game.level.zurueck()
			else: game.start(game.mode == "free")
