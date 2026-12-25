class_name Geschichte
extends Node3D
## Geschichte „Vom Nobody zum Profi“: Figuren, Aufträge, Geld, Läden, Nebenbeschäftigungen. Texte und Ablauf stehen in den Tabellen unten
var stadt: Stadt
var stand := {geld = 20, fertig = {}, funde = {}, besitz = {brett = [0], kleid = [0]}, an = {brett = 0, kleid = 0}, stunde = 8.6, rekord = {}, zahl = {}}
var rede: Array = []           ## laufendes Gespräch: [Name, Text]
var rede_i := 0
var rede_t := 0.0
var danach := Callable()
var figuren := {}
var orte := {}                 ## Name -> Vector3
var aktiv := {}                ## laufender Auftrag
var schritt := 0
var sz := {}                   ## Zustand des laufenden Schritts
var ziele: Array[Vector3] = []
var saeule: MeshInstance3D
var saeulen: Array[MeshInstance3D] = []
var dinge: Array[Node3D] = []
var spiel := {}                ## Nebenbeschäftigung: {art, …}
var halt_zeit := false
var ball: MultiMeshInstance3D
var tags: Array[Dictionary] = []
var rollen: Array[Dictionary] = []

## Auftrag: Kennung, Titel, wer ihn gibt, Voraussetzung, Lohn, Kapitel, Schritte
const AUF := [
	{id = "neu", titel = "Neu in New Fork", von = "Mia", braucht = "", lohn = 20, kap = 1, s = [
		{t = "rede", wer = "Mia", s = [["Mia", "Hey! Du bist der Neue aus dem dritten Stock, oder? Ich bin Mia."], ["Du", "Gerade angekommen. Ein Koffer, zwanzig Dollar und ein geliehenes Brett."], ["Mia", "Mehr hatte hier am Anfang keiner. Frau Okoro im Brettladen sucht Leute. Roll mal hin und sag, dass ich dich schicke."], ["Mia", "Mit B steigst du vom Brett und wieder drauf. Mit F redest du, steigst ein oder gehst in Läden. Tab zeigt dir die Karte."]]},
		{t = "geh", wo = "brettladen", r = 7.0, text = "Roll zum Brettladen von Frau Okoro"},
		{t = "rede", wer = "Frau Okoro", s = [["Frau Okoro", "Mia schickt dich? Dann kannst du wenigstens geradeaus rollen."], ["Frau Okoro", "Ich brauche jemanden, der Pakete ausfährt. Drei Stück, das Viertel ist klein. Danach reden wir über ein richtiges Brett."]]}]},
	{id = "pakete", titel = "Erste Schicht", von = "Frau Okoro", braucht = "neu", lohn = 60, kap = 1, s = [
		{t = "rede", wer = "Frau Okoro", s = [["Frau Okoro", "Hier, drei Pakete. Die Leute warten nicht gern, also trödle nicht."]]},
		{t = "liefern", orte = [[-240, 122], [-300, 182], [-182, 182]], zeit = 150, text = "Liefere die drei Pakete aus"},
		{t = "rede", wer = "Frau Okoro", s = [["Frau Okoro", "Alles heil und pünktlich. Das schaffen nicht viele am ersten Tag."], ["Frau Okoro", "Wenn du mehr verdienen willst: Pakete gibt es hier immer. Und jetzt ab, Mia wartet am Schulhof."]]}]},
	{id = "schulhof", titel = "Zeig, was du kannst", von = "Mia", wo = "schulhof", braucht = "pakete", lohn = 50, kap = 1, s = [
		{t = "rede", wer = "Mia", s = [["Mia", "Willkommen am Schulhof! Hier hat jeder von uns angefangen."], ["Mia", "Grinde das blaue Geländer an der Bank und lande danach eine saubere Combo. Dann glaube ich dir, dass du skaten kannst."]]},
		{t = "grind", name = "Schulbank-Geländer", wo = "schulgel", text = "Grinde das blaue Geländer über der Schulbank"},
		{t = "combo", p = 1500, wo = "schulhof", r = 48.0, text = "Lande eine Combo mit 1.500 Punkten auf dem Schulhof"},
		{t = "rede", wer = "Mia", s = [["Mia", "Okay. Okay! Das war ernsthaft gut."], ["Mia", "Behalt das Brett, es gehört jetzt dir. Und merk dir den Platz, hier treffen wir uns."]]}]},
	{id = "broetchen", titel = "Hotdog-Notdienst", von = "Luis", braucht = "schulhof", lohn = 90, kap = 2, s = [
		{t = "rede", wer = "Luis", s = [["Luis", "Katastrophe! Mittagszeit auf dem Marktplatz, und mir gehen die Brötchen aus."], ["Luis", "Im Lagerhof am Hafen steht eine Kiste für mich. Zu Fuß schaffst du das nie. Nimm dir einen Leihwagen vom Straßenrand, die stehen überall."]]},
		{t = "fahrzeug", typ = "auto", text = "Steig in einen geparkten Leihwagen (F)"},
		{t = "sammle", orte = [[352, -24]], text = "Hol die Brötchenkiste am Lagerhof", zeit = 170},
		{t = "geh", wo = "imbiss", r = 12.0, text = "Bring die Kiste zu Luis auf den Marktplatz", zeit = 120},
		{t = "rede", wer = "Luis", s = [["Luis", "Du bist mein Held! Ein Hotdog geht ab heute immer aufs Haus. Na ja, fast."]]}]},
	{id = "daecher", titel = "Über den Dächern", von = "Mia", wo = "zuhause", braucht = "schulhof", lohn = 80, kap = 2, s = [
		{t = "rede", wer = "Mia", s = [["Mia", "Die beste Aussicht der Stadt kostet nichts. Du musst nur klettern."], ["Mia", "Lauf auf eine Feuerleiter zu, dann kletterst du von allein los. Ich habe oben drei Farbdosen versteckt."]]},
		{t = "sammle", dach = [[-250, 30], [-215, 92], [-330, 62]], text = "Finde die drei Farbdosen auf den Dächern"},
		{t = "rede", wer = "Mia", s = [["Mia", "Und, wie war's da oben? Von jetzt an kannst du an den markierten Wänden sprühen, wenn dir danach ist."]]}]},
	{id = "brunnen", titel = "Trockener Brunnen", von = "Falk", wo = "brunnen", braucht = "schulhof", lohn = 110, kap = 2, s = [
		{t = "rede", wer = "Falk", s = [["Falk", "Na, wen haben wir denn da. Der Neue mit dem Leihbrett."], ["Falk", "Das Wasser im Parkbrunnen ist abgestellt. Neunzig Sekunden, 6.000 Punkte. Oder du gehst zurück Pakete tragen."]]},
		{t = "summe", p = 6000, zeit = 90, wo = "brunnen", r = 45.0, text = "Hol 6.000 Punkte am Parkbrunnen"},
		{t = "rede", wer = "Falk", s = [["Falk", "Glück gehabt. Beim nächsten Mal ist es kein Brunnen."], ["Du", "Ich freue mich drauf."]]}]},
	{id = "cover", titel = "Vera sucht ein Cover", von = "Vera", braucht = "brunnen", lohn = 180, kap = 3, s = [
		{t = "rede", wer = "Vera", s = [["Vera", "Vera Lindqvist, Magazin Kantstein. Ich suche ein Gesicht, das noch keiner kennt."], ["Vera", "Die Museumstreppe, das lange Geländer in der Mitte. Ich drücke ab, wenn du drauf bist."]]},
		{t = "grind", name = "Museumsgeländer", wo = "museumgel", text = "Grinde das Museumsgeländer die Freitreppe hinunter", foto = true},
		{t = "combo", p = 4000, wo = "museum", r = 55.0, text = "Lande am Museum eine Combo mit 4.000 Punkten"},
		{t = "rede", wer = "Vera", s = [["Vera", "Das ist es. Das ist das Cover."], ["Vera", "Wenn das Heft draußen ist, wird dein Telefon klingeln. Versprochen."]]}]},
	{id = "untergrund", titel = "Untergrund", von = "Mia", wo = "ubahnpark", braucht = "brunnen", lohn = 120, kap = 3, s = [
		{t = "rede", wer = "Mia", s = [["Mia", "Kennst du die Stadt unter der Stadt? Ring einmal rum, sechs Stationen."], ["Mia", "Geh die Treppe runter, steig zu Fuß in den Zug und fahr bis zur Station Banken. Ich nehme den nächsten."]]},
		{t = "bahn", bf = "Banken", text = "Fahr mit der U-Bahn bis zur Station Banken"},
		{t = "grind", name = "Bahnsteigkante", wo = "", text = "Grinde eine Bahnsteigkante, bevor der nächste Zug kommt"},
		{t = "geh", wo = "bank", r = 22.0, text = "Komm nach oben auf den Bankplatz"}]},
	{id = "vertrag", titel = "Der erste Vertrag", von = "Herr Klotz", braucht = "cover", lohn = 400, kap = 3, s = [
		{t = "rede", wer = "Herr Klotz", s = [["Herr Klotz", "Klotz Skateboards. Ich habe das Cover gesehen."], ["Herr Klotz", "Schwarzer Granit, seit dreißig Jahren verboten und seit dreißig Jahren befahren. Zeig mir, warum ich dir Bretter schenken soll."]]},
		{t = "combo", p = 8000, wo = "bank", r = 50.0, text = "Lande auf dem Bankplatz eine Combo mit 8.000 Punkten"},
		{t = "rede", wer = "Herr Klotz", s = [["Herr Klotz", "Unterschreib hier. Vierhundert Dollar jetzt, der Rest, wenn du etwas gewinnst."], ["Du", "Mein erster Sponsor. Das glaubt mir zu Hause keiner."]]}]},
	{id = "taxi", titel = "Taxischein", von = "Rudi", braucht = "vertrag", lohn = 150, kap = 4, s = [
		{t = "rede", wer = "Rudi", s = [["Rudi", "Zwei Fahrer krank, und draußen stehen die Leute. Kannst du ein Taxi lenken?"], ["Du", "Ich kann ein Brett lenken."], ["Rudi", "Reicht. Der gelbe Wagen da vorn. Drei Fahrgäste, und bitte nichts anfahren."]]},
		{t = "taxi", n = 3, text = "Fahr drei Fahrgäste ans Ziel"},
		{t = "rede", wer = "Rudi", s = [["Rudi", "Keine Beschwerden. Fast keine. Du kannst jederzeit eine Schicht fahren, das Trinkgeld gehört dir."]]}]},
	{id = "boot", titel = "Hafenrundfahrt", von = "Käpt'n Jale", braucht = "vertrag", lohn = 160, kap = 4, s = [
		{t = "rede", wer = "Käpt'n Jale", s = [["Käpt'n Jale", "Die Stadt sieht vom Wasser aus ganz anders aus. Schöner. Leiser."], ["Käpt'n Jale", "Nimm das rote Boot am Anleger und fahr die Bojen ab. Der Rekord liegt bei neunzig Sekunden."]]},
		{t = "fahrzeug", typ = "Boot", text = "Steig am Anleger ins Boot (F)"},
		{t = "rennen", tore = [[520, -2.5, -120], [540, -2.5, -230], [500, -2.5, -330], [560, -2.5, -400], [640, -2.5, -300], [640, -2.5, -120], [600, -2.5, 40], [545, -2.5, 110], [500, -2.5, 70], [495, -2.5, -40]], zeit = 95, r = 13.0, text = "Fahr die Bojen ab"},
		{t = "rede", wer = "Käpt'n Jale", s = [["Käpt'n Jale", "Du hast Salz im Haar und ein Grinsen im Gesicht. So muss das."]]}]},
	{id = "falk", titel = "Revierfrage", von = "Falk", wo = "skatepark", braucht = "taxi", lohn = 220, kap = 4, s = [
		{t = "rede", wer = "Falk", s = [["Falk", "Der Park am Hafen gehört uns. Es sei denn, du bist besser."], ["Falk", "Sechzig Sekunden. Ich habe eben 9.000 Punkte gemacht."]]},
		{t = "summe", p = 9000, zeit = 75, wo = "skatepark", r = 60.0, text = "Schlag Falks 9.000 Punkte im Skatepark"},
		{t = "rede", wer = "Falk", s = [["Falk", "… Na gut. Der Park gehört allen."], ["Falk", "Im Turnier auf der Lichtermeile sehen wir uns wieder. Komm nicht zu spät."]]}]},
	{id = "luft", titel = "Aus der Luft", von = "Nora", braucht = "boot", lohn = 250, kap = 5, s = [
		{t = "rede", wer = "Nora", s = [["Nora", "Vera will Luftbilder für das Turnierplakat, und mein Kopilot hat Höhenangst."], ["Nora", "Leertaste hebt ab, Umschalt sinkt, die Pfeile neigen und drehen. Flieg durch die Ringe und bring ihn heil zurück."]]},
		{t = "fahrzeug", typ = "Heli", text = "Steig am Landeplatz in den Hubschrauber (F)"},
		{t = "rennen", tore = [[400, 40, -160], [290, 60, -90], [180, 70, 20], [120, 135, 120], [60, 190, 270], [-60, 170, 250], [-200, 70, 180], [-240, 50, 0], [-120, 45, -150], [60, 50, -190], [240, 60, -220], [400, 40, -215]], zeit = 200, r = 15.0, text = "Flieg durch die Ringe über der Stadt"},
		{t = "geh", wo = "heli", r = 11.0, text = "Lande auf dem Hubschrauberplatz", boden = true},
		{t = "rede", wer = "Nora", s = [["Nora", "Butterweich. Wenn du je genug vom Skaten hast, ruf mich an."]]}]},
	{id = "rohbau", titel = "Rohbau bei Nacht", von = "Mia", wo = "baustelle", braucht = "falk", lohn = 200, kap = 5, s = [
		{t = "rede", wer = "Mia", s = [["Mia", "Drei Etagen Beton, keine Fenster, und nachts ist kein Mensch da. Ganz oben steht eine Rampe."], ["Mia", "Einmal hoch und dann lass es krachen. Morgen ist das Turnier, betrachte es als Generalprobe."]]},
		{t = "geh", wo = "rohbau", r = 13.0, text = "Fahr über die Holzrampen bis auf das oberste Deck"},
		{t = "combo", p = 10000, wo = "rohbau", r = 45.0, text = "Lande im Rohbau eine Combo mit 10.000 Punkten"}]},
	{id = "turnier", titel = "Turnier auf der Lichtermeile", von = "Vera", wo = "kreuzung", braucht = "rohbau,luft", lohn = 1000, kap = 5, s = [
		{t = "rede", wer = "Vera", s = [["Vera", "Die ganze Straße ist gesperrt, die Werbetafeln laufen, und oben hängt dein Plakat."], ["Vera", "Zwei Läufe. Im ersten brauchst du 12.000 Punkte, im Finale 20.000. Bereit?"]], stunde = 20.5},
		{t = "summe", p = 12000, zeit = 90, wo = "kreuzung", r = 75.0, text = "Halbfinale: 12.000 Punkte auf der Lichtermeile", fest = true},
		{t = "rede", wer = "Falk", s = [["Falk", "Hör zu. Ich bin raus. Das Knie."], ["Falk", "Gewinn das Ding für uns beide, ja?"]]},
		{t = "summe", p = 20000, zeit = 120, wo = "kreuzung", r = 75.0, text = "Finale: 20.000 Punkte auf der Lichtermeile", fest = true},
		{t = "rede", wer = "Vera", s = [["Vera", "Hörst du das? Die rufen deinen Namen."], ["Du", "Vor ein paar Tagen kannte den hier keiner."]]}]},
	{id = "profi", titel = "Vom Nobody zum Profi", von = "Mia", wo = "zuhause", braucht = "turnier", lohn = 2000, kap = 6, s = [
		{t = "rede", wer = "Mia", s = [["Mia", "Herr Klotz hat angerufen. Dein eigenes Brett geht in Serie, mit deinem Namen drauf."], ["Mia", "Eine Sache noch, bevor du berühmt wirst: einmal quer durch die Stadt, von hier bis auf die große Brücke. Nur du und das Brett. So wie am ersten Tag."]]},
		{t = "rennen", tore = [[-180, .5, 60], [-60, .5, 60], [-60, .5, 0], [0, .5, 0], [60, .5, 0], [108, .5, 0], [156, .5, 60], [204, .5, 120], [252, .5, 180], [300, .5, 240], [360, .5, 240], [420, .5, 236], [470, 5, 210], [530, 11, 210]], zeit = 165, r = 9.0, text = "Vom ersten Zuhause bis auf die große Brücke, nur mit dem Brett", mit = "brett"},
		{t = "rede", wer = "", s = [["Mia", "Schau zurück. Da unten hast du vor ein paar Tagen mit einem Koffer gestanden."], ["Du", "Und jetzt?"], ["Mia", "Jetzt gehört dir die Stadt. Lass uns skaten."]]}]}]
const KAP := ["", "ANKUNFT", "DER KIEZ", "ERSTER SPONSOR", "HAFEN UND STRASSE", "DAS TURNIER", "PROFI"]
const LEUTE := {Mia = ["zuhause", 1, .6151], "Frau Okoro" = ["brettladen", 1, .912], Luis = ["imbiss", 0, .353], Falk = ["brunnen", 2, .71], Vera = ["museum", 1, .564], "Herr Klotz" = ["bank", 0, .083], Rudi = ["taxistand", 0, .447], "Käpt'n Jale" = ["anleger", 1, .286], Nora = ["heli", 1, .638]}
const WARE := {brett = [["Leihbrett", 0, 1.0, 1.0, Color(1, 1, 1)], ["Klotz Street", 80, 1.05, 1.04, Color(.95, .55, .25)], ["Kantstein Pro", 220, 1.09, 1.08, Color(.45, .75, 1.0)], ["Lichtermeile Gold", 600, 1.14, 1.12, Color(1.0, .85, .35)]], kleid = [["Depot-Shirt", 0, Color(1, 1, 1)], ["Rotes Shirt", 40, Color(.42, .025, .02)], ["Blaues Shirt", 40, Color(.03, .12, .42)], ["Grünes Shirt", 40, Color(.03, .24, .07)], ["Senfgelbes Shirt", 60, Color(.55, .30, .02)], ["Lila Shirt", 90, Color(.20, .05, .38)], ["Weißes Shirt", 120, Color(.62, .62, .60)]]}

func start(s: Stadt) -> void:
	stadt = s; var O: Dictionary = s.welt.info.orte
	for k: String in O: if O[k] is Array and O[k].size() == 4 and not O[k][0] is Array: orte[k] = Vector3(O[k][0], O[k][1], O[k][2])
	orte.zuhause = tuer(-240, 54); orte.brettladen = tuer(-167, 135); orte.kleider = tuer(140, 100); orte.taxistand = Vector3(-49, .16, -48); orte.schulgel = Vector3(-269, 2.2, 144); orte.museumgel = Vector3(232, 2.5, -86); orte.rohbau = Vector3(234, 12.3, 261); orte.anleger = Vector3(446.0, .16, -57); orte.heli = Vector3(428, .16, -206); orte.angeln = Vector3(497, .16, 28); orte.ubahnpark = Vector3(-122.5, .16, -69.4); orte.imbiss = Vector3(-32, .16, 11.6); orte.garten = Vector3(120, .16, -256); orte.kreuzung = Vector3(172, .16, 109)
	for n: String in LEUTE: var q: Array = LEUTE[n]; var p := _platz(n, q[0]); figuren[n] = s.leute.figur(n, p, 0.0, q[1], q[2])
	saeule = _saeule(Color(1, .62, .15)); saeule.visible = false; ball = s.welt.ding("Ball"); ball.visible = false; _gruppen(); _waende(); _rollen()
func bereit() -> void: stadt.game.combo.banked.connect(_bank); _figuren_stellen()
func _platz(n: String, wo: String) -> Vector3:
	var p: Vector3 = orte[wo]; var o: Vector3 = {imbiss = Vector3(-1.8, 0, -.6), brunnen = Vector3(3, 0, -4.5), museum = Vector3(0, 0, 3), bank = Vector3(4, 0, 0), schulhof = Vector3(0, 0, 0), skatepark = Vector3(8, 0, 3), heli = Vector3(-1, 0, 3), anleger = Vector3(-.5, 0, 2.4), baustelle = Vector3(0, 0, -31), kreuzung = Vector3(0, 0, 0)}.get(wo, Vector3.ZERO); if n == "Falk" and wo == "kreuzung": o += Vector3(3, 0, 2)
	if wo in ["zuhause", "brettladen"]: tuer(p.x, p.z); o = tuer_n * 1.0 + Vector3(tuer_n.z, 0, -tuer_n.x) * (2.6 if wo == "zuhause" else 1.9)
	p += o; var g := stadt.sk.ray(p + Vector3.UP * 2.5, p - Vector3.UP * 4.0, 1) if stadt.sk else {}; return g.position if g else p
## Nächste Ladentür zu einem Punkt: Ort davor
func tuer(x: float, z: float) -> Vector3:
	var b := 1e9; var o := Vector3.ZERO
	for L: Array in stadt.welt.info.laeden:
		var d := Vector2(L[0] - x, L[1] - z).length()
		if d < b: b = d; o = Vector3(L[0] + L[2] * 1.2, .16, L[1] + L[3] * 1.2); tuer_n = Vector3(L[2], 0, L[3])
	return o
var tuer_n := Vector3.FORWARD  ## Richtung aus der zuletzt gesuchten Tür heraus
func dach(x: float, z: float) -> Vector3:   ## Dach über der nächsten Feuerleiter
	var b := 1e9; var o := Vector3.ZERO
	for L: Array in stadt.welt.info.leiter: var d := Vector2(L[0] - x, L[1] - z).length(); if d < b: b = d; o = Vector3(L[0] - L[2] * 3.2, L[5] - .7, L[1] - L[3] * 3.2)
	return o

func beginnen() -> void:
	var e: Dictionary = stadt.game.extra; stand = e.get_or_add("stadt", {geld = 20, fertig = {}, funde = {}, besitz = {brett = [0], kleid = [0]}, an = {brett = 0, kleid = 0}, stunde = 8.6, rekord = {}, zahl = {}})
	stand.geld = int(stand.geld); stadt.stunde = float(stand.stunde); aktiv = {}; sz = {}; rede = []; spiel = {}; ziele.clear(); _ding_weg(); saeule.visible = false; halt_zeit = false; _anziehen()
	for q in rollen: q.n.visible = not stand.funde.has(q.id)
	for q in tags: q.l.modulate.a = 1.0 if stand.funde.has(q.id) else .16
	var p: Variant = stand.get("ort"); if p is Array and p.size() == 3: stadt.sk.spawn(Vector3(p[0], p[1], p[2]), Vector3.RIGHT)
	else: stadt.sk.spawn(orte.zuhause + Vector3(-3, .1, .6), Vector3.RIGHT)
	stadt.sicher = stadt.sk.position; _figuren_stellen(); stadt.absteigen.call_deferred(); stadt.game.hud.msgs.clear()
	if stand.fertig.is_empty(): _intro.call_deferred()
func _intro() -> void:
	await get_tree().create_timer(.6).timeout; if not stadt.lebt: return
	sprich([["Du", "New Fork City. Lauter, als ich dachte."], ["Du", "Ein Zimmer im dritten Stock, zwanzig Dollar in der Tasche. Da vorn winkt jemand."]]); stadt.leute.pose(figuren.Mia, 2)
func sichern(ort_ := true) -> void:
	stand.stunde = stadt.stunde
	if ort_ and aktiv.is_empty() and stadt.sicher.y > -1.0: stand.ort = [stadt.sicher.x, stadt.sicher.y + .1, stadt.sicher.z]
	stadt.game.extra.stadt = stand; stadt.game._save()

# ================================================================ Geld, Ausrüstung
func geld(n: int, warum := "") -> void:
	stand.geld = maxi(int(stand.geld) + n, 0); stadt.tafel.geld_t = 2.2; stadt.tafel.geld_d = n
	if n > 0: Sfx.play("kasse", -4)
	if warum != "": stadt.game.hud.msg("%s  %+d $" % [warum, n], Color(.7, 1, .6))
func _anziehen() -> void:
	var b: Array = WARE.brett[int(stand.an.brett)]; stadt.sk.flott = b[2]; stadt.sk.sprung = b[3]; stadt.game.rig.farben(b[4], WARE.kleid[int(stand.an.kleid)][2])
func laden(art: String) -> void:
	var Z := []; for i in WARE[art].size():
		var w: Array = WARE[art][i]; var hat: bool = i in stand.besitz[art].map(func(x: Variant) -> int: return int(x)); var an: bool = int(stand.an[art]) == i
		Z.append({text = w[0], rechts = "angezogen" if an and art == "kleid" else ("im Einsatz" if an else ("nehmen" if hat else "%d $" % w[1])), ruf = _kauf.bind(art, i), zu = false})
	stadt.tafel.liste({brett = "BRETTLADEN OKORO", kleid = "KLEIDERSTANGE"}[art], Z)
func _kauf(art: String, i: int) -> void:
	var w: Array = WARE[art][i]; var B: Array = stand.besitz[art].map(func(x: Variant) -> int: return int(x))
	if not i in B:
		if stand.geld < w[1]: stadt.game.hud.msg("Dafür reicht das Geld nicht", Color(1, .6, .5)); Sfx.play("nein", -8); return
		geld(-int(w[1])); B.append(i); stand.besitz[art] = B; Sfx.play("kasse", -2)
	stand.an[art] = i; _anziehen(); sichern(); laden(art)
func schlafen() -> void:
	var Z := []
	for q: Array in [["Morgen", 7.2], ["Mittag", 12.5], ["Goldene Stunde", 18.2], ["Nacht", 22.0]]: Z.append({text = "Bis: " + q[0], rechts = "", zu = true, ruf = func() -> void: stadt.tafel.blende(func() -> void: stadt.stunde = q[1]; stadt.welt.zeit(q[1]); sichern())})
	Z.append({text = "Kleiderschrank", rechts = "", zu = false, ruf = laden.bind("kleid")}); stadt.tafel.liste("ZUHAUSE", Z)

# ================================================================ Gespräche
func sprich(z: Array, dann := Callable()) -> void: rede = z; rede_i = 0; rede_t = 0.0; danach = dann; stadt.sk.vel = Vector3.ZERO if stadt.sk.st == Skater.S.FOOT else stadt.sk.vel; _blip()
func _blip() -> void: if rede: Sfx.play("blip", -14, {Mia = 1.25, Du = .95, Luis = .8, Falk = .85, Rudi = .72, Vera = 1.15, Nora = 1.2}.get(rede[rede_i][0], 1.0))
func weiter() -> void:
	if rede.is_empty(): return
	if rede_t * 48.0 < String(rede[rede_i][1]).length(): rede_t = 99.0; return
	rede_i += 1; rede_t = 0.0
	if rede_i >= rede.size(): rede = []; var d := danach; danach = Callable(); if d.is_valid(): d.call()
	else: _blip()

# ================================================================ Aufträge
func offen(a: Dictionary) -> bool:
	if stand.fertig.has(a.id): return false
	for b: String in String(a.braucht).split(",", false): if not stand.fertig.has(b): return false
	return true
func offene() -> Array: return AUF.filter(offen)
func auftrag_ort(a: Dictionary) -> Vector3: return figuren[a.von].p
func kapitel() -> int:
	var k := 1; for a: Dictionary in AUF: if offen(a) or stand.fertig.has(a.id): k = maxi(k, a.kap); return k
	return k
func _figuren_stellen() -> void:
	for n: String in LEUTE: _stelle(n, LEUTE[n][0])
	for a: Dictionary in AUF: if a.has("wo") and offen(a): _stelle(a.von, a.wo)
func _stelle(n: String, wo: String) -> void: var F: Dictionary = figuren[n]; F.p = _platz(n, wo); (F.n as Node3D).position = F.p
func annehmen(a: Dictionary) -> void:
	aktiv = a; schritt = 0; _stelle(a.von, a.get("wo", LEUTE[a.von][0])); stadt.game.hud.banner.append({s = "KAPITEL %d · %s" % [a.kap, KAP[a.kap]], u = a.titel, t = 3.4, c = Ui.ORANGE}); Sfx.play("letter"); _schritt_an(true)
func abbrechen(warum := "") -> void:
	if aktiv.is_empty(): return
	stadt.game.hud.msg(("AUFTRAG ABGEBROCHEN" if warum == "" else warum), Color(1, .6, .5)); Sfx.play("nein", -4); aktiv = {}; sz = {}; ziele.clear(); _ding_weg(); saeule.visible = false; halt_zeit = false; _figuren_stellen()
func _ding_weg() -> void:
	for n in dinge: n.queue_free()
	dinge.clear(); for n in saeulen: n.queue_free()
	saeulen.clear(); for e in stadt.verkehr.eigene: e.bleibt = false
func _schritt_an(sofort := false) -> void:
	_ding_weg(); ziele.clear(); saeule.visible = false; var s: Dictionary = aktiv.s[schritt]; sz = {t = 0.0, zeit = float(s.get("zeit", 0.0)), k = 0}
	if s.has("stunde"): stadt.stunde = s.stunde; halt_zeit = true
	match s.t:
		"rede":
			if s.wer == "" or sofort: sprich(s.s, _schritt_fertig)
			else: ziele = [figuren[s.wer].p]
		"geh": ziele = [orte[s.wo]]
		"liefern": for q: Array in s.orte: ziele.append(tuer(q[0], q[1]))
		"sammle":
			for q: Array in s.get("orte", []): ziele.append(Vector3(q[0], .16, q[1]))
			for q: Array in s.get("dach", []): ziele.append(dach(q[0], q[1]))
			for p in ziele: var n := stadt.welt.ding("Paket"); n.position = p + Vector3.UP * .5; dinge.append(n)
		"grind", "combo", "summe": if s.wo != "": ziele = [orte[s.wo]]
		"rennen": for q: Array in s.tore: ziele.append(Vector3(q[0], q[1], q[2]))
		"taxi": var n: Fahrzeug = stadt.verkehr.neu("Taxi", Vector3(-53.1, 0, -40), PI, Color(.93, .66, .08)); n.bleibt = true; sz.auto = n; ziele = [n.p]
		"bahn": sz.war = false; ziele = [orte.ubahnpark]
	if s.t == "summe": sz.basis = 0; sz.laeuft = false; sz.punkte = 0
	_tore(); sz.start = ziele.size()
func _schritt_fertig() -> void:
	if aktiv.is_empty(): return
	schritt += 1
	if schritt < aktiv.s.size(): Sfx.play("letter", -4); _schritt_an(); return
	var a := aktiv; stand.fertig[a.id] = true; aktiv = {}; sz = {}; ziele.clear(); _ding_weg(); saeule.visible = false; halt_zeit = false; Sfx.punch(8); Sfx.play("goal"); stadt.leute.jubel(stadt.ort(), 30.0); stadt.game.hud.banner.append({s = "AUFTRAG GESCHAFFT", u = "%s   +%d $" % [a.titel, a.lohn], t = 3.8, c = Ui.GOLD}); geld(a.lohn); _figuren_stellen(); sichern()
	if a.id == "profi": stadt.tafel.abspann()
func scheitern(warum: String) -> void:
	var s: Dictionary = aktiv.s[schritt]; stadt.game.hud.msg(warum, Color(1, .55, .45)); Sfx.play("nein", -2)
	if s.t == "geh" and schritt > 0 and aktiv.s[schritt - 1].t == "sammle": schritt -= 1
	_schritt_an()

func _physics_process(dt: float) -> void:
	if stadt == null or not stadt.lebt: return
	rede_t += dt; _nebenbei(dt); _funde()
	var p := stadt.ort(); saeule.visible = not ziele.is_empty() and aktiv.size() > 0 and rede.is_empty(); var sk := stadt.sk
	if saeule.visible: var z := _naechstes(p); saeule.position = z; saeule.scale = Vector3(1, 1, 1) * clampf(p.distance_to(z) / 60.0, .8, 3.0)
	if aktiv.is_empty() or rede: return
	var s: Dictionary = aktiv.s[schritt]; sz.t += dt
	if sz.zeit > 0 and s.t != "summe":
		if s.t != "rennen" or sz.k > 0 or ziele.size() < sz.start: sz.zeit -= dt
		if sz.zeit <= 0: scheitern("ZEIT ABGELAUFEN – gleich noch einmal"); return
	match s.t:
		"geh": if p.distance_to(ziele[0]) < s.r and absf(p.y - ziele[0].y) < 4.0 and (not s.has("boden") or stadt.wagen == null or stadt.wagen.boden_y != -INF): _schritt_fertig()
		"fahrzeug": if stadt.wagen and (s.typ == stadt.wagen.typ or (s.typ == "auto" and stadt.ride == "wagen")): _schritt_fertig()
		"liefern", "sammle":
			for i in ziele.size():
				if p.distance_to(ziele[i]) < (4.2 if stadt.wagen else 2.6):
					ziele.remove_at(i); if s.t == "sammle": dinge[i].queue_free(); dinge.remove_at(i)
					Sfx.play("letter"); stadt.game.hud.msg("%d von %d" % [sz.start - ziele.size(), sz.start], Color(.75, 1, .7)); if ziele.is_empty(): _schritt_fertig()
					return
			for i in dinge.size(): dinge[i].rotation.y += dt * 1.6
		"grind":
			if sk.st == Skater.S.GRIND and sk.rail.name == s.name and sk.trick.t > .35:
				if s.has("foto"): stadt.tafel.blitz()
				_schritt_fertig()
		"summe": _summe(dt, s, p)
		"rennen":
			if s.get("mit", "") == "brett" and stadt.wagen: scheitern("Nur mit dem Brett!"); return
			if p.distance_to(ziele[0]) < s.r: ziele.pop_front(); sz.k += 1; Sfx.play("ding", -3, 1.0 + sz.k * .04); _tore(); if ziele.is_empty(): stand.rekord[aktiv.id] = snappedf(sz.zeit, .1); _schritt_fertig()
		"taxi": _taxi(dt, s, p)
		"bahn":
			if stadt.traeger: sz.war = true; if stadt.traeger.z.bf == s.bf: ziele = []
			var b := Vector3(100, -5.2, 240); if sz.war: ziele = [b]
			if sz.war and stadt.traeger.is_empty() and p.y < -4.0 and p.distance_to(b) < 40.0: _schritt_fertig()
func _naechstes(p: Vector3) -> Vector3:
	if aktiv and aktiv.s[schritt].t in ["rennen"]: return ziele[0]
	var o := ziele[0]; for z in ziele: if z.distance_to(p) < o.distance_to(p): o = z
	return o
func _summe(dt: float, s: Dictionary, p: Vector3) -> void:
	var drin = p.distance_to(ziele[0]) < s.r
	if not sz.laeuft:
		if drin and stadt.sk.st != Skater.S.FOOT and stadt.sk.st != Skater.S.RIDE: sz.laeuft = true; sz.zeit = float(s.zeit); sz.punkte = 0; Sfx.play("horn", -6); stadt.game.hud.msg("LOS!  %d Punkte in %d Sekunden" % [s.p, s.zeit], Color(1, .8, .35))
		return
	sz.zeit -= dt
	if not drin: sz.aus = sz.get("aus", 0.0) + dt; if sz.aus > 6.0: scheitern("Zu weit weg – noch einmal von vorn"); return
	else: sz.aus = 0.0
	if sz.zeit <= 0 and not stadt.game.combo.active(): scheitern("%s von %s Punkten – versuch es noch einmal" % [Ui.num(sz.punkte), Ui.num(s.p)])
func _bank(p: int, _b: int, _m: int, _t: String) -> void:
	if stadt == null or not stadt.lebt: return
	if aktiv and rede.is_empty():
		var s: Dictionary = aktiv.s[schritt]
		if s.t == "combo" and p >= s.p and stadt.sk.position.distance_to(orte[s.wo]) < s.r: _schritt_fertig.call_deferred()
		elif s.t == "summe" and sz.laeuft: sz.punkte += p; if sz.punkte >= s.p: _schritt_fertig.call_deferred()
	if spiel.get("art", "") == "duell": spiel.p += p
	if p >= 1200: var n := stadt.leute.jubel(stadt.sk.position, 16.0); if n > 0: geld(clampi(p / 900, 1, 25) * mini(n, 4), "TRINKGELD")

# ================================================================ Taxischicht
const FAHRTEN := [[-240, 122], [-300, -140], [-60, 130], [120, 62], [180, -170], [300, 122], [60, 185], [-182, 250], [240, 2], [-120, -242], [360, 122], [-360, 62], [0, 62], [120, -122], [300, -100]]
func _taxi(dt: float, s: Dictionary, p: Vector3) -> void:
	if stadt.wagen == null or stadt.wagen.typ != "Taxi":
		if not sz.auto in stadt.verkehr.eigene: var nt: Fahrzeug = stadt.verkehr.neu("Taxi", Vector3(-53.1, 0, -40), PI, Color(.93, .66, .08)); nt.bleibt = true; sz.auto = nt
		ziele = [sz.auto.p]
		return
	if not sz.has("gast") or ziele.is_empty() or not sz.get("los", false): sz.los = true; _fahrgast(p)
	if sz.zeit > 0 and sz.get("drin", false): sz.zeit -= 0.0
	if p.distance_to(ziele[0]) < 9.0 and stadt.wagen.v.length() < 2.0:
		sz.warte = sz.get("warte", 0.0) + dt
		if sz.warte < .6: return
		sz.warte = 0.0
		if not sz.drin:
			sz.drin = true; sz.gast.n.visible = false; Sfx.play("tuer", -5); var z := _fahrziel(p); sz.weg = p.distance_to(z); sz.zeit = sz.weg / 7.5 + 28.0; sz.laune = 1.0; ziele = [z]; stadt.game.hud.msg(["Zur Arbeit, bitte zügig!", "Ich habe einen Zug zu erwischen.", "Einmal quer durch die Stadt!", "Fahr los, ich zahle gut."][randi() % 4], Color(1, .9, .6))
		else:
			var l := int((8 + sz.weg * .09) * (.5 + .5 * sz.laune) + maxf(sz.zeit, 0) * .3); sz.k += 1; Sfx.play("tuer", -5); geld(l, "FAHRT %d/%d" % [sz.k, s.n]); sz.drin = false; sz.zeit = 0.0; if sz.k >= s.n: _gast_weg(); _schritt_fertig(); return
			_fahrgast(p)
func _fahrziel(p: Vector3) -> Vector3:
	for i in 40: var q: Array = FAHRTEN[randi() % FAHRTEN.size()]; var z := tuer(q[0], q[1]); if z.distance_to(p) > 150.0 and z.distance_to(p) < 420.0: return z
	return tuer(0, 62)
func _fahrgast(p: Vector3) -> void:
	_gast_weg(); var z := Vector3.ZERO
	for i in 40: var q: Array = FAHRTEN[randi() % FAHRTEN.size()]; z = tuer(q[0], q[1]); if z.distance_to(p) > 40.0 and z.distance_to(p) < 190.0: break
	sz.gast = stadt.leute.figur("Fahrgast", z, 0.0, randi() % 3, randf(), 2); sz.drin = false; sz.zeit = 0.0; ziele = [z]
func _gast_weg() -> void: if sz.has("gast") and sz.gast: stadt.leute.fest.erase(sz.gast); sz.gast.n.queue_free(); sz.gast = {}
func schaden(st: float) -> void: if sz.get("drin", false) and st > 4.0: sz.laune = maxf(sz.laune - .2, 0.0); stadt.game.hud.msg("Der Fahrgast hält sich fest …", Color(1, .7, .5))

# ================================================================ Angebote in der Nähe
func darf(_t: String) -> bool: return true
func angebote(nimm: Callable) -> void:
	var p := stadt.sk.position
	if stadt.ride != "": return
	if aktiv and aktiv.s[schritt].t == "rede" and aktiv.s[schritt].wer != "":
		var F: Dictionary = figuren[aktiv.s[schritt].wer]; var d: float = F.p.distance_to(p); if d < 3.4: nimm.call("Mit %s reden" % aktiv.s[schritt].wer, d - 2.0, func() -> void: sprich(aktiv.s[schritt].s, _schritt_fertig))
	if aktiv.is_empty():
		for a: Dictionary in offene(): var d: float = figuren[a.von].p.distance_to(p); if d < 3.4: nimm.call("Mit %s reden" % a.von, d - 2.0, annehmen.bind(a))
		for n: String in figuren: var d: float = figuren[n].p.distance_to(p); if d < 2.8: nimm.call("%s grüßen" % n, d, _gruss.bind(n))
	if p.distance_to(orte.zuhause) < 2.4: nimm.call("Nach Hause", p.distance_to(orte.zuhause) - .9, schlafen)
	if p.distance_to(orte.brettladen) < 2.4: nimm.call("Brettladen", p.distance_to(orte.brettladen) - .9, laden.bind("brett"))
	if p.distance_to(orte.kleider) < 2.4: nimm.call("Kleiderladen", p.distance_to(orte.kleider) - .9, laden.bind("kleid"))
	if aktiv.is_empty() and spiel.is_empty():
		if stand.fertig.has("pakete") and p.distance_to(orte.brettladen + Vector3(0, 0, 3.4)) < 1.9: nimm.call("Pakete ausfahren", .8, _kurier)
		if stand.fertig.has("taxi") and p.distance_to(figuren.Rudi.p) < 3.0: nimm.call("Taxischicht fahren", .5, _schicht)
		for t: Dictionary in TOUR: if p.distance_to(Vector3(t.p[0], t.p[1], t.p[2])) < 3.6: nimm.call(t.text, 1.2, _tour.bind(t))
	for x in [-32, -20, 20, 32]: if p.distance_to(Vector3(x, .16, 11.2)) < 2.2: nimm.call("Hotdog (3 $)", 1.4, _hotdog)
	if stadt.sk.st != Skater.S.FOOT or not spiel.is_empty(): return
	for k: Array in stadt.welt.info.orte.koerbe: var d := Vector2(p.x - k[0], p.z - k[2]).length(); if d < 9.0 and p.y < 1.0: nimm.call("Körbe werfen", 2.0 + d * .1, _korb.bind(Vector3(k[0], k[1], k[2])))
	if p.distance_to(orte.angeln) < 4.0: nimm.call("Angeln", 1.2, _angeln)
	for q in tags: if not stand.funde.has(q.id) and q.p.distance_to(p) < 2.6: nimm.call("Wand besprühen", 1.0, _spray.bind(q))
func _gruss(n: String) -> void:
	sprich([[n, {Mia = ["Bis gleich am Schulhof?", "Schon mal nachts Bus gefahren? Musst du.", "Auf den Dächern liegen goldene Rollen. Ich sag nur."], "Frau Okoro" = ["Nicht anfassen, nur kaufen.", "Pakete? Immer. Gleich nebenan am Schaufenster."], Luis = ["Mit allem?", "Senf ist aus. War ein Scherz."], Falk = ["Was guckst du so?", "Übung, Neuling. Übung."], Vera = ["Halt still. Nein, doch nicht.", "Gutes Licht gibt es um halb sieben abends."], "Herr Klotz" = ["Zeit ist Geld. Granit auch."], Rudi = ["Immer Blinker setzen!", "Der Bus? Reine Zeitverschwendung."], "Käpt'n Jale" = ["Ablandiger Wind heute.", "Am Ende der Seebrücke beißen sie abends."], Nora = ["Höher ist besser.", "Nicht den Heckrotor anfassen!"]}[n].pick_random()]])
func _hotdog() -> void:
	if stand.geld < 3: stadt.game.hud.msg("Drei Dollar bräuchtest du schon", Color(1, .7, .5)); return
	geld(-3); stadt.sk.boost.Turbo = 14.0; Sfx.play("kauen", -5); stadt.game.hud.msg(["Mit Zwiebeln! Das gibt Schwung.", "Bester Hotdog der Stadt.", "Heiß, fettig, perfekt."].pick_random(), Color(1, .85, .5))

# ================================================================ Wiederholbares: Kurier, Taxi, Zeitfahrten
const TOUR := [{id = "t_brett", p = [-58, .16, 14], text = "Zeitfahrt: Marktrunde (Brett)", zeit = 75, r = 8.0, mit = "brett", lohn = 60, tore = [[-60, .5, 60], [-60, .5, 120], [0, .5, 120], [60, .5, 120], [60, .5, 60], [60, .5, 0], [0, .5, 0], [-60, .5, 0]]},
	{id = "t_auto", p = [306, .1, 172], text = "Zeitfahrt: Hafenring (Auto)", zeit = 105, r = 11.0, mit = "", lohn = 90, tore = [[300, .5, 120], [300, .5, 0], [300, .5, -120], [300, .5, -300], [420, .5, -300], [420, .5, -180], [420, .5, 0], [420, .5, 180], [420, .5, 300], [300, .5, 300], [300, .5, 180]]},
	{id = "t_boot", p = [447, .16, -62], text = "Zeitfahrt: Hafenbecken (Boot)", zeit = 85, r = 13.0, mit = "", lohn = 90, tore = [[520, -2.5, -40], [600, -2.5, 60], [650, -2.5, 180], [700, -2.5, 280], [600, -2.5, 340], [520, -2.5, 260], [510, -2.5, 120], [495, -2.5, -40]]},
	{id = "t_dach", p = [-190, .16, -44], text = "Zeitfahrt: Feuerleiter und zurück (zu Fuß)", zeit = 70, r = 3.5, mit = "", lohn = 70, tore = []}]
func _tour(t: Dictionary) -> void:
	var T: Array = t.tore; if t.id == "t_dach": var d := dach(-200, -50); T = [[d.x, d.y, d.z], t.p]
	aktiv = {id = t.id, titel = t.text, von = "", lohn = t.lohn, kap = 0, s = [{t = "rennen", tore = T, zeit = t.zeit, r = t.r, text = t.text, mit = t.mit}]}; schritt = 0; _schritt_an(); Sfx.play("horn", -6)
func _kurier() -> void:
	var O := []; for i in 4: var q: Array = FAHRTEN[randi() % FAHRTEN.size()]; O.append([q[0] * .6 - 80, q[1] * .7 + 30])
	aktiv = {id = "kurier", titel = "Kurierfahrt", von = "", lohn = 70, kap = 0, s = [{t = "liefern", orte = O, zeit = 260, text = "Liefere vier Pakete aus"}]}; schritt = 0; _schritt_an()
func _schicht() -> void: aktiv = {id = "schicht", titel = "Taxischicht", von = "", lohn = 40, kap = 0, s = [{t = "taxi", n = 4, text = "Vier Fahrgäste ans Ziel bringen"}]}; schritt = 0; _schritt_an()

# ================================================================ Basketball, Angeln, Sprühen
func _korb(k: Vector3) -> void: spiel = {art = "korb", k = k, t = 45.0, n = 0, kraft = 0.0, flug = false, v = Vector3.ZERO}; stadt.game.hud.msg("LEERTASTE halten und loslassen: werfen · F beendet", Color(1, .85, .45)); ball.visible = true; var d := k - stadt.sk.position; stadt.game.cam.yaw = atan2(d.x, d.z)
func _angeln() -> void: spiel = {art = "angel", t = randf_range(3.0, 8.0), biss = 0.0, n = 0}; stadt.game.hud.msg("Warte auf den Biss, dann F drücken · LEERTASTE beendet", Color(.6, .9, 1)); stadt.game.cam.yaw = PI / 2 - .5; _rute(); Sfx.play("platsch", -14, 1.8)
func _spray(q: Dictionary) -> void: spiel = {art = "spray", q = q, t = 3.2}; stadt.sk.fwd = -q.n
var rute: Node3D
func _rute() -> void:   ## Angel mit Schnur und Schwimmer
	if rute == null:
		rute = Node3D.new(); add_child(rute)
		for q: Array in [[.011, .022, 2.6, Color(.16, .10, .06), "R"], [.004, .004, 1.0, Color(.85, .88, .9), "S"], [.07, .05, .14, Color(.95, .18, .10), "P"]]: var n := MeshInstance3D.new(); var c := CylinderMesh.new(); c.top_radius = q[0]; c.bottom_radius = q[1]; c.height = q[2]; c.radial_segments = 6; c.rings = 1; n.mesh = c; var ma := StandardMaterial3D.new(); ma.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; ma.albedo_color = q[3]; n.material_override = ma; n.name = q[4]; rute.add_child(n)
	rute.visible = true
func _rute_stellen() -> void:
	var sk := stadt.sk; var t := Time.get_ticks_msec() * .001; var b := 1.0 if spiel.get("biss", 0.0) > 0 else 0.0; var a := sk.position + Vector3.UP * 1.02 + sk.fwd * .42; var e := a + (sk.fwd * .86 + Vector3.UP * (.52 - b * .22)).normalized() * 2.6; var w := sk.position + sk.fwd * 6.4; w.y = -2.58 + sin(t * 2.0) * .05 - b * (.18 + .08 * sin(t * 30.0))
	_stab(rute.get_node("R"), a, e, 1.0); _stab(rute.get_node("S"), w, e, e.distance_to(w)); (rute.get_node("P") as Node3D).position = w
func _stab(n: Node3D, a: Vector3, e: Vector3, l: float) -> void: var u := (e - a).normalized(); var r := u.cross(Vector3.FORWARD if absf(u.z) < .9 else Vector3.RIGHT).normalized(); n.transform = Transform3D(Basis(r, u * l, r.cross(u)), (a + e) * .5)
func _nebenbei(dt: float) -> void:
	if rute and rute.visible:
		if spiel.get("art", "") == "angel": _rute_stellen()
		else: rute.visible = false
	if spiel.is_empty(): return
	var sk := stadt.sk; var i: Controls = sk.inp
	if sk.st != Skater.S.FOOT: spiel = {}; ball.visible = false; return
	match spiel.art:
		"korb":
			var d: Vector3 = spiel.k - sk.position; spiel.t -= dt
			if not spiel.flug:
				sk.fwd = Vector3(d.x, 0, d.z).normalized(); fuss_halt(); stadt._sprung = true
				if i.jump_down: spiel.kraft = minf(spiel.kraft + dt * .85, 1.15); spiel.dr = true
				elif spiel.get("dr", false):
					spiel.dr = false; var e := Vector2(d.x, d.z).length(); var ziel := clampf(.30 + e * .062, .3, 1.0); var f: float = spiel.kraft / ziel; spiel.gut = absf(f - 1.0) < .085; spiel.p = sk.position + Vector3.UP * 2.05 + sk.fwd * .3; var w: Vector3 = spiel.k - spiel.p; var T := .75 + e * .055; if not spiel.gut: w *= clampf(f, .6, 1.35)
					spiel.v = Vector3(w.x / T, (w.y + 4.9 * T * T) / T, w.z / T); spiel.flug = true; spiel.ft = 0.0; spiel.T = T; spiel.kraft = 0.0; Sfx.play("whoosh", -14, 1.3)
				ball.position = sk.position + sk.fwd * .35 + Vector3.UP * lerpf(1.1, 1.75, clampf(spiel.kraft * 2.0, 0, 1))
			else:
				spiel.ft += dt; spiel.v.y -= 9.8 * dt; spiel.p += spiel.v * dt; ball.position = spiel.p; ball.rotation.x -= dt * 9.0
				if not spiel.gut and absf(spiel.ft - spiel.T) < dt: spiel.v = Vector3(-spiel.v.x * .4, 1.5, -spiel.v.z * .4); Sfx.play("board", -8, 1.4)
				if spiel.gut and spiel.ft >= spiel.T and not spiel.get("drin", false): spiel.drin = true; spiel.n += 1; spiel.v = Vector3(0, -2, 0); Sfx.play("korb", -2); stadt.game.hud.msg("DRIN!  %d Körbe" % spiel.n, Color(.7, 1, .6))
				if spiel.p.y < .3: spiel.v.y = absf(spiel.v.y) * .6; spiel.p.y = .3; if spiel.ft > spiel.T + .5: spiel.flug = false; spiel.drin = false
			if spiel.t <= 0 or stadt.taste.akt: stadt.taste.akt = false; _spiel_ende("korb", spiel.n, 4, "KÖRBE")
		"angel":
			fuss_halt(); sk.fwd = Vector3.RIGHT; spiel.t -= dt; stadt.fuss.art = "angeln"
			if spiel.t <= 0 and spiel.biss <= 0: spiel.biss = .85; Sfx.play("ding", -2, .7); stadt.game.hud.msg("BISS!  F", Color(1, .9, .3))
			elif spiel.biss > 0: spiel.biss -= dt; if spiel.biss <= 0: spiel.t = randf_range(3.0, 8.0); stadt.game.hud.msg("Weg war er …", Color(.7, .8, .9))
			if stadt.taste.akt:
				stadt.taste.akt = false
				if spiel.biss > 0: var f: Array = [["ein alter Turnschuh", 1], ["eine Flunder", 8], ["ein Zander", 14], ["ein Hafenaal", 11], ["ein goldener Karpfen", 40]][[0, 1, 1, 2, 2, 3, 3, 4][randi() % 8]]; spiel.n += 1; geld(f[1], "GEFANGEN: " + String(f[0]).to_upper()); Sfx.play("platsch", -8, 1.5); spiel.biss = 0.0; spiel.t = randf_range(4.0, 9.0)
				else: stadt.game.hud.msg("Zu früh", Color(1, .7, .5)); spiel.t = randf_range(3.0, 7.0)
			if i.jump_down: spiel = {}; stadt._sprung = true
		"spray":
			fuss_halt(); sk.fwd = -spiel.q.n; stadt.fuss.art = "spray"; spiel.t -= dt; spiel.q.l.modulate.a = clampf(1.0 - spiel.t / 3.2, .16, 1.0); Sfx.loop("spruehen", .5)
			if spiel.t <= 0:
				Sfx.loop("spruehen", 0.0); stand.funde[spiel.q.id] = true; var n := tags.filter(func(q: Dictionary) -> bool: return stand.funde.has(q.id)).size(); geld(15, "WAND %d/%d" % [n, tags.size()]); if n == tags.size(): geld(300, "ALLE WÄNDE BUNT")
				spiel = {}; sichern()
	if spiel and spiel.art == "korb": stadt.fuss.art = "werfen"; stadt.fuss.kraft = clampf(spiel.kraft, 0, 1) if not spiel.flug else 0.0
func fuss_halt() -> void: stadt.sk.vel.x = 0; stadt.sk.vel.z = 0
func _spiel_ende(id: String, n: int, je: int, w: String) -> void:
	ball.visible = false; spiel = {}; var r: int = int(stand.rekord.get(id, 0)); if n > r: stand.rekord[id] = n; stadt.game.hud.msg("NEUER REKORD: %d %s" % [n, w], Color(1, .85, .3))
	if n > 0: geld(n * je, "%d %s" % [n, w])
	sichern()

# ================================================================ Fundstücke: goldene Rollen auf Dächern und an versteckten Orten, Wände zum Besprühen
func _rollen() -> void:
	var m: Mesh = null; var g: Node = (load("res://assets/items.glb") as PackedScene).instantiate(); for n: MeshInstance3D in g.find_children("Wheel", "MeshInstance3D", true, false): m = n.mesh
	g.free(); var P := []; var L: Array = stadt.welt.info.leiter; for i in range(6, L.size(), 13): var q: Array = L[i]; P.append(Vector3(q[0] - q[2] * 2.6, q[5] + .3, q[1] - q[3] * 2.6))
	for q: Array in [[-300, -4.4, 46], [180, -4.4, 88], [100, -5.4, 240], [300, -4.4, -10], [498, 1.2, 22], [-92, 3.2, -188], [558, 13.8, 215], [-391, 1.9, 214.5], [222, 13.2, 268], [327, -1.6, 82]]: P.append(Vector3(q[0], q[1], q[2]))
	for i in P.size():
		var n := MeshInstance3D.new(); n.mesh = m; var mat := StandardMaterial3D.new(); mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; mat.albedo_color = Color(1.0, .72, .18); n.material_override = mat; n.position = P[i]; n.scale = Vector3.ONE * 1.3; n.visibility_range_end = 90.0; add_child(n); rollen.append({id = "r%d" % i, n = n, p = P[i]})
func _funde() -> void:
	var c: Vector3 = stadt.sk.position + Vector3.UP * .7; var t := Time.get_ticks_msec() * .001
	for q in rollen:
		if not q.n.visible: continue
		var d := c.distance_squared_to(q.p); if d < 3000.0: q.n.rotation.y = t * 2.0
		if d < 2.4:
			stand.funde[q.id] = true; q.n.visible = false; var n := rollen.filter(func(x: Dictionary) -> bool: return stand.funde.has(x.id)).size(); Sfx.play("wheel"); stadt.game.fx.burst(q.p, Color(1, .8, .3)); stadt.game.fx.ring(q.p, Color(1, .8, .3), 2.6); geld(25, "GOLDROLLE %d/%d" % [n, rollen.size()]); if n == rollen.size(): geld(1000, "ALLE GOLDROLLEN")
			sichern(false)
func rollen_n() -> int: return rollen.filter(func(x: Dictionary) -> bool: return stand.funde.has(x.id)).size()
func _waende() -> void:
	var i := 0
	for q: Array in [["HI", -262, 126.92, 0, -1], ["NOBODY", -189.92, 133, 1, 0], ["FORK", 346.08, -44, 1, 0], ["KANT\nSTEIN", 330, -54.08, 0, -1], ["SK8", 356.54, -290.88, 0, -1], ["OLLIE", -234.83, 206.75, 0, 1], ["NFC", 234.69, -153.25, 0, 1], ["TWIST", 167.88, 281.4, 1, 0], ["ROLL", -205.6, -249.12, 0, 1], ["BLOCK", -124.7, -273.25, 0, 1]]:
		var n := Vector3(q[3], 0, q[4]); var l := Label3D.new(); l.text = q[0]; l.font = Ui.fa; l.font_size = 220; l.pixel_size = .0072; l.outline_size = 46; l.modulate = [Color(1, .45, .15), Color(.25, .8, 1), Color(1, .85, .2), Color(.95, .3, .6), Color(.45, 1, .5)][i % 5]; l.outline_modulate = Color(.06, .05, .08); l.shaded = false; l.double_sided = false; l.position = Vector3(q[1], 1.75, q[2]) + n * .06; l.basis = Basis(Vector3.UP, atan2(n.x, n.z)); l.visibility_range_end = 90.0; add_child(l); tags.append({id = "w%d" % i, l = l, p = Vector3(q[1], .16, q[2]) + n * 1.2, n = n}); i += 1
## Leute, die einfach da sind: auf Bänken, vor Läden, beim Zuschauen
func _gruppen() -> void:
	var r := RandomNumberGenerator.new(); r.seed = 12; var L := []; var f := stadt.welt.moebel; var B: Array = stadt.welt.info.moebel.Bank
	for i in int(B[1]):
		if r.randf() < .45: var k := (int(B[0]) + i) * 6; var y := f[k + 3]; var o := r.randf_range(-.6, .6); L.append([Vector3(f[k], f[k + 1] - .02, f[k + 2]) + Basis(Vector3.UP, y) * Vector3(o, 0, -.02), y, 1, r.randf(), r.randi() % 3])
	for q: Array in [["markt", 16, 26.0], ["schulhof", 9, 17.0], ["skatepark", 7, 20.0], ["bank", 8, 22.0], ["museum", 9, 20.0], ["brunnen", 9, 16.0], ["kreuzung", 0, 14.0]]:
		for i in q[1]:
			var a := r.randf() * TAU; var p: Vector3 = orte[q[0]] + Vector3(cos(a), 0, sin(a)) * q[2] * r.randf_range(.5, 1.0); var h := PhysicsRayQueryParameters3D.create(p + Vector3.UP * 3.0, p - Vector3.UP * 2.0, 1); L.append([p, r.randf() * TAU, [3, 3, 6, 4, 0][r.randi() % 5], r.randf(), r.randi() % 3, h])
			if r.randf() < .5: var y: float = L[-1][1]; L.append([p + Vector3(-sin(y), 0, -cos(y)) * 1.1, y + PI, 3, r.randf(), r.randi() % 3, null])
	_setzen.call_deferred(L)
func _setzen(L: Array) -> void:
	await get_tree().physics_frame; await get_tree().physics_frame; var O := []; var W := get_world_3d().direct_space_state
	for q: Array in L:
		if q.size() > 5:
			var h := W.intersect_ray(PhysicsRayQueryParameters3D.create(q[0] + Vector3.UP * 3.0, q[0] - Vector3.UP * 1.5, 1)); if h.is_empty() or h.normal.y < .95 or h.position.y > 1.4 or h.position.y < 0: continue
			q[0] = h.position
		O.append(q)
	stadt.leute.gruppe(O)
	for n: String in figuren: _figuren_stellen(); break

# ================================================================ Zielmarken
func _saeule(c: Color) -> MeshInstance3D:
	var n := MeshInstance3D.new(); var m := CylinderMesh.new(); m.top_radius = 1.1; m.bottom_radius = 1.1; m.height = 60.0; m.cap_top = false; m.cap_bottom = false; m.radial_segments = 20; m.rings = 1; n.mesh = m; var s := ShaderMaterial.new(); s.shader = load("res://shaders/stadt_marke.gdshader"); s.set_shader_parameter("farbe", c); n.material_override = s; n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; add_child(n); return n
func _tore() -> void:
	for n in saeulen: n.queue_free()
	saeulen.clear()
	if aktiv.is_empty() or aktiv.s[schritt].t != "rennen": return
	for i in mini(2, ziele.size()):
		var n := MeshInstance3D.new(); var m := TorusMesh.new(); var r: float = aktiv.s[schritt].r; m.inner_radius = r * .52; m.outer_radius = r * .60; m.rings = 28; m.ring_segments = 8; n.mesh = m; var s := StandardMaterial3D.new(); s.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; s.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; s.albedo_color = Color(1, .62, .15, .95) if i == 0 else Color(.5, .85, 1, .45); n.material_override = s; var d := (ziele[i] - (stadt.ort() if i == 0 else ziele[i - 1])); d.y = 0; n.position = ziele[i] + Vector3.UP * (r * .35 if ziele[i].y < 20 else 0.0); n.basis = Basis(Vector3.UP, atan2(d.x, d.z)) * Basis(Vector3.RIGHT, PI / 2); add_child(n); saeulen.append(n)
