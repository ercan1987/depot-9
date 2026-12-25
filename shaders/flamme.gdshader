shader_type spatial;
// Fackeln, Kerzen und Kaminfeuer: züngelnde Flammen als aufrechte Schilder; Farbe und Art stehen in COLOR
render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;
varying float s; varying vec3 c;
float h(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float n(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
void vertex() {
	vec3 o = MODEL_MATRIX[3].xyz; s = o.x * 1.7 + o.z * 2.3 + o.y; c = COLOR.rgb; vec2 z = vec2(length(MODEL_MATRIX[0].xyz), length(MODEL_MATRIX[1].xyz));
	vec3 r = INV_VIEW_MATRIX[0].xyz; r = normalize(vec3(r.x, 0.0, r.z)); POSITION = PROJECTION_MATRIX * VIEW_MATRIX * vec4(o + r * VERTEX.x * z.x + vec3(0.0, VERTEX.y * z.y, 0.0), 1.0);
}
void fragment() {
	vec2 p = vec2(UV.x * 2.0 - 1.0, 1.0 - UV.y); float t = TIME * 2.6 + s * 7.0; float w = (n(vec2(p.x * 1.6 + s, p.y * 2.4 - t)) - 0.5) * 0.9 * p.y; float b = mix(0.62, 0.06, pow(p.y, 0.8)) * (0.85 + 0.3 * n(vec2(s, t * 1.4)));
	float f = smoothstep(b, b * 0.25, abs(p.x + w)) * smoothstep(1.0, 0.55, p.y + n(vec2(p.x * 3.0, t * 0.8)) * 0.35) * smoothstep(0.0, 0.08, p.y); float k = smoothstep(b * 0.6, 0.0, abs(p.x + w)) * smoothstep(0.7, 0.05, p.y);
	ALBEDO = (c * f * 1.7 + mix(c, vec3(1.0), 0.65) * k * 1.6) * (0.88 + 0.12 * sin(t * 3.0));
}
