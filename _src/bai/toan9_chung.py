# Ham dung chung cho cac bai Toan 9 (toan9_baiN.py)
# - tn(de, dung, sai, sai, sai, giai): phuong an DUNG luon viet dau tien, bo() tu xao vi tri va rai deu A, B, C, D
# - ds(de, (menh de, True/False, giai) x 4); tl(de, giai)
# - dien(...): muc phieu dang o chon, trong html viet [[dap an|sai|sai]] tai cho trong (chu Unicode, khong dung KaTeX); viet(...): muc tu viet
import random, re
def tn(q, d, s1, s2, s3, e): return ("mc", q, [d, s1, s2, s3], e)
def ds(q, *s): return ("tf", q, s)
def tl(q, e): return ("es", q, e)
MUC = dict(cb=("Bài tập cơ bản", "Cơ bản", 40), lt=("Bài tập luyện thêm", "Vừa", 45), nc=("Bài tập vận dụng", "Nâng cao", 50))
def bo(so, ma, *cau):
    r = random.Random(f"toan9-{so}-{ma}"); mc, tf, es = [], [], []
    n = sum(c[0] == "mc" for c in cau); vt = [i % 4 for i in range(n)]; r.shuffle(vt)
    for c in cau:
        if c[0] == "mc":
            a = vt[len(mc)]; o = c[2][1:]; r.shuffle(o); o.insert(a, c[2][0]); mc.append(dict(q=c[1], o=o, a=a, e=c[3]))
        elif c[0] == "tf": tf.append(dict(q=c[1], s=[dict(t=t, a=a, e=("Đúng. " if a else "Sai. ") + e) for t, a, e in c[2]]))
        else: es.append(dict(q=c[1], e=c[2]))
    t, lv, tg = MUC[ma]
    return dict(id=f"toan9-bai{so}-{ma}", subj="toan", title=t, level=lv, time=tg, note=f"{len(mc)} trắc nghiệm · {len(tf)} Đúng/Sai · {len(es)} tự luận, có lời giải từng câu", mc=mc, tf=tf, es=es)
def dien(id, ten, de, *dong, ghi="", phan=""):
    dap, ngan, r = [], [], random.Random(id + ten)
    def o(m):
        p = m[1].split("|"); dap.append(p[0]); r.shuffle(p); ngan.append(p); return "{%d}" % (len(dap) - 1)
    h = "".join(d if d.startswith("<div") else f"<p>{d}</p>" for d in (re.sub(r"\[\[(.+?)\]\]", o, x) for x in dong))
    k = dict(id=id, loai="chon", ten=ten, de=de, html=h, dap=dap, ngan=ngan)
    if ghi: k["ghi"] = ghi
    return dict(phan=phan, **k) if phan else k
def viet(id, ten, de, mau, phan=""):
    k = dict(id=id, loai="viet", ten=ten, de=de, mau=mau, o=True)
    return dict(phan=phan, **k) if phan else k
