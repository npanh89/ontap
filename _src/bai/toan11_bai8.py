# Toan 11 (KNTT, tap 1) - Bai 8. Mau so lieu ghep nhom: phieu hoc tap + bai tap
from t11 import *
from tk11 import bang, A, B, D, V
KEY = "toan11-bai8"
DL = r"12; 25; 31; 18; 22; 35; 28; 16; 24; 39; 21; 27; 33; 19; 26; 14; 23; 29; 37; 20"
PHIEU = [
 chon("dn", "Hoạt động 1. Mẫu số liệu ghép nhóm", r"Khảo sát thời gian tự học mỗi ngày của các học sinh một lớp, ta được bảng sau." + A, r"""
  a) Mẫu số liệu được chia thành [[5|4|40]] nhóm, cỡ mẫu là [[40|5|100]].
  b) Nhóm $[20;40)$ có đầu mút trái là [[20|40|30]], đầu mút phải là [[40|20|39]], độ dài là [[20|40|30]].
  c) Nhóm $[20;40)$ gồm những giá trị $x$ thỏa mãn [[20 ≤ x < 40|20 < x ≤ 40|20 ≤ x ≤ 40]]. Một bạn tự học đúng 40 phút thuộc nhóm [[[40; 60)|[20; 40)|cả hai nhóm]].
  d) Tần số của nhóm $[40;60)$ là [[14|8|10]]: có 14 bạn tự học từ 40 phút đến dưới 60 phút.""", phan=I),
 chon("gh", "Hoạt động 2. Ghép nhóm một mẫu số liệu", r"Số phút đi từ nhà đến trường của 20 học sinh: " + DL + ".", r"""
  a) Giá trị nhỏ nhất là [[12|14|10]], lớn nhất là [[39|37|40]].
  b) Chia thành các nhóm có độ dài 10, nhóm đầu là $[10;20)$. Cần [[3|4|5]] nhóm để chứa hết số liệu.
  Tần số nhóm $[10;20)$ => [[5|6|4]]
  Tần số nhóm $[20;30)$ => [[10|9|11]]
  Tần số nhóm $[30;40)$ => [[5|4|6]]
  c) Tổng các tần số bằng [[20|3|30]], đúng bằng cỡ mẫu."""),
 chon("khi", "Hoạt động 3. Khi nào cần ghép nhóm?", r"Ghép nhóm giúp trình bày mẫu số liệu gọn hơn, nhưng làm mất thông tin chi tiết.", r"""
  Chiều cao của 500 học sinh => [[nên ghép nhóm|không cần ghép nhóm]]
  Số anh chị em của 30 học sinh => [[không cần ghép nhóm|nên ghép nhóm]]
  a) Từ bảng ghép nhóm, ta [[không biết|biết]] chính xác từng giá trị trong mỗi nhóm.
  b) Khi ghép nhóm, người ta thường chia thành các nhóm có độ dài [[bằng nhau|khác nhau]], các nhóm [[không giao nhau|có thể chồng lên nhau]]."""),
 viet("b1", "Bài 1. Lập bảng tần số ghép nhóm", r"Điểm kiểm tra (thang 100) của 24 học sinh:<br>45; 62; 78; 55; 81; 67; 73; 90; 58; 64; 71; 85; 49; 76; 69; 53; 88; 74; 60; 66; 79; 95; 57; 70.<br>Lập bảng tần số ghép nhóm với các nhóm $[40;50)$, $[50;60)$, …, $[90;100)$. Nhóm nào có nhiều học sinh nhất?",
      r"$[40;50)$: 2; $[50;60)$: 4; $[60;70)$: 6; $[70;80)$: 7; $[80;90)$: 3; $[90;100)$: 2. Tổng 24.<br>Nhóm $[70;80)$ có nhiều học sinh nhất.", phan=II),
 viet("b2", "Bài 2. Đọc bảng ghép nhóm", r"Cho bảng tốc độ của 100 xe trên một đoạn đường." + V + r"a) Có bao nhiêu xe chạy từ 60 km/h trở lên?<br>b) Đường giới hạn tốc độ dưới 80 km/h. Bao nhiêu phần trăm số xe vi phạm?",
      r"a) $35+25+10=70$ (xe).<br>b) Có 10 xe từ 80 km/h trở lên, chiếm 10%."),
 viet("vd", "Bài 3. Khảo sát trong lớp em", r"Hãy khảo sát thời gian dùng điện thoại trong một ngày (phút) của ít nhất 20 bạn trong lớp.<br>a) Ghi lại mẫu số liệu.<br>b) Chọn cách chia nhóm, lập bảng tần số ghép nhóm.<br>c) Viết một nhận xét.",
      r"Cách làm: tìm giá trị nhỏ nhất, lớn nhất; chọn 4 đến 6 nhóm có độ dài bằng nhau phủ hết số liệu; đếm tần số và kiểm tra tổng tần số bằng số bạn đã hỏi.<br>Nhận xét nên nêu nhóm có tần số lớn nhất và tỉ lệ của nhóm đó.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 35, mc=[
  C(r"Nhóm $[150;155)$ gồm các giá trị $x$ thỏa mãn", r"$150\le x<155$", [r"$150<x\le155$", r"$150\le x\le155$", r"$150<x<155$"], r"Lấy đầu mút trái, không lấy đầu mút phải."),
  C(r"Độ dài của nhóm $[150;155)$ là", "$5$", ["$4$", "$155$", "$152,5$"], r"$155-150$."),
  C(r"Cho bảng chiều cao của một nhóm học sinh." + B + "Cỡ mẫu là", "$40$", ["$5$", "$16$", "$38$"], r"$4+10+16+8+2$."),
  C(r"Với bảng chiều cao sau, nhóm có tần số lớn nhất là" + B, "$[160;165)$", ["$[155;160)$", "$[165;170)$", "$[170;175)$"], r"Tần số 16."),
  C(r"Với bảng chiều cao sau, số học sinh cao dưới 160 cm là" + B, "$14$", ["$10$", "$30$", "$4$"], r"$4+10$."),
  C(r"Một học sinh cao đúng 165 cm thuộc nhóm nào trong bảng sau?" + B, "$[165;170)$", ["$[160;165)$", "$[170;175)$", "Cả hai nhóm $[160;165)$ và $[165;170)$"], r"Nhóm lấy đầu mút trái."),
  C(r"Mẫu số liệu nào nên ghép nhóm?", "Cân nặng của 300 trẻ sơ sinh", ["Số con của 20 gia đình", "Số bàn thắng của 10 trận đấu", "Giới tính của 40 học sinh"], r"Nhiều giá trị khác nhau."),
  C(r"Mẫu số liệu có giá trị nhỏ nhất 42, lớn nhất 88. Chia nhóm độ dài 10 bắt đầu từ 40 thì cần ít nhất bao nhiêu nhóm?", "$5$", ["$4$", "$6$", "$10$"], r"$[40;50)$ đến $[80;90)$."),
  C(r"Với bảng điện năng tiêu thụ sau, số hộ dùng từ 200 kWh trở lên là" + D, "$12$", ["$8$", "$4$", "$32$"], r"$8+4$."),
  C(r"Với bảng điện năng tiêu thụ sau, tỉ lệ hộ dùng từ 150 đến dưới 200 kWh là" + D, r"$40\%$", [r"$20\%$", r"$24\%$", r"$50\%$"], r"$\dfrac{20}{50}$."),
 ], tf=[
  F(r"Cho bảng thời gian tự học của các học sinh." + A, (r"Có 12 học sinh tự học dưới 40 phút.", 1, r"$4+8$."), (r"Nhóm $[60;80)$ có tần số 14.", 0, r"Tần số 10."), (r"Chắc chắn có học sinh tự học đúng 50 phút.", 0, r"Bảng ghép nhóm không cho biết từng giá trị."), (r"$35\%$ số học sinh tự học từ 40 đến dưới 60 phút.", 1, r"$\dfrac{14}{40}$.")),
  F(r"Xét mẫu số liệu ghép nhóm nói chung.", (r"Tổng tần số các nhóm bằng cỡ mẫu.", 1, r"Mỗi số liệu thuộc đúng một nhóm."), (r"Các nhóm có thể chồng lên nhau.", 0, r"Các nhóm không giao nhau."), (r"Ghép nhóm làm mất một phần thông tin.", 1, r"Không còn biết chính xác từng giá trị."), (r"Có nhiều cách ghép nhóm cho cùng một mẫu số liệu.", 1, r"Tùy cách chọn đầu mút và độ dài.")),
 ], sa=[
  S(r"Cân nặng (kg) của 12 học sinh: 48; 52; 55; 61; 47; 58; 50; 63; 54; 59; 49; 56. Tần số của nhóm $[50;55)$ là bao nhiêu?", 3, r"$52;50;54$."),
  S(r"Một mẫu cỡ 60 được chia 4 nhóm có tần số $12;x;21;9$. Tìm $x$.", 18, r"$60-42$."),
  S(r"Trong bảng tốc độ sau, bao nhiêu phần trăm số xe chạy dưới 60 km/h?" + V, 30, r"$\dfrac{10+20}{100}$.", "%"),
 ], es=[
  E(r"Thời gian (giây) chạy 100 m của 20 học sinh:<br>13,2; 14,5; 15,1; 14,8; 13,9; 16,2; 15,6; 14,1; 15,0; 13,5<br>14,9; 15,8; 16,7; 14,3; 15,3; 14,0; 13,8; 15,5; 16,0; 14,6.<br>Lập bảng tần số ghép nhóm với bốn nhóm $[13;14)$, $[14;15)$, $[15;16)$, $[16;17)$.", r"$[13;14)$: 4 $(13,2;13,9;13,5;13,8)$.<br>$[14;15)$: 7 $(14,5;14,8;14,1;14,9;14,3;14,0;14,6)$.<br>$[15;16)$: 6 $(15,1;15,6;15,0;15,8;15,3;15,5)$.<br>$[16;17)$: 3 $(16,2;16,7;16,0)$."),
  E(r"Dùng bảng chiều cao sau, hãy tính tỉ lệ phần trăm học sinh ở mỗi nhóm." + B, r"$10\%;25\%;40\%;20\%;5\%$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 35, mc=[
  C(r"Ghép nhóm số liệu nguyên: nhóm “từ 11 đến 20” và “từ 21 đến 30” được hiệu chỉnh thành hai nhóm liền nhau là", "$[10,5;20,5)$ và $[20,5;30,5)$", ["$[11;20)$ và $[21;30)$", "$[11;20,5)$ và $[21;30,5)$", "$[10;20)$ và $[21;31)$"], r"Lấy điểm chính giữa 20 và 21 làm đầu mút."),
  C(r"Mẫu số liệu có giá trị nhỏ nhất 2,1 và lớn nhất 9,7. Cách chia nhóm nào phủ hết số liệu?", "$[2;4),[4;6),[6;8),[8;10)$", ["$[2;4),[4;6),[6;8)$", "$[3;5),[5;7),[7;9),[9;11)$", "$[2,5;5),[5;7,5),[7,5;10)$"], r"Phải chứa cả 2,1 và 9,7."),
  C(r"Gộp hai nhóm liền nhau $[20;30)$ (tần số 7) và $[30;40)$ (tần số 9) được nhóm", "$[20;40)$, tần số 16", ["$[20;40)$, tần số 8", "$[25;35)$, tần số 16", "$[20;40)$, tần số 63"], r"Cộng tần số."),
  C(r"Một bảng ghép nhóm có các nhóm độ dài bằng nhau, nhóm đầu $[5;12)$. Nhóm thứ tư là", "$[26;33)$", ["$[19;26)$", "$[33;40)$", "$[25;32)$"], r"$5+3\cdot7=26$."),
  C(r"Số sản phẩm đạt yêu cầu khi đường kính từ 9,8 mm đến dưới 10,2 mm. Các nhóm $[9,6;9,8)$, $[9,8;10)$, $[10;10,2)$, $[10,2;10,4)$ có tần số $5;42;46;7$. Tỉ lệ đạt là", r"$88\%$", [r"$46\%$", r"$95\%$", r"$93\%$"], r"$\dfrac{88}{100}$."),
  C(r"Một bảng ghép nhóm có cỡ mẫu 80, nhóm $[30;40)$ chiếm 15%. Tần số của nhóm đó là", "$12$", ["$15$", "$10$", "$24$"], r"$80\cdot0,15$."),
  C(r"Mẫu số liệu: 3; 8; 12; 15; 19; 22; 24; 24; 27; 30. Chia nhóm độ dài 10 từ $[0;10)$. Tần số nhóm $[20;30)$ là", "$4$", ["$5$", "$3$", "$2$"], r"$22;24;24;27$; số 30 thuộc nhóm sau."),
  C(r"Khẳng định nào đúng khi tăng số nhóm (giảm độ dài nhóm)?", "Bảng giữ được nhiều thông tin chi tiết hơn", ["Cỡ mẫu tăng lên", "Tổng tần số giảm đi", "Bảng luôn dễ đọc hơn"], r"Nhóm càng ngắn càng gần với số liệu gốc."),
 ], tf=[
  F(r"Độ tuổi (tính theo số nguyên) của khách hàng được chia thành các nhóm 20–29, 30–39, 40–49, 50–59 với tần số $15;24;16;5$.", (r"Cỡ mẫu là 60.", 1, r"$15+24+16+5$."), (r"Hiệu chỉnh nhóm 30–39 được $[29,5;39,5)$.", 1, r"Lấy chính giữa 29 và 30; 39 và 40."), (r"Độ dài các nhóm sau hiệu chỉnh là 9.", 0, r"$39,5-29,5=10$."), (r"Khách dưới 40 tuổi chiếm 65%.", 1, r"$\dfrac{39}{60}$.")),
  F(r"Cho bảng tốc độ của các xe." + V, (r"Cỡ mẫu là 100.", 1, r"Cộng các tần số."), (r"Có 65 xe chạy dưới 70 km/h.", 1, r"$10+20+35$."), (r"Tốc độ lớn nhất trong mẫu chắc chắn là 90 km/h.", 0, r"Nhóm cuối $[80;90)$ không chứa 90."), (r"Nếu gộp hai nhóm đầu thì được nhóm $[40;60)$ có tần số 30.", 1, r"$10+20$.")),
 ], sa=[
  S(r"Mẫu số liệu có giá trị nhỏ nhất 31, lớn nhất 74. Chia nhóm độ dài 8 bắt đầu từ 30. Cần ít nhất bao nhiêu nhóm?", 6, r"$30+8\cdot5=70\le74<78$."),
  S(r"Một mẫu cỡ 50 chia 5 nhóm có tần số $a;2a;15;a+3;4$. Tìm $a$.", 7, r"$4a+22=50$."),
  S(r"Trong bảng sau, có bao nhiêu phần trăm số hộ dùng dưới 150 kWh?" + D, 36, r"$\dfrac{6+12}{50}$.", "%"),
 ], es=[
  E(r"Số cuộc gọi mỗi ngày của một tổng đài trong 20 ngày: 35; 42; 51; 47; 38; 60; 55; 49; 44; 53; 58; 41; 46; 50; 62; 39; 48; 57; 45; 52.<br>a) Chia thành 5 nhóm độ dài 6, nhóm đầu $[34;40)$.<br>b) Nhận xét.", r"a) $[34;40)$: 3; $[40;46)$: 4; $[46;52)$: 6; $[52;58)$: 4; $[58;64)$: 3.<br>b) Nhiều ngày có từ 46 đến dưới 52 cuộc gọi nhất (6 ngày, 30%); số ngày giảm dần về hai phía."),
  E(r"Bảng sau ghi số lượt khách theo tuổi.<br>" + bang("Tuổi", 10, 10, [12, 30, 25, 13], "Số khách") + r"Rạp giảm giá cho khách dưới 20 tuổi và khách từ 40 tuổi trở lên. Bao nhiêu phần trăm số khách được giảm giá?", r"$\dfrac{12+13}{80}=31,25\%$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 35, mc=[
  C(r"Một bảng ghép nhóm số liệu nguyên có các nhóm 1–5, 6–10, 11–15. Sau khi hiệu chỉnh, nhóm đầu là", "$[0,5;5,5)$", ["$[1;5,5)$", "$[1;6)$", "$[0;5)$"], r"Giữ độ dài bằng 5 như các nhóm khác, đầu mút là $0,5;5,5;10,5;15,5$."),
  C(r"Trong bảng sau có 8 người dưới 18 tuổi, đều thuộc nhóm đầu. Số người từ 18 đến dưới 20 tuổi là" + bang("Tuổi", 10, 10, [12, 30, 25, 13], "Số khách"), "$4$", ["$12$", "$20$", "$34$"], r"$12-8$."),
  C(r"Một mẫu số liệu được ghép thành các nhóm độ dài 5. Nếu gộp từng cặp hai nhóm liền nhau thì", "độ dài nhóm là 10, cỡ mẫu không đổi", ["độ dài nhóm là 10, cỡ mẫu gấp đôi", "độ dài nhóm là 5, cỡ mẫu giảm một nửa", "độ dài nhóm là 2,5, cỡ mẫu không đổi"], r"Chỉ thay đổi cách chia nhóm."),
 ], tf=[
  F(r"Kết quả đo nồng độ bụi mịn trong 30 ngày của một thành phố. Không khí được coi là tốt khi nồng độ dưới 25." + bang("Nồng độ (µg/m³)", 5, 10, [6, 9, 8, 5, 2], "Số ngày"), (r"Có 15 ngày không khí tốt.", 1, r"$6+9$."), (r"Số ngày có nồng độ từ 35 trở lên chiếm ít hơn 20%.", 0, r"$\dfrac{7}{30}\approx23,3\%$."), (r"Có thể biết chính xác ngày ô nhiễm nhất có nồng độ bao nhiêu.", 0, r"Chỉ biết thuộc nhóm $[45;55)$."), (r"Nếu thêm một ngày có nồng độ 25 thì tần số nhóm thứ ba tăng lên 9.", 1, r"25 thuộc $[25;35)$.")),
 ], sa=[
  S(r"Một cuộc thi có 120 thí sinh, điểm được chia thành 4 nhóm. Tỉ lệ ba nhóm đầu là 15%, 30%, 35%. Nhóm cuối có bao nhiêu thí sinh?", 24, r"$120\cdot20\%$.", "thí sinh"),
  S(r"Một mẫu số liệu gồm các số nguyên từ 50 đến 99, mỗi số xuất hiện đúng một lần, chia nhóm độ dài 8 bắt đầu từ 50. Nhóm cuối cùng có tần số bao nhiêu?", 2, r"Nhóm cuối $[98;106)$ chứa 98 và 99."),
 ], es=[
  E(r"Hai bạn cùng ghép nhóm mẫu số liệu: 21; 22; 24; 25; 25; 26; 29; 30; 31; 33; 34; 38. Bạn An chia $[20;30)$, $[30;40)$; bạn Bình chia $[20;25)$, $[25;30)$, $[30;35)$, $[35;40)$.<br>a) Lập bảng của mỗi bạn.<br>b) Bảng của bạn nào cho nhiều thông tin hơn?", r"a) An: $7;5$. Bình: $3;4;4;1$.<br>b) Bảng của Bình chi tiết hơn: thấy được chỉ có 1 số liệu từ 35 trở lên. Bảng của An gọn hơn nhưng mất nhiều thông tin hơn."),
  E(r"Một nhà máy đo đường kính của 200 trục (mm). Trục đạt chuẩn khi đường kính thuộc $[24,9;25,1)$." + '<div class="tkwrap" style="position:relative"><table class="tk"><tr><th>Đường kính</th><td>$[24,8;24,9)$</td><td>$[24,9;25)$</td><td>$[25;25,1)$</td><td>$[25,1;25,2)$</td></tr><tr><th>Số trục</th><td>9</td><td>88</td><td>94</td><td>9</td></tr></table></div>' + r"a) Tính tỉ lệ trục đạt chuẩn.<br>b) Nhà máy đặt mục tiêu tỉ lệ đạt chuẩn từ 95%. Cần thêm ít nhất bao nhiêu trục đạt chuẩn trong 200 trục này?", r"a) $\dfrac{88+94}{200}=91\%$.<br>b) $95\%\cdot200=190$ nên cần thêm $190-182=8$ trục."),
 ]),
]
