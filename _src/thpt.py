"""Li, Hoa, Sinh lop 10-12: tu gom moi file _src/bai/<li|hoa|sinh><10|11|12>_bai<N>.py thanh trang va muc luc Menu.
Them bai chi can them file, khong sua build.py hay menu_tpl.html. Moi file:  from thpt import bai; B = bai("hoa10", so, ten, emoji, trong, phieu, baitap)
Cu phap noi dung giong KHTN 9, xem dau file _src/bai/k9.py. Hinh: {{ham(...)}} lay tu _src/hinh_<mon>.py neu co, khong thi _src/hinh9.py."""
import glob, importlib, importlib.util, json, os, random, re, types
import hinh9, k9
D = os.path.dirname(os.path.abspath(__file__))
MON = dict(li=("Vật lí", "⚙️", "linear-gradient(135deg,#b45309,#0d9488)"), hoa=("Hóa học", "🧪", "linear-gradient(135deg,#0f766e,#7c3aed)"), sinh=("Sinh học", "🧬", "linear-gradient(135deg,#15803d,#0891b2)"))
LN = dict(li=["Tân binh", "Người quan sát", "Thợ đo lường", "Thợ săn gia tốc", "Hiệp sĩ năng lượng", "Cao thủ thí nghiệm", "Bậc thầy định luật", "Chuyên gia Vật lí", "Nhà vật lí trẻ"],
          hoa=["Tân binh", "Người quan sát", "Thợ cân mol", "Thợ săn electron", "Hiệp sĩ liên kết", "Cao thủ phương trình", "Bậc thầy phản ứng", "Chuyên gia Hóa học", "Nhà hóa học trẻ"],
          sinh=["Tân binh", "Người quan sát", "Thợ soi kính hiển vi", "Thám tử tế bào", "Hiệp sĩ enzyme", "Cao thủ di truyền", "Bậc thầy tiến hóa", "Chuyên gia Sinh học", "Nhà sinh học trẻ"])
MAU = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)", "rgba(251,191,36,.2)"]

def bai(ma, so, ten, em, trong, phieu, baitap):
    mon, lop = re.fullmatch(r"([a-z]+)(\d+)", ma).groups()
    kho = dict(vars(hinh9))
    if importlib.util.find_spec("hinh_" + mon): kho.update(vars(importlib.import_module("hinh_" + mon)))
    if importlib.util.find_spec("hinh_" + ma): kho.update(vars(importlib.import_module("hinh_" + ma)))  # hinh rieng cua mot lop, vi du _src/hinh_sinh10.py
    key = f"{ma}-bai{so}"; rd = random.Random(key); cu, k9.KHO = k9.KHO, kho
    try: P, B = k9._phieu(phieu, rd), k9._baitap(baitap, key, rd)
    finally: k9.KHO = cu
    for b in B: b["subj"] = mon
    return dict(KEY=key, MON=mon, LOP=lop, SO=so, TEN=ten, EM=em, TRONG=[[x.strip() for x in l.split("|")] for l in trong.strip().split("\n")], PHIEU=P, BAI_TAP=B)

def dem(b): return sum(len(s["mc"]) + len(s["tf"]) + len(s.get("sa", [])) + len(s["es"]) for s in b["BAI_TAP"])
_kho = None
def kho():
    global _kho
    if _kho is None:
        f = [os.path.basename(x)[:-3] for x in glob.glob(D + "/bai/*_bai*.py")]
        _kho = sorted((importlib.import_module(x).B for x in f if re.fullmatch(r"(li|hoa|sinh)1[012]_bai\d+", x)), key=lambda b: (b["MON"], int(b["LOP"]), b["SO"]))
    return _kho
def ds(struct, note):
    return [dict(module=types.SimpleNamespace(**b), lop=b["LOP"], mon=b["MON"], so=b["SO"], ten=b["TEN"], MON_NAME=f"{MON[b['MON']][0]} {b['LOP']}", MON_SHORT=f"{MON[b['MON']][0]} {b['LOP']}", MON_EMOJI=b["EM"],
                 LN=LN[b["MON"]] + ["Huyền thoại lớp " + b["LOP"]], SCORE_NOTE=note, PANEL=struct([(i, MAU[k % 4], t, d) for k, (i, t, d) in enumerate(b["TRONG"])])) for b in kho()]
def menu(html):
    """Thay /*THPT:10*/ trong menu_tpl.html bang ba mon cua lop do."""
    def o(m):
        out = []
        for mon, (ten, em, nen) in MON.items():
            bs = [dict(url=f"lop{b['LOP']}/{mon}/bai{b['SO']}/", ten=f"Bài {b['SO']}. {b['TEN']}", mo=f"Phiếu học tập · {dem(b)} câu có lời giải") for b in kho() if (b["MON"], b["LOP"]) == (mon, m[1])]
            out.append(json.dumps(dict(id=mon, ten=f"{ten} {m[1]}", em=em, nen=nen, trang={}, bai=bs), ensure_ascii=False))
        return ",\n    ".join(out)
    return re.sub(r"/\*THPT:(\d+)\*/", o, html)
