shader_type spatial;
// Fluss und Hafenbecken: Wellen, Himmelsspiegelung, Glitzern, Schaum an der Kaimauer
render_mode unshaded, cull_disabled, shadows_disabled;
#include "stadt.gdshaderinc"
uniform sampler2D rausch : filter_linear_mipmap, repeat_enable;
uniform float teich = 0.0;
varying vec3 w;
void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; float t = TIME; VERTEX.y += (1.0 - teich) * (sin(w.x * 0.11 + t * 0.9) + sin(w.z * 0.14 - t * 0.7)) * 0.07; }
float h(vec2 p) { return texture(rausch, p).r; }
void fragment() {
	float d = length(CAMERA_POSITION_WORLD - w); vec2 u = w.xz * 0.035; float t = TIME * 0.012; float e = 0.012; float k = mix(1.0, 0.25, teich);
	float a0 = h(u + vec2(t, t * 0.6)) + h(u * 2.7 - vec2(t * 1.7, t)) * 0.5; float ax = h(u + vec2(t + e, t * 0.6)) + h(u * 2.7 - vec2(t * 1.7 - e, t)) * 0.5; float az = h(u + vec2(t, t * 0.6 + e)) + h(u * 2.7 - vec2(t * 1.7, t - e)) * 0.5;
	vec3 n = normalize(vec3((a0 - ax) * 1.6 * k, 1.0, (a0 - az) * 1.6 * k)); n = normalize(mix(n, vec3(0.0, 1.0, 0.0), clamp(d / 900.0, 0.0, 0.8))); vec3 v = normalize(CAMERA_POSITION_WORLD - w); vec3 R = reflect(-v, n); R.y = abs(R.y);
	float fr = 0.03 + 0.97 * pow(1.0 - max(dot(n, v), 0.0), 5.0); vec3 grund = mix(vec3(0.045, 0.105, 0.115), vec3(0.05, 0.10, 0.06), teich) * (0.4 + st_horiz * 1.3); vec3 c = mix(grund, st_himmelfarbe(R), clamp(fr, 0.0, 1.0));
	c += sun_col * pow(max(dot(R, sun_dir), 0.0), 260.0) * 3.0 * (1.0 - nacht); vec3 lp = st_lampe(vec3(clamp(w.x, -451.0, 451.0), 0.0, clamp(w.z, -321.0, 321.0)), vec3(0.0)); c += lp * 0.25 * smoothstep(0.35, 0.9, a0);
	float ufer = max(abs(w.x) - 452.0, abs(w.z) - 322.0); float s = (1.0 - teich) * smoothstep(2.6, 0.0, ufer) * smoothstep(0.55, 0.95, a0 + 0.25 * sin(ufer * 3.0 - TIME * 1.4)); c = mix(c, (st_horiz * 0.7 + sun_col * 0.2), s * 0.55); ALBEDO = st_dunst(c, w, CAMERA_POSITION_WORLD);
}
