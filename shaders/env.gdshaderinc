// Gemeinsame Umgebung: Spiegelungs-Panoramen aus dem Path-Tracer (Halle / Hof) mit Raumkorrektur
global uniform vec3 sun_dir;
global uniform vec3 sun_col;
global uniform sampler2D pano_hall : filter_linear_mipmap, repeat_enable;
global uniform sampler2D pano_yard : filter_linear_mipmap, repeat_enable;
const float light_range = 0.8;
// Streulicht aufhellen: dunkle Ecken stärker als helle (Halle), im Hof linear
vec3 bounce(vec3 l, vec3 p) { float y = max(dot(l, vec3(0.3, 0.5, 0.2)), 1e-4); float k = mix(2.55 * pow(y, -0.30), 3.0, smoothstep(31.8, 33.5, p.x)); return l * k; }
vec2 dir_uv(vec3 d) { return vec2(atan(d.z, d.x) / 6.2831853 + 0.5, acos(clamp(d.y, -1.0, 1.0)) / 3.14159265); }
vec3 box_fix(vec3 p, vec3 r, vec3 lo, vec3 hi, vec3 c) {
	vec3 ir = 1.0 / (abs(r) + 1e-4) * sign(r + 1e-6);
	vec3 a = (hi - p) * ir, b = (lo - p) * ir; vec3 m = max(a, b); float d = min(min(m.x, m.y), m.z);
	return p + r * max(d, 0.0) - c;
}
vec3 env_sample(vec3 p, vec3 r, float rough) {
	float lod = sqrt(rough) * 6.0; vec3 e;
	if (p.x < 32.3) { vec3 d = normalize(box_fix(p, r, vec3(-32.0, 0.0, -19.0), vec3(32.0, 11.0, 19.0), vec3(0.0, 3.0, 5.6))); e = textureLod(pano_hall, dir_uv(d), lod).rgb; return e * e * 4.0; }
	e = textureLod(pano_yard, dir_uv(r), lod).rgb; return e * e * 8.0;
}
