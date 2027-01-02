# Hinh phang, do thi, bieu do (SVG) cho Toan 9
import math
K, X = "#1e3a8a", "#111"
def vn(v): return f"{v:g}".replace(".", ",").replace("-", "−")
def khung(w, h, b): return f'<div class="fig"><svg viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" style="max-width:100%;height:auto" xmlns="http://www.w3.org/2000/svg" font-family="Times New Roman,serif" font-size="16"><rect width="{w:.0f}" height="{h:.0f}" fill="#fff"/>{b}</svg></div>'
LE = dict(l=(-9, 5, "end"), r=(9, 5, "start"), t=(0, -9, "middle"), b=(0, 20, "middle"), bl=(-7, 17, "end"), br=(7, 17, "start"), tr=(7, -7, "start"), tl=(-7, -7, "end"))
def cuc(r, g, o=(0, 0)): return (o[0] + r * math.cos(math.radians(g)), o[1] + r * math.sin(math.radians(g)))
def giao(a, b, c, d):  # giao diem hai duong thang ab, cd
    x1, y1, x2, y2, x3, y3, x4, y4 = *a, *b, *c, *d; D = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    p, q = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((p * (x3 - x4) - (x1 - x2) * q) / D, (p * (y3 - y4) - (y1 - y2) * q) / D)
def chan(p, a, b):  # chan duong vuong goc ha tu p xuong ab
    dx, dy = b[0] - a[0], b[1] - a[1]; t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy); return (a[0] + t * dx, a[1] + t * dy)
class Hinh:
    """Toa do truc y huong len, s: so pixel mot don vi. P: ten -> (x, y); nhan: 'A:t B:l' (vi tri chu); diem co ten bat dau '_' khong ve."""
    def __init__(h, P, nhan="", s=40, le=30): h.P, h.s, h.le, h.v, h.bb = dict(P), s, le, [], list(P.values()); h.n = dict(x.split(":") for x in nhan.split())
    def _p(h, a): return h.P[a] if isinstance(a, str) else a
    def doan(h, ds, dut=False, mau=K):
        for e in ds.split():
            a, b = (h.P[t] for t in e.split("-")); h.v.append(lambda T, a=a, b=b: (lambda p, q: f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{mau}" stroke-width="2"{" stroke-dasharray=" + chr(34) + "6 5" + chr(34) if dut else ""}/>')(T(a), T(b)))
        return h
    def tron(h, o, r, mau=K, to="none"):
        o = h._p(o); h.bb += [(o[0] - r, o[1] - r), (o[0] + r, o[1] + r)]
        h.v.append(lambda T: f'<circle cx="{T(o)[0]:.1f}" cy="{T(o)[1]:.1f}" r="{r * h.s:.1f}" fill="{to}" stroke="{mau}" stroke-width="2"/>'); return h
    def cung(h, o, r, g1, g2, mau="#dc2626", quat=False, day=3, to="#fde68a"):  # cung tu goc g1 den g2 (do, nguoc chieu kim dong ho)
        o = h._p(o); a, b = cuc(r, g1, o), cuc(r, g2, o); L = int(g2 - g1 > 180); h.bb += [a, b] + [cuc(r, g, o) for g in range(-360, 721, 90) if g1 < g < g2]
        def f(T):
            p, q, c = T(a), T(b), T(o); d = f'M{p[0]:.1f} {p[1]:.1f}A{r * h.s:.1f} {r * h.s:.1f} 0 {L} 0 {q[0]:.1f} {q[1]:.1f}'
            return f'<path d="{d}{f"L{c[0]:.1f} {c[1]:.1f}Z" if quat else ""}" fill="{to if quat else "none"}" stroke="{mau}" stroke-width="{day}"/>'
        h.v.append(f); return h
    def goc(h, a, b, c, chu="", r=22, mau="#dc2626"):  # danh dau goc nhon/tu abc
        a, b, c = h._p(a), h._p(b), h._p(c)
        def f(T):
            p, o, q = T(a), T(b), T(c); u, v = math.atan2(p[1] - o[1], p[0] - o[0]), math.atan2(q[1] - o[1], q[0] - o[0]); d = (v - u + math.pi) % (2 * math.pi) - math.pi
            m = u + d / 2; t = f'<text x="{o[0] + (r + 15) * math.cos(m):.1f}" y="{o[1] + (r + 15) * math.sin(m) + 5:.1f}" text-anchor="middle" font-size="14" fill="{mau}">{chu}</text>' if chu else ""
            return f'<path d="M{o[0] + r * math.cos(u):.1f} {o[1] + r * math.sin(u):.1f}A{r} {r} 0 0 {int(d > 0)} {o[0] + r * math.cos(v):.1f} {o[1] + r * math.sin(v):.1f}" fill="none" stroke="{mau}" stroke-width="1.6"/>' + t
        h.v.append(f); return h
    def vuong(h, a, b, c, k=10):
        a, b, c = h._p(a), h._p(b), h._p(c)
        def f(T):
            p, o, q = T(a), T(b), T(c); e = lambda w: ((w[0] - o[0]) * k / math.dist(w, o), (w[1] - o[1]) * k / math.dist(w, o)); u, v = e(p), e(q)
            return f'<path d="M{o[0] + u[0]:.1f} {o[1] + u[1]:.1f}l{v[0]:.1f} {v[1]:.1f}l{-u[0]:.1f} {-u[1]:.1f}" fill="none" stroke="{X}" stroke-width="1.5"/>'
        h.v.append(f); return h
    def elip(h, o, rx, ry, kieu="ca"):  # day hinh tru/non: ca = net lien, day = nua tren dut
        o = h._p(o); h.bb += [(o[0] - rx, o[1] - ry), (o[0] + rx, o[1] + ry)]
        def f(T):
            c = T(o); a, b = rx * h.s, ry * h.s; L, R = c[0] - a, c[0] + a
            if kieu == "ca": return f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="none" stroke="{K}" stroke-width="2"/>'
            return f'<path d="M{L:.1f} {c[1]:.1f}A{a:.1f} {b:.1f} 0 0 0 {R:.1f} {c[1]:.1f}" fill="none" stroke="{K}" stroke-width="2"/><path d="M{L:.1f} {c[1]:.1f}A{a:.1f} {b:.1f} 0 0 1 {R:.1f} {c[1]:.1f}" fill="none" stroke="{K}" stroke-width="2" stroke-dasharray="6 5"/>'
        h.v.append(f); return h
    def chu(h, x, y, t, mau=X):
        h.bb.append((x, y)); h.v.append(lambda T: f'<text x="{T((x, y))[0]:.1f}" y="{T((x, y))[1] + 5:.1f}" text-anchor="middle" font-size="15" fill="{mau}">{t}</text>'); return h
    def giua(h, a, b, t, d="t"):  # ghi do dai canh ab
        p, q = h._p(a), h._p(b); m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); dx, dy, c = LE[d]
        h.v.append(lambda T: f'<text x="{T(m)[0] + dx:.1f}" y="{T(m)[1] + dy:.1f}" text-anchor="{c}" font-size="15" fill="{X}">{t}</text>'); return h
    def __str__(h):
        x0, x1, y0, y1 = min(p[0] for p in h.bb), max(p[0] for p in h.bb), min(p[1] for p in h.bb), max(p[1] for p in h.bb)
        T = lambda p: ((p[0] - x0) * h.s + h.le, (y1 - p[1]) * h.s + h.le); b = "".join(f(T) for f in h.v)
        for k, p in h.P.items():
            if k[0] == "_": continue
            c = T(p); b += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2.8" fill="{K}"/>'
            if k in h.n: dx, dy, a = LE[h.n[k]]; b += f'<text x="{c[0] + dx:.1f}" y="{c[1] + dy:.1f}" text-anchor="{a}" font-style="italic" stroke="#fff" stroke-width="3" paint-order="stroke">{k}</text>'
        return khung((x1 - x0) * h.s + 2 * h.le, (y1 - y0) * h.s + 2 * h.le, b)
def do_thi(ds, xr, yr, diem=(), s=32, mau=(K, "#dc2626", "#059669")):
    """ds: [(ham, a, b, ten)]; diem: [(x, y, nhan)] co duong giong dut; xr, yr: khoang so nguyen tren truc."""
    (xa, xb), (ya, yb) = xr, yr; m = 26; U, V = lambda x: (x - xa) * s + m, lambda y: (yb - y) * s + m; w, h = (xb - xa) * s + 2 * m, (yb - ya) * s + 2 * m
    b = "".join(f'<line x1="{U(x)}" y1="{V(ya)}" x2="{U(x)}" y2="{V(yb)}" stroke="#e2e8f0"/>' for x in range(xa, xb + 1)) + "".join(f'<line x1="{U(xa)}" y1="{V(y)}" x2="{U(xb)}" y2="{V(y)}" stroke="#e2e8f0"/>' for y in range(ya, yb + 1))
    b += f'<path d="M{m - 14} {V(0)}H{w - 8}M{U(0)} {h - m + 14}V8" stroke="{X}" stroke-width="1.5"/><path d="M{w - 6} {V(0)}l-8 -4v8zM{U(0)} 6l-4 8h8z" fill="{X}"/><text x="{w - 12}" y="{V(0) + 18}" font-style="italic">x</text><text x="{U(0) + 9}" y="16" font-style="italic">y</text><text x="{U(0) - 13}" y="{V(0) + 16}" font-style="italic">O</text>'
    b += "".join(f'<text x="{U(x)}" y="{V(0) + 15}" text-anchor="middle" font-size="12">{vn(x)}</text>' for x in range(xa, xb + 1) if x) + "".join(f'<text x="{U(0) - 6}" y="{V(y) + 4}" text-anchor="end" font-size="12">{vn(y)}</text>' for y in range(ya, yb + 1) if y)
    for i, (f, p, q, t) in enumerate(ds):
        pt = [p + (q - p) * k / 60 for k in range(61)]; b += f'<polyline points="{" ".join(f"{U(x):.1f},{V(f(x)):.1f}" for x in pt)}" fill="none" stroke="{mau[i]}" stroke-width="2.4"/>'
        if t: b += f'<text x="{U(q) + 4:.1f}" y="{V(f(q)) + (14 if f(q) >= 0 else -6):.1f}" font-size="14" fill="{mau[i]}" font-style="italic">{t}</text>'
    for x, y, t in diem:
        if x and y: b += f'<path d="M{U(x)} {V(0)}V{V(y)}H{U(0)}" fill="none" stroke="{X}" stroke-dasharray="4 4"/>'
        b += f'<circle cx="{U(x)}" cy="{V(y)}" r="4" fill="{K}"/>' + (f'<text x="{U(x) + 8}" y="{V(y) - 7}" font-style="italic">{t}</text>' if t else "")
    return khung(w, h, b)
MAU = ["#2563eb", "#f59e0b", "#10b981", "#ec4899", "#8b5cf6", "#64748b"]
def bieu_do(nhan, gt, kieu="cot", tx="", ty="", buoc=None, dv="", lien=False):
    """kieu: cot | doan (bieu do doan thang); lien: cac cot sat nhau (ghep nhom), nhan la cac moc (nhieu hon gt 1)."""
    n = len(gt); W, H, l, t = max(300, n * 62), 190, 52, 30; mx = max(gt); buoc = buoc or max(1, math.ceil(mx / 5)); top = math.ceil(mx / buoc) * buoc; V = lambda v: t + H - v / top * H; c = W / n
    b = "".join(f'<line x1="{l}" y1="{V(v):.1f}" x2="{l + W}" y2="{V(v):.1f}" stroke="#e2e8f0"/><text x="{l - 7}" y="{V(v) + 4:.1f}" text-anchor="end" font-size="13">{vn(v)}</text>' for v in range(0, top + 1, buoc))
    if kieu == "cot": b += "".join(f'<rect x="{l + i * c + (0 if lien else c * .2):.1f}" y="{V(v):.1f}" width="{c * (1 if lien else .6):.1f}" height="{V(0) - V(v):.1f}" fill="#60a5fa" stroke="{K}"/>' for i, v in enumerate(gt))
    else: b += f'<polyline points="{" ".join(f"{l + (i + .5) * c:.1f},{V(v):.1f}" for i, v in enumerate(gt))}" fill="none" stroke="{K}" stroke-width="2.4"/>' + "".join(f'<circle cx="{l + (i + .5) * c:.1f}" cy="{V(v):.1f}" r="4" fill="{K}"/>' for i, v in enumerate(gt))
    b += "".join(f'<text x="{l + (i + .5) * c:.1f}" y="{V(v) - 8:.1f}" text-anchor="middle" font-size="13" stroke="#fff" stroke-width="3" paint-order="stroke">{vn(v)}{dv}</text>' for i, v in enumerate(gt))
    b += "".join(f'<text x="{l + (i if lien else i + .5) * c:.1f}" y="{t + H + 18}" text-anchor="middle" font-size="13">{x}</text>' for i, x in enumerate(nhan))
    b += f'<path d="M{l} {t - 12}V{t + H}H{l + W + 8}" fill="none" stroke="{X}" stroke-width="1.5"/><text x="{l - 40}" y="14" font-size="13">{ty}</text><text x="{l + W / 2}" y="{t + H + 38}" text-anchor="middle" font-size="13">{tx}</text>'
    return khung(l + W + 24, t + H + 48, b)
def quat(ds, r=85):  # ds: [(ten, phan tram, nhan ghi trong hinh hoac None)]
    b, g, c = "", -90, r + 16
    for i, (t, v, n) in enumerate(ds):
        a, e = math.radians(g), math.radians(g + v * 3.6); g += v * 3.6; m = (a + e) / 2
        b += f'<path d="M{c} {c}L{c + r * math.cos(a):.1f} {c + r * math.sin(a):.1f}A{r} {r} 0 {int(v > 50)} 1 {c + r * math.cos(e):.1f} {c + r * math.sin(e):.1f}Z" fill="{MAU[i]}" stroke="#fff" stroke-width="2"/><text x="{c + r * .64 * math.cos(m):.1f}" y="{c + r * .64 * math.sin(m) + 5:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">{n if n is not None else vn(v) + "%"}</text>'
        b += f'<rect x="{2 * r + 50}" y="{26 + i * 28}" width="16" height="16" fill="{MAU[i]}"/><text x="{2 * r + 74}" y="{39 + i * 28}" font-size="14">{t}</text>'
    return khung(2 * r + 90 + 9 * max(len(t) for t, *_ in ds), max(2 * r + 32, 40 + 28 * len(ds)), b)
def bang(*rows):  # bang so lieu: o dau moi hang la tieu de
    return '<div class="tkwrap"><table class="tk">' + "".join("<tr>" + "".join(f"<th>{c}</th>" if j == 0 else f"<td>{c}</td>" for j, c in enumerate(r)) + "</tr>" for r in rows) + "</table></div>"
