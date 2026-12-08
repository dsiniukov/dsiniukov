"""Validate the profile README's local assets using only the standard library.

Checks:
  * every SVG under assets/ is well-formed XML with an <svg> root and a viewBox;
  * no SVG declares a DOCTYPE/entities or contains scripts, foreign objects,
    event handlers, external references or external CSS;
  * every local image referenced from README.md exists inside the repository.

Run from the repository root: python3 .github/scripts/check_assets.py
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SVG_NS = "{http://www.w3.org/2000/svg}"
FORBIDDEN_TAGS = {"script", "foreignObject", "iframe", "embed", "object"}
EXTERNAL_CSS = re.compile(r"@import|url\(\s*['\"]?(?!#)", re.IGNORECASE)
IMAGE_REFS = (
    re.compile(r"""\b(?:src|srcset)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.IGNORECASE),
    re.compile(r"!\[[^\]]*\]\(\s*<?([^)\s>]+)"),  # inline Markdown image
    re.compile(r"^\s*\[[^\]]+\]:\s*<?(\S+?)>?(?:\s|$)", re.MULTILINE),  # reference definition
)
REMOTE = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.IGNORECASE)
IMAGE_SUFFIXES = {".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif"}


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def check_svg(path: Path) -> list[str]:
    rel = path.relative_to(ROOT)
    raw = path.read_text(encoding="utf-8")
    if re.search(r"<!DOCTYPE|<!ENTITY", raw, re.IGNORECASE):
        return [f"{rel}: DOCTYPE or entity declarations are not allowed"]
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [f"{rel}: invalid XML ({exc})"]

    errors: list[str] = []
    if root.tag != f"{SVG_NS}svg":
        errors.append(f"{rel}: root element is {root.tag!r}, expected namespaced <svg>")
    if "viewBox" not in root.attrib:
        errors.append(f"{rel}: missing viewBox, the image will not scale")

    for element in root.iter():
        name = local_name(element.tag)
        if name in FORBIDDEN_TAGS:
            errors.append(f"{rel}: forbidden element <{name}>")
        if name == "style" and EXTERNAL_CSS.search(element.text or ""):
            errors.append(f"{rel}: external CSS reference in <style>")
        for attr, value in element.attrib.items():
            attr_name = local_name(attr)
            if attr_name.lower().startswith("on"):
                errors.append(f"{rel}: event handler attribute {attr_name!r}")
            elif attr_name == "href" and not value.startswith("#"):
                errors.append(f"{rel}: external reference {value!r}")
            elif attr_name == "style" and EXTERNAL_CSS.search(value):
                errors.append(f"{rel}: external CSS reference in style attribute")
    return errors


def candidate_paths(text: str) -> list[str]:
    found: list[str] = []
    for pattern in IMAGE_REFS:
        for match in pattern.finditer(text):
            value = next(group for group in match.groups() if group is not None)
            # srcset may list several "url descriptor" pairs separated by commas.
            found.extend(part.strip().split()[0] for part in value.split(",") if part.strip())
    return found


def check_readme_refs(readme: Path) -> list[str]:
    errors: list[str] = []
    for ref in candidate_paths(readme.read_text(encoding="utf-8")):
        if REMOTE.match(ref) or ref.startswith("#"):
            continue  # remote URL, data URI, mailto or in-page anchor
        path = unquote(urlsplit(ref).path)
        if Path(path).suffix.lower() not in IMAGE_SUFFIXES:
            continue  # reference definitions can point at non-image local files
        target = (ROOT / path.lstrip("/")).resolve()
        if ROOT not in target.parents:
            errors.append(f"README.md: image path escapes the repository: {ref}")
        elif not target.is_file():
            errors.append(f"README.md: local image not found: {ref}")
    return errors


def main() -> int:
    svgs = sorted((ROOT / "assets").rglob("*.svg"))
    errors = [error for svg in svgs for error in check_svg(svg)]
    errors += check_readme_refs(ROOT / "README.md")
    for error in errors:
        print(f"error: {error}")
    status = "FAILED" if errors else "OK"
    print(f"checked {len(svgs)} SVG file(s) and README image references: {status}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
