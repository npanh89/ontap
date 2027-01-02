"""Hinh ve dung cho cac bai Hoa hoc 11 (dung chung khung svg, bang, mui ten voi hinh9)."""
import math, re
from hinh9 import *
from hinh9 import M, svg, t, ln, mt, o, bang
MC = {"O": "#1d4ed8", "N": "#b91c1c"}
def _tx(x, y, s, a="start", f=17, c=M):
    """Chu co chi so duoi: CH3 -> CH₃; dau ^ cho dien tich."""
    s = re.sub(r"(?<=[A-Za-z)\]])(\d+)", r'<tspan dy="4" font-size="12">\1</tspan><tspan dy="-4">&#8203;</tspan>', s)
    return t(x, y, s, c, a, f)
def _rong(s): return sum({"C": 12, "H": 12.5, "O": 13.5, "N": 12.5, "I": 5}.get(c, 7 if c.isdigit() else 10) for c in s)
def ct2(s):
    """Cong thuc cau tao: hang cach nhau '/', o cach nhau dau cach; '-' '=' '#' lien ket ngang, '|' '"' lien ket doc, '.' o trong."""
    H = [h.split() for h in s.split("/")]; n = max(map(len, H)); LK = {"-", "=", "#"}
    W = [max([24 if c in LK else 12 if c in ('|', '"', '.') else _rong(c) + 2 for h in H if k < len(h) for c in [h[k]]]) for k in range(n)]
    # o duoi nhanh khong lam gian cot neu ben phai con trong
    for k in range(n):
        g = [(j, h[k]) for j, h in enumerate(H) if k < len(h) and h[k] not in LK | {'|', '"', '.'}]
        chinh = [c for j, c in g if k + 1 < len(H[j]) and H[j][k + 1] in LK]
        if chinh: W[k] = max(_rong(c) + 2 for c in chinh)
    X = [14]; [X.append(X[-1] + w) for w in W]; b = ""; xm = X[-1]
    for j, h in enumerate(H):
        y = 24 + 26 * j
        for k, c in enumerate(h):
            x = X[k]; a, z = x + 2, x + W[k] - 3
            if c == "-": b += ln(a, y - 6, z, y - 6)
            elif c == "=": b += ln(a, y - 9, z, y - 9) + ln(a, y - 3, z, y - 3)
            elif c == "#": b += ln(a, y - 11, z, y - 11) + ln(a, y - 6, z, y - 6) + ln(a, y - 1, z, y - 1)
            elif c == "|": b += ln(x + 6, y - 16, x + 6, y + 4)
            elif c == '"': b += ln(x + 3, y - 16, x + 3, y + 4) + ln(x + 9, y - 16, x + 9, y + 4)
            elif c != ".": b += _tx(x, y, c); xm = max(xm, x + _rong(c))
    return svg(int(xm + 16), 26 * len(H) + 14, b)
def _vong(cx, cy, R=34, thom=True):
    P = [(cx + R * math.sin(math.pi / 3 * i), cy - R * math.cos(math.pi / 3 * i)) for i in range(6)]
    b = "".join(ln(*P[i], *P[(i + 1) % 6]) for i in range(6))
    if thom:
        for i in (1, 3, 5):
            (x1, y1), (x2, y2) = P[i], P[(i + 1) % 6]; k = .8
            q = lambda x, y: (cx + (x - cx) * k, cy + (y - cy) * k)
            a, c = q(x1, y1), q(x2, y2); m = .1
            b += ln(a[0] + (c[0] - a[0]) * m, a[1] + (c[1] - a[1]) * m, c[0] - (c[0] - a[0]) * m, c[1] - (c[1] - a[1]) * m)
    return b, P
def benz(s="", ten="", thom=True):
    """Vong benzene; s = '1:CH3;4:NO2' (vi tri 1 o dinh tren, danh so theo chieu kim dong ho)."""
    N = [x.split(":") for x in s.split(";") if x]; wr = max([_rong(c) for _, c in N] + [10]) + 30
    cx, cy = 34 + wr, 78; b, P = _vong(cx, cy, 34, thom)
    for v, c in N:
        i = int(v) - 1; x, y = P[i]; d = ((x - cx) / 34, (y - cy) / 34); X, Y = x + d[0] * 20, y + d[1] * 20; b += ln(x, y, X, Y)
        a = "start" if d[0] > .1 else "end" if d[0] < -.1 else "start"
        X += 3 if d[0] > .1 else -3 if d[0] < -.1 else -6
        b += _tx(X, Y + (6 if abs(d[0]) > .1 else -4 if d[1] < 0 else 16), c, a)
    if ten: b += t(cx, 168, ten, f=14)
    return svg(int(2 * cx), 180 if ten else 156, b)
def cis(a, b, c, d, ten=""):
    """Alkene aC(b)=C(c)d: a tren trai, b duoi trai, c tren phai, d duoi phai."""
    s = ln(104, 57, 136, 57) + ln(104, 63, 136, 63) + _tx(90, 66, "C") + _tx(138, 66, "C") + ln(88, 52, 70, 34) + ln(88, 68, 70, 86) + ln(152, 52, 170, 34) + ln(152, 68, 170, 86)
    s += _tx(66, 34, a, "end") + _tx(66, 98, b, "end") + _tx(174, 34, c) + _tx(174, 98, d)
    return svg(240, 128 if ten else 112, s + (t(120, 122, ten) if ten else ""))
def zig(n, doi="", nhanh="", ten=""):
    """Cong thuc khung phan tu: n nguyen tu C tren mach chinh; doi = '1' lien ket doi tu C1 ('1#' la ba); nhanh = '2:;3:OH;4:=O'."""
    P = [(40 + 34 * i, 70 if i % 2 == 0 else 50) for i in range(n)]; b = "".join(ln(*P[i], *P[i + 1]) for i in range(n - 1))
    for d in [x for x in doi.split(";") if x]:
        i = int(d) - 1; (x1, y1), (x2, y2) = P[i], P[i + 1]; b += ln(x1 + 5, y1 + (7 if y1 > y2 else 7) - (2 if y1 > y2 else -2), x2 - 5, y2 + 7 - (-2 if y1 > y2 else 2))
    for z in [x for x in nhanh.split(";") if x]:
        v, c = z.split(":"); i = int(v) - 1; x, y = P[i]; u = -1 if i % 2 else 1
        cuoi = i == n - 1 and c and not c.startswith("!"); c = c.lstrip("!")
        if cuoi and not c.startswith("="): b += ln(x, y, x + 24, y + (14 if i % 2 else -14)) + _tx(x + 27, y + (20 if i % 2 else -10), c); continue
        b += ln(x - 3, y, x - 3, y + 24 * u) + ln(x + 3, y, x + 3, y + 24 * u) if c.startswith("=") else ln(x, y, x, y + 24 * u)
        if c: b += _tx(x - 6, y + (40 if u > 0 else -28), c.lstrip("="))
    return svg(int(40 + 34 * n + 40), 130 if ten else 116, b + (t((40 + 34 * n + 40) / 2, 126, ten) if ten else ""))
def _truc(w, h, tx, ty): return mt(50, h - 40, w - 12, h - 40) + mt(50, h - 40, 50, 14) + t(w - 14, h - 14, tx, a="end", f=13) + t(56, 18, ty, a="start", f=13)
def duong(ds, tx="thời gian", ty="", vach="", w=340, h=220, nhan=""):
    """Duong cong; ds = 'nhan,mau,dau,cuoi,k;...': y di tu dau -> cuoi (0..1) theo ham mu; vach = vi tri 0..1 ve net dut."""
    b = _truc(w, h, tx, ty); X = lambda u: 50 + u * (w - 110); Y = lambda v: h - 40 - v * (h - 75)
    for d in ds.split(";"):
        n, c, a, e, k = d.split(","); a, e, k = float(a), float(e), float(k)
        q = " ".join(f"{X(i / 60):.1f},{Y(e + (a - e) * math.exp(-k * i / 60)):.1f}" for i in range(61))
        b += f'<polyline points="{q}" fill="none" stroke="{c}" stroke-width="3"/>' + t(X(1) + 4, Y(e) + 5, n, c, "start", 13)
    if vach: b += ln(X(float(vach)), h - 40, X(float(vach)), 30, "#64748b", 1.5, "5 4") + t(X(float(vach)), h - 24, nhan or "t₁", f=13)
    return svg(w, h, b)
def pho_ms(s, xmax=100, buoc=10, w=360, h=210):
    """Pho khoi luong: 'm/z,cuong do(%);...'"""
    b = _truc(w, h, "m/z", "Cường độ tương đối (%)"); X = lambda v: 50 + v / xmax * (w - 90)
    for v in range(0, xmax + 1, buoc): b += t(X(v), h - 24, v, f=11) + ln(X(v), h - 40, X(v), h - 36)
    for p in s.split(";"):
        m, i = map(float, p.split(",")); y = h - 40 - i / 100 * (h - 82); b += ln(X(m), h - 40, X(m), y, "#b91c1c", 3) + t(X(m), y - 5, f"{m:g}", "#b91c1c", f=12)
    return svg(w, h, b)
def pho_ir(s, w=400, h=220):
    """Pho hong ngoai: 'so song,do sau 0..1,do rong;...' (ve mo phong)."""
    L = [tuple(map(float, p.split(","))) for p in s.split(";")]; X = lambda v: 50 + (4000 - v) / 3500 * (w - 70); b = _truc(w, h, "Số sóng (cm⁻¹)", "Độ truyền qua (%)")
    q = " ".join(f"{X(v):.1f},{36 + (h - 90) * min(.97, sum(d * math.exp(-((v - m) / r) ** 2) for m, d, r in L)):.1f}" for v in range(4000, 499, -10))
    b += f'<polyline points="{q}" fill="none" stroke="#1d4ed8" stroke-width="2"/>'
    for v in range(4000, 499, -500): b += t(X(v), h - 25, v, f=10) + ln(X(v), h - 40, X(v), h - 36)
    for m, d, r in L:
        if d >= .6: b += t(X(m), 36 + (h - 90) * min(.97, d) + 15, f"{m:g}", "#b91c1c", f=12)
    return svg(w, h, b)
def chung_cat():
    b = f'<path d="M62 92 L62 138 A34 34 0 1 0 90 138 L90 92 Z" fill="#fff" stroke="{M}" stroke-width="2"/><path d="M44 172 A34 34 0 0 0 108 172 Z" fill="#fca5a5"/>'
    b += ln(76, 40, 76, 120, "#b91c1c", 3) + ln(90, 100, 130, 108) + ln(90, 110, 130, 118) + f'<path d="M130 96 L270 126 L266 148 L126 118 Z" fill="#e0f2fe" stroke="{M}" stroke-width="2"/>' + ln(130, 110, 300, 146) + ln(128, 104, 300, 140)
    b += mt(250, 185, 250, 146, "#0369a1") + t(250, 200, "nước vào", "#0369a1", f=12) + mt(150, 100, 150, 70, "#0369a1") + t(150, 62, "nước ra", "#0369a1", f=12)
    b += f'<path d="M296 160 L316 160 L316 176 L338 214 L274 214 L296 176 Z" fill="#fff" stroke="{M}" stroke-width="2"/><path d="M281 202 L331 202 L338 214 L274 214 Z" fill="#fde68a"/>'
    b += f'<path d="M68 222 Q60 205 76 192 Q92 205 84 222 Z" fill="#f97316"/>' + t(76, 32, "(1)", f=14) + t(30, 150, "(2)") + t(205, 98, "(3)") + t(356, 200, "(4)")
    return svg(380, 232, b)
def pheu_chiet(tren="Lớp (1)", duoi="Lớp (2)"):
    b = f'<path d="M70 40 L110 40 L110 52 Q140 90 96 150 L96 190 L84 190 L84 150 Q40 90 70 52 Z" fill="#fff" stroke="{M}" stroke-width="2"/><path d="M62 72 Q58 90 65 108 L115 108 Q122 90 118 72 Z" fill="#fde68a"/><path d="M65 108 Q72 130 84 150 L96 150 Q108 130 115 108 Z" fill="#7dd3fc"/>'
    b += f'<rect x="80" y="26" width="20" height="14" rx="3" fill="#cbd5e1" stroke="{M}" stroke-width="2"/><rect x="74" y="160" width="32" height="8" fill="#94a3b8" stroke="{M}" stroke-width="1.5"/>'
    b += ln(120, 88, 160, 88, M, 1.5) + t(166, 93, tren, a="start") + ln(104, 128, 160, 128, M, 1.5) + t(166, 133, duoi, a="start") + ln(106, 164, 160, 164, M, 1.5) + t(166, 169, "Khóa", a="start")
    return svg(270, 205, b)
def sac_ki():
    b = ""
    for i, (x, v) in enumerate([(70, [("#a855f7", 50, 12)]), (180, [("#eab308", 110, 10), ("#2563eb", 70, 10)]), (290, [("#eab308", 160, 10), ("#2563eb", 90, 10)])]):
        b += f'<path d="M{x-16} 24 L{x-16} 180 L{x-4} 192 L{x-4} 206 L{x+4} 206 L{x+4} 192 L{x+16} 180 L{x+16} 24" fill="#f1f5f9" stroke="{M}" stroke-width="2"/>' + "".join(f'<rect x="{x-15}" y="{y}" width="30" height="{k}" fill="{c}"/>' for c, y, k in v) + t(x, 226, f"({i + 1})")
    return svg(360, 236, b + mt(105, 110, 145, 110) + mt(215, 110, 255, 110) + t(312, 170, "X", a="start") + t(312, 100, "Y", a="start"))
