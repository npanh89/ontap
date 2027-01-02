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
