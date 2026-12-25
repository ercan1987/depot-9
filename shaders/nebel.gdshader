shader_type spatial;
// Bodennebel: weiche Schwaden, die über den Friedhof ziehen
render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;
uniform sampler2D noise_tex : filter_linear_mipmap, repeat_enable;
uniform vec3 ton : source_color = vec3(0.42, 0.56, 0.62);
uniform float dicht = 0.5;
varying vec3 w;
void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec2 p = w.xz * 0.045; float a = texture(noise_tex, p + vec2(TIME * 0.012, TIME * 0.006)).r, b = texture(noise_tex, p * 2.1 - vec2(TIME * 0.016, -TIME * 0.009)).r; float k = smoothstep(0.28, 0.85, a * 0.6 + b * 0.5);
	vec2 e = min(UV, 1.0 - UV); float r = smoothstep(0.0, 0.16, min(e.x, e.y)); float d = distance(w, CAMERA_POSITION_WORLD); float f = smoothstep(0.6, 3.5, d) * smoothstep(0.02, 0.30, abs(normalize(CAMERA_POSITION_WORLD - w).y) + 0.03);
	ALBEDO = ton * (0.7 + 0.5 * b); ALPHA = k * r * f * dicht;
}
