# Dung toan bo trang tu template: menu + trang (lop/mon/dot) + trang chuyen huong
import json, os, re
import pathlib
W = str(pathlib.Path(__file__).parent) + "/"; R = str(pathlib.Path(__file__).parent.parent) + "/"
css = open(W + "t12.css", encoding="utf-8").read()
SETS = json.load(open(W + "sets.json", encoding="utf-8"))
DOT = {"gk1": ("Giữa Học kì I", "Giữa HK1"), "ck1": ("Cuối Học kì I", "Cuối HK1"), "gk2": ("Giữa Học kì II", "Giữa HK2"),
       "ck2": ("Cuối Học kì II", "Cuối HK2"), "thpt": ("Thi tốt nghiệp THPT", "Thi TN THPT")}
PANEL_KHTN8_CK1 = '''      <h3>📚 Nội dung ôn tập</h3>
      <p>Bám theo đề cương ôn tập cuối học kì I</p>
      <div class="struct">
        <div class="row"><div class="ic" style="background:rgba(139,92,246,.25)">⚗️</div><div><b>Mol và tính toán hóa học</b><small>Số Avogadro, khối lượng mol, thể tích khí ở đkc</small></div></div>
        <div class="row"><div class="ic" style="background:rgba(34,211,238,.2)">🧪</div><div><b>Dung dịch và nồng độ</b><small>Độ tan, nồng độ phần trăm, nồng độ mol</small></div></div>
        <div class="row"><div class="ic" style="background:rgba(244,114,182,.22)">🌱</div><div><b>Acid · Base · Oxide · Muối · Phân bón</b><small>Thang pH, phản ứng theo bảng tính tan</small></div></div>
        <div class="row"><div class="ic" style="background:rgba(251,191,36,.2)">⚖️</div><div><b>Khối lượng riêng và áp suất</b><small>D = m/V, p = F/S, áp suất chất lỏng, khí quyển</small></div></div>
      </div>'''
PAGES = [dict(lop="8", mon="khtn", dot="ck1", MON_NAME="Khoa học tự nhiên 8", MON_SHORT="KHTN 8", MON_EMOJI="🔬",
              sets=["khtn-decuong-ck1", "khtn-baitap-ck1", "khtn-de2-ck1"], PANEL=PANEL_KHTN8_CK1)]

def w(path, s):
    os.makedirs(os.path.dirname(R + path), exist_ok=True); open(R + path, "w", encoding="utf-8").write(s)

def redirect(target, note):
    return f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Đang chuyển trang…</title>
<script>{target}</script>
</head><body style="font-family:system-ui,sans-serif;background:#070b1a;color:#e8ecff;padding:40px;text-align:center"><p>{note}</p></body></html>
'''

# 1. Menu
w("index.html", open(W + "menu_tpl.html", encoding="utf-8").read().replace("/*T12CSS*/", css))
# 2. Trang lop/mon/dot
tpl = open(W + "page_tpl.html", encoding="utf-8").read()
for p in PAGES:
    path = f"lop{p['lop']}/{p['mon']}/{p['dot']}/"
    sets = [s for s in SETS if s["id"] in p["sets"]]
    nq = sum(len(s["mc"]) + len(s["tf"]) + len(s["es"]) for s in sets)
    v = dict(p, LOP=p["lop"], MON=p["mon"], ROOT="../" * path.count("/"), DOT_NAME=DOT[p["dot"]][0], DOT_SHORT=DOT[p["dot"]][1],
             CHIPS=f'<span class="chip"><b>{len(sets)}</b> bộ đề</span><span class="chip"><b>{nq}</b> câu hỏi có lời giải</span><span class="chip">Thi thử có <b>bấm giờ</b></span>')
    s = tpl.replace("/*T12CSS*/", css).replace("/*SETS*/", json.dumps(sets, ensure_ascii=False).replace("<", "\\u003c"))
    s = re.sub(r"\{\{(\w+)\}\}", lambda m: str(v[m.group(1)]), s)
    assert "{{" not in s
    w(path + "index.html", s)
# 3. Link cu -> trang moi
w("lop8/index.html", redirect('var h=location.hash;location.replace(h==="#toan"?"../#lop8-toan":"khtn/ck1/"+(h==="#kq"?"#kq":""));', 'Đang chuyển đến trang ôn tập lớp 8…'))
print("built", [p["lop"] + p["mon"] + p["dot"] for p in PAGES])
