#!/usr/bin/env python3
"""Cartoon-Texturen für die Level, gemalt statt fotografiert, passend zur Figur (Sprühdosen-Look):
flache kräftige Farbe, weicher Sprühverlauf, dunkle Fugen und Kanten, etwas Sprühkorn. Kachelbar, 1024 x 1024.
Je Material ein eigener Maler (MALER unten). Farbe und Raster (wie viele Steine, Bretter, Rippen je Kachel, in welcher
Richtung) werden aus der Foto-Textur gemessen, damit die gemalte Fassung an denselben Stellen sitzt.
Aufruf: python3 tools/toon/malen.py [name ...]   -> assets/toon/<name>.png, Übersicht /tmp/fig/toon.jpg
"""
import sys, os, numpy as np, cv2
G = 1024
QUELLE, ZIEL = 'assets/tex/%s_c.jpg', 'assets/toon/%s.png'

def farbe(im, satt=1.45, hell=1.0):
    """mittlere Farbe des Fotos, kräftiger"""
    hsv = cv2.cvtColor(cv2.resize(im, (64, 64), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2HSV).reshape(-1, 3).astype(np.float32)
    m = np.median(hsv, 0); m[1] = min(m[1] * satt + 18, 235); m[2] = np.clip(m[2] * hell + 14, 40, 235)
    return cv2.cvtColor(np.uint8([[m]]), cv2.COLOR_HSV2BGR)[0, 0].astype(np.float32)

def raster(im, achse, lo=2, hi=40):
    """wie oft sich Linien quer zur Achse wiederholen (Fugen, Rippen): stärkste Frequenz im Kantenprofil"""
    g = cv2.cvtColor(cv2.resize(im, (512, 512), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    k = np.abs(np.diff(g, axis=achse)).mean(axis=1 - achse); k -= k.mean(); f = np.abs(np.fft.rfft(k))[lo:hi + 1]
    return int(np.argmax(f)) + lo, float(f.max() / (f.mean() + 1e-6))

def rauschen(n, seed):
    """kachelbares weiches Rauschen 0..1 mit n Flecken je Kante"""
    r = np.random.default_rng(seed).random((n, n)).astype(np.float32)
    r = np.tile(r, (3, 3)); r = cv2.resize(r, (G * 3, G * 3), interpolation=cv2.INTER_CUBIC)[G:2 * G, G:2 * G]
    return np.clip(r, 0, 1)

def grund(col, seed, fleck=0.035, korn=0.03):
    """flache Farbe mit weichem Sprühverlauf und Korn"""
    v = 1.0 + (rauschen(5, seed) - .5) * 2 * fleck + (rauschen(17, seed + 1) - .5) * fleck
    b = col[None, None, :] * v[..., None]
    k = np.random.default_rng(seed + 2).random((G, G)).astype(np.float32)
    b *= (1.0 + (k[..., None] - .5) * 2 * korn); b[k > .994] *= 0.72; b[k < .004] *= 1.22
    return b

def linie(b, p0, p1, col, dick):
    """Linie, die über den Rand hinaus auf der anderen Seite weiterläuft"""
    for dx in (-G, 0, G):
        for dy in (-G, 0, G): cv2.line(b, (int(p0[0] + dx), int(p0[1] + dy)), (int(p1[0] + dx), int(p1[1] + dy)), [float(c) for c in col], dick, cv2.LINE_AA)

def dunkel(col, f=0.32): return col * f
def ton(col, r, n=3, hub=0.13): return col * (1.0 + (r.integers(0, n) - (n - 1) / 2) * hub)

def steine(col, seed, reihen, spalten):
    r = np.random.default_rng(seed); b = grund(col, seed); h = G / reihen; w = G / spalten; fuge = dunkel(col, .30); d = max(3, int(G / reihen * .09))
    for j in range(reihen):
        off = (w / 2) if j % 2 else 0
        for i in range(-1, spalten + 1):
            x0, y0 = int(i * w + off), int(j * h); t = ton(col, r)
            for dx in (-G, 0, G):
                cv2.rectangle(b, (x0 + dx, y0), (int(x0 + w) + dx, int(y0 + h)), [float(c) for c in t], -1)
                cv2.line(b, (x0 + d + dx, y0 + d + 2), (int(x0 + w * .55) + dx, y0 + d + 2), [float(c) for c in np.minimum(t * 1.22, 255)], max(2, d // 2), cv2.LINE_AA)   # Glanzstrich oben
    b = b * (1.0 + (rauschen(9, seed + 5)[..., None] - .5) * .10)
    for j in range(reihen):
        off = (w / 2) if j % 2 else 0; linie(b, (0, j * h), (G, j * h), fuge, d)
        for i in range(spalten + 1): linie(b, (i * w + off, j * h), (i * w + off, (j + 1) * h), fuge, d)
    return b

def bretter(col, seed, n, senkrecht=True, maserung=True):
    r = np.random.default_rng(seed); b = grund(col, seed, .05); w = G / n; fuge = dunkel(col, .34); d = max(3, int(w * .035))
    for i in range(n):
        t = ton(col, r, 3, .09); x0, x1 = int(i * w), int((i + 1) * w)
        if senkrecht: b[:, x0:x1] = b[:, x0:x1] / col * t
        else: b[x0:x1, :] = b[x0:x1, :] / col * t
        if maserung:
            for _ in range(3):
                a = x0 + r.integers(d * 2, max(d * 2 + 1, int(w) - d * 2)); s = r.integers(0, G); l = r.integers(G // 6, G // 2)
                p0, p1 = ((a, s), (a + r.integers(-6, 7), s + l)) if senkrecht else ((s, a), (s + l, a + r.integers(-6, 7)))
                linie(b, p0, p1, t * .74, 2)
        for q in (G * .08, G * .92):   # Nägel
            c = (int(x0 + w / 2), int(q)) if senkrecht else (int(q), int(x0 + w / 2)); cv2.circle(b, c, max(3, d), [float(v) for v in fuge], -1, cv2.LINE_AA)
    for i in range(n): linie(b, (i * w, 0), (i * w, G), fuge, d) if senkrecht else linie(b, (0, i * w), (G, i * w), fuge, d)
    return b

def rippen(col, seed, n, senkrecht=True):
    """Wellblech, Rolltor, Container: je Rippe eine helle und eine dunkle Flanke"""
    b = grund(col, seed, .05); w = G / n; t = (np.arange(G) % w) / w
    prof = np.where(t < .12, .58, np.where(t < .30, 1.18, np.where(t > .88, .80, 1.0))).astype(np.float32)
    return b * (prof[None, :, None] if senkrecht else prof[:, None, None])

def platten(col, seed, n, risse=3):
    """Beton, Putz, Asphalt: große Platten mit Fugen und ein paar Rissen"""
    r = np.random.default_rng(seed); b = grund(col, seed, .03); fuge = dunkel(col, .42)
    for i in range(n): linie(b, (i * G / n, 0), (i * G / n, G), fuge, 5); linie(b, (0, i * G / n), (G, i * G / n), fuge, 5)
    for _ in range(risse):
        p = np.array([r.integers(0, G), r.integers(0, G)], np.float32); a = r.random() * 6.28
        for _ in range(r.integers(4, 9)):
            a += (r.random() - .5) * 1.3; q = p + np.array([np.cos(a), np.sin(a)]) * r.integers(25, 70); linie(b, p, q, fuge, 2); p = q
    return b

def fliesen(col, seed, n):
    r = np.random.default_rng(seed); b = grund(col, seed, .03); w = G / n; fuge = np.minimum(col * .45 + 20, 255)
    for j in range(n):
        for i in range(n):
            t = ton(col, r, 3, .07); cv2.rectangle(b, (int(i * w), int(j * w)), (int((i + 1) * w), int((j + 1) * w)), [float(c) for c in t], -1)
            cv2.line(b, (int(i * w + w * .18), int(j * w + w * .20)), (int(i * w + w * .50), int(j * w + w * .20)), [float(c) for c in np.minimum(t * 1.25, 255)], max(2, int(w * .05)), cv2.LINE_AA)
    for i in range(n): linie(b, (i * w, 0), (i * w, G), fuge, max(3, int(w * .07))); linie(b, (0, i * w), (G, i * w), fuge, max(3, int(w * .07)))
    return b

def blech(col, seed, nieten=0):
    """Stahl, Lack, Träger: glatt, weiche Schlieren, wahlweise Nietenreihen"""
    b = grund(col, seed, .06, .02); s = rauschen(3, seed + 9)[:, :1]; b *= (1.0 + (np.tile(s, (1, G))[..., None] - .5) * .10)
    for k in range(nieten):
        y = int((k + .5) * G / nieten)
        for x in range(G // 16, G, G // 8): cv2.circle(b, (x, y), 7, [float(c) for c in dunkel(col, .5)], -1, cv2.LINE_AA); cv2.circle(b, (x - 2, y - 2), 3, [float(c) for c in np.minimum(col * 1.3, 255)], -1, cv2.LINE_AA)
    return b

def rost(col, seed):
    b = grund(col, seed, .08); m = rauschen(7, seed + 3); m2 = rauschen(13, seed + 4)
    b[m > .62] = b[m > .62] * .70; b[(m2 > .70) & (m <= .62)] = np.minimum(b[(m2 > .70) & (m <= .62)] * 1.20, 255)
    k = cv2.Canny(np.uint8((m > .62) * 255), 50, 150) > 0; b[cv2.dilate(np.uint8(k), np.ones((3, 3), np.uint8)) > 0] = dunkel(col, .38)
    return b

def riffel(col, seed, n=10):
    """Riffelblech: versetzte kurze Striche"""
    b = grund(col, seed, .04, .02); w = G / n
    for j in range(n * 2):
        for i in range(n):
            cx = i * w + (w / 2 if j % 2 else 0) + w / 2; cy = j * w / 2 + w / 4; a = .6 if j % 2 else -.6; dx, dy = np.cos(a) * w * .26, np.sin(a) * w * .26
            linie(b, (cx - dx, cy - dy), (cx + dx, cy + dy), dunkel(col, .5), 7); linie(b, (cx - dx, cy - dy - 3), (cx + dx, cy + dy - 3), np.minimum(col * 1.3, 255), 3)
    return b

# Material -> Maler. Zahlen, die None sind, werden aus dem Foto gemessen (Reihen/Bretter/Rippen je Kachel und die Richtung).
MALER = dict(
    brick=('steine', dict(satt=1.5)), cbrick=('steine', dict(satt=1.4)), attic=('bretter', {}), planks=('bretter', {}), plywood=('bretter', dict(maserung=True, fest=2)),
    floor=('platten', dict(n=2, satt=1.2)), cfloor=('platten', dict(n=2, satt=1.2)), concrete=('platten', dict(n=1, satt=1.25)), concwall=('platten', dict(n=2, satt=1.25)),
    plaster=('platten', dict(n=1, risse=2, satt=1.3)), asphalt=('platten', dict(n=1, risse=5, satt=1.2)), roof=('rippen', {}), shutter=('rippen', {}), cont=('rippen', {}),
    tiles=('fliesen', {}), pool=('fliesen', {}), steel=('blech', dict(nieten=0)), girder=('blech', dict(nieten=2)), paint=('blech', {}), wagon=('blech', dict(nieten=3)), rust=('rost', {}), tread=('riffel', {}))

def male(name):
    art, o = MALER[name]; im = cv2.imread(QUELLE % name); col = farbe(im, o.get('satt', 1.45)); seed = sum(map(ord, name))
    nx, sx = raster(im, 1); ny, sy = raster(im, 0)   # nx: Linien, die senkrecht laufen (Wiederholung entlang x)
    if art == 'steine': b = steine(col, seed, max(4, min(ny, 16)), max(2, min(nx if sx > 2.5 else ny // 2, 8))); info = f'{ny} Reihen'
    elif art == 'bretter': s = sx >= sy; n = o.get('fest') or max(2, min(nx if s else ny, 12)); b = bretter(col, seed, n, s, o.get('maserung', True)); info = f'{n} Bretter {"senkrecht" if s else "waagerecht"}'
    elif art == 'rippen': s = sx >= sy; n = max(4, min(nx if s else ny, 40)); b = rippen(col, seed, n, s); info = f'{n} Rippen {"senkrecht" if s else "waagerecht"}'
    elif art == 'fliesen': n = max(2, min(max(nx, ny), 16)); b = fliesen(col, seed, n); info = f'{n} Fliesen'
    elif art == 'platten': b = platten(col, seed, o.get('n', 2), o.get('risse', 3)); info = 'Platten'
    elif art == 'blech': b = blech(col, seed, o.get('nieten', 0)); info = 'Blech'
    elif art == 'rost': b = rost(col, seed); info = 'Rost'
    else: b = riffel(col, seed); info = 'Riffel'
    b = np.uint8(np.clip(b, 0, 255)); cv2.imwrite(ZIEL % name, b); print(f'{name:9s} {art:8s} {info}  Farbe {col.astype(int)[::-1]}')
    return np.concatenate([cv2.resize(im, (256, 256), interpolation=cv2.INTER_AREA), cv2.resize(b, (256, 256), interpolation=cv2.INTER_AREA)], 0)

if __name__ == '__main__':
    namen = sys.argv[1:] or list(MALER); os.makedirs('assets/toon', exist_ok=True); bl = [male(n) for n in namen if os.path.exists(QUELLE % n)]
    while len(bl) % 8: bl.append(np.zeros_like(bl[0]))
    cv2.imwrite('/tmp/fig/toon.jpg', np.concatenate([np.concatenate(bl[i:i + 8], 1) for i in range(0, len(bl), 8)], 0), [cv2.IMWRITE_JPEG_QUALITY, 86])
