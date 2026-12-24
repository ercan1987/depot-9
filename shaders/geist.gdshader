shader_type spatial;
// Gespenster und Geisterpferde: durchscheinend, Rand leuchtet, unten löst sich die Gestalt in Nebel auf
render_mode unshaded, blend_mix, depth_draw_opaque, cull_back, shadows_disabled;
uniform vec3 ton : source_color = vec3(0.55, 1.0, 0.85);
uniform float unten = -0.8;
uniform float hoch = 0.7;
uniform float wogen = 0.05;
uniform float dunkel = 0.0;
instance uniform float da = 1.0;
varying float y; varying vec3 w; varying vec3 l;
void vertex() { l = VERTEX; y = (VERTEX.y - unten) / hoch; float k = wogen * (1.0 - clamp(y, 0.0, 1.0) * 0.8); VERTEX.x += sin(VERTEX.y * 5.0 + TIME * 3.0) * k; VERTEX.z += cos(VERTEX.y * 4.0 + TIME * 2.3) * k; w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec3 v = normalize(CAMERA_POSITION_WORLD - w); vec3 n = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz); float f = pow(1.0 - clamp(abs(dot(n, v)), 0.0, 1.0), 1.7); float s = 0.5 + 0.5 * sin(l.y * 9.0 - TIME * 2.6 + l.x * 4.0);
	ALBEDO = mix(ton * (0.42 + 0.95 * f + 0.10 * s) + vec3(0.10) * clamp(n.y, 0.0, 1.0), vec3(0.01, 0.03, 0.04), dunkel); ALPHA = clamp((0.40 + 0.60 * f) * smoothstep(0.0, 1.0, y) + dunkel * 0.9, 0.0, 1.0) * da;
}
