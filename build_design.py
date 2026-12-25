#!/usr/bin/env python3
"""Original profile-panel generator for motalib-code (written by Lux)."""
import html, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
ACCENT = "#B7FF00"
BG1, BG2 = "#0d1117", "#161b22"
TEXT, MUTED = "#e6edf3", "#8b949e"
FONT = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Consolas, Menlo, monospace"

def esc(s): return html.escape(s, quote=True)

def panel(w, h, body, extra_defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{BG1}"><animate attributeName="stop-color" values="{BG1};#101a14;{BG1}" dur="9s" repeatCount="indefinite"/></stop><stop offset="1" stop-color="{BG2}"><animate attributeName="stop-color" values="{BG2};#0d1f16;{BG2}" dur="9s" repeatCount="indefinite"/></stop>
</linearGradient>
<linearGradient id="acc" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="#00e5a0"/>
</linearGradient>
{extra_defs}
</defs>
<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>
<rect x="-300" y="0" width="220" height="{h}" fill="#ffffff" opacity="0.045" transform="skewX(-18)">
<animate attributeName="x" values="-350;{w+150}" dur="7s" repeatCount="indefinite"/></rect>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17" fill="none" stroke="#30363d"/>
{body}
</svg>
'''

def dots(w, h, n=26, seed=7):
    out, x = [], seed
    for i in range(n):
        x = (x * 1103515245 + 12345) % 2147483648
        cx = 30 + x % (w - 60); cy = 24 + (x // 97) % (h - 48); r = 1.6 + (x % 3)
        delay = (i % 9) * 0.45
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ACCENT}" opacity="0.25">'
                   f'<animate attributeName="opacity" values="0.08;0.55;0.08" dur="3.6s" begin="{delay}s" repeatCount="indefinite"/></circle>')
    return "".join(out)

def chip(x, y, label):
    w = 26 + len(label) * 8.2
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="#21262d" stroke="#30363d"/>'
            f'<text x="{x + w/2:.0f}" y="{y + 22}" font-family="{MONO}" font-size="14" fill="{TEXT}" text-anchor="middle">{esc(label)}</text>'), w

# ---- hero ----
chips, cx = [], 64
for c in ["@motalib-code", "GEC Bhubaneswar", "shipping in public"]:
    s, w = chip(cx, 268, c); chips.append(s); cx += w + 14
hero_body = dots(1200, 360) + f'''
<circle cx="1052" cy="86" r="54" fill="none" stroke="url(#acc)" stroke-width="3" opacity="0.8">
<animate attributeName="r" values="48;58;48" dur="4s" repeatCount="indefinite"/></circle>
<circle cx="1052" cy="86" r="10" fill="{ACCENT}"/>
<text x="64" y="92" font-family="{MONO}" font-size="19" fill="{ACCENT}">$ whoami</text>
<text x="64" y="162" font-family="{FONT}" font-size="64" font-weight="700" fill="{TEXT}">SK Motalib</text>
<g font-family="{FONT}" font-size="30" font-weight="600">
<text x="64" y="214" fill="{ACCENT}" opacity="1">AI/ML developer<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.28;0.34;0.94;1" dur="9s" repeatCount="indefinite"/></text>
<text x="64" y="214" fill="#00e5a0" opacity="0">frontend builder<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.30;0.36;0.60;0.66;1" dur="9s" repeatCount="indefinite"/></text>
<text x="64" y="214" fill="#7ee787" opacity="0">hackathon builder<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.62;0.68;0.94;1" dur="9s" repeatCount="indefinite"/></text>
</g>
<rect x="380" y="190" width="14" height="30" fill="{ACCENT}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
<rect x="64" y="232" width="150" height="5" rx="2.5" fill="url(#acc)"><animate attributeName="width" values="60;340;60" dur="6s" repeatCount="indefinite"/></rect>
{''.join(chips)}
'''
open(f"{OUT}/hero.svg", "w").write(panel(1200, 360, hero_body))

# ---- about ----
lines = [
    ("I build AI that solves real problems.", True),
    ("Open source, hackathons: idea to live prototype, fast.", False),
    ("", False),
    ("B.Tech CSE (AI & ML) student at Gandhi Engineering College,", False),
    ("Bhubaneswar. I build AI + frontend products: computer vision,", False),
    ("intelligent dashboards and emergency-response systems.", False),
    ("", False),
    ("Right now: building in public and writing Asaan Tech Tips.", False),
]
texts = [f'<g font-family="{FONT}" font-size="27" font-weight="700">'
 '<text x="64" y="104" fill="#ffffff">I build AI that solves real problems.'
 '<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.42;0.5;0.92;1" dur="10s" repeatCount="indefinite"/></text>'
 '<text x="64" y="104" fill="{ACCENT}" opacity="0">Open source: idea to live prototype, fast.'
 '<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.44;0.52;0.92;1" dur="10s" repeatCount="indefinite"/></text></g>']
for i, (t, bold) in enumerate(lines):
    if i < 2: continue
    if t:
        texts.append(f'<text x="64" y="{104 + i*34}" font-family="{FONT}" font-size="{"27" if bold else "22"}" '
                     f'font-weight="{"700" if bold else "400"}" fill="{"#ffffff" if bold else MUTED}">{esc(t)}</text>')
about_body = dots(1200, 400, 18, 13) + f'''
<text x="64" y="58" font-family="{MONO}" font-size="18" fill="{ACCENT}">// about</text>
{''.join(texts)}
'''
open(f"{OUT}/about.svg", "w").write(panel(1200, 400, about_body))

# ---- link cards ----
def link_card(fname, label, handle):
    body = f'''
<circle cx="58" cy="55" r="17" fill="none" stroke="url(#acc)" stroke-width="3"><animate attributeName="r" values="15;20;15" dur="2.6s" repeatCount="indefinite"/></circle>
<circle cx="58" cy="55" r="5" fill="{ACCENT}"/>
<text x="96" y="50" font-family="{FONT}" font-size="24" font-weight="700" fill="{TEXT}">{esc(label)}</text>
<text x="96" y="80" font-family="{MONO}" font-size="16" fill="{MUTED}">{esc(handle)}</text>
<text x="540" y="66" font-family="{FONT}" font-size="26" fill="{ACCENT}">&#8599;<animate attributeName="y" values="66;56;66" dur="1.8s" repeatCount="indefinite"/></text>
'''
    open(f"{OUT}/{fname}", "w").write(panel(590, 110, body))

link_card("link-1.svg", "LinkedIn", "in/sk-motalib-")
link_card("link-2.svg", "Blog — Asaan Tech Tips", "asaantechtips.blogspot.com")

# ---- section header ----
header_body = f'''
<text x="64" y="72" font-family="{FONT}" font-size="38" font-weight="700" fill="{TEXT}">Featured work</text>
<text x="64" y="104" font-family="{MONO}" font-size="16" fill="{MUTED}">things I built</text>
<rect x="820" y="44" width="316" height="6" rx="3" fill="url(#acc)"><animate attributeName="width" values="80;316;80" dur="5s" repeatCount="indefinite"/><animate attributeName="x" values="1056;820;1056" dur="5s" repeatCount="indefinite"/></rect>
'''
open(f"{OUT}/header-work.svg", "w").write(panel(1200, 130, header_body))

# ---- project cards ----
projects = [
    ("CortexRank", "Resume–JD matching with FAISS + BM25 hybrid", "retrieval, cross-encoder reranking and LLM scoring.", "Python", "#3572A5"),
    ("Swasti AI Assistance", "Intelligent virtual assistant for queries,", "recommendations and everyday task support.", "Python", "#3572A5"),
    ("AI Legal Contract Analyzer", "NLP + ML tool that extracts key clauses and", "summarises legal contracts in plain English.", "Python", "#3572A5"),
    ("Chess Game on AWS", "Playable chess game built and deployed", "with Python on AWS.", "Python", "#3572A5"),
]
for i, (name, d1, d2, lang, color) in enumerate(projects, 1):
    body = dots(590, 190, 16, 20 + i) + f'''<rect x="0" y="0" width="590" height="5" fill="url(#acc)"><animate attributeName="opacity" values="0.35;1;0.35" dur="3s" begin="{i*0.5}s" repeatCount="indefinite"/></rect>
<text x="36" y="58" font-family="{FONT}" font-size="26" font-weight="700" fill="{TEXT}">{esc(name)}</text>
<text x="36" y="94" font-family="{FONT}" font-size="17" fill="{MUTED}">{esc(d1)}</text>
<text x="36" y="120" font-family="{FONT}" font-size="17" fill="{MUTED}">{esc(d2)}</text>
<circle cx="44" cy="158" r="7" fill="{color}"/>
<text x="60" y="164" font-family="{MONO}" font-size="15" fill="{MUTED}">{esc(lang)}</text>
<text x="530" y="164" font-family="{MONO}" font-size="15" fill="{ACCENT}">repo &#8599;</text>
'''
    open(f"{OUT}/project-{i}.svg", "w").write(panel(590, 190, body))

# ---- tools ----
tools = ["Python", "JavaScript", "React", "HTML5", "CSS3", "FastAPI", "TensorFlow",
         "PyTorch", "scikit-learn", "MongoDB", "MySQL", "AWS", "Firebase", "Git"]
chips, cx, cy = [], 64, 78
for t in tools:
    s, w = chip(cx, cy, t)
    if cx + w > 1140:
        cx, cy = 64, cy + 50
        s, w = chip(cx, cy, t)
    chips.append(s); cx += w + 12
tools_body = f'''
<text x="64" y="52" font-family="{MONO}" font-size="18" fill="{ACCENT}">// tools I use</text>
{''.join(chips)}
'''
open(f"{OUT}/tools.svg", "w").write(panel(1200, 210, tools_body))
print("generated:", sorted(os.listdir(OUT)))
