# Dung chung cho cac bai Toan 10: cach viet cau hoi gon va ham ve hinh tren mat phang toa do
import random, re
from hinh import _svg, K

# ---------- CAU HOI ----------
def C(q, dung, s1, s2, s3, e): return dict(q=q, _o=[dung, s1, s2, s3], e=e)  # dap an dung viet DAU TIEN, bo() tu xao vi tri
def D(q, *s): return dict(q=q, s=[dict(t=t, a=a, e=("Đúng. " if a else "Sai. ") + e) for t, a, e in s])
def S(q, a, e, unit=""): return dict(q=q, a=a, e=e, **({"unit": unit} if unit else {}))
def E(q, e): return dict(q=q, e=e)
def bo(id, title, level, time, mc=(), tf=(), sa=(), es=()):
    r = random.Random(id); vt = [i % 4 for i in range(len(mc))]; r.shuffle(vt); ra = []
    for c, a in zip(mc, vt):
        o = c["_o"][1:]; r.shuffle(o); o.insert(a, c["_o"][0]); ra.append(dict(q=c["q"], o=o, a=a, e=c["e"]))
    dem = [(len(mc), "trắc nghiệm"), (len(tf), "Đúng/Sai"), (len(sa), "trả lời ngắn"), (len(es), "tự luận")]
    return dict(id=id, subj="toan", title=title, level=level, time=time, note=" · ".join(f"{n} {t}" for n, t in dem if n) + ", có lời giải từng câu", mc=ra, tf=list(tf), sa=list(sa), es=list(es))

# ---------- PHIEU ----------
def chon(id, ten, de, html, ghi="", phan=""):
    """Trong html, [[dung|sai|sai]] la mot o chon (viet Unicode, khong KaTeX); dap an dung viet dau tien."""
    dap, ngan, r = [], [], random.Random(id + ten)
    def thay(m):
        o = m.group(1).split("|"); dap.append(o[0]); o = list(o); r.shuffle(o); ngan.append(o); return "{%d}" % (len(dap) - 1)
    html = re.sub(r"\[\[(.+?)\]\](?!\])", thay, html)
    return dict(id=id, loai="chon", ten=ten, de=de, html=html, dap=dap, ngan=ngan, **({"ghi": ghi} if ghi else {}), **({"phan": phan} if phan else {}))
def viet(id, ten, de, mau, phan=""): return dict(id=id, loai="viet", ten=ten, de=de, mau=mau, o=True, **({"phan": phan} if phan else {}))
def hang(*rows): return "".join(f'<div class="cd-row"><span>{t}</span>{o}</div>' for t, o in rows)
def bang(*rows):
    return '<div class="tkwrap" style="position:relative"><table class="tk">' + "".join("<tr>" + "".join(f"<{'th' if i == 0 or j == 0 else 'td'}>{c}</{'th' if i == 0 or j == 0 else 'td'}>" for j, c in enumerate(r)) + "</tr>" for i, r in enumerate(rows)) + "</table></div>"

# ---------- HINH ----------
LECH = dict(l=(-9, 5, "end"), r=(9, 5, "start"), t=(0, -9, "middle"), b=(0, 20, "middle"), bl=(-7, 17, "end"), br=(7, 17, "start"), tr=(7, -7, "start"), tl=(-7, -7, "end"))
DO = "#c2410c"
def ve(xr, yr, s=34, truc=True, luoi=False, vach=True, do=(), diem=(), doan=(), dut=(), vec=(), tron=(), elip=(), to=(), chu=(), rong=()):
    """do: (f, a, b) | doan, dut, vec: ((x,y),(x,y)[,mau]) | diem: (x, y, nhan, vi tri) | tron: (x,y,R) | elip: (x,y,a,b) | to: da giac to mau | chu: (x, y, chu, vi tri) | rong: diem rong"""
    m = 16; X = lambda x: (x - xr[0]) * s + m; Y = lambda y: (yr[1] - y) * s + m
    so = ""; w, h = round((xr[1] - xr[0]) * s + 2 * m), round((yr[1] - yr[0]) * s + 2 * m); b = ""
    def ln(p, q, c=K, d="", sw=2): return f'<line x1="{X(p[0]):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0]):.1f}" y2="{Y(q[1]):.1f}" stroke="{c}" stroke-width="{sw}"{d}/>'
    for P in to: b += f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in P)}" fill="#93c5fd" fill-opacity=".45"/>'
    if luoi:
        b += "".join(ln((i, yr[0]), (i, yr[1]), "#cbd5e1", "", 1) for i in range(int(xr[0]), int(xr[1]) + 1)) + "".join(ln((xr[0], i), (xr[1], i), "#cbd5e1", "", 1) for i in range(int(yr[0]), int(yr[1]) + 1))
    if truc:
        x0, x1, y0, y1 = X(xr[0]), X(xr[1]), Y(yr[0]), Y(yr[1])
        b += f'<line x1="{x0}" y1="{Y(0)}" x2="{x1}" y2="{Y(0)}" stroke="#111" stroke-width="1.4"/><path d="M{x1 + 8} {Y(0)}l-9 -4v8z" fill="#111"/><line x1="{X(0)}" y1="{y0}" x2="{X(0)}" y2="{y1}" stroke="#111" stroke-width="1.4"/><path d="M{X(0)} {y1 - 8}l-4 9h8z" fill="#111"/>'
        b += f'<text x="{x1 + 2}" y="{Y(0) + 17}" font-style="italic" text-anchor="middle">x</text><text x="{X(0) + 9}" y="{y1 + 3}" font-style="italic">y</text><text x="{X(0) - 5}" y="{Y(0) + 15}" font-style="italic" text-anchor="end" font-size="14">O</text>'
        if vach:
            bx = 1 if s >= 20 else 5
            for i in range(int(xr[0]), int(xr[1]) + 1):
                if i and i % bx == 0 and xr[0] < i < xr[1]: b += f'<line x1="{X(i)}" y1="{Y(0) - 3}" x2="{X(i)}" y2="{Y(0) + 3}" stroke="#111"/>'; so += f'<text paint-order="stroke" stroke="#fff" stroke-width="3.5" x="{X(i)}" y="{Y(0) + 15}" font-size="12" text-anchor="middle">{str(i).replace("-", "−")}</text>'
            for i in range(int(yr[0]), int(yr[1]) + 1):
                if i and i % bx == 0 and yr[0] < i < yr[1]: b += f'<line x1="{X(0) - 3}" y1="{Y(i)}" x2="{X(0) + 3}" y2="{Y(i)}" stroke="#111"/>'; so += f'<text paint-order="stroke" stroke="#fff" stroke-width="3.5" x="{X(0) - 6}" y="{Y(i) + 4}" font-size="12" text-anchor="end">{str(i).replace("-", "−")}</text>'
    for d in dut: b += ln(d[0], d[1], d[2] if len(d) > 2 else "#111", ' stroke-dasharray="5 4"', 1.4)
    for d in doan: b += ln(d[0], d[1], d[2] if len(d) > 2 else K)
    for f, p, q in do:
        pt = [(p + (q - p) * k / 80) for k in range(81)]
        b += f'<polyline points="{" ".join(f"{X(x):.1f},{Y(f(x)):.1f}" for x in pt)}" fill="none" stroke="{K}" stroke-width="2.3"/>'
    for x, y, r in tron: b += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r * s:.1f}" fill="none" stroke="{K}" stroke-width="2"/>'
    for x, y, p, q in elip: b += f'<ellipse cx="{X(x):.1f}" cy="{Y(y):.1f}" rx="{p * s:.1f}" ry="{q * s:.1f}" fill="none" stroke="{K}" stroke-width="2"/>'
    for v in vec:
        (x1, y1), (x2, y2), c = (X(v[0][0]), Y(v[0][1])), (X(v[1][0]), Y(v[1][1])), v[2] if len(v) > 2 else DO
        L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5; ux, uy = (x2 - x1) / L, (y2 - y1) / L; gx, gy = x2 - 11 * ux, y2 - 11 * uy
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{gx:.1f}" y2="{gy:.1f}" stroke="{c}" stroke-width="2.4"/><path d="M{x2:.1f} {y2:.1f}L{gx - 4.5 * uy:.1f} {gy + 4.5 * ux:.1f}L{gx + 4.5 * uy:.1f} {gy - 4.5 * ux:.1f}z" fill="{c}"/>'
    for x, y in rong: b += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="#fff" stroke="{K}" stroke-width="2"/>'
    def nhan(x, y, t, v, it):
        dx, dy, a = LECH[v]; return f'<text x="{X(x) + dx:.1f}" y="{Y(y) + dy:.1f}" text-anchor="{a}"{it} paint-order="stroke" stroke="#fff" stroke-width="3.5">{t}</text>'
    b += so
    for x, y, t, v in diem: b += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3.2" fill="{K}"/>' + nhan(x, y, t, v, ' font-style="italic"')
    for c in chu: b += nhan(c[0], c[1], c[2], c[3] if len(c) > 3 else "r", "")
    return _svg(w, h, b)
def PT(x, y): return r"\begin{cases}x=" + x + r"\\y=" + y + r"\end{cases}"  # phuong trinh tham so
