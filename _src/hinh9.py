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
def _tia(x1, y1, x2, y2, c=DO, d=""): return ln(x1, y1, x2, y2, c, 2, d) + dau(x1 + (x2 - x1) * .55, y1 + (y2 - y1) * .55, math.degrees(math.atan2(y2 - y1, x2 - x1)), c, 6)
def _gocc(x, y, a1, a2, r, c=M):
    p = lambda a: (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
    (x1, y1), (x2, y2) = p(a1), p(a2)
    return f'<path d="M{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{c}" stroke-width="1.5"/>'
def khuc_xa(i, r=None, tren="Không khí", duoi="Nước", chu_i="i", chu_r="r", px=False, dam="duoi", ten=""):
    """Tia toi tu tren xuong goc toi i; r = goc khuc xa (None: khong ve), px: ve tia phan xa. dam: nua nao la moi truong dam dac (to mau)."""
    X, Y, L = 170, 115, 105; s = lambda a: math.sin(math.radians(a)); k = lambda a: math.cos(math.radians(a))
    b = f'<rect x="0" y="{Y if dam == "duoi" else 0}" width="340" height="{Y}" fill="#dbeafe"/>' + ln(0, Y, 340, Y) + ln(X, 8, X, 222, "#64748b", 1.5, "6 4") + t(X + 8, 18, "N", a="start", f=12) + t(X + 8, 222, "N'", a="start", f=12)
    b += _tia(X - L * s(i), Y - L * k(i), X, Y) + _gocc(X, Y, 270 - i, 270, 34) + t(X - 48 * s(i / 2), Y - 48 * k(i / 2) + 4, chu_i, f=13) + t(X - L * s(i) - 10, Y - L * k(i) + 4, "S", DO) + t(X - 8, Y + 16, "I", a="end", f=13)
    if r is not None: b += _tia(X, Y, X + L * s(r), Y + L * k(r), XA) + _gocc(X, Y, 90 - r, 90, 34) + t(X + 50 * s(r / 2), Y + 50 * k(r / 2) + 5, chu_r, f=13) + t(X + L * s(r) + 11, Y + L * k(r), "R", XA)
    if px: b += _tia(X, Y, X + L * s(i), Y - L * k(i), "#b45309") + _gocc(X, Y, 270, 270 + i, 40) + t(X + L * s(i) + 12, Y - L * k(i) + 4, "R'", "#b45309")
    b += t(330, Y - 8, tren, "#475569", "end", 12) + t(330, Y + 18, duoi, "#475569", "end", 12)
    return svg(340, 230 + (22 if ten else 0), b + (t(170, 246, ten, f=13) if ten else ""))
def lang_kinh(trang=True):
    b = '<path d="M180 24L112 142L248 142Z" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/>' + t(180, 18, "A")
    b += _tia(28, 128, 143, 88, "#94a3b8" if trang else DO) + t(14, 84 if trang else 118, "Ánh sáng trắng" if trang else "S", a="start", f=12)
    if trang:
        for j, c in enumerate(["#dc2626", "#ea580c", "#eab308", "#16a34a", "#0891b2", "#1d4ed8", "#7c3aed"]):
            b += ln(143, 88, 214 + j * 1.1, 84 + j * 2, c, 1.5) + ln(214 + j * 1.1, 84 + j * 2, 372, 104 + j * 11, c, 3)
        b += t(380, 106, "(1)", a="start", f=12) + t(380, 176, "(2)", a="start", f=12) + ln(374, 96, 374, 180, M, 4)
    else: b += ln(143, 88, 215, 84, DO) + _tia(215, 84, 350, 120)
    return svg(410, 190, b + t(180, 160, "Lăng kính", "#475569", f=12))
def thau_kinh(f, d, h=40, loai="ht", tia="12", k=1.0, anh=True, nhan=True, hoi=False):
    """Dung anh AB qua thau kinh. f, d, h theo px; loai ht/pk. tia: '1' song song, '2' quang tam. Tu tinh vi tri anh."""
    ff = f if loai == "ht" else -f; ao = d < ff or loai == "pk"; inf = d == ff
    dp = None if inf else d * ff / (d - ff); hp = None if inf else h * dp / d
    L = max(d, f, -(dp or 0)) + 34; R = max(f, dp if dp and dp > 0 else 0, 110) + 40; T = max(h, -(hp or 0) if ao else 0, 62) + 24; D = max(hp if hp and not ao else 0, 62) + 24
    O, Y = L, T; W = L + R; H = T + D; b = ln(4, Y, W - 4, Y, "#64748b", 1.5)
    b += ln(O, Y - 58, O, Y + 58, TE := "#0f766e", 3) + (dau(O, Y - 58, -90, TE) + dau(O, Y + 58, 90, TE) if loai == "ht" else dau(O, Y - 54, 90, TE) + dau(O, Y + 54, -90, TE))
    for x, s in ((O - f, "F"), (O + f, "F'")): b += f'<circle cx="{x}" cy="{Y}" r="3.5" fill="{M}"/>' + (t(x + 9, Y - 8, s, f=13) if x > O and loai == "ht" else t(x, Y + 18, s, f=13))
    b += t(O + 8, Y - 6, "O", a="start", f=13)
    keo = lambda m, x0: (x0, Y - h * 0 + 0)
    xr = W - 6
    def den(x1, y1, m, x2): return y1 + m * (x2 - x1)
    if "1" in tia:
        m = h / ff if loai == "ht" else -h / f
        x2 = min(xr, dp + O + 28) if dp and dp > 0 else xr; y2 = den(O, Y - h, m, x2)
        if y2 > H - 4: x2 = O + (H - 4 - Y + h) / m; y2 = H - 4
        if y2 < 4: x2 = O + (4 - Y + h) / m; y2 = 4
        b += _tia(O - d, Y - h, O, Y - h) + _tia(O, Y - h, x2, y2)
        if ao and anh and not inf: b += ln(O, Y - h, O + dp, Y + hp, DO, 1.5, "5 4")
    if "2" in tia:
        m = h / d; x2 = min(xr, dp + O + 28) if dp and dp > 0 else xr; y2 = Y + m * (x2 - O)
        if y2 > H - 4: x2 = O + (H - 4 - Y) / m; y2 = H - 4
        b += _tia(O - d, Y - h, O, Y, XA) + _tia(O, Y, x2, y2, XA)
        if ao and anh and not inf and -dp > d: b += ln(O - d, Y - h, O + dp, Y + hp, XA, 1.5, "5 4")
    b += mt(O - d, Y, O - d, Y - h, M, 3, o=1) + t(O - d - 11, Y + 16, "A", f=13) + t(O - d - 11, Y - h + 2, "B", f=13)
    if anh and not inf:
        b += mt(O + dp, Y, O + dp, Y + hp, "#b45309", 3, "6 3" if ao else "", o=1) + t(O + dp + (-12 if ao and -dp > d else 12), Y + (-5 if hp > 0 else 16), "A'", "#b45309", f=13) + t(O + dp + (-12 if (ao and -dp > d) or hp > 0 else 12), Y + hp + (14 if hp > 0 else 2), "B'", "#b45309", f=13)
    return svg(round(W), round(H), b)
def tk_loai(s="hpl"):
    """Hinh tiet dien thau kinh: h = loi (ria mong), l = lom (ria day)."""
    b = ""
    for i, k in enumerate(s):
        x = 60 + 110 * i
        b += {"h": f'<path d="M{x} 15Q{x+28} 65 {x} 115Q{x-28} 65 {x} 15Z" fill="#dbeafe" stroke="{M}" stroke-width="2"/>', "l": f'<path d="M{x-20} 15L{x+20} 15Q{x} 65 {x+20} 115L{x-20} 115Q{x} 65 {x-20} 15Z" fill="#dbeafe" stroke="{M}" stroke-width="2"/>'}[k] + t(x, 138, f"Hình {i+1}", f=13)
    return svg(110 * len(s) + 10, 148, b)

def _R(x, y, ten, w=54): return f'<rect x="{x-w/2}" y="{y-10}" width="{w}" height="20" fill="#fff" stroke="{M}" stroke-width="2"/>' + t(x, y - 16, ten, f=13)
def _tron(x, y, c, mau="#fff"): return f'<circle cx="{x}" cy="{y}" r="14" fill="{mau}" stroke="{M}" stroke-width="2"/>' + (ln(x - 10, y - 10, x + 10, y + 10) + ln(x - 10, y + 10, x + 10, y - 10) if c == "X" else t(x, y + 5, c))
def _nguon(x, y, ten="U"): return ln(x - 8, y, x + 8, y, "#fff", 5) + f'<circle cx="{x-10}" cy="{y}" r="4" fill="#fff" stroke="{M}" stroke-width="2"/><circle cx="{x+10}" cy="{y}" r="4" fill="#fff" stroke="{M}" stroke-width="2"/>' + t(x - 22, y - 8, "+", f=14) + t(x + 22, y - 8, "–", f=14) + t(x, y + 22, ten, f=13)
def mach_dt(kieu, *ten, ampe=True, von=False, den=False):
    """Mach dien tro: 'nt' noi tiep, 'ss' song song, 'hh' R1 nt (R2 // R3). Nhan vao R1, R2...; den=True ve bong den. Nguon o duoi."""
    ph = (lambda x, y, s: _tron(x, y, "X") + t(x, y - 20, s, f=13)) if den else _R
    d = lambda *p: "".join(ln(*p[i], *p[i + 1]) for i in range(len(p) - 1))
    if kieu == "nt":
        n = len(ten); W = 110 * n + 110; y1 = 60 if von else 40; yb = y1 + 80
        b = d((30, y1), (W - 30, y1), (W - 30, yb), (30, yb), (30, y1)) + "".join(ph(95 + 110 * i, y1, s) for i, s in enumerate(ten))
        if ampe: b += _tron(W - 50 - 15, yb, "A")
        if von: b += d((60, y1), (60, 18), (130, 18), (130, y1)) + _tron(95, 18, "V")
    else:
        hh = kieu == "hh"; k = list(ten); r1 = k.pop(0) if hh else None; n = len(k); x0 = 150 if hh else 60; W = x0 + 190; yb = 40 + 56 * (n - 1) + 62; ym = 40 + 28 * (n - 1)
        b = d((x0, ym), (30, ym), (30, yb), (W - 25, yb), (W - 25, ym), (W - 60, ym)) + d((x0, 40), (x0, 40 + 56 * (n - 1))) + d((W - 60, 40), (W - 60, 40 + 56 * (n - 1)))
        for i, s in enumerate(k): b += d((x0, 40 + 56 * i), (W - 60, 40 + 56 * i)) + ph(x0 + 65, 40 + 56 * i, s)
        for q in (x0, W - 60): b += f'<circle cx="{q}" cy="{ym}" r="4" fill="{M}"/>'
        if hh: b += ph(90, ym, r1)
        if ampe: b += _tron(W - 70, yb, "A")
    return svg(W, yb + 32, b + _nguon(W / 2 - (30 if ampe else 0), yb))
def do_thi(ds, ox, oy, nx, ny, w=330, h=230, kx=1, ky=1, gx=10, gy=10):
    """Do thi: ds = [(mau, ten, [(x,y),...])]; nx, ny so vach, kx, ky gia tri moi vach; ox, oy ten truc."""
    X0, Y0 = 46, h - 30; dx = (w - 90) / nx; dy = (h - 66) / ny; b = ""
    f = lambda v: f"{v:g}".replace(".", ",")
    for i in range(nx + 1): b += ln(X0 + i * dx, Y0, X0 + i * dx, Y0 - ny * dy, "#e2e8f0", 1) + t(X0 + i * dx, Y0 + 16, f(i * kx), f=11, b=500)
    for i in range(1, ny + 1): b += ln(X0, Y0 - i * dy, X0 + nx * dx, Y0 - i * dy, "#e2e8f0", 1) + t(X0 - 6, Y0 - i * dy + 4, f(round(i * ky, 6)), a="end", f=11, b=500)
    b += mt(X0, Y0, w - 24, Y0) + mt(X0, Y0, X0, 14) + t(w - 4, Y0 - 8, ox, a="end", f=12) + t(X0 + 8, 18, oy, a="start", f=12)
    for c, ten, P in ds:
        q = [(X0 + x / kx * dx, Y0 - y / ky * dy) for x, y in P]
        b += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in q)}" fill="none" stroke="{c}" stroke-width="2.5"/>' + t(q[-1][0] + 5, q[-1][1] + 1, ten, c, "start", 12)
    return svg(w, h, b)
def cam_ung(mui="", cuc="N", led=True):
    """Nam cham va cuon day noi 2 den LED nguoc cuc. mui: '>' dua vao, '<' rut ra, '' dung yen; cuc = cuc gan cuon day."""
    b = f'<rect x="20" y="52" width="55" height="34" fill="{XA if cuc == "N" else DO}"/><rect x="75" y="52" width="55" height="34" fill="{DO if cuc == "N" else XA}"/>' + t(47, 75, "S" if cuc == "N" else "N", "#fff", f=16) + t(102, 75, cuc, "#fff", f=16)
    if mui: b += mt(50, 34, 110, 34, M, 3) if mui == ">" else mt(110, 34, 50, 34, M, 3)
    for i in range(8): b += f'<ellipse cx="{190+i*16}" cy="69" rx="9" ry="32" fill="none" stroke="#b45309" stroke-width="3"/>'
    b += ln(186, 100, 186, 150, "#b45309") + ln(306, 100, 306, 150, "#b45309") + t(250, 24, "Cuộn dây", "#475569", f=12)
    for y, q, n in ((130, 1, "LED 1"), (165, -1, "LED 2")):
        b += ln(186, y, 306, y) + f'<path d="M{246-10*q} {y-9}L{246-10*q} {y+9}L{246+8*q} {y}Z" fill="#fde047" stroke="{M}" stroke-width="2"/>' + ln(246 + 8 * q, y - 9, 246 + 8 * q, y + 9) + t(330, y + 5, n, a="start", f=12)
    b += ln(186, 100, 186, 165) + ln(306, 100, 306, 165)
    return svg(390, 182, b)
