# Ham dung chung de soan cac bai Toan 11: viet gon, tu xao vi tri dap an dung, tu doi dau < > va dau phay thap phan trong cong thuc
import random, re
def tx(s):
    """Trong $...$: '<' '>' -> \\lt \\gt, '2,5' -> '2{,}5' (khoang, toa do phai viet bang dau ';')."""
    def f(m):
        t = re.sub(r"(?<=\d),(?=\d)", "{,}", m.group(0))
        return t.replace("<", r"\lt ").replace(">", r"\gt ")
    return re.sub(r"\$[^$]*\$", f, s)
def C(q, dung, sai, e): return dict(q=tx(q), ok=tx(dung), sai=[tx(x) for x in sai], e=tx(e))      # trac nghiem: dap an dung viet rieng
def F(q, *y): return dict(q=tx(q), s=[dict(t=tx(t), a=bool(a), e=("Đúng. " if a else "Sai. ") + tx(e)) for t, a, e in y])  # Dung/Sai: 4 y (menh de, 1|0, giai thich)
def S(q, a, e, unit=""): return dict(q=tx(q), a=a, e=tx(e), **({"unit": unit} if unit else {}))     # tra loi ngan
def E(q, e): return dict(q=tx(q), e=tx(e))                                                        # tu luan
def bo(key, ma, title, level, time, mc=(), tf=(), sa=(), es=()):
    r = random.Random(key + ma); vt = [i % 4 for i in range(len(mc))]; r.shuffle(vt); M = []
    for c, v in zip(mc, vt):
        o = list(c["sai"]); r.shuffle(o); o.insert(v, c["ok"]); M.append(dict(q=c["q"], o=o, a=v, e=c["e"]))
    n = [(len(mc), "trắc nghiệm"), (len(tf), "Đúng/Sai"), (len(sa), "trả lời ngắn"), (len(es), "tự luận")]
    return dict(id=f"{key}-{ma}", subj="toan", title=title, level=level, time=time, note=" · ".join(f"{k} {t}" for k, t in n if k) + ", có lời giải từng câu", mc=M, tf=list(tf), sa=list(sa), es=list(es))
def chon(id, ten, de, html, ghi="", phan=""):
    """Phieu hoc tap dien khuyet. Cho trong viet [[dung|sai|sai]] (Unicode, ngoai $...$); moi dong cua html la mot doan, dong 'nhan => [[...]]' la mot hang."""
    r = random.Random(id + ten); dap, ngan = [], []
    def o(m):
        k = m.group(1).split("|"); dap.append(k[0]); x = k[:]; r.shuffle(x); ngan.append(x); return "{%d}" % (len(dap) - 1)
    h = ""
    for d in tx(html).strip().split("\n"):
        d = d.strip()
        if " => " in d: a, b = d.split(" => "); h += f'<div class="cd-row"><span>{a}</span>{re.sub(r"\[\[(.+?)\]\](?!\])", o, b)}</div>'
        elif d: h += "<p>" + re.sub(r"\[\[(.+?)\]\](?!\])", o, d) + "</p>"
    return dict(id=id, loai="chon", ten=ten, de=tx(de), html=h, dap=dap, ngan=ngan, **({"ghi": tx(ghi)} if ghi else {}), **({"phan": phan} if phan else {}))
def viet(id, ten, de, mau, phan=""): return dict(id=id, loai="viet", ten=ten, o=True, de=tx(de), mau=tx(mau), **({"phan": phan} if phan else {}))
I, II, III = "I. Hình thành kiến thức", "II. Luyện tập", "III. Vận dụng"
