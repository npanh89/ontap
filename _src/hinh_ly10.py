"""Hinh ve cho Vat li 10: dung lai bo net ve cua hinh9 va them do thi, luc, chuyen dong."""
import math
from hinh9 import *
from hinh9 import _gocc
TIM, LA, CAM, XAM = "#7c3aed", "#15803d", "#b45309", "#64748b"
MAU = dict(d=DO, x=XA, l=LA, c=CAM, t=TIM, n=M)
_f = lambda v: f"{round(v, 6):g}".replace(".", ",").replace("-", "−")
def dt(ds, ox, oy, x, y, w=340, h=240, diem=""):
    """Do thi co ca phan am. ds: [(mau, ten, [(x,y),...])]; x = (min, max, buoc), y tuong tu; diem: cac diem ghi ten "A:2,3 B:4,5"."""
    x0, x1, dx = x; y0, y1, dy = y; L, R, T, D = 50, 52, 34, 26
    X = lambda v: L + (v - x0) / (x1 - x0) * (w - L - R); Y = lambda v: h - D - (v - y0) / (y1 - y0) * (h - T - D); b = ""
    gx, gy = X(max(x0, 0)), Y(max(y0, 0))
    for i in range(round((x1 - x0) / dx) + 1):
        v = x0 + i * dx; b += ln(X(v), Y(y0), X(v), Y(y1), "#e2e8f0", 1)
        if abs(v) > 1e-9 or y0 == 0: b += t(X(v), gy + 15, _f(v), f=11, b=500)
    for i in range(round((y1 - y0) / dy) + 1):
        v = y0 + i * dy; b += ln(X(x0), Y(v), X(x1), Y(v), "#e2e8f0", 1)
        if abs(v) > 1e-9 or y0 < 0: b += t(gx - 6, Y(v) + 4, _f(v), a="end", f=11, b=500)
    b += mt(X(x0), gy, w - 20, gy) + mt(gx, Y(y0), gx, 12) + t(w - 3, gy - 8, ox, a="end", f=12) + t(gx + 9, 18, oy, a="start", f=12)
    for c, ten, P in ds:
        q = [(X(a), Y(k)) for a, k in P]; c = MAU.get(c, c)
        b += f'<polyline points="{" ".join(f"{a:.1f},{k:.1f}" for a, k in q)}" fill="none" stroke="{c}" stroke-width="2.5"/>' + t(q[-1][0] + 5, q[-1][1] - (24 if 0 <= gy - q[-1][1] < 16 else 4), ten, c, "start", 12)
    for s in diem.split():
        n, p = s.split(":"); a, k = (float(z) for z in p.split(",")); b += f'<circle cx="{X(a):.1f}" cy="{Y(k):.1f}" r="4" fill="{M}"/>' + t(X(a) + 7, Y(k) - 7, n, a="start", f=13)
    return svg(w, h, b)
def cong(f, a, b, n=30): return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
def _mui(x, y, L, W=340, H=220):
    """Cac vecto luc dat tai (x, y): "goc,dai,ten,mau ..." (goc do nguoc chieu kim dong ho tu huong sang phai)."""
    b = ""
    for s in L.split():
        g, d, n, c = (s + ",d").split(",")[:4]; g = math.radians(float(g)); d = float(d); c = MAU[c]
        u, v = x + d * math.cos(g), y - d * math.sin(g); b += mt(x, y, u, v, c, 3, o=1)
        b += t(u + (9 + 5 * len(n)) * math.cos(g), v - 13 * math.sin(g) + 5, n.replace("_", " "), c, f=14)
    return b
def vec(L, w=300, h=200, x=None, y=None, hbh=False, goc=""):
    """Cac vecto chung goc O. hbh: ve hinh binh hanh cua hai vecto dau. goc: "a1,a2,chu"."""
    x = w / 2 if x is None else x; y = h / 2 if y is None else y; b = ""
    if hbh:
        (a, d), (a2, d2) = [(math.radians(float(s.split(",")[0])), float(s.split(",")[1])) for s in L.split()[:2]]
        p = (x + d * math.cos(a), y - d * math.sin(a)); q = (x + d2 * math.cos(a2), y - d2 * math.sin(a2)); r = (p[0] + q[0] - x, p[1] + q[1] - y)
        b += ln(*p, *r, XAM, 1.5, "5 4") + ln(*q, *r, XAM, 1.5, "5 4") + mt(x, y, *r, TIM, 3, o=1) + t(r[0] + 12, r[1] - 6, "F", TIM)
    if goc:
        a1, a2, c = goc.split(","); a1, a2 = float(a1), float(a2); k = math.radians((a1 + a2) / 2)
        b += _gocc(x, y, -a2, -a1, 26) + t(x + 46 * math.cos(k), y - 44 * math.sin(k) + 5, c, f=12)
    return svg(w, h, b + _mui(x, y, L) + f'<circle cx="{x}" cy="{y}" r="4" fill="{M}"/>' + t(x - 12, y + 16, "O", f=12))
def _san(x1, x2, y): return ln(x1, y, x2, y, M, 2.5) + "".join(ln(x, y, x - 8, y + 8, XAM, 1) for x in range(int(x1) + 10, int(x2), 12))
def vat(L, chu="", w=340, h=210, san=True, v="", y=None):
    """Vat hinh hop tren san ngang, cac luc dat o tam vat. v: ten vecto van toc ve phia tren, sang phai."""
    X, Y = w / 2, (h / 2 + 6 if y is None else y)
    b = (_san(14, w - 14, Y + 24) if san else "") + f'<rect x="{X-36}" y="{Y-24}" width="72" height="48" rx="4" fill="#e0f2fe" stroke="{M}" stroke-width="2"/>'
    if chu: b += t(X - 20, Y + 18, chu, f=12)
    if v: b += mt(X + 50, Y - 46, X + 104, Y - 46, LA, 2.5, o=1) + t(X + 114, Y - 41, v, LA, "start")
    return svg(w, h, b + _mui(X, Y, L))
def nghieng(a=30, L="", h="", chu="", w=340):
    """Mat phang nghieng goc a, doc xuong ben phai. L: cac luc dat o tam vat (goc tuyet doi). h, chu: nhan chieu cao, nhan chieu dai."""
    k = math.radians(a); B = w - 110; H = B * math.tan(k); T = 40; y1 = T + H; x0 = 46
    p = .45; X, Y = x0 + B * p, T + H * p; sx, sy = math.sin(k) * 15, -math.cos(k) * 15
    b = f'<path d="M{x0} {T}L{x0} {y1:.1f}L{x0+B} {y1:.1f}Z" fill="#f1f5f9" stroke="{M}" stroke-width="2"/>'
    b += f'<rect x="-22" y="-15" width="44" height="30" transform="translate({X+sx:.1f} {Y+sy:.1f}) rotate({a})" fill="#e0f2fe" stroke="{M}" stroke-width="2"/>'
    b += _gocc(x0 + B, y1, 180, 180 + a, 40) + t(x0 + B - 56, y1 - 9, "α", f=14)
    if h: b += t(x0 - 8, (T + y1) / 2, h, a="end", f=13)
    if chu: b += t(x0 + B * .78 + 14, T + H * .78 - 16, chu, f=13)
    return svg(w, round(y1 + 62 if "P" in L else y1 + 16), b + _mui(X + sx, Y + sy, L))
def don(n, luc, tua, w=360, chu=""):
    """Thanh thang chia n doan. luc: "vach,huong(+ len,- xuong),dai,ten,mau"; tua: vach diem tua O."""
    X = lambda i: 30 + (w - 60) * i / n; Y = 84; b = ln(X(0), Y, X(n), Y, M, 6)
    for i in range(n + 1): b += ln(X(i), Y - 6, X(i), Y + 6, M, 1.5)
    b += f'<path d="M{X(tua)} {Y+4}l-14 24h28Z" fill="#fde68a" stroke="{M}" stroke-width="2"/>' + t(X(tua), Y + 44, "O")
    for s in luc.split():
        i, g, d, ten, c = (s + ",d").split(",")[:5]; d = float(d) * (-1 if g == "+" else 1); b += mt(X(float(i)), Y, X(float(i)), Y + d, MAU[c], 3, o=1) + t(X(float(i)) + 8, Y + d + (2 if d < 0 else 6), ten.replace("_", " "), MAU[c], "start")
    return svg(w, 176 if chu else 158, b + (t(w / 2, 168, chu, XAM, f=12) if chu else ""))
def nem(ten=("h", "L"), v="v₀", kieu="ngang", thanh=False):
    """Quy dao nem ngang hoac nem xien."""
    if kieu == "ngang":
        P = " ".join(f"{70+2.2*i:.1f},{40+.0125*i*i:.1f}" for i in range(0, 104, 3)); b = _san(20, 340, 172) + ln(66, 40, 66, 172, XAM, 1.5, "5 4") + f'<polyline points="{P}" fill="none" stroke="{DO}" stroke-width="2.5"/><circle cx="70" cy="40" r="7" fill="{DO}"/>'
        b += mt(70, 40, 140, 40, XA, 3, o=1) + t(152, 45, v, XA, "start") + t(54, 110, ten[0]) + mt(160, 192, 70, 192, XAM, 1.5, o=1) + mt(160, 192, 294, 192, XAM, 1.5, o=1) + t(180, 210, ten[1])
        if thanh: b += f'<circle cx="180" cy="71" r="5" fill="{DO}"/>' + mt(180, 71, 240, 71, XA, 2.5, o=1) + t(252, 74, "vₓ", XA) + mt(180, 71, 180, 116, LA, 2.5, o=1) + t(166, 116, "vᵧ", LA) + mt(180, 71, 240, 116, TIM, 2.5, o=1) + t(254, 124, "v", TIM) + ln(240, 71, 240, 116, XAM, 1, "4 3") + ln(180, 116, 240, 116, XAM, 1, "4 3")
        return svg(360, 218, b)
    P = " ".join(f"{50+i*2.4:.1f},{172-2.2*i+.022*i*i:.1f}" for i in range(0, 101, 4)); b = _san(20, 340, 172) + f'<polyline points="{P}" fill="none" stroke="{DO}" stroke-width="2.5"/>' + mt(50, 172, 105, 122, XA, 3, o=1) + t(112, 116, v, XA) + _gocc(50, 172, -42, 0, 28) + t(90, 164, "α")
    b += ln(170, 117, 170, 172, XAM, 1.5, "5 4") + t(184, 150, ten[0]) + mt(160, 192, 50, 192, XAM, 1.5, o=1) + mt(160, 192, 290, 192, XAM, 1.5, o=1) + t(180, 210, ten[1])
    return svg(360, 218, b)
def tron(r="r", v=True, a=True, ten="O"):
    """Chuyen dong tron: ban kinh, van toc tiep tuyen, gia toc (luc) huong tam."""
    b = f'<circle cx="130" cy="120" r="78" fill="none" stroke="{M}" stroke-width="2"/><circle cx="130" cy="120" r="4" fill="{M}"/>' + t(120, 138, ten)
    x, y = 130 + 78 * math.cos(math.radians(40)), 120 - 78 * math.sin(math.radians(40)); b += ln(130, 120, x, y, XAM, 1.5, "5 4")
    if r: b += t(166, 110 + 14, r, XAM)
    if v: b += mt(x, y, x - 66 * math.sin(math.radians(40)), y - 66 * math.cos(math.radians(40)), XA, 3, o=1) + t(x - 52, y - 54, "v" if v is True else v, XA)
    if a: b += mt(x, y, x - 42 * math.cos(math.radians(40)), y + 42 * math.sin(math.radians(40)), DO, 3, o=1) + t(x - 34, y + 12, "a" if a is True else a, DO)
    return svg(260, 212, b + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{CAM}"/>')
def lo_xo(ds):
    """Cac lo xo treo canh nhau: [(do dai px, ten vat, nhan chieu dai)]."""
    W = 120 * len(ds) + 20; b = ln(10, 16, W - 10, 16, M, 4); mx = 0
    for i, (d, vat_, l) in enumerate(ds):
        x = 60 + 120 * i; n = 8; p = f"M{x} 16v8" + "".join(f"L{x + (10 if k % 2 else -10)} {24 + (d-16) * (k + .5) / n:.1f}" for k in range(n)) + f"L{x} {24+d-16}v8"
        b += f'<path d="{p}" fill="none" stroke="{CAM}" stroke-width="2.5"/>' + mt(x + 26, 16 + d / 2, x + 26, 18, XAM, 1.2, o=1) + mt(x + 26, 16 + d / 2, x + 26, 16 + d, XAM, 1.2, o=1) + t(x + 32, 20 + d / 2, l, XAM, "start", 12)
        if vat_: b += o(x - 22, 16 + d, 44, 28, vat_, fs=12)
        mx = max(mx, d)
    return svg(W, mx + 54, b)
def binh_nuoc(diem, cao=130, nhan="", w=250):
    """Binh chat long; diem: "ten,ti le do sau,x" cach nhau dau cach."""
    b = f'<rect x="50" y="36" width="140" height="{cao}" fill="#bae6fd"/><path d="M50 14V{36+cao}H190V14" fill="none" stroke="{M}" stroke-width="3"/>' + ln(50, 36, 190, 36, XA, 2)
    for s in diem.split():
        n, k, x = s.split(","); y = 36 + float(k) * cao; b += f'<circle cx="{x}" cy="{y:.1f}" r="4.5" fill="{DO}"/>' + t(float(x) + 9, y + 5, n, a="start")
    return svg(w, cao + 52, b + (t(198, 36 + cao / 2, nhan, XAM, "start", 12) if nhan else ""))
def duong_ray(ds, w=360, h=170, chu=""):
    """Duong truot: ds = "ten,x,cao(px) ..." noi bang duong cong tron qua cac diem; cao tinh tu mat dat."""
    P = [(n, float(x), h - 26 - float(c)) for n, x, c in (s.split(",") for s in ds.split())]; d = f"M{P[0][1]} {P[0][2]}"
    for (_, a, e), (_, c, f) in zip(P, P[1:]): d += f"C{(a+c)/2} {e} {(a+c)/2} {f} {c} {f}"
    b = _san(10, w - 10, h - 26) + f'<path d="{d}" fill="none" stroke="#0f766e" stroke-width="4"/>'
    for i, (n, x, y) in enumerate(P): b += f'<circle cx="{x}" cy="{y-8}" r="7" fill="{DO if i == 0 else "#fca5a5"}"/>' + t(x + 14, y - 12, n, a="start")
    return svg(w, h, b + (t(w / 2, 16, chu, XAM, f=12) if chu else ""))
def hai_xe(a="m₁", b_="m₂", v1="v₁", v2="", nguoc=False):
    b = _san(10, 350, 96)
    for x, n in ((60, a), (220, b_)): b += o(x, 52, 70, 32, n) + "".join(f'<circle cx="{x+k}" cy="89" r="7" fill="#475569"/>' for k in (16, 54))
    if v1: b += mt(70, 36, 130, 36, XA, 3, o=1) + t(98, 26, v1, XA)
    if v2: b += (mt(290, 36, 230, 36, DO, 3, o=1) if nguoc else mt(230, 36, 280, 36, DO, 3, o=1)) + t(258, 26, v2, DO)
    return svg(360, 110, b)
