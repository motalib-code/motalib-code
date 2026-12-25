#!/usr/bin/env python3
"""Original contribution city + fish generator for motalib-code (written by Lux).

Reads the public contribution calendar and draws two animated SVGs:
  profile/city-3d.svg  - last 12 months as an isometric city, one building per day
  profile/fish.svg     - a fish swimming through the empty days of the graph
Standard library only. Run from the repo root:  python3 scripts/alive.py
"""
import json, os, urllib.request

USER = "motalib-code"
ACCENT = "#B7FF00"
BG, PANEL, GRID = "#0d1117", "#161b22", "#21262d"
TEXT, MUTED = "#e6edf3", "#8b949e"
LEVELS = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
FONT = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Consolas, Menlo, monospace"

def fetch():
    url = f"https://github-contributions-api.jogruber.de/v4/{USER}?y=last"
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)["contributions"]

def weeks(days):
    # pad to full weeks of 7 (columns), oldest first
    cols = [days[i:i + 7] for i in range(0, len(days), 7)]
    return cols

def streak(days):
    best = cur = 0
    for d in days:
        cur = cur + 1 if d["count"] > 0 else 0
        best = max(best, cur)
    return best

def frame(w, h, title, sub, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{PANEL}"/></linearGradient></defs>
<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17" fill="none" stroke="#30363d"/>
<text x="48" y="52" font-family="{FONT}" font-size="30" font-weight="700" fill="{TEXT}">{title}</text>
<text x="48" y="82" font-family="{MONO}" font-size="15" fill="{MUTED}">{sub}</text>
{body}
</svg>
'''

def city(days):
    cols = weeks(days)
    W, H = 1200, 520
    total = sum(d["count"] for d in days)
    active = sum(1 for d in days if d["count"] > 0)
    best = max((d["count"] for d in days), default=0)
    # isometric-ish bars: x by week, depth offset by weekday, height by count
    bw, gap = 13, 5
    x0, base = 70, 440
    parts = []
    for wi, col in enumerate(cols):
        for di, d in enumerate(col):
            x = x0 + wi * (bw + gap) + di * 2
            hgt = 6 + min(d["count"], 20) * 9
            y = base - di * 7 - hgt
            color = LEVELS[min(d["level"], 4)] if d["count"] else "#1c2128"
            delay = (wi % 12) * 0.18
            parts.append(
                f'<rect x="{x}" y="{y}" width="{bw}" height="{hgt}" rx="2" fill="{color}" stroke="#30363d" stroke-width="0.5">'
                f'<animate attributeName="opacity" values="0.75;1;0.75" dur="4s" begin="{delay:.2f}s" repeatCount="indefinite"/></rect>')
            if d["count"] >= 10:
                parts.append(f'<circle cx="{x + bw/2}" cy="{y - 8}" r="3" fill="{ACCENT}">'
                             f'<animate attributeName="opacity" values="0.2;1;0.2" dur="2.4s" begin="{delay:.2f}s" repeatCount="indefinite"/></circle>')
    stats = (f'<text x="48" y="492" font-family="{MONO}" font-size="17" fill="{ACCENT}">'
             f'{total} contributions · {active} active days · best day {best} · best streak {streak(days)} days</text>')
    sub = f"@{USER} — last 12 months, one building per day · updated daily"
    return frame(W, H, "Contribution City", sub, "".join(parts) + stats)

def fish(days):
    cols = weeks(days)
    W, H = 1200, 360
    cell, gap = 15, 4
    x0, y0 = 70, 120
    parts, empties = [], []
    for wi, col in enumerate(cols):
        for di, d in enumerate(col):
            x = x0 + wi * (cell + gap); y = y0 + di * (cell + gap)
            color = LEVELS[min(d["level"], 4)]
            parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{color}" stroke="#30363d" stroke-width="0.5"/>')
            if d["count"] == 0 and wi % 3 == 0 and di % 2 == 0:
                empties.append((x + cell / 2, y + cell / 2))
    for i, (cx, cy) in enumerate(empties[:60]):
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="2.6" fill="{ACCENT}" opacity="0.85">'
                     f'<animate attributeName="opacity" values="0.85;0.85;0" dur="14s" begin="{i * 0.22:.2f}s" repeatCount="indefinite"/></circle>')
    # fish swims left -> right across the tank, bobbing
    fish_svg = f'''
<g>
<animateTransform attributeName="transform" type="translate" values="60,215; 1060,215; 60,215" dur="28s" repeatCount="indefinite"/>
<g>
<animateTransform attributeName="transform" type="translate" values="0,0; 0,-16; 0,0" dur="3.2s" repeatCount="indefinite"/>
<path d="M0,0 Q26,-20 56,0 Q26,20 0,0 Z" fill="{ACCENT}"/>
<path d="M2,0 L-22,-15 L-22,15 Z" fill="#00e5a0"/>
<circle cx="42" cy="-4" r="4" fill="{BG}"/>
</g></g>'''
    sub = "the fish eats only the empty days — contribution days stay"
    return frame(W, H, "Fish Tank", sub, "".join(parts) + fish_svg)

def snake(days):
    cols = weeks(days)
    W, H = 1200, 300
    cell, gap = 15, 4
    x0, y0 = 70, 110
    parts, path = [], []
    for wi, col in enumerate(cols):
        order = range(7) if wi % 2 == 0 else range(6, -1, -1)
        for di in order:
            if di >= len(col): continue
            d = col[di]
            x = x0 + wi * (cell + gap); y = y0 + di * (cell + gap)
            parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{LEVELS[min(d["level"],4)]}" stroke="#30363d" stroke-width="0.5">'
                         f'<animate attributeName="opacity" values="1;1;0.15;0.15" keyTimes="0;{min(0.98,(wi*7+di)/max(len(days),1)):.3f};{min(0.99,(wi*7+di)/max(len(days),1)+0.01):.3f};1" dur="24s" repeatCount="indefinite"/></rect>')
            path.append(f"{x+cell/2},{y+cell/2}")
    pts = ";".join(path[::7])
    snake_svg = (f'<circle r="11" fill="{ACCENT}" stroke="{BG}" stroke-width="3">'
                 f'<animateMotion dur="24s" repeatCount="indefinite" values="{pts}"/></circle>'
                 f'<circle r="7" fill="#00e5a0" opacity="0.85">'
                 f'<animateMotion dur="24s" begin="-0.35s" repeatCount="indefinite" values="{pts}"/></circle>'
                 f'<circle r="5" fill="#26a641" opacity="0.7">'
                 f'<animateMotion dur="24s" begin="-0.7s" repeatCount="indefinite" values="{pts}"/></circle>')
    return frame(W, H, "Contribution Snake", "the snake eats the graph, day by day", "".join(parts) + snake_svg)


def main():
    days = fetch()
    os.makedirs("profile", exist_ok=True)
    open("profile/city-3d.svg", "w").write(city(days))
    open("profile/fish.svg", "w").write(fish(days))
    open("profile/snake.svg", "w").write(snake(days))
    print(f"drew city + fish from {len(days)} days, {sum(d['count'] for d in days)} contributions")

if __name__ == "__main__":
    main()
