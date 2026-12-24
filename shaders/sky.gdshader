shader_type sky;
uniform sampler2D pano : source_color, filter_linear, repeat_enable;
uniform float yaw = 0.0;
uniform float gain = 1.0;
uniform float lift = 0.0;   // auf dem Dach: Horizont absenken, damit Bäume tiefer stehen
uniform float roll = 0.0;   // Wohnring der Raumstation: der Himmel dreht sich mit der Fahrt
void sky() { vec3 d = EYEDIR; if (roll != 0.0) { float c0 = cos(roll), s0 = sin(roll); d = vec3(c0 * d.x - s0 * d.y, s0 * d.x + c0 * d.y, d.z); } float u = atan(d.z, d.x) / TAU + 0.5 + yaw; vec3 c = textureLod(pano, vec2(u, (acos(clamp(d.y, -1.0, 1.0)) - lift * 0.34 * smoothstep(1.0, -0.05, d.y)) / PI), 0.0).rgb; COLOR = c * gain; }
