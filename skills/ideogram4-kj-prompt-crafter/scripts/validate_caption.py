#!/usr/bin/env python3
"""Validate and canonicalize Ideogram 4 JSON captions for KJNodes."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path
from typing import Any


ROOT_KEYS = ("high_level_description", "style_description", "compositional_deconstruction")
STYLE_PHOTO = ("aesthetics", "lighting", "photo", "medium", "color_palette")
STYLE_ART = ("aesthetics", "lighting", "medium", "art_style", "color_palette")
COMPOSITION_KEYS = ("background", "elements")
OBJ_KEYS = ("type", "bbox", "desc", "color_palette")
TEXT_KEYS = ("type", "bbox", "text", "desc", "color_palette")
HEX_RE = re.compile(r"^#[0-9A-F]{6}$")
NON_ASCII_ESCAPE_RE = re.compile(r"\\u(?:00[89a-fA-F][0-9a-fA-F]|0[1-9a-fA-F][0-9a-fA-F]{2}|[1-9a-fA-F][0-9a-fA-F]{3})")


def load_raw(path: str) -> str:
    if path == "-":
        return sys.stdin.read().lstrip("\ufeff")
    return Path(path).read_text(encoding="utf-8-sig")


def check_order(obj: dict[str, Any], expected: tuple[str, ...], path: str, issues: list[str]) -> None:
    required_order = tuple(k for k in expected if k in obj)
    present = tuple(k for k in obj if k in expected)
    if present != required_order:
        issues.append(f"{path}: key order {present!r}; expected {required_order!r}")


def check_palette(value: Any, path: str, maximum: int, issues: list[str]) -> None:
    if not isinstance(value, list):
        issues.append(f"{path}: expected a list")
        return
    if len(value) > maximum:
        issues.append(f"{path}: {len(value)} colors; maximum is {maximum}")
    for index, color in enumerate(value):
        if not isinstance(color, str) or not HEX_RE.fullmatch(color):
            issues.append(f"{path}[{index}]: expected uppercase #RRGGBB, got {color!r}")


def check_bbox(value: Any, path: str, issues: list[str]) -> None:
    if not isinstance(value, list) or len(value) != 4:
        issues.append(f"{path}: expected [ymin,xmin,ymax,xmax]")
        return
    if not all(isinstance(v, int) and not isinstance(v, bool) for v in value):
        issues.append(f"{path}: all four coordinates must be integers")
        return
    ymin, xmin, ymax, xmax = value
    if not all(0 <= v <= 1000 for v in value):
        issues.append(f"{path}: coordinates must be within 0..1000")
    if ymin >= ymax:
        issues.append(f"{path}: ymin must be less than ymax")
    if xmin >= xmax:
        issues.append(f"{path}: xmin must be less than xmax")


def validate(data: Any, raw: str | None = None) -> list[str]:
    issues: list[str] = []
    if not isinstance(data, dict):
        return ["root: expected a JSON object"]

    unknown = [k for k in data if k not in ROOT_KEYS]
    if unknown:
        issues.append(f"root: unsupported keys {unknown!r}")
    if tuple(k for k in data if k in ROOT_KEYS) != tuple(k for k in ROOT_KEYS if k in data):
        issues.append("root: expected key order high_level_description, style_description, compositional_deconstruction")

    if "high_level_description" in data and not isinstance(data["high_level_description"], str):
        issues.append("high_level_description: expected a string")

    if "style_description" in data:
        style = data["style_description"]
        if not isinstance(style, dict):
            issues.append("style_description: expected an object")
        else:
            has_photo = "photo" in style
            has_art = "art_style" in style
            if has_photo == has_art:
                issues.append("style_description: include exactly one of photo or art_style")
                expected_style = STYLE_PHOTO
            else:
                expected_style = STYLE_PHOTO if has_photo else STYLE_ART
            unknown_style = [k for k in style if k not in set(STYLE_PHOTO) | set(STYLE_ART)]
            if unknown_style:
                issues.append(f"style_description: unsupported keys {unknown_style!r}")
            required = [k for k in expected_style if k != "color_palette"]
            missing = [k for k in required if k not in style]
            if missing:
                issues.append(f"style_description: missing keys {missing!r}")
            for key in required:
                if key in style and not isinstance(style[key], str):
                    issues.append(f"style_description.{key}: expected a string")
            check_order(style, expected_style, "style_description", issues)
            if "color_palette" in style:
                check_palette(style["color_palette"], "style_description.color_palette", 16, issues)

    composition = data.get("compositional_deconstruction")
    if not isinstance(composition, dict):
        issues.append("root: compositional_deconstruction must be an object")
    else:
        unknown_comp = [k for k in composition if k not in COMPOSITION_KEYS]
        if unknown_comp:
            issues.append(f"compositional_deconstruction: unsupported keys {unknown_comp!r}")
        missing_comp = [k for k in COMPOSITION_KEYS if k not in composition]
        if missing_comp:
            issues.append(f"compositional_deconstruction: missing keys {missing_comp!r}")
        check_order(composition, COMPOSITION_KEYS, "compositional_deconstruction", issues)
        if "background" in composition and not isinstance(composition["background"], str):
            issues.append("compositional_deconstruction.background: expected a string")
        elements = composition.get("elements")
        if not isinstance(elements, list):
            issues.append("compositional_deconstruction.elements: expected a list")
        else:
            for index, element in enumerate(elements):
                path = f"elements[{index}]"
                if not isinstance(element, dict):
                    issues.append(f"{path}: expected an object")
                    continue
                kind = element.get("type")
                if kind not in ("obj", "text"):
                    issues.append(f"{path}.type: expected 'obj' or 'text'")
                    expected_element = OBJ_KEYS
                else:
                    expected_element = TEXT_KEYS if kind == "text" else OBJ_KEYS
                unknown_element = [k for k in element if k not in expected_element]
                if unknown_element:
                    issues.append(f"{path}: unsupported keys {unknown_element!r}")
                required_element = ("type", "desc") if kind == "obj" else ("type", "text", "desc")
                missing_element = [k for k in required_element if k not in element]
                if missing_element:
                    issues.append(f"{path}: missing keys {missing_element!r}")
                if "desc" in element and not isinstance(element["desc"], str):
                    issues.append(f"{path}.desc: expected a string")
                if kind == "text" and "text" in element and not isinstance(element["text"], str):
                    issues.append(f"{path}.text: expected a string")
                check_order(element, expected_element, path, issues)
                if "bbox" in element:
                    check_bbox(element["bbox"], f"{path}.bbox", issues)
                if "color_palette" in element:
                    check_palette(element["color_palette"], f"{path}.color_palette", 5, issues)

    if raw and NON_ASCII_ESCAPE_RE.search(raw) and not any(ord(ch) > 127 for ch in raw):
        issues.append("raw JSON: non-ASCII text appears escaped; serialize with ensure_ascii=False")
    return issues


def ordered_subset(obj: dict[str, Any], keys: tuple[str, ...]) -> OrderedDict[str, Any]:
    return OrderedDict((key, obj[key]) for key in keys if key in obj)


def canonicalize(data: dict[str, Any]) -> OrderedDict[str, Any]:
    result: OrderedDict[str, Any] = OrderedDict()
    if "high_level_description" in data:
        result["high_level_description"] = data["high_level_description"]
    if isinstance(data.get("style_description"), dict):
        style = data["style_description"]
        style_order = STYLE_PHOTO if "photo" in style else STYLE_ART
        cleaned_style = ordered_subset(style, style_order)
        if isinstance(cleaned_style.get("color_palette"), list):
            cleaned_style["color_palette"] = [c.upper() if isinstance(c, str) else c for c in cleaned_style["color_palette"]]
        result["style_description"] = cleaned_style
    composition = data.get("compositional_deconstruction")
    if isinstance(composition, dict):
        cleaned_comp: OrderedDict[str, Any] = OrderedDict()
        if "background" in composition:
            cleaned_comp["background"] = composition["background"]
        elements = composition.get("elements")
        if isinstance(elements, list):
            cleaned_elements: list[Any] = []
            for element in elements:
                if not isinstance(element, dict):
                    cleaned_elements.append(element)
                    continue
                order = TEXT_KEYS if element.get("type") == "text" else OBJ_KEYS
                cleaned = ordered_subset(element, order)
                if isinstance(cleaned.get("color_palette"), list):
                    cleaned["color_palette"] = [c.upper() if isinstance(c, str) else c for c in cleaned["color_palette"]]
                cleaned_elements.append(cleaned)
            cleaned_comp["elements"] = cleaned_elements
        result["compositional_deconstruction"] = cleaned_comp
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default="-", help="JSON file path, or - for stdin")
    parser.add_argument("--canonicalize", action="store_true", help="emit canonical compact JSON after validation")
    parser.add_argument("--pretty", action="store_true", help="pretty-print canonical JSON")
    args = parser.parse_args()

    try:
        raw = load_raw(args.path)
        data = json.loads(raw)
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    if args.canonicalize and isinstance(data, dict):
        data = canonicalize(data)
        raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))

    issues = validate(data, raw)
    if issues:
        for issue in issues:
            print(f"ERROR: {issue}", file=sys.stderr)
        return 1

    if args.canonicalize:
        if args.pretty:
            print(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            print(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    else:
        print("OK: caption matches the Ideogram 4 KJ schema")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
