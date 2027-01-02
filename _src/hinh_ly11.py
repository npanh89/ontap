"""Hinh ve (SVG) cho cac bai Vat li 11. Dung them cac ham chung cua hinh9."""
import math
from math import pi, sin, cos, sqrt, radians, exp
from hinh9 import M, DO, XA, svg, t, ln, dau, mt, o, bang, mach_dt, do_thi, _R, _tron, fig
LA = "#15803d"
f_ = lambda v: f"{round(v, 6):g}".replace(".", ",").replace("-", "−")

def dt(ds, x, y, ox="t (s)", oy="x (cm)", w=400, h=230, nhan=True, diem=(), vx=None):
    """Do thi co truc am duong. ds = [(mau, ten, ham hoac danh sach diem)]; x = (dau, cuoi, vach), y = (duoi, tren, vach).
    diem = [(x, y, chu)]; vx = danh sach nhan thay cho so tren truc hoanh."""
    L, R, T, B = 48, 52, 26, 24; x0, x1, sx = x; y0, y1, sy = y
    X = lambda v: L + (v - x0) / (x1 - x0) * (w - L - R); Y = lambda v: T + (y1 - v) / (y1 - y0) * (h - T - B)
    b = so = ""; goc = min(max(0, y0), y1)
    for i in range(round((x1 - x0) / sx) + 1):
        v = x0 + i * sx; b += ln(X(v), Y(y0), X(v), Y(y1), "#e2e8f0", 1)
        if nhan and (i or x0): so += t(X(v), Y(goc) + 15, f_(v) if vx is None else vx[i], f=11, b=500)
    for i in range(round((y1 - y0) / sy) + 1):
        v = y0 + i * sy; b += ln(X(x0), Y(v), X(x1), Y(v), "#e2e8f0", 1)
        if nhan: b += t(L - 6, Y(v) + 4, f_(v), a="end", f=11, b=500)
    b += mt(X(x0), Y(goc), w - 26, Y(goc)) + mt(L, h - B + 6, L, 8) + t(w - 2, Y(goc) - 8, ox, a="end", f=12) + t(L + 8, 14, oy, a="start", f=12)
    da = []
    for c, ten, g in ds:
        P = [(x0 + (x1 - x0) * i / 160, g(x0 + (x1 - x0) * i / 160)) for i in range(161)] if callable(g) else g
        b += f'<polyline points="{" ".join(f"{X(a):.1f},{Y(k):.1f}" for a, k in P)}" fill="none" stroke="{c}" stroke-width="2.5"/>' 
        if ten:
            lx, ly = X(P[-1][0]) + 5, Y(P[-1][1]) + 4
            if abs(ly - 4 - Y(goc)) < 16:  # cuoi duong sat truc: ghi ten o dinh xa truc nhat
                a_, k_ = max(P, key=lambda q: (round(abs(q[1] - goc), 6), q[0])); b += t(X(a_), Y(k_) + (-6 if k_ >= goc else 16), ten, c, "middle", 12)
            else:
                while any(abs(ly - q) < 13 for q in da): ly += 14
                da.append(ly); b += t(lx, ly, ten, c, "start", 12)
    b += f'<g stroke="#fff" stroke-width="3" style="paint-order:stroke">{so}</g>'
    for a, k, s in diem: b += f'<circle cx="{X(a):.1f}" cy="{Y(k):.1f}" r="4" fill="{DO}"/>' + t(X(a) + 7, Y(k) + (-8 if k >= goc else 18), s, DO, "start", 13)
    return svg(w, h, b)
def dh(A, T, ph=0, tmax=None, sx=None, sy=None, ten="", oy="x (cm)", mau=DO, them=(), diem=(), ox="t (s)"):
    """Do thi x = A cos(2 pi t / T + ph)."""
    tmax = tmax or 2 * T
    return dt([(mau, ten, lambda s: A * cos(2 * pi * s / T + ph))] + list(them), (0, tmax, sx or T / 4), (-A, A, sy or A / 2), ox, oy, diem=diem)
def cos_(A, T, ph=0): return lambda s: A * cos(2 * pi * s / T + ph)

def tron(goc, A="A", ten="M", am=False, goc2=None):
    """Duong tron ban kinh A, diem M o goc (do), hinh chieu xuong truc x."""
    C, r = 130, 88; p = lambda g: (C + r * cos(radians(g)), C - r * sin(radians(g)))
    b = f'<circle cx="{C}" cy="{C}" r="{r}" fill="#f8fafc" stroke="{M}" stroke-width="2"/>' + mt(20, C, 246, C) + t(252, C + 16, "x") + t(C - 9, C + 16, "O", f=13) + t(C + r + 10, C + 17, A, f=13) + t(C - r - 12, C + 17, "−" + A, f=13)
    for g, n, c in [(goc, ten, DO)] + ([(goc2, "N", XA)] if goc2 is not None else []):
        x, y = p(g); b += mt(C, C, x, y, c) + ln(x, y, x, C, c, 1.5, "4 4") + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{c}"/>' + t(x + 13 * cos(radians(g)), y - 13 * sin(radians(g)) + 5, n, c)
    b += mt(C + 112, C - 40, C + 100, C - 68, LA) + t(C + 122, C - 52, "ω", LA)
    return svg(270, 260, b)
def lo_xo(nam=True, ten=("k", "m")):
    """Con lac lo xo nam ngang."""
    b = ln(20, 20, 20, 92, M, 4) + ln(20, 92, 330, 92, M, 3); P = "20,66 34,66 " + " ".join(f"{38+i*9},{56 if i % 2 else 76}" for i in range(14)) + " 168,66 180,66"
    b += f'<polyline points="{P}" fill="none" stroke="{XA}" stroke-width="2.5"/>' + o(180, 42, 56, 48, ten[1], "#fde68a") + t(100, 44, ten[0], XA)
    return svg(340, 130, b + ln(208, 92, 208, 102) + t(208, 117, "O", f=13) + mt(208, 106, 320, 106, "#64748b", 1.5) + t(326, 122, "x", f=13))
def don(a=28, l="l"):
    b = ln(90, 16, 230, 16, M, 4); x, y = 160 + 130 * sin(radians(a)), 16 + 130 * cos(radians(a)); u, v = 320 - x, y
    b += ln(160, 16, 160, 146, "#64748b", 1.5, "5 4") + ln(160, 16, u, v, "#64748b", 1.5, "5 4") + ln(160, 16, x, y) + "".join(f'<circle cx="{p:.1f}" cy="{q:.1f}" r="11" fill="{c}"/>' + t(p, q + 27, n) for p, q, c, n in ((x, y, DO, "A"), (160, 146, "#fca5a5", "O"), (u, v, "#fca5a5", "B")))
    return svg(320, 184, b + t((160 + x) / 2 + 12, (16 + y) / 2, l) + t(168, 60, "α₀", f=12, a="start"))

def dtich(q, v=(), noi=(), w=360, h=110):
    """Cac dien tich diem. q = [(x, y, '+'|'-'|'.', ten)], v = [(x1, y1, x2, y2, chu)] vecto, noi = [(x1,y1,x2,y2,chu)] doan net dut."""
    b = ""
    for x1, y1, x2, y2, s in noi: b += ln(x1, y1, x2, y2, "#64748b", 1.5, "5 4") + t((x1 + x2) / 2 + (12 if abs(x1 - x2) < 20 else 0), (y1 + y2) / 2 + (18 if abs(x1 - x2) >= 20 else 4), s, "#475569", f=12)
    for i, (x1, y1, x2, y2, s) in enumerate(v): b += mt(x1, y1, x2, y2, LA, 3, o=1) + t(x2 + (10 if x2 >= x1 else -10), y2 - 9, s, LA)
    for x, y, d, n in q:
        if d == ".": b += f'<circle cx="{x}" cy="{y}" r="4" fill="{M}"/>' + t(x, y - 12, n)
        else: b += f'<circle cx="{x}" cy="{y}" r="13" fill="{DO if d == "+" else XA}"/>' + t(x, y + 6, "+" if d == "+" else "−", "#fff", f=18) + t(x, y - 20, n)
    return svg(w, h, b)
def suc(kieu):
    """Duong suc dien: '+', '-' (dien tich diem), 'ban' (hai ban phang)."""
    b = ""
    if kieu in "+-":
        for g in range(0, 360, 45):
            c, s = cos(radians(g)), sin(radians(g)); p, q = (110 + 16 * c, 100 + 16 * s), (110 + 88 * c, 100 + 88 * s)
            b += ln(*p, *q, LA) + dau(110 + 54 * c, 100 + 54 * s, g + (0 if kieu == "+" else 180), LA)
        return svg(220, 200, b + f'<circle cx="110" cy="100" r="15" fill="{DO if kieu == "+" else XA}"/>' + t(110, 107, "+" if kieu == "+" else "−", "#fff", f=20))
    for i in range(5): b += mt(50, 32 + i * 28, 250, 32 + i * 28, LA, o=.52)
    return svg(300, 180, b + f'<rect x="38" y="14" width="12" height="148" fill="{DO}"/><rect x="250" y="14" width="12" height="148" fill="{XA}"/>' + "".join(t(44, 30 + i * 32, "+", "#fff") + t(256, 30 + i * 32, "−", "#fff") for i in range(5)))
def ban(d="d", U="U", M1="", N1="", q=""):
    """Hai ban phang nam ngang, ban tren duong. M1, N1: ten hai diem o trong; q: '-' ve electron bay vao ngang."""
    b = f'<rect x="60" y="24" width="200" height="12" fill="{DO}"/><rect x="60" y="134" width="200" height="12" fill="{XA}"/>' + "".join(t(76 + i * 28, 35, "+", "#fff") + t(76 + i * 28, 145, "−", "#fff") for i in range(7))
    b += "".join(mt(90 + i * 50, 38, 90 + i * 50, 132, LA, 1.5, o=.5) for i in range(4)) + mt(282, 85, 282, 37, "#64748b", 1.5, o=1) + mt(282, 85, 282, 133, "#64748b", 1.5, o=1) + t(296, 90, d) + t(250, 90, "E", LA)
    if M1: b += "".join(f'<circle cx="165" cy="{y}" r="4" fill="{M}"/>' + t(176, y + 5, n, a="start") for y, n in ((56, M1), (112, N1)))
    if q: b += f'<circle cx="36" cy="85" r="8" fill="{XA if q == "-" else DO}"/>' + t(36, 90, "−" if q == "-" else "+", "#fff", f=13) + mt(44, 85, 84, 85, M, 2.5, o=1) + t(50, 74, "v₀", a="start", f=13)
    return svg(320, 168, b + (t(160, 16, "U = " + U if U != "U" else "", f=13) if U != "U" else ""))
def tu(kieu, *ten):
    """Bo tu dien: 'nt', 'ss', 'hh' (C1 nt (C2 // C3)), 'hs' ((C1 nt C2) // C3)."""
    c = lambda x, y, n: f'<rect x="{x-5}" y="{y-3}" width="10" height="6" fill="#fff"/>' + ln(x - 5, y - 15, x - 5, y + 15, M, 3) + ln(x + 5, y - 15, x + 5, y + 15, M, 3) + t(x, y - 20, n, f=13)
    nut = lambda x, y, n: f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="{M}" stroke-width="2"/>' + t(x, y - 11, n)
    if kieu == "nt": W = 90 * len(ten) + 60; return svg(W, 90, ln(25, 52, W - 25, 52) + "".join(c(75 + 90 * i, 52, n) for i, n in enumerate(ten)) + nut(20, 52, "A") + nut(W - 20, 52, "B"))
    d = lambda *p: "".join(ln(*p[i], *p[i + 1]) for i in range(len(p) - 1))
    if kieu == "ss":
        n = len(ten); H = 60 * n + 20; ym = 44 + 30 * (n - 1)
        return svg(250, H + 10, d((20, ym), (60, ym)) + d((190, ym), (230, ym)) + d((60, 44), (60, 44 + 60 * (n - 1))) + d((190, 44), (190, 44 + 60 * (n - 1))) + "".join(d((60, 44 + 60 * i), (190, 44 + 60 * i)) + c(125, 44 + 60 * i, s) for i, s in enumerate(ten)) + nut(20, ym, "A") + nut(230, ym, "B"))
    if kieu == "hh": return svg(330, 140, d((20, 74), (130, 74)) + c(78, 74, ten[0]) + d((130, 74), (130, 44), (260, 44), (260, 104), (130, 104), (130, 74)) + d((260, 74), (310, 74)) + c(195, 44, ten[1]) + c(195, 104, ten[2]) + nut(20, 74, "A") + nut(310, 74, "B"))
    return svg(330, 140, d((20, 74), (60, 74)) + d((60, 74), (60, 44), (270, 44), (270, 104), (60, 104), (60, 74)) + d((270, 74), (310, 74)) + c(120, 44, ten[0]) + c(210, 44, ten[1]) + c(165, 104, ten[2]) + nut(20, 74, "A") + nut(310, 74, "B"))

def mach_er(kieu="nt", *ten, E="ℰ, r", ampe=False, von=False, khoa=False):
    """Mach kin co nguon (E, r) o duoi, mach ngoai o tren: 'nt', 'ss', 'hh' nhu mach_dt. von: von ke o hai cuc nguon."""
    d = lambda *p: "".join(ln(*p[i], *p[i + 1]) for i in range(len(p) - 1)); b = ""
    if kieu == "nt": W = max(110 * len(ten) + 60, 250); y0, yb = 40, 130; b += d((30, y0), (W - 30, y0)) + "".join(_R((W - 110 * (len(ten) - 1)) / 2 + 110 * i, y0, s) for i, s in enumerate(ten)); L, R = 30, W - 30; yt = y0
    else:
        k = list(ten); r1 = k.pop(0) if kieu == "hh" else None; n = len(k); x0 = 150 if r1 else 70; W = x0 + 180; yt = 40 + 28 * (n - 1); yb = 40 + 56 * (n - 1) + 80; L, R = 30, W - 20
        b += d((L, yt), (x0, yt)) + d((W - 50, yt), (R, yt)) + "".join(d((x0, 40 + 56 * i), (W - 50, 40 + 56 * i)) + _R((x0 + W - 50) / 2, 40 + 56 * i, s) for i, s in enumerate(k)) + d((x0, 40), (x0, 40 + 56 * (n - 1))) + d((W - 50, 40), (W - 50, 40 + 56 * (n - 1))) + (_R(90, yt, r1) if r1 else "")
    b += d((L, yt), (L, yb), (R, yb), (R, yt)); xn = W / 2
    b += f'<rect x="{xn-4}" y="{yb-4}" width="8" height="8" fill="#fff"/>' + ln(xn - 5, yb - 16, xn - 5, yb + 16) + ln(xn + 5, yb - 9, xn + 5, yb + 9, M, 5) + t(xn - 15, yb - 8, "+") + t(xn + 17, yb - 8, "−") + (t(xn, yb + 32, E) if not von else t(xn, yb - 22, E))
    if ampe: b += _tron(R, (yt + yb) / 2, "A")
    if khoa: b += f'<rect x="{L-3}" y="{(yt+yb)/2-12}" width="6" height="24" fill="#fff"/>' + ln(L, (yt + yb) / 2 + 12, L - 13, (yt + yb) / 2 - 10) + t(L + 13, (yt + yb) / 2 + 5, "K", f=13)
    H = yb + 42
    if von: b += d((xn - 50, yb), (xn - 50, yb + 38), (xn + 50, yb + 38), (xn + 50, yb)) + _tron(xn, yb + 38, "V"); H = yb + 62
    return svg(W, H, b)

def day(n, kieu="2"):
    """Song dung tren day: n bung (kieu '2': hai dau co dinh; '1': mot dau tu do, n bung ke ca bung o dau tu do)."""
    L, x0, y = 300, 30, 60; k = n if kieu == "2" else n - .5; g = lambda s: [(x0 + L * i / 200, y - s * 34 * sin(pi * k * i / 200)) for i in range(201)]
    b = "".join(f'<polyline points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in g(s))}" fill="none" stroke="{c}" stroke-width="2.5"{d}/>' for s, c, d in ((1, DO, ""), (-1, XA, ' stroke-dasharray="6 4"')))
    return svg(360, 120, b + ln(x0, 40, x0, 80, M, 5) + (ln(x0 + L, 40, x0 + L, 80, M, 5) if kieu == "2" else "") + t(x0, 102, "A") + t(x0 + L, 102, "B"))
def ong(n, kin=True):
    """Ong khi cot khong khi ho mot dau (trai), dau phai kin; n bung tinh ca bung o mieng ong."""
    L, x0, y = 280, 40, 60; k = n - .5 if kin else n; g = lambda s: [(x0 + L * i / 200, y - s * 24 * cos(pi * k * i / 200)) for i in range(201)]
    return svg(360, 120, ln(x0, 32, x0 + L, 32, M, 3) + ln(x0, 88, x0 + L, 88, M, 3) + (ln(x0 + L, 32, x0 + L, 88, M, 6) if kin else "") + "".join(f'<polyline points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in g(s))}" fill="none" stroke="{c}" stroke-width="2"/>' for s, c in ((1, DO), (-1, XA))) + t(x0 + 8, 108, "miệng ống", a="middle", f=12) + (t(x0 + L - 8, 108, "đầu kín", f=12) if kin else ""))
def young():
    b = ln(70, 20, 70, 75, M, 4) + ln(70, 85, 70, 115, M, 4) + ln(70, 125, 70, 180, M, 4) + ln(320, 14, 320, 186, M, 4) + t(56, 84, "S₁", f=13) + t(56, 126, "S₂", f=13)
    b += ln(70, 100, 320, 100, "#64748b", 1.5, "6 4") + ln(70, 80, 320, 50, DO) + ln(70, 120, 320, 50, DO) + t(334, 54, "M") + t(334, 105, "O") + t(190, 52, "d₁", DO) + t(215, 96, "d₂", DO) + t(30, 105, "a") + t(195, 176, "D", f=14) + mt(195, 164, 74, 164, "#64748b", 1.5, o=1) + mt(195, 164, 316, 164, "#64748b", 1.5, o=1) + t(345, 78, "x", XA)
    return svg(360, 196, b)
def van(i=40, n=3, diem=()):
    """Man quan sat: van sang cach nhau i px, n van moi ben; diem = [(bac, chu)]."""
    W = 2 * (n + 1) * i; c = W / 2; b = f'<rect x="0" y="0" width="{W}" height="70" fill="#111827"/>' + "".join(f'<rect x="{c+k*i-i*.22:.1f}" y="6" width="{i*.44:.1f}" height="58" fill="#f87171"/>' for k in range(-n, n + 1))
    return svg(W, 96, b + "".join(t(c + k * i, 88, s) for k, s in [(0, "O")] + list(diem)))
def ddk(T, A=2, n=10, m=6):
    """Man hinh dao dong ki: n x m o; song hinh sin chu ki T o, bien do A o."""
    k = 30; W, H = n * k, m * k; b = f'<rect width="{W}" height="{H}" fill="#052e16"/>' + "".join(ln(i * k, 0, i * k, H, "#166534", 1) for i in range(n + 1)) + "".join(ln(0, i * k, W, i * k, "#166534", 1) for i in range(m + 1)) + ln(0, H / 2, W, H / 2, "#22c55e", 1.5) + ln(W / 2, 0, W / 2, H, "#22c55e", 1.5)
    return svg(W, H, b + f'<polyline points="{" ".join(f"{W*i/300:.1f},{H/2-A*k*sin(2*pi*n*i/300/T):.1f}" for i in range(301))}" fill="none" stroke="#fde047" stroke-width="2.5"/>')
def thang():
    """Thang song dien tu (buoc song giam dan tu trai sang phai)."""
    ds = [("Vô tuyến", "#fecaca"), ("Vi sóng", "#fed7aa"), ("Hồng ngoại", "#fca5a5"), ("Nhìn thấy", "#fef08a"), ("Tử ngoại", "#ddd6fe"), ("Tia X", "#bfdbfe"), ("Tia γ", "#bbf7d0")]
    return svg(600, 110, "".join(o(5 + 84 * i, 24, 84, 40, s, c, fs=12) for i, (s, c) in enumerate(ds)) + mt(60, 88, 560, 88, M) + t(300, 105, "Tần số tăng, bước sóng trong chân không giảm", f=12))
def loxo_doc(n=3):
    """Song doc tren lo xo: n vung nen."""
    b = ""; x = 20.0
    while x < 380: b += ln(x, 20, x, 64, XA); x += 7 - 4.5 * cos(2 * pi * (x - 20) / (360 / n))
    return svg(400, 96, b + mt(150, 82, 250, 82, DO) + t(262, 87, "phương truyền sóng", DO, "start", 12))
