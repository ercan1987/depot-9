shader_type sky;
global uniform vec3 sun_dir;
global uniform vec3 sun_col;
global uniform vec3 st_zenit;
global uniform vec3 st_horiz;
global uniform float nacht;
uniform sampler2D wolken : filter_linear_mipmap, repeat_enable;
float hash(vec3 p) { p = fract(p * 0.1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
void sky() {
	vec3 d = EYEDIR; float h = max(d.y, 0.0); vec3 c = mix(st_horiz, st_zenit, pow(h, 0.55)); float s = max(dot(d, sun_dir), 0.0); c += sun_col * (0.10 * pow(s, 6.0) + 0.5 * pow(s, 90.0) + 9.0 * smoothstep(0.99965, 0.9999, s)) * (1.0 - nacht);
	if (d.y > 0.01) { vec2 u = d.xz / (d.y + 0.16) * 0.21 + TIME * vec2(0.0011, 0.0004); float a = texture(wolken, u).r * 0.62 + texture(wolken, u * 2.7 + 0.3).r * 0.38; float w = smoothstep(0.50, 0.74, a) * smoothstep(0.02, 0.22, d.y); vec3 hell = st_horiz * 0.75 + sun_col * (0.22 + 0.4 * pow(s, 3.0)) * (1.0 - nacht) + 0.02; c = mix(c, hell * mix(1.0, 0.72, smoothstep(0.6, 0.9, a)), w * 0.85); }
	vec3 q = floor(d * 260.0); float st = step(0.9972, hash(q)) * nacht * smoothstep(0.05, 0.4, d.y); c += vec3(0.8, 0.9, 1.0) * st * 0.7; vec3 md = normalize(vec3(0.45, 0.55, -0.7)); c += vec3(0.9, 0.93, 1.0) * smoothstep(0.9993, 0.9996, dot(d, md)) * nacht * 1.6; COLOR = c;
}
