shader_type spatial;
// Berghang: Neuschnee, gewalzte Piste, Fels und Gletschereis nach Maske gemischt; gebackenes Licht, Mondlicht, Glitzern
render_mode unshaded;
#include "env.gdshaderinc"
uniform sampler2DArray farbe : source_color, filter_linear_mipmap_anisotropic, repeat_enable;   // 0 Schnee, 1 Piste, 2 Fels, 3 Eis; a = Rauheit
uniform sampler2DArray relief : filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D maske : filter_linear_mipmap, repeat_disable;
uniform sampler2D light_tex : filter_linear, repeat_disable;
uniform sampler2D sun_tex : filter_linear, repeat_disable;
uniform sampler2D grime_tex : filter_linear_mipmap, repeat_enable;
varying vec3 wpos;
varying vec3 wn;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; wn = normalize(mat3(MODEL_MATRIX) * NORMAL); }
vec3 h3(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.xxy + p.yxx) * p.zyx); }
void fragment() {
	vec3 n0 = normalize(wn); vec3 m = texture(maske, (wpos.xz - vec2(-70.0, -158.0)) / vec2(140.0, 222.0)).rgb; vec3 V = normalize(CAMERA_POSITION_WORLD - wpos); float dist = length(CAMERA_POSITION_WORLD - wpos);
	float g = texture(grime_tex, wpos.xz * 0.031).r * 0.6 + texture(grime_tex, wpos.xz * 0.13 + 0.37).r * 0.4; float g2 = texture(grime_tex, wpos.xz * 0.47).r;
	vec4 a = texture(farbe, vec3(wpos.xz / 4.0, 0.0)); vec3 t = texture(relief, vec3(wpos.xz / 4.0, 0.0)).xyz * 2.0 - 1.0;
	float pi = clamp(m.r * 1.15 - (g - 0.5) * 0.5 * (1.0 - m.r), 0.0, 1.0);
	vec4 ap = texture(farbe, vec3(wpos.xz / 3.0, 1.0)); vec3 tp = texture(relief, vec3(wpos.xz / 3.0, 1.0)).xyz * 2.0 - 1.0; a = mix(a, ap, pi); t = mix(t, tp * vec3(1.25, 1.25, 1.0), pi);
	float ei = m.b * smoothstep(0.25, 0.7, m.b + (g2 - 0.5) * 0.7); vec4 ae = texture(farbe, vec3(wpos.xz / 5.0, 3.0)); vec3 te = texture(relief, vec3(wpos.xz / 5.0, 3.0)).xyz * 2.0 - 1.0; a = mix(a, ae, ei); t = mix(t, te, ei);
	vec3 nw = normalize(n0 + vec3(t.x, 0.0, -t.y) * (1.0 - 0.5 * ei));   // Texturachsen: u = x, v = z nach unten im Bild
	float fe = m.g;
	if (fe > 0.01) {   // Fels von der Seite aufgetragen, sonst zieht er lange Schlieren
		vec3 w = pow(abs(n0), vec3(3.0)); w /= w.x + w.y + w.z; vec4 f = texture(farbe, vec3(wpos.zy / 6.0, 2.0)) * w.x + texture(farbe, vec3(wpos.xz / 6.0, 2.0)) * w.y + texture(farbe, vec3(wpos.xy / 6.0, 2.0)) * w.z;
		vec3 fx = texture(relief, vec3(wpos.zy / 6.0, 2.0)).xyz * 2.0 - 1.0; vec3 fz = texture(relief, vec3(wpos.xy / 6.0, 2.0)).xyz * 2.0 - 1.0; vec3 fn = normalize(n0 + (vec3(0.0, -fx.y, fx.x) * w.x + vec3(fz.x, -fz.y, 0.0) * w.z) * 1.6);
		float k = smoothstep(0.30, 0.62, fe + (0.5 - f.r) * 0.45 - max(fn.y - 0.62, 0.0) * 1.3); a = mix(a, f, k); nw = normalize(mix(nw, fn, k)); fe = k;
	}
	vec3 l = texture(light_tex, UV2).rgb; l = bounce(l * l * light_range, wpos) + vec3(0.010, 0.012, 0.016);
	vec3 dom = normalize(vec3(0.0, 0.9, 0.0) + sun_dir * 0.5 + n0 * 0.6); float rel = clamp(1.0 + (dot(nw, dom) - dot(n0, dom)) * 1.1, 0.35, 1.7); float r = clamp(a.a, 0.10, 1.0); vec3 R = reflect(-V, nw); float nv = clamp(dot(nw, V), 0.0, 1.0); float fr = pow(1.0 - nv, 5.0); float f0 = 0.04;
	vec3 col = a.rgb * mix(1.0, 0.90 + 0.18 * g, 1.0 - fe); vec3 c = col * l * rel + env_sample(wpos, R, r) * (f0 + (max(1.0 - r, f0) - f0) * fr) * clamp(dot(l, vec3(1.2)), 0.0, 1.0);
	float vs = texture(sun_tex, UV2).r; float snow = (1.0 - fe) * (1.0 - ei * 0.8);
	vec3 h = normalize(V + sun_dir);
	if (vs > 0.004) {
		float nfac = clamp(1.0 + (dot(nw, sun_dir) - dot(n0, sun_dir)) * 1.5, 0.0, 1.9); float a2 = r * r; a2 *= a2; float nh = clamp(dot(nw, h), 0.0, 1.0); float d = nh * nh * (a2 - 1.0) + 1.0; float sh = skater_shadow(wpos, 0.03);
		c += sun_col * vs * sh * (col * nfac + min(a2 / (d * d), 12.0) * mix(0.03, 0.07, ei));
	}
	if (dist < 26.0 && snow > 0.1) {   // Schneekristalle: einzelne Flächen blitzen auf, wenn sie genau zur Kamera spiegeln
		float gl = 0.0;
		for (int i = 0; i < 2; i++) { float s = i == 0 ? 150.0 : 60.0; vec3 zp = wpos * s; vec3 q = h3(floor(zp)); float rund = smoothstep(0.62, 0.30, length(fract(zp) - 0.5)); vec3 kn = normalize(n0 * 0.9 + (q - 0.5) * 1.6); gl += rund * (smoothstep(0.9965, 0.9995, dot(kn, h)) * (i == 0 ? smoothstep(6.0, 1.5, dist) : smoothstep(16.0, 5.0, dist)) + smoothstep(0.9975, 0.9998, dot(kn, normalize(V + vec3(0.2, 0.9, -0.3)))) * 0.35 * float(i == 0) * smoothstep(8.0, 2.0, dist)); }
		c += (sun_col * 3.2 * vs + l * 1.2) * gl * snow;
	}
	ALBEDO = c;
}
