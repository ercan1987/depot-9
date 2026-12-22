shader_type spatial;
render_mode unshaded, depth_draw_never, cull_disabled, shadows_disabled;
uniform sampler2D grime_tex : filter_linear_mipmap, repeat_enable;
varying vec3 wp;
void vertex() { wp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec2 p = vec2(wp.x + wp.z, wp.y + wp.z * 0.7); float g = texture(grime_tex, p * 0.23).r; vec2 c = floor(vec2(wp.x + wp.z * 0.3, wp.y) * 1.17); float h = fract(sin(dot(c, vec2(12.98, 78.23))) * 43758.5);
	ALBEDO = vec3(0.52, 0.55, 0.5) * (0.55 + 0.5 * g) * (CAMERA_POSITION_WORLD.x < 32.3 && CAMERA_POSITION_WORLD.y < 13.08 - 5.0 * abs(CAMERA_POSITION_WORLD.z) / 19.0 ? 0.75 : 0.10); ALPHA = clamp(0.10 + 0.35 * smoothstep(0.45, 0.8, g) + 0.25 * step(0.8, h), 0.0, 0.75);
}
