shader_type spatial;
// Schutzfeld am Rand der Station: Waben, die in der Nähe deutlich aufleuchten
render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;
varying vec3 w;
void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
float wabe(vec2 p) { p.x *= 1.1547; p.y += mod(floor(p.x), 2.0) * 0.5; p = abs(mod(p, 1.0) - 0.5); return abs(max(p.x * 1.5 + p.y, p.y * 2.0) - 1.0); }
void fragment() {
	vec2 p = vec2(abs(NORMAL.x) > 2.0 ? w.z : w.x + w.z, w.y) * 1.25; float d = distance(w, CAMERA_POSITION_WORLD); float n = smoothstep(13.0, 3.0, d); float k = smoothstep(0.10, 0.0, wabe(p)); float puls = 0.5 + 0.5 * sin(w.y * 1.6 - TIME * 2.2 + (w.x + w.z) * 0.35);
	float rand = exp(-UV.y * 7.0) + exp(-(1.0 - UV.y) * 7.0); ALBEDO = vec3(1.0, 0.52, 0.18) * (k * (0.05 + 0.10 * puls + 0.55 * n) + rand * (0.16 + 0.14 * puls) + 0.018 + 0.05 * n);
}
