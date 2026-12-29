# Hinh hoc khong gian va do thi (SVG), cung kieu voi hinh trong sets.json
import math
K = "#1e3a8a"
def _svg(w, h, b):
    return f'<div class="fig"><svg viewBox="0 0 {w} {h}" width="{w}" xmlns="http://www.w3.org/2000/svg" font-family="Times New Roman,serif" font-size="16"><rect width="{w}" height="{h}" fill="#fff"/>{b}</svg></div>'
def _ln(p, q, d=False):
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{K}" stroke-width="2"' + (' stroke-dasharray="6 5"' if d else "") + "/>"
LECH = dict(l=(-10, 5, "end"), r=(9, 5, "start"), t=(0, -9, "middle"), b=(0, 20, "middle"), bl=(-8, 17, "end"), br=(8, 17, "start"), tr=(7, -7, "start"), tl=(-7, -7, "end"))
def khoi(P, lien, dut, nhan, s=62):
    """P: ten -> (x, y) truc y huong len; lien/dut: 'AB BC'..., ten dinh cach nhau boi '-' neu co dau phay; nhan: ten -> vi tri."""
    xs, ys = [p[0] for p in P.values()], [p[1] for p in P.values()]
    x0, y1, m = min(xs), max(ys), 34
    T = {k: ((x - x0) * s + m, (y1 - y) * s + m) for k, (x, y) in P.items()}
    b = "".join(_ln(*[T[v] for v in e.split("-")], d) for ds, d in ((dut, True), (lien, False)) for e in ds.split())
    for k, (x, y) in T.items():
        dx, dy, a = LECH[nhan[k]]
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{K}"/><text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{a}" font-style="italic">{k}</text>'
    return _svg(round((max(xs) - x0) * s + 2 * m), round((y1 - min(ys)) * s + 2 * m), b)
def tr(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
def do_thi(ds, x0):
    """4 do thi Hinh A-D. Moi hinh: dict(duong=[(f, a, b)], rong=[(x,y)], dac=[(x,y)], dong=cao duong cham, tc=co tiem can)."""
    b = ""
    for i, h in enumerate(ds):
        ox, oy, s = (i % 2) * 230 + 40, (i // 2) * 200 + 140, 40
        X, Y = lambda x: ox + x * s, lambda y: oy - y * s
        mt = 'stroke="#111" stroke-width="1.4"'
        b += f'<line x1="{ox - 25}" y1="{oy}" x2="{ox + 170}" y2="{oy}" {mt}/><path d="M{ox + 170} {oy}l-7 -4v8z" fill="#111"/><line x1="{ox}" y1="{oy + 18}" x2="{ox}" y2="{oy - 126}" {mt}/><path d="M{ox} {oy - 126}l-4 7h8z" fill="#111"/>'
        b += f'<text x="{ox + 162}" y="{oy + 18}" font-style="italic">x</text><text x="{ox + 8}" y="{oy - 116}" font-style="italic">y</text><text x="{ox - 16}" y="{oy + 16}" font-style="italic">O</text><text x="{X(x0) + (9 if h.get("tc") else 0)}" y="{oy + 18}" text-anchor="middle">{x0}</text>'
        if h.get("tc"): b += f'<line x1="{X(x0)}" y1="{oy + 18}" x2="{X(x0)}" y2="{oy - 122}" stroke="#111" stroke-dasharray="5 4"/>'
        else: b += f'<line x1="{X(x0)}" y1="{oy}" x2="{X(x0)}" y2="{Y(h["dong"])}" stroke="#111" stroke-dasharray="2 3"/>'
        for f, p, q in h["duong"]:
            pt = [(p + (q - p) * k / 40) for k in range(41)]
            b += f'<polyline points="{" ".join(f"{X(x):.1f},{Y(f(x)):.1f}" for x in pt)}" fill="none" stroke="{K}" stroke-width="2.4"/>'
        for x, y in h.get("rong", []): b += f'<circle cx="{X(x)}" cy="{Y(y)}" r="4" fill="#fff" stroke="{K}" stroke-width="2"/>'
        for x, y in h.get("dac", []): b += f'<circle cx="{X(x)}" cy="{Y(y)}" r="4.5" fill="{K}"/>'
        b += f'<text x="{ox + 70}" y="{oy + 42}" text-anchor="middle" font-weight="700">Hình {"ABCD"[i]}</text>'
    return _svg(450, 390, b)
def lang_tru(MNP="", them=None):
    A, B, C = (0, 0), (1.3, -1.1), (3.2, 0); up = lambda p: (p[0], p[1] + 2.8)
    P = {"A": A, "B": B, "C": C, "A'": up(A), "B'": up(B), "C'": up(C)}
    return P
def hop():
    P = dict(A=(0, 0), B=(1.1, -1.1), C=(4.1, -1.1), D=(3, 0))
    P.update({k + "'": (x, y + 2.5) for k, (x, y) in list(P.items())}); return P
