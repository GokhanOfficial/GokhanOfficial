#!/usr/bin/env python3
"""Generate the "GitHub, in context" charts from public GitHub data.

    GITHUB_TOKEN=... python3 scripts/update_charts.py

Writes assets/generated/github-{light,dark}{,-mobile}.svg and github-data.json.
Uses only the standard library so the workflow needs no install step.

Optional environment:
  PROFILE_LOGIN    account to chart (default: GokhanOfficial)
  INCLUDE_PRIVATE  "1" to also count languages of private repos the token can read
                   (needs a personal token; the default Actions token only sees public data)
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from theme import FONT, MONO, THEMES, svg_open, t  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "generated"
LOGIN = os.environ.get("PROFILE_LOGIN", "GokhanOfficial")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
INCLUDE_PRIVATE = os.environ.get("INCLUDE_PRIVATE") == "1"
WEEKS = 26

# Repos that are not code written here: the profile repo itself and pure mirrors.
EXCLUDE_REPOS = {LOGIN, f"{LOGIN}.github.io", "proprietary_vendor_xiaomi_duchamp"}
# Markup, styling and build glue: real bytes, but they say little about what was built.
IGNORE_LANGS = {"HTML", "CSS", "SCSS", "Dockerfile", "Makefile", "CMake", "Batchfile"}

# Languages are stacked in this fixed order and coloured with consecutive slots of the
# validated categorical palette (slot 1, 2, 3 ... in stack order). Consecutive slots are
# what the colour-blind adjacency check validates, so every possible top-N set stays legal;
# a language keeps its colour as long as the set of charted languages is unchanged.
# Anything outside this list folds into "Other".
LANG_SLOTS = ["Go", "Rust", "TypeScript", "JavaScript", "Dart", "Python", "Kotlin", "C#"]
SERIES = {
    "light": ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"],
    "dark": ["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b", "#0aac23", "#9887ef", "#eb6263"],
}
TOP_N = 5


# ── data ───────────────────────────────────────────────────────────────────


def api(url: str, body: dict | None = None):
    req = urllib.request.Request(
        url if url.startswith("http") else f"https://api.github.com{url}",
        data=json.dumps(body).encode() if body else None,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-charts"},
    )
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def contributions() -> list[dict]:
    q = """query($login:String!){user(login:$login){contributionsCollection{
      contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    data = api("/graphql", {"query": q, "variables": {"login": LOGIN}})
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    out = []
    for w in weeks[-WEEKS:]:
        days = w["contributionDays"]
        out.append({"start": days[0]["date"], "count": sum(d["contributionCount"] for d in days)})
    return out


def repos() -> list[dict]:
    path = "/user/repos?affiliation=owner&visibility=all" if INCLUDE_PRIVATE else f"/users/{LOGIN}/repos?type=owner"
    page, found = 1, []
    while True:
        batch = api(f"{path}&per_page=100&page={page}")
        found += batch
        if len(batch) < 100:
            return [r for r in found if not r["fork"] and not r["archived"] and r["name"] not in EXCLUDE_REPOS]
        page += 1


def languages(rs: list[dict]) -> dict[str, int]:
    total: dict[str, int] = {}
    for r in rs:
        for lang, n in api(f"/repos/{r['full_name']}/languages").items():
            if lang not in IGNORE_LANGS:
                total[lang] = total.get(lang, 0) + n
    return total


def shares(totals: dict[str, int]) -> list[dict]:
    """Top N known languages by bytes plus "Other", stacked in fixed slot order."""
    grand = sum(totals.values()) or 1
    known = sorted((l for l in totals if l in LANG_SLOTS), key=lambda l: -totals[l])[:TOP_N]
    known.sort(key=LANG_SLOTS.index)
    rows = [{"name": l, "slot": i, "share": totals[l] / grand} for i, l in enumerate(known)]
    other = 1 - sum(r["share"] for r in rows)
    if other > 0.0005:
        rows.append({"name": "Other", "slot": None, "share": other})
    return rows


# ── drawing ────────────────────────────────────────────────────────────────


def bar(x: float, base: float, w: float, h: float, fill: str) -> str:
    """Vertical bar with 4px rounded top, square at the baseline."""
    if h <= 0:
        return ""
    r = min(4, w / 2, h)
    return (
        f'<path d="M{x:.1f} {base:.1f}V{base - h + r:.1f}Q{x:.1f} {base - h:.1f} {x + r:.1f} {base - h:.1f}'
        f'H{x + w - r:.1f}Q{x + w:.1f} {base - h:.1f} {x + w:.1f} {base - h + r:.1f}V{base:.1f}Z" fill="{fill}"/>'
    )


def contrib_block(c: dict, weeks: list[dict], x0: float, y0: float, width: float, plot_h: float, big: int, k: float = 1) -> str:
    total = sum(w["count"] for w in weeks)
    peak = max(weeks, key=lambda w: w["count"]) if weeks else {"count": 0, "start": ""}
    out = [
        f'<text x="{x0}" y="{y0}" font-size="{13 * k:.0f}" font-weight="700" fill="{c["muted"]}" letter-spacing="1.6">CONTRIBUTIONS · LAST {WEEKS} WEEKS</text>',
        f'<text x="{x0 - 2}" y="{y0 + big + 8}" font-size="{big}" font-weight="750" fill="{c["ink"]}" letter-spacing="-1.5">{total:,}</text>',
    ]
    base = y0 + big + 30 + plot_h
    gap = 6 if width > 500 else 4
    bw = (width - gap * (len(weeks) - 1)) / max(len(weeks), 1)
    scale = plot_h / max(peak["count"], 1)
    out.append(f'<path d="M{x0} {base + 0.5}H{x0 + width}" stroke="{c["line"]}" stroke-width="1"/>')
    last_month = None
    for i, w in enumerate(weeks):
        x = x0 + i * (bw + gap)
        h = w["count"] * scale
        out.append(bar(x, base, bw, h, c["primary"]) if w["count"] else f'<rect x="{x:.1f}" y="{base - 2}" width="{bw:.1f}" height="2" rx="1" fill="{c["line"]}"/>')
        d = date.fromisoformat(w["start"])
        if d.month != last_month and i < len(weeks) - 1:
            if last_month is not None or d.day <= 7:
                out.append(f'<text x="{x:.1f}" y="{base + 20 * k:.0f}" font-family="{MONO}" font-size="{11 * k:.0f}" fill="{c["faint"]}">{d.strftime("%b").upper()}</text>')
            last_month = d.month
        if w is peak and w["count"]:
            out.append(
                f'<text x="{x + bw / 2:.1f}" y="{base - h - 8:.1f}" font-family="{MONO}" font-size="{11 * k:.0f}" fill="{c["muted"]}" text-anchor="middle">{w["count"]}</text>'
            )
    return "\n".join(out)


def lang_block(c: dict, rows: list[dict], mode: str, x0: float, y0: float, width: float, cols: int, scope: str, k: float = 1) -> str:
    out = [f'<text x="{x0}" y="{y0}" font-size="{13 * k:.0f}" font-weight="700" fill="{c["muted"]}" letter-spacing="1.6">LANGUAGES · {scope}</text>']
    by = y0 + 26 * k
    x, gap = x0, 2
    usable = width - gap * (len(rows) - 1)
    for r in rows:
        col = SERIES[mode][r["slot"]] if r["slot"] is not None else c["other"]
        w = max(usable * r["share"], 3)
        out.append(f'<rect x="{x:.1f}" y="{by}" width="{w:.1f}" height="{14 * k:.0f}" rx="3" fill="{col}"/>')
        x += w + gap
    legend = sorted(rows, key=lambda r: (r["slot"] is None, -r["share"]))
    colw = width / cols
    for i, r in enumerate(legend):
        col = SERIES[mode][r["slot"]] if r["slot"] is not None else c["other"]
        lx = x0 + (i % cols) * colw
        ly = by + (14 * k) + 36 * k + (i // cols) * 30 * k
        out.append(f'<rect x="{lx:.1f}" y="{ly - 10 * k:.1f}" width="{11 * k:.0f}" height="{11 * k:.0f}" rx="3" fill="{col}"/>')
        out.append(f'<text x="{lx + 20 * k:.1f}" y="{ly:.1f}" font-size="{14 * k:.0f}" fill="{c["ink"]}">{t(r["name"])}</text>')
        out.append(
            f'<text x="{lx + colw - 12:.1f}" y="{ly:.1f}" font-family="{MONO}" font-size="{13 * k:.0f}" fill="{c["muted"]}" text-anchor="end">{r["share"] * 100:.1f}%</text>'
        )
    return "\n".join(out)


def frame(w: int, h: int, c: dict, body: str, desc: str) -> str:
    return (
        svg_open(w, h, f"{LOGIN} on GitHub", desc)
        + f"""<rect width="{w}" height="{h}" rx="22" fill="{c['card']}"/>
<rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="21.25" fill="none" stroke="{c['line']}" stroke-width="1.5"/>
<g font-family="{FONT}">
{body}
</g>
</svg>
"""
    )


def render(mode: str, weeks: list[dict], rows: list[dict], updated: str, scope: str, mobile: bool) -> str:
    c = THEMES[mode]
    total = sum(w["count"] for w in weeks)
    desc = f"{total} contributions in the last {WEEKS} weeks. Languages by code bytes: " + ", ".join(
        f"{r['name']} {r['share'] * 100:.0f}%" for r in sorted(rows, key=lambda r: -r["share"])
    )
    foot = f"UPDATED {updated}"
    if mobile:
        body = contrib_block(c, weeks, 32, 56, 576, 150, 58, k=1.45)
        body += "\n" + lang_block(c, rows, mode, 32, 380, 576, 2, scope, k=1.45)
        body += f'\n<text x="608" y="636" font-family="{MONO}" font-size="16" fill="{c["faint"]}" text-anchor="end">{foot}</text>'
        return frame(640, 664, c, body, desc)
    body = contrib_block(c, weeks, 40, 54, 640, 128, 50, k=1.2)
    body += f'\n<path d="M732 36V300" stroke="{c["line"]}" stroke-width="1"/>'
    body += "\n" + lang_block(c, rows, mode, 768, 54, 392, 2, scope, k=1.2)
    body += f'\n<text x="1160" y="306" font-family="{MONO}" font-size="13" fill="{c["faint"]}" text-anchor="end">{foot}</text>'
    return frame(1200, 330, c, body, desc)


def main() -> None:
    weeks = contributions()
    rs = repos()
    totals = languages(rs)
    rows = shares(totals)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    scope = "OWNED REPOS" if INCLUDE_PRIVATE else "OWNED PUBLIC REPOS"
    OUT.mkdir(parents=True, exist_ok=True)
    for mode in THEMES:
        (OUT / f"github-{mode}.svg").write_text(render(mode, weeks, rows, updated, scope, False), encoding="utf-8")
        (OUT / f"github-{mode}-mobile.svg").write_text(render(mode, weeks, rows, updated, scope, True), encoding="utf-8")
    data = {
        "login": LOGIN,
        "updated": updated,
        "weeks": weeks,
        "repos": sorted(r["name"] for r in rs),
        "language_bytes": dict(sorted(totals.items(), key=lambda kv: -kv[1])),
        "shares": [{"name": r["name"], "share": round(r["share"], 4)} for r in rows],
    }
    (OUT / "github-data.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{sum(w['count'] for w in weeks)} contributions, {len(rs)} repos, " + ", ".join(f"{r['name']} {r['share']:.1%}" for r in rows))


if __name__ == "__main__":
    main()
