# Representative outputs

These examples demonstrate canonical shape and decision-making. Adapt them; do not force their style or layout onto unrelated requests.

## Sparse photographic idea, no aspect ratio and no boxes

Input: `雨夜里，一位穿黄色雨衣的女孩在便利店门口等车，真实手机摄影。`

Output:

```json
{"high_level_description":"A candid phone photograph of a young woman in a yellow raincoat waiting outside a neighborhood convenience store on a rainy night, framed slightly off-center with quiet urban realism.","style_description":{"aesthetics":"candid, understated, contemporary urban realism","lighting":"cool-white storefront fluorescents mixed with soft amber streetlamp pools, neutral overall white balance","photo":"handheld smartphone photograph, eye-level view, natural perspective, restrained depth of field","medium":"photograph","color_palette":["#F2C94C","#18202A","#DDE7ED","#D46B2B","#5E7180"]},"compositional_deconstruction":{"background":"A rain-darkened city sidewalk and wet asphalt road outside a small convenience store, with cool fluorescent light spilling through the glass frontage, fine rain visible against the night, subdued reflections stretched across the pavement, and an indistinct bus-stop pole farther along the curb.","elements":[{"type":"obj","desc":"Young East Asian woman waiting near the storefront, wearing a mustard-yellow hooded raincoat over dark straight-leg trousers and black waterproof shoes. Damp shoulder-length black hair frames her face beneath the lowered hood; she looks down the road with a patient, slightly tired expression, one hand holding a folded transparent umbrella and the other resting beside a small navy crossbody bag.","color_palette":["#F2C94C","#1C2530","#101419"]},{"type":"obj","desc":"Compact neighborhood convenience store frontage with clear glass doors, white metal frames, orderly shelves visible inside, a narrow illuminated canopy, and small beads of rain on the glass.","color_palette":["#EAF3F6","#B8C9D1","#2C5568"]}]}}
```

Why: no position was composition-critical, so boxes were omitted. Detailed appearance and environment remain controllable through descriptions.

## Graphic poster with exact Chinese text and boxes

Input: `做一张极简红黑爵士海报，标题“午夜蓝调”，副标题“上海 · 7月26日 · 20:00”，右下角写“LIVE AT THE DOCK”。`

Output:

```json
{"high_level_description":"A minimalist red-and-black jazz concert poster built around a sweeping abstract saxophone silhouette, strong asymmetric typography, and generous negative space.","style_description":{"aesthetics":"minimal, sophisticated, rhythmic, high-contrast editorial layout","lighting":"flat graphic contrast with a restrained metallic highlight on the central motif","medium":"graphic_design","art_style":"Swiss-influenced modernist poster design, sharp geometric alignment, screen-printed texture, condensed sans-serif typography","color_palette":["#0A0A0A","#C91522","#F2E9DA","#8A6A3B"]},"compositional_deconstruction":{"background":"A matte near-black poster field with subtle screen-print grain and a narrow crimson vertical rule near the left margin, leaving a broad open area around the central composition.","elements":[{"type":"obj","bbox":[170,430,790,850],"desc":"Large abstract saxophone silhouette sweeping diagonally upward through the center-right, reduced to a few bold crimson curves with one muted brass highlight and crisp cut-paper edges.","color_palette":["#C91522","#8A6A3B","#0A0A0A"]},{"type":"text","bbox":[90,70,360,420],"text":"午夜蓝调","desc":"Oversized ivory condensed bold sans-serif headline, vertically stacked across two balanced lines in the upper-left field, tight tracking and clean square terminals.","color_palette":["#F2E9DA"]},{"type":"text","bbox":[410,75,550,410],"text":"上海 · 7月26日 · 20:00","desc":"Small crimson medium-weight sans-serif event line, left aligned beneath the headline with generous letter spacing and a precise baseline.","color_palette":["#C91522"]},{"type":"text","bbox":[835,650,935,940],"text":"LIVE AT THE DOCK","desc":"Small uppercase ivory sans-serif venue line aligned to the lower-right margin, regular weight with wide tracking.","color_palette":["#F2E9DA"]}]}}
```

Why: the user gave explicit positional typography, so normalized YX boxes add value without requiring a canvas ratio.

## Transparent product cutout

Input: `透明背景，一只复古机械键盘，奶油白键帽，深绿色外壳，黄铜旋钮。`

Output:

```json
{"high_level_description":"A refined three-quarter product photograph of a vintage-inspired mechanical keyboard with cream keycaps, a deep green case, and a brass control knob on a transparent background.","style_description":{"aesthetics":"clean, tactile, premium industrial design","lighting":"large softbox key light from upper left with controlled edge highlights and gentle neutral fill","photo":"three-quarter product view, sharp focus across the keyboard, natural perspective, precise material rendering","medium":"photograph","color_palette":["#F1E7CE","#164A3A","#B08D57","#242622"]},"compositional_deconstruction":{"background":"transparent background","elements":[{"type":"obj","desc":"Compact vintage-inspired mechanical keyboard angled to reveal the front and right edges, with a deep forest-green aluminum case, softly rounded corners, cream sculpted keycaps carrying dark charcoal legends, a brushed brass rotary knob at the upper-right corner, and a short braided dark-green cable emerging neatly from the rear. Materials are clean and new, with restrained satin reflections and precise gaps between keys.","color_palette":["#F1E7CE","#164A3A","#B08D57","#242622"]}]}}
```

## Repairing an unsupported plain prompt

Input: `16:9, cyberpunk cat, neon, no words, negative prompt: blurry, low quality`

Output:

```json
{"high_level_description":"A sharp cinematic photograph of a solitary black cat standing alert in a narrow rain-soaked futuristic alley, surrounded by restrained cyan and magenta light without visible writing.","style_description":{"aesthetics":"moody, precise, nocturnal, high-contrast","lighting":"cyan shop-window spill from the left and magenta utility light from the right, crisp wet-surface reflections","photo":"low eye-level perspective, sharp subject focus, moderate depth of field, clean digital capture","medium":"photograph","color_palette":["#071019","#00BCD4","#D81B60","#6B7380"]},"compositional_deconstruction":{"background":"A narrow futuristic service alley at night with dark metal walls, exposed conduits, unmarked luminous panels, drifting rain, and wet pavement reflecting cyan and magenta light; every sign and panel is blank, with no letters, numerals, logos, or symbols.","elements":[{"type":"obj","desc":"Lean black domestic cat standing alone on the wet pavement, body in three-quarter profile and head turned toward the viewer. Short rain-damp fur catches narrow colored edge highlights; pale green eyes are wide and alert, ears upright, tail held in a gentle downward curve, paws fully visible and sharply defined.","color_palette":["#080A0B","#9FC8A8","#00BCD4","#D81B60"]}]}}
```

Why: the unsupported aspect ratio and negative-prompt field were removed. “No words” was expressed positively by keeping all surfaces blank.
