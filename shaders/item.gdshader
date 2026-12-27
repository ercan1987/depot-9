shader_type spatial;
// Sammelobjekte und Kisten: gebackenes Streulicht, echte Hallenspiegelung, Glanzstreifen und Lichtkante
render_mode unshaded;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, hint_default_white, filter_linear_mipmap_anisotropic, repeat_enable;
uniform vec4 tint : source_color = vec4(1.0);
uniform float rough = 0.4;
uniform float metal = 0.0;
uniform vec2 uvs = vec2(1.0);
uniform float vao = 0.0;    // Umgebungsverdeckung aus den Eckpunktfarben
uniform vec3 glow = vec3(0.0);
uniform float welle = 0.0;   // fliegender Teppich: wogt entlang z
uniform float fluegel = 0.0; // Plüschfledermaus: Flügel schlagen
instance uniform vec3 ia0; instance uniform vec3 ia1; instance uniform vec3 ia2; instance uniform vec3 ia3; instance uniform vec3 ia4; instance uniform vec3 ia5;
instance uniform float isun = 0.0;
instance uniform vec4 irim = vec4(0.0);   // Farbe + Stärke der Lichtkante (0 bei Kisten)
varying vec3 wpos;
varying vec3 lpos;
void vertex() {
	if (welle > 0.0) { float w = VERTEX.z * 2.6 - TIME * 6.0; VERTEX.y += sin(w) * welle * (0.35 + 0.65 * smoothstep(0.2, 1.5, abs(VERTEX.z))) + sin(VERTEX.x * 3.0 + TIME * 4.0) * welle * 0.35; }
	if (fluegel > 0.0) { float a = max(abs(VERTEX.x) - 0.10, 0.0); VERTEX.y += a * sin(TIME * 9.0) * fluegel; }
	 wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; lpos = VERTEX; VERTEX = ring_v(VERTEX, MODEL_MATRIX); }
vec3 cube(vec3 n) { vec3 q = n * n; return q.x * (n.x > 0.0 ? ia0 : ia1) + q.y * (n.y > 0.0 ? ia2 : ia3) + q.z * (n.z > 0.0 ? ia4 : ia5); }
void fragment() {
	vec3 a = texture(albedo_tex, UV * uvs, cartoon * 3.0).rgb * tint.rgb; vec3 n = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz); vec3 V = normalize(CAMERA_POSITION_WORLD - wpos);
	float nv = clamp(dot(n, V), 0.0, 1.0); float fr = pow(1.0 - nv, 5.0); vec3 amb = cube(n) * mix(1.0, COLOR.r, vao); if (world > 8.5 && wpos.y > -2.7) amb *= mix(1.0, 0.22, nacht); vec3 f0 = mix(vec3(0.04), a, metal); vec3 R = reflect(-V, n);
	vec3 c = a * (1.0 - metal) * amb + env_sample(wpos, R, rough) * (f0 + (max(vec3(1.0 - rough), f0) - f0) * fr) * mix(0.35 + dot(amb, vec3(0.33)), 1.0, step(0.01, irim.a));
	vec3 h = normalize(V + sun_dir); float a2 = pow(max(rough, 0.12), 4.0); float nh = clamp(dot(n, h), 0.0, 1.0); float d = nh * nh * (a2 - 1.0) + 1.0; float nl = clamp(dot(n, sun_dir), 0.0, 1.0);
	c += sun_col * isun * nl * mix(1.0, smoothstep(0.25, 0.75, COLOR.r), vao) * (a * (1.0 - metal) / 3.14159 * 2.2 + f0 * min(a2 / (d * d), 12.0) * 0.5);
	if (irim.a > 0.0) {   // Sammelobjekt: leicht selbstleuchtend, Kante und wandernder Glanz
		float sw = fract(TIME * 0.42 + wpos.x * 0.13 + wpos.z * 0.07) * 3.4 - 1.2; float g = smoothstep(0.10, 0.0, abs(lpos.x * 0.8 + lpos.z * 0.35 + lpos.y * 0.55 - sw));
		c += a * 0.50 * irim.a + irim.rgb * irim.a * (pow(1.0 - nv, 3.0) * 0.9) + vec3(1.0, 0.93, 0.8) * g * (0.18 + 0.75 * metal) * irim.a;
	}
	ALBEDO = toon(c + glow);
}
