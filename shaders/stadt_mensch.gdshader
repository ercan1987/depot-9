shader_type spatial;
// Passanten: gehen, laufen, stehen, sitzen, winken im Eckpunkt-Shader. UV.x*16 = Körperteil, INSTANCE_CUSTOM = (Phase, Tempo 0..1, Zufall, Pose/10), COLOR der Instanz = Oberteilfarbe (a < .5: aus Zufall)
render_mode unshaded, cull_back, shadows_disabled;
#include "stadt.gdshaderinc"
varying vec3 w; varying vec3 nn; varying flat vec4 cd; varying vec4 vc; varying flat vec4 ic;
mat3 rx(float a) { float c = cos(a), s = sin(a); return mat3(vec3(1.0, 0.0, 0.0), vec3(0.0, c, s), vec3(0.0, -s, c)); }
mat3 rz(float a) { float c = cos(a), s = sin(a); return mat3(vec3(c, s, 0.0), vec3(-s, c, 0.0), vec3(0.0, 0.0, 1.0)); }
void dreh(inout vec3 p, inout vec3 n, vec3 o, mat3 m) { p = m * (p - o) + o; n = m * n; }
void vertex() {
	cd = INSTANCE_CUSTOM; vc = COLOR; ic = vec4(cd.b); int t = int(UV.x * 16.0 + 0.5); vec3 p = VERTEX, n = NORMAL; float ph = cd.r * 6.2831853, g = clamp(cd.g * 2.4, 0.0, 1.0), l = clamp(cd.g * 1.6 - 0.6, 0.0, 1.0); int pose = int(cd.a * 10.0 + 0.5); float tm = TIME + cd.b * 40.0;
	float s = (t == 1 || t == 3 || t == 5 || t == 7) ? 1.0 : -1.0; float sw = sin(ph) * s; bool bein = t >= 5; bool arm = t >= 1 && t <= 4; float seite = (t == 1 || t == 3) ? -1.0 : 1.0;
	float hb = sw * mix(0.42, 0.72, l) * g, kn = -max(0.0, cos(ph) * -s + 0.15) * mix(0.75, 1.5, l) * g, ar = -sw * mix(0.42, 0.85, l) * g, el = 0.18 + 0.25 * g * (0.5 - 0.5 * sw) + 1.1 * l, ab = 0.06; float hoch = -0.025 * abs(sin(ph)) * g; float neig = 0.03 * g + 0.16 * l;
	if (pose == 1) { hb = 1.45; kn = -1.45; ar = 0.55; el = 0.55; hoch = -0.44; neig = -0.05; }              // sitzen
	if (pose == 2 && arm && seite > 0.0) { ar = 0.3; ab = 2.2 + sin(tm * 8.0) * 0.25; el = 0.35; }        // winken
	if (pose == 3 && arm) { ar = 0.55 + 0.25 * sin(tm * 2.3 + seite * 1.3); el = 1.1 + 0.35 * sin(tm * 3.1 + seite); }   // reden
	if (pose == 4 && arm && seite > 0.0) { ar = 0.75; el = 1.9; ab = -0.10; }                                 // Handy
	if (pose == 5) { hb = 0.25 * sin(tm * 6.0) * s; ab = 0.9 + 0.9 * sin(tm * 6.0 + s); hoch = -0.06 * abs(sin(tm * 6.0)); el = 0.8; }   // tanzen, jubeln
	if (pose == 6 && arm) { ar = 0.35 + 0.02 * sin(tm); el = 1.55; ab = -0.28; }                             // Arme verschränkt
	if (bein) { vec3 h = vec3(-s * 0.095, 0.90, 0.0); if (t >= 7) dreh(p, n, vec3(-s * 0.095, 0.51, -0.005), rx(kn)); dreh(p, n, h, rx(hb)); }
	else { if (arm) { vec3 p0 = p; float fest = ab < 1.0 ? smoothstep(1.43, 1.33, p.y) : 1.0; vec3 sch = vec3(seite * 0.235, 1.39, 0.004); if (t >= 3) dreh(p, n, vec3(seite * 0.258, 1.14, 0.004), rx(el)); dreh(p, n, sch, rx(ar)); dreh(p, n, sch, rz(seite * ab)); p = mix(p0, p, fest); }
		if (t == 0 && p.y > 1.46 && pose != 1) { float bl = sin(tm * 0.5) * 0.35 * (1.0 - g); float c = cos(bl), si = sin(bl); p.xz = mat2(vec2(c, si), vec2(-si, c)) * p.xz; n.xz = mat2(vec2(c, si), vec2(-si, c)) * n.xz; }
		dreh(p, n, vec3(0.0, 0.92, 0.0), rx(-neig)); p.x += sin(tm * 0.9) * 0.008 * (1.0 - g) * p.y; }
	p.y += hoch; float gr = 0.93 + 0.13 * fract(cd.b * 7.13); p *= gr; VERTEX = p; NORMAL = n; w = (MODEL_MATRIX * vec4(p, 1.0)).xyz; nn = (MODEL_MATRIX * vec4(n, 0.0)).xyz;
}
vec3 hsv(float h, float s, float v) { vec3 k = abs(fract(vec3(h) + vec3(1.0, 2.0 / 3.0, 1.0 / 3.0)) * 6.0 - 3.0); return v * mix(vec3(1.0), clamp(k - 1.0, 0.0, 1.0), s); }
void fragment() {
	float r = cd.b; float k = vc.a; vec3 a = vc.rgb; float r1 = fract(r * 13.17), r2 = fract(r * 29.31), r3 = fract(r * 57.7), r4 = fract(r * 91.3);
	if (k < 0.15) a = mix(vec3(0.66, 0.40, 0.27), vec3(0.115, 0.054, 0.032), pow(r1, 1.5)); else if (k < 0.25) a = r3 < 0.35 ? vec3(0.05 + 0.55 * r2) : hsv(r2, 0.70, 0.24 + 0.36 * r4); else if (k < 0.35) a = r4 < 0.5 ? vec3(0.030, 0.050, 0.105) * (0.6 + r3) : (r4 < 0.8 ? vec3(0.035) : vec3(0.21, 0.15, 0.09)); else if (k < 0.45) a = r3 < 0.55 ? vec3(0.018, 0.012, 0.009) : (r3 < 0.8 ? vec3(0.075, 0.035, 0.015) : (r3 < 0.93 ? vec3(0.34, 0.22, 0.09) : vec3(0.35))); else if (k > 0.55) a = hsv(fract(r2 + 0.45), 0.75, 0.30);
	vec3 n = normalize(nn), v = normalize(CAMERA_POSITION_WORLD - w); float un = w.y < -2.75 ? 0.0 : 1.0; float son = un * st_sonne(w + n * 0.3); float nl = dot(n, sun_dir); vec3 c = a * (st_ambiente(w, n) * mix(0.65, 1.0, smoothstep(0.0, 0.8, w.y)) + sun_col * son * max(nl * 0.92 + 0.08, 0.0)); c += a * st_horiz * pow(1.0 - max(dot(n, v), 0.0), 3.0) * 0.5 * un; ALBEDO = un > 0.5 ? st_dunst(c, w, CAMERA_POSITION_WORLD) : c;
}
