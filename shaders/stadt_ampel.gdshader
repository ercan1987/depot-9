shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled;
uniform float t = 0.0;
varying flat float ph;
void vertex() { ph = INSTANCE_CUSTOM.r * 24.0; }
void fragment() { float p = mod(t + ph, 24.0); float z = p < 9.5 ? 2.0 : (p < 12.0 ? 1.0 : 0.0); vec3 c = UV.x < 0.5 ? vec3(1.0, 0.06, 0.03) : (UV.x < 1.5 ? vec3(1.0, 0.62, 0.05) : vec3(0.05, 1.0, 0.38)); ALBEDO = c * (abs(floor(UV.x + 0.5) - z) < 0.5 ? 2.6 : 0.05); }
