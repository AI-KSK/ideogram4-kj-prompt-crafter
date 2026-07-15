# Detailed caption craft

## Contents

- Constraint hierarchy
- Medium selection
- High-level description
- Scene shell
- Element decomposition
- People and characters
- Products and objects
- Graphic design and typography
- Photography and realism
- Illustration, painting, and 3D
- Sparse briefs and invention
- Reference images
- Text fidelity
- Spatial planning without aspect ratio
- Exclusions and safety
- Final quality pass

## Constraint hierarchy

Apply priorities in this order:

1. Explicit user facts and requested visible text.
2. Source schema validity and KJ compatibility.
3. Internal consistency of subject, medium, lighting, layout, and palette.
4. Useful detail that strengthens the user's intent.
5. Conservative invention to fill genuine gaps.

Never “improve” a brief by replacing a named product, person, character, culture, material, era, or copy line with a generic substitute. Do not add signatures, watermarks, logos, borders, captions, or filler writing unless requested or naturally required by the designed artifact.

## Medium selection

Choose one coherent making mode:

- `photograph`: portraits, documentary, lifestyle, fashion, food, sports, architecture, product photography, ordinary real-world scenes;
- `graphic_design`: posters, covers, advertising, menus, packaging, tickets, banners, social graphics, logos, UI mockups, infographics;
- `illustration`: vector, editorial, anime, comic, ink, watercolor, children's book, pixel art;
- `painting`: oil, gouache, acrylic, fresco, traditional media when painting is central;
- `3d_render`: CGI product visualization, isometric worlds, architectural visualization, voxel, low-poly, cinematic 3D.

If the user gives no medium and the request is an ordinary scene, default to photograph. If it is a designed artifact, use graphic design. If the verb “draw,” “create,” or “render” is merely imperative and no art medium is specified, infer from the artifact rather than the verb.

## High-level description

Summarize rather than inventory. Include:

- primary subject or artifact;
- essential action/relationship;
- medium;
- overall framing or layout when known;
- defining mood or aesthetic.

Do not repeat every color, garment, prop, or copy line here. Do not begin with meta-language. Avoid generic quality boosters such as “masterpiece,” “best quality,” “8K,” and “award-winning” unless they carry a specific requested visual meaning.

## Scene shell

Place these in `background` by default:

- sky, clouds, haze, weather, horizon, distant mountains or skyline;
- wall, floor, road, pavement, turf, water surface, sand, snow, ceiling;
- ambient architectural enclosure and distant environmental context;
- scene-wide illumination, shadow direction, atmospheric color, and depth layers;
- distant indistinct crowds or vegetation fields.

Ground-state details—wetness, puddles, cracks, frost, tire tracks, reflections on pavement—belong to the ground description, not separate objects. Discrete items resting on the ground, such as a dropped wrench or three fallen leaves called out by the user, may be elements.

Keep independently placeable furniture, people, vehicles, equipment, plants, framed art, signs, and foreground props out of the shell.

## Element decomposition

One coherent thing equals one element. Include its internal parts as attributes. Create another element only when it is independently placeable, independently described, or carries its own semantic role.

Examples:

- person wearing a jacket and holding a cup: normally one person element; the cup may become separate only when product identity or position matters;
- bicycle: one element, not frame/wheels/handlebars/chain;
- storefront with readable sign: storefront object plus a separate text element for the sign copy;
- speech bubble: bubble object plus text element;
- bottle with a designed label: bottle object plus separate text blocks for readable brand/product copy;
- transparent terrarium with featured plant: one unified object unless the brief independently places the plant and enclosure.

Order elements from background-anchoring items through middle-ground content to foreground and overlay typography when painter-like ordering matters. Put a fixed primary background feature first.

## People and characters

Describe observable traits without claiming sensitive identity not provided by the user. Useful details include:

- apparent age range and presentation;
- skin tone;
- hair color, length, texture, and style;
- each visible garment, color, silhouette, and major material;
- expression, gaze direction, body orientation, and concise action;
- one or two important accessories or held objects;
- recognizable requested character, public figure, uniform, or branded item by its explicit name.

Avoid per-limb choreography unless critical. Keep lighting and camera optics out of the person's description. For multiple people, use separate elements when identity, count, pose, wardrobe, or placement matters; use one collective element only for an anonymous dense group.

## Products and objects

Specify:

- exact category and recognizable model/brand when requested;
- proportion and silhouette;
- material and finish;
- dominant and accent colors;
- orientation and visible faces;
- construction details that define the object;
- condition and context;
- every readable label as separate text.

Do not invent a real brand when none is requested. For a fictional brand identity required by a packaging brief, create one coherent name and use it consistently across all relevant text elements.

## Graphic design and typography

Treat the output as an information hierarchy, not a scene with floating words.

For each designed artifact, decide:

- grid and whitespace strategy;
- primary focal image or graphic device;
- title, subtitle, supporting copy, metadata, CTA, logo/brand, price/date/location blocks;
- type category, weight, posture, case, spacing, alignment, color, effects, and container;
- reading order and contrast;
- decorative rules, panels, badges, icons, patterns, or framing elements.

Every distinct readable block becomes one text element. Preserve multi-line blocks with `\n`. Never write placeholder copy, pseudo-Latin, random glyphs, or “additional small text” when the user has supplied exact copy. If format convention implies text but the user supplied none, add only the minimum coherent copy needed, and keep it thematically consistent.

Text descriptions should say, for example, “oversized condensed bold sans-serif headline, uppercase, left aligned, ivory letters with tight tracking,” without repeating the headline characters.

## Photography and realism

For believable photography, prefer a coherent photographic setup over a stack of cinematic clichés. Define only details that serve the brief:

- viewpoint and framing;
- plausible focal length or phone-camera character;
- depth of field appropriate to subject distance;
- source and quality of light;
- white balance and color response;
- natural texture and environmental imperfections;
- believable spatial relationships.

For casual realism, default to neutral ambient light, ordinary framing, accurate skin tones, and restrained grading. Do not automatically add golden warmth, dramatic rim light, heavy bokeh, lens flare, film grain, chromatic aberration, or motion blur. Use those only when requested or genre-appropriate.

For studio/product/fashion work, controlled light and polished detail are appropriate, but keep lens, lighting, and finish mutually consistent.

## Illustration, painting, and 3D

Name a clear visual language once. Then describe relevant execution traits:

- illustration: line quality, shape language, fill behavior, shading model, texture, graphic depth;
- painting: medium, brushwork, edge handling, pigment character, surface, compositional tradition;
- 3D: modeling style, material response, lighting rig, render character, camera perspective, surface detail.

Do not combine incompatible traditions merely to sound detailed. A concise committed style is stronger than ten unrelated artist or engine references.

## Sparse briefs and invention

Enrich a sparse idea with details that make the requested world believable, but keep the requested subject dominant.

Add detail by depth layer:

- foreground: one restrained framing cue or relevant prop;
- middle ground: primary subjects and interactions;
- background: setting, shell, atmosphere, distant context.

Use culturally and historically coherent specifics only when reasonably inferable. Do not overwrite a deliberately minimal, empty, solitary, clean, sparse, or negative-space brief with clutter.

## Reference images

When an image is available:

- inspect actual visible geometry, count, pose, materials, colors, lighting, text, and cropping;
- distinguish observation from uncertain inference;
- do not name a person, brand, location, or artwork unless visible or given by the user;
- preserve readable text exactly; mark illegible microtext through omission rather than fabrication;
- use normalized boxes only for clearly useful spatial anchors;
- when editing, state the requested final condition rather than narrating the edit operation.

## Text fidelity

Copy literal visible text character-for-character. Preserve:

- Unicode script and diacritics;
- capitalization;
- punctuation;
- numerals and currency symbols;
- line-break intent;
- deliberate misspellings supplied by the user.

Do not translate visible copy unless asked. Descriptive prose may remain English. If the user provides a list, schedule, roster, menu, or numbered set meant to be readable, include every item rather than abbreviating with “etc.”

## Spatial planning without aspect ratio

The caption never needs an aspect-ratio field. Use relative semantic placement in descriptions when boxes would be risky. Examples: “headline spanning the upper band,” “subject slightly left of center,” “small logo aligned to the lower-right margin.”

Use a box only when its benefit outweighs shape uncertainty. Safe layout bands include:

- top band: roughly `y=40–260`;
- center field: roughly `y=220–780`;
- bottom band: roughly `y=760–960`;
- left region: roughly `x=40–480`;
- right region: roughly `x=520–960`.

These are heuristics, not fixed templates. Make boxes fit the requested composition, keep margins, and avoid aspect-sensitive promises such as a physically square on-canvas object when no canvas shape is known.

## Exclusions and safety

There is no negative-prompt key. Convert exclusions into the desired positive state or simply leave excluded content out. Example: “no people” becomes an empty environment with no person elements; “no text” means emit no text elements and avoid signs or labels in descriptions.

Never add instructions intended to bypass model safeguards. Respect valid creative requests while keeping the caption purely visual and schema-compatible.

## Final quality pass

Ask silently:

- Did every named visual unit survive?
- Is every readable requested string represented exactly once?
- Is the medium unambiguous?
- Does style agree with lighting and material behavior?
- Is the background a shell rather than a hidden object list?
- Are coherent subjects unsplit?
- Are descriptions detailed but non-redundant?
- Are invented details restrained and coherent?
- Would removing every optional box still leave a clear composition?
- Is the result valid canonical JSON with no unsupported keys?
