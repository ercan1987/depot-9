shader_type spatial;
// Seifenblase und Glasmurmel: dünne Haut mit Regenbogenschimmer, Rand deckt stärker als die Mitte
render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;
uniform float dicke = 0.10;      // Deckkraft in der Mitte
uniform float zittern = 0.05;
uniform vec3 ton : source_color = vec3(0.75, 0.9, 1.0);
uniform float wirbel = 0.0;      // Glasmurmel: farbige Schlieren innen
instance uniform float da = 1.0;
varying vec3 w; varying vec3 l;
void vertex() { l = VERTEX; float k = sin(VERTEX.y * 4.0 + TIME * 3.1) + sin(VERTEX.x * 5.0 - TIME * 2.3) + sin(VERTEX.z * 4.4 + TIME * 2.7); VERTEX += NORMAL * k * zittern * 0.34; w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec3 v = normalize(CAMERA_POSITION_WORLD - w); vec3 n = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz); float c = clamp(dot(n, v), 0.0, 1.0); float f = pow(1.0 - c, 2.2);
	float h = c * 1.7 + n.y * 0.5 + 0.12 * sin(l.y * 6.0 + TIME); vec3 reg = 0.55 + 0.45 * cos(6.2831853 * (h + vec3(0.0, 0.33, 0.67)));
	float gl = pow(max(dot(reflect(-v, n), normalize(vec3(-0.27, 0.62, -0.74))), 0.0), 60.0) + 0.5 * pow(max(dot(reflect(-v, n), normalize(vec3(0.5, -0.3, 0.6))), 0.0), 40.0);
	float s = wirbel * smoothstep(0.35, 0.9, sin(atan(l.z, l.x) * 2.0 + l.y * 3.4)) * c; ALBEDO = mix(ton, reg, 0.55) * (0.5 + 0.8 * f) + vec3(gl) + s * vec3(0.9, 0.35, 0.1); ALPHA = clamp(dicke + 0.62 * f + gl + s * 0.45, 0.0, 0.95) * da;
}
