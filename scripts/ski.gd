class_name Ski
extends SkiWelt
## Level 7: Skigebiet „Frostnase“ – Torlauf, Superpipe, Big Air, Skiflugschanze, Weihnachtsdorf und Eishöhle, gefahren auf dem Snowboard.
## Selbst fahren: Zweierbob, Sessellift, Schneemobil, Pistenraupe. Sechs Zünder lösen Lawine, Feuerwerk, Yeti und mehr aus.

const SLALOM_GOAL := 16.0
const BOB_GOAL := 20.0
const RACE_GOAL := 26.0
const JUMP_GOAL := 36.0

func title() -> String: return "Frostnase"
func over_word() -> String: return "PISTENSCHLUSS"
func subtitle() -> String: return "Das Skigebiet: Snowboard, Superpipe, Bobbahn, Lawine und ein schlafender Yeti"
func word() -> String: return "WINTER"
func floors() -> Dictionary: return {hoehle = "EISHÖHLE", dorf = "WEIHNACHTSDORF", piste = "FUNPARK", alm = "NASENALM", gletscher = "GLETSCHER", gipfel = "GIPFEL"}
func short_floors() -> Array: return ["Höhle", "Dorf", "Funpark", "Alm", "Gletscher", "Gipfel"]
func album() -> Array: return [["kugel", "Schneekugeln"], ["yeti", "Goldyetis"], ["lebkuchen", "Lebkuchen"], ["cash", "Geldbündel"], ["secret", "Geheimorte"], ["gap", "Gaps"]]
func tracks() -> Array: return [["Pulverschnee", "ski_1"], ["Nordlicht", "ski_2"], ["Lawinchen", "ski_3"], ["Hüttengaudi", "ski_4"]]
func audio_dir() -> String: return P + "audio/"
func goals() -> Array[Dictionary]:
	return [{id = "s1", text = "Highscore: 50.000 Punkte", sc = 50000}, {id = "s2", text = "Pro-Score: 200.000 Punkte", sc = 200000}, {id = "s3", text = "Sick Score: 500.000 Punkte", sc = 500000},
		{id = "letters", text = "W-I-N-T-E-R: ein Buchstabe je Ebene"}, {id = "floors", text = "Alle 6 Ebenen in einem Run"}, {id = "combo", text = "Lande eine 20.000er-Combo"}, {id = "combo2", text = "Lande eine 75.000er-Combo"},
		{id = "slalom", text = "Torlauf: vom Gipfel ins Dorf unter %d s" % int(SLALOM_GOAL)}, {id = "flug", text = "Skiflug: %d m weit" % int(JUMP_GOAL)}, {id = "bob", text = "Bobbahn unter %d s" % int(BOB_GOAL)}, {id = "rennen", text = "Schneemobil: Bergrennen unter %d s" % int(RACE_GOAL)},
		{id = "lawine", text = "Entkomme der Lawine bis ins Dorf"}, {id = "raupe", text = "Pistenraupe: 12 Schneemänner platt walzen"}, {id = "kugeln", text = "Finde alle 8 Schneekugeln", kind = "kugel"}, {id = "yetis", text = "Finde alle 6 Goldyetis", kind = "yeti"},
		{id = "lebkuchen", text = "Finde alle 18 Lebkuchen", kind = "lebkuchen"}, {id = "secrets", text = "Entdecke alle 10 Geheimorte", kind = "secret"}, {id = "gaps", text = "Schaffe alle 28 Gaps", kind = "gap"}]
func gap_goals() -> Dictionary: return {}
func sun_dir() -> Vector3: return Vector3(-.62, .55, .56).normalized()

func env_setup(e: Environment) -> void:
	var g := func(k: String, v: Variant) -> void: RenderingServer.global_shader_parameter_set(k, v)
	g.call("world", 6.0); g.call("sun_dir", sun_dir()); g.call("sun_col", SUNC); g.call("gate_glow", 0.0)
	for k: Array in [["hall", "berg"], ["yard", "tal"], ["cellar", "hoehle"], ["roof", "gipfel"]]: g.call("pano_" + k[0], load(P + "pano_%s.png" % k[1]))
	var m: ShaderMaterial = e.sky.sky_material; var s := sun_dir(); m.set_shader_parameter("pano", load(P + "sky.jpg")); m.set_shader_parameter("yaw", float(data.sun_u) - (atan2(s.z, s.x) / TAU + .5)); m.set_shader_parameter("gain", 1.0); m.set_shader_parameter("lift", 0.0); e.fog_light_energy = .32; e.fog_light_color = Color(.30, .44, .72)

func floor_of(p: Vector3) -> String:
	if in_eis(p): return "hoehle"
	if p.z < -134.0: return "gipfel"
	if p.z < -88.0: return "gletscher"
	if p.z < -61.0: return "alm"
	return "piste" if p.z < 9.0 else "dorf"
func counts_as_floor(_f: String) -> bool: return true
func floor_count() -> int: return 6
var tipp := {}
func floor_entered(g: Node, f: String) -> void:
	var t: String = {dorf = "Tipp: Der Sessellift nimmt dich mit nach oben", hoehle = "Tipp: Leise! Hinten links schläft jemand", alm = "Tipp: Der Schneehang führt aufs Almdach", gletscher = "Tipp: In der blauen Spalte beginnt der Eistunnel", piste = "Tipp: Rechts die Superpipe, links die Waldabfahrt"}.get(f, "")
	if t != "" and ride == "" and not tipp.has(f): tipp[f] = 1; g.hud.msg(t, Color(1, .9, .6))
func floor_stay(_g: Node, _f: String) -> void: pass
func eye(cp: Vector3) -> Array: var k := outside(cp); return [lerpf(1.45, 1.50, k), lerpf(.006, .0011, k), 0.0]
func ambience(cp: Vector3) -> Dictionary:
	var c := 1.0 if in_eis(cp) else 0.0; var h := smoothstep(12.0, 34.0, cp.y) * (1.0 - c); return {amb_hoehle = c * .9, amb_berg = clampf(h + .25, 0, 1) * (1.0 - c) * .75, amb_dorf = (1.0 - c) * (1.0 - h) * .8}
func title_cam(t: float) -> Array: var a := t * .045 + .4; return [Vector3(sin(a) * 40, 17.0 + cos(a * .5) * 3.0, 28 + cos(a) * 30), Vector3(sin(a + 2.8) * 16, 8.0, -26 + cos(a + 2.4) * 30)]
func bounds(_p: Vector3) -> Array: return [Vector2(-69.3, -157.3), Vector2(69.3, 63.3)]
func lost(p: Vector3) -> bool: return not (sk and sk.st == Skater.S.RIDE) and (p.y < -16.0 or p.y > 190.0)
func guides() -> Array: return []
func halfpipes() -> Array: return []
func wood_lips() -> Array: return []
func warm_pos() -> Vector3: return Vector3(17, 55.4, -139)

func _ready() -> void:
	load_data(P); process_physics_priority = -5
	for n: String in ["level", "props"]: var s: Node3D = (load(P + n + ".glb") as PackedScene).instantiate(); s.name = {level = "Geometry", props = "Props"}[n]; add_child(s)
	add_small(); _materials(); _collision(); _borders(); _rails(); _horizon(); track = Track.new(); track.setup(data.track); _bob_rail(); _items("res://assets/items.glb"); _items(P + "rides.glb"); _crates(); _pickups(); _vents(); _cannons(); _lift(); lift_parts[-1].visible = false; lift_parts[-2].visible = false
	_lights(); _snowfall(); _powder(); _bob(); _lift_chairs(); _mobil(); _raupe(); _men(); _slalom(); _fuses(); _yeti(); _ice(); _tree(); _icicles(); _avalanche(); _rockets(); _extras()
	for n: MeshInstance3D in _meshes(self): n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func open_gate() -> bool: return false
func reset_extra() -> void:
	lift_i = 1; lift_y = stops[1]; lift_t = 0.0; lift_dir = 1; lift_busy = false; _lift_pose(); ride = ""; _bob_home(0); chair = -1; _car_home(mb); _car_home(rp); _race_end(""); _slalom_end(""); platt = 0; tipp.clear(); spur_p.clear(); tree_t = 0.0; jump_t = -1.0
	for q in men: _man_up(q)
	for z in fuse: z.t = 0.0; z.on = false; z.wait = 0.0
	_ice_home(); _icicles_home(); _avalanche_home(); yeti.t = 0.0

func _bob_rail() -> void:
	for r in rails:
		if r.name == "Bobschiene": r.set_meta("bob", true)
func _cannons() -> void:   # Lüfter durch Schneekanonen bzw. Geysir ersetzen
	for i in vents.size():
		var v := vents[i]; var gey: bool = String(v.name) == "Geysir"
		for c in v.node.get_children():
			if c != v.steam and not (c is MeshInstance3D and (c as MeshInstance3D).mesh == Fx.halo_mesh()): (c as Node3D).visible = false
		v.steam.amount = 34; v.steam.initial_velocity_min = 5.0; v.steam.initial_velocity_max = 8.0; v.far = true
		if gey: continue
		var n := _part("Schneekanone", v.pos + Vector3.UP * 1.4); var d: Vector3 = v.to - v.pos; d.y = 0; d = d.normalized(); n.basis = Basis(d.cross(Vector3.UP), Vector3.UP, -d); n.position = v.pos + d.cross(Vector3.UP) * 1.35; _suns(n, n.position + Vector3.UP * 2.0); v.steam.position = d.cross(Vector3.UP) * 1.35 + Vector3.UP * 1.9 + d * .5; v.steam.direction = (d + Vector3.UP * .9).normalized()
		var bd := StaticBody3D.new(); bd.set_meta("surf", "metal"); var cs := CollisionShape3D.new(); var cy := CylinderShape3D.new(); cy.radius = .5; cy.height = 2.2; cs.shape = cy; bd.add_child(cs); bd.position = n.position + Vector3.UP * 1.1; add_child(bd)

# ================================================================ Selbst fahren: gemeinsamer Teil
var ride := ""                 ## "", "bob", "sessel", "mobil", "raupe"
var c_cool := 0.0
var c_lit := 0.0
var horn_t := 0.0
func on_track() -> bool: return ride == "bob"
func ride_label() -> String: return {bob = "Bobfahrt", sessel = "Sesselfahrt", mobil = "Schneemobil", raupe = "Pistenraupe"}.get(ride, "Fahrt")
func ride_hint() -> String: return {bob = "BOB!  ▲ anschieben · ◀ ▶ gegen die Kurve lenken · L Hände hoch · Leertaste Absprung", sessel = "SESSELLIFT  ·  fährt bis oben · Leertaste = abspringen, wo du willst", mobil = "SCHNEEMOBIL!  ▲ Vollgas · ▼ bremsen · ◀ ▶ lenken · L Hupe · Leertaste Absprung", raupe = "PISTENRAUPE!  ▲ ▼ ◀ ▶ fahren · alles platt walzen · L Hupe · Leertaste Absprung"}.get(ride, "")
func seat() -> Transform3D:
	match ride:
		"mobil": var t: Transform3D = mb.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, .46, .50))
		"raupe": var t: Transform3D = rp.n.transform; return Transform3D(t.basis.orthonormalized(), t * Vector3(0, 2.48, .30))
		"sessel": var c := _chair_at(chairs[maxi(chair, 0)].s); return Transform3D(c.basis, c * Vector3(0, -2.70, .08))
	var f := _bob_frame(td); return Transform3D(f.basis, f * Vector3(0, -.08, .72))
func ride_speed() -> float: return {mobil = mb.v.length(), raupe = rp.v.length(), sessel = ch_v}.get(ride, tv)
func ride_pos() -> float: return td
func ride_cam() -> Vector3: return {mobil = Vector3(5.6, 2.3, 1.0), raupe = Vector3(9.4, 3.6, .8), sessel = Vector3(6.4, .9, .3)}.get(ride, Vector3(5, 2, .6))
func leave_ride() -> void:
	match ride:
		"mobil": mb.idle = 0.0; _race_end("BERGRENNEN ABGEBROCHEN")
		"raupe": rp.idle = 0.0
		"sessel": chair = -1
		"bob": t_cool = 3.0; bob_t = -1.0
	ride = ""; c_cool = 1.8
func _enter(r: String) -> void: ride = r; sk.board_ride(); c_cool = .5
func _free() -> bool: return sk != null and sk.active and c_cool <= 0 and ride == "" and sk.st in [Skater.S.GROUND, Skater.S.AIR, Skater.S.GRIND]
func hud_line() -> String:
	match ride:
		"mobil":
			if race_t < 0: return "%d km/h  ·  Bergrennen: durchs erste Tor" % int(mb.v.length() * 5.0) + ("  ·  Bestzeit %s" % _sec(race_best) if race_best > 0 else "")
			return "TOR %d/%d   %s" % [gi, gates.size(), _sec(race_t)]
		"raupe": return "SCHNEEMÄNNER PLATT  %d/12" % mini(platt, 12)
		"bob": return "%d km/h   %s%s" % [int(tv * 5.0), _sec(maxf(bob_t, 0.0)), "  ·  Bestzeit %s" % _sec(bob_best) if bob_best > 0 else ""]
		"sessel": return "HÖHE  %d m" % int(2100 + sk.position.y)
	if law.st == 1 and sk: return "LAWINE!  Abstand %d m" % int(maxf(sk.position.z - law.z, 0.0))
	if sl_t >= 0: return "TORLAUF  %d/%d   %s%s" % [sl_i, sl_g.size(), _sec(sl_t + sl_p), "   +%d s" % int(sl_p) if sl_p > 0 else ""]
	if jump_t > .25: return "WEITE  %s m" % ("%.1f" % jump_l).replace(".", ",")
	return ""

# ================================================================ Bob: Schleppstrecke, Eiskanal, Spirale um den Baum
var bobn: MeshInstance3D
var td := 0.0
var tv := 0.0
var th := 0.0                  ## Lage in der Rinne (Winkel an der Wand)
var thv := 0.0
var t_wait := 5.0
var docked := true
var t_cool := 0.0
var gone := 0.0
var hint := 0.0
var bob_t := -1.0
var bob_best := 0.0
var bob_top := 0               ## 0 = Bobbahnhof im Tal, 1 = Start am Gipfel
var shot: SubViewport
var shot_cam: Camera3D
const PROFIL := [[0.0, 0.0], [.70, .08], [1.12, .28], [1.42, .62], [1.58, 1.0]]
func _ti(k: String) -> float: return float(data.track[k]) * track.ds
func _bob() -> void:
	bobn = _part("Bob", track.at(0) + Vector3.UP); shot = SubViewport.new(); shot.size = Vector2i(520, 348); shot.render_target_update_mode = SubViewport.UPDATE_DISABLED; shot.msaa_3d = Viewport.MSAA_2X; shot.positional_shadow_atlas_size = 0; add_child(shot); shot_cam = Camera3D.new(); shot_cam.fov = 44; shot_cam.far = 900; shot_cam.cull_mask &= ~(1 << 9); shot.add_child(shot_cam); _bob_home(0)
func _dock(i: int) -> float: return _ti("dock") if i == 0 else float(data.track.lift[1]) * track.ds + 1.0
func _bob_home(i: int) -> void: bob_top = i; td = _dock(i); tv = 0.0; th = 0.0; thv = 0.0; docked = true; t_wait = 6.0; bob_t = -1.0; _bob_pose(); if bobn: _lit(bobn, bobn.position + Vector3.UP); _suns(bobn, bobn.position + Vector3.UP * 1.4)
func _in_kanal(d: float) -> bool: return d > float(data.track.kanal[0]) * track.ds + 1.0 and d < float(data.track.kanal[1]) * track.ds - 2.0
func _bob_frame(d: float) -> Transform3D:
	var f := track.frame(d); var k := _in_kanal(d); var x := clampf(sin(th) * 1.55, -1.42, 1.42); var ax := absf(x); var y := 0.0
	for i in range(1, PROFIL.size()):
		if ax <= PROFIL[i][0]: y = lerpf(PROFIL[i - 1][1], PROFIL[i][1], (ax - PROFIL[i - 1][0]) / (PROFIL[i][0] - PROFIL[i - 1][0])); break
	return Transform3D(f.basis * Basis(Vector3.BACK, th * .85), f.origin + f.basis.x * x + f.basis.y * (y - .07 if k else .045))
func _bob_pose() -> void: if bobn: bobn.transform = _bob_frame(td)
func _ahead(a: float, b: float) -> float: return fposmod(b - a, track.length)
func _drive_bob(dt: float) -> void:
	var on := ride == "bob"; var l0 := _ti_a("lift", 0); var l1 := _ti_a("lift", 1); var dr := _ti("drop"); var br := _ti("brake"); var dock := _ti("dock"); t_cool = maxf(0, t_cool - dt)
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; t_cool = 3.0; bob_t = -1.0
	if docked:
		tv = 0.0
		if on: t_wait = minf(t_wait - dt, .8)
		elif sk and sk.active:   # der Bob wartet dort, wo der Fahrer ist
			var w := 1 if sk.position.y > 40.0 else 0
			if w != bob_top and sk.position.distance_to(track.at(td)) > 70.0: _bob_home(w)
		if on and t_wait <= 0: docked = false; tv = 2.5; gone = 0.0; Sfx.play("lift_go" if bob_top == 0 else "hopp", -3)
	else:
		var f := track.frame(td); var sl := track.dir(td).y; var od := td; var up_: bool = td > l0 - 3.0 and td < l1
		if td >= dock - .1 and td <= l0 - 3.0: tv = move_toward(tv, 6.0, dt * 4.0)
		elif up_: tv = move_toward(tv, 12.5, dt * 5.0)
		elif td > l1 and td < dr: tv = clampf(tv + ((3.6 if on and sk.inp.dir.y < -.3 else -.9) - sl * 6.0) * dt, 6.0, 13.0)   # flach: anschieben
		elif td > br or td < dock: tv = move_toward(tv, minf(9.0, sqrt(2.0 * 3.0 * maxf(_ahead(td, dock), 0.0)) + .25), dt * 17.0)
		else:
			tv += (-sl * 9.4 - .07 - .0011 * tv * tv) * dt
			if _in_kanal(td): tv -= maxf(absf(th) - .30, 0.0) * 5.2 * dt
			tv = clampf(tv, 8.0, 27.0)
		if _in_kanal(td):   # Fliehkraft drückt an die Wand, Lenken hält dagegen
			var kr_ := (track.dir(td + 1.2) - track.dir(td - 1.2)) / 2.4; var a := -(kr_ * tv * tv + Vector3.UP * 9.81).dot(f.basis.x); thv += (a * .42 - 9.0 * sin(th) + (sk.inp.dir.x * 9.5 if on else -th * 6.0) - 2.1 * thv) * dt; th += thv * dt
			if absf(th) > 1.0:
				th = clampf(th, -1.0, 1.0); thv *= -.25
				if tv > 14.0 and on: tv *= .965; game.cam.shake = maxf(game.cam.shake, .35); if hint_w <= 0: hint_w = 1.2; Sfx.play("rumms", -9, 1.3); game.hud.msg("WAND! Gegenlenken", Color(1, .6, .4))
		else: th = lerpf(th, 0.0, _turn(6, dt)); thv = 0.0
		hint_w = maxf(0, hint_w - dt); var go := tv * dt * (3.5 if not on else 1.0); gone += go; td = fposmod(td + go, track.length)
		if bob_t >= 0: bob_t += dt
		if on and od < dr and td >= dr: bob_t = 0.0; Sfx.play("tor", 0, 1.3); game.hud.msg("BAHN FREI!", Color(.6, 1, .8))
		if on and od < dr + 30.0 and td >= dr + 30.0: _photo()
		if bob_t >= 0 and on and od < br and td >= br:
			var t := bob_t; bob_t = -1.0; var best := bob_best <= 0 or t < bob_best; game.hud.msg("BOB IM ZIEL  %s%s" % [_sec(t), "  BAHNREKORD" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Bobfahrt", 5000 if t < BOB_GOAL else 2000, true)
			if best: bob_best = t; game.extra.bob = t; game._save()
			if t < BOB_GOAL: game.done("bob")
		if gone > 40.0 and _ahead(od, dock) < 3.0 and (_ahead(td, dock) > 3.0 or _ahead(td, dock) < .06):
			_bob_home(0); Sfx.play("brake", -4)
			if on: ride = ""; t_cool = 4.0; sk.alight(Vector3(-21.4, .85, 24.0), Vector3(.6, 0, .8)); return
	_bob_pose(); _touch_bob(dt)
func _ti_a(k: String, i: int) -> float: return float(data.track[k][i]) * track.ds
var hint_w := 0.0
func _touch_bob(dt: float) -> void:
	hint = maxf(0, hint - dt)
	if not _free() or t_cool > 0: return
	var c := sk.position + sk.up * .5; var s := bobn.position
	if docked and hint <= 0 and c.distance_to(s) < 10.0: hint = 25.0; game.hud.msg("EINSTEIGEN: zum roten Bob rollen", Color(1, .85, .4))
	if c.distance_to(s) < (2.5 if docked else 1.6) and (docked or tv < 13.0): _enter("bob"); Sfx.play("clean"); return
	if not docked and c.distance_to(s) < 1.2: sk.vel = track.dir(td) * tv * .7 + Vector3.UP * 4.0; sk.bail("hinten"); t_cool = 1.5; game.hud.msg("VOM BOB ERWISCHT!", Color(1, .4, .3))
func _photo() -> void:
	var f := track.frame(td + 3.0); shot_cam.look_at_from_position(f * Vector3(1.9, 1.9, -4.4), f * Vector3(0, .7, .3), Vector3.UP); shot_cam.environment = null; shot.render_target_update_mode = SubViewport.UPDATE_ONCE; Sfx.play("shutter", 0); game.hud.photo(shot.get_texture())

# ================================================================ Sessellift: Endlosseil mit 20 Sesseln
var chairs: Array[Dictionary] = []
var chair := -1
var ch_v := 3.2
var seil_l := 0.0
var steil: PackedVector3Array
func _lift_chairs() -> void:
	var q: Dictionary = data.sessel; seil_l = 2.0 * absf(q.z[0] - q.z[1]) + PI * 2.8; var n := 20
	for i in n: var m := _part("Sessel", Vector3(28, 6, 0)); chairs.append({n = m, s = seil_l * i / n, sw = 0.0, sv = 0.0})
	for x: float in q.x:   # Seil als dünnes Band
		var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var z: float = q.z[0]; var a := Vector3(x, _seil_y(z), z)
		while z > q.z[1]:
			z = maxf(z - 2.0, q.z[1]); var b := Vector3(x, _seil_y(z), z)
			for w: Array in [[Vector3(.022, 0, 0), Vector3(-.022, 0, 0)], [Vector3(0, .022, 0), Vector3(0, -.022, 0)]]:
				for p: Vector3 in [a + w[0], b + w[0], b + w[1], a + w[0], b + w[1], a + w[1]]: st.add_vertex(p)
			a = b
		var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.albedo_color = Color(.05, .06, .08); sm.cull_mode = BaseMaterial3D.CULL_DISABLED; var mi := MeshInstance3D.new(); mi.mesh = st.commit(); mi.material_override = sm; add_child(mi)
func _seil_y(z: float) -> float:
	var s: Array = data.sessel.seil
	for i in s.size() - 1:
		if z <= s[i][0] and z >= s[i + 1][0]: var t: float = (z - s[i][0]) / (s[i + 1][0] - s[i][0]); return lerpf(s[i][1], s[i + 1][1], t) - 4.0 * t * (1.0 - t) * absf(s[i + 1][0] - s[i][0]) * .022
	return s[0][1] if z > s[0][0] else s[-1][1]
func _chair_at(s: float) -> Transform3D:
	var q: Dictionary = data.sessel; var L: float = absf(q.z[0] - q.z[1]); var r := 1.4; s = fposmod(s, seil_l); var p: Vector3; var d: Vector3
	if s < L: p = Vector3(q.x[0], 0, q.z[0] - s); d = Vector3.FORWARD
	elif s < L + PI * r: var a := (s - L) / r; p = Vector3(28.0 - cos(a) * r, 0, q.z[1] - sin(a) * r); d = Vector3(sin(a), 0, -cos(a))
	elif s < 2.0 * L + PI * r: p = Vector3(q.x[1], 0, q.z[1] + (s - L - PI * r)); d = Vector3.BACK
	else: var a := (s - 2.0 * L - PI * r) / r; p = Vector3(28.0 + cos(a) * r, 0, q.z[0] + sin(a) * r); d = Vector3(-sin(a), 0, cos(a))
	p.y = _seil_y(clampf(p.z, q.z[1], q.z[0])); return Transform3D(Basis(d.cross(Vector3.UP), Vector3.UP, -d), p)
func _drive_lift(dt: float) -> void:
	var on := ride == "sessel"; var q: Dictionary = data.sessel; var L: float = absf(q.z[0] - q.z[1])
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; chair = -1; c_cool = 1.8
	var near := sk != null and not on and (sk.position.distance_to(Vector3(26.6, 1, 11)) < 9.0 or sk.position.distance_to(Vector3(29.4, 54, -143)) < 7.0); ch_v = move_toward(ch_v, 9.5 if on else (1.9 if near else 3.4), dt * (3.0 if on else 5.0)); var cp: Vector3 = game.cam.global_position if game else Vector3.ZERO
	for i in chairs.size():
		var c := chairs[i]; c.s = fposmod(c.s + ch_v * dt, seil_l); var t: Transform3D = _chair_at(c.s); var vis: bool = cp.distance_squared_to(t.origin) < 14000.0; c.n.visible = vis
		if vis: c.sv += (-c.sw * 9.0 - c.sv * .9 + sin(Time.get_ticks_msec() * .0011 + i * 1.7) * .25) * dt; c.sw += c.sv * dt; c.n.transform = Transform3D(t.basis * Basis(Vector3.BACK, c.sw * .5) * Basis(Vector3.RIGHT, c.sw * .4), t.origin)
	if on:
		var s: float = chairs[chair].s
		if s > L - 3.4 and s < L + 1.0: chair = -1; ride = ""; c_cool = 3.0; sk.alight(Vector3(23.6, GIPY, -143.4), Vector3(-.75, 0, .66)); game.hud.msg("GIPFEL!  2.154 m", Color(.7, .9, 1)); return
		if s > 2.0 * L + PI * 1.4 - 3.0: chair = -1; ride = ""; c_cool = 3.0; sk.alight(Vector3(31.2, 0, 21.8), Vector3(.2, 0, 1)); return
	elif _free():
		for i in chairs.size():
			var c := chairs[i]; var s: float = c.s; var hoch: bool = s > 1.0 and s < L * .5; var runter: bool = s > L + PI * 1.4 + 1.5 and s < L * 1.5
			if not (hoch or runter): continue
			var p := _chair_at(s) * Vector3(0, -2.45, .1)
			if sk.position.distance_to(p + Vector3.DOWN * .3) < 1.55: chair = i; c.sv = 1.2; _enter("sessel"); Sfx.play("lift_go", -6); game.hud.msg("PLATZ GENOMMEN – ab nach %s" % ("oben" if hoch else "unten"), Color(.7, .9, 1)); break
const GIPY := 53.5

# ================================================================ Schneemobil und Pistenraupe
var mb := {}
var rp := {}
var skier: Array[MeshInstance3D] = []
func _mobil() -> void:
	var q: Array = data.mobil; mb = {id = "mobil", n = _part("Schneemobil", Vector3(q[0], 1, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3]), cruise = 13.0, top = 21.5, acc = 12.0, turn = 2.35, grip = 3.0, len = 1.45, wid = .52, crush = false}
	for i in 2: var s := _part("Mobilski", Vector3(q[0], 1, q[2]), mb.n); s.position = Vector3([-.46, .46][i], 0, -.92); skier.append(s)
	_car_home(mb); _gates()
func _raupe() -> void:
	var q: Array = data.raupe; rp = {id = "raupe", n = _part("Pistenraupe", Vector3(q[0], 1.4, q[2])), home = Vector3(q[0], q[1], q[2]), ha = deg_to_rad(q[3]), cruise = 7.0, top = 10.0, acc = 7.0, turn = 1.45, grip = 9.0, len = 2.7, wid = 1.75, crush = true}; _car_home(rp)
func _car_home(c: Dictionary) -> void: c.p = c.home; c.a = c.ha; c.v = Vector3.ZERO; c.w = 0.0; c.vy = 0.0; c.vs = 0.0; c.up = Vector3.UP; c.idle = 0.0; c.air = false; c.nick = 0.0; c.from = Vector3.ZERO; c.t0 = 0.0; c.lean = 0.0; _car_pose(c); _car_lit(c)
func _car_lit(c: Dictionary) -> void:
	_lit(c.n, c.p + Vector3.UP * 1.2); _suns(c.n, c.p + Vector3.UP * (1.4 if c.id == "mobil" else 3.0))
	if c.id == "mobil": for s in skier: _lit(s, c.p + Vector3.UP); _suns(s, c.p + Vector3.UP)
func _car_pose(c: Dictionary) -> void:
	var f := _face(c.a); var u: Vector3 = c.up; f = (f - u * f.dot(u)).normalized(); c.n.transform = Transform3D(Basis(f.cross(u), u, -f) * Basis(Vector3.RIGHT, c.nick) * Basis(Vector3.BACK, c.lean), c.p)
	if c.id == "mobil": for s in skier: s.rotation = Vector3(0, -c.w * .22, 0)
func _ground_at(p: Vector3) -> Dictionary: return _cray(p + Vector3.UP * 1.5, p + Vector3.DOWN * 1.4)
func _drive_car(c: Dictionary, dt: float) -> void:
	var on: bool = ride == c.id
	if on and (sk == null or sk.st != Skater.S.RIDE): ride = ""; on = false; c_cool = 1.8; c.idle = 0.0; _race_end("")
	if on:
		if sk.inp.grab_held and horn_t <= 0: Sfx.play("hupe" if c.id == "mobil" else "horn", -5, randf_range(.97, 1.05) * (1.25 if c.id == "mobil" else 1.0)); horn_t = .8
	else:
		c.idle += dt
		if c.idle > 16.0 and c.p.distance_squared_to(c.home) > 6.0 and (sk == null or sk.position.distance_to(c.p) > 22.0): _car_home(c)
		if _free() and c.v.length() < 6.0 and sk.st != Skater.S.GRIND:
			var l: Vector3 = c.n.transform.affine_inverse() * sk.position; var hh: float = 1.6 if c.id == "mobil" else 3.4
			if absf(l.x) < c.wid + .55 and absf(l.z) < c.len + .35 and l.y > -.9 and l.y < hh: _enter(c.id); c.v = _face(c.a) * maxf(sk.vel.dot(_face(c.a)), 1.0); Sfx.play("anlasser", -3, 1.2 if c.id == "mobil" else .8)
	if not on and c.v.length() < .02 and not c.air and c.idle > 2.0: return
	var f := _face(c.a); var fw: float = c.v.dot(f); var turn: float = sk.inp.dir.x if on else 0.0; var back: bool = on and sk.inp.dir.y > .3; var gas: bool = on and (sk.inp.dir.y < -.3 or sk.has("Turbo")); var tgt: float = 0.0 if not on else (-4.5 if back else (c.top if gas else c.cruise)); var g := _ground_at(c.p); var py: float = c.p.y
	if not c.air:
		c.w = lerpf(c.w, turn * (c.turn - clampf(absf(fw) / c.top, 0, 1) * .7), _turn(8, dt)); c.a -= c.w * dt * clampf(absf(fw) / 3.6, 0 if c.id == "mobil" else .7, 1) * (1.0 if fw > -.2 else -1.0); f = _face(c.a); fw = c.v.dot(f); c.v += f * clampf(tgt - fw, -(20.0 if back or not on else 7.0) * dt, (c.acc if gas else c.acc * .75) * dt); var lat: Vector3 = c.v - f * c.v.dot(f); c.v -= lat * _turn(c.grip, dt)
		if g and g.normal.y < .98: c.v += Vector3(g.normal.x, 0, g.normal.z) * (4.0 if on else 0.0) * dt
	elif on: c.a -= turn * 1.0 * dt
	c.lean = lerpf(c.lean, -turn * clampf(absf(fw) / 16.0, 0, 1) * (.22 if c.id == "mobil" else .03), _turn(6, dt))
	var p: Vector3 = c.p + c.v * dt; var s := f.cross(Vector3.UP); var u: Vector3 = c.up; var fs := (f - u * f.dot(u)).normalized()
	for q: Vector2 in [Vector2(0, 1), Vector2(.9, 1), Vector2(-.9, 1), Vector2(1, .1), Vector2(-1, .1), Vector2(0, -1)]:
		var d: Vector3 = s * q.x * c.wid + fs * q.y * c.len; var mid := p + u * .85; var h := _cray(mid + fs * signf(q.y) * minf(absf(q.y), .2) * c.len, mid + d, 7)
		if h.is_empty() or h.normal.y > .45: continue
		if h.collider.has_meta("crate"): smash(int(h.collider.get_meta("crate")), c.v); game.combo.add("Kleinholz", 100, true); game.broken += 1; continue
		var n := Vector3(h.normal.x, 0, h.normal.z).normalized(); var pen: float = (Vector3(p.x, h.position.y, p.z) + Vector3(d.x, 0, d.z) - h.position).dot(-n)
		if pen <= 0: continue
		p += n * minf(pen, .4); var imp: float = -c.v.dot(n)
		if imp > 0:
			c.v += n * imp * 1.2; c.a += clampf(s.dot(n) * imp * .010, -.06, .06) * -signf(q.y + .01)
			if on and imp > 3.0: Sfx.play("rumms", clampf(-14 + imp, -12, 0), randf_range(.95, 1.15)); game.cam.shake = maxf(game.cam.shake, clampf(imp / 11.0, .1, .8))
		var tg: Vector3 = f - n * f.dot(n)
		if q.y > .5 and on and tg.length() > .12 and fw > 0: c.a += clampf(angle_difference(c.a, atan2(tg.x, tg.z)), -3.0 * dt, 3.0 * dt); c.v = c.v.lerp(tg.normalized() * c.v.length(), _turn(4, dt))
	p.x = clampf(p.x, -67.0, 67.0); p.z = clampf(p.z, -155.0, 61.0); g = _ground_at(p)
	if g and not c.air and g.position.y > c.p.y + .55 + c.v.length() * dt * 1.2: g = _cray(p + Vector3.UP * .5, p + Vector3.DOWN * 1.4)   # Schilder und Bänke sind keine Rampen
	var hit: bool = not g.is_empty() and g.normal.y > .40
	if hit and not c.air and c.vs > 2.6 and g.position.y < p.y - .32: hit = false
	if hit and c.air and c.vy > 1.0 and p.y > g.position.y + .05: hit = false
	if hit:
		if c.air: _car_down(c, p)
		c.air = false; c.vy = 0.0; c.vs = lerpf(c.vs, clampf((g.position.y - py) / dt, -c.v.length(), c.v.length() * .8), _turn(22, dt)); p.y = g.position.y; var n2: Vector3 = g.normal; var a1 := _ground_at(p + f * c.len * .7); var a2 := _ground_at(p - f * c.len * .7)
		if a1 and a2 and a1.normal.y > .4 and a2.normal.y > .4: var ax: Vector3 = (a1.position - a2.position).normalized(); n2 = (n2 - ax * n2.dot(ax)).normalized()
		c.up = (c.up as Vector3).lerp(n2, _turn(11, dt)).normalized(); c.nick = lerpf(c.nick, 0.0, _turn(10, dt))
	else:
		if not c.air: c.air = true; c.vy = clampf(c.vs, -6.0, 12.0); c.from = p; c.t0 = 0.0
		c.t0 += dt; c.vy -= 15.0 * dt; p.y += c.vy * dt; c.up = (c.up as Vector3).lerp(Vector3.UP, _turn(3, dt)).normalized(); c.nick = lerpf(c.nick, clampf(atan2(c.vy, maxf(c.v.length(), 4.0)) * .8, -.6, .6), _turn(5, dt)); var h := _cray(c.p + Vector3.UP * .5, p)
		if h and h.normal.y > .3: p.y = h.position.y; _car_down(c, p); c.air = false; c.vy = 0.0; c.vs = 0.0
		if p.y < -18.0:
			if on: ride = ""; c_cool = 2.0; sk.spawn(sk.safe_p, Vector3.RIGHT)
			_car_home(c); return
	c.p = p; _car_pose(c)
	if c.crush: _crush(c)
func _car_down(c: Dictionary, p: Vector3) -> void:
	var L := Vector2(p.x - c.from.x, p.z - c.from.z).length()
	if ride != c.id: return
	if c.vy < -4.0: Sfx.play("rumms", -5); game.cam.shake = clampf(-c.vy * .06, .2, .8); game.fx.dust(p, 1.4)
	if L > 7.0 and c.t0 > .45 and c.id == "mobil": game.combo.add("Mobilsprung %d m" % int(L), int(L * 80), true); game.hud.msg("SPRUNG  %s m" % ("%.1f" % L).replace(".", ","), Color(1, .8, .35))

# ---------- Schneemänner: umfahren zerfallen sie, unter der Raupe werden sie platt
var men: Array[Dictionary] = []
var platt := 0
func _men() -> void:
	var i := 0
	for q: Array in data.maenner:
		var p := Vector3(q[0], q[1], q[2]); var n := _part("Schneemann_%d" % (i % 3 + 1), p + Vector3.UP); n.transform = Transform3D(Basis(Vector3.UP, deg_to_rad(q[3])), p); _suns(n, p + Vector3.UP * 1.2); var f := _part("Schneemann_platt", p + Vector3.UP); f.transform = n.transform; f.visible = false; _suns(f, p + Vector3.UP); men.append({n = n, f = f, p = p, st = 0, t = 0.0, i = i}); i += 1
func _man_up(q: Dictionary) -> void: q.st = 0; q.t = 0.0; q.n.visible = true; q.f.visible = false; q.n.scale = Vector3.ONE
func _puff(p: Vector3, k := 1.0) -> void:
	var w := wolken[wolke_i % wolken.size()]; wolke_i += 1; w.position = p; w.scale_amount_max = 1.4 * k; w.restart(); w.emitting = true
func _crush(c: Dictionary) -> void:
	if c.v.length() < 1.0: return
	for q in men:
		if q.st == 1 or absf(q.p.y - c.p.y) > 1.6: continue
		var l: Vector3 = c.n.transform.affine_inverse() * q.p
		if absf(l.x) > 2.1 or absf(l.z) > 3.4: continue
		q.st = 1; q.t = 0.0; q.n.visible = false; q.f.visible = true; platt += 1; Sfx.play("platt", 0, randf_range(.9, 1.1)); _puff(q.p + Vector3.UP * .6); game.combo.add("Platter Schneemann", 300, true); game.cam.shake = .3
		if platt == 12: game.done("raupe"); game.hud.msg("ALLE PLATT! DIE PISTE IST GLATT", Color(1, .85, .3)); Sfx.play("crowd_3", -2)
		else: game.hud.msg("PLATT  %d/12" % mini(platt, 12), Color(.8, .92, 1))
	if eis.st == 0 and ride == "raupe" and Vector2(c.p.x - eis.p.x, c.p.z - eis.p.z).length() < 4.2: _ice_break(true)
func _men_step(dt: float) -> void:
	var q0 := pusher(); var b: Vector3 = q0[0]; var v: Vector3 = q0[1]; var r: float = maxf(q0[2], .6)
	for q in men:
		if q.st == 0:
			if ride != "raupe" and v.length() > 2.5 and absf(b.y - q.p.y) < 1.7 and Vector2(b.x - q.p.x, b.z - q.p.z).length() < r + .25: q.st = 2; q.t = 0.0; q.n.visible = false; _puff(q.p + Vector3.UP * .5); _puff(q.p + Vector3.UP * 1.3, .7); Sfx.play("schnee", 2, randf_range(.9, 1.15)); game.combo.add("Schneemann", 200, true)
		else:
			q.t += dt
			if q.t > (45.0 if q.st == 1 else 26.0) and b.distance_squared_to(q.p) > 500.0: _man_up(q)

# ---------- Bergrennen
var gates: Array[Dictionary] = []
var gi := 0
var gs := 0.0
var race_t := -1.0
var race_best := 0.0
var flags: Array[MeshInstance3D] = []
var r_arrow: MeshInstance3D
func _gates() -> void:
	for q: Array in data.rennen: gates.append({p = Vector3(q[0], q[1], q[2]), d = Vector3(q[3], 0, q[4]).normalized(), w = float(q[5])})
	for i in 4: flags.append(_part("Fahne_r" if i < 2 else "Fahne_b", gates[0].p + Vector3.UP))
	r_arrow = _part("Pfeil", gates[0].p + Vector3.UP); _gate_to(0); _gate_show(false)
func _gate_show(on: bool) -> void:
	r_arrow.visible = on
	for i in 4: flags[i].visible = on and gi + i / 2 < gates.size()
func _gate_to(i: int) -> void:
	gi = i
	for k in 4:
		var j := mini(i + k / 2, gates.size() - 1); var g := gates[j]; var d: Vector3 = g.d; var s := d.cross(Vector3.UP) * (1.0 if k % 2 else -1.0); var m := flags[k]; var at: Vector3 = g.p + s * float(g.w)
		if is_inside_tree():
			var h := _cray(at + Vector3.UP * 6.0, at + Vector3.DOWN * 8.0, 1)
			if h: at = h.position
		m.position = at; m.basis = Basis(Vector3.UP, atan2(-s.z, s.x)); _lit(m, at + Vector3.UP * 2.0, Color(1, .4, .3, .8) if k < 2 else Color(.5, .8, 1, .3)); m.set_instance_shader_parameter("isun", 1.0)
	gs = (mb.p - gates[i].p).dot(gates[i].d)
func _race_end(t: String) -> void:
	if race_t >= 0 and t != "" and game: game.hud.msg(t, Color(1, .5, .4))
	race_t = -1.0
	if flags: _gate_to(0)
func _race(dt: float) -> void:
	var on := ride == "mobil"; _gate_show(on)
	if not on: return
	if race_t >= 0: race_t += dt
	var g := gates[gi]; var e: Vector3 = mb.p - g.p; var s := e.dot(g.d); var o := gs; gs = s; var off := absf(e.dot((g.d as Vector3).cross(Vector3.UP)))
	var to: Vector3 = g.p - mb.p; to.y = 0; var tn := to.normalized() if to.length() > .5 else Vector3(g.d); r_arrow.position = mb.p + Vector3.UP * 3.0; var sd := tn.cross(Vector3.UP).normalized(); r_arrow.basis = Basis(sd, tn, sd.cross(tn)).orthonormalized().scaled(Vector3.ONE * 1.6)
	if o < 0 and s >= 0 and s < 5.0 and absf(e.y) < 9.0:
		if off < g.w + .5:
			if gi == 0 and race_t < 0: race_t = 0.0; game.hud.msg("VOLLGAS NACH OBEN!", Color(.5, 1, .7)); Sfx.play("horn", -8, 1.3)
			Sfx.play("tor", -2, 1.0 + gi * .035); game._bonus(250); game.combo.grow(120)
			if gi == gates.size() - 1:
				var t := race_t; race_t = -1.0; var best := race_best <= 0 or t < race_best; game.hud.msg("GIPFEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Bergrennen", 6000 if t < RACE_GOAL else 2500, true)
				if best: race_best = t; game.extra.race = t; game._save()
				if t < RACE_GOAL: game.done("rennen")
				_gate_to(0); return
			_gate_to(gi + 1)
		elif race_t >= 0: game.hud.msg("TOR VERPASST – WENDEN", Color(1, .6, .4))

# ================================================================ Torlauf vom Starthaus bis zum Zielbogen
var sl_g: Array[Dictionary] = []
var sl_i := 0
var sl_t := -1.0
var sl_p := 0.0
var sl_best := 0.0
var sl_z := 0.0
func _slalom() -> void:
	var i := 0
	for q: Array in data.slalom:
		var c := Vector3(q[0], q[1], q[2]); var w := float(q[3]); var n := []; var letzt: bool = i == data.slalom.size() - 1
		if not letzt and i != 6:
			for s: float in [-1, 1]:
				var p := c + Vector3(s * (w + .62), 0, 0); var m := _part("Tor_r" if i % 2 == 0 else "Tor_b", p + Vector3.UP); m.position = p; _suns(m, p + Vector3.UP * 1.4); n.append({n = m, p = p, a = 0.0, v = 0.0, d = Vector3.BACK})
		sl_g.append({p = c, w = w, n = n}); i += 1
func _slalom_end(t: String) -> void:
	if t != "" and game: game.hud.msg(t, Color(1, .55, .4))
	sl_t = -1.0; sl_i = 0; sl_p = 0.0
	for g in sl_g: for q: Dictionary in g.n: q.n.set_instance_shader_parameter("irim", Color(0, 0, 0, 0))
func _slalom_mark() -> void:
	for i in sl_g.size():
		for q: Dictionary in sl_g[i].n: q.n.set_instance_shader_parameter("irim", Color(1, .45, .3, .9) if i == sl_i and i % 2 == 0 else (Color(.4, .7, 1, .9) if i == sl_i else Color(0, 0, 0, 0)))
func _slalom_step(dt: float) -> void:
	var p := sk.position; var oz := sl_z; sl_z = p.z
	for g in sl_g:
		if absf(g.p.z - p.z) > 12.0 and not g.get("wack", false): continue
		g.wack = false
		for q: Dictionary in g.n:   # Kippstangen: geben nach und federn zurück
			if ride == "" and q.a < .4 and Vector2(p.x - q.p.x, p.z - q.p.z).length() < .85 and absf(p.y - q.p.y) < 1.6 and sk.vel.length() > 2.0: q.v = 9.0; q.d = Vector3(sk.vel.x, 0, sk.vel.z).normalized(); Sfx.play("stange", -3, randf_range(.9, 1.15)); game.combo.add("Torstange", 60, true)
			q.v += (-q.a * 60.0 - q.v * 6.0) * dt; q.a = maxf(q.a + q.v * dt, -.3)
			if absf(q.a) + absf(q.v) > .01: g.wack = true; q.n.basis = Basis((q.d as Vector3).cross(Vector3.DOWN).normalized(), clampf(q.a, -.3, 1.4))
	if ride != "":
		if sl_t >= 0: _slalom_end("TORLAUF ABGEBROCHEN")
		return
	if oz < sl_g[0].p.z and p.z >= sl_g[0].p.z and absf(p.x - sl_g[0].p.x) < 5.0 and p.z - oz < 2.0 and sk.ghost <= 0: sl_t = 0.0; sl_i = 1; sl_p = 0.0; game.hud.msg("TORLAUF!  Rot – Blau – Rot", Color(.5, 1, .7)); Sfx.play("tor", 0, 1.4); _slalom_mark(); return
	if sl_t < 0: return
	sl_t += dt
	if sl_t > 60.0 or p.z < sl_g[sl_i - 1].p.z - 16.0: _slalom_end("TORLAUF ABGEBROCHEN"); return
	var g := sl_g[sl_i]
	if oz < g.p.z and p.z >= g.p.z:
		if absf(p.x - g.p.x) < g.w + .75: Sfx.play("tor", -3, 1.0 + sl_i * .03); game._bonus(150); game.combo.grow(80)
		else: sl_p += 2.0; Sfx.play("ooh", -8); game.hud.msg("TOR VERPASST  +2 s", Color(1, .55, .4))
		if sl_i == sl_g.size() - 1:
			var t := sl_t + sl_p; var best := sl_best <= 0 or t < sl_best; game.hud.msg("ZIEL! %s%s" % [_sec(t), "  BESTZEIT" if best else ""], Color(1, .85, .3)); Sfx.play("goal"); Sfx.play("crowd_3", -2); game.combo.add("Torlauf", 6000 if t < SLALOM_GOAL else 2500, true)
			if best: sl_best = t; game.extra.slalom = t; game._save()
			if t < SLALOM_GOAL: game.done("slalom")
			_slalom_end(""); return
		sl_i += 1; _slalom_mark()

# ================================================================ Skiflug: Weite vom Schanzentisch bis zur Landung
var jump_t := -1.0
var jump_l := 0.0
var jump_best := 0.0
func _jump_step(dt: float) -> void:
	var q: Dictionary = data.flug; var p := sk.position; var air := sk.st == Skater.S.AIR
	if jump_t < 0:
		if air and ride == "" and absf(p.x - q.x) < 2.4 and p.z > q.z - .4 and p.z < q.z + 2.5 and p.y > q.y - 1.0 and sk.vel.z > 6.0: jump_t = 0.0; jump_l = 0.0; Sfx.play("crowd_1", -4)
		return
	jump_t += dt; jump_l = Vector3(p.x - q.x, p.y - q.y, p.z - q.z).length()
	if air and jump_t < 8.0: return
	var ok := sk.st == Skater.S.GROUND; jump_t = -1.0
	if jump_l < 6.0: return
	var w := ("%.1f" % jump_l).replace(".", ",")
	if not ok: game.hud.msg("%s m – GESTÜRZT" % w, Color(1, .5, .4)); return
	var best := jump_l > jump_best; game.hud.msg("SKIFLUG  %s m%s" % [w, "  SCHANZENREKORD" if best else ""], Color(1, .85, .3)); game.combo.add("Skiflug %d m" % int(jump_l), int(jump_l * 90), true); Sfx.play("crowd_3" if jump_l > 35.0 else "crowd_2", -2)
	if best: jump_best = jump_l; game.extra.flug = jump_l; game._save()
	if jump_l >= JUMP_GOAL: game.done("flug")

# ================================================================ Zünder für sechs Spezialeffekte
var fuse: Array[Dictionary] = []
func _fuses() -> void:
	for q: Dictionary in data.zuender: var p := Vector3(q.p[0], q.p[1], q.p[2]); var n := _part("Zuender", p + Vector3.UP); n.position = p; var g := _part("Griff", p + Vector3.UP); g.position = p + Vector3.UP * .62; var h := MeshInstance3D.new(); h.mesh = Fx.halo_mesh(); h.scale = Vector3.ONE * 2.6; h.position = p + Vector3.UP * .7; add_child(h); h.set_instance_shader_parameter("col", Color(1.0, .25, .15, .45)); fuse.append({id = q.id, name = q.name, p = p, n = n, g = g, h = h, t = 0.0, on = false, wait = 0.0, in_ = false})
func _fuse_step(dt: float) -> void:
	var q := pusher(); var c: Vector3 = q[0]; var r := 1.05 if ride == "" else maxf(q[2], 1.0) + .6
	for z in fuse:
		z.wait = maxf(0, z.wait - dt); z.g.position.y = move_toward(z.g.position.y, z.p.y + (.34 if z.on or z.wait > 0 else .62), dt * 3.0)
		var near: bool = absf(c.y - z.p.y) < 1.4 and Vector2(c.x - z.p.x, c.z - z.p.z).length() < r and sk.active and sk.st != Skater.S.BAIL
		if near and not z.in_ and not z.on and z.wait <= 0: z.on = true; z.t = 0.0; _ignite(z)
		z.in_ = near
		if z.on: z.t += dt; _effect(z, dt)
		z.h.visible = not z.on and z.wait <= 0
func _ignite(z: Dictionary) -> void:
	Sfx.play("klick", 0); game.combo.add("Zünder: %s" % z.name, 500, true); var got: Dictionary = game.extra.get_or_add("fx", {})
	if not got.has(z.id): got[z.id] = true; game._save(); game._bonus(1000); game.hud.msg("%s!  ZÜNDER %d/6" % [z.name.to_upper(), got.size()], Color(1, .7, .3))
	else: game.hud.msg("%s!" % z.name.to_upper(), Color(1, .7, .3))
	match z.id:
		"lawine": _avalanche_go()
		"feuerwerk": Sfx.play("lunte", 0)
		"yeti": Sfx.play("yeti_wach", 0); yeti.t = 8.0
		"eis": Sfx.play("lunte", 0)
		"zapfen": Sfx.play("knacks", 0); game.cam.shake = .3
		"baum": tree_t = 26.0; Sfx.play("jingle", 0)
func _over(z: Dictionary, cool: float) -> void: z.on = false; z.wait = cool
func _effect(z: Dictionary, dt: float) -> void:
	match z.id:
		"lawine": if law.st == 0 and z.t > 3.0: _over(z, 3.0)
		"feuerwerk": if _rocket_step(z.t, dt): _over(z, 2.0)
		"yeti":
			if z.t > 1.7 and z.t - dt <= 1.7: _yeti_grab()
			if z.t > 7.0: _over(z, 1.0)
		"eis":
			if z.t > 1.5 and z.t - dt <= 1.5: _ice_break(false)
			if z.t > 4.0 and eis.st == 0: _over(z, 1.0)
		"zapfen": if _icicle_step(z.t, dt): _over(z, 1.0)
		"baum": if tree_t <= 0: _over(z, 2.0)

# ---------- Yeti: schläft und schnarcht; geweckt wirft er den Fahrer hinauf zum Gletscher
var yeti := {}
func _yeti() -> void:
	var q: Array = data.yeti; var p := Vector3(q[0], q[1], q[2]); var f := _face(deg_to_rad(q[3])); var b := Basis(f.cross(Vector3.UP), Vector3.UP, -f); var n := _part("Yeti", p + f * 2.4 + Vector3.UP * 2.6); n.transform = Transform3D(b, p); var arms := []; var lids := []
	for s: float in [-1, 1]: var a := _part("YetiArm", p + f * 2.4 + Vector3.UP * 2.2, n); a.position = Vector3(s * 1.42, 3.45, 0); arms.append(a); var l := _part("YetiLid", p + f * 2.4 + Vector3.UP * 3.0, n); l.position = Vector3(s * .24, 4.32, -.84); lids.append(l)
	var bd := StaticBody3D.new(); bd.set_meta("surf", "wall"); var cs := CollisionShape3D.new(); var c := CylinderShape3D.new(); c.radius = 1.75; c.height = 5.0; cs.shape = c; bd.add_child(cs); bd.position = p + Vector3.UP * 2.5; add_child(bd); yeti = {n = n, p = p, f = f, arms = arms, lids = lids, t = 0.0, wake = 0.0, snore = 2.0}
func _yeti_step(dt: float, cp: Vector3) -> void:
	yeti.t = maxf(0, yeti.t - dt); var near := cp.distance_squared_to(yeti.p) < 4200.0 and (in_eis(cp) or cp.z > 20.0); yeti.n.visible = near
	if not near: return
	yeti.wake = move_toward(yeti.wake, 1.0 if yeti.t > 0 else 0.0, dt * (3.0 if yeti.t > 0 else .8)); var w: float = yeti.wake; var t := Time.get_ticks_msec() * .001; var br := sin(t * lerpf(1.5, 5.0, w)); yeti.n.scale = Vector3(1.0 + br * .010, 1.0 + br * .016 + w * .03, 1.0 + br * .014)
	var greif: float = clampf(1.0 - absf(8.0 - yeti.t - 1.7) * 2.2, 0, 1) * w
	for i in 2:
		var s := [-1.0, 1.0][i] as float; yeti.arms[i].rotation = Vector3(lerpf(-.55 - br * .03, -2.6 + sin(t * 9.0 + i * 2.0) * .35, w) + greif * 1.4, 0, s * lerpf(.10, .30, w)); yeti.lids[i].rotation.x = lerpf(.15, 1.7, w)
	yeti.snore -= dt
	if yeti.snore < 0 and w < .1 and in_eis(cp): yeti.snore = 4.2; Sfx.play("schnarch", clampf(-2.0 - cp.distance_to(yeti.p) * .35, -26, -3))
func _yeti_grab() -> void:
	var p := sk.position; Sfx.play("yeti", 2); game.cam.shake = .9
	if ride != "" or sk.st == Skater.S.BAIL or not in_eis(p): return
	if p.distance_to(yeti.p) < 10.5: _fling(Vector3(-2.0, 41.6, -121.5), 62.0, "Yeti-Weitwurf", 9.0); game.combo.add("Yeti-Weitwurf", 2500); game.hud.msg("YETI-WEITWURF!  NÄCHSTER HALT: GLETSCHER", Color(.6, .9, 1))
	elif sk.st == Skater.S.GROUND: sk._to_air(); sk.vel.y = 6.5; game.combo.add("Yeti-Beben", 400)

# ---------- Eisplatte über der Höhle
var eis := {}
func _ice() -> void:
	var q: Array = data.eis; var p := Vector3(q[0], q[1], q[2]); var n := _part("Eisplatte", p + Vector3.UP); n.position = p; var bd := StaticBody3D.new(); bd.set_meta("surf", "ice"); var cs := CollisionShape3D.new(); var c := CylinderShape3D.new(); c.radius = float(q[3]) + .02; c.height = .34; cs.shape = c; bd.add_child(cs); bd.position = p + Vector3.DOWN * .17; add_child(bd); var S: Array = JSON.parse_string(FileAccess.get_file_as_string(P + "schollen.json")); var st: Array[Dictionary] = []
	for i in S.size(): var h := p + Vector3(S[i][0], 0, -float(S[i][1])); var m := _part("Scholle_%d" % i, h + Vector3.UP); m.position = h; m.visible = false; st.append({n = m, home = h, v = Vector3.ZERO, w = Vector3.ZERO, t = 0.0, st = 0})
	eis = {n = n, b = bd, p = p, s = st, st = 0, t = 0.0}; _suns(n, p + Vector3.UP)
func _ice_home() -> void:
	eis.st = 0; eis.t = 0.0; eis.n.visible = true; eis.b.collision_layer = 1
	for q: Dictionary in eis.s: q.n.visible = false; q.n.transform = Transform3D(Basis.IDENTITY, q.home); q.st = 0
func _ice_break(raupe: bool) -> void:
	if eis.st != 0: return
	eis.st = 1; eis.t = 0.0; eis.n.visible = false; eis.b.collision_layer = 0; Sfx.play("eisbruch", 3); game.cam.shake = 1.0; game.fx.ring(eis.p, Color(.6, .9, 1), 11.0)
	for q: Dictionary in eis.s: q.st = 1; q.t = 0.0; q.n.visible = true; var o: Vector3 = (q.home - eis.p) * .5; q.v = Vector3(o.x, randf_range(1.0, 3.6) + (2.5 if not raupe else 0.0), o.z); q.w = Vector3(randf_range(-2.5, 2.5), randf_range(-1, 1), randf_range(-2.5, 2.5))
	for i in 3: _puff(eis.p + Vector3(randf_range(-2, 2), .4, randf_range(-2, 2)), 1.3)
	game.hud.msg("DAS EIS BRICHT!" if raupe else "LOCH IM EIS – AB IN DIE HÖHLE!", Color(.6, .9, 1))
	if raupe: game.combo.add("Eisbrecher", 2500, true)
func _ice_step(dt: float) -> void:
	if eis.st == 0: return
	eis.t += dt
	for q: Dictionary in eis.s:
		if q.st != 1: continue
		q.t += dt; q.v.y -= 11.0 * dt; q.n.position += q.v * dt; q.n.basis = (Basis((q.w as Vector3).normalized(), (q.w as Vector3).length() * dt) * q.n.basis).orthonormalized()
		if q.n.position.y < -9.9: q.st = 2; q.n.position.y = -9.86; q.n.basis = Basis(Vector3.UP, randf() * TAU); if randf() < .4: Sfx.play("eisbruch", -10, 1.5)
	if eis.t > 32.0 and Vector2(sk.position.x - eis.p.x, sk.position.z - eis.p.z).length() > 14.0 and not (rp.p.distance_to(eis.p) < 14.0): _ice_home()

# ---------- Eiszapfen fallen von der Höhlendecke
var zapfen: Array[Dictionary] = []
func _icicles() -> void:
	for q: Array in data.zapfen: var p := Vector3(q[0], q[1], q[2]); var n := _part("Zapfen", p + Vector3.DOWN * 1.5); n.position = p; n.scale = Vector3.ONE * randf_range(1.0, 1.35); zapfen.append({n = n, home = p, v = 0.0, st = 0, d = 0.0})
func _icicles_home() -> void: for q in zapfen: q.st = 0; q.v = 0.0; q.n.position = q.home; q.n.visible = true
func _icicle_step(t: float, dt: float) -> bool:
	var i := 0
	for q in zapfen:
		i += 1; var los := .6 + i * .42
		if q.st == 0 and t > los - .5 and t < los: q.n.position = q.home + Vector3(randf_range(-.04, .04), 0, randf_range(-.04, .04))
		if q.st == 0 and t >= los: q.st = 1; q.v = 0.0
		if q.st == 1:
			q.v += 15.0 * dt; q.n.position.y -= q.v * dt; var p := sk.position
			if Vector2(p.x - q.home.x, p.z - q.home.z).length() < .8 and q.n.position.y - 2.4 < p.y + 1.6 and q.n.position.y > p.y and sk.st in [Skater.S.GROUND, Skater.S.AIR]: sk.bail("vorn"); game.hud.msg("VOLLTREFFER VON OBEN", Color(1, .5, .4))
			if q.n.position.y - 2.3 * q.n.scale.y < -10.0:
				q.st = 2; q.n.visible = false; Sfx.play("eisbruch", -5, randf_range(1.2, 1.6)); _puff(Vector3(q.home.x, -9.6, q.home.z), .8); game.fx.burst(Vector3(q.home.x, -9.5, q.home.z), Color(.6, .9, 1)); if sk.position.distance_to(Vector3(q.home.x, -10, q.home.z)) < 5.0: game.cam.shake = .5
	if t > 6.5 and t - dt <= 6.5 and in_eis(sk.position) and sk.st != Skater.S.BAIL: game.combo.add("Zapfenregen überlebt", 1500, true)
	if t > 9.0: _icicles_home(); return true
	return false

# ---------- Weihnachtsbaum: Kerzen, Stern; der Zünder startet eine Lichtshow
var tree := {}
var tree_t := 0.0
func _tree() -> void:
	var q: Array = data.baum; var p := Vector3(q[0], q[1], q[2])
	for n: String in ["Weihnachtsbaum", "Baumkugeln", "Baumstern"]: var m := _part(n, p + Vector3(4.5, 5, 0)); m.position = p; _suns(m, p + Vector3.UP * 9.0)
	var l := []; var r := RandomNumberGenerator.new(); r.seed = 5
	for i in 190: var u := pow(float(i) / 190.0, .86); var a := i * 2.39996; var R := 3.95 * pow(1.0 - u, .88) + .32; l.append([p + Vector3(cos(a) * R, 1.5 + u * 11.0 - .2, sin(a) * R), Color(1, .74, .36, .95), r.randf_range(.8, 1.2)])
	var g := _halos(l, .55); var k := _halos(l, .15); var st := _halos([[p + Vector3.UP * 13.5, Color(1, .78, .35, .8), 1.0]], 5.0); tree = {p = p, g = g, k = k, s = st, n = l.size(), t = 0.0}
	var bd := StaticBody3D.new(); bd.set_meta("surf", "wood"); var cs := CollisionShape3D.new(); var c := CylinderShape3D.new(); c.radius = .45; c.height = 3.0; cs.shape = c; bd.add_child(cs); bd.position = p + Vector3.UP * 1.5; add_child(bd)
func _tree_step(dt: float, cp: Vector3) -> void:
	if tree_t > 0:
		tree_t = maxf(0, tree_t - dt)
		if tree_t <= 0: for i in tree.n: tree.g.set_instance_color(i, Color(1, .74, .36, .95)); tree.k.set_instance_color(i, Color(1, .74, .36, .95))
	tree.t -= dt
	if tree.t > 0 or tree_t <= 0 or cp.distance_squared_to(tree.p) > 9000.0: return
	tree.t = .07; var t := 26.0 - tree_t; var F := [Color(1, .2, .15), Color(.25, 1, .4), Color(.35, .6, 1), Color(1, .75, .25), Color(1, .4, .9)]
	for i in tree.n:
		var u: float = float(i) / tree.n; var c: Color; match int(t / 5.2) % 5:
			0: c = F[int(u * 22.0 - t * 6.0 + 200.0) % 5]
			1: c = F[i % 5] * (1.0 if (i + int(t * 6.0)) % 3 == 0 else .15)
			2: c = Color(1, .85, .5) * clampf(1.0 - absf(fposmod(t * .7, 1.3) - u) * 7.0, .06, 1.0)
			3: c = F[int(t * 2.0) % 5]
			_: c = F[(i * 7 + int(t * 9.0)) % 5]
		c.a = 1.0; tree.g.set_instance_color(i, c); tree.k.set_instance_color(i, c.lerp(Color.WHITE, .4))

# ================================================================ Lawine
var law := {}
var wolken: Array[CPUParticles3D] = []
var wolke_i := 0
func _avalanche() -> void:
	for i in 8:
		var w := _puffs(26, 1.0, .9, Color(.82, .89, 1, .60)); w.one_shot = true; w.explosiveness = .9; w.spread = 85; w.direction = Vector3.UP; w.initial_velocity_min = 1.0; w.initial_velocity_max = 4.2; w.gravity = Vector3(0, -3.0, 0); w.emitting = false; add_child(w); wolken.append(w)
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; var q := QuadMesh.new(); q.size = Vector2.ONE; var sm := StandardMaterial3D.new(); sm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; sm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; sm.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED; sm.billboard_keep_scale = true; sm.vertex_color_use_as_albedo = true; sm.albedo_texture = Fx.soft_tex(); sm.disable_fog = true; q.material = sm; mm.mesh = q; var l := []; var r := RandomNumberGenerator.new(); r.seed = 8
	for i in 150: var z := r.randf(); l.append([r.randf_range(-27, 27), -z * 17.0, r.randf(), r.randf_range(3.0, 6.0) * (1.0 + z * .9), r.randf() * TAU])
	l.sort_custom(func(a: Array, b: Array) -> bool: return a[1] < b[1]); mm.instance_count = l.size(); var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; mi.custom_aabb = AABB(Vector3(-80, -20, -170), Vector3(160, 110, 250)); mi.visible = false; mi.sorting_offset = 6; add_child(mi); var balls := []
	for i in 34: var b := _part("Schneeball", Vector3(0, 40, -120)); b.visible = false; balls.append({n = b, x = r.randf_range(-24, 24), z = r.randf_range(-3.0, 1.6), r = r.randf_range(.35, 1.15), h = 0.0, f = r.randf() * TAU})
	law = {st = 0, z = -170.0, v = 0.0, t = 0.0, mm = mm, mi = mi, l = l, b = balls, near = 0.0, ok = false, hit = false, y = {}}
func _avalanche_home() -> void:
	law.st = 0; law.z = -170.0; law.v = 0.0; law.mi.visible = false
	for b: Dictionary in law.b: b.n.visible = false
func _avalanche_go() -> void: law.st = 1; law.z = -146.0; law.v = 0.0; law.t = 0.0; law.near = 0.0; law.hit = false; law.ok = sk.position.z < -120.0; law.mi.visible = true; Sfx.play("lawine_los", 3); game.hud.msg("LAWINE!  FAHR UM DEIN LEBEN – BIS INS DORF!", Color(1, .55, .4)); for b: Dictionary in law.b: b.n.visible = true
func _hang(x: float, z: float) -> float:   # Geländehöhe, ohne Dächer und Masten; Rastermerker spart Strahlen
	var k := Vector2i(roundi(x / 2.0), roundi(z / 2.0))
	if law.y.has(k): return law.y[k]
	var h := _cray(Vector3(k.x * 2.0, 75, k.y * 2.0), Vector3(k.x * 2.0, -2, k.y * 2.0), 1); var i := 0
	while h and i < 5 and not String(h.collider.get_meta("surf", "")) in ["snow", "ice", "ramp_snow"]: h = _cray(h.position + Vector3.DOWN * .1, Vector3(k.x * 2.0, -2, k.y * 2.0), 1); i += 1
	var y: float = h.position.y if h else 0.0; law.y[k] = y; return y
func _avalanche_step(dt: float) -> void:
	if law.st == 0: return
	law.t += dt; var p := sk.position; var im_weg := absf(p.x) < 27.0 and p.z > -145.0 and not in_eis(p)
	if law.st == 1:
		var ab: float = p.z - law.z; var ziel := clampf(9.5 + (ab - 13.0) * .42, 8.0, 19.0) if im_weg else 14.0
		if law.t < 1.3: ziel = 2.0
		if law.z > 2.0: ziel = 5.0
		law.v = move_toward(law.v, ziel, dt * 9.0); law.z += law.v * dt; game.cam.shake = maxf(game.cam.shake, clampf(.75 - absf(ab) / 60.0, .1, .7))
		if im_weg and ab > 0 and ab < 30.0: law.near += dt
		if im_weg and ab < 1.2 and ab > -9.0 and p.y - _hang(p.x, p.z) < 3.0 and not law.hit and sk.st not in [Skater.S.BAIL, Skater.S.RIDE] and sk.ghost <= 0:
			law.hit = true; law.ok = false; sk.vel = Vector3(randf_range(-2, 2), 5.0, law.v * .8); sk.bail("hinten"); game.hud.msg("VON DER LAWINE VERSCHLUCKT!", Color(1, .4, .3)); Sfx.play("schnee", 4, .6)
		if law.z > 12.0:
			law.st = 2; law.t = 0.0
			if law.ok and not law.hit and p.z > 8.0: game.done("lawine"); game.combo.add("Lawinenflucht", 6000, true); game.hud.msg("ENTKOMMEN! DAS DORF JUBELT", Color(1, .85, .3)); Sfx.play("crowd_3", 0); Sfx.play("goal")
			elif not law.hit and law.near > 3.0: game.combo.add("Lawinenflucht", 2500, true)
	else:
		law.z += maxf(0.0, 2.5 - law.t * 1.6) * dt
		if law.t > 5.0: _avalanche_home(); return
	var a: float = clampf(law.t / 1.2, 0, 1) if law.st == 1 else clampf(1.0 - (law.t - 1.0) / 3.5, 0, 1); var t := Time.get_ticks_msec() * .001; var i := 0
	for q: Array in law.l:
		var x: float = q[0] + sin(t * .9 + q[4]) * .8; var z: float = law.z + float(q[1]) + sin(t * 1.7 + q[4] * 3.0) * 1.0; var y := _hang(x, z) if z > -150.0 else 53.5; var s: float = q[3] * (1.0 + .14 * sin(t * 3.0 + q[4] * 5.0)); var hoch: float = float(q[2]) * lerpf(2.2, 6.5, clampf(-float(q[1]) / 17.0, 0, 1)); law.mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * s), Vector3(x, y + hoch + s * .16, z))); var hell := lerpf(.62, .92, float(q[2])); law.mm.set_instance_color(i, Color(hell * .84, hell * .92, hell * 1.06, a * .62)); i += 1
	for b: Dictionary in law.b: var z: float = law.z + float(b.z) + sin(t * 2.3 + b.f) * .8; var y := _hang(b.x, z) if z > -150.0 else 53.5; b.n.position = Vector3(b.x + sin(t * 1.3 + b.f) * .6, y + b.r * .7 + absf(sin(t * 5.0 + b.f)) * b.r * 1.5, z); b.n.basis = Basis(Vector3.RIGHT, t * law.v / b.r * .5 + b.f).scaled(Vector3.ONE * b.r * 2.0 * a)

# ================================================================ Feuerwerk über dem Dorf
var rakete: Array[Dictionary] = []
var feuer: MeshInstance3D
func _rockets() -> void:
	var p := Vector3(14.6, 0, 41.2); feuer = _part("Feuerwerk", p + Vector3.UP); feuer.position = p
	for i in 5:
		var s := _puffs(40, .5, .22, Color(1, .75, .35, .9), true); s.gravity = Vector3(0, -3, 0); s.spread = 12; s.direction = Vector3.DOWN; s.initial_velocity_min = 2; s.initial_velocity_max = 5; s.emitting = false; add_child(s)
		var b := _puffs(150, 1.9, .75, Color(1, 1, 1, 1), true); b.one_shot = true; b.explosiveness = .97; b.spread = 180; b.initial_velocity_min = 7; b.initial_velocity_max = 13; b.damping_min = 4; b.damping_max = 6; b.gravity = Vector3(0, -3.4, 0); b.emitting = false; var cv := Curve.new(); cv.add_point(Vector2(0, 1.0)); cv.add_point(Vector2(1, .15)); b.scale_amount_curve = cv; add_child(b); rakete.append({s = s, b = b, p = Vector3.ZERO, v = Vector3.ZERO, t = -1.0, c = Color.WHITE})
const FEUERFARBEN := [Color(1, .30, .20), Color(.35, 1, .45), Color(.40, .65, 1), Color(1, .80, .30), Color(1, .40, .95), Color(.85, .95, 1)]
func _rocket_step(t: float, dt: float) -> bool:
	if t >= 1.5 and t - dt < 1.5 and ride == "" and sk.st != Skater.S.BAIL and sk.position.distance_to(feuer.position) < 3.6: _fling(Vector3(53.5, 9.0, 45.4), 27.0, "Raketenritt", 2.0); game.hud.msg("RAKETENRITT ZUM KIRCHTURM!", Color(1, .75, .35)); game.combo.add("Raketenritt", 1500)
	var n := int((t - 1.5) / .55); var o := int((t - dt - 1.5) / .55)
	if t > 1.5 and (n != o or t - dt <= 1.5) and n < 22:
		var r := rakete[n % 5]; r.p = feuer.position + Vector3(randf_range(-.4, .4), .9, randf_range(-.2, .2)); r.v = Vector3(randf_range(-4.5, 4.5), randf_range(23, 29), randf_range(-5, 3)); r.t = 0.0; r.c = FEUERFARBEN.pick_random(); r.s.position = r.p; r.s.emitting = true; Sfx.play("rakete_auf", -4, randf_range(.9, 1.15))
	for r in rakete:
		if r.t < 0: continue
		r.t += dt; r.v.y -= 13.0 * dt; r.p += r.v * dt; r.s.position = r.p
		if r.v.y < 1.5:
			r.t = -1.0; r.s.emitting = false; r.b.position = r.p; var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .12, .6, 1.0]); g.colors = PackedColorArray([Color(3, 3, 3, 1), r.c * 2.4, r.c * 1.1, Color(r.c * .25, 0)]); r.b.color_ramp = g; r.b.restart(); r.b.emitting = true; Sfx.play("rakete_knall", -1, randf_range(.85, 1.2)); blitz = 1.0; blitz_c = r.c
	return t > 16.0
var blitz := 0.0
var blitz_c := Color.WHITE

# ================================================================ Glocke, Wasserloch, Turbostreifen, Umgebung
var glocke := {}
var wasser: MeshInstance3D
var steg_w: StaticBody3D
var skim := 0.0
var skim_z := 0.0
var turbo_t := 0.0
var marks: Array[MeshInstance3D] = []
var gong_t := 18.0
const DURCHSAGE := ["Der Sessellift hält nicht für Selfies", "Bitte den Yeti nicht füttern. Er zählt Finger als Fingerfood", "Verloren: ein linker Ski. Gefunden: zwei rechte", "Die Lawine wird um 14 Uhr geprobt. Oder jetzt", "Kaiserschmarrn auf der Nasenalm: solange der Kaiser reicht", "Auf der Bobbahn gilt rechts vor schnell", "Der Schneemann am Hotel hat Hausverbot", "Heute Flutlichtfahren. Bitte Augen offen lassen", "Wer den gelben Schnee findet: bitte liegen lassen"]
func _extras() -> void:
	var g: Array = data.glocke; var p := Vector3(g[0], g[1], g[2]); var n := _part("Glocke", p); n.position = p; glocke = {n = n, p = p, a = 0.0, v = 0.0, cool = 0.0}
	var q: Array = data.wasser; wasser = MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(q[1] - q[0], q[3] - q[2]); pm.subdivide_width = 8; pm.subdivide_depth = 8; var m := ShaderMaterial.new(); m.shader = load("res://shaders/item.gdshader"); m.set_shader_parameter("tint", Color(.055, .22, .32)); m.set_shader_parameter("rough", .06); pm.material = m; wasser.mesh = pm; wasser.position = Vector3((q[0] + q[1]) * .5, q[4], (q[2] + q[3]) * .5); add_child(wasser); _lit(wasser, wasser.position + Vector3.UP); wasser.set_instance_shader_parameter("isun", 1.0)
	steg_w = StaticBody3D.new(); steg_w.set_meta("surf", "ice"); steg_w.set_meta("wasser", 1); var cs := CollisionShape3D.new(); var bx := BoxShape3D.new(); bx.size = Vector3(q[1] - q[0], .1, q[3] - q[2] + .1); cs.shape = bx; steg_w.add_child(cs); steg_w.position = wasser.position + Vector3.UP * .05; add_child(steg_w)
	for i in 3: var a := _part("Pfeil", Vector3(0, 2, 20)); a.rotation.x = PI; a.scale = Vector3.ONE * 2.2; marks.append(a)
var nass := false
func _small_things(dt: float) -> void:
	var p := sk.position; var sp := sk.vel.length()
	# Glocke
	glocke.cool = maxf(0, glocke.cool - dt); glocke.v += (-glocke.a * 14.0 - glocke.v * .5) * dt; glocke.a += glocke.v * dt; glocke.n.rotation.x = glocke.a
	if glocke.cool <= 0 and p.distance_to(glocke.p + Vector3.DOWN * 1.2) < 1.9: glocke.cool = 4.0; glocke.v = 3.4; Sfx.play("glocke", 2); game.combo.add("Glockenschlag", 800, true); game.hud.msg("BIM BAM!  DAS GANZE DORF IST WACH", Color(1, .85, .4))
	elif absf(glocke.a) > .2 and glocke.cool < 3.0 and glocke.v * glocke.a < 0 and glocke.cool > .2 and fmod(glocke.cool, .84) < dt: Sfx.play("glocke", -6)
	# Übers Wasser: schnell genug trägt es, sonst platscht es
	var q: Array = data.wasser; var drin: bool = p.x > q[0] and p.x < q[1] and p.z > q[2] - .6 and p.z < q[3] + .6 and p.y < 1.2 and p.y > -2.0; steg_w.collision_layer = 1 if sp > 8.4 or not drin else 0
	if drin and p.y < .35 and sk.st == Skater.S.GROUND:
		if skim <= 0: skim_z = p.z; Sfx.play("platsch", -6, 1.4)
		skim += dt
		if sk.surf == "ice" and p.y > -.2:
			sk.vel *= exp(-dt * .35)
			if int(skim * 14.0) != int((skim - dt) * 14.0): _splash(p, .5)
		elif p.y < -.3 and nass:   # nach dem Bad am nächsten Ufer weiter
			nass = false; skim = 0.0; var W := [[p.x - q[0], Vector3(-1, 0, 0)], [q[1] - p.x, Vector3(1, 0, 0)], [p.z - q[2], Vector3(0, 0, -1)], [q[3] - p.z, Vector3(0, 0, 1)]]; W.sort_custom(func(a: Array, b: Array) -> bool: return a[0] < b[0]); var d: Vector3 = W[0][1]; sk.spawn(Vector3(p.x, .05, p.z) + d * (float(W[0][0]) + 1.4), d)
		elif p.y < -.3: nass = true; _splash(p, 1.4); Sfx.play("platsch", 3); sk.bail("vorn"); game.hud.msg("PLATSCH! ZU LANGSAM FÜRS WASSER", Color(.6, .85, 1)); skim = 0.0
	elif not drin or p.y > .5:
		if skim > .25 and absf(p.z - skim_z) > 7.0 and sk.st != Skater.S.BAIL:
			for i in data.gaps.size(): if data.gaps[i].name == "Übers Wasser": game.gap_done(i)
		if not drin or skim > 0 and p.y > .5: skim = 0.0
		if not drin and sk.st == Skater.S.GROUND: nass = false
	# Turbostreifen
	turbo_t = maxf(0, turbo_t - dt)
	if sk.st == Skater.S.GROUND:
		for b: Array in data.boost:
			if absf(p.x - b[0]) < 1.15 and absf(p.z - b[2]) < 2.1 and absf(p.y - b[1]) < 1.4:
				if turbo_t <= 0: Sfx.play("turbo", 0); game.combo.add("Turbostreifen", 200, true); game.cam.shake = .3; game.fx.ring(p + Vector3.UP * .5, Color(.4, .95, 1), 3.0)
				turbo_t = 1.2; sk.vel += sk.fwd * maxf(0.0, minf(34.0 * dt, 22.0 - sp)); break
func _splash(p: Vector3, k: float) -> void:
	for i in 2: _puff(p + Vector3(randf_range(-.3, .3), .1, randf_range(-.3, .3)), k)

# ================================================================ Ablauf
func _physics_process(dt: float) -> void:
	super._physics_process(dt); c_cool = maxf(0, c_cool - dt); horn_t = maxf(0, horn_t - dt); _drive_bob(dt); _drive_lift(dt)
	if sk == null or game == null: return
	_drive_car(mb, dt); _drive_car(rp, dt); _race(dt); _fuse_step(dt); _ice_step(dt); _avalanche_step(dt); _men_step(dt)
	if sk.active: _slalom_step(dt); _jump_step(dt); _small_things(dt)

func pusher() -> Array:
	if ride == "mobil": return [mb.p, mb.v, .9]
	if ride == "raupe": return [rp.p, rp.v, 2.0]
	if ride == "sessel" or ride == "bob": return [Vector3(0, -99, 0), Vector3.ZERO, .3]
	return super.pusher()

func _process(dt: float) -> void:
	super._process(dt); var cam3 := get_viewport().get_camera_3d(); var cp := cam3.global_position if cam3 else Vector3.ZERO; var t := Time.get_ticks_msec() * .001; var deep := in_eis(cp); _yeti_step(dt, cp); _tree_step(dt, cp); _powder_step(dt)
	flocken.visible = not deep; flocken.emitting = not deep; flocken.position = cp + Vector3(0, 7.5, 0) + (sk.vel * 1.2 if sk and sk.active else Vector3.ZERO)
	if blitz > 0: blitz = maxf(0, blitz - dt * 2.2); RenderingServer.global_shader_parameter_set("sun_col", SUNC + Vector3(blitz_c.r, blitz_c.g, blitz_c.b) * blitz * .55)
	for i in 3: var at: Vector3 = [mb.p + Vector3.UP * 2.7, rp.p + Vector3.UP * 4.6, bobn.position + Vector3.UP * 2.6][i]; marks[i].visible = ride == "" and not deep and (docked if i == 2 else true) and cp.distance_squared_to(at) < 9000.0; marks[i].position = at + Vector3.UP * absf(sin(t * 3.0)) * .5; marks[i].rotation.y = t * 1.5
	c_lit -= dt
	if c_lit < 0:
		c_lit = .15
		for c: Dictionary in [mb, rp]: if ride == c.id or c.v.length() > .3: _car_lit(c)
		if not docked and cp.distance_to(bobn.position) < 90.0: _lit(bobn, bobn.position + bobn.basis.y); _suns(bobn, bobn.position + bobn.basis.y * 1.4)
		var c0 := chairs[c_i % chairs.size()]; c_i += 1; _lit(c0.n, c0.n.position + Vector3.DOWN * 1.8); c0.n.set_instance_shader_parameter("isun", 1.0)
	var live: bool = game != null and game.mode in ["run", "free"]; gong_t -= dt
	if gong_t < 0 and live: gong_t = randf_range(42, 70); Sfx.play("gong", -8); game.hud.msg(DURCHSAGE.pick_random(), Color(.8, .92, 1))
	for z: String in zones:
		var on := true
		match z:
			"Hoehle": on = deep or cp.z > -40.0 and cp.y < 34.0 and cp.x < 34.0
			"Tunnel": on = deep or cp.distance_squared_to(Vector3(-10, 34, -112)) < 2600.0
			"Gipfel", "Alm", "Park", "Gletscher", "Pipe": on = not deep
		for m: MeshInstance3D in zones[z]: m.visible = on
	for n: String in pzones:
		var m: MeshInstance3D = pzones[n]
		if n.begins_with("PropsHoehle"): m.visible = deep or cp.distance_squared_to(Vector3(-40, 0, 40)) < 900.0
		elif n.begins_with("Baum"): m.visible = not deep or cp.z > -10.0 and not n.contains("Ost")
		elif n.begins_with("PropsGipfel") or n.begins_with("PropsAlm"): m.visible = not deep
var c_i := 0

const SEILE := {"Regenbogenrail": "Regenbogen komplett"}
var g_rail: Rail
var g_a := 0.0
var g_b := 0.0
var g_ok := false
func check(g: Node) -> void:
	for q: Array in [["race", "race_best"], ["bob", "bob_best"], ["slalom", "sl_best"], ["flug", "jump_best"]]: if float(get(q[1])) <= 0 and g.extra.has(q[0]): set(q[1], float(g.extra[q[0]]))
	if sk.st == Skater.S.GRIND:
		if sk.rail != g_rail: g_rail = sk.rail; g_a = sk.rail_d; g_b = sk.rail_d; g_ok = false
		g_a = minf(g_a, sk.rail_d); g_b = maxf(g_b, sk.rail_d)
		if not g_ok and SEILE.has(g_rail.name) and g_b - g_a > g_rail.length * .72:
			g_ok = true
			for i in data.gaps.size(): if data.gaps[i].name == SEILE[g_rail.name]: g.gap_done(i)
	else: g_rail = null

func sounds(live: bool) -> void:
	var c: Vector3 = game.cam.global_position; var q := 1.0 if live or game.mode == "title" else 0.0; var ein := 1.0 if outside(c) > .4 else .35
	Sfx.loop("mobil", (.85 if ride == "mobil" else 0.0) * q, .60 + mb.v.length() * .040 + (.22 if mb.air else 0.0)); Sfx.loop("raupe", (.85 if ride == "raupe" else 0.0) * q, .80 + rp.v.length() * .035)
	var bn := clampf(1.0 - c.distance_to(bobn.position) / 40.0, 0, 1); Sfx.loop("bob", bn * bn * clampf(tv / 16.0, 0, 1) * q if not docked and td > _ti("drop") - 6.0 else 0.0, .70 + tv * .020); Sfx.loop("kette", bn * bn * .55 * q if not docked and td < _ti_a("lift", 1) and td > _ti("dock") else 0.0)
	Sfx.loop("seilbahn", (.6 if ride == "sessel" else clampf(1.0 - c.distance_to(Vector3(28, 3, 14)) / 22.0, 0, 1) * .35) * q * ein, .8 + ch_v * .03)
	Sfx.loop("lawine", (clampf(1.25 - absf(c.z - law.z) / 70.0, .15, 1) if law.st == 1 else (clampf(1.0 - law.t / 3.0, 0, 1) * .6 if law.st == 2 else 0.0)) * q)
	Sfx.loop("wind", clampf((sk.vel.length() - 9.0) / 14.0, 0, 1) * (.75 if sk.st == Skater.S.AIR else .40) * q if ride != "raupe" and sk.st != Skater.S.GRIND else 0.0, .85 + clampf(sk.vel.length() / 60.0, 0, .4))
