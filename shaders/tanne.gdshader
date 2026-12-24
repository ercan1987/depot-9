shader_type spatial;
// Tannen: Zweigmäntel mit Schnee; Licht in den Eckpunktfarben (rgb = Streulicht, a = Mond) oder als Einzelstück aus den Lichtsonden
render_mode unshaded, cull_disabled;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform float einzeln = 0.0;
uniform float schnitt = 0.42;
instance uniform vec3 ia0; instance uniform vec3 ia1; instance uniform vec3 ia2; instance uniform vec3 ia3; instance uniform vec3 ia4; instance uniform vec3 ia5;
instance uniform float isun = 0.0;
varying vec3 wpos;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; float k = 1.0 - UV.y > 0.0 && schnitt > 0.0 ? UV.y : 0.0; VERTEX.x += sin(TIME * 1.1 + wpos.x * 0.5 + wpos.y * 0.7) * 0.035 * k; VERTEX.z += cos(TIME * 0.9 + wpos.z * 0.6 + wpos.y * 0.5) * 0.03 * k; }
vec3 cube(vec3 n) { vec3 q = n * n; return q.x * (n.x > 0.0 ? ia0 : ia1) + q.y * (n.y > 0.0 ? ia2 : ia3) + q.z * (n.z > 0.0 ? ia4 : ia5); }
void fragment() {
	vec4 a = texture(albedo_tex, UV); if (schnitt > 0.0) { float d = length(CAMERA_POSITION_WORLD - wpos); ALPHA = a.a; ALPHA_SCISSOR_THRESHOLD = mix(schnitt, 0.26, smoothstep(14.0, 60.0, d)); }
	vec3 n = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz); vec3 l; float s;
	if (einzeln > 0.5) { l = cube(n) * mix(0.35, 1.0, COLOR.r); s = isun * clamp(dot(n, sun_dir) * 0.8 + 0.2, 0.0, 1.0) * COLOR.r; } else { l = bounce(COLOR.rgb * COLOR.rgb * light_range, wpos); s = COLOR.a; }
	vec3 V = normalize(CAMERA_POSITION_WORLD - wpos); float back = pow(clamp(dot(-V, sun_dir) * 0.5 + 0.5, 0.0, 1.0), 4.0);
	ALBEDO = a.rgb * (l + sun_col * (s * 1.05 + back * 0.12 * float(schnitt > 0.0)));
}
