#!/bin/bash
# Pruefbilder vor jeder Abgabe: ./pruefbilder.sh ganz|kopf|gesicht|rumpf|beine|schuh|oben  ->  /tmp/pruef_<name>.jpg
# Jede Kachel ansehen. Fehler beheben, nicht nur erwaehnen (Regel aus der vierten Fassung, siehe konzept/charaktere/README.md).
HIER="$(cd "$(dirname "$0")" && pwd)"
case "$1" in
  ganz)  A=("0,0,1" "45,0,1" "90,0,1" "135,0,1" "180,0,1" "225,0,1" "270,0,1" "315,0,1"); S=4; W=560; H=760;;
  kopf)  A=("0,0,0.40,1.62,1.61" "25,0,0.40,1.62,1.61" "55,0,0.40,1.62,1.61" "90,0,0.40,1.62,1.61" "135,0,0.40,1.62,1.61" "180,0,0.40,1.62,1.61" "270,0,0.40,1.62,1.61" "332,0,0.40,1.62,1.61"); S=4; W=560; H=640;;
  gesicht) A=("0,0,0.27,1.60,1.615" "332,0,0.27,1.60,1.615" "28,0,0.27,1.60,1.615" "90,0,0.29,1.60,1.615" "0,0,0.31,1.95,1.615" "0,0,0.31,1.36,1.615"); S=3; W=620; H=700;;
  rumpf) A=("0,0,0.5,1.15,1.12" "60,0,0.5,1.15,1.12" "120,0,0.5,1.15,1.12" "180,0,0.5,1.15,1.12" "240,0,0.5,1.15,1.12" "300,0,0.5,1.15,1.12"); S=3; W=620; H=700;;
  beine) A=("0,0,0.55,0.55,0.45" "50,0,0.55,0.55,0.45" "100,0,0.55,0.55,0.45" "180,0,0.55,0.55,0.45" "230,0,0.55,0.55,0.45" "290,0,0.55,0.55,0.45"); S=3; W=620; H=700;;
  schuh) A=("15,0,0.32,0.38,0.13" "70,0,0.32,0.38,0.13" "130,0,0.32,0.38,0.13" "200,0,0.32,0.38,0.13" "35,0,0.4,1.0,0.86" "150,0,0.4,1.0,0.86"); S=3; W=620; H=700;;
  oben)  A=("30,0,0.75,2.9,1.0" "210,0,0.75,2.9,1.0" "20,0,0.4,2.3,1.62" "30,0,0.7,0.12,0.6" "200,0,0.7,0.12,0.6" "60,0,0.36,0.1,0.18"); S=3; W=620; H=700;;
  *) echo "ganz|kopf|gesicht|rumpf|beine|schuh|oben"; exit 1;;
esac
node "$HIER/pruefbilder.mjs" $W $H "${A[@]}" || exit 1
F=(); for i in $(seq 0 $((${#A[@]}-1))); do F+=("/tmp/f_$i.jpg"); done
python3 - "$1" "$S" "$H" "${DPR:-1}" "${F[@]}" <<'PY'
import sys, cv2, numpy as np
name, spalten, H, dpr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
b = [cv2.imread(f)[96 * dpr:(H - 118) * dpr] for f in sys.argv[5:]]          # Kopfzeile und Knoepfe weg (DPR=2 fuer schaerfere Bilder)
m = np.concatenate([np.concatenate(b[i:i + spalten], 1) for i in range(0, len(b), spalten)], 0)
k = min(1.0, 1900 / m.shape[1])
cv2.imwrite(f"/tmp/pruef_{name}.jpg", cv2.resize(m, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 90])
print(f"/tmp/pruef_{name}.jpg", m.shape)
PY
