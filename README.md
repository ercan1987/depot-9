# Depot 9

**Im Browser spielen: https://ercan1987.github.io/depot-9/**

3D-Skatespiel im Stil der Arcade-Klassiker um 2000 mit sieben Leveln (Auswahl im Hauptmenü):
1. **Lokhalle** auf fünf Ebenen: Keller, Halle, Galerie, Dachboden und Dach, dazu der Hof.
2. **Freizeitpark Funkeltal** auf sechs Ebenen: Wartungstunnel, Geisterbahn, Rummelplatz, Hochsteg, Dächer und Gipfel. Die Achterbahn ist Grind-Strecke und Fahrgeschäft zugleich.
3. **Einkaufszentrum Miramar** bei Nacht auf sechs Ebenen: Tiefgarage, Erdgeschoss, zwei Galerien, Technikgeschoss und Parkdach, verbunden durch laufende Rolltreppen, Aufzug, Parkhausspirale und Lüfter. Mit Einkaufswagen-Rennen vom Dach bis in die Garage.
4. **Hafen Kap Klabauter** unter freiem Himmel auf sechs Ebenen: Trockendock mit Pumpenkammer, Kai mit Fischmarkt, Containerstapel, der Frachter „Hoffnung III“, Aufbauten mit Leuchtturm und ganz oben der Portalkran „Greta“. Krankatze und Hafenschlepper lassen sich selbst fahren.
5. **Flughafen Bodennebel International** am Abend auf sechs Ebenen: Gepäckkeller, Vorfeld mit Startbahn, Abflughalle mit Gates, begehbarer Jumbo, Dächer und Tower. Ein Propellerflugzeug mit Fallschirm und ein Gepäckzug lassen sich selbst fahren, das lange Gepäckband trägt Skater vom Check-in durch den Keller bis aufs Karussell. Der Betrieb ist stillgelegt und ringsum eingezäunt; nur auf der Piste wird noch gestartet und gelandet.
6. **Filmstudio Nebelglanz** zur blauen Stunde auf sechs Ebenen: Requisitenfundus, Studiogelände mit Westernstadt und Stuntplatz, zwei Filmhallen, Beleuchtergalerien, Dächer und Wasserturm. In Halle 1 herrscht Mondschwerkraft, in Halle 2 sitzt der Riesenfrosch Quakor. Stuntauto, Kamerakran und Studio-Express lassen sich selbst fahren, sechs Zünder lösen Spezialeffekte aus.
7. **Skigebiet Frostnase** bei Polarlicht auf sechs Ebenen: Eishöhle, Weihnachtsdorf, Funpark, Nasenalm, Gletscher und Gipfel, 63 m Höhenunterschied am Stück. Hier wird Snowboard gefahren: Torlauf, Superpipe, Big Air, Skiflugschanze, Waldabfahrt. Zweierbob, Sessellift, Schneemobil und Pistenraupe lassen sich selbst fahren, sechs Zünder lösen unter anderem eine Lawine aus.

**Regel für Rampen, seit Version 8 in allen Leveln:** Über jeder senkrechten Kante sind mindestens 4,3 m frei, davor ist Platz für Anlauf und dahinter eine Landefläche. `tests/rampen` fährt jede Kante nach und zählt Deckenstöße. Seit Version 13 passt sich der Absprung außerdem der Deckenhöhe an.

Godot 4.8, Compatibility-Renderer (läuft im Browser).
Öffnen: `project.godot` in Godot 4.8 laden, F5.

## Aufbau
| Ort | Inhalt |
|---|---|
| `scenes/main.tscn` | Spiel (Kamera, Sonne, Umgebung) |
| `scenes/depot.tscn` | Level (Geometrie + Requisiten) |
| `scripts/skater.gd` | Skate-Physik; Stellschrauben stehen oben als Konstanten |
| `scripts/rig.gd` | Prozedurale Animation, IK, Sturz-Ragdoll |
| `scripts/tricks.gd` | Trickliste, Punkte, Specials |
| `scripts/controls.gd` | Eingabe mit Puffern (Tastatur, Gamepad, Touch) |
| `scripts/fx.gd` | Funken, Staub, Sammel-Effekte |
| `scripts/cam.gd` | Verfolger- und Halfpipe-Kamera |
| `scripts/combo.gd` | Punkte, Multiplikator, Special-Leiste |
| `scripts/level.gd` | Grundlage aller Level und die Lokhalle: Materialien, Kollision, Rails, Tor, Sammelobjekte |
| `scripts/park.gd` | Freizeitpark: Achterbahn, Riesenrad, Karussell, Schiffschaukel, Autoscooter, Gespenster |
| `scripts/mall.gd` | Einkaufszentrum: Einkaufswagen und Rennen, Rolltreppen, Schaufenster, Bowling, Wischroboter, Bodenspiegelungen |
| `scripts/hafen.gd` | Hafen: Wasser, Schlepper und Rennen, Krankatze mit Containern, Möwen, Leuchtturm |
| `scripts/flug.gd` | Flughafen: Flugzeug und Ringflug, Fallschirm, Linienflug, Gepäckzug, Gepäckband, Rollsteige, Gepäckkarussell, Strahlschub, Abflugtafel |
| `shaders/wiese.gdshader` | Wiese rund um den Flughafen mit Gebäudeschatten und Dunst |
| `assets/flug/` | Alle Daten des Flughafens, eigenes Paket (`docs/flug.pck`) |
| `scripts/studio.gd` | Filmstudio: Stuntauto und Rundkurs, Kamerakran, Studio-Express, Quakor, sechs Spezialeffekte, Mondschwerkraft |
| `shaders/kegel.gdshader` | Lichtkegel der Scheinwerfer |
| `assets/studio/` | Alle Daten des Filmstudios, eigenes Paket (`docs/studio.pck`) |
| `scripts/ski.gd` | Skigebiet: Bob, Sessellift, Schneemobil und Bergrennen, Pistenraupe, Torlauf, Skiflug, Lawine, Yeti, sechs Zünder |
| `scripts/ski_welt.gd` | Skigebiet, Optik: Schnee, Bergkulisse, Polarlicht, Schneefall, Pulverschnee und Spuren |
| `shaders/schnee.gdshader`, `kulisse`, `aurora`, `tanne` | Schneedecke mit Glitzern, Berge am Horizont, Polarlicht, Nadelbäume |
| `assets/ski/` | Alle Daten des Skigebiets, eigenes Paket (`docs/ski.pck`) |
| `shaders/wasser.gdshader` | Hafenwasser mit Wellen, Schaum und Spiegelung |
| `assets/hafen/` | Alle Daten des Hafens, eigenes Paket (`docs/hafen.pck`) |
| `assets/mall/` | Alle Daten des Einkaufszentrums, eigenes Paket (`docs/mall.pck`) |
| `assets/park/` | Alle Daten des Freizeitparks, im Browser ein eigenes Paket (`docs/park.pck`) |
| `scripts/game.gd` | Run, Ziele, Gaps |
| `scripts/hud.gd` | Anzeige im Spiel: Punkte, Zeit, Combo, Ziele, Meldungen, Tipps |
| `scripts/menu.gd` | Alle Menüseiten (Maus, Tasten, Gamepad, Finger) |
| `scripts/ui.gd` | Zeichenhilfen: Farben, Flächen, Balken, Tasten |
| `scripts/opt.gd` | Einstellungen (Kamera, Grafik, Tipps) |
| `scripts/umland.gd` | Waldrand und Häuserzeilen am Horizont |
| `assets/**/extra.*`, `sicht.bin`, `klein.glb` | Nachträgliche Kollision, Sichtsperren für die Kamera, umstoßbarer Kleinkram |
| `assets/level.json` | Startpunkte, Rails, Gaps, Sammelobjekte (von Hand änderbar) |
| `tools/` | Level-Generator und Licht-Bake (Python + Blender-Modul `bpy`) |
| `scripts/sfx.gd` | Musik, Geräusche, Lautstärken |
| `tests/` | Automatische Fahrer und Stresstest |

## Steuerung
| Aktion | Tastatur | Gamepad |
|---|---|---|
| Lenken, in der Luft drehen | Pfeile / WASD, Q / E | Stick, LB / RB |
| Ollie | Leertaste | A |
| Fliptrick (springt am Boden selbst ab) | J + Richtung | X |
| Grab | L + Richtung | B |
| Grind, Lip-Trick, Wallride (springt selbst auf die Kante) | K halten | Y |
| Manual | Shift / O | RT |
| Revert | Q / E nach der Landung | LB / RB |
| Achterbahn: Hände hoch / abspringen | L halten / Leertaste | B / A |
| Einkaufswagen: Gas / driften / Hände hoch / abspringen | hoch / runter / L / Leertaste | Stick / B / A |
| Hafenschlepper (fährt von selbst an): schneller / zurück / hupen / abspringen | hoch / runter / L / Leertaste | Stick / B / A |
| Flugzeug: steigen / sinken und landen / Kurve / Absprung mit Fallschirm | hoch / runter / links, rechts / Leertaste | Stick / A |
| Fallschirm öffnen (ab 8 m Höhe) / lenken / bremsen | Leertaste / links, rechts / runter | A / Stick |
| Krankatze: fahren / heben, senken / aussteigen | links, rechts / hoch, runter / Leertaste | Stick / A |
| Halfpipe-Kamera wechseln | C | – |
| Nächster Titel / Musik an, aus | N / M | – |
| Nächste Ziele einblenden | Tab halten | Back halten |
| Pause / Neustart | Esc / R | Start / – |

## Fünf Ebenen und Sammelalbum
Rampen, Stiegen, Aufzug (Keller, Halle, Galerie, Dach) und Turbolüfter verbinden die Ebenen. Aufzug und Lüfter lösen beim Drauffahren aus.
Mixtapes, Goldrollen, Spraydosen, Geldbündel, Geheimorte und Gaps bleiben im Album gespeichert. D-E-P-O-T, Uhren und Turbo-, Sprung-, Balance- und X2-Marken gelten für den laufenden Run.

## Freizeitpark
- **Achterbahn „Donnerpfeil“**: am Bahnsteig zum ersten Wagen rollen. Während der Fahrt bringen Hände hoch Punkte, mit der Leertaste springt man samt Board ab. Auf den Schienen kann man auch grinden, durch den Looping hindurch.
- **Riesenrad**: hält an, sobald man unten wartet; in der Gondel stehen bleiben und oben abspringen.
- **Karussell** schleudert nach außen, die **Schiffschaukel** wirft auf den Hochsteg, **Trampoline** und **Hau den Lukas** verbinden die Ebenen.
- Freifahrten, Goldteddys, Liebesäpfel, Geldbündel, Geheimorte und Gaps landen im Album, getrennt von der Lokhalle.

## Einkaufszentrum
- **Einkaufswagen**: einfach hineinrollen. Das Rennen startet am Zielstreifen auf dem Parkdach Ost und führt durch 29 Tore über alle Etagen bis auf den Grund der Parkhausspirale. Unter 70 Sekunden gibt es das Ziel, die Bestzeit wird gespeichert. Im Stand holt „runter“ den Wagen rückwärts aus Ecken.
- **Rolltreppen und Fahrsteige** laufen wirklich, die mittlere Bahn ist eine feste Rampe. **Betten** im Möbelhaus und das **Bällebad** schleudern eine Etage höher, die **Lüfter** im Technikgeschoss aufs Dach.
- **Schaufenster** zerspringen bei Tempo, **Kegel** fallen, **Wischroboter** lassen sich umschubsen, die **Riesenplatte** dreht sich.
- Videokassetten, Goldenten, Slush-Becher, Geldbündel, Geheimorte und Gaps haben ein eigenes Album.

## Hafen
- **Hafenschlepper „Moppel“**: am Anleger hineinrollen. Das Rennen geht durch 16 Bojentore rund um den Frachter. Unter 50 Sekunden gibt es das Ziel, die Bestzeit wird gespeichert.
- **Krankatze**: mit dem Aufzug am Kranbein nach oben. Der Haken klinkt von selbst ein, sobald er auf einem Container aufsitzt, und löst sich auf der markierten Fläche. Drei Container sind umzusetzen.
- **Wasser**: wer hineinfällt, steht nach dem Platscher wieder an Land.
- **Möwen** lassen sich aufscheuchen, das **Nebelhorn** am Leuchtturm tutet, **Dampfkissen** und **Markisen** verbinden die Ebenen.
- Flaschenpost, Goldanker, Clownfische, Geldbündel, Geheimorte und Gaps haben ein eigenes Album.

## Flughafen
- **Propellerflugzeug „Hummel“**: am östlichen Ende der Startbahn hineinrollen, es rollt von selbst an. Hoch = steigen, runter = sinken und landen, links/rechts = Kurve. Der Ringflug geht durch 17 Ringe, einmal quer durch den Hangar. Unter 45 Sekunden gibt es das Ziel, die Bestzeit wird gespeichert. Frontal gegen eine Wand heißt Bruchlandung.
- **Fallschirm**: öffnet sich nach dem Absprung aus dem Flugzeug von selbst. Aus mehr als 8 m Höhe öffnet ihn die Leertaste auch sonst, etwa beim Sprung vom Tower. Lenken mit links/rechts, bremsen mit runter. Ziel ist die Punktlandung auf dem H des Terminaldachs.
- **Gepäckzug**: der gelbe Schlepper steht am Rand des Vorfelds. Jeder eingesammelte Koffer hängt einen Karren an. Zehn Koffer in 60 Sekunden sind das Ziel, bei einem harten Aufprall geht der letzte verloren.
- **Gepäckband**: 179 m durch das Terminal, so wie ein Koffer reist: am Check-in aufs Band, an der Galerie entlang, die Rutsche hinunter in den Gepäckkeller, durchs Röntgengerät und über das Steigband hinauf zum Karussell in der Gepäckausgabe. Mitfahren im Stehen klappt genauso wie Skaten, Koffer lassen sich vom Band kicken.
- **Linienflug BN 1**: Steht die „Hummel“ ungenutzt herum, rollt sie auf der Piste von selbst an, hebt ab, dreht eine Platzrunde und landet wieder. Danach kann man wie gewohnt einsteigen.
- **Zaun**: Das Gelände endet überall an einem sichtbaren Zaun oder Schiebetor. An beiden Enden der Piste öffnen die Tore nur für Flugzeuge.
- **Rollsteige, Gepäckbänder und das Gepäckkarussell** nehmen den Skater mit. Das laufende **Triebwerk** schiebt ihn übers Vorfeld, **Düsen** heben ihn auf Tragfläche, Tower und Hangardach.
- Reisepässe, Goldflieger, Tomatensäfte, Geldbündel, Geheimorte und Gaps haben ein eigenes Album.

## Filmstudio
- **Stuntauto „37“**: steht links vom Kamerakran, einfach hineinrollen. Hoch = Vollgas, runter = bremsen und zurück, links/rechts = lenken. Der Rundkurs führt durch 14 Tore: durch den Feuerring, um die Hallen, durch die Westernstadt und am Wassertank vorbei. Unter 28 Sekunden gibt es das Ziel, die Bestzeit wird gespeichert. Ein Sprung von mindestens 18 m durch den Feuerring ist ein eigenes Ziel.
- **Kamerakran**: unten am Korb einsteigen. Links/rechts dreht, hoch/runter hebt und senkt. Fünf Klappen in 25 Sekunden sind das Ziel. Wer mit Schwung abspringt, nimmt den Schwung mit.
- **Studio-Express**: am Bahnhof Staubloch einsteigen. 500 m über die Hallendächer, durch das Dach an Quakors Maul vorbei, Looping, Fundus und Westernstadt. Die Schiene lässt sich auch grinden.
- **Sechs Zünder** (rote Kisten): Bankfassade kippt um und wird zur Schanze (am offenen Fenster passiert nichts), Rakete nimmt mit aufs Dach, Quakor wacht auf, Ölfässer schleudern auf den Regieturm, Regen über der Westernstadt, Felsbrocken rollt die Canyonrutsche hinunter.
- **Mondhalle**: 45 % Schwerkraft, also etwa doppelt so hohe und lange Sprünge. Über dem großen Krater hängt eine Mondfähre als Landeziel.
- **Quakor**: Die Zunge ist die Auffahrt, im Maul sitzt ein Rülpser, der auf die Galerie schleudert.
- Filmrollen, Goldmöpse, Popcorntüten, Geldbündel, Geheimorte und Gaps haben ein eigenes Album.

## Skigebiet
- **Snowboard statt Skateboard**: eigene Tricks (Backflip, Rodeo, Misty, Method, Stalefish …), längere Flüge, Tempo bis 26 m/s. Wer sauber landet, bekommt Schwung dazu, Turbostreifen beschleunigen. Bergauf geht es langsam, dafür gibt es Lift, Schneemobil und Schneekanonen.
- **Torlauf**: vom Gipfel ins Dorf durch 15 Tore, jedes verpasste Tor kostet Zeit. Unter 16 Sekunden gibt es das Ziel.
- **Skiflugschanze**: westlich vom Gipfel mit dem Aufzug auf den Turm. 36 m sind das Ziel.
- **Zweierbob**: an der Talstation einsteigen, Kettenzug zum Gipfel, dann rund 400 m Eiskanal mit Spirale über dem Dorf. Links/rechts legt den Bob in die Kurve. Unter 20 Sekunden gibt es das Ziel. Abspringen lohnt sich: Die Flüge gehen quer übers Dorf.
- **Sessellift**: unten einsteigen, unterwegs jederzeit abspringen, oben von selbst aussteigen.
- **Schneemobil**: Bergrennen durch 13 Tore vom Dorf bis zum Gipfel, Ziel unter 26 Sekunden.
- **Pistenraupe**: walzt Schneemänner platt (zwölf sind das Ziel) und bricht das Eis auf dem See.
- **Sechs Zünder**: Lawine, Feuerwerk mit Raketenritt, Yeti (wirft Besucher auf den Gletscher), Eissprengung, Eiszapfenregen, Weihnachtsbaum.
- **Schneller als das Wasser**: Mit genug Tempo trägt der Teich, sonst nicht.
- Schneekugeln, Goldyetis, Lebkuchen, Geldbündel, Geheimorte und Gaps haben ein eigenes Album.

## Punkte beim Grinden
Dieselbe Rail bringt in einer Combo nur beim ersten Mal einen Multiplikator, danach 25 % der Punkte. Sie nutzt sich außerdem ab und erholt sich in etwa 40 Sekunden (`scripts/combo.gd`).

## Tests
Aufruf: `godot --headless --fixed-fps 60 res://tests/<name>.tscn`
- `novice`: fährt wie ein Anfänger, zählt Landungen und Stürze
- `tour`: prüft, ob alle Verbindungen zwischen den Ebenen befahrbar sind
- `tourp`: dasselbe für den Freizeitpark samt Fahrgeschäften
- `tourm`: dasselbe für das Einkaufszentrum samt Rennen
- `tourh`: dasselbe für den Hafen samt Schlepper-Rennen und Kranführer
- `tourf`: dasselbe für den Flughafen samt Ringflug, Kofferjagd, Gepäckband, Linienflug und Punktlandung
- `tourst`: dasselbe für das Filmstudio samt Rundkurs, Kamerafahrt, Studio-Express und allen Spezialeffekten
- `tourski`: dasselbe für das Skigebiet samt Torlauf, Bob, Sessellift, Bergrennen, Lawine und Raketenritt
- `tunnel`, `bobsprung`, `bigair`: Eistunnel auf Lücken prüfen, Absprünge aus dem Bob und vom großen Kicker vermessen
- `rampen`: fährt jede senkrechte Kante an und misst Flughöhe, Deckenstöße und Stürze (`-- halle`, `-- park`, `-- mall`, `-- hafen`, `-- flug`, `-- studio`, `-- ski`)
- `fuzz`: zufällige Eingaben auf allen Ebenen, sucht Festhängen und Herausfallen (`-- 1 park`, `-- 1 mall`, `-- 1 hafen`, `-- 1 flug`, `-- 1 studio`, `-- 1 ski`)
- `stuck`: sucht Sammelobjekte in Wänden oder unerreichbarer Höhe (`-- park`, `-- mall`, `-- hafen`, `-- flug`, `-- studio`, `-- ski`)
- `kletter`: misst Rucke auf Riesenrad, Karussell, Schiff und in der Achterbahn
- `farm`: versucht, an einer Rail endlos Punkte zu sammeln
- `smooth`: misst Rucke von Kamera und Figur
- `klein`: fährt jeden umstoßbaren Gegenstand an (`-- hafen`)
- `dicht`: prüft, ob Fensterscheiben von beiden Seiten halten
- `blick`: schreibt Kamerastellungen mit; `tools/nachbearbeitung/blick.py` zählt daraus Blicke durch Wände und ins Leere
- `menus`, `anzeige`: Bilder aller Menüs und Spielanzeigen (braucht ein Fenster)

## Online-Version aktualisieren
In Godot *Projekt → Exportieren → Web* nach `docs/index.html` exportieren (Threads aus) und die Pakete *Park*, *Mall*, *Hafen*, *Flug*, *Studio* und *Ski* als `docs/park.pck`, `docs/mall.pck`, `docs/hafen.pck`, `docs/flug.pck`, `docs/studio.pck` und `docs/ski.pck` (`godot --headless --export-pack Mall docs/mall.pck`). `config/version` in `project.godot` erhöhen, sonst laden Browser die alten Pakete. Dann committen und pushen. GitHub Pages liefert den Ordner `docs/` aus.

## Level ändern
Sammelobjekte, Gaps und Startpunkt: `assets/level.json`.
Rampen, Wände, Rails: `tools/build_level.py` und `tools/level_ext.py` (Keller, Dachboden, Dach), danach `bake.py`, `post.py`, `pano.py`, `assets.py`. Das Licht ist fest eingebacken, deshalb braucht neue Geometrie einen neuen Bake.

Freizeitpark: `tools/park/` (`park_build.py` → `bake_p.py` → `post_p.py` → `pano_p.py` → `assets_p.py`, Fahrgeschäfte in `rides_p.py`, Klänge in `music/`).

Einkaufszentrum: `tools/mall/` (`mall_build.py` → `bake_m.py` → `post_m.py` → `pano_m.py` → `assets_m.py`, bewegte Dinge in `rides_m.py`, Schilder in `decals_m.py`). Baut auf Hilfsfunktionen aus `tools/park/` auf.

Hafen: `tools/hafen/` (`hafen_build.py` → `bake_h.py` → `post_h.py` → `pano_h.py` → `assets_h.py`, bewegte Dinge in `rides_h.py`, Himmel in `himmel_h.py`, Klänge in `music/`).

Flughafen: `tools/flug/` (`flug_build.py` → `bake_f.py` → `post_f.py` → `pano_f.py` → `assets_f.py`, bewegte Dinge in `rides_f.py`, Himmel in `himmel_f.py`, Klänge in `music/`).

Filmstudio: `tools/studio/` (`studio_build.py` → `bake_s.py` → `post_s.py` → `pano_s.py` → `assets_s.py`, bewegte Dinge in `rides_s.py`, Himmel in `himmel_s.py`, Texturen in `tex_s.py`, Schilder in `decals_s.py`, Klänge in `music/`). `frei.py` prüft den Freiraum der Bahn.

Skigebiet: `tools/ski/` (`ski_build.py` → `bake_b.py` → `post_b.py` → `pano_b.py` → `assets_b.py`; Berg in `gelaende.py`, bewegte Dinge in `rides_b.py`, Bergkulisse in `fern_b.py`, Kleidung in `winter_b.py`, Klänge in `music/`).

**Danach immer nachbearbeiten** (`tools/nachbearbeitung/`): `fix.py` gibt Requisiten und Bauteilen Kollision und trennt Kleinkram ab, `sicht.py` legt Sichtsperren für die Kamera an, `ruecken.py` ergänzt Rückseiten, wo man Flächen von hinten sieht (braucht Mitschriften aus `tests/blick`).

Prüfen, ob Rampen genug Luft, Anlauf und Landung haben: `tools/pruef/karte.py`.

## Herkunft der Inhalte
Leveldesign, Code, Grafiken, Graffiti, Board und Mütze: eigens für dieses Spiel erstellt.
Außer den Schriften ist alles Übrige CC0 (gemeinfrei, auch kommerziell nutzbar):
- Texturen, Requisiten, Himmel: Poly Haven (polyhaven.com)
- Körper, Kleidung, Skelett: MakeHuman Community, CC0-Freigabe 2020
- Musik: neunundzwanzig eigene Titel, der Karussellwalzer und die Fahrstuhlmusik (`tools/music/`, `tools/park/music/`, `tools/mall/music/`, `tools/hafen/music/`, `tools/flug/music/`, `tools/studio/music/`, `tools/ski/music/`), eingespielt mit den CC0-Samples von Karoryfer Lecolds (big-rusty-drums, emilyguitar, growlybass); dazu „Fast cheerful punk rock (lo-fi)“ und „Punk Hardcore – Flesh and Blood“ (opengameart.org)
- Geräusche (`tools/sfx3.py`) aus CC0-Aufnahmen von opengameart.org: Holzbrüche, Schläge, Metall- und Holztreffer, Schritte, Schwünge, Aufzugtüren, Dampfkessel, Lüfter, Münzen, Power-ups
- Publikum (opengameart.org): „Applause in a large hall or church“, „Cheers“, „Au Yeah“

Schriften: Anton, Barlow Condensed (SIL Open Font License), Permanent Marker (Apache License 2.0)
