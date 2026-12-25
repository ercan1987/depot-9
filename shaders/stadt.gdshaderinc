// New Fork City: Sonne mit vorberechneten Schattenhöhen, Himmelssicht je Höhe, Lampenlicht, Dunst
global uniform vec3 sun_dir;
global uniform vec3 sun_col;
global uniform vec3 st_zenit;
global uniform vec3 st_horiz;
global uniform float nacht;
global uniform float st_mix;
global uniform sampler2D st_sch0 : filter_linear, repeat_disable;
global uniform sampler2D st_sch1 : filter_linear, repeat_disable;
global uniform sampler2D st_himmel : filter_linear, repeat_disable;
global uniform sampler2D st_lampen : filter_linear, repeat_disable;
vec2 st_uv(vec3 p) { return vec2(p.x / 1024.0 + 0.5, p.z / 704.0 + 0.5); }
float st_sonne(vec3 p) {   // 1 = in der Sonne
	vec2 u = st_uv(p); float a = textureLod(st_sch0, u, 0.0).r, b = textureLod(st_sch1, u, 0.0).r; a = a * a * 200.0; b = b * b * 200.0; float w = 0.35 + 0.012 * max(max(a, b) - p.y, 0.0);
	return mix(smoothstep(-w, w * 0.4, p.y + 0.25 - a), smoothstep(-w, w * 0.4, p.y + 0.25 - b), st_mix); }
float st_offen(vec3 p) { vec4 h = textureLod(st_himmel, st_uv(p), 0.0); float y = p.y; return y < 9.0 ? mix(h.r, h.g, clamp((y - 1.5) / 7.5, 0.0, 1.0)) : (y < 24.0 ? mix(h.g, h.b, (y - 9.0) / 15.0) : mix(h.b, h.a, clamp((y - 24.0) / 36.0, 0.0, 1.0))); }
vec3 st_grund(vec3 p) { float k = smoothstep(150.0, 105.0, abs(p.x - 180.0)) * smoothstep(95.0, 60.0, abs(p.z - 110.0)); return mix(vec3(0.125, 0.125, 0.145), vec3(0.27, 0.15, 0.24) + 0.06 * sin(vec3(0.0, 2.0, 4.0) + p.x * 0.05 + p.z * 0.03), k); }   // Streulicht der Stadt, bunt auf der Lichtermeile
vec3 st_lampe(vec3 p, vec3 n) { vec3 l = max(textureLod(st_lampen, st_uv(p + n * 1.2), 0.0).rgb, st_grund(p)); float y = max(p.y, 0.0); return l * sqrt(l) * 4.0 * nacht * exp(-y * 0.20) * (0.75 + 0.35 * n.y + 0.25 * (1.0 - abs(n.y))); }
vec3 st_himmelfarbe(vec3 d) {   // Himmel als Verlauf, darunter Häuserkante und Straße
	float h = d.y; vec3 c = mix(st_horiz, st_zenit, pow(clamp(h, 0.0, 1.0), 0.55)); float s = max(dot(d, sun_dir), 0.0); c += sun_col * (0.10 * pow(s, 6.0) + 0.5 * pow(s, 90.0)) * (1.0 - nacht);
	float dach = 0.10 + 0.09 * sin(atan(d.z, d.x) * 9.0) * sin(atan(d.z, d.x) * 23.0 + 1.0); vec3 haus = mix(st_horiz * 0.34 + 0.02, vec3(0.02, 0.022, 0.03), nacht * 0.6); return mix(haus, c, smoothstep(dach - 0.02, dach + 0.04, h)); }
vec3 st_unten(vec3 p, vec3 n) { return vec3(0.82, 0.83, 0.74) * (0.70 + 0.30 * n.y) * mix(0.35, 1.0, smoothstep(-6.4, -5.0, p.y)) * (0.80 + 0.20 * sin(p.x * 0.78) * sin(p.z * 0.78)); }   // U-Bahn: Röhrenlicht
vec3 st_ambiente(vec3 p, vec3 n) {   // Himmelslicht je nach freier Sicht, dazu Rückwurf von Straße und Fassaden
	if (p.y < -2.75) return st_unten(p, n);
	float o = pow(st_offen(p + n * 1.4), 0.75); vec3 hk = mix(st_horiz, st_zenit, 0.22 + 0.25 * n.y); hk = mix(hk, vec3(dot(hk, vec3(0.3, 0.55, 0.15))), 0.45); float so = (1.0 - nacht) * max(sun_dir.y, 0.0);
	vec3 wurf = (sun_col * 0.16 * so + st_horiz * 0.16) * (0.35 + 0.65 * o); float k = 0.5 + 0.5 * n.y; return (mix(wurf * 1.15, hk * o * 1.15 + wurf * 0.55, k) + hk * 0.09) * mix(1.3, 1.0, nacht) + st_lampe(p, n); }
vec3 st_dunst(vec3 c, vec3 p, vec3 cam) { float d = length(p - cam); float f = 1.0 - exp(-max(d - 40.0, 0.0) * 0.00075); vec3 v = normalize(p - cam); vec3 h = st_horiz * (1.0 + 0.0 * v.x) + sun_col * 0.10 * pow(max(dot(v, sun_dir), 0.0), 5.0) * (1.0 - nacht); return mix(c, h, f * 0.92); }
