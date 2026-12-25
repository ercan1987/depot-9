shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled, blend_add, depth_draw_never, fog_disabled;
uniform vec3 farbe : source_color = vec3(1.0, 0.6, 0.15);
void fragment() { float h = 1.0 - UV.y; float s = 0.75 + 0.25 * sin(UV.y * 90.0 + TIME * 5.0); ALBEDO = farbe * 1.3; ALPHA = clamp(pow(UV.y, 3.0) * 0.75 * s + 0.05 * h, 0.0, 1.0) * 0.8; }
