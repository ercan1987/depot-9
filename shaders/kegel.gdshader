shader_type spatial;
// Lichtkegel der Scheinwerfer: Kanten laufen weich aus
render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled, fog_disabled;
void fragment() { float f = abs(dot(normalize(NORMAL), normalize(VIEW))); ALBEDO = COLOR.rgb; ALPHA = COLOR.a * pow(f, 2.2); }
