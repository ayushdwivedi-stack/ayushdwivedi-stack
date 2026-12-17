"""Generate light, dark, and narrow (mobile) SVGs and README.md for the GitHub profile."""

from __future__ import annotations

import html
import json
from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CONFIG = json.loads((ROOT / "data" / "config.json").read_text(encoding="utf-8"))

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card_bg": "#11161f",
        "border": "#262c36",
        "accent": "#79c0ff",
        "accent_soft": "#388bfd",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "pill_bg": "#161b22",
        "pill_border": "#30363d",
        "grid": "#1b222c",
    },
    "light": {
        "bg": "#ffffff",
        "card_bg": "#f8fafc",
        "border": "#d0d7de",
        "accent": "#0969da",
        "accent_soft": "#54aeff",
        "text": "#1f2328",
        "muted": "#59636e",
        "pill_bg": "#f6f8fa",
        "pill_border": "#d0d7de",
        "grid": "#eaeef2",
    },
}
# Mobile narrow variant defaults to dark-neutral high-contrast palette that reads cleanly on GitHub mobile.
THEMES["narrow"] = dict(THEMES["dark"])

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def render_hero(variant: str) -> str:
    t = THEMES[variant]
    narrow = variant == "narrow"
    w = 480 if narrow else 900
    h = 210 if narrow else 220
    pad_x = 26 if narrow else 44
    name_size = 30 if narrow else 40
    sub_size = 13.5 if narrow else 16
    wrap_width = 46 if narrow else 72
    lines = textwrap.wrap(CONFIG["tagline"], width=wrap_width)[:3]

    # Subtle animated constellation nodes on the right
    cx_off = w - (95 if narrow else 155)
    cy_off = 56 if narrow else 76
    nodes = [
        (cx_off - 45, cy_off + 8, 2.8, "0s"),
        (cx_off + 12, cy_off - 18, 3.4, "0.8s"),
        (cx_off + 58, cy_off + 14, 2.5, "1.6s"),
        (cx_off - 12, cy_off + 48, 3.0, "2.2s"),
        (cx_off + 44, cy_off + 56, 2.4, "1.1s"),
    ]
    edges = [
        (nodes[0], nodes[1]),
        (nodes[1], nodes[2]),
        (nodes[0], nodes[3]),
        (nodes[1], nodes[3]),
        (nodes[3], nodes[4]),
        (nodes[2], nodes[4]),
    ]

    edge_svg = "\n  ".join(
        f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{t["accent"]}" stroke-opacity="0.22" stroke-width="1"/>'
        for a, b in edges
    )
    node_svg = "\n  ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{t["accent"]}" class="pulse" style="animation-delay:{delay}"/>'
        for x, y, r, delay in nodes
    )
    tagline_svg = "\n  ".join(
        f'<text x="{pad_x}" y="{(112 if narrow else 124) + idx * (21 if narrow else 24)}" '
        f'fill="{t["muted"]}" font-family="{SANS}" font-size="{sub_size}">{esc(line)}</text>'
        for idx, line in enumerate(lines)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(CONFIG['name'])} — {esc(CONFIG['tagline'])}">
  <title>{esc(CONFIG['name'])}</title>
  <style>
    @keyframes pulse {{ 0%, 100% {{ opacity: 0.35; }} 50% {{ opacity: 0.95; }} }}
    .pulse {{ animation: pulse 4.4s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; opacity: 0.75; }} }}
  </style>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t['bg']}" stroke="{t['border']}"/>
  <circle cx="{cx_off + 12}" cy="{cy_off + 18}" r="{58 if narrow else 82}" fill="none" stroke="{t['grid']}" stroke-width="1"/>
  <circle cx="{cx_off + 12}" cy="{cy_off + 18}" r="{34 if narrow else 48}" fill="none" stroke="{t['grid']}" stroke-width="1"/>
  {edge_svg}
  {node_svg}
  <text x="{pad_x}" y="{42 if narrow else 48}" fill="{t['accent']}" font-family="{MONO}" font-size="{11.5 if narrow else 12.5}" letter-spacing="0.8">{esc(CONFIG['handle'])}</text>
  <text x="{pad_x}" y="{80 if narrow else 90}" fill="{t['text']}" font-family="{SERIF}" font-size="{name_size}" font-weight="400">{esc(CONFIG['name'])}</text>
  {tagline_svg}
  <text x="{pad_x}" y="{h - 20}" fill="{t['muted']}" font-family="{MONO}" font-size="11.5">{esc(CONFIG['portfolioHost'])}</text>
</svg>
"""


def render_label(title: str, subtitle: str, variant: str) -> str:
    t = THEMES[variant]
    narrow = variant == "narrow"
    w = 480 if narrow else 900
    h = 44
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">
  <title>{esc(title)}</title>
  <line x1="0" y1="22" x2="{w}" y2="22" stroke="{t['border']}" stroke-width="1"/>
  <rect x="0" y="6" width="{168 if not narrow else 150}" height="32" fill="{t['bg']}"/>
  <text x="0" y="27" fill="{t['text']}" font-family="{SERIF}" font-size="{17 if narrow else 19}" font-weight="400">{esc(title)}</text>
  <rect x="{w - (150 if narrow else 190)}" y="8" width="{150 if narrow else 190}" height="28" fill="{t['bg']}"/>
  <text x="{w}" y="26" text-anchor="end" fill="{t['muted']}" font-family="{MONO}" font-size="11.5">{esc(subtitle)}</text>
</svg>
"""


def render_project(proj: dict[str, str], variant: str) -> str:
    t = THEMES[variant]
    narrow = variant == "narrow"
    w = 480 if narrow else 900
    pad_x = 22 if narrow else 28
    wrap_width = 50 if narrow else 86
    desc_lines = textwrap.wrap(proj["description"], width=wrap_width)[:3]
    h = (118 if narrow else 108) + max(0, len(desc_lines) - 2) * 20

    desc_svg = "\n  ".join(
        f'<text x="{pad_x}" y="{(74 if narrow else 68) + i * 20}" fill="{t["muted"]}" font-family="{SANS}" font-size="{13 if narrow else 14}">{esc(line)}</text>'
        for i, line in enumerate(desc_lines)
    )

    tag_text = esc(proj["tag"])
    tag_x = pad_x if narrow else w - pad_x
    tag_y = 48 if narrow else 35
    tag_anchor = "start" if narrow else "end"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(proj['title'])}">
  <title>{esc(proj['repo'])}</title>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="{t['card_bg']}" stroke="{t['border']}"/>
  <text x="{pad_x}" y="{32 if narrow else 36}" fill="{t['text']}" font-family="{SERIF}" font-size="{18 if narrow else 20}" font-weight="400">{esc(proj['title'])}</text>
  <text x="{tag_x}" y="{tag_y}" text-anchor="{tag_anchor}" fill="{t['accent']}" font-family="{MONO}" font-size="11.5">{tag_text}</text>
  {desc_svg}
</svg>
"""


def render_chip(label: str, variant: str) -> str:
    t = THEMES[variant]
    w = 176
    h = 30
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <title>{esc(label)}</title>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="15" fill="{t['pill_bg']}" stroke="{t['pill_border']}"/>
  <circle cx="16" cy="15" r="3.5" fill="{t['accent']}"/>
  <text x="28" y="19" fill="{t['text']}" font-family="{MONO}" font-size="12">{esc(label)}</text>
</svg>
"""


def render_footer(variant: str) -> str:
    t = THEMES[variant]
    narrow = variant == "narrow"
    w = 480 if narrow else 900
    h = 74
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Build with care. Ship what lasts. · {esc(CONFIG['name'])}">
  <title>{esc(CONFIG['name'])}</title>
  <line x1="0" y1="12" x2="{w}" y2="12" stroke="{t['border']}" stroke-width="1"/>
  <text x="0" y="42" fill="{t['muted']}" font-family="{SERIF}" font-style="italic" font-size="{14 if narrow else 15.5}">Build with care. Ship what lasts.</text>
  <text x="{w}" y="42" text-anchor="end" fill="{t['muted']}" font-family="{MONO}" font-size="11.5">{esc(CONFIG['name'])}</text>
</svg>
"""


def picture_tag(name: str, alt: str, has_narrow: bool = True, height: int | None = None) -> str:
    base = f"https://raw.githubusercontent.com/{CONFIG['username']}/{CONFIG['username']}/main/assets"
    narrow_src = f'<source media="(max-width: 600px)" srcset="{base}/{name}-narrow.svg">' if has_narrow else ""
    dark_src = f'<source media="(prefers-color-scheme: dark)" srcset="{base}/{name}-dark.svg">'
    size_attr = f'height="{height}"' if height else 'width="100%"'
    return f'<picture>{narrow_src}{dark_src}<img src="{base}/{name}-light.svg" alt="{esc(alt)}" {size_attr}></picture>'


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for variant in ("dark", "light", "narrow"):
        (ASSETS / f"hero-{variant}.svg").write_text(render_hero(variant), encoding="utf-8")
        (ASSETS / f"label-works-{variant}.svg").write_text(
            render_label("Selected Work", "github.com/ayushdwivedi-stack", variant),
            encoding="utf-8",
        )
        (ASSETS / f"label-oss-{variant}.svg").write_text(
            render_label("Open Source", f"{CONFIG['mergedPrCount']} merged PRs", variant),
            encoding="utf-8",
        )
        (ASSETS / f"footer-{variant}.svg").write_text(render_footer(variant), encoding="utf-8")
        for proj in CONFIG["projects"]:
            (ASSETS / f"work-{proj['slug']}-{variant}.svg").write_text(
                render_project(proj, variant), encoding="utf-8"
            )

    for variant in ("dark", "light"):
        (ASSETS / f"chip--merged-{variant}.svg").write_text(
            render_chip(f"{CONFIG['mergedPrCount']} merged PRs →", variant),
            encoding="utf-8",
        )

    project_links = "\n  ".join(
        f'<a href="https://github.com/{proj["repo"]}">{picture_tag("work-" + proj["slug"], proj["title"] + " — " + proj["description"])}</a>'
        for proj in CONFIG["projects"]
    )

    readme = f"""<!-- Generated by scripts/render.py from data/config.json. -->

<p>
  <a href="{CONFIG['portfolio']}">{picture_tag("hero", f"{CONFIG['name']} · {CONFIG['tagline']}")}</a>
</p>

Focused on backend systems, AI agents, computer vision, and developer tooling. Open to remote software engineering and AI internships.

[Portfolio]({CONFIG['portfolio']}) · [LinkedIn](https://www.linkedin.com/in/ayush-dwivedi-28a2a5323/) · [Email](mailto:ayush.patternix@gmail.com) · [Resume](https://github.com/ayushdwivedi-stack/resume/raw/main/Ayush_Dwivedi_Resume.pdf)

<p>
  {picture_tag("label-works", "Selected Work")}
</p>

<p>
  {project_links}
</p>

<p>
  {picture_tag("label-oss", "Open Source")}
</p>

Contributing across **Zulip**, **Learning Equality (Kolibri)**, **Valkey Admin**, **RedisVL**, **Flair**, **TraceRoot**, **Flisk CLI**, and **AWS Powertools** — shipping bug fixes, Redis Cluster support, test hardening, and CLI/tooling improvements.

<p>
  <a href="https://github.com/search?q=is%3Apr+author%3A{CONFIG['username']}+is%3Amerged+-user%3A{CONFIG['username']}&type=pullrequests">{picture_tag("chip--merged", f"{CONFIG['mergedPrCount']} merged PRs", has_narrow=False, height=30)}</a>
</p>

<p>
  <a href="{CONFIG['portfolio']}">{picture_tag("footer", f"Build with care. Ship what lasts. · {CONFIG['name']}")}</a>
</p>
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVGs and README.md")


if __name__ == "__main__":
    main()
