shader_type spatial;
// Baumkronen aus Blattkarten: weiches Licht nach Lage in der Krone, Wind
render_mode unshaded, cull_disabled, shadows_disabled;
#include "stadt.gdshaderinc"
uniform sampler2D laub : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
varying vec3 w; varying vec3 nn; varying flat float ton;
void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; float t = TIME * 1.3 + w.x * 0.35 + w.z * 0.27; vec3 o = vec3(sin(t), 0.35 * sin(t * 1.7), cos(t * 0.8)) * 0.045 * VERTEX.y * 0.25; VERTEX += o; w += o; nn = (MODEL_MATRIX * vec4(NORMAL, 0.0)).xyz; ton = INSTANCE_CUSTOM.a; }
void fragment() {
	vec4 t = texture(laub, UV); float d = length(CAMERA_POSITION_WORLD - w); ALPHA = t.a; ALPHA_SCISSOR_THRESHOLD = mix(0.45, 0.22, clamp(d / 90.0, 0.0, 1.0)); vec3 n = normalize(nn); vec3 v = normalize(CAMERA_POSITION_WORLD - w);
	vec3 a = COLOR.rgb * t.rgb * mix(vec3(0.85, 0.95, 0.8), vec3(1.25, 1.05, 0.9), ton); float son = st_sonne(w + n * 0.5); float l = 0.35 + 0.65 * clamp(dot(n, sun_dir) * 0.6 + 0.4, 0.0, 1.0); float durch = pow(max(dot(-v, sun_dir), 0.0), 3.0) * 0.8;
	vec3 c = a * (st_ambiente(w, n) * (1.15 + 0.35 * n.y) + sun_col * son * (l + durch)); ALBEDO = st_dunst(c, w, CAMERA_POSITION_WORLD);
}
