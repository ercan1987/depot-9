# Depot 9

**Im Browser spielen: https://ercan1987.github.io/depot-9/**

3D-Skatespiel im Stil der Arcade-Klassiker um 2000 mit zehn Leveln und einem Adventure-Modus in einer offenen Großstadt (Auswahl im Hauptmenü):
1. **Lokhalle** auf fünf Ebenen: Keller, Halle, Galerie, Dachboden und Dach, dazu der Hof.
2. **Freizeitpark Funkeltal** auf sechs Ebenen: Wartungstunnel, Geisterbahn, Rummelplatz, Hochsteg, Dächer und Gipfel. Die Achterbahn ist Grind-Strecke und Fahrgeschäft zugleich.
3. **Einkaufszentrum Miramar** bei Nacht auf sechs Ebenen: Tiefgarage, Erdgeschoss, zwei Galerien, Technikgeschoss und Parkdach, verbunden durch laufende Rolltreppen, Aufzug, Parkhausspirale und Lüfter. Mit Einkaufswagen-Rennen vom Dach bis in die Garage.
4. **Hafen Kap Klabauter** unter freiem Himmel auf sechs Ebenen: Trockendock mit Pumpenkammer, Kai mit Fischmarkt, Containerstapel, der Frachter „Hoffnung III“, Aufbauten mit Leuchtturm und ganz oben der Portalkran „Greta“. Krankatze und Hafenschlepper lassen sich selbst fahren.
5. **Flughafen Bodennebel International** am Abend auf sechs Ebenen: Gepäckkeller, Vorfeld mit Startbahn, Abflughalle mit Gates, begehbarer Jumbo, Dächer und Tower. Ein Propellerflugzeug mit Fallschirm und ein Gepäckzug lassen sich selbst fahren, das lange Gepäckband trägt Skater vom Check-in durch den Keller bis aufs Karussell. Der Betrieb ist stillgelegt und ringsum eingezäunt; nur auf der Piste wird noch gestartet und gelandet.
6. **Filmstudio Nebelglanz** zur blauen Stunde auf sechs Ebenen: Requisitenfundus, Studiogelände mit Westernstadt und Stuntplatz, zwei Filmhallen, Beleuchtergalerien, Dächer und Wasserturm. In Halle 1 herrscht Mondschwerkraft, in Halle 2 sitzt der Riesenfrosch Quakor. Stuntauto, Kamerakran und Studio-Express lassen sich selbst fahren, sechs Zünder lösen Spezialeffekte aus.
7. **Skigebiet Frostnase** bei Polarlicht auf sechs Ebenen: Eishöhle, Weihnachtsdorf, Funpark, Nasenalm, Gletscher und Gipfel, 63 m Höhenunterschied am Stück. Hier wird Snowboard gefahren: Torlauf, Superpipe, Big Air, Skiflugschanze, Waldabfahrt. Zweierbob, Sessellift, Schneemobil und Pistenraupe lassen sich selbst fahren, sechs Zünder lösen unter anderem eine Lawine aus.
8. **Raumstation „Schraube locker“** in der Erdumlaufbahn auf sieben Ebenen: Maschinendeck, Hauptdeck mit Reaktorkern, Galerien, Gewächskuppel, Außenhaut, Dockturm und ein Wohnring, in dem man rundherum im Kreis fährt. Draußen gelten 40 % Schwerkraft, innen schalten Taster sie um. Shuttle, Greifarm, Rohrpost und Jetpack lassen sich selbst fahren.
9. **Spukschloss „Knarzenstein“** in einer Vollmondnacht auf acht Ebenen: Gruft, Burghof mit Friedhof und trockenem Burggraben als umlaufende Halfpipe, Säle, Galerien, Wehrgang, Dächer, Uhrturm und ein kopfstehender Spiegelsaal hinter den Zauberspiegeln. Geisterkutsche, fliegender Teppich, Kronleuchter und Burgkanone lassen sich selbst fahren.
10. **Kinderzimmer „Kuddelmuddel“**, das Finale: Der Skater ist so klein wie eine Spielfigur. Acht Ebenen: Mausgang unter den Dielen, Zimmerboden mit Straßenteppich und Planschbecken, Puppenhaus, Bett, Schreibtisch samt Fensterbank, Bücherregal, Kleiderschrank und das gemalte Krakelland hinter den Kinderzeichnungen. Ferngesteuertes Auto, Papierflieger, Spielzeugeisenbahn, Glasmurmel, Mobile und Lineal-Katapult lassen sich selbst fahren.

**Adventure „New Fork City“** (seit Version 18): offene Großstadt, knapp 900 × 640 m, neun Viertel, 630 Häuser, U-Bahn-Ring, Uferpromenade und Hafenbecken. Geschichte „Vom Nobody zum Profi“ in 16 Aufträgen. Der Skater kann hier absteigen und laufen, klettern, schwimmen, Auto, Taxi, Boot und Hubschrauber fahren und Bus und U-Bahn nehmen.

**Regel für Rampen, seit Version 8 in allen Leveln:** Über jeder senkrechten Kante sind mindestens 4,3 m frei, davor ist Platz für Anlauf und dahinter eine Landefläche. `tests/rampen` fährt jede Kante nach und zählt Deckenstöße. Seit Version 13 passt sich der Absprung außerdem der Deckenhöhe an.

Godot 4.8, Compatibility-Renderer (läuft im Browser).
Öffnen: `project.godot` in Godot 4.8 laden, F5.

## Aufbau
| Ort | Inhalt |
|---|---|
| `scenes/main.tscn` | Spiel (Kamera, Sonne, Umgebung) |
| `scenes/depot.tscn` | Level (Geometrie + Requisiten) |
| `scripts/skater.gd` | Skate-Physik; Stellschrauben stehen oben als Konstanten |
| `scripts/rig.gd` | Prozedurale Animation, IK, Sturz-Ragdoll. Treibt seit Version 19 die neue Figur im Sprühdosen-Look (siehe „Neue Figur“) |
| `assets/figur/mann.glb` | Neue Figur mit Skelett (26 Knochen), gebaut von `tools/figur/`; dieselbe Datei wie `docs/figur/mann.glb` |
| `shaders/sprueh.gdshader`, `kontur.gdshader` | Gemalte Textur ohne Licht; schwarze Kontur und weiße Außenlinie als Hüllen |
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
| `scripts/raum.gd` | Raumstation: Shuttle und Ringflug, Greifarm, Rohrpost, Zentrifuge, Schwerkrafttaster, Kernimpuls, Schleuse, Meteoriten, Jetpack, Glashelm, Wohnring |
| `shaders/vorhang.gdshader`, `feld`, `helm` | Energievorhang der Tore, Schutzfeld am Rand der Außenhaut, Glashelm |
| `assets/raum/` | Alle Daten der Raumstation, eigenes Paket (`docs/raum.pck`) |
| `scripts/schloss.gd` | Spukschloss: Kutsche und Tor-Rennen, Teppich und Ringflug, Kronleuchter, Kanone, Zauberspiegel, Uhrwerk, Glocke, Ritter, Gespenster, Skelette, Gewitter, Geheimgang |
| `shaders/zauberspiegel.gdshader`, `flamme`, `geist`, `nebel`, `bann`, `blitz`, `bats` | Spiegeltore, Fackeln, Gespenster und Geisterpferde, Bodennebel, Bannkreis am Burgrand, Blitze, Fledermausschwarm |
| `assets/schloss/` | Alle Daten des Spukschlosses, eigenes Paket (`docs/schloss.pck`) |
| `assets/kinder/` | Alle Daten des Kinderzimmers, eigenes Paket (`docs/kinder.pck`) |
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
| Adventure: vom Brett und wieder drauf | B | linken Stick drücken |
| Adventure: reden, einsteigen, kaufen, aussteigen | F | Y |
| Adventure: Stadtkarte / rennen / Hubschrauber steigen, sinken | Tab / Shift / Leertaste, Shift | Back / RT / A, RT |
| Halfpipe-Kamera wechseln | C | – |
| Nächster Titel / Musik an, aus | N / M | – |
| Nächste Ziele einblenden | Tab halten | Back halten |
| Pause / Neustart | Esc / R | Start / – |

## Graffiti-Look, Farbkleckse und Revier (seit Version 20)
Auftrag vom 26.12.2026: die ganze Grafik „bunt, schrill, verrückt“ im Graffiti-Stil, und als Alleinstellungsmerkmal Farbkleckse wie in Splatoon: jeder Trick spritzt Farbe auf den Boden, je größer der Trick, desto größer der Klecks, und je mehr Bereiche des Parks markiert sind, desto mehr Punkte.

**Farbkleckse (`scripts/farbe.gd`, `shaders/klecks.gdshader`).**
- Jeder Trick (`combo.added`): ein Klecks unter dem Skater, aus der Luft fällt die Farbe auf den Boden darunter. Halbmesser 0,42–3,2 m nach den Punkten des Tricks, Gaps 1,4-fach.
- Gelandete Combo (`combo.banked`): der große Klecks (0,9–5,5 m nach den Combo-Punkten) und zwei bis neun Spritzer in anderen Farben (mehr mit höherem Multiplikator).
- Grind, Manual, Lip-Trick, Wallride: Farbspur, alle 60 cm ein kleiner Klecks.
- Sechs Neonfarben (`FARBEN`), die Farbe wechselt mit jedem Trick.
- Technik: Ein Klecks ist ein Gitter (5×5 bis 13×13 Punkte), jeder Punkt wird per Strahl auf den Untergrund gelegt; so liegt die Farbe in Rampen, auf Kanten und an Wänden an. Wo kein Untergrund ist, fehlt das Gitterfeld. Je 36 Kleckse teilen sich ein Netz, höchstens 28 Netze (rund 1000 Kleckse), dann verschwindet das älteste. Die Form (Zacken, Spritzer, Tropfen, Sprühnebel, dunkler Rand, Glanz) rechnet der Shader aus einer Zufallszahl je Klecks.

**Revier.** Der Park ist in Felder von 4 × 4 m je Stockwerk (3 m) geteilt. Ein Feld mit Farbe zählt zum Revier.
- Jedes neue Feld: sofort 150 Punkte (`game.gd`, `_feld`).
- Jedes Feld hebt den Aufschlag auf alle Combo-Punkte um 5 %, höchstens +300 % (`Farbe.aufschlag`, angewendet in `_banked`).
- Optionen → „Look“ gibt es nicht mehr.
- Anzeige neben dem Punktestand: „REVIER 12 +60 %“, Meldung bei 5, 10, 20 … Feldern. Ein Neustart leert Farbe und Revier.
- Noch nicht gebaut: Anteil am ganzen Park in Prozent, Revier im Adventure werten, Farbe wählen, Speichern über den Lauf hinaus.

**Der Farbfilter aus Version 20 ist seit Version 21 wieder entfernt** (Rückmeldung des Nutzers: „merkwürdige farbliche Texturwelt“, nicht schön). Farbkleckse und Revier bleiben. Gewünscht ist stattdessen eine Wahl zwischen echtem Cartoon-Look (wie die Figur, Shader und Texturen einzeln überarbeitet, aus einem Guss) und den realen Assets; siehe `PLAN.md`. Gelernt für später: Der Compatibility-Renderer nimmt `ALBEDO` als Bildschirmwert (sRGB), rechnet linear, belichtet, legt die Tonwertkurve an und kodiert wieder (`drivers/gles3/shaders/scene.glsl`); Tiefen- und Bildtextur lassen sich in einem Viereck über das Bild lesen.

## Cartoon-Look: Lokhalle als Vorlage (seit Version 22)
Optionen → „Look“: Real oder Cartoon. Cartoon gibt es bisher nur in der Lokhalle (`game.gd`, `CARTOON_WELTEN`); in den anderen Leveln bleibt es beim realen Look, bis der Nutzer die Vorlage abgenommen hat. Zum Testen: `-- cartoon`.
- **Gemalte Texturen** für die 22 Materialien der Halle: `tools/toon/malen.py` → `assets/toon/<name>.png` (1024², kachelbar). Je Materialart ein Maler (`steine`, `bretter`, `rippen`, `platten`, `fliesen`, `blech`, `rost`, `riffel`): flache kräftige Farbe, dunkle Fugen, Glanzstriche, wenig Korn. Farbe und Raster (Reihen, Bretter, Rippen je Kachel, Richtung) werden aus der Foto-Textur gemessen, damit die gemalte Fassung an denselben Stellen sitzt. Übersicht Foto/gemalt: `/tmp/fig/toon.jpg`.
- **Shader:** globaler Wert `cartoon`. `level.gdshader` nimmt dann `toon_tex`, lässt Schmutz, Relief und Spiegelung weg und stuft das fertige Licht mit `toon()` (`env.gdshaderinc`: Schritte von 0,7 Blenden, Sättigung +25 %). `prop`, `dyn`, `item` lesen ihre Foto-Textur unscharf (flache Farbe) und stufen ebenfalls. Gebackenes Licht, Sonne und Skaterschatten bleiben.
- **Konturen:** `shaders/umriss.gdshader`, ein Viereck über das Bild, das nur Kantenpixel schwarz zeichnet (Krümmung der Tiefe) und alles andere verwirft.
- Noch nicht gemalt: Requisiten mit eigenen Foto-Texturen (nur flach gelesen), Decals/Graffiti, Glas, Himmel, Lichtkegel; Fliesen laufen im Foto diagonal, gemalt gerade.

## Sichtbar, aber nicht da (seit Version 21)
Der Nutzer meldete Dinge, die man sieht, durch die man aber hindurchfährt (Piratenschiff, Scheinwerfer am Flughafen).
- `tests/luft` tastet jede sichtbare, undurchsichtige Fläche ab (ein Strahl je Dreieck ab 0,04 m²) und meldet Stellen ohne Kollision, gesammelt in Würfeln von 3 m, nur was höchstens 3,5 m über einem Boden liegt.
- Mit `backen` schreibt der Test die Dreiecke der Fundstellen nach `assets/luft_<welt>.bin`; `game.gd` (`_luft`) macht daraus beim Laden einen festen Körper. Gebacken wird nur zusammengefasste Kulisse (Netze ab 30 m oder mit Namen `L…`). Einzelne Dinge (geparkte Fahrzeuge, Fahrgeschäfte) und Bewegtes werden nur gemeldet (`EINZELN`, `BEWEGT`): sonst steht eine unsichtbare Wand dort, wo das Fahrzeug losfährt.
- Gebacken: Lokhalle, Freizeitpark, Einkaufszentrum, Flughafen, Skigebiet, Raumstation, Spukschloss. **Nicht gebacken: Hafen, Filmstudio, Kinderzimmer** – dort fielen danach Ziele in den Routentests aus (Laufkatze, Stuntauto, Wandrampe); die Stellen müssen einzeln ausgenommen werden. `OHNE_LUFT=1` schaltet die gebackene Kollision zum Vergleich ab.
- Schiffschaukel im Freizeitpark: der ganze sichtbare Rumpf ist jetzt fest (`park.gd`, `_ship`), vorher nur Deck und Reling.
- Offen: die `EINZELN`-Liste je Level von Hand durchgehen (z. B. Karussell im Park, 193 m²; mehrere Dinge am Boden des Flugfelds), Hafen/Studio/Kinderzimmer. Routentests vor und nach jedem Backen vergleichen (`tour*`). Bekannte Ausfälle schon vorher: Mall „Neonring“, Flughafen „Gepäckband“, Kinderzimmer „Seifenblase“ und „Murmel“.

## Neue Figur im Sprühdosen-Look (seit Version 19)
Die Figur aus dem Charakterdesign (`konzept/charaktere/README.md`, Abschnitt „Skelett und Spiel“) fährt in allen Leveln und im Adventure. Die Level sind unverändert realistisch.
- `rig.gd` lädt `assets/figur/mann.glb`, wenn die Datei da ist, sonst die alte Figur `assets/skater.glb`. Zum Vergleich startet `-- alt` das Spiel mit der alten Figur.
- Die Knochen heißen wie bei der alten Figur (`pelvis`, `spine_01` … `foot_l`), dazu `hair_l`, `hair_r`, `hair_b`. Finger- und Lidknochen gibt es nicht: die Hand bleibt offen, Blinzeln entfällt.
- Andere Maße: Die Hüfthöhe wird über die Beinlänge umgerechnet (`bein`, `hueft`), der Fuß sitzt weiter vorn auf dem Brett (`fuss_z`), der Sturz rechnet mit größeren Kugeln für Kopf, Rumpf, Hände und Schuhe (`_rag_r`), der Glashelm der Raumstation ist größer (`anhaengen`).
- Neu an der Bewegung: Strecken beim Absprung und Stauchen bei der Landung (`sq`), Schweben am Scheitelpunkt, Haare im Fahrtwind mit Nachschwingen (`_haare`), der Kopf bleibt waagerecht (`kipp`), Arme beim Fahren lockerer, Hocke weniger zusammengeklappt.
- Winterkleidung passt nur der alten Figur; im Skigebiet fährt die neue im T-Shirt. Das Brett ist noch das realistische.
- Bilder und Bildfolgen: `tests/figur` (siehe Tests).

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

## Raumstation
- **Wohnring**: Durch die Tore im Norden und Süden des Hauptdecks geht es in den Ring. Er ist ein Rad, das man von innen befährt: immer geradeaus fahren und man kommt am Start wieder an. Eine volle Runde unter 13 Sekunden ist ein Ziel. Technisch ist der Ring flach gebaut; Grafik und Kamera biegen ihn, an der Naht wird der Skater unbemerkt versetzt.
- **Schwerkraft**: Auf der Außenhaut gelten 40 %. Lila Taster schalten die ganze Station für 30 Sekunden auf 40 oder 14 %.
- **Shuttle**: steht im Hangar, einfach hineinrollen. Hoch/runter steigt und sinkt, links/rechts lenkt, L gibt Schub, die Leertaste springt ab. Der Ringflug führt durch 14 Ringe rund um die Station, Ziel unter 32 Sekunden.
- **Greifarm**: auf dem Hangardach an der Säule einsteigen, Satelliten greifen und in die Ladewiege bringen.
- **Rohrpost**: durch die Glasröhre über die Dächer. Links/rechts läuft man an der Röhrenwand herum, die Leertaste wechselt auf die Gegenseite, neun Energiezellen in einer Fahrt sind das Ziel. Auf dem Rücken der Röhre lässt sich grinden.
- **Jetpack**: vier Stationen. In der Luft die Sprungtaste halten gibt Schub.
- **Sechs Stationsereignisse**: Kernimpuls (alle vier Kontakte im Reaktorbecken treffen), Schleuse, Zentrifuge, Meteoritenschauer, Sternenprojektor, Schwerkrafttaster.
- **Putzroboter** lassen sich umfahren, Goldglibber schwimmt in den Tanks des Labors.
- Datenkristalle, Goldglibber, Astrotuben, Geldbündel, Geheimorte und Gaps haben ein eigenes Album.

## Spukschloss
- **Burggraben**: läuft trocken einmal um den Palas und ist rundum eine Halfpipe. Darüber führen Zugbrücke, Osttor-Brücke und Nordsteg.
- **Zauberspiegel**: Der Spiegel in der Ahnengalerie und der hinter der Bibliothek führen in einen Spiegelsaal, der auf der gewölbten Decke steht. Durch den anderen Spiegel geht es zurück.
- **Geisterkutsche**: steht im Südhof, einfach hineinrollen. Pfeile geben Gas, bremsen und lenken, L lässt die Pferde wiehern, die Leertaste springt ab. Die Runde um den Graben führt durch 15 Fackeltore. Wer hineinfällt, wird ans letzte Tor zurückgezogen.
- **Fliegender Teppich**: liegt auf der Dachterrasse. Der Ringflug führt durch 16 Ringe um die Burg, nach dem Absprung fliegt der Teppich allein heim.
- **Kronleuchter**: im großen Saal von der Schanze hineinspringen, im Takt Schwung holen und auf die Galerie abspringen.
- **Burgkanone**: auf der Südwest-Bastion. Hineinrollen, zielen, Leertaste feuert.
- **Uhrturm**: Aufzug und Dampfstoß führen hinauf, oben drehen sich Zahnräder, und die Glocke lässt sich läuten.
- **Sechs Spukereignisse**: Orgel, Glocke (Geisterstunde mit weniger Schwerkraft), Labor-Monster Fritz, Skelett-Tanz, Appell der Ritter, Gewitter. Der Geheimgang hinter dem Drehregal führt in die Gruft.
- Plüschfledermäuse, Goldschädel, Kürbislaternen, Geldbündel, Geheimorte und Gaps haben ein eigenes Album.

## Kinderzimmer
- **Ferngesteuertes Auto**: steht auf dem Straßenteppich. Pfeile geben Gas, bremsen und lenken, L hupt, die Leertaste springt ab. Die Runde führt durch zehn Stifttore.
- **Papierflieger**: steht auf dem Kleiderschrank. Der Ringflug führt durch 15 Ringe quer durchs Zimmer, nach dem Absprung fliegt er allein heim.
- **Eisenbahn**: dreht von allein ihre Runden. Hineinrollen kapert sie, dann gilt: auf den Geraden Dampf geben, vor den Kurven bremsen, sonst entgleist sie.
- **Murmelbahn**: Oben auf dem Regal liegt eine Glasmurmel. Auf ihr geht es balancierend rund 200 m hinunter bis zum Teppich, unterwegs liegen neun Goldsteine. Die Kanten der Bahn sind auch Grind-Strecke.
- **Mobile**: vom Fußende des Betts hineinspringen, im Takt Schwung holen, Leertaste springt ab.
- **Lineal-Katapult**: auf dem Schreibtisch, mit gepunkteter Flugbahn zum Zielen.
- **Krakelland**: durch die Kinderzeichnungen an der Wand fahren, durch die andere Zeichnung geht es zurück.
- **Sieben Streiche**: Spieluhr (weniger Schwerkraft), Roboter-Disco, Domino, Springteufel, Licht aus, Katze wecken, Heizungskonzert.
- Mausefalle, Ventilator und Springkissen schleudern nach oben, der Jo-Jo-Aufzug verbindet Mausgang, Boden, Schreibtisch und Schrank.
- Quietscheenten, Goldbausteine, Murmeln, Geldbündel, Geheimorte und Gaps haben ein eigenes Album.

## Adventure „New Fork City“
| Datei | Inhalt |
|---|---|
| `scripts/stadt/stadt.gd` | Klasse `Stadt` (erbt von `Level`): zu Fuß gehen, Leitern, Schwimmen, Fahrzeuge, U-Bahn-Fahrt, Angebote auf F, Licht für die Figur |
| `scripts/stadt/geschichte.gd` | Tabelle `AUF` mit allen Aufträgen, Figuren `LEUTE`, Läden `WARE`, Zeitfahrten `TOUR`, Kurier, Taxischicht, Körbe, Angeln, Sprühen, Goldrollen |
| `scripts/stadt/verkehr.gd`, `fahrzeug.gd` | Autoverkehr mit Ampeln, Buslinie 9, geparkte Leihwagen; Fahrphysik für Auto, Boot, Hubschrauber |
| `scripts/stadt/bahn.gd` | vier Züge auf dem U-Bahn-Ring, sechs Stationen |
| `scripts/stadt/leute.gd` | Passanten und Figuren |
| `scripts/stadt/werbung.gd` | bewegte Leuchttafeln der Lichtermeile |
| `scripts/stadt/stadthud.gd` | Minikarte, Stadtkarte, Gespräche, Listen, Touch-Knöpfe |
| `scripts/stadt/welt.gd` | Netze, Möbel, Tag und Nacht (24 Stunden dauern 40 Minuten) |
| `assets/stadt/` | Daten der Stadt, eigenes Paket (`docs/stadt.pck`) |
| `tools/stadt/` | Generator: `python3 stadt_build.py`, danach bei geänderten Häusern `licht_c.py`, dann `assets_c.py`, `dinge_c.py`, `karte_c.py`; Musik und Geräusche in `music/` |

**Nach dem Klonen:** `assets/stadt/stadt.glb` ist zu groß für Git und liegt gepackt bereit: `xz -dkc tools/stadt/stadt.glb.xz > assets/stadt/stadt.glb`, danach das Projekt öffnen.

Der Stand (Geld, Aufträge, Funde, Besitz, Uhrzeit, Ort) wird im selben Spielstand wie die Level gespeichert, unter `extra.stadt`. Gespeichert wird nach jedem Auftrag, Kauf und Fund und beim Verlassen über das Menü.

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
- `tourr`: dasselbe für die Raumstation samt Ringflug, Greifarm, Rohrpost, Wohnring-Runde und Kernimpuls
- `tourb`: dasselbe für das Spukschloss samt Kutschenrennen, Teppichflug, Kronleuchter, Kanone, Spiegeln und allen Spukereignissen
- `tunnel`, `bobsprung`, `bigair`: Eistunnel auf Lücken prüfen, Absprünge aus dem Bob und vom großen Kicker vermessen
- `tourk`: dasselbe für das Kinderzimmer samt Autorennen, Ringflug, Zugrunde, Murmelbahn, Mobile, Katapult und allen Streichen
- `rampen`: fährt jede senkrechte Kante an und misst Flughöhe, Deckenstöße und Stürze (`-- halle`, `-- park`, `-- mall`, `-- hafen`, `-- flug`, `-- studio`, `-- ski`, `-- raum`, `-- schloss`, `-- kinder`)
- `fuzz`: zufällige Eingaben auf allen Ebenen, sucht Festhängen und Herausfallen (`-- 1 park`, `-- 1 mall`, `-- 1 hafen`, `-- 1 flug`, `-- 1 studio`, `-- 1 ski`, `-- 1 raum`, `-- 1 schloss`, `-- 1 kinder`)
- `stuck`: sucht Sammelobjekte in Wänden oder unerreichbarer Höhe (`-- park`, `-- mall`, `-- hafen`, `-- flug`, `-- studio`, `-- ski`, `-- raum`, `-- schloss`, `-- kinder`)
- `kletter`: misst Rucke auf Riesenrad, Karussell, Schiff und in der Achterbahn
- `farm`: versucht, an einer Rail endlos Punkte zu sammeln
- `smooth`: misst Rucke von Kamera und Figur
- `klein`: fährt jeden umstoßbaren Gegenstand an (`-- hafen`)
- `dicht`: prüft, ob Fensterscheiben von beiden Seiten halten
- `blick`: schreibt Kamerastellungen mit; `tools/nachbearbeitung/blick.py` zählt daraus Blicke durch Wände und ins Leere
- `menus`, `anzeige`: Bilder aller Menüs und Spielanzeigen (braucht ein Fenster)
- `luft`: sichtbare Flächen ohne Kollision finden und backen (siehe „Sichtbar, aber nicht da“)
- `farbe`: fährt Flip und Grind ohne Fenster und gibt Kleckse, Felder und Punkte aus
- `figur`: Bilder der Figur in jedem Zustand mit eigener Kamera (braucht ein Fenster): `xvfb-run -a godot --path . --fixed-fps 60 res://tests/figur.tscn -- [alt] [ski|raum|stadt …] [nur=fahren,grab] [folge=ollie] [nah=3] [hoch=.95] [winkel=.75]`. Ohne `folge` ein Bild je Zustand nach `/tmp/fig_<name>.jpg`, mit `folge=<name>` eine Bildfolge (`anschieben`, `ollie`, `flip`, `grab`, `kurve`, `manual`, `grind`, `sturz`, `stehen`, `gehen` mit `stadt`, `helm` mit `raum`, `film` für ein Video, `farbe` für Tricks mit Klecksen)

Adventure: `tests/stadt1` zeigt einzelne Szenen (z. B. `-- mia auto heli bahn nacht2 meile kopf finger`), `-- fuzz` drückt zufällig Tasten (`SEED=2`, mit `AUTO=1` in Fahrzeugen). `tests/stadt2` prüft: `-- loch` sucht Löcher im Boden, `-- pruef` alle Orte, Tore und Fundstücke, `-- auf` spielt alle 16 Aufträge durch, `-- neben` die Nebenspiele samt Bus und Taxi, `-- wechsel` Speichern und Rückkehr in andere Level.

## Online-Version aktualisieren
In Godot *Projekt → Exportieren → Web* nach `docs/index.html` exportieren (Threads aus) und die Pakete *Park*, *Mall*, *Hafen*, *Flug*, *Studio*, *Ski*, *Raum*, *Schloss* und *Kinder* als `docs/park.pck`, `docs/mall.pck`, `docs/hafen.pck`, `docs/flug.pck`, `docs/studio.pck`, `docs/ski.pck`, `docs/raum.pck`, `docs/schloss.pck` und `docs/kinder.pck` (`godot --headless --export-pack Mall docs/mall.pck`). `config/version` in `project.godot` erhöhen, sonst laden Browser die alten Pakete. Dann committen und pushen. GitHub Pages liefert den Ordner `docs/` aus.

## Level ändern
Sammelobjekte, Gaps und Startpunkt: `assets/level.json`.
Rampen, Wände, Rails: `tools/build_level.py` und `tools/level_ext.py` (Keller, Dachboden, Dach), danach `bake.py`, `post.py`, `pano.py`, `assets.py`. Das Licht ist fest eingebacken, deshalb braucht neue Geometrie einen neuen Bake.

Freizeitpark: `tools/park/` (`park_build.py` → `bake_p.py` → `post_p.py` → `pano_p.py` → `assets_p.py`, Fahrgeschäfte in `rides_p.py`, Klänge in `music/`).

Einkaufszentrum: `tools/mall/` (`mall_build.py` → `bake_m.py` → `post_m.py` → `pano_m.py` → `assets_m.py`, bewegte Dinge in `rides_m.py`, Schilder in `decals_m.py`). Baut auf Hilfsfunktionen aus `tools/park/` auf.

Hafen: `tools/hafen/` (`hafen_build.py` → `bake_h.py` → `post_h.py` → `pano_h.py` → `assets_h.py`, bewegte Dinge in `rides_h.py`, Himmel in `himmel_h.py`, Klänge in `music/`).

Flughafen: `tools/flug/` (`flug_build.py` → `bake_f.py` → `post_f.py` → `pano_f.py` → `assets_f.py`, bewegte Dinge in `rides_f.py`, Himmel in `himmel_f.py`, Klänge in `music/`).

Filmstudio: `tools/studio/` (`studio_build.py` → `bake_s.py` → `post_s.py` → `pano_s.py` → `assets_s.py`, bewegte Dinge in `rides_s.py`, Himmel in `himmel_s.py`, Texturen in `tex_s.py`, Schilder in `decals_s.py`, Klänge in `music/`). `frei.py` prüft den Freiraum der Bahn.

Skigebiet: `tools/ski/` (`ski_build.py` → `bake_b.py` → `post_b.py` → `pano_b.py` → `assets_b.py`; Berg in `gelaende.py`, bewegte Dinge in `rides_b.py`, Bergkulisse in `fern_b.py`, Kleidung in `winter_b.py`, Klänge in `music/`).

Raumstation: `tools/raum/` (`raum_build.py` → `bake_r.py` → `post_r.py` → `pano_r.py` → `assets_r.py`; Module in `kern_r.py`, `module_r.py`, `keller_r.py`, `aussen_r.py`, `kuppel_r.py`, `ring_r.py`, `bahn_r.py`, bewegte Dinge in `rides_r.py`, Weltraum in `himmel_r.py`, schlanke Bäume in `baum_r.py`, Klänge in `music/`).

Spukschloss: `tools/schloss/` (`schloss_build.py` → `bake_k.py` → `post_k.py` → `pano_k.py` → `panowb_k.py` → `assets_k.py`; Module in `werk_k.py`, `burg_k.py`, `bib_k.py`, `nord_k.py`, `dach_k.py`, `turm_k.py`, `graben_k.py`, `hof_k.py`, `wehr_k.py`, `kapelle_k.py`, `gruft_k.py`, `spiegel_k.py`, `fern_k.py`, `einbau_k.py`, `deko_k.py`, Inhalte in `inhalt_k.py`, bewegte Dinge in `rides_k.py`, Nachthimmel in `himmel_k.py`, Texturen in `tex_k.py`, Schilder und Fenster in `decals_k.py`, Klänge in `music/`).

Kinderzimmer: `tools/kinder/` (`kinder_build.py` → `bake_z.py` → `post_z.py` → `pano_z.py` → `panowb_z.py` → `assets_z.py`; Module in `werk_z.py`, `raum_z.py`, `boden_z.py`, `bett_z.py`, `puppen_z.py`, `tisch_z.py`, `regal_z.py`, `schrank_z.py`, `maus_z.py`, `krakel_z.py`, `bahn_z.py`, `deko_z.py`, Inhalte in `inhalt_z.py`, bewegte Dinge in `rides_z.py`, Texturen in `tex_z.py`, Zeichnungen und Schilder in `decals_z.py`, Klänge in `music/`).

**Danach immer nachbearbeiten** (`tools/nachbearbeitung/`): `fix.py` gibt Requisiten und Bauteilen Kollision und trennt Kleinkram ab, `sicht.py` legt Sichtsperren für die Kamera an, `ruecken.py` ergänzt Rückseiten, wo man Flächen von hinten sieht (braucht Mitschriften aus `tests/blick`).

Prüfen, ob Rampen genug Luft, Anlauf und Landung haben: `tools/pruef/karte.py`.

## Herkunft der Inhalte
Leveldesign, Code, Grafiken, Graffiti, Board und Mütze: eigens für dieses Spiel erstellt.
Außer den Schriften ist alles Übrige CC0 (gemeinfrei, auch kommerziell nutzbar):
- Texturen, Requisiten, Himmel: Poly Haven (polyhaven.com)
- Körper, Kleidung, Skelett: MakeHuman Community, CC0-Freigabe 2020
- Musik: einundvierzig eigene Titel, der Karussellwalzer und die Fahrstuhlmusik (`tools/music/`, `tools/park/music/`, `tools/mall/music/`, `tools/hafen/music/`, `tools/flug/music/`, `tools/studio/music/`, `tools/ski/music/`, `tools/raum/music/`, `tools/schloss/music/`, `tools/kinder/music/`), eingespielt mit den CC0-Samples von Karoryfer Lecolds (big-rusty-drums, emilyguitar, growlybass); dazu „Fast cheerful punk rock (lo-fi)“ und „Punk Hardcore – Flesh and Blood“ (opengameart.org)
- Geräusche (`tools/sfx3.py`) aus CC0-Aufnahmen von opengameart.org: Holzbrüche, Schläge, Metall- und Holztreffer, Schritte, Schwünge, Aufzugtüren, Dampfkessel, Lüfter, Münzen, Power-ups
- Publikum (opengameart.org): „Applause in a large hall or church“, „Cheers“, „Au Yeah“

Schriften: Anton, Barlow Condensed (SIL Open Font License), Permanent Marker (Apache License 2.0)
