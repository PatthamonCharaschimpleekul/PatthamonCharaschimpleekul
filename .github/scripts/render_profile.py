#!/usr/bin/env python3
"""Redraw the README's animated images from profile.yml and keep README text in sync.

Outputs: assets/banner.svg, assets/typing-icons.svg, assets/marquee.svg, assets/ip-banner.svg
and the alt texts / IP summary line in README.md.

Env vars (all optional):
  GITHUB_TOKEN, GH_USER  needed only for `typing: source: github`
  PROFILE                path to the data file (default: profile.yml)
  CARD_TZ                time zone for "today" (default: Asia/Bangkok)
"""
import os
import re
import sys
from datetime import date, datetime
from html import escape
from zoneinfo import ZoneInfo

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.getcwd()
ASSETS = os.path.join(ROOT, "assets")
FONT = "'Segoe UI', Ubuntu, sans-serif"

# ── helpers ──────────────────────────────────────────────────────────────────

NUM_WORDS = "zero one two three four five six seven eight nine ten".split()


def num_word(n):
    return NUM_WORDS[n] if 0 <= n < len(NUM_WORDS) else str(n)


def ordinal(n):
    suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


def fmt_date(d):
    if isinstance(d, str):
        d = date.fromisoformat(d)
    return f"{d.day} {d.strftime('%b')} {d.year}"


def e(s):
    return escape(str(s), quote=False).replace('"', "&quot;")


# Rough Segoe UI advance widths (in em) — good enough to size typewriter masks.
NARROW = set("iljI.,:;'|!·()[] ")
WIDE = set("mwMW@")


def text_width(s, size):
    w = 0.0
    for ch in s:
        o = ord(ch)
        if 0x1F1E6 <= o <= 0x1F1FF:          # regional indicator (flags come in pairs)
            w += 0.62
        elif o >= 0x2190 and not 0x0E00 <= o <= 0x0E7F:   # emoji & symbols
            w += 1.25 if o >= 0x1F000 or o in (0x2728,) else 0.7
        elif o in (0xFE0F, 0x200D):
            continue
        elif ch == " ":
            w += 0.27
        elif ch in NARROW:
            w += 0.28
        elif ch in WIDE:
            w += 0.85
        elif ch.isupper():
            w += 0.64
        elif ch.isdigit():
            w += 0.55
        else:
            w += 0.5
    return w * size * 1.12   # calibrated against the hand-made banner


def write(name, svg):
    path = os.path.join(ASSETS, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote assets/{name}")


# ── derived values ───────────────────────────────────────────────────────────

KINDS = {
    "petty_patent": ("petty patent", "petty patents", "granted"),
    "patent": ("patent", "patents", "granted"),
    "copyright": ("copyright", "copyrights", "registered"),
    "trademark": ("trademark", "trademarks", "registered"),
}


def is_granted(item):
    return str(item.get("status", "pending")).lower() in ("granted", "registered")


def ip_summary(ip, sep):
    """'2 petty patents pending · 1 copyright registered'"""
    groups = {}
    for it in ip:
        k = it.get("kind", "patent")
        key = (k, is_granted(it))
        groups[key] = groups.get(key, 0) + 1
    parts = []
    for (k, granted), n in sorted(groups.items(), key=lambda x: (x[0][1], list(KINDS).index(x[0][0]) if x[0][0] in KINDS else 99)):
        one, many, verb = KINDS.get(k, (k, k + "s", "granted"))
        parts.append(f"{n} {one if n == 1 else many} {verb if granted else 'pending'}")
    return sep.join(parts)


def ip_short(ip):
    """'two patents pending' — patents only, pending first."""
    pats = [i for i in ip if "patent" in i.get("kind", "")]
    pending = sum(1 for i in pats if not is_granted(i))
    granted = len(pats) - pending
    if pending:
        return f"{num_word(pending)} patent{'s' if pending != 1 else ''} pending"
    if granted:
        return f"{num_word(granted)} patent{'s' if granted != 1 else ''} granted"
    return ""


def year_of_study(start, today):
    y, m = (int(x) for x in str(start).split("-")[:2])
    return max(1, (today.year - y) + (1 if today.month >= m else 0))


# ── banner ───────────────────────────────────────────────────────────────────

def render_banner(name, taglines):
    n = len(taglines)
    phase = 4  # seconds per tagline
    dur = phase * n
    texts, cx, ckt = [], [], []
    for i, t in enumerate(taglines):
        w = round(text_width(t, 16)) + 8
        texts.append(f'    <text x="62" y="193" mask="url(#m{i})">{e(t)}</text>')
        a, p = i / n, 1 / n
        cx += [62, 62 + w, 62 + w, 62]
        ckt += [a, a + .3 * p, a + .9 * p, a + p - 0.001]
    masks = []
    for i, t in enumerate(taglines):
        w = round(text_width(t, 16)) + 8
        a, p = i / n, 1 / n
        kt = [0, .3 * p, .9 * p, p, 1]
        masks.append(
            f'    <mask id="m{i}"><rect x="62" y="174" width="0" height="26" fill="#fff">'
            f'<animate attributeName="width" values="0;{w};{w};0;0" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" dur="{dur}s" begin="{i * phase}s" '
            f'repeatCount="indefinite"/></rect></mask>'
        )
    ckt[-1] = 1.0
    caret_vals = ";".join(str(round(v)) for v in cx)
    caret_kt = ";".join(f"{k:.4f}" for k in ckt)
    hair_end = 62 + min(390, round(text_width(name, 34)))
    aria = f"Hi, I'm {name} — " + "; ".join(taglines)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="820" height="240" viewBox="0 0 820 240" role="img" aria-label="{e(aria)}">
  <!-- generated from profile.yml by .github/scripts/render_profile.py — edit the YAML, not this file -->
  <style>
    .t1{{font:700 34px 'Segoe UI',sans-serif;fill:#3D4A5C}}
    .tg{{font:400 16px 'Segoe UI',sans-serif;fill:#5B6B7F}}
    .txt{{animation:fadein 1.2s ease both}}
    .b1{{animation:drift1 9s ease-in-out infinite}}
    .b2{{animation:drift2 11s ease-in-out infinite}}
    .b3{{animation:drift1 13s ease-in-out infinite reverse}}
    @keyframes drift1{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(24px,-10px)}}}}
    @keyframes drift2{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(-18px,12px)}}}}
    @keyframes fadein{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
  </style>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FDF6FA"/>
      <stop offset=".55" stop-color="#F3FAF6"/>
      <stop offset="1" stop-color="#F1F6FD"/>
    </linearGradient>
    <filter id="soft" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="16"/></filter>
    <linearGradient id="hair" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#B5EAD7"/>
      <stop offset=".33" stop-color="#A7D8F0"/>
      <stop offset=".66" stop-color="#D8C6EC"/>
      <stop offset="1" stop-color="#F9C9D3"/>
    </linearGradient>
    <!-- typewriter masks: wipe reveal then wipe away, one phase per tagline -->
{chr(10).join(masks)}
  </defs>
  <rect width="820" height="240" rx="18" fill="url(#bg)"/>
  <g filter="url(#soft)">
    <path class="b1" d="M-40,58 C140,100 340,10 520,52 S 760,90 860,40 L860,-30 L-40,-30 Z" fill="#B5EAD7" opacity=".55"/>
    <path class="b2" d="M-40,80 C170,20 380,110 570,48 S 780,20 860,72 L860,-20 L-40,-20 Z" fill="#A7D8F0" opacity=".45"/>
    <path class="b3" d="M-40,96 C220,66 400,130 620,78 S 800,54 860,92 L860,30 L-40,30 Z" fill="#F9C9D3" opacity=".4"/>
  </g>
  <text class="t1 txt" x="60" y="148">{e(name)} 👋</text>
  <line x1="62" y1="160" x2="{hair_end}" y2="160" stroke="url(#hair)" stroke-width="3" stroke-linecap="round"/>
  <g class="tg">
{chr(10).join(texts)}
  </g>
  <rect x="62" y="177" width="2" height="20" fill="#E58AA8">
    <animate attributeName="x" values="{caret_vals}" keyTimes="{caret_kt}" dur="{dur}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0" dur="0.7s" repeatCount="indefinite" calcMode="discrete"/>
  </rect>
</svg>
"""


# ── keycaps (typing icons + marquee) ─────────────────────────────────────────

# name: (label, top colour, shadow colour, text colour)
KEYS = {
    "python": ("Py", "#A7D8F0", "#7FB3D3", "#2F5D7C"),
    "c": ("C", "#C7CCDA", "#9AA1B0", "#454B57"),
    "c++": ("C++", "#D8C6EC", "#B49DD3", "#5A4478"),
    "c#": ("C#", "#D9C9F2", "#B6A2DB", "#4F3A7A"),
    "javascript": ("JS", "#FDDCAD", "#E0B98F", "#7A5A1F"),
    "typescript": ("TS", "#B8CEF7", "#8FB1E0", "#2B5EA7"),
    "html5": ("</>", "#FCC9A7", "#E0A87F", "#8F4E1F"),
    "html": ("</>", "#FCC9A7", "#E0A87F", "#8F4E1F"),
    "css": ("css", "#BFD7F5", "#97B6DF", "#2D5B91"),
    "jupyter": ("Jp", "#E4DEF0", "#C2B8CE", "#75687F"),
    "jupyter notebook": ("Jp", "#E4DEF0", "#C2B8CE", "#75687F"),
    "sql": ("SQL", "#C4E0D5", "#8FC3AC", "#2E6E57"),
    "react": ("Re", "#FFC9D3", "#E89BB0", "#B25C77"),
    "fastapi": ("Fa", "#F7A8B8", "#D97B92", "#8F2F47"),
    "streamlit": ("St", "#FDC9C9", "#E0A0A0", "#A13B3B"),
    "pandas": ("Pd", "#F2B8D0", "#D089A8", "#8F2F63"),
    "scikit-learn": ("Sk", "#F8C471", "#DFA14D", "#8A4B08"),
    "tauri": ("Ta", "#FFC96B", "#DFAE4F", "#6E4A08"),
    "java": ("Jv", "#F9C7B5", "#DFA08A", "#8A3D22"),
    "go": ("Go", "#B7E6EE", "#8CC7D2", "#1E6A78"),
    "rust": ("Rs", "#E9CFC0", "#CBA996", "#6E3B22"),
    "matlab": ("M", "#F7D1B5", "#DDAD8C", "#7F4417"),
}
FALLBACK = [
    ("#C4E0D5", "#8FC3AC", "#2E6E57"), ("#FFC9D3", "#E89BB0", "#B25C77"),
    ("#B8CEF7", "#8FB1E0", "#2B5EA7"), ("#FDDCAD", "#E0B98F", "#7A5A1F"),
]
DISPLAY = {"jupyter notebook": "Jupyter", "html": "HTML5"}


def key_for(item, i):
    if isinstance(item, dict):
        name, label = item["name"], item.get("label")
    else:
        name, label = str(item), None
    k = KEYS.get(name.lower())
    if k:
        lab, top, sh, tx = k
    else:
        top, sh, tx = FALLBACK[i % len(FALLBACK)]
        lab = name[:2].title()
    return DISPLAY.get(name.lower(), name), label or lab, top, sh, tx


def render_typing(items):
    n = len(items)
    total = n * 80 + (n - 1) * 64
    x0 = (820 - total) // 2
    frames, caps = [], []
    for i, it in enumerate(items):
        name, lab, top, sh, tx = key_for(it, i)
        a, b = 2 + 8 * i, 6 + 8 * i
        c, d = 72 + 2 * i, 76 + 2 * i
        frames.append(
            f"    @keyframes a{i}{{0%,{a}%{{opacity:0;transform:translateY(18px) scale(.5)}}"
            f"{b}%,{c}%{{opacity:1;transform:none}}{d}%,100%{{opacity:0;transform:translateY(-10px) scale(.9)}}}}"
        )
        x = x0 + 144 * i
        size = 26 if len(lab) <= 3 else 20
        caps.append(f"""  <g class="cap" style="animation-name:a{i}">
    <rect x="{x}" y="90" width="80" height="76" rx="16" fill="{sh}"/>
    <rect x="{x}" y="80" width="80" height="76" rx="16" fill="{top}"/>
    <text class="lbl" x="{x + 40}" y="129" fill="{tx}" style="font-size:{size}px">{e(lab)}</text>
  </g>""")
    names = [key_for(it, i)[0] for i, it in enumerate(items)]
    shift = 144 * (n - 1)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="820" height="190" viewBox="0 0 820 190" role="img" aria-label="My toolkit typing in: {e(', '.join(names))}">
  <!-- generated from profile.yml by .github/scripts/render_profile.py — edit the YAML, not this file -->
  <style>
    .head{{font:600 15px 'Segoe UI',sans-serif;fill:#3D4A5C;letter-spacing:.14em}}
    .sub{{font:400 14px 'Segoe UI',sans-serif;fill:#5B6B7F}}
    .lbl{{font:700 26px 'Segoe UI',Consolas,monospace;text-anchor:middle}}
    .cap{{transform-box:fill-box;transform-origin:50% 60%;animation:8s ease infinite both}}
    .caret{{fill:#E58AA8;animation:caretMove 8s steps({max(1, n - 1)},end) infinite, blink 1s steps(2,start) infinite}}
{chr(10).join(frames)}
    @keyframes caretMove{{0%{{transform:translateX(0)}}40%{{transform:translateX({shift}px)}}100%{{transform:translateX({shift}px)}}}}
    @keyframes blink{{50%{{opacity:0}}}}
  </style>
  <rect width="820" height="190" rx="18" fill="#FBF9FC"/>
  <text class="head" x="410" y="34" text-anchor="middle">M Y   T O O L K I T ,   T Y P I N G</text>
{chr(10).join(caps)}
  <rect class="caret" x="{x0 + 80}" y="82" width="6" height="72" rx="3"/>
  <text class="sub" x="410" y="178" text-anchor="middle">{e(' · '.join(names))}</text>
</svg>
""", names


def render_marquee(items):
    n = len(items)
    span = n * 100
    tiles, names = [], []
    for i, it in enumerate(items):
        name, lab, top, sh, tx = key_for(it, i)
        if lab == "JS":
            lab = "Js"
        if lab == "TS":
            lab = "Ts"
        names.append(name)
        x = i * 100
        tiles.append(
            f'      <g><rect x="{x}" y="30" width="84" height="64" rx="14" fill="{sh}"/>'
            f'<rect x="{x}" y="24" width="84" height="64" rx="14" fill="{top}"/>'
            f'<text class="ab" x="{x + 42}" y="63" fill="{tx}">{e(lab)}</text></g>'
        )
    dur = max(12, round(32 * n / 12))
    short = {"javascript": "JS", "typescript": "TS", "scikit-learn": "SKLEARN", "jupyter": "JUPYTER"}
    head = " · ".join(short.get(nm.lower(), nm.upper()) for nm in names)
    spacing = 3
    while spacing > 0 and text_width(head, 11) + spacing * len(head) > 760:
        spacing -= 1
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="820" height="130" viewBox="0 0 820 130" role="img" aria-label="Scrolling parade of my tools: {e(', '.join(names))}">
  <!-- generated from profile.yml by .github/scripts/render_profile.py — edit the YAML, not this file -->
  <style>
    .ab{{font:700 22px 'Segoe UI',Consolas,monospace;text-anchor:middle}}
    .slide{{animation:scroll {dur}s linear infinite}}
    @keyframes scroll{{to{{transform:translateX(-{span}px)}}}}
  </style>
  <defs>
    <linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FBF9FC"/><stop offset="1" stop-color="#FBF9FC" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="fadeR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FBF9FC" stop-opacity="0"/><stop offset="1" stop-color="#FBF9FC"/>
    </linearGradient>
    <g id="set">
{chr(10).join(tiles)}
    </g>
  </defs>
  <rect width="820" height="130" rx="18" fill="#FBF9FC"/>
  <text x="410" y="15" font-size="11" font-family="'Segoe UI',sans-serif" fill="#9AA1B0" text-anchor="middle" letter-spacing="{spacing}"{' textLength="760" lengthAdjust="spacingAndGlyphs"' if text_width(head, 11) + spacing * len(head) > 760 else ''}>{e(head)}</text>
  <g class="slide">
    <use href="#set" x="20" y="0"/>
    <use href="#set" x="{20 + span}" y="0"/>
  </g>
  <rect x="0" y="0" width="70" height="130" fill="url(#fadeL)"/>
  <rect x="750" y="0" width="70" height="130" fill="url(#fadeR)"/>
</svg>
""", names


# ── IP banner ────────────────────────────────────────────────────────────────

def render_ip(ip, today):
    per_row = min(3, max(1, len(ip)))
    rows = (len(ip) + per_row - 1) // per_row
    cw = (764 - 16 * (per_row - 1)) // per_row
    ch = 122
    H = 52 + rows * ch + (rows - 1) * 16 + 22
    head = "👑 Intellectual Property — " + ip_summary(ip, " · ")
    cards = []
    for i, it in enumerate(ip):
        x0 = 28 + (i % per_row) * (cw + 16)
        y0 = 52 + (i // per_row) * (ch + 16)
        tx = x0 + 18
        granted = is_granted(it)
        lines = []
        if it.get("desc"):
            lines.append(("11", "400", "#5B6B7F", it["desc"]))
        if it.get("filed") and not (granted and it.get("kind") == "copyright"):
            lines.append(("11", "400", "#5B6B7F", f"filed {fmt_date(it['filed'])}"))
        if granted and it.get("granted"):
            verb = KINDS.get(it.get("kind"), ("", "", "granted"))[2]
            lines.append(("11", "400", "#5B6B7F", f"{verb} {fmt_date(it['granted'])}"))
        if it.get("number"):
            lines.append(("11", "400", "#5B6B7F", f"Reg. No. {it['number']}"))
        if it.get("request_no"):
            lines.append(("10", "400", "#858585", f"request no. {it['request_no']}"))
        out = [f'    <text x="{tx}" y="{y0 + 28}" font-family="{FONT}" font-size="13" font-weight="700" fill="#3D4A5C">{e(it.get("title", ""))}</text>']
        y = y0 + 46
        for fs, fw, col, t in lines[:4]:
            out.append(f'    <text x="{tx}" y="{y}" font-family="{FONT}" font-size="{fs}" font-weight="{fw}" fill="{col}">{e(t)}</text>')
            y += 16
        y += 2
        if granted:
            out.append(f'    <text x="{tx}" y="{y}" font-family="{FONT}" font-size="11" font-weight="700" fill="#2E7D5B">✓ {e(it.get("status_label", "granted"))}</text>')
            cid = f"card{i}"
            body = f"""  <g>
    <clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="10"/></clipPath>
    <rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="10" fill="#FFFEF9" stroke="#E9B44C" stroke-width="2"/>
{chr(10).join(out)}
    <g transform="translate({x0 + cw - 36},{y0 + 80})">
      <circle r="16" fill="#DF4583"><animate attributeName="r" values="16;17;16" dur="2.6s" repeatCount="indefinite"/></circle>
      <path d="M-6 0 l4 5 l9 -10" stroke="#FFF" stroke-width="2.6" fill="none" stroke-linecap="round"/>
      <path d="M-8 18 l-4 12 l8 -5 l6 5 l-2 -14 z" fill="#C2356F"/>
    </g>
    <g clip-path="url(#{cid})">
      <linearGradient id="shine{i}" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>
        <stop offset="0.5" stop-color="#FFE9A8" stop-opacity="0.6"/>
        <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
      </linearGradient>
      <rect x="{x0 - 140}" y="{y0 - 6}" width="80" height="{ch + 12}" fill="url(#shine{i})" transform="skewX(-18)">
        <animate attributeName="x" values="{x0 - 140};{x0 + cw + 80};{x0 + cw + 80}" keyTimes="0;0.35;1" dur="6s" begin="{i * 0.7:.1f}s" repeatCount="indefinite"/>
      </rect>
    </g>
  </g>"""
        else:
            label = it.get("status_label", "pending review")
            days = ""
            if it.get("filed"):
                f = it["filed"] if isinstance(it["filed"], date) else date.fromisoformat(str(it["filed"]))
                days = f" · day {(today - f).days}"
            out.append(f'    <text x="{tx}" y="{y}" font-family="{FONT}" font-size="11" font-weight="600" fill="#DF4583">⏳ {e(label)}{days}</text>')
            flip = i % 2 == 1
            vals = ("M-2 10 h4 l-2 -2 z;M-6 10 h12 l-6 -7 z;M-2 10 h4 l-2 -2 z" if flip
                    else "M-6 10 h12 l-6 -7 z;M-2 10 h4 l-2 -2 z;M-6 10 h12 l-6 -7 z")
            body = f"""  <g>
    <rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="10" fill="#FFFFFF" stroke="#DF4583" stroke-width="1.6" stroke-dasharray="6 4"/>
{chr(10).join(out)}
    <g transform="translate({x0 + cw - 48},{y0 + 44})" stroke="#E58AA8" stroke-width="2" fill="none">
      <path d="M-10 -14 h20 l-10 12 z"/><path d="M-10 14 h20 l-10 -12 z"/><line x1="-10" y1="-14" x2="10" y2="-14"/><line x1="-10" y1="14" x2="10" y2="14"/>
      <path d="M-6 10 h12 l-6 -7 z" fill="#F285B0" stroke="none"><animate attributeName="d" values="{vals}" dur="3s" repeatCount="indefinite"/></path>
    </g>
  </g>"""
        cards.append(body)
    aria = "Intellectual property: " + "; ".join(ip_alt(it) for it in ip)
    return f"""<svg width="820" height="{H}" viewBox="0 0 820 {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{e(aria)}">
  <!-- generated from profile.yml by .github/scripts/render_profile.py — edit the YAML, not this file -->
  <rect x="1" y="1" width="818" height="{H - 2}" rx="14" fill="#F4FAFE" stroke="#B8DCEC" stroke-width="2"/>
  <text x="28" y="34" font-family="{FONT}" font-size="16" font-weight="700" fill="#2F3E4E">{e(head)}</text>
{chr(10).join(cards)}
</svg>
"""


def ip_alt(it):
    name = it.get("alt") or it.get("title", "")
    if is_granted(it):
        s = f"{name} registered" if it.get("kind") in ("copyright", "trademark") else f"{name} granted"
        if it.get("granted"):
            s += f" {fmt_date(it['granted'])}"
        if it.get("number"):
            s += f", No. {it['number']}"
        return s + " — granted"
    s = name
    if it.get("filed"):
        s += f" filed {fmt_date(it['filed'])}"
    return s + " (pending)"


# ── GitHub languages ─────────────────────────────────────────────────────────

def github_languages(count, exclude):
    user, token = os.environ.get("GH_USER"), os.environ.get("GITHUB_TOKEN")
    if not user or not token:
        raise RuntimeError("GH_USER / GITHUB_TOKEN not set")
    from streak_card import gql
    q = """query($u:String!,$c:String){user(login:$u){repositories(first:100,after:$c,
      ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
      nodes{languages(first:20,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}
      pageInfo{hasNextPage endCursor}}}}"""
    sizes, cursor = {}, None
    while True:
        r = gql(q, {"u": user, "c": cursor}, token)["user"]["repositories"]
        for repo in r["nodes"]:
            for ed in repo["languages"]["edges"]:
                sizes[ed["node"]["name"]] = sizes.get(ed["node"]["name"], 0) + ed["size"]
        if not r["pageInfo"]["hasNextPage"]:
            break
        cursor = r["pageInfo"]["endCursor"]
    ex = {x.lower() for x in exclude}
    ranked = [k for k, _ in sorted(sizes.items(), key=lambda kv: -kv[1]) if k.lower() not in ex]
    if not ranked:
        raise RuntimeError("no languages found")
    return ranked[:count]


# ── README sync ──────────────────────────────────────────────────────────────

def set_alt(readme, src, alt):
    pat = re.compile(r'(<img src="' + re.escape(src) + r'"[^>]*?alt=")[^"]*(")')
    return pat.sub(lambda m: m.group(1) + e(alt) + m.group(2), readme)


def sync_readme(alts, ip_line):
    path = os.path.join(ROOT, "README.md")
    with open(path, encoding="utf-8") as f:
        old = f.read()
    new = old
    for src, alt in alts.items():
        new = set_alt(new, src, alt)
    new = re.sub(r"(<!--ip-summary-->).*?(<!--/ip-summary-->)", lambda m: m.group(1) + ip_line + m.group(2), new, flags=re.S)
    if new != old:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
        print("updated README.md")


# ── main ─────────────────────────────────────────────────────────────────────

def main():
    with open(os.environ.get("PROFILE", "profile.yml"), encoding="utf-8") as f:
        p = yaml.safe_load(f)
    today = datetime.now(ZoneInfo(os.environ.get("CARD_TZ", "Asia/Bangkok"))).date()
    ip = p.get("ip") or []
    year = year_of_study(p.get("study_start", "2024-09"), today)
    ctx = {"year": year, "year_ord": ordinal(year), "ip_short": ip_short(ip)}
    taglines = []
    for t in p["banner"]["taglines"]:
        if not ctx["ip_short"]:  # drop "· {ip_short}" cleanly when there is nothing to count
            t = re.sub(r"\s*·\s*\{ip_short\}|\{ip_short\}\s*·\s*", "", t)
        taglines.append(t.format(**ctx))

    write("banner.svg", render_banner(p["name"], taglines))

    t = p.get("typing", {})
    items = t.get("items", [])
    if t.get("source") == "github":
        try:
            items = github_languages(int(t.get("count", 5)), t.get("exclude", []))
            print("typing languages from GitHub:", ", ".join(items))
        except Exception as ex:
            print(f"::warning::GitHub languages unavailable, using typing.items: {ex}")
    typing_svg, typing_names = render_typing(items)
    write("typing-icons.svg", typing_svg)

    marquee_svg, marquee_names = render_marquee(p.get("marquee", []))
    write("marquee.svg", marquee_svg)

    if ip:
        write("ip-banner.svg", render_ip(ip, today))

    first = p["name"].split()[0]
    sync_readme(
        {
            "assets/banner.svg": f"Hi, I'm {first} — " + taglines[0],
            "assets/typing-icons.svg": "Typing toolkit: " + ", ".join(typing_names),
            "assets/marquee.svg": "Scrolling parade of tools: " + ", ".join(marquee_names),
            "assets/ip-banner.svg": f"{num_word(len(ip)).capitalize()} IP milestones: " + "; ".join(ip_alt(i) for i in ip),
        },
        ip_summary(ip, " & "),
    )


if __name__ == "__main__":
    main()
