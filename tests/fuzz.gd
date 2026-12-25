extends Node
## Zufallsfahrer: sucht Abstürze, Festhänger und Lücken in der Kollision
const SPP := [[0, 0, 20], [-14, 0, -4], [30, 0, 20], [-24, 0, -20], [10, 0, -30], [-50, 0, 20], [40, 0, -30], [-34, 0, 4], [-32, 5.5, 2], [0, 5.5, -19], [30, 5.5, -18], [-20, 5.5, 0], [-36, 10.7, 4], [-30, 4.9, 26], [24, 12, -19], [47, 24.4, -32], [0, -8, 4], [-36, -8, 6], [30, -8, 5.8], [30, -2.6, -5], [16, .01, 26], [50, 1.1, 12], [18, .3, 17], [27, 2.95, 29], [0, 4.3, 38], [-3, 2.3, -24.8]]
const SP := [[-20, 0, 5], [5, 0, -7], [-26, -8.0, 0], [20, -8.0, 0], [0, -8.0, 9], [0, -7.05, 16], [-12, 5, -17], [20, 5, -17], [-11.8, 5, 5], [11.8, 5, 0], [-15, 8.35, -2], [12, 8.35, -2], [-20, 13.35, 0], [5, 13.35, 0], [24, 13.35, 0], [-10, 9.8, 14], [12, 9.8, -14], [40, 0, 4], [35, -8.0, -16.8]]
const SPM := [[-45, 0, 0], [-10, 0, 13], [30, 0, -13], [-30, 0, -22], [-6, 0, -20], [12, 0, -20], [30, 0, -22], [-40, 0, 20], [-10, 0, 20], [12, 0, 20], [30, 0, 20], [-40, 5, 0], [0, 5, -13], [30, 5, 0], [-40, 5, -22], [20, 5, -20], [-20, 5, 22], [0, 5, 22], [30, 5, 20], [-30, 10, 0], [30, 10, 10], [-30, 11, -20], [0, 10, -20], [-30, 10, 20], [10, 10, 20], [-30, 15, 0], [30, 15, 0], [0, 15, -20], [-30, 20, 0], [30, 20, 14], [0, 23.05, 0], [-20, -5, 0], [10, -5, 20], [30, -5, -14], [59, -5, 0], [59, 5, 9]]
const SPH := [[-56, 0, -6], [-30, -8, -2], [10, -8, 3], [-10, -8, -30], [-12, -8, -45], [-20, 0, -19], [10, 0, -36], [-30, 2.6, -25.7], [-10, 2.6, -32.2], [-28, 7.8, -39], [6, 7.8, -32], [-58, 9, -40], [-30, 0, 15], [8, 0, 16], [-36, 0, 30], [-14, -1, 29], [0, 5, 25], [-34, 5.8, 29], [14, 7.2, 32], [-48, 9.5, 24], [-54, 14, 22], [-54, 17.2, 27], [40, 0, -30], [54, 1.5, -40], [43, 0, -14], [43, 0, -5], [55, 0, 5], [51, 0, 25], [45, 0, 36], [51, 15, 36], [54, 20, 41], [-6, -1.5, 44], [-6, 25, -19], [-8.8, 25, 30]]
const SPS := [[8, 0, 23], [0, 0, 36], [30, 0, 5], [50, 0, 15], [58, 2.8, 12], [47, 0, -40], [-30, 0, 51], [-34, -2.7, 41], [-20, 0, 10], [-37, 0, -3], [-38.5, 0, 23], [-26, 6.6, -3], [-16, 3.4, 3.4], [-26, 3.4, 16.4], [-55, 1, 22], [-50, 9, -9], [-8, 0, -38], [-8, 0, -22], [-39, -2.8, -33], [-24, 0, -27], [-34, 0, -44], [-53, 8, -36], [-30, 8, -20], [10, 0, -27], [30, 0, -26], [30, 1.5, -34], [3, 2.7, -36], [8, 4.7, -46], [18.5, 8, -32], [34, 8, -20], [-38, 16, -30], [-24, 16, -38], [24, 16, -28], [32, 16, -44], [53, 26, -30.6], [49, 26, -39], [0, -8, -30], [14, -8, -40], [30, -8, -24], [42, -8, -41], [20, -8, -13], [12, 10.5, 11], [15, 3.2, 44.7]]
const SPF := [[-20, 0, -7], [-50, 0, -26], [-10, 0, -30], [-48, 0, -40], [2, 0, -46], [-45, 6, -46], [-12, 6, -40], [0, 6, -30], [0, 6, -46], [-46, 16, -46], [-10, 16, -40], [-4, 16, -24], [-42, 16, -23], [17, 26, -29.6], [15, 29.7, -33], [13, 4, -32], [44, 0, -20], [44, 0, -40], [58, 5, -40], [44, 16, -34], [-24, 4.5, 16], [6, 4.5, 16], [-13, 5, 26], [-13, 5, 6], [-20, 9, 16], [-2, 9.4, -8], [45, 0, 36], [36, 0, 25], [31, 0, 14], [-52, 0, 30], [-20, 0, 40], [0, 0, 53], [-56, 0, 0], [56, 0, 0], [-46, -8, -10], [-20, -8, -14], [4, -8, -36], [-20, -8, -34.8], [-8, -8, -24], [20, 0, -20]]
const SPR := [[5.4, 0, 0], [16, 0, 8], [-14, 0, 14], [0, 7, 17], [-17, 7, 0], [0, 15, 17], [17, 15, 0], [-30, 0, 6], [-50, 0, -10], [-37.5, 1.5, 3], [-40, 7, -13.4], [-22, 0, 2], [30, 0, 0], [46, 0, 8], [22.5, 7, 0], [0, 0, -44], [10, 0, -24], [0, 7, -46], [-10, 0, 36], [14, 0, 48], [0, 7, 46], [-12, 0, -26], [0, -8, -22], [20, -8, -30], [44, -8, -43], [50, -8, -24], [8, -9.6, -37], [-41, -3, -37], [-30, 0, -50], [-56, 0, -22], [56, 0, -30], [30, 0, -50], [38, 0, 37], [56, 0, 22], [-30, 0, 30], [-50, 0, 50], [0, 0, 57], [-40, 15, 0], [36, 15, -4], [0, 15, -40], [-14, 15, 37], [12, 15, 46], [-6, 17.4, 32], [0, 26, 10], [-14, 26, -10], [14, 26, 8], [24, 42, -28], [32, 42, -20], [-50, -40, 0], [-14, -40, 3], [20, -40, -3], [50, -40, 3], [0, -40, 0]]
const SPB := [[0, 0, 0], [12, 0, 3], [8, 0, -16.6], [0, 7, -16.3], [22.3, 7, 0], [10, 7, 8.3], [-6, 7, -12], [-14, 0, 7], [-17, -2.3, -6], [-20.6, 0, -20], [-22.3, 7, 0], [-16, 7, -16.5], [-10, 7, -31.5], [0, 0, -26], [16, 0, -30], [0, 7, -21], [10, 7, -26], [10, 15, 3], [0, 15, -20], [-16, 15, 7], [-16, 15, -8], [-16, 15, -28], [15, 15, -26], [15, 24, -25], [14, 34, -29], [0, -2.7, 17.7], [31.7, -2.7, 0], [-31.7, -2.7, -10], [0, -2.7, -41.7], [8, 0, 40], [-28, 0, 36], [-40, 0, 25], [-44, 0, -10], [-38, 0, -48], [0, 0, -50], [47, 0, -14], [47.6, -2.5, -26], [48, 0, 14], [50, 0, 40], [30, 0, 38], [30, 3.5, 30], [30, 3.5, 46], [0, 7, 55], [-59, 7, 0], [59, 7, -20], [0, 7, -55], [51, 4.8, -47.5], [51, 7, 48], [-51, 7, 45], [-49, 14, -45], [40, 7, -10], [-22, -11, -40], [-48, -11, -36], [-46, -11, 0], [-36, -11, -20], [-12, -13, -6], [-20, -11, 6], [12, -11, -10], [0, -11, -30], [23, -11, 0], [0, -40, 0], [10, -36.6, 8], [-10, -36.6, -8]]
const SPZ := [[17, 0, 45], [-5, 0, 35], [12, 0, 8], [-22, 0, -14], [-50, 0, 0], [-50, 0, 30], [24, 0, -15], [30, 0, -30], [50, 0, 0], [-30, 0, 24], [0, 0, -46], [34, 0, 38], [31, 0.8, 31], [-5, 2.6, -1], [-14, 0, -34], [5, 0, -32], [-14, 7, -32], [6, 7, -34], [-14, 14, -32], [4, 14, -31], [17, 14, -34], [-52, 11, -8], [-54, 11, -27], [-40, 11, 8], [-46, 11, 6], [52, 16, -7], [44, 16, -30], [50, 16, 4], [38, 16, -17], [-10, 19, -48], [20, 19, -48], [-40, 13, 45], [-24, 13, 46], [-48, 24, 45], [-30, 24, 45], [-38, 35, 51], [-26, 35, 46], [35, 38, 32], [34, 38, 46], [50, 40.6, 36], [30, 7.1, -7], [2, -12, 38], [30, -12, 30], [44, -12, 44], [50, -12, 57], [22, 0, 57], [0, -60, 0], [-20, -60, 10], [8, -60, -12]]
const SPK := [[17, 53.7, -143], [-20, 53.5, -145], [-46, 62.4, -152], [20, 46, -124], [-3, 40, -118], [-10, 32, -113], [20, 34, -104], [-12, 36, -106], [11, 31.2, -75.5], [-10, 24, -70], [36, 24, -72], [0, 23.5, -55], [12, 17, -44], [-14, 14, -34], [6, 11, -17], [44, 13, -34], [44, 23, -56], [34, 17, -30], [-49, 14, -52], [-51, 6, -28], [-51, -4, 4], [60, 26, -86], [0, 0, 16], [-8, 0, 50], [12, 0, 24], [30, 0, 30], [40, 0, 46], [-42, 0, 40], [-58, 1.5, 34], [24, 0, 56], [53.5, 9, 46], [38, 12, 55.5], [41, 9, 37.5], [28, 7.4, 16.5], [-24, 7, 23], [-22, .82, 24], [-30, -10, 30], [-50, -10, 10], [-14, -10, 14], [-20, -10, 46], [16, -2.8, 45.5], [-10, 30, -106], [-8, 13, -62], [5, 5.6, 52]]
var hist := []
var wt := 0
var pvy := 0.0
var roofs := {}               ## Deckentreffer im Flug, je Ort gezählt
func _ready() -> void:
	var fl := {}; var hop := 0.0
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; var ua := OS.get_cmdline_user_args(); var pk := "park" in ua; var ml := "mall" in ua; var hf := "hafen" in ua
	if hf: await m.set_world("hafen")
	var fg := "flug" in ua; var fs_ := "studio" in ua
	if fs_: await m.set_world("studio")
	var sk_ := "ski" in ua; var ra := "raum" in ua
	if ra: await m.set_world("raum")
	var bg := "schloss" in ua
	if bg: await m.set_world("schloss")
	var kd := "kinder" in ua
	if kd: await m.set_world("kinder")
	if sk_: await m.set_world("ski")
	if fg: await m.set_world("flug")
	if pk: await m.set_world("park")
	if ml: await m.set_world("mall")
	var dur := float(ua[2]) if ua.size() > 2 else (420.0 if not pk else 480.0); var lastr := -1; var rides := 0; seed(int(ua[0]) if ua.size() else 1); m.start(true); var sk: Skater = m.sk; var st := {}; var stuck := 0.0; var lp := Vector3.ZERO; var t := 0.0; var next := 0.0; var b := {x = 1}; var ev := {}; var top := 0.0; var bb := AABB(sk.position, Vector3.ZERO); var best := 0; var was := false; var prev := Vector3.ZERO; var pst := 0
	sk.event.connect(func(k: String, v: Variant) -> void:
		ev[k] = ev.get(k, 0) + 1
		if k == "oob": print("OOB: ", range(0, hist.size(), 24).map(func(i: int) -> String: return "%s %s %d" % [hist[i][0].snapped(Vector3.ONE * .1), hist[i][2].snapped(Vector3.ONE * .1), hist[i][1]])))
	m.combo.banked.connect(func(p: int, _b: int, _m: int, x: String) -> void: if p > best: best = p; pass)
	while t < dur:
		await get_tree().physics_frame; t += 1.0 / 120; m.time = 100.0
		if t > next:
			next = t + randf_range(.08, .7); b = {x = 1, dir = Vector2(randi_range(-1, 1), randi_range(-1, 1)) if randf() < .55 else Vector2.ZERO, jump = randf() < .5, flip = randf() < .25, grab = randf() < .2, grind = randf() < .5, l = randf() < .1}; m.inp.bot = b
		hist.append([sk.position, sk.st, sk.vel])
		if hist.size() > 240: hist.pop_front()
		if sk.st in [Skater.S.AIR, Skater.S.VERT] and pst == sk.st and pvy > 1.2 and sk.vel.y < .2: var dk := "%s %s" % [m.level.floor_of(sk.position), sk.position.snapped(Vector3(5, 2.5, 5))]; roofs[dk] = roofs.get(dk, 0) + 1
		pvy = sk.vel.y
		st[sk.st] = st.get(sk.st, 0.0) + 1.0 / 120; bb = bb.expand(sk.position); top = maxf(top, sk.speed())
		fl[m.level.floor_of(sk.position)] = fl.get(m.level.floor_of(sk.position), 0.0) + 1.0 / 120
		if t > hop:   # alle 12 s auf eine andere Ebene setzen
			hop = t + 12.0
			if sk.st != Skater.S.BAIL and sk.st != Skater.S.RIDE: var h: Array = (SPP if pk else (SPM if ml else (SPH if hf else (SPF if fg else (SPS if fs_ else (SPK if sk_ else (SPR if ra else (SPB if bg else (SPZ if kd else SP))))))))).pick_random(); m.rig.stop_ragdoll(); sk.spawn(Vector3(h[0], h[1] + (roundf(h[1] / 5.0) * (Mall.ST - 5.0) if ml else 0.0) + .05, h[2]), Vector3(randf_range(-1, 1), 0, randf_range(-1, 1))); sk.vel = sk.fwd * 5.0; prev = sk.position; lp = prev; stuck = 0; was = false
		var q := sk.position; var roof := q.y > 7.5
		var out := q.x < -32.6 or (q.x < 32 and absf(q.z) > (20.1 if roof else 19.02)) or q.x > 72.02 or absf(q.z) > 22.02 or q.y < -10.0 or (q.y < -.4 and q.y > -1.4 and sk.st == Skater.S.GROUND and q.x < 32 and not (q.x > 12 and absf(q.z) < 5.1) and not (q.z > 14.8 and q.x < -9.9) and not (absf(q.x - 3) < 2.2 and q.z < -15))
		if ml and (q.y < -Mall.ST - .3 and q.x < 50 or (q.x < 45.9 and (absf(q.z) > 27.95 or q.x < -47.95)) or q.x > 71) and Time.get_ticks_msec() > wt: wt = Time.get_ticks_msec() + 1500; print("DRAUSSEN ", q, " st ", sk.st)
		if (pk or ml or fg) and sk.st == Skater.S.RIDE and lastr != Skater.S.RIDE: rides += 1
		lastr = sk.st
		if pk and q.y < -.45 and sk.st == Skater.S.GROUND and q.y > -1.5 and not m.level.in_cellar(q) and not (q.x > 18 and q.x < 42 and q.z > -13 and q.z < 3) and Vector2(q.x, q.z - 8).length() > 7 and not (absf(q.x - 43.7) < 2.5 and q.z > 5) and not (q.x < -29 and q.z > 10.8) : print("UNTER ", q)
		was = out; prev = q; pst = sk.st
		if not sk.position.is_finite() or not sk.fwd.is_finite(): print("NAN ", t, " ", lp); break
		if sk.position.distance_to(lp) > .6: lp = sk.position; stuck = 0
		else:
			stuck += 1.0 / 120
			if sk.st == Skater.S.RIDE or sk.mover >= 0: stuck = 0
			if stuck > 12: print("FEST bei ", sk.position, " st ", sk.st, " up ", sk.up, " fwd ", sk.fwd); stuck = 0; sk.spawn(Vector3(randf_range(-20, 25), .1, 5) if not pk and not ml and not hf and not fg else Vector3(0, .1, 14 if ml or sk_ else 22), Vector3.RIGHT)
	var rk := roofs.keys(); rk.sort_custom(func(x: String, y: String) -> bool: return roofs[x] > roofs[y]); print("DECKE ", roofs.values().reduce(func(x: int, y: int) -> int: return x + y, 0), " ", rk.slice(0, 14).map(func(k: String) -> String: return "%s ×%d" % [k, roofs[k]]))
	print("Fahrten ", rides, " Ebenen ", fl, " Zustände ", st, " Ereignisse ", ev, " Raum ", bb, " Tempo ", top, " Punkte ", m.combo.score, " Ziele ", m.got.keys()); get_tree().quit()
