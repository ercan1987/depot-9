shader_type spatial;
render_mode unshaded, blend_mix, depth_draw_never, shadows_disabled, fog_disabled;
uniform float k = 0.6;
uniform vec3 ton = vec3(0.0);
void fragment() { vec2 p = UV * 2.0 - 1.0; float d = clamp(1.0 - dot(p, p), 0.0, 1.0); ALBEDO = ton; ALPHA = clamp(k * d * d, 0.0, 1.0); }
