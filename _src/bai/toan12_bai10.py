# Toan 12 (KNTT, tap 1) - Bai 10. Phuong sai va do lech chuan
from soan12 import *
KEY = "toan12-bai10"
CAO = bang(("Chiều cao (cm)", "[150;155)", "[155;160)", "[160;165)", "[165;170)", "[170;175)"), ("Số học sinh", 2, 8, 20, 8, 2))
PIN = bang(("Thời gian (giờ)", "[4;6)", "[6;8)", "[8;10)", "[10;12)"), ("Hãng A (số máy)", 4, 12, 16, 8), ("Hãng B (số máy)", 2, 18, 18, 2))
NH = bang(("Giá trị", "[0;10)", "[10;20)", "[20;30)", "[30;40)", "[40;50)"), ("Tần số", 4, 8, 16, 8, 4))
LAI = bang(("Lãi suất (%/năm)", "[0;5)", "[5;10)", "[10;15)", "[15;20)", "[20;25)"), ("Cổ phiếu X (số tháng)", 6, 6, 6, 6, 6), ("Cổ phiếu Y (số tháng)", 0, 4, 22, 4, 0))
CAN = bang(("Cân nặng (kg)", "[40;45)", "[45;50)", "[50;55)", "[55;60)", "[60;65)"), ("Số học sinh", 4, 8, 16, 8, 4))
CHO = bang(("Thời gian chờ (phút)", "[0;10)", "[10;20)", "[20;30)", "[30;40)"), ("Bến 1 (số khách)", 10, 20, 10, 0), ("Bến 2 (số khách)", 8, 12, 12, 8))
DIEN = bang(("Điện năng (kWh)", "[50;100)", "[100;150)", "[150;200)", "[200;250)", "[250;300)"), ("Số hộ", 6, 12, 18, 10, 4))
PHIEU = [
 chon("ct", "Hoạt động 1. Công thức cần nhớ", r"Mẫu số liệu ghép nhóm có $k$ nhóm, nhóm thứ $i$ có tần số $m_i$ và giá trị đại diện $x_i$, cỡ mẫu $n$.",
  r"""a) Giá trị đại diện của nhóm $[a_i;a_{i+1})$ là [[trung bình cộng hai đầu mút|đầu mút trái|độ dài nhóm]]
b) Số trung bình $\overline x$ bằng tổng các tích [[mᵢ·xᵢ chia cho n|mᵢ chia cho n|xᵢ chia cho k]]
c) Phương sai $s^2$ là trung bình của [[bình phương độ lệch (xᵢ − x̄)²|độ lệch xᵢ − x̄|bình phương xᵢ²]] có tính tần số.
d) Độ lệch chuẩn $s$ là [[căn bậc hai của phương sai|bình phương của phương sai|một nửa phương sai]]
e) Độ lệch chuẩn càng lớn thì số liệu càng [[phân tán quanh số trung bình|tập trung quanh số trung bình]]""",
  r"Ghi nhớ: $s^2=\dfrac1n\left[m_1(x_1-\overline x)^2+\cdots+m_k(x_k-\overline x)^2\right]=\dfrac1n\left(m_1x_1^2+\cdots+m_kx_k^2\right)-\overline x^2$. Độ lệch chuẩn có <b>cùng đơn vị</b> với số liệu.", P1),
 chon("tinh", "Hoạt động 2. Tính từng bước", "Chiều cao của 40 học sinh được cho trong bảng sau." + CAO,
  r"""a) Các giá trị đại diện lần lượt là [[152,5; 157,5; 162,5; 167,5; 172,5|150; 155; 160; 165; 170|155; 160; 165; 170; 175]]
b) Số trung bình $\overline x=$ [[162,5|160|165]] (cm)
c) Bình phương độ lệch của nhóm đầu là $(152{,}5-162{,}5)^2=$ [[100|10|25]], của nhóm thứ hai là [[25|5|100]]
d) Tổng $2\cdot100+8\cdot25+20\cdot0+8\cdot25+2\cdot100=800$ nên phương sai $s^2=\dfrac{800}{40}=$ [[20|800|10]]
e) Độ lệch chuẩn $s\approx$ [[4,47|20|2,24]] (cm)""",
  r"Mẹo: bảng đối xứng quanh nhóm giữa thì số trung bình bằng giá trị đại diện của nhóm giữa."),
 chon("ss", "Hoạt động 3. So sánh hai mẫu số liệu", "Thời gian dùng liên tục của pin hai hãng điện thoại được thống kê như sau." + PIN,
  r"""a) Hãng A có $\overline x_A=8{,}4$ và $s_A=$ [[1,8|3,24|8,4]] vì $s_A^2=3{,}24$
b) Hãng B có $\overline x_B=$ [[8|8,4|9]] và $s_B^2=1{,}8$ nên $s_B\approx$ [[1,34|1,8|3,24]]
c) Xét theo độ lệch chuẩn, thời gian dùng pin của hãng [[B|A]] đồng đều hơn.
d) Xét theo số trung bình, pin của hãng [[A|B]] dùng được lâu hơn.""",
  r"Lưu ý: số trung bình cho biết <b>mức</b>, độ lệch chuẩn cho biết <b>độ ổn định</b>. Chỉ so sánh độ lệch chuẩn khi hai mẫu cùng đơn vị và số trung bình xấp xỉ nhau."),
 viet("b1", "Bài 1. Tính phương sai và độ lệch chuẩn", "Cho mẫu số liệu ghép nhóm sau." + NH + "Tính số trung bình, phương sai và độ lệch chuẩn (làm tròn đến hàng phần trăm).",
  r"Giá trị đại diện: $5$; $15$; $25$; $35$; $45$.<br>$\overline x=\dfrac{4\cdot5+8\cdot15+16\cdot25+8\cdot35+4\cdot45}{40}=25$.<br>$s^2=\dfrac{4\cdot400+8\cdot100+16\cdot0+8\cdot100+4\cdot400}{40}=120$.<br>$s=\sqrt{120}\approx10{,}95$.", P2),
 viet("b2", "Bài 2. Tìm chỗ sai", r"Bạn Khoa viết: “Mẫu số liệu có phương sai $s^2=9$ (cm²) và số trung bình $160$ cm thì độ lệch chuẩn là $81$ cm.” Bạn sai ở đâu? Em sửa lại.",
  r"Bạn Khoa đã bình phương thay vì lấy căn bậc hai. Độ lệch chuẩn $s=\sqrt{9}=3$ (cm). Độ lệch chuẩn cùng đơn vị với số liệu, còn phương sai có đơn vị là cm²."),
 viet("vd", "Bài 3. Chọn cổ phiếu ít rủi ro", "Thống kê lãi suất theo tháng (quy về năm) của hai cổ phiếu trong 30 tháng như sau." + LAI + "Độ lệch chuẩn của lãi suất thường được dùng để đo độ rủi ro. Theo đó cổ phiếu nào ít rủi ro hơn?",
  r"Cả hai mẫu đối xứng quanh nhóm $[10;15)$ nên $\overline x_X=\overline x_Y=12{,}5$ (%).<br>$s_X^2=\dfrac{6\cdot100+6\cdot25+0+6\cdot25+6\cdot100}{30}=50\Rightarrow s_X\approx7{,}07$.<br>$s_Y^2=\dfrac{4\cdot25+0+4\cdot25}{30}=\dfrac{20}{3}\Rightarrow s_Y\approx2{,}58$.<br>Lãi suất trung bình bằng nhau, $s_Y < s_X$ nên cổ phiếu <b>Y</b> ít rủi ro hơn.", P3),
]
BAI_TAP = [
 bo("toan12-bai10-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Giá trị đại diện của nhóm $[12;18)$ là", ["$15$", "$12$", "$18$", "$6$"], r"$\dfrac{12+18}{2}=15$.", "R(30,2)"),
   C(r"Một mẫu số liệu ghép nhóm có phương sai bằng $16$. Độ lệch chuẩn bằng", ["$4$", "$256$", "$8$", "$16$"], r"$\sqrt{16}=4$.", "sqrt(16)"),
   C(r"Một mẫu số liệu ghép nhóm có độ lệch chuẩn $2{,}5$. Phương sai bằng", ["$6{,}25$", "$5$", "$1{,}58$", "$2{,}5$"], r"$2{,}5^2=6{,}25$.", "R(25,10)**2"),
   C(r"Số trung bình của mẫu số liệu sau là" + CAO, ["$162{,}5$ cm", "$160$ cm", "$165$ cm", "$161{,}5$ cm"], "Bảng đối xứng quanh nhóm giữa.", "tb([150,155,160,165,170,175],[2,8,20,8,2])==R(325,2)"),
   C(r"Phương sai của mẫu số liệu sau bằng" + CAO, ["$20$", "$25$", "$4{,}47$", "$10$"], r"$\dfrac{2\cdot100+8\cdot25+8\cdot25+2\cdot100}{40}=20$.", "ps([150,155,160,165,170,175],[2,8,20,8,2])"),
   C(r"Độ lệch chuẩn của mẫu số liệu sau (làm tròn đến hàng phần trăm) là" + CAN, ["$5{,}48$ kg", "$30$ kg", "$7{,}50$ kg", "$5{,}00$ kg"], r"$\overline x=52{,}5$, $s^2=\dfrac{4\cdot100+8\cdot25+8\cdot25+4\cdot100}{40}=30$, $s\approx5{,}48$.", "ps([40,45,50,55,60,65],[4,8,16,8,4])==30"),
   C(r"Phương sai và độ lệch chuẩn dùng để đo", ["mức độ phân tán của mẫu số liệu quanh số trung bình", "giá trị trung tâm của mẫu số liệu", "giá trị xuất hiện nhiều nhất", "cỡ của mẫu số liệu"], "Ý nghĩa của phương sai, độ lệch chuẩn."),
   C(r"Nếu số liệu tính bằng giây thì đơn vị của độ lệch chuẩn là", ["giây", "giây²", "không có đơn vị", "phút"], "Độ lệch chuẩn cùng đơn vị với số liệu."),
   C(r"Hai lớp có điểm trung bình bằng nhau; độ lệch chuẩn của điểm lớp 12A là $1{,}2$, của lớp 12B là $1{,}9$. Khẳng định nào đúng?", ["Điểm của lớp 12A đồng đều hơn", "Điểm của lớp 12B đồng đều hơn", "Lớp 12A học giỏi hơn", "Hai lớp có điểm phân tán như nhau"], r"$1{,}2 < 1{,}9$."),
   C(r"Cho mẫu số liệu có $n=10$, $\overline x=6$ và $m_1x_1^2+\cdots+m_kx_k^2=400$. Phương sai bằng", ["$4$", "$34$", "$40$", "$2$"], r"$s^2=\dfrac{400}{10}-6^2=4$.", "40-36"),
   C(r"Phương sai của một mẫu số liệu ghép nhóm bằng $0$ khi nào?", ["Chỉ có một nhóm có tần số khác $0$", "Các nhóm có tần số bằng nhau", r"Số trung bình bằng $0$", "Cỡ mẫu là số chẵn"], r"Khi đó mọi số liệu đều có cùng giá trị đại diện, trùng với $\overline x$."),
  ],
  tf=[
   D(r"Cho mẫu số liệu ghép nhóm sau." + NH,
     T(r"Cỡ mẫu $n=40$.", True, r"$4+8+16+8+4$."),
     T(r"Số trung bình là $25$.", True, "Bảng đối xứng quanh nhóm giữa.", "tb([0,10,20,30,40,50],[4,8,16,8,4])==25"),
     T(r"Phương sai là $120$.", True, r"$\dfrac{1600+800+800+1600}{40}$.", "ps([0,10,20,30,40,50],[4,8,16,8,4])==120"),
     T(r"Độ lệch chuẩn lớn hơn $11$.", False, r"$\sqrt{120}\approx10{,}95$.", "sqrt(120)>11")),
   D(r"Thời gian chờ xe buýt (phút) của khách ở hai bến được thống kê như sau." + CHO,
     T(r"Thời gian chờ trung bình ở bến 1 là $15$ phút.", True, r"$\dfrac{10\cdot5+20\cdot15+10\cdot25}{40}=15$.", "tb([0,10,20,30],[10,20,10])==15"),
     T(r"Phương sai ở bến 1 là $50$.", True, r"$\dfrac{10\cdot100+10\cdot100}{40}=50$.", "ps([0,10,20,30],[10,20,10])==50"),
     T(r"Phương sai ở bến 2 là $125$.", False, r"$\overline x=20$, $s^2=\dfrac{8\cdot225+12\cdot25+12\cdot25+8\cdot225}{40}=105$.", "ps([0,10,20,30,40],[8,12,12,8])==125"),
     T("Thời gian chờ ở bến 1 ít phân tán hơn bến 2.", True, r"$50 < 105$.")),
  ],
  sa=[
   S(r"Mẫu số liệu có các nhóm $[0;2)$, $[2;4)$, $[4;6)$ với tần số $5$; $10$; $5$. Tính phương sai.", 2, r"$\overline x=3$; $s^2=\dfrac{5\cdot4+5\cdot4}{20}=2$.", "ps([0,2,4,6],[5,10,5])"),
   S(r"Thời gian dùng pin của 40 máy hãng A: $[4;6)$: $4$ máy; $[6;8)$: $12$; $[8;10)$: $16$; $[10;12)$: $8$. Tính độ lệch chuẩn (giờ).", 1.8, r"$\overline x=8{,}4$; $s^2=\dfrac{4\cdot25+12\cdot49+16\cdot81+8\cdot121}{40}-8{,}4^2=3{,}24$; $s=1{,}8$.", "sqrt(ps([4,6,8,10,12],[4,12,16,8]))", "giờ"),
  ],
  es=[
   L("Điện năng tiêu thụ trong một tháng của 50 hộ gia đình được cho trong bảng sau." + DIEN + "Tính số trung bình, phương sai và độ lệch chuẩn (làm tròn đến hàng phần mười).", r"Giá trị đại diện: $75$; $125$; $175$; $225$; $275$.<br>$\overline x=\dfrac{6\cdot75+12\cdot125+18\cdot175+10\cdot225+4\cdot275}{50}=169$ (kWh).<br>$s^2=\dfrac{6\cdot94^2+12\cdot44^2+18\cdot6^2+10\cdot56^2+4\cdot106^2}{50}=3064$.<br>$s=\sqrt{3064}\approx55{,}4$ (kWh).", "[tb([50,100,150,200,250,300],[6,12,18,10,4])==169, ps([50,100,150,200,250,300],[6,12,18,10,4])==3064]"),
   L("Tuổi của 60 khách tham gia một tour du lịch được cho trong bảng sau." + bang(("Tuổi", "[20;30)", "[30;40)", "[40;50)", "[50;60)", "[60;70)"), ("Số khách", 10, 16, 20, 10, 4)) + "Tính số trung bình và độ lệch chuẩn (làm tròn đến hàng phần trăm).", r"$\overline x=\dfrac{10\cdot25+16\cdot35+20\cdot45+10\cdot55+4\cdot65}{60}=42$.<br>$s^2=\dfrac{10\cdot17^2+16\cdot7^2+20\cdot3^2+10\cdot13^2+4\cdot23^2}{60}=\dfrac{383}{3}\approx127{,}67$; $s\approx11{,}30$.", "[tb([20,30,40,50,60,70],[10,16,20,10,4])==42, ps([20,30,40,50,60,70],[10,16,20,10,4])==R(383,3)]"),
  ]),
 bo("toan12-bai10-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Cổ phiếu X có phân bố lãi suất như bảng sau." + LAI + "Phương sai của lãi suất cổ phiếu X bằng", ["$50$", "$7{,}07$", "$12{,}5$", "$25$"], r"$\dfrac{6(100+25+0+25+100)}{30}=50$.", "ps([0,5,10,15,20,25],[6,6,6,6,6])"),
   C(r"Nếu cộng thêm $3$ vào mọi giá trị của mẫu số liệu (các đầu mút nhóm cùng tăng $3$) thì", ["số trung bình tăng $3$, độ lệch chuẩn không đổi", "số trung bình và độ lệch chuẩn cùng tăng $3$", "số trung bình không đổi, độ lệch chuẩn tăng $3$", "phương sai tăng $9$"], r"Các độ lệch $x_i-\overline x$ không đổi."),
   C(r"Nếu nhân mọi giá trị của mẫu số liệu với $2$ thì phương sai", ["tăng gấp $4$ lần", "tăng gấp $2$ lần", "không đổi", "tăng thêm $4$"], r"Mỗi độ lệch gấp đôi nên bình phương gấp bốn."),
   C(r"Điểm kiểm tra của hai lớp (mỗi lớp 40 học sinh) được cho như sau." + bang(("Điểm", "[0;2)", "[2;4)", "[4;6)", "[6;8)", "[8;10)"), ("Lớp 12A", 2, 4, 10, 16, 8), ("Lớp 12B", 1, 3, 14, 18, 4)) + "Điểm trung bình của lớp 12A là", ["$6{,}2$", "$6{,}05$", "$6{,}5$", "$5{,}8$"], r"$\dfrac{2\cdot1+4\cdot3+10\cdot5+16\cdot7+8\cdot9}{40}=6{,}2$.", "tb([0,2,4,6,8,10],[2,4,10,16,8])"),
   C(r"Vẫn với hai lớp 12A, 12B ở bảng sau." + bang(("Điểm", "[0;2)", "[2;4)", "[4;6)", "[6;8)", "[8;10)"), ("Lớp 12A", 2, 4, 10, 16, 8), ("Lớp 12B", 1, 3, 14, 18, 4)) + "Kết luận nào đúng khi so sánh theo độ lệch chuẩn?", [r"Lớp 12B đồng đều hơn vì $s_B\approx1{,}73 < s_A\approx2{,}14$", r"Lớp 12A đồng đều hơn vì $s_A\approx1{,}73 < s_B\approx2{,}14$", r"Hai lớp đồng đều như nhau", r"Lớp 12B đồng đều hơn vì điểm trung bình thấp hơn"], r"$s_A^2=4{,}56$; $s_B^2\approx3{,}00$.", "abs(sqrt(ps([0,2,4,6,8,10],[1,3,14,18,4]))-1.73)<0.005 and abs(sqrt(ps([0,2,4,6,8,10],[2,4,10,16,8]))-2.14)<0.005"),
   C(r"Mẫu số liệu có $\overline x=50$ và $s=4$. Khoảng $(\overline x-2s;\overline x+2s)$ là", ["$(42;58)$", "$(46;54)$", "$(48;52)$", "$(34;66)$"], r"$50\pm8$.", "(50-8,50+8)"),
   C(r"Mẫu có hai nhóm $[0;4)$ và $[4;8)$ với tần số bằng nhau. Độ lệch chuẩn bằng", ["$2$", "$4$", r"$\sqrt2$", "$1$"], r"$\overline x=4$; giá trị đại diện $2$ và $6$, $s^2=4$.", "sqrt(ps([0,4,8],[1,1]))"),
  ],
  tf=[
   D(r"Chiều cao của 40 cây giống được thống kê như sau." + bang(("Chiều cao (cm)", "[10;14)", "[14;18)", "[18;22)", "[22;26)"), ("Số cây", 5, 15, 15, 5)),
     T(r"Số trung bình là $18$ cm.", True, r"$\dfrac{5\cdot12+15\cdot16+15\cdot20+5\cdot24}{40}=18$.", "tb([10,14,18,22,26],[5,15,15,5])==18"),
     T(r"Phương sai là $12$.", True, r"$\dfrac{5\cdot36+15\cdot4+15\cdot4+5\cdot36}{40}=12$.", "ps([10,14,18,22,26],[5,15,15,5])==12"),
     T(r"Độ lệch chuẩn là $6$ cm.", False, r"$\sqrt{12}\approx3{,}46$ (cm)."),
     T(r"Khoảng biến thiên là $16$ cm.", True, r"$26-10$.")),
   D(r"Lãi suất của hai cổ phiếu được thống kê như sau." + LAI,
     T(r"Hai cổ phiếu có lãi suất trung bình bằng nhau.", True, r"Cùng bằng $12{,}5$.", "tb([0,5,10,15,20,25],[6,6,6,6,6])==tb([0,5,10,15,20,25],[0,4,22,4,0])"),
     T(r"Độ lệch chuẩn của X gấp hơn $2$ lần của Y.", True, r"$7{,}07:2{,}58\approx2{,}7$.", "sqrt(ps([0,5,10,15,20,25],[6,6,6,6,6])/ps([0,5,10,15,20,25],[0,4,22,4,0]))>2"),
     T("Xét theo độ lệch chuẩn, cổ phiếu X rủi ro hơn.", True, r"$s_X > s_Y$."),
     T(r"Khoảng biến thiên của Y là $25$.", False, r"Các nhóm $[0;5)$ và $[20;25)$ của Y có tần số $0$: $R_Y=20-5=15$.")),
  ],
  sa=[
   S(r"Mẫu số liệu có các nhóm $[10;20)$, $[20;30)$, $[30;40)$, $[40;50)$ với tần số $3$; $5$; $5$; $3$. Tính phương sai.", 100, r"$\overline x=30$; $s^2=\dfrac{3\cdot225+5\cdot25+5\cdot25+3\cdot225}{16}=100$.", "ps([10,20,30,40,50],[3,5,5,3])"),
   S(r"Một mẫu số liệu (đơn vị: mét) có độ lệch chuẩn $0{,}05$ m. Đổi sang centimét, độ lệch chuẩn là bao nhiêu?", 5, r"$0{,}05\cdot100=5$ (cm).", "5", "cm"),
  ],
  es=[
   L("Hai vận động viên bắn cung, mỗi người bắn 30 phát, khoảng cách từ mũi tên đến tâm bia được thống kê như sau." + bang(("Khoảng cách (cm)", "[0;4)", "[4;8)", "[8;12)", "[12;16)"), ("Vận động viên M", 6, 9, 9, 6), ("Vận động viên N", 2, 13, 13, 2)) + "So sánh độ ổn định của hai vận động viên bằng độ lệch chuẩn.", r"Cả hai có $\overline x=8$ (cm).<br>$s_M^2=\dfrac{6\cdot36+9\cdot4+9\cdot4+6\cdot36}{30}=16{,}8$, $s_M\approx4{,}10$.<br>$s_N^2=\dfrac{2\cdot36+13\cdot4+13\cdot4+2\cdot36}{30}\approx8{,}27$, $s_N\approx2{,}88$.<br>$s_N < s_M$ nên vận động viên N bắn ổn định hơn.", "[ps([0,4,8,12,16],[6,9,9,6])==R(84,5), abs(ps([0,4,8,12,16],[2,13,13,2])-8.27)<0.005]"),
  ]),
 bo("toan12-bai10-vd", "Bài tập vận dụng", "Nâng cao", 30,
  mc=[
   C(r"Mẫu số liệu có ba nhóm $[0;2)$, $[2;4)$, $[4;6)$ với tần số $a$; $10$; $a$. Biết phương sai bằng $3$. Giá trị $a$ là", ["$15$", "$10$", "$5$", "$20$"], r"$\overline x=3$; $\dfrac{8a}{2a+10}=3\Leftrightarrow a=15$.", "ps([0,2,4,6],[15,10,15])==3"),
   C(r"Gộp hai nhóm học sinh cùng cỡ mẫu, cùng số trung bình, có phương sai lần lượt $4$ và $10$. Phương sai của mẫu gộp là", ["$7$", "$14$", "$6$", "$3{,}5$"], r"Cùng số trung bình nên phương sai gộp là trung bình cộng: $\dfrac{4+10}{2}=7$.", "R(14,2)"),
  ],
  tf=[
   D("Hai máy đóng gói bột giặt loại 400 g, kiểm tra 40 gói của mỗi máy, được kết quả sau." + bang(("Khối lượng (g)", "[390;394)", "[394;398)", "[398;402)", "[402;406)", "[406;410)"), ("Máy 1", 4, 8, 16, 8, 4), ("Máy 2", 1, 9, 20, 9, 1)),
     T(r"Khối lượng trung bình của hai máy đều là $400$ g.", True, "Hai bảng đối xứng quanh nhóm giữa."),
     T(r"Phương sai của máy 1 là $19{,}2$.", True, r"$\dfrac{4\cdot64+8\cdot16+8\cdot16+4\cdot64}{40}=19{,}2$.", "ps([390,394,398,402,406,410],[4,8,16,8,4])==R(192,10)"),
     T(r"Độ lệch chuẩn của máy 2 lớn hơn $4$ g.", False, r"$s^2=\dfrac{2\cdot64+18\cdot16}{40}=10{,}4$; $s\approx3{,}22$.", "sqrt(ps([390,394,398,402,406,410],[1,9,20,9,1]))>4"),
     T("Máy 2 đóng gói ổn định hơn máy 1.", True, r"$10{,}4 < 19{,}2$.")),
  ],
  sa=[
   S(r"Mẫu số liệu gồm $20$ giá trị có số trung bình $8$ và phương sai $5$. Tính tổng bình phương $m_1x_1^2+\cdots+m_kx_k^2$.", 1380, r"$20\cdot(5+8^2)=1380$.", "20*(5+64)"),
  ],
  es=[
   L(r"Tốc độ của 40 xe máy qua một đoạn đường (km/h) được thống kê như sau." + bang(("Tốc độ", "[20;30)", "[30;40)", "[40;50)", "[50;60)"), ("Số xe", 4, 16, 16, 4)) + r"a) Tính số trung bình và độ lệch chuẩn.<br>b) Người ta xem xe có tốc độ lớn hơn $\overline x+2s$ là “quá nhanh so với dòng xe”. Xe chạy $58$ km/h có thuộc trường hợp đó không?", r"a) $\overline x=40$; $s^2=\dfrac{4\cdot225+16\cdot25+16\cdot25+4\cdot225}{40}=65$; $s\approx8{,}06$.<br>b) $\overline x+2s\approx56{,}1 < 58$ nên xe này thuộc trường hợp quá nhanh so với dòng xe.", "[tb([20,30,40,50,60],[4,16,16,4])==40, ps([20,30,40,50,60],[4,16,16,4])==65]"),
  ]),
]
