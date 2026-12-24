shader_type spatial;
// Energievorhang der Raumstation: wabernde Fläche mit hellen Fäden und leuchtendem Rand
render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;
#include "env.gdshaderinc"
uniform vec3 ton : source_color = vec3(0.3, 0.9, 1.0);
uniform float dicht = 0.5;
uniform vec2 mass = vec2(6.0, 4.6);
void vertex() { VERTEX = ring_v(VERTEX, MODEL_MATRIX); }
void fragment() {
	vec2 q = UV * mass; float a = sin(q.x * 3.1 + sin(q.y * 1.7 - TIME * 2.3) * 1.4 + TIME * 0.9), b = sin(q.x * 7.3 - sin(q.y * 2.9 + TIME * 1.7) * 1.1 - TIME * 1.6); float f = pow(1.0 - abs(a), 7.0) + 0.7 * pow(1.0 - abs(b), 9.0); float z = 0.5 + 0.5 * sin(q.y * 26.0 - TIME * 7.0);
	vec2 e = min(UV, 1.0 - UV) * mass; float r = exp(-min(e.x, e.y) * 3.2); ALBEDO = ton * (0.42 + 0.16 * z) + vec3(0.75, 0.95, 1.0) * f * 0.55 + ton * r * 1.4; ALPHA = clamp(dicht * (0.86 + 0.14 * z) + f * 0.30 + r * 0.45, 0.0, 1.0);
}
