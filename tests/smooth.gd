extends Node
## Misst Ruckeln: Sprünge in Kamera- und Figurbewegung bei gleicher Eingabe (kleiner = flüssiger)
func _ready() -> void:
	seed(9); var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame; await get_tree().process_frame; m.start(true); var sk: Skater = m.sk; var rng := RandomNumberGenerator.new(); rng.seed = 3
	var cp: Array[Vector3] = []; var cf: Array[Vector3] = []; var sp: Array[Vector3] = []; var slow := 0; var n := 0; var bump := 0; var b := {x = 1}; var nx := 0.0; var t := 0.0; var lastv := 0.0
	sk.spawn(Vector3(-24, .02, 5), Vector3(1, 0, 0)); sk.vel = sk.fwd * 6.0
	while t < 150:
		await get_tree().process_frame; t += 1.0 / 60
		if t > nx: nx = t + rng.randf_range(.25, 1.1); b = {x = 1, dir = Vector2([-1, 0, 0, 1][rng.randi() % 4], 0), jump = rng.randf() < .35}; m.inp.bot = b
		if sk.st == Skater.S.BAIL or fmod(t, 15.0) < .017: sk.st = Skater.S.GROUND; m.rig.stop_ragdoll(); sk.spawn(Vector3(rng.randf_range(-24, 0), .02, 5), Vector3(1, 0, 0)); sk.vel = sk.fwd * 6.0; m.cam.snap(); cp.clear(); cf.clear(); sp.clear(); continue
		cp.append(m.cam.global_position); cf.append(-m.cam.global_basis.z); sp.append(sk.vis()[0])
		n += 1; slow += int(sk.st == Skater.S.GROUND and sk.speed() < 2.0)
		if lastv - sk.speed() > 1.5 and sk.st == Skater.S.GROUND: bump += 1
		lastv = sk.speed()
		if cp.size() > 3:
			var i := cp.size() - 1; var da := (cp[i] - 2 * cp[i - 1] + cp[i - 2]).length() * 1000; var df := (sp[i] - 2 * sp[i - 1] + sp[i - 2]).length() * 1000
			if df > 40: fbig.append([df, "t%.2f %.0f %s v%s pos %s air %.2f" % [t, df, Skater.S.keys()[sk.st], sk.vel.snapped(Vector3.ONE * .1), sk.position.snapped(Vector3.ONE * .1), sk.air_t]])
			if da > 120 or df > 60: big.append([maxf(da, df * 2), "t%.2f Kamera %.0f Figur %.0f %s pos %s v%.1f cd %.2f pipe %.2f ghost %.1f" % [t, da, df, Skater.S.keys()[sk.st], sk.position.snapped(Vector3.ONE * .1), sk.speed(), m.cam.cd, m.cam.pipe, sk.ghost]])
			acc.append((cp[i] - 2 * cp[i - 1] + cp[i - 2]).length() * 1000); ang.append(rad_to_deg((cf[i] - 2 * cf[i - 1] + cf[i - 2]).length())); fig.append((sp[i] - 2 * sp[i - 1] + sp[i - 2]).length() * 1000)
	for a: Array in [["Kamera-Position mm/Bild²", acc], ["Kamera-Drehung Grad/Bild²", ang], ["Figur mm/Bild²", fig]]:
		var v: Array = a[1]; v.sort(); print("%-28s Median %.2f  95%% %.2f  99%% %.2f  max %.1f" % [a[0], v[v.size() / 2], v[int(v.size() * .95)], v[int(v.size() * .99)], v[-1]])
	print("Zeit fast stehend %.1f %%, harte Abbremser %d" % [100.0 * slow / n, bump]); big.sort_custom(func(a: Array, b2: Array) -> bool: return a[0] > b2[0]); fbig.sort_custom(func(a: Array, b2: Array) -> bool: return a[0] > b2[0])
	for q: Array in fbig.slice(0, 16): print("F ", q[1])
	for q: Array in big.slice(0, 40): print(q[1])
	print(big.size()); get_tree().quit()
var acc := []
var ang := []
var fig := []
var big := []
var fbig := []
