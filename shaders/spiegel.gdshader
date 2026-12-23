shader_type spatial;
// Spiegelung der Leuchten im polierten Boden: jeder Eckpunkt wird an der Bodenebene gespiegelt und entlang der Sichtlinie
// auf diese Ebene geholt. So stimmt das Bild und die Tiefe, ohne die Szene ein zweites Mal zu zeichnen.
render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled;
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap, repeat_enable;
uniform sampler2D grime_tex : filter_linear_mipmap, repeat_enable;
uniform float use_tex = 0.0;
uniform float ground = 0.0;
uniform float gain = 0.2;
uniform vec4 holes[12];      // x0, z0, x1, z1: Deckenlöcher und Teppiche ohne Spiegelung
uniform int hole_n = 0;
varying vec3 fp; varying vec3 src; varying float ok; varying vec3 col;
void vertex() {
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; vec3 c = CAMERA_POSITION_WORLD; src = w; col = COLOR.rgb; vec3 m = vec3(w.x, 2.0 * ground - w.y, w.z); float h = c.y - ground;
	ok = h > 0.05 && w.y > ground + 0.03 ? 1.0 : 0.0; vec3 p = c + (m - c) * (h / max(c.y - m.y, 0.05)); fp = p; POSITION = PROJECTION_MATRIX * VIEW_MATRIX * vec4(c + (p - c) * 0.9975, 1.0);
	if (ok < 0.5) POSITION = vec4(2.0, 2.0, 2.0, 1.0);
}
void fragment() {
	for (int i = 0; i < hole_n; i++) { vec4 h = holes[i]; if (fp.x > h.x && fp.x < h.z && fp.z > h.y && fp.z < h.w) discard; }
	float zone = abs(fp.z) > 17.1 ? sign(fp.z) : 0.0, zs = abs(src.z) > 17.1 ? sign(src.z) : 0.0; if (zone != zs) discard;
	vec3 V = CAMERA_POSITION_WORLD - fp; float d = length(V); float fr = 0.10 + 0.90 * pow(1.0 - clamp(V.y / d, 0.0, 1.0), 3.0); float far = 1.0 - smoothstep(9.0, 24.0, length(fp.xz - src.xz));
	float g = texture(grime_tex, fp.xz * 0.12).r * 0.6 + texture(grime_tex, fp.xz * 0.61).r * 0.4; vec3 e = use_tex > 0.5 ? texture(albedo_tex, UV).rgb * 1.6 : col * pow(1.0 - abs(UV.y * 2.0 - 1.0), 2.0) * smoothstep(0.0, 0.14, UV.x) * smoothstep(1.0, 0.86, UV.x);
	ALBEDO = e * gain * fr * far * smoothstep(0.75, 0.25, g);
}
