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
DO, XA = "#dc2626", "#2563eb"
def nst(x, y, c=DO, kep=True, h=15, v=0):
    """Mot nhiem sac the: kep = hinh chu X co tam dong; don = hinh chu V, v = -1/1 la canh huong trai/phai (dang ve cuc)."""
    st = f'stroke="{c}" stroke-width="5" stroke-linecap="round" fill="none"'
    if kep: p = f'<path d="M{x-5} {y-h}Q{x} {y} {x-5} {y+h}M{x+5} {y-h}Q{x} {y} {x+5} {y+h}" {st}/>'
    elif v: p = f'<path d="M{x+v*h} {y-h*.6}L{x} {y}L{x+v*h} {y+h*.6}" {st}/>'
    else: p = f'<path d="M{x} {y-h}V{y+h}" {st}/>'
    return p + f'<circle cx="{x}" cy="{y}" r="3" fill="{M}"/>'
def te_bao(ki, ten="", x0=0):
    """Te bao 2n = 4 (2 cap: dai h=17, ngan h=10; do = tu me, xanh = tu bo). ki: nguyen phan "dau","giua","sau","cuoi"; giam phan "giua1","sau1","cuoi1","giua2","sau2"."""
    vo = lambda cx, cy, rx, ry, d="": f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#f8fafc" stroke="#0f766e" stroke-width="2"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"
    thoi = '<path d="M14 75Q80 -5 146 75M14 75Q80 155 146 75M14 75Q80 35 146 75M14 75Q80 115 146 75" stroke="#94a3b8" fill="none"/>'
    A, Bb, C, D = (DO, 17), (XA, 17), (DO, 10), (XA, 10); b = vo(80, 75, 72, 62)
    if ki == "dau": b += vo(80, 75, 46, 42, "5 4") + nst(60, 62, *A[:1], h=17) + nst(98, 66, XA, h=17) + nst(66, 98, XA, h=10) + nst(94, 102, DO, h=10)
    elif ki == "giua": b += thoi + "".join(nst(80, y, c, h=h) for y, (c, h) in zip((32, 64, 93, 117), (A, Bb, C, D))).replace("", "")
    elif ki == "sau": b += thoi + "".join(nst(80 + s * 34, y, c, False, h, -s) for s in (-1, 1) for y, (c, h) in zip((42, 66, 88, 108), (A, Bb, C, D)))
    elif ki == "cuoi": b = "".join(vo(cx, 75, 36, 52) + "".join(nst(cx + dx, y, c, False, h) for dx, y, (c, h) in ((-12, 55, A), (10, 58, Bb), (-10, 95, C), (12, 98, D))) for cx in (40, 120))
    elif ki == "giua1": b += thoi + nst(68, 50, *A[:1], h=17) + nst(92, 50, XA, h=17) + nst(68, 100, DO, h=10) + nst(92, 100, XA, h=10)
    elif ki == "sau1": b += thoi + nst(44, 55, DO, h=17) + nst(116, 55, XA, h=17) + nst(44, 98, DO, h=10) + nst(116, 98, XA, h=10)
    elif ki == "giua2": b += thoi + nst(80, 55, DO, h=17) + nst(80, 98, XA, h=10)
    elif ki == "sau2": b += thoi + "".join(nst(80 + s * 34, y, c, False, h, -s) for s in (-1, 1) for y, (c, h) in ((55, A), (95, D)))
    return f'<g transform="translate({x0} 0)">{b}{t(80, 158, ten)}</g>'
def cac_ki(*ds):
    """Nhieu te bao canh nhau: ("giua", "Hinh 1"), ..."""
    return svg(165 * len(ds), 168, "".join(te_bao(k, n, 165 * i) for i, (k, n) in enumerate(ds)))
MAU_DOAN = dict(zip("ABCDEFGHMNOPQR", ["#fca5a5", "#fdba74", "#fde047", "#bef264", "#86efac", "#67e8f9", "#93c5fd", "#c4b5fd", "#e2e8f0", "#cbd5e1", "#e2e8f0", "#cbd5e1", "#e2e8f0", "#cbd5e1"]))
def doan(*ds):
    """NST ve theo doan gene: ("Ban đầu", "ABC*DEF"), ... ; * la tam dong."""
    b = ""
    for j, (ten, s) in enumerate(ds):
        y = 14 + 44 * j; x = 120; b += t(8, y + 19, ten, a="start", f=13)
        for k in s:
            if k == "*": b += f'<circle cx="{x+8}" cy="{y+14}" r="9" fill="{M}"/>'; x += 16
            else: b += f'<rect x="{x}" y="{y}" width="30" height="28" fill="{MAU_DOAN[k]}" stroke="{M}"/>' + t(x + 15, y + 19, k); x += 30
    return svg(140 + 30 * max(len(s) for _, s in ds), 14 + 44 * len(ds), b)
def pha_he(ng, vc):
    """Pha he. ng: "1:60,0,m 2:160,0,f* 3:110,1,m" (so:x,the he,m nam/f nu, * la bi benh); vc: "1+2=3,4 5+6=7"."""
    P = {}; b = ""; top = 0
    for s in ng.split():
        k, v = s.split(":"); x, r, g = v.split(","); P[int(k)] = (int(x), 30 + 80 * int(r), g); top = max(top, 30 + 80 * int(r))
    for s in vc.split():
        p, c = s.split("="); m, n = (P[int(i)] for i in p.split("+")); c = [P[int(i)] for i in c.split(",")]
        xm = (m[0] + n[0]) / 2; yb = c[0][1] - 32
        b += ln(m[0], m[1], n[0], n[1]) + ln(xm, m[1], xm, yb) + ln(min([xm] + [q[0] for q in c]), yb, max([xm] + [q[0] for q in c]), yb) + "".join(ln(q[0], yb, q[0], q[1]) for q in c)
    for k, (x, y, g) in P.items():
        f = "#334155" if "*" in g else "#fff"
        b += (f'<rect x="{x-14}" y="{y-14}" width="28" height="28" fill="{f}" stroke="{M}" stroke-width="2"/>' if g[0] == "m" else f'<circle cx="{x}" cy="{y}" r="15" fill="{f}" stroke="{M}" stroke-width="2"/>') + t(x + (21 if y > 30 or True else 0), y + 24, k, a="start", f=12)
    w = max(x for x, _, _ in P.values()) + 50; h = top + 80
    cg = f'<rect x="12" y="{h-32}" width="16" height="16" fill="#fff" stroke="{M}"/>' + t(34, h - 19, "Nam", a="start", f=12) + f'<circle cx="80" cy="{h-24}" r="8" fill="#fff" stroke="{M}"/>' + t(94, h - 19, "Nữ", a="start", f=12) + f'<rect x="126" y="{h-32}" width="16" height="16" fill="#334155" stroke="{M}"/>' + f'<circle cx="156" cy="{h-24}" r="8" fill="#334155" stroke="{M}"/>' + t(170, h - 19, "Bị bệnh", a="start", f=12)
    return svg(max(w, 240), h, b + cg)
def mang_cong():
    """Mang cong nhan: vien bi tha tu A, qua B, len C, toi D (ngang do cao A)."""
    b = '<path d="M30 40C90 40 90 180 150 180S200 110 240 110S300 180 340 180S400 40 440 40" fill="none" stroke="#0f766e" stroke-width="4"/>' + ln(20, 185, 450, 185, "#64748b", 2)
    for x, y, c in ((38, 30, "A"), (150, 168, "B"), (240, 98, "C"), (340, 168, "D"), (434, 30, "E")):
        b += f'<circle cx="{x}" cy="{y}" r="9" fill="{DO if c == "A" else "#fca5a5"}"/>' + t(x + 18, y - 4, c)
    return svg(470, 210, b + t(235, 204, "Mốc thế năng", "#64748b", f=12))
def con_lac():
    b = ln(90, 14, 250, 14, M, 4) + "".join(ln(170, 14, x, y, M, 2, d) + f'<circle cx="{x}" cy="{y}" r="12" fill="{DO if c == "A" else "#fca5a5"}"/>' + t(x + dx, y + 28, c) for x, y, d, c, dx in ((80, 110, "", "A", 0), (170, 146, "5 4", "O", 0), (260, 110, "5 4", "B", 0)))
    return svg(340, 186, b)
