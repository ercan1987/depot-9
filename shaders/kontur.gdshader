shader_type spatial;
// Kontur als Hülle: die Figur noch einmal, entlang der Normalen aufgeblasen, nur die Rückseiten. UV2.y = Konturstärke je Punkt
// (dünn an Nase, Fingern, Haarspitzen). Die weiße Außenlinie ist dieselbe Hülle, etwas größer und in der Tiefe nach hinten
// geschoben, damit sie nur außen um die Figur steht und nicht zwischen Arm und Rumpf.
render_mode unshaded, cull_front;
uniform vec3 farbe : source_color = vec3(0.04, 0.035, 0.035);
uniform float dick = 0.0105;
uniform float plus = 0.0;
uniform float tiefe = 0.0;
void vertex() {
	VERTEX += NORMAL * (dick * UV2.y + plus);
	if (tiefe > 0.0) {
		vec4 v = MODELVIEW_MATRIX * vec4(VERTEX, 1.0);
		v.xyz += normalize(v.xyz) * tiefe;
		POSITION = PROJECTION_MATRIX * v;
	}
}
void fragment() { ALBEDO = farbe; }
