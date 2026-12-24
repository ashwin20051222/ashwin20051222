#!/usr/bin/env python3
"""Generate theme-adaptive SVG analytics cards from live GitHub GraphQL data."""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import subprocess
import urllib.request
from pathlib import Path
from typing import Any

FONT_SANS = (
    "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Inter', "
    "'Ubuntu', 'Helvetica Neue', Arial, sans-serif"
)
FONT_MONO = (
    "'JetBrains Mono', 'Fira Code', 'SFMono-Regular', Consolas, "
    "'Ubuntu Mono', monospace"
)

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        "bg_start": "#060B14",
        "bg_end": "#0F172A",
        "card_bg": "#0B1324",
        "border": "#1E293B",
        "border_accent": "#0891B2",
        "grid": "#1E293B",
        "text_primary": "#F8FAFC",
        "text_secondary": "#94A3B8",
        "text_muted": "#64748B",
        "accent": "#22D3EE",
        "accent_alt": "#14B8A6",
        "track_bg": "#1E293B",
        "heatmap": ["#161B22", "#0E4429", "#0891B2", "#14B8A6", "#22D3EE"],
    },
    "light": {
        "bg_start": "#F8FAFC",
        "bg_end": "#EFF6FF",
        "card_bg": "#FFFFFF",
        "border": "#CBD5E1",
        "border_accent": "#0284C7",
        "grid": "#E2E8F0",
        "text_primary": "#0F172A",
        "text_secondary": "#475569",
        "text_muted": "#64748B",
        "accent": "#0284C7",
        "accent_alt": "#0D9488",
        "track_bg": "#E2E8F0",
        "heatmap": ["#EBEDF0", "#BAE6FD", "#38BDF8", "#0284C7", "#0F766E"],
    },
}

EXCLUDED_REPOS = {
    "Bolt.ai",
    "Thiruvaluvar-AI",
    "THiruvalluvar-Cloud",
}
IGNORED_MARKUP_LANGS = {"HTML", "CSS", "Jupyter Notebook"}

GRAPHQL_QUERY = """
query($login: String!, $after: String) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    repositories(
      first: 100
      after: $after
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
    ) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name
        stargazerCount
        isEmpty
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""


def get_token() -> str:
    """Resolve GitHub token from environment or authenticated gh CLI."""
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        return token
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def fetch_github_data(username: str, token: str) -> dict[str, Any]:
    """Fetch user profile, repositories, languages, and calendar via GraphQL."""
    all_nodes: list[dict[str, Any]] = []
    after: str | None = None
    user_data: dict[str, Any] = {}

    while True:
        payload = json.dumps(
            {
                "query": GRAPHQL_QUERY,
                "variables": {"login": username, "after": after},
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "ashwin20051222-portfolio-generator",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        if body.get("errors"):
            raise RuntimeError(f"GraphQL error: {body['errors']}")
        user_data = body["data"]["user"]
        repos = user_data["repositories"]
        all_nodes.extend(repos["nodes"])
        if not repos["pageInfo"]["hasNextPage"]:
            break
        after = repos["pageInfo"]["endCursor"]

    user_data["repositories"]["nodes"] = all_nodes
    return user_data


def format_date_short(iso_date: str) -> str:
    """Format YYYY-MM-DD as 'Mon DD'."""
    parsed = dt.date.fromisoformat(iso_date)
    return parsed.strftime("%b %d")


def compute_metrics(user: dict[str, Any]) -> dict[str, Any]:
    """Derive statistics, language shares, and streak metrics from GraphQL."""
    repos_obj = user["repositories"]
    nodes = repos_obj["nodes"]
    contrib = user["contributionsCollection"]
    cal = contrib["contributionCalendar"]

    days: list[dict[str, Any]] = []
    weeks: list[list[dict[str, Any]]] = []
    for week in cal["weeks"]:
        w_days = week["contributionDays"]
        weeks.append(w_days)
        days.extend(w_days)

    days.sort(key=lambda d: d["date"])

    # Longest streak
    longest_len = 0
    longest_range = ("", "")
    cur_len = 0
    cur_start = ""
    for d in days:
        if d["contributionCount"] > 0:
            if cur_len == 0:
                cur_start = d["date"]
            cur_len += 1
            if cur_len >= longest_len:
                longest_len = cur_len
                longest_range = (cur_start, d["date"])
        else:
            cur_len = 0

    # Current streak (walk backwards; allow today=0 if yesterday > 0)
    current_len = 0
    current_range = ("", "")
    if days:
        idx = len(days) - 1
        if days[idx]["contributionCount"] == 0 and idx > 0 and days[idx - 1]["contributionCount"] > 0:
            idx -= 1
        end_date = days[idx]["date"]
        start_date = end_date
        while idx >= 0 and days[idx]["contributionCount"] > 0:
            start_date = days[idx]["date"]
            current_len += 1
            idx -= 1
        if current_len > 0:
            current_range = (start_date, end_date)

    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    weekly_totals = [sum(d["contributionCount"] for d in w) for w in weeks]
    peak_week = max(weekly_totals) if weekly_totals else 0

    # Language bytes across unique original public repositories
    lang_bytes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    lang_repos: dict[str, int] = {}
    for repo in nodes:
        if repo["name"] in EXCLUDED_REPOS:
            continue
        for edge in repo["languages"]["edges"]:
            lname = edge["node"]["name"]
            if lname in IGNORED_MARKUP_LANGS:
                continue
            lsize = int(edge["size"])
            if lsize <= 0:
                continue
            lang_bytes[lname] = lang_bytes.get(lname, 0) + lsize
            lang_repos[lname] = lang_repos.get(lname, 0) + 1
            if lname not in lang_colors:
                lang_colors[lname] = edge["node"].get("color") or "#22D3EE"

    sorted_langs = sorted(lang_bytes.items(), key=lambda x: -x[1])
    total_lang_bytes = sum(lang_bytes.values()) or 1
    top_langs = [
        {
            "name": name,
            "bytes": size,
            "pct": (size / total_lang_bytes) * 100.0,
            "color": lang_colors.get(name, "#22D3EE"),
            "repos": lang_repos.get(name, 0),
        }
        for name, size in sorted_langs[:8]
    ]

    total_stars = sum(int(r.get("stargazerCount", 0)) for r in nodes)
    non_empty_repos = sum(1 for r in nodes if not r.get("isEmpty", False))
    created_year = user["createdAt"][:4]
    updated_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")

    return {
        "public_repos": int(repos_obj["totalCount"]),
        "non_empty_repos": non_empty_repos,
        "followers": int(user["followers"]["totalCount"]),
        "total_stars": total_stars,
        "created_year": created_year,
        "total_contributions": int(cal["totalContributions"]),
        "commits": int(contrib["totalCommitContributions"]),
        "prs_and_issues": int(contrib["totalPullRequestContributions"])
        + int(contrib["totalIssueContributions"]),
        "new_repos_year": int(contrib["totalRepositoryContributions"]),
        "longest_streak": longest_len,
        "longest_range": longest_range,
        "current_streak": current_len,
        "current_range": current_range,
        "active_days": active_days,
        "peak_week": peak_week,
        "weeks": weeks,
        "weekly_totals": weekly_totals,
        "top_langs": top_langs,
        "updated_utc": updated_utc,
    }


def render_stats_svg(m: dict[str, Any], theme_name: str, t: dict[str, Any]) -> str:
    """Render GitHub engineering metrics card SVG."""
    items = [
        ("Annual Contributions", str(m["total_contributions"]), "Past 12 months"),
        ("Commits (12 mo)", str(m["commits"]), f"Peak week: {m['peak_week']}"),
        ("Public Repositories", str(m["public_repos"]), f"{m['non_empty_repos']} active codebases"),
        ("New Repos (12 mo)", str(m["new_repos_year"]), f"Active days: {m['active_days']}"),
        ("Stars & Followers", f"{m['total_stars']} / {m['followers']}", f"Member since {m['created_year']}"),
        ("PRs & Issues", str(m["prs_and_issues"]), "Last 12 months"),
    ]
    tiles = []
    for idx, (label, val, sub) in enumerate(items):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 270
        y = 56 + row * 46
        tiles.append(
            f'<rect x="{x}" y="{y}" width="256" height="38" rx="8" fill="{t["card_bg"]}" stroke="{t["border"]}" stroke-width="1" />'
            f'<text x="{x + 12}" y="{y + 16}" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="11" font-weight="600">{html.escape(label)}</text>'
            f'<text x="{x + 12}" y="{y + 31}" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="9.5">{html.escape(sub)}</text>'
            f'<text x="{x + 244}" y="{y + 25}" text-anchor="end" fill="{t["accent"] if idx % 2 == 0 else t["accent_alt"]}" font-family="{FONT_MONO}" font-size="15" font-weight="700">{html.escape(val)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 214" width="580" height="214" role="img" aria-label="GitHub Statistics for Ashwin S">
  <defs>
    <linearGradient id="statsBg_{theme_name}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg_start"]}" />
      <stop offset="100%" stop-color="{t["bg_end"]}" />
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="578" height="212" rx="14" fill="url(#statsBg_{theme_name})" stroke="{t["border"]}" stroke-width="1.3" />
  <circle cx="28" cy="28" r="4" fill="{t["accent"]}" />
  <text x="42" y="33" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="15" font-weight="700">GitHub Engineering Metrics</text>
  <text x="556" y="32" text-anchor="end" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="10">Updated {html.escape(m["updated_utc"])}</text>
  {"".join(tiles)}
</svg>
'''


def render_languages_svg(m: dict[str, Any], theme_name: str, t: dict[str, Any]) -> str:
    """Render top programming languages card SVG."""
    top = m["top_langs"]
    bar_x = 24
    bar_y = 54
    bar_w = 532
    bar_h = 10

    segments = []
    cur_x = float(bar_x)
    for idx, lang in enumerate(top):
        seg_w = (lang["pct"] / 100.0) * bar_w
        segments.append(
            f'<rect x="{cur_x:.2f}" y="{bar_y}" width="{max(seg_w, 1.0):.2f}" height="{bar_h}" fill="{html.escape(lang["color"])}" />'
        )
        cur_x += seg_w

    rows = []
    for idx, lang in enumerate(top[:8]):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 272
        y = 84 + row * 28
        rows.append(
            f'<circle cx="{x + 6}" cy="{y + 6}" r="5" fill="{html.escape(lang["color"])}" />'
            f'<text x="{x + 18}" y="{y + 10}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="12" font-weight="600">{html.escape(lang["name"])}</text>'
            f'<text x="{x + 254}" y="{y + 10}" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">{lang["pct"]:.1f}% ({lang["repos"]}r)</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 214" width="580" height="214" role="img" aria-label="Most Used Programming Languages">
  <defs>
    <linearGradient id="langBg_{theme_name}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg_start"]}" />
      <stop offset="100%" stop-color="{t["bg_end"]}" />
    </linearGradient>
    <clipPath id="barClip_{theme_name}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" />
    </clipPath>
  </defs>
  <rect x="1" y="1" width="578" height="212" rx="14" fill="url(#langBg_{theme_name})" stroke="{t["border"]}" stroke-width="1.3" />
  <circle cx="28" cy="28" r="4" fill="{t["accent_alt"]}" />
  <text x="42" y="33" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="15" font-weight="700">Primary Source Languages</text>
  <text x="556" y="32" text-anchor="end" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="10">Original repos (by code bytes)</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{t["track_bg"]}" />
  <g clip-path="url(#barClip_{theme_name})">{"".join(segments)}</g>
  {"".join(rows)}
  <text x="24" y="198" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="9.5">Excludes upstream forks/copies and duplicated archive snapshots.</text>
</svg>
'''


def render_activity_svg(m: dict[str, Any], theme_name: str, t: dict[str, Any]) -> str:
    """Render contribution streak KPIs and 53-week activity area graph."""
    long_sub = (
        f"{format_date_short(m['longest_range'][0])} – {format_date_short(m['longest_range'][1])}"
        if m["longest_streak"] > 0
        else "No active streak"
    )
    curr_sub = (
        f"{format_date_short(m['current_range'][0])} – {format_date_short(m['current_range'][1])}"
        if m["current_streak"] > 0
        else "Start a new streak today"
    )
    kpis = [
        ("12-Month Contributions", f"{m['total_contributions']}", "Verified GitHub calendar"),
        ("Longest Streak", f"{m['longest_streak']} {'day' if m['longest_streak'] == 1 else 'days'}", long_sub),
        ("Current Streak", f"{m['current_streak']} {'day' if m['current_streak'] == 1 else 'days'}", curr_sub),
        ("Active Days", f"{m['active_days']} {'day' if m['active_days'] == 1 else 'days'}", f"Peak week: {m['peak_week']} contribs"),
    ]
    kpi_svg = []
    for idx, (label, value, sub) in enumerate(kpis):
        x = 24 + idx * 286
        y = 50
        color = t["accent"] if idx % 2 == 0 else t["accent_alt"]
        kpi_svg.append(
            f'<rect x="{x}" y="{y}" width="272" height="58" rx="10" fill="{t["card_bg"]}" stroke="{t["border"]}" stroke-width="1" />'
            f'<text x="{x + 14}" y="{y + 20}" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="11" font-weight="600">{html.escape(label)}</text>'
            f'<text x="{x + 14}" y="{y + 42}" fill="{color}" font-family="{FONT_MONO}" font-size="18" font-weight="700">{html.escape(value)}</text>'
            f'<text x="{x + 258}" y="{y + 42}" text-anchor="end" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="10">{html.escape(sub)}</text>'
        )

    # 53-week polyline chart
    chart_x0 = 54.0
    chart_x1 = 1152.0
    chart_y0 = 128.0
    chart_y1 = 228.0
    weekly = m["weekly_totals"]
    weeks = m["weeks"]
    n_weeks = max(len(weekly), 2)
    max_val = max(max(weekly), 5)

    # Horizontal gridlines
    grid_svg = []
    for frac in (0.0, 0.5, 1.0):
        gy = chart_y1 - frac * (chart_y1 - chart_y0)
        gval = int(round(frac * max_val))
        grid_svg.append(
            f'<line x1="{chart_x0}" y1="{gy:.1f}" x2="{chart_x1}" y2="{gy:.1f}" stroke="{t["grid"]}" stroke-width="1" stroke-dasharray="3 3" />'
            f'<text x="{chart_x0 - 8}" y="{gy + 3.5:.1f}" text-anchor="end" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="9.5">{gval}</text>'
        )

    pts: list[tuple[float, float, int]] = []
    month_labels = []
    prev_month = ""
    for i, val in enumerate(weekly):
        px = chart_x0 + (i / (n_weeks - 1)) * (chart_x1 - chart_x0)
        py = chart_y1 - (val / max_val) * (chart_y1 - chart_y0)
        pts.append((px, py, val))
        if i < len(weeks) and weeks[i]:
            month = dt.date.fromisoformat(weeks[i][0]["date"]).strftime("%b")
            if month != prev_month and i > 0:
                month_labels.append(
                    f'<text x="{px:.1f}" y="{chart_y1 + 16}" text-anchor="middle" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="10">{month}</text>'
                )
            prev_month = month

    line_d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f},{chart_y1:.1f} L {pts[0][0]:.1f},{chart_y1:.1f} Z"
    dots_svg = [
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{t["card_bg"]}" stroke="{t["accent"]}" stroke-width="1.6" />'
        for x, y, val in pts
        if val > 0
    ]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 260" width="1180" height="260" role="img" aria-label="Contribution Streak and 53-Week Activity Graph">
  <defs>
    <linearGradient id="actBg_{theme_name}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg_start"]}" />
      <stop offset="100%" stop-color="{t["bg_end"]}" />
    </linearGradient>
    <linearGradient id="areaGrad_{theme_name}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.38" />
      <stop offset="100%" stop-color="{t["accent_alt"]}" stop-opacity="0.02" />
    </linearGradient>
    <linearGradient id="strokeGrad_{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}" />
      <stop offset="100%" stop-color="{t["accent_alt"]}" />
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1178" height="258" rx="14" fill="url(#actBg_{theme_name})" stroke="{t["border"]}" stroke-width="1.3" />
  <circle cx="28" cy="26" r="4" fill="{t["accent"]}" />
  <text x="42" y="31" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="15" font-weight="700">Contribution Streak &amp; Weekly Activity</text>
  <text x="1154" y="30" text-anchor="end" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="10">53-week GitHub contribution timeline</text>
  {"".join(kpi_svg)}
  {"".join(grid_svg)}
  <path d="{area_d}" fill="url(#areaGrad_{theme_name})" />
  <path d="{line_d}" fill="none" stroke="url(#strokeGrad_{theme_name})" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
  {"".join(dots_svg)}
  {"".join(month_labels)}
</svg>
'''


def render_snake_fallback_svg(m: dict[str, Any], theme_name: str, t: dict[str, Any]) -> str:
    """Render contribution grid with SMIL path tracer (used until Actions snake runs)."""
    weeks = m["weeks"]
    palette = t["heatmap"]
    cell = 13
    gap = 3
    step = cell + gap
    origin_x = 24
    origin_y = 48

    rects = []
    scan_points = []
    for w_idx, week in enumerate(weeks):
        x = origin_x + w_idx * step
        for d_idx, day in enumerate(week):
            y = origin_y + d_idx * step
            cnt = day["contributionCount"]
            lvl = 0 if cnt == 0 else (1 if cnt <= 2 else (2 if cnt <= 5 else (3 if cnt <= 9 else 4)))
            rects.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{palette[lvl]}" />'
            )
            if cnt > 0:
                scan_points.append((x + cell / 2.0, y + cell / 2.0))

    if len(scan_points) >= 2:
        motion_path = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in scan_points)
    else:
        motion_path = f"M {origin_x + 6},{origin_y + 6} L {origin_x + 800},{origin_y + 6}"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 896 184" width="896" height="184" role="img" aria-label="Animated GitHub Contribution Grid">
  <defs>
    <linearGradient id="snakeBg_{theme_name}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg_start"]}" />
      <stop offset="100%" stop-color="{t["bg_end"]}" />
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="894" height="182" rx="14" fill="url(#snakeBg_{theme_name})" stroke="{t["border"]}" stroke-width="1.3" />
  <circle cx="28" cy="26" r="4" fill="{t["accent_alt"]}" />
  <text x="42" y="31" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="14" font-weight="700">Contribution Grid Tracer</text>
  <text x="872" y="30" text-anchor="end" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="10">{m["total_contributions"]} contributions in 53 weeks</text>
  {"".join(rects)}
  <circle r="5.5" fill="{t["accent"]}" fill-opacity="0.9">
    <animateMotion dur="14s" repeatCount="indefinite" path="{motion_path}" />
  </circle>
</svg>
'''


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate GitHub analytics SVGs.")
    parser.add_argument("--skip-snake", action="store_true", help="Skip generating contribution-snake SVGs")
    args = parser.parse_args()

    username = os.environ.get("GITHUB_ACTOR_USER", "ashwin20051222")
    token = get_token()
    user_data = fetch_github_data(username, token)
    metrics = compute_metrics(user_data)

    out_dir = Path(__file__).resolve().parent.parent / "assets" / "generated"
    out_dir.mkdir(parents=True, exist_ok=True)

    for theme_name, theme_cfg in THEMES.items():
        (out_dir / f"github-stats-{theme_name}.svg").write_text(
            render_stats_svg(metrics, theme_name, theme_cfg), encoding="utf-8"
        )
        (out_dir / f"top-languages-{theme_name}.svg").write_text(
            render_languages_svg(metrics, theme_name, theme_cfg), encoding="utf-8"
        )
        (out_dir / f"activity-graph-{theme_name}.svg").write_text(
            render_activity_svg(metrics, theme_name, theme_cfg), encoding="utf-8"
        )
        if not args.skip_snake:
            (out_dir / f"contribution-snake-{theme_name}.svg").write_text(
                render_snake_fallback_svg(metrics, theme_name, theme_cfg), encoding="utf-8"
            )

    print(
        f"Generated analytics SVGs for {username}: "
        f"{metrics['total_contributions']} contributions, "
        f"{metrics['public_repos']} public repos, "
        f"longest streak {metrics['longest_streak']}d, "
        f"current streak {metrics['current_streak']}d."
    )


if __name__ == "__main__":
    main()
