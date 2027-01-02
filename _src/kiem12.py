# Kiem tra dap an cac bai Toan 12 bang sympy: python3 _src/kiem12.py toan12_bai13 ...   (can: pip install sympy antlr4-python3-runtime==4.11)
import importlib, pathlib, sys
W = str(pathlib.Path(__file__).parent) + "/"; sys.dont_write_bytecode = True; sys.path[:0] = [W, W + "bai"]
from sympy import *
from sympy.parsing.latex import parse_latex
import re, soan12
x, y, z, t, m, a, b, c, n = symbols("x y z t m a b c n", real=True); R = Rational
def I_(f, p, q, bien=x):
    if isinstance(f, Abs):   # tach can tai cac nghiem
        g = f.args[0]; M = [p] + sorted(r for r in solve(g, bien) if p < r < q) + [q]
        return simplify(sum(Abs(integrate(g, (bien, u, w))) for u, w in zip(M, M[1:])))
    return simplify(integrate(f, (bien, p, q)))
def dai(u): return sqrt(sum(sympify(i) ** 2 for i in u))
def vh(u, w): return sum(sympify(i) * j for i, j in zip(u, w))
def ch(u, w): return (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
def tru(u, w): return tuple(sympify(i) - j for i, j in zip(u, w))   # vecto WU = U - W
def cosv(u, w): return vh(u, w) / dai(u) / dai(w)
def kc(M, P): return Abs(vh(P[:3], M) + P[3]) / dai(P[:3])          # khoang cach diem - mat phang (A,B,C,D)
def gan(p, q, e=0.5): return abs(float(p) - float(q)) <= e
def tron(p, k=0): return round(float(p) + 1e-12, k)
def tpv(nhom, ts, q):   # tu phan vi thu q cua mau ghep nhom; nhom: cac dau mut
    N = sum(ts); p = R(q * N, 4); cf = 0
    for i, f in enumerate(ts):
        if cf + f >= p: return nhom[i] + (p - cf) / f * (nhom[i + 1] - nhom[i])
        cf += f
def tb(nhom, ts): return R(sum(f * (Rational(nhom[i]) + nhom[i + 1]) / 2 for i, f in enumerate(ts)), sum(ts))
def ps(nhom, ts): u = tb(nhom, ts); return sum(f * ((Rational(nhom[i]) + nhom[i + 1]) / 2 - u) ** 2 for i, f in enumerate(ts)) / sum(ts)
def doc(s):
    g = re.findall(r"\$([^$]*)\$", s)
    if not g: g = [s]
    s = g[0].replace("{,}", ".").replace(r"\,", "").replace(r"\left", "").replace(r"\right", "").replace("dfrac", "frac").replace(r"\%", "")
    if "=" in s and ";" not in s: s = s.split("=")[-1]
    s = re.sub(r"\+\s*C\s*$", "", s).replace(r"\displaystyle", "")
    s = re.sub(r"\\frac\s*(\\pi|\d|[a-z])\s*(\\pi|\d|[a-z])", r"\\frac{\1}{\2}", s); s = re.sub(r"\\sqrt\s*(\d|[a-z])", r"\\sqrt{\1}", s)
    p = re.fullmatch(r"\s*(?:\\vec\{?\w\}?\s*=\s*|[A-Z]\w*'?)?\((.*;.*)\)\s*", s)
    L = lambda q: parse_latex(q).subs({Symbol(k): w for k, w in dict(x=x, y=y, z=z, t=t, m=m, a=a, b=b, c=c, n=n, e=E, pi=pi).items()}).doit()
    return tuple(L(q) for q in p[1].split(";")) if p else L(s)
def bang(p, q):
    if isinstance(p, tuple) or isinstance(q, tuple): return len(p) == len(q) and all(bang(i, j) for i, j in zip(p, q))
    d = simplify(nsimplify(sympify(p)) - nsimplify(sympify(q)))
    if d.free_symbols: return all(abs(N(d.subs({u: w + R(i, 3) for i, u in enumerate(sorted(d.free_symbols, key=str))}))) < 1e-9 for w in (R(7, 10), R(9, 5)))
    return d == 0 or (d.is_number and abs(N(d)) < 1e-9)
loi = co = tong = 0
for mod in sys.argv[1:]:
    soan12.KT.clear(); importlib.import_module(mod)
    for loai, q, da, sai, k in list(soan12.KT):
        tong += 1
        if not k: continue
        co += 1
        try:
            g = eval(k, globals())
            if loai == "mc":
                if g is True or g is true: ok = True
                elif g is False or g is false: ok = False
                else:
                    ok = bang(doc(da), g)
                    for s in sai:
                        try: trung = bang(doc(s), g)
                        except Exception: trung = False
                        if trung: ok = False; print("  TRUNG phuong an", s)
            elif loai == "sa": ok = abs(float(g) - da) < 1e-9
            elif loai == "tf": ok = bool(g) == da
            else: ok = all(bool(i) for i in g) if isinstance(g, (list, tuple)) else bool(g)
            if not ok: loi += 1; print("SAI", mod, loai, q[:110], "| ghi:", da, "| tinh:", g)
        except Exception as e: loi += 1; print("LOI", mod, loai, q[:110], "|", da, "|", k, "|", repr(e)[:150])
print(f"{co}/{tong} cau/y co kiem tra, {loi} loi")
