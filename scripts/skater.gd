class_name Skater
extends Node3D
## Skate-Physik: eigene Bewegungslogik auf Strahlen-Basis (kein RigidBody), damit sich alles direkt und arcade-mäßig anfühlt.

signal event(kind: String, value: Variant)

enum S { GROUND, AIR, VERT, GRIND, LIP, WALL, BAIL, RIDE, FOOT }   ## FOOT: zu Fuß (Adventure)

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

var flott := 1.0             ## besseres Brett (Adventure): Tempo und Sprungkraft
var sprung := 1.0
var snow := false            ## Skigebiet: Snowboard mit eigenem Tempo und eigenen Tricks
var level: Level
var combo: Combo
var inp: Controls
var st := S.GROUND
var gn := Vector3.UP             ## Normale der zuletzt befahrenen Fläche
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
var pop_buf := 0.0           ## Absprung kurz vor der Landung gedrückt
var popped := false          ## in dieser Luftphase schon abgesprungen
var rolled := false          ## einfach über eine Kante gerollt (dann zählt ein später Absprung noch)
var ghost := 0.0             ## Flug durch den Turbolüfter: keine Kollision
var vent_v := 0.0
var hold := false            ## steht im Aufzug
var safe_p := Vector3.ZERO
var safe_t := 0.0
var fall := ""               ## Art des Sturzes
var fall_v := Vector3.ZERO
var mover := -1              ## Index der bewegten Fläche unter dem Board (Karussell, Gondel …)
var ride_t := 0.0
var launch_ride := false     ## Sprung kam aus der fahrenden Achterbahn
var hands := 0.0
var boost := {}              ## aktive Boni: Name -> Restzeit
var _off := Vector3.ZERO     ## sanfter Ausgleich von Positionssprüngen (nur Bild)
var _vu := Vector3.UP
var _vf := Vector3.RIGHT
var _su := Vector3.UP        ## gemittelte Bodenneigung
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
	safe_p = p; position = p; fwd = d.normalized(); up = Vector3.UP; vel = fwd * 1.5; st = S.GROUND; switch = false; manual = 0; trick = {}; grace = -1; ghost = 0; vent_v = 0; hold = false; pop_buf = 0; popped = false; rolled = false; bal = 0; crouching = false; crouch_t = 0; rail = null; rail_cool = 0; idle = 0; steer = 0; mover = -1; launch_ride = false; spin_v = 0; dir_lock = 0; _snap_vis()

## Blickrichtung des Boards (Nase), unabhängig von der Fahrtrichtung
func nose() -> Vector3: return -fwd if switch else fwd

func _snap_vis() -> void: _off = Vector3.ZERO; _vu = up; _vf = nose(); _su = up; _p0 = position; _p1 = position; _u0 = up; _u1 = up; _f0 = nose(); _f1 = _f0
func has(b: String) -> bool: return boost.get(b, 0.0) > 0

## Geglättete Lage für Bild und Kamera: [Position, Hoch, Nase]
func vis() -> Array:
	var k := clampf(Engine.get_physics_interpolation_fraction(), 0, 1); var u := _u0.lerp(_u1, k).normalized(); var f := _f0.lerp(_f1, k)
	if f.length() < .2: f = _f1
	f = (f - u * f.dot(u)).normalized(); return [_p0.lerp(_p1, k), u, f]

func grounded() -> bool: return st == S.GROUND
func speed() -> float: return vel.length()
func right() -> Vector3: return fwd.cross(up).normalized()

func ray(a: Vector3, b: Vector3, mask := 0xFFFFFFF7) -> Dictionary:
	var q := PhysicsRayQueryParameters3D.create(a, b, mask); q.hit_back_faces = false; return get_world_3d().direct_space_state.intersect_ray(q)

func is_ramp(h: Dictionary) -> bool:
	return h and String(h.collider.get_meta("surf", "")).begins_with("ramp")

func _physics_process(dt: float) -> void:
	if not active or level == null: return
	_p0 = _p1; _u0 = _u1; _f0 = _f1; var pa := position; var va := vel; var sta := st
	for k: String in boost: boost[k] = maxf(0, boost[k] - dt)
	pop_buf = maxf(0, pop_buf - dt)
	rail_cool = maxf(0, rail_cool - dt); land_t += dt; revert_t = maxf(0, revert_t - dt); dir_lock = maxf(0, dir_lock - dt)
	if inp.dir8() != lock_dir: dir_lock = 0
	up_hold = up_hold + dt if inp.dir.y < -.6 else 0.0; down_hold = down_hold + dt if inp.dir.y > .5 else 0.0
	_carry(); _jump_input(dt); _vent_check()
	match st:
		S.GROUND: _ground(dt)
		S.AIR: _air(dt)
		S.VERT: _vert(dt)
		S.GRIND: _grind(dt)
		S.LIP: _lip(dt)
		S.WALL: _wall(dt)
		S.RIDE: _ride(dt)
		S.FOOT: level.foot(dt)
		S.BAIL:
			bail_t += dt
			pass   # Ablauf steuert die Figur (rig.gd)
	_confine(); _smooth(dt, pa, va, sta)
	if level.lost(position): event.emit("oob", null)

## Bild glätten: Sprünge der Position und der Neigung laufen weich nach, die Physik bleibt direkt
func _smooth(dt: float, pa: Vector3, va: Vector3, sta: int) -> void:
	if st == S.BAIL or st == S.RIDE or st == S.FOOT: _p1 = position; _u1 = up; _f1 = nose(); _off = Vector3.ZERO; _vu = up; _vf = nose(); _su = up; return
	var jump := (position - pa) - (va + vel) * .5 * dt - _car
	if jump.length() > 2.6 or sta == S.BAIL: _off = Vector3.ZERO
	elif jump.length() > .010: _off -= jump
	_off *= exp(-dt * (17.0 if st in [S.GRIND, S.LIP, S.WALL] else 15.0)); _off = _off.limit_length(.9)
	var tu := _su if st == S.GROUND and up.y > .2 else up; var k := 1.0 - exp(-dt * (24.0 if st in [S.GROUND, S.GRIND] else 38.0)); var f := nose()
	_vu = _vu.lerp(tu, k).normalized() if _vu.dot(tu) > -.9 else tu
	if _vf.dot(f) < -.6 or sta == S.BAIL: _vf = f
	_vf = _vf.lerp(f, 1.0 - exp(-dt * (26.0 if st == S.GROUND else 44.0))).normalized()
	_p1 = position + _off; _u1 = _vu; _f1 = _vf

## Letzte Sicherung gegen Durchrutschen an Wandecken, je nach Ebene
func _confine() -> void:
	if ghost > 0 or st == S.BAIL or st == S.RIDE or st == S.FOOT: return
	var lim := level.bounds(position); var lo: Vector2 = lim[0]; var hi: Vector2 = lim[1]
	if position.x < lo.x: position.x = lo.x; vel.x = maxf(vel.x, 0)
	elif position.x > hi.x: position.x = hi.x; vel.x = minf(vel.x, 0)
	if position.z < lo.y: position.z = lo.y; vel.z = maxf(vel.z, 0)
	elif position.z > hi.y: position.z = hi.y; vel.z = minf(vel.z, 0)

func _vent_check() -> void:
	if st != S.GROUND and not (st == S.AIR and vel.y < 0): return
	for v in level.vents:
		if v.cool > 0 or absf(position.y - v.pos.y) > .5 or Vector2(position.x - v.pos.x, position.z - v.pos.z).length() > v.get("r", .95): continue
		var to: Vector3 = v.to; var t1 := sqrt(2.0 * (v.top - position.y) / G); var t2 := sqrt(2.0 * (v.top - to.y) / G); var T := t1 + t2
		v.cool = 2.5; _to_air(); popped = true; vel = Vector3((to.x - position.x) / T, G * t1, (to.z - position.z) / T); ghost = T - .22; vent_v = v.v; position.y += .05; up = Vector3.UP
		var h := Vector3(vel.x, 0, vel.z).normalized(); fwd = h if h.length() > .5 else fwd; switch = false; Sfx.play(v.get("snd", "vent"), 1); event.emit("vent", v.name); return

# ================================================================ Boden
func _jump_input(dt: float) -> void:
	if st == S.RIDE or st == S.FOOT: return
	if inp.jump_down: crouching = true; crouch_t += dt
	elif crouching:
		crouching = false; var p := clampf(crouch_t / .28, 0, 1); crouch_t = 0
		if st == S.GROUND: _ollie(p)
		elif st == S.VERT and air_t < .22 and not pop_done: _pop(p)     # knapp zu spät losgelassen zählt noch
		elif st == S.AIR and rolled and not popped and air_t < .16: vel.y = maxf(vel.y, 0); position.y += .02; popped = true; Sfx.play("ollie", 0, randf_range(.95, 1.06)); event.emit("ollie", p); vel.y += lerpf(OLLIE_MIN, OLLIE_MAX, p) * _jump_k()
		elif st == S.AIR: pop_buf = .16
		elif st == S.GRIND: _leave_rail(lerpf(OLLIE_MIN, OLLIE_MAX, .25 + .6 * p) * .85, true)
		elif st == S.LIP: _drop_in()
		elif st == S.WALL:
			vel += wall_n * 3.4 + Vector3.UP * 4.6; combo.add("Wallie", 150); _to_air(); Sfx.play("ollie")

func _jump_k() -> float: return (1.42 if has("Jump") else 1.0) * sprung

func on_ramp() -> bool: return surf.begins_with("ramp") and up.y < (.985 if not snow else .90)

func _ollie(p: float) -> void:
	if on_ramp() and vel.y > .25: _pop(p); return      # in der Rampe: Schwung fürs Coping statt Absprung in die Mitte
	var j := lerpf(OLLIE_MIN, OLLIE_MAX, p); Sfx.play("ollie", 0, randf_range(.95, 1.06)); event.emit("ollie", p); manual = 0
	vel += (up * .35 + Vector3.UP * .65).normalized() * j * _jump_k(); position += up * .03; _to_air(); popped = true; rolled = false

## Extra-Höhe am Coping
func _pop(p: float) -> void:
	if pop_done: return
	pop_done = true; Sfx.play("ollie", -2, randf_range(1.0, 1.1)); event.emit("boost", p); var j := lerpf(2.6, 4.2, p) * _jump_k()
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
			if not r.box.has_point(position): continue
			var q := r.nearest(position + fwd * clampf(vel.length() * .22, .4, 1.8)); var h: float = q[2].y - position.y
			if h > -.2 and h < 1.5 and Vector2(q[2].x - position.x, q[2].z - position.z).length() < 2.4 and q[0] < 2.0: near = true; break
		if not near: return
		inp.grind_press = false; inp.grind_buf = .6
	elif manual == 0 and vel.length() < .8: return
	inp.hold_buffers(); var c := clampf(crouch_t / .28, .45, 1); crouching = false; crouch_t = 0; _ollie(c)

func _to_air() -> void:
	if mover >= 0: var mv: Level.Mover = level.movers[mover]; vel += mv.velocity(position) * mv.fling; mover = -1
	st = S.AIR; launch_ride = false; air_t = 0; spin_acc = 0; launch_pos = position; launch_rail = false; combo_from = combo.items.size(); from_vert = false; manual = 0; clean = true; popped = false; rolled = false
	if up.y < -.12:   # kopfüber im Rohr: von der Decke wegfallen, nicht hindurch
		var frei := ray(position + up * .1, position + up * 1.7); position += up * ((position.distance_to(frei.position) - .15) if frei else 1.55); vel -= up * minf(vel.dot(up), 0.0); vel += up * 1.2

func _ground(dt: float) -> void:
	var sp := vel.dot(fwd)
	if sp < -.25: fwd = -fwd; switch = not switch; sp = -sp
	var want: float = inp.dir.x
	steer = move_toward(lerpf(steer, want, 1.0 - exp(-dt * 7.5)), want, dt * 2.6) if absf(want) > absf(steer) or want * steer < 0 else lerpf(steer, want, 1.0 - exp(-dt * 13.0))
	var turn := lerpf(3.7, 2.35, clampf(sp / 11.0, 0, 1)) * (.55 if manual else 1.0) * (1.3 if down_hold > .1 and manual == 0 else 1.0) * lerpf(.45, 1.0, clampf(up.y * 1.6 - .3, 0, 1))
	fwd = fwd.rotated(up, -steer * turn * dt * clampf(sp / 1.5 + .55, 0, 1)).normalized(); _line_help(dt, want, sp)
	# Kräfte
	var dn := Vector3.DOWN if mover < 0 or not level.movers[mover].swing else -level.movers[mover].t1.basis.y   # in der Schaukel drückt die Fliehkraft aufs Deck
	var slope := dn - up * dn.dot(up); var a := slope.dot(fwd) * (G_SLOPE if not snow or on_ramp() else 7.4); sp += a * dt
	var flat := up.dot(-dn) > (.93 if not snow else .86); var brake: bool = down_hold > .14 and not crouching and manual == 0
	if manual:
		sp -= .30 * dt; _manual(dt, sp)
		if st == S.BAIL: return
	elif brake: sp = maxf(0, sp - 9.5 * dt) if flat else sp - signf(sp) * 3.0 * dt
	elif (flat or up.y > .8) and not hold:
		var tgt := (CROUCH if crouching else CRUISE) * flott
		if has("Turbo"): tgt *= 1.32
		if land_t < .12: tgt = 0.0
		if snow:   # bergauf wird es mühsam, bergab trägt der Hang
			tgt *= clampf(1.0 - fwd.y * 1.55, .32, 1.0)
		if sp < tgt: sp += (7.0 if not crouching else 5.5) * clampf((tgt - sp) / 2.2, .12, 1) * dt; push_t += dt
		else: sp -= (sp - tgt) * (.22 if not snow else (.05 if surf in ["ice", "ramp_ice"] else .17)) * dt
	if hold: sp *= exp(-dt * 9.0)
	var vm := VMAX if not snow else 26.0; sp = clampf(sp - sp * .012 * dt, -vm, vm)
	if absf(sp) < .02: sp = 0
	vel = fwd * sp; idle = idle + dt if sp < .4 else 0.0
	if not on_ramp() or vel.y < 0: pop_done = false
	if pop_buf > 0 and land_t > .02 and not on_ramp(): pop_buf = 0; _ollie(.7)
	if st != S.GROUND: return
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
		for lat: float in [0.0, -.16, .16]:   # Tischkanten, Querstangen, Hauben: auf Hüfthöhe
			var o := position + up * .86 + right() * lat; var w := ray(o, o + fwd * (sp * dt + .30))
			if w and absf(w.normal.dot(up)) < .45 and not is_ramp(w) and not w.collider.has_meta("crate"): _bump(w.normal, sp); return
		var fe := level.fence(position + step, vel, .17, 1.5) if up.y > .75 else Vector3.ZERO
		if fe != Vector3.ZERO:
			if inp.grind_held and manual == 0 and rail_cool <= 0: inp.grind_buf = .6; _ollie(.6); return
			var fn := fe.normalized()
			if -fwd.dot(fn) > .45: _bump(fn, sp); return
			position += fe; fwd = (fwd - fn * fwd.dot(fn) * 1.08).normalized(); fwd = (fwd - up * fwd.dot(up)).normalized(); vel = fwd * sp; step = vel * dt   # streift nur entlang
	var p1 := position + step
	if gn.y < .45 and vel.y > 1.0:   # Rampenkante direkt vor einer Wand: abheben statt die Wand hochzurollen
		var lp := _lip_near(.45)
		if lp and position.y <= lp[0].at(lp[1]).y + .02 and p1.y >= lp[0].at(lp[1]).y: position = p1; _launch(sp); return
	var h := ray(p1 + up * .55, p1 - up * lerpf(.38, .16, clampf((sp - 3) / 5, 0, 1)))
	if not h or h.normal.dot(up) < .5:
		position = p1; _launch(sp); return
	var n: Vector3 = h.normal; gn = n; var fall := asin(clampf(n.dot(fwd), -1, 1))
	if fall > 0.0 and sp * fall > (1.15 if not snow else 2.3) and up.angle_to(n) > (.10 if not snow else .13):
		position = p1; _launch(sp); return
	position = h.position; surf = h.collider.get_meta("surf", "concrete"); var mi: int = h.collider.get_meta("mv", -1)
	if mi != mover: _mount(mi); sp = vel.dot(fwd)
	up = up.slerp(n, 1.0 - exp(-dt * 26.0)).normalized() if up.angle_to(n) > .001 else n
	# Neigung aus Vorder- und Hinterachse mitteln: keine Knicke an Facetten und Stufen
	var a1 := position + fwd * .30; var a2 := position - fwd * .30; var h1 := ray(a1 + up * .30, a1 - up * .30); var h2 := ray(a2 + up * .30, a2 - up * .30)
	if h1 and h2: var ax: Vector3 = (h1.position - h2.position).normalized(); _su = (n - ax * n.dot(ax)).normalized()
	else: _su = n
	fwd = (fwd - up * fwd.dot(up)).normalized(); vel = fwd * sp
	# Combo abschließen, wenn kein Manual folgt
	safe_t += dt
	if safe_t > .25 and mover < 0 and up.y > .97 and not level.on_lift(position): safe_t = 0; safe_p = position - fwd * .3
	if grace >= 0:
		grace -= dt
		if grace < 0 and manual == 0: _bank()

func _launch(sp: float) -> void:
	manual = 0
	var steep := minf(up.y, gn.y) < .42 and vel.y > .5
	if steep:
		var r := _lip_near(1.0)
		if r and (up_hold < .35 or crouching or pop_done or not ray(position + Vector3.UP * .5, position + Vector3.UP * .5 - r[0].inward(r[1]) * .8).is_empty()):
			rail = r[0]; rail_d = r[1]; vert_n = rail.inward(rail_d); var t := rail.dir(rail_d); rail_v = vel.dot(t)
			rail_v = signf(rail_v) * maxf(absf(rail_v) * (.45 if absf(inp.dir.x) < .3 else .75) - .3, 0) if not snow else rail_v * .90
			st = S.VERT; air_t = 0; spin_acc = 0; launch_pos = position; launch_rail = false; combo_from = combo.items.size(); from_vert = true; clean = true; up = vert_n; fwd = (fwd - up * fwd.dot(up)).normalized(); vel = t * rail_v + Vector3.UP * clampf(vel.y, 3.4, minf(9.0 if not snow else 12.5, _lid())); event.emit("vert", null); return
		if r: # Ausstieg auf das Deck
			vel = Vector3.UP * minf(vel.y, 4.2) + -r[0].inward(r[1]) * 2.6
	_to_air(); rolled = true

## Höchste Absprunggeschwindigkeit, bei der man unter der Decke über der Kante bleibt
func _lid() -> float:
	var o := position + vert_n * .4; var h := ray(o, o + Vector3.UP * 14.0)
	return 99.0 if h.is_empty() else sqrt(2.0 * G_VERT * _gk(1.2) * maxf(h.position.y - position.y - .75, .4))

## Spurhilfe: hält in Rampen die Falllinie und in der Halfpipe die Längsrichtung, solange man nicht lenkt
func _line_help(dt: float, want: float, sp: float) -> void:
	if absf(want) > .3 or sp < 1.0 or manual: return
	var tgt := Vector3.ZERO; var rate := 0.0
	if on_ramp():
		tgt = Vector3.UP - up * up.y; rate = (4.2 * clampf(1.0 - up.y, 0, .8) + .6) * (1.0 if not snow else .30)
	else:
		for q: Array in level.guides():
			var d: Vector3 = position - q[0]
			if absf(d.x) < q[1].x and absf(d.z) < q[1].y and absf(d.y) < 1.0 and absf(d.dot(q[2])) < q[3]: tgt = q[2]; rate = 2.6; break
	if tgt.length() < .05: return
	tgt = tgt.normalized(); tgt = tgt if tgt.dot(fwd) > 0 else -tgt
	if tgt.dot(fwd) < .70: return
	# leicht zur Mitte der Halfpipe zurückführen
	for q: Array in level.halfpipes():
		var d: Vector3 = position - q[0]
		if absf(d.x) < q[1].x - 1.6 and absf(d.z) < q[1].y + .25 and d.y < 3.0 and d.y > -.5: tgt = (tgt + Vector3(0, 0, -d.z) * .05).normalized()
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
	if snow and head > .35 and sp > 6.0 and _hop(n, sp): return
	if head > .94 and sp > (11.8 if not snow else 16.0): bail("vorn"); return
	if head > .90:
		vel = n * minf(sp * .34, 2.8); fwd = -fwd; switch = not switch
		if sp > 2.5: Sfx.play("bump", -4)
	else: fwd = (fwd - n * fwd.dot(n) * 1.06).normalized(); vel = fwd * sp * (1.0 - head * head * .38); _off -= Vector3.ZERO
	if head > .5 and head <= .9 and sp > 5.0: Sfx.play("bump", -10)
	fwd = (fwd - up * fwd.dot(up)).normalized()
	if manual and sp > 2.5: manual = 0; _bank()

## Auf dem Snowboard: über niedrige Kanten (Eisbalken, Bänke, Holzstapel) springt der Fahrer mit Schwung von selbst
func _hop(n: Vector3, sp: float) -> bool:
	var a := position - n * .75; var h := {}; var q := n.cross(Vector3.UP).normalized()
	for o: float in [0.0, .45, -.45]:   # auch knapp an der Ecke
		h = ray(Vector3(a.x, position.y + 1.25, a.z) + q * o, Vector3(a.x, position.y - .3, a.z) + q * o)
		if h: break
	if h.is_empty() or h.normal.y < .7 or not ray(position + Vector3.UP * .3, position + Vector3.UP * 2.7).is_empty() or not ray(position + Vector3.UP * 1.35, Vector3(a.x, position.y + 1.35, a.z)).is_empty(): return false
	var to := Vector3(position.x, h.position.y + .06, position.z); var v := fwd * sp * .97; _to_air(); position = to; vel = Vector3(v.x, maxf(v.y, 0) + 2.2, v.z); popped = true; Sfx.play("ollie", -4, 1.1); event.emit("ollie", .3); return true

func _manual_input() -> void:
	var m: int = inp.take_manual()
	if m != 0 and manual == 0 and up.y > .75 and vel.length() > 1.2:
		manual = m; bal = randf_range(-.08, .08); bal_v = 0; bal_t = 0; bal_lock = true; grace = -1; combo.add("Manual" if m > 0 else "Nose Manual", 100); Sfx.play("tick", -8); stats.tricks += 1

func _manual(dt: float, sp: float) -> void:
	bal_t += dt; combo.grow(95 * dt * (1 + sp * .06))
	if _balance(dt, inp.dir.y * manual, .50):
		if sp > 2.0: bail("hinten" if manual > 0 else "vorn")
		else: manual = 0; _bank()
	elif sp < 1.0: manual = 0; _bank()

## Kippelige Balance; true = umgekippt
func _balance(dt: float, input: float, k: float) -> bool:
	if bal_lock:
		if absf(input) < .3 or bal_t > .55: bal_lock = false
		else: input = 0.0
	if has("Balance"): bal = lerpf(bal, 0.0, 1.0 - exp(-dt * 6.0)); bal_v = 0.0; return false
	var d := k * (.7 + bal_t * .17 + minf(combo.items.size(), 14) * .035)
	bal_v += (bal * 3.4 * d + sin(bal_t * 2.7 + bal_t * bal_t * .31) * .9 * d + input * 5.6) * dt; bal_v *= exp(-dt * 2.0); bal += bal_v * dt
	return absf(bal) >= 1.0

# ================================================================ Luft
## Zeit bis zur Landung (geschätzt)
func eta() -> float:
	var gk := level.grav(position)
	if st == S.VERT: var h := maxf(position.y - rail.at(rail_d).y, 0); var gv := G_VERT * minf(gk * 1.2, 1.0); return (vel.y + sqrt(vel.y * vel.y + 2 * gv * h)) / gv
	var t := .8
	for k: float in [.12, .25, .4, .6]:
		var q := position + vel * k + Vector3.DOWN * G * gk * k * k * .5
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

## Schwerkraft am Ort; bei wenig Schwerkraft wird die Gipfelhöhe unter der Hallendecke gehalten
func _gk(k := 1.0) -> float:
	if ghost > 0: return 1.0
	var g := minf(level.grav(position) * k, 1.0)
	if g < 1.0 and vel.y > 0: vel.y = minf(vel.y, sqrt(2.0 * G * g * maxf(level.lid_y(position) - position.y, .05)))
	return g

func _air(dt: float) -> void:
	air_t += dt; var gk := _gk(); vel.y -= G * gk * dt * (.80 if has("Jump") and ghost <= 0 else 1.0); stats.max_air = maxf(stats.max_air, air_t)
	_spin_input(dt, up); _tricks(dt)
	up = up.slerp(Vector3.UP, 1.0 - exp(-dt * 4.0)).normalized(); fwd = (fwd - up * fwd.dot(up)).normalized()
	if ghost > 0: ghost -= dt; position += vel * dt; return
	if _try_grind(): return
	if rail_cool <= 0:
		var fe := level.fence(position + vel * dt, vel, .20, 1.05, .18)
		if fe != Vector3.ZERO: var fn := fe.normalized(); vel -= fn * vel.dot(fn) * 1.15; position += fe * .5
	var p1 := position + vel * dt; var h2 := Vector3(vel.x, 0, vel.z); var hv := h2.length()
	if hv > .3:
		var o := position + Vector3.UP * .5; var w := ray(o, o + h2 * dt + h2 / hv * .32)
		if w and w.normal.y < .3 and (not is_ramp(w) or w.normal.y < -.3):
			if _hit_crate(w): pass
			elif inp.grind_held and vel.dot(w.normal) > -hv * .85 and hv > 3.0 and air_t > .08: _start_wall(w); return
			else:
				vel -= w.normal * vel.dot(w.normal) * 1.2; p1 = position + vel * dt
				if hv > (10.5 if not snow else 16.0) and h2.normalized().dot(w.normal) < -.93: bail("vorn"); return
		elif w and is_ramp(w) and w.normal.dot(vel) < 0 and w.normal.y < .5: _land(w); return
	var h := ray(position + Vector3.UP * .45, p1 - Vector3.UP * .015)
	if h.is_empty() and vel.y < -10.0: var of := Vector3(.013, 0, .017); h = ray(position + Vector3.UP * .45 + of, p1 - Vector3.UP * .015 + of)   # Strahl genau auf einer Dreieckskante
	if h and h.normal.dot(vel) < 0 and (h.normal.y > .25 or is_ramp(h)):
		if _hit_crate(h): position = p1; return
		_land(h); return
	if vel.y > 0:
		var c := ray(position + Vector3.UP * 1.0, p1 + Vector3.UP * 1.75)
		if c and c.normal.y < -.5 and h2.dot(c.normal) > -.5: vel.y = 0
		elif c and c.normal.y < -.1:   # schräge Decke, z. B. Tunnelgewölbe: daran entlanggleiten statt hindurch
			vel -= c.normal * vel.dot(c.normal) * 1.08; p1 = position + vel * dt
	position = p1

func _land(h: Dictionary) -> void:
	var mi: int = h.collider.get_meta("mv", -1)
	if mi >= 0: vel -= level.movers[mi].velocity(h.position)
	mover = mi; position = h.position; var n: Vector3 = h.normal; surf = h.collider.get_meta("surf", "concrete"); var imp := -vel.dot(n); var vt := vel - n * vel.dot(n); var hs := Vector2(vel.x, vel.z).length()
	var sp := maxf(vt.length(), hs * .88); var d := vt.normalized() if vt.length() > .6 else (fwd - n * fwd.dot(n)).normalized(); var f := (fwd - n * fwd.dot(n)).normalized()
	_touch(d, f, n, sp, imp)

func _touch(d: Vector3, f: Vector3, n: Vector3, sp: float, imp: float) -> void:
	var c := f.dot(d)
	if _trick_open() or (absf(c) < LAND_COS and sp > 1.5): up = n; vel = d * sp + Vector3.DOWN * minf(imp, 5.0) * .2; bail("trick" if _trick_open() else "quer"); return
	if c < 0: switch = not switch
	if from_vert: sp = maxf(sp, 7.0)
	if vent_v > 0: sp = vent_v; vent_v = 0
	up = n; fwd = d; vel = d * sp; st = S.GROUND; land_t = 0; land_imp = clampf(imp / 9.0, .15, 1); steer = 0; spin_v = 0; pop_done = false; dir_lock = 0
	var fresh := combo.items.size() > combo_from; var half := int(round(absf(spin_acc) / PI)); combo.spin(half, combo_from); clean = absf(c) > CLEAN_COS
	if not clean and combo.active(): combo.grow(-combo.items[-1].pts * .3); event.emit("sloppy", null)
	Sfx.play("land", lerpf(-9, 1, land_imp), randf_range(.92, 1.08)); event.emit("land", imp)
	if fresh or half > 0:
		event.emit("landed", clean)
		if snow and clean: vel += fwd * clampf(1.2 + combo.items.size() * .35, 0.0, 3.4)   # sauber gelandet gibt Schwung
	grace = -1
	if combo.active():
		grace = .42
		if inp.peek_manual() == 0 and inp.revert and revert_t <= 0 and from_vert: _revert()
	spin_acc = 0; trick = {}

func _revert() -> void:
	revert_t = .5; switch = not switch; combo.add("Revert", 100); grace = 1.9; Sfx.play("revert"); event.emit("revert", null)

func _trick_open() -> bool:
	return not trick.is_empty() and not trick.get("grab", false) and not trick.get("grind", false) and trick.t < trick.dur * (.62 if trick.get("kind", "") == "" else (.80 if not snow else .76))

func _finish_grab() -> void: pass

func _tricks(dt: float) -> void:
	if not trick.is_empty():
		var sp_up := 1.0
		if not trick.get("grab", false) and trick.dur > 0:   # wird es knapp, dreht das Board schneller fertig
			var rest: float = trick.dur - trick.t; var left := eta() - .05; sp_up = clampf(rest / maxf(left, .05), 1.0, 2.4 if trick.get("kind", "") == "" else (1.7 if not snow else 2.0))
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
			if snow: _snow_flip(); return
			var f: Array = Tricks.FLIP[inp.dir8()]; trick = {name = f[0], t = 0.0, dur = f[2], roll = f[3], yaw = f[4], pitch = f[5], ph = 0.0}; combo.add(f[0], f[1]); stats.tricks += 1; Sfx.play("flip", -4, randf_range(.95, 1.1)); event.emit("trick", f[0])
		elif snow:
			if trick.get("kind", "") == "snow" and Tricks.S_MORE.has(trick.name) and trick.t > .12: inp.flip_press = false; var m: Array = Tricks.S_MORE[trick.name]; trick.dur += trick.one; trick.turns += 1; trick.name = m[0]; combo.rename_last(m[0], m[1])
		elif Tricks.DOUBLE.has(trick.get("name", "")) and trick.t > .1 and trick.get("kind", "") == "" and not trick.get("grab", false):
			inp.flip_press = false; var d: Array = Tricks.DOUBLE[trick.name]; trick.dur += d[2]; trick.roll += d[3]; trick.yaw += d[4]; trick.name = d[0]; combo.rename_last(d[0], d[1])
	elif inp.grab_press and trick.is_empty():
		inp.grab_press = false; _lock(); var sp := _special("grab")
		if sp: _start_special(sp); return
		var g: Array = (Tricks.GRAB if not snow else Tricks.S_GRAB)[inp.dir8()]; trick = {name = g[0], t = 0.0, dur = 99.0, grab = true, held = true, rel = 0.0, def = g}; combo.add(g[0], g[1]); stats.tricks += 1; Sfx.play("grab", -6); event.emit("trick", g[0])

func _lock() -> void: dir_lock = .32; lock_dir = inp.dir8()

func _special(btn: String) -> Dictionary:
	if combo.special < .999: return {}
	for s: Dictionary in (Tricks.SPECIAL if not snow else Tricks.S_SPECIAL):
		if s.btn == btn and inp.sequence(s.keys): return s
	return {}

func _snow_flip() -> void:
	var f: Array = Tricks.S_FLIP[inp.dir8()]; var one: float = f[2] / float(f[4]) if f[4] > 1 else f[2] * .72; trick = {name = f[0], t = 0.0, dur = f[2] * (1.0 if f[4] == 1 else 1.75), kind = "snow", axis = f[3], turns = f[4], one = one if f[4] == 1 else f[2] * .62, roll = 0.0, yaw = 0.0, pitch = 0.0}
	combo.add(f[0], f[1]); stats.tricks += 1; Sfx.play("flip", -4, randf_range(.85, 1.0)); event.emit("trick", f[0])

func _start_special(s: Dictionary) -> void:
	trick = {name = s.name, t = 0.0, dur = s.dur, kind = s.kind, axis = s.get("axis", Vector3.RIGHT), turns = s.get("turns", 1), one = .4, roll = 3.0 if s.kind == "flip3" else (1.0 if s.kind == "mctwist" else 0.0), yaw = 0.0, pitch = 0.0, def = Tricks.GRAB[0]}
	combo.add(s.name, s.pts); Sfx.play("special"); event.emit("special", s.name)

# ================================================================ Vert (über dem Coping)
func _lip_near(r: float) -> Array:
	var best := []; var bd := r
	for x in level.rails:
		if not x.lip or not x.box.has_point(position): continue
		var q := x.nearest(position, true)
		if q[0] < bd and absf(position.y - q[2].y) < 1.0: bd = q[0]; best = [x, q[1]]
	return best

func _vert(dt: float) -> void:
	air_t += dt; var gk := _gk(1.2); vel.y -= G_VERT * gk * dt; stats.max_air = maxf(stats.max_air, air_t); _spin_input(dt, vert_n); _tricks(dt)
	if not rail.closed and absf(rail_v) < 3.6 or rail.name in ["Halfpipe", "Kanal"]:   # am Rampenende abbremsen statt rausfallen
		if (rail_d < .9 and rail_v < 0) or (rail_d > rail.length - .9 and rail_v > 0): rail_v = 0
	if not rail.closed and (rail_d + rail_v * dt < .1 or rail_d + rail_v * dt > rail.length - .1):
		# seitlich raus: als normaler Sprung weiter
		vel = rail.dir(rail_d) * rail_v + vert_n * .6 + Vector3.UP * vel.y; st = S.AIR; return
	rail_d += rail_v * dt; var c := rail.at(rail_d); var old := vert_n; vert_n = rail.inward(rail_d)
	if old.dot(vert_n) < .99999: fwd = Quaternion(old, vert_n) * fwd
	up = vert_n; fwd = (fwd - up * fwd.dot(up)).normalized(); var t := rail.dir(rail_d); vel = t * rail_v + Vector3.UP * vel.y
	position = Vector3(c.x + vert_n.x * .05, position.y + vel.y * dt, c.z + vert_n.z * .05)
	if vel.y > 0:
		var lid := ray(position + vert_n * .4, position + vert_n * .4 + Vector3.UP * (.55 + vel.y * dt))
		if lid: vel.y *= -.05
	if inp.grind_buf > 0 and rail_cool <= 0 and absf(position.y - c.y) < .9 and vel.y < 3.2 and air_t > .06:
		if absf(fwd.dot(t)) > .72 and absf(rail_v) > 1.0: _start_grind(rail, rail_d); return
		_start_lip(); return
	if (inp.grind_buf > 0 or inp.grind_held) and rail_cool <= 0 and air_t > .05 and vel.y < 5.0 and _try_grind(true): return
	if vel.y < 0 and position.y < c.y - .03:
		var d := vel.normalized(); var sp := vel.length(); last_rail = ""; _touch(d, fwd, vert_n, sp, 2.5); 
		if st == S.GROUND: surf = "ramp_snow" if snow else ("ramp_wood" if rail.name in level.wood_lips() else "ramp_concrete")

func _start_lip() -> void:
	st = S.LIP; inp.grind_buf = 0; lip_name = (Tricks.LIP if not snow else Tricks.S_LIP)[inp.dir8()]; bal = randf_range(-.1, .1); bal_v = 0; bal_t = 0; bal_lock = true; _spin_bank(); trick = {}; combo.add(lip_name, 400 * combo.rail_factor(rail.group), false, rail.group); stats.tricks += 1; var c := rail.at(rail_d); position = c + vert_n * .02; vel = Vector3.ZERO; Sfx.play("grind_hit"); event.emit("lip", rail)
	up = (vert_n * .22 + Vector3.UP).normalized(); fwd = rail.dir(rail_d) if lip_name == "Axle Stall" else vert_n; fwd = (fwd - up * fwd.dot(up)).normalized()
	if lip_name != "Axle Stall": position += vert_n * .20

func _spin_bank() -> void:
	combo.spin(int(round(absf(spin_acc) / PI)), combo_from); spin_acc = 0; spin_v = 0

func _lip(dt: float) -> void:
	bal_t += dt; combo.grow(260 * dt)
	if _balance(dt, inp.dir.x, .5): bail("seite"); return
	if not inp.grind_held and bal_t > .35: _drop_in()

func _drop_in() -> void:
	st = S.GROUND; up = vert_n; switch = switch if fwd.dot(vert_n) > -.2 else not switch; fwd = Vector3.DOWN; vel = Vector3.DOWN * 2.6; position = rail.at(rail_d) + vert_n * .05 - Vector3.UP * .1; rail_cool = .4; grace = .3; land_t = 0; land_imp = .3; surf = "ramp_concrete" if not snow else "ramp_snow"; Sfx.play("land", -6)

# ================================================================ Grind
func _try_grind(vert := false) -> bool:
	if (inp.grind_buf <= 0 and not (inp.grind_held and inp.grind_t < 1.1)) or rail_cool > 0 or air_t < .04 or (vel.y > 4.4 and not vert): return false
	var best: Level.Rail; var bd := SNAP_R; var bt := 0.0
	for r in level.rails:
		if (r.closed and r.ups.is_empty() and vel.y > 1.5) or (vert and r.lip) or not r.box.has_point(position): continue
		var q := r.nearest(position); var p: Vector3 = q[2]; var dy := position.y - p.y
		if dy < -.55 or dy > 1.15: continue
		var e := Vector2(position.x - p.x, position.z - p.z).length() + absf(dy) * .35
		if e < bd: bd = e; best = r; bt = q[1]
	if best == null: return false
	if vert: vel = vert_n * maxf(vel.length() * .6, 6.0) + Vector3.UP * minf(vel.y, 0); fwd = vert_n
	_start_grind(best, bt); return true

func _start_grind(r: Level.Rail, d: float) -> void:
	if not trick.is_empty() and trick.get("dur", 0.0) > 0 and trick.dur < 50 and trick.t < trick.dur * .3: bail("trick"); return
	var t := r.dir(d); var hv := Vector3(vel.x, 0, vel.z); var along := vel.dot(t)
	if absf(along) < .6: along = signf(fwd.dot(t) + .001) * hv.length() * .5
	_spin_bank(); trick = {}; rail = r; rail_d = d; rail_sign = signf(along) if along != 0 else 1.0; rail_v = maxf(absf(along), maxf(hv.length() * .8, 3.6)); inp.grind_buf = 0
	var side := fwd.dot(t * rail_sign); grind_dir = inp.dir8(); var sp := _special("grind"); var g: Array = (Tricks.GRIND if not snow else Tricks.S_GRIND)[grind_dir]
	if sp: g = [sp.name, sp.pts, 1.57, 0.0]; Sfx.play("special"); event.emit("special", sp.name)
	elif grind_dir == 0 and absf(side) < .6: g = ["Boardslide", 175, 1.57 * signf(fwd.dot(right_of(t * rail_sign)) + .001) * -1, 0.0]
	if side < -.6: switch = not switch
	trick = {name = g[0], t = 0.0, dur = 0.0, grind = true, yaw = g[2], pitch = g[3], dark = sp != {} and not snow}
	st = S.GRIND; up = Vector3.UP; fwd = t * rail_sign; bal = randf_range(-.09, .09); bal_v = 0; bal_lock = true; bal_t = maxf(0.0, bal_t * .6 if last_rail == r.name else 0.0); grind_k = combo.rail_factor(r.group); combo.add(g[0], g[1] * grind_k, false, r.group); stats.tricks += 1; last_rail = r.name; grind_from = d; grind_len = 0.0; position = r.at(d); launch_rail = true
	Sfx.play("grind_hit" if r.kind != "wood" else "land", 0, randf_range(.9, 1.1)); event.emit("grind", r)

var grind_k := 1.0
var grind_from := 0.0
var grind_len := 0.0
func right_of(d: Vector3) -> Vector3: return d.cross(Vector3.UP)

func _grind(dt: float) -> void:
	trick.t += dt; bal_t += dt; var t := rail.dir(rail_d) * rail_sign; rail_v += -t.y * G * .55 * dt; rail_v = maxf(rail_v - rail_v * .05 * dt, 1.2)
	if rail.ups: _coaster_pull(dt)
	rail_d += rail_sign * rail_v * dt; stats.grind_len += rail_v * dt
	grind_len += rail_v * dt; combo.grow((130 + rail_v * 12) * dt * grind_k * clampf(1.6 - grind_len / 45.0, .15, 1.0)); vel = t * rail_v; combo.wear(rail.group, dt)
	if not rail.closed and (rail_d <= 0 or rail_d >= rail.length): position = rail.at(clampf(rail_d, 0, rail.length)); _leave_rail(.7, false); return
	if rail.closed: rail_d = fposmod(rail_d, rail.length)
	position = rail.at(rail_d); fwd = Vector3(t.x, t.y, t.z).normalized(); up = (Vector3.UP - fwd * fwd.y).normalized() if rail.ups.is_empty() else rail.up_at(rail_d)
	if _balance(dt, inp.dir.x, .46): bail("seite"); return

func _leave_rail(j: float, jump: bool) -> void:
	var t := rail.dir(rail_d) * rail_sign; vel = t * rail_v
	if rail.ups: vel += rail.up_at(rail_d) * j
	else: vel.y = maxf(vel.y, 0) + j
	if jump: vel += right_of(t) * inp.dir.x * 1.9; Sfx.play("ollie")
	var r := rail; _to_air(); launch_rail = true; rail_cool = .22 if jump else .12; position += Vector3.UP * .05; trick = {}; up = Vector3.UP if r.ups.is_empty() else r.up_at(rail_d); fwd = Vector3(t.x, 0, t.z).normalized() if Vector2(t.x, t.z).length() > .15 else t; fwd = (fwd - up * fwd.dot(up)).normalized(); event.emit("offrail", r)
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
	var ec := position + wall_n * .16 + Vector3.UP * .5; var hw := Vector3(vel.x, 0, vel.z)   # Ecke voraus: abstoßen statt hindurch
	if hw.length() > .5 and ray(ec, ec + hw * dt * 2.0 + hw.normalized() * .35): vel = (vel - hw) + hw * -.25 + wall_n * 2.2; position += wall_n * .22 - hw.normalized() * .1; _to_air(); return
	if not h or wall_t > 1.15 or not inp.grind_held: vel += wall_n * 1.6; position += wall_n * .1; _to_air(); return
	var g := ray(position + wall_n * .3 + Vector3.UP * .3, position + wall_n * .3 - Vector3.UP * .12)
	if g and g.normal.y > .5: vel.y = 0; vel += wall_n * .8; position += wall_n * .3; _to_air()

# ================================================================ Bewegte Flächen und Achterbahn
var _car := Vector3.ZERO      ## Mitnahme in diesem Schritt
## Von Karussell, Gondel oder Schiff mitgenommen werden
func _carry() -> void:
	_car = Vector3.ZERO
	if mover < 0 or st != S.GROUND: return
	var d: Transform3D = level.movers[mover].delta(); var p := d * position; _car = p - position; position = p; up = (d.basis * up).normalized(); fwd = (d.basis * fwd).normalized(); vel = d.basis * vel

## Untergrund gewechselt: Geschwindigkeit relativ zur neuen Fläche umrechnen
func _mount(id: int) -> void:
	if id == mover: return
	var v := vel
	if mover >= 0: v += level.movers[mover].velocity(position)
	if id >= 0: v -= level.movers[id].velocity(position)
	mover = id; v -= up * v.dot(up); var sp := v.length()
	if sp > .4: var d := v / sp; switch = switch if d.dot(fwd) > 0 else not switch; fwd = d
	vel = fwd * sp

## Grind auf der Achterbahn: Kette zieht bergauf, Magnete halten den Looping schnell
func _coaster_pull(dt: float) -> void:
	bal_t = minf(bal_t, 2.6); var f := rail_sign > 0; var mn := 4.5
	if rail_d > rail.lift.x and rail_d < rail.lift.y and f: mn = 9.0
	elif rail_d > rail.loop.x - 14.0 and rail_d < rail.loop.y: mn = 12.5
	if rail_v < mn: rail_v = minf(mn, rail_v + 16.0 * dt)
	rail_v = minf(rail_v, 21.0)

func board_ride() -> void:
	if st == S.RIDE or st == S.BAIL: return
	manual = 0; trick = {}; grace = -1; mover = -1; st = S.RIDE; ride_t = 0; crouching = false; crouch_t = 0; hands = 0; combo.add(level.ride_label(), 200, false, "ride"); Sfx.play("clean"); event.emit("ride", null)

func _ride(dt: float) -> void:
	ride_t += dt; var s := level.seat(); position = s.origin; up = s.basis.y; fwd = -s.basis.z; switch = false; vel = fwd * level.ride_speed(); hands = move_toward(hands, 1.0 if inp.grab_held else 0.0, dt * 5.0); grace = -1
	if level.abenteuer(): return   # in der Stadt steuert der Wagen selbst, F steigt aus
	if combo.items.is_empty(): combo.add(level.ride_label(), 100, false, "ride")
	combo.grow((14.0 + 11.0 * vel.length() * hands) * dt)
	if inp.jump_down: crouch_t += dt
	elif crouch_t > 0:
		var p := clampf(crouch_t / .28, 0, 1); crouch_t = 0; crouching = false
		if ride_t > .5: _leap(p)

## Aus dem fahrenden Wagen abspringen
func _leap(p: float) -> void:
	var v := vel * .82 + up * lerpf(4.5, 7.0, p) + Vector3.UP * 1.6; level.leave_ride(); _to_air(); launch_ride = true; popped = true; vel = v; position += up * .5; ghost = .22; rail_cool = .5; var h := Vector3(v.x, 0, v.z); fwd = h.normalized() if h.length() > .5 else fwd; up = Vector3.UP; fwd = (fwd - up * fwd.y).normalized(); switch = false; combo.add("Absprung", 500); Sfx.play("ollie", 2); event.emit("ollie", 1.0); event.emit("leap", null)

## Am Bahnsteig aussteigen
func alight(p: Vector3, d: Vector3) -> void:
	var had := combo.active(); spawn(p, d); vel = d * 3.0; grace = .9 if had else -1.0; _snap_vis()

# ================================================================ Sturz
func bail(how := "") -> void:
	if st == S.BAIL: return
	fall_v = vel; var hs := Vector2(vel.x, vel.z).length()
	fall = how if how != "" else "vorn"
	if fall in ["quer", "trick"]: fall = "laufen" if hs < 7.4 and absf(vel.y) < 4.5 and up.y > .9 and randf() < .55 else ("seite" if fall == "quer" else ["vorn", "hinten"].pick_random())
	st = S.BAIL; bail_t = 0; combo.fail(); manual = 0; grace = -1; trick = {}; stats.bails += 1; Sfx.play("bail"); event.emit("bail", null)

func get_up(p: Vector3, d := Vector3.ZERO) -> void:
	if d.length() < .2: d = Vector3(fwd.x, 0, fwd.z)
	if d.length() < .2: d = Vector3.RIGHT
	spawn(p, d); vel = d.normalized() * 1.2
