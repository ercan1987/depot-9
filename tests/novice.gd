extends Node
## Anfänger-Fahrer: drückt ungenau wie ein Mensch und misst, wie oft Tricks gelingen
var m: Node3D
var sk: Skater
var res := {}
func b(d := {}) -> void:
	var e := d.duplicate(); e.x = 1; m.inp.bot = e
func wait(t: float) -> void:
	for i in int(t * 120): await get_tree().physics_frame
func _ready() -> void:
	seed(5); m = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; m.start(true); sk = m.sk
	var cnt := {bail = 0, bank = 0, pts = 0, multi = 0, grind = 0}
	sk.event.connect(func(k: String, _v: Variant) -> void:
		if cnt.has(k): cnt[k] += 1)
	m.combo.banked.connect(func(p: int, _b: int, mu: int, _t: String) -> void:
		cnt.bank += 1; cnt.pts += p
		if mu > 1: cnt.multi += 1)
	# --- Halfpipe: 8 s fahren, pro Wand ein Trick
	var air := 0.0; var out := 0; var n := 40; var tries := 0; var up_t := 0.0
	for i in n:
		sk.spawn(Vector3(0, .02, randf_range(12.5, 15.5)), Vector3([-1, 1].pick_random(), 0, randf_range(-.2, .2))); sk.vel = sk.fwd * 5.0; b({jump = true}); var t := 0.0; var rel := randf_range(.6, 2.5); var phase := 0; var c := 0.0; var btn := "flip"; var d := Vector2.ZERO; var left := false
		while t < 8.0:
			await get_tree().physics_frame; t += 1.0 / 120
			if sk.st == Skater.S.VERT: air += 1.0 / 120
			if sk.position.z < 9.5 or sk.position.z > 18.5: left = true
			if phase == 0 and sk.st == Skater.S.GROUND and sk.up.y < .97 and sk.vel.y > 1 and sk.position.y > rel: phase = 1; c = 0; b(); btn = ["flip", "grab"].pick_random(); d = [Vector2.ZERO, Vector2(1, 0), Vector2(-1, 0), Vector2(0, 1), Vector2(0, -1)].pick_random(); up_t = randf_range(.08, .35); tries += 1
			elif phase == 1:
				c += 1.0 / 120
				if c > up_t: phase = 2; c = 0; b({btn: true, "dir": d})
			elif phase == 2:
				c += 1.0 / 120
				if c > (.18 if btn == "flip" else .4): phase = 3; b()
			elif phase == 3 and sk.st == Skater.S.GROUND and sk.up.y > .9: phase = 0; rel = randf_range(.6, 2.5); b({jump = true})
			if left: break
		if left: out += 1
	print("HALFPIPE Tricks versucht %d, gelandet %d, Stürze %d, rausgefallen %d/%d, Punkte %d, Luftzeit je Trick %.2f s" % [tries, cnt.bank, cnt.bail, out, n, cnt.pts, air / maxf(tries, 1)])
	# --- Flat: Ollie + Trick
	for k: String in cnt: cnt[k] = 0
	for i in 60:
		sk.spawn(Vector3(-24, .02, randf_range(9.2, 12)), Vector3(1, 0, 0)); sk.vel = sk.fwd * 6.5; b({jump = true}); await wait(randf_range(.12, .5)); b(); await wait(randf_range(.0, .2)); b({["flip", "grab"].pick_random(): true, "dir": [Vector2.ZERO, Vector2(1, 0), Vector2(-1, 0), Vector2(0, 1), Vector2(0, -1), Vector2(1, 1)].pick_random()}); await wait(.2); b(); await wait(1.4)
	print("FLACH    60 Versuche, gelandet %d, Stürze %d" % [cnt.bank, cnt.bail])
	# --- Rail anspringen, ungenau
	for k: String in cnt: cnt[k] = 0
	for i in 60:
		sk.spawn(Vector3(-10.5, .02, 7.4 + randf_range(-.7, .7)), Vector3(1, 0, randf_range(-.12, .12))); sk.vel = sk.fwd * 7.0; b({jump = true}); await wait(randf_range(.35, .75)); b(); await wait(randf_range(.03, .25)); b({grind = true, dir = [Vector2.ZERO, Vector2(1, 0), Vector2(0, 1), Vector2(0, -1)].pick_random()}); await wait(.25); b({grind = true}); await wait(.8); b(); await wait(1.4)
	print("RAIL     60 Versuche, Grinds %d, Stürze %d, gelandet %d" % [cnt.grind, cnt.bail, cnt.bank])
	# --- Combo: Kickflip -> Manual -> Kickflip
	for k: String in cnt: cnt[k] = 0
	for i in 60:
		sk.spawn(Vector3(-24, .02, 10), Vector3(1, 0, 0)); sk.vel = sk.fwd * 7.0; b({jump = true}); await wait(.35); b(); await wait(.06); b({flip = true}); await wait(.12); b(); await wait(randf_range(.12, .45)); b({dir = Vector2(0, -1)}); await wait(randf_range(.06, .16)); b({dir = Vector2(0, 1)}); await wait(.1); b(); await wait(randf_range(.5, .8)); b({jump = true}); await wait(.2); b(); await wait(.05); b({flip = true}); await wait(.1); b(); await wait(1.4)
	print("COMBO    60 Versuche, Combos ab x2: %d, Stürze %d, Punkte %d" % [cnt.multi, cnt.bail, cnt.pts]); get_tree().quit()
