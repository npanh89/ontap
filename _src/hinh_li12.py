"""Hinh ve (SVG) va bang cho Vat li 12. Dung lai cac ham cua hinh9."""
import math
from hinh9 import *
from hinh9 import DO, XA, M
LA, CAM, TIM, XAM = "#059669", "#d97706", "#7c3aed", "#64748b"
def _cung(cx, cy, rx, ry, c=XA, w=1.8): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def _i(x, y, ra, c=DO, r=8):
    """Dong dien vuong goc mat giay: ra = True la cham (huong ra), False la cheo (huong vao)."""
    b = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="2"/>'; k = r * .65
    return b + (f'<circle cx="{x}" cy="{y}" r="{r*.35:.1f}" fill="{c}"/>' if ra else ln(x-k, y-k, x+k, y+k, c) + ln(x-k, y+k, x+k, y-k, c))
def nam_cham(x, y, w=110, h=34, trai="S", cuc=True):
    p = "N" if trai == "S" else "S"; m = lambda q: "#94a3b8" if not cuc else DO if q == "N" else XA
    return f'<rect x="{x}" y="{y}" width="{w/2}" height="{h}" fill="{m(trai)}"/><rect x="{x+w/2}" y="{y}" width="{w/2}" height="{h}" fill="{m(p)}"/>' + (t(x+w*.25, y+h/2+6, trai, "#fff", f=16) + t(x+w*.75, y+h/2+6, p, "#fff", f=16) if cuc else "")
def duong_suc(loai="nc", nguoc=False, nhan=True, cuc=True):
    """nc: nam cham thang; day: day dan thang nhin doc; ong: ong day. nguoc: dao chieu."""
    if loai == "day":
        b = ""; s = -1 if nguoc else 1  # dong dien huong ra: duong suc nguoc chieu kim dong ho
        for r in (28, 50, 76): b += _cung(110, 95, r, r) + dau(110, 95 - r, 180 if s > 0 else 0, XA) + dau(110, 95 + r, 0 if s > 0 else 180, XA)
        return svg(220, 190, b + (_i(110, 95, not nguoc) if nhan else '<circle cx="110" cy="95" r="8" fill="#94a3b8"/>') + (t(128, 92, "I", DO, a="start") if nhan else ""))
    if loai == "nc":
        b = ""; s = -1 if nguoc else 1  # mac dinh S trai, N phai: ben ngoai di tu N (phai) ve S (trai)
        for k in (38, 66):
            for d in (-1, 1): b += f'<path d="M205 {95+d*12}C{235+k} {95+d*k*1.5} {65-k} {95+d*k*1.5} 95 {95+d*12}" fill="none" stroke="{XA}" stroke-width="1.8"/>' + dau(150, 95 + d * (12 + (k * 1.5 - 12) * .75), 180 if s > 0 else 0, XA)
        b += mt(205, 95, 285, 95, XA, 1.8, o=.6) + mt(15, 95, 95, 95, XA, 1.8, o=.6) if s > 0 else mt(285, 95, 205, 95, XA, 1.8, o=.6) + mt(95, 95, 15, 95, XA, 1.8, o=.6)
        return svg(300, 190, b + nam_cham(95, 78, trai="S" if s > 0 else "N", cuc=cuc))
    b = ""; s = -1 if nguoc else 1
    for y in (70, 95, 120): b += mt(60, y, 260, y, XA, 1.8, o=.5) if s > 0 else mt(260, y, 60, y, XA, 1.8, o=.5)
    for i in range(8): b += _i(90 + i * 20, 48, s > 0, r=7) + _i(90 + i * 20, 142, s < 0, r=7)
    return svg(320, 185, b + (t(290, 100, "B", XA) + t(160, 175, "Mặt cắt dọc ống dây", XAM, f=12) if nhan else ""))
def _vt(s): return s + '<tspan dx="-9" dy="-9" font-size="11">→</tspan>'
def nen_b(kieu, w, h, x0=20, y0=20, d=36, c="#3b82f6"):
    """Nen tu truong deu: 'vao' (x), 'ra' (cham), 'phai','trai','len','xuong'."""
    b = ""
    if kieu in ("vao", "ra"):
        for i in range(int((w - 2 * x0) / d) + 1):
            for j in range(int((h - 2 * y0) / d) + 1):
                x, y = x0 + i * d, y0 + j * d
                b += f'<circle cx="{x}" cy="{y}" r="2.6" fill="{c}"/>' if kieu == "ra" else ln(x-5, y-5, x+5, y+5, c, 1.6) + ln(x-5, y+5, x+5, y-5, c, 1.6)
        return b
    n = 4
    for i in range(n):
        if kieu in ("phai", "trai"):
            y = y0 + i * (h - 2 * y0) / (n - 1); a, z = (8, w - 8) if kieu == "phai" else (w - 8, 8); b += mt(a, y, z, y, c, 1.6)
        else:
            x = x0 + i * (w - 2 * x0) / (n - 1); a, z = (8, h - 8) if kieu == "xuong" else (h - 8, 8); b += mt(x, a, x, z, c, 1.6)
    return b
H8 = {"phai": (1, 0), "trai": (-1, 0), "len": (0, -1), "xuong": (0, 1)}
def luc_tu(B, I, F=None):
    """Doan day dan trong tu truong deu. B: vao/ra/phai/trai/len/xuong; I: huong dong dien (ke ca vao/ra); F: huong luc, None = khong ve."""
    w = h = 190; b = nen_b(B, w, h, 23, 23); cx = cy = 95
    if I in H8:
        x, y = H8[I]; b += ln(cx - x * 70, cy - y * 70, cx + x * 70, cy + y * 70, "#b45309", 6) + dau(cx + x * 40, cy + y * 40, math.degrees(math.atan2(y, x)), "#b45309", 11) + t(cx + x * 62 + (14 if y else 0), cy + y * 58 - (12 if x else 0), "I", "#b45309", f=16)
    else: b += _i(cx, cy, I == "ra", "#b45309", 11) + t(cx + 20, cy - 10, "I", "#b45309", f=16)
    if F: x, y = H8[F]; b += mt(cx, cy, cx + x * 62, cy + y * 62, DO, 3.5) + t(cx + x * 62 + (14 if y else 0), cy + y * 62 - (10 if x else -4), "F", DO, f=16)
    return svg(w, h + 20, b + t(95, h + 12, "B hướng " + dict(vao="vào trong", ra="ra ngoài", phai="sang phải", trai="sang trái", len="lên trên", xuong="xuống dưới")[B], "#2563eb", f=12))
def khung_day(goc=0):
    """Khung day nhin canh trong tu truong deu huong sang phai; goc = goc giua phap tuyen n va B (do)."""
    a = math.radians(goc); cx, cy = 130, 90; b = nen_b("phai", 260, 180, 20, 24)
    dx, dy = math.sin(a) * 58, math.cos(a) * 58
    b += ln(cx - dx, cy - dy, cx + dx, cy + dy, "#b45309", 6) + mt(cx, cy, cx + math.cos(a) * 62, cy - math.sin(a) * 62, DO, 3) + t(cx + math.cos(a) * 62 + 8, cy - math.sin(a) * 62 - 8, "n", DO, f=16)
    if goc % 360: b += f'<path d="M{cx+30} {cy}A30 30 0 0 0 {cx+30*math.cos(a):.1f} {cy-30*math.sin(a):.1f}" fill="none" stroke="{M}" stroke-width="1.5"/>' + t(cx + 44 * math.cos(a / 2), cy - 44 * math.sin(a / 2) + 5, "α", f=15)
    return svg(260, 180, b + t(248, 18, "B", "#2563eb", a="end"))
def vong_nc(mui=">", cuc="N", vong=True):
    """Nam cham lai gan (>) / ra xa (<) vong day kin nam ben phai."""
    b = nam_cham(20, 63, trai="S" if cuc == "N" else "N") + (mt(50, 46, 105, 46, M, 3) if mui == ">" else mt(105, 46, 50, 46, M, 3) if mui else "") + t(78, 34, "v", f=14) * bool(mui)
    return svg(290, 160, b + _cung(220, 80, 20, 56, "#b45309", 5) + t(220, 154, "Vòng dây kín", XAM, f=12))
def thanh_ray(huong="phai", B="vao"):
    """Thanh MN truot tren hai ray noi voi R."""
    b = nen_b(B, 300, 180, 30, 20, 35) + f'<path d="M270 40H50V140H270" fill="none" stroke="{M}" stroke-width="3"/><rect x="41" y="70" width="18" height="40" fill="#fff" stroke="{M}" stroke-width="2"/>' + t(28, 95, "R")
    b += ln(180, 30, 180, 150, "#b45309", 6) + t(180, 22, "M") + t(180, 170, "N") + (mt(184, 90, 245, 90, DO, 3) if huong == "phai" else mt(176, 90, 115, 90, DO, 3)) + t(236 if huong == "phai" else 124, 80, "v", DO)
    return svg(300, 180, b)
def do_thi2(ds, ox, oy, x=(0, 10, 1), y=(0, 10, 1), w=340, h=230, diem=(), xn=None, yn=None):
    """Do thi co truc am. ds = [(mau, ten, diem hoac ham, net)], x = (min, max, buoc); diem = [(x, y, nhan)]; xn, yn: nhan rieng {gia tri: chu}."""
    L, Rr, T, Bb = 50, 22, 26, 30; fx = lambda v: L + (v - x[0]) / (x[1] - x[0]) * (w - L - Rr); fy = lambda v: h - Bb - (v - y[0]) / (y[1] - y[0]) * (h - T - Bb); f = lambda v: f"{v:g}".replace(".", ",").replace("-", "−")
    y0 = fy(max(0, y[0])); x0 = fx(max(0, x[0])); b = ""
    def day(a):
        n = round((a[1] - a[0]) / a[2]); return [round(a[0] + i * a[2], 9) for i in range(n + 1)]
    for v in (xn or day(x)): b += ln(fx(v), T, fx(v), h - Bb, "#e2e8f0", 1) + ("" if v == 0 and y[0] < 0 else t(fx(v), y0 + 16, xn[v] if xn else f(v), f=11, b=500))
    for v in (yn or day(y)): b += ln(L, fy(v), w - Rr, fy(v), "#e2e8f0", 1) + t(x0 - 6, fy(v) + 4, yn[v] if yn else f(v), a="end", f=11, b=500)
    b += mt(L, y0, w - 8, y0) + mt(x0, h - Bb, x0, 10) + t(w - 4, y0 - 9, ox, a="end", f=12) + t(x0 + 9, 15, oy, a="start", f=12)
    for d in ds:
        c, ten, P = d[:3]; net = d[3] if len(d) > 3 else ""
        if callable(P): P = [(x[0] + (x[1] - x[0]) * i / 120, P(x[0] + (x[1] - x[0]) * i / 120)) for i in range(121)]
        P = [p for p in P if y[0] - 1e-9 <= p[1] <= y[1] * 1.001]
        b += f'<polyline points="{" ".join(f"{fx(p):.1f},{fy(q):.1f}" for p, q in P)}" fill="none" stroke="{c}" stroke-width="2.5"' + (f' stroke-dasharray="{net}"' if net else "") + "/>"
        if ten: b += t(min(fx(P[-1][0]) + 4, w - 14), fy(P[-1][1]) - 7, ten, c, "end" if fx(P[-1][0]) > w - 50 else "start", 12)
    for p in diem: b += f'<circle cx="{fx(p[0]):.1f}" cy="{fy(p[1]):.1f}" r="4" fill="{DO}"/>' + t(fx(p[0]) + 7, fy(p[1]) - 7, p[2], a="start", f=13)
    return svg(w, h, b)
def qua_trinh(he, P, ox=None, oy=None, x=None, y=None, hyp=(), **k):
    """Quá trinh khi. P = [(ten, x, y), ...] noi bang mui ten; hyp = tap chi so doan la hyperbol (dang nhiet trong p-V)."""
    ox = ox or he[1]; oy = oy or he[0]; mx = max(p[1] for p in P); my = max(p[2] for p in P); x = x or (0, mx * 1.25, mx / 4); y = y or (0, my * 1.25, my / 4); ds = []
    for i in range(len(P) - 1):
        a, b = P[i], P[i + 1]
        ds.append((XA, "", [(a[1] + (b[1] - a[1]) * j / 40, a[1] * a[2] / (a[1] + (b[1] - a[1]) * j / 40)) for j in range(41)] if i in hyp else [a[1:], b[1:]]))
    s = do_thi2(ds, ox, oy, x, y, diem=[(p[1], p[2], p[0]) for p in {q[0]: q for q in P}.values()], **k)
    w, h = k.get("w", 340), k.get("h", 230); fx = lambda v: 50 + (v - x[0]) / (x[1] - x[0]) * (w - 72); fy = lambda v: h - 30 - (v - y[0]) / (y[1] - y[0]) * (h - 56); m = ""
    for i, d in enumerate(ds):
        q = d[2]; a, c = (q[18], q[22]) if len(q) > 2 else (q[0], q[1]); a, c = (fx(a[0]), fy(a[1])), (fx(c[0]), fy(c[1])); m += dau((a[0] + c[0]) / 2, (a[1] + c[1]) / 2, math.degrees(math.atan2(c[1] - a[1], c[0] - a[0])), XA)
    return s.replace("</svg>", m + "</svg>")
def nhiet_ke(v, a=0, z=100, dv="°C", buoc=10):
    b = ""; y = lambda q: 190 - (q - a) / (z - a) * 160
    b += f'<rect x="52" y="18" width="16" height="186" rx="8" fill="#fff" stroke="{M}" stroke-width="2"/><circle cx="60" cy="212" r="15" fill="{DO}" stroke="{M}" stroke-width="2"/><rect x="57" y="{y(v):.1f}" width="6" height="{205-y(v):.1f}" fill="{DO}"/>'
    n = round((z - a) / buoc)
    for i in range(n + 1): b += ln(70, y(a + i * buoc), 80, y(a + i * buoc), M, 1.5) + t(84, y(a + i * buoc) + 4, f"{a+i*buoc:g}".replace("-", "−"), a="start", f=11)
    return svg(130, 234, b + t(28, 24, dv, f=13))
def song_dt():
    b = mt(20, 100, 370, 100) + t(372, 92, "x", a="end"); n = 72; X = lambda i: 30 + i * 4.3
    b += f'<polyline points="{" ".join(f"{X(i):.1f},{100-60*math.sin(i*2*math.pi/36):.1f}" for i in range(n+1))}" fill="none" stroke="{DO}" stroke-width="2.5"/>'
    b += f'<polyline points="{" ".join(f"{X(i)-22*math.sin(i*2*math.pi/36):.1f},{100+30*math.sin(i*2*math.pi/36):.1f}" for i in range(n+1))}" fill="none" stroke="{XA}" stroke-width="2.5"/>'
    for i in range(0, n + 1, 4):
        s = math.sin(i * 2 * math.pi / 36)
        if abs(s) > .2: b += ln(X(i), 100, X(i), 100 - 60 * s, DO, 1.2) + ln(X(i), 100, X(i) - 22 * s, 100 + 30 * s, XA, 1.2)
    return svg(380, 180, b + t(70, 32, "E", DO, f=16) + t(40, 146, "B", XA, f=16) + mt(300, 24, 360, 24, LA, 3) + t(292, 29, "v", LA, a="end", f=16))
def pho_dt(che=""):
    """Thang song dien tu theo buoc song giam dan."""
    T = ["Sóng vô tuyến", "Vi sóng", "Hồng ngoại", "Nhìn thấy", "Tử ngoại", "Tia X", "Tia gamma"]; C = ["#fecaca", "#fed7aa", "#fca5a5", "#86efac", "#c4b5fd", "#bfdbfe", "#cbd5e1"]; b = ""
    for i, (a, c) in enumerate(zip(T, C)):
        a = "?" if str(i) in che else a; b += o(8 + i * 76, 14, 76, 48, a.replace(" ", "/", 1) if a in (T[0], T[2], T[3]) else a, c, fs=12)
    return svg(548, 92, b + mt(540, 80, 12, 80) + t(274, 76, "bước sóng tăng dần", XAM, f=12))
def nguyen_tu(Z, N, vo=None):
    """Mo hinh hat nhan: Z proton (do, +), N neutron (xam)."""
    b = f'<circle cx="95" cy="95" r="84" fill="none" stroke="{XAM}" stroke-dasharray="4 4"/>'; n = Z + N; ds = []
    for i in range(n): r = 9.5 * math.sqrt(i) * .98; a = i * 2.39996; ds.append((95 + r * math.cos(a), 95 + r * math.sin(a)))
    p = 0
    for i, (x, y) in enumerate(ds):
        la = (i + 1) * Z // n > i * Z // n
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{"#f87171" if la else "#cbd5e1"}" stroke="{M}"/>' + (t(round(x, 1), round(y + 4, 1), "+", f=12) if la else "")
    for i in range(Z if vo is None else vo): a = 2 * math.pi * i / max(Z if vo is None else vo, 1) - .6; b += f'<circle cx="{95+84*math.cos(a):.1f}" cy="{95+84*math.sin(a):.1f}" r="6" fill="#60a5fa" stroke="{M}"/>' + t(round(95 + 84 * math.cos(a), 1), round(99 + 84 * math.sin(a), 1), "–", f=11)
    return svg(190, 190, b)
def tia_px(truong="tu", nhan=True):
    """Do lech tia alpha, beta-, gamma trong tu truong huong vao trong (hoac dien truong, ban duong ben trai)."""
    b = nen_b("vao", 240, 190, 30, 25, 36, "#93c5fd") if truong == "tu" else f'<rect x="22" y="30" width="10" height="110" fill="{DO}"/><rect x="208" y="30" width="10" height="110" fill="{XA}"/>' + t(27, 24, "+", DO, f=16) + t(213, 24, "–", XA, f=16)
    s = 1 if truong == "tu" else -1  # tu truong vao trong, hat di len: hat (+) lech trai
    b += f'<rect x="100" y="160" width="40" height="26" fill="#94a3b8" stroke="{M}"/>' + mt(120, 160, 120, 22, LA, 2.5)
    k = lambda x1, x2, y, c: f'<path d="M120 160Q120 {y+50} {x2} {y}" fill="none" stroke="{c}" stroke-width="2.5"/>' + dau(x2, y, math.degrees(math.atan2(-50, x2 - 120)), c)
    b += k(0, 120 - s * 42, 48, DO) + k(0, 120 + s * 78, 92, XA)
    ten = ("α", "β⁻", "γ") if nhan is True else nhan
    return svg(240, 190, b + t(120 - s * 52, 42, ten[0], DO, f=16) + t(120 + s * 74, 120, ten[1], XA, f=16) + t(132, 24, ten[2], LA, a="start", f=16))
def xilanh(cap=None, nhan="Khí", h=70, luc=""):
    """Xilanh nam ngang co pit-tong; h = chieu dai cot khi (20-140)."""
    b = f'<path d="M220 30H20V100H220" fill="none" stroke="{M}" stroke-width="4"/><rect x="22" y="32" width="{h}" height="66" fill="#bae6fd"/><rect x="{22+h}" y="32" width="14" height="66" fill="#94a3b8" stroke="{M}"/>' + ln(36 + h, 65, 250, 65, "#94a3b8", 8) + t(22 + h / 2, 70, nhan, f=13)
    if luc: b += mt(275, 48, 232, 48, DO, 3) + t(262, 40, luc, DO) if luc == "nén" else mt(232, 48, 275, 48, DO, 3) + t(256, 40, luc, DO)
    return svg(290, 122, b)
def khoi(*ds, mui=True):
    """So do khoi noi tiep bang mui ten."""
    b = ""; x = 8
    for i, s in enumerate(ds):
        b += o(x, 20, 112, 54, s, fs=12)
        if i < len(ds) - 1: b += mt(x + 114, 47, x + 140, 47)
        x += 142
    return svg(x - 22, 94, b)
def the_ba():
    """Su sap xep phan tu trong chat ran, long, khi."""
    import random; r = random.Random(4); b = ""; C = lambda x, y: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#60a5fa" stroke="{M}"/>'
    for i, n in enumerate("(1)(2)(3)"[j:j + 3] for j in (0, 3, 6)): b += f'<rect x="{10+120*i}" y="10" width="104" height="104" fill="#fff" stroke="{M}" stroke-width="2"/>' + t(62 + 120 * i, 134, n)
    for i in range(6):
        for j in range(4): b += C(21 + i * 16.5, 105 - j * 16)
    for i in range(6):
        for j in range(4): b += C(142 + i * 16 + r.uniform(-3, 3) + (j % 2) * 3, 104 - j * 17 + r.uniform(-3, 3))
    for p in ((270, 28), (322, 40), (290, 70), (340, 84), (265, 100), (310, 104)): b += C(*p) + mt(*p, p[0] + r.choice((-1, 1)) * 15, p[1] + r.choice((-1, 1)) * 12, DO, 1.3)
    return svg(366, 142, b)
def phan_hach():
    b = f'<circle cx="30" cy="80" r="7" fill="#cbd5e1" stroke="{M}"/>' + t(30, 62, "n") + mt(42, 80, 82, 80) + f'<circle cx="120" cy="80" r="32" fill="#fca5a5" stroke="{M}"/>' + t(120, 85, "²³⁵U")
    b += mt(158, 80, 200, 80, XAM, 3) + f'<circle cx="245" cy="42" r="23" fill="#fde68a" stroke="{M}"/><circle cx="245" cy="122" r="20" fill="#bbf7d0" stroke="{M}"/>' + t(245, 47, "X₁") + t(245, 127, "X₂")
    for y in (62, 82, 102): b += f'<circle cx="290" cy="{y}" r="6" fill="#cbd5e1" stroke="{M}"/>' + mt(298, y, 335, y + (y - 82) * .6)
    return svg(350, 156, b + t(325, 30, "2–3 n", f=12))
