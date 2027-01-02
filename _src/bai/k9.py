"""Doc noi dung bai KHTN 9 viet bang van ban thuan (xem README, muc "KHTN 9").

Phieu hoc tap:
  @@ Ten phan            tieu de phan (I, II, III)
  @ Ten hoat dong        muc chon; cac dong sau la de bai
  : cau co [[dung|sai|sai]]     moi dong mot doan, lua chon dung viet truoc (tu xao)
  * nhan :: dap an       mot hang ghep noi; danh sach lua chon o dong "% A | B | C"
  ! ghi nho
  @w Ten bai             muc viet; cac dong sau la de bai, dong "> " la goi y tra loi
Bai tap:
  # ma | ten bo | muc do | so phut
  ? cau hoi, roi "= dung", ba dong "- sai", "> loi giai"
  ?ds cau dung/sai, roi bon dong "+ y dung > giai thich" hoac "- y sai > giai thich"
  ?so cau hoi | dap so | don vi, roi "> loi giai"
  ?tl cau tu luan, roi "> loi giai"
Dong khong co ki hieu dau dong thi noi tiep dong truoc. `C2H5OH` -> cong thuc hoa hoc; {{bieu thuc}} -> ket qua Python (hinh, bang).
"""
import random, re
import hinh9
KHO = vars(hinh9)  # thpt.py doi tam sang kho hinh cua mon khac
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"); SUP = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")

def hoa(s):
    s = re.sub(r"\^(\d*[+-])", lambda m: m[1].translate(SUP), s)
    s = re.sub(r"(?<=[A-Za-z)\]])(\d+)", lambda m: m[1].translate(SUB), s)
    s = re.sub(r"->\[([^\]]*)\]", r"–(\1)→", s)
    return s.replace("->", "→").replace("(r)", "(r)").replace("^", "↑")
def chu(s):
    s = re.sub(r"\{\{(.+?)\}\}(?!\})", lambda m: str(eval(m[1], KHO)), s, flags=re.S)
    return re.sub(r"`([^`]+)`", lambda m: hoa(m[1]), s).strip()

def _dong(txt):
    """Gom cac dong noi tiep: [(ki hieu, noi dung)]."""
    out = []
    for l in txt.strip("\n").split("\n"):
        m = re.match(r"(@@|@w|@|\?ds|\?so|\?tl|\?|[:*%!#=>+-])\s+(.*)", l)
        if m: out.append([m[1], m[2]])
        elif l.strip():
            assert out, l
            out[-1][1] += "<br>" + l.strip()
    return out

def _phieu(txt, rd):
    P, phan, cur = [], None, None
    def xao(c): c = list(c); rd.shuffle(c); return c
    for k, v in _dong(txt):
        if k == "@@": phan = v; continue
        if k in ("@", "@w"):
            ten, _, de = v.partition("<br>")
            cur = dict(id=f"m{len(P) + 1}", loai="chon" if k == "@" else "viet", ten=chu(ten), de=chu(de))
            if phan: cur["phan"] = phan; phan = None
            if k == "@": cur.update(html="", dap=[], ngan=[])
            else: cur["o"] = True
            P.append(cur); continue
        if k == ":":
            def o(m):
                c = [chu(x) for x in m[1].split("|")]; assert len(c) > 1 and len(set(c)) == len(c), m[0]
                cur["dap"].append(c[0]); cur["ngan"].append(xao(c)); return "{%d}" % (len(cur["dap"]) - 1)
            cur["html"] += "<p>" + chu(re.sub(r"\[\[([^\[\]]+(?:\[[^\[\]]*\][^\[\]]*)*)\]\]", o, v)) + "</p>"
        elif k == "%": cur["_nhan"] = [chu(x) for x in v.split("|")]
        elif k == "*":
            a, b = [chu(x) for x in v.rsplit("::", 1)]; assert b in cur["_nhan"], (b, cur["_nhan"])
            cur["html"] += f'<div class="cd-row"><b>{a}</b>{{{len(cur["dap"])}}}</div>'; cur["dap"].append(b); cur["ngan"].append(cur["_nhan"])
        elif k == "!": cur["ghi"] = "Ghi nhớ: " + chu(v)
        elif k == ">": cur["mau"] = chu(v)
        else: raise ValueError((k, v))
    for m in P:
        m.pop("_nhan", 0); assert m.get("dap") or m.get("mau"), m["ten"]
        assert m["de"] or m["loai"] == "chon", m["ten"]
        if not m["de"]: m["de"] = "Chọn cụm từ thích hợp cho mỗi chỗ trống."
        assert not any("$" in x for o in m.get("ngan", []) for x in o), m["ten"]
    return P

def _vn(x): return ("−" if x < 0 else "") + f"{abs(x):,.10f}".rstrip("0").rstrip(".").replace(",", " ").replace(".", ",")
def _baitap(txt, key, rd):
    B, cur = [], None; vt = []
    for k, v in _dong(txt):
        if k == "#":
            ma, ten, muc, t = [x.strip() for x in v.split("|")]
            B.append(dict(id=f"{key}-{ma}", subj="khtn", title=ten, level=muc, time=int(t), mc=[], tf=[], sa=[], es=[])); continue
        b = B[-1]
        if k == "?": cur = dict(q=chu(v), o=[]); b["mc"].append(cur)
        elif k == "?ds": cur = dict(q=chu(v), s=[]); b["tf"].append(cur)
        elif k == "?so":
            q, a, u = v.rsplit("|", 2); a = float(eval(a)); cur = dict(q=chu(q), a=int(a) if a == int(a) else a); b["sa"].append(cur)
            assert abs(round(a, 2) - a) < 1e-9, v
            if u.strip(): cur["unit"] = chu(u)
        elif k == "?tl": cur = dict(q=chu(v)); b["es"].append(cur)
        elif "s" in cur:
            t, e = v.split(" > ", 1); cur["s"].append(dict(t=chu(t), a=k == "+", e=("Đúng. " if k == "+" else "Sai. ") + chu(e)))
        elif k == "=": assert not cur["o"], v; cur["o"].append(chu(v)); cur["a"] = 0
        elif k == "-": cur["o"].append(chu(v))
        elif k == ">": cur["e"] = chu(v)
        else: raise ValueError((k, v))
    for b in B:
        for c in b["mc"]:
            assert len(c["o"]) == 4 == len(set(c["o"])) and c.get("e") and "a" in c, c["q"]
            if not vt: vt = [0, 1, 2, 3]; rd.shuffle(vt)
            i = vt.pop(); d = c["o"].pop(0); rd.shuffle(c["o"]); c["o"].insert(i, d); c["a"] = i
        for c in b["tf"]: assert len(c["s"]) == 4 and len({x["a"] for x in c["s"]}) == 2, c["q"]
        for c in b["sa"]:
            e = c["e"].replace("{,}", ",").replace("\\,", " "); assert _vn(c["a"]) in e or _vn(c["a"]).replace(" ", "") in e, (c["q"], c["a"])
        for c in b["es"]: assert c.get("e"), c["q"]
        p = [(len(b["mc"]), "trắc nghiệm"), (len(b["tf"]), "Đúng/Sai"), (len(b["sa"]), "trả lời ngắn"), (len(b["es"]), "tự luận")]
        b["note"] = " · ".join(f"{n} {t}" for n, t in p if n) + ", có lời giải từng câu"
        if not b["sa"]: del b["sa"]
    return B

def bai(so, ten, em, trong, phieu, baitap):
    """trong: cac dong "bieu tuong | tieu de | mo ta" cho khung "Trong bai nay"."""
    key = f"khtn9-bai{so}"; rd = random.Random(key)
    return dict(KEY=key, SO=so, TEN=ten, EM=em, TRONG=[[x.strip() for x in l.split("|")] for l in trong.strip().split("\n")],
                PHIEU=_phieu(phieu, rd), BAI_TAP=_baitap(baitap, key, rd))
