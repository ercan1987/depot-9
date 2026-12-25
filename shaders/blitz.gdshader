shader_type spatial;
// Blitze: helle Bänder, Kern weiß, Rand farbig
render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;
uniform vec3 ton : source_color = vec3(0.45, 0.6, 1.0);
uniform float kraft = 1.0;
void fragment() { float k = 1.0 - abs(UV.x * 2.0 - 1.0); ALBEDO = (ton * k * k * 1.4 + vec3(1.0) * smoothstep(0.62, 0.95, k) * 2.6) * kraft; }
