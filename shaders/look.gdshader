// Graffiti-Look für die ganze Welt als Durchgang über das fertige Bild (scripts/game.gd, _look_bauen):
// Farbfelder im Raum färben graue Flächen, Sättigung hoch, Licht in Stufen, Schatten violett mit Raster, Sprühkorn,
// schwarze Kontur an jeder Tiefenkante. Die Figur und alles Durchsichtige werden danach gezeichnet und bleiben, wie sie sind.
shader_type spatial;
render_mode unshaded, depth_test_disabled, depth_draw_never, cull_disabled, fog_disabled, shadows_disabled;
#include "look.gdshaderinc"
uniform sampler2D bild : hint_screen_texture, filter_linear, repeat_disable;
uniform sampler2D tiefe : hint_depth_texture, filter_nearest, repeat_disable;
uniform float staerke = 1.0;   // 0 = Bild unverändert
uniform float linie = 1.0;
void vertex() { POSITION = vec4(VERTEX.xy, 1.0, 1.0); }
float h3(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float n3(vec3 p) {
	vec3 i = floor(p); vec3 q = fract(p); q = q * q * (3.0 - 2.0 * q);
	return mix(mix(mix(h3(i), h3(i + vec3(1, 0, 0)), q.x), mix(h3(i + vec3(0, 1, 0)), h3(i + vec3(1, 1, 0)), q.x), q.y),
		mix(mix(h3(i + vec3(0, 0, 1)), h3(i + vec3(1, 0, 1)), q.x), mix(h3(i + vec3(0, 1, 1)), h3(i + vec3(1, 1, 1)), q.x), q.y), q.z);
}
void fragment() {
	if (staerke < 0.0 && staerke > -1.5) discard;   // nur zum Prüfen: das Bild ohne den Durchgang
	vec2 uv = SCREEN_UV; vec2 e = max(1.0, VIEWPORT_SIZE.y / 560.0) / VIEWPORT_SIZE;
	float d0 = texture(tiefe, uv).r;
	vec4 v = INV_PROJECTION_MATRIX * vec4(vec3(uv, d0) * 2.0 - 1.0, 1.0); v.xyz /= v.w; float z = -v.z;
	vec3 w = (INV_VIEW_MATRIX * vec4(v.xyz, 1.0)).xyz; bool himmel = z > 2500.0 || d0 <= 0.0;
	// Kontur: Krümmung der Tiefe (auf ebenen Flächen null, an Kanten und Umrissen groß)
	float dx = abs(texture(tiefe, uv + vec2(e.x, 0.0)).r + texture(tiefe, uv - vec2(e.x, 0.0)).r - 2.0 * d0);
	float dy = abs(texture(tiefe, uv + vec2(0.0, e.y)).r + texture(tiefe, uv - vec2(0.0, e.y)).r - 2.0 * d0);
	float kante = smoothstep(0.035, 0.09, (dx + dy) / max(d0, 1e-7)) * smoothstep(160.0, 40.0, min(z, 160.0));
	vec3 c = texture(bild, uv).rgb;   // das fertige Bild in Bildschirmwerten
	float l = dot(c, vec3(0.299, 0.587, 0.114)); float sat = max(c.r, max(c.g, c.b)) - min(c.r, min(c.g, c.b));
	if (!himmel) {
		vec3 nrm = normalize(cross(dFdy(w), dFdx(w))); bool wand = abs(nrm.y) < 0.55;
		// Grundton: ruhige Farbfelder im Raum färben graue Flächen, Böden schwächer (dort soll die Farbe der Tricks auffallen)
		float t = n3(w * 0.07) + 0.5 * n3(w * 0.19 + 7.0);
		vec3 feld = 0.5 + 0.5 * cos(6.2832 * (t * 0.9 + vec3(0.0, 0.33, 0.67)) + 3.6);
		feld = mix(vec3(dot(feld, vec3(0.333))), feld, 1.4);
		c = mix(c, l * (0.40 + feld * 1.05), (1.0 - smoothstep(0.05, 0.32, sat)) * (wand ? 0.62 : 0.40) * staerke);
		if (wand) {   // Wände: gesprühte Farbkreise mit Nasen, einer je Feld von 4,2 m
			vec2 q = vec2(abs(nrm.x) > abs(nrm.z) ? w.z : w.x, w.y) / 4.2; vec2 id = floor(q); vec2 p = fract(q) - 0.5; float h = h3(vec3(id, 3.7));
			if (h > 0.40) {
				vec2 d = p - (vec2(h3(vec3(id, 9.1)), h3(vec3(id, 5.3))) - 0.5) * 0.24; float r = 0.20 + 0.18 * h3(vec3(id, 1.9));
				float al = smoothstep(r, r * 0.70, length(d) + (h3(floor(w * 45.0)) - 0.5) * 0.07);
				for (int i = 0; i < 3; i++) {
					float fi = float(i); float x = (h3(vec3(id, 20.0 + fi)) - 0.5) * r * 1.4; float lang = 0.10 + 0.26 * h3(vec3(id, 30.0 + fi)); float dick = 0.010 + 0.007 * h3(vec3(id, 40.0 + fi));
					float yy = d.y + sqrt(max(r * r * 0.8 - x * x, 0.0));
					if ((abs(d.x - x) < dick && yy < 0.0 && yy > -lang) || length(vec2(d.x - x, yy + lang)) < dick * 1.5) al = 1.0;
				}
				vec3 farb = clamp((0.55 + 0.45 * cos(6.2832 * (floor(h3(vec3(id, 7.7)) * 6.0) / 6.0 + vec3(0.0, 0.33, 0.67))) - 0.30) * 1.5, 0.0, 1.0);
				c = mix(c, farb * (0.42 + 0.80 * l), al * 0.80 * staerke);
			}
		}
	}
	l = dot(c, vec3(0.299, 0.587, 0.114)); c = mix(vec3(l), c, 1.0 + 0.75 * staerke);
	float ls = l * 4.0; float l2 = (floor(ls) + smoothstep(0.35, 0.65, fract(ls))) / 4.0;            // Licht in Stufen
	l2 = max(l2, 0.62 * l);                                                                          // dunkle Flächen nicht ins Schwarze drücken
	c *= mix(1.0, (l2 + 0.06) / (l + 0.06), 0.7 * staerke);
	c = mix(c, c * vec3(0.62, 0.50, 1.25) + vec3(0.05, 0.0, 0.10), smoothstep(0.38, 0.06, l) * 0.8 * staerke);   // Schatten violett
	c = mix(c, c * vec3(1.10, 1.04, 0.86), smoothstep(0.6, 0.95, l) * 0.6 * staerke);                // Lichter warm
	vec2 g = mat2(vec2(0.707, -0.707), vec2(0.707, 0.707)) * FRAGCOORD.xy / (VIEWPORT_SIZE.y / 150.0);
	c *= 1.0 - 0.30 * staerke * smoothstep(0.42, 0.14, l) * step(length(fract(g) - 0.5), 0.33);       // Raster in den Schatten
	if (!himmel) c *= 1.0 + (h3(floor(w * 38.0)) - 0.5) * 0.10 * staerke * smoothstep(30.0, 6.0, z);   // Sprühkorn
	c = mix(c, vec3(0.03, 0.02, 0.05), kante * linie * staerke);
	ALBEDO = zeig(linear(c));
	if (staerke < -1.5) ALBEDO = vec3(linie);   // nur zum Eichen: feste Ausgabe
}
