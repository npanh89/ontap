# Dung toan bo trang tu template: menu + trang (lop/mon/dot) + trang chuyen huong
import importlib, json, os, re, sys
import pathlib
W = str(pathlib.Path(__file__).parent) + "/"; R = str(pathlib.Path(__file__).parent.parent) + "/"
css = open(W + "t12.css", encoding="utf-8").read()
SETS = json.load(open(W + "sets.json", encoding="utf-8"))
sys.dont_write_bytecode = True; sys.path[:0] = [W, W + "bai", W + "bo"]
import toan11_ck1; SETS += toan11_ck1.BO  # bo de viet bang Python, xem _src/bo/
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
PANEL_TOAN8_CK1 = '''      <h3>📚 Nội dung ôn tập</h3>
      <p>Sách Kết nối tri thức, Toán 8 tập một (chương I–V)</p>
      <div class="struct">
        <div class="row"><div class="ic" style="background:rgba(139,92,246,.25)">✖️</div><div><b>Đa thức</b><small>Đơn thức, đa thức; cộng, trừ, nhân, chia</small></div></div>
        <div class="row"><div class="ic" style="background:rgba(34,211,238,.2)">🧮</div><div><b>Hằng đẳng thức đáng nhớ</b><small>7 hằng đẳng thức, phân tích đa thức thành nhân tử</small></div></div>
        <div class="row"><div class="ic" style="background:rgba(244,114,182,.22)">🔷</div><div><b>Tứ giác</b><small>Hình thang cân, hình bình hành, chữ nhật, thoi, vuông</small></div></div>
        <div class="row"><div class="ic" style="background:rgba(251,191,36,.2)">📏</div><div><b>Định lí Thalès · Dữ liệu</b><small>Thalès, đường trung bình, đường phân giác; biểu đồ</small></div></div>
      </div>'''
LN_KHTN = ["Tân binh", "Nhà thám hiểm", "Thợ cân mol", "Bậc thầy dung dịch", "Hiệp sĩ pH", "Thợ săn oxide", "Cao thủ áp suất", "Chuyên gia KHTN", "Nhà khoa học nhí", "Huyền thoại lớp 8"]
LN_TOAN = ["Tân binh", "Thợ nhân đa thức", "Cao thủ hằng đẳng thức", "Bậc thầy nhân tử", "Hiệp sĩ tứ giác", "Thợ săn hình thoi", "Chiến binh Thalès", "Chuyên gia Toán 8", "Nhà toán học nhí", "Huyền thoại lớp 8"]

def bars(title, sub, rows, parts):
    b = f'      <h3>{title}</h3>\n      <p>{sub}</p>\n'
    for lab, d, w, c in rows:
        b += f'      <div class="bar"><div class="lab"><span>{lab}</span><b>{d}</b></div><div class="tr"><div class="fl" data-w="{w}" style="background:{c}"></div></div></div>\n'
    b += '      <div class="parts" style="grid-template-columns:repeat(4,1fr)">' + "".join(f"<div><b>{x}</b>{y}</div>" for x, y in parts) + '</div>'
    return b
G1, G2, G3, G4 = ("linear-gradient(90deg,#8b5cf6,#a78bfa)", "linear-gradient(90deg,#0891b2,#22d3ee)", "linear-gradient(90deg,#db2777,#f472b6)", "linear-gradient(90deg,#d97706,#fbbf24)")
PARTS4 = [("3đ", "12 câu TN"), ("2đ", "2 câu Đ/S"), ("2đ", "4 câu TLN"), ("3đ", "Tự luận")]
PANEL_TOAN10_CK1 = bars("📊 Cấu trúc bài kiểm tra cuối HK1", "Làm bài 60 phút · điểm từng phần như bên dưới",
    [("Vectơ (gồm tọa độ, tích vô hướng)", "6,5đ", 65, G1), ("Số gần đúng · Số đặc trưng mẫu số liệu", "3,5đ", 35, G3)], PARTS4)
PANEL_TOAN11_CK1 = bars("📊 Cấu trúc bài kiểm tra cuối HK1", "Điểm của từng chủ đề và từng phần",
    [("Giới hạn · Hàm số liên tục", "4,25đ", 42.5, G1), ("Quan hệ song song", "3,5đ", 35, G2), ("Mẫu số liệu ghép nhóm", "1,25đ", 12.5, G3), ("Cấp số nhân", "1,0đ", 10, G4)], PARTS4)

def matrix(intro, parts, table=""):
    h = '<details class="glass panel" style="margin-top:22px"><summary style="cursor:pointer;font-weight:800;font-size:18px">📋 Bài kiểm tra cuối HK1 hỏi những gì?</summary>\n'
    h += f'<p style="color:var(--mut)">{intro}</p>{table}'
    for name, items in parts:
        h += f'<h4 style="margin:16px 0 6px">{name}</h4><ol style="margin:0;padding-left:22px">' + "".join(f"<li>{x}</li>" for x in items) + "</ol>"
    return h + "</details>"
TK = lambda rows: '<div class="tkwrap"><table class="tk">' + "".join("<tr>" + "".join(f"<{'th' if i == 0 else 'td'}>{c}</{'th' if i == 0 else 'td'}>" for c in r) + "</tr>" for i, r in enumerate(rows)) + "</table></div>"
EXTRA_TOAN10_CK1 = matrix("Bài kiểm tra 60 phút gồm 4 phần: trắc nghiệm nhiều lựa chọn (12 câu – 3 điểm), Đúng/Sai (2 câu – 2 điểm), trả lời ngắn (4 câu – 2 điểm), tự luận (3 câu – 3 điểm). Khoảng 32,5% câu ở mức biết, 42,5% hiểu, 25% vận dụng. Em ôn đủ các dạng dưới đây là nắm chắc điểm.",
  [("Phần I. Trắc nghiệm nhiều lựa chọn", ["Nhận biết công thức sai số tuyệt đối hoặc sai số tương đối.", "Tìm số quy tròn của số gần đúng $a$ với độ chính xác $d$.", "Nhận diện công thức phương sai, độ lệch chuẩn hoặc số trung bình của mẫu số liệu không ghép nhóm.", "Tìm mốt của mẫu số liệu không ghép nhóm.", "Nhận biết các vectơ cùng phương, cùng hướng, ngược hướng, bằng nhau hay đối nhau dựa vào hình ảnh.", "Tính độ dài của vectơ áp dụng quy tắc hình bình hành.", "Phân tích một vectơ theo một vectơ cùng phương.", "Xác định góc giữa hai vectơ.", "Tính tích vô hướng của hai vectơ đúng định nghĩa (không biến đổi).", "Tìm tọa độ điểm, tọa độ vectơ hoặc phân tích vectơ theo hai vectơ đơn vị $\\vec i,\\vec j$.", "Tìm tọa độ trung điểm đoạn thẳng hoặc trọng tâm tam giác.", "Tính tọa độ tổng, hiệu của hai vectơ."]),
   ("Phần II. Đúng/Sai", ["Số đặc trưng của mẫu số liệu không ghép nhóm (4 ý): cỡ mẫu; phương sai hoặc độ lệch chuẩn; tứ phân vị, trung vị; ý nghĩa.", "Vectơ trong mặt phẳng tọa độ (4 ý): lý thuyết; tọa độ của vectơ; độ dài cạnh, góc của tam giác; tìm điểm thỏa mãn điều kiện (đẳng thức vectơ, ba điểm thẳng hàng…)."]),
   ("Phần III. Trả lời ngắn", ["Tìm tọa độ điểm thỏa mãn hình bình hành.", "Tính phương sai hoặc độ lệch chuẩn của mẫu số liệu không ghép nhóm.", "(Vận dụng) Tính công sinh bởi lực $\\vec F$.", "(Vận dụng) Bài toán thực tế về vectơ trong mặt phẳng tọa độ."]),
   ("Phần IV. Tự luận", ["Tìm khoảng biến thiên, khoảng tứ phân vị của mẫu số liệu không ghép nhóm.", "Chứng minh đẳng thức vectơ.", "(Vận dụng) Phân tích một vectơ theo hai vectơ không cùng phương hoặc chứng minh ba điểm thẳng hàng."])],
  TK([["Chủ đề", "Số câu mức biết", "Số câu mức hiểu", "Số câu vận dụng", "Tỉ lệ điểm"], ["Các khái niệm mở đầu (vectơ)", "1", "0", "0", "2,5%"], ["Tổng và hiệu của hai vectơ", "0", "2", "0", "12,5%"], ["Tích của một vectơ với một số", "1", "0", "1", "12,5%"],
      ["Vectơ trong mặt phẳng tọa độ", "4", "3", "2", "27,5%"], ["Tích vô hướng của hai vectơ", "0", "0", "1", "10%"], ["Số gần đúng và sai số", "2", "0", "0", "5%"], ["Số đặc trưng đo xu thế trung tâm", "2", "1", "1", "10%"], ["Số đặc trưng đo mức độ phân tán", "1", "3", "0", "20%"], ["<b>Tổng</b>", "<b>11</b>", "<b>9</b>", "<b>5</b>", "<b>100%</b>"]]))
EXTRA_TOAN11_CK1 = matrix("Bài kiểm tra gồm 4 phần: trắc nghiệm nhiều lựa chọn (12 câu – 3 điểm), Đúng/Sai (2 câu – 2 điểm), trả lời ngắn (4 câu – 2 điểm), tự luận (3 điểm).",
  [("Phần I. Trắc nghiệm nhiều lựa chọn", ["Nhận biết dãy số nào là cấp số nhân.", "Tìm $u_n$ của cấp số nhân khi biết $u_1$, $q$.", "Mẫu số liệu ghép nhóm: số nhóm, độ dài nhóm, tần số, cỡ mẫu, giá trị đại diện, tổng tần số các nhóm thỏa điều kiện (ý 1).", "Mẫu số liệu ghép nhóm (ý 2).", "Mẫu số liệu ghép nhóm (ý 3).", "Tính chất hoặc công thức giới hạn cơ bản (lý thuyết).", "Tổng cấp số nhân lùi vô hạn.", "Tính giới hạn hàm số dựa vào tính chất giới hạn hữu hạn khi biết trước giới hạn của $f(x)$, $g(x)$.", "Giới hạn của hàm số tại một điểm hoặc giới hạn một bên cơ bản.", "Hàm số liên tục qua đồ thị hoặc các hàm số liên tục trên tập xác định.", "Khái niệm, tính chất hai mặt phẳng song song (lý thuyết).", "(Vận dụng) Điều kiện để hai mặt phẳng song song (có hoặc không có hình vẽ)."]),
   ("Phần II. Đúng/Sai", ["Hàm số liên tục tại một điểm hoặc trên tập xác định.", "Vị trí tương đối (đường thẳng song song mặt phẳng, hai mặt phẳng song song) kết hợp tính chất hình lăng trụ, hình hộp (số mặt, cạnh, đỉnh…), có hình vẽ."]),
   ("Phần III. Trả lời ngắn", ["(Vận dụng) Bài toán thực tế liên quan đến giới hạn hàm số.", "(Vận dụng) Giới hạn hữu hạn của dãy số (không dùng nhân liên hợp).", "(Vận dụng) Mẫu số liệu ghép nhóm: số trung bình, trung vị, tứ phân vị hoặc mốt.", "(Vận dụng) Bài toán thực tế áp dụng cấp số nhân."]),
   ("Phần IV. Tự luận", ["(1 điểm) Tính giới hạn hàm số dạng cơ bản.", "(2 điểm) a) Chứng minh đường thẳng song song với mặt phẳng; b) (Vận dụng) Chứng minh mặt phẳng song song với mặt phẳng."])])
NOTE_DEFAULT = "Đáp án và lời giải đã được kiểm tra. Điểm thi thử: mỗi câu trắc nghiệm và mỗi câu Đúng/Sai có cùng số điểm; câu Đúng/Sai chấm theo số ý đúng (1 ý: 10%, 2 ý: 25%, 3 ý: 50%, 4 ý: 100%). Phần tự luận em tự chấm theo lời giải."
NOTE_4PHAN = "Đáp án và lời giải đã được kiểm tra. Thang điểm như đề thật: trắc nghiệm 0,25 điểm/câu; Đúng/Sai 1 điểm/câu, chấm theo số ý đúng (1 ý: 0,1 · 2 ý: 0,25 · 3 ý: 0,5 · 4 ý: 1 điểm); trả lời ngắn 0,5 điểm/câu. Máy chấm 7 điểm trắc nghiệm, phần tự luận (3 điểm) em tự chấm theo lời giải."
NOTE_TULUAN = "Lời giải đã được kiểm tra. Các câu ở trang này là tự luận, em làm xong rồi so với lời giải để tự chấm."
NOTE_3PHAN = "Đáp án và lời giải đã được kiểm tra. Thang điểm 10: trắc nghiệm 0,25 điểm/câu; Đúng/Sai 1 điểm/câu, chấm theo số ý đúng (1 ý: 0,1 · 2 ý: 0,25 · 3 ý: 0,5 · 4 ý: 1 điểm); trả lời ngắn 0,5 điểm/câu."
PANEL_TOAN12_CK1 = bars("📊 Cấu trúc bài kiểm tra cuối HK1", "Làm bài 90 phút · thang điểm 10",
    [("Ứng dụng đạo hàm, khảo sát hàm số", "5,0đ", 50, G1), ("Vectơ và tọa độ trong không gian", "2,75đ", 27.5, G2), ("Mẫu số liệu ghép nhóm", "2,25đ", 22.5, G3)],
    [("3đ", "12 câu TN"), ("4đ", "4 câu Đ/S"), ("3đ", "6 câu TLN")]).replace("repeat(4,1fr)", "repeat(3,1fr)")
EXTRA_TOAN12_CK1 = '<div class="glass panel" style="margin-top:22px"><h3 style="margin:0 0 6px">🎯 Muốn luyện thêm từng dạng?</h3><p style="color:var(--mut)">Trang luyện theo dạng tự đổi số liệu sau mỗi câu, em làm bao nhiêu câu cũng được.</p><a class="btn pri" href="../">Vào trang luyện theo dạng</a></div>'
LN_T12 = ["Tân binh", "Thợ săn cực trị", "Người vẽ đồ thị", "Cao thủ tiệm cận", "Bậc thầy tối ưu", "Hiệp sĩ Oxyz", "Thám tử số liệu", "Chuyên gia Toán 12", "Nhà toán học nhí", "Huyền thoại lớp 12"]
LN_T10 = ["Tân binh", "Thợ đo sai số", "Người săn vectơ", "Cao thủ quy tắc hình bình hành", "Hiệp sĩ tọa độ", "Bậc thầy tích vô hướng", "Thám tử số liệu", "Chuyên gia Toán 10", "Nhà toán học nhí", "Huyền thoại lớp 10"]
LN_T11 = ["Tân binh", "Thợ săn cấp số nhân", "Người đọc số liệu", "Chiến binh giới hạn", "Cao thủ liên tục", "Hiệp sĩ song song", "Bậc thầy hình hộp", "Chuyên gia Toán 11", "Nhà toán học nhí", "Huyền thoại lớp 11"]
PAGES = [dict(lop="8", mon="khtn", dot="ck1", MON_NAME="Khoa học tự nhiên 8", MON_SHORT="KHTN 8", MON_EMOJI="🔬",
              sets=["khtn-decuong-ck1", "khtn-baitap-ck1", "khtn-de2-ck1"], PANEL=PANEL_KHTN8_CK1, LN=LN_KHTN),
         dict(lop="8", mon="toan", dot="ck1", MON_NAME="Toán 8", MON_SHORT="Toán 8", MON_EMOJI="📐",
              sets=["toan8-chude-ck1", "toan8-c1-ck1", "toan8-c2-ck1", "toan8-c3-ck1", "toan8-c4-ck1", "toan8-de1-ck1", "toan8-de2-ck1", "toan8-de3-ck1"], PANEL=PANEL_TOAN8_CK1, LN=LN_TOAN),
         dict(lop="10", mon="toan", dot="ck1", MON_NAME="Toán 10", MON_SHORT="Toán 10", MON_EMOJI="📐",
              sets=["toan10-de1-ck1", "toan10-de2-ck1", "toan10-de3-ck1", "toan10-de4-ck1"], video="bai11", PANEL=PANEL_TOAN10_CK1, LN=LN_T10, EXTRA=EXTRA_TOAN10_CK1, SCORE_NOTE=NOTE_4PHAN),
         dict(lop="11", mon="toan", dot="ck1", MON_NAME="Toán 11", MON_SHORT="Toán 11", MON_EMOJI="∞",
              sets=["toan11-de1-ck1", "toan11-de2-ck1", "toan11-de3-ck1", "toan11-de4-ck1"] + [s["id"] for s in toan11_ck1.BO], video="bai6-7", PANEL=PANEL_TOAN11_CK1, LN=LN_T11, EXTRA=EXTRA_TOAN11_CK1,
              SCORE_NOTE=NOTE_4PHAN + " Riêng Đề cơ bản chấm theo thang 10, các câu máy chấm có điểm bằng nhau."),
         # Trang bo de lop 12 nam trong thu muc con; lop12/toan/ck1/ la trang luyen theo dang, lam rieng
         dict(lop="12", mon="toan", dot="ck1", path="lop12/toan/ck1/de/", MON_NAME="Toán 12", MON_SHORT="Toán 12", MON_EMOJI="∂",
              sets=["toan12-de1-ck1", "toan12-de2-ck1", "toan12-de3-ck1", "toan12-de4-ck1", "toan12-de5-ck1", "toan12-de6-ck1", "toan12-de7-ck1", "toan12-luyenthem-ck1"], video="bai2", PANEL=PANEL_TOAN12_CK1, LN=LN_T12, EXTRA=EXTRA_TOAN12_CK1, SCORE_NOTE=NOTE_3PHAN + " Riêng bộ Bài tập luyện thêm, mỗi câu có cùng số điểm.")]

# Trang theo bai hoc (PHIEU = [] thi trang chi co bai tap): noi dung (PHIEU, BAI_TAP) nam trong _src/bai/<module>.py, hinh mach dien ve bang _src/mach.py
def struct(rows):
    return '      <h3>📚 Trong bài này</h3>\n      <div class="struct" style="margin-top:12px">' + "".join(f'<div class="row"><div class="ic" style="background:{c}">{i}</div><div><b>{t}</b><small>{d}</small></div></div>' for i, c, t, d in rows) + "</div>"
T12 = dict(lop="12", mon="toan", MON_NAME="Toán 12", MON_SHORT="Toán 12", MON_EMOJI="∂", LN=LN_T12)
BAI = [dict(module="khtn8_bai22", lop="8", mon="khtn", so=22, ten="Mạch điện đơn giản", MON_NAME="Khoa học tự nhiên 8", MON_SHORT="KHTN 8", MON_EMOJI="🔌", LN=LN_KHTN,
            PANEL=struct([("🔋", "rgba(139,92,246,.25)", "Mạch điện và sơ đồ mạch điện", "Kí hiệu các bộ phận, cách vẽ sơ đồ"), ("➡️", "rgba(34,211,238,.2)", "Chiều dòng điện", "Từ cực dương, qua dụng cụ điện, tới cực âm"),
                          ("🛡️", "rgba(244,114,182,.22)", "Thiết bị trong mạch điện", "Cầu chì, cầu dao tự động, rơle, chuông điện")])),
       dict(module="khtn8_bai23", lop="8", mon="khtn", so=23, ten="Tác dụng của dòng điện", MON_NAME="Khoa học tự nhiên 8", MON_SHORT="KHTN 8", MON_EMOJI="💡", LN=LN_KHTN,
            PANEL=struct([("🔥", "rgba(139,92,246,.25)", "Tác dụng nhiệt", "Bàn là, ấm điện, đèn sợi đốt"), ("💡", "rgba(34,211,238,.2)", "Tác dụng phát sáng", "Đèn LED chỉ cho dòng điện đi một chiều"),
                          ("🧪", "rgba(244,114,182,.22)", "Tác dụng hóa học", "Tách đồng khỏi dung dịch, mạ kim loại"), ("⚠️", "rgba(251,191,36,.2)", "Tác dụng sinh lí", "Điện giật, điện châm, an toàn điện")])),
       dict(module="toan11_bai7", lop="11", mon="toan", so=7, ten="Cấp số nhân", MON_NAME="Toán 11", MON_SHORT="Toán 11", MON_EMOJI="∞", LN=LN_T11,
            PANEL=struct([("✖️", "rgba(139,92,246,.25)", "Cấp số nhân", "Nhận biết, tìm công bội, chứng minh"), ("🔢", "rgba(34,211,238,.2)", "Số hạng tổng quát", "Tính số hạng bất kì từ số hạng đầu và công bội"),
                          ("➕", "rgba(244,114,182,.22)", "Tổng n số hạng đầu", "Công thức và các bài toán thực tế")])),
       dict(module="toan11_bai15", lop="11", mon="toan", so=15, ten="Giới hạn của dãy số", MON_NAME="Toán 11", MON_SHORT="Toán 11", MON_EMOJI="∞", LN=LN_T11,
            PANEL=struct([("🎯", "rgba(139,92,246,.25)", "Giới hạn hữu hạn", "Các giới hạn cơ bản, chia cho lũy thừa cao nhất"), ("♾️", "rgba(34,211,238,.2)", "Cấp số nhân lùi vô hạn", "Tính tổng, đổi số thập phân tuần hoàn ra phân số"),
                          ("📈", "rgba(244,114,182,.22)", "Giới hạn vô cực", "Dần tới dương vô cực, âm vô cực")])),
       dict(module="toan11_bai18", lop="11", mon="toan", so=18, ten="Lũy thừa với số mũ thực", MON_NAME="Toán 11", MON_SHORT="Toán 11", MON_EMOJI="∞", LN=LN_T11,
            PANEL=struct([("🔢", "rgba(139,92,246,.25)", "Số mũ nguyên và căn bậc n", "Định nghĩa, tính giá trị"), ("🧮", "rgba(34,211,238,.2)", "Số mũ hữu tỉ, số mũ thực", "Tính chất, rút gọn biểu thức"),
                          ("⚖️", "rgba(244,114,182,.22)", "So sánh và ứng dụng", "So sánh hai lũy thừa, lãi kép, định luật Kepler")])),
       dict(module="toan12_bai8", so=8, ten="Biểu thức tọa độ của các phép toán vectơ", **T12,
            PANEL=struct([("🧭", "rgba(139,92,246,.25)", "Tọa độ của tổng, hiệu, tích với một số", "Cộng, trừ, nhân theo từng tọa độ"), ("📐", "rgba(34,211,238,.2)", "Tích vô hướng, độ dài và góc", "Xét vuông góc, tính độ dài, tính góc"),
                          ("🚁", "rgba(244,114,182,.22)", "Bài toán thực tế", "Đường bay của drone, hợp lực, camera an ninh")])),
       dict(module="toan12_bai9", so=9, ten="Khoảng biến thiên và khoảng tứ phân vị", **T12,
            PANEL=struct([("↔️", "rgba(139,92,246,.25)", "Khoảng biến thiên", "Bỏ qua nhóm có tần số 0 ở hai đầu"), ("📊", "rgba(34,211,238,.2)", "Khoảng tứ phân vị", "Tìm nhóm chứa Q₁, Q₃ bằng tần số tích lũy"),
                          ("⚖️", "rgba(244,114,182,.22)", "So sánh độ phân tán", "Mẫu số liệu nào đồng đều hơn?")])),
       dict(module="toan12_bai11", so=11, ten="Nguyên hàm", **T12,
            PANEL=struct([("∫", "rgba(139,92,246,.25)", "Nguyên hàm cơ bản", "Lũy thừa, lượng giác, hàm số mũ"), ("🧩", "rgba(34,211,238,.2)", "Biến đổi rồi tìm nguyên hàm", "Khai triển, tách phân thức, công thức lượng giác"),
                          ("🚗", "rgba(244,114,182,.22)", "Bài toán thực tế", "Quãng đường, vận tốc, tốc độ thay đổi")])),
       dict(module="toan12_bai12", so=12, ten="Tích phân", **T12,
            PANEL=struct([("📏", "rgba(139,92,246,.25)", "Định nghĩa tích phân", "Tính hiệu F(b) − F(a)"), ("🧮", "rgba(34,211,238,.2)", "Tính chất của tích phân", "Tách cận, dấu giá trị tuyệt đối"),
                          ("🛵", "rgba(244,114,182,.22)", "Bài toán thực tế", "Quãng đường phanh, nhiệt độ trung bình")]))]
import khtn9_ds; BAI += khtn9_ds.ds(struct)  # KHTN 9: moi bai mot file _src/bai/khtn9_bai*.py
import khtn8_lib; BAI += khtn8_lib.ds_bai(LN_KHTN, struct)  # cac bai KHTN 8 soan bang khtn8_lib tu khai bao
import toan8_ds  # Toan 8: them bai vao _src/bai/toan8_ds.py
BAI += toan8_ds.BAI(struct, lop="8", mon="toan", MON_NAME="Toán 8", MON_SHORT="Toán 8", MON_EMOJI="📐", LN=LN_TOAN, SCORE_NOTE=NOTE_DEFAULT.replace("mỗi câu trắc nghiệm và mỗi câu Đúng/Sai", "mỗi câu trắc nghiệm, Đúng/Sai và trả lời ngắn"))
import toan11_ds; BAI += toan11_ds.bai(struct, LN_T11, NOTE_DEFAULT)  # cac bai Toan 11 khai bao trong _src/bai/toan11_ds.py
import toan12_ds; BAI += [dict(T12, PANEL=struct(d.pop("rows")), **d) for d in toan12_ds.DS]  # cac bai Toan 12 khai bao trong _src/bai/toan12_ds.py
import toan10_ds; BAI += toan10_ds.BAI(struct, LN_T10)  # Toan 10: danh sach bai o _src/bai/toan10_ds.py
for b in BAI:
    if b["lop"] == "12": b["SCORE_NOTE"] = NOTE_DEFAULT.replace("mỗi câu trắc nghiệm và mỗi câu Đúng/Sai", "mỗi câu trắc nghiệm, Đúng/Sai và trả lời ngắn")
import toan9_muc; BAI += toan9_muc.BAI(struct)  # Toan 9: danh muc bai nam trong _src/bai/toan9_muc.py
import thpt; BAI += thpt.ds(struct, NOTE_DEFAULT.replace("mỗi câu trắc nghiệm và mỗi câu Đúng/Sai", "mỗi câu trắc nghiệm, Đúng/Sai và trả lời ngắn"))  # Li, Hoa, Sinh 10-12: moi bai mot file, xem _src/thpt.py
for b in BAI:
    m = importlib.import_module(b["module"]) if isinstance(b["module"], str) else b["module"]; SETS += m.BAI_TAP; n = f"Bài {b['so']}"
    from mach import mach  # chi dung cho phieu co muc "thu" (bam cong tac de dong, mo mach)
    thu = [mach(tren=[("den", 170, "")], duoi=[("pin", 110, ""), (k, 230, "")]) for k in ("ctmo", "ctdong")]
    thu[1] = thu[1].replace('</svg>', '<circle cx="170" cy="45" r="30" fill="#facc15" opacity=".4"/></svg>').replace('<circle r="14" ', '<circle r="14" style="fill:#fde047" ')
    data = json.dumps(dict(key=m.KEY, muc=m.PHIEU, thu=thu if any(x.get("thu") for x in m.PHIEU) else []), ensure_ascii=False).replace("<", "\\u003c")
    trang = dict(b, dot=f"bai{b['so']}", DOT=(b["ten"], n), sets=[s["id"] for s in m.BAI_TAP], TITLE=f"{n}. {b['ten']} – {b['MON_SHORT']}", TITLE_FOOT=f"{n}. {b['ten']} · {b['MON_NAME']}",
        DESC=f"{n}. {b['ten']} – {b['MON_NAME']} (Kết nối tri thức): phiếu học tập và bài tập có lời giải.", H1=f'{n}. <span class="gt">{b["ten"]}</span>',
        LEAD="Làm phiếu học tập trước để nắm kiến thức, rồi luyện bài tập có lời giải.", TAB_DE="Bài tập", TEN_BO="bộ bài tập", MENU_FOOT="chọn bài khác",
        CTA_DE='        <button class="btn pri" data-go="phieu">📝 Làm phiếu học tập</button>\n        <button class="btn" data-go="khtn">📚 Làm bài tập</button>',
        TAB_PHIEU='    <button class="tab" data-v="phieu">📝 Phiếu học tập</button>\n', CSS_THEM=open(W + "phieu.css", encoding="utf-8").read(),
        PHIEU=f'<section class="view" id="v-phieu">\n  <div class="sec-h"><div><h2>📝 Phiếu học tập {n}</h2><p>Bài làm tự lưu trên máy này. Em làm xong mỗi phần rồi mới mở đáp án, cuối cùng bấm <b>Nộp cho cô</b> ở cuối phiếu.</p></div></div>\n  <div data-video="{b["lop"]}-{b["mon"]}-bai{b["so"]}"></div><div id="phieuRoot"></div>\n  <div class="cta"><button class="btn pri" data-go="khtn">Làm xong rồi, sang bài tập →</button></div>\n</section>\n<script type="application/json" id="phieuData">{data}</script>\n\n',
        JS_PHIEU=open(W + "phieu.js", encoding="utf-8").read() + "\n", HASH_THEM=', "phieu"', MO_DAU=' else go("phieu");')
    if all(not (s["mc"] or s["tf"] or s.get("sa")) for s in m.BAI_TAP): trang["SCORE_NOTE"] = NOTE_TULUAN
    if not m.PHIEU:  # bai chi co bai tap
        for x in ("TAB_PHIEU", "PHIEU", "JS_PHIEU", "HASH_THEM", "MO_DAU"): trang[x] = ""
        trang.update(video=f"bai{b['so']}", DESC=f"{n}. {b['ten']} – {b['MON_NAME']} (Kết nối tri thức): bài tập có lời giải.", LEAD="Em tự làm từng câu ra giấy, rồi mở lời giải để so lại.",
                     CTA_DE='        <button class="btn pri" data-go="khtn">📚 Làm bài tập</button>')
    PAGES.append(trang)


def w(path, s):
    os.makedirs(os.path.dirname(R + path), exist_ok=True); open(R + path, "w", encoding="utf-8").write(s)

def redirect(target, note):
    return f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Đang chuyển trang…</title>
<script>{target}</script>
</head><body style="font-family:system-ui,sans-serif;background:#070b1a;color:#e8ecff;padding:40px;text-align:center"><p>{note}</p></body></html>
'''

# 1. Menu
w("index.html", thpt.menu(open(W + "menu_tpl.html", encoding="utf-8").read()).replace("/*T12CSS*/", css).replace("/*BAI_TOAN9*/", toan9_muc.MENU()).replace("/*BAI_KHTN9*/[]", khtn9_ds.menu()).replace("/*KHTN8_BAI*/", khtn8_lib.menu_bai(BAI))
  .replace("/*BAI_TOAN8*/", ",\n            ".join(f'{{ url: "lop8/toan/bai{so}/", ten: "Bài {so}. {ten}", mo: "Phiếu học tập · bài tập có lời giải" }}' for so, ten, *_ in toan8_ds.DS)))
# 2. Trang lop/mon/dot
tpl = open(W + "page_tpl.html", encoding="utf-8").read()
for p in PAGES:
    path = p.get("path") or f"lop{p['lop']}/{p['mon']}/{p['dot']}/"
    sets = [s for s in SETS if s["id"] in p["sets"]]
    nq = sum(len(s["mc"]) + len(s["tf"]) + len(s.get("sa", [])) + len(s["es"]) for s in sets)
    dn, ds = p.get("DOT") or DOT[p["dot"]]
    p = dict(dict(EXTRA="", SCORE_NOTE=NOTE_DEFAULT, TITLE=f"Ôn tập {ds} – {p['MON_NAME']}", TITLE_FOOT=f"Ôn tập {ds} · {p['MON_NAME']}",
        VIDEO=f'  <div data-video="{p["lop"]}-{p["mon"]}-{p["video"]}"></div>\n' if p.get("video") else "",
        DESC=f"Ôn tập {dn} – {p['MON_NAME']} (Kết nối tri thức): luyện từng câu, thi thử có bấm giờ, xem lời giải, lưu kết quả.",
        H1=f'Ôn tập <span class="gt">{dn}</span><br>{p["MON_NAME"]}', LEAD="Sách Kết nối tri thức với cuộc sống. Luyện từng câu có lời giải, thi thử có bấm giờ, nộp bài là biết điểm ngay.",
        CTA_DE='        <button class="btn pri" data-go="khtn">📚 Vào bộ đề</button>', TAB_DE="Bộ đề", TEN_BO="bộ đề", MENU_FOOT="chọn đợt ôn tập khác",
        TAB_PHIEU="", CSS_THEM="", PHIEU="", JS_PHIEU="", HASH_THEM="", MO_DAU=""), **p)
    v = dict(p, LOP=p["lop"], MON=p["mon"], ROOT="../" * path.count("/"), DOT_NAME=dn, DOT_SHORT=ds,
             LN=json.dumps(p["LN"], ensure_ascii=False), CHIPS=f'<span class="chip"><b>{len(sets)}</b> {p["TEN_BO"]}</span><span class="chip"><b>{nq}</b> câu hỏi có lời giải</span><span class="chip">Thi thử có <b>bấm giờ</b></span>')
    s = tpl.replace("/*T12CSS*/", css).replace("/*SETS*/", json.dumps(sets, ensure_ascii=False).replace("<", "\\u003c"))
    s = re.sub(r"\{\{(\w+)\}\}", lambda m: str(v[m.group(1)]), s)
    assert "{{" not in s, (p["lop"], s[s.find("{{")-80:s.find("{{")+40])
    w(path + "index.html", s)
# 3. Link cu -> trang moi
w("lop8/index.html", redirect('var h=location.hash;location.replace(h==="#toan"?"../#lop8-toan":"khtn/ck1/"+(h==="#kq"?"#kq":""));', 'Đang chuyển đến trang ôn tập lớp 8…'))
print("built", [p["lop"] + p["mon"] + p["dot"] for p in PAGES])
