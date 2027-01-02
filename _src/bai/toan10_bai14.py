# Toan 10 (KNTT, tap 1) - Bai 14. Cac so dac trung do do phan tan: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
from hinh import _svg, K
def hop(x0, x1, buoc, *hang, s=14):
    """Bieu do hop tren truc so x0..x1. Moi hang: (ten, rau trai, Q1, Q2, Q3, rau phai, (gia tri bat thuong...))"""
    m = 62 if hang[0][0] else 24; X = lambda v: m + (v - x0) * s; b = ""; ln = lambda a, c, d, e, w=2, k=K: f'<line x1="{a:.1f}" y1="{c}" x2="{d:.1f}" y2="{e}" stroke="{k}" stroke-width="{w}"/>'
    for i, (t, a, q1, q2, q3, c, r) in enumerate(hang):
        y = 34 + 56 * i
        if t: b += f'<text x="8" y="{y + 5}">{t}</text>'
        b += ln(X(a), y, X(q1), y) + ln(X(q3), y, X(c), y) + ln(X(a), y - 9, X(a), y + 9) + ln(X(c), y - 9, X(c), y + 9)
        b += f'<rect x="{X(q1):.1f}" y="{y - 16}" width="{(q3 - q1) * s:.1f}" height="32" fill="#dbeafe" stroke="{K}" stroke-width="2"/>' + ln(X(q2), y - 16, X(q2), y + 16, 3)
        b += "".join(f'<circle cx="{X(v):.1f}" cy="{y}" r="4" fill="#c2410c"/>' for v in r)
    y = 34 + 56 * len(hang); b += ln(X(x0) - 8, y, X(x1) + 10, y, 1.4, "#111")
    for k in range(int((x1 - x0) / buoc) + 1):
        v = x0 + k * buoc; b += ln(X(v), y - 4, X(v), y + 4, 1.4, "#111") + f'<text x="{X(v):.1f}" y="{y + 20}" font-size="14" text-anchor="middle">{v}</text>'
    return _svg(round(X(x1) + 24), y + 30, b)
KEY = "toan10-bai14"
PHIEU = [
 chon("kb", "Hoạt động 1. Khoảng biến thiên và khoảng tứ phân vị", "Điểm của hai bạn qua 7 bài kiểm tra:<br>An: 7; 7; 7; 8; 8; 9; 10. &nbsp; Bình: 4; 6; 8; 9; 9; 10; 10.",
      r"<p>a) Số trung bình của An là [[8|7,5|9]], của Bình là [[8|7,5|9]].</p><p>b) Khoảng biến thiên của An: $R=10-7=$ [[3|4|6]]; của Bình: $R=$ [[6|3|10]].</p><p>c) An có $Q_1=7$, $Q_3=9$ nên $\Delta_Q=$ [[2|3|1]]. Bình có $Q_1=6$, $Q_3=10$ nên $\Delta_Q=$ [[4|3|2]].</p><p>d) Bạn học đều hơn là [[An|Bình]].</p>",
      r"Ghi nhớ: khoảng biến thiên $R$ là hiệu giữa giá trị lớn nhất và nhỏ nhất. Khoảng tứ phân vị $\Delta_Q=Q_3-Q_1$. Hai số này càng lớn thì mẫu càng phân tán; $\Delta_Q$ không bị ảnh hưởng nhiều bởi giá trị bất thường.", "I. Hình thành kiến thức"),
 chon("ps", "Hoạt động 2. Phương sai và độ lệch chuẩn", r"Cho mẫu 2; 4; 6; 8. Số trung bình $\bar x=5$.",
      bang(["$x_i$", "2", "4", "6", "8"], [r"$x_i-\bar x$", "$-3$", "[[−1|1|0]]", "[[1|−1|3]]", "$3$"], [r"$(x_i-\bar x)^2$", "$9$", "[[1|−1|4]]", "[[1|3|2]]", "[[9|6|3]]"]) + r"<p>a) Tổng bình phương độ lệch là [[20|0|12]]. &nbsp; b) Phương sai $s^2=\dfrac{20}4=$ [[5|4|20]]. &nbsp; c) Độ lệch chuẩn $s=$ [[√5|5|√20]].</p>",
      r"Ghi nhớ: $s^2=\dfrac{(x_1-\bar x)^2+(x_2-\bar x)^2+\ldots+(x_n-\bar x)^2}n$, $s=\sqrt{s^2}$. Có thể tính nhanh $s^2=\dfrac{x_1^2+\ldots+x_n^2}n-\bar x^2$."),
 chon("bt", "Hoạt động 3. Giá trị bất thường", r"Giá trị lớn hơn $Q_3+1{,}5\Delta_Q$ hoặc nhỏ hơn $Q_1-1{,}5\Delta_Q$ được xem là giá trị bất thường.", "<p>Mẫu: 5; 6; 7; 7; 8; 9; 10; 20.</p><p>a) $Q_1=$ [[6,5|6|7]], $Q_3=$ [[9,5|9|10]], $\\Delta_Q=$ [[3|4|2,5]].</p><p>b) $Q_1-1{,}5\\Delta_Q=$ [[2|3,5|5]], $Q_3+1{,}5\\Delta_Q=$ [[14|12,5|20]].</p><p>c) Giá trị bất thường là [[20|5|10]].</p>"),
 chon("hop", "Hoạt động 4. Biểu đồ hộp", "Biểu đồ hộp cho thấy tứ phân vị và giá trị bất thường. Biểu đồ dưới đây vẽ cho mẫu ở Hoạt động 3." + hop(4, 21, 1, ("", 5, 6.5, 7.5, 9.5, 10, (20,)), s=22),
      r"<p>a) Hai cạnh bên của hộp ứng với $Q_1=6{,}5$ và $Q_3=$ [[9,5|10|7,5]]; vạch bên trong hộp ứng với trung vị $Q_2=$ [[7,5|6,5|8]].</p><p>b) Chiều dài của hộp chính là [[khoảng tứ phân vị|khoảng biến thiên|độ lệch chuẩn]].</p><p>c) Hai đoạn thẳng hai bên hộp kéo đến giá trị nhỏ nhất và lớn nhất trong các giá trị không bất thường, là 5 và [[10|20|14]].</p><p>d) Điểm nằm riêng ở 20 là [[giá trị bất thường|số trung bình|trung vị]].</p>",
      "Ghi nhớ: hộp chứa khoảng 50% số liệu ở giữa. Hộp càng dài thì nửa số liệu ở giữa càng phân tán."),
 viet("l1", "Bài 1. Tính các số đặc trưng", "Cân nặng (kg) của 8 bạn: 45; 48; 50; 50; 52; 54; 55; 62. Tính $R$, $\\Delta_Q$, phương sai và độ lệch chuẩn.", r"$R=62-45=17$. $Q_1=\dfrac{48+50}2=49$; $Q_3=\dfrac{54+55}2=54{,}5$; $\Delta_Q=5{,}5$.<br>$\bar x=\dfrac{416}8=52$. Bình phương độ lệch: $49+16+4+4+0+4+9+100=186$.<br>$s^2=\dfrac{186}8=23{,}25$; $s\approx4{,}82$ kg.", "II. Luyện tập"),
 viet("l2", "Bài 2. So sánh độ phân tán", "Hai máy đóng gói đường, mỗi máy kiểm tra 5 gói (gam):<br>Máy A: 498; 500; 501; 499; 502. &nbsp; Máy B: 490; 505; 500; 495; 510.<br>Máy nào hoạt động ổn định hơn?", r"Cả hai máy có $\bar x=500$.<br>$s_A^2=\dfrac{4+0+1+1+4}5=2$; $s_B^2=\dfrac{100+25+0+25+100}5=50$.<br>$s_A\lt s_B$ nên máy A ổn định hơn."),
 viet("vd", "Bài 3. Chọn vận động viên", "Thành tích chạy 100 m (giây) của hai vận động viên trong 5 lần chạy:<br>M: 11,2; 11,3; 11,3; 11,4; 11,3. &nbsp; N: 10,9; 11,8; 11,0; 11,7; 11,1.<br>Nên chọn ai nếu cần thành tích ổn định? Nếu cần cơ hội đạt thành tích cao nhất?", r"Cả hai có $\bar x=11{,}3$.<br>$s_M^2=\dfrac{0{,}01+0+0+0{,}01+0}5=0{,}004$; $s_N^2=\dfrac{0{,}16+0{,}25+0{,}09+0{,}16+0{,}04}5=0{,}14$.<br>M ổn định hơn. N có lần chạy nhanh nhất (10,9 giây) nên có cơ hội đạt thành tích cao hơn nhưng nhiều rủi ro.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai14-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Khoảng biến thiên của mẫu 4; 9; 2; 7; 15 là", "$13$", "$15$", "$11$", "$7$", "$15-2$."),
   C("Mẫu có $Q_1=12$, $Q_3=20$. Khoảng tứ phân vị là", "$8$", "$32$", "$16$", "$4$", "$Q_3-Q_1$."),
   C("Mẫu có phương sai bằng 9. Độ lệch chuẩn là", "$3$", "$81$", "$9$", "$4{,}5$", r"$s=\sqrt{s^2}$."),
   C("Phương sai của mẫu 1; 3; 5 là", r"$\dfrac83$", "$4$", "$8$", "$2$", r"$\bar x=3$; $\dfrac{4+0+4}3$."),
   C("Mẫu nào có độ phân tán nhỏ nhất?", "5; 5; 5; 5", "4; 5; 5; 6", "1; 5; 5; 9", "3; 4; 6; 7", "Các giá trị bằng nhau nên phương sai bằng 0."),
   C("Khoảng tứ phân vị của mẫu 2; 4; 5; 7; 8; 10; 13 là", "$6$", "$5$", "$11$", "$7$", "$Q_1=4$, $Q_3=10$."),
   C("Mẫu có $Q_1=10$, $Q_3=18$. Giá trị nào là giá trị bất thường?", "$31$", "$0$", "$29$", "$-1$", "$\\Delta_Q=8$: khoảng bình thường từ $-2$ đến 30."),
   C("Đơn vị của độ lệch chuẩn", "giống đơn vị của số liệu", "là bình phương đơn vị của số liệu", "luôn là phần trăm", "không có", "Phương sai có đơn vị bình phương, lấy căn thì trở lại đơn vị ban đầu."),
   C("Đại lượng nào <b>không</b> đo độ phân tán?", "Trung vị", "Khoảng biến thiên", "Phương sai", "Khoảng tứ phân vị", "Trung vị đo xu thế trung tâm."),
   C("Mẫu A và B có cùng số trung bình, $s_A=1{,}2$, $s_B=2{,}5$. Nhận xét nào đúng?", "Số liệu của A tập trung quanh số trung bình hơn B", "Số liệu của B tập trung quanh số trung bình hơn A", "Hai mẫu phân tán như nhau", "A có nhiều số liệu hơn B", "Độ lệch chuẩn nhỏ hơn thì ít phân tán hơn."),
   C("Phương sai của mẫu 6; 6; 8; 8 là", "$1$", "$2$", "$4$", "$0$", r"$\bar x=7$, mỗi bình phương độ lệch bằng 1."),
   C("Khoảng biến thiên có nhược điểm là", "chỉ phụ thuộc giá trị lớn nhất và nhỏ nhất", "khó tính", "luôn âm", "không dùng được cho số thập phân", "Nên bị ảnh hưởng mạnh bởi giá trị bất thường."),
   C("Biểu đồ hộp sau mô tả một mẫu số liệu. Khoảng tứ phân vị của mẫu là" + hop(8, 30, 2, ("", 10, 14, 17, 22, 28, ())), "$8$", "$18$", "$5$", "$3$", "Hai cạnh bên của hộp ở 14 và 22: $\\Delta_Q=22-14=8$."),
  ], tf=[
   D("Cho mẫu 3; 5; 7; 9; 11.", ("Khoảng biến thiên là 8.", True, "$11-3$."), ("Số trung bình là 7.", True, r"$\dfrac{35}5$."), ("Phương sai là 8.", True, r"$\dfrac{16+4+0+4+16}5$."), ("Khoảng tứ phân vị là 4.", False, "$Q_1=4$, $Q_3=10$, $\\Delta_Q=6$.")),
   D("Nhiệt độ cao nhất mỗi ngày (°C) trong tuần ở hai thành phố: X: 30; 31; 31; 32; 32; 33; 35. Y: 22; 25; 28; 32; 35; 40; 42.", ("$R_X=5$ và $R_Y=20$.", True, "$35-30$; $42-22$."), ("Hai thành phố có cùng nhiệt độ trung bình.", True, "$224:7=32$ với cả hai."), ("Nhiệt độ ở Y biến động ít hơn ở X.", False, "Y phân tán hơn nhiều."), ("Khoảng tứ phân vị của X là 2.", True, "$Q_1=31$, $Q_3=33$.")),
  ], sa=[
   S("Tính phương sai của mẫu 2; 4; 4; 6.", 2, r"$\bar x=4$; $\dfrac{4+0+0+4}4$."),
   S("Tính khoảng tứ phân vị của mẫu 1; 3; 6; 8; 9; 12; 14; 20.", 8.5, "$Q_1=4{,}5$; $Q_3=13$."),
   S("Mẫu có giá trị nhỏ nhất 18, khoảng biến thiên 25. Giá trị lớn nhất là bao nhiêu?", 43, "$18+25$."),
   S("Mẫu có $Q_1=20$, $Q_3=28$. Giá trị lớn hơn số nào thì được xem là giá trị bất thường?", 40, r"$\Delta_Q=8$; $Q_3+1{,}5\Delta_Q=28+12=40$."),
  ]),
 bo("toan10-bai14-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Cộng thêm 5 vào mỗi giá trị của mẫu thì độ lệch chuẩn", "không đổi", "tăng thêm 5", "tăng gấp 5", r"tăng thêm $\sqrt5$", "Độ lệch so với số trung bình không thay đổi."),
   C("Nhân mỗi giá trị của mẫu với 2 thì phương sai", "gấp 4 lần", "gấp 2 lần", "không đổi", "tăng thêm 2", "Mỗi độ lệch gấp 2 nên bình phương gấp 4."),
   C("Phương sai của mẫu cho bởi bảng là" + bang(["Giá trị", "1", "2", "3"], ["Tần số", "2", "6", "2"]), "$0{,}4$", "$0{,}8$", "$4$", "$0{,}63$", r"$\bar x=2$; $\dfrac{2\cdot1+2\cdot1}{10}$."),
   C("Mẫu có $n=10$, tổng các giá trị 50, tổng bình phương 290. Phương sai là", "$4$", "$2$", "$29$", "$24$", "$29-5^2$."),
   C("Mẫu 10; 12; 13; 14; 15; 16; 17; 30. Giá trị bất thường là", "$30$", "$10$", "$10$ và $30$", "không có", "$Q_1=12{,}5$; $Q_3=16{,}5$; $\\Delta_Q=4$; khoảng bình thường $[6{,}5;22{,}5]$."),
   C("Độ lệch chuẩn của mẫu 10; 20; 30; 40; 50 (làm tròn đến hàng phần mười) là", "$14{,}1$", "$15{,}8$", "$200{,}0$", "$20{,}0$", r"$s^2=\dfrac{400+100+0+100+400}5=200$."),
   C("Thay giá trị lớn nhất của mẫu 9 số bằng một giá trị lớn hơn nhiều. Đại lượng nào không đổi?", "Khoảng tứ phân vị", "Khoảng biến thiên", "Phương sai", "Độ lệch chuẩn", "$Q_3$ là trung bình cộng của giá trị thứ 7 và thứ 8, không phụ thuộc giá trị thứ 9."),
   C("Mẫu 4; $x$; 10 có số trung bình 7. Phương sai của mẫu là", "$6$", "$9$", "$18$", "$3$", r"$x=7$; $\dfrac{9+0+9}3$."),
   C("Hai bạn có điểm trung bình bằng nhau. Bạn P có độ lệch chuẩn 0,5; bạn Q có độ lệch chuẩn 1,8. Kết luận nào hợp lí?", "P học đều hơn Q", "Q học giỏi hơn P", "P có điểm cao nhất cao hơn Q", "Q học đều hơn P", "Độ lệch chuẩn nhỏ hơn: điểm ít chênh lệch."),
   C("Phương sai bằng 0 khi và chỉ khi", "mọi giá trị của mẫu bằng nhau", "số trung bình bằng 0", "mẫu có một mốt", "khoảng tứ phân vị bằng 0", "Tổng các bình phương bằng 0 khi mọi độ lệch bằng 0."),
  ], tf=[
   D("Thời gian (phút) hoàn thành bài của 9 bạn: 20; 22; 25; 26; 28; 30; 31; 34; 54.", ("Trung vị là 28.", True, "Giá trị thứ 5."), ("$Q_1=23{,}5$; $Q_3=32{,}5$.", True, r"$\dfrac{22+25}2$; $\dfrac{31+34}2$."), ("54 là giá trị bất thường.", True, "$Q_3+1{,}5\\cdot9=46\\lt54$."), ("Bỏ giá trị 54 thì khoảng biến thiên giảm đi 10.", False, "Từ 34 xuống 14, giảm 20.")),
   D("Mẫu A: 1; 2; 3; 4; 5. Mẫu B: 11; 12; 13; 14; 15. Mẫu C: 2; 4; 6; 8; 10.", ("A và B có cùng phương sai.", True, "B có được bằng cách cộng 10 vào A."), ("Phương sai của A là 2.", True, r"$\dfrac{4+1+0+1+4}5$."), ("Độ lệch chuẩn của C gấp 2 lần của A.", True, "C gấp đôi A."), ("Phương sai của C là 4.", False, "$4\\cdot2=8$.")),
   D("Biểu đồ hộp sau mô tả điểm kiểm tra của hai lớp." + hop(2, 11, 1, ("10A", 4, 6, 7, 8, 10, ()), ("10B", 3, 5, 7, 9, 10, ()), s=36), ("Hai lớp có cùng trung vị.", True, "Vạch trong hai hộp đều ở 7."), ("Khoảng tứ phân vị của lớp 10B là 4.", True, "$9-5$."), ("Khoảng biến thiên của lớp 10A là 7.", False, "$10-4=6$."), ("Nửa số liệu ở giữa của lớp 10A ít phân tán hơn của lớp 10B.", True, "Hộp của 10A ngắn hơn: $2\\lt4$.")),
  ], sa=[
   S("Tính phương sai của mẫu:" + bang(["Điểm", "6", "7", "8", "9", "10"], ["Số bạn", "1", "2", "4", "2", "1"]), 1.2, r"$\bar x=8$; $\dfrac{4+2+0+2+4}{10}$."),
   S("Mẫu 5 số có $\\bar x=6$ và $s^2=4$. Tính tổng bình phương các số trong mẫu.", 200, "$5(4+36)$."),
   S("Mẫu 7; 8; 9; 10; 11; 12; 13; $x$ với $x\\gt13$. Tìm số nguyên $x$ nhỏ nhất để $x$ là giá trị bất thường.", 19, "$Q_1=8{,}5$; $Q_3=12{,}5$; $\\Delta_Q=4$; cần $x\\gt18{,}5$."),
   S("Mẫu có độ lệch chuẩn 3. Nhân mỗi giá trị với $-2$ rồi cộng 7. Độ lệch chuẩn mới là bao nhiêu?", 6, "$|-2|\\cdot3$."),
  ], es=[
   E("Số lượt khách mỗi ngày của hai quán trong 6 ngày:<br>Quán I: 40; 42; 45; 47; 48; 48. &nbsp; Quán II: 30; 35; 45; 50; 50; 60.<br>Tính số trung bình, phương sai, độ lệch chuẩn và so sánh.", r"$\bar x_1=\dfrac{270}6=45$; $s_1^2=\dfrac{25+9+0+4+9+9}6=\dfrac{56}6\approx9{,}33$; $s_1\approx3{,}06$.<br>$\bar x_2=\dfrac{270}6=45$; $s_2^2=\dfrac{225+100+0+25+25+225}6=100$; $s_2=10$.<br>Số khách trung bình bằng nhau, lượng khách của quán I ổn định hơn."),
   E("Chiều cao cây (cm) sau một tháng: 12; 14; 15; 15; 16; 17; 18; 19; 20; 21; 35.<br>a) Tìm tứ phân vị, khoảng tứ phân vị.<br>b) Tìm giá trị bất thường và nêu một nguyên nhân có thể.<br>c) Vẽ biểu đồ hộp.", "a) $n=11$: $Q_2=17$; $Q_1=15$; $Q_3=20$; $\\Delta_Q=5$.<br>b) $Q_1-7{,}5=7{,}5$; $Q_3+7{,}5=27{,}5$. Giá trị bất thường là 35. Nguyên nhân có thể là ghi nhầm số liệu hoặc cây thuộc giống khác.<br>c) Hộp từ 15 đến 20, vạch trung vị ở 17, hai đoạn thẳng kéo đến 12 và 21, điểm riêng ở 35." + hop(10, 36, 2, ("", 12, 15, 17, 20, 21, (35,)))),
  ]),
 bo("toan10-bai14-vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
   C("Mẫu gồm 4 số $a\\le b\\le c\\le d$ có khoảng biến thiên 0. Phương sai bằng", "$0$", "$1$", "$4$", "không xác định được", "Mọi giá trị bằng nhau."),
   C("Mẫu 10 số có $\\bar x=5$, $s^2=2$. Thêm một số bằng 5 vào mẫu. Phương sai mới là", r"$\dfrac{20}{11}$", "$2$", r"$\dfrac{18}{11}$", r"$\dfrac{25}{11}$", r"Số trung bình không đổi, tổng bình phương độ lệch vẫn là 20, chia cho 11."),
   C("Hai mẫu cùng cỡ $n$, cùng số trung bình 8, phương sai lần lượt là 3 và 5. Gộp hai mẫu lại thì phương sai là", "$4$", "$8$", "$2$", "$3{,}5$", r"$\dfrac{3n+5n}{2n}=4$."),
   C("Cho mẫu 1; 3; $x$ có phương sai nhỏ nhất. Giá trị $x$ là", "$2$", "$1$", "$3$", "$0$", r"$s^2=\dfrac{10+x^2}3-\left(\dfrac{4+x}3\right)^2=\dfrac{2x^2-8x+14}9$, nhỏ nhất tại $x=2$."),
   C("Mẫu 2 số có số trung bình 10, độ lệch chuẩn 3. Hai số đó là", "$7$ và $13$", "$9$ và $11$", "$4$ và $16$", "$8$ và $12$", "$10\\pm3$: $\\dfrac{9+9}2=9$."),
   C("Một mẫu có 100 giá trị đều thuộc đoạn $[0;10]$. Phương sai lớn nhất có thể là", "$25$", "$100$", "$50$", "$10$", "Khi một nửa số giá trị bằng 0, một nửa bằng 10: $\\bar x=5$, $s^2=25$."),
   C("Vẽ biểu đồ hộp cho mẫu 3; 5; 5; 6; 7; 8; 8; 9; 16. Đoạn thẳng bên phải hộp kéo đến giá trị nào?", "$9$", "$16$", "$8{,}5$", "$13{,}75$", "$Q_1=5$; $Q_3=8{,}5$; $\\Delta_Q=3{,}5$; $Q_3+1{,}5\\Delta_Q=13{,}75$. Số 16 là giá trị bất thường nên đoạn thẳng kéo đến 9, số 16 vẽ thành điểm riêng."),
  ], tf=[
   D("Lợi nhuận hằng năm (%) của hai quỹ trong 5 năm: Quỹ X: 6; 7; 8; 9; 10. Quỹ Y: $-4$; 2; 8; 14; 20.", ("Hai quỹ có cùng lợi nhuận trung bình 8%.", True, "$40:5=8$ với cả hai."), ("Phương sai của X là 2, của Y là 72.", True, r"$\dfrac{144+36+0+36+144}5=72$."), ("Độ lệch chuẩn của Y gấp 6 lần của X.", True, r"$\sqrt{72}=6\sqrt2$."), ("Người thích an toàn nên chọn quỹ Y.", False, "X ổn định hơn nên an toàn hơn.")),
  ], sa=[
   S("Mẫu 20 số có $\\bar x=10$, $s^2=4$. Phát hiện một số ghi là 12 nhưng đúng là 8. Tính tổng bình phương các số trong mẫu đúng.", 2000, "Tổng bình phương cũ $20(4+100)=2080$; mới $2080-144+64=2000$."),
   S("Dãy gồm 6 số nguyên $2;3;5;7;8;n$ có số trung bình 5. Tính phương sai của dãy (làm tròn đến hàng phần trăm).", 4.33, "$n=5$; bình phương độ lệch: $9+4+0+4+9+0=26$; $s^2=\\dfrac{26}6$."),
   S("Mẫu 1; 2; 3; 4; 5; 6; 7; 8; 9 có phương sai là bao nhiêu (làm tròn đến hàng phần trăm)?", 6.67, r"$\bar x=5$; $\dfrac{2(16+9+4+1)}9=\dfrac{60}9$."),
  ], es=[
   E(r"Chứng minh $s^2=\dfrac{x_1^2+x_2^2+\ldots+x_n^2}n-\bar x^2$.", r"$\sum(x_i-\bar x)^2=\sum x_i^2-2\bar x\sum x_i+n\bar x^2=\sum x_i^2-2n\bar x^2+n\bar x^2=\sum x_i^2-n\bar x^2$. Chia hai vế cho $n$ được điều phải chứng minh."),
   E("Một lớp có 30 bạn nam điểm trung bình 7, phương sai 1; 20 bạn nữ điểm trung bình 8, phương sai 2. Tính số trung bình và phương sai của cả lớp.", r"$\bar x=\dfrac{210+160}{50}=7{,}4$.<br>Tổng bình phương: nam $30(1+49)=1500$; nữ $20(2+64)=1320$. Tổng 2820.<br>$s^2=\dfrac{2820}{50}-7{,}4^2=56{,}4-54{,}76=1{,}64$."),
   E("Một xưởng quy định: bu-lông đạt chuẩn nếu đường kính lệch không quá 0,2 mm so với 10 mm. Máy I có $\\bar x=10{,}0$; $s=0{,}05$. Máy II có $\\bar x=10{,}0$; $s=0{,}25$ (mm). Máy nào đáng tin hơn? Nếu máy III có $\\bar x=10{,}5$; $s=0{,}01$ thì sao?", "Máy I có các sản phẩm tập trung sát 10 mm nên đáng tin hơn máy II, vốn có độ lệch chuẩn lớn hơn cả mức cho phép.<br>Máy III rất ổn định nhưng lệch khỏi chuẩn 0,5 mm nên hầu hết sản phẩm không đạt; cần căn chỉnh lại máy. Khi đánh giá phải xét cả số trung bình và độ lệch chuẩn."),
  ]),
]
