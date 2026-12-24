shader_type spatial;
render_mode unshaded, shadows_disabled, cull_disabled;
// Waldrand am Horizont: Bildstreifen, unten dunkler, mit der Entfernung im Dunst
uniform sampler2D tex : source_color, filter_linear_mipmap, repeat_enable;
uniform vec3 light = vec3(1.0);
uniform vec3 haze = vec3(0.6, 0.7, 0.8);
uniform float dist = 640.0;
varying vec3 wp;
void vertex() { wp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec4 t = texture(tex, UV); if (t.a < 0.45) discard;
	float h = 1.0 - UV.y; vec3 c = t.rgb * light * mix(0.42, 1.15, smoothstep(0.0, 0.85, h));
	ALBEDO = mix(c, haze, 1.0 - exp(-pow(distance(CAMERA_POSITION_WORLD, wp) / dist, 1.6)));
}
