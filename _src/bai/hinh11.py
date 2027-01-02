# Hinh khong gian dung chung cho Toan 11 (chuong IV, VII), ve bang hinh.khoi
from hinh import khoi, tr
def _them(P, nhan, them):
    P = dict(P); nhan = dict(nhan)
    for k, v in (them or {}).items(): P[k], nhan[k] = v[0], v[1]
    return P, nhan
def chop4(vuong=True, them=None, lien="", dut="", cheo=True, bo=()):
    """S.ABCD. vuong=True: SA vuong goc day; False: S nam tren tam O (chop deu). them: ten -> (toa do hoac ham cua P, vi tri nhan)."""
    P = dict(A=(0, 0), B=(-1.3, -1.25), C=(1.9, -1.25), D=(3.2, 0)); O = tr(P["A"], P["C"])
    P["S"] = (0, 2.9) if vuong else (O[0], 2.7)
    N = dict(S="t", A="tl" if vuong else "l", B="l", C="b", D="r")
    if vuong: L, D = "S-B S-C S-D B-C C-D", "S-A A-B A-D"
    else: L, D = "S-B S-C S-D B-C C-D", "S-A A-B A-D S-O"; cheo = True
    if cheo: D += " A-C B-D"; P["O"] = O; N["O"] = "b"
    t = {k: ((v[0](P) if callable(v[0]) else v[0]), v[1]) for k, v in (them or {}).items()}
    P, N = _them(P, N, t); return khoi(P, L + " " + lien, D + " " + dut, N)
def chop3(vuong=True, them=None, lien="", dut="", dinh="SABC"):
    """Hinh chop tam giac; dinh[0] la dinh, dinh[1] la chan duong cao khi vuong=True."""
    s, a, b, c = dinh; P = {a: (0, 0), b: (1.3, -1.4), c: (3.4, 0), s: (0, 2.8) if vuong else (1.45, 2.5)}
    N = {s: "t", a: "l", b: "b", c: "r"}
    t = {k: ((v[0](P) if callable(v[0]) else v[0]), v[1]) for k, v in (them or {}).items()}
    P, N = _them(P, N, t); return khoi(P, f"{s}-{a} {s}-{b} {s}-{c} {a}-{b} {b}-{c} " + lien, f"{a}-{c} " + dut, N)
def hop(them=None, lien="", dut="", cao=2.6):
    """ABCD.A'B'C'D', day ABCD o duoi, A o goc khuat."""
    P = dict(A=(0, 0), B=(-1.2, -1.1), C=(1.8, -1.1), D=(3, 0)); P.update({k + "'": (x, y + cao) for k, (x, y) in list(P.items())})
    N = {"A": "tl", "B": "l", "C": "b", "D": "r", "A'": "l", "B'": "l", "C'": "br", "D'": "r"}
    t = {k: ((v[0](P) if callable(v[0]) else v[0]), v[1]) for k, v in (them or {}).items()}
    P, N = _them(P, N, t); return khoi(P, "B-C C-D B-B' C-C' D-D' A'-B' B'-C' C'-D' D'-A' " + lien, "A-B A-D A-A' " + dut, N)
def tru3(them=None, lien="", dut="", cao=2.6):
    """ABC.A'B'C', day ABC o duoi, AC khuat."""
    P = dict(A=(0, 0), B=(1.3, -1.2), C=(3.3, 0)); P.update({k + "'": (x, y + cao) for k, (x, y) in list(P.items())})
    N = {"A": "l", "B": "b", "C": "r", "A'": "l", "B'": "br", "C'": "r"}
    t = {k: ((v[0](P) if callable(v[0]) else v[0]), v[1]) for k, v in (them or {}).items()}
    P, N = _them(P, N, t); return khoi(P, "A-B B-C A-A' B-B' C-C' A'-B' B'-C' A'-C' " + lien, "A-C " + dut, N)
def tg(k, *v):
    """Toa do diem tren doan: tg(.5, 'S', 'B') -> ham lay diem chia S->B theo ti so k."""
    a, b = v; return lambda P: (P[a][0] + (P[b][0] - P[a][0]) * k, P[a][1] + (P[b][1] - P[a][1]) * k)
def dtlg(goc, nhan="M", chieu=True):
    """Duong tron luong giac voi diem cuoi M cua goc (do), ke hinh chieu len hai truc."""
    import math
    from hinh import _svg, _ln, K
    R, cx, cy = 100, 150, 140; a = math.radians(goc); x, y = cx + R * math.cos(a), cy - R * math.sin(a); ax = 'stroke="#111" stroke-width="1.4"'
    b = f'<line x1="20" y1="{cy}" x2="280" y2="{cy}" {ax}/><path d="M284 {cy}l-8 -4v8z"/><line x1="{cx}" y1="268" x2="{cx}" y2="14" {ax}/><path d="M{cx} 8l-4 8h8z"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{K}" stroke-width="2"/>'
    b += "".join(f'<text x="{p}" y="{q}" font-style="italic">{t}</text>' for p, q, t in [(272, 132, "x"), (158, 20, "y"), (cx - 15, cy + 17, "O"), (cx + R + 6, cy + 18, "A"), (cx - R - 20, cy + 18, "A'"), (cx + 7, cy - R - 6, "B"), (cx + 7, cy + R + 18, "B'")])
    b += _ln((cx, cy), (x, y)) + (_ln((x, y), (x, cy), True) + _ln((x, y), (cx, y), True) if chieu else "")
    r = 26; g = a; pt = " ".join(f"{cx + r * math.cos(g * k / 30):.1f},{cy - r * math.sin(g * k / 30):.1f}" for k in range(31))
    b += f'<polyline points="{pt}" fill="none" stroke="#be123c" stroke-width="2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{K}"/><text x="{x + 14 * math.cos(a) - 6:.1f}" y="{y - 14 * math.sin(a) + 5:.1f}" font-style="italic">{nhan}</text>'
    return _svg(300, 276, b)
def dt_lg(fs, a=-2, b=2, ky=(-1.3, 1.3), nhan=(), s=46, tc=()):
    """Do thi ham luong giac, truc hoanh tu a*pi den b*pi, vach chia pi/2. fs: [(f, tu, den)] theo don vi pi; tc: tiem can dung (don vi pi)."""
    import math
    from hinh import _svg, _ln, K
    u = s * 1.35; X, Y = lambda x: (x - a) * u + 24, lambda y: (ky[1] - y) * s + 24; w, h = (b - a) * u + 54, (ky[1] - ky[0]) * s + 44; ax = 'stroke="#111" stroke-width="1.4"'; lb = ""; vien = 'stroke="#fff" stroke-width="3" paint-order="stroke"'
    v = f'<line x1="6" y1="{Y(0):.1f}" x2="{w - 8:.1f}" y2="{Y(0):.1f}" {ax}/><path d="M{w - 4:.1f} {Y(0):.1f}l-8 -4v8z"/><line x1="{X(0):.1f}" y1="{h - 4:.1f}" x2="{X(0):.1f}" y2="8" {ax}/><path d="M{X(0):.1f} 4l-4 8h8z"/><text x="{w - 14:.1f}" y="{Y(0) - 8:.1f}" font-style="italic">x</text><text x="{X(0) + 8:.1f}" y="15" font-style="italic">y</text><text x="{X(0) - 5:.1f}" y="{Y(0) + 15:.1f}" text-anchor="end" font-size="13" font-style="italic">O</text>'
    for k in range(math.ceil(a * 2), math.floor(b * 2) + 1):
        if k: n = ("−" if k < 0 else "") + ((str(abs(k) // 2) if abs(k) > 2 else "") + "π" if k % 2 == 0 else ("" if abs(k) == 1 else str(abs(k))) + "π/2"); v += f'<line x1="{X(k / 2):.1f}" y1="{Y(0) - 3:.1f}" x2="{X(k / 2):.1f}" y2="{Y(0) + 3:.1f}" {ax}/>'; lb += f'<text {vien} x="{X(k / 2):.1f}" y="{Y(0) + 16:.1f}" text-anchor="middle" font-size="11">{n}</text>'
    for k in range(math.ceil(ky[0]), math.floor(ky[1]) + 1):
        if k: v += f'<line x1="{X(0) - 3:.1f}" y1="{Y(k):.1f}" x2="{X(0) + 3:.1f}" y2="{Y(k):.1f}" {ax}/>'; lb += f'<text {vien} x="{X(0) - 6:.1f}" y="{Y(k) + 4:.1f}" text-anchor="end" font-size="11">{str(k).replace("-", "−")}</text>'
    v += "".join(_ln((X(t), 14), (X(t), h - 8), True) for t in tc)
    for f, p, q in fs:
        pt = [p + (q - p) * i / 120 for i in range(121)]; v += f'<polyline points="{" ".join(f"{X(t):.1f},{Y(f(t * math.pi)):.1f}" for t in pt)}" fill="none" stroke="{K}" stroke-width="2.4"/>'
    v += "".join(f'<text x="{X(p):.1f}" y="{Y(q):.1f}" font-size="15" font-style="italic">{t}</text>' for p, q, t in nhan)
    return _svg(round(w), round(h), v + lb)
def chopt(them=None, lien="", dut="", cheo=False, day="bh"):
    """S.ABCD bat ki (khong goi y vuong goc). day='bh' binh hanh, 'ht' hinh thang AD // BC, AD = 2BC, 'tg' tu giac thuong."""
    P = dict(A=(0, 0), B=(-1.1, -1.25), C=(2.1, -1.25), D=(3.2, 0), S=(.75, 2.7))
    if day == "ht": P.update(D=(3.6, 0), B=(-1.1, -1.25), C=(.7, -1.25))
    if day == "tg": P.update(C=(1.5, -1.5), D=(3.2, -.1))
    N = dict(S="t", A="tl", B="l", C="b", D="r"); dut = "S-A A-B A-D " + dut
    if cheo: P["O"] = tr(P["A"], P["C"]); N["O"] = "b"; dut += " A-C B-D"
    t = {k: ((v[0](P) if callable(v[0]) else v[0]), v[1]) for k, v in (them or {}).items()}
    P, N = _them(P, N, t); return khoi(P, "S-B S-C S-D B-C C-D " + lien, dut, N)
