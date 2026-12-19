"""Generates the animated SVG artwork used by the profile README.

    python scripts/generate.py

Writes assets/hero.svg, assets/terminal.svg, assets/neofetch.svg and assets/killchain.svg.
Everything is plain SVG with CSS animations: GitHub plays those inside README images,
and no outside service is involved. Edit the text below and run the script again.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG, PANEL, BORDER = "#0d1117", "#0b0f14", "#1f2a37"
ACCENT, GREEN, BLUE, RED, MUTED, TEXT = "#00ffcc", "#7ee787", "#79c0ff", "#ff5f56", "#8b949e", "#c9d1d9"
FONT = "'Fira Code','JetBrains Mono','Cascadia Code',Consolas,'Liberation Mono','Courier New',monospace"
CW = 0.6  # monospace character width, as a fraction of the font size


def tw(text, size):
    """Width of a monospace string; also used as textLength so every font lines up."""
    return round(len(text) * size * CW, 2)


# ---------------------------------------------------------------------------- hero
def hero():
    W, H = 1200, 300
    name = "RUSHABH BORISAGAR"
    sub = "offensive security researcher  //  web - android - ios"
    rain = []
    cols = 34
    glyphs = "0123456789ABCDEF"
    for i in range(cols):
        x = 18 + i * (W - 36) / (cols - 1)
        seq = "".join(glyphs[(i * 7 + k * 5) % 16] for k in range(14))
        dur = 6 + (i * 37 % 7)
        delay = -((i * 13) % 9)
        op = 0.10 + (i * 11 % 5) * 0.035
        tspans = "".join(
            f'<tspan x="{x:.0f}" dy="22">{c}</tspan>' for c in seq
        )
        rain.append(
            f'<text class="rain" style="animation-duration:{dur}s;animation-delay:{delay}s;opacity:{op:.2f}" '
            f'y="-330">{tspans}</text>'
        )
    nsize, ssize = 66, 22
    nw, sw = tw(name, nsize), tw(sub, ssize)
    nx, sx = (W - nw) / 2, (W - sw) / 2
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Rushabh Borisagar - offensive security researcher">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#05080d"/><stop offset="0.6" stop-color="{BG}"/><stop offset="1" stop-color="#062a2a"/>
  </linearGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/><stop offset="0.5" stop-color="{ACCENT}" stop-opacity="0.13"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </linearGradient>
  <pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse">
    <path d="M30 0H0V30" fill="none" stroke="{ACCENT}" stroke-opacity="0.05"/>
  </pattern>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <style>
    text {{ font-family: {FONT}; }}
    .rain {{ fill: {ACCENT}; font-size: 15px; animation: fall linear infinite; }}
    @keyframes fall {{ from {{ transform: translateY(0); }} to {{ transform: translateY({H + 340}px); }} }}
    .scan {{ animation: scan 5s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateY(-80px); }} to {{ transform: translateY({H + 20}px); }} }}
    .name {{ fill: #e6fffa; font-size: {nsize}px; font-weight: 700; }}
    .g1 {{ fill: {ACCENT}; animation: g1 3.2s steps(1) infinite; }}
    .g2 {{ fill: {RED}; animation: g2 3.2s steps(1) infinite; }}
    @keyframes g1 {{ 0%,86%,100% {{ transform: translate(0,0); opacity: 0; }} 88% {{ transform: translate(-5px,2px); opacity: .85; }} 91% {{ transform: translate(4px,-2px); opacity: .85; }} 94% {{ transform: translate(-2px,0); opacity: .6; }} }}
    @keyframes g2 {{ 0%,86%,100% {{ transform: translate(0,0); opacity: 0; }} 88% {{ transform: translate(5px,-2px); opacity: .8; }} 91% {{ transform: translate(-4px,2px); opacity: .8; }} 94% {{ transform: translate(2px,1px); opacity: .5; }} }}
    .sub {{ fill: {TEXT}; font-size: {ssize}px; }}
    .reveal {{ animation: type 2.6s steps({len(sub)}) 0.8s forwards; }}
    @keyframes type {{ to {{ transform: translateX({sw + 8:.0f}px); }} }}
    .caret {{ fill: {ACCENT}; animation: caret 2.6s steps({len(sub)}) 0.8s forwards, blink 1s steps(1) 3.4s infinite; }}
    @keyframes caret {{ to {{ transform: translateX({sw:.0f}px); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .tag {{ fill: {ACCENT}; font-size: 13px; letter-spacing: 3px; }}
    .stamp {{ animation: blink 1.6s steps(1) infinite; }}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  {"".join(rain)}
  <rect class="scan" width="{W}" height="80" fill="url(#scan)"/>
  <text class="tag" x="36" y="44">[ SESSION 0x1337 ]</text>
  <text class="tag stamp" x="{W - 36}" y="44" text-anchor="end">&#9679; ACCESS GRANTED</text>
  <g>
    <text class="name g2" x="{nx:.1f}" y="152" textLength="{nw}" lengthAdjust="spacingAndGlyphs">{name}</text>
    <text class="name g1" x="{nx:.1f}" y="152" textLength="{nw}" lengthAdjust="spacingAndGlyphs">{name}</text>
    <text class="name" x="{nx:.1f}" y="152" textLength="{nw}" lengthAdjust="spacingAndGlyphs">{name}</text>
  </g>
  <clipPath id="reveal"><rect class="reveal" x="{sx - sw - 8:.1f}" y="180" width="{sw + 8:.0f}" height="36"/></clipPath>
  <text class="sub" clip-path="url(#reveal)" x="{sx:.1f}" y="206" textLength="{sw}" lengthAdjust="spacingAndGlyphs">{escape(sub)}</text>
  <rect class="caret" x="{sx:.1f}" y="188" width="12" height="24"/>
  <text class="tag" x="36" y="{H - 30}" fill-opacity="0.7">root@rushabh:~# _</text>
  <text class="tag" x="{W - 36}" y="{H - 30}" text-anchor="end" fill-opacity="0.7">authorized scope only</text>
  <rect width="{W}" height="{H}" rx="18" fill="none" stroke="{ACCENT}" stroke-opacity="0.35"/>
</g>
</svg>'''
    (OUT / "hero.svg").write_text(svg, encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------- terminal
# (kind, text): "cmd" is typed after the prompt, everything else appears as output.
SESSION = [
    ("cmd", "ssh guest@rushabh.sec"),
    ("muted", "Warning: Permanently added 'rushabh.sec' to the list of known hosts."),
    ("muted", "authenticating  [####################]  100%"),
    ("accent", ">> access granted. welcome, guest."),
    ("gap", ""),
    ("cmd", "whoami"),
    ("text", "rushabh_borisagar :: offensive security researcher"),
    ("gap", ""),
    ("cmd", "cat focus.txt"),
    ("pair", "[web]     |sqli - xss - auth & session flaws - business logic"),
    ("pair", "[android] |ssl pinning bypass - frida - interception - reversing"),
    ("pair", "[ios]     |jailbroken device testing - usbmux - private APIs"),
    ("gap", ""),
    ("cmd", "cat /etc/motd"),
    ("accent", '"break it. understand it. report it responsibly."'),
    ("gap", ""),
    ("cursor", ""),
]


def terminal():
    W = 900
    size, lh = 15, 22
    x0, top = 26, 62
    cycle = 0.6 + sum((max(0.4, len(t) / 22) + 0.5) if k == 'cmd' else (0.35 if k not in ('gap', 'cursor') else 0) for k, t in SESSION) + 6.0
    t = 0.6
    rows, css = [], []
    y = top
    cps = 22  # typing speed, characters per second
    for i, (kind, text) in enumerate(SESSION):
        if kind == "gap":
            y += lh * 0.55
            continue
        cls = f"l{i}"
        if kind == "cmd":
            start = t
            dur = max(0.4, len(text) / cps)
            t += dur + 0.5
            px = x0 + tw("$ ", size)
            w = tw(text, size)
            rows.append(f'<text x="{x0}" y="{y:.0f}" class="p {cls}v">$</text>'
                        f'<text x="{px:.1f}" y="{y:.0f}" class="c" textLength="{w}" lengthAdjust="spacingAndGlyphs">{escape(text)}</text>'
                        f'<rect class="cov {cls}t" x="{px - 2:.1f}" y="{y - size}" width="{w + 6:.0f}" height="{lh}"/>')
            a, b = start / cycle * 100, (start + dur) / cycle * 100
            css.append(f".{cls}v{{animation:{cls}v {cycle}s infinite}}@keyframes {cls}v{{0%,{a - 0.01:.2f}%{{opacity:0}}{a:.2f}%,97%{{opacity:1}}100%{{opacity:0}}}}")
            css.append(f".{cls}t{{animation:{cls}t {cycle}s infinite}}@keyframes {cls}t{{0%,{a:.2f}%{{transform:translateX(0)}}"
                       f"{b:.2f}%,97%{{transform:translateX({w + 8:.0f}px)}}100%{{transform:translateX(0)}}}}")
            css.append(f".{cls}t{{animation-timing-function:steps({max(1, len(text))})}}")
        elif kind == "cursor":
            start = t
            a = start / cycle * 100
            rows.append(f'<text x="{x0}" y="{y:.0f}" class="p {cls}v">$</text>'
                        f'<rect class="cur {cls}v" x="{x0 + tw("$ ", size):.1f}" y="{y - size + 2}" width="9" height="{size + 2}"/>')
            css.append(f".{cls}v{{animation:{cls}v {cycle}s infinite}}@keyframes {cls}v{{0%,{a - 0.01:.2f}%{{opacity:0}}{a:.2f}%,97%{{opacity:1}}100%{{opacity:0}}}}")
        else:
            start = t
            t += 0.35
            a = start / cycle * 100
            if kind == "pair":
                left, right = text.split("|")
                body = (f'<tspan class="k">{escape(left)}</tspan><tspan class="o">{escape(right)}</tspan>')
                full = left + right
            else:
                body, full = escape(text), text
            klass = {"muted": "m", "accent": "a", "text": "o", "pair": "o"}[kind]
            rows.append(f'<text x="{x0}" y="{y:.0f}" class="{klass} {cls}v" textLength="{tw(full, size)}" lengthAdjust="spacingAndGlyphs">{body}</text>')
            css.append(f".{cls}v{{animation:{cls}v {cycle}s infinite}}@keyframes {cls}v{{0%,{a - 0.01:.2f}%{{opacity:0}}{a:.2f}%,97%{{opacity:1}}100%{{opacity:0}}}}")
        y += lh
    H = int(y + 18)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal: whoami - offensive security researcher focusing on web, Android and iOS">
<style>
  text {{ font-family: {FONT}; font-size: {size}px; white-space: pre; }}
  .p {{ fill: {GREEN}; font-weight: 700; }} .c {{ fill: #e6edf3; }} .m {{ fill: {MUTED}; }}
  .a {{ fill: {ACCENT}; }} .o {{ fill: {TEXT}; }} .k {{ fill: {BLUE}; }}
  .cov {{ fill: {PANEL}; }}
  .cur {{ fill: {ACCENT}; }}
  .bar {{ font-size: 13px; fill: {MUTED}; }}
  {"".join(css)}
</style>
<rect width="{W}" height="{H}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
<path d="M0 12a12 12 0 0 1 12-12h{W - 24}a12 12 0 0 1 12 12v24H0z" fill="#161b22"/>
<circle cx="22" cy="18" r="6" fill="{RED}"/><circle cx="42" cy="18" r="6" fill="#ffbd2e"/><circle cx="62" cy="18" r="6" fill="#27c93f"/>
<text class="bar" x="{W / 2}" y="23" text-anchor="middle">guest@rushabh: ~</text>
{"".join(rows)}
</svg>'''
    (OUT / "terminal.svg").write_text(svg, encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------- neofetch
LOCK = r"""
        .-""-.
       / .--. \
      / /    \ \
      | |    | |
      | |.-""-.|
     ///`.::::.`\
    ||| ::/  \:: ;
    ||; ::\__/:: ;
     \\\ '::::' /
      `=':-..-'`
"""

INFO = [
    ("title", "rushabh@sec"),
    ("rule", "-----------"),
    ("kv", "OS", "Kali GNU/Linux x86_64"),
    ("kv", "Role", "Offensive Security Researcher"),
    ("kv", "Focus", "Web - Android - iOS"),
    ("kv", "Method", "Manual first, tools second"),
    ("kv", "Arsenal", "Burp - Frida - Objection - JADX - Nmap"),
    ("kv", "", "Wireshark - Metasploit - Python - Go"),
    ("kv", "Hunting", "HackerOne - Bugcrowd - Intigriti"),
    ("kv", "Rules", "Authorized scope, responsible disclosure"),
    ("kv", "Uptime", "always probing"),
]


def neofetch():
    W, size, lh = 900, 15, 23
    art = [l for l in LOCK.split("\n") if l.strip()]
    ax, ay = 34, 70
    ix = 330
    rows = []
    for i, line in enumerate(art):
        rows.append(f'<text class="art" x="{ax}" y="{ay + i * lh}" style="animation-delay:{i * 0.07:.2f}s">{escape(line)}</text>')
    y = 58
    for i, item in enumerate(INFO):
        d = f'style="animation-delay:{0.6 + i * 0.12:.2f}s"'
        if item[0] == "title":
            rows.append(f'<text class="fade" {d} x="{ix}" y="{y}"><tspan class="t">rushabh</tspan><tspan class="o">@</tspan><tspan class="t">sec</tspan></text>')
        elif item[0] == "rule":
            rows.append(f'<text class="fade o" {d} x="{ix}" y="{y}">{item[1]}</text>')
        else:
            _, k, v = item
            key = f"{k}:" if k else ""
            rows.append(f'<text class="fade" {d} x="{ix}" y="{y}"><tspan class="k">{escape(key.ljust(9))}</tspan><tspan class="o">{escape(v)}</tspan></text>')
        y += lh
    palette = [RED, "#ffbd2e", GREEN, BLUE, "#d2a8ff", ACCENT, TEXT, MUTED]
    blocks = "".join(f'<rect class="fade" style="animation-delay:{2.2 + i * 0.05:.2f}s" x="{ix + i * 34}" y="{y - 6}" width="30" height="18" rx="3" fill="{c}"/>' for i, c in enumerate(palette))
    H = y + 36
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Profile: offensive security researcher, web, Android and iOS">
<style>
  text {{ font-family: {FONT}; font-size: {size}px; white-space: pre; }}
  .art {{ fill: {ACCENT}; opacity: 0; animation: in .4s ease-out forwards, glow 4s ease-in-out 2s infinite; }}
  .fade {{ opacity: 0; animation: in .45s ease-out forwards; }}
  .t {{ fill: {ACCENT}; font-weight: 700; }} .k {{ fill: {BLUE}; font-weight: 700; }} .o {{ fill: {TEXT}; }}
  @keyframes in {{ from {{ opacity: 0; transform: translateX(-6px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes glow {{ 0%,100% {{ fill-opacity: 1; }} 50% {{ fill-opacity: .55; }} }}
</style>
<rect width="{W}" height="{H}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
{"".join(rows)}
{blocks}
</svg>'''
    (OUT / "neofetch.svg").write_text(svg, encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------- kill chain
STAGES = ["RECON", "ENUMERATE", "EXPLOIT", "ESCALATE", "REPORT"]
ICONS = ["&#x1F50D;", "&#x1F9ED;", "&#x1F4A5;", "&#x1F513;", "&#x1F4DD;"]


def killchain():
    W, H = 1000, 205
    n = len(STAGES)
    xs = [110 + i * (W - 220) / (n - 1) for i in range(n)]
    cy = 82
    cycle = 7.5
    nodes = []
    css = []
    for i, (x, label, icon) in enumerate(zip(xs, STAGES, ICONS)):
        hit = (i / (n - 1)) * 80  # percent of the cycle when the packet reaches this node
        css.append(f".n{i}{{animation:n{i} {cycle}s linear infinite}}@keyframes n{i}{{0%,{max(0, hit - 0.1):.1f}%{{stroke-opacity:.35;fill:#0f1720}}{hit:.1f}%,92%{{stroke-opacity:1;fill:#062a2a}}100%{{stroke-opacity:.35;fill:#0f1720}}}}")
        nodes.append(f'<circle class="node n{i}" cx="{x:.0f}" cy="{cy}" r="34"/>'
                     f'<text class="ico" x="{x:.0f}" y="{cy + 9}" text-anchor="middle">{icon}</text>'
                     f'<text class="lbl" x="{x:.0f}" y="{cy + 66}" text-anchor="middle">0x0{i} {label}</text>')
    path = f"M{xs[0]:.0f} {cy}H{xs[-1]:.0f}"
    loop = f'M{xs[-1]:.0f} {cy + 34}C{xs[-1]:.0f} {cy + 96},{xs[0]:.0f} {cy + 96},{xs[0]:.0f} {cy + 34}'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Methodology: recon, enumerate, exploit, escalate, report">
<style>
  text {{ font-family: {FONT}; }}
  .wire {{ stroke: {ACCENT}; stroke-opacity: .25; stroke-width: 2; fill: none; }}
  .flow {{ stroke: {ACCENT}; stroke-width: 2; fill: none; stroke-dasharray: 6 14; animation: dash 1.2s linear infinite; }}
  @keyframes dash {{ to {{ stroke-dashoffset: -20; }} }}
  .ret {{ stroke: {ACCENT}; stroke-opacity: .2; stroke-width: 1.5; fill: none; stroke-dasharray: 3 7; }}
  .node {{ stroke: {ACCENT}; stroke-width: 2; }}
  .ico {{ font-size: 24px; }}
  .lbl {{ fill: {TEXT}; font-size: 13px; letter-spacing: 1px; }}
  .pkt {{ fill: {ACCENT}; offset-path: path("{path}"); animation: move {cycle}s linear infinite; }}
  @keyframes move {{ 0% {{ offset-distance: 0%; opacity: 1; }} 80% {{ offset-distance: 100%; opacity: 1; }} 81%,100% {{ offset-distance: 100%; opacity: 0; }} }}
  .note {{ fill: {MUTED}; font-size: 11px; letter-spacing: 1px; }}
  {"".join(css)}
</style>
<rect width="{W}" height="{H}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
<path class="wire" d="{path}"/>
<path class="flow" d="{path}"/>
<path class="ret" d="{loop}"/>
<text class="note" x="{W / 2}" y="{cy + 104}" text-anchor="middle">responsible disclosure  -&gt;  back to recon</text>
{"".join(nodes)}
<circle class="pkt" r="6"/>
</svg>'''
    (OUT / "killchain.svg").write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    hero()
    terminal()
    neofetch()
    killchain()
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
