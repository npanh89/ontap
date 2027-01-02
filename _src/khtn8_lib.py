# Soan bai "Hoc theo bai" KHTN 8 bang van ban gon. Moi bai la _src/bai/khtn8_baiNN.py, goi:
#   META, KEY, PHIEU, BAI_TAP = doc(NN, r"""...""", hinh={"ten": "<svg>"})
# Bai co META tu duoc dua vao BAI va Menu (xem ds_bai, menu_bai), khong can khai bao trong build.py.
#
# TEN ten bai | bieu tuong          IC bieu tuong | tieu de | mo ta   (cac o "Trong bai nay")
# PHAN I. Hinh thanh kien thuc      bat dau mot phan cua phieu
# @ id | Ten hoat dong              cac dong sau: de: / ghi: / mau: (co mau = cau viet); dong thuong = doan van co o trong [[dung|sai|sai]]
#   = nhan => dap an                hang ghep doi, lua chon la tap cac dap an (them bang dong "them: a | b")
# === ma | Ten bo | muc do | phut   bat dau mot bo bai tap
# ? cau hoi / + dung / - sai / > loi giai        trac nghiem (vi tri dap an tu xao, on dinh)
# T cau hoi / + y dung | giai thich / - y sai | giai thich
# S cau hoi / = dap so | don vi | bieu thuc kiem tra / > loi giai
# E cau tu luan / > loi giai
# {{ten}} = hinh. Nhieu dong "> " duoc noi bang <br>.
import glob, os, random, re
from mach import fig
MAU = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)", "rgba(251,191,36,.2)", "rgba(52,211,153,.2)"]

def doc(so, text, hinh=None):
    text = re.sub(r"(?<![A-Za-z_])([A-Za-z]|Fe)_([A-Z]|[nxy](?=O|\b))", r"\1<sub>\2</sub>", text).replace("O_y", "O<sub>y</sub>")
    hinh = hinh or {}; rng = random.Random(f"khtn8-{so}")
    tach = lambda s, n=-1: [x.strip() for x in s.split("|", n)]
    for k, v in hinh.items(): text = text.replace("{{%s}}" % k, fig(v).replace("\n", ""))
    assert "{{" not in text, text[text.find("{{"):][:60]
    meta = dict(so=so, ic=[]); phieu, bt = [], []; phan = cur = bo = None; mode = ""
    for raw in text.strip().split("\n"):
        d = raw.strip()
        if not d: continue
        if d.startswith("TEN "): meta["ten"], meta["emoji"] = tach(d[4:])
        elif d.startswith("IC "): meta["ic"].append(tach(d[3:]))
        elif d.startswith("PHAN "): phan = d[5:]
        elif d.startswith("=== "):
            a, b, c, t = tach(d[4:]); bo = dict(id=f"khtn8-bai{so}-{a}", subj="khtn", title=b, level=c, time=int(t), note="", mc=[], tf=[], sa=[], es=[]); bt.append(bo); cur = None
        elif d.startswith("@ "):
            a, b = tach(d[2:], 1); cur = dict(id=a, ten=b, de="", _p=[], _h=[], _them=[]); mode = "@"; phieu.append(cur)
            if phan: cur["phan"] = phan; phan = None
        elif bo is None:
            m = re.match(r"(de|ghi|mau|them): (.*)", d)
            if m and m[1] == "them": cur["_them"] = tach(m[2])
            elif m: cur[m[1]] = (cur[m[1]] + "<br>" if cur.get(m[1]) else "") + m[2]
            elif d.startswith("= "): cur["_h"].append([x.strip() for x in d[2:].split("=>")])
            else: cur["_p"].append(d)
        elif d[:2] in ("? ", "T ", "S ", "E "):
            mode = d[0]; cur = dict(q=d[2:], o=[], s=[], e=""); bo[{"?": "mc", "T": "tf", "S": "sa", "E": "es"}[mode]].append(cur)
        elif d.startswith("> "): cur["e"] += ("<br>" if cur["e"] else "") + d[2:]
        elif mode == "?" and d[:2] in ("+ ", "- "): cur["o"].append((d[0] == "+", d[2:]))
        elif mode == "T" and d[:2] in ("+ ", "- "):
            t, e = tach(d[2:], 1); cur["s"].append(dict(t=t, a=d[0] == "+", e=("Đúng. " if d[0] == "+" else "Sai. ") + e))
        elif mode == "S" and d.startswith("= "):
            x = tach(d[2:]); cur["a"] = float(x[0].replace(" ", "").replace(",", ".")); cur["unit"] = x[1] if len(x) > 1 else ""
            if cur["a"] == int(cur["a"]): cur["a"] = int(cur["a"])
            if len(x) > 2: assert abs(eval(x[2]) - cur["a"]) < 1e-6, (so, d, eval(x[2]))
        else: raise ValueError(f"Bai {so}: {d[:80]}")
    for m in phieu:
        p, h, them = m.pop("_p"), m.pop("_h"), m.pop("_them")
        if m.get("mau"): m.update(loai="viet", o=True); assert not p and not h, (so, m["id"]); continue
        m["loai"] = "chon"
        if h:
            m["html"] = "".join(f'<div class="cd-row"><b>{t}</b>{{{i}}}</div>' for i, (t, _) in enumerate(h)); m["dap"] = [a for _, a in h]
            m["ngan"] = sorted(dict.fromkeys(m["dap"] + them), key=lambda x: rng.random()) if len(set(m["dap"])) > 3 else list(dict.fromkeys(m["dap"] + them))
        else:
            dap, ngan = [], []
            def o(g):
                c = tach(g[1]); assert len(c) > 1 and len(set(c)) == len(c), (so, g[0]); dap.append(c[0]); rng.shuffle(c); ngan.append(c); return "{%d}" % (len(dap) - 1)
            m["html"] = "".join("<p>" + re.sub(r"\[\[(.+?)\]\]", o, x) + "</p>" for x in p); m.update(dap=dap, ngan=ngan)
            assert dap, (so, m["id"])
    for b in bt:
        vt = []
        while len(vt) < len(b["mc"]):
            k = [0, 1, 2, 3]; rng.shuffle(k)
            if not vt or vt[-1] != k[0]: vt += k
        for q, v in zip(b["mc"], vt):
            o = q.pop("o"); q.pop("s"); assert len(o) == 4 and sum(x for x, _ in o) == 1 and q["e"] and len({t for _, t in o}) == 4, (so, q["q"], o)
            s = [t for x, t in o if not x]; rng.shuffle(s); s.insert(v, next(t for x, t in o if x)); q.update(o=s, a=v)
        for q in b["tf"]: q.pop("o"); q.pop("e"); assert len(q["s"]) == 4, (so, q["q"])
        for q in b["sa"] + b["es"]: q.pop("o"); q.pop("s"); assert q["e"], (so, q["q"])
        for q in b["sa"]: assert "a" in q, (so, q["q"])
        b["note"] = " · ".join(f"{len(b[k])} {t}" for k, t in (("mc", "trắc nghiệm"), ("tf", "Đúng/Sai"), ("sa", "trả lời ngắn"), ("es", "tự luận")) if b[k]) + ", có lời giải từng câu"
        if not b["sa"]: b.pop("sa")
    return meta, f"khtn8-bai{so}", phieu, bt

def ds_bai(LN, struct):
    import importlib
    r = []
    for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__)) + "/bai/khtn8_bai*.py")):
        n = os.path.basename(f)[:-3]; m = getattr(importlib.import_module(n), "META", None)
        if m: r.append(dict(module=n, lop="8", mon="khtn", so=m["so"], ten=m["ten"], MON_NAME="Khoa học tự nhiên 8", MON_SHORT="KHTN 8", MON_EMOJI=m["emoji"], LN=LN,
                            PANEL=struct([(i, MAU[k % 5], t, d) for k, (i, t, d) in enumerate(m["ic"])])))
    return r

def menu_bai(BAI):
    return ",\n            ".join('{ url: "lop8/khtn/bai%d/", ten: "Bài %d. %s", mo: "Phiếu học tập · bài tập có lời giải" }' % (b["so"], b["so"], b["ten"])
        for b in sorted((b for b in BAI if b["lop"] == "8" and b["mon"] == "khtn"), key=lambda b: b["so"]))

# ---------- HINH VE ----------
M = "#0f172a"
def svg(w, h, g, rong=None):
    return f'<svg viewBox="0 0 {w} {h}" width="{rong or w}" style="background:#fff;border-radius:10px;max-width:100%;height:auto" role="img">{g}</svg>'
def chu(x, y, t, c=M, s=14, a="middle", b=600):
    return f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{b}" text-anchor="{a}" fill="{c}" font-family="Arial">{t}</text>'
def duong(d, c=M, w=2, net="", nen="none"):
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{nen}"{f""" stroke-dasharray="{net}" """ if net else ""} stroke-linejoin="round" stroke-linecap="round"/>'
def hcn(x, y, w, h, nen="#fff", c=M, r=0, dw=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{nen}" stroke="{c}" stroke-width="{dw}"/>'
def tron(x, y, r, nen=M, c=M, dw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{nen}" stroke="{c}" stroke-width="{dw}"/>'
def ten(x1, y1, x2, y2, c=M, w=2, d=9):
    """Mui ten tu (x1, y1) den (x2, y2)."""
    import math
    a = math.atan2(y2 - y1, x2 - x1); p = lambda g: f"{x2 - d * math.cos(a + g):.1f} {y2 - d * math.sin(a + g):.1f}"
    bx, by = x2 - d * .7 * math.cos(a), y2 - d * .7 * math.sin(a)
    return duong(f"M{x1} {y1}L{bx:.1f} {by:.1f}", c, w) + f'<path d="M{x2} {y2}L{p(.42)}L{p(-.42)}Z" fill="{c}"/>'
def cot(rows, donvi="", w=420, cao=150, mau="#0891b2"):
    """Bieu do cot: [(nhan, gia tri)]."""
    vn = lambda v: str(v).replace(".", ","); m = max(v for _, v in rows); b = (w - 30) / len(rows); g = duong(f"M15 {cao+30}H{w-10}")
    for i, (t, v) in enumerate(rows):
        h = cao * v / m; x = 15 + b * i + b * .2
        g += hcn(round(x, 1), round(cao + 30 - h, 1), round(b * .6, 1), round(h, 1), mau, mau, dw=0) + chu(round(x + b * .3, 1), round(cao + 24 - h, 1), vn(v), s=13) + chu(round(x + b * .3, 1), cao + 48, t, s=12)
    return svg(w, cao + 60, g + (chu(15, 14, donvi, s=12, a="start") if donvi else ""))
def do_thi(pts, xl, yl, xm, ym, xs, ys, w=380, h=230):
    """Do thi duong: pts = [(x, y)] hoac list nhieu duong, truc toi da xm, ym, vach chia xs, ys."""
    X = lambda v: round(50 + (w - 75) * v / xm, 1); Y = lambda v: round(h - 40 - (h - 70) * v / ym, 1)
    g = "".join(duong(f"M{X(v)} {Y(0)}V{Y(ym)}", "#cbd5e1", 1) + chu(X(v), h - 24, f"{v:g}", s=12) for v in xs) + "".join(duong(f"M{X(0)} {Y(v)}H{X(xm)}", "#cbd5e1", 1) + chu(44, Y(v) + 4, f"{v:g}", s=12, a="end") for v in ys)
    g += ten(50, h - 40, w - 12, h - 40) + ten(50, h - 40, 50, 14) + "".join(duong("M" + "L".join(f"{X(a)} {Y(b)}" for a, b in p), m, 2.5, n) + "".join(tron(X(a), Y(b), 3.5, m, m) for a, b in p) for p, m, n in zip(pts if isinstance(pts[0], list) else [pts], ("#dc2626", "#2563eb", "#15803d"), ("", "7 4", "2 4")))
    return svg(w, h, g + chu(w - 10, h - 6, xl, s=12, a="end") + chu(58, 18, yl, s=12, a="start"))
def luoi(nut, canh, w=440, h=230):
    """Luoi thuc an: nut {ten: (x, y)}, canh [(a, b)] mui ten tu thuc an den sinh vat an no."""
    import math
    g = ""; rx = {t: max(30, 4.3 * len(t) + 10) for t in nut}
    for a, b in canh:
        (x1, y1), (x2, y2) = nut[a], nut[b]; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        bo = lambda t: 1 / math.sqrt((ux / (rx[t] + 3)) ** 2 + (uy / 19) ** 2)
        g += ten(round(x1 + ux * bo(a), 1), round(y1 + uy * bo(a), 1), round(x2 - ux * bo(b), 1), round(y2 - uy * bo(b), 1), "#475569")
    for t, (x, y) in nut.items(): g += f'<ellipse cx="{x}" cy="{y}" rx="{rx[t]}" ry="16" fill="#ecfdf5" stroke="#059669" stroke-width="1.5"/>' + chu(x, y + 5, t, s=13)
    return svg(w, h, g)
