# Hinh cho Toan 12: bang bien thien, do thi ham so, hinh phang to mau
from hinh import _svg, K
def _t(x, y, s, a="middle", m=""): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" {m}>{s}</text>'
def bbt(xs, dau, gt, y="f(x)", yp="f′(x)"):
    """xs: cac moc; dau: xen ke dau khoang / '0' hoac '||' tai moc; gt: moi moc mot muc 'chu:t|b|m' hoac ('trai','phai') neu co ||."""
    n, c, x0 = len(xs), 104, 70; X = [x0 + 34 + i * c for i in range(n)]; w = X[-1] + 40; g = 'stroke="#111" stroke-width="1.3"'; b = ""
    for yy in (36, 72): b += f'<line x1="6" y1="{yy}" x2="{w - 6}" y2="{yy}" {g}/>'
    b += f'<line x1="{x0}" y1="6" x2="{x0}" y2="184" {g}/><rect x="6" y="6" width="{w - 12}" height="178" fill="none" {g}/>'
    b += _t(38, 27, "x", m='font-style="italic"') + _t(38, 60, yp, m='font-style="italic"') + _t(38, 133, y, m='font-style="italic"')
    for x, s in zip(X, xs): b += _t(x, 27, s)
    for i, d in enumerate(dau):
        x = X[0] + (i + 1) * c / 2
        if d == "||": b += "".join(f'<line x1="{x + e}" y1="37" x2="{x + e}" y2="184" {g}/>' for e in (-2, 2))
        else: b += _t(x, 60, d)
    Y = dict(t=92, m=130, b=174); P = []
    for x, s in zip(X, gt):
        two = isinstance(s, tuple); q = []
        for s1, dx in zip(s if two else (s,), (-24, 24) if two else (0,)):
            s1, h = s1.rsplit(":", 1); b += _t(x + dx, Y[h], s1); q.append((x + dx, Y[h] - 5))
        P.append((q[0], q[-1]))
    for (_, p), (q, _) in zip(P, P[1:]):
        if p[1] == q[1]: continue
        dx, dy = q[0] - p[0], q[1] - p[1]; l = (dx * dx + dy * dy) ** .5; u, z = dx / l, dy / l; m = 21
        a, e = (p[0] + u * m, p[1] + z * m), (q[0] - u * m, q[1] - z * m)
        b += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="{K}" stroke-width="1.8"/><path d="M{e[0]:.1f} {e[1]:.1f}L{e[0] - 9 * u + 4 * z:.1f} {e[1] - 9 * z - 4 * u:.1f}L{e[0] - 9 * u - 4 * z:.1f} {e[1] - 9 * z + 4 * u:.1f}z" fill="{K}"/>'
    return _svg(w, 190, b)
def dothi(duong, xr, yr, s=34, sx=None, dut=(), nhanx=(), nhany=(), diem=(), to=None, chu=()):
    """duong: [(f, a, b)]; dut: [((x1,y1),(x2,y2))]; nhanx/nhany: [(gia tri, chu)]; to: (f, g, a, b) to mau giua f va g; chu: [(x, y, chu)]."""
    sx = sx or s; m = 18; W, H = (xr[1] - xr[0]) * sx + 2 * m, (yr[1] - yr[0]) * s + 2 * m
    X, Y = lambda x: (x - xr[0]) * sx + m, lambda y: (yr[1] - y) * s + m; b = ""
    if to:
        f, g, p, q = to; u = [p + (q - p) * i / 60 for i in range(61)]
        b += '<polygon points="' + " ".join(f"{X(x):.1f},{Y(f(x)):.1f}" for x in u) + " " + " ".join(f"{X(x):.1f},{Y(g(x)):.1f}" for x in reversed(u)) + '" fill="#93c5fd" opacity=".6"/>'
    mt = 'stroke="#111" stroke-width="1.4"'
    b += f'<line x1="{X(xr[0]):.1f}" y1="{Y(0):.1f}" x2="{X(xr[1]) + 8:.1f}" y2="{Y(0):.1f}" {mt}/><path d="M{X(xr[1]) + 14:.1f} {Y(0):.1f}l-9 -4v8z" fill="#111"/><line x1="{X(0):.1f}" y1="{Y(yr[0]):.1f}" x2="{X(0):.1f}" y2="{Y(yr[1]) - 6:.1f}" {mt}/><path d="M{X(0):.1f} {Y(yr[1]) - 14:.1f}l-4 9h8z" fill="#111"/>'
    it = 'font-style="italic"'
    b += _t(X(xr[1]) + 8, Y(0) + 18, "x", m=it) + _t(X(0) + 11, Y(yr[1]) - 2, "y", "start", it) + _t(X(0) - 5, Y(0) + 16, "O", "end", it)
    for p, q in dut: b += f'<line x1="{X(p[0]):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0]):.1f}" y2="{Y(q[1]):.1f}" stroke="#555" stroke-width="1.3" stroke-dasharray="5 4"/>'
    for f, p, q in duong:
        doan = []  # cat bo phan vuot khung
        for i in range(241):
            x = p + (q - p) * i / 240; y = f(x)
            if yr[0] - .05 <= y <= yr[1] + .05: doan.append((x, y))
            elif doan: b += _pl(doan, X, Y); doan = []
        b += _pl(doan, X, Y)
    qx = lambda x: any(abs(p[0] - x) + abs(q[0] - x) < .01 and min(p[1], q[1]) < -.3 for p, q in dut)   # net dut che nhan thi doi nhan sang ben
    qy = lambda y: any(abs(p[1] - y) + abs(q[1] - y) < .01 and min(p[0], q[0]) < -.3 for p, q in dut)
    for x, c in nhanx: b += f'<line x1="{X(x):.1f}" y1="{Y(0) - 3:.1f}" x2="{X(x):.1f}" y2="{Y(0) + 3:.1f}" {mt}/>' + _t(X(x) + 8 * qx(x), Y(0) + 17, c, m='font-size="14"')
    for y, c in nhany: b += f'<line x1="{X(0) - 3:.1f}" y1="{Y(y):.1f}" x2="{X(0) + 3:.1f}" y2="{Y(y):.1f}" {mt}/>' + _t(X(0) - 7, Y(y) + 5 - 10 * qy(y), c, "end", 'font-size="14"')
    for x, y in diem: b += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3.5" fill="{K}"/>'
    for x, y, c in chu: b += _t(X(x), Y(y), c, m=it)
    return _svg(round(W), round(H), b)
def _pl(d, X, Y):
    return "" if len(d) < 2 else f'<polyline points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in d)}" fill="none" stroke="{K}" stroke-width="2.3"/>'
