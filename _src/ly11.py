"""Vat li 11: lop vo mong tren thpt.py (file bai: _src/bai/li11_bai<N>.py, `from ly11 import bai`). Cu phap nhu _src/bai/k9.py, them:
  ~ bieu thuc       dong kiem tra so (khong hien len trang), sai thi build bao loi; gan(a, b) so sanh lech toi da 1%.
  ?so ... | bieu thuc | don vi     dap so viet duoc bang bieu thuc Python (math, e_ = 1.6e-19, k = 9e9), may doi chieu voi loi giai.
Trong $...$: tu doi < > thanh \\lt \\gt va dau phay thap phan. **chu** la chu dam. Hinh: _src/hinh_ly11.py. Soat nhanh: python3 _src/ly11.py [so bai]"""
import math, os, random, re
import hinh_ly11, k9
D = os.path.dirname(os.path.abspath(__file__))
MT = dict({x: v for x, v in vars(math).items() if x[0] != "_"}, e_=1.6e-19, k=9e9, me=9.1e-31, gan=lambda a, b, s=.01: abs(a - b) <= s * max(abs(a), abs(b)))
def _ct(m): return "$" + re.sub(r"(?<=\d),(?=\d)", "{,}", m[1].replace("<", "\\lt ").replace(">", "\\gt ")) + "$"
def bai(so, ten, em, trong, phieu, baitap):
    def loc(txt):
        out = []
        for l in txt.split("\n"):
            if l.startswith("~ "): assert eval(l[2:], dict(MT)), (so, l); continue
            if l.startswith("?so "): q, a, u = l.rsplit("|", 2); l = f"{q}| {round(float(eval(a, dict(MT))), 2)!r} |{u}"
            out.append(l)
        return "\n".join(out)
    key = f"li11-bai{so}"; rd = random.Random(key); cu = k9.KHO, k9.chu; goc = k9.chu
    k9.KHO = dict(vars(hinh_ly11)); k9.chu = lambda s: re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", re.sub(r"\$([^$]+)\$", _ct, goc(s)))
    try: P, B = k9._phieu(loc(phieu), rd), k9._baitap(loc(baitap), key, rd)
    finally: k9.KHO, k9.chu = cu
    for b in B: b["subj"] = "li"
    return dict(KEY=key, MON="li", LOP="11", SO=so, TEN=ten, EM=em, TRONG=[[x.strip() for x in l.split("|")] for l in trong.strip().split("\n")], PHIEU=P, BAI_TAP=B)
if __name__ == "__main__":
    import importlib, sys
    for n in sys.argv[1:] or map(str, range(1, 27)):
        if os.path.exists(f"{D}/bai/li11_bai{n}.py"):
            b = importlib.import_module(f"li11_bai{n}").B; c = [(len(s["mc"]), len(s["tf"]), len(s.get("sa", [])), len(s["es"])) for s in b["BAI_TAP"]]
            print(n, b["TEN"], "| phieu", len(b["PHIEU"]), "| cau", sum(map(sum, c)), c)
