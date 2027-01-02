"""Hinh rieng cua Hoa 12: pin dien hoa, binh dien phan, phuc chat, mang tinh the kim loai."""
import math
from hinh9 import svg, t, ln, mt, dau, M, DO
XA = "#2563eb"
def _coc(x, y, w, h, mau): return f'<path d="M{x} {y+18}H{x+w}V{y+h}H{x}Z" fill="{mau}"/><path d="M{x} {y}V{y+h}H{x+w}V{y}" fill="none" stroke="{M}" stroke-width="2"/>'
def _thanh(x, y, h, mau): return f'<rect x="{x-7}" y="{y}" width="14" height="{h}" fill="{mau}" stroke="{M}" stroke-width="1.5"/>'
def pin(a, c, da, dc, ma="#94a3b8", mc="#ea580c", sa="#e0f2fe", sc="#bae6fd", nhan=True, von="V"):
    """Pin dien hoa: a, c la kim loam anode, cathode (ben trai am, ben phai duong); da, dc dung dich."""
    b = _coc(30, 110, 110, 100, sa) + _coc(220, 110, 110, 100, sc) + _thanh(70, 70, 110, ma) + _thanh(290, 70, 110, mc)
    b += f'<path d="M115 175V95H245V175" fill="none" stroke="#cbd5e1" stroke-width="14"/><path d="M108 175V88H252V175M122 175V102H238V175" fill="none" stroke="{M}" stroke-width="1.5"/>' + t(180, 84, "cầu muối", f=12)
    b += ln(70, 70, 70, 35) + ln(70, 35, 165, 35) + ln(195, 35, 290, 35) + ln(290, 35, 290, 70) + f'<circle cx="180" cy="35" r="15" fill="#fff" stroke="{M}" stroke-width="2"/>' + t(180, 40, von)
    b += t(48, 90, a) + t(313, 90, c) + t(85, 228, da, f=13) + t(275, 228, dc, f=13)
    if nhan: b += t(56, 62, "–", DO, f=20) + t(306, 62, "+", DO, f=20)
    return svg(360, 238, b)
def dien_phan(dd, ca="cathode (–)", an="anode (+)", mc="#64748b", ma="#64748b", mau="#e0f2fe", k1="", k2="", ngan=False):
    """Binh dien phan: cathode ben trai noi cuc am, anode ben phai noi cuc duong; k1, k2 la chu canh dien cuc."""
    b = _coc(70, 100, 200, 110, mau) + _thanh(115, 75, 110, mc) + _thanh(225, 75, 110, ma)
    b += ln(115, 75, 115, 35) + ln(115, 35, 158, 35) + ln(182, 35, 225, 35) + ln(225, 35, 225, 75) + ln(158, 27, 158, 43, M, 4) + ln(182, 20, 182, 50) + t(148, 24, "–", DO, f=18) + t(194, 24, "+", DO, f=18)
    b += t(100, 66, ca, a="end", f=12) + t(240, 66, an, a="start", f=12) + t(170, 228, dd, f=13)
    if ngan: b += ln(170, 105, 170, 208, "#7c3aed", 2, "5 4")
    if k1: b += t(62, 150, k1, a="end", f=12)
    if k2: b += t(278, 150, k2, a="start", f=12)
    return svg(340, 238, b)
def phuc(m, L, dang="bd"):
    """Phuc chat: m nguyen tu trung tam, L danh sach phoi tu (chuoi cach nhau dau phay), dang bd | td | vp."""
    L = L.split(","); cx, cy = 130, 105
    P = dict(bd=[(0, -75), (0, 75), (-80, 28), (80, -28), (-60, -32), (60, 32)], vp=[(-65, -45), (65, -45), (65, 45), (-65, 45)], td=[(0, -78), (-75, 38), (75, 38), (10, 72)])[dang]
    L = (L * 6)[:len(P)]; b = ""
    if dang == "bd": b += "".join(ln(cx + P[i][0], cy + P[i][1], cx + P[j][0], cy + P[j][1], "#cbd5e1", 1, "4 3") for i, j in ((2, 4), (4, 3), (3, 5), (5, 2)))
    if dang == "vp": b += "".join(ln(cx + P[i][0], cy + P[i][1], cx + P[(i+1) % 4][0], cy + P[(i+1) % 4][1], "#cbd5e1", 1, "4 3") for i in range(4))
    for (x, y), l in zip(P, L):
        b += ln(cx, cy, cx + x * .8, cy + y * .8) + f'<circle cx="{cx+x}" cy="{cy+y}" r="17" fill="#dbeafe" stroke="{XA}" stroke-width="1.5"/>' + t(cx + x, cy + y + 4, l, f=12)
    b += f'<circle cx="{cx}" cy="{cy}" r="18" fill="#fecaca" stroke="{DO}" stroke-width="1.5"/>' + t(cx, cy + 5, m, f=13)
    return svg(260, 212, b)
def mang(*ds):
    """O mang: tk lap phuong tam khoi, tm lap phuong tam mat."""
    b = ""
    for n, kieu in enumerate(ds):
        x0 = 30 + n * 190; f = lambda x, y, z: (x0 + 90 * x + 34 * y, 140 - 90 * z - 26 * y)
        E = [((a, b_, c), (a2, b2, c2)) for a in (0, 1) for b_ in (0, 1) for c in (0, 1) for a2, b2, c2 in ((1, b_, c), (a, 1, c), (a, b_, 1)) if (a2, b2, c2) != (a, b_, c)]
        b += "".join(ln(*f(*p), *f(*q), "#64748b", 1.5) for p, q in E)
        N = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
        G = [(.5, .5, .5)] if kieu == "tk" else [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
        if kieu == "tk": b += "".join(ln(*f(*p), *f(.5, .5, .5), "#cbd5e1", 1, "3 3") for p in N)
        for p, c in [(p, "#93c5fd") for p in N] + [(p, "#fca5a5") for p in G]: x, y = f(*p); b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{c}" stroke="{M}"/>'
        b += t(x0 + 62, 170, "tâm khối" if kieu == "tk" else "tâm mặt", f=13)
    return svg(190 * len(ds), 180, b)
