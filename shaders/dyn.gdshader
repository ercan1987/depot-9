shader_type spatial;
// Bewegliche Objekte (Skater, Board, Kisten): Umgebungslicht aus dem gebackenen Sondengitter
render_mode ambient_light_disabled, cull_disabled;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, hint_default_white, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D normal_tex : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform float has_normal = 0.0;
uniform vec4 tint : source_color = vec4(1.0);
uniform float rough = 0.8;
uniform float metal = 0.0;
uniform float cut = 0.0;
uniform float sss = 0.0;
uniform float fuzz = 0.0;
uniform vec3 emit = vec3(0.0);
uniform float cloth = 0.0;
global uniform float wind;
instance uniform float blink = 0.0;
global uniform vec3 amb_px; global uniform vec3 amb_nx; global uniform vec3 amb_py; global uniform vec3 amb_ny; global uniform vec3 amb_pz; global uniform vec3 amb_nz;
global uniform float sun_vis;
varying vec3 wpos;
void vertex() {
	if (cloth > 0.0) {   // Shirt-Saum, Ärmel und Hosenbeine flattern im Fahrtwind
		float shirt = UV.y < 0.415 ? (UV.x < 0.72 ? smoothstep(0.20, 0.385, UV.y) : 0.45) : smoothstep(0.80, 0.98, UV.y) * 0.55;
		float a = sin(TIME * 17.0 + VERTEX.x * 21.0 + VERTEX.y * 13.0) + 0.6 * sin(TIME * 27.0 + VERTEX.z * 33.0 - VERTEX.y * 17.0);
		VERTEX += NORMAL * shirt * wind * (0.009 * a + 0.010);
	}
	wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
vec3 cube(vec3 n) { vec3 q = n * n; return q.x * (n.x > 0.0 ? amb_px : amb_nx) + q.y * (n.y > 0.0 ? amb_py : amb_ny) + q.z * (n.z > 0.0 ? amb_pz : amb_nz); }
void fragment() {
	vec4 a = texture(albedo_tex, UV) * tint; if (cut > 0.0) { ALPHA = a.a; ALPHA_SCISSOR_THRESHOLD = cut; }
	vec3 nv = FRONT_FACING ? NORMAL : -NORMAL;
	if (has_normal > 0.5) { vec3 t = texture(normal_tex, UV).xyz * 2.0 - 1.0; t.z = sqrt(max(0.05, 1.0 - dot(t.xy, t.xy))); nv = normalize(TANGENT * t.x + BINORMAL * t.y + nv * t.z); }
	NORMAL = nv; vec3 nw = normalize((INV_VIEW_MATRIX * vec4(nv, 0.0)).xyz);
	vec3 V = normalize(CAMERA_POSITION_WORLD - wpos); float nvv = clamp(dot(nw, V), 0.0, 1.0); float fr = pow(1.0 - nvv, 5.0);
	vec3 amb = cube(nw); vec3 f0 = mix(vec3(0.04), a.rgb, metal);
	EMISSION = a.rgb * (1.0 - metal) * amb + env_sample(wpos, reflect(-V, nw), rough) * (f0 + (max(vec3(1.0 - rough), f0) - f0) * fr) * clamp(dot(amb, vec3(3.0)), 0.0, 1.0) + fuzz * amb * a.rgb * pow(1.0 - nvv, 3.0) * 2.0 + vec3(0.085, 0.092, 0.105) * pow(1.0 - nvv, 3.0) * (0.35 + a.rgb) + emit;
	ALBEDO = a.rgb * (1.0 - metal * 0.8); ROUGHNESS = rough;
	if (blink > 0.0 && fract(TIME * 9.0) < blink) discard;
}
void light() {
	float nl = dot(NORMAL, LIGHT);
	if (LIGHT_IS_DIRECTIONAL) {
		vec3 d = mix(vec3(clamp(nl, 0.0, 1.0)), clamp((vec3(nl) + vec3(0.45, 0.18, 0.1)) / vec3(1.45, 1.18, 1.1), 0.0, 1.0), sss);
		DIFFUSE_LIGHT += sun_col * sun_vis * ATTENUATION * d;
		vec3 h = normalize(VIEW + LIGHT); float a2 = rough * rough; a2 *= a2; float nh = clamp(dot(NORMAL, h), 0.0, 1.0); float dd = nh * nh * (a2 - 1.0) + 1.0;
		SPECULAR_LIGHT += sun_col * sun_vis * ATTENUATION * min(a2 / (dd * dd), 10.0) * 0.04 * clamp(nl * 4.0, 0.0, 1.0);
	} else DIFFUSE_LIGHT += LIGHT_COLOR * ATTENUATION * clamp(nl, 0.0, 1.0) / 3.14159;
}
