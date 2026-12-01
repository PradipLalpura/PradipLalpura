#!/usr/bin/env python3
"""Generate honest, dual-theme GitHub engineering telemetry SVGs for PradipLalpura."""

from __future__ import annotations

import html
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "PradipLalpura")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SCRIPT_DIR = Path(__file__).resolve().parent
ASSETS_DIR = SCRIPT_DIR.parents[1] / "assets"
CACHE_PATH = SCRIPT_DIR / "telemetry_cache.json"

FONT_DISPLAY = "Georgia, 'Times New Roman', serif"
FONT_MONO = "ui-monospace, 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"

THEMES = {
    "light": {
        "bg": "#F5F3EE",
        "surface": "#ECE8DF",
        "ink": "#12161F",
        "ink_sec": "#384152",
        "ink_muted": "#626B7A",
        "hairline": "#D6D0C4",
        "hairline_strong": "#B3AA99",
        "accent": "#C84B31",
        "teal": "#0D6E6E",
        "track": "#DFDAD0",
    },
    "dark": {
        "bg": "#10141B",
        "surface": "#161C26",
        "ink": "#ECE8DF",
        "ink_sec": "#B6B2A8",
        "ink_muted": "#838C9B",
        "hairline": "#252E3D",
        "hairline_strong": "#3B4659",
        "accent": "#E56B50",
        "teal": "#4FD1C5",
        "track": "#222A38",
    },
}

LANG_COLORS = {
    "JavaScript": "#C99A2E",
    "TypeScript": "#3178C6",
    "Python": "#3572A5",
    "Dart": "#00A39A",
    "CSS": "#7B4EB2",
    "C": "#64748B",
    "Jupyter Notebook": "#D96B27",
    "HTML": "#C84B31",
}


def fetch_json(url: str) -> object:
    headers = {
        "User-Agent": "Antarik-Profile-Telemetry",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_bytes(num_bytes: int) -> str:
    if num_bytes >= 1_000_000:
        return f"{num_bytes / 1_000_000:.2f} MB"
    if num_bytes >= 1_000:
        return f"{num_bytes / 1_000:.1f} KB"
    return f"{num_bytes} B"


def build_telemetry_svg(
    t: dict[str, str],
    mode: str,
    username: str,
    public_repos: int,
    followers: int,
    stars: int,
    app_langs: list[tuple[str, int]],
    app_bytes: int,
    primary_counts: list[tuple[str, int]],
) -> str:
    repo_rows = []
    max_count = max((c for _, c in primary_counts), default=1)
    for idx, (lang, cnt) in enumerate(primary_counts[:5]):
        y = 114 + idx * 30
        bar_w = max(14.0, (cnt / max_count) * 195.0)
        color = LANG_COLORS.get(lang, t["teal"])
        repo_rows.append(
            f"""    <text x="36" y="{y}" class="mono" font-size="11.5" font-weight="600" fill="{t['ink']}">{html.escape(lang)}</text>
    <rect x="200" y="{y - 9}" width="195" height="7" rx="2" fill="{t['track']}"/>
    <rect x="200" y="{y - 9}" width="{bar_w:.1f}" height="7" rx="2" fill="{color}"/>
    <text x="536" y="{y}" text-anchor="end" class="mono" font-size="11" font-weight="700" fill="{t['ink_muted']}">{cnt} repo{'s' if cnt != 1 else ''}</text>"""
        )

    top_app = app_langs[:5]
    other_bytes = sum(v for _, v in app_langs[5:])
    segments_data = list(top_app)
    if other_bytes > 0:
        segments_data.append(("Other", other_bytes))

    bar_w_total = 504.0
    cur_x = 636.0
    seg_rects = []
    for idx, (lang, val) in enumerate(segments_data):
        w = (val / app_bytes) * bar_w_total if app_bytes else 0.0
        if idx == len(segments_data) - 1:
            w = max(2.0, (636.0 + bar_w_total) - cur_x)
        color = LANG_COLORS.get(lang, t["ink_muted"])
        seg_rects.append(f'<rect x="{cur_x:.2f}" y="102" width="{w:.2f}" height="10" fill="{color}"/>')
        cur_x += w

    app_rows = []
    for idx, (lang, val) in enumerate(top_app):
        y = 148 + idx * 26
        pct = (val / app_bytes) * 100.0 if app_bytes else 0.0
        color = LANG_COLORS.get(lang, t["ink_muted"])
        app_rows.append(
            f"""    <circle cx="642" cy="{y - 4}" r="4" fill="{color}"/>
    <text x="656" y="{y}" class="mono" font-size="11.5" font-weight="600" fill="{t['ink']}">{html.escape(lang)}</text>
    <text x="970" y="{y}" text-anchor="end" class="mono" font-size="11" fill="{t['ink_muted']}">{html.escape(format_bytes(val))}</text>
    <text x="1140" y="{y}" text-anchor="end" class="mono" font-size="11.5" font-weight="700" fill="{t['ink']}">{pct:.1f}%</text>"""
        )

    star_label = "STAR" if stars == 1 else "STARS"
    follower_label = "FOLLOWER" if followers == 1 else "FOLLOWERS"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="284" viewBox="0 0 1200 284" fill="none" role="img" aria-label="GitHub engineering telemetry for {html.escape(username)} ({mode})">
  <title>Engineering Telemetry — {html.escape(username)}</title>
  <defs>
    <linearGradient id="telSheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="telClip"><rect x="1" y="1" width="1198" height="282" rx="6"/></clipPath>
    <clipPath id="appBarClip"><rect x="636" y="102" width="504" height="10" rx="2"/></clipPath>
    <style>
      .disp {{ font-family: {FONT_DISPLAY}; }}
      .mono {{ font-family: {FONT_MONO}; }}
    </style>
  </defs>

  <g clip-path="url(#telClip)">
    <rect width="1200" height="284" fill="{t['bg']}"/>
    <line x1="590" y1="0" x2="590" y2="284" stroke="{t['hairline']}" stroke-width="1"/>
    <line x1="0" y1="54" x2="1200" y2="54" stroke="{t['hairline']}" stroke-width="1"/>

    <rect x="0" y="53" width="96" height="2" fill="{t['teal']}">
      <animate attributeName="x" values="0;494;0" dur="10s" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" repeatCount="indefinite"/>
    </rect>

    <text x="36" y="34" class="mono" font-size="11" font-weight="700" letter-spacing="0.1em" fill="{t['accent']}">REPOSITORY INDEX  ·  @{html.escape(username.upper())}</text>
    <text x="556" y="34" text-anchor="end" class="mono" font-size="11" font-weight="700" fill="{t['ink']}">{public_repos} PUBLIC REPOS  ·  {stars} {star_label}  ·  {followers} {follower_label}</text>

    <text x="636" y="34" class="mono" font-size="11" font-weight="700" letter-spacing="0.1em" fill="{t['teal']}">APPLICATION CODEBASE</text>
    <text x="1140" y="34" text-anchor="end" class="mono" font-size="10.5" fill="{t['ink_muted']}">{html.escape(format_bytes(app_bytes))} (EXCL. STATIC HTML)</text>

    <text x="36" y="84" class="mono" font-size="10" font-weight="700" letter-spacing="0.1em" fill="{t['ink_muted']}">PRIMARY LANGUAGE BY REPOSITORY</text>
{chr(10).join(repo_rows)}

    <text x="636" y="84" class="mono" font-size="10" font-weight="700" letter-spacing="0.1em" fill="{t['ink_muted']}">SOURCE BYTES ACROSS REPOSITORIES</text>
    <g clip-path="url(#appBarClip)">
      {''.join(seg_rects)}
      <rect x="520" y="102" width="110" height="10" fill="url(#telSheen)">
        <animate attributeName="x" values="520;1160;520" dur="7s" repeatCount="indefinite"/>
      </rect>
    </g>
{chr(10).join(app_rows)}
  </g>
  <rect x="1" y="1" width="1198" height="282" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def load_live_or_cached() -> dict:
    try:
        user = fetch_json(f"https://api.github.com/users/{USERNAME}")
        repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100")

        lang_totals: dict[str, int] = {}
        primary_counts_map: dict[str, int] = {}
        stars = 0

        for repo in repos:
            stars += int(repo.get("stargazers_count", 0))
            prim = repo.get("language") or "Other"
            primary_counts_map[prim] = primary_counts_map.get(prim, 0) + 1
            langs = fetch_json(repo["languages_url"])
            for lang, count in langs.items():
                lang_totals[lang] = lang_totals.get(lang, 0) + int(count)

        app_langs = sorted(
            ((k, int(v)) for k, v in lang_totals.items() if k != "HTML"),
            key=lambda kv: kv[1],
            reverse=True,
        )
        primary_counts = sorted(primary_counts_map.items(), key=lambda kv: kv[1], reverse=True)
        payload = {
            "username": USERNAME,
            "public_repos": int(user.get("public_repos", len(repos))),
            "followers": int(user.get("followers", 0)),
            "stars": stars,
            "primary_counts": primary_counts,
            "app_langs": app_langs,
        }
        CACHE_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return payload
    except urllib.error.HTTPError as exc:
        if CACHE_PATH.exists():
            print(f"GitHub API returned {exc.code}; using verified cache at {CACHE_PATH.name}")
            return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        raise


def main() -> None:
    data = load_live_or_cached()
    app_langs = [(k, int(v)) for k, v in data["app_langs"]]
    primary_counts = [(k, int(v)) for k, v in data["primary_counts"]]
    app_bytes = sum(v for _, v in app_langs)

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for mode, tokens in THEMES.items():
        svg = build_telemetry_svg(
            tokens,
            mode,
            data["username"],
            int(data["public_repos"]),
            int(data["followers"]),
            int(data["stars"]),
            app_langs,
            app_bytes,
            primary_counts,
        )
        out = ASSETS_DIR / f"telemetry-{mode}.svg"
        out.write_text(svg, encoding="utf-8")
        print(f"Wrote {out.name}")


if __name__ == "__main__":
    main()
