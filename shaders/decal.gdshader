shader_type spatial;
render_mode ambient_light_disabled, depth_draw_never;
#include "env.gdshaderinc"
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D light_tex : filter_linear, repeat_disable;
uniform sampler2D sun_tex : filter_linear, repeat_disable;
varying float vsun; varying vec3 wpos;
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec4 c = texture(albedo_tex, UV); vec3 l = texture(light_tex, UV2).rgb;
	ALBEDO = c.rgb; ALPHA = c.a * 0.93; EMISSION = c.rgb * bounce(l * l * light_range, wpos); vsun = texture(sun_tex, UV2).r; ROUGHNESS = 0.9;
}
void light() { if (LIGHT_IS_DIRECTIONAL) DIFFUSE_LIGHT += sun_col * vsun * ATTENUATION; else DIFFUSE_LIGHT += LIGHT_COLOR * ATTENUATION * clamp(dot(NORMAL, LIGHT), 0.0, 1.0) / 3.14159; }
