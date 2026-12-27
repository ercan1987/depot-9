// Cartoon-Look: schwarze Kontur an jeder Tiefenkante der Welt, als Viereck über das Bild (scripts/game.gd, _umriss_bauen).
// Nur Kantenpixel werden gezeichnet (schwarz), alles andere wird verworfen: das Bild bleibt sonst unberührt.
shader_type spatial;
render_mode unshaded, depth_test_disabled, depth_draw_never, cull_disabled, fog_disabled, shadows_disabled;
uniform sampler2D tiefe : hint_depth_texture, filter_nearest, repeat_disable;
uniform float dicke = 1.0;
void vertex() { POSITION = vec4(VERTEX.xy, 1.0, 1.0); }
void fragment() {
	vec2 uv = SCREEN_UV; vec2 e = dicke * max(1.0, VIEWPORT_SIZE.y / 620.0) / VIEWPORT_SIZE; float d0 = texture(tiefe, uv).r;
	vec4 v = INV_PROJECTION_MATRIX * vec4(vec3(uv, d0) * 2.0 - 1.0, 1.0); float z = -v.z / v.w;
	// Krümmung der Tiefe: auf ebenen Flächen null, an Kanten und Umrissen groß
	float dx = abs(texture(tiefe, uv + vec2(e.x, 0.0)).r + texture(tiefe, uv - vec2(e.x, 0.0)).r - 2.0 * d0);
	float dy = abs(texture(tiefe, uv + vec2(0.0, e.y)).r + texture(tiefe, uv - vec2(0.0, e.y)).r - 2.0 * d0);
	float kante = smoothstep(0.035, 0.085, (dx + dy) / max(d0, 1e-7)) * smoothstep(110.0, 35.0, min(z, 110.0));
	if (kante < 0.5) discard;
	ALBEDO = vec3(0.012, 0.010, 0.016);
}
