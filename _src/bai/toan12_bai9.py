# Toan 12 (KNTT) - Bai 9. Khoang bien thien va khoang tu phan vi: phieu hoc tap + bai tap
KEY = "toan12-bai9"

def bang(*rows):
    return '<div class="tkwrap"><table class="tk">' + "".join(f"<tr><th>{r[0]}</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows) + "</table></div>"

# ---------- PHIEU HOC TAP ----------
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="ct", loai="chon", ten="Hoạt động 1. Công thức cần nhớ",
      de=r"Cho mẫu số liệu ghép nhóm gồm các nhóm $[a_1;a_2)$, …, $[a_k;a_{k+1})$ với tần số tương ứng $m_1,\ldots,m_k$ (trong đó $m_1\gt0$, $m_k\gt0$) và cỡ mẫu $n=m_1+\cdots+m_k$. Chọn nội dung thích hợp cho mỗi chỗ trống.",
      html=r"<p>a) Khoảng biến thiên $R$ bằng {0}</p><p>b) Khoảng tứ phân vị $\Delta_Q$ bằng {1}</p>"
           r"<p>c) Tứ phân vị thứ $r$ ($r=1,2,3$) là $Q_r=a_p+\dfrac{\frac{rn}{4}-(m_1+\cdots+m_{p-1})}{m_p}\cdot(a_{p+1}-a_p)$, trong đó $[a_p;a_{p+1})$ là {2}, $m_p$ là {3}.</p>"
           "<p>d) Khoảng biến thiên và khoảng tứ phân vị dùng để đo mức độ {4} của mẫu số liệu. Các giá trị này càng lớn thì mẫu số liệu càng {5}.</p>"
           "<p>e) Khoảng tứ phân vị chỉ phụ thuộc vào nửa giữa của mẫu số liệu nên không bị ảnh hưởng bởi các {6}.</p>",
      dap=["đầu mút phải nhóm cuối − đầu mút trái nhóm đầu", "Q₃ − Q₁", "nhóm chứa tứ phân vị thứ r", "tần số của nhóm đó", "phân tán", "phân tán", "giá trị bất thường"],
      ngan=[["đầu mút phải nhóm cuối − đầu mút trái nhóm đầu", "tần số lớn nhất − tần số nhỏ nhất", "độ dài của một nhóm"], ["Q₃ + Q₁", "Q₂ − Q₁", "Q₃ − Q₁"], ["nhóm có tần số lớn nhất", "nhóm chứa tứ phân vị thứ r", "nhóm đầu tiên"], ["cỡ mẫu", "tần số của nhóm đó", "độ dài của nhóm đó"],
            ["trung tâm", "phân tán", "chính xác"], ["tập trung", "phân tán"], ["giá trị ở giữa", "giá trị bất thường", "tần số"]]),
 dict(id="bg", loai="chon", ten="Hoạt động 2. Thời gian tự học mỗi ngày", de="Thời gian tự học mỗi ngày của 40 học sinh được thống kê như sau. Kết quả không nguyên làm tròn đến hàng phần trăm."
      + bang(("Thời gian (phút)", "[0;20)", "[20;40)", "[40;60)", "[60;80)", "[80;100)"), ("Số học sinh", 5, 9, 12, 10, 4)),
      html=r"<p>a) Tần số tích lũy của các nhóm lần lượt là 5; {0}; {1}; {2}; 40.</p><p>b) Khoảng biến thiên $R=$ {3} (phút).</p><p>c) $\dfrac n4=$ {4}, nhóm chứa $Q_1$ là {5}, $Q_1\approx$ {6}</p>"
           r"<p>d) $\dfrac{3n}4=$ {7}, nhóm chứa $Q_3$ là {8}, $Q_3=$ {9}</p><p>e) Khoảng tứ phân vị $\Delta_Q\approx$ {10} (phút).</p>",
      dap=["14", "26", "36", "100", "10", "[20; 40)", "31,11", "30", "[60; 80)", "68", "36,89"],
      ngan=[["9", "14", "17"], ["12", "21", "26"], ["10", "36", "38"], ["80", "100", "40"], ["10", "20", "5"], ["[0; 20)", "[20; 40)", "[40; 60)"], ["25,56", "31,11", "35,56"], ["20", "30", "35"], ["[40; 60)", "[60; 80)", "[80; 100)"], ["64", "66", "68"], ["32,44", "36,89", "38,68"]],
      ghi=r"Cách tính: $Q_1=20+\dfrac{10-5}{9}\cdot20\approx31{,}11$ và $Q_3=60+\dfrac{30-26}{10}\cdot20=68$."),
]

# ---------- BAI TAP ----------
BAI_TAP = [
 dict(id="toan12-bai9-bt", subj="toan", title="Bài tập tự luận", level="Vừa", time=30, note="3 câu tự luận — có lời giải từng câu", mc=[], tf=[], es=[
   dict(q="Quãng đường chạy bộ trong một tuần của các bạn ở hai nhóm <b>A</b> và <b>B</b> được cho trong bảng sau:"
          + bang(("Quãng đường (km)", "[0;5)", "[5;10)", "[10;15)", "[15;20)", "[20;25)"), ("Số bạn nhóm A", 3, 6, 8, 2, 1), ("Số bạn nhóm B", 0, 7, 10, 3, 0))
          + "Tìm khoảng biến thiên $R_A$, $R_B$ của quãng đường chạy của mỗi nhóm. Theo khoảng biến thiên, quãng đường chạy của nhóm nào phân tán hơn?",
        e=r"Nhóm A: nhóm đầu có tần số khác 0 là $[0;5)$, nhóm cuối là $[20;25)$ nên $R_A=25-0=25$ (km).<br>Nhóm B: tần số của $[0;5)$ và $[20;25)$ bằng 0, nên nhóm đầu là $[5;10)$, nhóm cuối là $[15;20)$. Suy ra $R_B=20-5=15$ (km).<br>Do $R_A\gt R_B$ nên theo khoảng biến thiên, quãng đường chạy của <b>nhóm A</b> phân tán hơn."),
   dict(q="Thời gian di chuyển từ nhà đến trường của 50 học sinh được cho trong bảng sau:"
          + bang(("Thời gian (phút)", "[0;10)", "[10;20)", "[20;30)", "[30;40)", "[40;50)"), ("Số học sinh", 6, 14, 16, 10, 4))
          + "Tính khoảng tứ phân vị của mẫu số liệu ghép nhóm trên (làm tròn đến hàng phần trăm).",
        e=r"Cỡ mẫu $n=50$. Tần số tích lũy: $6;20;36;46;50$.<br>$\dfrac n4=12{,}5$ và $6\lt12{,}5\le20$ nên nhóm chứa $Q_1$ là $[10;20)$: $Q_1=10+\dfrac{12{,}5-6}{14}\cdot10\approx14{,}64$.<br>$\dfrac{3n}4=37{,}5$ và $36\lt37{,}5\le46$ nên nhóm chứa $Q_3$ là $[30;40)$: $Q_3=30+\dfrac{37{,}5-36}{10}\cdot10=31{,}5$.<br>$\Delta_Q=Q_3-Q_1\approx16{,}86$ (phút)."),
   dict(q="Một xưởng dùng hai máy <b>A</b> và <b>B</b> để đóng gạo vào túi loại 5 kg. Kiểm tra ngẫu nhiên 40 túi của mỗi máy, khối lượng thực tế được thống kê như sau:"
          + bang(("Khối lượng (g)", "[4970;4980)", "[4980;4990)", "[4990;5000)", "[5000;5010)", "[5010;5020)"), ("Số túi máy A", 2, 6, 14, 12, 6), ("Số túi máy B", 1, 3, 18, 15, 3))
          + "a) Tính khoảng biến thiên của khối lượng túi gạo mỗi máy. Dựa vào khoảng biến thiên, có so sánh được độ ổn định của hai máy không?<br>b) Tính khoảng tứ phân vị của khối lượng túi gạo mỗi máy (làm tròn đến hàng phần trăm).<br>c) Máy nào đóng gói ổn định hơn (khối lượng các túi đồng đều hơn)? Giải thích.",
        e=r"Mỗi máy có $n=40$, $\dfrac n4=10$, $\dfrac{3n}4=30$.<br>a) Cả hai máy đều có nhóm đầu $[4970;4980)$ và nhóm cuối $[5010;5020)$ có tần số khác 0 nên $R_A=R_B=5020-4970=50$ (g). Hai khoảng biến thiên bằng nhau nên <b>không so sánh được</b> độ ổn định của hai máy dựa vào $R$.<br>"
          r"b) <i>Máy A:</i> tần số tích lũy $2;8;22;34;40$. $Q_1=4990+\dfrac{10-8}{14}\cdot10\approx4991{,}43$; $Q_3=5000+\dfrac{30-22}{12}\cdot10\approx5006{,}67$. Suy ra $\Delta_{Q,A}\approx15{,}24$ (g).<br>"
          r"<i>Máy B:</i> tần số tích lũy $1;4;22;37;40$. $Q_1=4990+\dfrac{10-4}{18}\cdot10\approx4993{,}33$; $Q_3=5000+\dfrac{30-22}{15}\cdot10\approx5005{,}33$. Suy ra $\Delta_{Q,B}=12$ (g).<br>"
          r"c) Vì $\Delta_{Q,B}\lt\Delta_{Q,A}$ nên khối lượng các túi của máy B tập trung hơn quanh giữa mẫu. Vậy <b>máy B</b> đóng gói ổn định hơn.")]),
]

from toan12_bai9b import TN, PHIEU2
PHIEU = PHIEU + PHIEU2
BAI_TAP = TN + BAI_TAP
