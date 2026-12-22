class_name Controls
extends Node
## Eingabe (Tastatur, Gamepad, Touch) mit Puffern für Arcade-Gefühl

var dir := Vector2.ZERO        ## x rechts, y runter
var spin := 0.0                ## Schultertasten
var jump_down := false
var flip_press := false
var grab_press := false
var grab_held := false
var grind_held := false
var grind_buf := 0.0
var grind_press := false
var grind_t := 0.0             ## wie lange Grind schon gehalten wird
var revert := false
var enabled := true
var touch := {}                ## von Touch-Oberfläche gesetzt
var bot := {}                  ## für automatische Tests
var _flip_t := 0.0
var _gp_t := 0.0
var _grab_t := 0.0
var _man := 0
var _man_t := 0.0
var _hist: Array = []          ## [Richtung, Zeit]
var _last := 0
var _prev := {}
var _rev_t := 0.0

func _ready() -> void: process_physics_priority = -10

func _key(a: Array) -> bool:
	for k: int in a:
		if Input.is_physical_key_pressed(k): return true
	return false
func _pad(b: int) -> bool:
	for d in Input.get_connected_joypads():
		if Input.is_joy_button_pressed(d, b): return true
	return false

func _physics_process(dt: float) -> void:
	var v := Vector2.ZERO; var b := {jump = false, flip = false, grab = false, grind = false, l = false, r = false, man = false}
	if enabled:
		v.x = float(_key([KEY_RIGHT, KEY_D])) - float(_key([KEY_LEFT, KEY_A])); v.y = float(_key([KEY_DOWN, KEY_S])) - float(_key([KEY_UP, KEY_W]))
		for d in Input.get_connected_joypads():
			var s := Vector2(Input.get_joy_axis(d, JOY_AXIS_LEFT_X), Input.get_joy_axis(d, JOY_AXIS_LEFT_Y))
			if s.length() > .35: v += s.normalized() * clampf((s.length() - .25) / .6, 0, 1)
		v.x += float(_pad(JOY_BUTTON_DPAD_RIGHT)) - float(_pad(JOY_BUTTON_DPAD_LEFT)); v.y += float(_pad(JOY_BUTTON_DPAD_DOWN)) - float(_pad(JOY_BUTTON_DPAD_UP))
		b.jump = _key([KEY_SPACE, KEY_KP_2]) or _pad(JOY_BUTTON_A); b.flip = _key([KEY_J, KEY_KP_4]) or _pad(JOY_BUTTON_X); b.grab = _key([KEY_L, KEY_KP_6]) or _pad(JOY_BUTTON_B); b.grind = _key([KEY_K, KEY_I, KEY_KP_8]) or _pad(JOY_BUTTON_Y)
		b.man = _key([KEY_SHIFT, KEY_O]) or _pad(JOY_BUTTON_RIGHT_STICK)
		for d in Input.get_connected_joypads():
			if Input.get_joy_axis(d, JOY_AXIS_TRIGGER_RIGHT) > .5: b.man = true
		b.l = _key([KEY_Q, KEY_KP_7]) or _pad(JOY_BUTTON_LEFT_SHOULDER); b.r = _key([KEY_E, KEY_KP_9]) or _pad(JOY_BUTTON_RIGHT_SHOULDER)
		if touch:
			v += touch.get("dir", Vector2.ZERO)
			for k: String in b: b[k] = b[k] or touch.get(k, false)
		if bot:
			v = bot.get("dir", Vector2.ZERO)
			for k: String in b: b[k] = bot.get(k, false)
	dir = Vector2(clampf(v.x, -1, 1), clampf(v.y, -1, 1)); spin = float(b.r) - float(b.l); jump_down = b.jump; grab_held = b.grab; grind_held = b.grind
	if b.flip and not _prev.get("flip", false): flip_press = true; _flip_t = .40
	if b.grab and not _prev.get("grab", false): grab_press = true; _grab_t = .40
	grind_t = grind_t + dt if b.grind else 0.0; _gp_t -= dt
	if _gp_t < 0: grind_press = false
	if b.man and not _prev.get("man", false): _man = -1 if dir.y < -.5 else 1; _man_t = .9
	if b.grind and not _prev.get("grind", false): grind_buf = .45; grind_press = true; _gp_t = .12
	elif b.grind and grind_buf > 0: grind_buf = maxf(grind_buf - dt * .35, 0)
	else: grind_buf = maxf(grind_buf - dt, 0)
	if (b.l or b.r) and not (_prev.get("l", false) or _prev.get("r", false)): _rev_t = .42
	_rev_t -= dt; revert = _rev_t > 0; _flip_t -= dt; _grab_t -= dt; _man_t -= dt
	if _flip_t < 0: flip_press = false
	if _grab_t < 0: grab_press = false
	if _man_t < 0: _man = 0
	_prev = b
	var d8 := dir8()
	if d8 != _last:
		_last = d8
		if d8 != 0:
			var now := Time.get_ticks_msec() * .001
			if _hist and now - _hist[-1][1] < .45:
				if _hist[-1][0] == 1 and d8 == 5: _man = 1; _man_t = .8
				elif _hist[-1][0] == 5 and d8 == 1: _man = -1; _man_t = .8
			_hist.append([d8, now])
			if _hist.size() > 6: _hist.pop_front()

## Eingaben am Leben halten (z. B. Trick schon in der Rampe gedrückt)
func hold_buffers() -> void: _flip_t = maxf(_flip_t, .25); _grab_t = maxf(_grab_t, .25); _man_t = _man_t; grind_buf = maxf(grind_buf, .2) if grind_buf > 0 else 0.0

func dir8() -> int:
	if dir.length() < .4: return 0
	var a := int(round(atan2(dir.x, -dir.y) / (PI / 4))); return posmod(a, 8) + 1
func take_manual() -> int: var m := _man; _man = 0; return m
func peek_manual() -> int: return _man
func sequence(k: Array) -> bool:
	var n := _hist.size(); return n >= 2 and _hist[n - 1][0] == k[1] and _hist[n - 2][0] == k[0] and Time.get_ticks_msec() * .001 - _hist[n - 2][1] < .9
