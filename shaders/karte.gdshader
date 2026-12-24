shader_type spatial;
// Bäume, Büsche, Gras, Efeu als Bildkarten: Licht je Pflanze in den Eckpunktfarben (rgb = Streulicht, a = Sonne), leichtes Wiegen im Wind
render_mode unshaded, cull_disabled;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float sway = 0.03;
uniform float far_soft = 0.0;
varying vec3 wpos;
void vertex() {
	wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; float h = 1.0 - UV.y;
	VERTEX.x += sin(TIME * 1.3 + wpos.x * 0.6 + wpos.z * 0.8) * sway * h * h; VERTEX.z += cos(TIME * 1.1 + wpos.z * 0.7) * sway * 0.7 * h * h; VERTEX = ring_v(VERTEX, MODEL_MATRIX);
}
void fragment() {
	vec4 a = texture(albedo_tex, UV); ALPHA = a.a; ALPHA_SCISSOR_THRESHOLD = 0.42;
	vec3 l = COLOR.rgb * COLOR.rgb * light_range; l = world > 1.5 && world < 2.5 ? bounce(l, wpos) * 1.25 + 0.03 : l * 3.0; vec3 V = normalize(CAMERA_POSITION_WORLD - wpos); float back = pow(clamp(dot(-V, sun_dir) * 0.5 + 0.5, 0.0, 1.0), 3.0);   // Gegenlicht scheint durch die Blätter
	ALBEDO = a.rgb * (l * 0.95 + sun_col * COLOR.a * (0.34 + 0.55 * back));
}
