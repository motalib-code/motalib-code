#!/usr/bin/env python3
"""v3 panels matching the screenshot style, authored by Lux."""
import html, os, random
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
ACCENT, TEXT, MUTED = "#B7FF00", "#f0f3f8", "#a7b0c2"
FONT = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Consolas, Menlo, monospace"
def esc(s): return html.escape(s, quote=True)

def defs(w, h, seed=3):
    rnd = random.Random(seed)
    stars = "".join(
        f'<circle cx="{rnd.randint(20,w-20)}" cy="{rnd.randint(15,h-15)}" r="{rnd.choice([1,1,1.5])}" fill="#cdd7ff" opacity="{rnd.choice([.25,.4,.6])}">'
        f'<animate attributeName="opacity" values="0.15;0.7;0.15" dur="{rnd.choice([3,4,5])}s" begin="{rnd.randint(0,30)/10}s" repeatCount="indefinite"/></circle>'
        for _ in range(70))
    return f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#171233"/><stop offset="0.55" stop-color="#0b1026"/><stop offset="1" stop-color="#06222b"/></linearGradient>
<radialGradient id="glowP"><stop offset="0" stop-color="#7c4dff" stop-opacity="0.55"/><stop offset="1" stop-color="#7c4dff" stop-opacity="0"/></radialGradient>
<radialGradient id="glowT"><stop offset="0" stop-color="#00b8d9" stop-opacity="0.45"/><stop offset="1" stop-color="#00b8d9" stop-opacity="0"/></radialGradient>
<radialGradient id="glowL"><stop offset="0" stop-color="#b7ff00" stop-opacity="0.35"/><stop offset="1" stop-color="#b7ff00" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" rx="20" fill="url(#bg)"/>
<ellipse cx="{w*0.16}" cy="-40" rx="{w*0.42}" ry="{h*0.85}" fill="url(#glowP)"><animate attributeName="opacity" values="0.65;1;0.65" dur="6s" repeatCount="indefinite"/></ellipse>
<ellipse cx="{w*0.92}" cy="{h*0.75}" rx="{w*0.36}" ry="{h*0.8}" fill="url(#glowT)"><animate attributeName="opacity" values="1;0.55;1" dur="7s" repeatCount="indefinite"/></ellipse>
<ellipse cx="{w*0.52}" cy="{h+50}" rx="{w*0.34}" ry="{h*0.62}" fill="url(#glowL)"/>
{stars}
<rect x="-260" y="0" width="190" height="{h}" fill="#ffffff" opacity="0.05" transform="skewX(-16)"><animate attributeName="x" values="-320;{w+160}" dur="6.5s" repeatCount="indefinite"/></rect>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="19" fill="none" stroke="#3a4166"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="19" fill="none" stroke="{ACCENT}" stroke-opacity="0.35" stroke-dasharray="26 340"><animate attributeName="stroke-dashoffset" values="366;0" dur="7s" repeatCount="indefinite"/></rect>'''

def panel(w, h, body, seed=3):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">{defs(w,h,seed)}{body}</svg>\n'

# HERO
orbit = ""
for r in (58, 92, 128):
    orbit += f'<circle cx="1005" cy="170" r="{r}" fill="none" stroke="#8fa3d9" stroke-opacity="0.35" stroke-dasharray="3 6"/>'
for i, (r, col, dur) in enumerate([(58, "#00e5ff", 7), (92, "#b7ff00", 11), (128, "#ff7a45", 15), (92, "#8b7cff", 11)]):
    orbit += (f'<g><animateTransform attributeName="transform" type="rotate" from="{i*90} 1005 170" to="{i*90+360} 1005 170" dur="{dur}s" repeatCount="indefinite"/>'
              f'<circle cx="{1005+r}" cy="170" r="5" fill="{col}"/></g>')
hero = f'''
<text x="64" y="72" font-family="{MONO}" font-size="20" fill="{ACCENT}">~ $</text>
<rect x="112" y="52" width="12" height="24" fill="{ACCENT}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
<text x="64" y="152" font-family="{FONT}" font-size="72" font-weight="800" fill="{TEXT}">Sk Motalib<animate attributeName="opacity" values="1;0.86;1" dur="4s" repeatCount="indefinite"/></text>
<text x="64" y="202" font-family="{FONT}" font-size="27" fill="{MUTED}">AI/ML developer <tspan fill="{ACCENT}">/</tspan> frontend builder <tspan fill="{ACCENT}">/</tspan> hackathon builder</text>
<rect x="64" y="238" width="196" height="40" rx="20" fill="{ACCENT}"/>
<text x="162" y="265" font-family="{MONO}" font-size="17" font-weight="700" fill="#10160a" text-anchor="middle">@motalib-code</text>
<rect x="276" y="238" width="252" height="40" rx="20" fill="#141a33" stroke="#3a4166"/>
<circle cx="302" cy="258" r="5" fill="#26d07c"><animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/></circle>
<text x="318" y="265" font-family="{MONO}" font-size="16" fill="{TEXT}">GEC Bhubaneswar 2028</text>
{orbit}
<circle cx="1005" cy="170" r="27" fill="{ACCENT}"/>
<text x="1005" y="179" font-family="{MONO}" font-size="21" font-weight="800" fill="#10160a" text-anchor="middle">&lt;/&gt;</text>
'''
open(f"{OUT}/hero.svg", "w").write(panel(1200, 340, hero, 5))

# ABOUT
about = f'''
<text x="48" y="50" font-family="{MONO}" font-size="17" fill="{ACCENT}">~/about</text>
<g font-family="{FONT}" font-size="30" font-weight="700">
<text x="48" y="104" fill="{TEXT}">I build AI that solves real problems.
<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.4;0.48;0.92;1" dur="12s" repeatCount="indefinite"/></text>
<text x="48" y="104" fill="{TEXT}" opacity="0">Open source: AboutCode, CircuitVerse, Meshery.
<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.42;0.5;0.72;0.8;1" dur="12s" repeatCount="indefinite"/></text>
<text x="48" y="104" fill="{TEXT}" opacity="0">Hackathons: idea to live prototype, fast.
<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.74;0.82;0.96;1" dur="12s" repeatCount="indefinite"/></text>
</g>
<rect x="48" y="118" width="86" height="5" rx="2.5" fill="{ACCENT}"><animate attributeName="width" values="40;150;40" dur="6s" repeatCount="indefinite"/></rect>
<text x="48" y="166" font-family="{FONT}" font-size="21" fill="{MUTED}">B.Tech CSE (AI &amp; ML) student at Gandhi Engineering College, Bhubaneswar, graduating</text>
<text x="48" y="198" font-family="{FONT}" font-size="21" fill="{MUTED}">2028. I build AI + frontend products: computer vision, intelligent dashboards and</text>
<text x="48" y="230" font-family="{FONT}" font-size="21" fill="{MUTED}">emergency-response systems, and contribute to open source for GSoC 2027.</text>
<circle cx="56" cy="282" r="6" fill="#26d07c"><animate attributeName="opacity" values="1;0.25;1" dur="2s" repeatCount="indefinite"/></circle>
<text x="76" y="290" font-family="{FONT}" font-size="20" font-weight="600" fill="{TEXT}">Right now: building Odisha Road Intelligence and preparing for GSoC 2027 with AboutCode.</text>
'''
open(f"{OUT}/about.svg", "w").write(panel(1200, 330, about, 9))

# LINK CARDS
def link(fname, label, handle, icon, seed):
    body = f'''
<circle cx="70" cy="65" r="34" fill="#232a4d" stroke="#3a4166"/>
<text x="70" y="76" font-family="{MONO}" font-size="24" font-weight="800" fill="#6cb8ff" text-anchor="middle">{icon}</text>
<text x="128" y="58" font-family="{FONT}" font-size="19" fill="{MUTED}">{esc(label)}</text>
<text x="128" y="94" font-family="{FONT}" font-size="29" font-weight="700" fill="{TEXT}">{esc(handle)}</text>
<text x="520" y="78" font-family="{MONO}" font-size="24" fill="#6cb8ff">-&gt;<animate attributeName="x" values="512;528;512" dur="1.8s" repeatCount="indefinite"/></text>
'''
    open(f"{OUT}/{fname}", "w").write(panel(590, 130, body, seed))
link("link-1.svg", "LinkedIn", "in/sk-motalib-", "in", 11)
link("link-2.svg", "GitHub", "@motalib-code", "&lt;/&gt;", 12)

# FEATURED HEADER
fh = f'''
<text x="40" y="46" font-family="{MONO}" font-size="18" fill="{ACCENT}">~/featured-work</text>
<text x="1160" y="46" font-family="{MONO}" font-size="15" fill="{MUTED}" text-anchor="end">things I built</text>
<rect x="0" y="66" width="1200" height="4" fill="{ACCENT}" opacity="0.7"><animate attributeName="opacity" values="0.25;0.9;0.25" dur="4s" repeatCount="indefinite"/></rect>
'''
open(f"{OUT}/header-work.svg", "w").write(panel(1200, 76, fh, 13))

# PROJECTS
projects = [
    ("ODISHA-ROAD-INTELLIGENCE", "AI traffic management, accident detection and", "emergency response for Odisha roads.", "JavaScript", "#f1e05a", "#b7ff00", "#2d4a1e"),
    ("RoadAthena_GoaBuildathon", "YOLO accident detection with congestion-aware", "ambulance routing.", "Python", "#3572A5", "#00c8ff", "#173a5e"),
    ("repsquad-100", "Beginner fitness app friends use together:", "daily missions and photo proof.", "JavaScript", "#f1e05a", "#a78bfa", "#33255e"),
    ("shipready", "Atlassian Rovo agent answering: is this", "version ready to ship?", "JavaScript", "#f1e05a", "#ff7a45", "#5e2b1e"),
]
for i, (name, d1, d2, lang, lc, ac, blob) in enumerate(projects, 1):
    body = f'''
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="{3.4+i*0.5}s" repeatCount="indefinite"/>
<circle cx="560" cy="-30" r="120" fill="{blob}" opacity="0.75"/>
<text x="36" y="62" font-family="{FONT}" font-size="27" font-weight="800" fill="{TEXT}">{esc(name)}</text>
<text x="36" y="102" font-family="{FONT}" font-size="18" fill="{MUTED}">{esc(d1)}</text>
<text x="36" y="130" font-family="{FONT}" font-size="18" fill="{MUTED}">{esc(d2)}</text>
<circle cx="44" cy="172" r="7" fill="{lc}"/>
<text x="62" y="179" font-family="{FONT}" font-size="16" fill="{MUTED}">{esc(lang)}</text>
<text x="554" y="179" font-family="{MONO}" font-size="16" font-weight="700" fill="{ac}" text-anchor="end">open repo -&gt;<animate attributeName="opacity" values="1;0.45;1" dur="2.4s" begin="{i*0.4}s" repeatCount="indefinite"/></text>
</g>
'''
    open(f"{OUT}/project-{i}.svg", "w").write(panel(590, 205, body, 20 + i))

# TOOLS header (icons come from skillicons in README)
tools = f'''
<text x="40" y="48" font-family="{MONO}" font-size="18" fill="{ACCENT}">~/tools</text>
<text x="1160" y="48" font-family="{MONO}" font-size="15" fill="{MUTED}" text-anchor="end">what I build with</text>
'''
open(f"{OUT}/tools.svg", "w").write(panel(1200, 76, tools, 31))
print("v3 panels generated")

# CONTRIBUTIONS MENTION PANEL
stats = [("378", "contributions", "last 12 months"), ("86", "active days", "of coding"),
         ("19", "days best streak", "in a row"), ("15", "best day", "contributions"),
         ("113", "public repos", "on GitHub")]
cells = ""
for i, (num, label, sub) in enumerate(stats):
    x = 70 + i * 222
    cells += f'''
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="{3+i*0.6}s" repeatCount="indefinite"/>
<text x="{x}" y="128" font-family="{FONT}" font-size="58" font-weight="800" fill="{ACCENT}">{num}
<animate attributeName="opacity" values="1;0.75;1" dur="3s" begin="{i*0.4}s" repeatCount="indefinite"/></text>
<text x="{x}" y="162" font-family="{FONT}" font-size="19" font-weight="700" fill="{TEXT}">{label}</text>
<text x="{x}" y="188" font-family="{MONO}" font-size="14" fill="{MUTED}">{sub}</text></g>'''
    if i < 4:
        cells += f'<line x1="{x+196}" y1="82" x2="{x+196}" y2="188" stroke="#3a4166"/>'
contrib = f'''
<text x="48" y="50" font-family="{MONO}" font-size="18" fill="{ACCENT}">~/contributions</text>
<text x="1152" y="50" font-family="{MONO}" font-size="15" fill="{MUTED}" text-anchor="end">@motalib-code · updated 25 Dec 2026</text>
{cells}
'''
open(f"{OUT}/contributions.svg", "w").write(panel(1200, 225, contrib, 41))
print("contributions panel generated")
