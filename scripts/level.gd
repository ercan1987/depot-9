class_name Level
extends Node3D
## Baut die spielbare Welt auf: Materialien, Kollision, Rails, Lichtsonden, Tor, Kisten.
## Diese Klasse ist zugleich Level 1 (Lokhalle); weitere Level erben und überschreiben die Weltfragen.

const GATE_X := 32.3
const TEX := {
	"floor": [1.15, 0.8, 0.30], "concrete": [1.0, 1.0, 0.40], "concwall": [1.0, 1.0, 0.4], "brick": [1.0, 1.0, 0.45], "plywood": [0.6, 0.8, 0.35],
	"steel": [0.8, 0.55, 0.3], "girder": [0.8, 0.8, 0.3], "rust": [0.8, 0.8, 0.3], "roof": [1.0, 0.9, 0.4], "asphalt": [1.0, 1.0, 0.35], "pool": [0.8, 0.8, 0.3],
	"tiles": [1.0, 0.6, 0.35], "planks": [1.0, 1.0, 0.3], "cont": [1.0, 0.8, 0.35], "wagon": [0.8, 0.8, 0.3], "tread": [1.0, 0.7, 0.3], "paint": [0.8, 0.8, 0.2], "cbrick": [1.0, 0.95, 0.45], "attic": [0.8, 0.75, 0.35], "cfloor": [1.0, 0.7, 0.35], "plaster": [0.9, 0.95, 0.4]}
const TINT := {"floor": Vector3(1.25, 1.22, 1.18), "concrete": Vector3(1.15, 1.12, 1.08), "steel": Vector3(.75, .72, .7), "plywood": Vector3(1.05, 1, .95), "paint": Vector3(1.0, .78, .25),
	"planks": Vector3(1.35, 1.25, 1.15), "asphalt": Vector3(1.2, 1.2, 1.2), "cfloor": Vector3(1.15, 1.12, 1.08), "cbrick": Vector3(1.1, 1.05, 1.0), "attic": Vector3(1.1, 1.05, 1.0), "plaster": Vector3(1.05, 1.05, 1.05)}
const PIPES := [[Vector3(0, 0, 14), Vector2(5.6, 4.3), Vector3.RIGHT, 3.2], [Vector3(-5, -9.7, 0), Vector2(17.2, 3.1), Vector3.BACK, 1.3]]   ## Röhren: Mitte, halbe Ausdehnung x/z, Fahrtrichtung, halbe Breite der Sohle

class Rail:
	var name := ""
	var group := ""
	var pts: PackedVector3Array
	var kind := "metal"
	var lip := false
	var closed := false
	var cum: PackedFloat32Array
	var length := 0.0
	var out := Vector3.ZERO     ## Richtung zur Wand (nur Copings), Null = lokal berechnen
	var ups: PackedVector3Array  ## Achterbahn: Hochachse je Punkt
	var box: AABB
	var lift := Vector2(-1, -1)  ## Strecke mit Kettenzug (Schiene zieht mit)
	var loop := Vector2(-1, -1)
	func setup() -> void:
		cum = PackedFloat32Array([0.0])
		var n := pts.size() if closed else pts.size() - 1
		for i in n:
			length += pts[i].distance_to(pts[(i + 1) % pts.size()]); cum.append(length)
		box = AABB(pts[0], Vector3.ZERO)
		for p in pts: box = box.expand(p)
		box = box.grow(2.6)
	func seg(d: float) -> int: return clampi(cum.bsearch(d) - 1, 0, cum.size() - 2)
	func up_at(d: float) -> Vector3:
		d = fposmod(d, length); var i := seg(d); var t := dir(d); var u := ups[i].lerp(ups[(i + 1) % ups.size()], clampf((d - cum[i]) / maxf(cum[i + 1] - cum[i], 1e-5), 0, 1)); return (u - t * u.dot(t)).normalized()
	func at(d: float) -> Vector3:
		if closed: d = fposmod(d, length)
		var i := seg(d); var l := cum[i + 1] - cum[i]
		return pts[i].lerp(pts[(i + 1) % pts.size()], clampf((d - cum[i]) / maxf(l, 1e-5), 0, 1))
	func dir(d: float) -> Vector3:
		if closed: d = fposmod(d, length)
		var i := seg(d); return (pts[(i + 1) % pts.size()] - pts[i]).normalized()
	func nearest(p: Vector3, flat := false) -> Array:
		var best := [1e9, 0.0, Vector3.ZERO]
		for i in cum.size() - 1:
			var a := pts[i]; var b := pts[(i + 1) % pts.size()]; var q := p
			if flat: q.y = a.y
			var ab := b - a; var t := clampf((q - a).dot(ab) / ab.length_squared(), 0, 1); var c := a + ab * t; var e := c.distance_to(q)
			if e < best[0]: best = [e, cum[i] + t * (cum[i + 1] - cum[i]), c]
		return best
	## Waagrechte Richtung von der Wand weg in die Rampe hinein
	func inward(d: float) -> Vector3:
		if out != Vector3.ZERO: return -out
		var t := dir(d); return Vector3(t.z, 0, -t.x).normalized() * pool_sign
	var pool_sign := 1.0

var rails: Array[Rail] = []
var data: Dictionary
var probes: PackedFloat32Array
var pinfo: Dictionary
var gate: Node3D
var gate_body: StaticBody3D
var gate_open := false
var gate_t := 0.0
var crates: Array[Dictionary] = []
var pickups: Array[Dictionary] = []
var grime: Texture2D
var dyn_shader: Shader = preload("res://shaders/dyn.gdshader")

func _ready() -> void:
	load_data("res://assets/"); add_small(); _materials(); _collision(); _borders(); _rails(); _gate(); _crates(); _boards(); _pickups(); _vents(); _lift(); _rays(); _glass()
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func load_data(dir: String) -> void:
	asset_dir = dir; more = JSON.parse_string(FileAccess.get_file_as_string(dir + "extra.json"))
	data = JSON.parse_string(FileAccess.get_file_as_string(dir + "level.json")); pinfo = JSON.parse_string(FileAccess.get_file_as_string(dir + "probes.json")); probes = FileAccess.get_file_as_bytes(dir + "probes.bin").to_float32_array(); solid = FileAccess.get_file_as_bytes(dir + "collision.bin").to_float32_array(); grime = load("res://assets/tex/grime.png")
var solid: PackedFloat32Array

# ================================================================ Was dieses Level ausmacht (wird von anderen Leveln überschrieben)
func title() -> String: return "Lokhalle"
func subtitle() -> String: return "Fünf Ebenen, eine alte Lokhalle"
func word() -> String: return "DEPOT"
func floors() -> Dictionary: return {keller = "KELLER", halle = "LOKHALLE", galerie = "GALERIE", boden = "DACHBODEN", dach = "DACH", hof = "HOF"}
func short_floors() -> Array: return ["Keller", "Halle", "Galerie", "Dachboden", "Dach", "Hof"]
func album() -> Array: return [["tape", "Mixtapes"], ["wheel", "Goldrollen"], ["can", "Spraydosen"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Kurbelwelle", "music_1"], ["Grubenlampe", "music_2"], ["Schichtbeginn", "music_3"], ["Eisenzeit", "music_4"], ["Kellerwelle", "music_5"], ["Flesh and Blood", "music_6"], ["Fast Punk", "music_7"]]
func audio_dir() -> String: return "res://assets/audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 25.000 Punkte", sc = 25000}, {id = "s2", text = "Pro-Score: 100.000 Punkte", sc = 100000}, {id = "s3", text = "Sick Score: 300.000 Punkte", sc = 300000},
		{id = "letters", text = "D-E-P-O-T: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 5 Ebenen in einem Run"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "crane", text = "Grinde die Kranbahn West (öffnet Tor 1)"}, {id = "drop", text = "Vom Dach in den Keller in 20 Sekunden"}, {id = "window", text = "Vom Dachboden-Fenster in den Pool"},
		{id = "crates", text = "Zerschlage 10 Holzkisten"}, {id = "gap", text = "Zugdach: aufs Dach des Güterwagens"}, {id = "tapes", text = "Finde alle 6 Mixtapes", kind = "tape"}, {id = "wheels", text = "Finde alle 6 Goldrollen", kind = "wheel"},
		{id = "cans", text = "Finde alle 14 Spraydosen", kind = "can"}, {id = "cash", text = "Hol dir alle Geldbündel", kind = "cash"}, {id = "secrets", text = "Entdecke alle 8 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle 26 Gaps", kind = "gap"}]
## Ziele, die an Gaps hängen: Gap-Name -> Ziel
func gap_goals() -> Dictionary: return {"Vom Fenster in den Pool": "window", "Zugdach": "gap"}
func sun_dir() -> Vector3: return Vector3(-.284, .703, .652).normalized()
func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 0.0); g.call("sun_dir", sun_dir()); g.call("sun_col", Vector3(1.337, 1.2, 1.016))
	for k: String in ["hall", "yard", "cellar", "roof"]: g.call("pano_" + k, load("res://assets/pano_%s.png" % k))
	var m: ShaderMaterial = e.sky.sky_material; m.set_shader_parameter("pano", load("res://assets/sky.jpg")); m.set_shader_parameter("yaw", -.2148); m.set_shader_parameter("gain", 1.75); m.set_shader_parameter("lift", 0.0); e.fog_light_color = Color(.62, .55, .46); e.fog_light_energy = .28
## Auge: [Belichtung, Nebeldichte, Absenkung des Horizonts] am Ort der Kamera
func eye(cp: Vector3) -> Array:
	var k := smoothstep(29.5, 35.5, cp.x) if not in_cellar(cp) and not on_roof(cp) else outside(cp); return [lerpf(1.9 if cp.y > -1.0 else 2.15, .80, k), lerpf(.0045, .0015, k), smoothstep(8.5, 12.5, cp.y)]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_cellar(cp) else 0.0; var r := outside(cp); return {amb_cellar = c * .9, amb_roof = r * .8, ambience = clampf(1.0 - c - r, 0, 1) * .7}
func title_cam(t: float) -> Array: var a := t * .055; return [Vector3(-4 + sin(a) * 15, 3.6 + sin(a * 1.7) * .9, 6 + cos(a * .8) * 3.0), Vector3(4 + cos(a) * 9, 1.0, -5)]
## Letzte Sicherung an Wänden: erlaubter Bereich [min, max] in x/z
func bounds(p: Vector3) -> Array:
	if p.y < -1.3 and p.x < 38.4: return [Vector2(-30.9, -18.4), Vector2(38.5, 18.4) if p.z < -15.2 else Vector2(30.95, 18.4)]
	if on_roof(p): return [Vector2(-32.5, -19.95), Vector2(99, 19.95)]
	if p.x < 32.0: return [Vector2(-31.9, -18.9), Vector2(32.6, 18.9)]
	return [Vector2(32.0, -21.9), Vector2(71.9, 21.9)]
func lost(p: Vector3) -> bool: return p.y < -12 or p.length() > 170
func guides() -> Array: return PIPES
## Halfpipes mit Seitenkamera: Mitte, halbe Ausdehnung x/z, Höhe
func halfpipes() -> Array: return [[Vector3(0, 0, 14), Vector2(7.2, 4.15), 7.9]]
func wood_lips() -> Array: return ["Halfpipe", "Kellerwand West", "Kellerwand Ost", "Traufe Süd", "Traufe Nord"]
func warm_pos() -> Vector3: return Vector3(4, 1.2, -4)
var track: Track              ## Achterbahn, falls vorhanden
func on_track() -> bool: return track != null   ## fährt der Skater gerade auf Schienen?
func snow() -> bool: return false   ## Snowboard statt Skateboard
func grav(_p: Vector3) -> float: return 1.0   ## Anteil der normalen Schwerkraft (Mondhalle)
func lid_y(_p: Vector3) -> float: return 13.4   ## Decke für Sprünge bei wenig Schwerkraft
func ring_kamera(_c: Camera3D) -> void: pass   ## Raumstation: Kamera mit dem Wohnring biegen
var track_cam := Vector3(2.9, 1.95, .75)      ## Bahnkamera: Abstand, Höhe, Blickhöhe
func seat() -> Transform3D: return Transform3D.IDENTITY      ## Sitz im vorderen Wagen
func ride_speed() -> float: return 0.0
func ride_pos() -> float: return 0.0
## Im Aufzug stehen bleiben, bis er abfährt
func over_word() -> String: return "SCHICHTENDE"
func holds() -> bool: return lift_rider and (lift_busy or (lift_t < 1.7 and sk.up_hold <= 0 and not sk.inp.jump_down))
func leave_ride() -> void: pass
func foot(_dt: float) -> void: pass           ## zu Fuß gehen (nur im Adventure)
var fuss := {art = "gehen", dreh = 0.0, h = 0.0, kraft = 0.0, boden = true}
func foot_cam() -> Array: return [3.3, 1.3, 1.25, 1.0, 0.0]   ## Abstand, Höhe, Blickhöhe, Nachführung, Drehung von Hand
func abenteuer() -> bool: return false        ## offene Stadt statt Level
func rig_da() -> bool: return true            ## Figur zeichnen? (im geschlossenen Auto nicht)
func sonne_da(_p: Vector3) -> int: return -1  ## 1 Sonne, 0 Schatten, -1 per Strahl messen
func ride_label() -> String: return "Achterbahnfahrt"
func ride_cam() -> Vector3: return Vector3(4.9, 1.95, .55)      ## Abstand, Höhe, Blickpunkt
func ride_hint() -> String: return "FESTHALTEN!  L = Hände hoch · Leertaste = Absprung"
## Zusatzzeile oben im Bild (z. B. Rennzeit), leer = nichts
func hud_line() -> String: return ""
## Eigene Meldung für zerstörte Dinge; false = normale Kiste
func crate_event(_g: Node) -> bool: return false
## Je Bild: levelspezifische Ziele (g = Spiel)
func check(g: Node) -> void:
	if sk.st == Skater.S.GRIND and sk.rail.name == "Kranbahn West" and sk.trick.t > .45:
		g.done("crane")
		if open_gate(): g.hud.msg("TOR 1 ÖFFNET SICH – DER HOF IST FREI", Color(.7, .95, 1)); g.cam.shake = 1.0
func floor_entered(g: Node, f: String) -> void:
	if f == "dach": roof_t = g.clock
	if f == "keller" and g.clock - roof_t < 20.0: g.done("drop"); g._bonus(3000)
func floor_stay(g: Node, f: String) -> void: if f == "dach": roof_t = g.clock
func counts_as_floor(f: String) -> bool: return f != "hof"
func floor_count() -> int: return 5
var roof_t := -99.0

# ---------- bewegliche Flächen (Karussell, Gondeln …): Körper trägt meta „mv“ = Index
class Mover:
	var node: Node3D
	var body: StaticBody3D
	var t0 := Transform3D.IDENTITY
	var t1 := Transform3D.IDENTITY
	var fling := 1.0
	var hold := false
	var swing := false
	func set_to(t: Transform3D) -> void: t0 = t1; t1 = t; node.transform = t; body.transform = t
	func delta() -> Transform3D: return t1 * t0.affine_inverse()
	func velocity(p: Vector3) -> Vector3: return (delta() * p - p) * 120.0
var movers: Array[Mover] = []

## Glatte Bahnkurve mit Hochachse
class Track:
	var pts: PackedVector3Array
	var ups: PackedVector3Array
	var ds := .5
	var length := 0.0
	func setup(d: Dictionary) -> void:
		ds = d.ds
		for p: Array in d.pts: pts.append(Vector3(p[0], p[1], p[2]))
		for p: Array in d.ups: ups.append(Vector3(p[0], p[1], p[2]))
		length = ds * pts.size()
	func at(d: float) -> Vector3:
		var x := fposmod(d / ds, float(pts.size())); var i := int(x); return pts[i].lerp(pts[(i + 1) % pts.size()], x - i)
	func dir(d: float) -> Vector3: return (at(d + .35) - at(d - .35)).normalized()
	func up(d: float) -> Vector3:
		var x := fposmod(d / ds, float(pts.size())); var i := int(x); var t := dir(d); var u := ups[i].lerp(ups[(i + 1) % ups.size()], x - i); return (u - t * u.dot(t)).normalized()
	## Fahrzeuglage: -Z zeigt in Fahrtrichtung
	func frame(d: float) -> Transform3D: var t := dir(d); var u := up(d); return Transform3D(Basis(t.cross(u), u, -t), at(d))

func _materials() -> void:
	var light: Texture2D = load("res://assets/light.png"); var sun: Texture2D = load("res://assets/sun.png")
	var sh: Shader = load("res://shaders/level.gdshader"); var dsh: Shader = load("res://shaders/decal.gdshader"); var psh: Shader = load("res://shaders/prop.gdshader")
	var light2: Texture2D = load("res://assets/light2.png"); var sun2: Texture2D = load("res://assets/sun2.png")
	for mi: MeshInstance3D in _meshes($Geometry):
		var g2 := String(mi.name).contains("Keller") or String(mi.name).contains("Aussen")
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0); var m := ShaderMaterial.new()
			if n.begins_with("decal_"):
				m.shader = dsh; m.set_shader_parameter("albedo_tex", load("res://assets/decal/%s.png" % n.substr(6)))
			elif n == "neon": m.shader = sh; m.set_shader_parameter("emit", Vector3(2.6, 3.4, 3.1)); m.set_shader_parameter("grime", 0.0)
			else:
				m.shader = sh; var c: Array = TEX.get(n, [1, 1, .35])
				m.set_shader_parameter("albedo_tex", load("res://assets/tex/%s_c.jpg" % n)); m.set_shader_parameter("toon_tex", load("res://assets/toon/%s.png" % n) if ResourceLoader.exists("res://assets/toon/%s.png" % n) else load("res://assets/tex/%s_c.jpg" % n)); m.set_shader_parameter("normal_tex", load("res://assets/tex/%s_n.jpg" % n)); m.set_shader_parameter("rough_tex", load("res://assets/tex/%s_r.jpg" % n))
				m.set_shader_parameter("nstr", c[0]); m.set_shader_parameter("rmul", c[1]); m.set_shader_parameter("grime", c[2]); m.set_shader_parameter("grime_tex", grime); m.set_shader_parameter("tint", TINT.get(n, Vector3.ONE))
				m.set_shader_parameter("metal", 0.55 if n == "steel" else 0.0)
			m.set_shader_parameter("light_tex", light2 if g2 else light); m.set_shader_parameter("sun_tex", sun2 if g2 else sun); mi.set_surface_override_material(i, m)
	var info: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://assets/props.json"))
	for mi: MeshInstance3D in _meshes($Props):
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		for i in mi.mesh.get_surface_count():
			var n: String = mi.mesh.surface_get_material(i).resource_name.get_slice(".", 0); var d: Dictionary = info.get(n, {}); var m := ShaderMaterial.new(); m.shader = psh
			if d.has("diff"): m.set_shader_parameter("albedo_tex", load("res://assets/props/" + d.diff))
			m.set_shader_parameter("has_normal", 1.0 if d.has("nor") else 0.0); m.set_shader_parameter("has_arm", 1.0 if d.has("arm") else 0.0)
			if d.has("nor"): m.set_shader_parameter("normal_tex", load("res://assets/props/" + d.nor))
			if d.has("arm"): m.set_shader_parameter("arm_tex", load("res://assets/props/" + d.arm))
			if n == "hanging_industrial_lamp_glass": m.set_shader_parameter("emit", Vector3(9, 6.2, 3.4))
			mi.set_surface_override_material(i, m)

func _meshes(n: Node) -> Array:
	return n.find_children("*", "MeshInstance3D", true, false)

func _collision() -> void:
	_solids(solid, data.collision, "Solid_"); _solids(FileAccess.get_file_as_bytes(asset_dir + "extra.bin").to_float32_array(), more.extra, "Extra_"); _solids(FileAccess.get_file_as_bytes(asset_dir + "sicht.bin").to_float32_array(), more.get("sicht", {}), "Sicht_")

func _solids(f: PackedFloat32Array, parts: Dictionary, prefix: String) -> void:
	for s: String in parts:
		var r: Array = parts[s]; var fa := PackedVector3Array(); fa.resize(int(r[1]) * 3); var o := int(r[0]) * 9
		for i in fa.size(): fa[i] = Vector3(f[o + i * 3], f[o + i * 3 + 1], f[o + i * 3 + 2])
		# Jolt/Godot erwarten im Uhrzeigersinn -> Reihenfolge drehen
		for i in range(0, fa.size(), 3): var t := fa[i + 1]; fa[i + 1] = fa[i + 2]; fa[i + 2] = t
		var b := StaticBody3D.new(); b.name = prefix + s; b.set_meta("surf", s); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.set_faces(fa); cs.shape = sh; b.add_child(cs); add_child(b)
		if prefix == "Sicht_": b.collision_layer = 8   # nur für die Kamera: Markisen, Schilder, Planen
		elif s == "glass": b.collision_layer = 2   # Glas und unsichtbare Grenzen halten kein Licht auf

func _borders() -> void:
	# Unsichtbare Begrenzung: Fensterflächen, Giebel und Luftraum über den Hofmauern
	# [Mitte x, y, z, Größe x, y, z]
	for q: Array in [[0, 5.6, -19.26, 65, 4.6, .5], [0, 5.6, 19.26, 65, 4.6, .5], [-32.26, 8, 0, .5, 4.2, 8.2], [32.26, 7.1, 0, .5, 2.3, 8.2], [32.26, 9.7, -3.7, .5, 3.2, .8], [32.26, 9.7, 2.5, .5, 3.2, 3.2],
			[0, 20, -20.35, 66, 26, .5], [0, 20, 20.35, 66, 26, .5], [-32.95, 20, 0, .5, 26, 41], [32.26, 5.4, -21.1, .5, 6, 2.8], [32.26, 5.4, 21.1, .5, 6, 2.8],
			[52, 18, -22.25, 41, 30, .5], [52, 18, 22.25, 41, 30, .5], [72.25, 18, 0, .5, 30, 45]]:
		var b := StaticBody3D.new(); b.set_meta("surf", "wall"); b.collision_layer = 2; var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(q[3], q[4], q[5]); cs.shape = bx; b.add_child(cs); b.position = Vector3(q[0], q[1], q[2]); add_child(b)

func _rails() -> void:
	for r: Dictionary in data.rails:
		var R := Rail.new(); R.name = r.name; R.group = r.group; R.kind = r.kind; R.lip = r.lip; R.closed = r.closed
		for p: Array in r.pts: R.pts.append(Vector3(p[0], p[1], p[2]))
		if r.out is Array: R.out = Vector3(r.out[0], 0, r.out[1])
		R.setup()
		if r.out is String:
			var cc: Array = r.get("c", [50, -7]); var c := Vector3(cc[0], 0, cc[1]); var q := R.at(0); R.pool_sign = 1.0 if R.inward(0).dot(c - q) > 0 else -1.0
		rails.append(R)
		if not R.lip and R.kind != "ledge": _fence_add(R)

# ================================================================ Geländer und Stangen sind Hindernisse
var _fence: Dictionary = {}                 ## Raster 3 m -> Nummern der Abschnitte
var _fa: PackedVector3Array
var _fb: PackedVector3Array
func _fence_add(R: Rail) -> void:
	for i in R.cum.size() - 1:
		var a := R.pts[i]; var b := R.pts[(i + 1) % R.pts.size()]; var k := _fa.size(); _fa.append(a); _fb.append(b); var last := Vector2i(9999, 9999)
		for x in range(floori((minf(a.x, b.x) - .4) / 3.0), floori((maxf(a.x, b.x) + .4) / 3.0) + 1):
			for z in range(floori((minf(a.z, b.z) - .4) / 3.0), floori((maxf(a.z, b.z) + .4) / 3.0) + 1):
				last = Vector2i(x, z)
				if not _fence.has(last): _fence[last] = PackedInt32Array()
				_fence[last].append(k)

## Stange im Weg? Liefert die Richtung von ihr weg (Länge = Eindringtiefe), sonst Null. lo/hi = Höhe über den Füßen
func fence(p: Vector3, v: Vector3, lo: float, hi: float, r := .20) -> Vector3:
	var c := Vector2i(floori(p.x / 3.0), floori(p.z / 3.0)); var best := Vector3.ZERO
	if not _fence.has(c): return best
	for k: int in _fence[c]:
		var a := _fa[k]; var ab := _fb[k] - a; var l2 := ab.x * ab.x + ab.z * ab.z
		if l2 < 1e-6: continue
		var q := a + ab * clampf(((p.x - a.x) * ab.x + (p.z - a.z) * ab.z) / l2, 0, 1); var h := q.y - p.y
		if h < lo or h > hi: continue
		var d := Vector3(p.x - q.x, 0, p.z - q.z); var e := d.length()
		if e > r: continue
		var n := d / e if e > .01 else Vector3(ab.z, 0, -ab.x).normalized() * -signf(ab.z * v.x - ab.x * v.z + 1e-6)
		if n.dot(v) < 0 and r - e + .001 > best.length(): best = n * (r - e + .001)
	return best

# ================================================================ Kleinkram zum Umfahren (Mülleimer, Reifen, Kartons, Stühle …)
var asset_dir := ""
var more: Dictionary
var small: Array[Dictionary] = []
func add_small() -> void:
	if not ResourceLoader.exists(asset_dir + "klein.glb"): return
	var s: Node3D = (load(asset_dir + "klein.glb") as PackedScene).instantiate(); s.name = "Klein"; $Props.add_child(s); var i := 0
	for q: Array in more.klein:
		var n: MeshInstance3D = s.get_node("k%d" % i); n.visibility_range_end = 46.0; n.visibility_range_end_margin = 4.0; i += 1
		small.append({n = n, t = q[0], home = Vector3(q[1], q[2], q[3]), r = float(q[4]), h = float(q[5]), st = 0, v = Vector3.ZERO, w = Vector3.ZERO, age = 0.0})

## Wer schiebt? [Ort, Geschwindigkeit, Radius] – Fahrzeuge überschreiben das
func pusher() -> Array: return [sk.position, sk.vel, .34]

func _small_step(dt: float) -> void:
	if small.is_empty(): return
	var q := pusher(); var b: Vector3 = q[0]; var v: Vector3 = q[1]; var sp := v.length(); var r: float = q[2]; var push := sp > 1.2 and sk.st != Skater.S.BAIL and sk.ghost <= 0
	for p in small:
		var n: Node3D = p.n
		if push and p.age <= 0.0:
			var d := n.position - b
			if d.y > -p.h - .1 and d.y < p.h + 1.35 and Vector2(d.x, d.z).length() < p.r + r and d.x * v.x + d.z * v.z > -.05:
				var sv := Vector3(v.z, 0, -v.x) / maxf(sp, .1); var sg := signf(d.dot(sv) + randf_range(-.08, .08)); p.st = 1; p.age = 1.1; p.v = Vector3(v.x, 0, v.z) * randf_range(.75, .95) + sv * sg * (2.4 + sp * .22) + Vector3.UP * (randf_range(2.0, 3.0) + sp * .16); p.w = Vector3(v.z, randf_range(-3, 3), -v.x) * randf_range(.7, 1.3) / maxf(p.h + p.r, .3) * .6
				Sfx.play("can" if p.t in ["trash", "kanister", "spray"] else "bump", -7 if p.t != "trash" else -2, randf_range(.7, 1.05) if p.t != "spray" else 1.4)
				if r < .5: sk.vel *= .95
		p.age -= dt
		if p.st != 1: continue
		p.v.y -= 14.0 * dt; var low := minf(p.r, p.h); var step: Vector3 = p.v * dt; var h := sk.ray(n.position, n.position + step + step.normalized() * low * .9, 5)
		if h: p.v = p.v.bounce(h.normal) * Vector3(.55, .55, .55); step = Vector3.ZERO
		n.position += step; var g := sk.ray(n.position, n.position + Vector3.DOWN * (low + .02), 5); var flat := false
		if g and p.v.y <= 0.0:
			# liegend: nächste Körperachse nach oben drehen, damit nichts schief stehen bleibt
			var u := n.basis.inverse() * Vector3.UP; var ax := 0 if absf(u.x) > maxf(absf(u.y), absf(u.z)) else (1 if absf(u.y) > absf(u.z) else 2); var a: Vector3 = n.basis[ax] * signf(u[ax]); var cr := a.cross(g.normal); var rest: float = p.h if ax == 1 else (p.r if p.t in ["trash", "tyre"] else p.r * .8)
			n.position.y = lerpf(n.position.y, maxf(g.position.y + low, n.position.y), .5); n.position.y = lerpf(n.position.y, g.position.y + rest, minf(dt * 14.0, 1.0)); p.v.y = maxf(-p.v.y * .32, 0.0) if p.v.y < -1.2 else 0.0; var f := exp(-dt * 3.2); p.v.x *= f; p.v.z *= f; p.w *= exp(-dt * 7.0)
			if cr.length() > .01: n.basis = Basis(cr.normalized(), cr.length() * minf(dt * 9.0, 1.0)) * n.basis
			flat = cr.length() < .06
		if p.w.length() > .05: n.basis = (Basis(p.w.normalized(), p.w.length() * dt) * n.basis).orthonormalized()
		if flat and p.v.length() < .15: p.st = 2
		if n.position.y < p.home.y - 14.0: p.st = 2; n.visible = false
		elif p.age < -8.0: p.st = 2

func small_reset() -> void:
	for p in small: p.st = 0; p.age = 0.0; p.n.visible = true; p.n.transform = Transform3D(Basis.IDENTITY, p.home)

func dyn_material(tex: Texture2D, rough := 0.8) -> ShaderMaterial:
	var m := ShaderMaterial.new(); m.shader = dyn_shader; m.set_shader_parameter("albedo_tex", tex); m.set_shader_parameter("rough", rough); return m

# ---------- Lichtsonden: 6-Richtungs-Umgebungslicht an beliebiger Stelle
func roof_y(z: float) -> float: return 13.08 - 5.0 * absf(z) / 19.0
func in_cellar(p: Vector3) -> bool: return p.y < -1.3 and p.x < 38.5
func on_roof(p: Vector3) -> bool: return p.x < 32.7 and p.y > roof_y(p.z) - .05
func outside(p: Vector3) -> float: return 0.0 if in_cellar(p) else (1.0 if on_roof(p) else smoothstep(31.8, 33.5, p.x))
## Stockwerk als Kennung
func floor_of(p: Vector3) -> String:
	if p.y < -1.2 and (p.x < 38.5 or (p.z < -15.0 and p.x < 47.0)): return "keller"
	if on_roof(p): return "dach"
	if p.x > 32.6: return "hof"
	if p.y > 7.9: return "boden"
	return "galerie" if p.y > 4.5 else "halle"

func probe_at(p: Vector3) -> Vector3: return Vector3(p.x, maxf(p.y, 14.4), p.z) if on_roof(p) else p
func ambient(p: Vector3) -> PackedVector3Array:
	p = probe_at(p)
	var nx := int(pinfo.nx); var ny := int(pinfo.ny); var nz := int(pinfo.nz); var ys: Array = pinfo.ys
	var fx := clampf((p.x - pinfo.x0) / pinfo.dx, 0, nx - 1.001); var fz := clampf((p.z - pinfo.z0) / pinfo.dz, 0, nz - 1.001); var iy := 0
	while iy < ny - 2 and p.y > ys[iy + 1]: iy += 1
	var fy := clampf((p.y - ys[iy]) / (ys[iy + 1] - ys[iy]), 0, 1); var ix := int(fx); var iz := int(fz); fx -= ix; fz -= iz
	var out := PackedVector3Array(); out.resize(6)
	for a in 2:
		for b in 2:
			for c in 2:
				var w := (fy if a else 1.0 - fy) * (fz if b else 1.0 - fz) * (fx if c else 1.0 - fx)
				if w < 0.001: continue
				var o := (((iy + a) * nz + iz + b) * nx + ix + c) * 18
				for d in 6: out[d] += Vector3(probes[o + d * 3], probes[o + d * 3 + 1], probes[o + d * 3 + 2]) * w
	return out

# ---------- Rolltor
func _gate() -> void:
	gate = Node3D.new(); add_child(gate); var mi := MeshInstance3D.new(); var q := QuadMesh.new(); q.size = Vector2(8, 4.55); q.subdivide_width = 2; mi.mesh = q
	var m := ShaderMaterial.new(); m.shader = dyn_shader; m.set_shader_parameter("albedo_tex", load("res://assets/tex/shutter_c.jpg")); m.set_shader_parameter("normal_tex", load("res://assets/tex/shutter_n.jpg")); m.set_shader_parameter("has_normal", 1.0); m.set_shader_parameter("rough", 0.6)
	q.material = m; gate.position = Vector3(GATE_X, 2.27, 0); mi.rotation.y = -PI / 2; gate.add_child(mi)
	gate_body = StaticBody3D.new(); gate_body.set_meta("surf", "metal"); var cs := CollisionShape3D.new(); var b := BoxShape3D.new(); b.size = Vector3(.12, 4.6, 8); cs.shape = b; gate_body.add_child(cs); gate_body.position = Vector3(GATE_X, 2.3, 0); add_child(gate_body)

func open_gate() -> bool:
	if gate_open: return false
	gate_open = true; Sfx.play("gate"); return true

func reset() -> void:
	small_reset(); reset_extra(); RenderingServer.global_shader_parameter_set("gate_glow", 0.0)
	for c in crates:
		if c.broken: c.broken = false; c.node.visible = true; add_child(c.body)
	for p in pickups: p.taken = false; p.back = 0.0; p.k = 0.0; p.node.scale = Vector3.ONE; p.node.position = p.pos; p.node.visible = true

func reset_extra() -> void:
	gate_open = false; gate_t = 0; gate.position.y = 2.27; roof_t = -99.0
	if gate_body.get_parent() == null: add_child(gate_body)
	lift_i = 1; lift_y = stops[1]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose()

func _process(dt: float) -> void:
	if gate == null: pass
	elif gate_open and gate_t < 1.0:
		gate_t = minf(gate_t + dt / 3.2, 1.0); gate.position.y = 2.27 + 4.4 * smoothstep(0, 1, gate_t); RenderingServer.global_shader_parameter_set("gate_glow", gate_t * .55)
		gate.visible = gate_t < 1.0
		if gate_t > 0.55 and gate_body.get_parent(): remove_child(gate_body)
	elif not gate_open: gate.visible = true
	var t := Time.get_ticks_msec() * 0.001; var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO   # Buchstaben und Kassette schwingen um die Blickrichtung, bleiben also lesbar
	near_t -= dt
	var refresh := near_t <= 0
	if refresh: near_t = .2
	for p in pickups:
		if refresh: p.near = cp.distance_squared_to(p.pos) < (620.0 if p.kind == "cash" else 1300.0) and absf(cp.y - p.pos.y) < 9.0
		if p.taken and p.back > 0:   # Bonusmarken kommen nach einer Weile wieder
			p.back -= dt
			if p.back <= 0: p.taken = false; p.k = 0.0; p.node.scale = Vector3.ONE; p.node.position = p.pos
		if not p.taken:
			p.node.visible = p.near
			if not p.near: continue
			var face := atan2(cp.x - p.pos.x, cp.z - p.pos.z); var ry: float = t * 2.1 + p.pos.x if p.kind in ["cash", "can", "apfel", "becher", "saft"] else face + sin(t * 1.5 + p.pos.x) * .85
			p.node.rotation = Vector3(0, ry, sin(t * 1.7 + p.pos.x) * .10); p.node.position.y = p.pos.y + sin(t * 2.4 + p.pos.z) * 0.07
		elif p.node.visible:   # Einsammeln: kurz aufblähen, wirbeln, nach oben wegschrumpfen
			p.k += dt / .42; var k: float = p.k; p.node.rotation.y += dt * 26.0; p.node.position.y += dt * 2.4 * k; p.node.scale = Vector3.ONE * maxf(1.0 + sin(minf(k * 2.2, 1.0) * PI) * .55 if k < .45 else (1.0 - (k - .45) / .55) * 1.05, .01)
			if k >= 1.0: p.node.visible = false
	for v in vents:
		v.cool = maxf(0, v.cool - dt); var on: bool = cp.distance_squared_to(v.pos) < 900.0; v.node.visible = on or v.has("far")
		if v.has("fan"): v.fan.rotation.y += dt * (30.0 if v.cool > 0 else 11.0)
		if v.has("steam") and v.steam.emitting != on: v.steam.emitting = on

var near_t := 0.0
var sk: Skater
var game: Node
func sounds(_live: bool) -> void: pass

# ---------- Holzkisten zum Zerschlagen
var item_mesh := {}
var item_mat := {}
func _items(path: String) -> void:
	var g: Node = (load(path) as PackedScene).instantiate()
	for n: MeshInstance3D in g.find_children("*", "MeshInstance3D", true, false):
		var m: Mesh = n.mesh
		for i in m.get_surface_count():
			var had := m.surface_get_material(i) as ShaderMaterial   # beim zweiten Betreten schon umgestellt
			if had: item_mat[had.resource_name] = had
			var o: BaseMaterial3D = m.surface_get_material(i) as BaseMaterial3D
			if o == null: continue
			if not item_mat.has(o.resource_name): item_mat[o.resource_name] = _item_material(o)
			m.surface_set_material(i, item_mat[o.resource_name])
		item_mesh[String(n.name)] = m
	g.free()

func _item_material(o: BaseMaterial3D) -> ShaderMaterial:
	var x := ShaderMaterial.new(); x.resource_name = o.resource_name; x.shader = load("res://shaders/item.gdshader"); x.set_shader_parameter("albedo_tex", o.albedo_texture); x.set_shader_parameter("tint", o.albedo_color if o.resource_name != "Wood" else Color(1.55, 1.30, 1.02)); x.set_shader_parameter("rough", o.roughness); x.set_shader_parameter("metal", o.metallic); return x

## Sondenlicht eines festen Ortes, gleiche Aufhellung wie bei der Figur
func amb6(p: Vector3) -> PackedVector3Array:
	var a := ambient(p); var yd := outside(p)
	for i in 6: a[i] = a[i] * lerpf(2.8 * pow(maxf(a[i].dot(Vector3(.3, .5, .2)), 1e-4), -.30), 3.1, yd) + Vector3(.03, .029, .027)
	return a
func _lit(n: MeshInstance3D, p: Vector3, rim := Color(0, 0, 0, 0)) -> void:
	var a := amb6(p)
	for i in 6: n.set_instance_shader_parameter("ia%d" % i, a[i])
	n.set_instance_shader_parameter("irim", rim)

func _crates() -> void:
	_items("res://assets/items.glb"); var bm := ShaderMaterial.new(); bm.shader = load("res://shaders/blob.gdshader"); bm.set_shader_parameter("k", 1.25); var pm := PlaneMesh.new(); pm.size = Vector2(1.9, 1.9); pm.material = bm
	for c: Array in data.crates:
		var n := MeshInstance3D.new(); n.mesh = item_mesh.Crate; var p := Vector3(c[0], c[1] + .415, c[2]); n.position = p; n.rotation.y = p.x; add_child(n); _lit(n, p + Vector3.UP * .5)
		var sh := MeshInstance3D.new(); sh.mesh = pm; sh.position.y = -.395; n.add_child(sh)
		var sb := StaticBody3D.new(); sb.set_meta("surf", "crate"); sb.set_meta("crate", crates.size()); var cs := CollisionShape3D.new(); var bs := BoxShape3D.new(); bs.size = Vector3.ONE * .82 * 1.05; cs.shape = bs; sb.add_child(cs); sb.position = p; sb.rotation.y = p.x; add_child(sb)
		crates.append({node = n, body = sb, broken = false, pos = p})

func smash(i: int, v: Vector3) -> bool:
	var c := crates[i]
	if c.broken: return false
	c.broken = true; c.node.visible = false; remove_child(c.body); Sfx.play("crate"); var sz: Vector3 = c.get("size", Vector3.ONE)
	for k in (14 if not c.has("size") else 26):
		var s := MeshInstance3D.new(); var b := BoxMesh.new(); b.size = Vector3(randf_range(.2, .8), .025, randf_range(.05, .14)); b.material = item_mat.Wood; s.mesh = b; add_child(s); _lit(s, c.pos + Vector3.UP * .4); s.position = c.pos + Vector3(randf() - .5, randf() - .3, randf() - .5) * .6 * sz
		var vel := v * .5 + Vector3(randf() - .5, randf() * .8 + .3, randf() - .5) * 5.0; var end: Vector3 = s.position + Vector3(vel.x, 0, vel.z) * .8; end.y = c.pos.y - c.get("foot", .39); var tw := create_tween(); tw.set_parallel()
		tw.tween_property(s, "position:x", end.x, .8); tw.tween_property(s, "position:z", end.z, .8); tw.tween_property(s, "position:y", s.position.y + vel.y * .15, .22).set_ease(Tween.EASE_OUT); tw.tween_property(s, "position:y", end.y, .45).set_delay(.22).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
		tw.tween_property(s, "rotation", Vector3(TAU * randi_range(-1, 1), randf() * 9, 0), .67); tw.chain().tween_interval(2.0); tw.chain().tween_property(s, "scale", Vector3.ZERO, .3); tw.chain().tween_callback(s.queue_free)
	return true

## Morsche Bretterwand vor dem Geheimraum
func _boards() -> void:
	for b: Dictionary in data.boards:
		var n := Node3D.new(); var foot := Vector3(b.p[0], b.p[1], b.p[2]); n.position = foot; add_child(n); var rng := RandomNumberGenerator.new(); rng.seed = 7; var cnt := int(b.w / .3)
		for i in cnt + 3:
			var m := MeshInstance3D.new(); var bx := BoxMesh.new(); m.mesh = bx; bx.material = item_mat.Wood
			if i < cnt: bx.size = Vector3(.27, b.h - rng.randf() * .25, .035); m.position = Vector3(-b.w / 2 + .15 + i * .3, bx.size.y / 2, 0); m.rotation.z = rng.randf_range(-.03, .03)
			else: bx.size = Vector3(b.w, .2, .05); m.position = Vector3(0, [.5, 1.3, 2.1][i - cnt], .05); m.rotation.z = [.05, -.12, .03][i - cnt]
			n.add_child(m); _lit(m, foot + Vector3(0, 1.2, 1.2))
		var sb := StaticBody3D.new(); sb.set_meta("surf", "crate"); sb.set_meta("crate", crates.size()); var cs := CollisionShape3D.new(); var bs := BoxShape3D.new(); bs.size = Vector3(b.w, b.h, .24); cs.shape = bs; sb.add_child(cs); sb.position = foot + Vector3.UP * b.h * .5; add_child(sb)
		crates.append({node = n, body = sb, broken = false, pos = foot + Vector3.UP * 1.2, size = Vector3(b.w, 3.2, 1) * 1.4, foot = 1.18, wall = true})

# ---------- Turbolüfter: schleudern den Skater auf eine andere Ebene
var vents: Array[Dictionary] = []
func _vents() -> void:
	for v: Dictionary in data.vents:
		var n := Node3D.new(); var p := Vector3(v.p[0], v.p[1], v.p[2]); n.position = p; add_child(n)
		var ring := MeshInstance3D.new(); var tm := TorusMesh.new(); tm.inner_radius = .78; tm.outer_radius = .92; tm.rings = 32; tm.ring_segments = 8; tm.material = _imat("paint", Color(1.3, 1.0, .35), .5, .1); ring.mesh = tm; ring.scale.y = .5; ring.position.y = .02
		var base := MeshInstance3D.new(); var cm := CylinderMesh.new(); cm.top_radius = .80; cm.bottom_radius = .80; cm.height = .02; cm.radial_segments = 32; cm.material = _imat("", Color(.02, .02, .022), .9, 0.0); base.mesh = cm; base.position.y = .006
		var fan := Node3D.new(); fan.position.y = .022
		for i in 6: var bl := MeshInstance3D.new(); var bm := BoxMesh.new(); bm.size = Vector3(.70, .010, .20); bm.material = _imat("steel", Color(1, 1, 1), .4, .7); bl.mesh = bm; bl.rotation.y = TAU * i / 6; bl.position = Vector3(cos(TAU * i / 6), 0, -sin(TAU * i / 6)) * .38; bl.rotation.x = .25; fan.add_child(bl); _lit(bl, p + Vector3.UP * .6)
		var hal := MeshInstance3D.new(); hal.mesh = Fx.halo_mesh(); hal.scale = Vector3.ONE * 2.6; hal.position.y = .5; n.add_child(hal); hal.set_instance_shader_parameter("col", Color(.35, .75, 1.0, .20))
		for c: Node3D in [ring, base, fan]: n.add_child(c)
		_lit(ring, p + Vector3.UP * .6, Color(1, .7, .2, .35)); _lit(base, p + Vector3.UP * .6)
		var st := CPUParticles3D.new(); st.amount = 16; st.lifetime = 1.3; var q := QuadMesh.new(); q.size = Vector2(.9, .9); var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.vertex_color_use_as_albedo = true; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; sm.albedo_texture = Fx.soft_tex(); q.material = sm; st.mesh = q; st.direction = Vector3.UP; st.spread = 6; st.initial_velocity_min = 2.2; st.initial_velocity_max = 3.6; st.gravity = Vector3.ZERO; st.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE; st.emission_sphere_radius = .45; st.angle_max = 360
		var cv := Curve.new(); cv.add_point(Vector2(0, .5)); cv.add_point(Vector2(1, 1.4)); st.scale_amount_curve = cv; var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .25, 1.0]); var lum := clampf(amb6(p + Vector3.UP)[2].dot(Vector3(.3, .5, .2)) * 1.1, .08, 1.0); var sc := Color(.8, .88, .95) * lum; g.colors = PackedColorArray([Color(sc, 0), Color(sc, .16), Color(sc, 0)]); st.color_ramp = g; n.add_child(st)
		vents.append({pos = p, to = Vector3(v.to[0], v.to[1], v.to[2]), top = float(v.top), v = float(v.v), name = v.name, node = n, fan = fan, steam = st, cool = 0.0})

func _imat(tex: String, tint: Color, rough: float, metal: float) -> ShaderMaterial:
	var m := ShaderMaterial.new(); m.shader = load("res://shaders/item.gdshader"); m.set_shader_parameter("tint", tint); m.set_shader_parameter("rough", rough); m.set_shader_parameter("metal", metal)
	if tex != "": m.set_shader_parameter("albedo_tex", load("res://assets/tex/%s_c.jpg" % tex))
	return m

# ---------- Lastenaufzug: hält auf Keller, Halle, Galerie und Dach
var stops: Array = []
var lift_body: AnimatableBody3D
var lift_parts: Array[MeshInstance3D] = []
var lift_y := 0.0
var lift_i := 1
var lift_dir := 1
var lift_t := 0.0
var lift_busy := false
var lift_rider := false
var lift_call := 0.0
var lift_lit := 99.0
signal lift_msg(text: String)
func _lift() -> void:
	var d: Dictionary = data.lift; stops = d.stops; lift_y = stops[1]; lift_body = AnimatableBody3D.new(); lift_body.sync_to_physics = false; lift_body.set_meta("surf", "metal"); var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(d.w, .2, d.d); cs.shape = bx; cs.position.y = -.1; lift_body.add_child(cs); add_child(lift_body)
	var add := func(size: Vector3, p: Vector3, m: Material) -> void: var mi := MeshInstance3D.new(); var b := BoxMesh.new(); b.size = size; b.material = m; mi.mesh = b; mi.position = p; lift_body.add_child(mi); lift_parts.append(mi)
	var tread := _imat("tread", Color(1.1, 1.05, 1.0), .5, .4); tread.set_shader_parameter("uvs", Vector2(3, 3)); var yel := _imat("paint", Color(1.25, .95, .3), .5, .1); var gir := _imat("girder", Color.WHITE, .6, .2); var w: float = d.w; var l: float = d.d
	add.call(Vector3(w, .16, l), Vector3(0, -.08, 0), tread)
	for sx: float in [-1, 1]: add.call(Vector3(.10, .17, l), Vector3(sx * (w / 2 - .05), -.082, 0), yel)
	for sz: float in [-1, 1]: add.call(Vector3(w, .17, .10), Vector3(0, -.081, sz * (l / 2 - .05)), yel)
	for sx: float in [-1, 1]:
		for sz: float in [-1, 1]: add.call(Vector3(.09, 2.7, .09), Vector3(sx * (w / 2 - .06), 1.35, sz * (l / 2 - .06)), gir)
		add.call(Vector3(.09, .09, l), Vector3(sx * (w / 2 - .06), 2.7, 0), gir); add.call(Vector3(.05, .05, l), Vector3(sx * (w / 2 - .06), 1.0, 0), yel)
	add.call(Vector3(w, .12, .12), Vector3(0, 2.72, 0), yel); add.call(Vector3(.03, 14, .03), Vector3(-.12, 9.7, 0), gir); add.call(Vector3(.03, 14, .03), Vector3(.12, 9.7, 0), gir)
	_lift_pose()

func _lift_pose() -> void:
	lift_body.position = Vector3(data.lift.x, lift_y, data.lift.z)
	if absf(lift_y - lift_lit) > .4:
		lift_lit = lift_y
		for m in lift_parts: _lit(m, lift_body.position + Vector3(0, 1.0 if lift_y < 8 else 1.8, 0))

func on_lift(p: Vector3) -> bool: return not stops.is_empty() and absf(p.x - data.lift.x) < data.lift.w * .5 and absf(p.z - data.lift.z) < data.lift.d * .5 and absf(p.y - lift_y) < .45

func _physics_process(dt: float) -> void:
	if sk == null: return
	_small_step(dt)
	if stops.is_empty(): return
	lift_rider = on_lift(sk.position) and sk.st == Skater.S.GROUND; var tgt: float = stops[lift_i]
	if lift_busy:
		var d := tgt - lift_y; var sp := clampf(absf(d) * 3.2, .5, 4.6) * clampf(lift_t * 2.5 + .1, 0, 1); lift_t += dt; lift_y += signf(d) * minf(absf(d), sp * dt); _lift_pose()
		if lift_rider: sk.position.y = lift_y
		if absf(d) < .01:
			lift_y = tgt; _lift_pose(); lift_busy = false; lift_t = 0; Sfx.play("lift_stop", -4)
			if lift_rider: lift_msg.emit(data.lift.names[lift_i])
	elif lift_rider:
		lift_t += dt
		if lift_t > (.55 if lift_call >= 0 else 1.6):
			if sk.down_hold > .2: lift_dir = -1
			if lift_i == stops.size() - 1: lift_dir = -1
			elif lift_i == 0: lift_dir = 1
			lift_i += lift_dir; lift_busy = true; lift_t = 0; lift_call = -1; Sfx.play("lift_go", -4)
	else:
		lift_t = 0; lift_dir = 1; var near := Vector2(sk.position.x - data.lift.x, sk.position.z - data.lift.z).length(); var best := lift_i
		for i in stops.size():
			if absf(sk.position.y - stops[i]) < absf(sk.position.y - stops[best]): best = i
		lift_call = maxf(lift_call, 0.0)
		if best != lift_i and near < 26 and absf(sk.position.y - stops[best]) < 1.6 and sk.st == Skater.S.GROUND:
			lift_call += dt
			if lift_call > .5: lift_i = best; lift_busy = true; lift_t = 0; lift_call = 0

# ---------- Sammelobjekte
const RIM := {quietsch = Color(1.0, .85, .25, .9), gstein = Color(1.0, .80, .30, .9), murmel = Color(.45, .85, 1.0, .9), fleder = Color(.75, .45, 1.0, .9), schaedel = Color(1.0, .82, .30, .9), kuerbis = Color(1.0, .55, .15, .8), kristall = Color(.35, .95, 1.0, .9), glibber = Color(1.0, .85, .30, .9), tube = Color(1.0, .60, .25, .8), kugel = Color(.45, .80, 1.0, .9), yeti = Color(1.0, .80, .30, .9), lebkuchen = Color(1.0, .55, .22, .8), rolle = Color(1.0, .78, .30, .9), mops = Color(1.0, .80, .30, .9), popcorn = Color(1.0, .35, .28, .8), ausweis = Color(1.0, .35, .30, .9), flieger = Color(1.0, .80, .30, .9), saft = Color(1.0, .30, .20, .8), flasche = Color(.35, 1.0, .55, .8), anker = Color(1.0, .80, .30, .9), fisch = Color(1.0, .55, .20, .8), vhs = Color(1.0, .30, .70, .9), ente = Color(1.0, .80, .30, .9), becher = Color(.30, .85, 1.0, .75), ticket = Color(1.0, .75, .25, .9), teddy = Color(1.0, .8, .35, .9), apfel = Color(1.0, .22, .25, .75), letter = Color(1.0, .62, .18, .85), tape = Color(1.0, .45, .20, .85), cash = Color(.35, 1.0, .42, .5), can = Color(.35, .7, 1.0, .7), wheel = Color(1.0, .78, .25, .9), clock = Color(1.0, .3, .25, .7), X2 = Color(1.0, .6, .15, .8), Turbo = Color(.25, .65, 1.0, .8), Jump = Color(.35, 1.0, .45, .8), Balance = Color(.85, .4, 1.0, .8)}
const MESH := {quietsch = "Quietscheente", gstein = "Goldbaustein", murmel = "Murmel", fleder = "Fledermaus", schaedel = "Goldschaedel", kuerbis = "Kuerbislaterne", kristall = "Kristall", glibber = "GoldGlibber", tube = "Tube", kugel = "Schneekugel", yeti = "GoldYeti", lebkuchen = "Lebkuchen", rolle = "Filmrolle", mops = "GoldMops", popcorn = "PopcornTuete", ausweis = "Pass", flieger = "Goldflieger", saft = "Saft", flasche = "Flasche", anker = "Anker", fisch = "Fisch", vhs = "VHS", ente = "Ente", becher = "Becher", ticket = "Ticket", teddy = "Teddy", apfel = "Apfel", tape = "Tape", cash = "Cash", can = "Can", wheel = "Wheel", clock = "Clock"}
const KEY := {quietsch = "ente", gstein = "stein", murmel = "murmel", fleder = "fleder", schaedel = "schaedel", kuerbis = "kuerbis", kristall = "kristalle", glibber = "glibber", tube = "tuben", kugel = "kugeln", yeti = "yetis", lebkuchen = "lebkuchen", rolle = "rollen", mops = "moepse", popcorn = "popcorn", ausweis = "paesse", flieger = "flieger", saft = "saefte", flasche = "flaschen", anker = "anker", fisch = "fische", apfel = "apples", vhs = "vhs", ente = "enten", becher = "becher"}
static func key_of(kind: String) -> String: return KEY.get(kind, kind + "s" if kind != "cash" else "cash")
func _pickups() -> void:
	for l: Array in data.letters: _pick("letter", l[1], l[0])
	for k: String in ["tape", "wheel", "can", "clock", "ticket", "teddy", "apfel", "vhs", "ente", "becher", "flasche", "anker", "fisch", "ausweis", "flieger", "saft", "rolle", "mops", "popcorn", "kugel", "yeti", "lebkuchen", "kristall", "glibber", "tube", "fleder", "schaedel", "kuerbis", "quietsch", "gstein", "murmel"]:
		var i := 0
		for p: Array in data.get(KEY.get(k, k + "s"), []): _pick(k, p, str(i)); i += 1
	var n := 0
	for c: Array in data.cash: _pick("cash", c, str(n)); n += 1
	for q: Array in data.tokens: _pick(q[0], q[1], "")

func _pick(kind: String, p: Array, id: String) -> void:
	var n := Node3D.new(); add_child(n); var pos := Vector3(p[0], p[1], p[2]); n.position = pos; var t := MeshInstance3D.new(); t.mesh = item_mesh["Letter_" + id if kind == "letter" else MESH.get(kind, "Token_" + kind)]; n.add_child(t); _lit(t, pos, RIM[kind])
	if kind == "tape": t.scale = Vector3.ONE * 1.25
	elif kind in ["vhs", "ente", "becher", "flasche", "anker", "fisch", "ausweis", "flieger", "saft", "rolle", "mops", "popcorn", "kugel", "yeti", "lebkuchen", "kristall", "glibber", "tube", "fleder", "schaedel", "kuerbis", "quietsch", "gstein", "murmel"]: t.scale = Vector3.ONE * 1.2
	elif kind in ["can", "clock", "wheel", "ticket", "teddy", "apfel"]: t.scale = Vector3.ONE * (1.45 if kind != "ticket" else 1.7)
	var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * (2.5 if kind not in ["cash", "can"] else 1.25); var c: Color = RIM[kind]; c.a = .22 if kind != "cash" else .15; n.add_child(h); h.set_instance_shader_parameter("col", c)
	pickups.append({kind = kind, letter = id, pos = pos, node = n, mesh = t, halo = h, taken = false, k = 0.0, back = 0.0, near = true})

# ---------- Staubige Lichtbahnen
func _rays() -> void:
	var sun := Vector3(-.284, .703, .652).normalized(); var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for bay in 8:
		for k in 5:
			var x0 := -32.0 + bay * 8 + 1.0 + k * 1.5; var a := Vector3(x0, 13 - 5 * 4.3 / 19, 4.3); var b := Vector3(x0, 13 - 5 * 10.4 / 19, 10.4); var c := b - sun * (b.y / sun.y); var d := a - sun * (a.y / sun.y)
			var v := [a, b, c, d]; var uv := [Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 1)]
			for i: int in [0, 1, 2, 0, 2, 3]: st.set_uv(uv[i]); st.add_vertex(v[i])
	var mi := MeshInstance3D.new(); mi.mesh = st.commit(); var m := ShaderMaterial.new(); m.shader = load("res://shaders/ray.gdshader"); m.set_shader_parameter("grime_tex", grime); mi.material_override = m; mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.sorting_offset = 5; add_child(mi)

# ---------- Verschmutzte Scheiben in Fenstern und Oberlichtern
func _glass() -> void:
	var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var q := func(a: Vector3, b: Vector3, c: Vector3, d: Vector3) -> void:
		for v: Vector3 in [a, b, c, a, c, d]: st.add_vertex(v)
	for i in 8:
		var x := -32.0 + i * 8
		for z: float in [-19.25, 19.25]: q.call(Vector3(x + 1.4, 3.4, z), Vector3(x + 6.6, 3.4, z), Vector3(x + 6.6, 7, z), Vector3(x + 1.4, 7, z))
		for s: float in [-1, 1]:
			if s > 0 and i == 5:   # offene Dachluke über dem Dachboden
				var rq := func(x0: float, x1: float, z0: float, z1: float) -> void: q.call(Vector3(x0, 13.06 - 5 * z0 / 19, z0), Vector3(x1, 13.06 - 5 * z0 / 19, z0), Vector3(x1, 13.06 - 5 * z1 / 19, z1), Vector3(x0, 13.06 - 5 * z1 / 19, z1))
				rq.call(8.0, 14.0, 4.2, 10.5); rq.call(14.0, 16.0, 8.4, 10.5); continue
			if s > 0 and i == 6:
				var rq := func(x0: float, x1: float, z0: float, z1: float) -> void: q.call(Vector3(x0, 13.06 - 5 * z0 / 19, z0), Vector3(x1, 13.06 - 5 * z0 / 19, z0), Vector3(x1, 13.06 - 5 * z1 / 19, z1), Vector3(x0, 13.06 - 5 * z1 / 19, z1))
				rq.call(17.0, 24.0, 4.2, 10.5); rq.call(16.0, 17.0, 8.4, 10.5); continue
			q.call(Vector3(x, 13 - 5 * 4.2 / 19 + .06, 4.2 * s), Vector3(x + 8, 13 - 5 * 4.2 / 19 + .06, 4.2 * s), Vector3(x + 8, 13 - 5 * 10.5 / 19 + .06, 10.5 * s), Vector3(x, 13 - 5 * 10.5 / 19 + .06, 10.5 * s))
	q.call(Vector3(-32.25, 6, -4), Vector3(-32.25, 6, 4), Vector3(-32.25, 10, 4), Vector3(-32.25, 10, -4)); q.call(Vector3(32.25, 6, -4), Vector3(32.25, 6, 4), Vector3(32.25, 8.2, 4), Vector3(32.25, 8.2, -4)); q.call(Vector3(32.25, 8.2, 1), Vector3(32.25, 8.2, 4), Vector3(32.25, 11.2, 4), Vector3(32.25, 11.2, 1)); q.call(Vector3(32.25, 8.2, -4), Vector3(32.25, 8.2, -3), Vector3(32.25, 11.2, -3), Vector3(32.25, 11.2, -4))
	var mi := MeshInstance3D.new(); mi.mesh = st.commit(); var m := ShaderMaterial.new(); m.shader = load("res://shaders/glass.gdshader"); m.set_shader_parameter("grime_tex", grime); mi.material_override = m; mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.sorting_offset = -5; add_child(mi)
