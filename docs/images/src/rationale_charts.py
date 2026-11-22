"""Generate the static SVG charts used in docs/background/rationale.md.

Every number below is copied from a cited source; keep the source string next to the data.
Regenerate after editing:  python3 docs/images/src/rationale_charts.py
Output: docs/images/rationale-*.svg  (light and dark mode via prefers-color-scheme)
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent

# Reference palette (dataviz skill, validated): light / dark steps.
STYLE = """<style>
text{font-family:system-ui,-apple-system,"Segoe UI",sans-serif}
.bg{fill:#fcfcfb}.t1{fill:#0b0b0b}.t2{fill:#52514e}.mu{fill:#898781}
.grid{stroke:#e1e0d9;stroke-width:1}.base{stroke:#c3c2b7;stroke-width:1}
.cur{fill:#2a78d6}.prev{fill:#898781}.alt{fill:#eb6834}.conn{stroke:#c3c2b7;stroke-width:2}
.ring{stroke:#fcfcfb;stroke-width:2}.in{fill:#ffffff}
@media (prefers-color-scheme: dark){
.bg{fill:#1a1a19}.t1{fill:#f0efec}.t2{fill:#c3c2b7}
.grid{stroke:#2c2c2a}.base{stroke:#383835}
.cur{fill:#3987e5}.alt{fill:#d95926}.conn{stroke:#52514e}.ring{stroke:#1a1a19}}
</style>"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, cls="t2", size=13, anchor="start", weight=400):
    lines = s.split("\n")
    if len(lines) == 1:
        return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'
    spans = "".join(
        f'<tspan x="{x}" dy="{0 if i == 0 else size + 3}">{esc(l)}</tspan>' for i, l in enumerate(lines)
    )
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{spans}</text>'


def col(x, w, top, base, cls):
    r = min(4, base - top)
    return (f'<path class="{cls}" d="M{x} {base} V{top + r} Q{x} {top} {x + r} {top} '
            f'H{x + w - r} Q{x + w} {top} {x + w} {top + r} V{base} Z"/>')


def hbar(x0, x1, y, h, cls):
    r = min(4, x1 - x0)
    return (f'<path class="{cls}" d="M{x0} {y} H{x1 - r} Q{x1} {y} {x1} {y + r} '
            f'V{y + h - r} Q{x1} {y + h} {x1 - r} {y + h} H{x0} Z"/>')


def frame(w, h, title, subtitle, source, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(label)}">{STYLE}'
            f'<rect class="bg" width="{w}" height="{h}" rx="8"/>'
            + text(24, 32, title, "t1", 17, weight=600)
            + text(24, 54, subtitle, "t2", 13)
            + body
            + text(24, h - 16, source, "mu", 11)
            + "</svg>")


def legend(x, y, items):
    out, cx = [], x
    for cls, name in items:
        out.append(f'<rect class="{cls}" x="{cx}" y="{y - 9}" width="10" height="10" rx="2"/>')
        out.append(text(cx + 16, y, name, "t2", 12))
        cx += 26 + 7 * len(name)
    return "".join(out)


# 1. Spending growth -------------------------------------------------------------
def spend():
    data = [("2024", 8.5), ("2025", 33.0), ("2026", 176.8)]
    w, h, x0, x1, top, base, vmax = 480, 330, 64, 456, 84, 270, 200
    sy = lambda v: base - (base - top) * v / vmax
    b = []
    for t in (0, 50, 100, 150, 200):
        y = sy(t)
        b.append(f'<line class="{"base" if t == 0 else "grid"}" x1="{x0}" x2="{x1}" y1="{y}" y2="{y}"/>')
        b.append(text(x0 - 10, y + 4, f"${t}B", "mu", 11, "end"))
    step = (x1 - x0) / len(data)
    for i, (lab, v) in enumerate(data):
        cx = x0 + step * (i + 0.5)
        b.append(col(cx - 12, 24, sy(v), base, "cur"))
        b.append(text(cx, sy(v) - 8, f"${v:g}B", "t1", 13, "middle", 600))
        b.append(text(cx, base + 20, lab, "t2", 12, "middle"))
    return frame(w, h, "Enterprise spending on using AI", "US$ billions; 2026 is the annualized rate as of September",
                 "Source: Menlo Ventures, 2026: The State of Enterprise AI [19]", "".join(b),
                 "Enterprise spending on using AI rose from $8.5 billion in 2024 to $33 billion in 2025 "
                 "and an annualized $176.8 billion as of September 2026.")


# 2. Agents moving into production ------------------------------------------------
def agents():
    panels = [
        ("All industries (KPMG, Q3 2026)", [
            ("Building, testing\nor deploying agents", 53, 62),
            ("Developing or deploying\nmulti-agent systems", 6, 25)]),
        ("Banking (KPMG, 100 leaders, Q3 2026)", [
            ("Agents in\ndeployment", 39, 49),
            ("Agents still\nin pilot", 51, 26)]),
    ]
    w, h, top, base = 760, 356, 104, 284
    sy = lambda v: base - (base - top) * v / 100
    b = [legend(24, 82, [("prev", "Earlier"), ("cur", "Q3 2026")])]
    pw, gx = 340, 52
    for p, (ptitle, rows) in enumerate(panels):
        px0 = gx + p * (pw + 30)
        px1 = px0 + pw - 20
        b.append(text(px0, top - 4, ptitle, "t1", 12, weight=600))
        for t in (0, 25, 50, 75, 100):
            y = sy(t)
            if t:
                b.append(f'<line class="grid" x1="{px0}" x2="{px1}" y1="{y}" y2="{y}"/>')
            if p == 0:
                b.append(text(px0 - 8, y + 4, f"{t}%", "mu", 11, "end"))
        b.append(f'<line class="base" x1="{px0}" x2="{px1}" y1="{base}" y2="{base}"/>')
        step = (px1 - px0) / len(rows)
        for i, (lab, prev, cur) in enumerate(rows):
            cx = px0 + step * (i + 0.5)
            b.append(col(cx - 25, 24, sy(prev), base, "prev"))
            b.append(col(cx + 1, 24, sy(cur), base, "cur"))
            b.append(text(cx - 13, sy(prev) - 7, f"{prev}%", "t2", 12, "middle"))
            b.append(text(cx + 13, sy(cur) - 7, f"{cur}%", "t1", 12, "middle", 600))
            b.append(text(cx, base + 18, lab, "t2", 12, "middle"))
    return frame(w, h, "AI agents are moving into production",
                 "Share of organizations surveyed. The two panels are separate samples and are not comparable.",
                 "Sources: KPMG AI Quarterly Pulse Survey Q3 2026 [3] (multi-agent \"earlier\" = previous two quarters); KPMG Banking Q3 2026 [16]",
                 "".join(b),
                 "All industries: building, testing or deploying agents rose from 53% to 62%; multi-agent systems from 6% to 25%. "
                 "Banking: agents in deployment rose from 39% to 49%; agents in pilot fell from 51% to 26%.")


# 3/4. Horizontal bar charts ------------------------------------------------------
def hbars(title, subtitle, source, rows, label, labw=250):
    w = 720
    top, rowh, barh = 84, 38, 20
    h = top + rowh * len(rows) + 52
    x0, x1 = 24 + labw, w - 70
    sx = lambda v: x0 + (x1 - x0) * v / 100
    b = []
    for t in (25, 50, 75, 100):
        b.append(f'<line class="grid" x1="{sx(t)}" x2="{sx(t)}" y1="{top - 6}" y2="{top + rowh * len(rows) - 10}"/>')
        b.append(text(sx(t), top + rowh * len(rows) + 6, f"{t}%", "mu", 11, "middle"))
    b.append(f'<line class="base" x1="{x0}" x2="{x0}" y1="{top - 6}" y2="{top + rowh * len(rows) - 10}"/>')
    for i, (lab, v) in enumerate(rows):
        y = top + i * rowh
        b.append(text(x0 - 12, y + 15, lab, "t2", 13, "end"))
        b.append(hbar(x0, sx(v), y, barh, "cur"))
        b.append(text(sx(v) + 8, y + 15, f"{v}%", "t1", 13, weight=600))
    return frame(w, h, title, subtitle, source, "".join(b), label)


def controls():
    rows = [("Cost reviews in AI project approval", 74),
            ("Real-time monitoring dashboards", 70),
            ("Token or compute usage budgets", 43)]
    return hbars("Enterprises are putting AI spending under management",
                 "Share of leaders, all industries, Q3 2026. Cost reviews rose from 61% the quarter before.",
                 "Source: KPMG AI Quarterly Pulse Survey Q3 2026 [3]", rows,
                 "74% require cost reviews in AI project approval, 70% use real-time monitoring dashboards, "
                 "43% enforce token or compute budgets.")


def harness():
    rows = [("Data access controls", 66),
            ("Security and identity controls", 54),
            ("Monitoring of AI outputs", 49),
            ("Policy and guardrail enforcement", 45),
            ("Model access management", 44)]
    return hbars("What banks include in their AI harness layer",
                 "Share of banking leaders, Q3 2026",
                 "Source: KPMG AI Quarterly Pulse Survey, Banking Q3 2026, 100 U.S. leaders [16]", rows,
                 "Banks' AI harness layer includes data access controls 66%, security and identity controls 54%, "
                 "monitoring of AI outputs 49%, policy and guardrail enforcement 45%, model access management 44%.")


# 5. Dumbbell: rising expectations -----------------------------------------------
def expectations():
    rows = [("Keep human oversight on agents'\naccess to sensitive data", 51, 75),
            ("Name data readiness and access as\nthe top challenge in deploying agents", 63, 80),
            ("Say they have the capabilities and\ngovernance to manage AI risk at scale", 59, 77)]
    w, top, rowh = 720, 104, 56
    h = top + rowh * len(rows) + 46
    x0, x1, vmin, vmax = 330, 680, 40, 90
    sx = lambda v: x0 + (x1 - x0) * (v - vmin) / (vmax - vmin)
    b = [legend(24, 82, [("prev", "Q2 2026"), ("cur", "Q3 2026")])]
    for t in (40, 50, 60, 70, 80, 90):
        b.append(f'<line class="grid" x1="{sx(t)}" x2="{sx(t)}" y1="{top - 8}" y2="{top + rowh * len(rows) - 16}"/>')
        b.append(text(sx(t), top + rowh * len(rows), f"{t}%", "mu", 11, "middle"))
    for i, (lab, a, c) in enumerate(rows):
        y = top + i * rowh + 12
        b.append(text(x0 - 20, y - 4, lab, "t2", 12, "end"))
        b.append(f'<line class="conn" x1="{sx(a)}" x2="{sx(c)}" y1="{y}" y2="{y}"/>')
        b.append(f'<circle class="prev ring" cx="{sx(a)}" cy="{y}" r="6"/>')
        b.append(f'<circle class="cur ring" cx="{sx(c)}" cy="{y}" r="6"/>')
        b.append(text(sx(a) - 12, y + 4, f"{a}%", "t2", 12, "end"))
        b.append(text(sx(c) + 12, y + 4, f"{c}%", "t1", 12, weight=600))
    return frame(w, h, "Banks are raising the bar on data and oversight",
                 "Share of banking leaders, quarter over quarter",
                 "Source: KPMG AI Quarterly Pulse Survey, Banking Q3 2026, 100 U.S. leaders [16]", "".join(b),
                 "Human oversight on sensitive data rose from 51% to 75%; data readiness as top challenge from 63% to 80%; "
                 "confidence in governance capability from 59% to 77%.")


# 6. Segmented bar: purchased vs built --------------------------------------------
def bought():
    w, h = 720, 190
    x0, x1, y, bh = 24, 696, 80, 28
    split = x0 + (x1 - x0) * 0.76
    b = [f'<rect class="cur" x="{x0}" y="{y}" width="{split - x0 - 1}" height="{bh}" rx="4"/>',
         f'<rect class="alt" x="{split + 1}" y="{y}" width="{x1 - split - 1}" height="{bh}" rx="4"/>',
         text(x0 + 10, y + 19, "76%", "in", 13, weight=600),
         text(split + 11, y + 19, "24%", "in", 13, weight=600),
         legend(24, y + bh + 30, [("cur", "Purchased"), ("alt", "Built internally")])]
    return frame(w, h, "Most enterprise AI is bought, not built",
                 "Share of enterprise AI solutions, 2025: the estate spans many vendors",
                 "Source: Menlo Ventures, 2025: The State of Generative AI in the Enterprise [1]", "".join(b),
                 "76% of enterprise AI solutions were purchased and 24% built internally.")


CHARTS = {
    "rationale-spend-growth.svg": spend,
    "rationale-agents-production.svg": agents,
    "rationale-bought-vs-built.svg": bought,
    "rationale-spend-controls.svg": controls,
    "rationale-harness-layer.svg": harness,
    "rationale-rising-expectations.svg": expectations,
}

if __name__ == "__main__":
    for name, fn in CHARTS.items():
        (OUT / name).write_text(fn())
        print("wrote", OUT / name)
