"""Vat li 10: lop boc quanh thpt.bai. Moi bai la mot file _src/bai/li10_bai<N>.py:  from ly10 import bai; B = bai(so, ten, emoji, trong, phieu, baitap)
Cu phap noi dung nhu _src/bai/k9.py, hinh {{ham(...)}} lay tu _src/hinh_ly10.py, them:
  - trong $...$ viet so thap phan 0,5 va dau <, > binh thuong, may tu doi sang KaTeX;
  - ba phuong an sai viet chung mot dong: "- a ;; b ;; c";
  - cuoi dong co the ghi " ~~ bieu thuc Python" de may tu soat khi dung trang (khong hien len trang):
      dong "= ..."        so dau tien trong dap an phai bang bieu thuc (sai lech duoi 1,5%)
      dong "+ ..." / "- " bieu thuc phai dung / phai sai;  cac dong khac: phai dung
"""
import math, re
import hinh_ly10, thpt
MU = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
def gan(a, b, s=.01): return abs(a - b) <= s * max(abs(a), abs(b), 1e-12)
ENV = dict(vars(math), gan=gan, sd=lambda x: math.sin(math.radians(x)), cd=lambda x: math.cos(math.radians(x)), td=lambda x: math.tan(math.radians(x)))
def _so(s):
    s = s.replace("{,}", ",").replace("\\,", " ").replace("−", "-").replace("\\cdot", "·")
    m = re.search(r"(-?\d+(?: \d{3})*(?:,\d+)?)(?:\s*·\s*10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+|\^\{?(-?\d+)\}?))?", s); assert m, s
    return float(m[1].replace(" ", "").replace(",", ".")) * 10 ** int(m[3] or (m[2] or "⁰").translate(MU))
def _toan(m): return re.sub(r"(?<=\d),(?=\d)", "{,}", m[0]).replace("<", "\\lt ").replace(">", "\\gt ")
def _dong(l):
    l, _, kt = l.partition(" ~~ ")
    if kt:
        v = eval(kt, dict(ENV)); ok = gan(_so(l[2:]), v, .015) if l[0] == "=" else (not v if l[0] == "-" else bool(v))
        assert ok, f"SAI SO: {l} ~~ {kt} = {v}"
    if l.startswith("?so "): q, a, u = l.rsplit("|", 2); l = f"{q}| {round(eval(a, dict(ENV)), 6)} |{u}"
    l = re.sub(r"\$[^$]*\$", _toan, l)
    l = re.sub(r" < ", " &lt; ", l)
    return re.sub(r"\{\{(\w+\(.*?\))\}\}(?!\})", lambda m: str(eval(m[1], vars(hinh_ly10))), l).rstrip()
def _tach(s): return re.sub(r"^- .* ;; .*$", lambda m: m[0].replace(" ;; ", "\n- "), s, flags=re.M)  # ba phuong an sai viet chung mot dong, cach nhau ";;"
def bai(so, ten, em, trong, phieu, baitap):
    f = lambda s: "\n".join(_dong(l) for l in _tach(s).split("\n"))
    return thpt.bai("li10", so, ten, em, trong, f(phieu), f(baitap))
