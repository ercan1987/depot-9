class_name Skater
extends Node3D
## Skate-Physik: eigene Bewegungslogik auf Strahlen-Basis (kein RigidBody), damit sich alles direkt und arcade-mäßig anfühlt.

signal event(kind: String, value: Variant)

enum S { GROUND, AIR, VERT, GRIND, LIP, WALL, BAIL }

# --- Stellschrauben
const G := 14.0              ## Schwerkraft in der Luft
const G_VERT := 11.0         ## Schwerkraft über dem Coping (schwebender)
const G_SLOPE := 4.6         ## Schwerkraft auf Rampen (schwächer = mehr Flow)
const CRUISE := 7.8
const CROUCH := 10.2
const VMAX := 14.0
const OLLIE_MIN := 4.9
const OLLIE_MAX := 6.7
const SPIN := 7.2
const LAND_COS := 0.34       ## darunter: Sturz (quer gelandet)
const CLEAN_COS := 0.70      ## darunter: wacklig
const SNAP_R := 1.30         ## Rail-Magnet

var level: Level
var combo: Combo
var inp: Controls
var st := S.GROUND
var vel := Vector3.ZERO
var up := Vector3.UP
var fwd := Vector3.RIGHT
var switch := false
var surf := "concrete"
var active := true

var crouch_t := 0.0
var crouching := false
var steer := 0.0
var manual := 0              ## 0 aus, 1 Manual, -1 Nose Manual
var bal := 0.0
var bal_v := 0.0
var bal_t := 0.0
var bal_lock := false       ## Richtung vom Trick-Eingang noch gehalten -> zählt nicht als Balance
var air_t := 0.0
var spin_acc := 0.0
var spin_v := 0.0
var combo_from := 0
var trick := {}              ## laufender Lufttrick
var vert_n := Vector3.ZERO
var rail: Level.Rail
var rail_d := 0.0
var rail_v := 0.0
var rail_sign := 1.0
var rail_cool := 0.0
var last_rail := ""
var grind_dir := 0
var lip_name := ""
var wall_n := Vector3.ZERO
var wall_t := 0.0
var grace := -1.0
var bail_t := 0.0
var launch_pos := Vector3.ZERO
var launch_rail := false
var push_t := 0.0
var land_t := 0.0
var land_imp := 0.0
var revert_t := 0.0
var idle := 0.0
var from_vert := false
var stats := {}
var dir_lock := 0.0          ## Trick-Richtung gehalten: noch nicht als Drehung werten
var lock_dir := 0
var pop_done := false        ## Absprung am Coping schon genutzt
var up_hold := 0.0
var down_hold := 0.0
var clean := true
# Für ruckelfreie Darstellung zwischen den Physik-Schritten
var _p0 := Vector3.ZERO
var _u0 := Vector3.UP
var _f0 := Vector3.RIGHT
var _p1 := Vector3.ZERO
var _u1 := Vector3.UP
var _f1 := Vector3.RIGHT

func _ready() -> void: reset_stats()

func reset_stats() -> void:
	stats = {tricks = 0, grind_len = 0.0, max_air = 0.0, bails = 0}

func spawn(p: Vector3, d: Vector3) -> void:
	position = p; fwd = d.normalized(); up = Vector3.UP; vel = fwd * 1.5; st = S.GROUND; switch = false; manual = 0; trick = {}; grace = -1; bal = 0; crouching = false; crouch_t = 0; rail = null; rail_cool = 0; idle = 0; steer = 0; spin_v = 0; dir_lock = 0; _snap_vis()

## Blickrichtung des Boards (Nase), unabhängig von der Fahrtrichtung
func nose() -> Vector3: return -fwd if switch else fwd

func _snap_vis() -> void: _p0 = position; _p1 = position; _u0 = up; _u1 = up; _f0 = nose(); _f1 = _f0

## Geglättete Lage für Bild und Kamera: [Position, Hoch, Nase]
func vis() -> Array:
	var k := clampf(Engine.get_physics_interpolation_fraction(), 0, 1); var u := _u0.lerp(_u1, k).normalized(); var f := _f0.lerp(_f1, k)
	if f.length() < .2: f = _f1
	f = (f - u * f.dot(u)).normalized(); return [_p0.lerp(_p1, k), u, f]

func grounded() -> bool: return st == S.GROUND
func speed() -> float: return vel.length()
func right() -> Vector3: return fwd.cross(up).normalized()

func ray(a: Vector3, b: Vector3) -> Dictionary:
	var q := PhysicsRayQueryParameters3D.create(a, b); q.hit_back_faces = false; return get_world_3d().direct_space_state.intersect_ray(q)

func is_ramp(h: Dictionary) -> bool:
	return h and String(h.collider.get_meta("surf", "")).begins_with("ramp")

func _physics_process(dt: float) -> void:
	if not active or level == null: return
	_p0 = _p1; _u0 = _u1; _f0 = _f1
	rail_cool = maxf(0, rail_cool - dt); land_t += dt; revert_t = maxf(0, revert_t - dt); dir_lock = maxf(0, dir_lock - dt)
	if inp.dir8() != lock_dir: dir_lock = 0
	up_hold = up_hold + dt if inp.dir.y < -.6 else 0.0; down_hold = down_hold + dt if inp.dir.y > .5 else 0.0
	_jump_input(dt)
	match st:
		S.GROUND: _ground(dt)
		S.AIR: _air(dt)
		S.VERT: _vert(dt)
		S.GRIND: _grind(dt)
		S.LIP: _lip(dt)
		S.WALL: _wall(dt)
		S.BAIL:
			bail_t += dt
			if bail_t > 1.6 or (bail_t > .75 and (inp.jump_down or inp.flip_press)): event.emit("recover", null)
	_confine(); _p1 = position; _u1 = up; _f1 = nose()
	if position.y < -12 or position.length() > 140: event.emit("oob", null)

## Letzte Sicherung gegen Durchrutschen an Wandecken
func _confine() -> void:
	var lo := Vector2(-31.9, -18.9) if position.x < 32.0 else Vector2(32.0, -21.9); var hi := Vector2(32.6, 18.9) if position.x < 32.0 else Vector2(71.9, 21.9)
	if position.x < lo.x: position.x = lo.x; vel.x = maxf(vel.x, 0)
	elif position.x > hi.x: position.x = hi.x; vel.x = minf(vel.x, 0)
	if position.z < lo.y: position.z = lo.y; vel.z = maxf(vel.z, 0)
	elif position.z > hi.y: position.z = hi.y; vel.z = minf(vel.z, 0)

# ================================================================ Boden
func _jump_input(dt: float) -> void:
	if inp.jump_down: crouching = true; crouch_t += dt
	elif crouching:
		crouching = false; var p := clampf(crouch_t / .28, 0, 1); crouch_t = 0
		if st == S.GROUND: _ollie(p)
		elif st == S.VERT and air_t < .22 and not pop_done: _pop(p)     # knapp zu spät losgelassen zählt noch
		elif st == S.GRIND: _leave_rail(lerpf(OLLIE_MIN, OLLIE_MAX, .25 + .6 * p) * .85, true)
		elif st == S.LIP: _drop_in()
		elif st == S.WALL:
			vel += wall_n * 3.4 + Vector3.UP * 4.6; combo.add("Wallie", 150); _to_air(); Sfx.play("ollie")

func on_ramp() -> bool: return surf.begins_with("ramp") and up.y < .985

func _ollie(p: float) -> void:
	if on_ramp() and vel.y > .25: _pop(p); return      # in der Rampe: Schwung fürs Coping statt Absprung in die Mitte
	var j := lerpf(OLLIE_MIN, OLLIE_MAX, p); Sfx.play("ollie", 0, randf_range(.95, 1.06)); event.emit("ollie", p); manual = 0
	vel += (up * .35 + Vector3.UP * .65).normalized() * j; position += up * .03; _to_air()

## Extra-Höhe am Coping
func _pop(p: float) -> void:
	if pop_done: return
	pop_done = true; Sfx.play("ollie", -2, randf_range(1.0, 1.1)); event.emit("boost", p); var j := lerpf(2.6, 4.2, p)
	if st == S.VERT: vel.y += j
	else: vel += (Vector3.UP - up * up.y).normalized() * j

## Trick auf dem Boden gedrückt: automatisch abspringen bzw. bis zum Coping merken
func _auto_pop() -> void:
	if not (inp.flip_press or inp.grab_press or inp.grind_press): return
	if on_ramp():
		if vel.y > .4: inp.hold_buffers()
		return
	if inp.grind_press:
		var near := false
		for r in level.rails:
			var q := r.nearest(position + fwd * clampf(vel.length() * .22, .4, 1.8)); var h: float = q[2].y - position.y
			if h > -.2 and h < 1.5 and Vector2(q[2].x - position.x, q[2].z - position.z).length() < 2.4 and q[0] < 2.0: near = true; break
		if not near: return
		inp.grind_press = false; inp.grind_buf = .6
	elif manual == 0 and vel.length() < .8: return
	inp.hold_buffers(); var c := clampf(crouch_t / .28, .45, 1); crouching = false; crouch_t = 0; _ollie(c)

func _to_air() -> void:
	st = S.AIR; air_t = 0; spin_acc = 0; launch_pos = position; launch_rail = false; combo_from = combo.items.size(); from_vert = false; manual = 0; clean = true

func _ground(dt: float) -> void:
	var sp := vel.dot(fwd)
	if sp < -.25: fwd = -fwd; switch = not switch; sp = -sp
	var want: float = inp.dir.x
	steer = lerpf(steer, want, 1.0 - exp(-dt * 15.0))
	var turn := lerpf(3.5, 2.05, clampf(sp / 11.0, 0, 1)) * (.55 if manual else 1.0) * (1.3 if down_hold > .1 and manual == 0 else 1.0) * lerpf(.45, 1.0, clampf(up.y * 1.6 - .3, 0, 1))
	fwd = fwd.rotated(up, -steer * turn * dt * clampf(sp / 1.5 + .55, 0, 1)).normalized(); _line_help(dt, want, sp)
	# Kräfte
	var slope := Vector3.DOWN - up * Vector3.DOWN.dot(up); var a := slope.dot(fwd) * G_SLOPE; sp += a * dt
	var flat := up.y > .93; var brake: bool = down_hold > .14 and not crouching and manual == 0
	if manual:
		sp -= .30 * dt; _manual(dt, sp)
		if st == S.BAIL: return
	elif brake: sp = maxf(0, sp - 9.5 * dt) if flat else sp - signf(sp) * 3.0 * dt
	elif flat or up.y > .8:
		var tgt := CROUCH if crouching else CRUISE
		if land_t < .12: tgt = 0.0
		if sp < tgt: sp += (7.0 if not crouching else 5.5) * clampf((tgt - sp) / 2.2, .12, 1) * dt; push_t += dt
		else: sp -= (sp - tgt) * .22 * dt
	sp = clampf(sp - sp * .012 * dt, -VMAX, VMAX)
	if absf(sp) < .02: sp = 0
	vel = fwd * sp; idle = idle + dt if sp < .4 else 0.0
	if not on_ramp() or vel.y < 0: pop_done = false
	_manual_input(); _auto_pop()
	if st != S.GROUND: return
	# Hindernisse
	var step := vel * dt
	if sp > .05:
		for lat: float in [0.0, -.16, .16]:
			var o := position + up * .34 + right() * lat; var w := ray(o, o + fwd * (sp * dt + .34))
			if w and w.normal.dot(up) < .45 and not (is_ramp(w) and w.normal.dot(fwd) > -.93 and w.normal.y > .1):
				if _hit_crate(w): continue
				_bump(w.normal, sp); return
	var p1 := position + step; var h := ray(p1 + up * .55, p1 - up * lerpf(.38, .16, clampf((sp - 3) / 5, 0, 1)))
	if not h or h.normal.dot(up) < .5:
		position = p1; _launch(sp); return
	var n: Vector3 = h.normal; var fall := asin(clampf(n.dot(fwd), -1, 1))
	if fall > 0.0 and sp * fall > 1.15 and up.angle_to(n) > .10:
		position = p1; _launch(sp); return
	position = h.position; surf = h.collider.get_meta("surf", "concrete")
	up = up.slerp(n, 1.0 - exp(-dt * 26.0)).normalized() if up.angle_to(n) > .001 else n
	fwd = (fwd - up * fwd.dot(up)).normalized(); vel = fwd * sp
	# Combo abschließen, wenn kein Manual folgt
	if grace >= 0:
		grace -= dt
		if grace < 0 and manual == 0: _bank()

func _launch(sp: float) -> void:
	manual = 0
	var steep := up.y < .42 and vel.y > .5
	if steep:
		var r := _lip_near(1.0)
		if r and (up_hold < .35 or crouching or pop_done):
			rail = r[0]; rail_d = r[1]; vert_n = rail.inward(rail_d); var t := rail.dir(rail_d); rail_v = vel.dot(t)
			rail_v = signf(rail_v) * maxf(absf(rail_v) * (.45 if absf(inp.dir.x) < .3 else .75) - .3, 0)
			st = S.VERT; air_t = 0; spin_acc = 0; launch_pos = position; launch_rail = false; combo_from = combo.items.size(); from_vert = true; clean = true; up = vert_n; fwd = (fwd - up * fwd.dot(up)).normalized(); vel = t * rail_v + Vector3.UP * clampf(vel.y, 3.4, 9.0); event.emit("vert", null); return
		if r: # Ausstieg auf das Deck
			vel = Vector3.UP * minf(vel.y, 4.2) + -r[0].inward(r[1]) * 2.6
	_to_air()

## Spurhilfe: hält in Rampen die Falllinie und in der Halfpipe die Längsrichtung, solange man nicht lenkt
func _line_help(dt: float, want: float, sp: float) -> void:
	if absf(want) > .3 or sp < 1.0 or manual: return
	var tgt := Vector3.ZERO; var rate := 0.0
	if on_ramp():
		tgt = Vector3.UP - up * up.y; rate = 4.2 * clampf(1.0 - up.y, 0, .8) + .6
	elif absf(position.x) < 3.2 and position.z > 9.8 and position.z < 18.2: tgt = Vector3.RIGHT; rate = 2.6
	if tgt.length() < .05: return
	tgt = tgt.normalized(); tgt = tgt if tgt.dot(fwd) > 0 else -tgt
	if tgt.dot(fwd) < .70: return
	# leicht zur Mitte der Halfpipe zurückführen
	if absf(position.x) < 5.6 and position.z > 9.6 and position.z < 18.4: tgt = (tgt + (Vector3(0, 0, 14.0 - position.z) * .05)).normalized()
	var an := fwd.signed_angle_to(tgt, up); fwd = fwd.rotated(up, clampf(an, -rate * dt, rate * dt)).normalized()

func _bank() -> void:
	grace = -1
	if combo.active(): combo.bank()

func _hit_crate(w: Dictionary) -> bool:
	if w.collider.has_meta("crate"):
		if level.smash(w.collider.get_meta("crate"), vel): event.emit("crate", null)
		return true
	return false

func _bump(n: Vector3, sp: float) -> void:
	n = (n - up * n.dot(up)).normalized(); var head := -fwd.dot(n)
	if head > .92 and sp > 11.5: bail(); return
	if head > .7:
		vel = n * minf(sp * .3, 2.2); fwd = -fwd if head > .93 else (fwd - n * fwd.dot(n) + n * .4).normalized()
		if head > .93: switch = not switch
		if sp > 2.5: Sfx.play("bump", -4)
	else: fwd = (fwd - n * fwd.dot(n) * 1.08).normalized(); vel = fwd * sp * (1.0 - head * .22)
	fwd = (fwd - up * fwd.dot(up)).normalized()
	if manual and sp > 2.5: manual = 0; _bank()

func _manual_input() -> void:
	var m: int = inp.take_manual()
	if m != 0 and manual == 0 and up.y > .75 and vel.length() > 1.2:
		manual = m; bal = randf_range(-.08, .08); bal_v = 0; bal_t = 0; bal_lock = true; grace = -1; combo.add("Manual" if m > 0 else "Nose Manual", 100); Sfx.play("tick", -8); stats.tricks += 1

func _manual(dt: float, sp: float) -> void:
	bal_t += dt; combo.grow(95 * dt * (1 + sp * .06))
	if _balance(dt, inp.dir.y * manual, .50):
		if sp > 2.0: bail()
		else: manual = 0; _bank()
	elif sp < 1.0: manual = 0; _bank()

## Kippelige Balance; true = umgekippt
func _balance(dt: float, input: float, k: float) -> bool:
	if bal_lock:
		if absf(input) < .3 or bal_t > .55: bal_lock = false
		else: input = 0.0
	var d := k * (.7 + bal_t * .17)
	bal_v += (bal * 3.4 * d + sin(bal_t * 2.7 + bal_t * bal_t * .31) * .9 * d + input * 5.6) * dt; bal_v *= exp(-dt * 2.0); bal += bal_v * dt
	return absf(bal) >= 1.0

# ================================================================ Luft
## Zeit bis zur Landung (geschätzt)
func eta() -> float:
	if st == S.VERT: var h := maxf(position.y - rail.at(rail_d).y, 0); return (vel.y + sqrt(vel.y * vel.y + 2 * G_VERT * h)) / G_VERT
	var t := .8
	for k: float in [.12, .25, .4, .6]:
		var q := position + vel * k + Vector3.DOWN * G * k * k * .5
		if ray(position + Vector3.UP * .4, q): t = k; break
	return t

func _spin_input(dt: float, axis: Vector3) -> void:
	var k: String = trick.get("kind", ""); var s: float = clampf((0.0 if dir_lock > 0 else inp.dir.x) + inp.spin, -1, 1)
	spin_v = lerpf(spin_v, s * SPIN, 1.0 - exp(-dt * (13.0 if absf(s) > .1 else 9.0)))
	if k in ["spin", "mctwist"]: spin_v = (TAU * 2.5 if k == "spin" else TAU * 1.5) / trick.dur
	elif absf(s) < .15 and k == "":
		# Landehilfe: ohne Dreh-Eingabe richtet sich das Board zur Fahrtrichtung aus
		var d := Vector3.DOWN if st == S.VERT else Vector3(vel.x, 0, vel.z); d = d - axis * d.dot(axis)
		if d.length() > .8 or st == S.VERT:
			d = d.normalized(); d = d if d.dot(fwd) >= 0 else -d; var an := fwd.signed_angle_to(d, axis); var left := eta(); var rate := lerpf(12.0, 2.2, clampf((left - .12) / .5, 0, 1)); var step := clampf(an, -rate * dt, rate * dt)
			if absf(spin_v) < 2.5: fwd = fwd.rotated(axis, step).normalized(); spin_acc += step
	var a := -spin_v * dt; fwd = fwd.rotated(axis, a).normalized(); spin_acc += a

func _air(dt: float) -> void:
	air_t += dt; vel.y -= G * dt; stats.max_air = maxf(stats.max_air, air_t)
	_spin_input(dt, up); _tricks(dt)
	up = up.slerp(Vector3.UP, 1.0 - exp(-dt * 4.0)).normalized(); fwd = (fwd - up * fwd.dot(up)).normalized()
	if _try_grind(): return
	var p1 := position + vel * dt; var h2 := Vector3(vel.x, 0, vel.z); var hv := h2.length()
	if hv > .3:
		var o := position + Vector3.UP * .5; var w := ray(o, o + h2 * dt + h2 / hv * .32)
		if w and absf(w.normal.y) < .3 and not is_ramp(w):
			if _hit_crate(w): pass
			elif inp.grind_held and vel.dot(w.normal) > -hv * .85 and hv > 3.0 and air_t > .08: _start_wall(w); return
			else:
				vel -= w.normal * vel.dot(w.normal) * 1.2; p1 = position + vel * dt
				if hv > 9.5 and h2.normalized().dot(w.normal) < -.9: bail(); return
		elif w and is_ramp(w) and w.normal.dot(vel) < 0 and w.normal.y < .5: _land(w); return
	var h := ray(position + Vector3.UP * .45, p1 - Vector3.UP * .015)
	if h and h.normal.dot(vel) < 0 and (h.normal.y > .25 or is_ramp(h)):
		if _hit_crate(h): position = p1; return
		_land(h); return
	if vel.y > 0:
		var c := ray(position + Vector3.UP * 1.0, p1 + Vector3.UP * 1.75)
		if c and c.normal.y < -.5: vel.y = 0
	position = p1

func _land(h: Dictionary) -> void:
	position = h.position; var n: Vector3 = h.normal; surf = h.collider.get_meta("surf", "concrete"); var imp := -vel.dot(n); var vt := vel - n * vel.dot(n); var hs := Vector2(vel.x, vel.z).length()
	var sp := maxf(vt.length(), hs * .88); var d := vt.normalized() if vt.length() > .6 else (fwd - n * fwd.dot(n)).normalized(); var f := (fwd - n * fwd.dot(n)).normalized()
	_touch(d, f, n, sp, imp)

func _touch(d: Vector3, f: Vector3, n: Vector3, sp: float, imp: float) -> void:
	var c := f.dot(d)
	if _trick_open() or (absf(c) < LAND_COS and sp > 1.5): up = n; vel = d * sp; bail(); return
	if c < 0: switch = not switch
	if from_vert: sp = maxf(sp, 7.0)
	up = n; fwd = d; vel = d * sp; st = S.GROUND; land_t = 0; land_imp = clampf(imp / 9.0, .15, 1); steer = 0; spin_v = 0; pop_done = false; dir_lock = 0
	var fresh := combo.items.size() > combo_from; var half := int(round(absf(spin_acc) / PI)); combo.spin(half, combo_from); clean = absf(c) > CLEAN_COS
	if not clean and combo.active(): combo.grow(-combo.items[-1].pts * .3); event.emit("sloppy", null)
	Sfx.play("land", lerpf(-9, 1, land_imp), randf_range(.92, 1.08)); event.emit("land", imp)
	if fresh or half > 0: event.emit("landed", clean)
	grace = -1
	if combo.active():
		grace = .42
		if inp.peek_manual() == 0 and inp.revert and revert_t <= 0 and from_vert: _revert()
	spin_acc = 0; trick = {}

func _revert() -> void:
	revert_t = .5; switch = not switch; combo.add("Revert", 100); grace = 1.9; Sfx.play("revert"); event.emit("revert", null)

func _trick_open() -> bool:
	return not trick.is_empty() and not trick.get("grab", false) and not trick.get("grind", false) and trick.t < trick.dur * (.62 if trick.get("kind", "") == "" else .80)

func _finish_grab() -> void: pass

func _tricks(dt: float) -> void:
	if not trick.is_empty():
		var sp_up := 1.0
		if not trick.get("grab", false) and trick.dur > 0:   # wird es knapp, dreht das Board schneller fertig
			var rest: float = trick.dur - trick.t; var left := eta() - .05; sp_up = clampf(rest / maxf(left, .05), 1.0, 2.4 if trick.get("kind", "") == "" else 1.7)
		trick.t += dt * sp_up
		if trick.get("grab", false):
			trick.held = trick.held and inp.grab_held
			if trick.held: combo.grow(330 * dt)
			else:
				trick.rel += dt
				if trick.rel > .16: trick = {}
		elif trick.t >= trick.dur:
			if trick.get("kind", "") == "": Sfx.play("catch", -7)
			else: spin_v = 0; spin_acc = 0
			trick = {}
	if inp.flip_press:
		var sp := _special("flip")
		if trick.is_empty():
			inp.flip_press = false; _lock()
			if sp: _start_special(sp); return
			var f: Array = Tricks.FLIP[inp.dir8()]; trick = {name = f[0], t = 0.0, dur = f[2], roll = f[3], yaw = f[4], pitch = f[5], ph = 0.0}; combo.add(f[0], f[1]); stats.tricks += 1; Sfx.play("flip", -4, randf_range(.95, 1.1)); event.emit("trick", f[0])
		elif Tricks.DOUBLE.has(trick.get("name", "")) and trick.t > .1 and trick.get("kind", "") == "" and not trick.get("grab", false):
			inp.flip_press = false; var d: Array = Tricks.DOUBLE[trick.name]; trick.dur += d[2]; trick.roll += d[3]; trick.yaw += d[4]; trick.name = d[0]; combo.rename_last(d[0], d[1])
	elif inp.grab_press and trick.is_empty():
		inp.grab_press = false; _lock(); var sp := _special("grab")
		if sp: _start_special(sp); return
		var g: Array = Tricks.GRAB[inp.dir8()]; trick = {name = g[0], t = 0.0, dur = 99.0, grab = true, held = true, rel = 0.0, def = g}; combo.add(g[0], g[1]); stats.tricks += 1; Sfx.play("grab", -6); event.emit("trick", g[0])

func _lock() -> void: dir_lock = .32; lock_dir = inp.dir8()

func _special(btn: String) -> Dictionary:
	if combo.special < .999: return {}
	for s: Dictionary in Tricks.SPECIAL:
		if s.btn == btn and inp.sequence(s.keys): return s
	return {}

func _start_special(s: Dictionary) -> void:
	trick = {name = s.name, t = 0.0, dur = s.dur, kind = s.kind, roll = 3.0 if s.kind == "flip3" else (1.0 if s.kind == "mctwist" else 0.0), yaw = 0.0, pitch = 0.0, def = Tricks.GRAB[0]}
	combo.add(s.name, s.pts); Sfx.play("special"); event.emit("special", s.name)

# ================================================================ Vert (über dem Coping)
func _lip_near(r: float) -> Array:
	var best := []; var bd := r
	for x in level.rails:
		if not x.lip: continue
		var q := x.nearest(position, true)
		if q[0] < bd and absf(position.y - q[2].y) < 1.0: bd = q[0]; best = [x, q[1]]
	return best

func _vert(dt: float) -> void:
	air_t += dt; vel.y -= G_VERT * dt; stats.max_air = maxf(stats.max_air, air_t); _spin_input(dt, vert_n); _tricks(dt)
	if not rail.closed and absf(rail_v) < 3.6 or rail.name == "Halfpipe":   # am Rampenende abbremsen statt rausfallen
		if (rail_d < .9 and rail_v < 0) or (rail_d > rail.length - .9 and rail_v > 0): rail_v = 0
	if not rail.closed and (rail_d + rail_v * dt < .1 or rail_d + rail_v * dt > rail.length - .1):
		# seitlich raus: als normaler Sprung weiter
		vel = rail.dir(rail_d) * rail_v + vert_n * .6 + Vector3.UP * vel.y; st = S.AIR; return
	rail_d += rail_v * dt; var c := rail.at(rail_d); var old := vert_n; vert_n = rail.inward(rail_d)
	if old.dot(vert_n) < .99999: fwd = Quaternion(old, vert_n) * fwd
	up = vert_n; fwd = (fwd - up * fwd.dot(up)).normalized(); var t := rail.dir(rail_d); vel = t * rail_v + Vector3.UP * vel.y
	position = Vector3(c.x + vert_n.x * .05, position.y + vel.y * dt, c.z + vert_n.z * .05)
	if inp.grind_buf > 0 and rail_cool <= 0 and absf(position.y - c.y) < .9 and vel.y < 3.2 and air_t > .06:
		if absf(fwd.dot(t)) > .72 and absf(rail_v) > 1.0: _start_grind(rail, rail_d); return
		_start_lip(); return
	if (inp.grind_buf > 0 or inp.grind_held) and rail_cool <= 0 and air_t > .05 and vel.y < 5.0 and _try_grind(true): return
	if vel.y < 0 and position.y < c.y - .03:
		var d := vel.normalized(); var sp := vel.length(); last_rail = ""; _touch(d, fwd, vert_n, sp, 2.5); 
		if st == S.GROUND: surf = "ramp_wood" if rail.name == "Halfpipe" else "ramp_concrete"

func _start_lip() -> void:
	st = S.LIP; inp.grind_buf = 0; lip_name = Tricks.LIP[inp.dir8()]; bal = randf_range(-.1, .1); bal_v = 0; bal_t = 0; bal_lock = true; _spin_bank(); trick = {}; combo.add(lip_name, 400); stats.tricks += 1; var c := rail.at(rail_d); position = c + vert_n * .02; vel = Vector3.ZERO; Sfx.play("grind_hit"); event.emit("lip", rail)
	up = (vert_n * .22 + Vector3.UP).normalized(); fwd = rail.dir(rail_d) if lip_name == "Axle Stall" else vert_n; fwd = (fwd - up * fwd.dot(up)).normalized()
	if lip_name != "Axle Stall": position += vert_n * .20

func _spin_bank() -> void:
	combo.spin(int(round(absf(spin_acc) / PI)), combo_from); spin_acc = 0; spin_v = 0

func _lip(dt: float) -> void:
	bal_t += dt; combo.grow(260 * dt)
	if _balance(dt, inp.dir.x, .5): bail(); return
	if not inp.grind_held and bal_t > .35: _drop_in()

func _drop_in() -> void:
	st = S.GROUND; up = vert_n; switch = switch if fwd.dot(vert_n) > -.2 else not switch; fwd = Vector3.DOWN; vel = Vector3.DOWN * 2.6; position = rail.at(rail_d) + vert_n * .05 - Vector3.UP * .1; rail_cool = .4; grace = .3; land_t = 0; land_imp = .3; surf = "ramp_concrete"; Sfx.play("land", -6)

# ================================================================ Grind
func _try_grind(vert := false) -> bool:
	if (inp.grind_buf <= 0 and not (inp.grind_held and inp.grind_t < 1.1)) or rail_cool > 0 or air_t < .04 or (vel.y > 4.4 and not vert): return false
	var best: Level.Rail; var bd := SNAP_R; var bt := 0.0
	for r in level.rails:
		if (r.closed and vel.y > 1.5) or (vert and r.lip): continue
		var q := r.nearest(position); var p: Vector3 = q[2]; var dy := position.y - p.y
		if dy < -.55 or dy > 1.15: continue
		var e := Vector2(position.x - p.x, position.z - p.z).length() + absf(dy) * .35
		if e < bd: bd = e; best = r; bt = q[1]
	if best == null: return false
	if vert: vel = vert_n * maxf(vel.length() * .6, 6.0) + Vector3.UP * minf(vel.y, 0); fwd = vert_n
	_start_grind(best, bt); return true

func _start_grind(r: Level.Rail, d: float) -> void:
	if not trick.is_empty() and trick.get("dur", 0.0) > 0 and trick.dur < 50 and trick.t < trick.dur * .3: bail(); return
	var t := r.dir(d); var hv := Vector3(vel.x, 0, vel.z); var along := vel.dot(t)
	if absf(along) < .6: along = signf(fwd.dot(t) + .001) * hv.length() * .5
	_spin_bank(); trick = {}; rail = r; rail_d = d; rail_sign = signf(along) if along != 0 else 1.0; rail_v = maxf(absf(along), maxf(hv.length() * .8, 3.6)); inp.grind_buf = 0
	var side := fwd.dot(t * rail_sign); grind_dir = inp.dir8(); var sp := _special("grind"); var g: Array = Tricks.GRIND[grind_dir]
	if sp: g = [sp.name, sp.pts, 1.57, 0.0]; Sfx.play("special"); event.emit("special", sp.name)
	elif grind_dir == 0 and absf(side) < .6: g = ["Boardslide", 175, 1.57 * signf(fwd.dot(right_of(t * rail_sign)) + .001) * -1, 0.0]
	if side < -.6: switch = not switch
	trick = {name = g[0], t = 0.0, dur = 0.0, grind = true, yaw = g[2], pitch = g[3], dark = sp != {}}
	st = S.GRIND; up = Vector3.UP; fwd = t * rail_sign; bal = randf_range(-.09, .09); bal_v = 0; bal_lock = true; bal_t = maxf(0.0, bal_t * .35 if last_rail == r.name else 0.0); combo.add(g[0], g[1]); stats.tricks += 1; last_rail = r.name; position = r.at(d); launch_rail = true
	Sfx.play("grind_hit" if r.kind != "wood" else "land", 0, randf_range(.9, 1.1)); event.emit("grind", r)

func right_of(d: Vector3) -> Vector3: return d.cross(Vector3.UP)

func _grind(dt: float) -> void:
	trick.t += dt; bal_t += dt; var t := rail.dir(rail_d) * rail_sign; rail_v += -t.y * G * .55 * dt; rail_v = maxf(rail_v - rail_v * .05 * dt, 1.2); rail_d += rail_sign * rail_v * dt; stats.grind_len += rail_v * dt
	combo.grow((130 + rail_v * 12) * dt); vel = t * rail_v
	if not rail.closed and (rail_d <= 0 or rail_d >= rail.length): position = rail.at(clampf(rail_d, 0, rail.length)); _leave_rail(.7, false); return
	position = rail.at(rail_d); fwd = Vector3(t.x, t.y, t.z).normalized(); up = (Vector3.UP - fwd * fwd.y).normalized()
	if _balance(dt, inp.dir.x, .46): bail(); return

func _leave_rail(j: float, jump: bool) -> void:
	var t := rail.dir(rail_d) * rail_sign; vel = t * rail_v; vel.y = maxf(vel.y, 0) + j
	if jump: vel += right_of(t) * inp.dir.x * 1.9; Sfx.play("ollie")
	var r := rail; _to_air(); launch_rail = true; rail_cool = .22 if jump else .12; position += Vector3.UP * .05; trick = {}; up = Vector3.UP; fwd = Vector3(t.x, 0, t.z).normalized(); event.emit("offrail", r)
	if r.lip:
		position += r.inward(rail_d) * .14
		if not jump: rail_cool = .5

# ================================================================ Wallride
func _start_wall(w: Dictionary) -> void:
	wall_n = Vector3(w.normal.x, 0, w.normal.z).normalized(); inp.grind_buf = 0; var t := vel - wall_n * vel.dot(wall_n); t.y = 0; st = S.WALL; wall_t = 0; _spin_bank(); trick = {}; combo.add("Wallride", 200); stats.tricks += 1
	vel = t.normalized() * maxf(t.length(), 4.0) + Vector3.UP * clampf(vel.y, 0, 2.6); position = w.position - Vector3.UP * .5 + wall_n * .04; fwd = t.normalized(); Sfx.play("grind_hit", -8, .7)

func _wall(dt: float) -> void:
	wall_t += dt; vel.y -= 5.0 * dt; combo.grow(260 * dt); up = up.slerp(wall_n, 1.0 - exp(-dt * 14.0)).normalized(); fwd = (vel - wall_n * vel.dot(wall_n)).normalized(); up = (up - fwd * up.dot(fwd)).normalized(); position += vel * dt
	var h := ray(position + wall_n * .4, position - wall_n * .3)
	if not h or wall_t > 1.15 or not inp.grind_held: vel += wall_n * 1.6; position += wall_n * .1; _to_air(); return
	var g := ray(position + wall_n * .3 + Vector3.UP * .3, position + wall_n * .3 - Vector3.UP * .12)
	if g and g.normal.y > .5: vel.y = 0; vel += wall_n * .8; position += wall_n * .3; _to_air()

# ================================================================ Sturz
func bail() -> void:
	if st == S.BAIL: return
	st = S.BAIL; bail_t = 0; combo.fail(); manual = 0; grace = -1; trick = {}; stats.bails += 1; Sfx.play("bail"); event.emit("bail", null)

func get_up(p: Vector3) -> void:
	p.x = clampf(p.x, -31.5, 71.5); var zm := 18.5 if p.x < 32.5 else 21.5; p.z = clampf(p.z, -zm, zm)
	var h := ray(p + Vector3.UP * 1.0, p - Vector3.UP * 6); var q: Vector3 = h.position if h and h.normal.y > .5 else p; var d := Vector3(fwd.x, 0, fwd.z)
	if d.length() < .2: d = Vector3.RIGHT
	spawn(q, d); vel = d.normalized() * 1.0
