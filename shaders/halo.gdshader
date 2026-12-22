shader_type spatial;
render_mode unshaded, blend_add, depth_draw_never, shadows_disabled, fog_disabled, cull_disabled;
// Weicher Lichthof (ring = 0) oder Schockring (ring > 0), immer zur Kamera gedreht
instance uniform vec4 col = vec4(1.0);
instance uniform float ring = 0.0;
void vertex() { float s = length(MODEL_MATRIX[0].xyz); MODELVIEW_MATRIX = VIEW_MATRIX * mat4(INV_VIEW_MATRIX[0] * s, INV_VIEW_MATRIX[1] * s, INV_VIEW_MATRIX[2] * s, MODEL_MATRIX[3]); }
void fragment() { float r = length(UV * 2.0 - 1.0); float g = max(1.0 - r, 0.0); float k = ring > 0.0 ? smoothstep(0.16, 0.0, abs(r - 0.82)) : g * g * g; ALBEDO = col.rgb * col.a * k; }
