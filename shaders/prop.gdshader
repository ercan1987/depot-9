shader_type spatial;
// Requisiten: Licht steckt in den Eckpunktfarben (rgb = indirekt, a = Sonne)
render_mode unshaded, cull_disabled;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D normal_tex : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform sampler2D arm_tex : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform float has_normal = 1.0;
uniform float has_arm = 1.0;
uniform vec3 emit = vec3(0.0);
varying vec3 wpos; varying float vsun; varying vec3 wn;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; wn = normalize(mat3(MODEL_MATRIX) * NORMAL); VERTEX = ring_v(VERTEX, MODEL_MATRIX); }
void fragment() {
	vec4 a = texture(albedo_tex, UV, cartoon * 3.5); /* Cartoon: unscharf gelesen = flache Farbe */ vec3 nv = NORMAL;
	if (has_normal > 0.5) { vec3 t = texture(normal_tex, UV).xyz * 2.0 - 1.0; t.z = sqrt(max(0.05, 1.0 - dot(t.xy, t.xy))); nv = normalize(TANGENT * t.x + BINORMAL * t.y + NORMAL * t.z); }
	vec3 nw = normalize((INV_VIEW_MATRIX * vec4(nv, 0.0)).xyz);
	vec3 arm = has_arm > 0.5 ? texture(arm_tex, UV).rgb : vec3(1.0, 0.8, 0.0);
	vec3 l = bounce(COLOR.rgb * COLOR.rgb * light_range, wpos); float r = clamp(arm.g, 0.15, 1.0), m = arm.b;
	float rel = clamp(1.0 + dot(nw - wn, vec3(0.0, 0.8, 0.0) + sun_dir * 0.4), 0.4, 1.6);
	vec3 V = blick_v(CAMERA_POSITION_WORLD, wpos); vec3 f0 = mix(vec3(0.04), a.rgb, m); float fr = pow(1.0 - clamp(dot(nw, V), 0.0, 1.0), 5.0);
	vec3 c = a.rgb * (1.0 - m) * (l * rel + gate_light(wpos, nw)) * mix(1.0, arm.r, 0.6) + env_sample(wpos, reflect(-V, nw), r) * (f0 + (max(vec3(1.0 - r), f0) - f0) * fr) * clamp(dot(l, vec3(4.0)), 0.0, 1.0) + emit * a.rgb;
	ALBEDO = toon(c + (vsun > 0.004 ? a.rgb * (1.0 - m * 0.8) * sun_col * vsun * skater_shadow(wpos, 0.03) : vec3(0.0)));
}
