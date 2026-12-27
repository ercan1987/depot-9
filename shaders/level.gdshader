shader_type spatial;
// Statische Welt: Foto-Textur x gebackenes Licht (indirekt) + Sonnenmaske mit Echtzeitschatten des Skaters
render_mode unshaded;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D toon_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;   // gemalte Fassung für den Cartoon-Look
uniform sampler2D normal_tex : hint_default_white, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D rough_tex : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform sampler2D light_tex : filter_linear, repeat_disable;
uniform sampler2D sun_tex : filter_linear, repeat_disable;
uniform sampler2D grime_tex : filter_linear_mipmap, repeat_enable;
uniform vec3 tint = vec3(1.0);
uniform float nstr = 1.0;
uniform float rmul = 1.0;
uniform float grime = 0.35;
uniform float spec = 0.5;
uniform float metal = 0.0;
uniform vec3 emit = vec3(0.0);
uniform float flick = 0.0;   // Glühbirnen: einzelne flackern
varying vec3 wpos;
varying vec3 wn;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; wn = normalize(mat3(MODEL_MATRIX) * NORMAL); VERTEX = ring_v(VERTEX, MODEL_MATRIX); }
void fragment() {
	if (flick > 0.0) {
		vec3 c0 = floor(wpos * 2.2); float h = fract(sin(dot(c0, vec3(12.98, 78.23, 37.7))) * 43758.5); float on = h < 0.07 ? 0.05 : (h < 0.16 ? step(0.35, fract(sin(floor(TIME * 9.0) * 12.9 + h * 91.0) * 437.5)) : 1.0); ALBEDO = emit * (0.25 + 0.75 * on);
	} else {
	bool ct = cartoon > 0.5;
	vec3 a = ct ? texture(toon_tex, UV).rgb : texture(albedo_tex, UV).rgb * tint;
	// große, langsame Verschmutzung gegen sichtbare Kachelung
	vec3 an = abs(wn);
	vec2 gp = an.y > 0.6 ? wpos.xz : (an.x > an.z ? wpos.zy : wpos.xy);
	float g = texture(grime_tex, gp * 0.043).r * 0.6 + texture(grime_tex, gp * 0.171 + 0.37).r * 0.4;
	a *= mix(1.0, 0.45 + 1.1 * g, ct ? 0.0 : grime);
	vec3 t = texture(normal_tex, UV).xyz * 2.0 - 1.0; t.xy *= ct ? 0.0 : nstr; t.z = sqrt(max(0.05, 1.0 - dot(t.xy, t.xy)));
	vec3 nv = normalize(TANGENT * t.x + BINORMAL * t.y + NORMAL * t.z);
	vec3 nw = normalize((INV_VIEW_MATRIX * vec4(nv, 0.0)).xyz);
	vec3 l = texture(light_tex, UV2).rgb; l = bounce(l * l * light_range, wpos) + vec3(0.02, 0.019, 0.017);
	// Reliefwirkung: Licht kommt überwiegend von oben / aus der Raummitte
	vec3 dom = normalize(vec3(0.0, 0.9, 0.0) + sun_dir * 0.5 + wn * 0.6);
	float rel = clamp(1.0 + (dot(nw, dom) - dot(wn, dom)) * 0.9, 0.35, 1.7);
	float r = clamp(texture(rough_tex, UV).g * rmul * mix(1.0, 1.35 - 0.7 * g, grime), 0.12, 1.0);
	vec3 V = blick_v(CAMERA_POSITION_WORLD, wpos);
	vec3 R = reflect(-V, nw);
	vec3 f0 = mix(vec3(0.08 * spec), a, metal);
	float fr = pow(1.0 - clamp(dot(nw, V), 0.0, 1.0), 5.0);
	vec3 F = f0 + (max(vec3(1.0 - r), f0) - f0) * fr;
	float occ = clamp(dot(l, vec3(0.333)) * mix(4.0, 3.0, outside(wpos)), 0.0, 1.0);
	vec3 c = a * (1.0 - metal) * (l * rel + gate_light(wpos, nw)) + (ct ? vec3(0.0) : env_sample(wpos, R, r) * F * occ) + emit;
	float vsun = texture(sun_tex, UV2).r;
	if (vsun > 0.004) {   // Sonne: gebackene Maske x Skaterschatten
		float nfac = clamp(1.0 + (dot(nw, sun_dir) - dot(wn, sun_dir)) * 1.3, 0.0, 1.8); vec3 h = normalize(V + sun_dir); float a2 = r * r; a2 *= a2; float nh = clamp(dot(nw, h), 0.0, 1.0); float d = nh * nh * (a2 - 1.0) + 1.0;
		c += sun_col * vsun * skater_shadow(wpos, 0.03) * (a * (1.0 - metal) * nfac + min(a2 / (d * d), 12.0) * 0.04);
	}
	ALBEDO = toon(c);
	}
}
