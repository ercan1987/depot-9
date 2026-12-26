shader_type spatial;
// Figur im Sprühdosen-Look: die gemalte Textur, unbeleuchtet. Die Kontur hängt als nächster Durchgang daran (kontur.gdshader).
render_mode unshaded, depth_draw_always;   // ALPHA = 1 schiebt die Figur hinter den Look-Durchgang (shaders/look.gdshader): ihre gemalten Farben bleiben, wie sie sind
uniform sampler2D bild : source_color, filter_linear_mipmap_anisotropic;
uniform float hell = 1.0;
#include "look.gdshaderinc"
void fragment() { vec3 c = texture(bild, UV).rgb * hell; ALBEDO = look_an > 0.5 ? zeig(linear(c)) : c; ALPHA = 1.0; }
