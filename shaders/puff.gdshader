shader_type spatial;
render_mode unshaded, blend_mix, depth_draw_never, shadows_disabled, fog_disabled, cull_disabled;
// Schneestaub: zur Kamera gedrehte weiche Flocke. Frisch erzeugte Teilchen kommen im ersten Bild schwarz an und werden übersprungen
uniform sampler2D tex : source_color;
void vertex() {
	float s = length(MODEL_MATRIX[0].xyz); float c = cos(INSTANCE_CUSTOM.x); float d = sin(INSTANCE_CUSTOM.x);
	mat4 w = mat4(INV_VIEW_MATRIX[0] * s, INV_VIEW_MATRIX[1] * s, INV_VIEW_MATRIX[2] * s, MODEL_MATRIX[3]) * mat4(vec4(c, -d, 0.0, 0.0), vec4(d, c, 0.0, 0.0), vec4(0.0, 0.0, 1.0, 0.0), vec4(0.0, 0.0, 0.0, 1.0));
	MODELVIEW_MATRIX = VIEW_MATRIX * w;
}
void fragment() { vec4 t = texture(tex, UV); ALBEDO = COLOR.rgb; ALPHA = clamp(t.a * COLOR.a * step(0.05, COLOR.g), 0.0, 1.0); }
