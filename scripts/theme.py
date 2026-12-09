"""Shared palette and helpers for every SVG in this profile.

Colours follow the geekhan.com "Neuro-Synapse" brand (OKLCH tokens converted to hex)
so the profile and the website read as one system in both light and dark themes.
"""

from __future__ import annotations

from xml.sax.saxutils import escape

FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"
SERIF = "'Iowan Old Style', 'Palatino Linotype', Georgia, serif"

THEMES: dict[str, dict[str, str]] = {
    "light": {
        "bg": "#fbf9f4",
        "card": "#ffffff",
        "panel": "#f3f1ea",
        "ink": "#1c2333",
        "muted": "#5f6779",
        "faint": "#9aa1b0",
        "line": "#e4e0d6",
        "primary": "#2f62d0",
        "primary_soft": "#dfe8fb",
        "deep": "#13235a",
        "sky": "#33b6fb",
        "green": "#0fb57c",
        "green_soft": "#d5f4e8",
        "other": "#b8bcc6",
    },
    "dark": {
        "bg": "#161b29",
        "card": "#1e2434",
        "panel": "#1b2131",
        "ink": "#eef1f7",
        "muted": "#a3acbf",
        "faint": "#6d7689",
        "line": "#2b3245",
        "primary": "#6e9df2",
        "primary_soft": "#24345a",
        "deep": "#b9d3ff",
        "sky": "#93e2ff",
        "green": "#34e0a1",
        "green_soft": "#173a33",
        "other": "#5a6274",
    },
}


def t(text: str) -> str:
    """Escape text for SVG."""
    return escape(text)


def mark(x: float, y: float, size: float, c: dict[str, str], uid: str) -> str:
    """The Neuro-Synapse mark: organic left hemisphere, circuit right half, synapse core.

    Geometry is the geekhan.com favicon, drawn on a 128 unit grid.
    """
    s = size / 128
    return f"""<g transform="translate({x} {y}) scale({s:.4f})">
<defs>
<linearGradient id="{uid}l" x1="30" y1="15" x2="56" y2="113" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{c['primary']}"/><stop offset="1" stop-color="{c['deep']}"/></linearGradient>
<linearGradient id="{uid}r" x1="74" y1="15" x2="100" y2="113" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{c['sky']}"/><stop offset="1" stop-color="{c['primary']}"/></linearGradient>
<mask id="{uid}m" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">
<path fill="#fff" d="M0 0h128v128H0z"/>
<g stroke="#000" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round" fill="none">
<path d="M31.5 29.5C36 33 41 33 44 37C46 40 46 42.5 45 45.5M47 12C47 19 51 23 51 29.5M19.3 73.2C25 73 28 79.5 34 82.5C41 86 47 82.5 50 76M28.9 95.5C34 95 39 91 45 94M64 89C57 89 54 92 54 97.5C54 101 52 104 49.5 105.5"/>
<path d="M64 38H74.5L83 29.5M106 27 92 41M64 83H92M64 98H82"/>
<path d="M64 60C56 60 53 54.5 47.5 54.5C42.5 54.5 41 58.5 43 62.5C45.7 67.5 43 73 37 73S28.3 67.5 31 62.5C33 58.5 31.5 54.5 27 53.5C22.5 52.5 19 51 13 47.5M64 60H80.5V72H95.5V56L104 47.5H116" stroke-width="5"/>
</g>
<g fill="#000"><circle cx="83.5" cy="29" r="4.6"/><circle cx="91.5" cy="41.5" r="4.6"/><circle cx="93.5" cy="83" r="4.6"/><circle cx="82.5" cy="98" r="4.6"/><circle cx="64" cy="60" r="13.5"/></g>
</mask>
</defs>
<g mask="url(#{uid}m)">
<path d="M61 22C61 17.5 57.5 15 52.5 15C42 15 33 20 31.5 29.5A14 14 0 0 0 20.6 49.2A14.9 14.9 0 0 0 19.3 73.2A15.1 15.1 0 0 0 28.9 95.5C30.5 106 40 113 52 113C57.5 113 61 110.5 61 106Z" fill="url(#{uid}l)"/>
<path d="M69 17H86L109 40V88L86 111H69Z" fill="url(#{uid}r)" stroke="url(#{uid}r)" stroke-width="4" stroke-linejoin="round"/>
</g>
<circle cx="64" cy="60" r="8.6" fill="{c['green']}"/>
<circle cx="64" cy="60" r="3.4" fill="#ffffff"/>
</g>"""


def svg_open(w: int, h: int, title: str, desc: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="title desc">\n<title id="title">{t(title)}</title>\n'
        f'<desc id="desc">{t(desc)}</desc>\n'
    )
