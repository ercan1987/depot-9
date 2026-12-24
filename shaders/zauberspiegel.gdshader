shader_type spatial;
// Spiegel, durch den man fahren kann: zeigt den Raum dahinter, wabert wie Wasser und glimmt am Rand
render_mode unshaded, blend_mix, depth_draw_opaque, cull_disabled, shadows_disabled, fog_disabled;
#include "env.gdshaderinc"
uniform vec2 mass = vec2(5.2, 4.7);
uniform float saalseite = 0.0;   // 1 = man steht im Schloss und blickt in den kopfstehenden Saal
varying vec3 w;
void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec2 q = UV * mass; vec2 k = vec2(sin(q.y * 2.6 + TIME * 1.3) + sin(q.x * 3.7 - TIME * 1.9), cos(q.x * 2.3 + TIME * 1.1) + sin(q.y * 4.1 + TIME * 1.6)) * 0.035;
	vec3 r = normalize(w - CAMERA_POSITION_WORLD); r = normalize(r + vec3(k.x, k.y, 0.0)); vec3 e = saalseite > 0.5 ? textureLod(pano_roof, dir_uv(r), 0.6).rgb : textureLod(pano_hall, dir_uv(r), 0.6).rgb; e = e * e * 4.0;
	vec2 d = min(UV, 1.0 - UV) * mass; float rand = exp(-min(d.x, d.y) * 2.6); float s = pow(0.5 + 0.5 * sin((q.x + q.y) * 2.2 - TIME * 1.4 + k.x * 40.0), 12.0);
	ALBEDO = e * vec3(0.80, 0.92, 1.0) + vec3(0.42, 0.30, 0.95) * (rand * (0.75 + 0.25 * sin(TIME * 2.0)) + 0.05) + vec3(0.8, 0.9, 1.0) * s * 0.10; ALPHA = 0.97;
}
