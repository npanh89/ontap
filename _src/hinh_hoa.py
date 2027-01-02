"""Hinh ve cho Hoa hoc lop 10 (dung trong {{...}}); cac ham chung (svg, t, ln, bang, ct, do_thi...) lay tu hinh9."""
import math
from hinh9 import M, svg, t, ln, mt, bang, ct, do_thi, DO, XA

def enthalpy(dau, cuoi, toa=True, dh="ΔH", giua=""):
    """Gian do enthalpy hai muc: toa nhiet (dau cao, cuoi thap) hoac thu nhiet."""
    y1, y2 = (50, 165) if toa else (165, 50); W = 430; c = DO if toa else XA
    b = mt(45, 205, 45, 18) + t(20, 24, "H", f=15) + ln(45, 205, W - 10, 205)
    b += ln(65, y1, 205, y1, M, 3) + t(135, y1 - 10, dau, f=13) + ln(255, y2, W - 20, y2, M, 3) + t((255 + W - 20) / 2, y2 + (22 if toa else -10), cuoi, f=13)
    b += ln(205, y1, 320, y1, "#94a3b8", 1.5, "4 4") + mt(290, y1, 290, y2, c, 2.5) + t(300, (y1 + y2) / 2 + 5, dh, c, "start", 14)
    return svg(W, 215, b + (t(W / 2, 198, giua, "#475569", f=12) if giua else ""))

def bohr(z, lop, ten="", hoi=False):
    """Mo hinh nguyen tu theo lop electron: lop = [2, 8, 1]."""
    n = len(lop); R = 30 + 24 * n; c = R + 8; b = f'<circle cx="{c}" cy="{c}" r="20" fill="#fecaca" stroke="{DO}" stroke-width="2"/>' + t(c, c + 5, "+?" if hoi else f"+{z}", DO, f=14)
    for i, e in enumerate(lop):
        r = 30 + 24 * (i + 1) - 6; b += f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="#94a3b8" stroke-width="1.5"/>'
        for k in range(e):
            a = 2 * math.pi * k / e - math.pi / 2 + i * .3; b += f'<circle cx="{c + r * math.cos(a):.1f}" cy="{c + r * math.sin(a):.1f}" r="5" fill="{XA}"/>'
    return svg(2 * c, 2 * c + (22 if ten else 0), b + (t(c, 2 * c + 12, ten, f=13) if ten else ""))

def o_ao(s):
    """Cau hinh theo o orbital: "1s:2 2s:2 2p:1,1,0" (2 cap mui ten, 1 mot mui ten len, 0 o trong; 'u' = hai mui ten cung chieu, 'd' = mot mui ten xuong)."""
    x, b = 10, ""
    for p in s.split():
        ten, e = p.split(":"); es = e.split(","); b += t(x + 15 * len(es), 62, ten, f=14)
        for k in es:
            b += f'<rect x="{x}" y="10" width="30" height="34" fill="#f0f9ff" stroke="{M}" stroke-width="1.5"/>'
            for dx, len_ in {"0": [], "1": [(15, 1)], "2": [(10, 1), (20, 0)], "u": [(10, 1), (20, 1)], "d": [(15, 0)]}[k]:
                b += mt(x + dx, 38, x + dx, 15, DO) if len_ else mt(x + dx, 16, x + dx, 39, XA)
            x += 30
        x += 14
    return svg(x, 70, b)

def obitan():
    """Hinh dang orbital s va ba orbital p."""
    def truc(x): return mt(x, 130, x, 14, "#94a3b8", 1.5) + mt(x - 50, 75, x + 52, 75, "#94a3b8", 1.5) + mt(x + 26, 49, x - 30, 105, "#94a3b8", 1.5) + t(x + 10, 20, "z", "#64748b", f=12) + t(x + 54, 92, "y", "#64748b", f=12) + t(x - 38, 112, "x", "#64748b", f=12)
    el = lambda x, y, rx, ry, g=0: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({g} {x} {y})" fill="#60a5fa" fill-opacity=".65" stroke="{XA}"/>'
    b = truc(65) + el(65, 75, 26, 26) + truc(190) + el(207, 58, 20, 12, -45) + el(173, 92, 20, 12, -45) + truc(315) + el(291, 75, 23, 13) + el(339, 75, 23, 13) + truc(440) + el(440, 51, 13, 23) + el(440, 99, 13, 23)
    return svg(505, 165, b + "".join(t(x, 155, s, f=14) for x, s in ((65, "AO s"), (190, "AO pₓ"), (315, "AO p_y".replace("_y", "ᵧ")), (440, "AO p𝓏".replace("𝓏", "z")))))

def o_nt(z, kh, ten, m, da="", ch=""):
    """O nguyen to trong bang tuan hoan."""
    b = f'<rect x="8" y="8" width="174" height="134" rx="8" fill="#ecfeff" stroke="{M}" stroke-width="2"/>' + t(20, 34, z, DO, "start", 18) + t(170, 32, m, M, "end", 14) + t(95, 78, kh, XA, f=38) + t(95, 102, ten, f=14)
    return svg(190, 150, b + (t(20, 130, da, "#475569", "start", 12) if da else "") + (t(170, 130, ch, "#475569", "end", 12) if ch else ""))

def lewis(nt, lk, ngoai=""):
    """Cong thuc Lewis. nt: "O:0,0:LTB" (ki hieu : x,y theo o : phia co cap electron rieng L R T B, chu thuong = 1 electron); lk: "0-1 0=2 1#3"; ngoai: dien tich ngoai ngoac."""
    A = []
    for a in nt.split():
        k, xy, *r = a.split(":"); x, y = map(float, xy.split(",")); A.append((k, x, y, r[0] if r else ""))
    K = 52; x0 = min(a[1] for a in A); y0 = min(a[2] for a in A); X = [38 + (a[1] - x0) * K for a in A]; Y = [36 + (a[2] - y0) * K for a in A]; b = ""
    for l in lk.split():
        i = next(j for j, c in enumerate(l) if c in "-=#"); p, q, n = int(l[:i]), int(l[i+1:]), "-=#".index(l[i]) + 1
        d = math.hypot(X[q] - X[p], Y[q] - Y[p]); ux, uy = (X[q] - X[p]) / d, (Y[q] - Y[p]) / d
        for k in range(n):
            s = (k - (n - 1) / 2) * 6; b += ln(X[p] + ux * 15 - uy * s, Y[p] + uy * 15 + ux * s, X[q] - ux * 15 - uy * s, Y[q] - uy * 15 + ux * s, M, 2)
    cham = lambda x, y: f'<circle cx="{x}" cy="{y}" r="2.6" fill="{DO}"/>'
    for (k, _, _, r), x, y in zip(A, X, Y):
        rong = 15 if len(k) < 2 else 18
        b += t(x, y + 7, k, f=20)
        for c in r:
            dx, dy = dict(L=(-rong, 0), R=(rong, 0), T=(0, -15), B=(0, 15))[c.upper()]
            o = [(0, 0)] if c.islower() else ([(0, -4), (0, 4)] if dx else [(-4, 0), (4, 0)])
            b += "".join(cham(x + dx + p, y + dy + q) for p, q in o)
    W, H = max(X) + 38, max(Y) + 36
    if ngoai:
        b += f'<path d="M14 6H8V{H-6}H14M{W-14} 6H{W-8}V{H-6}H{W-14}" fill="none" stroke="{M}" stroke-width="2"/>' + t(W - 2, 16, ngoai, a="start", f=16); W += 26
    return svg(round(W), round(H), b)

def lk_hydro():
    """Chuoi phan tu nuoc noi bang lien ket hydrogen."""
    b = ""
    for i in range(3):
        x = 50 + i * 130; b += t(x, 62, "O", DO, f=20) + ln(x + 12, 55, x + 38, 55) + t(x + 48, 62, "H", f=18) + ln(x, 68, x, 86) + t(x, 104, "H", f=18)
        if i < 2: b += ln(x + 60, 55, x + 116, 55, XA, 2.5, "3 5")
        b += t(x - 2, 40, "δ−", "#64748b", f=12) + t(x + 48, 40, "δ+", "#64748b", f=12)
    return svg(380, 130, b + t(190, 124, "Nét đứt: liên kết hydrogen", XA, f=12))

def mang_nacl():
    """Mot mat cua tinh the NaCl."""
    b = ""
    for i in range(4):
        for j in range(3):
            na = (i + j) % 2; x, y = 45 + 56 * i, 40 + 52 * j
            if i < 3: b = ln(x, y, x + 56, y, "#94a3b8") + b
            if j < 2: b = ln(x, y, x, y + 52, "#94a3b8") + b
            b += f'<circle cx="{x}" cy="{y}" r="{15 if na else 22}" fill="{"#fde68a" if na else "#86efac"}" stroke="{M}"/>' + t(x, y + 5, "Na⁺" if na else "Cl⁻", f=12)
    return svg(260, 185, b)

def nong_do(duong, oy="Nồng độ (M)", ox="Thời gian", ky=""):
    """Do thi dinh tinh theo thoi gian. duong = [(mau, nhan, y_dau, y_cuoi, k)] y tu 0 den 1, k: do nhanh."""
    b = mt(50, 190, 50, 16) + mt(50, 190, 380, 190) + t(58, 20, oy, a="start", f=12) + t(372, 208, ox, a="end", f=12)
    for c, nh, a, z, k in duong:
        p = [(50 + 300 * i / 40, 185 - 150 * (z + (a - z) * math.exp(-k * i / 40))) for i in range(41)]
        b += '<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + f'" fill="none" stroke="{c}" stroke-width="2.5"/>' + t(354, p[-1][1] + 5, nh, c, "start", 13)
    return svg(430, 214, b)
