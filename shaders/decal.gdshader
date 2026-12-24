shader_type spatial;
render_mode unshaded, depth_draw_never;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D light_tex : filter_linear, repeat_disable;
uniform sampler2D sun_tex : filter_linear, repeat_disable;
varying vec3 wpos;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; VERTEX = ring_v(VERTEX, MODEL_MATRIX); }
void fragment() {
	vec4 c = texture(albedo_tex, UV); vec3 l = texture(light_tex, UV2).rgb;
	float vsun = texture(sun_tex, UV2).r;
	ALBEDO = c.rgb * (bounce(l * l * light_range, wpos) + sun_col * vsun * (vsun > 0.004 ? skater_shadow(wpos, 0.03) : 1.0)); ALPHA = c.a * 0.93;
}
