"""Hinh cho Toan 8: hinh phang, mat phang toa do, bieu do, hinh chop (SVG nen trang, cung kieu hinh.py)."""
import math
from hinh import _svg, _ln, K
def _chu(x, y, s, a="middle", it=False, mau="#111", sz=None):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}"' + (' font-style="italic"' if it else "") + (f' font-size="{sz}"' if sz else "") + f' fill="{mau}"' + (' stroke="#fff" stroke-width="3" paint-order="stroke"' if mau != "#fff" else "") + f'>{s}</text>'
def _ten(s):  # "AB'" -> ["A", "B'"]
    r = []
    for c in s:
        if c in "'12": r[-1] += c
        else: r.append(c)
    return r
def hinh(diem, canh, dut="", vuong="", goc="", ghi="", bang="", w=230, an="", vt="", mui=""):
    """diem: "A 0 0;B 4 0"; canh/dut: "AB BC" (ABCD ve duong gap khuc); vuong: "AHB" dinh o giua; goc: "BAC:60°;ABC"; ghi: "AB:6 cm" do dai canh; bang: "AM MB;AN NC" nhom doan bang nhau; an: diem khong ghi ten; vt: "A:t" vi tri ten."""
    P = {}
    for d in diem.split(";"):
        n, x, y = d.split(); P[n] = (float(x), float(y))
    xs, ys = [p[0] for p in P.values()], [p[1] for p in P.values()]
    s = min(w / (max(xs) - min(xs) or 1), 200 / (max(ys) - min(ys) or 1)); m = 36
    T = {k: ((x - min(xs)) * s + m, (max(ys) - y) * s + m) for k, (x, y) in P.items()}
    cx, cy = sum(p[0] for p in T.values()) / len(T), sum(p[1] for p in T.values()) / len(T)
    b = ""; L, R = [0], [(max(xs) - min(xs)) * s + 2 * m]  # mep trai, phai: noi rong khi so do dai lot ra ngoai
    u = lambda p, q: ((q[0] - p[0]) / (math.dist(p, q) or 1), (q[1] - p[1]) / (math.dist(p, q) or 1))
    for g in filter(None, vuong.split()):
        a, o, c = (T[t] for t in _ten(g)); p, q = u(o, a), u(o, c); r = 11
        b += f'<path d="M{o[0] + p[0] * r:.1f} {o[1] + p[1] * r:.1f}l{q[0] * r:.1f} {q[1] * r:.1f}L{o[0] + q[0] * r:.1f} {o[1] + q[1] * r:.1f}" fill="none" stroke="#dc2626" stroke-width="1.5"/>'
    for i, g in enumerate(filter(None, goc.split(";"))):
        g, _, t = g.partition(":"); a, o, c = (T[x] for x in _ten(g.strip("*"))); p, q = u(o, a), u(o, c); r = 20
        sw = 1 if p[0] * q[1] - p[1] * q[0] > 0 else 0
        for rr in ([r, r + 4] if "*" in g else [r]): b += f'<path d="M{o[0] + p[0] * rr:.1f} {o[1] + p[1] * rr:.1f}A{rr} {rr} 0 0 {sw} {o[0] + q[0] * rr:.1f} {o[1] + q[1] * rr:.1f}" fill="none" stroke="#dc2626" stroke-width="1.5"/>'
        if t: v = (p[0] + q[0], p[1] + q[1]); l = math.hypot(*v) or 1; b += _chu(o[0] + v[0] / l * 37, o[1] + v[1] / l * 35 + 5, t, mau="#dc2626", sz=14)
    for ds, d in ((dut, True), (canh, False)):
        for e in ds.split():
            t = _ten(e)
            for p, q in zip(t, t[1:]): b += _ln(T[p], T[q], d)
    for i, nh in enumerate(filter(None, bang.split(";"))):
        for e in nh.split():
            p, q = (T[t] for t in _ten(e)); d = u(p, q); n = (-d[1], d[0]); mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            for j in range(i + 1):
                o = (j - i / 2) * 5; b += f'<line x1="{mx + d[0] * o - n[0] * 6:.1f}" y1="{my + d[1] * o - n[1] * 6:.1f}" x2="{mx + d[0] * o + n[0] * 6:.1f}" y2="{my + d[1] * o + n[1] * 6:.1f}" stroke="#dc2626" stroke-width="1.8"/>'
    for e in filter(None, ghi.split(";")):
        e, t = e.split(":"); tr = "-" in e; p, q = (T[x] for x in _ten(e.strip("-"))); d = u(p, q); n = (-d[1], d[0]); mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        if (n[0] * (mx - cx) + n[1] * (my - cy) < 0) != tr: n = (-n[0], -n[1])
        rong = len(t) * 3.6; k = 11 + abs(n[0]) * rong; b += _chu(mx + n[0] * k, my + n[1] * k + 5, t, sz=14); L.append(mx + n[0] * k - rong - 8); R.append(mx + n[0] * k + rong + 8)
    vtd = dict(x.split(":") for x in vt.split(";") if x)
    for k, (x, y) in T.items():
        if k in an.split(): continue
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{K}"/>'
        v = vtd.get(k); dx, dy = (x - cx, y - cy)
        if v: dx, dy = {"t": (0, -1), "b": (0, 1), "l": (-1, 0), "r": (1, 0), "tl": (-1, -1), "tr": (1, -1), "bl": (-1, 1), "br": (1, 1)}[v]
        l = math.hypot(dx, dy) or 1; b += _chu(x + dx / l * 15, y + dy / l * 15 + 5, k.replace("1", "₁").replace("2", "₂"), it=True)
    if min(L) < 0: b = f'<g transform="translate({-min(L):.1f} 0)">{b}</g>'
    return _svg(round(max(R) - min(L)), round((max(ys) - min(ys)) * s + 2 * m), b)
def oxy(x0=-4, x1=4, y0=-4, y1=4, dt=(), diem=(), s=30, luoi=True, giong=True, so=None):
    """dt: [(a, b, "ten")] duong y=ax+b, hoac ("x", c, ten); diem: [(x, y, "A")]. so: False de an so tren truc."""
    m = 18; X, Y = lambda x: (x - x0) * s + m, lambda y: (y1 - y) * s + m; W, H = (x1 - x0) * s + 2 * m, (y1 - y0) * s + 2 * m; b = ""
    if luoi:
        for i in range(x0, x1 + 1): b += f'<line x1="{X(i)}" y1="{Y(y1)}" x2="{X(i)}" y2="{Y(y0)}" stroke="#dbe3f0"/>'
        for i in range(y0, y1 + 1): b += f'<line x1="{X(x0)}" y1="{Y(i)}" x2="{X(x1)}" y2="{Y(i)}" stroke="#dbe3f0"/>'
    t = 'stroke="#111" stroke-width="1.4"'
    b += f'<line x1="{X(x0)}" y1="{Y(0)}" x2="{X(x1) + 10}" y2="{Y(0)}" {t}/><path d="M{X(x1) + 14} {Y(0)}l-8 -4v8z"/><line x1="{X(0)}" y1="{Y(y0)}" x2="{X(0)}" y2="{Y(y1) - 10}" {t}/><path d="M{X(0)} {Y(y1) - 14}l-4 8h8z"/>'
    b += _chu(X(x1) + 8, Y(0) + 18, "x", it=True) + _chu(X(0) + 12, Y(y1) - 2, "y", it=True) + _chu(X(0) - 9, Y(0) + 16, "O", it=True)
    if so is None:
        for i in range(x0 + 1, x1): b += _chu(X(i), Y(0) + 15, str(i).replace("-", "−"), sz=12) if i and (i != -1 or s > 23) else ""
        for i in range(y0 + 1, y1): b += _chu(X(0) - 5, Y(i) + 4, str(i).replace("-", "−"), "end", sz=12) if i and (i != -1 or s > 23) else ""
    mau = [K, "#dc2626", "#059669"]
    for i, d in enumerate(dt):
        a, c, ten = d; pt = []
        if a == "x": pt = [(c, y0), (c, y1)]
        elif a == 0: pt = [(x0, c), (x1, c)]
        else:
            for x in (x0, x1): (y0 - 1e-9 <= a * x + c <= y1 + 1e-9) and pt.append((x, a * x + c))
            for y in (y0, y1): (x0 + 1e-9 < (y - c) / a < x1 - 1e-9) and pt.append(((y - c) / a, y))
        p, q = pt[:2]; b += f'<line x1="{X(p[0]):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0]):.1f}" y2="{Y(q[1]):.1f}" stroke="{mau[i % 3]}" stroke-width="2.4"/>'
    for x, y, ten in diem:
        if giong and x and y: b += f'<path d="M{X(x)} {Y(0)}V{Y(y)}H{X(0)}" fill="none" stroke="#111" stroke-dasharray="3 3"/>'
        b += f'<circle cx="{X(x)}" cy="{Y(y)}" r="4" fill="#dc2626"/>' + (_chu(X(x) + 9, Y(y) - 8, ten, "start", it=True) if ten else "")
    ct = [(mau[i % 3], d[2]) for i, d in enumerate(dt) if d[2]]  # chu thich ten duong thang o duoi hinh
    for i, (c, ten) in enumerate(ct): b += f'<line x1="{m}" y1="{H + 8 + i * 20}" x2="{m + 24}" y2="{H + 8 + i * 20}" stroke="{c}" stroke-width="3"/>' + _chu(m + 32, H + 13 + i * 20, ten, "start", mau=c, sz=15)
    return _svg(round(W), round(H) + 20 * len(ct), b)
MAU = ["#2563eb", "#f59e0b", "#059669", "#db2777", "#7c3aed", "#0891b2"]
_so = lambda v: f"{v:g}".replace(".", ",")
def _truc(ten, vmax, buoc, W, donvi):
    b = _chu(8, 16, donvi, "start", sz=13); Y = lambda v: 210 - v / vmax * 170
    for i in range(round(vmax / buoc) + 1): v = i * buoc; b += f'<line x1="46" y1="{Y(v):.1f}" x2="{W - 8}" y2="{Y(v):.1f}" stroke="{"#111" if i == 0 else "#dbe3f0"}"/>' + _chu(40, Y(v) + 4, _so(v), "end", sz=12)
    return b, Y
def _chuthich(tens, W, y): return "".join(f'<rect x="{50 + i * (W - 60) / len(tens):.0f}" y="{y}" width="12" height="12" fill="{MAU[i]}"/>' + _chu(67 + i * (W - 60) / len(tens), y + 11, t, "start", sz=13) for i, t in enumerate(tens))
def cot(ten, so, vmax, buoc, donvi="", chu=None, hien=True):
    """Bieu do cot; so: list so, hoac list cac list (cot kep) kem chu=[ten tung day]."""
    day = so if isinstance(so[0], (list, tuple)) else [so]; n = len(ten); o = max(58, 30 * len(day) + 22); W = 56 + n * o; b, Y = _truc(ten, vmax, buoc, W, donvi); r = 26
    for i, t in enumerate(ten):
        c = 46 + (i + .5) * o; b += _chu(c, 228, t, sz=13)
        for j, d in enumerate(day):
            x = c + (j - len(day) / 2) * r; b += f'<rect x="{x + 1:.1f}" y="{Y(d[i]):.1f}" width="{r - 2}" height="{210 - Y(d[i]):.1f}" fill="{MAU[j]}"/>' + (_chu(x + r / 2, Y(d[i]) - 4, _so(d[i]), sz=12) if hien else "")
    return _svg(W, 240 + (22 if chu else 0), b + (_chuthich(chu, W, 240) if chu else ""))
def doan(ten, so, vmax, buoc, donvi="", chu=None, hien=True):
    day = so if isinstance(so[0], (list, tuple)) else [so]; n = len(ten); o = 56; W = 56 + n * o; b, Y = _truc(ten, vmax, buoc, W, donvi)
    for i, t in enumerate(ten): b += _chu(46 + (i + .5) * o, 228, t, sz=13)
    for j, d in enumerate(day):
        p = [(46 + (i + .5) * o, Y(v)) for i, v in enumerate(d)]; b += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="none" stroke="{MAU[j]}" stroke-width="2.4"/>'
        for (x, y), v in zip(p, d): b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{MAU[j]}"/>' + (_chu(x, y - 9, _so(v), sz=12) if hien else "")
    return _svg(W, 240 + (22 if chu else 0), b + (_chuthich(chu, W, 240) if chu else ""))
def quat(ten, so, hien=True):
    g, b, c = -math.pi / 2, "", 100; T = sum(so)
    for i, v in enumerate(so):
        h = g + 2 * math.pi * v / T; p = lambda a, r=85: (c + r * math.cos(a), c + r * math.sin(a)); (x, y), (z, t), (u, k) = p(g), p(h), p((g + h) / 2, 56)
        b += f'<path d="M{c} {c}L{x:.1f} {y:.1f}A85 85 0 {int(v / T > .5)} 1 {z:.1f} {t:.1f}z" fill="{MAU[i]}" stroke="#fff" stroke-width="2"/>'
        if hien and hien != [i]: b += _chu(u, k + 5, "?" if isinstance(hien, list) and i in hien else _so(v) + "%", mau="#fff", sz=14)
        b += f'<rect x="205" y="{40 + i * 26}" width="13" height="13" fill="{MAU[i]}"/>' + _chu(224, 51 + i * 26, ten[i], "start", sz=14); g = h
    return _svg(232 + max(len(t) for t in ten) * 8, 200, b)
def tranh(hang, don, ic="●"):
    """Bieu do tranh: hang=[(ten, so bieu tuong, co nua khong)]"""
    return '<div class="tkwrap"><table class="tk">' + "".join(f"<tr><th>{t}</th><td style='text-align:left;letter-spacing:4px'>{ic * n}</td></tr>" for t, n in hang) + f"</table></div><small>Mỗi {ic} ứng với {don}.</small>"
def bang(*hang):
    """Bang so lieu: moi hang la chuoi cac o cach nhau boi '|'."""
    return '<div class="tkwrap"><table class="tk">' + "".join("<tr>" + "".join(f"<{'th' if j == 0 or i == 0 else 'td'}>{c.strip()}</{'th' if j == 0 or i == 0 else 'td'}>" for j, c in enumerate(h.split("|"))) + "</tr>" for i, h in enumerate(hang)) + "</table></div>"
def chop3(ghi="", them=""):
    return hinh("S 2 3.6;A 0 0.6;B 1.4 -0.7;C 4.6 0.6;G 2 0.17;M 3 -0.05", "SA SB SC AB BC" + (" SM" if "M" in them else ""), "AC SG" + (" AM" if "M" in them else ""), vuong="SGM" if "M" in them else "", ghi=ghi, an="" if "M" in them else "M", vt="G:b;M:br;S:t", w=250)
def chop4(ghi="", them=""):
    return hinh("S 2.5 3.6;A 0 -0.6;B 3.4 -0.6;C 5 0.6;D 1.6 0.6;O 2.5 0;M 4.2 0", "SA SB SC AB BC" + (" SM" if "M" in them else ""), "SD AD DC AC BD SO" + (" OM" if "M" in them else ""), vuong="SOM" if "M" in them else "", ghi=ghi, an="" if "M" in them else "M", vt="O:b;M:r;S:t;D:l", w=260)
