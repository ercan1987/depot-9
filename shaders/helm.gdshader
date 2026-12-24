shader_type spatial;
// Glashelm im All: klare Kugel mit hellem Rand und Spiegelung der Erde
render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled, fog_disabled;
varying vec3 n; varying vec3 w;
void vertex() { n = normalize((MODEL_MATRIX * vec4(NORMAL, 0.0)).xyz); w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec3 v = normalize(CAMERA_POSITION_WORLD - w); vec3 m = normalize(n); float f = pow(1.0 - clamp(dot(m, v), 0.0, 1.0), 2.6); vec3 r = reflect(-v, m);
	float a = smoothstep(0.955, 0.985, dot(r, normalize(vec3(0.5, 0.75, 0.42)))); float b = smoothstep(0.90, 0.93, dot(r, normalize(vec3(-0.7, 0.45, -0.3)))) * 0.35;
	ALBEDO = mix(vec3(0.55, 0.78, 0.95), vec3(1.0), clamp(a + b, 0.0, 1.0)); ALPHA = clamp(0.05 + f * 0.62 + a * 0.8 + b * 0.5, 0.0, 0.92);
}
