shader_type spatial;
// Figur im Sprühdosen-Look: die gemalte Textur, unbeleuchtet. Die Kontur hängt als nächster Durchgang daran (kontur.gdshader).
render_mode unshaded;
uniform sampler2D bild : source_color, filter_linear_mipmap_anisotropic;
uniform float hell = 1.0;
void fragment() { ALBEDO = texture(bild, UV).rgb * hell; }
