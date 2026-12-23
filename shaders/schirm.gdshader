shader_type spatial;
// Leuchtkästen und Bildschirme: selbstleuchtend, je nach Art bewegt
render_mode unshaded;
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform float gain = 1.6;
uniform float flicker = 0.0;
uniform int art = 0;   // 0 Leuchtkasten, 1 Bildröhre, 2 Rauschen, 3 Aquarium, 4 Leinwand, 5 Automat
varying vec3 wpos;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
float h1(float x) { return fract(sin(x * 12.9898) * 43758.5453); }
void fragment() {
	vec2 u = UV; float k = 1.0; float id = floor(wpos.x * 0.62) + floor(wpos.z * 0.62) * 7.0 + floor(wpos.y * 1.2) * 13.0;
	if (art == 1 || art == 5) { float t = floor(TIME * 7.0); float j = h1(id + t); if (art == 1 && j > 0.93) u.y += 0.12 * (j - 0.93) * 14.0; k = 0.86 + 0.14 * sin(TIME * 5.0 + id * 2.1) * step(0.5, h1(id)) + 0.06 * sin(u.y * 14.0 - TIME * 9.0); }
	if (art == 5) k *= 0.85 + 0.25 * step(0.5, fract(TIME * 1.3 + h1(id)));
	if (art == 2) u = u * vec2(1.0, 1.0) + vec2(h1(floor(TIME * 24.0) + id), h1(floor(TIME * 24.0) * 1.7 + id));
	if (art == 3) { u.x += sin(u.y * 9.0 + TIME * 0.9) * 0.006 + sin(TIME * 0.25) * 0.02 + TIME * 0.006; u.y += sin(u.x * 12.0 + TIME * 1.2) * 0.008; k = 0.95 + 0.12 * sin(u.x * 30.0 + TIME) * sin(u.x * 17.0 - TIME * 0.7); }
	if (art == 4) { u = (u - 0.5) * (0.90 + 0.03 * sin(TIME * 0.2)) + 0.5 + vec2(sin(TIME * 0.13) * 0.035, sin(TIME * 0.31) * 0.02); k = 0.93 + 0.07 * h1(floor(TIME * 18.0)); }
	if (flicker > 0.5) k = 0.30 + 0.70 * step(0.20, h1(floor(TIME * 11.0) + 7.0) + step(0.35, fract(TIME * 0.11)));   // Wackelkontakt, aber nur ab und zu
	ALBEDO = texture(albedo_tex, u).rgb * gain * k;
}
