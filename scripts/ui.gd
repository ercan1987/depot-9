class_name Ui
extends RefCounted
## Gemeinsame Zeichenhilfen für Anzeige und Menüs: Farben, Schrägflächen, Balken, Tasten, Häkchen

const CREAM := Color(.96, .93, .84)
const ORANGE := Color(1.0, .55, .16)
const GOLD := Color(1.0, .83, .28)
const GREEN := Color(.55, .92, .50)
const BLUE := Color(.55, .85, 1.0)
const RED := Color(1.0, .34, .26)
const INK := Color(.055, .050, .048)
static var fa: Font = load("res://assets/fonts/Anton.ttf")
static var fb: Font = load("res://assets/fonts/BarlowB.ttf")
static var fs: Font = load("res://assets/fonts/BarlowSB.ttf")
static var grip: Texture2D = load("res://assets/ui/grip.png")
static var _sb := {}

static func num(n: int) -> String:
	var s := str(absi(n)); var o := ""
	for i in s.length():
		o += s[i]
		if (s.length() - i - 1) % 3 == 0 and i < s.length() - 1: o += "."
	return ("-" if n < 0 else "") + o

## Pfeilzeichen fehlen in den Schriften und im Browser gibt es keinen Ersatz: Wörter daraus machen
static func worte(s: String) -> String:
	if not (s.contains("▲") or s.contains("▼") or s.contains("◀") or s.contains("▶")): return s
	return s.replace("◀ ▶", "links/rechts").replace("▲ ▼", "hoch/runter").replace("▲", "hoch").replace("▼", "runter").replace("◀", "links").replace("▶", "rechts")
static func w(f: Font, s: String, sz: int) -> float: s = worte(s); return f.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, sz).x
## al: 0 links, 1 mittig, 2 rechts; out = Umriss
static func txt(c: CanvasItem, f: Font, p: Vector2, s: String, sz: int, col: Color, al := 0, out := 0) -> void:
	s = worte(s)
	if al: p.x -= w(f, s, sz) * al * .5
	if out: c.draw_string_outline(f, p, s, HORIZONTAL_ALIGNMENT_LEFT, -1, sz, out, Color(INK, col.a * .85))
	c.draw_string(f, p, s, HORIZONTAL_ALIGNMENT_LEFT, -1, sz, col)
## Größte Schrift, mit der der Text in die Breite passt
static func fit(f: Font, s: String, sz: int, width: float, lo := 12) -> int:
	while sz > lo and w(f, s, sz) > width: sz -= 1
	return sz

## Glatte Fläche: Schräge, runde Ecken, Rahmen, Schatten
static func box(c: CanvasItem, r: Rect2, col: Color, skew := 0.0, rad := 5, border := 0, bcol := Color.WHITE, shadow := 0) -> void:
	if r.size.x < 1 or r.size.y < 1: return
	var key := [col.to_rgba32(), skew, rad, border, bcol.to_rgba32(), shadow]; var s: StyleBoxFlat = _sb.get(key)
	if s == null:
		if _sb.size() > 500: _sb.clear()
		s = StyleBoxFlat.new(); s.bg_color = col; s.skew = Vector2(skew, 0); s.set_corner_radius_all(rad); s.set_border_width_all(border); s.border_color = bcol; s.anti_aliasing = true; s.shadow_size = shadow; s.shadow_color = Color(0, 0, 0, .45 * col.a); s.draw_center = col.a > 0.0; _sb[key] = s
	c.draw_style_box(s, r)
static func panel(c: CanvasItem, r: Rect2, a := .78, skew := 0.0) -> void: box(c, r, Color(INK, a), skew, 8, 1, Color(CREAM, .13 * a))
static func bar(c: CanvasItem, r: Rect2, k: float, col: Color, back := Color(1, 1, 1, .14)) -> void:
	var rad := int(r.size.y * .5); box(c, r, back, 0.0, rad)
	if k > .001: box(c, Rect2(r.position, Vector2(maxf(r.size.x * clampf(k, 0, 1), r.size.y), r.size.y)), col, 0.0, rad)
static func ring(c: CanvasItem, p: Vector2, r: float, k: float, col: Color, wd := 6.0) -> void:
	c.draw_arc(p, r, 0, TAU, 48, Color(1, 1, 1, .14), wd, true)
	if k > .001: c.draw_arc(p, r, -PI * .5, -PI * .5 + TAU * clampf(k, 0, 1), 48, col, wd, true)
static func check(c: CanvasItem, p: Vector2, r: float, on: bool, a := 1.0) -> void:
	if on: c.draw_circle(p, r, Color(ORANGE, a), true, -1, true); c.draw_polyline(PackedVector2Array([p + Vector2(-.44, .02) * r, p + Vector2(-.10, .38) * r, p + Vector2(.50, -.36) * r]), Color(INK, a), r * .26, true)
	else: c.draw_arc(p, r - 1, 0, TAU, 28, Color(CREAM, .45 * a), 2, true)
static func arrow(c: CanvasItem, p: Vector2, r: float, dir: float, col: Color) -> void:
	var d := Vector2.from_angle(dir); var s := d.orthogonal(); c.draw_colored_polygon(PackedVector2Array([p + d * r, p - d * r * .6 + s * r * .85, p - d * r * .6 - s * r * .85]), col)

const ARROWS := {"←": PI, "→": 0.0, "↑": -PI * .5, "↓": PI * .5}
const PAD := {A = Color(.36, .74, .32), B = Color(.86, .30, .26), X = Color(.27, .52, .90), Y = Color(.95, .75, .22)}
static func key_w(s: String, h := 30.0) -> float: return h if ARROWS.has(s) or s.length() == 1 else w(fb, s, int(h * .52)) + h * .62
## Eine Taste (bzw. Knopf am Gamepad) zeichnen, liefert die Breite
static func key(c: CanvasItem, p: Vector2, s: String, h := 30.0, pad := false, a := 1.0) -> float:
	var kw := key_w(s, h)
	if pad and PAD.has(s): c.draw_circle(p + Vector2(h, h) * .5, h * .5, Color(PAD[s], a), true, -1, true); txt(c, fb, p + Vector2(h * .5, h * .70), s, int(h * .60), Color(1, 1, 1, a), 1); return kw
	box(c, Rect2(p + Vector2(0, 3), Vector2(kw, h)), Color(.42, .39, .34, a), 0, 6); box(c, Rect2(p, Vector2(kw, h)), Color(CREAM, a), 0, 6)
	if ARROWS.has(s): arrow(c, p + Vector2(kw, h) * .5, h * .24, ARROWS[s], Color(INK, a))
	else: txt(c, fb, p + Vector2(kw * .5, h * .69), s, int(h * (.58 if s.length() == 1 else .52)), Color(INK, a), 1)
	return kw
## Tastenfolge: „+“ und „/“ stehen als Zeichen dazwischen
static func keys(c: CanvasItem, p: Vector2, a: Array, h := 30.0, pad := false, al := 1.0) -> float:
	var x := p.x
	for s: String in a:
		if s in ["+", "/", "·"]: txt(c, fb, Vector2(x + 1, p.y + h * .70), s, int(h * .6), Color(CREAM, .6 * al)); x += w(fb, s, int(h * .6)) + 7
		else: x += key(c, Vector2(x, p.y), s, h, pad, al) + 5
	return x - p.x
static func ease_out(t: float) -> float: t = clampf(t, 0, 1); return 1.0 - pow(1.0 - t, 3.0)
