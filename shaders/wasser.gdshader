shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled;
// Hafenwasser: Wellen aus zwei wandernden Rauschlagen, Spiegelung aus dem Panorama, Sonnenglitzern, Schaum an Mauern und Rumpf
#include "env.gdshaderinc"
uniform sampler2D noise_tex : filter_linear_mipmap, repeat_enable;
uniform float t = 0.0;
uniform vec4 land[14];
uniform int land_n = 0;
uniform sampler2D sky_tex : source_color, filter_linear_mipmap, repeat_enable;
uniform float sky_yaw = 0.0;
uniform float sky_gain = 1.0;
varying vec3 wp;
vec3 himmel(vec3 v, float lod) { return textureLod(sky_tex, vec2(atan(v.z, v.x) / TAU + 0.5 + sky_yaw, acos(clamp(v.y, -1.0, 1.0)) / PI), lod).rgb * sky_gain; }
float hgt(vec2 p) { return texture(noise_tex, p * 0.043 + vec2(t * 0.011, t * 0.007)).r * 0.55 + texture(noise_tex, p.yx * 0.117 - vec2(t * 0.019, -t * 0.013)).g * 0.30 + texture(noise_tex, p * 0.31 + vec2(-t * 0.03, t * 0.035)).r * 0.15; }
void vertex() {
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; float h = sin(w.x * 0.21 + t * 0.9) * 0.05 + sin(w.z * 0.29 - t * 1.13) * 0.045 + sin((w.x + w.z) * 0.47 + t * 1.7) * 0.02; VERTEX.y += h; wp = w + vec3(0.0, h, 0.0);
}
void fragment() {
	vec3 V = CAMERA_POSITION_WORLD - wp; float d = length(V); V /= d; float e = 0.10 + d * 0.004; float far = exp(-d * 0.012);
	float h0 = hgt(wp.xz), hx = hgt(wp.xz + vec2(e, 0.0)), hz = hgt(wp.xz + vec2(0.0, e)); vec3 n = normalize(vec3((h0 - hx) / e * 0.75 * mix(0.35, 1.0, far), 1.0, (h0 - hz) / e * 0.75 * mix(0.35, 1.0, far)));
	float fr = 0.02 + 0.98 * pow(1.0 - clamp(dot(n, V), 0.0, 1.0), 5.0); vec3 r = reflect(-V, n); r.y = abs(r.y) + 0.02; r = normalize(r); vec3 sky = mix(env_sample(vec3(wp.x, 14.0, wp.z), r, 0.10), himmel(r, 2.0), smoothstep(6.0, 30.0, d));
	vec3 deep = vec3(0.008, 0.055, 0.068), lit = vec3(0.030, 0.140, 0.140); vec3 col = mix(deep, lit, clamp(h0 * 1.5 - 0.25, 0.0, 1.0)); col = mix(col, sky, clamp(fr, 0.0, 0.85));
	float gl = pow(max(dot(normalize(r), sun_dir), 0.0), 420.0); col += sun_col * gl * 7.0;
	float f = 9.0; for (int i = 0; i < land_n; i++) { vec4 b = land[i]; vec2 q = max(max(b.xy - wp.xz, wp.xz - b.zw), vec2(0.0)); f = min(f, length(q)); }
	float lace = hgt(wp.xz * 2.7 + 3.0); float rim = 1.0 - clamp((f + sin(t * 1.1 + wp.x * 0.7 + wp.z * 0.6) * 0.16) / 1.1, 0.0, 1.0); float foam = smoothstep(0.66, 0.74, lace + rim * 0.34) * smoothstep(0.0, 0.35, rim) * 0.9; foam += smoothstep(0.70, 0.80, h0) * 0.10 * far;
	col = mix(col, himmel(normalize(vec3(-V.x, 0.03 * length(V.xz), -V.z)), 3.0) * 0.94, 1.0 - exp(-pow(d / 420.0, 2.0)));   // zum Horizont hin im Dunst
	col = mix(col, vec3(0.42, 0.47, 0.47), clamp(foam, 0.0, 0.85)); ALBEDO = col;
}
