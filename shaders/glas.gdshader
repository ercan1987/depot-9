shader_type spatial;
// Saubere Scheiben der Mall: Brüstungen, Fassade, Glasdach, Schaufenster
render_mode unshaded, depth_draw_never, cull_disabled, shadows_disabled;
#include "env.gdshaderinc"
uniform vec3 tint : source_color = vec3(0.55, 0.80, 0.78);
uniform float dens = 0.10;
uniform float edge = 0.0;
varying vec3 wpos; varying vec3 wn;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; wn = normalize(mat3(MODEL_MATRIX) * NORMAL); VERTEX = ring_v(VERTEX, MODEL_MATRIX); }
void fragment() {
	vec3 V = normalize(CAMERA_POSITION_WORLD - wpos); vec3 n = dot(wn, V) < 0.0 ? -wn : wn; float fr = 0.05 + 0.75 * pow(1.0 - clamp(dot(n, V), 0.0, 1.0), 4.0);
	vec3 e = env_sample(wpos + n * 0.05, reflect(-V, n), 0.06); float st = smoothstep(0.02, 0.0, abs(fract((wpos.x + wpos.z) * 0.21 + wpos.y * 0.33) - 0.5) - 0.05) * 0.05;
	float a = clamp(dens + fr * 0.6 + st, 0.0, 0.85); ALBEDO = (e * fr * 1.6 + tint * dens * 0.35 + vec3(0.7, 0.8, 0.9) * st) / a; ALPHA = a;
}
