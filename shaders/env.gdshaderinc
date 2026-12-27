// Gemeinsame Umgebung: Spiegelungs-Panoramen aus dem Path-Tracer (Halle / Hof) mit Raumkorrektur
global uniform vec3 sun_dir;
global uniform vec3 sun_col;
global uniform sampler2D pano_hall : filter_linear_mipmap, repeat_enable;
global uniform sampler2D pano_yard : filter_linear_mipmap, repeat_enable;
global uniform sampler2D pano_cellar : filter_linear_mipmap, repeat_enable;
global uniform sampler2D pano_roof : filter_linear_mipmap, repeat_enable;
const float light_range = 0.8;
global uniform float world;   // 0 = Lokhalle, 1 = Freizeitpark, 2 = Einkaufszentrum, 3 = Hafen, 4 = Flughafen, 5 = Filmstudio, 6 = Skigebiet, 7 = Raumstation, 8 = Spukschloss, 9 = Kinderzimmer
global uniform float nacht;   // Kinderzimmer: Licht aus
global uniform vec4 ringw;    // Wohnring: x = Stelle unten, y = Bodenhöhe, z = Radius, w = an
// Biegt den flach gebauten Ring zum Rad: Strecke in x wird zum Winkel, Höhe zum Abstand von der Achse
vec3 ring_v(vec3 v, mat4 m) {
	if (ringw.w < 0.5) return v;
	vec3 w = (m * vec4(v, 1.0)).xyz; if (w.y > -25.0) return v;
	float a = (w.x - ringw.x) / ringw.z, r = ringw.z - (w.y - ringw.y); return (inverse(m) * vec4(ringw.x + sin(a) * r, ringw.y + ringw.z - cos(a) * r, w.z, 1.0)).xyz;
}
// Blickrichtung zur Kamera im flachen Bau des Rings, sonst wie üblich
vec3 blick_v(vec3 c, vec3 p) {
	if (ringw.w < 0.5 || p.y > -25.0) return normalize(c - p);
	float a = (p.x - ringw.x) / ringw.z, r = ringw.z - (p.y - ringw.y); vec3 d = c - vec3(ringw.x + sin(a) * r, ringw.y + ringw.z - cos(a) * r, p.z);
	return normalize(vec3(d.x * cos(a) + d.y * sin(a), -d.x * sin(a) + d.y * cos(a), d.z));
}
bool in_ringw(vec3 p) { return p.y < -25.0; }
bool in_kuppel(vec3 p) { return p.y > 14.8 && p.y < 27.4 && length(p.xz - vec2(0.0, 37.4)) < 16.6; }
bool in_maschine(vec3 p) { return p.y < -0.45 && p.y > -25.0 && p.x > -18.2 && p.x < 54.2 && p.z > -54.2 && p.z < -17.8; }
// 0 = draußen, 1 = Reaktorhalle, 2 = Fracht, 3 = Hangar, 4 = Labor, 5 = Promenade
int modul(vec3 p) { if (abs(p.x) < 20.3 && abs(p.z) < 20.3) return p.y < 25.4 ? 1 : 0; if (p.y > 14.9) return 0; if (p.x < 0.0 && p.x > -58.2 && abs(p.z) < 16.3) return 2; if (p.x > 0.0 && p.x < 52.3 && abs(p.z) < 16.3) return 3; if (abs(p.x) < 18.3) { if (p.z < 0.0 && p.z > -55.8) return 4; if (p.z > 0.0 && p.z < 55.8) return 5; } return 0; }
// Filmstudio: Mondhalle, Monsterhalle, Saloon und Scheune
bool in_mond(vec3 p) { return p.x > -56.1 && p.x < -13.9 && p.z > -50.1 && p.z < -17.9 && p.y > -3.2 && p.y < 15.75; }
bool in_monster(vec3 p) { return p.x > -2.1 && p.x < 42.1 && p.z > -50.1 && p.z < -17.9 && p.y > -0.35 && p.y < 15.75; }
bool in_haus(vec3 p) { return p.x > -42.0 && p.x < -32.0 && p.z > -7.0 && p.z < 2.0 && p.y < 6.4 || p.x > -45.0 && p.x < -32.0 && p.z > 18.0 && p.z < 28.0 && p.y < 10.9 - abs(p.x + 38.5) * 0.49; }
// Skigebiet: Eishöhle unter dem See, Eistunnel vom Gletscher, Stollen zum Dorfplatz
float tunnel_y(float z) { return z < -83.0 ? mix(33.0, 19.6, clamp((z + 111.0) / 28.0, 0.0, 1.0)) : (z < -57.0 ? mix(19.6, 11.8, (z + 83.0) / 26.0) : (z < -29.0 ? mix(11.8, 2.4, (z + 57.0) / 28.0) : mix(2.4, -7.2, clamp((z + 29.0) / 23.0, 0.0, 1.0)))); }
bool in_eis(vec3 p) { return p.y < -1.2 && p.x > -60.6 && p.x < -5.9 && p.z > -10.2 && p.z < 52.4 || p.y < -0.4 && p.x > -6.1 && p.x < 6.1 && p.z > 42.9 && p.z < 48.1 || p.z > -111.0 && p.z < -5.5 && abs(p.x + 14.0) < 11.6 && p.y < tunnel_y(p.z) + 2.95; }
float roof_y(float z) { return 13.08 - 5.0 * abs(z) / 19.0; }
// Kinderzimmer: Mausgang unter den Dielen samt Gang in der Wand, Krakelland darunter; 1 Puppenhaus, 2 Kleiderschrank, 3 unterm Bett
bool in_maus(vec3 p) { return p.y > -30.0 && (p.y < -2.7 || (p.z > 54.3 && p.x > 17.4 && p.x < 52.6 && p.y < 5.0)); }
bool in_krakel(vec3 p) { return p.y < -30.0; }
int nische(vec3 p) { if (p.x > -22.5 && p.x < 14.5 && p.z > -42.5 && p.z < -28.0 && p.y < 13.8) return 1; if (p.x > 24.6 && p.x < 44.8 && p.z > 26.4 && p.y < 34.8) return 2; return p.x < -36.4 && p.z < 14.0 && p.z > -49.0 && p.y < 7.0 ? 3 : 0; }
// Spukschloss: 1 Rittersaal, 2 Bibliothek, 3 Ahnengalerie, 4 Hexenküche, 5 Dachstuhl, 6 Uhrturm; Gruft und Spiegelsaal getrennt
bool in_gruft(vec3 p) { return p.y < -3.2 && p.y > -25.0 && p.x > -54.4 && p.x < 26.4 && p.z > -44.4 && p.z < 12.4; }
int saal(vec3 p) {
	if (p.y < -3.3 || p.y > 33.5) return 0;
	if (p.y < 14.95) { if (abs(p.x) > 24.4 || p.z < -34.4 || p.z > 10.4) return 0; if (p.x < -7.85) return 2; if (p.z > -18.25) return 1; return p.y < 6.8 ? 3 : 4; }
	if (p.x > 11.9 && p.x < 24.1 && p.z > -34.1 && p.z < -21.9) return 6;
	return p.x > -24.2 && p.x < -7.8 && p.z > -34.2 && p.z < 3.7 && p.y < 21.4 - 0.72 * abs(p.x + 16.0) ? 5 : 0;
}
bool in_cellar(vec3 p) { if (world > 8.5) return in_maus(p); if (world > 7.5) return in_gruft(p); if (world > 6.5) return in_maschine(p); if (world > 5.5) return in_eis(p); if (world > 4.5) return p.y < -0.35 && p.x > -10.2 && p.x < 46.2 && p.z > -46.2 && p.z < -5.8; if (world > 3.5) return p.y < -0.35 && p.x > -50.2 && p.x < 8.2 && p.z > -40.2 && p.z < -5.8; if (world > 2.5) return p.y < -2.9 && p.z < -16.9; if (world > 1.5) return p.y < -1.2 && p.x < 46.3; if (world > 0.5) return p.y < -1.56 && !(p.x > 18.0 && p.x < 42.0 && p.z > -13.0 && p.z < 3.0); return p.y < -1.3 && p.x < 38.5; }
bool in_spook(vec3 p) { return p.x > -47.9 && p.x < -28.1 && p.z > -7.9 && p.z < 13.9 && p.y < 10.6; }   // Geisterbahn innen
// 1 = unter freiem Himmel (Hof, Dach), 0 = in Halle oder Keller
bool in_hold(vec3 p) { return p.x > -46.05 && p.x < -26.95 && p.z > 20.25 && p.z < 37.7 && p.y < 4.9 && p.y > -0.3; }   // Frachtraum im Schiff
// Flughafen: Terminal, Jumbokabine, Hangar
bool in_term(vec3 p) { return p.x > -56.1 && p.x < 6.1 && p.z > -50.1 && p.z < -19.8 && p.y > -0.4 && p.y < 15.75; }
bool in_cabin(vec3 p) { return p.x > -34.0 && p.x < 14.6 && p.y > 4.3 && length(p.yz - vec2(5.7, 16.0)) < 3.1; }
bool in_hangar(vec3 p) { return p.x > 28.1 && p.x < 59.9 && p.z > -49.7 && p.z < -18.3 && p.y < 15.8 - (21.8 - sqrt(max(475.2 - (p.x - 44.0) * (p.x - 44.0), 0.0))); }
float outside(vec3 p) { if (world > 9.5) return 1.0; if (world > 8.5) return 0.0; if (world > 7.5) return p.y < -25.0 || in_gruft(p) || saal(p) > 0 ? 0.0 : 1.0; if (world > 6.5) return in_ringw(p) || in_maschine(p) || modul(p) > 0 ? 0.0 : (in_kuppel(p) ? 0.75 : 1.0); if (world > 5.5) return in_eis(p) ? 0.0 : 1.0; if (world > 4.5) return in_cellar(p) || in_mond(p) || in_monster(p) ? 0.0 : (in_haus(p) ? 0.45 : 1.0); if (world > 3.5) return in_cellar(p) || in_term(p) || in_cabin(p) ? 0.0 : (in_hangar(p) ? 0.5 : 1.0); if (world > 2.5) return in_cellar(p) || in_hold(p) ? 0.0 : 1.0; if (world > 1.5) return 0.0; if (in_cellar(p)) return 0.0; if (world > 0.5) return in_spook(p) ? 0.0 : 1.0; if (p.x < 32.7 && abs(p.z) < 20.5) return max(step(roof_y(p.z), p.y), smoothstep(31.8, 33.5, p.x)); return p.x < 32.0 ? 1.0 : smoothstep(31.8, 33.5, p.x); }
// Streulicht aufhellen: dunkle Ecken stärker als helle (Halle), im Hof linear
vec3 bounce(vec3 l, vec3 p) { if (world > 8.5 && p.y > -30.0) l += vec3(0.0125, 0.0118, 0.0105); float y = max(dot(l, vec3(0.3, 0.5, 0.2)), 1e-4); float k = mix(2.55 * pow(y, -0.30), world > 7.5 ? 3.2 : world > 6.5 ? 3.0 : world > 5.5 ? 2.3 : world > 4.5 ? 3.6 : world > 3.5 ? 2.9 : (world > 2.5 ? 4.9 : 3.0), outside(p)); if (world > 1.5 && world < 2.5) l = mix(l, vec3(y), 0.20); if (world > 8.5) { l = mix(vec3(y), l, smoothstep(0.0, 0.10, y)); float n = p.y < -2.7 ? 0.0 : nacht; l = mix(l * (in_krakel(p) ? 0.42 : 0.86 + 1.5 * exp(-y * 7.0)), vec3(y) * vec3(0.22, 0.29, 0.56), n * 0.94); } return l * k; }
global uniform vec3 st_horiz;
global uniform vec3 st_zenit;
vec2 dir_uv(vec3 d) { return vec2(atan(d.z, d.x) / 6.2831853 + 0.5, acos(clamp(d.y, -1.0, 1.0)) / 3.14159265); }
vec3 box_fix(vec3 p, vec3 r, vec3 lo, vec3 hi, vec3 c) {
	vec3 ir = 1.0 / (abs(r) + 1e-4) * sign(r + 1e-6);
	vec3 a = (hi - p) * ir, b = (lo - p) * ir; vec3 m = max(a, b); float d = min(min(m.x, m.y), m.z);
	return p + r * max(d, 0.0) - c;
}
vec3 env_sample(vec3 p, vec3 r, float rough) { if (world > 9.5) { if (p.y < -2.75) return vec3(0.30, 0.31, 0.28); float hh = r.y; vec3 c = mix(st_horiz * 0.35, mix(st_horiz, st_zenit, sqrt(clamp(hh, 0.0, 1.0))), smoothstep(-0.05, 0.30 + 0.3 * rough, hh)); return c * mix(1.0, 0.7, rough); }
	float lod = sqrt(rough) * 6.0; vec3 e;
	if (world > 8.5) {   // Kinderzimmer: Krakelland, Mausgang, sonst das Zimmer
		if (in_krakel(p)) { vec3 d = normalize(box_fix(p, r, vec3(-26.0, -60.0, -18.0), vec3(26.0, -40.0, 18.0), vec3(0.0, -56.0, 0.0))); e = textureLod(pano_roof, dir_uv(d), lod).rgb; return e * e * 4.0; }
		if (in_maus(p)) { vec3 d = normalize(box_fix(p, r, vec3(-6.0, -12.0, 14.0), vec3(60.0, -2.8, 53.0), vec3(24.0, -8.6, 36.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		vec3 d = normalize(box_fix(p, r, vec3(-64.0, 0.0, -54.0), vec3(64.0, 52.0, 54.0), vec3(6.0, 12.0, 18.0))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; int k = nische(p); e = e * e * 4.0 * (k > 0 ? 0.45 : 1.0); return mix(e, vec3(dot(e, vec3(0.3, 0.5, 0.2))) * vec3(0.12, 0.17, 0.36), nacht);
	}
	if (world > 7.5) {   // Spukschloss: Spiegelsaal, Gruft, Säle, sonst der Burghof bei Nacht
		if (p.y < -25.0) { vec3 d = normalize(box_fix(p, r, vec3(-18.0, -40.0, -11.0), vec3(18.0, -26.0, 11.0), vec3(0.0, -33.6, 0.0))); e = textureLod(pano_roof, dir_uv(d), lod).rgb; return e * e * 4.0; }
		if (in_gruft(p)) { vec3 d = normalize(box_fix(p, r, vec3(-54.0, -11.0, -44.0), vec3(26.0, -3.9, 12.0), vec3(-12.0, -8.4, -14.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		int k = saal(p); if (k > 0) { vec3 lo = k == 1 ? vec3(-7.6, 0.0, -18.0) : (k == 2 ? vec3(-24.0, 0.0, -34.0) : (k == 3 ? vec3(-7.6, 0.0, -34.0) : (k == 4 ? vec3(-7.6, 7.0, -34.0) : (k == 5 ? vec3(-24.0, 15.0, -34.0) : vec3(12.0, p.y < 23.6 ? 15.0 : 24.0, -34.0))))); vec3 hi = k == 1 ? vec3(24.0, 14.0, 10.0) : (k == 2 ? vec3(-8.0, 14.0, 10.0) : (k == 3 ? vec3(24.0, 6.65, -18.4) : (k == 4 ? vec3(24.0, 14.0, -18.4) : (k == 5 ? vec3(-8.0, 20.0, 3.6) : vec3(24.0, p.y < 23.6 ? 23.6 : 33.3, -22.0))))); vec3 d = normalize(box_fix(p, r, lo, hi, (lo + hi) * 0.5 - vec3(0.0, 2.0, 0.0))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 4.0; }
		e = textureLod(pano_yard, dir_uv(r), lod).rgb; return e * e * 4.0;
	}
	if (world > 6.5) {   // Raumstation: Ring, Maschinendeck, Module als Räume, sonst das All
		if (in_ringw(p)) { vec3 d = normalize(box_fix(vec3(0.0, p.y, p.z), r, vec3(-16.0, -40.0, -9.0), vec3(16.0, -31.4, 9.0), vec3(0.0, -38.2, 0.0))); e = textureLod(pano_roof, dir_uv(d), lod).rgb; return e * e * 4.0; }
		if (in_maschine(p)) { vec3 d = normalize(box_fix(p, r, vec3(-18.0, -8.0, -54.0), vec3(54.0, -0.5, -18.0), vec3(16.0, -6.0, -29.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		int k = modul(p); if (k > 0) { vec3 lo = k == 1 ? vec3(-20.0, 0.0, -20.0) : (k == 2 ? vec3(-58.0, 0.0, -16.0) : (k == 3 ? vec3(20.6, 0.0, -16.0) : (k == 4 ? vec3(-18.0, 0.0, -54.0) : vec3(-18.0, 0.0, 20.6)))); vec3 hi = k == 1 ? vec3(20.0, 25.2, 20.0) : (k == 2 ? vec3(-20.6, 14.0, 16.0) : (k == 3 ? vec3(52.0, 14.0, 16.0) : (k == 4 ? vec3(18.0, 14.0, -20.6) : vec3(18.0, 14.0, 54.0)))); vec3 q = k == 1 ? vec3(-15.0, 3.0, 13.0) : (lo + hi) * 0.5 - vec3(0.0, 4.0, 0.0); vec3 d = normalize(box_fix(p, r, lo, hi, q)); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 4.0; }
		e = textureLod(pano_yard, dir_uv(r), lod).rgb; return e * e * 4.0;
	}
	if (world > 5.5) {   // Skigebiet: Höhle, sonst je Höhe Tal, Alm oder Gipfel
		if (in_eis(p)) { vec3 d = p.z < -8.0 ? r : normalize(box_fix(p, r, vec3(-60.0, -10.0, -6.0), vec3(-6.0, -1.7, 52.0), vec3(-30.0, -6.4, 26.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		if (p.y < 25.0) e = mix(textureLod(pano_yard, dir_uv(r), lod).rgb, textureLod(pano_hall, dir_uv(r), lod).rgb, smoothstep(5.0, 20.0, p.y)); else e = mix(textureLod(pano_hall, dir_uv(r), lod).rgb, textureLod(pano_roof, dir_uv(r), lod).rgb, smoothstep(28.0, 46.0, p.y));
		return e * e * 4.0;
	}
	if (world > 4.5) {   // Filmstudio: Fundus, zwei Hallen, sonst Abendhimmel
		if (in_cellar(p)) { vec3 d = normalize(box_fix(p, r, vec3(-10.0, -8.0, -46.0), vec3(46.0, -0.6, -6.0), vec3(14.0, -6.0, -26.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		if (in_mond(p)) { vec3 d = normalize(box_fix(p, r, vec3(-56.0, -3.0, -50.0), vec3(-14.0, 15.4, -18.0), vec3(-30.0, 3.0, -27.0))); e = textureLod(pano_roof, dir_uv(d), lod).rgb; return e * e * 4.0; }
		if (in_monster(p)) { vec3 d = normalize(box_fix(p, r, vec3(-2.0, 0.0, -50.0), vec3(42.0, 15.4, -18.0), vec3(22.0, 3.0, -28.0))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 4.0; }
		e = textureLod(pano_yard, dir_uv(r), lod).rgb; return e * e * 8.0 * (in_haus(p) ? 0.4 : 1.0);
	}
	if (world > 3.5) {   // Flughafen: Keller, Terminal, Kabine, sonst freier Himmel
		if (in_cellar(p)) { vec3 d = normalize(box_fix(p, r, vec3(-50.0, -8.0, -40.0), vec3(8.0, -0.5, -6.0), vec3(-20.0, -6.0, -24.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		if (in_term(p) || in_cabin(p)) { vec3 d = in_cabin(p) ? r : normalize(box_fix(p, r, vec3(-56.0, 0.0, -50.0), vec3(6.0, 15.4, -20.0), vec3(-34.0, 3.4, -28.0))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 4.0 * (in_cabin(p) ? 0.5 : 1.0); }
		e = mix(textureLod(pano_yard, dir_uv(r), lod).rgb, textureLod(pano_roof, dir_uv(r), lod).rgb, smoothstep(4.0, 14.0, p.y)); return e * e * 8.0 * (in_hangar(p) ? 0.35 : 1.0);
	}
	if (world > 2.5) {   // Hafen: freier Himmel, Pumpentunnel, Frachtraum
		if (in_cellar(p)) { vec3 d = normalize(box_fix(p, r, vec3(-22.0, -8.0, -50.0), vec3(2.0, -3.0, -17.0), vec3(-10.0, -6.0, -40.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		if (in_hold(p)) { vec3 d = normalize(box_fix(p, r, vec3(-46.0, 0.0, 20.3), vec3(-27.0, 4.85, 37.6), vec3(-36.0, 1.9, 29.0))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 2.0; }
		e = mix(textureLod(pano_yard, dir_uv(r), lod).rgb, textureLod(pano_roof, dir_uv(r), lod).rgb, smoothstep(3.0, 11.0, p.y)); return e * e * 8.0;
	}
	if (world > 1.5) {   // Mall: je Geschoss ein Raum
		if (p.x > 46.3 || p.y > 29.6) { e = textureLod(pano_yard, dir_uv(r), lod).rgb; return e * e * 4.0; }
		if (p.y < -1.2) { vec3 d = normalize(box_fix(p, r, vec3(-48.0, -7.5, -28.0), vec3(46.0, -0.9, 28.0), vec3(4.0, -5.5, 8.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		float f = p.y < 7.1 ? 0.0 : (p.y < 14.6 ? 7.5 : (p.y < 22.1 ? 15.0 : 22.5));
		vec3 lo = vec3(-48.0, f, -28.0), hi = vec3(46.0, f + 6.55, 28.0);
		if (f < 8.0) { vec3 d = normalize(box_fix(p, r, lo, hi, vec3(-8.0, f + 1.9, 10.5))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 4.0; }
		vec3 d = normalize(box_fix(p, r, lo, hi, vec3(18.0, f + 2.2, -13.0))); e = textureLod(pano_roof, dir_uv(d), lod).rgb; return e * e * 4.0;
	}
	if (world > 0.5) {
		if (in_cellar(p)) { vec3 d = normalize(box_fix(p, r, vec3(-10.0, -8.0, -3.0), vec3(14.0, -1.7, 19.0), vec3(2.0, -5.6, 8.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
		if (in_spook(p)) { vec3 d = normalize(box_fix(p, r, vec3(-48.0, 0.0, -8.0), vec3(-28.0, 10.4, 14.0), vec3(-34.0, 2.4, 2.0))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 2.0; }
		e = mix(textureLod(pano_yard, dir_uv(r), lod).rgb, textureLod(pano_roof, dir_uv(r), lod).rgb, smoothstep(5.0, 13.0, p.y)); return e * e * 8.0;
	}
	if (in_cellar(p)) { vec3 d = normalize(box_fix(p, r, vec3(-31.0, -8.0, -18.5), vec3(31.0, -1.5, 18.5), vec3(-4.0, -5.4, 0.0))); e = textureLod(pano_cellar, dir_uv(d), lod).rgb; return e * e * 2.0; }
	if (p.x < 32.3 && p.y > roof_y(p.z) || abs(p.z) > 22.4) { e = textureLod(pano_roof, dir_uv(r), lod).rgb; return e * e * 8.0; }
	if (p.x < 32.3) { vec3 d = normalize(box_fix(p, r, vec3(-32.0, 0.0, -19.0), vec3(32.0, 11.0, 19.0), vec3(0.0, 3.0, 5.6))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 4.0; }
	e = textureLod(pano_yard, dir_uv(r), lod).rgb; return e * e * 8.0;
}
// Schatten des Skaters: eigene kleine Tiefenkarte entlang der Sonne statt Echtzeitlicht (spart den zweiten Zeichendurchgang)
global uniform sampler2D sh_map : filter_nearest, repeat_disable, hint_default_white;
global uniform vec3 sh_c; global uniform vec3 sh_x; global uniform vec3 sh_y;
global uniform float gate_glow;
const float SH_SIZE = 5.0; const float SH_DEEP = 5.0;
float skater_shadow(vec3 p, float bias) {
	vec3 d = p - sh_c; float z = 0.5 - dot(d, sun_dir) / SH_DEEP; vec2 q = vec2(dot(d, sh_x), -dot(d, sh_y)) / SH_SIZE;
	if (abs(q.x) > 0.49 || abs(q.y) > 0.49 || z < 0.0) return 1.0;
	float rad = 0.0022 + clamp(z - 0.5, 0.0, 1.5) * 0.013; float s = 0.0; z -= bias / SH_DEEP;
	for (int i = 0; i < 12; i++) { float a = float(i) * 2.39996; vec2 o = vec2(cos(a), sin(a)) * sqrt((float(i) + 0.5) / 12.0) * rad; float t = textureLod(sh_map, q + 0.5 + o, 0.0).r; s += t > 0.99 || t > z ? 1.0 : 0.0; }
	return s / 12.0;
}
vec3 gate_light(vec3 p, vec3 n) { if (gate_glow <= 0.0) return vec3(0.0); vec3 d = vec3(31.0, 2.6, 0.0) - p; float r = length(d); float f = clamp(1.0 - pow(r / 13.0, 4.0), 0.0, 1.0); return vec3(0.85, 0.93, 1.0) * gate_glow * f * f / max(r, 0.5) * clamp(dot(n, d / r), 0.0, 1.0); }

// Cartoon-Look (Optionen: Look): gemalte Texturen (assets/toon, tools/toon/malen.py) und Licht in Stufen statt Verlauf.
// toon() stuft die Helligkeit der fertig beleuchteten Farbe in Schritten von 0,7 Blenden und hebt die Sättigung.
global uniform float cartoon;
vec3 toon(vec3 c) {
	if (cartoon < 0.5) return c;
	float l = max(dot(c, vec3(0.30, 0.59, 0.11)), 1e-4); float e = log2(l) / 0.7; float l2 = exp2((floor(e) + smoothstep(0.40, 0.60, fract(e))) * 0.7 + 0.22);
	return max(mix(vec3(l), c, 1.25), vec3(0.0)) * (l2 / l);
}
