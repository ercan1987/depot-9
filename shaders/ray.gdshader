shader_type spatial;
// Staubige Lichtbahnen unter den Oberlichtern
render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;
uniform sampler2D grime_tex : filter_linear_mipmap, repeat_enable;
uniform float strength = 0.034;
varying vec3 wp;
void vertex() { wp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	float n = texture(grime_tex, wp.xy * 0.05 + vec2(TIME * 0.006, TIME * 0.004)).r * texture(grime_tex, wp.zy * 0.11 - vec2(TIME * 0.009, 0.0)).r;
	float e = smoothstep(0.0, 0.22, UV.x) * smoothstep(1.0, 0.78, UV.x);
	float d = length(CAMERA_POSITION_WORLD - wp);
	ALBEDO = vec3(1.0, 0.86, 0.66) * strength * (0.35 + 2.4 * n) * e * mix(1.0, 0.25, UV.y) * smoothstep(1.5, 6.0, d);
	ALPHA = 1.0;
}
