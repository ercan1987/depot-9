class_name TouchPad
extends Control
## Touch-Steuerung: links Richtungsfeld, rechts fünf Knöpfe

var hud: Hud
var on := false
var ids := {}
var stick_id := -1
var stick := Vector2.ZERO
const B := {jump = [Vector2(-108, -62), "OLLIE"], flip = [Vector2(-186, -128), "FLIP"], grab = [Vector2(-40, -138), "GRAB"], grind = [Vector2(-116, -206), "GRIND"], man = [Vector2(-202, -42), "MANUAL"]}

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
				if p.distance_to(_bp(k)) < 48: ids[e.index] = k; _push(); return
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
func _draw() -> void:
	var c := _sc(); draw_circle(c, 82, Color(0, 0, 0, .28)); draw_arc(c, 82, 0, TAU, 40, Color(1, 1, 1, .35), 2, true); draw_circle(c + stick * 48, 32, Color(1, 1, 1, .45))
	for k: String in B:
		var p := _bp(k); var h: bool = k in ids.values(); draw_circle(p, 41, Color(1, .55, .16, .75) if h else Color(0, 0, 0, .36)); draw_arc(p, 41, 0, TAU, 32, Color(1, 1, 1, .5), 2, true); hud._txt(self, hud.fa, p + Vector2(0, 7), B[k][1], 18 if k != "man" else 16, Color(1, 1, 1, .95), 1)
	var q := Vector2(size.x - 40, 44); draw_circle(q, 24, Color(0, 0, 0, .35)); draw_rect(Rect2(q + Vector2(-8, -9), Vector2(5, 18)), Color.WHITE); draw_rect(Rect2(q + Vector2(3, -9), Vector2(5, 18)), Color.WHITE)
