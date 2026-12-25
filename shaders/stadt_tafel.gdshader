shader_type spatial;
// Leuchttafeln der Lichtermeile: bewegte Muster, nachts hell. Bild aus LED-Punkten
render_mode unshaded, cull_back, shadows_disabled;
global uniform float nacht;
uniform vec3 f1 : source_color = vec3(1.0, 0.3, 0.1);
uniform vec3 f2 : source_color = vec3(0.1, 0.1, 0.4);
uniform float art = 0.0;
uniform float phase = 0.0;
uniform vec2 mass = vec2(10.0, 6.0);
float h1(float n) { return fract(sin(n * 91.7) * 43758.5); }
void fragment() {
	vec2 q = floor(UV * mass * 9.0) / 9.0; vec2 u = q / mass; float t = TIME * 0.7 + phase; float m = 0.0;
	if (art < 0.5) m = smoothstep(0.45, 0.55, fract((q.x + q.y) * 0.16 - t * 0.5));
	else if (art < 1.5) { float s = floor(q.x * 1.4); float e = 0.15 + 0.75 * abs(sin(t * (1.5 + h1(s) * 2.5) + s)); m = step(1.0 - u.y, e) * step(0.18, fract(q.x * 1.4)); }
	else if (art < 2.5) { vec2 c = q - mass * vec2(0.5); float a = atan(c.y, c.x) + t * 0.8; m = smoothstep(-0.1, 0.1, sin(a * 8.0)); m *= 0.7; }
	else if (art < 3.5) { float r = length(q - mass * 0.5); m = smoothstep(0.2, 0.8, fract(r * 0.28 - t * 0.6)); }
	else { float z = floor(q.y * 1.2); m = step(0.55, h1(z + floor(q.x * 0.8 + t * (h1(z) - 0.5) * 6.0))); }
	vec2 d = fract(UV * mass * 9.0) - 0.5; float led = 0.72 + 0.28 * smoothstep(0.5, 0.2, length(d)); float w = length(fwidth(UV * mass * 9.0)); led = mix(led, 0.86, clamp(w - 0.3, 0.0, 1.0));
	vec2 r = min(UV, 1.0 - UV) * mass; float rand_ = step(0.16, min(r.x, r.y)); vec3 c = mix(f2, f1, m) * led; float lauf = step(0.5, fract((r.x < 0.16 ? UV.y * mass.y : UV.x * mass.x) * 1.2 + TIME * 1.5));
	c = mix(vec3(1.0, 0.75, 0.35) * mix(0.15, 1.6, lauf), c, rand_); ALBEDO = c * mix(0.75, 1.75, nacht);
}
