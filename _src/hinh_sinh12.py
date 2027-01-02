"""Hinh ve (SVG) rieng cho Sinh hoc 12; goi trong noi dung bang {{H.ten(...)}}."""
import math
from hinh9 import svg, t, ln, mt, o, M, DO, XA
XL, CAM = "#15803d", "#b45309"
def luoi(nut, canh, w=560, h=260, rw=96, rh=34):
    """Luoi/chuoi thuc an, so do mui ten. nut: "A:x,y,Ten;..." (tam o, '/' xuong dong); canh: "A>B B>C"."""
    P = {}; b = ""
    for s in nut.split(";"):
        k, v = s.strip().split(":", 1); x, y, ten = v.split(",", 2); P[k] = (float(x), float(y), ten)
    for s in canh.split():
        a, c = s.split(">"); x1, y1, _ = P[a]; x2, y2, _ = P[c]; dx, dy = x2 - x1, y2 - y1
        def cat(): return min((rw / 2 + 3) / abs(dx) if dx else 9, (rh / 2 + 3) / abs(dy) if dy else 9)
        k = cat(); b += mt(x1 + dx * k, y1 + dy * k, x2 - dx * k, y2 - dy * k, "#475569", 2)
    return svg(w, h, b + "".join(o(x - rw / 2, y - rh / 2, rw, rh, ten, "#ecfdf5", fs=13) for x, y, ten in P.values()))
def thap(*bac):
    """Thap sinh thai: (ten, do rong 0..1, so ghi) tu bac 1 len."""
    n = len(bac); b = ""; mau = ["#86efac", "#fde68a", "#fdba74", "#fca5a5", "#c4b5fd"]
    for i, (ten, r, so) in enumerate(bac):
        y = 12 + 40 * (n - 1 - i); w = max(300 * r, 4)
        b += f'<rect x="{165-w/2:.1f}" y="{y}" width="{w:.1f}" height="38" fill="{mau[i]}" stroke="{M}"/>' + t(330, y + 17, ten, a="start", f=13) + t(330, y + 33, so, a="start", f=12, c="#475569")
    return svg(540, 20 + 40 * n, b)
def thap_tuoi(*ds):
    """Thap tuoi: (ten, [truoc ss, ss, sau ss]) nua be rong."""
    b = ""
    for j, (ten, r) in enumerate(ds):
        cx = 90 + 180 * j
        for i, (v, m) in enumerate(zip(r, ("#86efac", "#fde68a", "#cbd5e1"))): b += f'<rect x="{cx-v}" y="{100-40*i}" width="{2*v}" height="38" fill="{m}" stroke="{M}"/>'
        b += t(cx, 160, ten)
    return svg(180 * len(ds), 200, b + "".join(f'<rect x="{12+x}" y="176" width="14" height="14" fill="{m}" stroke="{M}"/>' + t(31 + x, 188, s, a="start", f=12) for x, m, s in ((0, "#86efac", "trước sinh sản"), (130, "#fde68a", "đang sinh sản"), (255, "#cbd5e1", "sau sinh sản"))))
def truc(w, h, x, y): return mt(50, h - 36, w - 12, h - 36, M, 2, o=1) + mt(50, h - 36, 50, 14, M, 2, o=1) + t(w - 14, h - 14, x, a="end", f=13) + t(60, 20, y, a="start", f=13)
def duong(ds, c, w=3, d=""): return '<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in ds) + f'" fill="none" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"
def chu_s(k=True):
    """Duong cong tang truong chu J va chu S."""
    J = [(50 + x, 224 - 8 * math.exp(x / 47)) for x in range(0, 148, 3)]; S = [(50 + x, 224 - 130 / (1 + 18 * math.exp(-x / 38))) for x in range(0, 380, 5)]
    return svg(470, 260, truc(470, 260, "Thời gian", "Số lượng cá thể") + ln(50, 94, 440, 94, "#64748b", 2, "6 4") + t(436, 86, "Sức chứa của môi trường (K)", "#64748b", "end", 12) + duong(J, DO) + duong(S, XA) + t(206, 46, "(1)", DO) + t(330, 116, "(2)", XA))
def gioi_han(a, b1, b2, c, ten="Nhiệt độ", dv="°C", chu=True):
    """Gioi han sinh thai: diem gay chet duoi a, khoang thuan loi b1-b2, diem gay chet tren c."""
    X = lambda v: 90 + (v - a) * 340 / (c - a); xo = (X(b1) + X(b2)) / 2
    ds = [(X(a) + i * (X(c) - X(a)) / 60) for i in range(61)]
    def y(x): return 224 - 150 * math.sin(math.pi / 2 * ((x - X(a)) / (xo - X(a)) if x < xo else (X(c) - x) / (X(c) - xo))) ** 1.5
    b = f'<rect x="{X(b1):.1f}" y="40" width="{X(b2)-X(b1):.1f}" height="184" fill="#dcfce7"/>' + truc(480, 260, "", "Mức độ sinh trưởng") + t(466, 260, f"{ten} ({dv})", a="end", f=12) + duong([(x, y(x)) for x in ds], XL)
    for v in (a, b1, b2, c): b += ln(X(v), 220, X(v), 228) + t(X(v), 244, str(v).replace(".", ","), f=13)
    if chu: b += t((X(b1) + X(b2)) / 2, 58, "Khoảng thuận lợi", XL, f=12)
    return svg(480, 268, b)
def cay(la, nhanh, w=420, h=230):
    """Cay phat sinh: la = "A,B,C" (ten loai, dat deu); nhanh = [(x1_i, x2_i, do cao 0..1)] gop dan; chi so moi = len(la)+k."""
    L = la.split(","); P = [(40 + i * (w - 80) / (len(L) - 1), 34) for i in range(len(L))]; b = "".join(t(x, 24, s, f=13) for (x, _), s in zip(P, L))
    for i, j, c in nhanh:
        y = 34 + c * (h - 60); (x1, y1), (x2, y2) = P[i], P[j]; b += ln(x1, y1, x1, y, XL, 3) + ln(x2, y2, x2, y, XL, 3) + ln(x1 - 1.5, y, x2 + 1.5, y, XL, 3); P.append(((x1 + x2) / 2, y))
    x, y = P[-1]; return svg(w, h, b + ln(x, y, x, h - 8, XL, 3))
def pho(ten, *cot):
    """Cac bang dien di: ten bang thang do; cot = (nhan, [kich thuoc...]) ; vi tri theo log."""
    hi, lo = math.log(ten[0]), math.log(ten[-1]); Y = lambda s: 52 + (hi - math.log(s)) / (hi - lo) * 150; b = f'<rect x="70" y="36" width="{80*len(cot)}" height="184" fill="#1e293b"/>'
    for s in ten: b += t(62, Y(s) + 4, str(s), a="end", f=12)
    for j, (n, ks) in enumerate(cot): b += t(110 + 80 * j, 26, n, f=13) + "".join(f'<rect x="{82+80*j}" y="{Y(s)-3:.1f}" width="56" height="6" rx="3" fill="#fdba74"/>' for s in ks)
    return svg(90 + 80 * len(cot), 230, b)
def operon(lactose):
    b = ln(10, 110, 570, 110, "#475569", 4); mau = ["#fde68a", "#fca5a5", "#c4b5fd", "#86efac", "#86efac", "#86efac"]
    for x, w, s, m in zip((20, 150, 220, 300, 385, 470), (70, 60, 60, 80, 80, 80), ("lacI", "P", "O", "lacZ", "lacY", "lacA"), mau): b += o(x, 94, w, 32, s, m)
    b += t(55, 148, "gene điều hoà", f=12) + t(180, 148, "vùng khởi động", f=12) + t(262, 166, "vùng vận hành", f=12) + t(425, 148, "các gene cấu trúc", f=12)
    if lactose: b += f'<ellipse cx="250" cy="40" rx="34" ry="17" fill="#fecaca" stroke="{DO}"/>' + t(250, 45, "R", DO) + f'<rect x="270" y="20" width="14" height="14" fill="#38bdf8" stroke="{M}"/>' + t(296, 32, "allolactose (gắn vào protein ức chế)", "#0369a1", "start", 12) + f'<ellipse cx="178" cy="82" rx="30" ry="15" fill="#bbf7d0" stroke="{XL}"/>' + t(178, 87, "RNA pol", XL, f=11) + mt(300, 76, 550, 76, XL, 3) + t(425, 68, "phiên mã", XL, f=12)
    else: b += f'<ellipse cx="250" cy="84" rx="34" ry="17" fill="#fecaca" stroke="{DO}"/>' + t(250, 89, "R", DO) + t(290, 62, "protein ức chế bám vào O", DO, "start", 12) + f'<ellipse cx="160" cy="36" rx="38" ry="16" fill="#bbf7d0" stroke="{XL}"/>' + t(160, 41, "RNA pol", XL, f=12) + t(430, 84, "không phiên mã", DO, f=13)
    return svg(580, 176, b)
def chac():
    """Chac tai ban: mot phia, tren = mach dan dau? (de hoc sinh xac dinh)."""
    b = duong([(20, 110), (190, 110), (270, 50), (520, 50)], XA, 4) + duong([(20, 130), (190, 130), (270, 190), (520, 190)], XA, 4)
    b += mt(500, 68, 285, 68, DO, 4, o=1) + "".join(mt(x, 172, x + 62, 172, DO, 4, o=1) for x in (285, 365, 445))
    b += t(20, 100, "5’", XA) + t(20, 152, "3’", XA) + t(536, 55, "3’", XA) + t(536, 195, "5’", XA) + t(516, 73, "5’", DO) + t(276, 88, "3’", DO) + t(275, 168, "5’", DO) + t(516, 168, "3’", DO)
    b += t(395, 92, "mạch (1)", DO, f=13) + t(395, 156, "mạch (2)", DO, f=13) + mt(190, 36, 90, 36, "#64748b", 2, o=1) + t(140, 26, "chiều mở chạc", "#64748b", f=12)
    return svg(560, 210, b)
def cot(ten_y, *ds, w=440):
    """Bieu do cot: (nhan, gia tri, [mau])."""
    mx = max(d[1] for d in ds); n = len(ds); k = (w - 90) / n; b = truc(w, 250, "", ten_y)
    for i, d in enumerate(ds):
        h = 150 * d[1] / mx; x = 62 + k * i; b += f'<rect x="{x:.1f}" y="{214-h:.1f}" width="{k*.66:.1f}" height="{h:.1f}" fill="{d[2] if len(d) > 2 else "#93c5fd"}" stroke="{M}"/>' + t(x + k * .33, 208 - h, str(d[1]).replace(".", ","), f=12) + t(x + k * .33, 232, d[0], f=12)
    return svg(w, 250, b)
