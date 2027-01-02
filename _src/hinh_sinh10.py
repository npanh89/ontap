"""Hinh ve cho Sinh hoc 10."""
import math
from hinh9 import *
def _so(x, y, s, x2=None, y2=None):
    """Nhan so trong vong tron, co duong chi toi (x2, y2)."""
    return (ln(x, y, x2, y2, "#475569", 1.5) if x2 is not None else "") + f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="{M}" stroke-width="1.5"/>' + t(x, y + 5, s, f=13)
def chu_ki(nhan=("G1", "S", "G2", "M"), ty=(40, 30, 18, 12)):
    """Vong chu ki te bao, chieu kim dong ho."""
    b = ""; g = -90; C = ["#bae6fd", "#fde68a", "#bbf7d0", "#fecaca"]
    for n, k, c in zip(nhan, ty, C):
        h = g + k * 3.6; p = lambda a, r: f"{150 + r * math.cos(math.radians(a)):.1f} {125 + r * math.sin(math.radians(a)):.1f}"
        b += f'<path d="M{p(g, 100)}A100 100 0 {int(k > 50)} 1 {p(h, 100)}L{p(h, 48)}A48 48 0 {int(k > 50)} 0 {p(g, 48)}Z" fill="{c}" stroke="{M}" stroke-width="1.5"/>'
        m = math.radians((g + h) / 2); b += t(150 + 74 * math.cos(m), 130 + 74 * math.sin(m), n, f=16); g = h
    return svg(300, 245, b + t(150, 122, "Chu kì", f=13) + t(150, 138, "tế bào", f=13) + mt(206, 12, 240, 32, "#475569"))
def duong(ds, tx="", ty="", nhan="", w=360, h=220, vx="", vy=""):
    """Do thi cong tron. ds: list cac duong, moi duong la "x,y x,y ..." (0-100). nhan: "x,y,chu;..." ; vx, vy: "x:chu;..." vach chia truc."""
    X = lambda a: 52 + a * (w - 80) / 100; Y = lambda a: h - 42 - a * (h - 70) / 100; b = mt(52, h - 42, w - 8, h - 42) + mt(52, h - 42, 52, 10)
    for i, s in enumerate(ds):
        P = [tuple(map(float, p.split(","))) for p in s.split()]; Q = [P[0]] + P + [P[-1]]; d = f"M{X(P[0][0]):.1f} {Y(P[0][1]):.1f}"
        for k in range(1, len(Q) - 2):
            p0, p1, p2, p3 = Q[k-1:k+3]; f = lambda a, e, c, s: a + s * (c - e) / 8
            d += f"C{X(f(p1[0], p0[0], p2[0], 1)):.1f} {Y(f(p1[1], p0[1], p2[1], 1)):.1f} {X(f(p2[0], p1[0], p3[0], -1)):.1f} {Y(f(p2[1], p1[1], p3[1], -1)):.1f} {X(p2[0]):.1f} {Y(p2[1]):.1f}"
        b += f'<path d="{d}" fill="none" stroke="{[DO, XA, "#15803d"][i % 3]}" stroke-width="3"/>'
    for s in filter(None, nhan.split(";")): x, y, c = s.split(",", 2); b += t(X(float(x)), Y(float(y)), c, f=13)
    for s in filter(None, vx.split(";")): x, c = s.split(":"); b += ln(X(float(x)), h - 46, X(float(x)), h - 38) + t(X(float(x)), h - 24, c, f=12)
    for s in filter(None, vy.split(";")): y, c = s.split(":"); b += ln(48, Y(float(y)), 56, Y(float(y))) + t(44, Y(float(y)) + 4, c, a="end", f=12)
    return svg(w, h, b + t((w + 40) / 2, h - 6, tx, "#475569", f=12) + f'<text x="13" y="{h / 2 - 10}" transform="rotate(-90 13 {h / 2 - 10})" text-anchor="middle" font-size="12" font-weight="600" fill="#475569">{ty}</text>')
def sinh_truong(so=True):
    """Duong cong sinh truong nuoi cay khong lien tuc; so: ghi (1)-(4) thay ten pha."""
    N = ["(1)", "(2)", "(3)", "(4)"] if so else ["Tiềm phát", "Lũy thừa", "Cân bằng", "Suy vong"]
    return duong(["0,12 8,12 18,14 30,45 42,82 50,88 62,89 72,88 84,68 97,34"], "Thời gian", "Log số lượng tế bào", ";".join(f"{x},{y},{n}" for (x, y), n in zip(((8, 20), (22, 52), (60, 96), (92, 66)), N)), w=400)
def nhan_so():
    b = '<rect x="50" y="50" width="250" height="96" rx="48" fill="#fde68a" stroke="#b45309" stroke-width="3"/><rect x="58" y="58" width="234" height="80" rx="40" fill="#fef9c3" stroke="#15803d" stroke-width="3"/><rect x="66" y="66" width="218" height="64" rx="32" fill="#f0fdf4" stroke="#1d4ed8" stroke-width="2"/>'
    b += '<path d="M130 98q20 -30 40 0t40 -4q16 26 -12 26t-36 -6t-32 -16Z" fill="none" stroke="#dc2626" stroke-width="3"/>' + f'<circle cx="246" cy="88" r="7" fill="none" stroke="#dc2626" stroke-width="2.5"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#7c3aed"/>' for x, y in ((92, 88), (100, 110), (114, 80), (226, 116), (256, 108), (120, 120), (210, 78)))
    b += '<path d="M300 98q20 -18 40 0t40 0" fill="none" stroke="#475569" stroke-width="3"/>'
    return svg(400, 196, b + _so(30, 30, 1, 56, 76) + _so(110, 20, 2, 120, 59) + _so(190, 20, 3, 196, 66) + _so(170, 178, 4, 166, 108) + _so(270, 24, 5, 248, 81) + _so(90, 176, 6, 100, 112) + _so(370, 60, 7, 356, 92))
def nhan_thuc():
    """Te bao dong vat: 1 nhan, 2 ti the, 3 luoi noi chat hat, 4 Golgi, 5 lysosome, 6 mang sinh chat, 7 trung the."""
    b = '<ellipse cx="210" cy="130" rx="170" ry="108" fill="#fff7ed" stroke="#b45309" stroke-width="3"/><circle cx="175" cy="125" r="42" fill="#ddd6fe" stroke="#6d28d9" stroke-width="3"/><circle cx="182" cy="130" r="12" fill="#6d28d9"/>'
    for x, y in ((290, 78), (150, 212)): b += f'<ellipse cx="{x}" cy="{y}" rx="30" ry="15" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/><path d="M{x-22} {y}l7 -8l6 15l7 -15l7 15l7 -15l7 12" fill="none" stroke="#b91c1c" stroke-width="2"/>'
    for i, r in enumerate((52, 62, 72)): b += f'<path d="M{175-r*.5:.0f} {125-r*.87:.0f}A{r} {r} 0 0 0 {175-r*.5:.0f} {125+r*.87:.0f}" fill="none" stroke="#1d4ed8" stroke-width="3"/>' + "".join(f'<circle cx="{175 - (r + 4) * math.cos(math.radians(a)):.1f}" cy="{125 + (r + 4) * math.sin(math.radians(a)):.1f}" r="2" fill="{M}"/>' for a in range(-50, 51, 20))
    b += "".join(f'<path d="M262 {150 + i * 9}q28 12 56 0" fill="none" stroke="#15803d" stroke-width="5" stroke-linecap="round"/>' for i in range(4)) + '<circle cx="230" cy="205" r="12" fill="#fde047" stroke="#a16207" stroke-width="2"/><circle cx="260" cy="212" r="9" fill="#fde047" stroke="#a16207" stroke-width="2"/>'
    b += '<rect x="236" y="92" width="18" height="7" fill="#0891b2"/><rect x="242" y="103" width="7" height="18" fill="#0891b2"/>'
    return svg(430, 262, b + _so(150, 14, 1, 170, 86) + _so(330, 20, 2, 296, 66) + _so(24, 130, 3, 104, 130) + _so(400, 190, 4, 316, 166) + _so(190, 248, 5, 226, 212) + _so(408, 90, 6, 372, 98) + _so(250, 14, 7, 246, 92))
def mang():
    """Mang sinh chat: 1 dau ua nuoc/phospholipid, 2 protein xuyen mang, 3 glycoprotein, 4 cholesterol, 5 protein bam mang."""
    b = ""
    for i in range(23):
        x = 20 + i * 17
        if 128 < x < 172 or 290 < x < 330: continue
        for y, s in ((70, 1), (136, -1)): b += f'<circle cx="{x}" cy="{y}" r="7" fill="#93c5fd" stroke="#1d4ed8"/>' + ln(x - 3, y + 7 * s, x - 3, y + 28 * s, "#a16207", 1.5) + ln(x + 3, y + 7 * s, x + 3, y + 28 * s, "#a16207", 1.5)
    b += '<path d="M132 58q18 -8 36 0q-10 45 0 90q-18 8 -36 0q10 -45 0 -90Z" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/><path d="M292 58q18 -8 36 0q-10 45 0 90q-18 8 -36 0q10 -45 0 -90Z" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/>'
    b += '<path d="M310 54v-14M310 40l-10 -10M310 40l10 -10" stroke="#15803d" stroke-width="3" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#86efac" stroke="#15803d"/>' for x, y in ((310, 42), (299, 29), (321, 29)))
    b += '<ellipse cx="226" cy="150" rx="22" ry="9" fill="#ddd6fe" stroke="#6d28d9" stroke-width="2"/><rect x="243" y="82" width="7" height="20" rx="3" fill="#fde047" stroke="#a16207"/>'
    return svg(430, 200, b + _so(60, 22, 1, 54, 64) + _so(150, 22, 2, 150, 60) + _so(370, 22, 3, 326, 30) + _so(246, 22, 4, 246, 82) + _so(226, 186, 5, 226, 159) + t(8, 46, "Ngoài", "#475569", "start", 12) + t(8, 176, "Trong", "#475569", "start", 12))
def te_bao_tv(ds, ten=()):
    """Te bao thuc vat trong dung dich: 0 binh thuong, 1 co nguyen sinh it, 2 co nguyen sinh manh, 3 truong nuoc."""
    b = ""
    for i, k in enumerate(ds):
        x = 12 + i * 130; d = (4, 14, 26, 2)[k]; r = (8, 18, 24, 6)[k]
        b += f'<rect x="{x}" y="12" width="112" height="112" rx="8" fill="#ecfccb" stroke="#4d7c0f" stroke-width="6"/><rect x="{x+d+3}" y="{15+d}" width="{106-2*d}" height="{106-2*d}" rx="{r}" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><rect x="{x+d+18}" y="{30+d}" width="{76-2*d}" height="{76-2*d}" rx="{r}" fill="#e9d5ff" stroke="#7e22ce" stroke-width="1.5"/><circle cx="{x+d+14}" cy="{109-d}" r="6" fill="#6d28d9"/>'
        b += t(x + 56, 146, ten[i] if i < len(ten) else f"({i+1})", f=13)
    return svg(12 + 130 * len(ds), 156, b)
def coc(ngoai, trong, chat="", ten=("Dung dịch ngoài", "Trong túi")):
    """Coc dung dich co tui mang ban tham."""
    return svg(300, 190, '<path d="M50 30V170H250V30" fill="#e0f2fe" stroke="#0f172a" stroke-width="3"/><path d="M105 20V105A45 45 0 0 0 195 105V20" fill="#fef3c7" stroke="#b45309" stroke-width="3" stroke-dasharray="6 3"/>' + t(150, 90, trong, f=12) + t(76, 110, ngoai, f=11) + t(223, 110, ngoai, f=11) + t(150, 164, chat, "#475569", f=12))
def virus(kieu="ngoai"):
    """"ngoai": virus co vo ngoai (1 gai, 2 vo ngoai, 3 capsid, 4 nucleic acid); "phage": 1 dau (capsid), 2 DNA, 3 bao duoi, 4 soi duoi."""
    if kieu == "ngoai":
        b = "".join(ln(150 + 72 * math.cos(a), 110 + 72 * math.sin(a), 150 + 88 * math.cos(a), 110 + 88 * math.sin(a), "#15803d", 3) + f'<circle cx="{150 + 90 * math.cos(a):.1f}" cy="{110 + 90 * math.sin(a):.1f}" r="5" fill="#22c55e"/>' for a in (math.radians(k) for k in range(15, 375, 30)))
        b += '<circle cx="150" cy="110" r="72" fill="#fef3c7" stroke="#b45309" stroke-width="5"/><path d="M150 62L192 86V134L150 158L108 134V86Z" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4"/><path d="M126 96q12 -14 24 0t24 0M126 122q12 -14 24 0t24 0" fill="none" stroke="#dc2626" stroke-width="3"/>'
        return svg(320, 220, b + _so(290, 30, 1, 216, 46) + _so(296, 110, 2, 223, 110) + _so(290, 190, 3, 188, 138) + _so(20, 110, 4, 128, 98))
    b = '<path d="M150 12L188 34V74L150 96L112 74V34Z" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4"/><path d="M132 44q9 -12 18 0t18 0M132 64q9 -12 18 0t18 0" fill="none" stroke="#dc2626" stroke-width="3"/><rect x="141" y="98" width="18" height="62" fill="#fde68a" stroke="#b45309" stroke-width="3"/><rect x="130" y="160" width="40" height="8" fill="#94a3b8" stroke="#0f172a"/><path d="M134 166L104 130L84 200M166 166L196 130L216 200M144 168L132 200M156 168L168 200" fill="none" stroke="#475569" stroke-width="3"/>'
    return svg(300, 212, b + _so(246, 24, 1, 189, 40) + _so(50, 54, 2, 134, 50) + _so(246, 110, 3, 160, 118) + _so(40, 150, 4, 96, 150))
def so_do(s, w=112):
    """So do khoi noi tiep: "A > B > C" (dau / de xuong dong trong o)."""
    ds = [x.strip() for x in s.split(">")]; b = ""
    for i, d in enumerate(ds): b += o(8 + i * (w + 30), 12, w, 52, d, ["#e0f2fe", "#fef3c7", "#dcfce7", "#fce7f3", "#ede9fe"][i % 5], fs=13) + (mt(10 + i * (w + 30) + w, 38, 6 + (i + 1) * (w + 30), 38) if i < len(ds) - 1 else "")
    return svg(16 + len(ds) * (w + 30) - 30, 76, b)
