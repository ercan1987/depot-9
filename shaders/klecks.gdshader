// Farbklecks (scripts/farbe.gd): Zacken, lange Spritzer, Tropfen und Sprühnebel aus Zahlen, dunkler Rand, nasser Glanz.
// COLOR.rgb = Farbe, COLOR.a = Zufallszahl des Kleckses, UV = -1..1 über dem Gitter, UV2.x = Halbmesser in Metern.
shader_type spatial;
render_mode unshaded, cull_disabled;
#include "look.gdshaderinc"
varying vec4 f;
varying float gr;
void vertex() { f = COLOR; gr = UV2.x; }
float h1(float n) { return fract(sin(n * 127.1) * 43758.5453); }
float h2(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void fragment() {
	vec2 p = UV; float s = f.a * 91.7; float a = atan(p.y, p.x); float r = length(p);
	float lob = 3.0 + floor(h1(s) * 4.0) + floor(gr * 1.5);
	float rr = 0.47 + 0.09 * sin(a * lob + s) + 0.06 * sin(a * (lob * 2.0 + 1.0) - s * 2.3) + 0.035 * sin(a * (lob * 5.0 + 2.0) + s * 4.1);
	float st = pow(max(sin(a * (4.0 + floor(h1(s + 3.0) * 5.0)) + s * 5.0), 0.0), 18.0) * 0.26;   // lange Spritzer
	float d = r - rr - st;
	for (int i = 0; i < 10; i++) {   // Tropfen rundherum
		float fi = float(i); float wa = h1(s + fi * 7.3) * 6.2832; float wr = 0.60 + h1(s + fi * 3.1) * 0.30; float gz = 0.020 + h1(s + fi * 5.7) * 0.050;
		d = min(d, length(p - vec2(cos(wa), sin(wa)) * wr) - gz);
	}
	float neb = h2(floor(p * (70.0 + gr * 50.0)) + s);   // Sprühnebel am Rand
	if (d > 0.0 && !(d < 0.06 && neb > 0.62 + d * 6.0)) discard;
	vec3 c = f.rgb;
	c = mix(c, c * 0.30, smoothstep(-0.050, -0.018, d) * 0.9);                                  // dunkler Rand
	float gl = smoothstep(0.030, 0.0, abs(length(p - vec2(-0.10, 0.12)) - 0.20)) * step(0.02, p.y - p.x * 0.6) * step(d, -0.09);   // Glanzbogen
	gl += step(length(p - vec2(0.17, -0.13)), 0.030) + step(length(p - vec2(-0.22, -0.08)), 0.018);
	c = mix(c, vec3(1.0), clamp(gl, 0.0, 1.0) * 0.75);
	c *= 0.92 + 0.16 * h2(floor(p * 160.0) + s);                                                  // Korn
	ALBEDO = look_an > 0.5 ? zeig(linear(clamp(c, 0.0, 1.0))) : c;   // im Graffiti-Look genau diese Farbe, sonst wie jedes andere Material
}
