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
