shader_type spatial;
render_mode unshaded, cull_back, shadows_disabled;
#include "stadt.gdshaderinc"
uniform sampler2DArray lagen_a : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2DArray lagen_n : filter_linear_mipmap, repeat_enable;
uniform float zellen[64];
varying vec3 w; varying float lay; varying flat vec3 nn;
void vertex() { w = VERTEX; lay = COLOR.r * 255.0; nn = NORMAL; }
float hash(vec3 p) { p = fract(p * 0.1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
void fragment() {
	float L = floor(lay + 0.5); vec4 a = texture(lagen_a, vec3(UV, L)); vec4 q = texture(lagen_n, vec3(UV, L)); vec3 n = nn; vec3 v = normalize(CAMERA_POSITION_WORLD - w); float dist = length(CAMERA_POSITION_WORLD - w);
	vec3 t = abs(n.y) > 0.7 ? vec3(1.0, 0.0, 0.0) : normalize(vec3(n.z, 0.0, -n.x)); vec3 b = abs(n.y) > 0.7 ? vec3(0.0, 0.0, -1.0) : vec3(0.0, 1.0, 0.0);
	float glas = a.a; vec2 m = (q.rg * 2.0 - 1.0) * exp(-dist * 0.012); vec3 N = normalize(n + t * m.x + b * m.y); float rauh = q.b;
	vec3 alb = a.rgb * mix(0.82, 1.14, fract(COLOR.b * 7.31)); float unten = n.y > 0.7 ? 1.0 : mix(0.62, 1.0, smoothstep(0.0, 2.2, w.y));
	bool ub = COLOR.a > 0.3 && COLOR.a < 0.7; float son = ub ? 0.0 : st_sonne(w + n * 0.7) * max(dot(N, sun_dir), 0.0); vec3 amb = ub ? st_unten(w, N) : st_ambiente(w, N) * unten; vec3 R = reflect(-v, N); vec3 env = ub ? vec3(0.32, 0.33, 0.30) * (0.4 + 0.6 * smoothstep(0.75, 1.0, abs(sin(R.x * 5.0 + R.z * 3.0)))) : st_himmelfarbe(R) * mix(0.35, 1.0, st_offen(w + n * 1.4)); float nv = clamp(dot(N, v), 0.0, 1.0); float fr = pow(1.0 - nv, 5.0);
	vec3 c = alb * (amb + sun_col * son) * COLOR.g; vec3 h = normalize(v + sun_dir); float e2 = mix(400.0, 12.0, sqrt(rauh)); c += sun_col * son * pow(max(dot(N, h), 0.0), e2) * mix(0.9, 0.05, sqrt(rauh)); c += env * mix(0.04, 0.0, rauh) + env * fr * 0.35 * (1.0 - rauh);
	if (glas > 0.02) {   // Fenster: Spiegelung am Tag, einzelne Zimmer hell bei Nacht
		float z = zellen[int(L)]; vec2 zell = floor(UV * vec2(z, 2.0)); float r = hash(vec3(zell + 17.0, floor(COLOR.b * 255.0 + 0.5))); vec3 g = alb * 0.7 * (amb + 0.03) + env * (0.10 + 0.75 * fr); float an = step(1.0 - (COLOR.a > 0.8 ? 0.80 : 0.42), r); vec3 warm = mix(vec3(1.0, 0.62, 0.26), vec3(0.85, 0.92, 1.0), step(0.82, fract(r * 13.7))); vec2 f = fract(UV * vec2(z, 2.0));
		g += warm * an * nacht * (COLOR.a > 0.8 ? 0.85 : 0.60) * (0.45 + 0.75 * f.y) * mix(0.55, 1.2, fract(r * 5.1)) * (0.45 + a.rgb * 1.2); c = mix(c, g, glas);
	}
	c += a.rgb * q.a * mix(0.6, 2.2, nacht); if (COLOR.a > 0.95 && w.y < -0.9) c = vec3(1.5, 1.48, 1.35); ALBEDO = w.y < -0.95 ? c * exp(-dist * 0.012) + vec3(0.012, 0.013, 0.012) : st_dunst(c, w, CAMERA_POSITION_WORLD);
}
