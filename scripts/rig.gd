class_name Rig
extends Node3D
## Prozedurale Animation: Posen als Zahlen, Beine/Arme per Zwei-Knochen-IK auf Board bzw. Handziele, Sturz als Partikel-Ragdoll.
## Lokale Achsen: -Z = Fahrtrichtung, +X = Zehenseite (Regular), +Y = oben.

const SPINE := ["spine_01", "spine_02", "spine_03"]
var sk: Skater
var skel: Skeleton3D
var body: Node3D
var board: Node3D
var wheels: Array[Node3D] = []
var rest := {}                 ## Knochen -> globale Ruhe-Transform
var idx := {}
var len := {}
var sole := 0.0
var p := {}                    ## aktuelle Posenwerte
var t := {}                    ## Zielwerte
var time := 0.0
var flip_ph := 0.0
var last_board := Transform3D.IDENTITY
var rag: Array[Dictionary] = []
var rag_c: Array = []
var rag_on := false
var board_v := Vector3.ZERO
var board_w := Vector3.ZERO
var push_ph := 0.0
var pop := 0.0
var squash := 0.0
var wheel_a := 0.0
var g := {}                    ## letzte globalen Knochenpositionen (lokal)
var lean_v := 0.0

const DEF := {py = .80, px = -.02, pz = 0.0, yaw = .25, tilt = .22, side = 0.0, bend = .22, twist = .35, head = 0.0,
	flz = -.21, flx = .0, fly = 0.0, flyaw = .45, frz = .25, frx = .0, fry = 0.0, fryaw = 0.05, fbl = 1.0, fbr = 1.0,
	hls = .28, hld = -.42, hlf = .10, hrs = .28, hrd = -.42, hrf = .10, grabl = 0.0, grabr = 0.0, gz = 0.0, gx = 0.0, bp = 0.0, br = 0.0, by = 0.0, bh = 0.0, roll = 0.0, flip = 0.0}

func setup(s: Skater, level: Level) -> void:
	sk = s; body = load("res://assets/skater.glb").instantiate(); add_child(body); skel = body.find_children("*", "Skeleton3D", true, false)[0]
	board = load("res://assets/board.glb").instantiate(); add_child(board)
	for i in skel.get_bone_count(): idx[skel.get_bone_name(i)] = i; rest[skel.get_bone_name(i)] = skel.get_bone_global_rest(i)
	for a: Array in [["thigh_l", "calf_l"], ["calf_l", "foot_l"], ["thigh_r", "calf_r"], ["calf_r", "foot_r"], ["upperarm_l", "lowerarm_l"], ["lowerarm_l", "hand_l"], ["upperarm_r", "lowerarm_r"], ["lowerarm_r", "hand_r"]]: len[a[0]] = _o(a[0]).distance_to(_o(a[1]))
	var lo := 9.0
	for m: MeshInstance3D in body.find_children("*", "MeshInstance3D", true, false):
		var n := String(m.name); m.custom_aabb = AABB(Vector3(-3, -3, -3), Vector3(6, 6, 6)); lo = minf(lo, m.mesh.get_aabb().position.y)
		var sm := level.dyn_material(null); var src: BaseMaterial3D = m.mesh.surface_get_material(0); sm.set_shader_parameter("albedo_tex", src.albedo_texture)
		if src.normal_texture: sm.set_shader_parameter("normal_tex", src.normal_texture); sm.set_shader_parameter("has_normal", 1.0)
		if n.begins_with("Skin"): sm.set_shader_parameter("rough", .52); sm.set_shader_parameter("sss", .8); sm.set_shader_parameter("tint", Color(1.0, .97, .95))
		elif n.begins_with("Outfit"): sm.set_shader_parameter("rough", .92); sm.set_shader_parameter("fuzz", .7)
		elif n.begins_with("Bean"): sm.set_shader_parameter("rough", .95); sm.set_shader_parameter("fuzz", 1.2)
		elif n.begins_with("Shoes"): sm.set_shader_parameter("rough", .7)
		elif n.begins_with("Eyes"): sm.set_shader_parameter("rough", .12)
		else: sm.set_shader_parameter("cut", .4)
		m.material_override = sm
	sole = _o("foot_l").y - lo
	for m: MeshInstance3D in board.find_children("*", "MeshInstance3D", true, false):
		for i in m.mesh.get_surface_count():
			var src: BaseMaterial3D = m.mesh.surface_get_material(i); var sm := level.dyn_material(src.albedo_texture, src.roughness); sm.set_shader_parameter("tint", src.albedo_color); sm.set_shader_parameter("metal", src.metallic); m.set_surface_override_material(i, sm)
		if String(m.name).begins_with("Wheel"): wheels.append(m)
	p = DEF.duplicate(); t = DEF.duplicate()
	# entspannte Finger
	for s2: String in ["l", "r"]:
		for f: String in ["index", "middle", "ring", "pinky"]:
			for k in 3:
				var b: String = "%s_0%d_%s" % [f, k + 1, s2]
				if idx.has(b): _curl(b, s2, .32 + k * .12)

func _o(b: String) -> Vector3: return rest[b].origin

func _curl(b: String, s: String, a: float) -> void:
	# Beugeachse: Handfläche aus Ruhepose (Finger nach außen, Daumen vorne) -> um Fahrtachse Z
	var gr: Transform3D = rest[b]; var par := skel.get_bone_parent(idx[b]); var ax := (_o("pinky_01_" + s) - _o("index_01_" + s)).normalized() * (-1.0 if s == "l" else 1.0)
	var loc := (skel.get_bone_global_rest(par).basis.inverse() * ax).normalized(); skel.set_bone_pose_rotation(idx[b], Quaternion(loc, a) * skel.get_bone_rest(idx[b]).basis.get_rotation_quaternion())

func set_blink(v: float) -> void:
	for m: MeshInstance3D in find_children("*", "MeshInstance3D", true, false): m.set_instance_shader_parameter("blink", v)

# ================================================================ Zielpose je Zustand
func _targets(dt: float) -> void:
	for k: String in DEF: t[k] = DEF[k]
	var sp := sk.speed(); var c := sk.crouching; var ct := clampf(sk.crouch_t / .3, 0, 1); var tr := sk.trick
	match sk.st:
		Skater.S.GROUND:
			t.roll = -sk.steer * clampf(sp / 7.0, 0, 1) * .30; t.br = -sk.steer * clampf(sp / 5.0, 0, 1) * .10
			t.hls = .34 + absf(sk.steer) * .14; t.hrs = .34 + absf(sk.steer) * .14
			var a := sin(time * 1.7) * .012; t.py += a - clampf(sp - 6, 0, 6) * .012
			if sk.up.y < .8: t.py -= .14; t.tilt += .12; t.hls += .15; t.hrs += .15
			if c: t.py = lerpf(t.py, .50, ct); t.tilt = .62; t.bend = .42; t.hls = .34; t.hld = -.34; t.hlf = .18; t.hrs = .42; t.hrd = -.22; t.hrf = -.12; t.head = -.2
			if sk.manual:
				var s := float(sk.manual); t.bp = .30 * s + sk.bal * .07; t.pz = .15 * s; t.py = .72; t.side = .10 * s + sk.bal * .28; t.hls = .46; t.hld = -.06 + sk.bal * .25; t.hrs = .46; t.hrd = -.06 - sk.bal * .25; t.hlf = .05; t.hrf = .05; t.frz = .33 if s > 0 else .19; t.flz = -.19 if s > 0 else -.33
			elif not c and sp > .3 and sp < Skater.CRUISE - .35 and sk.up.y > .93 and sk.land_t > .35 and sk.inp.dir.y < .5 and absf(sk.steer) < .6: _push(dt)
			else: push_ph = 0.0
			if sp < .5 and not c: t.frz = .27; t.frx = .24; t.fry = -.095; t.fryaw = .5; t.fbr = 0.0; t.px = .08; t.yaw = .5; t.tilt = .06; t.bend = .1; t.hls = .2; t.hrs = .2; t.hld = -.5; t.hrd = -.5
			t.py -= squash * .34; t.tilt += squash * .45; t.bend += squash * .2; t.hls += squash * .25; t.hrs += squash * .25; t.hld += squash * .25; t.hrd += squash * .25
			if sk.inp.dir.y > .5 and not c and not sk.manual and sp > .6: t.bp = .16; t.pz = .10; t.tilt = .1
		Skater.S.AIR, Skater.S.VERT:
			var up_k := clampf(1.0 - sk.air_t / .22, 0, 1); var h := .62; t.py = h; t.tilt = .42; t.bend = .30; t.hls = .40; t.hld = -.14; t.hrs = .44; t.hrd = -.06; t.hlf = .20; t.hrf = .06
			t.bh = .05; t.bp = .42 * up_k * float(not sk.launch_rail) if sk.st == Skater.S.AIR else 0.0; t.side = sk.spin_v * .03; t.twist = .30 - clampf(sk.spin_v * .09, -.6, .6); t.yaw = .2
			if sk.st == Skater.S.VERT: t.py = .56; t.tilt = .55; t.hrd = -.2
			if sk.vel.y < -2.0: t.py = .74; t.tilt = .3
			if tr and not tr.get("grab", false) and tr.get("kind", "") in ["", "flip3", "mctwist"]:
				var u := clampf(tr.t / tr.dur, 0, 1); var lift := sin(clampf(u * 1.15, 0, 1) * PI); t.py = .80; t.fly = .24 * lift; t.fry = .22 * lift; t.flx = -.05 * lift; t.frx = .04 * lift; t.fbl = 1.0 - lift; t.fbr = 1.0 - lift; t.hld = .08; t.hrd = .1; t.bp = 0; t.tilt = .34
			if tr and (tr.get("grab", false) or tr.get("kind", "") in ["spin", "backflip", "mctwist"]):
				var gd: Array = tr.def; var hold := 1.0 if tr.get("held", true) else 0.0
				t.py = lerpf(.66, .44, hold); t.tilt = .85 * hold; t.bend = .5; t.gz = gd[3]; t.gx = gd[4]; t.bp = gd[5] * hold; t.br = gd[6] * hold; t.bh = .10 * hold
				if gd[2] == 0: t.grabr = hold; t.hls = .72; t.hld = .28; t.hlf = 0
				else: t.grabl = hold; t.hrs = .72; t.hrd = .28; t.hrf = 0
				t.yaw = .05; t.twist = .1
		Skater.S.GRIND:
			t.py = .62; t.tilt = .34; t.bend = .3; t.hls = .46; t.hrs = .48; t.hld = -.04 + sk.bal * .30; t.hrd = -.02 - sk.bal * .30; t.hlf = .10; t.hrf = .06; t.by = tr.get("yaw", 0.0); t.bp = tr.get("pitch", 0.0); t.roll = sk.bal * .42; t.bh = -.045 if absf(t.by) < 1.0 else -.085; t.pz = t.bp * .5
			if tr.get("dark", false): t.flip = PI; t.bh = .02
			if absf(t.by) > 1.0: t.twist = .1
		Skater.S.LIP:
			t.py = .60; t.tilt = .42; t.hls = .46; t.hrs = .46; t.hld = .05 + sk.bal * .3; t.hrd = .1 - sk.bal * .3; t.roll = sk.bal * .4; t.bp = 0.0 if sk.lip_name == "Axle Stall" else .18; t.pz = .05
		Skater.S.WALL: t.py = .60; t.tilt = .35; t.hls = .6; t.hrs = .6; t.hld = 0; t.hrd = .1

func _push(dt: float) -> void:
	push_ph = fmod(push_ph + dt / .95, 1.0); var u := push_ph
	if u < .62:   # Fuß am Boden: vor -> zurück, dann Schwung nach vorn
		var a := u / .62; var ground := a < .52; var z := lerpf(-.16, .50, a / .52) if ground else lerpf(.50, .27, (a - .52) / .48); var y := -.095 if ground else lerpf(-.095, .10, sin((a - .52) / .48 * PI * .8))
		var into := clampf(a * 6.0, 0, 1); t.frz = z; t.frx = .23 * into; t.fry = lerpf(.05, y, into); t.fryaw = 1.35; t.fbr = 0.0; t.flyaw = 1.15; t.px = .03; t.pz = -.07; t.yaw = 1.0; t.twist = .15; t.tilt = .34; t.bend = .22; t.py = .75
		var s := cos(a * TAU); t.hls = .22; t.hrs = .22; t.hlf = .20 + s * .26; t.hrf = .06 - s * .30; t.hld = -.38; t.hrd = -.36
		if a < .1 and push_last > .5: Sfx.play("push", -9, randf_range(.9, 1.1))
	push_last = u
var push_last := 0.0

# ================================================================ Aufbau der Pose
func _process(dt: float) -> void:
	if sk == null: return
	time += dt; squash = maxf(0, squash - dt * 3.4)
	if rag_on: _rag_draw(); return
	_targets(dt)
	var fast := {fly = 1, fry = 1, fbl = 1, fbr = 1, frz = 1, frx = 1, fryaw = 1, bp = 1, bh = 1}
	for k: String in p: p[k] = lerpf(p[k], t[k], 1.0 - exp(-dt * (22.0 if fast.has(k) else 11.0)))
	# Wurzel: Skater-Transform + Neigung
	var f := sk.fwd; var u := sk.up; var r := f.cross(u).normalized(); var root := Basis(r, u, -f)
	if sk.switch: root = root * Basis(Vector3.UP, PI)
	global_transform = Transform3D(root, sk.position)
	var kind: String = sk.trick.get("kind", "") if sk.trick else ""; var whole := Basis.IDENTITY; var piv := Vector3(0, .75, 0)
	if kind in ["backflip", "mctwist"]:
		var uu := smoothstep(0, 1, clampf(sk.trick.t / sk.trick.dur, 0, 1)); whole = Basis(Vector3.RIGHT, TAU * uu * (-1.0 if sk.switch else 1.0)) if kind == "backflip" else Basis(Vector3(1, 0, .3).normalized(), sin(uu * PI) * 1.9)
	var lean := Basis(Vector3.FORWARD, p.roll * (-1.0 if sk.switch else 1.0))
	# ----- Board
	var bb := lean * Basis(Vector3.UP, p.by) * Basis(Vector3.RIGHT, p.bp) * Basis(Vector3.BACK, p.br + p.flip); var spinb := Basis.IDENTITY
	if sk.trick and not sk.trick.get("grab", false) and not sk.trick.get("grind", false) and sk.trick.dur > 0:
		var e := clampf(sk.trick.t / sk.trick.dur, 0, 1); e = e * e * (3 - 2 * e) * .5 + e * .5
		spinb = Basis(Vector3.UP, TAU * float(sk.trick.get("yaw", 0)) * e) * Basis(Vector3.RIGHT, TAU * float(sk.trick.get("pitch", 0)) * e) * Basis(Vector3.BACK, TAU * float(sk.trick.get("roll", 0)) * e)
	var pivot := Vector3(0, .055, 0)
	var off := Vector3(0, p.bh, 0)
	if absf(p.bp) > .02 and sk.st in [Skater.S.GROUND, Skater.S.GRIND, Skater.S.LIP]:  # um die Achse kippen
		var z := .178 * signf(p.bp); off += Vector3(0, .027, z) - Basis(Vector3.UP, p.by) * Basis(Vector3.RIGHT, p.bp) * Vector3(0, .027, z); off.x = 0
	var bt := Transform3D(bb * spinb, off + pivot - (bb * spinb) * pivot)
	bt = Transform3D(whole, piv - whole * piv) * bt; board.transform = bt
	var bstat := Transform3D(whole, piv - whole * piv) * Transform3D(bb, off + pivot - bb * pivot)
	wheel_a += sk.speed() * dt / .027 * (1.0 if sk.st == Skater.S.GROUND else .4)
	for w in wheels: w.rotation.x = -wheel_a
	_pose(bstat, whole, piv, lean)

func _pose(bt: Transform3D, whole: Basis, piv: Vector3, lean: Basis) -> void:
	# Becken
	var pb := lean * Basis(Vector3.UP, PI / 2 + p.yaw) * Basis(Vector3.RIGHT, p.tilt * .55) * Basis(Vector3.BACK, p.side); var pp := lean * Vector3(p.px - sin(p.tilt) * .13, p.py + sole * 0 + .1, p.pz)
	pb = whole * pb; pp = whole * (pp - piv) + piv
	_bone("pelvis", pb, pp); var par := "pelvis"; var B := pb; var P := pp
	for i in 3:
		var b: String = SPINE[i]; P = P + B * (_o(b) - _o(par)); B = B * Basis(Vector3.UP, p.twist / 3) * Basis(Vector3.RIGHT, (p.bend + p.tilt * .45) / 3) * Basis(Vector3.BACK, -p.side * .4); _bone(b, B, P); par = b
	var chest := B; var cp := P
	# Hals + Kopf: Blick in Fahrtrichtung
	var look := (Vector3.BACK if sk.switch else Vector3.FORWARD) + Vector3(0, -.12 + p.head, 0); var lc := chest.inverse() * look.normalized(); var yw := clampf(atan2(lc.x, lc.z), -1.25, 1.25); var pt := clampf(-asin(clampf(lc.y, -1, 1)), -.7, .6)
	P = cp + chest * (_o("neck_01") - _o("spine_03")); B = chest * Basis(Vector3.UP, yw * .38) * Basis(Vector3.RIGHT, pt * .4); _bone("neck_01", B, P)
	P = P + B * (_o("head") - _o("neck_01")); B = chest * Basis(Vector3.UP, yw * .95) * Basis(Vector3.RIGHT, pt * .9); _bone("head", B, P)
	# Arme
	for s: String in ["l", "r"]:
		var sg := 1.0 if s == "l" else -1.0; var a: float = p["h" + s + "d"]; var up_ := clampf((a + .3) * .5, 0, .35); var cb := chest * Basis(Vector3.BACK, up_ * sg); var cpz := cp + chest * (_o("clavicle_" + s) - _o("spine_03")); _bone("clavicle_" + s, cb, cpz)
		var sh := cpz + cb * (_o("upperarm_" + s) - _o("clavicle_" + s)); var flat := Basis(Vector3.UP, PI / 2 + p.yaw + p.twist); var tg := sh + whole * flat * Vector3(p["h" + s + "s"] * sg, a, p["h" + s + "f"])
		var gk: float = p["grab" + s]
		if gk > .01: tg = tg.lerp(bt * Vector3(p.gx * (-1.0 if false else 1.0), .10, p.gz), smoothstep(0, 1, gk))
		var pole := chest * Vector3(.35 * sg, -.5, -.9); _limb("upperarm_" + s, "lowerarm_" + s, "hand_" + s, sh, tg, pole, Vector3(0, -.2, -1))
	# Beine
	for s: String in ["l", "r"]:
		var sg := 1.0 if s == "l" else -1.0; var hip := pp + pb * (_o("thigh_" + s) - _o("pelvis")); var k: float = p["fb" + s]; var fy: float = p["f" + s + "yaw"]
		var loc := Vector3(p["f" + s + "x"], .098 + p["f" + s + "y"], p["f" + s + "z"]); var on := bt * loc; var free := lean * loc; var pos := free.lerp(on, k); var fb := Basis(Vector3.UP, PI / 2 + fy); var bas: Basis = Basis((lean.get_rotation_quaternion()).slerp(bt.basis.orthonormalized().get_rotation_quaternion(), k)) * fb
		var off := bas * Vector3(0, sole, -.045); var ank := pos + off
		var knee := (bas * Vector3(sg * .06, .25, 1.0) + pb * Vector3(sg * .16, 0, .7)).normalized()
		_limb("thigh_" + s, "calf_" + s, "foot_" + s, hip, ank, knee, Vector3(0, 0, 1)); _bone("foot_" + s, bas, g["foot_" + s]); _bone("ball_" + s, bas, g["foot_" + s] + bas * (_o("ball_" + s) - _o("foot_" + s)))
	last_board = board.global_transform

func _bone(b: String, basis_: Basis, pos: Vector3) -> void:
	g[b] = pos; g[b + "#"] = basis_
	skel.set_bone_global_pose(idx[b], Transform3D(basis_ * rest[b].basis, pos))

static func _frame(d: Vector3, pole: Vector3) -> Basis:
	d = d.normalized(); var x := d.cross(pole)
	if x.length() < 1e-4: x = d.cross(Vector3(.3, .9, .2))
	x = x.normalized(); return Basis(x, d, x.cross(d))

## Zwei-Knochen-IK. rp = Beugerichtung in der Ruhepose
func _limb(a: String, b: String, c: String, root: Vector3, target: Vector3, pole: Vector3, rp: Vector3) -> void:
	var l1: float = len[a]; var l2: float = len[b]; var d := target - root; var L := clampf(d.length(), absf(l1 - l2) + .02, (l1 + l2) * .998); d = d.normalized(); var e := root + d * L
	var x := (l1 * l1 - l2 * l2 + L * L) / (2 * L); var h := sqrt(maxf(l1 * l1 - x * x, 0)); var pn := (pole - d * pole.dot(d)).normalized(); var m := root + d * x + pn * h
	_aim(a, b, root, m, pn, rp); _aim(b, c, m, e, pn, rp)
	if c.begins_with("hand"): var fr: Basis = g[b + "#"]; _bone(c, fr, e)
	else: g[c] = e

func _aim(b: String, child: String, from: Vector3, to: Vector3, pole: Vector3, rp: Vector3) -> void:
	var r0 := _frame(_o(child) - _o(b), rp); _bone(b, _frame(to - from, pole) * r0.inverse(), from)

# ================================================================ Sturz (Verlet-Ragdoll)
const RP := ["pelvis", "spine_03", "head", "upperarm_l", "upperarm_r", "lowerarm_l", "lowerarm_r", "hand_l", "hand_r", "thigh_l", "thigh_r", "calf_l", "calf_r", "foot_l", "foot_r"]
const RB := [[0, 1], [1, 2], [1, 3], [1, 4], [3, 4], [3, 5], [5, 7], [4, 6], [6, 8], [0, 9], [0, 10], [9, 10], [9, 11], [11, 13], [10, 12], [12, 14], [3, 9], [4, 10], [3, 10], [4, 9], [3, 0], [4, 0], [2, 3], [2, 4]]

func start_ragdoll(v: Vector3) -> void:
	rag_on = true; rag.clear(); rag_c.clear(); var gt := global_transform; var side := sk.right() * randf_range(-1, 1)
	for i in RP.size():
		var q: Vector3 = gt * g[RP[i]]; var hgt := clampf((q.y - gt.origin.y), 0, 1.6); var vv := v * (.75 + hgt * .30) + Vector3.UP * randf_range(.4, 1.6) + side * hgt * 1.2; rag.append({p = q, o = q - vv / 120.0, r = .11 if i in [0, 1, 2] else .055})
	for c: Array in RB: rag_c.append([c[0], c[1], rag[c[0]].p.distance_to(rag[c[1]].p)])
	board_v = v * .7 + Vector3(randf_range(-1.5, 1.5), 2.6, randf_range(-1.5, 1.5)); board_w = Vector3(randf_range(-7, 7), randf_range(-4, 4), randf_range(-9, 9)); board.top_level = true; board.global_transform = last_board
	skel.top_level = false; global_transform = Transform3D.IDENTITY

func stop_ragdoll() -> void:
	rag_on = false; board.top_level = false

func rag_center() -> Vector3: return rag[0].p if rag else sk.position

func _physics_process(dt: float) -> void:
	if not rag_on: return
	for q in rag:
		var v: Vector3 = (q.p - q.o) * .9985; q.o = q.p; var n: Vector3 = q.p + v + Vector3.DOWN * Skater.G * dt * dt; var dv: Vector3 = n - q.p
		var h := sk.ray(q.p - dv.normalized() * .05, n + dv.normalized() * q.r) if dv.length() > 1e-5 else {}
		var f := sk.ray(q.p + Vector3.UP * .5, n - Vector3.UP * q.r)
		if f and f.normal.y > .2: n = f.position + Vector3.UP * q.r; q.o = n - Vector3(dv.x, -dv.y * .22, dv.z) * .955
		elif h and h.normal.y <= .2: var hn: Vector3 = h.normal; n = q.p; q.o = n - (dv - hn * dv.dot(hn) * 1.3) * .8
		q.p = n
	for it in 7:
		for c: Array in rag_c:
			var a: Dictionary = rag[c[0]]; var b: Dictionary = rag[c[1]]; var d: Vector3 = b.p - a.p; var l := maxf(d.length(), 1e-4); var k: Vector3 = d * (.5 * (l - c[2]) / l); a.p += k; b.p -= k
		# Knie/Ellbogen nicht völlig einknicken
		for m: Array in [[9, 13, .34], [10, 14, .34], [3, 7, .22], [4, 8, .22], [2, 0, .5]]:
			var a: Dictionary = rag[m[0]]; var b: Dictionary = rag[m[1]]; var d: Vector3 = b.p - a.p; var l := maxf(d.length(), 1e-4)
			if l < m[2]: var k: Vector3 = d * (.5 * (l - m[2]) / l); a.p += k; b.p -= k
	# Board
	var bt := board.global_transform; board_v.y -= Skater.G * dt; var np := bt.origin + board_v * dt; var h := sk.ray(bt.origin + Vector3.UP * .4, np - Vector3.UP * .02)
	if h and h.normal.y > .2:
		np = h.position + Vector3.UP * .01; board_v = Vector3(board_v.x * .985, absf(board_v.y) * .3 if absf(board_v.y) > 1.2 else 0.0, board_v.z * .985); board_w *= .9; var yb := bt.basis.y; var tgt: Vector3 = h.normal * (1.0 if yb.y >= 0 else -1.0)
		if yb.angle_to(tgt) > .01 and yb.angle_to(tgt) < 3.1: bt.basis = Basis(Quaternion(yb, tgt).slerp(Quaternion.IDENTITY, .88)) * bt.basis
		if tgt.y < 0: np += Vector3.UP * .11
	else:
		var w := sk.ray(bt.origin + Vector3.UP * .1, np + board_v.normalized() * .3 + Vector3.UP * .1)
		if w and absf(w.normal.y) < .3: board_v = board_v.bounce(w.normal) * .4; np = bt.origin
	if board_w.length() > .05: bt.basis = Basis(board_w.normalized(), board_w.length() * dt) * bt.basis
	bt.origin = np; bt.basis = bt.basis.orthonormalized(); board.global_transform = bt

func _rag_draw() -> void:
	global_transform = Transform3D.IDENTITY; var q := func(i: int) -> Vector3: return rag[i].p
	var hx: Vector3 = (q.call(9) - q.call(10)).normalized(); var spine: Vector3 = (q.call(1) - q.call(0)).normalized(); var pb := Basis(hx, spine, hx.cross(spine).normalized()).orthonormalized(); var sx: Vector3 = (q.call(3) - q.call(4)).normalized(); var cu: Vector3 = (q.call(2) - q.call(0)).normalized(); cu = (cu - sx * cu.dot(sx)).normalized(); var cb := Basis(sx, cu, sx.cross(cu).normalized())
	_bone("pelvis", pb, q.call(0)); var P: Vector3 = q.call(0); var par := "pelvis"; var qa := pb.get_rotation_quaternion(); var qb := cb.get_rotation_quaternion()
	for i in 3: var b: String = SPINE[i]; var pr := Basis(qa.slerp(qb, i / 3.0)); P += pr * (_o(b) - _o(par)); _bone(b, Basis(qa.slerp(qb, (i + 1) / 3.0)), P); par = b
	var np := P + cb * (_o("neck_01") - _o("spine_03")); var hd: Vector3 = (q.call(2) - np).normalized(); var hb := Basis(Quaternion(cb.y, (cb.y * .6 + hd * .4).normalized())) * cb; _bone("neck_01", hb, np); _bone("head", hb, np + hb * (_o("head") - _o("neck_01")))
	for s: String in ["l", "r"]:
		var o := 0 if s == "l" else 1; var cpz := P + cb * (_o("clavicle_" + s) - _o("spine_03")); _bone("clavicle_" + s, cb, cpz); var sh := cpz + cb * (_o("upperarm_" + s) - _o("clavicle_" + s)); var el: Vector3 = q.call(5 + o); var ha: Vector3 = q.call(7 + o)
		_limb("upperarm_" + s, "lowerarm_" + s, "hand_" + s, sh, ha, (el - (sh + ha) * .5) + cb * Vector3(0, 0, -.05), Vector3(0, -.2, -1))
		var hip := (q.call(0) as Vector3) + pb * (_o("thigh_" + s) - _o("pelvis")); var kn: Vector3 = q.call(11 + o); var an: Vector3 = q.call(13 + o); _limb("thigh_" + s, "calf_" + s, "foot_" + s, hip, an, (kn - (hip + an) * .5) + pb * Vector3(0, 0, .08), Vector3(0, 0, 1))
		var cfb: Basis = g["calf_" + s + "#"]; _bone("foot_" + s, cfb, g["foot_" + s]); _bone("ball_" + s, cfb, g["foot_" + s] + cfb * (_o("ball_" + s) - _o("foot_" + s)))
