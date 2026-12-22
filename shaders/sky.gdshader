shader_type sky;
uniform sampler2D pano : source_color, filter_linear, repeat_enable;
uniform float yaw = 0.0;
uniform float gain = 1.0;
void sky() { float u = atan(EYEDIR.z, EYEDIR.x) / TAU + 0.5 + yaw; vec3 c = textureLod(pano, vec2(u, acos(clamp(EYEDIR.y, -1.0, 1.0)) / PI), 0.0).rgb; COLOR = c * gain; }
