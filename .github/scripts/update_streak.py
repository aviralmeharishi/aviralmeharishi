"""Generate light and dark GitHub streak SVG cards using only Python stdlib."""
import datetime
import json
import os
import urllib.request

USERNAME = os.environ.get("GH_USERNAME", "aviralmeharishi")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = os.environ.get("OUT_DIR", "assets")

THEMES = {
    "dark": {
        "bg1": "#0d1117",
        "bg2": "#151b2e",
        "border": "#ffffff22",
        "divider": "#30363d",
        "ac1": "#7dd3fc",
        "ac2": "#a5b4fc",
        "fire": "#fb8c00",
        "curr_num": "#f8fafc",
        "label": "#cbd5e1",
        "date": "#ffffff",
        "glow": "#a5b4fc",
        "glow_op": "0.14",
    },
    "light": {
        "bg1": "#ffffff",
        "bg2": "#f1f5f9",
        "border": "#cbd5e1",
        "divider": "#cbd5e1",
        "ac1": "#0284c7",
        "ac2": "#4f46e5",
        "fire": "#fb8c00",
        "curr_num": "#0f172a",
        "label": "#334155",
        "date": "#0f172a",
        "glow": "#4f46e5",
        "glow_op": "0.07",
    },
}


def graphql(query: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query}).encode("utf-8"),
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "update-streak-workflow",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if "errors" in payload:
        raise RuntimeError(f"GraphQL error: {payload['errors']}")
    return payload["data"]


def fmt_date(d: datetime.date | None, include_year: bool = False) -> str:
    if d is None:
        return "—"
    if include_year:
        return f"{d.strftime('%b')} {d.day}, {d.year}"
    return f"{d.strftime('%b')} {d.day}"


def fmt_range(start: datetime.date | None, end: datetime.date | None, cur_year: int) -> str:
    if start is None or end is None:
        return "No active streak"
    same_year = (start.year == end.year == cur_year)
    if start == end:
        return fmt_date(start, include_year=not same_year)
    return f"{fmt_date(start, include_year=not same_year)} - {fmt_date(end, include_year=not same_year)}"


def fetch_stats(username: str):
    created_iso = graphql(f'query {{ user(login:"{username}") {{ createdAt }} }}')["user"]["createdAt"]
    created_date = datetime.date.fromisoformat(created_iso[:10])
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    today_ist = (now_utc + datetime.timedelta(hours=5, minutes=30)).date()

    days_map: dict[datetime.date, int] = {}
    for yr in range(created_date.year, today_ist.year + 1):
        q = f'''query {{
          user(login:"{username}") {{
            contributionsCollection(from:"{yr}-01-01T00:00:00Z", to:"{yr}-12-31T23:59:59Z") {{
              contributionCalendar {{
                weeks {{ contributionDays {{ date contributionCount }} }}
              }}
            }}
          }}
        }}'''
        cal = graphql(q)["user"]["contributionsCollection"]["contributionCalendar"]
        for week in cal["weeks"]:
            for day in week["contributionDays"]:
                dt = datetime.date.fromisoformat(day["date"])
                if dt <= today_ist:
                    days_map[dt] = max(days_map.get(dt, 0), day["contributionCount"])

    total = sum(days_map.values())
    sorted_days = sorted(days_map.items())

    # Longest streak
    longest = 0
    l_start = l_end = None
    run = 0
    r_start = None
    prev = None
    for dt, cnt in sorted_days:
        if cnt > 0:
            if prev is not None and (dt - prev).days == 1 and run > 0:
                run += 1
            else:
                run = 1
                r_start = dt
            if run > longest:
                longest = run
                l_start = r_start
                l_end = dt
        else:
            run = 0
            r_start = None
        prev = dt

    # Current streak (keep alive if today has 0 commits yet but yesterday had commits)
    current = 0
    c_start = c_end = None
    check = today_ist
    if days_map.get(check, 0) == 0:
        check = today_ist - datetime.timedelta(days=1)
    if days_map.get(check, 0) > 0:
        c_end = check
        while days_map.get(check, 0) > 0:
            c_start = check
            current += 1
            check -= datetime.timedelta(days=1)

    return {
        "total": total,
        "total_range": f"{fmt_date(created_date, include_year=True)} - Present",
        "current": current,
        "current_range": fmt_range(c_start, c_end, today_ist.year),
        "longest": longest,
        "longest_range": fmt_range(l_start, l_end, today_ist.year),
    }


def render_svg(stats: dict, theme: dict, mode: str) -> str:
    total_str = f"{stats['total']:,}"
    curr_str = f"{stats['current']:,}"
    long_str = f"{stats['longest']:,}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="210" viewBox="0 0 840 210" font-family="Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif">
<title>{USERNAME} GitHub Streak Stats ({mode})</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{theme['bg1']}"/>
    <stop offset="1" stop-color="{theme['bg2']}"/>
  </linearGradient>
  <linearGradient id="ac" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{theme['ac1']}"/>
    <stop offset="1" stop-color="{theme['ac2']}"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.5" cy="0.2" r="0.65">
    <stop offset="0" stop-color="{theme['glow']}" stop-opacity="{theme['glow_op']}"/>
    <stop offset="1" stop-color="{theme['glow']}" stop-opacity="0"/>
  </radialGradient>
</defs>
<rect width="840" height="210" rx="20" fill="url(#bg)"/>
<rect width="840" height="210" rx="20" fill="url(#glow)"/>
<rect x="0.5" y="0.5" width="839" height="209" rx="19.5" fill="none" stroke="{theme['border']}"/>

<!-- Dividers -->
<line x1="280" y1="36" x2="280" y2="174" stroke="{theme['divider']}" stroke-width="1"/>
<line x1="560" y1="36" x2="560" y2="174" stroke="{theme['divider']}" stroke-width="1"/>

<!-- Total Contributions -->
<text x="140" y="92" text-anchor="middle" font-size="42" font-weight="800" fill="url(#ac)">{total_str}</text>
<text x="140" y="128" text-anchor="middle" font-size="16" font-weight="600" fill="{theme['label']}">Total Contributions</text>
<text x="140" y="156" text-anchor="middle" font-size="13" font-weight="600" fill="{theme['date']}">{stats['total_range']}</text>

<!-- Current Streak Ring + Flame -->
<circle cx="420" cy="76" r="44" fill="none" stroke="url(#ac)" stroke-width="6.5" stroke-dasharray="235 45" stroke-linecap="round" transform="rotate(-63 420 76)"/>
<g transform="translate(408, 20)">
  <path d="M12 0C12 0 18.5 6.2 18.5 12.2C18.5 16.5 15.6 19.8 12 19.8C8.4 19.8 5.5 16.5 5.5 12.2C5.5 10.1 6.4 8.2 7.4 6.9C7.5 8.6 8.6 9.8 9.9 9.8C9.1 7.1 10.2 3.2 12 0Z" fill="{theme['fire']}"/>
  <path d="M12 11.4C12 11.4 14.5 13.7 14.5 16C14.5 17.6 13.4 18.8 12 18.8C10.6 18.8 9.5 17.6 9.5 16C9.5 13.7 12 11.4 12 11.4Z" fill="#fde047"/>
</g>
<text x="420" y="90" text-anchor="middle" font-size="38" font-weight="800" fill="{theme['curr_num']}">{curr_str}</text>
<text x="420" y="148" text-anchor="middle" font-size="17" font-weight="700" fill="url(#ac)">Current Streak</text>
<text x="420" y="174" text-anchor="middle" font-size="13" font-weight="600" fill="{theme['date']}">{stats['current_range']}</text>

<!-- Longest Streak -->
<text x="700" y="92" text-anchor="middle" font-size="42" font-weight="800" fill="url(#ac)">{long_str}</text>
<text x="700" y="128" text-anchor="middle" font-size="16" font-weight="600" fill="{theme['label']}">Longest Streak</text>
<text x="700" y="156" text-anchor="middle" font-size="13" font-weight="600" fill="{theme['date']}">{stats['longest_range']}</text>
</svg>
'''


def main() -> None:
    if not TOKEN:
        raise SystemExit("GITHUB_TOKEN is required")
    os.makedirs(OUT_DIR, exist_ok=True)
    stats = fetch_stats(USERNAME)
    for mode, theme in THEMES.items():
        path = os.path.join(OUT_DIR, f"streak_{mode}.svg")
        svg = render_svg(stats, theme, mode)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"Wrote {path}: total={stats['total']} current={stats['current']} longest={stats['longest']}")


if __name__ == "__main__":
    main()
