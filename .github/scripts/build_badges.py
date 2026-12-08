"""Generate the README's technology chips and contact buttons as local SVGs.

Edit STACK or CONTACTS below, then run from the repository root:

    python3 .github/scripts/build_badges.py           # write assets/stack and assets/contact
    python3 .github/scripts/build_badges.py --check   # CI: fail if the SVGs are stale

Standard library only. Label widths come from Helvetica metrics and are pinned with
SVG ``textLength``, so labels fit their chips whatever sans-serif font the viewer has.
Every colour pair must meet WCAG AA contrast (4.5:1) or the script fails.

Icons:
  * brand logos ("si:<slug>") come from Simple Icons (https://simpleicons.org, CC0-1.0),
    stored in simple_icons.json next to this script; brand marks belong to their owners;
  * outline icons ("ui:<name>") are from Lucide (https://lucide.dev), ISC License,
    Copyright (c) Lucide Contributors, except "lambda" and "sparkles", drawn for this repo.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
SIMPLE_ICONS = json.loads((Path(__file__).with_name("simple_icons.json")).read_text("utf-8"))["icons"]
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
WHITE, INK = "#FFFFFF", "#1F2328"

# slug, label, background, text colour, icon
STACK = [
    ("python", "Python", "#3572A5", WHITE, "si:python"),
    ("typescript", "TypeScript", "#2F6FB8", WHITE, "si:typescript"),
    ("sql", "SQL", "#4A5568", WHITE, "ui:database"),
    ("fastapi", "FastAPI", "#00796B", WHITE, "si:fastapi"),
    ("django", "Django", "#0C4B33", WHITE, "si:django"),
    ("flask", "Flask", "#1F2328", WHITE, "si:flask"),
    ("aiohttp", "aiohttp", "#2C5BB4", WHITE, "si:aiohttp"),
    ("sqlalchemy", "SQLAlchemy", "#B23A26", WHITE, "si:sqlalchemy"),
    ("celery", "Celery", "#37814A", WHITE, "si:celery"),
    ("react", "React", "#1F7A99", WHITE, "si:react"),
    ("vite", "Vite", "#5059D9", WHITE, "si:vite"),
    ("tailwind-css", "Tailwind CSS", "#0E7490", WHITE, "si:tailwindcss"),
    ("postgresql", "PostgreSQL", "#336791", WHITE, "si:postgresql"),
    ("redis", "Redis", "#B8312A", WHITE, "si:redis"),
    ("dynamodb", "DynamoDB", "#4053D6", WHITE, "ui:database"),
    ("rabbitmq", "RabbitMQ", "#C2410C", WHITE, "si:rabbitmq"),
    ("kafka", "Apache Kafka", "#231F20", WHITE, "si:apachekafka"),
    ("aws", "AWS", "#995C0F", WHITE, "ui:cloud"),
    ("aws-lambda", "AWS Lambda", "#A85D00", WHITE, "ui:lambda"),
    ("serverless", "Serverless", "#C2362F", WHITE, "si:serverless"),
    ("terraform", "Terraform", "#844FBA", WHITE, "si:terraform"),
    ("docker", "Docker", "#1F6FC0", WHITE, "si:docker"),
    ("kubernetes", "Kubernetes", "#326CE5", WHITE, "si:kubernetes"),
    ("nginx", "Nginx", "#007A2F", WHITE, "si:nginx"),
    ("cloudflare", "Cloudflare", "#B4580A", WHITE, "si:cloudflare"),
    ("pytorch", "PyTorch", "#C2412A", WHITE, "si:pytorch"),
    ("tensorflow", "TensorFlow", "#B85000", WHITE, "si:tensorflow"),
    ("hugging-face", "Hugging Face", "#FFD21E", INK, "si:huggingface"),
    ("numpy", "NumPy", "#013243", WHITE, "si:numpy"),
    ("spark", "Apache Spark", "#B84A16", WHITE, "si:apachespark"),
    ("llms", "LLMs", "#4A5568", WHITE, "ui:sparkles"),
    ("rag", "RAG", "#4A5568", WHITE, "ui:search"),
    ("nlp", "NLP", "#4A5568", WHITE, "ui:message"),
    ("pytest", "Pytest", "#0B6E99", WHITE, "si:pytest"),
    ("cypress", "Cypress", "#276749", WHITE, "si:cypress"),
    ("github-actions", "GitHub Actions", "#24292F", WHITE, "si:githubactions"),
]

# Outline icon bodies (24x24 viewBox, stroke-based).
OUTLINE_ICONS = {
    "github": '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
    "cloud": '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M7 8h10M7 12h6"/>',
    "lambda": '<path d="M6 3h1.5a2 2 0 0 1 1.8 1.1L17 21h2"/><path d="M11.8 10.6 5 21"/>',
    "sparkles": '<path d="M10 3l1.7 5.3L17 10l-5.3 1.7L10 17l-1.7-5.3L3 10l5.3-1.7z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
}

# slug, label, icon, background
CONTACTS = [
    ("github", "GitHub", "github", "#24292F"),
    ("linkedin", "LinkedIn", "linkedin", "#0A66C2"),
    ("website", "siniukov.com", "globe", "#24292F"),
    ("email", "dmytro@siniukov.com", "mail", "#24292F"),
]

# Helvetica advance widths (1/1000 em) for the characters the labels use.
HELVETICA = {
    " ": 278, ".": 278, "-": 333, "@": 1015, "&": 667, "/": 278,
    **dict(zip("abcdefghijklmnopqrstuvwxyz",
               [556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833,
                556, 556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500])),
    **dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
               [667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833,
                722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611])),
    **{digit: 556 for digit in "0123456789"},
}
MEDIUM_WEIGHT = 1.04  # font-weight 500 runs slightly wider than regular


def text_width(label: str, size: float) -> float:
    unknown = [ch for ch in label if ch not in HELVETICA]
    if unknown:
        raise SystemExit(f"no width for {unknown!r} in {label!r}; extend HELVETICA")
    return sum(HELVETICA[ch] for ch in label) / 1000 * size * MEDIUM_WEIGHT


def luminance(hex_colour: str) -> float:
    channels = [int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a: str, b: str) -> float:
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def fmt(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".")


def icon_group(spec: str, x: float, y: float, size: float, colour: str) -> str:
    kind, name = spec.split(":", 1)
    transform = f'transform="translate({fmt(x)} {fmt(y)}) scale({size / 24:.4f})"'
    if kind == "si":
        return f'<g {transform} fill="{colour}"><path d="{SIMPLE_ICONS[name]}"/></g>'
    if kind == "ui":
        return (f'<g {transform} fill="none" stroke="{colour}" stroke-width="2" '
                f'stroke-linecap="round" stroke-linejoin="round">{OUTLINE_ICONS[name]}</g>')
    raise SystemExit(f"unknown icon kind in {spec!r}")


def svg(width: int, height: int, radius: int, label: str, bg: str, fg: str,
        icon: str, icon_size: int, pad: int, gap: int, size: int, baseline: float) -> str:
    tw = text_width(label, size)
    text_x = pad + icon_size + gap
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">\n'
        f"  <title>{escape(label)}</title>\n"
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="{radius}" '
        f'fill="{bg}" stroke="#FFFFFF" stroke-opacity="0.12"/>\n'
        f"  {icon_group(icon, pad, (height - icon_size) / 2, icon_size, fg)}\n"
        f'  <text x="{text_x}" y="{baseline}" fill="{fg}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="500" textLength="{fmt(tw)}" lengthAdjust="spacingAndGlyphs">'
        f"{escape(label)}</text>\n"
        f"</svg>\n"
    )


def chip(label: str, bg: str, fg: str, icon: str) -> str:
    pad, icon_size, gap, size = 9, 14, 6, 14
    width = round(pad + icon_size + gap + text_width(label, size) + 10)
    return svg(width, 28, 6, label, bg, fg, icon, icon_size, pad, gap, size, 18.9)


def button(label: str, icon: str, bg: str) -> str:
    pad, icon_size, gap, size = 12, 16, 8, 14
    width = round(pad + icon_size + gap + text_width(label, size) + pad + 2)
    return svg(width, 34, 8, label, bg, WHITE, f"ui:{icon}", icon_size, pad, gap, size, 21.9)


def expected_files() -> dict[Path, str]:
    files: dict[Path, str] = {}
    for slug, label, bg, fg, icon in STACK:
        files[ROOT / "assets" / "stack" / f"{slug}.svg"] = chip(label, bg, fg, icon)
    for slug, label, icon, bg in CONTACTS:
        files[ROOT / "assets" / "contact" / f"{slug}.svg"] = button(label, icon, bg)
    return files


def check_contrast() -> list[str]:
    pairs = [(label, bg, fg) for _, label, bg, fg, _ in STACK]
    pairs += [(label, bg, WHITE) for _, label, _, bg in CONTACTS]
    return [f"{label}: contrast {contrast(bg, fg):.2f}:1 is below 4.5:1"
            for label, bg, fg in pairs if contrast(bg, fg) < 4.5]


def main(argv: list[str]) -> int:
    errors = check_contrast()
    files = expected_files()
    managed_dirs = {path.parent for path in files}
    if "--check" in argv:
        for path, content in files.items():
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                errors.append(f"{path.relative_to(ROOT)} is missing or stale")
        for directory in managed_dirs:
            for path in directory.glob("*.svg"):
                if path not in files:
                    errors.append(f"{path.relative_to(ROOT)} is not generated by this script")
    elif not errors:
        for directory in managed_dirs:
            directory.mkdir(parents=True, exist_ok=True)
            for path in directory.glob("*.svg"):
                if path not in files:
                    path.unlink()
        for path, content in files.items():
            path.write_text(content, encoding="utf-8")
    for error in errors:
        print(f"error: {error}")
    if errors:
        hint = " (run without --check to regenerate)" if "--check" in argv else ""
        print(f"badges: FAILED{hint}")
        return 1
    print(f"badges: {len(files)} SVG file(s) {'up to date' if '--check' in argv else 'written'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
