shader_type spatial;
// Tiefenkarte für den Skaterschatten: Abstand zur Sonne als Grauwert (Gegenrechnung zur sRGB-Ausgabe)
render_mode unshaded, cull_disabled, fog_disabled;
void fragment() { ALBEDO = pow(vec3(-VERTEX.z / 5.0), vec3(2.2)); }
