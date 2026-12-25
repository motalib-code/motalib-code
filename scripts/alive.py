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
<stop offset="0" stop-color="#171233"/><stop offset="0.55" stop-color="#0b1026"/><stop offset="1" stop-color="#06222b"/></linearGradient>
<radialGradient id="glowP"><stop offset="0" stop-color="#7c4dff" stop-opacity="0.5"/><stop offset="1" stop-color="#7c4dff" stop-opacity="0"/></radialGradient>
<radialGradient id="glowT"><stop offset="0" stop-color="#00b8d9" stop-opacity="0.4"/><stop offset="1" stop-color="#00b8d9" stop-opacity="0"/></radialGradient></defs>
<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>
<ellipse cx="{w*0.85}" cy="-30" rx="{w*0.4}" ry="{h*0.8}" fill="url(#glowP)"/>
<ellipse cx="{w*0.1}" cy="{h}" rx="{w*0.35}" ry="{h*0.7}" fill="url(#glowT)"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17" fill="none" stroke="#3a4166"/>
<text x="48" y="52" font-family="{MONO}" font-size="19" font-weight="700" fill="{ACCENT}">{title}</text>
<text x="48" y="82" font-family="{MONO}" font-size="15" fill="{MUTED}">{sub}</text>
{body}
</svg>
'''

def city(days):
    import colorsys
    cols = weeks(days)
    W, H = 1200, 640
    total = sum(d["count"] for d in days)
    active = sum(1 for d in days if d["count"] > 0)
    parts = []
    # isometric diagonal city: week goes down-right, weekday goes up-right
    for wi, col in enumerate(cols):
        hue = 0.26 - 0.62 * (wi / max(len(cols)-1, 1))  # lime -> rainbow -> blue
        for di, d in enumerate(col):
            cx = 210 + wi * 13.5 + di * 15
            cy = 210 + wi * 6.2 - di * 8.5
            hgt = 4 + min(d["count"], 18) * 4.2
            light = 0.16 + min(d["level"], 4) * 0.11 if d["count"] else 0.10
            r, g, b = [int(v*255) for v in colorsys.hls_to_rgb(hue % 1.0, light, 0.85)]
            top = f"rgb({min(r+70,255)},{min(g+70,255)},{min(b+70,255)})"
            side = f"rgb({r},{g},{b})"
            s = 11
            delay = wi * 0.14 + di * 0.05
            parts.append(
                f'<g transform="translate({cx},{cy})"><g>'
                f'<animateTransform attributeName="transform" type="scale" values="1 0.15;1 1;1 1;1 0.15" keyTimes="0;0.18;0.82;1" dur="9s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
                f'<polygon points="0,{-hgt} {s},{-hgt-s*0.5} 0,{-hgt-s} {-s},{-hgt-s*0.5}" fill="{top}"/>'
                f'<polygon points="{-s},{-hgt-s*0.5} 0,{-hgt} 0,0 {-s},{-s*0.5}" fill="{side}" opacity="0.75"/>'
                f'<polygon points="{s},{-hgt-s*0.5} 0,{-hgt} 0,0 {s},{-s*0.5}" fill="{side}"/>'
                f'</g></g>')
            if d["count"] >= 8:
                parts.append(f'<circle cx="{cx}" cy="{cy-hgt-s-7}" r="3.2" fill="#ffffff">'
                             f'<animate attributeName="opacity" values="0;1;0" dur="2.2s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
                             f'<animate attributeName="cy" values="{cy-hgt-s-4};{cy-hgt-s-16}" dur="2.2s" begin="{delay:.2f}s" repeatCount="indefinite"/></circle>')
    stats = (f'<text x="48" y="600" font-family="{MONO}" font-size="15" fill="{MUTED}">'
             f'one building per day · taller = more contributions · {total} contributions · {active} active days · best streak {streak(days)} days</text>')
    return frame(W, H, "~/year-in-code", "", "".join(parts) + stats)

def fish(days):
    cols = weeks(days)
    W, H = 1200, 380
    total = sum(d["count"] for d in days)
    active = sum(1 for d in days if d["count"] > 0)
    empty = len(days) - active
    cell, gap = 16, 5
    x0, y0 = 64, 118
    parts = []
    for wi, col in enumerate(cols):
        for di, d in enumerate(col):
            x = x0 + wi * (cell + gap); y = y0 + di * (cell + gap)
            if d["count"]:
                shade = ["#3d5a00", "#5c8500", "#86b800", "#b7ff00"][min(d["level"], 4) - 1]
                parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{shade}"/>')
            else:
                parts.append(f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="2.4" fill="#9fd8ff" opacity="0.8">'
                             f'<animate attributeName="opacity" values="0.8;0.25;0.8" dur="3s" begin="{((wi+di)%9)*0.3:.1f}s" repeatCount="indefinite"/></circle>')
    fish_svg = f"""
<g><animateTransform attributeName="transform" type="translate" values="70,215; 1080,215; 70,215" dur="26s" repeatCount="indefinite"/>
<g><animateTransform attributeName="transform" type="translate" values="0,0; 0,-18; 0,0" dur="3s" repeatCount="indefinite"/>
<path d="M0,0 Q28,-22 60,0 Q28,22 0,0 Z" fill="{ACCENT}"/>
<g><animateTransform attributeName="transform" type="rotate" values="-14 0 0;14 0 0;-14 0 0" dur="0.7s" repeatCount="indefinite"/>
<path d="M2,0 L-26,-17 L-20,0 L-26,17 Z" fill="#00e5a0"/></g>
<path d="M22,-8 Q30,-22 40,-10 Q30,-4 22,-8 Z" fill="#00e5a0" opacity="0.85"/>
<circle cx="45" cy="-4" r="4.5" fill="#0b1026"/></g></g>"""
    stats = (f'<text x="48" y="345" font-family="{MONO}" font-size="16" fill="{MUTED}">'
             f'{active} active days · {total} contributions · {empty} empty days of fish food</text>'
             f'<text x="1152" y="345" font-family="{MONO}" font-size="15" fill="{MUTED}" text-anchor="end">refilled daily</text>')
    bubbles = "".join(
        f'<circle cx="{120+i*95}" cy="300" r="{3+i%4}" fill="none" stroke="#9fd8ff" stroke-opacity="0.7">'
        f'<animate attributeName="cy" values="305;105" dur="{5+i%4}s" begin="{i*0.8:.1f}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;0.8;0" dur="{5+i%4}s" begin="{i*0.8:.1f}s" repeatCount="indefinite"/></circle>'
        for i in range(11))
    waves = "".join(
        f'<path d="M0,{92+i*7} Q150,{84+i*7} 300,{92+i*7} T600,{92+i*7} T900,{92+i*7} T1200,{92+i*7}" fill="none" stroke="#3fa9d9" stroke-opacity="0.28" stroke-width="2">'
        f'<animate attributeName="d" values="M0,{92+i*7} Q150,{84+i*7} 300,{92+i*7} T600,{92+i*7} T900,{92+i*7} T1200,{92+i*7};M0,{92+i*7} Q150,{100+i*7} 300,{92+i*7} T600,{92+i*7} T900,{92+i*7} T1200,{92+i*7};M0,{92+i*7} Q150,{84+i*7} 300,{92+i*7} T600,{92+i*7} T900,{92+i*7} T1200,{92+i*7}" dur="{3+i}s" repeatCount="indefinite"/></path>'
        for i in range(3))
    body = (waves + bubbles + f'<text x="1152" y="52" font-family="{MONO}" font-size="15" fill="{MUTED}" text-anchor="end">'
            f'the fish only eats empty days. the commits stay.</text>' + "".join(parts) + fish_svg + stats)
    return frame(W, H, "~/fish-tank", "", body)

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
