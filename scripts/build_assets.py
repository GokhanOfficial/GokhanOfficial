#!/usr/bin/env python3
"""Render the static profile artwork (hero + project covers) for light and dark themes.

    python3 scripts/build_assets.py

Writes into assets/. Re-run after editing copy or palette in this file or theme.py.
"""

from __future__ import annotations

from pathlib import Path

from theme import FONT, MONO, SERIF, THEMES, mark, svg_open, t

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

NAME = "Gökhan Tekyıldırım"
HANDLE = "GokhanOfficial"
EYEBROW = "SOFTWARE DEVELOPER  ·  MEDICAL INTERN"
TAGLINE = "Where medicine meets code."
PILLARS = ["RUST · GO · TYPESCRIPT", "LLMS & HEALTH AI", "SELF-HOSTED TOOLS"]
SINCE = "BUILDING SINCE 2018"
TITLE = f"{NAME} — software developer and medical intern"
DESC = (
    "Where medicine meets code. Software developer since 2018 and medical intern: "
    "Rust, Go and TypeScript, LLMs and health AI, self-hosted tools. Sivas, Türkiye."
)


# ── signal motifs ──────────────────────────────────────────────────────────


def action_potentials(x0: float, x1: float, y: float, peaks: list[float], h: float) -> str:
    """A resting baseline with neuron spikes: small dip, sharp depolarisation, overshoot, recovery."""
    d = [f"M{x0} {y}"]
    for p in peaks:
        d.append(
            f"L{p - 8} {y} Q{p - 4} {y + 5} {p} {y + 2} L{p + 5} {y - h} L{p + 11} {y + h * 0.22:.1f} "
            f"Q{p + 20} {y + h * 0.28:.1f} {p + 34} {y}"
        )
    d.append(f"L{x1} {y}")
    return " ".join(d)


def clock(x0: float, x1: float, y: float, period: float, h: float) -> str:
    d = [f"M{x0} {y}"]
    x, high = x0 + period / 4, False
    while x < x1:
        d.append(f"H{x:.1f} V{y - h if not high else y}")
        high = not high
        x += period / 2
    d.append(f"H{x1}" + ("" if not high else f" V{y}"))
    return " ".join(d)


def signal_band(c: dict, cx: float, core_y: float, y: float, left: float, right: float, peaks: list[float], h: float, label_y: float, small: bool = False) -> str:
    fs = 14 if small else 11
    return f"""<path d="M{cx} {core_y} V{y - 12}" stroke="{c['faint']}" stroke-width="1.4" stroke-dasharray="3 5"/>
<path d="{action_potentials(left, cx - 16, y, peaks, h)}" fill="none" stroke="{c['green']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{clock(cx + 16, right, y, 34 if small else 38, h * 0.42)}" fill="none" stroke="{c['primary']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="{cx}" cy="{y}" r="9" fill="{c['bg']}" stroke="{c['green']}" stroke-width="2"/>
<circle cx="{cx}" cy="{y}" r="3.4" fill="{c['green']}"/>
<text x="{left}" y="{label_y}" font-family="{MONO}" font-size="{fs}" fill="{c['faint']}" letter-spacing="1.2">ACTION POTENTIAL</text>
<text x="{right}" y="{label_y}" font-family="{MONO}" font-size="{fs}" fill="{c['faint']}" letter-spacing="1.2" text-anchor="end">CLOCK SIGNAL</text>"""


def rings(c: dict, cx: float, cy: float, radii: list[float]) -> str:
    out = []
    for i, r in enumerate(radii):
        dash = ' stroke-dasharray="2 7"' if i == len(radii) - 1 else ""
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c["line"]}" stroke-width="1.3"{dash}/>')
    return "\n".join(out)


# ── hero ───────────────────────────────────────────────────────────────────


def hero(c: dict, uid: str) -> str:
    W, H = 1200, 420
    cx, msize, my = 968, 112, 112
    mx = cx - msize * 64 / 128
    core_y = my + msize * 60 / 128
    s = svg_open(W, H, TITLE, DESC)
    s += f"""<rect width="{W}" height="{H}" rx="26" fill="{c['bg']}"/>
<rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="25.25" fill="none" stroke="{c['line']}" stroke-width="1.5"/>
{rings(c, cx, core_y, [74, 104, 136])}
<g font-family="{FONT}">
{mark(36, 30, 36, c, uid + 'a')}
<text x="82" y="55" font-size="19" font-weight="700" fill="{c['ink']}">{HANDLE}</text>
<text x="1164" y="55" font-size="13" font-weight="600" fill="{c['muted']}" text-anchor="end" letter-spacing="1.8">SIVAS, TÜRKİYE</text>
<text x="39" y="150" font-size="15" font-weight="700" fill="{c['primary']}" letter-spacing="2.4">{t(EYEBROW)}</text>
<text x="34" y="236" font-size="70" font-weight="750" fill="{c['ink']}" letter-spacing="-2.6">{t(NAME)}<tspan fill="{c['green']}">.</tspan></text>
<text x="38" y="284" font-family="{SERIF}" font-style="italic" font-size="27" fill="{c['muted']}">{t(TAGLINE)}</text>
{mark(mx, my, msize, c, uid + 'b')}
{signal_band(c, cx, my + msize * 0.82, 292, 790, 1150, [826, 900], 46, 322)}
<path d="M36 350H1164" stroke="{c['line']}" stroke-width="1.2"/>
<text x="40" y="386" font-size="14" font-weight="600" fill="{c['muted']}" letter-spacing="1.6">{t(PILLARS[0])}</text>
<text x="318" y="386" font-size="14" font-weight="600" fill="{c['muted']}" letter-spacing="1.6">{t(PILLARS[1])}</text>
<text x="536" y="386" font-size="14" font-weight="600" fill="{c['muted']}" letter-spacing="1.6">{t(PILLARS[2])}</text>
<text x="1164" y="386" font-size="14" font-weight="700" fill="{c['primary']}" letter-spacing="1.6" text-anchor="end">{t(SINCE)}</text>
</g>
</svg>
"""
    return s


def hero_mobile(c: dict, uid: str) -> str:
    W, H = 640, 660
    cx, msize, my = 320, 92, 352
    mx = cx - msize * 64 / 128
    core_y = my + msize * 60 / 128
    first, last = NAME.split(" ", 1)
    s = svg_open(W, H, TITLE, DESC)
    s += f"""<rect width="{W}" height="{H}" rx="24" fill="{c['bg']}"/>
<rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="23.25" fill="none" stroke="{c['line']}" stroke-width="1.5"/>
{rings(c, cx, core_y, [62, 90])}
<g font-family="{FONT}">
{mark(30, 28, 34, c, uid + 'a')}
<text x="74" y="52" font-size="19" font-weight="700" fill="{c['ink']}">{HANDLE}</text>
<text x="610" y="52" font-size="13" font-weight="600" fill="{c['muted']}" text-anchor="end" letter-spacing="1.6">SIVAS, TR</text>
<text x="33" y="134" font-size="15" font-weight="700" fill="{c['primary']}" letter-spacing="2.2">DEVELOPER  ·  MEDICAL INTERN</text>
<text x="29" y="208" font-size="68" font-weight="750" fill="{c['ink']}" letter-spacing="-2.4">{t(first)}</text>
<text x="29" y="276" font-size="68" font-weight="750" fill="{c['ink']}" letter-spacing="-2.4">{t(last)}<tspan fill="{c['green']}">.</tspan></text>
<text x="32" y="322" font-family="{SERIF}" font-style="italic" font-size="25" fill="{c['muted']}">{t(TAGLINE)}</text>
{mark(mx, my, msize, c, uid + 'b')}
{signal_band(c, cx, my + msize * 0.82, 498, 34, 606, [76, 176], 44, 536, small=True)}
<path d="M30 562H610" stroke="{c['line']}" stroke-width="1.2"/>
<text x="32" y="596" font-size="16" font-weight="600" fill="{c['muted']}" letter-spacing="1.4">{t(PILLARS[0])}</text>
<text x="608" y="596" font-size="16" font-weight="600" fill="{c['muted']}" letter-spacing="1.4" text-anchor="end">{t(PILLARS[1])}</text>
<text x="32" y="624" font-size="16" font-weight="600" fill="{c['muted']}" letter-spacing="1.4">{t(PILLARS[2])}</text>
<text x="608" y="624" font-size="16" font-weight="700" fill="{c['primary']}" letter-spacing="1.4" text-anchor="end">SINCE 2018</text>
</g>
</svg>
"""
    return s


# ── project covers (580 × 250) ─────────────────────────────────────────────

CW, CH = 580, 250


def cover_frame(c: dict, title: str, desc: str, body: str) -> str:
    return (
        svg_open(CW, CH, title, desc)
        + f"""<rect width="{CW}" height="{CH}" rx="18" fill="{c['card']}"/>
<rect x="0.75" y="0.75" width="{CW - 1.5}" height="{CH - 1.5}" rx="17.25" fill="none" stroke="{c['line']}" stroke-width="1.5"/>
<g font-family="{FONT}">
{body}
</g>
</svg>
"""
    )


def file_tile(c: dict, x: float, y: float, label: str, accent: str) -> str:
    ink = "#ffffff" if c is THEMES["light"] else c["bg"]
    return f"""<g transform="translate({x} {y})">
<path d="M0 8Q0 0 8 0H40L58 18V70Q58 78 50 78H8Q0 78 0 70Z" fill="{c['card']}" stroke="{c['line']}" stroke-width="1.5"/>
<path d="M40 0V12Q40 18 46 18H58" fill="none" stroke="{c['line']}" stroke-width="1.5"/>
<rect x="9" y="50" width="40" height="17" rx="5" fill="{accent}"/>
<text x="29" y="62.5" font-family="{MONO}" font-size="10" font-weight="700" fill="{ink}" text-anchor="middle">{label}</text>
<path d="M10 28H34M10 37H44" stroke="{c['line']}" stroke-width="3" stroke-linecap="round"/>
</g>"""


def cover_distilla(c: dict) -> str:
    tiles = "\n".join(
        file_tile(c, x, y, lab, col)
        for x, y, lab, col in [
            (46, 34, "PDF", c["primary"]),
            (118, 52, "DOCX", c["deep"] if c is THEMES["light"] else c["primary"]),
            (46, 136, "MP3", c["green"]),
            (118, 150, "MP4", c["sky"] if c is THEMES["dark"] else "#1a6ce6"),
        ]
    )
    flows = "\n".join(
        f'<path d="M{x0} {y0}C{x0 + 40} {y0} 226 {124} 256 {124}" fill="none" stroke="{c["faint"]}" stroke-width="1.4" stroke-dasharray="3 5"/>'
        for x0, y0 in [(106, 74), (178, 92), (106, 176), (178, 190)]
    )
    flask = f"""<g transform="translate(256 62)">
<path d="M18 0H46M24 0V40L2 98Q-2 112 12 112H52Q66 112 62 98L40 40V0" fill="{c['card']}" stroke="{c['ink']}" stroke-width="2" stroke-linejoin="round"/>
<path d="M10 82L54 82L61 100Q63 108 54 108H10Q1 108 3 100Z" fill="{c['green']}" opacity="0.85"/>
<circle cx="24" cy="94" r="3" fill="{c['card']}" opacity="0.8"/><circle cx="38" cy="99" r="2" fill="{c['card']}" opacity="0.8"/>
<path d="M32 122C29 127 29 131 32 133C35 131 35 127 32 122Z" fill="{c['green']}"/>
</g>"""
    doc = f"""<g transform="translate(370 34)">
<rect width="168" height="182" rx="14" fill="{c['panel']}" stroke="{c['line']}" stroke-width="1.5"/>
<text x="18" y="34" font-family="{MONO}" font-size="15" font-weight="700" fill="{c['primary']}"># notes.md</text>
<path d="M18 58H140M18 76H124M18 94H146" stroke="{c['faint']}" stroke-width="5" stroke-linecap="round" opacity="0.55"/>
<text x="18" y="126" font-family="{MONO}" font-size="13" fill="{c['muted']}">## summary</text>
<path d="M18 146H110M18 164H132" stroke="{c['faint']}" stroke-width="5" stroke-linecap="round" opacity="0.55"/>
<text x="150" y="168" font-family="{SERIF}" font-style="italic" font-size="20" fill="{c['green']}" text-anchor="end">∑</text>
</g>
<path d="M332 124H360" stroke="{c['primary']}" stroke-width="2" stroke-linecap="round"/>
<path d="M354 118L361 124L354 130" fill="none" stroke="{c['primary']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>"""
    return cover_frame(c, "Distilla", "Documents, audio and video distilled into clean Markdown.", flows + tiles + flask + doc)


def cover_gokupper(c: dict) -> str:
    rack = "\n".join(
        f"""<rect x="48" y="{y}" width="132" height="38" rx="9" fill="{c['panel']}" stroke="{c['line']}" stroke-width="1.5"/>
<circle cx="66" cy="{y + 19}" r="4" fill="{c['green']}"/><circle cx="80" cy="{y + 19}" r="4" fill="{c['line']}"/>
<path d="M120 {y + 19}H166" stroke="{c['faint']}" stroke-width="3" stroke-linecap="round" opacity="0.6"/>"""
        for y in (62, 106, 150)
    )
    rack += f'<text x="114" y="214" font-family="{MONO}" font-size="13" fill="{c["faint"]}" text-anchor="middle" letter-spacing="1">DOCKER HOST</text>'
    packets = "\n".join(
        f'<rect x="{x}" y="119" width="12" height="12" rx="3" fill="{c["primary"]}" opacity="{o}"/>' for x, o in [(204, 0.35), (226, 0.6), (330, 0.85), (352, 1)]
    )
    lock = f"""<path d="M196 125H392" stroke="{c['line']}" stroke-width="2"/>
{packets}
<g transform="translate(270 98)">
<rect x="0" y="16" width="38" height="32" rx="8" fill="{c['ink']}"/>
<path d="M8 16V10Q8 0 19 0Q30 0 30 10V16" fill="none" stroke="{c['ink']}" stroke-width="4"/>
<circle cx="19" cy="30" r="4" fill="{c['card']}"/><path d="M19 32V40" stroke="{c['card']}" stroke-width="3" stroke-linecap="round"/>
</g>
<text x="289" y="172" font-family="{MONO}" font-size="13" fill="{c['muted']}" text-anchor="middle">sha256 · encrypted</text>"""
    cloud = f"""<path d="M430 150Q404 150 404 126Q404 104 428 101Q434 74 462 74Q488 74 496 98Q526 98 528 124Q530 150 502 150Z" fill="{c['primary_soft']}" stroke="{c['primary']}" stroke-width="2" stroke-linejoin="round"/>
<circle cx="466" cy="122" r="15" fill="{c['green']}"/>
<path d="M459 122L464 127L473 117" fill="none" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="420" y="170" width="92" height="26" rx="13" fill="{c['panel']}" stroke="{c['line']}" stroke-width="1.5"/>
<text x="466" y="187" font-family="{MONO}" font-size="13" fill="{c['ink']}" text-anchor="middle">latest.json</text>"""
    return cover_frame(c, "Gokupper", "Docker host backups streamed, checksummed and encrypted to a remote.", rack + lock + cloud)


def cover_calorix(c: dict) -> str:
    # left: a plate inside a camera scan frame, tagged by the AI
    plate = f"""<g transform="translate(46 44)">
<rect width="170" height="150" rx="16" fill="{c['panel']}" stroke="{c['line']}" stroke-width="1.5"/>
<circle cx="85" cy="78" r="52" fill="{c['card']}" stroke="{c['line']}" stroke-width="2"/>
<circle cx="85" cy="78" r="38" fill="none" stroke="{c['line']}" stroke-width="1.2"/>
<path d="M60 70Q66 52 84 56Q92 46 104 56Q116 60 110 76Q98 84 82 82Q62 84 60 70Z" fill="{c['green']}" fill-opacity="0.8"/>
<circle cx="72" cy="96" r="11" fill="{c['primary']}" fill-opacity="0.75"/>
<path d="M92 92Q104 86 114 96Q108 108 94 104Z" fill="{c['sky']}" fill-opacity="0.85"/>
<path d="M18 38V24Q18 16 26 16H40M130 16H144Q152 16 152 24V38M152 112V126Q152 134 144 134H130M40 134H26Q18 134 18 126V112" fill="none" stroke="{c['primary']}" stroke-width="2.6" stroke-linecap="round"/>
<rect x="112" y="-12" width="48" height="24" rx="12" fill="{c['primary']}"/>
<text x="136" y="4.5" font-family="{MONO}" font-size="12" font-weight="700" fill="{'#ffffff' if c is THEMES['light'] else c['bg']}" text-anchor="middle">AI</text>
</g>
<text x="131" y="226" font-family="{MONO}" font-size="13" fill="{c['faint']}" text-anchor="middle" letter-spacing="1">PHOTO → MACROS</text>"""
    arrow = f"""<path d="M232 120H272" stroke="{c['faint']}" stroke-width="1.6" stroke-dasharray="4 5"/>
<path d="M266 113L274 120L266 127" fill="none" stroke="{c['faint']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>"""
    # right: phone with the daily calorie ring and macro bars, plus an AI chat bubble
    import math
    cx, cy, r, frac = 362, 96, 38, 0.68
    a = -math.pi / 2 + 2 * math.pi * frac
    ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
    macros = [("P", 0.72, c["green"]), ("C", 0.55, c["primary"]), ("F", 0.38, c["sky"])]
    bars = "\n".join(
        f"""<text x="314" y="{166 + i * 18}" font-family="{MONO}" font-size="11" font-weight="700" fill="{c['muted']}">{lab}</text>
<rect x="328" y="{157 + i * 18}" width="84" height="10" rx="5" fill="{c['line']}"/>
<rect x="328" y="{157 + i * 18}" width="{84 * v:.0f}" height="10" rx="5" fill="{col}"/>"""
        for i, (lab, v, col) in enumerate(macros)
    )
    phone = f"""<rect x="296" y="26" width="132" height="210" rx="22" fill="{c['panel']}" stroke="{c['ink']}" stroke-width="2"/>
<rect x="342" y="34" width="40" height="6" rx="3" fill="{c['line']}"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c['line']}" stroke-width="9"/>
<path d="M{cx} {cy - r}A{r} {r} 0 {1 if frac > 0.5 else 0} 1 {ex:.1f} {ey:.1f}" fill="none" stroke="{c['primary']}" stroke-width="9" stroke-linecap="round"/>
<text x="{cx}" y="{cy + 3}" font-size="17" font-weight="750" fill="{c['ink']}" text-anchor="middle">1,420</text>
<text x="{cx}" y="{cy + 18}" font-family="{MONO}" font-size="10" fill="{c['muted']}" text-anchor="middle">kcal</text>
{bars}
<path d="M312 214H412" stroke="{c['line']}" stroke-width="3" stroke-linecap="round"/>"""
    chat = f"""<g transform="translate(446 70)">
<path d="M14 0H96Q110 0 110 14V52Q110 66 96 66H34L16 80L20 66H14Q0 66 0 52V14Q0 0 14 0Z" fill="{c['primary_soft']}" stroke="{c['primary']}" stroke-width="1.6" stroke-linejoin="round"/>
<path d="M16 22H88M16 36H74M16 50H60" stroke="{c['primary']}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
</g>
<text x="501" y="178" font-family="{MONO}" font-size="13" fill="{c['faint']}" text-anchor="middle" letter-spacing="1">AI CHAT</text>"""
    return cover_frame(c, "CaloriX", "A meal photo recognised by AI and turned into calories and macros in a mobile app.", plate + arrow + phone + chat)


def cover_games(c: dict) -> str:
    stores = ["STEAM", "EPIC", "GOG", "AMAZON"]
    out = []
    for i, s in enumerate(stores):
        y = 36 + i * 46
        out.append(f'<rect x="44" y="{y}" width="112" height="34" rx="9" fill="{c["panel"]}" stroke="{c["line"]}" stroke-width="1.5"/>')
        out.append(f'<text x="100" y="{y + 22}" font-family="{MONO}" font-size="12" font-weight="700" fill="{c["muted"]}" text-anchor="middle" letter-spacing="1.4">{s}</text>')
        out.append(f'<path d="M156 {y + 17}C206 {y + 17} 214 125 262 125" fill="none" stroke="{c["faint"]}" stroke-width="1.4" stroke-dasharray="3 5"/>')
    out.append(f'<circle cx="270" cy="125" r="9" fill="{c["card"]}" stroke="{c["green"]}" stroke-width="2"/><circle cx="270" cy="125" r="3.4" fill="{c["green"]}"/>')
    tint = [c["primary"], c["deep"], c["sky"], c["primary_soft"], c["green"], c["primary"], c["sky"], c["deep"]]
    op = [0.9, 0.5, 0.75, 1, 0.65, 0.45, 0.5, 0.8]
    owners = {0: [c["green"]], 2: [c["primary"], c["green"]], 5: [c["sky"]], 7: [c["green"], c["primary"], c["deep"]]}
    for i in range(8):
        col, row = i % 4, i // 4
        x, y = 300 + col * 58, 44 + row * 86
        out.append(f'<rect x="{x}" y="{y}" width="48" height="70" rx="8" fill="{tint[i]}" fill-opacity="{op[i]}"/>')
        out.append(f'<path d="M{x + 8} {y + 56}H{x + 30}" stroke="{c["card"]}" stroke-width="3" stroke-linecap="round" opacity="0.8"/>')
        for j, oc in enumerate(owners.get(i, [])):
            out.append(f'<circle cx="{x + 40 - j * 10}" cy="{y + 68}" r="6" fill="{oc}" stroke="{c["card"]}" stroke-width="2"/>')
    out.append(f'<text x="415" y="232" font-family="{MONO}" font-size="13" fill="{c["faint"]}" text-anchor="middle" letter-spacing="1">ONE POOLED LIBRARY</text>')
    return cover_frame(c, "GeekGameLibrary", "Steam, Epic, GOG and Amazon libraries merged into one pooled view.", "\n".join(out))


COVERS = {
    "distilla": cover_distilla,
    "gokupper": cover_gokupper,
    "calorix": cover_calorix,
    "geekgamelibrary": cover_games,
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for mode, c in THEMES.items():
        (OUT / f"hero-{mode}.svg").write_text(hero(c, f"h{mode[0]}"), encoding="utf-8")
        (OUT / f"hero-{mode}-mobile.svg").write_text(hero_mobile(c, f"m{mode[0]}"), encoding="utf-8")
        for name, fn in COVERS.items():
            (OUT / f"project-{name}-{mode}.svg").write_text(fn(c), encoding="utf-8")
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()
