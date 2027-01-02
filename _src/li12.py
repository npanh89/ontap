"""Vat li 12: ham bai() cho cac file _src/bai/li12_bai<N>.py (trang va Menu do _src/thpt.py tu gom).
Cu phap nhu dau file _src/bai/k9.py, them:
  - cuoi dong dap an (=, +, -, :) co the ghi " ## bieu thuc" de may tu tinh lai: bieu thuc so thi so voi so dau tien trong dong
    (sai lech duoi 1%; dong co dau "=" thi lay so sau dau "=" cuoi), bieu thuc dung/sai thi phai khop voi dong do. Phan nay khong hien tren trang.
  - trong $...$: dau phay thap phan va dau <, > tu doi cho dung KaTeX.
Hinh: _src/hinh_li12.py."""
import math, random, re
import k9, hinh_li12
HANG = dict(pi=math.pi, sqrt=math.sqrt, sin=lambda d: math.sin(math.radians(d)), cos=lambda d: math.cos(math.radians(d)), ln=math.log, exp=math.exp, R=8.31, k=1.38e-23, NA=6.02e23, e=1.6e-19, u=931.5, uk=1.66e-27, c=3e8, MeV=1.6e-13, abs=abs, round=round)
_SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
def so_dau(s):
    """So dau tien trong chuoi (hieu 1,6.10^-19, 1,6·10⁻¹⁹, $1,6\\cdot10^{-19}$, 1 200)."""
    s = s.replace("{,}", ",").replace("−", "-").replace("\\,", " ").replace("$", "")
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+", lambda m: "^" + m[0].translate(_SUP), s)
    s = s.split("=")[-1] if "=" in s else s
    m = re.search(r"(-?\d[\d ]*(?:,\d+)?)(?:\s*(?:\\cdot|·|×|\.)\s*10\^\{?(-?\d+)\}?)?", s); assert m, s
    p = re.match(r"(-?)10\^\{?(-?\d+)\}?", s[m.start():])
    if p: return (-1 if p[1] else 1) * 10.0 ** int(p[2])
    return float(m[1].replace(" ", "").replace(",", ".")) * 10.0 ** int(m[2] or 0)
def _kiem(txt, ten):
    out = []; n = 0
    for l in txt.split("\n"):
        if " ## " in l:
            l, bt = l.rsplit(" ## ", 1); v = eval(bt, dict(HANG)); n += 1
            if isinstance(v, bool): assert v == (l[0] in "+=:>"), (ten, l, bt)
            else:
                x = so_dau(re.sub(r"^.\s+", "", l).split(" > ")[0] if l[0] in "=+-" else l)
                assert abs(x - v) <= .01 * max(abs(v), 1e-300), (ten, l, x, v)
        out.append(l)
    return "\n".join(out), n
def _toan(s):
    def f(m):
        x = re.sub(r"(?<=\d),(?=\d)", "{,}", m[1]); return "$" + x.replace("<", r"\lt ").replace(">", r"\gt ") + "$"
    return re.sub(r"\$([^$\n]+)\$", f, s)
def bai(so, ten, em, trong, phieu, baitap):
    key = f"li12-bai{so}"; rd = random.Random(key); (phieu, n1), (baitap, n2) = _kiem(phieu, key), _kiem(baitap, key)
    cu, k9.KHO = k9.KHO, vars(hinh_li12)
    try: P, B = k9._phieu(_toan(phieu), rd), k9._baitap(_toan(baitap), key, rd)
    finally: k9.KHO = cu
    for b in B: b["subj"] = "li"
    return dict(KEY=key, MON="li", LOP="12", SO=so, TEN=ten, EM=em, TRONG=[[x.strip() for x in l.split("|")] for l in trong.strip().split("\n")], PHIEU=P, BAI_TAP=B, KIEM=n1 + n2)
