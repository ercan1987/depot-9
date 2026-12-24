class_name TouchPad
extends Control
## Touch-Steuerung: links Richtungsfeld, rechts fünf Knöpfe

var hud: Hud
var on := false
var ids := {}
var stick_id := -1
var stick := Vector2.ZERO
const B := {jump = [Vector2(-112, -66), "OLLIE"], flip = [Vector2(-196, -138), "FLIP"], grab = [Vector2(-48, -150), "GRAB"], grind = [Vector2(-122, -224), "GRIND"], man = [Vector2(-212, -44), "MANUAL"]}

func _ready() -> void: set_anchors_and_offsets_preset(PRESET_FULL_RECT); mouse_filter = MOUSE_FILTER_IGNORE; on = DisplayServer.is_touchscreen_available() and (OS.has_feature("web_android") or OS.has_feature("web_ios") or OS.has_feature("mobile"))
func _bp(k: String) -> Vector2: return size + (B[k][0] as Vector2)
func _sc() -> Vector2: return Vector2(130, size.y - 130)

func _input(e: InputEvent) -> void:
	if not on or not visible: return
	if e is InputEventScreenTouch:
		var p: Vector2 = e.position
		if e.pressed:
			if p.distance_to(Vector2(size.x - 40, 44)) < 44: hud.game.pause(true); return
			for k: String in B:
				if p.distance_to(_bp(k)) < 52: ids[e.index] = k; _push(); return
			if p.x < size.x * .45: stick_id = e.index; _stick(p)
		else:
			ids.erase(e.index)
			if e.index == stick_id: stick_id = -1; stick = Vector2.ZERO
		_push()
	elif e is InputEventScreenDrag and e.index == stick_id: _stick(e.position); _push()

func _stick(p: Vector2) -> void: var d := (p - _sc()) / 72.0; stick = d.limit_length(1.0) if d.length() > .28 else Vector2.ZERO
func _push() -> void:
	var t := {dir = stick}
	for i: int in ids: t[ids[i]] = true
	hud.game.inp.touch = t; queue_redraw()

func _process(_d: float) -> void:
	if visible: queue_redraw()
const COL := {jump = Color(.36, .74, .32), flip = Color(.27, .52, .90), grab = Color(.86, .30, .26), grind = Color(.95, .72, .20), man = Color(.62, .42, .85)}
func _draw() -> void:
	var c := _sc(); draw_circle(c, 86, Color(Ui.INK, .42), true, -1, true); draw_arc(c, 86, 0, TAU, 48, Color(Ui.CREAM, .35), 2, true)
	for a: float in [0.0, PI * .5, PI, -PI * .5]: Ui.arrow(self, c + Vector2.from_angle(a) * 66, 9, a, Color(Ui.CREAM, .55))
	draw_circle(c + stick * 50, 34, Color(Ui.ORANGE, .85) if stick != Vector2.ZERO else Color(Ui.CREAM, .55), true, -1, true)
	for k: String in B:
		var p := _bp(k); var h: bool = k in ids.values(); var r := 44.0 if not h else 40.0; draw_circle(p, r, Color(COL[k], .95 if h else .50), true, -1, true); draw_arc(p, r, 0, TAU, 40, Color(Ui.CREAM, .9 if h else .55), 2.5, true); Ui.txt(self, Ui.fa, p + Vector2(0, 7), B[k][1], 18 if k != "man" else 15, Color.WHITE, 1, 4)
	var q := Vector2(size.x - 44, 46); draw_circle(q, 27, Color(Ui.INK, .6), true, -1, true); Ui.box(self, Rect2(q + Vector2(-10, -11), Vector2(7, 22)), Ui.CREAM, 0, 2); Ui.box(self, Rect2(q + Vector2(3, -11), Vector2(7, 22)), Ui.CREAM, 0, 2)
