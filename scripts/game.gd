extends Node3D
## Spielablauf: Titel, Levelauswahl, 3-Minuten-Run, Ziele, Gaps, Sammeln, Licht am Skater

const RUN := 180.0
var level: Level
@onready var cam: ChaseCam = $Cam
@onready var env: WorldEnvironment = $Env
var hud: Hud
var inp := Controls.new()
var combo := Combo.new()
var sk := Skater.new()
var rig := Rig.new()
var fx := Fx.new()
var farbe := Farbe.new()      ## Farbkleckse und Revier
var umriss: MeshInstance3D   ## Cartoon-Look: Konturen der Welt
const CARTOON_WELTEN := ["halle"]   ## Level mit gemalten Texturen (assets/toon); in den anderen bleibt es beim realen Look
var blob: MeshInstance3D
var mode := "title"           ## title, run, free, over, pause
var prev_mode := "run"
var time := RUN
var goals: Array[Dictionary] = []
var got := {}
var letters := {}
var cash := 0
var broken := 0
var found := {}                ## dauerhaft: „tape:0“, „secret:Vogelnest“, „gap:Torsprung“ …
var floors := {}               ## in diesem Run besuchte Ebenen
var floor_now := ""
var floor_t := 0.0
var clock := 0.0
var gap_a := {}
var gap_cool := {}
var amb := PackedVector3Array()
var sun_vis := 1.0
var expo := 2.2
var count := 0.0
var sun_dir := Vector3(-.284, .703, .652).normalized()
var combo_top := 0
var ended := false
var q_t := 0.0
var q_n := 0
var q_lvl := 0
var q_bad := 0
var q_from := 0.0
var q_hold := 0.0
var shade: SubViewport
var shade_cam: Camera3D
var scale0 := 1.0

func _ready() -> void:
	randomize(); process_mode = Node.PROCESS_MODE_ALWAYS
	level = $Level; sk.level = level; level.sk = sk; level.game = self
	for n: Node in [inp, sk, rig, level, fx, farbe]: n.process_mode = Node.PROCESS_MODE_PAUSABLE
	add_child(inp); sk.combo = combo; sk.inp = inp; add_child(sk); add_child(rig); rig.setup(sk, level); add_child(fx); cam.sk = sk; cam.rig = rig
	sk.event.connect(_event); combo.banked.connect(_banked); combo.lost.connect(_lost); combo.added.connect(_added)
	add_child(farbe); farbe.setup(self); farbe.neues_feld.connect(_feld)
	umriss = MeshInstance3D.new(); var uq := QuadMesh.new(); uq.size = Vector2(2, 2); umriss.mesh = uq; var um := ShaderMaterial.new(); um.shader = load("res://shaders/umriss.gdshader"); um.render_priority = -128; umriss.material_override = um
	umriss.custom_aabb = AABB(Vector3(-1e5, -1e5, -1e5), Vector3(2e5, 2e5, 2e5)); umriss.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; umriss.layers = 1 << 11; cam.cull_mask |= 1 << 11; add_child(umriss); look_setzen()
	hud = Hud.new(); hud.game = self; add_child(hud); amb.resize(6)
	blob = MeshInstance3D.new(); var q := PlaneMesh.new(); q.size = Vector2(1.25, 1.25); var m := ShaderMaterial.new(); m.shader = load("res://shaders/blob.gdshader"); q.material = m; blob.mesh = q; blob.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; add_child(blob)
	_shadow_map(); _load(); _attach(level); hud.show_title()

# ================================================================ Level wechseln
const WORLDS := {halle = "Lokhalle", park = "Freizeitpark Funkeltal", mall = "Einkaufszentrum Miramar", hafen = "Hafen Kap Klabauter", flug = "Flughafen Bodennebel", studio = "Filmstudio Nebelglanz", ski = "Skigebiet Frostnase", raum = "Raumstation Schraube locker", schloss = "Schloss Knarzenstein", kinder = "Kinderzimmer Kuddelmuddel", stadt = "New Fork City"}
const PACKS := {park = 25.2e6, mall = 30.0e6, hafen = 28.9e6, flug = 30.98e6, studio = 35.81e6, ski = 44.89e6, raum = 47.75e6, schloss = 47.53e6, kinder = 34.58e6, stadt = 39.14e6}   ## eigene Pakete: Größe für den Ladebalken
var extra := {}                ## levelspezifischer Stand (Bestzeit …)
var world := "halle"
var worlds := {}               ## gespeicherter Stand je Level: got, score, combo, found
var busy := false
var loading_id := ""

## Look: real oder Cartoon (Optionen). Cartoon gibt es nur in Leveln mit gemalten Texturen. Zum Testen: -- cartoon
func look_setzen() -> void:
	if umriss == null: return
	var an: bool = (Opt.look == 1 or OS.get_cmdline_user_args().has("cartoon")) and world in CARTOON_WELTEN
	RenderingServer.global_shader_parameter_set("cartoon", 1.0 if an else 0.0); umriss.visible = an

## Sichtbare Flächen ohne Kollision (gefunden und gebacken von tests/luft): beim Laden als fester Körper dazu, damit man nicht mehr hindurchfährt
func _luft() -> void:
	var p := "res://assets/luft_%s.bin" % world
	if not FileAccess.file_exists(p) or level.has_node("Luft") or OS.has_environment("OHNE_LUFT"): return   # OHNE_LUFT=1: zum Vergleich in Tests
	var f := FileAccess.get_file_as_bytes(p).to_float32_array(); var fa := PackedVector3Array(); fa.resize(f.size() / 3)
	for i in fa.size(): fa[i] = Vector3(f[i * 3], f[i * 3 + 1], f[i * 3 + 2])
	var b := StaticBody3D.new(); b.name = "Luft"; b.set_meta("surf", "metal"); var cs := CollisionShape3D.new(); var sh := ConcavePolygonShape3D.new(); sh.backface_collision = true; sh.set_faces(fa); cs.shape = sh; b.add_child(cs); level.add_child(b)

func _attach(l: Level) -> void:
	level = l; l.process_mode = Node.PROCESS_MODE_PAUSABLE; sk.level = l; l.sk = sk; l.game = self; goals = l.goals(); sk.snow = l.snow(); rig.set_snow(sk.snow); sun_dir = l.sun_dir(); l.env_setup(env.environment)
	if not l.lift_msg.is_connected(_lift_msg): l.lift_msg.connect(_lift_msg)
	_luft(); look_setzen()
	shade_cam.look_at_from_position(sun_dir * 2.5, Vector3.ZERO); RenderingServer.global_shader_parameter_set("sh_x", shade_cam.basis.x); RenderingServer.global_shader_parameter_set("sh_y", shade_cam.basis.y)
	var w: Dictionary = worlds.get_or_add(world, {got = {}, score = 0, combo = 0, found = {}}); got = w.got; found = w.found; extra = w.get_or_add("extra", {}); best_score = int(w.score); best_combo = int(w.combo); amb.fill(Vector3.ONE * .2)
	Sfx.use(l.tracks(), l.audio_dir()); _sun_items(); fx.warm.call_deferred(l.warm_pos()); cam.level = l; _spawn(false); sk.active = false; cam.title = true
func _lift_msg(t: String) -> void: hud.msg("AUFZUG · %s   (hoch = losfahren)" % t, Color(.7, .9, 1))

## Anderes Level laden; im Browser wird das Paket erst jetzt geholt
func set_world(id: String) -> void:
	if busy or id == world: return
	_save(); combo.reset(); combo_top = 0; busy = true; loading_id = id; hud.loading("Lädt …", 0.0)
	if PACKS.has(id) and not ResourceLoader.exists("res://assets/%s/%s.glb" % [id, "level" if id != "stadt" else "stadt"]):
		if not await _fetch(id + ".pck", PACKS[id]): hud.loading("", -1.0); hud.msg("Laden fehlgeschlagen"); busy = false; hud.show_title(); return
	hud.loading("Baut auf …", 1.0)
	for i in 3: await get_tree().process_frame
	var l: Level
	if id == "park": l = Park.new()
	elif id == "mall": l = Mall.new()
	elif id == "hafen": l = Hafen.new()
	elif id == "flug": l = Flug.new()
	elif id == "studio": l = Studio.new()
	elif id == "ski": l = Ski.new()
	elif id == "raum": l = Raum.new()
	elif id == "schloss": l = Schloss.new()
	elif id == "kinder": l = Kinder.new()
	elif id == "stadt": l = (load("res://scripts/stadt/stadt.gd") as GDScript).new()
	else: l = (load("res://scenes/depot.tscn") as PackedScene).instantiate()
	var old := level; world = id; remove_child(old); old.queue_free(); add_child(l); move_child(l, 0); _attach(l); cam.far = 2600.0 if id == "stadt" else 2400.0 if id == "ski" else (1100.0 if id in ["hafen", "flug"] else 400.0)
	for i in 4: await get_tree().process_frame
	hud.loading("", -1.0); busy = false; loading_id = ""; hud.show_title(); _save()

## Im Browser lädt fetch() selbst: GitHub Pages komprimiert das Paket, damit kommt HTTPRequest nicht zurecht
const FETCH := """(function(u){var p=window.d9pk={n:0,ok:0,b:null};fetch(u).then(async function(r){if(!r.ok)throw r.status;var rd=r.body.getReader(),c=[];for(;;){var x=await rd.read();if(x.done)break;c.push(x.value);p.n+=x.value.length}var b=new Uint8Array(p.n),o=0;c.forEach(function(q){b.set(q,o);o+=q.length});p.b=b;p.ok=1}).catch(function(e){console.log('Paket: '+e);p.ok=-1})})(new URL('%s',location.href).href)"""
func _fetch(file: String, bytes: float) -> bool:
	if not OS.has_feature("web"): return ProjectSettings.load_resource_pack("res://docs/" + file, false)
	JavaScriptBridge.eval(FETCH % ("%s?v=%s" % [file, ProjectSettings.get_setting("application/config/version", "1")]), true); var ok := 0
	while ok == 0:
		await get_tree().process_frame; ok = int(JavaScriptBridge.eval("window.d9pk.ok", true)); hud.loading("Lädt …", clampf(float(JavaScriptBridge.eval("window.d9pk.n", true)) / bytes, 0, .99))
	if ok < 0: return false
	var body: PackedByteArray = JavaScriptBridge.eval("window.d9pk.b", true); JavaScriptBridge.eval("window.d9pk=null", true)
	if body.is_empty(): return false
	var path := "/tmp/" + file; var f := FileAccess.open(path, FileAccess.WRITE)
	if f == null: path = "user://" + file; f = FileAccess.open(path, FileAccess.WRITE)
	if f == null: return false
	f.store_buffer(body); f.close(); return ProjectSettings.load_resource_pack(path, false)

func _spawn(yard: bool) -> void:
	var s: Dictionary = level.data["yard_start" if yard else "start"]; rig.stop_ragdoll(); sk.spawn(Vector3(s.pos[0], s.pos[1], s.pos[2]), Vector3(s.dir[0], 0, s.dir[2]))

func start(free: bool) -> void:
	get_tree().paused = false; mode = "free" if free else "run"; time = RUN; ended = false; combo.reset(); farbe.leeren(); sk.reset_stats(); level.reset(); letters.clear(); cash = 0; broken = 0; floors.clear(); floor_now = ""; clock = 0.0; sk.boost.clear(); gap_a.clear(); gap_n.clear(); combo_top = 0; _spawn(false); cam.snap(); sk.active = true; inp.enabled = true; count = 0; hud.start_run(); Sfx.play("horn", -8)
	if Sfx.music_on and not Sfx.music.playing: Sfx.next_track()
	if not Sfx.track_changed.is_connected(hud.song): Sfx.track_changed.connect(hud.song)
	if Sfx.track >= 0 and Sfx.music.playing: hud.song(Sfx.now())
	if free: level.open_gate()

## Level für die Auswahl; die Stadt hat ihren eigenen Menüpunkt
func levels() -> Array: return WORLDS.keys().filter(func(k: String) -> bool: return k != "stadt")
func abenteuer() -> void:
	if world != "stadt": await set_world("stadt")
	if world == "stadt": start(true)
func pause(on: bool) -> void:
	if on and mode in ["run", "free"]: prev_mode = mode; mode = "pause"; get_tree().paused = true; Sfx.quiet(); hud.show_pause()
	elif not on and mode == "pause": mode = prev_mode; get_tree().paused = false; hud.hide_menu()

func to_title() -> void:
	if level.abenteuer(): level.gesch.sichern(); level.lebt = false
	get_tree().paused = false; mode = "title"; sk.active = false; cam.title = true; Sfx.quiet(); hud.show_title()

func _over() -> void:
	mode = "over"; sk.active = false; Sfx.quiet(); Sfx.play("horn", -6); _save(); hud.show_over()

func done(id: String) -> void:
	for g in goals:
		if g.id == id and not got.has(id):
			got[id] = true; hud.goal(g.text); Sfx.punch(6); Sfx.play("goal"); _save()

func _process(dt: float) -> void:
	if mode in ["run", "free"]:
		if mode == "run" and not ended:
			var o := int(time); time = maxf(0, time - dt)
			if time < 10 and int(time) != o: Sfx.play("beep", -4)
			if time <= 0: ended = true; hud.msg("ZEIT!", Color(1, .75, .2))
		if ended and (not combo.active() and sk.st in [Skater.S.GROUND, Skater.S.BAIL]) or ended and sk.st == Skater.S.RIDE and (sk.ride_t > 60 or not level.on_track()): _over()
		clock += dt; combo.tick(dt); combo.boost = 2.0 if sk.has("X2") else 1.0; sk.hold = level.holds()
		_pick(); _gaps(); _check(); _places(dt)
	_light(dt); _audio(); _quality(dt); _sparks()
	_expo(dt)

func _expo(dt: float) -> void:
	# Auge gewöhnt sich beim Wechsel drinnen <-> draußen an die Helligkeit
	var e := level.eye(cam.global_position); expo = lerpf(expo, e[0], 1.0 - exp(-dt * 2.6)); env.environment.tonemap_exposure = expo; env.environment.fog_density = e[1]; (env.environment.sky.sky_material as ShaderMaterial).set_shader_parameter("lift", e[2])

func _light(dt: float) -> void:
	var c: Vector3 = (rig.rag_center() if rig.rag_on else sk.vis()[0] + sk.up * .8); var a := level.ambient(c); var k := 1.0 - exp(-dt * 10.0)
	var yd := level.outside(c)
	for i in 6:
		var y := maxf(a[i].dot(Vector3(.3, .5, .2)), 1e-4); amb[i] = amb[i].lerp(a[i] * lerpf(2.8 * pow(y, -.30), 3.1, yd) + Vector3(.03, .029, .027), k)
	for i in 6: RenderingServer.global_shader_parameter_set(["amb_px", "amb_nx", "amb_py", "amb_ny", "amb_pz", "amb_nz"][i], amb[i])
	var v := 0.0
	for o: Vector3 in [Vector3.ZERO, Vector3(.15, .4, 0), Vector3(-.15, -.3, 0)]:
		if _sunny(c + o): v += 1.0 / 3
	shade_cam.position = c + sun_dir * 2.5; RenderingServer.global_shader_parameter_set("sh_c", c)
	sun_vis = lerpf(sun_vis, v, 1.0 - exp(-dt * 16.0)); RenderingServer.global_shader_parameter_set("sun_vis", sun_vis)
	var g := sk.ray(c + Vector3.UP * .2, c - Vector3.UP * 5) if sk.up.y > .5 else sk.ray(c, c - sk.up * 3)
	blob.visible = not g.is_empty()
	if g:
		var n: Vector3 = g.normal; blob.position = g.position + n * .012; var x := n.cross(Vector3(.1, .2, 1)).normalized(); blob.basis = Basis(x, n, x.cross(n)); var d: float = c.distance_to(g.position); (blob.mesh as PlaneMesh).material.set_shader_parameter("k", clampf(.72 - (d - .8) * .22, .06, .72) * (1.0 - .55 * sun_vis) * (.55 if sk.snow else 1.0)); (blob.mesh as PlaneMesh).material.set_shader_parameter("ton", Color(.02, .06, .17) if sk.snow else Color.BLACK); blob.scale = Vector3.ONE * clampf(.9 + (d - .8) * .12, .85, 1.5)

## Kleine Tiefenkarte: nur Skater und Board, aus Sicht der Sonne (Ebene 10)
func _shadow_map() -> void:
	shade = SubViewport.new(); shade.size = Vector2i(512, 512); shade.render_target_update_mode = SubViewport.UPDATE_ALWAYS; shade.positional_shadow_atlas_size = 0; shade.msaa_3d = Viewport.MSAA_DISABLED; add_child(shade)
	shade_cam = Camera3D.new(); shade_cam.projection = Camera3D.PROJECTION_ORTHOGONAL; shade_cam.size = 5.0; shade_cam.near = .02; shade_cam.far = 5.0; shade_cam.cull_mask = 1 << 9
	var e := Environment.new(); e.background_mode = Environment.BG_COLOR; e.background_color = Color.WHITE; shade_cam.environment = e; shade.add_child(shade_cam)
	shade_cam.look_at_from_position(sun_dir * 2.5, Vector3.ZERO); shade_cam.current = true
	RenderingServer.global_shader_parameter_set("sh_x", shade_cam.basis.x); RenderingServer.global_shader_parameter_set("sh_y", shade_cam.basis.y); RenderingServer.global_shader_parameter_set("sh_map", shade.get_texture())
	var sm := ShaderMaterial.new(); sm.shader = load("res://shaders/tiefe.gdshader")
	for n: Node3D in [rig.body, rig.board]:
		for mi: MeshInstance3D in n.find_children("*", "MeshInstance3D", true, false):   # Schattenfiguren: gleiche Netze am selben Skelett, für die Spielkamera unsichtbar
			if String(mi.name).left(4) in ["Eyes", "Eyel", "Eyeb"]: continue
			var q := MeshInstance3D.new(); q.mesh = mi.mesh; q.skin = mi.skin; q.transform = Transform3D.IDENTITY; q.custom_aabb = mi.custom_aabb; q.layers = 1 << 9; q.material_override = sm; mi.add_child(q); q.skeleton = q.get_path_to(rig.skel) if mi.skin else NodePath()
	cam.cull_mask &= ~(1 << 9)

## Direkte Sonne? Glas und unsichtbare Grenzen liegen auf Ebene 2 und zählen nicht
func _sunny(p: Vector3) -> bool:
	var sd := level.sonne_da(p)
	if sd >= 0: return sd == 1
	var q := PhysicsRayQueryParameters3D.create(p, p + sun_dir * 45, 1); q.hit_back_faces = true; return get_world_3d().direct_space_state.intersect_ray(q).is_empty()

func _audio() -> void:
	var sp := sk.speed(); var live := mode in ["run", "free"]; var gr := live and sk.st == Skater.S.GROUND and sp > .25; var sf := "roll_asphalt" if sk.surf == "asphalt" else ("roll_wood" if sk.surf in ["wood", "ramp_wood"] else ("roll_metal" if sk.surf == "metal" else ("roll_schnee" if sk.surf in ["snow", "ramp_snow"] else ("roll_eis" if sk.surf in ["ice", "ramp_ice"] else "roll_concrete"))))
	for n: String in ["roll_concrete", "roll_wood", "roll_asphalt", "roll_metal", "roll_schnee", "roll_eis"]: Sfx.loop(n, clampf(sp / 11.0, .05, 1) * .95 if gr and n == sf else 0.0, .70 + sp / 20.0)
	var gn := ""
	if live and (sk.st == Skater.S.GRIND or sk.st == Skater.S.WALL): gn = "grind_wood" if sk.st == Skater.S.WALL else ("grind_ledge" if sk.rail.kind == "ledge" else ("grind_wood" if sk.rail.kind == "wood" else "grind_metal"))
	for n: String in ["grind_metal", "grind_ledge", "grind_wood"]: Sfx.loop(n, .80 if n == gn else 0.0, .82 + sp / 26.0)
	Sfx.loop("lift", .8 * clampf(1.0 - sk.position.distance_to(level.lift_body.position) / 22.0, 0, 1) if live and level.lift_body and level.lift_busy else 0.0)
	var a := level.ambience(cam.global_position)
	for n: String in Sfx.AMB: amb_v[n] = lerpf(amb_v.get(n, 0.0), a.get(n, 0.0) if mode != "pause" else 0.0, .05); Sfx.loop(n, amb_v[n])
	level.sounds(live)
var amb_v := {}

const POWER := {X2 = ["DOPPELTE PUNKTE", 20.0], Turbo = ["TURBO", 14.0], Jump = ["MONDSPRUNG", 16.0], Balance = ["PERFEKTE BALANCE", 18.0]}
func _pick() -> void:
	var c: Vector3 = sk.position + sk.up * .7
	if sk.st == Skater.S.BAIL: return
	for p in level.pickups:
		if p.taken or absf(c.y - p.pos.y) > 1.6 or c.distance_squared_to(p.pos) > (1.95 if p.kind == "cash" else 1.8): continue
		p.taken = true; p.node.visible = true; var pc: Color = level.RIM[p.kind]; fx.burst(p.pos, pc); fx.ring(p.pos, pc, 2.6 if p.kind != "cash" else 1.6)
		match p.kind:
			"letter":
				letters[p.letter] = true; Sfx.play("letter"); hud.letter(); _bonus(250); var wd := level.word()
				if letters.size() == wd.length(): done("letters"); _bonus(5000); hud.msg("-".join(wd.split("")) + " KOMPLETT  +5.000", Color(1, .75, .2))
			"ticket", "teddy", "apfel", "tape", "wheel", "can", "vhs", "ente", "becher", "flasche", "anker", "fisch", "ausweis", "flieger", "saft", "rolle", "mops", "popcorn", "kugel", "yeti", "lebkuchen", "kristall", "glibber", "tube", "fleder", "schaedel", "kuerbis", "quietsch", "gstein", "murmel": var f: Array = FINDS[p.kind]; Sfx.play(f[0]); _collect(p.kind, p.letter, f[1], f[2])
			"cash":
				cash += 1; Sfx.play("cash", -4, 1.0 + minf(cash_run, 12) * .035); cash_run += 1; cash_t = 2.0; _bonus(50); _collect("cash", p.letter, "", 0)
				hud.msg("%d € · %d/%d" % [cash * 50, count_of("cash"), total_of("cash")], Color(.7, 1, .6))
			"clock":
				Sfx.play("clock"); p.back = 45.0
				if mode == "run": time += 15.0; hud.msg("+15 SEKUNDEN", Color(1, .5, .4))
				else: _bonus(300); hud.msg("STOPPUHR  +300", Color(1, .5, .4))
			_:
				Sfx.play("power"); p.back = 35.0; sk.boost[p.kind] = POWER[p.kind][1]; hud.msg(POWER[p.kind][0] + "!", pc.lerp(Color.WHITE, .3)); cam.shake = .3
## Sammelobjekte: Klang, Name, Punkte
const FINDS := {quietsch = ["can", "QUIETSCHEENTE", 1000], gstein = ["wheel", "GOLDBAUSTEIN", 2500], murmel = ["tape", "GLASMURMEL", 500], fleder = ["tape", "PLÜSCHFLEDERMAUS", 1000], schaedel = ["wheel", "GOLDSCHÄDEL", 2500], kuerbis = ["can", "KÜRBISLATERNE", 500], kristall = ["tape", "DATENKRISTALL", 1000], glibber = ["wheel", "GOLDGLIBBER", 2500], tube = ["can", "ASTROTUBE", 500], kugel = ["tape", "SCHNEEKUGEL", 1000], yeti = ["wheel", "GOLDYETI", 2500], lebkuchen = ["can", "LEBKUCHEN", 500], rolle = ["tape", "FILMROLLE", 1000], mops = ["wheel", "GOLDENER MOPS", 2500], popcorn = ["can", "POPCORN", 500], ausweis = ["tape", "REISEPASS", 1000], flieger = ["wheel", "GOLDFLIEGER", 2500], saft = ["can", "TOMATENSAFT", 500], flasche = ["tape", "FLASCHENPOST", 1000], anker = ["wheel", "GOLDANKER", 2500], fisch = ["can", "CLOWNFISCH", 500], ticket = ["tape", "FREIFAHRT", 1000], teddy = ["wheel", "GOLDTEDDY", 2500], apfel = ["can", "LIEBESAPFEL", 500], tape = ["tape", "MIXTAPE", 1000], wheel = ["wheel", "GOLDROLLE", 2500], can = ["can", "SPRAYDOSE", 500], vhs = ["tape", "VIDEOKASSETTE", 1000], ente = ["wheel", "GOLDENTE", 2500], becher = ["can", "SLUSH-BECHER", 500]}
var cash_run := 0
var cash_t := 0.0

func _bonus(n: int) -> void: combo.score += n * (2 if sk.has("X2") else 1)

func count_of(kind: String) -> int:
	var n := 0
	for k: String in found: n += int(k.begins_with(kind + ":"))
	return n
func total_of(kind: String) -> int: return level.data[Level.key_of(kind)].size()

## Dauerhafter Fund fürs Album
func _collect(kind: String, id: String, label: String, pts: int) -> void:
	var k := kind + ":" + id; var fresh := not found.has(k); found[k] = true
	if pts: _bonus(pts if fresh else pts / 5)
	if label != "": hud.msg("%s %d/%d  +%d" % [label, count_of(kind), total_of(kind), pts if fresh else pts / 5], Color(1, .82, .35))
	if fresh:
		for g in goals:
			if g.get("kind", "") == kind and count_of(kind) >= total_of(kind): done(g.id)
		if kind != "cash": _save()

func _places(dt: float) -> void:
	cash_t -= dt
	if cash_t < 0: cash_run = 0
	if sk.st == Skater.S.BAIL or (sk.st == Skater.S.RIDE and level.on_track()): return
	var f := level.floor_of(sk.position); floor_t = floor_t + dt if f == floor_now else 0.0
	if f != floor_now and sk.st in [Skater.S.GROUND, Skater.S.RIDE]:
		floor_now = f; hud.floor_name(level.floors()[f]); level.floor_entered(self, f)
		if level.counts_as_floor(f) and not floors.has(f):
			if not floors.is_empty(): _bonus(500)
			floors[f] = true
			if floors.size() == level.floor_count(): done("floors"); _bonus(5000); hud.msg("ALLE %d EBENEN  +5.000" % level.floor_count(), Color(1, .75, .2)); Sfx.play("goal")
	level.floor_stay(self, f)
	if sk.st == Skater.S.GROUND or sk.st == Skater.S.GRIND:
		for q: Dictionary in level.data.secrets:
			if _in(q.b) and not found.has("secret:" + q.name):
				Sfx.play("secret"); _collect("secret", q.name, "GEHEIMORT: " + q.name.to_upper(), 2000); fx.ring(sk.position + Vector3.UP, Color(.7, .4, 1), 4.0)

func _in(b: Array) -> bool:
	var p := sk.position; return p.x > b[0][0] and p.y > b[0][1] - .05 and p.z > b[0][2] and p.x < b[1][0] and p.y < b[1][1] and p.z < b[1][2]

var _was_air := false
var gap_n := {}
var oob_t := -9999
var oob_p := Vector3.ZERO
func _gaps() -> void:
	var air := sk.st in [Skater.S.AIR, Skater.S.VERT]; var now := Time.get_ticks_msec()
	if air and not _was_air:
		gap_a.clear()
		for i in level.data.gaps.size():
			var g: Dictionary = level.data.gaps[i]
			if g.get("ride", false) != sk.launch_ride or g.has("special"): continue
			if g.get("rail", false) and not sk.launch_rail and g.name != "Halfpipe-Ausstieg": continue
			if _in(g.a): gap_a[i] = "b"
			elif g.both and _in(g.b): gap_a[i] = "a"
	elif _was_air and not air and sk.st != Skater.S.BAIL:
		for i: int in gap_a:
			var g: Dictionary = level.data.gaps[i]
			if g.name == "Halfpipe-Ausstieg" and sk.st != Skater.S.GRIND: continue
			if _in(g[gap_a[i]]) and now - gap_cool.get(i, -9999) > 2500:
				gap_done(i)
	_was_air = air

## Gap geschafft: Punkte (bei Wiederholung weniger), Album, zugehöriges Ziel
func gap_done(i: int) -> void:
	var g: Dictionary = level.data.gaps[i]; var rep: int = gap_n.get(i, 0); gap_n[i] = rep + 1; var gp: float = g.pts * [1.0, .6, .3, .1][mini(rep, 3)]; gap_cool[i] = Time.get_ticks_msec(); combo.add(g.name, gp, true); hud.gap(g.name, int(gp)); Sfx.play("gap"); _collect("gap", g.name, "", 0)
	if sk.st == Skater.S.GROUND: sk.grace = maxf(sk.grace, .16)
	var gg := level.gap_goals()
	if gg.has(g.name): done(gg[g.name])

func _check() -> void:
	for g in goals:
		if g.has("sc") and combo.score >= g.sc: done(g.id)
	level.check(self)

const TIER := [[500, "SAUBER"], [2000, "STARK"], [5000, "FETT"], [12000, "BRUTAL"], [30000, "WAHNSINN"], [80000, "LEGENDÄR"]]
const PENTA := [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24]
func _added(g: bool) -> void:
	# jeder weitere Trick der Combo klingt einen Ton höher
	hud.pop(); Sfx.play("trick", -9.0 if g else -6.0, pow(2.0, PENTA[mini(combo.items.size() - 1, 10)] / 12.0))

func _banked(p: int, _b: int, m: int, _t: String) -> void:
	var w := ""
	for t: Array in TIER:
		if p >= t[0]: w = t[1]
	var plus := int(p * farbe.aufschlag()); combo.score += plus   # Revier: +5 % je markiertem Feld
	hud.banked(p + plus, w); combo_top = maxi(combo_top, p)
	if p < 1500: Sfx.play("bank_1", -7.0 if p < 500 else -3.0, 1.0 + minf(m - 1, 4) * .04)
	elif p < 12000: Sfx.punch(5); Sfx.play("bank_2", -2); Sfx.play("crowd_1" if p < 5000 else "crowd_2", -7 if p < 5000 else -4, randf_range(.96, 1.05))
	else: Sfx.punch(8); Sfx.play("bank_3", 1); Sfx.play("crowd_3", -2, randf_range(.97, 1.03)); cam.shake = .5
	if p >= 5000: rig.on_event("cheer", p >= 20000); var c := sk.position + sk.up * .9; fx.burst(c, Color(1, .75, .25)); fx.ring(c, Color(1, .75, .25), 3.6)
	if p >= 20000: done("combo")
	if p >= 75000: done("combo2")

## Neues Feld im Revier: Punkte sofort, bei runden Zahlen eine Meldung
func _feld(n: int, _p: Vector3) -> void:
	_bonus(150); hud.rev_zeit = Time.get_ticks_msec() * .001
	if n in [5, 10, 20, 30, 40, 50, 60]: hud.msg("REVIER %d  ·  COMBOS +%d %%" % [n, int(round(farbe.aufschlag() * 100.0))], Color("ff2d95"))


func _lost(p: int) -> void:
	hud.lost()
	if p >= 1500: Sfx.punch(5); Sfx.play("ooh", -3, randf_range(.95, 1.05))

func _sparks() -> void:
	var on := sk.st == Skater.S.GRIND and sk.rail.kind != "wood" and sk.speed() > 2.0 and not get_tree().paused
	fx.grind(on, sk.vis()[0] + Vector3.UP * .03, sk.vel); fx.lux = clampf((amb[2].x + amb[2].y + amb[0].x + amb[4].x) * .30, .12, 1.6)

func _event(k: String, v: Variant) -> void:
	rig.on_event(k, v)
	match k:
		"ride": hud.msg(level.ride_hint(), Color(1, .85, .4)); cam.shake = .3
		"leap": hud.msg("ABSPRUNG!", Color(1, .7, .3)); cam.shake = .6; Sfx.play("crowd_2", -4)
		"land":
			if float(v) > 7: cam.shake = .6
			if float(v) > 2: fx.dust(sk.position + sk.up * .06, clampf(float(v) / 7.0, .25, 1.0))
		"landed":
			if v: Sfx.play("clean", -5, randf_range(.97, 1.04))
		"revert": fx.dust(sk.position + sk.up * .06, .8)
		"bail": rig.start_ragdoll(sk.vel); cam.shake = 1.0; hud.bail()
		"recover": sk.get_up(v, rig.f_dir if rig.fph == Rig.F.RUN else -rig.up_to.basis.z); rig.stop_ragdoll(); cam.fy = cam.foc.y
		"thud":
			fx.dust(v[0], clampf(v[1] / 7.0, .2, 1.0)); cam.shake = maxf(cam.shake, clampf(v[1] / 9.0, 0, .9))
		"vent": hud.msg(String(v).to_upper(), Color(.6, .9, 1)); fx.dust(sk.position, 1.0); cam.shake = .5
		"oob":
			if Time.get_ticks_msec() - oob_t < 2500 and oob_p.distance_to(sk.safe_p) < 6.0: var st0: Array = level.data.start.pos; sk.safe_p = Vector3(st0[0], st0[1], st0[2])   # zweimal kurz hintereinander gefallen: zurück an den Start
			oob_t = Time.get_ticks_msec(); oob_p = sk.safe_p
			var sp := sk.safe_p; var fd := sk.fwd; var zur := Vector3(sp.x - sk.position.x, 0, sp.z - sk.position.z)
			if world in ["hafen", "flug"] and zur.length() > .3: fd = zur.normalized()   # vom Wasser weg blicken, sonst rollt man gleich wieder hinein
			if level.abenteuer(): level.zurueck(); return
			rig.stop_ragdoll(); sk.spawn(sp, Vector3(fd.x, 0, fd.z) if Vector2(fd.x, fd.z).length() > .1 else Vector3.RIGHT); cam.snap(); combo.fail()
		"special": hud.special(String(v)); cam.shake = .5
		"crate" when level.crate_event(self): pass
		"crate":
			broken += 1; hud.msg("KISTE %d/10" % broken, Color(1, .85, .5)); combo.add("Kleinholz", 100, true); sk.grace = maxf(sk.grace, .2) if sk.st == Skater.S.GROUND else sk.grace
			if broken >= 10: done("crates")
		"sloppy": hud.msg("wacklig", Color(1, .6, .4))

func _save() -> void:
	best_score = maxi(best_score, combo.score); best_combo = maxi(best_combo, combo_top); worlds[world] = {got = got, score = best_score, combo = best_combo, found = found, extra = extra}; var f := FileAccess.open("user://depot9.json", FileAccess.WRITE)
	if f: f.store_string(JSON.stringify({worlds = worlds}))
var best_score := 0
var best_combo := 0
func _load() -> void:
	if not FileAccess.file_exists("user://depot9.json"): return
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string("user://depot9.json"))
	if not d is Dictionary: return
	if d.has("worlds"): worlds = d.worlds
	else: worlds = {halle = {got = d.get("got", {}), score = d.get("score", 0), combo = d.get("combo", 0), found = d.get("found", {})}}   # Stand aus älteren Versionen

## Passt die Auflösung an, wenn das Gerät nicht mitkommt. Bringt eine Stufe nichts (Browser drosselt, Prozessor bremst), geht es zurück
func _quality(dt: float) -> void:
	if not OS.has_feature("web"): return
	var v := get_viewport(); var w := DisplayServer.window_get_size(); var s0 := minf(1.0, sqrt(2.6e6 / maxf(1.0, w.x * w.y)))   # höchstens rund 2,6 Megapixel
	if not is_equal_approx(s0, scale0): scale0 = s0; _apply_quality(v)
	if mode == "pause": return
	q_t += dt; q_n += 1; q_hold -= dt
	if q_t < 2.5: return
	var fps := q_n / q_t; q_t = 0; q_n = 0
	if fps < 9: q_bad = 0; q_from = 0.0; return   # Tab im Hintergrund: der Browser drosselt selbst
	if q_from > 0.0:   # Wirkung der letzten Stufe prüfen
		if fps < q_from * 1.08 and fps < 52: q_lvl -= 1; q_hold = 45.0; _apply_quality(v)
		q_from = 0.0; return
	if Opt.gfx != 0: return
	q_bad = q_bad + 1 if fps < 52 else 0
	if q_bad >= 2 and q_lvl < 4 and q_hold <= 0: q_bad = 0; q_from = fps; q_lvl += 1; _apply_quality(v)

## Einstellung „Grafik“: automatisch, schön, schnell
func apply_gfx() -> void: q_lvl = [0, 0, 3][Opt.gfx]; q_bad = 0; q_from = 0.0; q_hold = 0.0; _apply_quality(get_viewport())

func _apply_quality(v: Viewport) -> void:
	v.scaling_3d_scale = scale0 * [1.0, .82, .68, .56, .46][q_lvl]; v.msaa_3d = Viewport.MSAA_2X if q_lvl < 3 else Viewport.MSAA_DISABLED; env.environment.glow_enabled = q_lvl < 4

## Einmalig: Welche Kisten und Sammelobjekte liegen in direkter Sonne?
func _sun_items() -> void:
	await get_tree().physics_frame; await get_tree().physics_frame
	for a: Array in [level.crates, level.pickups]:
		for c: Dictionary in a:
			var p: Vector3 = c.pos + Vector3.UP * (.55 if c.has("body") else 0.0); var v := 1.0 if _sunny(p) else 0.0; var n: Node3D = c.node if c.has("body") else c.mesh
			for m: Node in ([n] if n is MeshInstance3D else n.get_children()): (m as MeshInstance3D).set_instance_shader_parameter("isun", v)
