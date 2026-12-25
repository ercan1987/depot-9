# Charakterdesign: Stilrichtungen (Runde 1 und 2) und Figur 01

Stand 25.12.2026. Ziel: den Look der Spielfigur festlegen, weil daraus ein Charakter-Builder werden soll.
Runde 1 zeigt dieselben zwei Figuren in derselben Kleidung in 15 Stilen, von realistisch bis stark stilisiert.

**Board mit allen Bildern:** https://claude.ai/artifact/9yofqM7Jb99sxbJKQcxwar (privat, Design-Canvas „Depot 9 – Charakter-Stilrichtungen“)

**Entschieden (25.12.2026): Sprühdosen-Look, Bild A2** (Canva-Medien-ID MAHeuSJ8pEw): sehr fette schwarze
Konturen, dünne weiße Außenlinie, satte Flächen mit Sprühverlauf und Sprühnebel, weiße Glanzlichter. Der Nutzer will
diesen Look für die Figuren und sieht das ganze Spiel im Graffiti-Look als Alleinstellungsmerkmal. (Mit „die 14“ war
in Runde 2 der Graffiti-Look gemeint; die Wahl fiel danach ausdrücklich auf A2.)

**Reihenfolge laut Nutzer: erst nur Charakterdesign.** Spielszenen und der Look-Test im Spiel sind zurückgestellt.
Erster Schritt ist die männliche Figur als 3D-Objekt ohne Skelett, siehe Abschnitt „Figur 01“ direkt hier drunter.

## Figur 01: der Mann aus Bild A2 als 3D-Objekt (ohne Skelett)

Stand 25.12.2026, **dritte Fassung: sauberes Viereck-Netz**. Verlauf der Rückmeldungen:
1. Erste Fassung (von Hand aus Grundkörpern, per Shader eingefärbt): „Sieht sehr schlecht aus. Orientiere dich an
   der 2D-Vorlage!“
2. Zweite Fassung (Form direkt aus den Umrissen der Zeichnungen gestapelt): Die Bemalung passte, aber das Netz „würde
   in der Spielindustrie als absoluter Müll bezeichnet werden“ (Ringe und Stufen, ein einziges Stück).
3. Dritte Fassung (diese): saubere Formen je Teil, daraus in Blender ein gleichmäßiges Viereck-Netz. Wartet auf
   Rückmeldung.

- **Ansehen:** https://claude.ai/artifact/GpvjXH7MP7RkNiXh8hzVdU (privat) und öffentlich
  https://ercan1987.github.io/depot-9/figur/ . Drehen, zoomen, Look umschalten: Sprühdose (bemalt), Form (Ton),
  **Netz** (Drahtgitter mit Zahl der Vierecke und Dreiecke).
- **Modell:** `docs/figur/mann.glb`: 15.969 Vierecke = 31.938 Dreiecke in neun benannten Teilen (Kopf, Haare,
  Muetze, Shirt, Arm_L, Arm_R, Hose, Schuh_L, Schuh_R), 1,80 m, Y oben, Blick nach +Z, A-Pose, Material „Ton“.
  Die Bemalung liegt daneben als `docs/figur/mann_bemalung.jpg`. **Ansicht:** `docs/figur/index.html` (three.js 0.170).
- **Bauen** (zusammen rund eine Minute; braucht numpy, scipy, scikit-image, opencv, pyfqmr und `pip install bpy`,
  also Blender als Python-Modul, hier 5.3.1):

  ```
  python3 tools/figur/form.py   /tmp/fig/hoch.npz                                  # saubere Formen, dicht
  python3 tools/figur/retopo.py /tmp/fig/hoch.npz /tmp/fig/netz.npz                # Viereck-Netz und UVs (Blender)
  python3 tools/figur/figur.py  mann /tmp/fig/netz.npz /tmp/fig/hoch.npz docs/figur   # GLB und Bemalung
  ```

### Der Weg von der Vorlage zum 3D-Objekt

1. **Gliederpuppe:** `tools/figur/mann.py` baut einen groben Körper in A-Pose. `tools/figur/puppe_ansicht.html` und
   `puppe.mjs` rendern ihn ohne Perspektive aus 0°, 45°, 90°, 135° und 180° (`docs/figur/puppe/*.jpg`). Die Puppe gibt
   nur Haltung und Blickwinkel für die Zeichnungen vor.
2. **Zeichnungen:** Der Canva-Bildgenerator zeichnet jede Puppenansicht im Stil der Vorlage neu (zwei Referenzbilder).
   Sie liegen in `tools/figur/vorlagen/mann_*.jpg`.
3. **Messen:** `tools/figur/lesen.py` richtet die Zeichnungen aneinander aus und misst die Figur in Metern
   (`messe`): Schritt, Säume, Breite und Tiefe von Rumpf und Beinen je Höhe, Armwinkel, Schulter, Handgelenk.
   Kopf und Füße wurden zusätzlich an Ausschnitten mit Messgitter abgelesen.
4. **Formen:** `tools/figur/form.py` formt jedes Teil für sich als glatte, geschlossene Form (Abstandsfelder aus
   `sdf.py`), mit den Maßen aus Schritt 3 im Kopf jedes Abschnitts. Arm und Hand sind ein Stück. Säume sind flach
   geschlossen (Hose steckt im Shirt, Arm im Ärmel, Schuh im Hosenbein). Augen, Brauen, Mund, Schnürsenkel und Nähte
   sind nur gemalt. Eine Sicherung bricht ab, wenn eine Form den Rand ihres Rechenfelds berührt (dort wäre das Netz
   offen; genau das hatte anfangs Kopf und Schuh zerrissen).
5. **Viereck-Netz:** `tools/figur/retopo.py` (Blender): je Teil dicht und geschlossen nachvernetzen, auf höchstens
   24.000 Dreiecke ausdünnen, QuadriFlow auf die Zielzahl an Vierecken (Knicke werden gehalten), zurück auf die
   Ausgangsform legen. Kopf, Mütze, Shirt und Hose sind spiegelbildlich vernetzt; Blender lässt dabei die Naht an der
   Mittelebene offen, sie wird auf x = 0 gelegt und verschweißt. Jedes Teil läuft in einem eigenen Prozess mit
   Zeitgrenze und wird geprüft (geschlossen, nur Vierecke, Anzahl); klappt es nicht, folgt ein neuer Versuch.
   Fallen dabei: QuadriFlow lehnt Kanten unter 0,0001 Einheiten ab (darum wird in Zentimetern gerechnet) und kann
   sich an zu dichten Vorlagen festfressen.
6. **Datei und Bemalung:** `tools/figur/figur.py` schreibt das GLB (Normalen, UVs, Konturgewicht aus der Dicke,
   linke Teile gespiegelt als rechte) und legt die fünf Zeichnungen in ein Bild. Gespiegelt ergeben sie acht
   Blickrichtungen (alle 45°). Die Ansicht zeigt immer die Zeichnung, die zur Kamera passt, und blendet an der Grenze
   kurz zur nächsten über. Für den Rumpf sind die Arme aus Seiten- und Schrägansichten herausgemalt; die Armteile
   nehmen eine Kachel, die überall Armfarbe hat.
7. **Kontur:** als Hülle (schwarz 10,5 mm, weiß 8 mm darüber), dünner an Fingern, Nase und Haarspitzen.

### Geprüft (25.12.2026)

`python3 tools/figur/pruef_guete.py /tmp/fig/netz.npz`:

| Teil | Vierecke | unregelmäßige Ecken | Kantenlänge (5 bis 95 %) | geschlossen |
|---|---|---|---|---|
| Kopf | 2.952 | 1,5 % | 7 bis 12 mm | ja |
| Haare | 2.157 | 6,2 % | 9 bis 14 mm | ja |
| Muetze | 910 | 0,9 % | 12 bis 18 mm | ja |
| Shirt | 1.760 | 1,8 % | 17 bis 26 mm | ja |
| Arm (je Seite) | 1.665 | 2,8 % | 8 bis 14 mm | ja |
| Hose | 3.290 | 1,3 % | 16 bis 27 mm | ja |
| Schuh (je Seite) | 785 | 1,5 % | 17 bis 26 mm | ja |

- Der Umriss des Netzes deckt sich mit den fünf Zeichnungen zu 87 bis 93 % (Fläche gemeinsam / Fläche zusammen).
- glTF-Validator: 0 Fehler, 0 Warnungen. Godot 4.8 (kopflos) lädt alle neun Teile mit UVs und Normalen.
- Weitere Kontrollen: `pruef_netz.py` (Tonfigur mit Drahtgitter ohne Browser), `pruef_umriss.py` (Form über den
  Zeichnungen).

### Die Zeichnungen (Canva-Medien-IDs)

| Ansicht | Kamera | Zeichnung | Puppenbild |
|---|---|---|---|
| vorne | 0° | MAHewBpvKAc | MAHewING1GU |
| schräg vorne | 45° | MAHewBAH1K4 | MAHewMEUrkg |
| Seite (schaut nach links) | 90° | MAHewGl717k | MAHewM9KfHM |
| schräg hinten | 135° | MAHewDvcfP0 | MAHewGlgO9c |
| hinten | 180° | MAHewPPPcKM | MAHewErUPAg |

Prompt-Kern: Puppe exakt in Haltung, Blickwinkel, Bildausschnitt und Proportionen nachzeichnen; Figur und Stil aus
dem zweiten Referenzbild; reinweißer Hintergrund, keine weiße Außenlinie, kein Boden, kein Schatten, keine Spritzer
außerhalb der Figur, kein Text, keine Logos, keine Streifen oder Aufnäher an den Schuhen; ausdrücklich erwachsen.

### Aufbau des GLB

- Wurzelknoten `Mann`, darunter neun Knoten mit je einem Netz. Material `Ton` (ohne Textur), damit die Datei in
  Blender, Godot und anderen Programmen als reine Form erscheint.
- `TEXCOORD_0`: automatische Abwicklung (Blender „Smart UV Project“), alle Teile gemeinsam in ein Quadrat gepackt,
  rechte und linke Teile teilen sich die Fläche. Noch von nichts benutzt.
- `_MERKMAL` (eigenes Attribut, drei Zahlen je Ecke): x = 0 für Armhaut (nimmt die Armkachel), y = Konturgewicht,
  z = 1 für Schuhe.
- `mesh.extras.kanten`: Nummer eines Accessors mit den Kanten der Vierecke als Indexpaare (für das Drahtgitter).
- `extras.abb` am Wurzelknoten: Name des Bildes und je Zeichnung `a`, `b`, `m`, `m_arm`, `mv`, gemeinsam `kv`
  (u = a·x + b·z + m, v = kv·y + mv). `extras.netz`: Zahl der Vierecke, Dreiecke, Ecken, Teile.

### Offen bei Figur 01

- Rückmeldung des Nutzers zum Netz.
- **Das Netz ist automatisch erzeugt.** Es ist gleichmäßig und geschlossen, aber die Kantenringe sind nicht von
  Hand an Gelenke, Augen und Mund gelegt. Das ist beim Skelett fällig (Ellbogen, Knie, Schulter, Handgelenk).
- **Die UV-Abwicklung ist vorläufig:** viele kleine Inseln (237). Vor einer festen Textur braucht jedes Teil
  bewusst gesetzte Nähte.
- Die Bemalung ist weiter blickabhängig (acht Richtungen); zwischen den Richtungen wird verzogen, vor allem an Armen
  und Händen. Abhilfe: Zwischenansichten alle 22,5° oder eine feste Textur über die UVs.
- Unter dem Shirt gibt es keinen Körper (Hals, Arme und Hose stecken darin). Für den Builder braucht es einen
  Grundkörper und tauschbare Teile.
- Haare: Die Strähnen sind weich und rund; die Spitzen der Zeichnung trägt die Bemalung.
- Godot: Die Form lädt. Der Blickwinkel-Shader ist noch nicht nach Godot übertragen, die Bemalung dort also ungeprüft.
- Noch nicht gebaut: Skelett, die Frau aus A2, das Brett.
- Schuhe: schwarze Stoffschuhe mit heller Gummikappe und dicker heller Sohle wie in der Vorlage, ohne Logo, Stern
  oder Markenstreifen. Vor einer Veröffentlichung des Spiels noch einmal auf Nähe zu bekannten Modellen prüfen.

## Runde 2 (Stand vor der Entscheidung)

Runde 2 baute auf Nr. 15 (Skate-Zine-Cartoon) auf und zeigte vier Graffiti-Richtungen A1 bis A4, die Vinylfigur mit
Graffiti-Bemalung als A4.

Die Bilder liegen nicht im Repo (öffentlich), sondern im Board und als Originale im Canva-Konto des Nutzers.

## Die 15 Stile

| Nr. | Stil | Canva-Medien-ID |
|---|---|---|
| 01 | Fotorealistisch | MAHeuU4-qW8 |
| 02 | Realistisches Spielmodell | MAHeudRNul4 |
| 03 | Stilisierter Realismus | MAHeudwXhDc |
| 04 | Gemalt | MAHeuasiqGA |
| 05 | Tusche & Aquarell | MAHeuRtoAXk |
| 06 | Comic / Cel-Shading | MAHeuZ0z4Mc |
| 07 | Mixed-Media-Drucklook | MAHeuRlXyy0 |
| 08 | Anime | MAHeuSA7hpw |
| 09 | Animationsfilm-3D | MAHeuTD-RjI |
| 10 | Retro-Konsole um 2000 | MAHeuVy_5xM |
| 11 | Low-Poly | MAHeuZcmH2o |
| 12 | Flache Grafik | MAHeucTqyxQ |
| 13 | Knetfigur | MAHeuXfFfX4 |
| 14 | Sammelfigur | MAHeuWb4I_Q |
| 15 | Skate-Zine-Cartoon | MAHeuQHEnfU |

Ein Original öffnet sich unter `https://www.canva.com/M/<ID>`.

## So sind die Bilder entstanden

Bild 01 kam aus einem Textprompt (Canva-Bildgenerator, Hochformat 4:5). Die Bilder 02 bis 15 sind Umstilisierungen
von Bild 01 als Referenzbild, damit Figuren, Kleidung und Pose gleich bleiben.

Grundbeschreibung (Bild 01): zwei erfundene Figuren nebeneinander, Ganzkörper, Dreiviertelansicht, schlichter
hellgrauer Studiohintergrund. Links ein Mann Mitte zwanzig, schlank, hellbraune Haut, kurze dunkle Haare, orange
Strickmütze, schwarzes T-Shirt, weite blaue Jeans, abgetragene Skateschuhe, hält ein Skateboard hochkant. Rechts eine
Frau Mitte zwanzig, sportlich, dunkelbraune Haut, schwarze Locken als hoher Puff, weiter senfgelber Kapuzenpulli,
olivgrüne Cargohose, hohe Sneaker, ein Fuß auf dem Skateboard. Kein Text, keine Logos.

Stilangabe je Bild (Kurzfassung der Prompts):

- 01: ultra fotorealistisch, wie ein professionelles Studiofoto, echte Hautporen und Stoffstruktur.
- 02: hochwertiges realistisches Echtzeit-Spielmodell, PBR-Materialien, leicht idealisiert, Studio-Drehteller-Licht.
- 03: stilisierter Realismus wie in modernen Helden-Actionspielen, vereinfachte kantige Gesichtsflächen, kräftige Silhouetten, handgemalte Texturen.
- 04: halbrealistische digitale Malerei, sichtbare Pinselstriche, lockere Kanten.
- 05: Graphic Novel, raue Tuschelinien mit Trockenpinsel-Schraffur, verlaufende Aquarellflächen, Papierstruktur.
- 06: Cel-Shading mit dicken schwarzen Konturen, flachen Farben, harten Zweiton-Schatten, Rasterpunkten.
- 07: Mixed-Media-3D-Animation, kantige Formen, gezeichnete Konturlinien über 3D, Rasterpunkte, versetzte Druckfarben.
- 08: moderner Anime, feine Linien, flache Schattierung mit einem Schattenton, große Augen, schlanke Proportionen.
- 09: stilisierter 3D-Animationsfilm, große Köpfe und Augen, schlanke Gliedmaßen, weiche Haut.
- 10: Retro-3D um das Jahr 2000, sehr wenige Polygone, grob gepixelte Texturen, aufgemalte Gesichter.
- 11: sauberes modernes Low-Poly, sichtbare Dreiecksflächen, keine Texturen, eine Farbe pro Fläche.
- 12: flache Vektorillustration, geometrische Formen ohne Konturen, sechs Farben, feine Körnung.
- 13: handgemachte Stop-Motion-Knetpuppen, Fingerabdrücke, Perlenaugen, echte Miniatur-Stoffkleidung.
- 14: Designer-Vinylfiguren, kurzer Körper, übergroßer Kopf, Punktaugen, glänzender Kunststoff.
- 15: Skate-Zine- und Graffiti-Cartoon der 90er, wackelige Filzstiftkonturen, riesige Schuhe, lange Arme.

## Runde 2: Graffiti-Look (Seite 2 im Board)

| Nr. | Inhalt | Canva-Medien-ID |
|---|---|---|
| A1 | Filzstift-Zine (ist Nr. 15 aus Runde 1) | MAHeuQHEnfU |
| A2 | Sprühdose: fette Konturen, Verläufe, Tropfnasen, Wandhintergrund | MAHeuSJ8pEw |
| A3 | Schablone und Paste-up auf Beton | MAHeubOzrAk |
| A4 | Vinylfigur (Nr. 14) mit Graffiti-Bemalung | MAHeuTVMiEQ |
| B1 | A1 als 3D-Modell mit Marker-Shader | MAHeuZxDg54 |
| B2 | Spielszene Lokhalle im Look von A1 | MAHeuTA2uAc |
| B3 | Spielszene Stadt bei Tag, erfundene Türme (u. a. ein Gabel-Turm) | MAHeufkXFoQ |
| B4 | Spielszene Lichtermeile bei Nacht | MAHeuXSr3kk |
| C1 | Sechs Körpertypen | MAHeuQXDERA |
| C2 | Zwölf erwachsene Köpfe mit Frisuren und Kopfbedeckungen | MAHeueD0exw |
| C3 | Kleidung, Ausrüstung, Schuhe, vier Bretter als Einzelteile | MAHeuZigWms |
| C4 | Ansichten vorne, schräg, Seite, hinten | MAHeudm7NMU |

A2 bis C4 sind mit A1 als Referenzbild entstanden (A4 mit Nr. 14 und A1). Prompt-Kern für alle: „thick wobbly black
marker outlines, rough ink hatching, slightly off-register screen-print colours on kraft paper, huge chunky shoes,
long thin arms“, dazu der jeweilige Inhalt.

Verworfen und ersetzt: Stadt bei Tag, erster Versuch (MAHeuSkWTYY: echtes Wahrzeichen am Horizont, Figur wirkte wie
ein Kind); Köpfe, erster Versuch (MAHeuXJz_4I: wirkten zu jung); Kleidung, erster Versuch (MAHeuVEQYlk: Schuhe zu nah
an bekannten Markenmodellen).

Regeln, die sich daraus ergeben haben:
- Figuren sind Erwachsene. Im Prompt ausdrücklich „adult“ und Alter nennen, sonst rutscht der Cartoon-Stil ins Kindliche.
- Keine echten Bauwerke, Marken, Logos oder lesbare Schrift. Türme und Tafeln sind erfunden.
- Schuhe sind eigene Entwürfe. In mehreren Figurenbildern ähneln sie noch bekannten Modellen; maßgeblich ist Blatt C3.

## Der Graffiti-Look im Spiel: was das technisch heißt (noch nicht getestet)

- Figuren: neue Modelle mit überzeichneten Proportionen (große Schuhe und Hände, lange Arme). Das heutige Modell ist realistisch proportioniert.
- Kontur: bei Figuren eine zweite, nach außen geschobene Hülle in Schwarz; für die Welt Kantenerkennung über die Tiefe im Nachbearbeitungs-Shader. Im Browser-Renderer (Compatibility) gibt es keine Normalen-Textur, also zuerst prüfen, ob Tiefe allein reicht.
- Flächen: Licht in zwei bis drei Stufen statt weich; Schatten als Schraffur-Textur; Packpapier-Körnung und leichter Farbversatz als Bildschirm-Effekt.
- Die zehn Level und die Stadt haben eingebackenes Licht. Das kann bleiben und wird im Shader in Stufen zerlegt.
- Sinnvoller erster Schritt: ein Test nur in der Lokhalle, als umschaltbare Grafik-Option, bevor alles umgestellt wird.

## Erste Einschätzung für den Builder

- 01 und 02 sind im Browser-Spiel kaum erreichbar und für frei kombinierbare Teile am teuersten.
- 03, 06, 07, 09, 13 und 14 lassen sich gut als 3D-Figuren mit tauschbaren Teilen bauen.
- 10 und 11 sind am günstigsten zu bauen; 10 passt zum Vorbild aus der Zeit um 2000.
- 04, 05, 12 und 15 sind Zeichenstile. In 3D gehen sie nur angenähert, über Shader.
- In vielen Bildern ähneln die hohen Sneaker einem bekannten Markenmodell. Für das Spiel eigene Schuhe entwerfen.
