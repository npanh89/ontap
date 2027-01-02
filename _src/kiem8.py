"""Kiem tra cac bai Toan 8 viet bang t8.py: python3 _src/kiem8.py 23 24 ...
Thu moi chuoi dang thuc trong $...$ bang so ngau nhien, tim phuong an trung nhau, dap an khong co trong loi giai. Dong in ra la cho can doc lai, khong nhat thiet la sai."""
import importlib, math, pathlib, random, re, sys
W = pathlib.Path(__file__).parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(W), str(W / "bai")]
def nhom(s, i):  # s[i] == "{" -> (noi dung, vi tri sau)
    d = 0
    for j in range(i, len(s)):
        d += (s[j] == "{") - (s[j] == "}")
        if d == 0: return s[i + 1:j], j + 1
    raise ValueError
def py(s):
    s = s.replace("{,}", ".").replace("^\\circ", "").replace("\\%", "/100"); s = re.sub(r"\\(left|right|,|;|!|quad)|\\ |~", "", s); s = re.sub(r"(?<=\d)\s+(?=\d{3}\b)", "", s)
    t, i = [], 0
    while i < len(s):
        c = s[i]
        if c.isspace(): i += 1
        elif m := re.match(r"\d+(\.\d+)?", s[i:]): t.append(("v", m[0])); i += len(m[0])
        elif s.startswith("\\dfrac{", i) or s.startswith("\\frac{", i): a, i = nhom(s, s.index("{", i)); b, i = nhom(s, i); t.append(("v", f"(({py(a)})/({py(b)}))"))
        elif s.startswith("\\sqrt{", i): a, i = nhom(s, i + 5); t.append(("v", f"sqrt({py(a)})"))
        elif s.startswith("\\widehat{", i): a, i = nhom(s, i + 8); t.append(("v", "V['g" + a.replace("'", "_") + "']"))
        elif m := re.match(r"\\(cdot|times)", s[i:]): t.append(("o", "*")); i += len(m[0])
        elif m := re.match(r"\\pi(?![a-z])", s[i:]): t.append(("v", "pi")); i += 3
        elif m := re.match(r"[fghPQ]\([^()]*\)", s[i:]): t.append(("v", "V['" + re.sub(r"\W", "_", m[0]) + "']")); i += len(m[0])
        elif m := re.match(r"S_\{(\w+)\}|[A-Z][A-Z']*(_\d)?|[a-z](_\{?\w+\}?)?", s[i:]): t.append(("v", "V['" + re.sub(r"\W", "_", m[0]) + "']")); i += len(m[0])
        elif c == "^":
            if s[i + 1] == "{": a, i = nhom(s, i + 1)
            else: a = s[i + 1]; i += 2
            t[-1] = ("v", f"({t[-1][1]})**({py(a)})") if t[-1][0] == "v" else ("c", f")**({py(a)})")
        elif c in "([": t.append(("m", "(")); i += 1
        elif c in ")]": t.append(("c", ")")); i += 1
        elif c in "+-−*/:": t.append(("o", {"−": "-", ":": "/"}.get(c, c))); i += 1
        else: raise ValueError(c + s[i:i + 9])
    r = ""; truoc = None
    for k, v in t:
        if truoc in ("v", "c") and k in ("v", "m"): r += "*"
        r += v; truoc = k
    if not r: raise ValueError
    return r
class Bien(dict):
    def __missing__(s, k): s[k] = s["rd"].uniform(1.1, 3.9); return s[k]
def tinh(e, sd):
    V = Bien(rd=random.Random(sd)); [V[c] for c in "xyzabcmnkt"]; return eval(e, dict(V=V, sqrt=math.sqrt, pi=math.pi)), len(V) > 11 or "V['" in e
def bang(a, b, sai=1e-7):
    for sd in (1, 2, 3):
        try: x, y = tinh(a, sd)[0], tinh(b, sd)[0]
        except (ZeroDivisionError, OverflowError, TypeError, SyntaxError): return None
        except ValueError: return None
        if isinstance(x, complex) or isinstance(y, complex): return None
        if abs(x - y) > sai * max(1, abs(x), abs(y)): return False
    return True
LE = re.compile(r"^-?\(*V\['\w+'\]\)*$")
def nghiem(A, B):  # nghiem cua phuong trinh bac nhat an x, None neu khong phai
    if "V[" not in A + B or re.search(r"V\['(?!x'\])", A + B): return None
    try: g = [eval(A, dict(V=dict(x=t), sqrt=math.sqrt, pi=math.pi)) - eval(B, dict(V=dict(x=t), sqrt=math.sqrt, pi=math.pi)) for t in (1.3, 2.9, 5.7)]
    except (ZeroDivisionError, ValueError): return None
    a = (g[1] - g[0]) / 1.6; return round(1.3 - g[0] / a, 6) if abs(a) > 1e-9 and abs(g[0] + a * 4.4 - g[2]) < 1e-7 else None
def soat_nghiem(s, ten):  # cac phuong trinh trong cung mot dong loi giai phai cung nghiem
    for dong in s.split("<br>"):
        ds = []
        for f in re.findall(r"\$([^$]+)\$", dong):
            for d in re.split(r";|,(?!\})|\\(?:ne|le|lt|ge|gt|approx)\b", f):
                p = d.split("=")
                if len(p) != 2: continue
                try: n = nghiem(py(p[0]), py(p[1]))
                except (ValueError, IndexError): continue
                if n is not None: ds.append((n, d.strip()))
        if len({n for n, _ in ds}) > 1: print("  NGHIEM KHAC NHAU", ten, ds)
def soat(s, ten):
    for f in re.findall(r"\$([^$]+)\$", s):
        if re.search(r"\\(ne|le|lt|ge|gt|backsim|perp|parallel|triangle|in)\b", f) and "=" not in f: continue
        for doan in re.split(r";|\\(?:ne|le|lt|ge|gt|backsim|in)\b|,(?!\})", f):
            p = re.split(r"(=|\\approx)", doan)
            for a, d, b in zip(p[::2], p[1::2], p[2::2]):
                try: A, B = py(a), py(b)
                except (ValueError, IndexError): continue
                so = "V[" not in A + B
                if not so and (LE.match(A) or LE.match(B)): continue
                if re.search(r"V\['([A-Z]_*[A-Z]|g|S_)", A + B): continue  # dai luong hinh hoc (AB, goc, dien tich)
                r = bang(A, B, 1e-7 if d == "=" else .02)
                if r is False and not (len(p) == 3 and ("V[" not in B or nghiem(A, B) is not None)): print(f"  {'SAI SO' if so else 'kiem ' + str(len(p) // 2 + 1)} {ten}: {a.strip()} {d} {b.strip()}")
trong = lambda s: re.sub(r"[\s$]|\\[,;]", "", s)
def main(so):
    m = importlib.import_module(f"toan8_bai{so}"); print(f"== Bài {so}:", [(len(b["mc"]), len(b["tf"]), len(b.get("sa", [])), len(b["es"])) for b in m.BAI_TAP], sum(len(b.get(k, [])) for b in m.BAI_TAP for k in ("mc", "tf", "sa", "es")), "câu, phiếu", len(m.PHIEU))
    for p in m.PHIEU:
        for k in ("de", "html", "ghi", "mau"): soat(p.get(k, ""), p["id"])
    thay = {}
    for b in m.BAI_TAP:
        for k in ("mc", "tf", "sa", "es"):
            for i, c in enumerate(b.get(k, [])):
                ten = f"{b['id'][-2:]}.{k}{i + 1}"; soat(c["q"], ten); soat(c.get("e", ""), ten); soat_nghiem((c["q"] + " " if k != "es" and k != "tf" else "") + c.get("e", ""), ten)
                if (q := trong(c["q"] + "".join(c.get("o", [])))) in thay: print("  TRUNG", ten, thay[q])
                thay[q] = ten
                if k == "tf":
                    for s in c["s"]:
                        soat(s["e"], ten)
                        if s["a"]: soat(s["t"], ten)
                    if sum(s["a"] for s in c["s"]) in (0, 4): print("  Đ/S một màu", ten)
                if k == "sa" and trong(f"{abs(c['a']):g}".replace(".", "{,}")) not in re.sub(r"(?<=\d) (?=\d{3})|\.(?=\d{3})", "", trong(c["e"])).replace(",", "{,}").replace("{{{,}}}", "{,}").replace("{{,}}", "{,}"): print("  đáp số không thấy trong lời giải", ten, c["a"])
                if k == "mc":
                    dung = c["o"][c["a"]]
                    if trong(dung) not in trong(c["e"]) and "$" in dung: print("  đáp án không thấy trong lời giải", ten, dung)
                    for j, o in enumerate(c["o"]):
                        if j == c["a"] or o[0] != "$" or dung[0] != "$" or "=" in o: continue
                        try:
                            if bang(py(o.strip("$")), py(dung.strip("$"))): print("  HAI PHUONG AN BANG NHAU", ten, o, dung)
                        except (ValueError, IndexError): pass
if __name__ == "__main__":
    for x in sys.argv[1:]: main(x)
