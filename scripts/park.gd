class_name Park
extends Level
## Level 2: Freizeitpark „Funkeltal“ – Achterbahn, Riesenrad, Karussell, Schiffschaukel, Autoscooter, Geisterbahn.

const P := "res://assets/park/"
const TEX2 := {"pflaster": [1.0, .85, .35], "weg": [1.0, 1.0, .4], "steg": [.9, .9, .3], "blau": [.9, .9, .3], "weiss": [.9, .9, .3], "schwarz": [.9, .75, .2], "schiff": [.9, .9, .3], "gras": [1.0, 1.0, .3], "rot": [.6, .75, .15], "tuerkis": [.6, .75, .15], "gelb": [.6, .75, .15], "creme": [.6, .8, .2], "dblau": [.6, .75, .15], "lila": [.6, .8, .15], "markise": [.4, 1.0, .2], "markise2": [.4, 1.0, .2], "markise3": [.4, 1.0, .2], "rutsche": [.5, .7, .2], "rutsche2": [.5, .7, .2]}
const TINT2 := {"steel": Vector3(1.75, 1.6, 1.45), "pflaster": Vector3(1.75, 1.55, 1.35), "weg": Vector3(.92, .86, .78), "steg": Vector3(1.15, 1.05, .95), "blau": Vector3(1.3, 1.3, 1.25), "weiss": Vector3(1.15, 1.08, 1.0), "schwarz": Vector3(1.9, 1.75, 1.9), "lila": Vector3(1.5, 1.35, 1.5), "schiff": Vector3(1.2, 1.15, 1.1), "gras": Vector3(1.3, 1.25, .8), "pool": Vector3(1.1, 1.2, 1.25)}
const NEON := {"v": Vector3(1.6, .45, 3.0), "g": Vector3(.6, 3.0, .8), "r": Vector3(3.2, .45, .35), "w": Vector3(2.6, 3.0, 3.2), "b": Vector3(.4, 1.8, 3.2)}

var penv: Environment
func title() -> String: return "Funkeltal"
func over_word() -> String: return "FEIERABEND"
func subtitle() -> String: return "Der vergessene Freizeitpark: sechs Ebenen, eine Achterbahn"
func word() -> String: return "KIRMES"
func floors() -> Dictionary: return {tunnel = "WARTUNGSTUNNEL", geist = "GEISTERBAHN", platz = "RUMMELPLATZ", steg = "HOCHSTEG", turm = "ÜBER DEN DÄCHERN", gipfel = "GIPFEL"}
func short_floors() -> Array: return ["Tunnel", "Geister", "Platz", "Hochsteg", "Dächer", "Gipfel"]
func album() -> Array: return [["ticket", "Freifahrten"], ["teddy", "Goldteddys"], ["apfel", "Liebesäpfel"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Rummelplatz", "park_1"], ["Zuckerschock", "park_2"], ["Donnerpfeil", "park_3"], ["Letzte Runde", "park_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 40.000 Punkte", sc = 40000}, {id = "s2", text = "Pro-Score: 150.000 Punkte", sc = 150000}, {id = "s3", text = "Sick Score: 400.000 Punkte", sc = 400000},
		{id = "letters", text = "K-I-R-M-E-S: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 6 Ebenen in einem Run"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "ride", text = "Achterbahn: mit Händen hoch durch den Looping"}, {id = "loop", text = "Grinde durch den Looping"}, {id = "hand", text = "Riesenhandlauf: vom Gipfel bis zum Bahnhof"}, {id = "dive", text = "Gipfel-Köpper: vom Gipfel in den Pool"},
		{id = "ghosts", text = "Verscheuche 10 Gespenster"}, {id = "bump", text = "Remple 8 Autoscooter an"}, {id = "tickets", text = "Finde alle 8 Freifahrten", kind = "ticket"}, {id = "teddys", text = "Finde alle 6 Goldteddys", kind = "teddy"},
		{id = "apples", text = "Finde alle 18 Liebesäpfel", kind = "apfel"}, {id = "secrets", text = "Entdecke alle 10 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle 28 Gaps", kind = "gap"}]
func gap_goals() -> Dictionary: return {"Gipfel-Köpper": "dive", "Loopingkönig": "loop"}
func sun_dir() -> Vector3: return Vector3(-.80, .375, .47).normalized()

func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 1.0); g.call("sun_dir", sun_dir()); g.call("sun_col", Vector3(1.464, 1.171, .79)); g.call("gate_glow", 0.0)
	for k: Array in [["hall", "geist"], ["yard", "platz"], ["cellar", "tunnel"], ["roof", "hoch"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; var s := sun_dir(); m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", .5991 - (atan2(s.z, s.x) / TAU + .5)); m.set_shader_parameter("gain", 1.9); m.set_shader_parameter("lift", 0.0); e.fog_light_energy = .55; penv = e

func in_cellar(p: Vector3) -> bool: return p.y < -1.56 and not (p.x > 18.0 and p.x < 42.0 and p.z > -13.0 and p.z < 3.0)
func in_spook(p: Vector3) -> bool: return p.x > -47.9 and p.x < -28.1 and p.z > -7.9 and p.z < 13.9 and p.y < 10.6
func outside(p: Vector3) -> float: return 0.0 if in_cellar(p) or in_spook(p) else 1.0
func on_roof(_p: Vector3) -> bool: return false
func probe_at(p: Vector3) -> Vector3: return p
func floor_of(p: Vector3) -> String:
	if in_cellar(p): return "tunnel"
	if in_spook(p): return "geist"
	if p.y > 17.0: return "gipfel"
	if p.y > 8.3: return "turm"
	return "steg" if p.y > 3.95 else "platz"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 6
func floor_entered(_g: Node, _f: String) -> void: pass
func floor_stay(_g: Node, _f: String) -> void: pass
func eye(cp: Vector3) -> Array:
	var k := outside(cp)
	if penv: penv.fog_light_color = Color(.95, .78, .55) if k > .5 else (Color(.10, .05, .12) if in_spook(cp) else Color(.10, .11, .12))
	return [lerpf(1.75 if in_spook(cp) else 2.1, .90, k), lerpf(.012, .0042, k), 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_cellar(cp) else 0.0; var s := 1.0 if in_spook(cp) else 0.0; return {amb_cellar = c * .9, amb_geist = s * .8, amb_park = clampf(1.0 - c - s, 0, 1) * .8}
func title_cam(t: float) -> Array: var a := t * .05 + 2.2; return [Vector3(sin(a) * 26, 8.5 + sin(a * 1.7) * 2.5, 6 + cos(a) * 24), Vector3(sin(a + 2.6) * 12, 6.0, -10 + cos(a + 2.4) * 10)]
func bounds(_p: Vector3) -> Array: return [Vector2(-57.6, -43.6), Vector2(57.6, 43.6)]
func lost(p: Vector3) -> bool: return p.y < -9.5 or absf(p.x) > 75 or absf(p.z) > 65 or p.y > 60
func guides() -> Array: return _guides
func halfpipes() -> Array: return _pipes
func wood_lips() -> Array: return ["Halfpipe", "Quarter Süd", "Dachquarter", "Gruselquarter"]
func warm_pos() -> Vector3: return Vector3(0, 5.4, 34)
var _guides := []
var _pipes := []

func _ready() -> void:
	load_data(P); data.cash.append_array(data.ridecash); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); track = Track.new(); track.setup(data.track); _coaster_rail()
	_items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _wheel(); _carousel(); _ship(); _train(); _bumpers(); _ghosts()
	for q: Dictionary in data.halfpipes: _pipes.append([Vector3(q.c[0], q.c[1], q.c[2]), Vector2(q.h[0], q.h[1]), float(q.top)])
	for q: Dictionary in data.guides: _guides.append([Vector3(q.p[0][0], q.p[0][1], q.p[0][2]), Vector2(q.p[1][0], q.p[1][1]), Vector3(q.d[0], q.d[1], q.d[2]), float(q.w)])
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func reset_extra() -> void:
	ghosts_n = 0; bumps = 0
	for g in ghosts: g.t = 0.0; g.st = 0

func tex(n: String, k: String) -> Texture2D: return load(("%stex/%s_%s.jpg" % [P, n, k]) if TEX2.has(n) else ("res://assets/tex/%s_%s.jpg" % [n, k]))

func _materials() -> void:
	var li := [load(P + "light0.png"), load(P + "light1.png")]; var su := [load(P + "sun0.png"), load(P + "sun1.png")]; var sh: Shader = load("res://shaders/level.gdshader"); var dsh: Shader = load("res://shaders/decal.gdshader"); var memo := {}
	for mi: MeshInstance3D in _meshes($Geometry):
		var g := int(String(mi.name).substr(1, 1))
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0); var key := n + str(g)
			if not memo.has(key):
				var m := ShaderMaterial.new(); m.shader = sh; memo[key] = m
				if n.begins_with("decal_"): m.shader = dsh; m.set_shader_parameter("albedo_tex", load(P + "decal/%s.png" % n.substr(6)))
				elif n == "birne": m.set_shader_parameter("emit", Vector3(4.2, 2.3, .95)); m.set_shader_parameter("flick", 1.0)
				elif n.begins_with("neon_"): m.set_shader_parameter("emit", NEON[n.substr(5)]); m.set_shader_parameter("flick", 1.0)
				else:
					var c: Array = TEX2.get(n, TEX.get(n, [1, 1, .35])); m.set_shader_parameter("albedo_tex", tex(n, "c")); m.set_shader_parameter("normal_tex", tex(n, "n")); m.set_shader_parameter("rough_tex", tex(n, "r"))
					m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT2.get(n, TINT.get(n, Vector3.ONE))); m.set_shader_parameter("metal", 0.25 if n == "steel" else 0.0)
				m.set_shader_parameter("light_tex", li[g]); m.set_shader_parameter("sun_tex", su[g])
			mi.set_surface_override_material(i, memo[key])
	var info: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(P + "props.json")); var psh: Shader = load("res://shaders/prop.gdshader"); var ksh: Shader = load("res://shaders/karte.gdshader")
	for mi: MeshInstance3D in _meshes($Props):
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0)
			if not memo.has(n):
				var m := ShaderMaterial.new(); memo[n] = m
				if n.begins_with("karte_"): m.shader = ksh; m.set_shader_parameter("albedo_tex", load(P + "cards/%s.png" % n.substr(6))); m.set_shader_parameter("sway", .16 if n.contains("baum") else (.02 if n.contains("efeu") else .06))
				else:
					var d: Dictionary = info.get(n, {}); m.shader = psh; m.set_shader_parameter("has_normal", 1.0 if d.has("nor") else 0.0); m.set_shader_parameter("has_arm", 1.0 if d.has("arm") else 0.0)
					for q: Array in [["diff", "albedo_tex"], ["nor", "normal_tex"], ["arm", "arm_tex"]]:
						if d.has(q[0]): m.set_shader_parameter(q[1], load(P + "props/" + d[q[0]]))
			mi.set_surface_override_material(i, memo[n])

func _borders() -> void:
	for q: Array in [[0, 20, -44.3, 118, 60, .6], [0, 20, 44.3, 118, 60, .6], [-58.3, 20, 0, .6, 60, 90], [58.3, 20, 0, .6, 60, 90]]:
		var b := StaticBody3D.new(); b.set_meta("surf", "wall"); b.collision_layer = 2; var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(q[3], q[4], q[5]); cs.shape = bx; b.add_child(cs); b.position = Vector3(q[0], q[1], q[2]); add_child(b)

func _coaster_rail() -> void:
	for r in rails:
		if r.name != "Achterbahn": continue
		for d: Dictionary in data.rails:
			if d.name == "Achterbahn":
				for u: Array in d.ups: r.ups.append(Vector3(u[0], u[1], u[2]))
		var k := r.length / track.pts.size(); r.lift = Vector2(data.track.lift[0], data.track.lift[1]) * k; r.loop = Vector2(data.track.loop[0], data.track.loop[1]) * k; coaster = r
var coaster: Rail

func _item_material(o: BaseMaterial3D) -> ShaderMaterial:
	var x := super._item_material(o); var n := o.resource_name
	if n.begins_with("T_"): x.set_shader_parameter("albedo_tex", tex(n.substr(2), "c")); x.set_shader_parameter("tint", Color(1.15, 1.1, 1.1)); x.set_shader_parameter("rough", .66)
	if n == "Birne": x.set_shader_parameter("glow", Vector3(3.4, 1.9, .8))
	if n == "Laken": x.set_shader_parameter("glow", Vector3(.20, .34, .27))
	if not n in ["Gold", "Enamel"]: x.set_shader_parameter("vao", .62)
	return x

func _part(mesh: String, at: Vector3, parent: Node = self) -> MeshInstance3D:
	var m := MeshInstance3D.new(); m.mesh = item_mesh[mesh]; parent.add_child(m); _lit(m, at); m.set_instance_shader_parameter("isun", 1.0 if outside(at) > .5 else 0.0); return m

## Dreiecksfläche als mitbewegter Körper
func _faces(f: PackedVector3Array, surf := "metal") -> Mover:
	var mv := Mover.new(); mv.body = StaticBody3D.new(); mv.body.collision_layer = 4; mv.body.set_meta("surf", surf); mv.body.set_meta("mv", movers.size()); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.set_faces(f); cs.shape = sh; mv.body.add_child(cs); add_child(mv.body); movers.append(mv); return mv
static func _quad(f: PackedVector3Array, a: Vector3, b: Vector3, c: Vector3, d: Vector3, n: Vector3) -> void:
	# Godot erwartet Vorderseiten im Uhrzeigersinn
	if (b - a).cross(d - a).dot(n) > 0: f.append_array([a, c, b, a, d, c])
	else: f.append_array([a, b, c, a, c, d])
static func _disc(f: PackedVector3Array, r: float, y: float, seg := 28) -> void:
	for i in seg: var a := TAU * i / seg; var b := TAU * (i + 1) / seg; f.append_array([Vector3(0, y, 0), Vector3(cos(a) * r, y, sin(a) * r), Vector3(cos(b) * r, y, sin(b) * r)])

# ================================================================ Riesenrad
var rad: MeshInstance3D
var gond: Array[Mover] = []
var wc := Vector3.ZERO
var wr := 12.0
var wa := 0.0
func _wheel() -> void:
	var w: Dictionary = data.rides.wheel; wc = Vector3(w.c[0], w.c[1], w.c[2]); wr = w.r; rad = _part("Rad", wc); rad.position = wc
	for i in int(w.n):
		var f := PackedVector3Array(); _disc(f, 1.12, -2.15)
		for s: float in [-1, 1]: _quad(f, Vector3(-.72, -2.15, s * 1.0), Vector3(.72, -2.15, s * 1.0), Vector3(.72, -1.55, s * 1.0), Vector3(-.72, -1.55, s * 1.0), Vector3(0, 0, -s)); _quad(f, Vector3(-.72, -2.15, s * 1.12), Vector3(.72, -2.15, s * 1.12), Vector3(.72, -1.55, s * 1.12), Vector3(-.72, -1.55, s * 1.12), Vector3(0, 0, s))
		var mv := _faces(f, "wood"); mv.node = _part("Gondel_%d" % (i % 3 + 1), wc + Vector3(0, 0, 3)); mv.hold = true; gond.append(mv)
	_turn_wheel(0.0); _turn_wheel(0.0)
var w_stop := 0.0              ## Halt, damit man einsteigen kann
func _turn_wheel(dt: float) -> void:
	var seg := TAU / maxi(gond.size(), 1); var ph := fposmod(wa - TAU * .75, seg)
	if w_stop > 0:
		w_stop -= dt; dt = 0.0
		if sk and sk.mover >= 0 and movers[sk.mover] in gond and w_stop > 1.0: w_stop = 1.0
	elif sk and sk.active and ph + dt * .24 >= seg and sk.position.y < 2.0 and absf(sk.position.x - wc.x) < 9.0 and absf(sk.position.z - wc.z) < 4.0 and (sk.mover < 0 or movers[sk.mover] not in gond): w_stop = 7.0
	wa = fposmod(wa + dt * float(data.rides.wheel.w)*1.2, TAU); rad.rotation.z = wa
	for i in gond.size(): var a := wa + TAU * i / gond.size(); gond[i].set_to(Transform3D(Basis(Vector3.BACK, sin(wa * 3.0 + i) * .03), wc + Vector3(cos(a), sin(a), 0) * wr))

# ================================================================ Karussell
var car_mv: Mover
var horses: Array[MeshInstance3D] = []
var ca := 0.0
var cv := .0
func _carousel() -> void:
	var c: Dictionary = data.rides.carousel; var o := Vector3(c.c[0], c.c[1], c.c[2]); var f := PackedVector3Array(); _disc(f, 6.05, 0.0, 40)
	for i in 14: var a := TAU * i / 14; var b := TAU * (i + 1) / 14; _quad(f, Vector3(cos(a), 0, sin(a)) * 1.2, Vector3(cos(b), 0, sin(b)) * 1.2, Vector3(cos(b) * 1.1, 3.6, sin(b) * 1.1), Vector3(cos(a) * 1.1, 3.6, sin(a) * 1.1), Vector3(cos(a), 0, sin(a)))
	car_mv = _faces(f, "wood"); car_mv.node = _part("Karussell", o + Vector3.UP * 8 + Vector3.LEFT * 6); car_mv.fling = 1.35; car_o = o
	for i in 8: var h := _part("Pferd_%d" % (i % 3 + 1), o + Vector3.UP * 1.2, car_mv.node); var a := TAU * i / 8; h.position = Vector3(cos(a), 0, sin(a)) * 4.35; h.rotation.y = -a - PI / 2; horses.append(h)
	var b := StaticBody3D.new(); b.set_meta("surf", "metal"); b.collision_layer = 1; var cs := CollisionShape3D.new(); var cy := CylinderShape3D.new(); cy.radius = 6.5; cy.height = .1; cs.shape = cy; b.position = o + Vector3.UP * 3.7; b.add_child(cs); add_child(b); _ring_rail("Karussellkrone", o + Vector3.UP * 3.78, 6.46); _spin(0.0); _spin(0.0)
var car_o := Vector3.ZERO
func _ring_rail(n: String, c: Vector3, r: float) -> void:
	var R := Rail.new(); R.name = n; R.group = n; R.closed = true
	for i in 32: var a := TAU * i / 32; R.pts.append(c + Vector3(cos(a), 0, sin(a)) * r)
	R.setup(); rails.append(R)
func _spin(dt: float) -> void:
	ca += dt * .85; car_mv.set_to(Transform3D(Basis(Vector3.UP, -ca), car_o))
	for i in horses.size(): horses[i].position.y = .28 + sin(ca * 2.6 + i * PI * .5) * .24

# ================================================================ Schiffschaukel
var ship: Mover
var sa := 0.0
var so := Vector3.ZERO
func _ship() -> void:
	var c: Dictionary = data.rides.ship; so = Vector3(c.c[0], c.c[1], c.c[2]); var f := PackedVector3Array(); var n := 16
	var dk := func(q: float) -> float: return -7.3 + .052 * q * q
	var wd := func(q: float) -> float: return 1.35 * sqrt(clampf(1.0 - pow(q / 5.05, 4.0), 0, 1))
	for i in n:
		var a := -4.7 + 9.4 * i / n; var b := -4.7 + 9.4 * (i + 1) / n; var ya: float = dk.call(a); var yb: float = dk.call(b); var za: float = wd.call(a); var zb: float = wd.call(b)
		_quad(f, Vector3(a, ya, -za), Vector3(b, yb, -zb), Vector3(b, yb, zb), Vector3(a, ya, za), Vector3.UP)
		for s: float in [-1, 1]: _quad(f, Vector3(a, ya, s * za), Vector3(b, yb, s * zb), Vector3(b, yb + .4, s * zb), Vector3(a, ya + .4, s * za), Vector3(0, 0, -s)); _quad(f, Vector3(a, ya - .6, s * (za + .1)), Vector3(b, yb - .6, s * (zb + .1)), Vector3(b, yb + .4, s * (zb + .1)), Vector3(a, ya + .4, s * (za + .1)), Vector3(0, 0, s))
	f.append_array(item_mesh["Schiff"].get_faces())   # der ganze sichtbare Rumpf samt Aufbauten ist fest (vorher nur Deck und Reling: man fuhr durch den Rumpf)
	ship = _faces(f, "wood"); ship.node = _part("Schiff", so - Vector3.UP * 4); ship.fling = 1.15; ship.hold = true; ship.swing = true; _swing(0.0); _swing(0.0)
func _swing(dt: float) -> void: sa += dt * 1.16; ship.set_to(Transform3D(Basis(Vector3.BACK, sin(sa) * float(data.rides.ship.amp)), so))

# ================================================================ Achterbahnzug
const GAPC := 2.82
var cars: Array[MeshInstance3D] = []
var td := 0.0
var tv := 0.0
var t_wait := 5.0
var docked := true
var gone := 0.0
var rider := false
var rider_loop := false
var t_cool := 0.0
var shot: SubViewport
var shot_cam: Camera3D
func _train() -> void:
	td = float(data.track.dock) * track.ds
	for i in 3: cars.append(_part("Wagen_1" if i == 0 else "Wagen_2", track.at(td) + Vector3.UP))
	shot = SubViewport.new(); shot.size = Vector2i(520, 348); shot.render_target_update_mode = SubViewport.UPDATE_DISABLED; shot.msaa_3d = Viewport.MSAA_2X; shot.positional_shadow_atlas_size = 0; add_child(shot); shot_cam = Camera3D.new(); shot_cam.fov = 40; shot_cam.cull_mask &= ~(1 << 9); shot.add_child(shot_cam); _place_train()
func seat() -> Transform3D: var f := track.frame(td); return Transform3D(f.basis, f * Vector3(0, .08, .06))
func ride_speed() -> float: return tv
func ride_pos() -> float: return td
func leave_ride() -> void: rider = false; t_cool = 3.0
func _place_train() -> void:
	for i in cars.size(): cars[i].transform = track.frame(td - i * GAPC)
func _ahead(a: float, b: float) -> float: return fposmod(b - a, track.length)

func _drive(dt: float) -> void:
	var dock := float(data.track.dock) * track.ds; var l0 := float(data.track.lift[0]) * track.ds; var l1 := float(data.track.lift[1]) * track.ds; var br := float(data.track.brake) * track.ds; t_cool = maxf(0, t_cool - dt)
	if docked:
		tv = 0; t_wait -= dt
		if rider and t_wait > 1.4: t_wait = 1.4
		if t_wait <= 0: docked = false; tv = .3; gone = 0.0; Sfx.play("lift_go", -4)
	else:
		var rest := _ahead(td, dock); var sl := track.dir(td - GAPC).y
		if td > l0 - 14.0 and td < l1: tv = move_toward(tv, 6.2, dt * (3.4 if tv < 6.2 else 7.0))
		elif td > br or td < dock: tv = move_toward(tv, minf(6.5, sqrt(2.0 * 1.7 * maxf(rest, 0.0)) + .25), dt * 15.0) if td > br or td < dock - .0 else tv
		else: tv = clampf(tv + (-sl * 9.81 - .10 - .0011 * tv * tv) * dt, 7.0, 23.5)
		var od := td; gone += tv * dt; td = fposmod(td + tv * dt, track.length)
		if gone > 40.0 and _ahead(od, dock) < 2.0 and (_ahead(td, dock) > 3.0 or rest < .06):   # am Bahnsteig angekommen
			td = dock; docked = true; t_wait = 9.0; tv = 0; Sfx.play("brake", -4)
			if rider: rider = false; t_cool = 4.0; sk.alight(Vector3(50.1, 1.13, track.at(dock).z), Vector3(-.35, 0, -.94).normalized()); game.done("ride") if rider_loop else null
		if rider:
			var dr := float(data.track.drop) * track.ds
			if od < dr and td >= dr: _photo()
			var la := float(data.track.loop[0]) * track.ds; var lb := float(data.track.loop[1]) * track.ds
			if od < la and td >= la: loop_hands = true
			if td > la and td < lb and sk.hands < .6: loop_hands = false
			if od < lb and td >= lb and loop_hands: rider_loop = true; game.done("ride"); game.combo.add("Looping freihändig", 1500, true); Sfx.play("crowd_3", -3)
	_place_train(); _touch_train()
var loop_hands := false

var hint := 0.0
func _touch_train() -> void:
	if rider or sk == null or not sk.active or sk.st == Skater.S.BAIL: return
	var c := sk.position + sk.up * .5; var s := seat().origin; hint = maxf(0, hint - get_physics_process_delta_time())
	if docked and hint <= 0 and t_cool <= 0 and c.distance_to(s) < 11.0 and sk.position.y > .9 and sk.position.y < 3.0: hint = 25.0; game.hud.msg("EINSTEIGEN: zum ersten Wagen rollen", Color(1, .85, .4))
	if t_cool <= 0 and c.distance_to(s) < (2.35 if docked else 1.75) and (docked or tv < 7.5 or sk.st == Skater.S.GRIND) and (sk.st != Skater.S.GRIND or sk.rail_sign > 0): _board(); return
	if t_cool > 0 or docked: return
	for i in 3:
		var p := cars[i].position + cars[i].basis.y * .5
		if c.distance_to(p) < 1.15:
			if sk.st == Skater.S.GRIND and i == 0 and sk.rail_sign > 0: _board(); return
			sk.vel = track.dir(td) * tv * .7 + Vector3.UP * 4.0; sk.bail("hinten"); t_cool = 1.5; game.hud.msg("VOM DONNERPFEIL ERWISCHT!", Color(1, .4, .3)); return

func _board() -> void:
	rider = true; rider_loop = false; loop_hands = false; sk.board_ride()

## Onride-Foto kurz nach der Kuppe
func _photo() -> void:
	var f := track.frame(td + 1.0); shot_cam.look_at_from_position(f * Vector3(1.5, 1.35, -3.6), f * Vector3(0, .75, .3), Vector3.UP.lerp(f.basis.y, .6).normalized()); shot_cam.environment = null; shot.render_target_update_mode = SubViewport.UPDATE_ONCE; Sfx.play("shutter", 0); game.hud.photo(shot.get_texture())

# ================================================================ Autoscooter
var bump: Array[Dictionary] = []
var bumps := 0
func _bumpers() -> void:
	var b: Dictionary = data.rides.bumper
	for i in int(b.n):
		var p := Vector3(lerpf(b.x[0], b.x[1], (i % 3 + .5) / 3.0), b.y, lerpf(b.z[0], b.z[1], (i / 3 + .5) / 2.0)); var n := _part("Scooter_%d" % (i % 3 + 1), p + Vector3.UP); n.set_instance_shader_parameter("isun", 0.0); bump.append({n = n, p = p, a = randf() * TAU, v = 2.6 + randf() * 1.4, w = 0.0, spin = 0.0, cool = 0.0, t = randf() * 3.0})
func _drive_bumpers(dt: float) -> void:
	var b: Dictionary = data.rides.bumper
	for i in bump.size():
		var c := bump[i]; c.t -= dt; c.cool = maxf(0, c.cool - dt)
		if c.t < 0: c.t = randf_range(.6, 2.2); c.w = randf_range(-1.3, 1.3)
		c.spin *= exp(-dt * 1.8); c.a += (c.w + c.spin) * dt; var d := Vector3(sin(c.a), 0, cos(c.a)); c.v = move_toward(c.v, 3.4, dt * 2.0); c.p += d * c.v * dt; var hit := false
		if c.p.x < b.x[0] or c.p.x > b.x[1]: c.p.x = clampf(c.p.x, b.x[0], b.x[1]); c.a = -c.a; hit = true
		if c.p.z < b.z[0] or c.p.z > b.z[1]: c.p.z = clampf(c.p.z, b.z[0], b.z[1]); c.a = PI - c.a; hit = true
		for j in range(i + 1, bump.size()):
			var o := bump[j]; var e: Vector3 = o.p - c.p; var l := e.length()
			if l < 2.0 and l > .01: e /= l; c.p -= e * (2.0 - l) * .5; o.p += e * (2.0 - l) * .5; c.a = atan2(-e.x, -e.z) + randf_range(-.5, .5); o.a = atan2(e.x, e.z) + randf_range(-.5, .5); hit = true
		if hit: c.v = 1.4; c.spin = randf_range(-2.4, 2.4)
		c.n.position = c.p; c.n.rotation.y = c.a + PI
		if sk and sk.active and c.cool <= 0 and sk.position.y < 1.0 and sk.st in [Skater.S.GROUND, Skater.S.AIR]:
			var e: Vector3 = sk.position - c.p; e.y = 0; var l := e.length()
			if l < 1.25:
				e = e / maxf(l, .01); c.cool = .8; c.a = atan2(-e.x, -e.z); c.v = 4.5; c.spin = randf_range(-5, 5); bumps += 1; Sfx.play("horn_car", -3, randf_range(.9, 1.15)); game.cam.shake = .5; game.combo.add("Rempler", 150, true); game.hud.msg("REMPLER %d/8" % mini(bumps, 8), Color(1, .8, .4)); var v := sk.vel - e * sk.vel.dot(e) + e * 6.0; sk.vel = Vector3(v.x, 0, v.z)
				if sk.st == Skater.S.GROUND: sk.fwd = sk.vel.normalized(); sk.switch = false; sk.grace = maxf(sk.grace, .5); sk.vel += Vector3.UP * 2.2; sk._to_air(); sk.popped = true
				if bumps >= 8: game.done("bump")

# ================================================================ Gespenster
var ghosts: Array[Dictionary] = []
var ghosts_n := 0
func _ghosts() -> void:
	for g: Array in data.ghosts: var p := Vector3(g[0], g[1], g[2]); var n := _part("Geist", p + Vector3.UP * 1.2); n.visible = false; ghosts.append({n = n, p = p, st = 0, t = 0.0, v = Vector3.ZERO})
func _spook(dt: float) -> void:
	if sk == null: return
	for g in ghosts:
		var d: Vector3 = sk.position - g.p; var l := Vector2(d.x, d.z).length(); var n: MeshInstance3D = g.n; g.t += dt
		match g.st:
			0:   # lauert im Boden
				if g.t > 1.0 and sk.active and l < 7.5 and absf(d.y) < 2.2: g.st = 1; g.t = 0.0; n.visible = true; Sfx.play("spuk", -5, randf_range(.85, 1.15))
			1:   # steigt auf, schwebt und dreht sich zum Skater
				var k := smoothstep(0, .45, g.t); n.position = g.p + Vector3(sin(g.t * 1.7) * .25, lerpf(-1.9, .12 + sin(g.t * 3.1) * .10, k), cos(g.t * 1.3) * .25); n.rotation = Vector3(sin(g.t * 2.3) * .08, atan2(d.x, d.z), sin(g.t * 2.9) * .10); n.scale = Vector3.ONE * (1.0 + sin(g.t * 5.0) * .02)
				if l < 1.15 and absf(d.y) < 1.6 and sk.active and sk.st != Skater.S.BAIL and sk.st != Skater.S.RIDE:
					g.st = 2; g.t = 0.0; g.v = Vector3(sk.vel.x, 5.5, sk.vel.z) * .8; ghosts_n += 1; Sfx.play("spuk_weg", -2, randf_range(.9, 1.2)); game.fx.burst(n.position + Vector3.UP, Color(.6, 1, .7)); game.combo.add("Geisterschreck", 200, true); game.hud.msg("GESPENST %d/10" % mini(ghosts_n, 10), Color(.7, 1, .75))
					if sk.st == Skater.S.GROUND: sk.grace = maxf(sk.grace, .5)
					if ghosts_n >= 10: game.done("ghosts")
				elif l > 13.0 or absf(d.y) > 4.0: g.st = 3; g.t = 0.0
			2: n.position += g.v * dt; g.v.y += 3.0 * dt; n.rotation.y += dt * 16.0; n.scale = Vector3.ONE * maxf(1.0 - g.t / .9, .01)
			3: n.position.y -= dt * 2.6
		if (g.st == 2 and g.t > .9) or (g.st == 3 and g.t > .8): n.visible = false; g.t = -30.0 if g.st == 2 else 0.0; g.st = 0; n.scale = Vector3.ONE

# ================================================================ Trampoline
func _vents() -> void:
	for v: Dictionary in data.vents:
		var p := Vector3(v.p[0], v.p[1], v.p[2]); var n := Node3D.new(); n.position = p; add_child(n); var st: String = v.style; var m := _part({tramp = "Trampolin", lukas = "Lukas", fontaene = "Gitter"}[st], p + Vector3.UP * .8, n); var hal := MeshInstance3D.new(); hal.mesh = Fx.halo_mesh(); hal.scale = Vector3.ONE * 2.6; hal.position.y = .5; n.add_child(hal); hal.set_instance_shader_parameter("col", Color(1.0, .7, .25, .20) if st != "fontaene" else Color(.35, .75, 1.0, .25))
		var e := {pos = p, to = Vector3(v.to[0], v.to[1], v.to[2]), top = float(v.top), v = float(v.v), name = v.name, node = n, mesh = m, cool = 0.0, snd = {tramp = "boing", lukas = "lukas", fontaene = "vent"}[st]}
		if st == "lukas": m.rotation.y = 0.0; e.far = true
		if st == "fontaene": e.steam = _jet(n)
		vents.append(e)
func _jet(n: Node3D) -> CPUParticles3D:
	var s := CPUParticles3D.new(); s.amount = 60; s.lifetime = 1.15; var q := QuadMesh.new(); q.size = Vector2(.34, .34); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.vertex_color_use_as_albedo = true; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; sm.albedo_texture = Fx.soft_tex(); q.material = sm; s.mesh = q; s.direction = Vector3.UP; s.spread = 5; s.initial_velocity_min = 7.5; s.initial_velocity_max = 10.5; s.gravity = Vector3(0, -13, 0); s.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE; s.emission_sphere_radius = .22; s.angle_max = 360
	var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .2, 1.0]); g.colors = PackedColorArray([Color(.6, .75, .85, .0), Color(.7, .85, .95, .38), Color(.8, .9, 1, 0)]); s.color_ramp = g; n.add_child(s); return s

# ================================================================ Ablauf
func holds() -> bool: return sk.st == Skater.S.GROUND and sk.mover >= 0 and movers[sk.mover].hold and sk.up_hold <= 0 and not sk.inp.jump_down
func _physics_process(dt: float) -> void:
	if sk: _small_step(dt)
	_turn_wheel(dt); _spin(dt); _swing(dt); _drive(dt); _drive_bumpers(dt); _spook(dt)
	for v in vents:
		if v.cool > 2.4 and v.mesh: v.mesh.scale.y = 1.0
		if v.cool > 0 and v.mesh and v.snd == "boing": v.mesh.scale = Vector3(1, 1.0 + sin((2.5 - v.cool) * 26.0) * exp(-(2.5 - v.cool) * 3.5) * .9, 1)

var g_from := -1.0
var g_prev := 0.0
var g_rail: Rail
func check(g: Node) -> void:
	if sk.st == Skater.S.GRIND:
		if sk.rail != g_rail: g_rail = sk.rail; g_from = sk.rail_d; g_prev = sk.rail_d
		if g_rail.name == "Riesenhandlauf" and minf(g_from, sk.rail_d) < 6.0 and maxf(g_from, sk.rail_d) > g_rail.length - 5.0: g.done("hand")
		if g_rail == coaster and sk.rail_sign > 0 and _was_in(g_from, coaster.loop.x) and g_prev < coaster.loop.y and sk.rail_d >= coaster.loop.y:
			for i in data.gaps.size():
				if data.gaps[i].name == "Loopingkönig": g.gap_done(i)
		g_prev = sk.rail_d
	else: g_rail = null
func _was_in(from: float, x: float) -> bool: return from < x + 2.0

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0; var near := clampf(1.0 - c.distance_to(cars[1].position) / 46.0, 0, 1); var k := clampf(tv / 18.0, 0, 1)
	var l0 := float(data.track.lift[0]) * track.ds; var chain := td > l0 - 8.0 and td < float(data.track.lift[1]) * track.ds and not docked
	Sfx.loop("bahn", near * near * k * 1.0 * q if not docked else 0.0, .72 + k * .5); Sfx.loop("kette", near * near * .8 * q if chain else 0.0); Sfx.loop("orgel", pow(clampf(1.0 - c.distance_to(car_o) / 34.0, 0, 1), 1.6) * .55 * q); var sc := Vector3(-29, 1, 26.5); Sfx.loop("scooter", pow(clampf(1.0 - c.distance_to(sc) / 22.0, 0, 1), 1.5) * .5 * q)
