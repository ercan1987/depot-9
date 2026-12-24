shader_type spatial;
// Alpenkulisse: Licht steckt in den Eckpunktfarben, Feinstruktur aus Rauschen, Dunst mit der Entfernung
render_mode unshaded, fog_disabled;
uniform sampler2D grime_tex : filter_linear_mipmap, repeat_enable;
uniform vec3 haze = vec3(0.10, 0.17, 0.30);
uniform float gain = 1.0;
varying vec3 wpos; varying vec3 wn;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; wn = NORMAL; }
void fragment() {
	vec3 c = COLOR.rgb * COLOR.rgb; float d = length(CAMERA_POSITION_WORLD - wpos); vec3 n = normalize(wn); float k = 1.0 - n.y;
	float g = texture(grime_tex, wpos.xz * 0.0061).r * 0.5 + texture(grime_tex, wpos.xz * 0.027).r * 0.3 + texture(grime_tex, wpos.xz * 0.11).r * 0.2; float v = texture(grime_tex, vec2(wpos.x + wpos.z, wpos.y * 0.45) * 0.021).r;
	float fels = smoothstep(0.30, 0.55, k + (v - 0.5) * 0.55 + (g - 0.5) * 0.4); c = mix(c, c * mix(0.30, 0.62, v), fels * 0.85); c *= 0.78 + 0.44 * g;
	c = max(c, vec3(0.052, 0.088, 0.160) * (0.75 + 0.5 * g));   // Schattenhänge bleiben nachtblau statt schwarz
	ALBEDO = mix(c * gain, haze, (1.0 - exp(-max(d - 60.0, 0.0) / 900.0)) * 0.80);
}
