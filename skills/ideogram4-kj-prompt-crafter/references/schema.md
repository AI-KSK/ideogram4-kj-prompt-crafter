# Ideogram 4 caption schema for KJNodes

## Contents

- Canonical root
- Style branches
- Composition and elements
- Bounding boxes
- Palettes and encoding
- KJ import behavior
- Failure checklist

## Canonical root

The KJ prompt output is a JSON object with only these supported top-level fields:

```json
{
  "high_level_description": "optional but strongly recommended string",
  "style_description": {},
  "compositional_deconstruction": {}
}
```

Canonical order is high-level description, style description, composition. `compositional_deconstruction` is required. Do not include `aspect_ratio`, `width`, `height`, `seed`, `steps`, `negative_prompt`, or sampler settings in this object.

## Style branches

`style_description` is optional. When present, all non-palette values are strings and exactly one branch is legal.

Photo order:

```json
{
  "aesthetics": "...",
  "lighting": "...",
  "photo": "...",
  "medium": "photograph",
  "color_palette": ["#RRGGBB"]
}
```

Non-photo order:

```json
{
  "aesthetics": "...",
  "lighting": "...",
  "medium": "graphic_design",
  "art_style": "...",
  "color_palette": ["#RRGGBB"]
}
```

`color_palette` is the only optional field inside either ordered sequence and, when present, comes last. Never use `photo` and `art_style` together.

Typical `medium` values include `photograph`, `illustration`, `3d_render`, `painting`, and `graphic_design`; the field remains a descriptive string rather than an enum enforced by the verifier.

## Composition and elements

The required object order is:

```json
{
  "background": "required string",
  "elements": []
}
```

Object element order:

```json
{"type":"obj","bbox":[0,0,1000,1000],"desc":"required description","color_palette":["#RRGGBB"]}
```

Text element order:

```json
{"type":"text","bbox":[0,0,1000,1000],"text":"literal visible text","desc":"typographic and positional description","color_palette":["#RRGGBB"]}
```

For either type, `bbox` and `color_palette` are optional. If omitted, preserve the relative order of remaining keys. `text` is exclusive to text elements. Use only `obj` and `text` as element types.

## Bounding boxes

- Coordinate space: normalized integers from 0 through 1000 on both axes.
- Origin: top-left.
- Order: `[y_min, x_min, y_max, x_max]`, not conventional XY order.
- Bounds: every value lies within 0–1000.
- Direction: `y_min < y_max` and `x_min < x_max` for useful boxes.
- Optionality: boxes may be omitted per element.

The KJ node also exposes non-standard absolute coordinates and XY order for interoperability, but the Ideogram-native output is normalized YX. Do not target the non-standard modes unless the user explicitly asks.

## Palettes and encoding

- Global palette: at most 16 entries.
- Element palette: at most 5 entries.
- Format: uppercase seven-character hex, such as `#1B1B2F`.
- Serialization: UTF-8 literals, `ensure_ascii=False`, compact separators `,` and `:` for delivery.
- Line breaks inside `text`: JSON escape `\n`.

## KJ import behavior

The current KJ node accepts a full caption object through `import_json`. In `always` mode, the imported object is authoritative. In `when empty` mode, it seeds an empty editor and then manual editor state can take over.

When KJ itself assembles a caption:

- blank high-level description is omitted;
- style is omitted when style is `none`;
- style keys are emitted in branch-specific order;
- element type is normalized to `obj` or `text`;
- per-element palettes are truncated to five colors;
- native box output uses the normalized YX convention;
- composition is always emitted with background then elements.

## Failure checklist

Reject or repair:

- Markdown fences or prose around JSON;
- unsupported root keys, especially `aspect_ratio`;
- both `photo` and `art_style`, or neither inside an included style object;
- wrong key order;
- lowercase, shorthand, non-string, or oversized palettes;
- float, string, out-of-range, reversed, or XY-ordered coordinates;
- missing background/elements;
- `text` on an object or missing literal `text` on a text element;
- duplicate visible text, paraphrased user copy, or `\uXXXX`-escaped non-ASCII output.
