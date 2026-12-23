shader_type spatial;
render_mode unshaded, shadows_disabled;
// Wiese rund um den Flughafen: Mährichtung, Klee und kahle Stellen, Schlagschatten der Gebäude, zum Horizont im Dunst
global uniform vec3 sun_dir;
global uniform vec3 sun_col;
uniform sampler2D noise_tex : filter_linear_mipmap, repeat_enable;
uniform sampler2D sky_tex : source_color, filter_linear_mipmap, repeat_enable;
uniform float sky_yaw = 0.0;
uniform float sky_gain = 1.0;
uniform vec4 bau[16];
uniform float bau_h[16];
uniform int bau_n = 0;
varying vec3 wp;
void vertex() { wp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; VERTEX.y -= clamp((length(wp.xz) - 90.0) * 0.004, 0.0, 1.2); }
void fragment() {
	vec3 V = CAMERA_POSITION_WORLD - wp; float d = length(V); V /= d; vec2 p = wp.xz;
	float a = texture(noise_tex, p * 0.011).r, b = texture(noise_tex, p.yx * 0.063 + 0.3).g, c = texture(noise_tex, p * 0.41).r, e = texture(noise_tex, p * 0.0023 + 0.7).r;
	float mow = smoothstep(0.42, 0.58, abs(fract(p.y * 0.07) - 0.5) * 2.0) * exp(-d * 0.004); vec3 g = mix(vec3(0.066, 0.100, 0.030), vec3(0.142, 0.158, 0.060), a * 0.6 + b * 0.4); g = mix(g, vec3(0.23, 0.205, 0.095), smoothstep(0.60, 0.82, e * 0.6 + b * 0.4) * 0.6); g *= 0.82 + 0.20 * mow; g *= mix(1.0, 0.55 + 0.9 * c, exp(-d * 0.03)); g *= mix(1.0, 0.45 + 1.1 * texture(noise_tex, p * 1.9).g, exp(-d * 0.09));
	float s = 1.0; vec3 q = sun_dir / sun_dir.y;
	for (int i = 0; i < bau_n; i++) { vec2 r = 1.0 / (q.xz + 1e-5); vec2 t0 = (bau[i].xy - p) * r, t1 = (bau[i].zw - p) * r; vec2 lo = min(t0, t1), hi = max(t0, t1); float n = max(max(lo.x, lo.y), 0.0), f = min(min(hi.x, hi.y), bau_h[i]); s = min(s, smoothstep(0.25, -0.25, f - n)); }
	float back = pow(clamp(dot(-V, sun_dir) * 0.5 + 0.5, 0.0, 1.0), 4.0); vec3 l = vec3(0.62, 0.70, 0.86) * 0.95 + sun_col * s * (1.15 + 1.3 * back); vec3 col = g * l * 1.35;
	vec3 h = textureLod(sky_tex, vec2(atan(-V.z, -V.x) / TAU + 0.5 + sky_yaw, 0.488), 4.0).rgb * sky_gain; col = mix(col, h * 0.92, 1.0 - exp(-pow(d / 640.0, 1.6)));
	ALBEDO = col;
}
