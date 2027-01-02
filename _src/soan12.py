# Cong cu soan nhanh cho cac bai Toan 12 (KNTT). Viet dap an dung o VI TRI DAU, may tu xao va chia deu A-B-C-D.
# k="..." la bieu thuc kiem tra dap an (sympy), chi kiem12.py dung, khong dua len web.
# \\TS{x}{y}{z}: phuong trinh tham so; \\CT{x-1}{2}{y}{3}{z+1}{-1}: chinh tac.
# Viet tat trong cong thuc: \I -> \displaystyle\int, \dx -> dx (d dung), \V{AB} -> mui ten AB; " < ", " > " -> \lt, \gt.
import random, re
KT = []  # (loai, cau hoi, gia tri dap an, phuong an con lai, k)
def v(s):
    s = re.sub(r"\\I(?![a-zA-Z])", lambda m: r"\displaystyle\int", s)
    s = re.sub(r"\\d([xt])(?![a-zA-Z])", lambda m: r"\,\mathrm{d}" + m[1], s)
    s = re.sub(r"\\TS\{([^{}]*)\}\{([^{}]*)\}\{([^{}]*)\}", r"\\begin{cases}x=\1\\\\y=\2\\\\z=\3\\end{cases}", s)
    s = re.sub(r"\\CT" + r"\{([^{}]*)\}\{([^{}]*)\}" * 3, r"\\dfrac{\1}{\2}=\\dfrac{\3}{\4}=\\dfrac{\5}{\6}", s)
    s = s.replace(r"\V{", r"\overrightarrow{").replace(" < ", r"\lt ").replace(" > ", r"\gt ")
    return s
def C(q, o, e, k=None):
    assert len(o) == 4 and len(set(o)) == 4, q
    KT.append(("mc", q, o[0], o[1:], k)); return dict(q=v(q), o=[v(x) for x in o], e=v(e))
def T(t, a, e, k=None):
    KT.append(("tf", t, a, None, k)); return dict(t=v(t), a=a, e=("Đúng. " if a else "Sai. ") + v(e))
def D(q, *s):
    assert len(s) == 4, q
    return dict(q=v(q), s=list(s))
def S(q, a, e, k=None, unit=""):
    KT.append(("sa", q, a, None, k)); d = dict(q=v(q), a=a, e=v(e))
    if unit: d["unit"] = unit
    return d
def L(q, e, k=None):
    KT.append(("es", q, None, None, k)); return dict(q=v(q), e=v(e))
def bo(id, title, level, time, mc=(), tf=(), sa=(), es=()):
    r = random.Random(id); vt = []
    while len(vt) < len(mc): p = [0, 1, 2, 3]; r.shuffle(p); vt += p
    M = []
    for c, i in zip(mc, vt):
        sai = c["o"][1:]; r.shuffle(sai); sai.insert(i, c["o"][0]); M.append(dict(q=c["q"], o=sai, a=i, e=c["e"]))
    n = [f"{len(x)} {t}" for x, t in ((mc, "trắc nghiệm"), (tf, "Đúng/Sai"), (sa, "trả lời ngắn"), (es, "tự luận")) if x]
    return dict(id=id, subj="toan", title=title, level=level, time=time, note=" · ".join(n) + ", có lời giải từng câu", mc=M, tf=list(tf), sa=list(sa), es=list(es))
# Phieu hoc tap: o chon viet ngay trong dong, dap an dung dau tien: [[dung|sai|sai]] (chu Unicode, khong KaTeX)
def chon(id, ten, de, html, ghi=None, phan=None):
    dap, ngan, r = [], [], random.Random(id + ten)
    def f(m):
        o = m[1].split("|"); assert len(set(o)) == len(o) > 1, m[0]
        dap.append(o[0]); r.shuffle(o); ngan.append(o); return "{%d}" % (len(dap) - 1)
    html = re.sub(r"\[\[(.+?)\]\]", f, html)
    d = dict(id=id, loai="chon", ten=ten, de=v(de), html="".join(f"<p>{v(x)}</p>" for x in html.strip().split("\n")), dap=dap, ngan=ngan)
    if ghi: d["ghi"] = v(ghi)
    if phan: d["phan"] = phan
    return d
def viet(id, ten, de, mau, phan=None):
    d = dict(id=id, loai="viet", ten=ten, o=True, de=v(de), mau=v(mau))
    if phan: d["phan"] = phan
    return d
def bang(*rows):
    return '<div class="tkwrap"><table class="tk">' + "".join("<tr>" + "".join(f"<{t}>{v(str(c))}</{t}>" for j, c in enumerate(r) for t in ["th" if i == 0 or j == 0 else "td"]) + "</tr>" for i, r in enumerate(rows)) + "</table></div>"
P1, P2, P3 = "I. Hình thành kiến thức", "II. Luyện tập", "III. Vận dụng"
