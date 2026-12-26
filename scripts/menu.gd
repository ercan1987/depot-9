class_name Menu
extends Control
## Alle Menüseiten. Jede Seite legt Bedienfelder an (Knöpfe, Karten, Regler), die Eingabe läuft für Maus, Tasten, Gamepad und Finger gleich

var hud: Hud
var game: Node3D
var page := ""
var back := "title"            ## wohin „Zurück“ führt
var sel := 0
var it: Array[Dictionary] = []  ## {id, r: Rect2, kind}
var t := 0.0                   ## Zeit seit dem Öffnen der Seite
var tab := 0
var ld_s := ""
var ld_k := 0.0
var ld_tip := 0
var glide := {}                ## Vorschub der gewählten Zeile
var over_n := 0.0
var drag := -1
var scroll := 0.0
const M := 60.0
const CREAM := Ui.CREAM
const ORANGE := Ui.ORANGE
const INK := Ui.INK
const INFO := {stadt = "Offene Großstadt mit Geschichte: skaten, laufen, Auto, U-Bahn, Bus, Boot und Hubschrauber", halle = "Alte Lokhalle mit fünf Ebenen vom Keller bis zum Dach, Kranbahnen, Halfpipe und Hof mit Pool", park = "Achterbahn zum Mitfahren und Grinden, Geisterbahn, Rutschen, Riesenrad und Tunnel", mall = "Mall bei Nacht: Einkaufswagen-Rennen, Rolltreppen, Bowling, Kino und Schaufenster", hafen = "Trockendock als Halfpipe, Frachter, Containerstapel, Krankatze und Hafenschlepper", flug = "Selbst fliegen mit Fallschirm, Gepäckzug, Gepäckband vom Check-in bis zum Karussell, Jumbo, Tower und Hangar", studio = "Stuntauto, Kamerakran, Studio-Express und sechs Spezialeffekte zwischen Mond, Monster und Westernstadt", ski = "Snowboard statt Skateboard: Torlauf, Superpipe, Skiflug, Bobbahn, Lawine und ein schlafender Yeti", raum = "Wohnring zum Rundherumfahren, Schwerkraft-Schalter, Shuttle, Greifarm, Rohrpost und Sprünge mit 40 % Schwerkraft", schloss = "Spukschloss bei Vollmond: Burggraben als Halfpipe, Gruft, Dächer, Uhrturm und ein Spiegelsaal, der kopfsteht. Mit Geisterkutsche", kinder = "Riesiges Kinderzimmer: Bett, Schreibtisch, Regal, Puppenhaus, Mausgang und eine gemalte Welt. Du bist so groß wie eine Spielfigur"}
const HINTS := ["Eine Schiene bringt immer weniger Punkte, je öfter du sie hintereinander nimmst.", "Nach der Landung hält ein Manual die Combo am Leben.", "In der Halfpipe: hoch halten am Coping bringt dich aufs Deck.", "Mit K springst du von selbst auf die nächste Kante.", "Volle Special-Leiste? Links, rechts und J.", "Mülleimer, Reifen und Kartons darfst du umfahren.", "Tab zeigt im Spiel die nächsten Ziele."]
var thumbs := {}

func _ready() -> void: set_anchors_and_offsets_preset(PRESET_FULL_RECT); gui_input.connect(_mouse); draw.connect(_paint); visible = false
func _process(dt: float) -> void:
	if not visible: return
	t += dt; over_n = lerpf(over_n, float(game.combo.score), 1.0 - exp(-dt * 3.0))
	for i in it.size(): glide[i] = lerpf(glide.get(i, 0.0), 1.0 if i == sel else 0.0, 1.0 - exp(-dt * 16.0))
	queue_redraw()

func open(p: String) -> void:
	if p in ["ziele", "album", "optionen", "steuerung", "welten"] and page in ["title", "pause", "over"]: back = page
	page = p; t = 0.0; sel = 0; tab = 0; glide.clear(); drag = -1; visible = true
	if p == "over": over_n = 0.0
	if p == "welten": sel = game.WORLDS.keys().find(game.world)
	_build(); queue_redraw()
func close() -> void: visible = false; page = ""; it.clear()
func loading(s: String, k: float) -> void:
	if s != "" and page != "laden": ld_tip = randi() % HINTS.size(); t = 0.0
	ld_s = s; ld_k = k
	if s != "": page = "laden"; it.clear(); visible = true
	queue_redraw()
func thumb(w: String) -> Texture2D:
	if not thumbs.has(w): thumbs[w] = load("res://assets/ui/%s.jpg" % w) if ResourceLoader.exists("res://assets/ui/%s.jpg" % w) else null
	return thumbs[w]
func small() -> bool: return hud.touch.on

# ================================================================ Bedienfelder je Seite
const LISTS := {title = [["run", "3-Minuten-Run"], ["free", "Freies Skaten"], ["adv", "Adventure"], ["welten", "Level wählen"], ["ziele", "Ziele"], ["album", "Album"], ["optionen", "Optionen"]],
	pause = [["resume", "Weiter"], ["again", "Neu starten"], ["ziele", "Ziele"], ["album", "Album"], ["optionen", "Optionen"], ["home", "Hauptmenü"]],
	over = [["again", "Nochmal"], ["welten", "Anderes Level"], ["home", "Hauptmenü"]]}
const STADT := {title = [["adv", "Losziehen"], ["welten", "Level wählen"], ["optionen", "Optionen"], ["advneu", "Von vorn beginnen"]], pause = [["resume", "Weiter"], ["zurueck", "Festgefahren? Zurücksetzen"], ["steuerung", "Steuerung"], ["optionen", "Optionen"], ["home", "Speichern und Hauptmenü"]]}
func _zeilen(p: String) -> Array: return STADT[p] if game.level.abenteuer() and STADT.has(p) else LISTS[p]
var sicher_t := 0.0            ## „Von vorn beginnen“ verlangt eine Bestätigung
const OPTS := [["music", "Musik"], ["sfx", "Effekte"], ["cam", "Kameraabstand"], ["pipe", "Halfpipe-Kamera"], ["shake", "Kamera wackelt"], ["gfx", "Grafik"], ["look", "Look"], ["tips", "Tipps im Spiel"], ["full", "Vollbild"], ["steuerung", "Steuerung ansehen"]]
const VALS := {cam = ["Nah", "Normal", "Weit"], pipe = ["Verfolger", "Von der Seite"], shake = ["Aus", "An"], gfx = ["Automatisch", "Schön", "Schnell"], look = ["Graffiti", "Klassisch"], tips = ["Aus", "An"], full = ["Aus", "An"]}
const TABS := {album = ["Sammelstücke", "Geheimorte", "Gaps"], steuerung = ["Grundlagen", "Tricks & Combos", "Fahrzeuge & Bahnen", "Tasten im Menü"]}
func tabs() -> Array: return ["Grundlagen", "Tricks & Combos", "In der Stadt", "Tasten im Menü"] if page == "steuerung" and game.level and game.level.abenteuer() else TABS[page]
const HELP_STADT := [[["B"], ["L3"], ["BRETT"], "Vom Brett, aufs Brett", "Zu Fuß kommst du in Züge, auf Leitern und in Läden"], [["F"], ["Y"], ["F"], "Reden, einsteigen, kaufen", "Der Hinweis unten im Bild sagt, was gerade geht"], [["↑"], ["Stick"], ["Stick"], "Feuerleiter", "Zu Fuß darauf zulaufen, dann hoch oder runter halten"], [["Shift"], ["RT"], ["MANUAL"], "Rennen", "Zu Fuß halten, auch beim Klettern und Schwimmen"], [["↑", "/", "↓"], ["Stick"], ["Stick"], "Auto und Boot", "Gas und Bremse. Leertaste Handbremse, L Hupe, F aussteigen"], [["Leertaste", "/", "Shift"], ["A", "RT"], ["OLLIE"], "Hubschrauber", "Steigen und sinken. Pfeile neigen und drehen"], [["Tab"], ["Back"], [], "Stadtkarte", "Ziel wählen, Auftrag ansehen oder abbrechen"], [["R"], [], [], "Festgefahren", "Setzt dich an die letzte sichere Stelle zurück"]]
const HINTS_STADT := ["Auf jede Feuerleiter kannst du klettern. Oben liegen Goldrollen.", "Die U-Bahn fährt im Ring: sechs Stationen, kein Ticket.", "Ein Hotdog gibt dir für ein paar Sekunden mehr Schwung.", "Bessere Bretter von Frau Okoro rollen schneller und springen höher.", "Zu Hause schläfst du bis zur Nacht durch, dann leuchtet die Lichtermeile.", "Leihwagen stehen überall am Straßenrand. Einfach F drücken.", "Große Combos vor Publikum bringen Trinkgeld."]

func _build() -> void:
	it.clear(); var W := size.x; var H := size.y
	if LISTS.has(page):
		var L: Array = _zeilen(page); var st := 60.0 if L.size() < 7 else 53.0; var y0 := H - 74 - L.size() * st
		if page == "title": y0 = maxf(minf(y0, H * .5), 268)
		for i in L.size(): it.append({id = L[i][0], text = L[i][1], r = Rect2(M, y0 + i * st, 370, st - 7), kind = "btn"})
	elif page == "welten":
		var ks: Array = game.levels(); var gp := 16.0; var n := ceili(ks.size() / 2.0); var cw := minf((W - 2 * M - gp * (n - 1)) / n, 380); var x0 := (W - cw * n - gp * (n - 1)) / 2; var ch := minf(cw * (.74 if n < 5 else .92), (H - 316 - gp) / 2)   # zwei Reihen
		for i in ks.size(): it.append({id = ks[i], r = Rect2(x0 + (i % n) * (cw + gp), 128 + (i / n) * (ch + gp), cw, ch), kind = "card"})
	elif page == "optionen":
		var st := minf(58.0, (H - 230) / OPTS.size())
		for i in OPTS.size(): it.append({id = OPTS[i][0], text = OPTS[i][1], r = Rect2(M, 138 + i * st, minf(W - 2 * M, 860), st - 7), kind = "slider" if i < 2 else ("pick" if VALS.has(OPTS[i][0]) else "row")})
	if TABS.has(page):
		var x := M
		for i in tabs().size(): var wd := Ui.w(Ui.fb, tabs()[i], 21) + 40; it.append({id = "tab%d" % i, text = tabs()[i], r = Rect2(x, 126, wd, 42), kind = "tab"}); x += wd + 8
	if page in ["welten", "optionen", "ziele", "album", "steuerung"]: it.append({id = "back", text = "Zurück", r = Rect2(M, H - 72, 190, 48), kind = "btn"})
	sel = clampi(sel, 0, maxi(it.size() - 1, 0))

func _val(id: String) -> int:
	match id:
		"full": return int(DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN)
	return int({cam = Opt.cam, pipe = Opt.pipe, shake = Opt.shake, gfx = Opt.gfx, tips = Opt.tips, look = Opt.look}[id])
func _set_val(id: String, v: int) -> void:
	match id:
		"cam": Opt.cam = v
		"pipe": Opt.pipe = v > 0
		"shake": Opt.shake = v > 0
		"gfx": Opt.gfx = v; game.apply_gfx()
		"look": Opt.look = v; game.look_setzen()
		"tips": Opt.tips = v > 0
		"full": DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN if v else DisplayServer.WINDOW_MODE_WINDOWED)
	Opt.write()
func _vol(id: String) -> float: return Sfx.music_vol if id == "music" else Sfx.sfx_vol
func _set_vol(id: String, v: float, sound := true) -> void:
	v = clampf(snappedf(v, .1), 0, 1)
	if is_equal_approx(v, _vol(id)): return
	if id == "music": Sfx.music_vol = v
	else: Sfx.sfx_vol = v
	Sfx._apply()
	if sound: Sfx.play("clean" if id == "sfx" else "ui", -6)
func _change(i: int, d: int) -> void:
	var o := it[i]
	if o.kind == "slider": _set_vol(o.id, _vol(o.id) + d * .1)
	elif o.kind == "pick": var n: int = VALS[o.id].size(); _set_val(o.id, posmod(_val(o.id) + d, n)); Sfx.play("ui", -4)

func _go_back() -> void:
	Sfx.play("ui", -4)
	if page == "steuerung": var b := back; open("optionen"); back = b; sel = OPTS.size() - 1; return
	open(back if page not in ["title", "pause", "over"] else page)

func _act(i: int) -> void:
	if i < 0 or i >= it.size(): return
	var o := it[i]; var id: String = o.id
	if o.kind == "pick": _change(i, 1); return
	if o.kind == "slider": return
	Sfx.play("ui")
	if o.kind == "tab": tab = int(id.substr(3)); t = .12; return
	if o.kind == "card":
		if id == game.world: open("title" if back != "pause" else "pause")
		else: game.set_world(id)
		return
	match id:
		"run": game.start(false)
		"free": game.start(true)
		"again": game.start(game.prev_mode == "free")
		"adv": game.abenteuer()
		"advneu":
			if Time.get_ticks_msec() * .001 - sicher_t > 4.0: sicher_t = Time.get_ticks_msec() * .001; o.text = "Wirklich? Noch einmal drücken"
			else: game.extra.erase("stadt"); game._save(); game.abenteuer()
		"zurueck": game.pause(false); game.level.zurueck()
		"resume": game.pause(false)
		"home": game.to_title()
		"back": _go_back()
		_: open(id)

# ================================================================ Eingabe
func _at(p: Vector2) -> int:
	for i in it.size():
		if it[i].r.grow(3).has_point(p): return i
	return -1
func _mouse(e: InputEvent) -> void:
	if e is InputEventMouseMotion:
		if drag >= 0 and drag < it.size(): _slide(drag, e.position); return
		var i := _at(e.position)
		if i >= 0 and i != sel and it[i].kind != "tab": sel = i; Sfx.play("ui", -14)
		mouse_default_cursor_shape = CURSOR_POINTING_HAND if i >= 0 else CURSOR_ARROW
	elif e is InputEventMouseButton and e.button_index == MOUSE_BUTTON_LEFT:
		if not e.pressed: drag = -1; return
		var i := _at(e.position)
		if i < 0: return
		sel = i
		if it[i].kind == "slider": drag = i; _slide(i, e.position)
		elif it[i].kind == "pick": _change(i, -1 if e.position.x < it[i].r.end.x - 170 else 1)
		else: _act(i)
func _slide(i: int, p: Vector2) -> void: var r := _track(it[i].r); _set_vol(it[i].id, (p.x - r.position.x) / r.size.x)
func _track(r: Rect2) -> Rect2: return Rect2(r.end.x - 370, r.position.y + r.size.y * .5 - 5, 280, 10)

func key_input(e: InputEvent) -> void:
	var dx := 0; var dy := 0; var ok := false; var esc := false
	if e is InputEventKey and e.pressed:
		match e.physical_keycode:
			KEY_DOWN, KEY_S: dy = 1
			KEY_UP, KEY_W: dy = -1
			KEY_LEFT, KEY_A: dx = -1
			KEY_RIGHT, KEY_D: dx = 1
			KEY_ENTER, KEY_SPACE, KEY_KP_ENTER: ok = not e.echo
			KEY_ESCAPE, KEY_BACKSPACE, KEY_P: esc = not e.echo
			KEY_M: if not e.echo: Sfx.toggle_music()
	elif e is InputEventJoypadButton and e.pressed:
		match e.button_index:
			JOY_BUTTON_DPAD_DOWN: dy = 1
			JOY_BUTTON_DPAD_UP: dy = -1
			JOY_BUTTON_DPAD_LEFT: dx = -1
			JOY_BUTTON_DPAD_RIGHT: dx = 1
			JOY_BUTTON_LEFT_SHOULDER: if TABS.has(page): tab = posmod(tab - 1, tabs().size()); t = .12
			JOY_BUTTON_RIGHT_SHOULDER: if TABS.has(page): tab = posmod(tab + 1, tabs().size()); t = .12
			JOY_BUTTON_A: ok = true
			JOY_BUTTON_B, JOY_BUTTON_START: esc = true
	if (dx or dy or ok or esc) and is_inside_tree(): get_viewport().set_input_as_handled()
	if page == "laden" or it.is_empty(): return
	if esc:
		if page == "pause": game.pause(false)
		elif page in ["title", "over"]: pass
		else: _go_back()
		return
	if ok: _act(sel); return
	if TABS.has(page) and (dx or dy):
		if dx: tab = posmod(tab + dx, tabs().size()); t = .12; Sfx.play("ui", -6)
		sel = it.size() - 1; return
	if page == "welten":
		if dx and sel < it.size() - 1: sel = posmod(sel + dx, it.size() - 1); Sfx.play("ui", -6)
		elif dx: sel = 0
		var n := ceili((it.size() - 1) / 2.0)
		if dy > 0 and sel < it.size() - 1: _last = sel; sel = sel + n if sel < n and sel + n < it.size() - 1 else it.size() - 1; Sfx.play("ui", -6)
		elif dy < 0 and sel == it.size() - 1: sel = _last; Sfx.play("ui", -6)
		elif dy < 0 and sel >= n: sel -= n; Sfx.play("ui", -6)
		return
	if dx and page == "optionen": _change(sel, dx); return
	if dy: sel = posmod(sel + dy, it.size()); Sfx.play("ui", -6)
var _last := 0

# ================================================================ Bild
func _paint() -> void:
	var W := size.x; var H := size.y
	if page != "laden": _build()
	if page == "title": draw_polygon(PackedVector2Array([Vector2.ZERO, Vector2(W * .62, 0), Vector2(W * .46, H), Vector2(0, H)]), PackedColorArray([Color(INK, .93), Color(INK, 0), Color(INK, 0), Color(INK, .93)])); draw_polygon(PackedVector2Array([Vector2(0, H - 150), Vector2(W, H - 150), Vector2(W, H), Vector2(0, H)]), PackedColorArray([Color(INK, 0), Color(INK, 0), Color(INK, .7), Color(INK, .7)]))
	elif page != "laden": draw_rect(Rect2(0, 0, W, H), Color(INK, .84)); draw_texture_rect(Ui.grip, Rect2(0, 0, W, H), true, Color(1, 1, 1, .10))
	match page:
		"title": _p_title(W, H)
		"pause": _p_pause(W, H)
		"over": _p_over(W, H)
		"welten": _p_welten(W, H)
		"ziele": _head("ZIELE", W); _p_ziele(W, H)
		"album": _head("ALBUM", W); _p_album(W, H)
		"optionen": _head("OPTIONEN", W)
		"steuerung": _head("STEUERUNG", W); _p_steuerung(W, H)
		"laden": _p_laden(W, H)
	for i in it.size(): _item(i)
	if page != "laden": _foot(W, H)
	if H > W * 1.05: draw_rect(Rect2(0, 0, W, H), Color(INK, .96)); Ui.box(self, Rect2(W / 2 - 130, H * .42 - 70, 260, 140), Color(0, 0, 0, 0), 0, 18, 6, ORANGE); Ui.txt(self, Ui.fa, Vector2(W / 2, H * .42 + 160), "BITTE QUER HALTEN", 64, CREAM, 1); Ui.txt(self, Ui.fs, Vector2(W / 2, H * .42 + 215), "Depot 9 braucht das breite Bild.", 36, Color(CREAM, .8), 1)

func _in(i: int) -> float: return Ui.ease_out((t - i * .035) * 4.5)
func _head(s: String, W: float) -> void:
	var k := _in(0); Ui.box(self, Rect2(M, 44, 10, 58), ORANGE, .12, 3); Ui.txt(self, Ui.fa, Vector2(M + 30 - (1.0 - k) * 40, 98), s, 62, Color(CREAM, k)); Ui.txt(self, Ui.fb, Vector2(W - M, 92), game.level.title().to_upper(), 22, Color(CREAM, .55 * k), 2)

func _item(i: int) -> void:
	var o := it[i]; var g: float = glide.get(i, 0.0); var k := _in(i); var r: Rect2 = o.r; r.position.x -= (1.0 - k) * 60
	match o.kind:
		"btn":
			r.position.x += g * 12; Ui.box(self, r, Color(INK, .55 * k).lerp(Color(ORANGE, k), g), .12, 7, 1, Color(CREAM, .10 * k * (1.0 - g))); var s := 29 if r.size.y > 50 else 24; Ui.txt(self, Ui.fa, Vector2(r.position.x + 22, r.position.y + r.size.y * .5 + s * .40), o.text, s, Color(CREAM.lerp(INK, g), k))
			if g > .3 and r.size.x > 250: Ui.arrow(self, Vector2(r.end.x - 26, r.position.y + r.size.y * .5), 9, 0, Color(INK, g))
			if o.id == "back": pass
		"tab":
			var on := i == tab; Ui.box(self, r, Color(ORANGE, 1) if on else Color(CREAM, .10), .10, 7); Ui.txt(self, Ui.fb, Vector2(r.get_center().x, r.position.y + 28), o.text, 21, INK if on else CREAM, 1)
		"card": _card(o, r, g, k)
		"slider", "pick", "row":
			Ui.box(self, r, Color(CREAM, (.06 + .10 * g) * k), 0, 8, 2, Color(ORANGE, g)); var cy := r.position.y + r.size.y * .5; Ui.txt(self, Ui.fb, Vector2(r.position.x + 20, cy + 8), o.text, 23, Color(CREAM, k))
			if o.kind == "slider":
				var tr := _track(o.r); var v := _vol(o.id); Ui.bar(self, tr, v, ORANGE); draw_circle(Vector2(tr.position.x + tr.size.x * v, cy), 11, CREAM, true, -1, true); Ui.txt(self, Ui.fb, Vector2(r.end.x - 20, cy + 8), Sfx.pct(v), 21, CREAM, 2)
			elif o.kind == "pick":
				var c := Vector2(r.end.x - 170, cy); Ui.txt(self, Ui.fb, c + Vector2(0, 8), VALS[o.id][_val(o.id)], 22, ORANGE.lerp(CREAM, .15), 1); Ui.arrow(self, c + Vector2(-134, 0), 10, PI, Color(CREAM, .35 + .65 * g)); Ui.arrow(self, c + Vector2(134, 0), 10, 0, Color(CREAM, .35 + .65 * g))
			else: Ui.arrow(self, Vector2(r.end.x - 28, cy), 10, 0, Color(CREAM, .35 + .65 * g))

func _foot(W: float, H: float) -> void:
	if small(): return
	var p := hud.pad; var L: Array = [[["↑", "↓"], "Wählen"], [["A"] if p else ["Enter"], "OK"]]
	if TABS.has(page): L = [[["LB", "RB"] if p else ["←", "→"], "Reiter"]]
	if page == "optionen": L = [[["↑", "↓"], "Wählen"], [["←", "→"], "Ändern"]]
	if page == "welten": L = [[["←", "→"], "Wählen"], [["A"] if p else ["Enter"], "Laden"]]
	if page not in ["title", "over"]: L.append([["B"] if p else ["Esc"], "Zurück" if page != "pause" else "Weiter"])
	var x := W - M; var y := H - 60.0
	for i in range(L.size() - 1, -1, -1):
		x -= Ui.w(Ui.fs, L[i][1], 18); Ui.txt(self, Ui.fs, Vector2(x, y + 19), L[i][1], 18, Color(CREAM, .75)); var kw := 0.0
		for s: String in L[i][0]: kw += Ui.key_w(s, 27) + 5
		x -= kw + 5; Ui.keys(self, Vector2(x, y), L[i][0], 27, p); x -= 24

## Kleine Kennzahl: Beschriftung über Wert
func _stat(p: Vector2, l: String, v: String, sz := 34, col := CREAM) -> void: Ui.txt(self, Ui.fs, p, l, 17, Color(CREAM, .62)); Ui.txt(self, Ui.fa, p + Vector2(0, sz * 1.12), v, sz, col)

func _p_title(W: float, H: float) -> void:
	var k := _in(0); var ty: float = (it[0].r.position.y if it else 262.0) - 98; Ui.txt(self, Ui.fa, Vector2(M - 4 - (1.0 - k) * 50, ty), "DEPOT 9", 138, Color(CREAM, k)); Ui.box(self, Rect2(M + 2, ty + 18, 366 * k, 9), ORANGE, .5, 3); Ui.txt(self, Ui.fb, Vector2(M + 2, ty + 62), game.level.title().to_upper() + "  ·  " + game.level.subtitle(), 21, Color(CREAM, .92 * k), 0, 6)
	if game.level.abenteuer(): _stadt_stand(W - M - 440.0 + (1.0 - k) * 60, H - 306.0, k); return
	var pw := 440.0; var x := W - M - pw + (1.0 - k) * 60; var y := H - 306.0; Ui.panel(self, Rect2(x, y, pw, 210), .80 * k); var a: int = game.goals.size(); var g: int = game.got.size(); var al := album_pct()
	_stat(Vector2(x + 24, y + 34), "Bestleistung", Ui.num(game.best_score), 36, ORANGE); _stat(Vector2(x + 240, y + 34), "Beste Combo", Ui.num(game.best_combo), 36)
	for q: Array in [[0, "Ziele", "%d/%d" % [g, a], float(g) / a], [1, "Album", "%d %%" % al, al / 100.0]]: var yy: float = y + 122 + q[0] * 46; Ui.txt(self, Ui.fb, Vector2(x + 24, yy), q[1], 19, CREAM); Ui.txt(self, Ui.fb, Vector2(x + pw - 24, yy), q[2], 19, Color(CREAM, .8), 2); Ui.bar(self, Rect2(x + 24, yy + 11, pw - 48, 9), q[3], ORANGE if q[0] == 0 else Ui.GREEN)

## Adventure: Fortschritt der Geschichte
func _stadt_stand(x: float, y: float, k: float) -> void:
	var st: Dictionary = game.extra.get("stadt", {}); var n: int = st.get("fertig", {}).size(); var ges: int = Geschichte.AUF.size(); Ui.panel(self, Rect2(x, y, 440, 210), .80 * k); _stat(Vector2(x + 24, y + 34), "Geld", "%s $" % Ui.num(int(st.get("geld", 20))), 36, ORANGE); _stat(Vector2(x + 240, y + 34), "Aufträge", "%d/%d" % [n, ges], 36); var f: int = st.get("funde", {}).size(); var gf: int = game.level.gesch.rollen.size() + game.level.gesch.tags.size()
	for q: Array in [[0, "Geschichte", "%d %%" % int(100.0 * n / ges), float(n) / ges], [1, "Funde", "%d/%d" % [f, gf], float(f) / gf]]: var yy: float = y + 122 + q[0] * 46; Ui.txt(self, Ui.fb, Vector2(x + 24, yy), q[1], 19, CREAM); Ui.txt(self, Ui.fb, Vector2(x + 416, yy), q[2], 19, Color(CREAM, .8), 2); Ui.bar(self, Rect2(x + 24, yy + 11, 392, 9), q[3], ORANGE if q[0] == 0 else Ui.GREEN)
func _run_stats() -> Array: var s: Dictionary = game.sk.stats; return [["Beste Combo", Ui.num(maxi(game.combo_top, 0))], ["Tricks", str(s.tricks)], ["Gegrindet", "%d m" % int(s.grind_len)], ["Längster Sprung", ("%.1f s" % s.max_air).replace(".", ",")], ["Stürze", str(s.bails)]]

func _p_pause(W: float, H: float) -> void:
	if game.level.abenteuer(): _head("PAUSE", W); _stadt_stand(W - M - 440.0, 150.0, _in(2)); return
	_head("PAUSE", W); var x := W * .44; var pw := W - M - x; var k := _in(2); Ui.panel(self, Rect2(x, 140, pw, 128), .7 * k); _stat(Vector2(x + 24, 178), "Punkte", Ui.num(game.combo.score), 46, ORANGE); var tm := int(ceil(game.time)); _stat(Vector2(x + pw * .46, 178), "Zeit", "%d:%02d" % [tm / 60, tm % 60] if game.prev_mode != "free" else "frei", 46); _stat(Vector2(x + pw * .72, 178), "Beste Combo", Ui.num(game.combo_top), 46)
	var L: Array = hud.next_goals(clampi(int((H - 420) / 50), 3, 7)); Ui.panel(self, Rect2(x, 284, pw, 58 + L.size() * 50), .7 * k); Ui.txt(self, Ui.fb, Vector2(x + 24, 320), "NÄCHSTE ZIELE", 19, ORANGE); Ui.txt(self, Ui.fb, Vector2(x + pw - 24, 320), "%d von %d geschafft" % [game.got.size(), game.goals.size()], 18, Color(CREAM, .65), 2)
	for i in L.size(): _goal_row(L[i], Rect2(x + 24, 334 + i * 50, pw - 48, 46), k, false)

func _goal_row(g: Dictionary, r: Rect2, k: float, boxed := true) -> void:
	var ok: bool = game.got.has(g.id); var p := hud.progress(g); var cy := r.get_center().y
	if boxed: Ui.box(self, r, Color(ORANGE, .20 * k) if ok else Color(CREAM, .065 * k), 0, 8)
	Ui.check(self, Vector2(r.position.x + 24, cy), 12, ok, k); var many: bool = p[1] > 1 and not ok; var x := r.position.x + 50; var wd := r.end.x - x - 16; var cnt := ("%d/%d" % p if p[1] < 1000 else "%d %%" % int(100.0 * p[0] / p[1])) if many else ""; var cw := Ui.w(Ui.fb, cnt, 17) + 14 if many else 0.0
	var s: String = g.text; Ui.txt(self, Ui.fs, Vector2(x, cy + (1 if many else 7)), s, Ui.fit(Ui.fs, s, 20, wd - cw, 13), Color(CREAM, k * (1.0 if ok else .88)))
	if many: Ui.bar(self, Rect2(x, cy + 11, wd - cw, 5), float(p[0]) / p[1], ORANGE); Ui.txt(self, Ui.fb, Vector2(r.end.x - 16, cy + 7), cnt, 17, Color(CREAM, .8 * k), 2)

func _p_ziele(W: float, H: float) -> void:
	var n: int = game.goals.size(); var g: int = game.got.size(); var c := Vector2(W - M - 30, 70); Ui.txt(self, Ui.fa, Vector2(M + 250, 98), "%d von %d" % [g, n], 34, ORANGE); var rows := ceili(n / 2.0); var gp := 8.0; var h := minf(54.0, (H - 230) / rows - gp); var cw := (W - 2 * M - 18) / 2; c = c
	for i in n: var r := Rect2(M + (i / rows) * (cw + 18), 132 + (i % rows) * (h + gp), cw, h); _goal_row(game.goals[i], r, _in(i % rows))

func album_pct() -> int:
	var a := 0; var b := 0
	for k: Array in game.level.album(): a += game.count_of(k[0]); b += game.total_of(k[0])
	return int(100.0 * a / maxi(b, 1))

func _p_album(W: float, H: float) -> void:
	Ui.txt(self, Ui.fa, Vector2(M + 262, 98), "%d %%" % album_pct(), 34, ORANGE); var k := Ui.ease_out((t - .08) * 5.0); var y0 := 192.0
	match tab:
		0:
			var fk: Array = game.level.floors().keys(); var fn: Array = game.level.short_floors(); var L: Array = game.level.album().slice(0, 4); var pw := W - 2 * M; var x1 := M + 330; var cw := (pw - 350) / fk.size(); var rh := minf(84.0, (H - y0 - 150) / L.size())
			for i in fk.size(): Ui.txt(self, Ui.fb, Vector2(x1 + cw * (i + .5), y0 + 14), fn[i], Ui.fit(Ui.fb, fn[i], 18, cw - 8), Color(CREAM, .65 * k), 1)
			for j in L.size():
				var y := y0 + 30 + j * rh; var a: int = game.count_of(L[j][0]); var b: int = game.total_of(L[j][0]); Ui.box(self, Rect2(M, y, pw, rh - 10), Color(CREAM, .065 * k), 0, 9); var cy := y + (rh - 10) * .5; Ui.ring(self, Vector2(M + 42, cy), 22, float(a) / b, Ui.GREEN if a == b else ORANGE, 6); Ui.txt(self, Ui.fb, Vector2(M + 82, cy - 1), L[j][1], 23, Color(CREAM, k)); Ui.txt(self, Ui.fs, Vector2(M + 82, cy + 21), "%d von %d" % [a, b], 17, Color(CREAM, .6 * k))
				for i in fk.size():
					var n := 0; var m := 0
					for p in game.level.pickups:
						if p.kind == L[j][0] and game.level.floor_of(p.pos) == fk[i]: m += 1; n += int(game.found.has(L[j][0] + ":" + p.letter))
					var cx := x1 + cw * (i + .5)
					if m == 0: Ui.txt(self, Ui.fb, Vector2(cx, cy + 8), "–", 22, Color(CREAM, .25 * k), 1)
					else: Ui.txt(self, Ui.fb, Vector2(cx, cy + 4), "%d/%d" % [n, m], 21, Color(Ui.GREEN if n == m else CREAM, k), 1); Ui.bar(self, Rect2(cx - 28, cy + 13, 56, 5), float(n) / m, Ui.GREEN if n == m else ORANGE)
		1, 2:
			var S: Array = game.level.data.secrets if tab == 1 else game.level.data.gaps; var kd := "secret:" if tab == 1 else "gap:"; var cols := 2 if tab == 1 else 4; var rows := ceili(S.size() / float(cols)); var gp := 8.0; var cw := (W - 2 * M - gp * (cols - 1)) / cols; var h := minf(52.0, (H - y0 - 116) / rows - gp)
			for i in S.size():
				var q: Dictionary = S[i]; var ok: bool = game.found.has(kd + q.name); var r := Rect2(M + (i / rows) * (cw + gp), y0 + (i % rows) * (h + gp), cw, h); Ui.box(self, r, Color(ORANGE, .20 * k) if ok else Color(CREAM, .06 * k), 0, 7); Ui.check(self, Vector2(r.position.x + 20, r.get_center().y), 9, ok, k); var s: String = q.name if ok or tab == 2 else "Noch nicht entdeckt"; var pt := "" if tab == 1 else Ui.num(q.pts); var pw := Ui.w(Ui.fs, pt, 15) + 14 if pt else 0.0
				Ui.txt(self, Ui.fs, Vector2(r.position.x + 38, r.get_center().y + 7), s, Ui.fit(Ui.fs, s, 19, cw - 48 - pw), Color(CREAM, (1.0 if ok else .58) * k))
				if pt: Ui.txt(self, Ui.fs, Vector2(r.end.x - 10, r.get_center().y + 6), pt, 15, Color(ORANGE, .8 * k), 2)

## [Tasten, Gamepad, Finger, Name, Erklärung]
const HELP := [
	[[["←", "→"], ["Stick"], ["Stick"], "Lenken", "In der Luft: drehen. Zusätzlich Q und E"], [["Leertaste"], ["A"], ["OLLIE"], "Ollie", "Antippen oder halten und loslassen: länger halten springt höher"], [["J", "+", "↑"], ["X"], ["FLIP"], "Fliptrick", "Mit Richtung kombinieren. Springt am Boden von selbst ab"], [["L", "+", "↑"], ["B"], ["GRAB"], "Grab", "Halten, vor der Landung loslassen. Auch kurz vor der Kante drückbar"], [["K"], ["Y"], ["GRIND"], "Grind", "Halten: springt von selbst auf die nächste Kante oder Stange"], [["Shift"], ["RT"], ["MANUAL"], "Manual", "Auf zwei Rollen balancieren, auch mit hoch-runter"], [["↓"], ["Stick"], ["Stick"], "Bremsen", "Enger lenken und langsamer werden"], [["Tab"], ["Back"], [], "Nächste Ziele", "Halten blendet die offenen Ziele ein"]],
	[[["Shift"], ["RT"], ["MANUAL"], "Combo halten", "Nach der Landung Manual, solange der grüne Balken läuft"], [["Q", "/", "E"], ["LB"], [], "Revert", "Nach der Landung aus der Rampe: Combo läuft weiter"], [["K"], ["Y"], ["GRIND"], "Lip-Trick", "Oben am Coping halten"], [["K"], ["Y"], ["GRIND"], "Wallride", "In der Luft neben einer Wand halten"], [["↑"], ["Stick"], ["Stick"], "Aufs Deck", "Am Coping hoch halten, statt in die Rampe zurückzufallen"], [["→", "↓", "+", "L"], ["B"], ["GRAB"], "Special-Grab", "Wenn die Special-Leiste voll ist"], [["←", "→", "+", "J"], ["X"], ["FLIP"], "Special-Flip", "Wenn die Special-Leiste voll ist"], [["↑", "↓", "+", "L"], ["B"], ["GRAB"], "McTwist", "Wenn die Special-Leiste voll ist"]],
	[[["↑", "/", "↓"], ["Stick"], ["Stick"], "Auto, Wagen, Kutsche", "Hineinrollen, dann Gas und Bremse. L hupt, Leertaste springt ab"], [["↑", "/", "↓"], ["Stick"], ["Stick"], "Flugzeug, Shuttle, Teppich", "Hineinrollen. Hoch steigt, runter sinkt, Leertaste springt ab"], [["Leertaste"], ["A"], ["OLLIE"], "Fallschirm", "Ab 8 m Höhe in der Luft drücken, dann lenken und bremsen"], [["L"], ["B"], ["GRAB"], "Achterbahn", "In den vorderen Wagen rollen. L hebt die Hände, Leertaste springt ab"], [["↑", "↓", "←", "→"], ["Stick"], ["Stick"], "Krane", "In Korb oder Greifer rollen, dann schwenken, heben und senken"], [["↑"], ["Stick"], ["Stick"], "Aufzug, Lüfter, Trampolin", "Einfach drauffahren. Im Aufzug fährt hoch sofort los"], [["Leertaste"], ["A"], ["OLLIE"], "Jetpack", "Am Gestell abholen, dann in der Luft halten für Schub"], [["←", "/", "→"], ["Stick"], ["Stick"], "Rohrpost", "An der Röhrenwand herumlaufen, Leertaste wechselt die Seite"], [["↑", "↓", "←", "→"], ["Stick"], ["Stick"], "Kronleuchter", "Hineinspringen, im Takt Schwung holen, Leertaste springt ab"], [["Leertaste"], ["A"], ["OLLIE"], "Burgkanone", "Hineinrollen, mit den Pfeilen zielen, Leertaste feuert"]],
	[[["Esc"], ["Start"], [], "Pause", "Unterbricht den Run"], [["R"], [], [], "Neustart", "Startet den Run sofort neu"], [["M"], [], [], "Musik an / aus", "Lautstärke in den Optionen"], [["N"], [], [], "Nächster Titel", "Springt zum nächsten Lied"], [["C"], [], [], "Halfpipe-Kamera", "Wechselt zwischen Seite und Verfolger"]]]
func _p_steuerung(W: float, H: float) -> void:
	var L: Array = HELP_STADT if tab == 2 and game.level.abenteuer() else HELP[tab]; var k := Ui.ease_out((t - .08) * 5.0); var rows := ceili(L.size() / 2.0); var gp := 12.0; var cw := (W - 2 * M - gp) / 2; var h := minf(94.0, (H - 292) / rows - gp)
	for i in L.size():
		var q: Array = L[i]; var r := Rect2(M + (i % 2) * (cw + gp), 188 + (i / 2) * (h + gp), cw, h); Ui.box(self, r, Color(CREAM, .065 * k), 0, 9); var ks: Array = q[2] if small() and q[2] else (q[1] if hud.pad and q[1] else q[0]); Ui.keys(self, Vector2(r.position.x + 18, r.get_center().y - 19), ks, 36, hud.pad, k)
		var x := r.position.x + 196; var wd := r.end.x - x - 14; var two := Ui.w(Ui.fs, q[4], 18) > wd; Ui.txt(self, Ui.fb, Vector2(x, r.get_center().y - (14 if two else 5)), q[3], 22, Color(ORANGE, k)); draw_multiline_string(Ui.fs, Vector2(x, r.get_center().y + (9 if two else 21)), q[4], HORIZONTAL_ALIGNMENT_LEFT, wd, 18, 2, Color(CREAM, .85 * k))

func _cover(tex: Texture2D, r: Rect2, col := Color.WHITE) -> void:
	if tex == null: draw_rect(r, Color(.2, .18, .16)); return
	var s := tex.get_size(); var a := r.size.x / r.size.y; var src := Rect2(Vector2.ZERO, s)
	if s.x / s.y > a: src.size.x = s.y * a; src.position.x = (s.x - src.size.x) * .5
	else: src.size.y = s.x / a; src.position.y = (s.y - src.size.y) * .5
	draw_texture_rect_region(tex, r, src, col)

func _card(o: Dictionary, r: Rect2, g: float, k: float) -> void:
	r = r.grow(g * 7); var w: Dictionary = game.worlds.get(o.id, {}); if o.id == game.world: w = {score = game.best_score, got = game.got}
	Ui.box(self, r.grow(4), Color(INK, k), 0, 10, 0, Color.WHITE, 10); _cover(thumb(o.id), r, Color(1, 1, 1, k) * lerpf(.62, 1.0, g)); var gh := r.size.y * .62; var a := Color(INK, 0); var b := Color(INK, .94 * k); draw_polygon(PackedVector2Array([Vector2(r.position.x, r.end.y - gh), Vector2(r.end.x, r.end.y - gh), r.end, Vector2(r.position.x, r.end.y)]), PackedColorArray([a, a, b, b]))
	Ui.box(self, r.grow(3), Color(0, 0, 0, 0), 0, 8, 4, Color(ORANGE, g)); var nm: String = game.WORLDS[o.id]; var i := nm.find(" "); var l1 := nm if i < 0 else nm.left(i); var l2 := "" if i < 0 else nm.substr(i + 1); var x := r.position.x + 16; var iw := r.size.x - 32
	Ui.txt(self, Ui.fs, Vector2(x, r.end.y - 104), l1 if l2 else "Das erste Level", 18, Color(CREAM, .8 * k)); var ttl := l2 if l2 else l1; Ui.txt(self, Ui.fa, Vector2(x, r.end.y - 68), ttl.to_upper(), Ui.fit(Ui.fa, ttl.to_upper(), 32, iw), Color(CREAM, k))
	var n: int = w.get("got", {}).size(); Ui.bar(self, Rect2(x, r.end.y - 50, iw, 7), n / 18.0, ORANGE); Ui.txt(self, Ui.fb, Vector2(x, r.end.y - 18), "%d/18 Ziele" % n, 17, Color(CREAM, .85 * k)); Ui.txt(self, Ui.fb, Vector2(r.end.x - 16, r.end.y - 18), Ui.num(int(w.get("score", 0))) if w.get("score", 0) > 0 else "neu", 17, Color(ORANGE, k), 2)
	if o.id == game.world: Ui.box(self, Rect2(x - 2, r.position.y + 14, 72, 27), ORANGE, .12, 5); Ui.txt(self, Ui.fb, Vector2(x + 34, r.position.y + 33), "Aktiv", 16, INK, 1)

func _p_welten(W: float, H: float) -> void:
	_head("LEVEL WÄHLEN", W); var ks: Array = game.levels(); var i := sel if sel < ks.size() else _last; var y: float = it[ks.size() - 1].r.end.y + 48; Ui.txt(self, Ui.fa, Vector2(W / 2, y), game.WORLDS[ks[i]], 34, ORANGE, 1); Ui.txt(self, Ui.fs, Vector2(W / 2, y + 34), INFO[ks[i]], 21, CREAM, 1)

func _p_over(W: float, H: float) -> void:
	_head(game.level.over_word(), W); var k := _in(1); Ui.txt(self, Ui.fs, Vector2(M + 2, 150), "Punkte", 20, Color(CREAM, .65)); Ui.txt(self, Ui.fa, Vector2(M, 240), Ui.num(int(round(over_n))), 92, ORANGE); var nw := Ui.w(Ui.fa, Ui.num(int(round(over_n))), 92)
	if game.combo.score > hud.old_best and game.combo.score > 0 and t > .9: var p := 1.0 + .4 * (1.0 - Ui.ease_out((t - .9) * 4.0)); draw_set_transform(Vector2(M + nw + 110, 208), -.10, Vector2.ONE * p); Ui.box(self, Rect2(-82, -25, 164, 50), Ui.GOLD, .12, 7); Ui.txt(self, Ui.fa, Vector2(0, 11), "REKORD!", 30, INK, 1); draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	elif hud.old_best > 0: Ui.txt(self, Ui.fs, Vector2(M + 2, 272), "Bestleistung " + Ui.num(maxi(game.best_score, hud.old_best)), 20, Color(CREAM, .7))
	var S := _run_stats(); var tw := (W - 2 * M - 4 * 12) / 5
	for i in 5: var q := _in(i + 2); var r := Rect2(M + i * (tw + 12), 296, tw, 92); Ui.box(self, r, Color(CREAM, .075 * q), 0, 9); _stat(r.position + Vector2(18, 30), S[i][0], S[i][1], 34)
	var x := M + 430; var pw := W - M - x; var f: Array[String] = hud.fresh; var y := 432.0
	if f: Ui.txt(self, Ui.fb, Vector2(x, y), "IN DIESEM RUN GESCHAFFT", 19, ORANGE); y += 14
	for s in f.slice(0, 2): Ui.box(self, Rect2(x, y, pw, 42), Color(ORANGE, .20 * k), 0, 8); Ui.check(self, Vector2(x + 24, y + 21), 11, true); Ui.txt(self, Ui.fs, Vector2(x + 48, y + 28), s + ("   und %d weitere" % (f.size() - 2) if s == f[1] and f.size() > 2 else "") if f.size() > 1 else s, 20, CREAM); y += 48
	y += 24 if f else 0; Ui.txt(self, Ui.fb, Vector2(x, y), "ALS NÄCHSTES", 19, Color(CREAM, .7)); y += 14
	for g: Dictionary in hud.next_goals(clampi(int((H - 90 - y) / 50), 0, 4)): _goal_row(g, Rect2(x, y, pw, 44), k); y += 50

func _p_laden(W: float, H: float) -> void:
	var id: String = game.loading_id if game.loading_id != "" else game.world; _cover(thumb(id), Rect2(0, 0, W, H), Color(.62, .62, .62)); draw_polygon(PackedVector2Array([Vector2(0, H * .35), Vector2(W, H * .35), Vector2(W, H), Vector2(0, H)]), PackedColorArray([Color(INK, 0), Color(INK, 0), Color(INK, .95), Color(INK, .95)]))
	Ui.txt(self, Ui.fa, Vector2(M, H - 170), String(game.WORLDS[id]).to_upper(), 72, CREAM); Ui.txt(self, Ui.fs, Vector2(M + 2, H - 128), INFO[id], 22, Color(CREAM, .85)); Ui.bar(self, Rect2(M, H - 98, W - 2 * M, 12), ld_k, ORANGE); Ui.txt(self, Ui.fb, Vector2(M, H - 52), ld_s, 20, ORANGE); Ui.txt(self, Ui.fs, Vector2(W - M, H - 52), "Tipp: " + (HINTS_STADT if id == "stadt" else HINTS)[ld_tip], 20, Color(CREAM, .8), 2)
