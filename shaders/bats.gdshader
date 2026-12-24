shader_type spatial;
// Fledermausschwarm: dunkle Silhouetten mit schlagenden Flügeln
render_mode unshaded, cull_disabled, shadows_disabled;
void vertex() { VERTEX *= 1.0 + INSTANCE_CUSTOM.y * 0.8; VERTEX.y += abs(VERTEX.x) * sin(TIME * (13.0 + INSTANCE_CUSTOM.x * 6.0) + INSTANCE_CUSTOM.x * 40.0) * 0.8; }
void fragment() { ALBEDO = vec3(0.012, 0.012, 0.022); }
