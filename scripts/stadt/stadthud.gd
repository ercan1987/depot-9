class_name StadtHud
extends CanvasLayer
## Anzeige im Adventure: Minikarte, Auftrag, Geld, Uhr, Gespräche, Handy-Karte, Listen (Laden, Taxi, Zuhause), Knöpfe für den Finger
var stadt: Stadt
var game: Node3D
var v: Control
var karte: Texture2D
var geld_t := 0.0
var geld_d := 0
var gross := false
var karte_zh := 31.0
var li := {}                   ## offene Liste {titel, z, i}
var bl := 0.0                  ## Schwarzblende 0..1
var bl_z := 0.0
var bl_ruf := Callable()
var weiss := 0.0
var sprueche: Array[Dictionary] = []
var ab_t := -1.0
var ziel_eigen := Vector3.INF
var wahl := 0
var finger := {}
var zeigen_t := 0.0
const C := Ui.CREAM
const O := Ui.ORANGE
const MW := 1100.0
const MH := 800.0
func _ready() -> void:
	layer = 2; process_mode = Node.PROCESS_MODE_ALWAYS; v = Control.new(); v.set_anchors_preset(Control.PRESET_FULL_RECT); v.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(v); v.draw.connect(_malen); karte = load("res://assets/stadt/karte.webp")
func auf() -> bool: return not li.is_empty() or gross
func _process(dt: float) -> void:
	var an: bool = stadt.lebt and game.mode == "free" and game.level == stadt; v.visible = an or bl > 0
	geld_t = maxf(0, geld_t - dt); weiss = maxf(0, weiss - dt * 1.6); hi_t = maxf(0, hi_t - dt); zeigen_t += dt; bl = move_toward(bl, bl_z, dt * 2.6)
	if bl >= 1.0 and bl_ruf.is_valid(): var r := bl_ruf; bl_ruf = Callable(); r.call(); bl_z = 0.0
	for s in sprueche: s.t -= dt
	sprueche = sprueche.filter(func(s: Dictionary) -> bool: return s.t > 0)
	if ab_t >= 0: ab_t += dt; if ab_t > 26.0: ab_t = -1.0
	if an: game.inp.enabled = not auf() and stadt.gesch.rede.is_empty() and bl_z <= 0.0
	v.queue_redraw()
func blende(r: Callable) -> void: bl_z = 1.0; bl_ruf = r; li = {}
var hi_t := 0.0
var hi_s := ""
func hilfe(s: String) -> void: hi_t = 9.0; hi_s = s   ## Bedienhinweis unten im Bild
func blitz() -> void: weiss = 1.0; Sfx.play("foto", -3)
func spruch(p: Vector3, t: String) -> void: sprueche.append({p = p, t = 1.8, s = t}); if sprueche.size() > 4: sprueche.pop_front()
func abspann() -> void: ab_t = 0.0
func liste(titel: String, z: Array) -> void: var i: int = li.i if li and li.titel == titel else 0; li = {titel = titel, z = z, i = mini(i, z.size() - 1)}; Sfx.play("ui", -10)
func zu() -> void: li = {}; gross = false; Sfx.play("ui", -12, .8)
func taxi(a: Verkehr.Auto) -> void:
	var Z := []; var p: Vector3 = stadt.sk.position; var ge := stadt.gesch; var L := []
	if ge.ziele: L.append(["Zum Auftrag", ge._naechstes(p)])
	for q: Array in [["Nach Hause", "zuhause"], ["Schulhof", "schulhof"], ["Marktplatz", "markt"], ["Stadtpark, Brunnen", "brunnen"], ["Museum", "museum"], ["Bankplatz", "bank"], ["Skatepark", "skatepark"], ["Lichtermeile", "kreuzung"], ["Hubschrauberplatz", "heli"], ["Bootsanleger", "anleger"], ["Seebrücke", "pier"], ["Kirchplatz", "kirche"]]: L.append([q[0], ge.orte[q[1]]])
	for q: Array in L:
		var d: float = p.distance_to(q[1]); if d < 40.0: continue
		var kost := int(3 + d * .025); Z.append({text = q[0], rechts = "%d $" % kost, zu = false, ruf = _fahrt.bind(q[1], kost, d)})
	a.v = 0.0; liste("TAXI · WOHIN?", Z)
func _fahrt(z: Vector3, kost: int, d: float) -> void:
	if stadt.gesch.stand.geld < kost: game.hud.msg("Das reicht nicht fürs Taxi", Color(1, .6, .5)); Sfx.play("nein", -8); return
	blende(func() -> void:
		stadt.gesch.geld(-kost); var g := _gehweg(z); if stadt.sk.st != Skater.S.FOOT: stadt.absteigen()
		stadt.sk.position = g; stadt.sk.vel = Vector3.ZERO; stadt.fuss.boden = true; stadt.stunde += d / 900.0; stadt.sk._snap_vis(); stadt.game.cam.snap(); stadt.sicher = g)
func _gehweg(z: Vector3) -> Vector3:   ## freier Platz nahe am Ziel
	for r: float in [2.5, 4.5, 7.0, 10.0]:
		for i in 10: var a := TAU * i / 10; var p := z + Vector3(cos(a), 0, sin(a)) * r; var h: Dictionary = stadt.sk.ray(p + Vector3.UP * 5.0, p - Vector3.UP * 3.0, 1); if h and h.normal.y > .9 and absf(h.position.y - minf(z.y, 2.0)) < 1.5 and stadt.sk.ray(h.position + Vector3.UP, h.position + Vector3.UP * 4.0, 1).is_empty(): return h.position
	return Vector3(z.x, .2, z.z)

# ================================================================ Eingabe
func _unhandled_input(e: InputEvent) -> void:
	if not stadt.lebt or game.mode != "free" or game.level != stadt: return
	var k := 0
	if e is InputEventKey and e.pressed: k = e.physical_keycode; if e.echo and not k in [KEY_UP, KEY_DOWN]: return
	elif e is InputEventJoypadButton and e.pressed: k = {JOY_BUTTON_A: KEY_ENTER, JOY_BUTTON_Y: KEY_F, JOY_BUTTON_B: KEY_ESCAPE, JOY_BUTTON_DPAD_UP: KEY_UP, JOY_BUTTON_DPAD_DOWN: KEY_DOWN, JOY_BUTTON_BACK: KEY_TAB}.get(e.button_index, 0)
	if k == 0: return
	var war := true
	if stadt.gesch.rede:
		if k in [KEY_F, KEY_ENTER, KEY_SPACE, KEY_KP_ENTER]: stadt.gesch.weiter()
		else: war = k == KEY_TAB
	elif li:
		match k:
			KEY_UP, KEY_W: li.i = posmod(li.i - 1, li.z.size()); Sfx.play("ui", -14, 1.2)
			KEY_DOWN, KEY_S: li.i = posmod(li.i + 1, li.z.size()); Sfx.play("ui", -14, 1.2)
			KEY_ENTER, KEY_F, KEY_SPACE, KEY_KP_ENTER: _nimm(li.i)
			KEY_ESCAPE, KEY_TAB, KEY_B: zu()
	elif gross:
		var L := _kartenziele()
		match k:
			KEY_UP, KEY_W: wahl = posmod(wahl - 1, L.size()); Sfx.play("ui", -14, 1.2)
			KEY_DOWN, KEY_S: wahl = posmod(wahl + 1, L.size()); Sfx.play("ui", -14, 1.2)
			KEY_ENTER, KEY_F, KEY_SPACE: ziel_eigen = L[wahl][1] if ziel_eigen != L[wahl][1] else Vector3.INF; Sfx.play("ding", -8)
			KEY_X: stadt.gesch.abbrechen()
			_: zu()
	elif k == KEY_TAB: gross = true; wahl = 0; Sfx.play("ui", -8)
	else: war = false
	if war: get_viewport().set_input_as_handled()
func _nimm(i: int) -> void:
	li.i = i; var z: Dictionary = li.z[i]; if z.zu: li = {}
	(z.ruf as Callable).call()
func _input(e: InputEvent) -> void:   ## Finger und Maus
	if not stadt.lebt or game.mode != "free" or game.level != stadt: return
	if e is InputEventMouseMotion and e.button_mask & MOUSE_BUTTON_MASK_RIGHT: game.cam.yaw -= e.relative.x * .006
	var p := Vector2.INF
	if e is InputEventScreenTouch:
		if e.pressed: p = e.position
		else:
			if finger.has(e.index): var t: Dictionary = game.inp.touch; t[finger[e.index]] = false; finger.erase(e.index)
			return
	elif e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT and not game.hud.touch.on: p = e.position
	if p == Vector2.INF: return
	p = v.get_viewport_transform().affine_inverse() * p if false else p
	if stadt.gesch.rede: stadt.gesch.weiter(); get_viewport().set_input_as_handled(); return
	if li:
		for i in li.z.size(): if _zeile(i).has_point(p): _nimm(i); get_viewport().set_input_as_handled(); return
		if not _lrect().has_point(p): zu()
		get_viewport().set_input_as_handled(); return
	if gross:
		var LK := _kartenziele(); var nz := clampi(int((p.y - 92.0 + karte_zh * .72) / karte_zh), 0, LK.size() - 1)
		if p.x < 330 and p.y > 66 and p.y < 92.0 + LK.size() * karte_zh: wahl = nz; ziel_eigen = LK[nz][1] if ziel_eigen != LK[nz][1] else Vector3.INF; Sfx.play("ding", -8)
		elif p.x < 330 and p.y > v.size.y - 50 and stadt.gesch.aktiv: stadt.gesch.abbrechen()
		else: gross = false
		get_viewport().set_input_as_handled(); return
	if game.hud.touch.on and e is InputEventScreenTouch:
		for k: String in ["akt", "brett", "karte"]:
			if _knopf(k).distance_to(p) < 46.0:
				get_viewport().set_input_as_handled(); if k == "karte": gross = true; return
				finger[e.index] = k; game.inp.touch[k] = true; return

# ================================================================ Zeichnen
func _malen() -> void:
	var W := v.size.x; var H := v.size.y; var ge := stadt.gesch
	if stadt.lebt and game.mode == "free":
		_welt(W, H); if not gross: _mini(W, H)
		_kopf(W); _auftrag(W); if not auf() and ge.rede.is_empty(): _hinweis(W, H)
		if game.hud.touch.on: _knoepfe()
		if gross: _karte(W, H)
		if li: _liste()
		if ge.rede: _rede(W, H)
		if ge.spiel: _spiel(W, H)
	if weiss > 0: v.draw_rect(Rect2(0, 0, W, H), Color(1, 1, 1, weiss))
	if bl > 0: v.draw_rect(Rect2(0, 0, W, H), Color(.02, .02, .025, smoothstep(0, 1, bl)))
	if ab_t >= 0: _abspann(W, H)
func _kopf(W: float) -> void:
	var st: Dictionary = stadt.gesch.stand; var g := "%s $" % Ui.num(int(st.get("geld", 0))); var wd := Ui.w(Ui.fa, g, 34) + 40; var x := W - 26 - wd - (74 if game.hud.touch.on else 0); Ui.box(v, Rect2(x, 20, wd, 48), Color(Ui.INK, .66), .12, 8); Ui.txt(v, Ui.fa, Vector2(x + wd / 2, 56), g, 34, Color(.72, 1, .62) if geld_t <= 0 else Ui.GOLD, 1)
	if geld_t > 0: Ui.txt(v, Ui.fa, Vector2(x + wd / 2, 96 + (2.2 - geld_t) * 8), "%+d $" % geld_d, 24, Color(Ui.GREEN if geld_d > 0 else Ui.RED, clampf(geld_t, 0, 1)), 1, 6)
	var h := int(stadt.stunde); var u := "%02d:%02d" % [h, int((stadt.stunde - h) * 60) / 10 * 10]; Ui.box(v, Rect2(x - 104, 24, 94, 40), Color(Ui.INK, .55), .12, 8); Ui.txt(v, Ui.fb, Vector2(x - 57, 52), u, 24, C, 1)
	if stadt.ride != "": var t := "%d km/h" % int(stadt.ride_speed() * 3.6); var H := v.size.y; Ui.txt(v, Ui.fa, Vector2(W - 30 - (0 if not game.hud.touch.on else 300), H - 34), t, 44, C, 2, 8)
	if stadt.ride == "heli": Ui.txt(v, Ui.fb, Vector2(W - 30 - (0 if not game.hud.touch.on else 300), v.size.y - 88), "Höhe %d m" % int(stadt.wagen.p.y), 22, C, 2, 6)
func _auftrag(W: float) -> void:
	var ge := stadt.gesch; var x := 24.0; var y := 20.0
	if ge.aktiv.is_empty():
		var n: Array = ge.offene(); if n: Ui.txt(v, Ui.fb, Vector2(x, y + 104), "%s wartet: %s" % [n[0].von, n[0].titel], 20, Color(C, .92), 0, 6)
		return
	var s: Dictionary = ge.aktiv.s[ge.schritt]; var t: String = s.get("text", "Sprich mit %s" % s.get("wer", "")); if ge.rede and s.t == "rede": return
	var zl := ""
	if s.t in ["liefern", "sammle"]: zl = "%d/%d" % [ge.sz.start - ge.ziele.size(), ge.sz.start]
	elif s.t == "rennen": zl = "%d/%d" % [ge.sz.k, ge.sz.start]
	elif s.t == "summe": zl = "%s / %s" % [Ui.num(int(ge.sz.punkte)), Ui.num(s.p)] if ge.sz.laeuft else "Roll los, dann startet die Zeit"
	elif s.t == "taxi": zl = "%d/%d" % [ge.sz.k, s.n]; t = "Steig in das Taxi (F)" if stadt.wagen == null else ("Fahr zum Ziel und halte an" if ge.sz.get("drin", false) else "Hol den Fahrgast ab")
	y += 92; var wd := maxf(Ui.w(Ui.fb, t, 21), Ui.w(Ui.fa, ge.aktiv.titel, 20)) + 40; Ui.box(v, Rect2(x, y, wd, 84 if zl else 62), Color(Ui.INK, .66), 0, 8); Ui.box(v, Rect2(x, y, 5, 84 if zl else 62), O, 0, 2); Ui.txt(v, Ui.fa, Vector2(x + 18, y + 26), ge.aktiv.titel, 20, O); Ui.txt(v, Ui.fb, Vector2(x + 18, y + 51), t, 21, C)
	if zl: Ui.txt(v, Ui.fb, Vector2(x + 18, y + 75), zl, 19, Color(C, .8))
	if ge.sz.get("zeit", 0.0) > 0 and (s.t != "summe" or ge.sz.laeuft): var z: float = ge.sz.zeit; var hot := z < 10; Ui.box(v, Rect2(W / 2 - 74, 16, 148, 46), Color(Ui.INK, .7) if not hot else Color(.45, .08, .05, .8), .12, 8); Ui.txt(v, Ui.fa, Vector2(W / 2, 52), "%d:%04.1f" % [int(z) / 60, fmod(z, 60.0)], 34, C if not hot else Color(1, .7, .6), 1)
func _hinweis(W: float, H: float) -> void:
	if hi_t > 0 and not game.hud.touch.on: var a := clampf(hi_t, 0, 1); var hw := Ui.w(Ui.fb, hi_s, 19) + 36; Ui.box(v, Rect2(W / 2 - hw / 2 + 40, H - 42, hw, 32), Color(Ui.INK, .66 * a), 0, 7); Ui.txt(v, Ui.fb, Vector2(W / 2 + 40, H - 20), hi_s, 19, Color(C, a), 1)
	if stadt.angebot and not game.hud.touch.on:
		var t: String = stadt.angebot.text; var wd := Ui.w(Ui.fb, t, 24) + 76; var x := W / 2 - wd / 2; var y := H - (186 if game.combo.active() else 104); Ui.box(v, Rect2(x, y, wd, 48), Color(Ui.INK, .78), .0, 10, 1, Color(O, .8)); Ui.keys(v, Vector2(x + 12, y + 8), ["Y"] if game.hud.pad else ["F"], 32, game.hud.pad, 1.0); Ui.txt(v, Ui.fb, Vector2(x + 58, y + 33), t, 24, C)
func _knopf(k: String) -> Vector2: return {akt = Vector2(v.size.x - 300, v.size.y - 84), brett = Vector2(v.size.x - 300, v.size.y - 176), karte = Vector2(214, 46)}[k]
func _knoepfe() -> void:
	for k: String in ["akt", "brett", "karte"]:
		if k == "akt" and stadt.angebot.is_empty(): continue
		var p := _knopf(k); v.draw_circle(p, 40 if k != "karte" else 28, Color(O, .85) if k == "akt" else Color(Ui.INK, .6), true, -1, true); Ui.txt(v, Ui.fa, p + Vector2(0, 7), {akt = "TUN", brett = "BRETT" if stadt.sk.st == Skater.S.FOOT else "RUNTER", karte = "KARTE"}[k], 16, C, 1)
		if k == "akt": var tw := Ui.w(Ui.fb, stadt.angebot.text, 19) + 26; Ui.box(v, Rect2(p.x - 50 - tw, p.y - 17, tw, 34), Color(Ui.INK, .75), 0, 8); Ui.txt(v, Ui.fb, Vector2(p.x - 50 - tw / 2, p.y + 7), stadt.angebot.text, 19, C, 1)
## Weltpunkt auf dem Bildschirm
func _schirm(p: Vector3) -> Vector2:
	var c: Camera3D = game.cam; return Vector2.INF if c.is_position_behind(p) else c.unproject_position(p)
func _welt(W: float, H: float) -> void:
	var ge := stadt.gesch; var c := stadt.ort()
	for s in sprueche: var q := _schirm(s.p); if q != Vector2.INF: var a := clampf(s.t * 2.0, 0, 1); var wd := Ui.w(Ui.fb, s.s, 19) + 22; Ui.box(v, Rect2(q.x - wd / 2, q.y - 34, wd, 30), Color(.97, .95, .9, .92 * a), 0, 9); Ui.txt(v, Ui.fb, q + Vector2(0, -12), s.s, 19, Color(Ui.INK, a), 1)
	if ge.rede: return
	for n: String in ge.figuren:
		var F: Dictionary = ge.figuren[n]; var d: float = F.p.distance_to(c); if d > 34.0: continue
		var q := _schirm(F.p + Vector3.UP * 2.05); if q == Vector2.INF: continue
		var a := clampf((34.0 - d) / 10.0, 0, 1); Ui.txt(v, Ui.fb, q, n, 19, Color(C, a), 1, 6)
	var Z: Array = []
	if ge.aktiv: if ge.ziele: Z.append([ge._naechstes(c), O])
	else: for a: Dictionary in ge.offene(): Z.append([ge.auftrag_ort(a), Ui.GOLD])
	if ziel_eigen != Vector3.INF: Z.append([ziel_eigen, Ui.BLUE]); if ziel_eigen.distance_to(c) < 9.0: ziel_eigen = Vector3.INF
	for z: Array in Z:
		var p: Vector3 = z[0]; var d := p.distance_to(c); if d < 3.0: continue
		var q := _schirm(p + Vector3.UP * (2.5 if d < 60 else 4.0)); var rand := q == Vector2.INF or q.x < 50 or q.x > W - 50 or q.y < 130 or q.y > H - 120
		if rand:
			var l: Vector3 = game.cam.global_transform.affine_inverse() * p; var r := Vector2(l.x, -l.y); if l.z > 0: r = Vector2(l.x, absf(l.y) + 1.0); r = r.normalized() if r.length() > .01 else Vector2.DOWN
			var m := Vector2(W / 2, H / 2); var k := minf((W / 2 - 60) / maxf(absf(r.x), .01), (H / 2 - 135) / maxf(absf(r.y), .01)); q = m + r * k; Ui.arrow(v, q, 15, r.angle(), z[1])
		else: v.draw_colored_polygon(PackedVector2Array([q + Vector2(-11, -26), q + Vector2(11, -26), q + Vector2(0, -8)]), z[1]); v.draw_circle(q + Vector2(0, -30), 11, z[1], true, -1, true); v.draw_circle(q + Vector2(0, -30), 4.5, Ui.INK, true, -1, true)
		Ui.txt(v, Ui.fb, q + Vector2(0, 14 if not rand else 34), "%d m" % int(d), 18, C, 1, 6)
static func uv(p: Vector3) -> Vector2: return Vector2((p.x + MW / 2) / MW, (p.z + MH / 2) / MH)
func _punkte() -> Array:   ## Zeichen auf der Karte: [Ort, Farbe, Größe]
	var ge := stadt.gesch; var L := []
	for k: String in ["zuhause", "brettladen", "kleider"]: L.append([ge.orte[k], Color(.95, .95, .9), 4.0])
	for e in stadt.verkehr.eigene: L.append([e.p, Color(.5, .85, 1), 3.5])
	if ge.aktiv: for z in ge.ziele: L.append([z, O, 6.5])
	else: for a: Dictionary in ge.offene(): L.append([ge.auftrag_ort(a), Ui.GOLD, 6.5])
	if ziel_eigen != Vector3.INF: L.append([ziel_eigen, Ui.BLUE, 6.0])
	return L
func _mini(W: float, H: float) -> void:
	var tch: bool = game.hud.touch.on; var r := 92.0 if not tch else 66.0; var m := Vector2(28 + r, H - 28 - r) if not tch else Vector2(28 + r, 262.0 + r); var c := stadt.ort(); var cy: float = game.cam.yaw; var mst := .62 if stadt.ride == "" else .36; var rot := cy + PI; var P := PackedVector2Array(); var U := PackedVector2Array()
	v.draw_circle(m, r + 5, Color(Ui.INK, .8), true, -1, true)
	for i in 40: var a := TAU * i / 40; var d := Vector2(cos(a), sin(a)) * r; P.append(m + d); var w := (d / mst).rotated(-rot); U.append(uv(c + Vector3(w.x, 0, w.y)))
	v.draw_colored_polygon(P, Color(1.15, 1.15, 1.15), U, karte)
	for q: Array in _punkte():
		var d := Vector2(q[0].x - c.x, q[0].z - c.z).rotated(rot) * mst; var weit := d.length() > r - 7; if weit: if q[2] < 5: continue ; d = d.normalized() * (r - 7)
		v.draw_circle(m + d, q[2] + 1.5, Ui.INK, true, -1, true); v.draw_circle(m + d, q[2], q[1], true, -1, true)
	var f := stadt.sk.fwd if stadt.wagen == null else stadt.wagen.dir(); var fw := Vector2(f.x, f.z).rotated(rot).angle(); Ui.arrow(v, m, 13, fw, Ui.INK); Ui.arrow(v, m, 9.5, fw, C); var nd := Vector2(0, -1).rotated(rot) * (r - 1); v.draw_circle(m + nd, 10, Ui.INK, true, -1, true); Ui.txt(v, Ui.fb, m + nd + Vector2(0, 6), "N", 15, O, 1)
	if not tch: Ui.keys(v, m + Vector2(r - 26, r - 12), ["Tab"], 22, false, .9)
func _kartenziele() -> Array:
	var ge := stadt.gesch; var L := []
	if ge.aktiv and ge.ziele: L.append([ge.aktiv.titel, ge._naechstes(stadt.ort()), O])
	else: for a: Dictionary in ge.offene(): L.append(["%s: %s" % [a.von, a.titel], ge.auftrag_ort(a), Ui.GOLD])
	for q: Array in [["Zuhause", "zuhause"], ["Brettladen", "brettladen"], ["Kleiderladen", "kleider"], ["Luis' Hotdogs", "imbiss"], ["Schulhof", "schulhof"], ["Parkbrunnen", "brunnen"], ["Museum", "museum"], ["Bankplatz", "bank"], ["Skatepark", "skatepark"], ["Kirchplatz", "kirche"], ["Baustelle", "baustelle"], ["Lagerhof", "lager"], ["Garten mit Miniramp", "garten"], ["Taxistand", "taxistand"], ["Bootsanleger", "anleger"], ["Hubschrauber", "heli"], ["Seebrücke (Angeln)", "pier"]]: L.append([q[0], ge.orte[q[1]], C])
	return L
func _karte(W: float, H: float) -> void:
	v.draw_rect(Rect2(0, 0, W, H), Color(.03, .04, .06, .88)); var sp := 330.0; var k := minf((W - sp - 80) / MW, (H - 130) / MH); var g := Vector2(MW, MH) * k; var o := Vector2(sp + 40 + (W - sp - 80 - g.x) / 2, 78 + (H - 130 - g.y) / 2); Ui.box(v, Rect2(o - Vector2(6, 6), g + Vector2(12, 12)), Color(C, .9), 0, 6); v.draw_texture_rect(karte, Rect2(o, g), false); Ui.txt(v, Ui.fa, Vector2(36, 58), "NEW FORK CITY", 42, C); var T := func(p: Vector3) -> Vector2: return o + uv(p) * g
	for b: Array in stadt.welt.info.orte.ubf: var q: Vector2 = T.call(Vector3(b[1], 0, b[2])); v.draw_circle(q, 8, Ui.INK, true, -1, true); v.draw_circle(q, 6.5, Color(.2, .75, .4), true, -1, true); Ui.txt(v, Ui.fb, q + Vector2(0, 4), "U", 10, C, 1)
	for h in Verkehr.HALT.size(): var q: Vector2 = T.call(stadt.verkehr.halt_ort(h)); v.draw_circle(q, 4.5, Color(.25, .5, .95), true, -1, true)
	for a in stadt.verkehr.autos: if a.typ == "Bus": var q: Vector2 = T.call(a.pos); Ui.box(v, Rect2(q - Vector2(5, 4), Vector2(10, 8)), Color(.45, .7, 1), 0, 2)
	for q: Array in _punkte(): var p: Vector2 = T.call(q[0]); v.draw_circle(p, q[2] + 2, Ui.INK, true, -1, true); v.draw_circle(p, q[2] + .5, q[1], true, -1, true)
	for n: Array in [["Stadtpark", -60, -205], ["Bankenviertel", 60, 280], ["Lichtermeile", 180, 100], ["Backsteinviertel", -300, 5], ["Westend", -300, -200], ["Oberstadt", 200, -230], ["Hafen", 372, -100], ["Markt", 0, 96]]: Ui.txt(v, Ui.fa, T.call(Vector3(n[1], 0, n[2])), n[0].to_upper(), int(15 * k + 8), Color(1, 1, 1, .82), 1, 6)
	var me: Vector2 = T.call(stadt.ort()); var f := stadt.sk.fwd if stadt.wagen == null else stadt.wagen.dir(); var pu := 1.0 + .25 * sin(zeigen_t * 5.0); v.draw_circle(me, 15 * pu, Color(O, .35), true, -1, true); Ui.arrow(v, me, 15, Vector2(f.x, f.z).angle(), Ui.INK); Ui.arrow(v, me, 11, Vector2(f.x, f.z).angle(), C)
	var L := _kartenziele(); wahl = mini(wahl, L.size() - 1); var y := 92.0; var zh := minf(31.0, (H - 230.0) / L.size()); karte_zh = zh
	for i in L.size():
		var an := i == wahl; if an: Ui.box(v, Rect2(28, y - zh * .72, sp - 10, zh), Color(O, .95), .1, 5); var q: Vector2 = T.call(L[i][1]); v.draw_arc(q, 13, 0, TAU, 28, O, 3, true)
		if ziel_eigen == L[i][1]: v.draw_circle(Vector2(sp, y - 6), 6, Ui.BLUE, true, -1, true)
		Ui.txt(v, Ui.fb, Vector2(42, y), L[i][0], Ui.fit(Ui.fb, L[i][0], int(zh * .64), sp - 50), Ui.INK if an else L[i][2]); y += zh
	var ge := stadt.gesch; Ui.txt(v, Ui.fs, Vector2(42, H - 96), "Goldrollen %d/%d   Wände %d/%d" % [ge.rollen_n(), ge.rollen.size(), ge.tags.filter(func(q: Dictionary) -> bool: return ge.stand.funde.has(q.id)).size(), ge.tags.size()], 19, Color(C, .85)); Ui.txt(v, Ui.fs, Vector2(42, H - 70), "Aufträge %d/%d" % [ge.stand.fertig.size(), ge.AUF.size()], 19, Color(C, .85))
	Ui.txt(v, Ui.fs, Vector2(42, H - 30), ("Pfeile wählen · F Ziel setzen · X Auftrag abbrechen · Tab zurück" if not game.hud.touch.on else ("Auftrag abbrechen" if ge.aktiv else "Ziel antippen · Karte antippen schließt")), 19, Color(C, .8))
func _lrect() -> Rect2: var n: int = li.z.size(); var h := 84.0 + n * 44.0; return Rect2(v.size.x / 2 - 270, maxf(v.size.y / 2 - h / 2, 20), 540, h)
func _zeile(i: int) -> Rect2: var r := _lrect(); return Rect2(r.position.x + 14, r.position.y + 68 + i * 44, r.size.x - 28, 40)
func _liste() -> void:
	var r := _lrect(); Ui.box(v, r, Color(Ui.INK, .92), 0, 12, 1, Color(C, .2), 12); Ui.txt(v, Ui.fa, r.position + Vector2(26, 46), li.titel, 30, O); Ui.txt(v, Ui.fb, r.position + Vector2(r.size.x - 26, 44), "%s $" % Ui.num(int(stadt.gesch.stand.geld)), 22, Color(.72, 1, .62), 2)
	for i in li.z.size(): var q := _zeile(i); var an: bool = i == li.i; Ui.box(v, q, Color(O, .95) if an else Color(1, 1, 1, .05), .08, 6); Ui.txt(v, Ui.fb, q.position + Vector2(20, 28), li.z[i].text, 23, Ui.INK if an else C); Ui.txt(v, Ui.fb, q.position + Vector2(q.size.x - 20, 28), li.z[i].rechts, 20, Ui.INK if an else Color(C, .75), 2)
func _rede(W: float, H: float) -> void:
	var ge := stadt.gesch; var z: Array = ge.rede[ge.rede_i]; var wd := minf(W - 80, 860); var x := W / 2 - wd / 2; var y := H - 218.0; Ui.box(v, Rect2(x, y, wd, 176), Color(Ui.INK, .90), 0, 14, 1, Color(C, .18), 12); var nw := Ui.w(Ui.fa, z[0], 26) + 44; Ui.box(v, Rect2(x + 22, y - 22, nw, 44), O if z[0] != "Du" else Ui.BLUE, .12, 7); Ui.txt(v, Ui.fa, Vector2(x + 22 + nw / 2, y + 10), z[0], 26, Ui.INK, 1)
	var t: String = z[1]; var n := int(ge.rede_t * 48.0); var zl := ""; var yy := y + 62.0; var ges := 0
	for w: String in t.split(" "):
		if Ui.w(Ui.fs, zl + w, 25) > wd - 70: Ui.txt(v, Ui.fs, Vector2(x + 34, yy), zl.substr(0, maxi(n - ges, 0)), 25, C); ges += zl.length(); yy += 34; zl = ""
		zl += w + " "
	Ui.txt(v, Ui.fs, Vector2(x + 34, yy), zl.substr(0, maxi(n - ges, 0)), 25, C)
	var a := .6 + .4 * sin(zeigen_t * 6.0)
	if n < t.length(): return
	if game.hud.touch.on: Ui.txt(v, Ui.fb, Vector2(x + wd - 26, y + 160), "Tippen", 18, Color(C, a), 2)
	else: Ui.keys(v, Vector2(x + wd - 58, y + 134), ["A"] if game.hud.pad else ["F"], 30, game.hud.pad, a)
func _spiel(W: float, H: float) -> void:
	var s: Dictionary = stadt.gesch.spiel
	if s.art == "korb": Ui.txt(v, Ui.fa, Vector2(W / 2, 108), "%d   ·   0:%02d" % [s.n, int(maxf(s.t, 0))], 36, C, 1, 8); if not s.flug: var d: Vector3 = s.k - stadt.sk.position; var z := clampf(.30 + Vector2(d.x, d.z).length() * .062, .3, 1.0); var r := Rect2(W / 2 - 160, H - 190, 320, 18); Ui.bar(v, r, s.kraft / 1.15, O, Color(Ui.INK, .8)); v.draw_rect(Rect2(r.position.x + r.size.x * z * .92 / 1.15, r.position.y - 5, r.size.x * z * .16 / 1.15, 28), Color(Ui.GREEN, .75))
	elif s.art == "angel" and s.biss > 0: Ui.txt(v, Ui.fa, Vector2(W / 2, H * .4), "BISS!", 70, Ui.GOLD, 1, 12)
func _abspann(W: float, H: float) -> void:
	var a := clampf(ab_t * .8, 0, 1) * clampf((26.0 - ab_t) * .7, 0, 1); v.draw_rect(Rect2(0, 0, W, H), Color(.02, .02, .03, .62 * a)); var y := H * .9 - ab_t * 34.0
	for z: Array in [["VOM NOBODY ZUM PROFI", 60, O], ["", 30, C], ["New Fork City sagt danke", 30, C], ["Mia · Frau Okoro · Luis · Falk", 26, C], ["Vera · Herr Klotz · Rudi · Käpt'n Jale · Nora", 26, C], ["", 40, C], ["Die Stadt bleibt offen.", 30, Ui.GOLD], ["Taxischichten, Pakete, Zeitfahrten, Goldrollen, Wände:", 24, C], ["alles wartet, so lange du willst.", 24, C], ["", 40, C], ["DEPOT 9", 56, C]]: Ui.txt(v, Ui.fa, Vector2(W / 2, y), z[0], z[1], Color(z[2], a), 1, 8); y += z[1] * 1.5
