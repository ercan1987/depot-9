shader_type spatial;
// Bannkreis über der Ringmauer: Runenfäden, die erst in der Nähe deutlich aufleuchten
render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;
varying vec3 w; varying float u;
void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; u = w.x + w.z; }
void fragment() {
	float d = distance(w, CAMERA_POSITION_WORLD); float n = smoothstep(14.0, 3.0, d); float a = abs(sin(u * 1.3 + sin(w.y * 1.1 + TIME * 0.7) * 1.5)), b = abs(sin(u * 0.7 - w.y * 1.6 + TIME * 0.5)); float k = pow(1.0 - a, 10.0) + pow(1.0 - b, 12.0);
	float y = 1.0 - UV.y; float r = smoothstep(1.0, 0.2, y) * smoothstep(0.0, 0.05, y); ALBEDO = vec3(0.25, 1.0, 0.42) * r * (0.012 + k * (0.05 + 0.55 * n) + exp(-y * 9.0) * (0.10 + 0.12 * n));
}
