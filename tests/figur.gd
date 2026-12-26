extends Node
## Bilder der Figur im Spiel (braucht ein Fenster). Eigene Kamera schräg vor der Figur, sie folgt auch dem Sturz.
## Aufruf: xvfb-run -a godot --path . --fixed-fps 60 res://tests/figur.tscn -- [alt] [park ...] [nur=a,b] [folge=ollie] [winkel=.75] [nah=3] [hoch=.95] [helm] [werte]
##   ohne folge: ein Bild je Zustand nach /tmp/fig_<name>.jpg; mit folge=<name>: Bildfolge /tmp/fig_<name>_NN.jpg (alle paar Bilder eines)
##   Folgen: anschieben, ollie, flip, grab, kurve, grind, sturz, stehen, manual, fahren, film, gehen (nur mit stadt), helm (nur mit raum)
var m: Node3D
var kam: Camera3D
var winkel := .75
var nah := 3.0
var hoch := .95
var nr := 0
const VOR := Vector2(0, -1)

func _arg(n: String, d: String) -> String:
	for w: String in OS.get_cmdline_user_args(): if w.begins_with(n + "="): return w.substr(n.length() + 1)
	return d

func _ready() -> void:
	m = load("res://scenes/main.tscn").instantiate(); add_child(m)
	for i in 4: await get_tree().process_frame
	var a := OS.get_cmdline_user_args()
	for w: String in ["park", "mall", "hafen", "flug", "studio", "ski", "raum", "schloss", "kinder", "stadt"]:
		if w in a: await m.set_world(w)
	m.start(false); kam = Camera3D.new(); add_child(kam); kam.fov = 40; kam.cull_mask = m.cam.cull_mask
	winkel = float(_arg("winkel", ".75")); nah = float(_arg("nah", "3")); hoch = float(_arg("hoch", ".95"))
	var folge := _arg("folge", ""); var nur := _arg("nur", "").split(",", false)
	if folge != "": await _folge(folge); get_tree().quit(); return
	# [Name des Bildes oder "", Anzahl Bilder bis dahin, Eingabe]; "neu" setzt die Figur zurück an den Start
	var plan := [["neu", 1, {}], ["stehen", 40, {}], ["anschieben1", 14, {dir = VOR}], ["anschieben2", 9, {dir = VOR}], ["fahren", 50, {dir = VOR}], ["kurve", 22, {dir = Vector2(1, -1)}],
		["neu", 36, {dir = VOR}], ["hocken", 20, {dir = VOR, jump = true}], ["ollie1", 6, {dir = VOR}], ["ollie2", 11, {dir = VOR}],
		["neu", 36, {dir = VOR}], ["", 16, {dir = VOR, jump = true}], ["flip", 8, {dir = VOR, flip = true}], ["landung", 30, {dir = VOR}],
		["neu", 36, {dir = VOR}], ["", 16, {dir = VOR, jump = true}], ["grab", 14, {dir = VOR, grab = true}],
		["neu", 36, {dir = VOR}], ["manual", 26, {dir = VOR, man = true}]]
	for st: Array in plan:
		if st[0] == "neu": _start()
		await _lauf(int(st[1]), st[2])
		if st[0] != "" and st[0] != "neu" and (nur.is_empty() or st[0] in nur): await _bild(st[0])
	m.sk._start_grind(m.level.rails[0], 1.0); m.sk.bal = .5; await _lauf(14, {})
	if nur.is_empty() or "grind" in nur: await _bild("grind")
	winkel -= 3.1; _start(); await _lauf(60, {dir = VOR})
	if nur.is_empty() or "hinten" in nur: await _bild("hinten")
	m.sk.bail(); await _lauf(22, {})
	if nur.is_empty() or "sturz" in nur: await _bild("sturz")
	get_tree().quit()

func _start() -> void:
	if m.rig.rag_on: m.rig.stop_ragdoll()
	m.sk.spawn(Vector3(5, .05, -7), Vector3.RIGHT)

func _lauf(n: int, e: Dictionary, name := "", jedes := 0) -> void:
	for i in n:
		m.inp.bot = e if not e.is_empty() else {x = 1}
		await get_tree().process_frame
		if jedes > 0 and i % jedes == 0:
			if "werte" in OS.get_cmdline_user_args(): print("%02d st=%d hocke=%s py=%.2f ziel=%.2f tilt=%.2f tempo=%.1f luft=%.2f land=%.2f y=%.2f" % [nr, m.sk.st, m.sk.crouching, m.rig.p.py, m.rig.t.py, m.rig.p.tilt, m.sk.speed(), m.sk.air_t, m.sk.land_t, m.sk.position.y])
			await _bild("%s_%04d" % [name, nr]); nr += 1

func _folge(f: String) -> void:
	_start()
	match f:
		"stehen": await _lauf(30, {dir = VOR}); await _lauf(60, {dir = Vector2(0, 1)}); await _lauf(336, {dir = Vector2(0, 1)}, f, 24)
		"anschieben": await _lauf(20, {}); await _lauf(84, {dir = VOR}, f, 6)
		"kurve": await _lauf(70, {dir = VOR}); await _lauf(36, {dir = Vector2(1, -1)}, f, 6); await _lauf(48, {dir = Vector2(-1, -1)}, f, 6)
		"ollie": await _lauf(50, {dir = VOR}); await _lauf(18, {dir = VOR, jump = true}, f, 6); await _lauf(108, {dir = VOR}, f, 6)
		"flip": await _lauf(50, {dir = VOR}); await _lauf(16, {dir = VOR, jump = true}); await _lauf(6, {dir = VOR, flip = true}, f, 3); await _lauf(78, {dir = VOR}, f, 6)
		"grab": await _lauf(50, {dir = VOR}); await _lauf(16, {dir = VOR, jump = true}); await _lauf(36, {dir = VOR, grab = true}, f, 6); await _lauf(48, {dir = VOR}, f, 6)
		"manual": await _lauf(60, {dir = VOR}); await _lauf(72, {dir = VOR, man = true}, f, 6)
		"grind": await _lauf(10, {}); m.sk._start_grind(m.level.rails[0], 1.0); await _lauf(84, {}, f, 6)
		"sturz": await _lauf(60, {dir = VOR}); m.sk.bail(); await _lauf(210, {}, f, 15)
		"film":   # alle wichtigen Bewegungen hintereinander, jedes zweite Bild (für ein Video mit 30 Bildern je Sekunde)
			await _lauf(24, {}); await _lauf(96, {dir = VOR}, f, 2); await _lauf(18, {dir = VOR, jump = true}, f, 2); await _lauf(84, {dir = VOR}, f, 2)
			_start(); await _lauf(60, {dir = VOR}); await _lauf(18, {dir = VOR, jump = true}, f, 2); await _lauf(6, {dir = VOR, flip = true}, f, 2); await _lauf(88, {dir = VOR}, f, 2)
			_start(); await _lauf(60, {dir = VOR}); await _lauf(18, {dir = VOR, jump = true}, f, 2); await _lauf(40, {dir = VOR, grab = true}, f, 2); await _lauf(60, {dir = VOR}, f, 2)
			_start(); await _lauf(70, {dir = VOR}); await _lauf(40, {dir = Vector2(1, -1)}, f, 2); await _lauf(50, {dir = Vector2(-1, -1)}, f, 2)
			_start(); await _lauf(60, {dir = VOR})
			for i in 4: m.sk.bal *= .3; await _lauf(20, {dir = VOR, man = true}, f, 2)   # Gleichgewicht halten wie ein Spieler
			_start(); await _lauf(10, {}); m.sk._start_grind(m.level.rails[0], 1.0)
			for i in 4: m.sk.bal *= .3; await _lauf(20, {}, f, 2)
			_start(); await _lauf(60, {dir = VOR}); await _lauf(10, {dir = VOR}, f, 2); m.sk.bail(); await _lauf(230, {}, f, 2)
		"farbe":   # Tricks für Farbkleckse: Ollie-Flip, Manual, Grind, dann stehen bleiben und zurückschauen
			await _lauf(50, {dir = VOR}); await _lauf(16, {dir = VOR, jump = true}); await _lauf(6, {dir = VOR, flip = true}); await _lauf(70, {dir = VOR})
			for i in 3: m.sk.bal *= .3; await _lauf(20, {dir = VOR, man = true})
			await _lauf(40, {dir = VOR}); await _lauf(16, {dir = VOR, jump = true}); await _lauf(30, {dir = VOR, grab = true}); await _lauf(70, {dir = VOR}); await _lauf(1, {dir = VOR}, f, 1)
			_start(); await _lauf(10, {}); m.sk._start_grind(m.level.rails[0], 1.0)
			for i in 3: m.sk.bal *= .3; await _lauf(20, {})
			await _lauf(1, {}, f, 1); print("Felder ", m.farbe.felder.size(), " Kleckse ", m.farbe.nr, " Punkte ", m.combo.score)
		"fahren": await _lauf(40, {}); await _lauf(120, {dir = VOR}, f, 20)
		"gehen": await _lauf(30, {}); await _lauf(78, {dir = VOR}, f, 6)
		"helm": await _lauf(40, {}); await _lauf(1, {}, f, 1); print("expo ", m.expo, " modus ", m.env.environment.tonemap_mode, " weiss ", m.env.environment.tonemap_white)

func _bild(n: String) -> void:
	_kamera(); await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/fig_%s.jpg" % n, .9)

func _process(_dt: float) -> void:
	_kamera()
	if m and m.level and "helm_k" in m.level and "helm" in OS.get_cmdline_user_args(): m.level.helm_k = 1.0   # Glashelm der Raumstation zeigen

func _kamera() -> void:
	if m == null or kam == null or m.sk == null: return
	var v: Array = m.sk.vis(); var f: Vector3 = v[2]; f.y = 0; f = f.normalized(); var seite := f.cross(Vector3.UP).normalized()
	var o: Vector3 = v[0] + Vector3(0, hoch, 0)
	if m.rig.rag_on: o = m.rig.rag_center() + Vector3(0, .35, 0)
	kam.global_position = o + (f * cos(winkel) + seite * sin(winkel)) * nah + Vector3(0, .25, 0); kam.look_at(o); kam.make_current()
