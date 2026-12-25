shader_type spatial;
// Straßenmöbel und Fahrzeuge: Farbe je Eckpunkt, Alpha sagt, was es ist (Rauheit, Lack, Glas, Licht)
render_mode unshaded, cull_back, shadows_disabled;
#include "stadt.gdshaderinc"
varying vec3 w; varying flat vec3 nn; varying flat vec4 cd;
void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; nn = normalize((MODEL_MATRIX * vec4(NORMAL, 0.0)).xyz); cd = INSTANCE_CUSTOM; }
void fragment() {
	vec3 a = COLOR.rgb; float k = COLOR.a; float rauh = k; float glanz = 0.0; vec3 e = vec3(0.0); vec3 n = normalize(nn); vec3 v = normalize(CAMERA_POSITION_WORLD - w);
	if (k > 0.66) { rauh = 0.25; if (k < 0.75) { a *= cd.rgb * cd.rgb; glanz = 1.0; } else if (k < 0.85) { rauh = 0.05; glanz = 1.0; } else if (k < 0.93) e = a * a * 3.4 * nacht; else if (k < 0.975) e = a * 2.6 * nacht; else if (k < 0.995) e = a * 1.3; else e = a * 1.1 * nacht; }
	else a *= mix(0.85, 1.12, cd.a);
	float son = (w.y < -2.75 && w.y > -7.0 ? 0.0 : 1.0) * st_sonne(w + n * 0.4) * max(dot(n, sun_dir), 0.0); vec3 amb = st_ambiente(w, n) * mix(0.7, 1.0, smoothstep(0.0, 0.7, w.y)); vec3 R = reflect(-v, n); vec3 env = st_himmelfarbe(R) * mix(0.35, 1.0, st_offen(w)); float fr = pow(1.0 - clamp(dot(n, v), 0.0, 1.0), 5.0);
	vec3 c = a * (amb + sun_col * son * 0.9); vec3 h = normalize(v + sun_dir); c += sun_col * son * pow(max(dot(n, h), 0.0), mix(300.0, 14.0, sqrt(rauh))) * mix(1.0, 0.04, sqrt(rauh)); c += env * mix(0.05 + 0.6 * fr, 0.10 + 0.7 * fr, step(0.75, k)) * glanz + e; ALBEDO = w.y < -1.6 && w.y > -7.0 ? c : st_dunst(c, w, CAMERA_POSITION_WORLD);
}
