shader_type spatial;
// Kinderzeichnung, durch die man fahren kann: das Papier wellt sich, der Rand glimmt
render_mode unshaded, cull_disabled, shadows_disabled;
uniform sampler2D bild : source_color, filter_linear_mipmap_anisotropic;
global uniform float nacht;
uniform float hell = 0.85;
varying vec3 w;
void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec2 u = UV; float d = length(u - 0.5); u += 0.012 * vec2(sin(u.y * 14.0 + TIME * 2.2), cos(u.x * 12.0 - TIME * 1.9)) * (0.4 + d); u += normalize(UV - 0.5 + 1e-4) * 0.010 * sin(d * 34.0 - TIME * 4.0);
	vec3 c = texture(bild, clamp(u, 0.01, 0.99)).rgb; float r = max(abs(UV.x - 0.5), abs(UV.y - 0.5)); float g = smoothstep(0.40, 0.5, r) * (0.7 + 0.3 * sin(TIME * 2.6)); c *= mix(hell, 0.35, w.y > -30.0 ? nacht : 0.0); ALBEDO = c + g * vec3(1.0, 0.72, 0.25) * 0.9;
}
