shader_type spatial;
render_mode unshaded, shadows_disabled;
// Häuser rund um die Spielfläche: Farbe je Haus, gerechnete Fenster, bei Nacht beleuchtet
global uniform vec3 sun_dir;
uniform float night = 0.0;
uniform vec3 haze = vec3(0.6, 0.7, 0.8);
uniform float dist = 420.0;
uniform sampler2D noise_tex : filter_linear_mipmap, repeat_enable;
varying vec3 wp;
varying vec3 wn;
varying flat vec4 kind;   // COLOR: rgb = Farbe, a = Art (1 Haus, .5 Container, 0 glatt)
void vertex() { wp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; wn = NORMAL; kind = COLOR; }
float h1(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
void fragment() {
	vec3 n = normalize(wn); float g = texture(noise_tex, wp.xz * 0.05 + wp.y * 0.07).r; vec3 c = kind.rgb * (0.80 + 0.40 * g); float d = distance(CAMERA_POSITION_WORLD, wp); vec3 e = vec3(0.0);
	if (abs(n.y) < 0.5) {
		c *= mix(0.72, 1.0, smoothstep(0.0, 9.0, UV.y));
		if (kind.a > 0.75) {
			vec2 q = UV / vec2(3.1, 3.6); vec2 id = floor(q), f = fract(q); vec2 w = fwidth(q) * 0.7 + 0.005; float m = smoothstep(0.24 - w.x, 0.24 + w.x, f.x) * smoothstep(0.76 + w.x, 0.76 - w.x, f.x) * smoothstep(0.26 - w.y, 0.26 + w.y, f.y) * smoothstep(0.78 + w.y, 0.78 - w.y, f.y) * step(0.5, id.y + 0.3);
			float r = h1(id + kind.rg * 91.0); vec3 day = mix(vec3(0.10, 0.13, 0.17), vec3(0.42, 0.52, 0.62), pow(r, 3.0) + f.y * 0.25);
			vec3 lit = r > 0.70 ? mix(vec3(1.0, 0.72, 0.34), vec3(0.55, 0.85, 1.0), step(0.93, r)) * (0.35 + 0.7 * r) * (0.55 + 0.45 * f.y) : vec3(0.012, 0.012, 0.03);
			c = mix(c, mix(day, vec3(0.02), night), m); e = lit * m * night * 0.85;
		} else if (kind.a > 0.25) { c *= 0.80 + 0.20 * sin(UV.x * 22.0) * exp(-d * 0.012); c *= smoothstep(0.0, 0.05, abs(fract(UV.y / 2.6) - 0.0)) ; }
	}
	float l = max(dot(n, sun_dir), 0.0); vec3 day_l = vec3(0.50, 0.57, 0.68) + vec3(1.25, 1.12, 0.95) * l; vec3 ngt_l = vec3(0.17, 0.125, 0.27) * (0.75 + 0.35 * n.x + 0.5 * n.y) + vec3(0.42, 0.12, 0.36) * exp(-UV.y * 0.05) * step(abs(n.y), 0.5) * 0.7;
	c = c * mix(day_l, ngt_l, night) + e; ALBEDO = mix(c, haze, 1.0 - exp(-pow(d / dist, 1.5)));
}
