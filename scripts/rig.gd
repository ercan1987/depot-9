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
var curl_ax := {}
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
var snow := false              ## Snowboard: Füße in der Bindung, Winterkleidung
var deck_h := .098
var winter: Array[MeshInstance3D] = []
var sommer: Array[MeshInstance3D] = []
var snowb: MeshInstance3D
var pop := 0.0
var wheel_a := 0.0
var g := {}                    ## letzte globalen Knochenpositionen (lokal)

const DEF := {py = .80, px = -.02, pz = 0.0, yaw = .25, tilt = .22, side = 0.0, bend = .22, twist = .35, head = 0.0,
	flz = -.21, flx = .0, fly = 0.0, flyaw = .45, frz = .25, frx = .0, fry = 0.0, fryaw = 0.05, fbl = 1.0, fbr = 1.0,
	hls = .28, hld = -.42, hlf = .10, hrs = .28, hrd = -.42, hrf = .10, grabl = 0.0, grabr = 0.0, look = 0.0, gz = 0.0, gx = 0.0, bp = 0.0, br = 0.0, by = 0.0, bh = 0.0, roll = 0.0, flip = 0.0, sq = 0.0}

func setup(s: Skater, level: Level) -> void:
	neu = ResourceLoader.exists(FIGUR) and not OS.get_cmdline_user_args().has("alt")   # "alt": alte Figur zum Vergleich
	sk = s; body = load(FIGUR if neu else "res://assets/skater.glb").instantiate(); add_child(body); skel = body.find_children("*", "Skeleton3D", true, false)[0]
	board = load("res://assets/board.glb").instantiate(); add_child(board)
	for i in skel.get_bone_count(): idx[skel.get_bone_name(i)] = i; rest[skel.get_bone_name(i)] = skel.get_bone_global_rest(i)
	for a: Array in [["thigh_l", "calf_l"], ["calf_l", "foot_l"], ["thigh_r", "calf_r"], ["calf_r", "foot_r"], ["upperarm_l", "lowerarm_l"], ["lowerarm_l", "hand_l"], ["upperarm_r", "lowerarm_r"], ["lowerarm_r", "hand_r"]]: len[a[0]] = _o(a[0]).distance_to(_o(a[1]))
	var lo := 9.0
	for m: MeshInstance3D in body.find_children("*", "MeshInstance3D", true, false):
		var n := String(m.name); m.custom_aabb = AABB(Vector3(-3, -3, -3), Vector3(6, 6, 6)); lo = minf(lo, m.mesh.get_aabb().position.y)
		if neu: m.material_override = _sprueh((m.mesh.surface_get_material(0) as BaseMaterial3D).albedo_texture); continue
		var sm := level.dyn_material(null); var src: BaseMaterial3D = m.mesh.surface_get_material(0); sm.set_shader_parameter("albedo_tex", src.albedo_texture)
		if src.normal_texture: sm.set_shader_parameter("normal_tex", src.normal_texture); sm.set_shader_parameter("has_normal", 1.0)
		if n.begins_with("Skin"): sm.set_shader_parameter("rough", .52); sm.set_shader_parameter("sss", .8); sm.set_shader_parameter("tint", Color(1.0, .97, .95))
		elif n.begins_with("Outfit"): sm.set_shader_parameter("rough", .92); sm.set_shader_parameter("cloth", 1.0); sm.set_shader_parameter("fuzz", .7)
		elif n.begins_with("Bean"): sm.set_shader_parameter("rough", .95); sm.set_shader_parameter("fuzz", 1.2)
		elif n.begins_with("Shoes"): sm.set_shader_parameter("rough", .7)
		elif n.begins_with("Eyes"): sm.set_shader_parameter("rough", .12)
		else: sm.set_shader_parameter("cut", .4)
		m.material_override = sm
	sole = _o("foot_l").y - lo; hueft = _o("thigh_l").y - _o("pelvis").y; bein = (len.thigh_l + len.calf_l) / .875
	if neu: fuss_z = -.095
	for m: MeshInstance3D in board.find_children("*", "MeshInstance3D", true, false):
		for i in m.mesh.get_surface_count():
			var src: BaseMaterial3D = m.mesh.surface_get_material(i); var sm := level.dyn_material(src.albedo_texture, src.roughness); sm.set_shader_parameter("tint", src.albedo_color); sm.set_shader_parameter("metal", src.metallic); m.set_surface_override_material(i, sm)
		if String(m.name).begins_with("Wheel"): wheels.append(m)
	p = DEF.duplicate(); t = DEF.duplicate(); noise.noise_type = FastNoiseLite.TYPE_SIMPLEX; noise.frequency = 1.0
	# entspannte Finger
	for s2: String in ["l", "r"]:
		for f: String in ["index", "middle", "ring", "pinky"]:
			for k in 3:
				var b: String = "%s_0%d_%s" % [f, k + 1, s2]
				if idx.has(b): _curl(b, s2, .32 + k * .12)

func _o(b: String) -> Vector3: return rest[b].origin

## Neue Figur (Sprühdosen-Look, tools/figur): gemalte Textur ohne Licht, schwarze Kontur und weiße Außenlinie als Hüllen.
## Fehlt die Datei, fährt die alte Figur. Knochennamen und Blickrichtung sind dieselben, deshalb treibt dieses Skript beide.
const FIGUR := "res://assets/figur/mann.glb"
var neu := false
var hueft := -.009             ## Hüftgelenk unter dem Beckenknochen
var fuss_z := -.045            ## Knöchel hinter dem Punkt, an dem der Fuß aufs Brett gesetzt wird
var bein := 1.0                ## Beinlänge im Verhältnis zur alten Figur: die Hüfthöhe wird damit umgerechnet, damit die Knie gleich stark beugen
var _sm: ShaderMaterial
func _sprueh(tex: Texture2D) -> ShaderMaterial:
	if _sm: return _sm
	_sm = ShaderMaterial.new(); _sm.shader = load("res://shaders/sprueh.gdshader"); _sm.set_shader_parameter("bild", tex)
	var k := ShaderMaterial.new(); k.shader = load("res://shaders/kontur.gdshader"); _sm.next_pass = k
	var w := ShaderMaterial.new(); w.shader = k.shader; w.set_shader_parameter("farbe", Vector3(1, 1, 1)); w.set_shader_parameter("plus", .008); w.set_shader_parameter("tiefe", .30); k.next_pass = w
	return _sm

## Haare: drei Knochen am Kopf, die dem Fahrtwind und jedem Ruck nachgeben und nachschwingen
var hp := Vector3.ZERO
var hv := Vector3.ZERO
func _haare(dt: float, tempo: Vector3) -> void:
	if not idx.has("hair_b") or dt <= 0: return
	var kopf: Basis = (global_transform.basis * skel.get_bone_global_pose(idx["head"]).basis).orthonormalized()
	var zug: Vector3 = kopf.inverse() * (-tempo * .05 - global_transform.basis * acc * (.006 if not rag_on else 0.0))
	zug = zug.limit_length(.75); zug.y = clampf(zug.y, -.12, .5); hv += ((zug - hp) * 90.0 - hv * 7.5) * minf(dt, .03); hp += hv * minf(dt, .03)
	# x/z: Fahrtwind und Ruck von vorn oder von der Seite; y: im Fallen hebt es die Haare an, bei der Landung drückt es sie an den Kopf
	skel.set_bone_pose_rotation(idx["hair_b"], Quaternion(Vector3.RIGHT, -hp.z + hp.y * .8) * Quaternion(Vector3.BACK, hp.x))
	skel.set_bone_pose_rotation(idx["hair_l"], Quaternion(Vector3.RIGHT, -hp.z * .8) * Quaternion(Vector3.BACK, hp.x * .8 + hp.y * .6))
	skel.set_bone_pose_rotation(idx["hair_r"], Quaternion(Vector3.RIGHT, -hp.z * .8) * Quaternion(Vector3.BACK, hp.x * .8 - hp.y * .6))

## Farbe von Brett und Shirt (Adventure); Weiß = wie gekauft
var _brettfarbe := {}
func farben(brett: Color, kleid: Color) -> void:
	for m: MeshInstance3D in body.find_children("Outfit*", "MeshInstance3D", true, false): if m.material_override is ShaderMaterial and m.layers != 1 << 9: m.material_override.set_shader_parameter("stoff", Vector3(kleid.r, kleid.g, kleid.b) if kleid != Color.WHITE else Vector3.ZERO)
	for m: MeshInstance3D in board.find_children("*", "MeshInstance3D", true, false):
		if String(m.name).begins_with("Wheel") or m.layers == 1 << 9: continue
		for i in m.get_surface_override_material_count():
			var sm := m.get_surface_override_material(i) as ShaderMaterial
			if sm == null: continue
			if not _brettfarbe.has(sm): _brettfarbe[sm] = sm.get_shader_parameter("tint")
			var c: Color = _brettfarbe[sm] if _brettfarbe[sm] is Color else Color.WHITE; sm.set_shader_parameter("tint", c * brett)

## Umziehen fürs Skigebiet: Steppjacke, Schneehose, Brille und Snowboard statt T-Shirt und Skateboard
func set_snow(on: bool) -> void:
	snow = on; deck_h = .070 if on else .098
	if on and winter.is_empty() and snowb == null and ResourceLoader.exists("res://assets/ski/winter.glb"):
		var w: Node = load("res://assets/ski/winter.glb").instantiate()
		for m: MeshInstance3D in (w.find_children("*", "MeshInstance3D", true, false) if not neu else []):   # die Winterkleidung passt nur der alten Figur
			var n := MeshInstance3D.new(); n.name = m.name; n.mesh = m.mesh; n.skin = m.skin; n.custom_aabb = AABB(Vector3(-3, -3, -3), Vector3(6, 6, 6)); n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; skel.add_child(n); n.skeleton = n.get_path_to(skel); var src: BaseMaterial3D = m.mesh.surface_get_material(0); var sm := sk.level.dyn_material(src.albedo_texture, src.roughness); sm.set_shader_parameter("tint", src.albedo_color); sm.set_shader_parameter("fuzz", .5 if String(m.name).begins_with("Schal") else .25); n.material_override = sm; winter.append(n); _schattenfigur(n)
		w.free(); var b: Node = load("res://assets/ski/rides.glb").instantiate(); var o: MeshInstance3D = b.find_child("Snowboard", true, false); snowb = MeshInstance3D.new(); snowb.mesh = o.mesh; snowb.position.y = .018; board.add_child(snowb); snowb.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		for i in o.mesh.get_surface_count():
			var src := o.mesh.surface_get_material(i); var nm := src.resource_name; var t: Texture2D = null; var c := Color.WHITE; var ro := .4; var me := 0.0
			if src is BaseMaterial3D: t = src.albedo_texture; c = src.albedo_color; ro = src.roughness; me = src.metallic
			elif src is ShaderMaterial: c = src.get_shader_parameter("tint"); ro = src.get_shader_parameter("rough"); me = src.get_shader_parameter("metal")
			if nm == "BrettOben": t = load("res://assets/ski/brett_o.png"); c = Color.WHITE
			elif nm == "BrettUnten": t = load("res://assets/ski/brett_u.png"); c = Color.WHITE
			var sm := sk.level.dyn_material(t, ro); sm.set_shader_parameter("tint", c); sm.set_shader_parameter("metal", me); snowb.set_surface_override_material(i, sm)
		b.free(); _schattenfigur(snowb)
		for m: MeshInstance3D in body.find_children("*", "MeshInstance3D", true, false):
			if String(m.name).left(6) == "Outfit" or String(m.name).left(5) == "Shoes": sommer.append(m)
		for m: MeshInstance3D in board.find_children("*", "MeshInstance3D", true, false):
			if m != snowb and m.get_parent() != snowb and m.layers != 1 << 9: sommer.append(m)
	for m in winter: m.visible = on
	if snowb: snowb.visible = on
	for m in sommer: m.visible = not on
## Kopie für die Schattenkarte der Sonne (Ebene 10)
func _schattenfigur(m: MeshInstance3D) -> void:
	var q := MeshInstance3D.new(); var sm := ShaderMaterial.new(); sm.shader = load("res://shaders/tiefe.gdshader"); q.mesh = m.mesh; q.skin = m.skin; q.custom_aabb = m.custom_aabb; q.layers = 1 << 9; q.material_override = sm; m.add_child(q)
	if m.skin: q.skeleton = q.get_path_to(skel)
	else: q.skeleton = NodePath()

func _curl(b: String, s: String, a: float) -> void:
	# Beugeachse: Handfläche aus Ruhepose (Finger nach außen, Daumen vorne) -> um Fahrtachse Z
	if not curl_ax.has(b):
		var ax := (_o("pinky_01_" + s) - _o("index_01_" + s)).normalized() * (-1.0 if s == "l" else 1.0); curl_ax[b] = [(skel.get_bone_global_rest(skel.get_bone_parent(idx[b])).basis.inverse() * ax).normalized(), skel.get_bone_rest(idx[b]).basis.get_rotation_quaternion()]
	skel.set_bone_pose_rotation(idx[b], Quaternion(curl_ax[b][0], a) * curl_ax[b][1])

func set_blink(v: float) -> void:
	for m: MeshInstance3D in find_children("*", "MeshInstance3D", true, false): m.set_instance_shader_parameter("blink", v)

# ================================================================ Federn: jeder Wert hat Schwung und wippt nach
## [Frequenz, Dämpfung] – kleine Dämpfung = mehr Nachschwingen
const SPR := {py = [15.0, .52], px = [12.0, .6], pz = [12.0, .6], yaw = [13.0, .62], tilt = [13.0, .55], side = [12.0, .5], bend = [12.0, .5], twist = [12.5, .5], head = [13.0, .6], look = [9.0, .75],
	hls = [11.5, .45], hld = [11.5, .42], hlf = [11.5, .45], hrs = [10.8, .45], hrd = [10.8, .42], hrf = [10.8, .45], roll = [11.0, .55], sq = [15.0, .40], by = [24.0, .72], bp = [27.0, .62], br = [20.0, .6], bh = [24.0, .7]}
const FAST := [30.0, .85]
var v := {}
var noise := FastNoiseLite.new()
var acc := Vector3.ZERO        ## Beschleunigung aus Sicht des Körpers
var lvel := Vector3.ZERO
var lup := Vector3.UP
var press := 0.0               ## Fliehkraft in der Rampe
var cheer := 0.0
var cheer2 := false
var wobble := 0.0
var getup := 0.0
var idle_act := 0
var idle_t := 0.0
var curl_l := .3
var curl_r := .3
var curl_t := 0.0
var caught := true

func kick(d: Dictionary) -> void:
	for k: String in d: v[k] = v.get(k, 0.0) + d[k]

func _spring(dt: float) -> void:
	var n := clampi(ceili(dt / .010), 1, 6); var h := minf(dt, .06) / n; var soft := lerpf(1.0, .5, clampf(getup / .7, 0, 1))
	for k: String in p:
		var c: Array = SPR.get(k, FAST); var w: float = c[0] * soft; var z: float = c[1]; var x: float = p[k]; var y: float = v.get(k, 0.0); var tg: float = t[k]
		for i in n: y += ((tg - x) * w * w - 2.0 * z * w * y) * h; x += y * h
		p[k] = x; v[k] = y

## Snowboard: beide Füße fest, breiter Stand, Kanten statt Anschieben
func _snow_targets() -> void:
	if sk.st == Skater.S.RIDE: return
	t.fbl = 1.0; t.fbr = 1.0; t.flx = 0.0; t.frx = 0.0; t.fly = 0.0; t.fry = 0.0; t.flz = -.25; t.frz = .25; t.flyaw = .32; t.fryaw = -.22; t.yaw = clampf(t.yaw, -.1, .42); t.py = minf(t.py - .02, .80); t.bp *= .6; t.pz = clampf(t.pz, -.12, .12); t.px = clampf(t.px, -.05, .06)
	if sk.st == Skater.S.GROUND:
		var sp := clampf(sk.speed() / 14.0, 0, 1); var c := sk.steer * clampf(sk.speed() / 7.0, 0, 1); t.br = -c * .42 * (.4 + sp); t.roll = -c * .34 * (.5 + sp); t.py -= sp * .10 + absf(c) * .06; t.tilt += sp * .10; t.hls += .12 * sp; t.hrs += .14 * sp; t.hld += .10 * sp + maxf(c, 0) * .22; t.hrd += .08 * sp + maxf(-c, 0) * .22
		if sk.speed() < .5 and not sk.crouching: t.py = .74; t.hld = -.46; t.hrd = -.46; t.hls = .18; t.hrs = .18; t.tilt = .12
		if sk.down_hold > .14 and not sk.crouching and not sk.manual and sk.speed() > .6: t.by = 1.15; t.bp = 0.0; t.br = .34; t.py = .62; t.tilt = .30; t.hld = -.02; t.hrd = -.02; t.yaw = .1   # quer stellen und abschwingen

func n1(ch: float, f: float) -> float: return noise.get_noise_2d(time * f * 100.0, ch * 531.0) * 1.8

## Ereignisse aus Physik und Spiel als Körper-Impulse
func on_event(k: String, val: Variant) -> void:
	match k:
		"ollie", "boost":
			var a := .6 + .5 * float(val if val != null else .5); kick({py = 2.6 * a, tilt = -4.2 * a, bend = -3.0 * a, hld = 3.0 * a, hrd = 4.4 * a, hls = 1.0 * a, hrs = 1.0 * a, head = 2.0 * a, sq = 1.9 * a})
		"vert": kick({py = 1.8, tilt = -3.0, hld = 1.8, hrd = 3.2, sq = 1.2})
		"land":
			var i := clampf(float(val) / 7.0, .2, 1.3); kick({py = -3.4 * i, tilt = 3.6 * i, bend = 3.0 * i, hld = 4.2 * i, hrd = 3.6 * i, hls = 2.4 * i, hrs = 2.8 * i, head = -3.0 * i, roll = randf_range(-.8, .8) * i, sq = -2.6 * i})
		"sloppy": wobble = .9; kick({roll = randf_range(-3, 3), side = randf_range(-3, 3)})
		"grind": kick({py = -2.4, hld = 4.0, hrd = 4.4, hls = 2.0, hrs = 2.0, side = randf_range(-1.2, 1.2), sq = -1.4})
		"offrail": kick({py = 1.0, tilt = -1.6})
		"lip": kick({py = -2.0, hld = 3.0, hrd = 3.5})
		"revert": kick({twist = -7.0, hls = 3.0, hrs = 3.0, py = -1.6, sq = -.9})
		"catch": kick({py = -1.3, hld = 1.5, hrd = 1.5})
		"cheer": cheer = 1.25; cheer2 = bool(val)

# ================================================================ Zielpose je Zustand
func _targets(dt: float) -> void:
	for k: String in DEF: t[k] = DEF[k]
	var sp := sk.speed(); var c := sk.crouching; var ct := clampf(sk.crouch_t / .22, 0, 1); var tr := sk.trick; var ew := clampf(sp / 7.0, 0, 1)
	# Lebendigkeit: Atmen, Ausgleichsbewegungen, Fahrbahn
	var rough := (.9 if sk.surf == "asphalt" else .45) * ew * float(sk.st == Skater.S.GROUND)
	t.py += sin(time * 1.9) * .010 + n1(1, .22) * .022 * rough; t.side += n1(2, .012) * .10; t.twist += n1(3, .010) * .16; t.hld += n1(4, .016) * .09; t.hrd += n1(5, .015) * .09; t.hlf += n1(6, .013) * .12; t.hrf += n1(7, .014) * .12; t.hls += n1(8, .011) * .05; t.hrs += n1(9, .012) * .05
	wobble = maxf(0, wobble - dt); cheer = maxf(0, cheer - dt); getup = maxf(0, getup - dt)
	var cl := .32; var cr := .32
	match sk.st:
		Skater.S.GROUND:
			var st := sk.steer * ew
			t.roll = -st * .44; t.br = -st * .16; t.side = t.side - st * .22; t.twist -= st * .38; t.look = -st * .75; t.py -= absf(st) * .07; t.tilt += absf(st) * .10
			t.hls += .01 + absf(st) * .26 + ew * .03; t.hrs += .02 + absf(st) * .26 + ew * .03; t.hld -= .04 * (1.0 - absf(st)); t.hrd -= .05 * (1.0 - absf(st)); t.hlf += .07; t.hrf -= .09; t.hld += maxf(st, 0) * .26; t.hrd += maxf(-st, 0) * .26; t.hlf += st * .16; t.hrf -= st * .16
			t.py -= clampf(sp - 6, 0, 6) * .014
			# Rampe: in der Kurve zusammendrücken, oben strecken (Pumpen)
			t.py -= clampf(press * .0085, -.06, .24); t.tilt += clampf(press * .010, 0, .30); t.hld += clampf(press * .006, 0, .16); t.hrd += clampf(press * .006, 0, .16)
			if sk.on_ramp(): t.look += 0.0; t.head = .35 if sk.vel.y > 0 else -.2; t.hls += .10; t.hrs += .14
			if c:
				t.py = lerpf(t.py, .47, ct); t.tilt = lerpf(t.tilt, .64, ct); t.bend = .36 * ct + .2; t.hls = .30; t.hld = -.40; t.hlf = -.12; t.hrs = .46; t.hrd = -.26; t.hrf = -.30; t.head = .28; t.py += sin(time * 9.0) * .010
			if sk.manual:
				var s := float(sk.manual); var b := sk.bal; var f := smoothstep(.35, .9, absf(b)); t.bp = .30 * s + b * .09 + n1(11, .05) * .03; t.pz = .15 * s; t.py = .71 - f * .05; t.side = .10 * s + b * .34; t.frz = .33 if s > 0 else .19; t.flz = -.19 if s > 0 else -.33
				t.hls = .46; t.hrs = .47; t.hld = -.11 + b * .30 + sin(time * 10.5) * .26 * f; t.hrd = -.07 - b * .30 + cos(time * 9.7) * .28 * f; t.hlf = .06 + cos(time * 10.5) * .2 * f; t.hrf = .04 + sin(time * 9.7) * .2 * f; cl = .1; cr = .1
			elif not c and sp > .3 and sp < Skater.CRUISE - .3 and sk.up.y > .93 and sk.land_t > .4 and sk.down_hold < .1 and absf(sk.steer) < .7 and cheer <= 0: _push(dt)
			else: push_ph = 0.0
			if sp < .5 and not c: _idle(dt)
			else: idle_t = 0.0; idle_act = 0
			if sk.down_hold > .14 and not c and not sk.manual and sp > .6:   # Bremsen: Gewicht nach hinten, Tail schleift
				t.bp = .20; t.pz = .15; t.tilt = -.02; t.bend = .05; t.hls = .5; t.hld = .0; t.hrs = .42; t.hrd = -.22; t.hlf = .25; t.py = .74
			if wobble > 0: var w := wobble / .9; t.hls += .22 * w; t.hrs += .22 * w; t.hld = .10 + sin(time * 13.0) * .30 * w; t.hrd = .10 + cos(time * 12.0) * .30 * w; t.roll += sin(time * 8.0) * .16 * w; t.py -= .10 * w
			if cheer > 0 and not c and not sk.manual:
				var u := clampf(cheer * 4.0, 0, 1) * clampf((1.25 - cheer) * 8.0, 0, 1); var pump := sin(time * 15.0) * .07
				t.hrs = lerpf(t.hrs, .16, u); t.hrd = lerpf(t.hrd, .56 + pump, u); t.hrf = lerpf(t.hrf, .10, u); cr = 1.25; t.head = .25; t.tilt = lerpf(t.tilt, .05, u)
				if cheer2: t.hls = lerpf(t.hls, .2, u); t.hld = lerpf(t.hld, .56 + pump, u); t.hlf = lerpf(t.hlf, .1, u); cl = 1.25
		Skater.S.AIR, Skater.S.VERT:
			var vert := sk.st == Skater.S.VERT; var left := sk.eta(); var a := sk.air_t; var rise := clampf(1.0 - a / .20, 0, 1); var reach := clampf(1.0 - left / .26, 0, 1) * float(a > .18)
			t.py = lerpf(.60 if not vert else .52, .86, rise * (.9 if vert else .5)); t.py = lerpf(t.py, .80, reach); t.tilt = lerpf(.50, .20, reach); t.bend = lerpf(.34, .16, reach)
			t.hls = .38; t.hld = -.14 + rise * .22 - reach * .14; t.hlf = .20; t.hrs = .40; t.hrd = .04 + rise * .26 - reach * .24; t.hrf = -.02; cl = .12; cr = .12
			t.twist = .30 - clampf(sk.spin_v * .13, -.95, .95) * (1.0 - reach * .7); t.yaw = .2 - clampf(sk.spin_v * .04, -.3, .3); t.side += clampf(sk.spin_v * .035, -.25, .25); t.look = -clampf(sk.spin_v * .16, -1.0, 1.0); t.hlf -= sk.spin_v * .02; t.hrf += sk.spin_v * .02
			t.head = -.30 if sk.vel.y < 0 else .05
			if not vert and not sk.launch_rail:   # Pop: Nase hoch, dann Vorderfuß zieht das Board gerade
				t.bp = .66 * smoothstep(0, .05, a) * (1.0 - smoothstep(.07, .24, a)) - .14 * smoothstep(.24, .42, a) * (1.0 - reach); t.flz = lerpf(-.08, -.25, smoothstep(.03, .18, a)); t.fly = .05 * rise
			t.bh = .07 * (1.0 - reach)
			var schweb := clampf(1.0 - absf(sk.vel.y) / 4.5, 0, 1) * smoothstep(.10, .26, a) * (1.0 - reach); var fall := clampf(-sk.vel.y / 7.0, 0, 1) * (1.0 - reach)
			t.py -= .07 * schweb; t.bend += .06 * schweb; t.hld += .15 * schweb + .08 * fall; t.hrd += .11 * schweb + .13 * fall; t.hls += .07 * schweb; t.hrs += .08 * schweb + .05 * fall; t.side += n1(12, .03) * .05 * schweb
			if not vert and not sk.launch_rail: t.bp -= .07 * fall
			if tr and not tr.get("grab", false) and tr.get("kind", "") in ["", "flip3", "mctwist"]: _flip_pose(clampf(tr.t / tr.dur, 0, 1)); caught = false
			elif not caught: caught = true; on_event("catch", null)
			if tr and (tr.get("grab", false) or tr.get("kind", "") in ["spin", "backflip", "mctwist", "snow"]):
				_grab_pose(tr)
				if t.grabr > .5: cr = 1.1
				if t.grabl > .5: cl = 1.1
		Skater.S.GRIND: _grind_pose(tr); cl = .1; cr = .1
		Skater.S.LIP:
			var b := sk.bal; var f := smoothstep(.35, .9, absf(b)); t.py = .58; t.tilt = .44; t.hls = .50; t.hrs = .50; t.hld = .08 + b * .32 + sin(time * 10.0) * .24 * f; t.hrd = .12 - b * .32 + cos(time * 9.4) * .24 * f; t.roll = b * .42; t.bp = 0.0 if sk.lip_name == "Axle Stall" else .18; t.pz = .05; t.head = -.35
		Skater.S.RIDE: _ride_pose(); cl = lerpf(1.15, .15, sk.hands); cr = cl
		Skater.S.WALL: t.py = .58; t.tilt = .40; t.hls = .55; t.hrs = .52; t.hld = .05; t.hrd = .22; t.roll = .12; t.head = .1
	curl_l = lerpf(curl_l, cl, 1.0 - exp(-dt * 12.0)); curl_r = lerpf(curl_r, cr, 1.0 - exp(-dt * 12.0))

## In der Achterbahn: sitzen, Bügel greifen oder Hände hoch, von den Kurven hin und her geworfen
func _ride_pose() -> void:
	var h := sk.hands; var v := sk.level.ride_speed(); var sh := clampf(v / 20.0, 0, 1)
	t.px = 0.0; t.pz = .10; t.py = .30 + n1(21, .05) * .016 * sh; t.yaw = PI / 2; t.tilt = 0.0; t.twist = 0.0; t.bend = lerpf(.16, -.08, h) + n1(24, .02) * .10 * sh; t.side = clampf(acc.x * .010, -.30, .30) + n1(22, .02) * .08 * sh
	for s in ["l", "r"]: t["fb" + s] = 0.0; t["f" + s + "yaw"] = PI / 2; t["f" + s + "z"] = -.52; t["f" + s + "y"] = -.02; t["h" + s + "s"] = lerpf(.03, .22 + n1(26, .03) * .22 * sh, h); t["h" + s + "d"] = lerpf(-.24, .50 + n1(27, .025) * .14, h); t["h" + s + "f"] = lerpf(.44, .06 - sh * .16, h)
	t.flx = -.13; t.frx = .13; t.look = clampf(-acc.x * .010, -.4, .4); t.head = .10

## Fliptrick: antreten – Beine anziehen – Board suchen – fangen
func _flip_pose(u: float) -> void:
	var tr := sk.trick; var sgn := -signf(float(tr.get("roll", 0)) + .001) if tr.get("roll", 0) != 0 else 0.0; var shove := float(tr.get("yaw", 0)); var k1 := smoothstep(0, .16, u) * (1.0 - smoothstep(.22, .46, u)); var tuck := smoothstep(.10, .34, u) * (1.0 - smoothstep(.68, .96, u))
	t.fbl = 1.0 - smoothstep(.02, .16, u) * (1.0 - smoothstep(.80, .98, u)); t.fbr = 1.0 - smoothstep(.04, .2, u) * (1.0 - smoothstep(.76, .95, u))
	t.flx = .27 * k1 * sgn - .05 * tuck; t.flz = -.22 - .17 * k1; t.fly = .07 * k1 + .27 * tuck; t.flyaw = .45 + .5 * k1; t.frx = .24 * k1 * signf(shove) if shove != 0 else .05 * tuck; t.frz = .25 + (.12 * k1 if shove != 0 else .03 * tuck); t.fry = .05 * k1 + .25 * tuck
	t.py = .78 - .05 * tuck; t.tilt = .40 + .16 * tuck; t.bend = .34; t.bh = .05 + .11 * sin(u * PI); t.bp = 0.0; t.head = -.62 * (1.0 - smoothstep(.8, 1.0, u))
	t.hls = .34 + .06 * tuck; t.hrs = .36 + .06 * tuck; t.hld = -.16 + .16 * tuck; t.hrd = -.02 + .20 * tuck; t.hlf = .24 - .22 * k1; t.hrf = -.02 + .26 * k1; t.twist = .35 - .4 * k1 + .15 * tuck

const GPOSE := {
	"Indy": {tilt = .95, bend = .5, twist = .2, side = -.08, yaw = .15, o = [.50, .46, -.12]}, "Melon": {tilt = .92, bend = .5, twist = -.35, side = .14, yaw = -.1, o = [.52, .42, -.20]},
	"Crail": {tilt = .86, bend = .5, twist = .62, side = .16, pz = -.10, py = .48, o = [.52, .46, -.14]}, "Japan Air": {tilt = .30, bend = .10, twist = -.42, side = .10, px = .14, py = .50, bh = .16, head = .4, o = [.46, .60, -.12]}, "Nosegrab": {tilt = .80, bend = .45, twist = .55, side = .22, pz = -.13, py = .50, frz = .30, o = [.55, .48, -.16]}, "Tailgrab": {tilt = .70, bend = .42, twist = -.30, side = -.26, pz = .15, py = .50, flz = -.30, o = [.55, .50, .10]},
	"Method": {tilt = .10, bend = -.18, twist = -.30, side = .12, px = .20, py = .58, bh = .20, head = .5, o = [.46, .62, -.15]}, "Stalefish": {tilt = .66, bend = .42, twist = .65, side = -.20, px = .06, o = [.54, .50, .15]},
	"Madonna": {tilt = .72, bend = .40, twist = -.45, side = .20, pz = .06, free = 1.0, o = [.55, .52, -.10]}, "Crossbone": {tilt = .82, bend = .5, twist = .35, side = -.20, pz = -.08, o = [.54, .50, .06]}}

func _grab_pose(tr: Dictionary) -> void:
	var gd: Array = tr.get("def", Tricks.S_GRAB[0]); var hold := 1.0 if tr.get("held", true) else 0.0; var w := smoothstep(.02, .30, tr.t) * hold; var q: Dictionary = GPOSE.get(gd[0], GPOSE.Indy); var poke := sin(time * 3.6) * .06 * w
	t.py = lerpf(.60, q.get("py", .45), hold); t.gz = gd[3]; t.gx = gd[4]; t.bp = (gd[5] + poke) * w; t.br = (gd[6] - poke) * w; t.bh = lerpf(.05, q.get("bh", .10), w)
	for k: String in ["tilt", "bend", "twist", "side", "yaw", "pz", "px", "head", "flz", "frz"]:
		if q.has(k): t[k] = lerpf(t[k], q[k], maxf(w, hold * .6))
	var o: Array = q.o
	if gd[2] == 0: t.grabr = hold; t.hls = o[0]; t.hld = o[1] + poke; t.hlf = o[2]
	else: t.grabl = hold; t.hrs = o[0]; t.hrd = o[1] + poke; t.hrf = o[2]
	if q.get("free", 0.0) > 0: t.fbl = 1.0 - w; t.flx = -.30 * w; t.flz = -.40; t.fly = -.18 * w   # Fuß vom Board
	if tr.get("kind", "") == "spin": t.twist = -.9; t.py = .42; t.look = -1.0

func _grind_pose(tr: Dictionary) -> void:
	var b := sk.bal; var f := smoothstep(.30, .9, absf(b)); var by: float = tr.get("yaw", 0.0); var bp: float = tr.get("pitch", 0.0); var jit := n1(21, .5)
	t.by = by + n1(22, .05) * .05; t.bp = bp + jit * .012; t.bh = (-.045 if absf(by) < 1.0 else -.085) + absf(jit) * .005; t.roll = b * .44; t.pz = bp * .55; t.side = b * .24 + bp * .35; t.py = .59 - f * .06 + n1(23, .10) * .02; t.tilt = .38; t.bend = .32
	t.hls = .46; t.hrs = .48; t.hld = -.06 + b * .32 + sin(time * 11.0) * .30 * f - bp * .5; t.hrd = -.02 - b * .32 + cos(time * 10.2) * .32 * f + bp * .5; t.hlf = .10 + cos(time * 11.0) * .22 * f; t.hrf = .06 + sin(time * 10.2) * .22 * f; t.look = 0.0; t.head = -.15
	if absf(by) > 1.0: t.twist = .85 if by > 0 else -.35; t.yaw = .25 - signf(by) * .10; t.tilt = .46; t.py -= .03   # Slide: Schultern gegen das Board verdreht
	if tr.get("dark", false): t.flip = PI; t.bh = .02

## Stillstand: Gewicht verlagern, Board mit dem Fuß rollen, umschauen, Mütze richten
func _idle(dt: float) -> void:
	idle_t += dt; t.frz = .27; t.frx = .24; t.fry = -.095; t.fryaw = .5; t.fbr = 0.0; t.px = .08 + n1(31, .006) * .05; t.yaw = .5; t.tilt = .05; t.bend = .08; t.hls = .19; t.hrs = .19; t.hld = -.50; t.hrd = -.50; t.hlf = .06 + n1(32, .008) * .08; t.hrf = .04 + n1(33, .008) * .08; t.side = n1(34, .006) * .09; t.look = n1(35, .005) * 1.1; t.head = n1(36, .006) * .3
	if idle_t > 2.6 and idle_act == 0: idle_act = randi_range(1, 2)
	if idle_t > 5.2: idle_t = 0.0; idle_act = 0
	var u := smoothstep(2.6, 3.1, idle_t) * (1.0 - smoothstep(4.6, 5.1, idle_t))
	if idle_act == 1: t.hrs = lerpf(t.hrs, .03, u); t.hrd = lerpf(t.hrd, (.34 if not neu else .23) + sin(time * 7.0) * .015, u); t.hrf = lerpf(t.hrf, .13 if not neu else .17, u); t.head = lerpf(t.head, -.25, u)
	elif idle_act == 2: t.pz -= sin((idle_t - 2.6) * 3.2) * .05 * u; board_roll = sin((idle_t - 2.6) * 3.2) * .11 * u
	else: board_roll = 0.0
var board_roll := 0.0

func _push(dt: float) -> void:
	push_ph = fmod(push_ph + dt / .86, 1.0); var u := push_ph
	if u < .66:   # Fuß am Boden: vor -> zurück, dann Schwung nach vorn
		var a := u / .66; var ground := a < .50; var z := lerpf(-.20, .56, a / .50) if ground else lerpf(.56, .27, (a - .50) / .50); var y := -.095 if ground else lerpf(-.095, .15, sin((a - .50) / .50 * PI * .85))
		var into := clampf(a * 7.0, 0, 1); t.frz = z; t.frx = .23 * into; t.fry = lerpf(.06, y, into); t.fryaw = 1.35; t.fbr = 0.0; t.flyaw = 1.15; t.px = .03; t.yaw = 1.0; t.twist = .15
		var drive := sin(clampf(a / .50, 0, 1) * PI); t.pz = -.06 - .07 * drive; t.tilt = .34 + .22 * drive; t.bend = .22 + .10 * drive; t.py = .77 - .09 * drive
		var s := cos(a * TAU); t.hls = .22; t.hrs = .22; t.hlf = .22 + s * .40; t.hrf = .10 - s * .44; t.hld = -.36 + absf(s) * .10; t.hrd = -.34 + absf(s) * .10; t.side = -s * .07; t.head = .1
		if a < .1 and push_last > .5: Sfx.play("push", -9, randf_range(.9, 1.1))
	push_last = u
var push_last := 0.0

# ================================================================ Aufbau der Pose
func _process(dt: float) -> void:
	if sk == null: return
	time += dt; RenderingServer.global_shader_parameter_set("wind", clampf((sk.vel.length() if not rag_on else 3.0) / 10.0, .05, 1.3))
	if rag_on: body.scale = Vector3.ONE; body.position = Vector3.ZERO; _rag_draw(dt); _haare(dt, (rag[2].p - rag[2].o) * 60.0 if rag.size() > 2 else Vector3.ZERO); return
	if sk.st == Skater.S.FOOT: body.scale = Vector3.ONE; body.position = Vector3.ZERO; _fuss_draw(dt); _haare(dt, sk.vel); return
	var vt := sk.vis(); var pos: Vector3 = vt[0]; var u: Vector3 = vt[1]; var f: Vector3 = vt[2]; var r := f.cross(u).normalized(); var root := Basis(r, u, -f)
	# Trägheit: Beschleunigung zieht an Armen und Oberkörper, Fliehkraft drückt in die Knie
	if dt > 0:
		var raw := (root.inverse() * (sk.vel - lvel) / dt).limit_length(55); lvel = sk.vel; acc = acc.lerp(raw, 1.0 - exp(-dt * 18.0)); var cv := sk.up.angle_to(lup) / dt * sk.speed() * float(sk.st == Skater.S.GROUND) * signf((sk.up - lup).dot(sk.vel) * -1.0 + .0001); lup = sk.up; press = lerpf(press, clampf(cv, -20, 45), 1.0 - exp(-dt * 12.0))
		var q := minf(dt, .03); kick({hlf = -acc.x * .16 * q, hrf = -acc.x * .16 * q, hls = acc.z * .14 * q, hrs = -acc.z * .14 * q, hld = -acc.y * .20 * q, hrd = -acc.y * .20 * q, side = -acc.z * .10 * q, tilt = -acc.x * .09 * q})
	_targets(dt)
	if snow: _snow_targets()
	_spring(dt); _haare(dt, sk.vel)
	p.py = clampf(p.py, .30, .93); p.tilt = clampf(p.tilt, -.5, 1.35)
	if neu:   # gezeichnete Figur: beim Absprung strecken, bei der Landung stauchen (Volumen bleibt)
		var q := clampf(p.sq, -.13, .11) * float(sk.st != Skater.S.RIDE); var b := 1.0 / sqrt(1.0 + q); body.scale = Vector3(b, 1.0 + q, b); body.position = Vector3(0, -q * (deck_h + .012), 0)
	global_transform = Transform3D(root, pos)
	var kind: String = sk.trick.get("kind", "") if sk.trick else ""; var whole := Basis.IDENTITY; var piv := Vector3(0, .75, 0)
	if kind == "snow":   # ganzer Körper um die Trickachse, am Ende immer wieder aufrecht
		var q := clampf(sk.trick.t / sk.trick.dur, 0, 1); var ax: Vector3 = sk.trick.axis; ax = Vector3(ax.x * (-1.0 if sk.switch else 1.0), ax.y, ax.z).normalized(); whole = Basis(ax, TAU * float(sk.trick.turns) * (smoothstep(0, 1, q) * .45 + q * .55)); piv = Vector3(0, .62, 0)
	if kind in ["backflip", "mctwist"]:
		var uu := smoothstep(0, 1, clampf(sk.trick.t / sk.trick.dur, 0, 1)); whole = Basis(Vector3.RIGHT, TAU * uu * (-1.0 if sk.switch else 1.0)) if kind == "backflip" else Basis(Vector3(1, 0, .3).normalized(), sin(uu * PI) * 1.9)
	var lean := Basis(Vector3.FORWARD, p.roll * (-1.0 if sk.switch else 1.0))
	# ----- Board
	var bb := lean * Basis(Vector3.UP, p.by) * Basis(Vector3.RIGHT, p.bp) * Basis(Vector3.BACK, p.br + p.flip); var spinb := Basis.IDENTITY
	if sk.trick and not sk.trick.get("grab", false) and not sk.trick.get("grind", false) and sk.trick.dur > 0 and kind != "snow":
		var e := clampf(sk.trick.t / sk.trick.dur, 0, 1); e = smoothstep(.06, .90, e) * .55 + clampf((e - .06) / .84, 0, 1) * .45
		spinb = Basis(Vector3.UP, TAU * float(sk.trick.get("yaw", 0)) * e) * Basis(Vector3.RIGHT, TAU * float(sk.trick.get("pitch", 0)) * e) * Basis(Vector3.BACK, TAU * float(sk.trick.get("roll", 0)) * e)
	var pivot := Vector3(0, .055, 0)
	var off := Vector3(0, p.bh, 0)
	if absf(p.bp) > .02 and sk.st in [Skater.S.GROUND, Skater.S.GRIND, Skater.S.LIP]:  # um die Achse kippen
		var z := .178 * signf(p.bp); off += Vector3(0, .027, z) - Basis(Vector3.UP, p.by) * Basis(Vector3.RIGHT, p.bp) * Vector3(0, .027, z); off.x = 0
	off.z += board_roll if sk.st == Skater.S.GROUND and sk.speed() < .5 else 0.0
	var bt := Transform3D(bb * spinb, off + pivot - (bb * spinb) * pivot)
	bt = Transform3D(whole, piv - whole * piv) * bt
	if sk.st == Skater.S.RIDE: bt = Transform3D(Basis(Vector3.RIGHT, -PI * .5 + .14), Vector3(0, .62, .50))
	if board_in > 0:   # nach einem Sturz springt das Board unter die Füße zurück
		board_in = maxf(0, board_in - dt / .30); var bg := global_transform * bt; var w := smoothstep(0, 1, 1.0 - board_in); var bm := board_t0.interpolate_with(bg, w); bm.origin.y += sin(w * PI) * .25; board.global_transform = bm
		if board_in <= 0: board.top_level = false; board.transform = bt
	else: board.transform = bt
	var bstat := Transform3D(whole, piv - whole * piv) * Transform3D(bb, off + pivot - bb * pivot)
	wheel_a += sk.speed() * dt / .027 * (1.0 if sk.st == Skater.S.GROUND else .4)
	if not snow:
		for w in wheels: w.rotation.x = -wheel_a
	_pose(bstat, whole, piv, lean)
	curl_t -= dt
	if curl_t < 0: curl_t = .05; _fingers()

func _fingers() -> void:
	for s2: String in ["l", "r"]:
		var c := curl_l if s2 == "l" else curl_r
		for f: String in ["index", "middle", "ring", "pinky"]:
			for k in 3:
				var b: String = "%s_0%d_%s" % [f, k + 1, s2]
				if idx.has(b): _curl(b, s2, c * (1.0 + k * .3) + n1(40 + k, .004) * .05)

func _pose(bt: Transform3D, whole: Basis, piv: Vector3, lean: Basis) -> void:
	# Becken
	var pb := lean * Basis(Vector3.UP, PI / 2 + p.yaw) * Basis(Vector3.RIGHT, p.tilt * .55) * Basis(Vector3.BACK, p.side); var fl: float = deck_h + minf(0.0, minf(p.fly, p.fry)); var pp := lean * Vector3(p.px - sin(p.tilt) * .13, (p.py + .002 - fl) * bein + fl + sole - hueft, p.pz)
	pb = whole * pb; pp = whole * (pp - piv) + piv
	_bone("pelvis", pb, pp); var par := "pelvis"; var B := pb; var P := pp
	for i in 3:
		var b: String = SPINE[i]; P = P + B * (_o(b) - _o(par)); B = B * Basis(Vector3.UP, p.twist / 3) * Basis(Vector3.RIGHT, (p.bend + p.tilt * .45) / 3) * Basis(Vector3.BACK, -p.side * .4); _bone(b, B, P); par = b
	var chest := B; var cp := P
	# Hals + Kopf: Blick in Fahrtrichtung
	var look := (Vector3.BACK if sk.switch else Vector3.FORWARD).rotated(Vector3.UP, p.look) + Vector3(0, -.12 + p.head, 0); var lc := chest.inverse() * look.normalized(); var yw := clampf(atan2(lc.x, lc.z), -1.25, 1.25); var pt := clampf(-asin(clampf(lc.y, -1, 1)), -1.1, .6)
	P = cp + chest * (_o("neck_01") - _o("spine_03")); var hb := chest * Basis(Vector3.UP, yw * .95) * Basis(Vector3.RIGHT, pt * .9); var ob := whole * Vector3.UP; var kipp := clampf(atan2(-hb.x.dot(ob), hb.y.dot(ob)), -.75, .75) * .8   # Kopf gerade halten: Augen waagerecht
	B = chest * Basis(Vector3.UP, yw * .38) * Basis(Vector3.RIGHT, pt * .4) * Basis(Vector3.BACK, kipp * .35); _bone("neck_01", B, P)
	P = P + B * (_o("head") - _o("neck_01")); B = hb * Basis(Vector3.BACK, kipp); _bone("head", B, P)
	# Arme
	for s: String in ["l", "r"]:
		var sg := 1.0 if s == "l" else -1.0; var a: float = p["h" + s + "d"]; var up_ := clampf((a + .3) * .5, 0, .35); var cb := chest * Basis(Vector3.BACK, up_ * sg); var cpz := cp + chest * (_o("clavicle_" + s) - _o("spine_03")); _bone("clavicle_" + s, cb, cpz)
		var sh := cpz + cb * (_o("upperarm_" + s) - _o("clavicle_" + s)); var flat := Basis(Vector3.UP, PI / 2 + p.yaw + p.twist); var hv := Vector3(p["h" + s + "s"] * sg, a, p["h" + s + "f"]); var hl := hv.length(); var am: float = len["upperarm_" + s] + len["lowerarm_" + s]
		if hl > am * .74: hv *= (am * .74 + am * .20 * (1.0 - exp(-(hl - am * .74) / (am * .20)))) / hl   # Ellbogen bleibt immer etwas gebeugt
		var tg := sh + whole * flat * hv
		var gk: float = p["grab" + s]
		if gk > .01: tg = tg.lerp(bt * Vector3(p.gx * (-1.0 if false else 1.0), .10, p.gz), smoothstep(0, 1, gk))
		var pole := chest * Vector3(.35 * sg, -.5, -.9); _limb("upperarm_" + s, "lowerarm_" + s, "hand_" + s, sh, tg, pole, Vector3(0, -.2, -1))
	# Beine
	for s: String in ["l", "r"]:
		var sg := 1.0 if s == "l" else -1.0; var hip := pp + pb * (_o("thigh_" + s) - _o("pelvis")); var k: float = p["fb" + s]; var fy: float = p["f" + s + "yaw"]
		var loc := Vector3(p["f" + s + "x"], deck_h + p["f" + s + "y"], p["f" + s + "z"]); var on := bt * loc; var free := lean * loc; var pos := free.lerp(on, k); var fb := Basis(Vector3.UP, PI / 2 + fy); var bas: Basis = Basis((lean.get_rotation_quaternion()).slerp(bt.basis.orthonormalized().get_rotation_quaternion(), k)) * fb
		var off := bas * Vector3(0, sole, fuss_z); var ank := pos + off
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

# ================================================================ Sturz: auslaufen, hinschlagen, aufstehen
const RP := ["pelvis", "spine_03", "head", "upperarm_l", "upperarm_r", "lowerarm_l", "lowerarm_r", "hand_l", "hand_r", "thigh_l", "thigh_r", "calf_l", "calf_r", "foot_l", "foot_r"]
const RB := [[0, 1], [1, 2], [1, 3], [1, 4], [3, 4], [3, 5], [5, 7], [4, 6], [6, 8], [0, 9], [0, 10], [9, 10], [9, 11], [11, 13], [10, 12], [12, 14], [3, 9], [4, 10], [3, 10], [4, 9], [3, 0], [4, 0], [2, 3], [2, 4]]
## Zwischenstationen beim Aufstehen (Figur blickt nach +Z, links = +X)
const K_HANDS := [[0, .48, 0], [0, .60, .42], [0, .68, .66], [.17, .58, .42], [-.17, .58, .42], [.23, .32, .47], [-.23, .32, .47], [.20, .04, .53], [-.20, .04, .53], [.10, .47, 0], [-.10, .47, 0], [.12, .08, .06], [-.12, .08, .06], [.12, .08, -.36], [-.12, .08, -.36]]
const K_SIT := [[0, .13, 0], [0, .55, -.06], [0, .82, .03], [.17, .53, -.06], [-.17, .53, -.06], [.30, .30, -.17], [-.30, .30, -.17], [.30, .05, -.24], [-.30, .05, -.24], [.10, .13, 0], [-.10, .13, 0], [.16, .47, .36], [-.16, .47, .36], [.15, .09, .68], [-.15, .09, .68]]
const K_KNEE := [[0, .50, 0], [0, .92, .13], [0, 1.15, .25], [.17, .90, .13], [-.17, .90, .13], [.28, .67, .24], [-.31, .63, .12], [.15, .60, .43], [-.29, .37, .26], [.10, .48, 0], [-.10, .48, 0], [.14, .52, .42], [-.12, .08, .03], [.14, .09, .37], [-.12, .09, -.38]]
enum F { NONE, RUN, RAG, LIE, UP }
var fph := F.NONE
var ft := 0.0
var f_kind := ""
var f_hit := false
var f_quiet := 0.0
var f_spin := 0.0
var f_dir := Vector3.FORWARD
var run_p := Vector3.ZERO
var run_v := Vector3.ZERO
var run_ph := 0.0
var k0: Array[Vector3] = []
var k1: Array[Vector3] = []
var k2: Array[Vector3] = []
var k3: Array[Vector3] = []
var up_len := 1.1
var up_from := Transform3D.IDENTITY
var up_to := Transform3D.IDENTITY
var thud_t := 0.0
var board_in := 0.0            ## Board fliegt zurück unter die Füße
var board_t0 := Transform3D.IDENTITY

func _rag_r(i: int) -> float:
	if not neu: return .12 if i in [0, 1] else (.115 if i == 2 else .055)
	return .135 if i in [0, 1] else (.165 if i == 2 else (.085 if i >= 13 else (.065 if i in [7, 8] else .055)))

func start_ragdoll(v0: Vector3) -> void:
	f_kind = sk.fall; ft = 0; f_hit = false; f_quiet = 0; rag_on = true; f_spin = randf() * TAU; var fl := Vector3(v0.x, 0, v0.z); f_dir = fl.normalized() if fl.length() > .4 else Vector3(sk.fwd.x, 0, sk.fwd.z).normalized()
	board_v = v0 * (.8 if f_kind != "hinten" else 1.25) + Vector3(randf_range(-1.2, 1.2), randf_range(1.6, 3.2), randf_range(-1.2, 1.2)); board_w = Vector3(randf_range(-7, 7), randf_range(-5, 5), randf_range(-10, 10)); board.top_level = true; board.global_transform = last_board; board_in = 0
	if f_kind == "laufen":
		fph = F.RUN; run_p = global_transform.origin; run_v = Vector3(v0.x, maxf(v0.y, .8), v0.z); run_ph = 0; return
	fph = F.RAG; rag.clear(); rag_c.clear(); var gt := global_transform; var rt := f_dir.cross(Vector3.UP); var side: Vector3 = rt * [-1.0, 1.0].pick_random()
	for i in RP.size():
		var q: Vector3 = gt * g[RP[i]]; var h := clampf(q.y - gt.origin.y, 0, 1.7) / 1.5; var w := v0
		match f_kind:
			"vorn": w = v0 * lerpf(.45, 1.12, h) + Vector3.UP * lerpf(1.6, .3, h)
			"hinten": w = v0 * lerpf(1.35, .62, h) + Vector3.UP * lerpf(2.0, .2, h) + f_dir * lerpf(1.2, -.6, h)
			_: w = v0 * lerpf(.8, 1.0, h) + side * lerpf(-1.0, 2.4, h) + Vector3.UP * lerpf(1.2, .4, h)
		w += Vector3(randf_range(-.3, .3), randf_range(-.2, .3), randf_range(-.3, .3)); rag.append({p = q, o = q - w / 120.0, r = _rag_r(i), c = false})
	for c: Array in RB: rag_c.append([c[0], c[1], rag[c[0]].p.distance_to(rag[c[1]].p)])
	rag_safe = sk.position + sk.up * .35 + Vector3.UP * .15 - f_dir * .1; _inside()
	global_transform = Transform3D.IDENTITY

var rag_safe := Vector3.ZERO     ## letzter Punkt der Hüfte, der sicher im Raum lag
## Kein Körperteil darf hinter eine Wand geraten: von der Hüfte aus muss jedes sichtbar sein
func _inside() -> void:
	for i in rag.size():
		var a: Vector3 = rag_safe if i == 0 else rag[0].p; var q: Dictionary = rag[i]; var d: Vector3 = q.p - a; var l := d.length()
		if l < .02: continue
		var h := sk.ray(a, q.p + d / l * .03)
		if h: var n: Vector3 = h.position + h.normal * (q.r if i else .16); var v: Vector3 = q.p - q.o; v -= h.normal * minf(v.dot(h.normal), 0.0) * 1.2; q.p = n; q.o = n - v
	rag_safe = rag[0].p

func stop_ragdoll() -> void:
	var was := fph; rag_on = false; fph = F.NONE; caught = true; lvel = sk.vel; getup = .55
	if was == F.NONE: board.top_level = false; getup = 0
	else: board_in = 1.0; board_t0 = board.global_transform
	for k: String in p: v[k] = 0.0
	if was != F.RUN:
		for k: String in p: p[k] = DEF[k]
		for k: String in UPP: p[k] = UPP[k]
	else: kick({py = 2.2, hld = 2.0, hrd = 2.0})
const UPP := {py = .58, tilt = .62, bend = .42, hld = -.30, hrd = -.26, hls = .34, hrs = .36, hlf = .18, hrf = .10, head = -.1}

## Platz des Jetpacks: hinter dem Brustkorb
func jet_punkt() -> Transform3D:
	var b: Transform3D = skel.global_transform * skel.get_bone_global_pose(idx["spine_03"]); var c := Basis(b.basis.x.normalized(), b.basis.y.normalized(), b.basis.z.normalized()).orthonormalized(); return Transform3D(c, b.origin + c.z * -.17 + c.y * -.02)

## Hängt einen Knoten fest an einen Knochen (läuft ohne Nachzug mit); off in Metern entlang der Knochenachsen
func anhaengen(n: Node3D, bone: String, off: Vector3) -> void:
	var a := BoneAttachment3D.new(); skel.add_child(a); a.bone_name = bone; if n.get_parent(): n.get_parent().remove_child(n)
	var gross := 1.0
	if neu and bone == "head": off = Vector3(0, .145, -.02); gross = 1.34   # großer Kopf mit Mütze und Haaren: Helm weiter oben und größer
	a.add_child(n); var sc := (skel.global_transform.basis * skel.get_bone_global_pose(idx[bone]).basis).get_scale(); n.transform = Transform3D(Basis.from_scale(Vector3.ONE * gross / sc), off / sc)

func rag_center() -> Vector3:
	if fph == F.RUN: return run_p + Vector3.UP * .85
	return rag[0].p if rag else sk.position

func _chest() -> Array:   # [Becken, Brustkorb] als Basen
	var hx: Vector3 = (rag[9].p - rag[10].p).normalized(); var sp: Vector3 = (rag[1].p - rag[0].p).normalized(); var pb := Basis(hx, sp, hx.cross(sp).normalized()).orthonormalized(); var sx: Vector3 = (rag[3].p - rag[4].p).normalized(); var cu: Vector3 = (rag[2].p - rag[0].p).normalized(); cu = (cu - sx * cu.dot(sx)).normalized(); return [pb, Basis(sx, cu, sx.cross(cu).normalized())]

func _pull(i: int, tg: Vector3, k: float) -> void: rag[i].p = rag[i].p.lerp(tg, k)
func _ease(i: int, tg: Vector3, k: float) -> void: var d: Vector3 = (tg - rag[i].p) * k; rag[i].p += d; rag[i].o += d * .96   # ohne Schwung mitzugeben

func _physics_process(dt: float) -> void:
	if fph == F.NONE: return
	ft += dt; thud_t -= dt; var press := sk.inp.jump_down or sk.inp.flip_press or sk.inp.grab_press or sk.inp.grind_press
	_board_phys(dt)
	match fph:
		F.RUN: _run_phys(dt)
		F.RAG:
			_rag_phys(dt); var mv := 0.0
			for q in rag: mv = maxf(mv, q.p.distance_to(q.o) / dt)
			f_quiet = f_quiet + dt if mv < 1.1 and f_hit else 0.0
			if f_hit and (f_quiet > .15 or ft > 1.75 or (press and ft > .7 and mv < 5.0)): fph = F.LIE; f_quiet = 0; ft = 0
			elif ft > 7.0: _finish(sk.safe_p)
		F.LIE:
			_rag_phys(dt)
			if ft > (.30 if not press else .06): _up_begin(press)
		F.UP:
			if press: up_len = maxf(up_len - dt * 1.4, .55)
			_up_phys()
			if ft >= up_len: _finish(up_to.origin)

func _finish(at: Vector3) -> void: sk.event.emit("recover", at)

func _rag_phys(dt: float) -> void:
	# Muskeln: rudern in der Luft, abfangen, nach dem Aufprall zusammenkauern
	var b := _chest(); var pb: Basis = b[0]; var cb: Basis = b[1]; var ch: Vector3 = rag[1].p; var pv: Vector3 = rag[0].p
	if not f_hit:
		for s in 2:
			var sg := 1.0 if s == 0 else -1.0
			if f_kind == "vorn" and ft > .10: _pull(7 + s, ch + f_dir * .42 + Vector3.DOWN * .30 + cb.x * sg * .18, .13); _pull(5 + s, ch + f_dir * .18 + Vector3.DOWN * .12 + cb.x * sg * .26, .05)
			elif f_kind == "hinten" and ft > .12: _pull(7 + s, ch - f_dir * .26 + Vector3.DOWN * .42 + cb.x * sg * .30, .10)
			else: var a := ft * 19.0 * sg + f_spin; _pull(7 + s, ch + cb * Vector3(sg * .44, .16 + .36 * sin(a), .34 * cos(a)), .13)
			var c := ft * 13.0 + s * PI; _pull(13 + s, pv + pb * Vector3(sg * .16, -.62 + .10 * sin(c), .30 * cos(c)), .035)
	elif ft < .9 and fph == F.RAG:
		for s in 2: var sg := 1.0 if s == 0 else -1.0; _ease(7 + s, ch + cb * Vector3(sg * .16, .02, .30), .020); _ease(11 + s, pv + pb * Vector3(sg * .14, -.10, .36), .016)
		_ease(2, ch + cb * Vector3(0, .30, .10), .05)
	else:   # ausgestreckt liegen bleiben statt zusammenzuklappen
		for s in 2: var sg := 1.0 if s == 0 else -1.0; _ease(11 + s, pv + pb * Vector3(sg * .17, -.42, .12), .030); _ease(13 + s, pv + pb * Vector3(sg * .24, -.82, .04), .022)
		_ease(2, ch + (ch - pv).normalized() * .30, .05)
	for q in rag:
		var vv: Vector3 = (q.p - q.o) * .9985; q.o = q.p; var n: Vector3 = q.p + vv + Vector3.DOWN * Skater.G * dt * dt; var dv: Vector3 = n - q.p; q.c = false
		var h := sk.ray(q.p - dv.normalized() * .05, n + dv.normalized() * q.r) if dv.length() > 1e-5 else {}
		var f := sk.ray(q.p + Vector3.UP * .45, n - Vector3.UP * q.r)
		if f and f.normal.y > .2:
			var hit := -dv.y / dt; n = f.position + Vector3.UP * q.r; q.o = n - Vector3(dv.x, -dv.y * .20, dv.z) * .958; q.c = true
			if hit > 2.6 and thud_t < 0: _thud(n, hit)
			if q.r > .1: f_hit = true
		elif h and h.normal.y <= .2:
			var hn: Vector3 = h.normal; var hs := -dv.dot(hn) / dt; n = q.p; q.o = n - (dv - hn * dv.dot(hn) * 1.35) * .8
			if hs > 3.0 and thud_t < 0: _thud(n, hs)
		q.p = n
	_solve(7); _inside()
	if rag[0].p.y < sk.safe_p.y - 3.0 and sk.ray(rag[0].p + Vector3.UP * .3, rag[0].p + Vector3.DOWN * 45.0).is_empty(): _finish(sk.safe_p)

func _thud(at: Vector3, sp: float) -> void:
	thud_t = .13; Sfx.play("thud", clampf(-13.0 + sp * 1.9, -12, 2), randf_range(.88, 1.12)); sk.event.emit("thud", [at, sp])

func _solve(n: int) -> void:
	for it in n:
		for c: Array in rag_c:
			var a: Dictionary = rag[c[0]]; var b: Dictionary = rag[c[1]]; var d: Vector3 = b.p - a.p; var l := maxf(d.length(), 1e-4); var k: Vector3 = d * (.5 * (l - c[2]) / l); a.p += k; b.p -= k
		# Knie/Ellbogen nicht völlig einknicken
		for m: Array in [[9, 13, .34], [10, 14, .34], [3, 7, .22], [4, 8, .22], [2, 0, .60], [1, 11, .46], [1, 12, .46], [2, 13, .75], [2, 14, .75]]:
			var a: Dictionary = rag[m[0]]; var b: Dictionary = rag[m[1]]; var d: Vector3 = b.p - a.p; var l := maxf(d.length(), 1e-4)
			if l < m[2]: var k: Vector3 = d * (.5 * (l - m[2]) / l); a.p += k; b.p -= k

func _up_begin(quick: bool) -> void:
	fph = F.UP; ft = 0; up_len = .60 if quick else 1.0; var b := _chest(); var face: Vector3 = (b[1] as Basis).z; var pv: Vector3 = rag[0].p; var hd: Vector3 = rag[2].p - pv; hd.y = 0; var supine := face.y > .15
	var f := (-hd if supine else hd).normalized() if hd.length() > .2 else f_dir; var gr := sk.ray(pv + Vector3.UP * .5, pv + Vector3.DOWN * 2.5); var o: Vector3 = gr.position if gr and gr.normal.y > .6 else sk.safe_p
	var fr := Basis(Vector3.UP.cross(f), Vector3.UP, f); k0.clear(); k1.clear(); k2.clear(); k3.clear(); rag_c.clear()
	for i in RP.size():
		var a: Array = (K_SIT if supine else K_HANDS)[i]; var c: Array = K_KNEE[i]; k0.append(rag[i].p); k1.append(o + fr * Vector3(a[0], a[1], a[2])); k2.append(o + fr * Vector3(c[0], c[1], c[2]))
	# Endpose: geduckt auf dem Board, Fahrtrichtung = Blickrichtung
	up_to = Transform3D(Basis(f.cross(Vector3.UP), Vector3.UP, -f), o); up_from = board.global_transform; var keep := p.duplicate()
	for k: String in p: p[k] = UPP.get(k, DEF[k])
	global_transform = up_to; _pose(Transform3D.IDENTITY, Basis.IDENTITY, Vector3(0, .75, 0), Basis.IDENTITY)
	for i in RP.size(): k3.append(up_to * (g[RP[i]] as Vector3))
	p = keep; global_transform = Transform3D.IDENTITY

func _up_phys() -> void:
	var u := clampf(ft / up_len, 0, 1); var a := smoothstep(0.0, .38, u); var b := smoothstep(.34, .70, u); var c := smoothstep(.66, 1.0, u)
	for i in RP.size():
		var x: Vector3 = k0[i].lerp(k1[i], a).lerp(k2[i], b).lerp(k3[i], c)
		if i in [0, 1, 2]: x += up_to.basis.x * sin(u * PI * 2.0) * .05 * (1.0 - c)
		rag[i].o = rag[i].p; rag[i].p = x
	if u > .52:   # Board heranziehen
		var w := smoothstep(.52, .95, u); board_v = Vector3.ZERO; board_w = Vector3.ZERO; var bt := up_from.interpolate_with(up_to, w); bt.origin.y += sin(w * PI) * .35; board.global_transform = bt
	else: up_from = board.global_transform

## Auslaufen: vom Board abspringen und ein paar Schritte rennen
func _run_phys(dt: float) -> void:
	run_v.y -= Skater.G * dt; var np := run_p + run_v * dt; var h := sk.ray(run_p + Vector3.UP * .6, np - Vector3.UP * .05); var on := false
	if h and h.normal.y > .5: np = h.position; run_v.y = 0; on = true
	var hv := Vector3(run_v.x, 0, run_v.z); var w := sk.ray(run_p + Vector3.UP * .5, run_p + Vector3.UP * .5 + hv * dt + hv.normalized() * .35)
	if w and absf(w.normal.y) < .4: run_v -= w.normal * run_v.dot(w.normal) * 1.3; np = run_p
	if on: hv = hv.move_toward(Vector3.ZERO, dt * 6.2); run_v.x = hv.x; run_v.z = hv.z
	if on == false and run_p.y < sk.safe_p.y - 3.0 and sk.ray(np + Vector3.UP * .4, np + Vector3.DOWN * 45.0).is_empty(): _finish(sk.safe_p); return
	run_p = np; var old := run_ph; run_ph += dt * lerpf(1.7, 3.1, clampf(hv.length() / 6.0, 0, 1))
	if on and int(run_ph * 2.0) != int(old * 2.0): Sfx.play("step", -9 + hv.length(), randf_range(.9, 1.1))
	if ft > 3.0 or run_p.y < sk.safe_p.y - 9.0: _finish(sk.safe_p if not on else run_p)
	elif on and (hv.length() < .9 or (ft > .55 and (sk.inp.jump_down or sk.inp.flip_press))): _finish(run_p)

## Zu Fuß: gehen, laufen, stehen, springen, klettern, schwimmen, reden; Brett unter dem Arm
var geh_ph := 0.0
var geh_brett := true          ## Brett in der Hand (im Laden oder beim Schwimmen ohne)
func _fuss_draw(dt: float) -> void:
	for k: String in DEF: t[k] = DEF[k]
	var fu: Dictionary = sk.level.fuss; var hv := Vector3(sk.vel.x, 0, sk.vel.z); var v := hv.length(); var sp := clampf(v / 6.2, 0, 1); var art: String = fu.art; var vt := sk.vis()
	var gang := clampf(v / 1.7, 0, 1); geh_ph += dt * lerpf(.95, 1.62, sp) * clampf(v / 1.2, 0, 1); var a := geh_ph * TAU; var st := lerpf(.24, .44, sp) * gang; var fl := lerpf(.10, .27, sp) * gang
	t.yaw = PI / 2; t.fbl = 0.0; t.fbr = 0.0; t.py = .865 - .022 * gang * absf(sin(a)) - .05 * sp; t.px = 0.0; t.pz = 0.0; t.tilt = lerpf(.02, .16, sp); t.bend = lerpf(.03, .10, sp); t.twist = sin(a) * .22 * gang; t.look = clampf(-fu.dreh * .5, -.6, .6) + n1(41, .004) * .25 * (1.0 - gang); t.head = .0; t.side = 0.0
	t.flx = -.085; t.frx = .085; t.flyaw = PI / 2 + .10; t.fryaw = PI / 2 - .10; t.flz = -cos(a) * st; t.frz = cos(a) * st; t.fly = -.095 + maxf(sin(a), 0) * fl; t.fry = -.095 + maxf(-sin(a), 0) * fl
	t.hls = .16 + .05 * sp; t.hrs = .16 + .05 * sp; t.hld = lerpf(-.50, -.30, sp); t.hrd = lerpf(-.50, -.30, sp); t.hlf = cos(a) * lerpf(.22, .34, sp) * gang + .04; t.hrf = -cos(a) * lerpf(.22, .34, sp) * gang + .04; t.py += sin(time * 1.8) * .006 * (1.0 - gang); t.side += n1(42, .004) * .03 * (1.0 - gang)
	var brett := geh_brett and art not in ["klettern", "schwimmen", "werfen", "angeln"]; var cl := .35; var cr := .35
	if brett: t.hrs = .17; t.hrd = -.40; t.hrf = .06; cr = .9   # Brett hängt rechts am Arm
	match art:
		"luft": t.fly = -.02; t.fry = .10; t.flz = -.16; t.frz = .14; t.hls = .42; t.hld = -.08; t.py = .84
		"klettern":
			var c: float = fu.h * 2.6; var u := sin(c); t.py = .84; t.tilt = .05; t.flz = -.28; t.frz = -.28; t.fly = .22 + .17 * u; t.fry = .22 - .17 * u; t.hls = .02; t.hrs = .02; t.hlf = .40; t.hrf = .40; t.hld = .22 - .20 * u; t.hrd = .22 + .20 * u; cl = 1.2; cr = 1.2; t.head = .35
		"schwimmen":
			var c := time * lerpf(2.2, 5.0, sp); t.py = .78; t.tilt = 1.05; t.bend = .1; t.head = .75; t.hls = .30 + .22 * sin(c); t.hrs = .30 + .22 * sin(c); t.hlf = .30 + .30 * cos(c); t.hrf = .30 + .30 * cos(c); t.hld = -.02; t.hrd = -.02; t.flz = .45; t.frz = .45; t.fly = .42 + .12 * sin(c * 2.0); t.fry = .42 - .12 * sin(c * 2.0)
		"reden": var q := sin(time * 5.2) * .05; t.hld = -.18 + q; t.hlf = .30; t.hls = .20 + q; t.look = 0.0; t.head = .04 + sin(time * 3.1) * .05
		"winken": t.hls = .30; t.hld = .42; t.hlf = .05 + sin(time * 11.0) * .16
		"werfen": var z: float = clampf(fu.kraft, 0, 1); t.py -= .10 * z; t.hls = .10; t.hrs = .12; t.hld = lerpf(-.15, .38, 1.0 - z); t.hrd = lerpf(-.10, .48, 1.0 - z); t.hlf = .30; t.hrf = .30; t.head = .3
		"angeln": t.hls = .06; t.hrs = .06; t.hld = -.20 + fu.kraft * .25; t.hrd = -.16 + fu.kraft * .28; t.hlf = .34; t.hrf = .36; cl = 1.2; cr = 1.2
		"spray": t.hls = .10 + sin(time * 5.0) * .22; t.hld = .05 + cos(time * 3.7) * .16; t.hlf = .48; cl = 1.0
	_spring(dt); p.py = clampf(p.py, .3, .95); curl_l = lerpf(curl_l, cl, 1.0 - exp(-dt * 12.0)); curl_r = lerpf(curl_r, cr, 1.0 - exp(-dt * 12.0)); lvel = sk.vel
	var f: Vector3 = vt[2]; f.y = 0; f = f.normalized() if f.length() > .01 else Vector3.FORWARD; global_transform = Transform3D(Basis(f.cross(Vector3.UP), Vector3.UP, -f), vt[0]); _pose(Transform3D.IDENTITY, Basis.IDENTITY, Vector3(0, .75, 0), Basis.IDENTITY)
	board.top_level = false; board.visible = geh_brett
	if brett: var h: Vector3 = g.hand_r; board.transform = Transform3D(Basis(Vector3.BACK, PI / 2 + .10) * Basis(Vector3.RIGHT, .10), h + Vector3(.045, .06 if not neu else -.05, -.02))
	else: board.transform = Transform3D(Basis(Vector3.RIGHT, PI / 2) * Basis(Vector3.UP, 0.0), g["spine_02"] + Vector3(0, .02, .20))
	curl_t -= dt
	if curl_t < 0: curl_t = .05; _fingers()
	if gang > .3 and sk.level.fuss.boden and int(geh_ph * 2.0) != geh_n: geh_n = int(geh_ph * 2.0); Sfx.play("step", -13 + 6.0 * sp, randf_range(.9, 1.1))
var geh_n := 0

func _run_draw(dt: float) -> void:
	for k: String in DEF: t[k] = DEF[k]
	var hv := Vector3(run_v.x, 0, run_v.z); var sp := clampf(hv.length() / 6.0, 0, 1); var a := run_ph * TAU; var st := lerpf(.10, .36, sp); var air := clampf(absf(run_v.y) * .4, 0, 1)
	t.yaw = PI / 2; t.twist = sin(a) * .35 * sp; t.fbl = 0.0; t.fbr = 0.0; t.py = .84 - .05 * absf(sin(a)) - .06 * sp; t.px = 0.0; t.tilt = lerpf(.05, -.10, sp) + .30 * clampf(1.0 - ft * 2.5, 0, 1); t.bend = .18; t.look = 0.0; t.head = -.1
	t.flx = -.09; t.frx = .09; t.flyaw = PI / 2; t.fryaw = PI / 2; t.flz = -cos(a) * st; t.frz = cos(a) * st; t.fly = -.095 + maxf(sin(a), 0) * .26 * (sp + .15) + air * .14; t.fry = -.095 + maxf(-sin(a), 0) * .26 * (sp + .15) + air * .06
	var wm := clampf(1.0 - ft / .8, 0, 1); t.hls = .28 + .18 * wm; t.hrs = .28 + .18 * wm; t.hld = lerpf(-.22, .10 + .30 * sin(ft * 17.0), wm); t.hrd = lerpf(-.22, .10 + .30 * cos(ft * 16.0), wm); t.hlf = cos(a) * .34 * sp + .08; t.hrf = -cos(a) * .34 * sp + .08
	_spring(dt); p.py = clampf(p.py, .3, .93); var f := hv.normalized() if hv.length() > .3 else f_dir; f_dir = f_dir.slerp(f, 1.0 - exp(-dt * 8.0)).normalized() if f_dir.dot(f) > -.9 else f
	global_transform = Transform3D(Basis(f_dir.cross(Vector3.UP), Vector3.UP, -f_dir), run_p); _pose(Transform3D.IDENTITY, Basis.IDENTITY, Vector3(0, .75, 0), Basis.IDENTITY)

func _board_phys(dt: float) -> void:
	if fph == F.UP and ft / up_len > .52: return
	var bt := board.global_transform; board_v.y -= Skater.G * dt; var np := bt.origin + board_v * dt; var h := sk.ray(bt.origin + Vector3.UP * .4, np - Vector3.UP * .02)
	if h and h.normal.y > .2:
		if board_v.y < -1.6: Sfx.play("board", clampf(-14.0 - board_v.y * 1.6, -14, -3), randf_range(.9, 1.15))
		np = h.position + Vector3.UP * .01; board_v = Vector3(board_v.x * .985, absf(board_v.y) * .3 if absf(board_v.y) > 1.2 else 0.0, board_v.z * .985); board_w *= .9; var yb := bt.basis.y; var tgt: Vector3 = h.normal * (1.0 if yb.y >= 0 else -1.0)
		if yb.angle_to(tgt) > .01 and yb.angle_to(tgt) < 3.1: bt.basis = Basis(Quaternion(yb, tgt).slerp(Quaternion.IDENTITY, .88)) * bt.basis
		if tgt.y < 0: np += Vector3.UP * .11
	else:
		var w := sk.ray(bt.origin + Vector3.UP * .1, np + board_v.normalized() * .3 + Vector3.UP * .1)
		if w and absf(w.normal.y) < .3: board_v = board_v.bounce(w.normal) * .4; np = bt.origin
	if board_w.length() > .05: bt.basis = Basis(board_w.normalized(), board_w.length() * dt) * bt.basis
	bt.origin = np; bt.basis = bt.basis.orthonormalized(); board.global_transform = bt

func _rag_draw(dt: float) -> void:
	if fph == F.RUN: _run_draw(dt); return
	# Ursprung ans Becken legen: sonst hält die Engine die Figur für außerhalb des Bilds und blendet sie aus
	var org: Vector3 = rag[0].p; global_transform = Transform3D(Basis.IDENTITY, org); var kf := clampf(Engine.get_physics_interpolation_fraction(), 0, 1); var q := func(i: int) -> Vector3: return (rag[i].o as Vector3).lerp(rag[i].p, kf) - org
	var hx: Vector3 = (q.call(9) - q.call(10)).normalized(); var spine: Vector3 = (q.call(1) - q.call(0)).normalized(); var pb := Basis(hx, spine, hx.cross(spine).normalized()).orthonormalized(); var sx: Vector3 = (q.call(3) - q.call(4)).normalized(); var cu: Vector3 = (q.call(2) - q.call(0)).normalized(); cu = (cu - sx * cu.dot(sx)).normalized(); var cb := Basis(sx, cu, sx.cross(cu).normalized())
	_bone("pelvis", pb, q.call(0)); var P: Vector3 = q.call(0); var par := "pelvis"; var qa := pb.get_rotation_quaternion(); var qb := cb.get_rotation_quaternion()
	for i in 3: var b: String = SPINE[i]; var pr := Basis(qa.slerp(qb, i / 3.0)); P += pr * (_o(b) - _o(par)); _bone(b, Basis(qa.slerp(qb, (i + 1) / 3.0)), P); par = b
	var np := P + cb * (_o("neck_01") - _o("spine_03")); var hd: Vector3 = (q.call(2) - np).normalized(); var hb := Basis(Quaternion(cb.y, (cb.y * .6 + hd * .4).normalized())) * cb; _bone("neck_01", hb, np); _bone("head", hb, np + hb * (_o("head") - _o("neck_01")))
	for s: String in ["l", "r"]:
		var o := 0 if s == "l" else 1; var cpz := P + cb * (_o("clavicle_" + s) - _o("spine_03")); _bone("clavicle_" + s, cb, cpz); var sh := cpz + cb * (_o("upperarm_" + s) - _o("clavicle_" + s)); var el: Vector3 = q.call(5 + o); var ha: Vector3 = q.call(7 + o)
		_limb("upperarm_" + s, "lowerarm_" + s, "hand_" + s, sh, ha, (el - (sh + ha) * .5) + cb * Vector3(0, 0, -.05), Vector3(0, -.2, -1))
		var hip := (q.call(0) as Vector3) + pb * (_o("thigh_" + s) - _o("pelvis")); var kn: Vector3 = q.call(11 + o); var an: Vector3 = q.call(13 + o); _limb("thigh_" + s, "calf_" + s, "foot_" + s, hip, an, (kn - (hip + an) * .5) + pb * Vector3(0, 0, .08), Vector3(0, 0, 1))
		var cfb: Basis = g["calf_" + s + "#"]
		if fph == F.UP: var lv := Basis(up_to.basis.x, Vector3.UP, up_to.basis.z); lv = Basis(-lv.x, lv.y, -lv.z); cfb = Basis(cfb.get_rotation_quaternion().slerp(lv.get_rotation_quaternion(), smoothstep(.4, .9, ft / up_len)))
		_bone("foot_" + s, cfb, g["foot_" + s]); _bone("ball_" + s, cfb, g["foot_" + s] + cfb * (_o("ball_" + s) - _o("foot_" + s)))
