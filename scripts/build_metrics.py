#!/usr/bin/env python3
"""Generate assets/metrics.svg from public GitHub stats (stdlib only)."""

import html
import json
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timezone
from pathlib import Path

MONO = "ui-monospace, 'Cascadia Code', 'DejaVu Sans Mono', monospace"
SANS = "system-ui, -apple-system, 'Segoe UI', sans-serif"

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    followers { totalCount }
    pullRequests(states: MERGED, first: 1) { totalCount }
    contributionsCollection {
      contributionCalendar { totalContributions }
    }
    repositories(
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      first: 100
      after: $cursor
      orderBy: { field: STARGAZERS, direction: DESC }
    ) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name
        stargazerCount
        forkCount
        languages(first: 12, orderBy: { field: SIZE, direction: DESC }) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
  }
}
"""


def graphql(token: str, cursor):
    body = json.dumps({"query": QUERY, "variables": {"login": os.environ.get("GITHUB_LOGIN", "StaiLee"), "cursor": cursor}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "stailee-metrics-svg"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode())
    if payload.get("errors"):
        raise RuntimeError(f"GraphQL errors: {payload['errors']}")
    return payload["data"]["user"]


def fmt_num(n: int) -> str:
    return f"{n:,}".replace(",", " ") if n >= 1000 else str(n)


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def build_svg(user: dict) -> str:
    repos = list(user["repositories"]["nodes"])
    total_repos = user["repositories"]["totalCount"]
    total_stars = sum(r["stargazerCount"] for r in repos)
    total_forks = sum(r["forkCount"] for r in repos)
    merged_prs = user["pullRequests"]["totalCount"]
    contrib_year = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    followers = user["followers"]["totalCount"]

    lang_bytes = {}
    lang_colors = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            name = e["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + e["size"]
            lang_colors[name] = e["node"].get("color") or "#A5B4FC"
    top_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:6]
    lang_total = sum(lang_bytes.values()) or 1
    top_langs_pct = [(n, b / lang_total * 100.0, lang_colors[n]) for n, b in top_langs]

    top_repos = repos[:5]
    max_stars = max([r["stargazerCount"] for r in top_repos] + [1])

    kpis = [
        (fmt_num(total_stars), "STARS EARNED"),
        (fmt_num(merged_prs), "MERGED PRs"),
        (fmt_num(contrib_year), "CONTRIBUTIONS · 1Y"),
        (fmt_num(followers), f"FOLLOWERS · {total_repos} PUBLIC REPOS"),
    ]
    kpi_svg = []
    for i, (val, label) in enumerate(kpis):
        x = 34 + i * 192
        kpi_svg.append(
            f'<text x="{x}" y="96" font-family="{MONO}" font-size="27" font-weight="700" fill="#F3F4F6">{esc(val)}</text>'
            f'<text x="{x}" y="118" font-family="{MONO}" font-size="10.5" letter-spacing="1.1" fill="#8B95A7">{esc(label)}</text>'
        )

    bar_x, bar_w = 34, 340
    lang_bars = []
    offset = 0.0
    for name, pct, col in top_langs_pct:
        w = max(pct / 100.0 * bar_w, 2.0)
        lang_bars.append(f'<rect x="{bar_x + offset:.1f}" y="170" width="{w:.1f}" height="9" fill="{esc(col)}" fill-opacity="0.9"/>')
        offset += w

    legend_svg = []
    for i, (name, pct, col) in enumerate(top_langs_pct):
        col_idx, row_idx = divmod(i, 3)
        lx = 34 + col_idx * 178
        ly = 204 + row_idx * 24
        legend_svg.append(
            f'<circle cx="{lx + 4}" cy="{ly - 4}" r="3.5" fill="{esc(col)}"/>'
            f'<text x="{lx + 15}" y="{ly}" font-family="{SANS}" font-size="12.5" fill="#DCE2EC">{esc(name)}</text>'
            f'<text x="{lx + 158}" y="{ly}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="#8B95A7">{pct:.1f}%</text>'
        )

    repo_svg = []
    for i, r in enumerate(top_repos):
        y = 176 + i * 32
        rw = 14 + (r["stargazerCount"] / max_stars) * 118
        repo_svg.append(
            f'<text x="424" y="{y}" font-family="{MONO}" font-size="12.5" fill="#E6E9F0">{esc(r["name"])}</text>'
            f'<text x="786" y="{y}" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="#C4B5FD">★ {r["stargazerCount"]}</text>'
            f'<rect x="424" y="{y + 6}" width="362" height="3" rx="1.5" fill="#182032"/>'
            f'<rect x="424" y="{y + 6}" width="{rw:.1f}" height="3" rx="1.5" fill="url(#edge)"/>'
        )

    today = date.today().isoformat()
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 356" width="820" height="356" role="img" aria-label="StaiLee GitHub public metrics">
  <defs>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#a855f7"/>
      <stop offset="32%" stop-color="#8087F7"/>
      <stop offset="66%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#2dd4bf"/>
    </linearGradient>
    <radialGradient id="softAura" cx="0.12" cy="0" r="0.9">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0.5" y="0.5" width="819" height="355" rx="14" fill="#090D16" stroke="url(#edge)" stroke-opacity="0.34" stroke-width="1.2"/>
  <rect x="0.5" y="0.5" width="819" height="355" rx="14" fill="url(#softAura)"/>
  <text x="34" y="40" font-family="{MONO}" font-size="14" font-weight="700" fill="#C4B5FD">‹ Telemetry ›</text>
  <text x="786" y="40" text-anchor="end" font-family="{MONO}" font-size="11" fill="#7B8494">public data · refreshed {today}</text>
  <line x1="34" y1="52" x2="786" y2="52" stroke="#ffffff" stroke-opacity="0.06" stroke-width="1"/>
  {''.join(kpi_svg)}
  <line x1="398" y1="152" x2="398" y2="328" stroke="#ffffff" stroke-opacity="0.06" stroke-width="1"/>
  <text x="34" y="156" font-family="{MONO}" font-size="12" font-weight="700" fill="#93C5FD">Languages</text>
  <rect x="34" y="170" width="340" height="9" rx="4.5" fill="#141B2B"/>
  <g>{''.join(lang_bars)}</g>
  {''.join(legend_svg)}
  <text x="424" y="156" font-family="{MONO}" font-size="12" font-weight="700" fill="#5EEAD4">Most starred</text>
  {''.join(repo_svg)}
  <text x="34" y="336" font-family="{MONO}" font-size="10" fill="#5B6475">{total_forks} forks across public repositories · generated on GitHub Actions</text>
</svg>
'''
    ET.fromstring(svg)
    return svg


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("GITHUB_TOKEN is required", file=sys.stderr)
        sys.exit(1)
    user = graphql(token, None)
    cursor = user["repositories"]["pageInfo"]["endCursor"]
    while user["repositories"]["pageInfo"]["hasNextPage"]:
        nxt = graphql(token, cursor)
        merged = user["repositories"]["nodes"] + nxt["repositories"]["nodes"]
        user["repositories"] = nxt["repositories"]
        user["repositories"]["nodes"] = merged
        cursor = user["repositories"]["pageInfo"]["endCursor"]
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets/metrics.svg")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(user), encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
