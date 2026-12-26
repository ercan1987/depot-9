// Graffiti-Look: Solange er an ist (look_an = 1), rechnet die Umgebung mit dem Reinhard-Tonwert (Weiß 4), ohne Glow
// und ohne Farbkorrektur, weil sich dieser Weg genau umkehren lässt. Der Compatibility-Renderer nimmt ALBEDO als
// Bildschirmwert (sRGB), rechnet ihn linear, belichtet, legt die Tonwertkurve an und kodiert wieder
// (drivers/gles3/shaders/scene.glsl). zeig(d) liefert den ALBEDO-Wert, mit dem ein Material ohne Licht am Bildschirm
// genau die Farbe d (linear) zeigt: Umkehrung der Kurve, durch die Belichtung geteilt, kodiert.
global uniform float belichtung;
global uniform float look_an;
vec3 linear(vec3 s) { return mix(s / 12.92, pow((s + 0.055) / 1.055, vec3(2.4)), step(vec3(0.04045), s)); }
vec3 kodiert(vec3 l) { return mix(l * 12.92, 1.055 * pow(max(l, vec3(1e-6)), vec3(1.0 / 2.4)) - 0.055, step(vec3(0.0031308), l)); }
vec3 zeig(vec3 d) { d = clamp(d, vec3(0.0), vec3(0.985)); vec3 a = 1.0 - d; return kodiert(8.0 * (sqrt(a * a + d * 0.25) - a) / belichtung); }
