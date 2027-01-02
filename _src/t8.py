"""Doc noi dung bai hoc Toan 8 viet gon trong _src/bai/toan8_baiN.py -> KEY, PHIEU, BAI_TAP (dung khuon build.py can).

PHIEU:  == ten phan | # c id Ten hoat dong (loai chon) | # v id Ten (loai viet) | dong thuong = de bai | | dong noi dung | - hang "nhan :: [[..]]" | ! ghi nho | > goi y tra loi
        o chon: [[dung|sai|sai]] (dap an dung viet TRUOC, thu tu hien ra duoc xao), chi dung chu Unicode.
BAI TAP: == cb|lt|nc phut | ? trac nghiem, > dung | sai | sai | sai, = loi giai | ?? Dung/Sai, + y dung :: giai thich, - y sai :: giai thich
        ?= tra loi ngan :: dap so :: don vi | ?! tu luan. Dong khong co dau hieu o dau thi noi vao dong truoc bang <br>.
Trong $...$: \\f{a}{b}=\\dfrac, *=\\cdot, !=, <=, >=, <, >, ∠ABC = mu goc, °, △, ∽, ⊥, so thap phan viet 2,5. Hinh: @ham(...)@ goi ham trong hinh8.py."""
import random, re
import hinh8
MA = [(r"\\f\{", r"\\dfrac{"), (r"!=", r"\\ne "), (r"<=", r"\\le "), (r">=", r"\\ge "), (r"<", r"\\lt "), (r">", r"\\gt "), (r"\*", r"\\cdot "), (r"∠(\w'?)(\w'?)(\w'?)", r"\\widehat{\1\2\3}"), (r"∠(\w'?)", r"\\widehat{\1}"),
      (r"°", r"^\\circ "), (r"△", r"\\triangle "), (r"∽", r"\\backsim "), (r"⊥", r"\\perp "), (r"≈", r"\\approx "), (r"(\d),(\d)", r"\1{,}\2"), (r"%", r"\\%"), (r"(?<!/)//(?!/)", r"\\parallel ")]
def _ma(m):
    s = m.group(0)
    for a, b in MA: s = re.sub(a, b, s)
    mo, doi = [], {}  # ngoac bao phan so thi dung \\left( \\right)
    for i, c in enumerate(s):
        if c in "([": mo.append(i)
        elif c in ")]" and mo and "\\dfrac" in s[(j := mo.pop()):i]: doi[j], doi[i] = "\\left" + s[j], "\\right" + c
    return "".join(doi.get(i, c) for i, c in enumerate(s))
def td(s):  # doi viet tat trong cong thuc, chen hinh
    hinh = []
    def h(m): hinh.append(eval(m.group(1), vars(hinh8))); return f"\x00{len(hinh) - 1}\x00"
    s = re.sub(r"@(\w+\(.*?\))@", h, s, flags=re.S)
    assert s.count("$") % 2 == 0, s
    s = re.sub(r"\$[^$]+\$", _ma, s)
    return re.sub("\x00(\\d+)\x00", lambda m: hinh[int(m.group(1))], s).strip()
def _khoi(txt, dau):  # tach thanh [(dau hieu, noi dung)]
    r = []
    for d in txt.strip().split("\n"):
        d = d.strip()
        if not d: continue
        k = next((k for k in dau if d.startswith(k + " ")), None)
        if k: r.append([k, d[len(k) + 1:].strip()])
        else: assert r, d; r[-1][1] += "<br>" + d
    return r
def phieu(txt, seed):
    ds, phan, rd = [], None, random.Random(seed)
    for k, s in _khoi(txt, ["==", "#", "|", "-", "!", ">", "~"]):
        if k == "==": phan = s; continue
        if k == "#":
            dau, _, de = s.partition("<br>"); loai, id, ten = dau.split(" ", 2)
            m = dict(id=id, loai={"c": "chon", "v": "viet"}[loai], ten=ten, de=td(de))
            if phan: m = dict(phan=phan, **m); phan = None
            m.update(dict(html="", dap=[], ngan=[]) if loai == "c" else dict(o=True)); ds.append(m); continue
        m = ds[-1]
        if k == "!": m["ghi"] = (m["ghi"] + "<br>" if m.get("ghi") else "") + td(s); continue
        if k == ">": m["mau"] = td(s); continue
        def o(g):
            c = [x.strip() for x in g.group(1).split("|")]; assert len(set(c)) == len(c) > 1 and "$" not in g.group(1), c
            m["dap"].append(c[0]); c = c[:]; rd.shuffle(c); m["ngan"].append(c); return "{%d}" % (len(m["dap"]) - 1)
        s = re.sub(r"\[\[(.*?)\]\]", o, td(s))
        if k == "-": a, b = s.split("::"); m["html"] += f'<div class="cd-row"><span>{a.strip()}</span>{b.strip()}</div>'
        else: m["html"] += f"<p>{s}</p>" if "<div" not in s else s
    assert len({m["id"] for m in ds}) == len(ds)
    for m in ds: assert m["de"] or m["loai"] == "chon"; assert m.get("mau") or m.get("dap"), m["ten"]
    return ds
BO = dict(cb=("Bài tập cơ bản", "Cơ bản"), lt=("Bài tập luyện thêm", "Vừa"), nc=("Bài tập vận dụng", "Nâng cao"))
def _xao(s, rd):  # dap an dung trai deu A-D
    n = len(s["mc"]); vt = [i % 4 for i in range(n)]
    while True:
        rd.shuffle(vt)
        if not any(vt[i] == vt[i + 1] == vt[i + 2] for i in range(n - 2)): break
    for c, a in zip(s["mc"], vt):
        sai = c["o"][1:]; rd.shuffle(sai); c["o"] = sai[:a] + [c["o"][0]] + sai[a:]; c["a"] = a
def baitap(key, txt):
    ds = []
    for k, s in _khoi(txt, ["==", "??", "?=", "?!", "?", ">", "=", "+", "-"]):
        if k == "==":
            ma, phut = s.split(); ds.append(dict(id=f"{key}-{ma}", subj="toan", title=BO[ma][0], level=BO[ma][1], time=int(phut), note="", mc=[], tf=[], sa=[], es=[])); continue
        b = ds[-1]
        if k == "?": c = dict(q=td(s), o=[], a=0, e=""); b["mc"].append(c)
        elif k == "??": c = dict(q=td(s), s=[]); b["tf"].append(c)
        elif k == "?=": q, a, *u = s.split("::"); c = dict(q=td(q), a=float(a.strip().replace(",", ".").replace("−", "-")), e="", **({"unit": u[0].strip()} if u else {})); c["a"] = int(c["a"]) if c["a"] == int(c["a"]) else c["a"]; b["sa"].append(c)
        elif k == "?!": c = dict(q=td(s), e=""); b["es"].append(c)
        elif k == ">": c["o"] = [td(x) for x in s.split(" | ")]; assert len(c["o"]) == len(set(c["o"])) == 4, c
        elif k == "=": c["e"] = td(s)
        else: t, e = s.split("::"); c["s"].append(dict(t=td(t), a=k == "+", e=("Đúng. " if k == "+" else "Sai. ") + td(e)))
    for b in ds:
        for c in b["mc"]: assert c["o"] and c["e"], c
        for c in b["sa"] + b["es"]: assert c["e"], c
        for c in b["tf"]: assert len(c["s"]) == 4, c
        _xao(b, random.Random(b["id"]))
        b["note"] = " · ".join(f"{len(b[k])} {t}" for k, t in (("mc", "trắc nghiệm"), ("tf", "Đúng/Sai"), ("sa", "trả lời ngắn"), ("es", "tự luận")) if b[k]) + ", có lời giải từng câu"
    return ds
def doc(so, ph, bt):
    key = f"toan8-bai{so}"
    return key, phieu(ph, key), baitap(key, bt)
