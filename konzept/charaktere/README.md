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

## Figur 01: der Mann aus Bild A2 als 3D-Objekt (seit 26.12.2026 mit Skelett und im Spiel)

Stand 25.12.2026, **siebte Fassung: Kopf, Haare, Mütze und Ohr am Concept Art ausgemessen und angeglichen**. Verlauf der Rückmeldungen:
1. Erste Fassung (von Hand aus Grundkörpern, per Shader eingefärbt): „Sieht sehr schlecht aus. Orientiere dich an
   der 2D-Vorlage!“
2. Zweite Fassung (Form direkt aus den Umrissen der Zeichnungen gestapelt): Die Bemalung passte, aber das Netz „würde
   in der Spielindustrie als absoluter Müll bezeichnet werden“ (Ringe und Stufen, ein einziges Stück).
3. Dritte Fassung (saubere Formen je Teil, in Blender als Viereck-Netz): „Die Handgelenke sehen merkwürdig aus,
   ansonsten sieht das Netz ganz ok aus, könnte aber professioneller.“ Außerdem störte, dass je Blickrichtung eine
   andere Zeichnung auf der Figur lag („mehrere unterschiedliche Texturen in jede Richtung anders ausgelegt“).
4. Vierte Fassung (Handgelenke neu, Abwicklung in 15 Inseln, eine feste Textur, aus den fünf Zeichnungen
   zusammengerechnet): „Mesh können wir soweit nehmen, aber Texturen sind eine Katastrophe.“ Zu Recht: verschmiertes
   Gesicht mit doppelter Nase, ein hautfarbener Streifen an der Shirtseite, Flecken auf Armen und Hose, wirre Schuhe.
   Ursache ist der Ansatz, nicht eine Einstellung: Fünf einzeln gezeichnete Bilder passen nie genau aufeinander.
5. Fünfte Fassung: **Das Netz ist abgenommen und eingefroren** (`tools/figur/stand/mann_netz.npz`). Die
   Textur wird nicht mehr aus Zeichnungen zusammengesetzt, sondern direkt auf dem Modell gemalt
   (`tools/figur/malen.py`); nur das Gesicht kam als Abziehbild aus der einen Zeichnung von vorne. Rückmeldung:
   „Ok viel besser, nur sein Gesicht müssen wir mal komplett neu machen und uns stark an das 2D Concept Art als
   Vorbild nehmen. Er wirkt nicht gut.“ Ursachen: eingeschnürter Kiefer mit Bartzapfen und langem Nasenkegel (die
   Form folgte der Gliederpuppe statt A2), das Abziehbild stammte aus einer nachgezeichneten Ansicht, die selbst von
   A2 abwich, und das Gesicht hatte in der Textur nur gut 170 Bildpunkte Breite.
6. Sechste Fassung: **Kopf neu geformt und neu vernetzt, Gesicht gemalt statt abgezogen** (`gesicht.py`),
   Gesichtsschale mit dreifacher Texturdichte, Hauttöne aus A2 gemessen. Im Bericht standen drei Abweichungen vom
   Concept Art: Haare verdecken Ohren und Wangen (von der Seite fast das ganze Gesicht), Kopf und Mütze im Verhältnis
   anders, Ausdruck fest. Rückmeldung: „Ok dann lass uns die Abweichung gleich null setzen und perfektionieren.“
7. Siebte Fassung (diese): **A2 am Kopf mit Messgitter ausgemessen** (Figurhöhe als Maßstab) und danach Mütze, Haare,
   Ohr, Hals und Gesichtszüge neu gebaut. Ergebnis der Messung: Das Gesicht selbst passte schon (Kinn bis Augen
   13,9 cm in A2 wie am Modell, Kopfhöhe 34 cm), aber die Mütze war ein Fünftel zu schmal (28 statt 33 cm) und saß
   4 cm zu tief in der Stirn, die Haare waren zu schmal (39 statt 44 cm) und lagen vor statt hinter den Ohren, der
   Hals war zu dick, Augen, Brauen und Mund waren kleiner als gezeichnet. Kopf, Haare und Mütze sind neu vernetzt,
   Shirt, Arme, Hose und Schuhe Punkt für Punkt wie zuvor. Wartet auf Rückmeldung.

**Regel aus Fassung 4:** Vor jeder Abgabe die Prüfbilder aus acht Richtungen und die Nahaufnahmen (Kopf, Rumpf, Beine,
Schuhe, Hände, von oben, von unten, Handyformat) ansehen und jeden sichtbaren Fehler beheben, nicht nur erwähnen.

- **Ansehen:** https://claude.ai/artifact/GpvjXH7MP7RkNiXh8hzVdU (privat) und öffentlich
  https://ercan1987.github.io/depot-9/figur/ . Drehen, zoomen, Look umschalten: Sprühdose (bemalt), Form (Ton),
  Netz (Drahtgitter mit Zahl der Vierecke und Dreiecke), **Textur** (das Texturblatt mit den Kanten der Abwicklung).
- **Modell:** `docs/figur/mann.glb`: 21.672 Vierecke = 43.344 Dreiecke in neun benannten Teilen (Kopf, Haare,
  Muetze, Shirt, Arm_L, Arm_R, Hose, Schuh_L, Schuh_R), 1,80 m, Y oben, Blick nach +Z, A-Pose. Material
  „Zeichnung“ (unbeleuchtet) mit eingebetteter Textur 2560 × 2560 (bis Fassung 6: 2048); dieselbe Textur liegt zum Ansehen als
  `docs/figur/mann_textur.jpg` daneben. **Ansicht:** `docs/figur/index.html` (three.js 0.170).
- **Bauen** (zusammen gut eine Minute; braucht numpy, scipy, scikit-image, opencv, pyfqmr, gcc und
  `pip install bpy`, also Blender als Python-Modul, hier 5.3.1):

  ```
  python3 tools/figur/form.py   /tmp/fig/hoch.npz                                  # saubere Formen, dicht
  python3 tools/figur/figur.py  mann tools/figur/stand/mann_netz.npz /tmp/fig/hoch.npz docs/figur   # Textur malen, GLB schreiben
  ```

  Das abgenommene Netz liegt in `tools/figur/stand/mann_netz.npz`. Neu erzeugen würde es
  `python3 tools/figur/retopo.py /tmp/fig/hoch.npz /tmp/fig/netz.npz` (Blender); das Ergebnis ist aber nicht
  garantiert Punkt für Punkt dasselbe, deshalb nur auf ausdrücklichen Wunsch.
  **Nur ein Teil neu vernetzen** (so ist der Kopf der sechsten Fassung entstanden): `retopo.py` legt je Teil eine
  Datei in `<Ordner von netz.npz>/teile/` ab und wickelt am Ende alle gemeinsam ab. Mit
  `python3 tools/figur/retopo.py /tmp/fig/hoch.npz /tmp/fig/netz.npz Kopf` wird nur der Kopf neu vernetzt; die
  anderen Teile kommen unverändert aus `teile/`. Liegen die dort nicht mehr, vorher aus dem Stand wiederherstellen
  (je Teil `v` = `<Teil>_v` und `q` = `<Teil>_lv` in Viererreihen). Danach prüfen, dass `<Teil>_v` der übrigen
  Teile mit dem Stand übereinstimmt, und erst dann `netz.npz` nach `stand/mann_netz.npz` kopieren.

### Der Weg von der Vorlage zum 3D-Objekt

1. **Gliederpuppe:** `tools/figur/mann.py` baut einen groben Körper in A-Pose. `tools/figur/puppe_ansicht.html` und
   `puppe.mjs` rendern ihn ohne Perspektive aus 0°, 45°, 90°, 135° und 180° (`docs/figur/puppe/*.jpg`). Die Puppe gibt
   nur Haltung und Blickwinkel für die Zeichnungen vor.
2. **Zeichnungen:** Der Canva-Bildgenerator zeichnet jede Puppenansicht im Stil der Vorlage neu (zwei Referenzbilder).
   Sie liegen in `tools/figur/vorlagen/mann_*.jpg`.
3. **Messen:** `tools/figur/lesen.py` richtet die Zeichnungen aneinander aus und misst die Figur in Metern
   (`messe`): Schritt, Säume, Breite und Tiefe von Rumpf und Beinen je Höhe, Armwinkel, Schulter, Handgelenk.
   Kopf, Füße und Arm wurden zusätzlich an Ausschnitten mit Messgitter abgelesen.
4. **Formen:** `tools/figur/form.py` formt jedes Teil für sich als glatte, geschlossene Form (Abstandsfelder aus
   `sdf.py`), mit den Maßen aus Schritt 3 im Kopf jedes Abschnitts. Arm und Hand sind ein Stück. Säume sind flach
   geschlossen (Hose steckt im Shirt, Arm im Ärmel, Schuh im Hosenbein). Augen, Brauen, Mund, Schnürsenkel und Nähte
   sind nur gemalt.
   **Mütze, Haare, Ohr, Hals (siebte Fassung), an A2 gemessen:** Die Mütze ist so breit wie der Kopf hoch ist
   (33 cm, gut anderthalbmal so breit wie das Gesicht), sitzt hoch auf der Stirn (Rand vorn bei 1,684 m, 8 cm über
   den Augen) und fällt nach hinten ab (knapp 18°; seitlich 1,634, im Nacken 1,58); der umgeschlagene Rand ist 7 cm
   hoch, der Scheitel liegt bei 1,80 m (`MUETZE_*`, `RAND_*`). Die Haare kommen rundum unter dem Rand hervor und
   liegen an den Seiten **hinter** den Ohren: je Seite zwei große Spitzen, die nach außen und oben schwingen (auf
   Augen- und auf Mundhöhe, bis 24 cm neben der Mitte), darunter dünnere Strähnen bis zum Hals (`SCHWUENGE`); am
   Hinterkopf, den A2 nicht zeigt, eine glatte Masse, deren Spitzen unten ausschwingen. In die Stirn fallen sieben
   spitze Strähnen bis auf die Brauen (`STIRNHAAR`), als Form, nicht mehr gemalt. Das Ohr ist 6,5 cm hoch, hängt
   vorn am Kopf und steht hinten ab (`OHR`, `ohr_rahmen`); der Hals ist 7,4 cm dünn. Vorher: Mütze 28 cm breit mit
   Rand bei 1,645 m, rundum dicke Haarwülste vor Wangen und Ohren.
   **Kopf (sechste Fassung), an A2 abgelesen:** langes Gesicht, an den Wangen 20 cm breit, kantiger Kiefer, der zum
   Kinn (1,462 m) spitz zuläuft (`GESICHT_P`: Querschnitt je Höhe), kleine Nase mit runder Spitze und schmalem
   Rücken, leicht gewölbte Mundpartie, glatte Augenpartie ohne Höhlen und ohne Brauenwulst (die Augen sind gemalt
   und brauchen eine ruhige Fläche). Vorher: Schädel mit eingeschnürtem Kiefer, Nasenkegel 5 cm lang, Bartzapfen als
   Geometrie. Eine Sicherung bricht ab, wenn eine Form den Rand ihres Rechenfelds berührt (dort wäre das Netz
   offen; genau das hatte anfangs Kopf und Schuh zerrissen).
   **Arm (vierte Fassung):** dünn wie gezeichnet (Oberarm gut 6 cm, Handgelenk 4,5 cm), Hand 22 cm lang. Der
   Unterarm läuft ohne Absatz in den Handballen aus. Vorher saß am Gelenk ein Ring, der dicker war als der Unterarm
   (wirkte wie eine Manschette), und weiches Verschmelzen warf an Ellbogen und Gelenk Wülste auf. Jetzt teilen sich
   die Abschnitte an jedem Gelenk dieselbe Kugel und werden fast hart vereint.
5. **Viereck-Netz:** `tools/figur/retopo.py` (Blender): je Teil dicht und geschlossen nachvernetzen, auf höchstens
   24.000 Dreiecke ausdünnen, QuadriFlow auf die Zielzahl an Vierecken (Knicke werden gehalten), zurück auf die
   Ausgangsform legen. Kopf, Mütze, Shirt und Hose sind spiegelbildlich vernetzt; Blender lässt dabei die Naht an der
   Mittelebene offen, sie wird auf x = 0 gelegt und verschweißt. Jedes Teil läuft in einem eigenen Prozess mit
   Zeitgrenze und wird geprüft (geschlossen, nur Vierecke, Anzahl); klappt es nicht, folgt ein neuer Versuch.
   Fallen dabei: QuadriFlow lehnt Kanten unter 0,0001 Einheiten ab (darum wird in Zentimetern gerechnet) und kann
   sich an zu dichten Vorlagen festfressen. Der Kopf hat seit der sechsten Fassung gut 4.200 statt 2.952 Vierecke
   (Kanten 6 bis 9 mm), sonst wäre die kleine Nase eckig. Seit der siebten Fassung haben die Haare 4.818 statt 2.157
   (bei weniger wurden die Spitzen stumpf abgeschnitten oder zu Nadeln; die Strähnen enden deshalb auch 6 mm dick
   statt 3,5) und die Mütze 2.594 statt 910 (sonst hat die Kante des Rands Knicke).
6. **Abwicklung:** ebenfalls in `retopo.py`. Jedes Teil wird wie ein Schnittmuster in zwei Schalen geschnitten
   (vorn/hinten, bei Arm und Schuh außen/innen): Die Naht folgt dem Umriss aus einer Blickrichtung, ausgefranste
   Stellen werden per Mehrheit geglättet. Abgewickelt wird winkeltreu, alle Inseln kommen im gleichen Maßstab in
   ein Quadrat. Ergebnis: 15 Inseln (vorher 237), 61 % der Textur belegt. Rechte und linke Arme und Schuhe teilen
   sich dieselben Flächen.
   **Der Kopf ist anders geschnitten (sechste Fassung):** nach Lage statt nach Blickrichtung in drei Schalen. Die
   Gesichtsschale reicht bis hinter die Ohren, nimmt Kieferunterseite und vordere Halshälfte mit und endet unter der
   Mütze; dazu Hinterkopf mit Scheitel (unter Mütze und Haaren) und der Nacken. Die Gesichtsschale wird vor dem
   Packen dreifach vergrößert (`GESICHT_MASS`), die Mütze 1,6-fach (`MUETZE_MASS`, seit der siebten Fassung; ihre
   Rippen waren in Nahaufnahmen pixelig). Mit der Textur von 2560 × 2560 hat das Gesicht rund 2.200 Bildpunkte je
   Meter, die Mütze 1.400, alles andere 880 (bis Fassung 5 überall 833). Ein Auge ist gut 130 Bildpunkte breit.
7. **Textur malen:** `tools/figur/malen.py`, aufgerufen aus `figur.py`. Jeder Bildpunkt der Abwicklung kennt seinen
   Ort, seine Richtung und sein Teil auf der Figur; alles hängt nur davon ab und sieht deshalb aus jeder Richtung gleich
   aus und läuft über die Nähte der Abwicklung hinweg.
   - **Farben** je Teil in vier Stufen (tief, Schatten, Grund, Licht), an der Zeichnung von vorne gemessen; die
     Haut seit der sechsten Fassung direkt an A2 (Grund 221/156/80 statt 232/147/54, weniger orange).
   - **Helligkeit aus der Form:** Verdeckung (aus 96 Richtungen geprüft, wie viel Himmel eine Stelle sieht), Neigung
     nach oben, Wölbung, weiche Flecken, je Teil oben etwas heller. Die Stufen gehen gekörnt ineinander über.
   - **Linien aus den Maßen der Form:** Hose mit den Knicken des Faltenstapels (dieselbe Formel wie in `form.py`),
     Außen-, Innen- und Mittelnaht, Steppnähten, Saum, Hosenschlitz, Eingriff- und Gesäßtaschen; Shirt mit geripptem
     Kragenbund, Saumnähten und hellen Strichen auf den Faltenrücken; Mütze mit 22 Rippen und umgeschlagenem Rand;
     Schuh mit heller Sohle samt Streifen, heller Zehenkappe und gekreuzten Schnürsenkeln; Hände mit Tinte zwischen
     den Fingern (aus der Wölbung).
   - **Gesicht (sechste Fassung):** ganz gemalt, in `tools/figur/gesicht.py`, ohne Zeichnung als Quelle. Alle Formen
     sind Maße, die an A2 abgelesen sind, und stehen als benannte Zahlen oben in der Datei: große, halb geschlossene
     Augen (seit Fassung 7 je 5,9 cm breit und 2,6 cm hoch, wie gemessen) mit dickem Oberlid, schwarze Pupillen mit
     Glanzpunkt, Blick zu seiner Linken; kräftige Brauen bis 1,6 cm dick, die zur Nase abfallen (seine rechte tief auf
     dem Auge, die linke gehoben); breites schiefes Grinsen, das auf seiner Rechten bis unter das Auge hochzieht, mit
     Grübchen; Bart als ausgefranster schwarzer Rand am Kiefer, braune Stoppeln auf hellerem Grund am Kinn, Fleck
     unter der Unterlippe; Ohr mit innerem Bogen (im Rahmen des Ohrs gemalt); Haaransatz an Schläfen und Hinterkopf.
     Falle: Der Umriss des Kiefers „von vorne“ (Höhe über der Kontur) gilt nur, wo die Fläche nach vorn zeigt; an der
     Kieferseite zählt die Höhe über der Unterkante, sonst ist von der Seite die ganze Wange Bart. Die Zeichnung von
     vorne hängt an x und y und liegt nur auf der Vorderseite; Bart, Haaransatz und Licht hängen an der Form und
     laufen um den Kopf herum. Licht: von oben und etwas von seiner Rechten, dazu Schlagschatten der Mütze.
     **Schnell ansehen beim Entwerfen:** `python3 tools/figur/gesicht_probe.py tools/figur/stand/mann_netz.npz
     /tmp/fig/hoch.npz /tmp/probe.jpg` (drei Sekunden, ohne Textur und Browser; wertet dieselbe Malfunktion je
     Bildpunkt aus). Für den Builder: Augen, Brauen und Mund sind damit schon Parameter.
   - **Haare (siebte Fassung):** schwarz mit blaugrauen Glanzlinien. Die Linien stehen dort, wo die Fläche in einem
     festen Winkel zum Licht steht; auf einer runden Strähne ist das ein schmaler Streifen, der ihr folgt. Nur auf
     gewölbten Stellen im Licht, sonst liegen Flecken auf flachen Partien.
   - **Mütze (siebte Fassung):** 26 Rippen, am Rand versetzt, die Schulter des Rands als schwarze Linie (über die
     Neigung der Fläche bestimmt, nicht über die Höhe: so reißt sie nicht ab), helle Glanzstriche auf dem Rand.
   - **Sprühkörnung:** feine dunkle Punkte auf hellen Flächen, helle auf dunklen; auf Haut sparsam.
   Die vierte Fassung hat stattdessen alle fünf Zeichnungen aus acht Blickrichtungen aufprojiziert und gemischt
   (in der Git-Geschichte: `figur.py` vor dem 25.12.2026 abends). Nicht wieder aufgreifen.
8. **Kontur:** als Hülle (schwarz 10,5 mm, weiß 8 mm darüber), dünner an Fingern und Haarspitzen. Die Nase hat ein
   festes Gewicht von 0,17 (knapp 2 mm), so dünn wie die gemalten Linien des Gesichts; mit dem Gewicht aus der Dicke
   stand an der Nase ein schwarzer Keil.

### Geprüft (25.12.2026)

`python3 tools/figur/pruef_guete.py tools/figur/stand/mann_netz.npz`:

| Teil | Vierecke | unregelmäßige Ecken | Kantenlänge (5 bis 95 %) | geschlossen |
|---|---|---|---|---|
| Kopf (siebte Fassung) | 4.238 | 1,0 % | 6 bis 9 mm | ja |
| Haare (siebte Fassung) | 4.818 | 2,6 % | 7 bis 11 mm | ja |
| Muetze (siebte Fassung) | 2.594 | 0,3 % | 8 bis 12 mm | ja |
| Shirt | 2.050 | 1,8 % | 16 bis 24 mm | ja |
| Arm (je Seite) | 1.556 | 4,1 % | 7 bis 14 mm | ja |
| Hose | 3.290 | 1,3 % | 16 bis 27 mm | ja |
| Schuh (je Seite) | 785 | 1,5 % | 17 bis 26 mm | ja |

- Der Umriss des Netzes deckt sich mit den fünf Zeichnungen zu 85 bis 92 % (Fläche gemeinsam / Fläche zusammen).
- Textur (fünfte Fassung): Prüfbilder aus acht Richtungen, Nahaufnahmen von Kopf (acht Richtungen), Rumpf und Beinen
  (je sechs), Schuhen und Händen, dazu von oben, von unten und im Handyformat. Keine Schmierer, keine Doppelungen,
  keine fremden Farben an Nachbarteilen. Prüfbilder: `tools/figur/pruefbilder.sh ganz|kopf|gesicht|rumpf|beine|schuh|oben`
  (Puppeteer auf `docs/figur/index.html?test`; Voraussetzungen im Kopf von `pruefbilder.mjs`).
- Gesicht (sechste Fassung): neben dem Ausschnitt aus A2 geprüft, von vorne, im Halbprofil wie in A2 (Kamera 325°),
  von der anderen Seite, von der Seite, von oben und von unten (`pruefbilder.sh gesicht`), der Kopf aus acht
  Richtungen, die ganze Figur aus acht Richtungen, Handyformat (390 × 700, ganze Figur und herangezoomt). Dabei
  behoben: graue Flecken neben der Nase (Tinte in Mulden gilt jetzt nur noch abseits des Gesichts), schwarzer Keil
  an der Nase (Konturgewicht), zu kleine Augen und zu dünne Brauen, Vollbart statt Bartrand, zu runder Kiefer.
  Übrige Teile: Netz Punkt für Punkt gleich dem der fünften Fassung, Bemalung unverändert bis auf die Hautfarbe der Arme.
- Siebte Fassung: A2 mit Messgitter vermessen (Kopf und ganze Figur), dann geprüft wie oben: Gesicht neben A2 im
  gleichen Blickwinkel (Kamera 332°), von vorne, von der anderen Seite, von der Seite, von oben und unten, Kopf und
  ganze Figur aus acht Richtungen (die ganze Figur auch neben A2), Rumpf, von oben, Handyformat. Dabei behoben:
  Strähnen stießen durch den Mützenrand, Stirnhaar zu kurz, Ohren falsch herum gedreht (Fläche zeigte nach hinten),
  Bart bedeckte von der Seite die ganze Wange, Schattenseite des Gesichts zu dunkel, Haarglanz als Flecken auf
  flachen Partien, Kante des Mützenrands riss ab, Mütze in Nahaufnahme pixelig, eine Nadel an einer Haarspitze.
  `pruefbilder.sh` nimmt `DPR=2` oder `3` für schärfere Bilder.
- glTF-Validator: 0 Fehler, 0 Warnungen, 43.344 Dreiecke. Godot-Import: neun Teile, Textur 2560 × 2560.
- glTF-Validator: 0 Fehler, 0 Warnungen.
- Godot 4.8: Der normale Import (`godot --headless --import`) liefert alle neun Teile mit Material „Zeichnung“,
  unbeleuchtet, Textur 2048 × 2048. Die Figur ist damit in Godot ohne eigenen Shader bemalt; nur die Kontur braucht
  dort noch eine Hülle. Achtung: `GLTFDocument.append_from_file` zur Laufzeit stürzt im Kopflos-Betrieb mit
  eingebettetem Bild ab (Signal 11) und schreibt vorher das Bild neben das GLB (`mann_Zeichnung.jpg`, früher
  `mann_0.jpg`); das betrifft nur diesen Prüfweg, die Datei danach wieder löschen.
- Weitere Kontrollen: `pruef_netz.py` (Tonfigur mit Drahtgitter ohne Browser, zeichnet mit `raster.py`/`raster.c`),
  `pruef_umriss.py` (Form über den Zeichnungen).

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

- Wurzelknoten `Mann` (trägt `extras.netz` und `extras.knochen`), daneben an der Szene neun Knoten mit je einem
  Netz und die Knochen ab `root`. Material `Zeichnung` (KHR_materials_unlit) mit der eingebetteten Textur.
- `JOINTS_0`, `WEIGHTS_0` und eine Haut mit 26 Knochen. `TEXCOORD_1`: y = Konturgewicht (Godot liest eigene
  Attribute nicht, deshalb liegt es zusätzlich hier).
- `TEXCOORD_0`: die Abwicklung aus Schritt 6. `NORMAL`: weiche Normalen.
- `_MERKMAL` (eigenes Attribut, drei Zahlen je Ecke): y = Konturgewicht; x = 0 für Armhaut, z = 1 für Schuhe.
- `mesh.extras.kanten`: Nummer eines Accessors mit den Kanten der Vierecke als Indexpaare (für das Drahtgitter und
  die Linien auf dem Texturblatt). `extras.netz` am Wurzelknoten: Zahl der Vierecke, Dreiecke, Ecken, Teile.
- Die Ansicht holt das Modell mit `cache: 'no-cache'`, weil der Browser nach einem Update sonst die alte Datei zeigt.

### Skelett und Spiel (achte Fassung, 26.12.2026)

Auftrag: „Wir brauchen nun ein Skelett und ziemlich coole Animationen für das smoothe Skateboard-Feeling. Die
restliche Grafik passen wir erstmal nicht an.“ Netz und Textur sind dieselben wie in Fassung 7.

**Skelett (`tools/figur/skelett.py`).** 26 Knochen mit den Namen, die `scripts/rig.gd` schon antreibt: `root`,
`pelvis`, `spine_01`–`03`, `neck_01`, `head`, je Seite `clavicle`, `upperarm`, `lowerarm`, `hand`, `thigh`, `calf`,
`foot`, `ball`, dazu drei Haarknochen `hair_l`, `hair_r`, `hair_b`. Alle Ruhe-Ausrichtungen sind die Einheitsdrehung;
die Gelenkpunkte stehen als Zahlen oben in der Datei und kommen aus den Maßen in `form.py`. Die Gewichte werden je
Teil gerechnet (`teilgewichte`): Überblendung an der Winkelhalbierenden jedes Gelenks, danach über die Kanten
geglättet, höchstens vier Knochen je Ecke, gleiche Gewichte an Nahtecken. `figur.py` schreibt `JOINTS_0`,
`WEIGHTS_0`, die Haut und `TEXCOORD_1` (y = Konturgewicht, für Godot). Die Netzknoten hängen an der Szene, nicht
mehr unter `Mann` (sonst warnt der Prüfer). `skelett_probe.py` rendert Testposen (Hocke, Arme hoch, Drehung).
Fingerknochen gibt es nicht, eigene Kantenringe an den Gelenken auch nicht; die Verformung ist an den Bildern
geprüft, nicht am Netz verbessert.

**Im Spiel.** `scripts/rig.gd` lädt `assets/figur/mann.glb` statt der alten Figur (Schalter `-- alt` zum
Vergleich). Die Animation ist prozedural (Posen als Zahlen, Zwei-Knochen-IK, Federn), deshalb gab es keine
Animationsdateien zu übertragen. `shaders/sprueh.gdshader` zeigt die gemalte Textur ohne Licht,
`shaders/kontur.gdshader` zieht zwei Hüllen: schwarz (10,5 mm × Konturgewicht) und weiß (+8 mm, in der Tiefe 30 cm
nach hinten geschoben, damit sie nur außen um die ganze Figur läuft). Die Textur wird verlustbehaftet importiert
(Qualität 0,9; verlustfrei wären 6,2 statt 1,4 MB).

Angepasst an die Maße der Figur: Hüfthöhe über die Beinlänge (0,78 statt 0,875 m), Fuß mittig auf dem Brett (der
Schuh ist 42 cm lang, der Knöchel sitzt weit hinten), größere Kugeln im Sturz (der Kopf mit Mütze sank sonst in den
Boden), Brett beim Tragen tiefer in der Hand, Glashelm der Raumstation größer und höher.

Neu an der Bewegung: Strecken beim Absprung und Stauchen bei der Landung (bis +11 % / −13 %, Volumen bleibt),
Schweben am Scheitelpunkt (tiefer anhocken, Arme heben), im Fallen Arme hoch und Nase leicht nach unten, Haare
geben Fahrtwind und Rucken nach und schwingen aus, der Kopf bleibt waagerecht (vorher kippte er mit dem Oberkörper
und zeigte nur die Mütze), Arme beim Fahren lockerer und ungleich, Hocke weniger zusammengeklappt, Arme bei Manual
und Grind tiefer.

**Geprüft:** Bilder und Bildfolgen aus `tests/figur` (stehen, anschieben, fahren, Kurven, Hocke, Ollie, Flip, Grab,
Landung, Manual, Grind, Sturz mit Aufstehen, von hinten), dazu Skigebiet (Snowboard), Stadt (zu Fuß, Brett in der
Hand), Raumstation (Helm). Tests `novice`, `fuzz`, `stadt1 -- fuzz`, `stadt2`, `tourski` ohne Skriptfehler.
glTF-Prüfer: 0 Fehler, 0 Warnungen. Ansicht `docs/figur/` hat den neuen Look „Skelett“.
**Nicht geprüft:** echtes Handy (Tempo mit 43.344 Dreiecken × drei Durchgänge), Achterbahn und andere
Fahrgeschäfte mit der neuen Figur, Schloss und Kinderzimmer, jeder einzelne Grab und Grind.

### Offen bei Figur 01
- **Seit dem Skelett offen:** Fingerknochen (Hand bleibt offen, auch beim Grab und bei der Faust), Blinzeln und
  weitere Gesichtsausdrücke, Winterkleidung für die neue Figur, Shirtfarbe im Adventure (`farben` greift nur bei
  der alten Figur), ein Brett im Sprühdosen-Look (das realistische ist für die großen Schuhe schmal), Helligkeit
  der unbeleuchteten Figur in dunklen Ecken (`hell` im Shader, noch fest auf 1).

- Rückmeldung des Nutzers zum neuen Gesicht.
- **Noch nicht wie A2:** Die weiße Außenlinie ist am Modell 8 mm stark, in A2 etwa halb so dünn. Tropfen und
  Farbnasen (in A2 an Haaren und Kinn) fehlen. A2 zeigt den Kopf geneigt und gedreht; das ist Haltung und kommt mit
  dem Skelett. Der Körper weicht in den Verhältnissen von A2 ab (A2: kürzerer Rumpf, längere Beine); er stammt aus
  den nachgezeichneten Ansichten und ist so abgenommen.
- **Hinterkopf:** A2 zeigt ihn nicht; die glatte Masse mit ausschwingenden Spitzen ist eigener Entwurf.
- **Das Netz ist automatisch erzeugt.** Es ist gleichmäßig und geschlossen, aber die Kantenringe sind nicht von
  Hand an Gelenke, Augen und Mund gelegt. Das ist beim Skelett fällig (Ellbogen, Knie, Schulter, Handgelenk).
- **Nähte der Abwicklung** laufen im Zickzack, weil sie dem Umriss quer durch das Raster folgen. Sauberer wären
  Nähte entlang durchgehender Kantenringe. Seit die Textur im Raum gemalt ist, sieht man davon nichts.
- **Textur:** sauber und stimmig, aber ruhiger als die gezeichnete Vorlage: weniger handgezogene Glanzlichter, das
  Shirt ist fast einfarbig, die Haare sind schlichte schwarze Strähnen. Mehr Reichtum heißt: weitere gemalte Regeln
  je Teil in `malen.py`.
- **Gesicht:** Der Ausdruck ist fest (Grinsen, Blick zur Seite). Für den Builder und fürs Spiel fehlen weitere
  Ausdrücke und ein neutraler Blick; in `gesicht.py` sind das andere Zahlen, noch keine Auswahl.
- Versteckte Flächen (Saumdeckel, Hals im Shirt, Arm im Ärmel, Schuh im Hosenbein) sind noch mit vernetzt und
  belegen Textur. Für das Spiel können sie weg.
- Unter dem Shirt gibt es keinen Körper. Für den Builder braucht es einen Grundkörper und tauschbare Teile.
- Haare: drei Haarknochen schwingen mit. Bei stark gedrehtem Kopf können lange Strähnen trotzdem in die Schulter
  ragen.
- Noch nicht gebaut: die Frau aus A2, das Brett im Sprühdosen-Look.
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

## Der Graffiti-Look im Spiel: was das technisch heißt (Figur und, seit Version 20, alle Level)

**Stand 26.12.2026, Version 20:** Der Look der Level ist als ein Durchgang über das fertige Bild gebaut, nicht über neue Texturen und Shader je Level; dazu Farbkleckse und Revier. Beschreibung im `README.md`, Abschnitt „Graffiti-Look, Farbkleckse und Revier“. Die Überlegungen unten stammen aus der Zeit davor.

**Frage des Nutzers (26.12.2026): „Müssen für die Level nur Texturen getauscht werden?“ Antwort: nicht nur.**
Geometrie, Kollision, Ziele und Spiellogik bleiben. Aber die Level sind auf realistisches Licht gebaut: 46 Shader
in `shaders/`, rund 140 Materialien in den Level-Skripten, 134 Texturen in `assets/tex`, eingebackenes Licht,
Himmelspanoramen, Nebel, eigene Sonnen-Schattenkarte. Für den Look braucht es (1) gemalte Texturen, (2) einen
Ersatz für die wenigen zentralen Licht-Shader (`psh`, `dyn_shader`, `item`) durch eine Fassung in zwei bis drei
Stufen, (3) Konturen für die Welt (Kantenerkennung im Nachbearbeitungs-Shader oder Hüllen wie bei der Figur) und
(4) angepassten Himmel und Nebel. Weil fast alle Materialien über dieselben zentralen Shader laufen, ist (2) eine
Stelle und kein Umbau je Level.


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
