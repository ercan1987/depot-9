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

Stand 25.12.2026: erste Fassung fertig, wartet auf Rückmeldung des Nutzers.

- **Ansehen:** https://claude.ai/artifact/GpvjXH7MP7RkNiXh8hzVdU (privat) und öffentlich
  https://ercan1987.github.io/depot-9/figur/ . Drehen, zoomen, Look umschalten (Sprühdose, Flach, Nur Form),
  Mütze, Haare und Bart ein- und ausblenden.
- **Modell:** `docs/figur/mann.glb` (rund 107.000 Dreiecke, 1,80 m hoch, Y oben, Blick nach +Z, A-Pose).
- **Ansicht:** `docs/figur/index.html` (three.js 0.170 von jsDelivr, eine Datei).
- **Bauen:** `python3 tools/figur/mann.py docs/figur/mann.glb` (rund 25 Sekunden; braucht numpy, scipy,
  scikit-image, pyfqmr). `tools/figur/sdf.py` ist der Baukasten dahinter.

### So ist die Figur gebaut

Jedes Teil wird als Dichtefeld aus einfachen Körpern geformt (Kugeln, Kegel, Schläuche mit weichen Übergängen),
daraus entsteht das Netz, das dann ausgedünnt wird. Alle Maße stehen als Zahlen in `mann.py`. Das ist Absicht: Aus
denselben Bausteinen entstehen später weitere Körper, Köpfe, Frisuren und Kleidungsstücke für den Builder.

| Knoten im GLB | Inhalt | Für den Builder |
|---|---|---|
| `Kopf` | Kopf mit Hals, Ohren, Lidern; Tintenstriche für Brauen, Lidstrich, Nase, Mund | Kopfform, Gesicht |
| `Augen` | Augäpfel, Iris, Pupille, Glanzpunkt | Augenfarbe |
| `Bart` | Kinnbart | an/aus, weitere Bärte |
| `Haare` | ganze Frisur (auch ohne Mütze vollständig) | Frisuren |
| `Muetze` | gerippte Mütze mit Umschlag | Kopfbedeckungen |
| `Shirt` | weites T-Shirt, unten und an den Ärmeln hohl | Oberteile |
| `Arm_L`, `Arm_R` | Arm mit Hand (fünf Finger) | Hautfarbe |
| `Hose` | weite Jeans mit Faltenstapel, unten hohl | Hosen |
| `Schuh_L`, `Schuh_R` | eigener Skateschuh, dicke Sohle, Senkel | Schuhe |
| `Funke_1..3` | leere Punkte für die Glanzsterne | |

Materialien: `Farbe` (bekommt den Sprühlook), `Tinte` (schwarze Striche, unbeleuchtet), `Flach` (Iris, Pupille).
Die Farbe steckt in den Punktfarben (`COLOR_0`, linear). **Der Alphawert der Punktfarbe ist das Konturgewicht**
(1 = volle Konturbreite, kleiner = dünner, etwa an Nase und Fingern). `extras` je Knoten: `kontur` (Faktor für die
Konturbreite) und `glanz` (wie stark weiße Glanzlichter erscheinen).

### So entsteht der Look in der Ansicht (und später im Spiel)

1. **Schwarze Kontur:** dasselbe Netz noch einmal, entlang der Normalen um 13,5 mm aufgeblasen, nur Rückseiten,
   schwarz. In scharfen Falten (Mützenrippen, Faltenstapel der Jeans) kippt diese Hülle und ergibt von selbst
   Tintenstriche.
2. **Weiße Außenlinie:** dieselbe Hülle nochmals 8 mm größer, weiß, ohne Tiefenschreiben und zuerst gezeichnet, so
   bleibt sie nur außen um die ganze Figur stehen.
3. **Fläche:** Grundfarbe, zum Schatten hin dunkler und kühler, zum Licht hin heller, die Übergänge zerfallen in
   Sprühnebel (Körnung im Objektraum, wandert also nicht über die Figur); Randabdunklung; harte weiße Glanzlichter.
4. **Tintenstriche:** flache schwarze Bänder, die auf der Fläche liegen (Brauen, Mund, Nähte, Falten, Taschen).

Das Licht steht fest zur Kamera (oben links), damit der Look von jeder Seite wie gezeichnet wirkt.
Geprüft: Godot 4.8 lädt `mann.glb` ohne Fehler (zwölf Teile, drei Markierungen).

### Offen bei Figur 01

- Rückmeldung des Nutzers zu Proportionen, Gesicht, Haaren, Schuhen und Linienstärke.
- Die Netze sind ausgedünnte Rohformen (kein sauberes Viereck-Netz, keine UVs). Für das Skelett reicht das; für
  Blendshapes (Körpertypen stufenlos) bräuchte es ein gemeinsames Netz.
- Noch nicht gebaut: Skelett und Gewichte, die Frau aus A2, weitere Bausteine, das Brett, der Sprühlook als
  Godot-Shader im Spiel (dort mit rund 15.000 bis 25.000 Dreiecken je Figur).
- Die Schuhe sind bewusst ein eigener Entwurf (keine Zehenkappe, kein Streifen, kein Stern).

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
