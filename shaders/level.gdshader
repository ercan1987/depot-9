shader_type spatial;
// Statische Welt: Foto-Textur x gebackenes Licht (indirekt) + Sonnenmaske mit Echtzeitschatten des Skaters
render_mode ambient_light_disabled, diffuse_lambert, specular_schlick_ggx;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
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
varying vec3 wpos;
varying vec3 wn;
varying float vsun;
varying float nfac;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; wn = normalize(mat3(MODEL_MATRIX) * NORMAL); }
void fragment() {
	vec3 a = texture(albedo_tex, UV).rgb * tint;
	// große, langsame Verschmutzung gegen sichtbare Kachelung
	vec3 an = abs(wn);
	vec2 gp = an.y > 0.6 ? wpos.xz : (an.x > an.z ? wpos.zy : wpos.xy);
	float g = texture(grime_tex, gp * 0.043).r * 0.6 + texture(grime_tex, gp * 0.171 + 0.37).r * 0.4;
	a *= mix(1.0, 0.45 + 1.1 * g, grime);
	vec3 t = texture(normal_tex, UV).xyz * 2.0 - 1.0; t.xy *= nstr; t.z = sqrt(max(0.05, 1.0 - dot(t.xy, t.xy)));
	vec3 nv = normalize(TANGENT * t.x + BINORMAL * t.y + NORMAL * t.z);
	NORMAL = nv;
	vec3 nw = normalize((INV_VIEW_MATRIX * vec4(nv, 0.0)).xyz);
	vec3 l = texture(light_tex, UV2).rgb; l = bounce(l * l * light_range, wpos) + vec3(0.02, 0.019, 0.017);
	// Reliefwirkung: Licht kommt überwiegend von oben / aus der Raummitte
	vec3 dom = normalize(vec3(0.0, 0.9, 0.0) + sun_dir * 0.5 + wn * 0.6);
	float rel = clamp(1.0 + (dot(nw, dom) - dot(wn, dom)) * 0.9, 0.35, 1.7);
	float r = clamp(texture(rough_tex, UV).g * rmul * mix(1.0, 1.35 - 0.7 * g, grime), 0.12, 1.0);
	ROUGHNESS = r; METALLIC = metal; SPECULAR = spec;
	vec3 V = normalize(CAMERA_POSITION_WORLD - wpos);
	vec3 R = reflect(-V, nw);
	vec3 f0 = mix(vec3(0.08 * spec), a, metal);
	float fr = pow(1.0 - clamp(dot(nw, V), 0.0, 1.0), 5.0);
	vec3 F = f0 + (max(vec3(1.0 - r), f0) - f0) * fr;
	float occ = clamp(dot(l, vec3(0.333)) * mix(4.0, 3.0, outside(wpos)), 0.0, 1.0);
	EMISSION = a * (1.0 - metal) * l * rel + env_sample(wpos, R, r) * F * occ + emit;
	vsun = texture(sun_tex, UV2).r;
	nfac = clamp(1.0 + (dot(nw, sun_dir) - dot(wn, sun_dir)) * 1.3, 0.0, 1.8);
	ALBEDO = a;
}
void light() {
	if (LIGHT_IS_DIRECTIONAL) {
		DIFFUSE_LIGHT += sun_col * vsun * nfac * ATTENUATION;
		vec3 h = normalize(VIEW + LIGHT); float a2 = ROUGHNESS * ROUGHNESS; a2 *= a2;
		float nh = clamp(dot(NORMAL, h), 0.0, 1.0); float d = nh * nh * (a2 - 1.0) + 1.0;
		SPECULAR_LIGHT += sun_col * vsun * ATTENUATION * min(a2 / (d * d), 12.0) * 0.04;
	} else {
		DIFFUSE_LIGHT += LIGHT_COLOR * ATTENUATION * clamp(dot(NORMAL, LIGHT), 0.0, 1.0) / 3.14159;
	}
}
