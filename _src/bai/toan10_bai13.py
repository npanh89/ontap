# Toan 10 (KNTT, tap 1) - Bai 13. Cac so dac trung do xu the trung tam: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai13"
PHIEU = [
 chon("tb", "Hoạt động 1. Số trung bình", "Điểm kiểm tra của một nhóm 5 bạn: 6; 7; 7; 8; 9.", r"<p>a) Số trung bình $\bar x=\dfrac{6+7+7+8+9}5=$ [[7,4|7|7,5]].</p><p>b) Nếu thêm một bạn 1 điểm thì số trung bình mới là $\dfrac{38}6\approx$ [[6,3|7,4|7]]. Số trung bình [[bị ảnh hưởng|không bị ảnh hưởng]] nhiều bởi giá trị bất thường.</p>",
      r"Ghi nhớ: $\bar x=\dfrac{x_1+x_2+\ldots+x_n}n$. Với bảng tần số: $\bar x=\dfrac{m_1x_1+\ldots+m_kx_k}n$, $n=m_1+\ldots+m_k$.", "I. Hình thành kiến thức"),
 chon("tv", "Hoạt động 2. Trung vị", "Trung vị chia mẫu đã sắp xếp không giảm thành hai nửa.", "<p>a) Mẫu 3; 5; 6; 9; 40 có trung vị [[6|12,6|5]].</p><p>b) Mẫu 2; 4; 7; 9 có trung vị [[5,5|4|7]].</p><p>c) Mẫu 8; 1; 5 (chưa sắp xếp): sắp xếp thành [[1; 5; 8|1; 8; 5|8; 1; 5]], trung vị là [[5|1|8]].</p>",
      "Ghi nhớ: sắp xếp mẫu theo thứ tự không giảm. Nếu $n$ lẻ, trung vị là giá trị chính giữa. Nếu $n$ chẵn, trung vị là trung bình cộng của hai giá trị chính giữa."),
 chon("tpv", "Hoạt động 3. Tứ phân vị", "Cho mẫu đã sắp xếp: 2; 3; 5; 6; 8; 10; 11; 13; 15.", "<p>a) $n=9$, trung vị $Q_2=$ [[8|7|10]].</p><p>b) Nửa bên trái (không kể $Q_2$): 2; 3; 5; 6 có trung vị $Q_1=$ [[4|3|5]].</p><p>c) Nửa bên phải: 10; 11; 13; 15 có trung vị $Q_3=$ [[12|11|13]].</p>",
      "Ghi nhớ: $Q_2$ là trung vị của mẫu. $Q_1$ là trung vị của nửa số liệu bên trái $Q_2$, $Q_3$ là trung vị của nửa bên phải $Q_2$ (không bao gồm $Q_2$ nếu $n$ lẻ). Ba giá trị này chia mẫu thành bốn phần có số lượng bằng nhau."),
 chon("mot", "Hoạt động 4. Mốt", "Cỡ giày bán được trong một ngày:", bang(["Cỡ giày", "37", "38", "39", "40", "41"], ["Số đôi", "4", "9", "15", "8", "4"]) + "<p>a) Mốt của mẫu là [[39|15|41]] vì có tần số [[lớn nhất|nhỏ nhất]].</p><p>b) Cửa hàng nên nhập nhiều nhất cỡ [[39|37|41]].</p>", "Một mẫu có thể có nhiều mốt. Mốt dùng được cho cả dữ liệu không phải là số."),
 viet("l1", "Bài 1. Tính các số đặc trưng", "Thời gian (phút) đi từ nhà đến trường của 10 bạn: 15; 10; 20; 12; 15; 30; 8; 15; 25; 10. Tính số trung bình, trung vị, tứ phân vị và mốt.", r"Sắp xếp: 8; 10; 10; 12; 15; 15; 15; 20; 25; 30.<br>$\bar x=\dfrac{160}{10}=16$.<br>$Q_2=\dfrac{15+15}2=15$; $Q_1=10$ (nửa trái 8; 10; 10; 12; 15); $Q_3=20$ (nửa phải 15; 15; 20; 25; 30).<br>Mốt là 15.", "II. Luyện tập"),
 viet("l2", "Bài 2. Bảng tần số", "Số bàn thắng trong các trận của một đội bóng:" + bang(["Số bàn", "0", "1", "2", "3", "4"], ["Số trận", "4", "6", "5", "3", "2"]) + "Tính số bàn thắng trung bình mỗi trận, trung vị và mốt.", r"$n=20$; $\bar x=\dfrac{0\cdot4+1\cdot6+2\cdot5+3\cdot3+4\cdot2}{20}=\dfrac{33}{20}=1{,}65$.<br>Giá trị thứ 10 là 1, thứ 11 là 2 nên trung vị là $1{,}5$. Mốt là 1."),
 viet("vd", "Bài 3. Chọn số đại diện", "Lương tháng (triệu đồng) của 7 nhân viên một công ty nhỏ: 8; 8; 9; 9; 10; 10; 51.<br>a) Tính số trung bình và trung vị.<br>b) Nên dùng số nào để đại diện cho mức lương của nhân viên? Vì sao?", r"a) $\bar x=\dfrac{105}7=15$; trung vị là 9.<br>b) Nên dùng trung vị 9 triệu đồng, vì giá trị 51 quá lớn so với các giá trị còn lại đã kéo số trung bình lên cao; 6 trong 7 người có lương thấp hơn 15 triệu đồng.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai13-cb", "Bài tập cơ bản", "Cơ bản", 35, mc=[
   C("Số trung bình của mẫu 4; 6; 8; 10 là", "$7$", "$6$", "$8$", "$28$", r"$\dfrac{28}4$."),
   C("Trung vị của mẫu 3; 7; 1; 9; 5 là", "$5$", "$1$", "$7$", "$9$", "Sắp xếp: 1; 3; 5; 7; 9."),
   C("Trung vị của mẫu 2; 4; 6; 12 là", "$5$", "$6$", "$4$", "$7$", r"$\dfrac{4+6}2$."),
   C("Mốt của mẫu 5; 6; 6; 7; 8; 6; 5 là", "$6$", "$5$", "$3$", "$8$", "6 xuất hiện 3 lần."),
   C("Mẫu 1; 2; 4; 7; 8; 10; 13 có $Q_1$ là", "$2$", "$3$", "$4$", "$1$", "$Q_2=7$; nửa trái 1; 2; 4."),
   C("Mẫu 1; 2; 4; 7; 8; 10; 13 có $Q_3$ là", "$10$", "$9$", "$8$", "$13$", "Nửa phải 8; 10; 13."),
   C("Khi mẫu có giá trị bất thường, số nào đại diện cho mẫu tốt hơn số trung bình?", "trung vị", "tần số", "cỡ mẫu", "giá trị lớn nhất", "Trung vị ít bị ảnh hưởng bởi giá trị bất thường."),
   C("Cỡ mẫu của mẫu số liệu cho bởi bảng sau là" + bang(["Điểm", "6", "7", "8", "9"], ["Số bạn", "5", "8", "4", "3"]), "$20$", "$4$", "$30$", "$8$", "$5+8+4+3$."),
   C("Mốt của mẫu số liệu là" + bang(["Điểm", "6", "7", "8", "9"], ["Số bạn", "5", "8", "4", "3"]), "$7$", "$8$", "$9$", "$6$", "Tần số lớn nhất là 8, ứng với điểm 7."),
   C("Để tìm trung vị, trước hết cần", "sắp xếp số liệu theo thứ tự không giảm", "tính số trung bình", "tìm mốt", "bỏ giá trị lớn nhất và nhỏ nhất", "Nếu chưa sắp xếp thì giá trị ở giữa không có ý nghĩa."),
   C("Mẫu 2; 2; 3; 5; 5; 8 có", "hai mốt là 2 và 5", "một mốt là 2", "một mốt là 5", "không có mốt", "2 và 5 đều xuất hiện 2 lần."),
   C("Khoảng bao nhiêu phần trăm số liệu của mẫu nhỏ hơn hoặc bằng $Q_1$?", "25%", "50%", "75%", "10%", "Các tứ phân vị chia mẫu thành bốn phần bằng nhau."),
  ], tf=[
   D("Cho mẫu: 7; 3; 5; 9; 11; 7.", ("Số trung bình là 7.", True, r"$\dfrac{42}6$."), ("Trung vị là 7.", True, "3; 5; 7; 7; 9; 11."), ("$Q_1=3$.", False, "Nửa trái 3; 5; 7 nên $Q_1=5$."), ("Mốt là 7.", True, "7 xuất hiện 2 lần.")),
   D("Nhiệt độ (°C) lúc 12 giờ trong 7 ngày: 30; 32; 31; 33; 35; 32; 24.", ("Trung vị là 32.", True, "24; 30; 31; 32; 32; 33; 35."), ("Số trung bình là 31.", True, r"$\dfrac{217}7=31$."), ("Bỏ ngày 24°C thì số trung bình giảm.", False, r"$\dfrac{193}6\approx32{,}2$, tăng lên."), ("Mốt là 32.", True, "32 xuất hiện 2 lần.")),
  ], sa=[
   S("Tính số trung bình của mẫu 12; 15; 11; 14; 13; 19.", 14, r"$\dfrac{84}6$."),
   S("Tìm $Q_3$ của mẫu 4; 6; 7; 9; 10; 12; 15; 17.", 13.5, "Nửa phải 10; 12; 15; 17: $\\dfrac{12+15}2$."),
   S("Số trung bình của 5 số là 8. Bốn số đầu là 6; 7; 9; 10. Tìm số còn lại.", 8, "$40-32$."),
  ]),
 bo("toan10-bai13-lt", "Bài tập luyện thêm", "Vừa", 40, mc=[
   C("Điểm trung bình của mẫu là" + bang(["Điểm", "5", "6", "7", "8", "9"], ["Số bạn", "2", "4", "6", "5", "3"]), "$7{,}15$", "$7$", "$7{,}25$", "$6{,}95$", r"$\dfrac{10+24+42+40+27}{20}=\dfrac{143}{20}$."),
   C("Trung vị của mẫu là" + bang(["Điểm", "5", "6", "7", "8", "9"], ["Số bạn", "2", "4", "6", "5", "3"]), "$7$", "$7{,}5$", "$6{,}5$", "$8$", "Giá trị thứ 10 và 11 đều là 7."),
   C("Nếu cộng thêm 2 vào mỗi giá trị của mẫu thì số trung bình", "tăng thêm 2", "không đổi", "tăng gấp 2", "tăng thêm $2n$", "Tổng tăng $2n$ nên trung bình tăng 2."),
   C("Nếu nhân mỗi giá trị của mẫu với 3 thì trung vị", "gấp 3 lần", "không đổi", "tăng thêm 3", "gấp 9 lần", "Thứ tự không đổi, mỗi giá trị gấp 3."),
   C("Mẫu 1; 3; 4; $x$; 9; 12 (đã sắp xếp không giảm) có trung vị 5. Giá trị $x$ là", "$6$", "$5$", "$7$", "$4$", r"$\dfrac{4+x}2=5$."),
   C("Lớp A có 30 bạn, điểm trung bình 7; lớp B có 20 bạn, điểm trung bình 8. Điểm trung bình của cả hai lớp là", "$7{,}4$", "$7{,}5$", "$7{,}6$", "$7{,}2$", r"$\dfrac{210+160}{50}$."),
   C("Tứ phân vị của mẫu 5; 7; 8; 10; 11; 13; 14; 16; 18; 20 là", "$Q_1=8$; $Q_2=12$; $Q_3=16$", "$Q_1=7$; $Q_2=11$; $Q_3=16$", "$Q_1=8$; $Q_2=11$; $Q_3=16$", "$Q_1=7{,}5$; $Q_2=12$; $Q_3=17$", "$Q_2=\\dfrac{11+13}2$; nửa trái 5; 7; 8; 10; 11; nửa phải 13; 14; 16; 18; 20."),
   C("Một cửa hàng muốn biết màu áo bán chạy nhất thì nên dùng", "mốt", "số trung bình", "trung vị", "tứ phân vị", "Màu áo là dữ liệu không phải số, chỉ dùng được mốt."),
   C("Mẫu có 9 giá trị, nếu thay giá trị lớn nhất bằng giá trị lớn gấp đôi nó (số dương) thì", "trung vị không đổi, số trung bình tăng", "trung vị tăng, số trung bình tăng", "trung vị và số trung bình không đổi", "trung vị tăng, số trung bình không đổi", "Giá trị chính giữa không thay đổi."),
   C("Bảng điểm có hệ số: Kiểm tra thường xuyên (hệ số 1) 8; giữa kì (hệ số 2) 7; cuối kì (hệ số 3) 9. Điểm trung bình (làm tròn đến hàng phần mười) là", "$8{,}2$", "$8{,}0$", "$8{,}3$", "$7{,}9$", r"$\dfrac{8+14+27}6=\dfrac{49}6\approx8{,}17$."),
  ], tf=[
   D("Số giờ tự học mỗi tuần của 11 bạn: 5; 6; 6; 7; 8; 9; 10; 10; 12; 14; 23.", ("Số trung bình là 10.", True, r"$\dfrac{110}{11}$."), ("Trung vị là 9.", True, "Giá trị thứ 6."), ("$Q_1=6$ và $Q_3=12$.", True, "Nửa trái 5; 6; 6; 7; 8; nửa phải 10; 10; 12; 14; 23."), ("Mẫu chỉ có một mốt.", False, "6 và 10 đều xuất hiện 2 lần.")),
   D("Mẫu A: 4; 5; 6; 7; 8. Mẫu B: 4; 5; 6; 7; 18.", ("Hai mẫu có cùng trung vị.", True, "Đều là 6."), ("Số trung bình của B lớn hơn của A là 2.", True, "$8-6$."), ("Với mẫu B, trung vị đại diện tốt hơn số trung bình.", True, "18 là giá trị khác biệt lớn."), ("$Q_1$ của hai mẫu khác nhau.", False, "Đều bằng $4{,}5$.")),
  ], sa=[
   S("Mẫu gồm 10 số có trung bình 12. Bỏ đi một số, trung bình của 9 số còn lại là 11. Số bị bỏ là bao nhiêu?", 21, "$120-99$."),
   S("Tìm $x$ để số trung bình của mẫu cho bởi bảng bằng 7." + bang(["Giá trị", "5", "7", "10"], ["Tần số", "6", "9", "x"]), 4, r"$\dfrac{30+63+10x}{15+x}=7\Leftrightarrow3x=12$."),
   S("Cho mẫu 3; 8; 5; 12; 9; 7; 10. Tính $Q_1+Q_2+Q_3$.", 23, "3; 5; 7; 8; 9; 10; 12: $Q_1=5$; $Q_2=8$; $Q_3=10$."),
   S("Một vận động viên bắn 20 phát: 6 phát 10 điểm, 8 phát 9 điểm, 4 phát 8 điểm, 2 phát 7 điểm. Điểm trung bình mỗi phát là bao nhiêu?", 8.9, r"$\dfrac{60+72+32+14}{20}=\dfrac{178}{20}$."),
  ], es=[
   E("Số sách đọc trong một năm của 15 bạn: 3; 5; 2; 8; 5; 6; 4; 5; 7; 10; 3; 6; 5; 12; 9.<br>a) Lập bảng tần số.<br>b) Tính số trung bình, trung vị, tứ phân vị, mốt.", "a)" + bang(["Số sách", "2", "3", "4", "5", "6", "7", "8", "9", "10", "12"], ["Tần số", "1", "2", "1", "4", "2", "1", "1", "1", "1", "1"]) + r"b) $\bar x=\dfrac{90}{15}=6$. Sắp xếp: 2; 3; 3; 4; 5; 5; 5; 5; 6; 6; 7; 8; 9; 10; 12. $Q_2=5$; $Q_1=4$; $Q_3=8$; mốt là 5."),
   E("Hai tổ cùng làm một bài kiểm tra. Tổ 1: 5; 6; 7; 7; 8; 9. Tổ 2: 2; 7; 7; 8; 9; 9; 7. So sánh kết quả hai tổ theo số trung bình và theo trung vị.", r"Tổ 1: $\bar x=\dfrac{42}6=7$, trung vị 7.<br>Tổ 2: $\bar x=\dfrac{49}7=7$; sắp xếp 2; 7; 7; 7; 8; 9; 9, trung vị 7.<br>Hai tổ bằng nhau theo cả hai cách so sánh, dù tổ 2 có một bạn điểm rất thấp (2 điểm) và nhiều bạn điểm cao hơn."),
  ]),
 bo("toan10-bai13-vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
   C("Mẫu gồm 5 số nguyên dương có trung bình 6, trung vị 7, mốt duy nhất là 8. Số nhỏ nhất có thể có trong mẫu là", "$1$", "$2$", "$3$", "$4$", "Mẫu có dạng $a\\le b\\le7\\le8\\le8$ với $a+b=30-23=7$. Mốt duy nhất là 8 nên $a\\ne b$, $b\\ne7$: $(1;6)$, $(2;5)$, $(3;4)$. Nhỏ nhất là 1."),
   C("Điểm trung bình 4 bài của An là 7,5. Để điểm trung bình 5 bài ít nhất là 8, bài thứ năm phải đạt ít nhất", "$10$", "$9$", "$9{,}5$", "$8{,}5$", "$40-30=10$."),
   C("Mẫu có $n$ số, số trung bình $\\bar x$. Tổng các hiệu $x_i-\\bar x$ bằng", "$0$", r"$\bar x$", "$n$", r"$n\bar x$", r"$\sum x_i-n\bar x=0$."),
   C("Mức lương của 50 công nhân có số trung bình 12 triệu đồng, trung vị 9 triệu đồng. Nhận xét nào đúng?", "Có một số người lương cao hơn hẳn những người còn lại", "Một nửa số công nhân có lương từ 12 triệu đồng trở lên", "Tất cả công nhân có lương từ 9 triệu đồng trở lên", "Mức lương phổ biến nhất là 12 triệu đồng", "Số trung bình lớn hơn nhiều so với trung vị do các giá trị lớn kéo lên."),
   C("Mẫu 1; 2; 3; ...; 99 có $Q_1$ là", "$25$", "$24{,}5$", "$25{,}5$", "$26$", "$Q_2=50$; nửa trái 1 đến 49 có trung vị 25."),
   C("Năng suất lúa (tạ/ha) trên ba thửa: 2 ha đạt 60; 3 ha đạt 55; 5 ha đạt 63. Năng suất trung bình là", "$60$", "$59{,}3$", "$61$", "$58$", r"$\dfrac{120+165+315}{10}=60$."),
  ], tf=[
   D("Mẫu 12 số có số trung bình 20, trung vị 18. Người ta phát hiện số lớn nhất bị ghi nhầm là 50, giá trị đúng là 38 (vẫn là số lớn nhất).", ("Tổng đúng của mẫu là 228.", True, "$240-12$."), ("Số trung bình đúng là 19.", True, r"$\dfrac{228}{12}$."), ("Trung vị đúng là 17.", False, "Trung vị không đổi, vẫn là 18."), ("$Q_3$ không đổi.", True, "Số lớn nhất không ảnh hưởng đến trung vị của nửa bên phải (6 số).")),
  ], sa=[
   S("Mẫu 7 số nguyên khác nhau có trung vị 10. Tính giá trị nhỏ nhất có thể của tổng 4 số lớn nhất.", 46, "$10+11+12+13$."),
   S("Chiều cao trung bình của 12 cầu thủ là 180 cm. Thay một cầu thủ cao 174 cm bằng một cầu thủ khác thì trung bình là 181 cm. Cầu thủ mới cao bao nhiêu xăng-ti-mét?", 186, "$174+12$.", "cm"),
   S("Lớp có 40 bạn, điểm trung bình 7,2; trung bình của nam là 6,8, của nữ là 7,6. Lớp có bao nhiêu bạn nữ?", 20, "$6{,}8(40-x)+7{,}6x=288\\Leftrightarrow0{,}8x=16$."),
   S("Mẫu 2; 4; $a$; 9; $b$; 15 (không giảm) có trung vị 8 và trung bình 8. Tìm $b$.", 11, "$a=7$; $2+4+7+9+b+15=48\\Rightarrow b=11$."),
  ], es=[
   E("Giá 9 căn hộ (tỉ đồng): 2,1; 2,3; 2,4; 2,5; 2,5; 2,6; 2,8; 3,0; 9,8.<br>a) Tính số trung bình, trung vị.<br>b) Người môi giới nói: “Giá trung bình ở đây hơn 3 tỉ đồng”. Câu nói đúng về con số nhưng có thể gây hiểu nhầm thế nào?", r"a) $\bar x=\dfrac{30}9\approx3{,}33$; trung vị 2,5.<br>b) 8 trong 9 căn có giá không quá 3,0 tỉ đồng; số trung bình bị kéo lên bởi căn 9,8 tỉ đồng. Nên nêu trung vị 2,5 tỉ đồng để phản ánh đúng mức giá phổ biến."),
   E(r"Cho mẫu $x_1,\ldots,x_n$ có số trung bình $\bar x$. Chứng minh mẫu $y_i=ax_i+b$ có số trung bình $a\bar x+b$. Áp dụng: nhiệt độ trung bình là 25°C, đổi sang độ F theo công thức $F=1{,}8C+32$.", r"$\bar y=\dfrac{(ax_1+b)+\ldots+(ax_n+b)}n=\dfrac{a(x_1+\ldots+x_n)+nb}n=a\bar x+b$.<br>Nhiệt độ trung bình: $1{,}8\cdot25+32=77$ °F."),
   E("Một nhóm có 5 bạn, tuổi là các số nguyên dương, trung bình 12, trung vị 12, mốt duy nhất 10. Tìm một mẫu thỏa mãn và cho biết tuổi lớn nhất có thể.", "Mẫu có dạng $10;10;12;c;d$ với $12\\le c\\le d$ (trung vị 12, số 10 xuất hiện đúng 2 lần vì chỉ có hai số đứng trước trung vị). Tổng 60 nên $c+d=28$. Mốt duy nhất là 10 nên $c\\ne12$, $c\\ne d$: $c=13$, $d=15$. Mẫu duy nhất: 10; 10; 12; 13; 15, tuổi lớn nhất là 15."),
  ]),
]
