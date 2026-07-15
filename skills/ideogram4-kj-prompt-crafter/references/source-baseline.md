# Source baseline and compatibility notes

## Snapshot

Checked on 2026-07-15 against these upstream repositories:

- Ideogram OSS `ideogram4`: commit `990fe1c4e950bb9e9dc90e01c0ad98ba434f83c2`, dated 2026-06-30.
- Kijai `ComfyUI-KJNodes`: commit `e27a505b3ba6ce42687fe00500deda103d9d6071`, dated 2026-07-02.

Primary files:

- <https://github.com/ideogram-oss/ideogram4/blob/main/docs/prompting.md>
- <https://github.com/ideogram-oss/ideogram4/blob/main/src/ideogram4/caption_verifier.py>
- <https://github.com/ideogram-oss/ideogram4/blob/main/src/ideogram4/magic_prompt.py>
- <https://github.com/ideogram-oss/ideogram4/blob/main/src/ideogram4/magic_prompt_system_prompts/v1.txt>
- <https://github.com/kijai/ComfyUI-KJNodes/blob/main/nodes/ideogram4_nodes.py>
- <https://github.com/kijai/ComfyUI-KJNodes/blob/main/web/js/ideogram4_prompt_builder.js>

When the user explicitly requires the latest behavior and internet access is available, check these files again before changing the schema.

## What comes directly from source

The Ideogram verifier defines:

- allowed root keys: `high_level_description`, `style_description`, `compositional_deconstruction`;
- strict branch-dependent style key order;
- strict object/text element key order;
- composition order `background`, then `elements`;
- element types `obj` and `text`;
- boxes as integer `[ymin,xmin,ymax,xmax]` on 0–1000;
- global palette cap 16 and element palette cap 5;
- uppercase `#RRGGBB` palette format;
- literal non-ASCII UTF-8 as the recommended serialization.

The KJ node source defines:

- node ID `Ideogram4PromptBuilderKJ` and display name `Ideogram 4 Prompt Builder KJ`;
- optional full-caption `import_json` input;
- compact or pretty output;
- normalized YX as native Ideogram mode;
- optional non-standard absolute and XY modes for other tools;
- optional bboxes per element;
- width and height as separate node inputs and outputs rather than caption fields;
- visual element editing, palettes, preview, and bounding-box outputs.

## Why this skill omits aspect ratio

The official open-source magic-prompt system prompt is an upstream request-generation layer. Its raw response includes an `aspect_ratio` field because the wrapper asks the LLM to plan a frame. The public final caption schema and `CaptionVerifier` do not allow that key. The current `magic_prompt.py` contains a stripping step that removes `aspect_ratio` and, by default, generated bboxes before passing the caption onward.

This skill targets the final KJ-compatible caption, so it never emits `aspect_ratio`. It also avoids asking the user for width or height. When exact geometry is unavailable, boxes remain optional.

## Difference from hosted Ideogram magic prompt

Ideogram's hosted `ideogram-4-v1` expansion runs server-side and its production prompt is not the same as the open-source system prompt. This skill is an independent source-compatible workflow, not a copy or claim of parity with the hosted proprietary prompt.

## Version-drift procedure

If upstream changes:

1. Re-read `caption_verifier.py` first; treat it as the schema authority.
2. Re-read KJ's `ideogram4_nodes.py` for assembly and import behavior.
3. Compare prompt-writing guidance in the current official `docs/prompting.md` and magic-prompt source.
4. Update `references/schema.md`, the validator, and examples together.
5. Re-run skill validation and caption tests.
