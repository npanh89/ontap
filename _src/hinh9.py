"""Hinh ve (SVG) va bang dung cho cac bai KHTN 9."""
import math
from mach import mach, kh, S
M = "#0f172a"
def fig(s): return f'<div class="fig">{s}</div>'
def svg(w, h, b, ve=None):
    return fig(f'<svg viewBox="0 0 {w} {h}" width="{ve or w}" style="background:#fff;border-radius:10px;max-width:100%;height:auto" role="img" font-family="Arial" font-size="14">{b}</svg>')
def t(x, y, s, c=M, a="middle", f=14, b=600): return f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-size="{f}" font-weight="{b}">{s}</text>'
def ln(x1, y1, x2, y2, c=M, w=2, d=""): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"
def dau(x, y, goc, c=M, s=7): return f'<path transform="translate({x:.1f} {y:.1f}) rotate({goc:.1f})" d="M{-s} {-s*.7}L{s} 0L{-s} {s*.7}Z" fill="{c}"/>'
def mt(x1, y1, x2, y2, c=M, w=2, d="", o=.97):
    """Doan thang co mui ten, mui ten dat o ti le o cua doan."""
    g = math.degrees(math.atan2(y2 - y1, x2 - x1)); k = o - 6 / max(math.hypot(x2 - x1, y2 - y1), 1) if o > .9 else o
    return ln(x1, y1, x2, y2, c, w, d) + dau(x1 + (x2 - x1) * k, y1 + (y2 - y1) * k, g, c)
def o(x, y, w, h, s="", f="#e0f2fe", c=M, fs=14):
    ds = s.split("/"); y0 = y + h / 2 + 5 - (len(ds) - 1) * 9
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{f}" stroke="{c}" stroke-width="1.5"/>' + "".join(t(x + w / 2, y0 + 18 * i, d, c, f=fs) for i, d in enumerate(ds))
def bang(s):
    """Bang: cac hang cach nhau ';;', cac o cach nhau '|'. Hang dau la tieu de."""
    return '<div class="tkwrap"><table class="tk">' + "".join("<tr>" + "".join(f"<{'th' if i == 0 or j == 0 else 'td'}>{c.strip()}</{'th' if i == 0 or j == 0 else 'td'}>" for j, c in enumerate(r.split("|"))) + "</tr>" for i, r in enumerate(s.split(";;"))) + "</table></div>"
def ct(s, k=17):
    """Cong thuc cau tao tu hinh chu: hang cach nhau '/', '-' '=' '|' la lien ket, '.' la cho trong."""
    H = s.split("/"); b = ""
    for j, h in enumerate(H):
        i = 0
        while i < len(h):
            c, x, y = h[i], (i + 1) * k, (j + 1) * k + 4
            if c == "-": b += ln(x - 6, y, x + 6, y)
            elif c == "=": b += ln(x - 6, y - 3, x + 6, y - 3) + ln(x - 6, y + 3, x + 6, y + 3)
            elif c == "|": b += ln(x, y - 7, x, y + 7)
            elif c == '"': b += ln(x - 3, y - 7, x - 3, y + 7) + ln(x + 3, y - 7, x + 3, y + 7)
            elif c not in ". ": b += t(x, y + 6, c, "#1d4ed8" if c == "O" else "#b91c1c" if c == "N" else M, f=17)
            i += 1
    return svg((max(map(len, H)) + 1) * k, (len(H) + 1) * k + 8, b)
BU, MAUN = dict(A="T", T="A", G="C", C="G"), dict(A="#fca5a5", T="#fde68a", G="#86efac", C="#93c5fd", U="#fdba74")
def dna(m1, m2=None, nhan=("Mạch 1", "Mạch 2")):
    """Doan DNA dang bac thang: m1 la mach tren, '?' la cho trong; m2 mac dinh theo nguyen tac bo sung."""
    m2 = m2 or "".join(BU[x] for x in m1); b = ""; n = max(len(m1), len(m2)); x0 = 78
    for y, m, nh, s in ((28, m1, nhan[0], 1), (76, m2, nhan[1], -1)):
        b += t(8, y + 17, nh, a="start", f=13) + ln(x0 - 4, y if s > 0 else y + 26, x0 + n * 30, y if s > 0 else y + 26, "#475569", 4)
        for i, c in enumerate(m):
            if c != " ": b += f'<rect x="{x0 + i * 30}" y="{y}" width="26" height="26" rx="4" fill="{MAUN.get(c, "#fff")}" stroke="{M}"/>' + t(x0 + 13 + i * 30, y + 18, c, f=15)
    for i in range(n):
        if i < len(m1) and i < len(m2) and " " not in (m1[i], m2[i]):
            for dx in ((9, 17) if m1[i] + m2[i] in ("AT", "TA", "AU", "UA") else (7, 13, 19)): b += ln(x0 + i * 30 + dx, 56, x0 + i * 30 + dx, 74, "#64748b", 1.5, "3 2")
    return svg(x0 + n * 30 + 12, 118, b)
