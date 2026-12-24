shader_type spatial;
// Nordlicht: wehende Vorhänge aus zwei Rauschlagen, unten grün, oben violett
render_mode unshaded, blend_add, depth_draw_never, cull_disabled, fog_disabled, shadows_disabled;
uniform float kraft = 1.0;
float h1(float x) { return fract(sin(x * 127.1) * 43758.5453); }
float n1(float x) { float i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f); return mix(h1(i), h1(i + 1.0), f); }
void fragment() {
	float x = UV.x * 26.0; float y = 1.0 - UV.y; float t = TIME * 0.10;
	float strahl = 0.45 + 0.55 * n1(x * 5.0 + sin(x * 0.7 + t * 2.0) * 1.5 + t * 6.0); strahl *= 0.55 + 0.45 * n1(x * 17.0 - t * 9.0); float wolke = smoothstep(0.30, 0.75, n1(x * 0.55 + t * 1.6) * 0.65 + n1(x * 1.3 - t * 2.3) * 0.35);
	float fuss = 0.05 + 0.10 * n1(x * 0.9 + t); float prof = smoothstep(fuss - 0.04, fuss + 0.05, y) * pow(clamp(1.0 - (y - fuss) / (0.45 + 0.5 * strahl), 0.0, 1.0), 1.7);
	vec3 c = mix(vec3(0.10, 0.95, 0.42), vec3(0.42, 0.20, 0.95), smoothstep(0.10, 0.62, y)); float rand = smoothstep(0.0, 0.08, UV.x) * smoothstep(1.0, 0.92, UV.x);
	ALBEDO = c * prof * strahl * wolke * rand * kraft;
}
