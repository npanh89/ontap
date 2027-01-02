# Toan 12 - Bai 9. Bo trac nghiem, Dung/Sai, tra loi ngan va phan phieu bo sung (ghep vao toan12_bai9.py)
from soan12 import *
CAO = bang(("Chiều cao (cm)", "[150;155)", "[155;160)", "[160;165)", "[165;170)", "[170;175)"), ("Số học sinh", 4, 10, 16, 8, 2))
PIN = bang(("Thời gian (giờ)", "[4;6)", "[6;8)", "[8;10)", "[10;12)"), ("Số máy", 4, 12, 16, 8))
NH = bang(("Giá trị", "[0;10)", "[10;20)", "[20;30)", "[30;40)", "[40;50)"), ("Tần số", 5, 10, 10, 10, 5))
CAN = bang(("Cân nặng (kg)", "[40;45)", "[45;50)", "[50;55)", "[55;60)", "[60;65)"), ("Số học sinh", 4, 8, 16, 8, 4))
DIEN = bang(("Điện năng (kWh)", "[50;100)", "[100;150)", "[150;200)", "[200;250)", "[250;300)"), ("Khu A (số hộ)", 6, 12, 18, 10, 4), ("Khu B (số hộ)", 3, 15, 20, 12, 0))
MUA = bang(("Thời gian chờ (phút)", "[0;10)", "[10;20)", "[20;30)", "[30;40)"), ("Quầy 1 (số khách)", 10, 20, 10, 0), ("Quầy 2 (số khách)", 10, 10, 10, 10))
PHIEU2 = [
 viet("b1", "Bài 1. Khoảng tứ phân vị của chiều cao", "Chiều cao của 40 học sinh một lớp được cho trong bảng sau." + CAO + "Tính khoảng biến thiên và khoảng tứ phân vị của mẫu số liệu ghép nhóm.",
  r"$R=175-150=25$ (cm).<br>Tần số tích lũy: $4$; $14$; $30$; $38$; $40$.<br>$\dfrac n4=10$ thuộc nhóm $[155;160)$: $Q_1=155+\dfrac{10-4}{10}\cdot5=158$.<br>$\dfrac{3n}{4}=30$ thuộc nhóm $[160;165)$: $Q_3=160+\dfrac{30-14}{16}\cdot5=165$.<br>$\Delta_Q=165-158=7$ (cm).", P2),
 viet("b2", "Bài 2. So sánh thời gian chờ", "Thời gian chờ thanh toán của khách ở hai quầy được thống kê như sau." + MUA + "Dựa vào khoảng tứ phân vị, thời gian chờ ở quầy nào đồng đều hơn?",
  r"Mỗi quầy có $n=40$.<br>Quầy 1: $Q_1=10$, $Q_3=10+\dfrac{30-10}{20}\cdot10=20$, $\Delta_Q=10$.<br>Quầy 2: $Q_1=10$, $Q_3=30$, $\Delta_Q=20$.<br>Thời gian chờ ở <b>quầy 1</b> đồng đều hơn vì có khoảng tứ phân vị nhỏ hơn."),
 viet("vd", "Bài 3. Có giá trị bất thường không?", r"Một mẫu số liệu ghép nhóm có $Q_1=158$ và $Q_3=165$. Theo quy tắc, giá trị $x$ là bất thường (ngoại lệ) nếu $x > Q_3+1{,}5\Delta_Q$ hoặc $x < Q_1-1{,}5\Delta_Q$. Một bạn mới vào lớp cao $178$ cm. Chiều cao của bạn có phải giá trị bất thường so với mẫu này không?",
  r"$\Delta_Q=7$. $Q_3+1{,}5\Delta_Q=165+10{,}5=175{,}5$; $Q_1-1{,}5\Delta_Q=147{,}5$.<br>$178 > 175{,}5$ nên đây là giá trị bất thường so với mẫu số liệu.", P3),
]
TN = [
 bo("toan12-bai9-tn1", "Trắc nghiệm cơ bản", "Cơ bản", 35,
  mc=[
   C(r"Khoảng biến thiên của mẫu số liệu ghép nhóm sau bằng bao nhiêu?" + CAO, ["$25$ cm", "$20$ cm", "$14$ cm", "$5$ cm"], r"$175-150=25$.", "175-150==25"),
   C(r"Khoảng tứ phân vị của mẫu số liệu ghép nhóm được tính theo công thức", [r"$\Delta_Q=Q_3-Q_1$", r"$\Delta_Q=Q_3-Q_2$", r"$\Delta_Q=Q_2-Q_1$", r"$\Delta_Q=Q_1+Q_3$"], "Định nghĩa."),
   C(r"Cho mẫu số liệu có cỡ mẫu $n=40$ như bảng sau." + PIN + "Nhóm chứa tứ phân vị thứ nhất là", ["$[6;8)$", "$[4;6)$", "$[8;10)$", "$[10;12)$"], r"$\dfrac n4=10$; tần số tích lũy $4$; $16$; $32$; $40$."),
   C(r"Cho mẫu số liệu sau." + PIN + "Tứ phân vị thứ nhất bằng", ["$7$", "$6{,}5$", "$7{,}5$", "$6$"], r"$Q_1=6+\dfrac{10-4}{12}\cdot2=7$.", "tpv([4,6,8,10,12],[4,12,16,8],1)"),
   C(r"Cho mẫu số liệu sau." + PIN + "Tứ phân vị thứ ba bằng", ["$9{,}75$", "$9{,}5$", "$9$", "$10{,}25$"], r"$Q_3=8+\dfrac{30-16}{16}\cdot2=9{,}75$.", "tpv([4,6,8,10,12],[4,12,16,8],3)"),
   C(r"Khoảng tứ phân vị của mẫu số liệu sau bằng" + NH, ["$20$", "$50$", "$10$", "$25$"], r"$Q_1=10+\dfrac{10-5}{10}\cdot10=15$, $Q_3=30+\dfrac{30-25}{10}\cdot10=35$.", "tpv([0,10,20,30,40,50],[5,10,10,10,5],3)-tpv([0,10,20,30,40,50],[5,10,10,10,5],1)"),
   C(r"Khoảng tứ phân vị của mẫu số liệu sau bằng" + CAN, ["$7{,}5$ kg", "$25$ kg", "$5$ kg", "$10$ kg"], r"$Q_1=45+\dfrac{10-4}{8}\cdot5=48{,}75$; $Q_3=55+\dfrac{30-28}{8}\cdot5=56{,}25$.", "tpv([40,45,50,55,60,65],[4,8,16,8,4],3)-tpv([40,45,50,55,60,65],[4,8,16,8,4],1)==R(15,2)"),
   C(r"Ý nghĩa của khoảng tứ phân vị là", ["đo độ phân tán của nửa giữa mẫu số liệu", "đo giá trị trung tâm của mẫu số liệu", "cho biết nhóm có tần số lớn nhất", "cho biết cỡ mẫu"], r"Khoảng $[Q_1;Q_3]$ chứa khoảng $50\%$ số liệu ở giữa."),
   C("Ưu điểm của khoảng tứ phân vị so với khoảng biến thiên là", ["ít bị ảnh hưởng bởi giá trị bất thường", "luôn lớn hơn khoảng biến thiên", "không cần biết tần số", "luôn là số nguyên"], "Khoảng biến thiên chỉ dựa vào hai đầu mút ngoài cùng nên dễ bị ảnh hưởng."),
   C(r"Trong bảng sau, khoảng biến thiên của điện năng tiêu thụ ở khu B là" + DIEN, ["$200$ kWh", "$250$ kWh", "$150$ kWh", "$300$ kWh"], r"Nhóm $[250;300)$ của khu B có tần số $0$ nên $R_B=250-50=200$.", "250-50==200"),
   C(r"Một mẫu số liệu ghép nhóm có $Q_1=12$ và $\Delta_Q=9$. Giá trị $Q_3$ bằng", ["$21$", "$3$", "$16{,}5$", "$108$"], r"$Q_3=Q_1+\Delta_Q$.", "12+9"),
  ],
  tf=[
   D(r"Chiều cao của 40 học sinh được thống kê như sau." + CAO,
     T(r"Khoảng biến thiên là $25$ cm.", True, r"$175-150$."),
     T(r"Nhóm chứa tứ phân vị thứ nhất là $[155;160)$.", True, r"$4 < 10\le14$."),
     T(r"$Q_1=157$.", False, r"$Q_1=155+\dfrac{6}{10}\cdot5=158$.", "tpv([150,155,160,165,170,175],[4,10,16,8,2],1)==157"),
     T(r"Khoảng tứ phân vị là $7$ cm.", True, r"$165-158=7$.", "tpv([150,155,160,165,170,175],[4,10,16,8,2],3)-tpv([150,155,160,165,170,175],[4,10,16,8,2],1)==7")),
   D(r"Thời gian chờ thanh toán ở hai quầy được thống kê như sau." + MUA,
     T(r"Khoảng biến thiên của quầy 1 là $30$ phút.", True, r"Nhóm $[30;40)$ có tần số $0$."),
     T(r"Khoảng biến thiên của hai quầy bằng nhau.", False, r"Quầy 2 có khoảng biến thiên $40$ phút."),
     T(r"Khoảng tứ phân vị của quầy 2 là $20$ phút.", True, r"$Q_1=10$, $Q_3=30$.", "tpv([0,10,20,30,40],[10,10,10,10],3)-tpv([0,10,20,30,40],[10,10,10,10],1)==20"),
     T("Thời gian chờ ở quầy 1 phân tán hơn quầy 2.", False, "Cả hai số đo của quầy 1 đều nhỏ hơn.")),
  ],
  sa=[
   S(r"Một mẫu số liệu ghép nhóm có các nhóm $[0;8)$, $[8;16)$, $[16;24)$, $[24;32)$ với tần số lần lượt $0$; $6$; $9$; $5$. Tính khoảng biến thiên.", 24, r"Nhóm $[0;8)$ có tần số $0$ nên $R=32-8=24$.", "32-8"),
   S(r"Mẫu số liệu có các nhóm $[20;30)$, $[30;40)$, $[40;50)$, $[50;60)$, $[60;70)$ với tần số $10$; $16$; $20$; $10$; $4$. Tính $Q_3$.", 49.5, r"$n=60$, $\dfrac{3n}{4}=45$: $Q_3=40+\dfrac{45-26}{20}\cdot10=49{,}5$.", "tpv([20,30,40,50,60,70],[10,16,20,10,4],3)"),
  ]),
 bo("toan12-bai9-tn2", "Trắc nghiệm vận dụng", "Nâng cao", 35,
  mc=[
   C(r"Điện năng tiêu thụ trong một tháng của các hộ ở hai khu được cho như sau." + DIEN + "Khoảng tứ phân vị của khu A (làm tròn đến hàng phần mười) là", ["$80{,}4$ kWh", "$67{,}1$ kWh", "$75{,}0$ kWh", "$90{,}3$ kWh"], r"$n=50$. $Q_1=100+\dfrac{12{,}5-6}{12}\cdot50\approx127{,}1$; $Q_3=200+\dfrac{37{,}5-36}{10}\cdot50=207{,}5$.", "abs(tpv([50,100,150,200,250,300],[6,12,18,10,4],3)-tpv([50,100,150,200,250,300],[6,12,18,10,4],1)-80.4)<0.05"),
   C(r"Vẫn với bảng điện năng trên:" + DIEN + "Khẳng định nào đúng?", ["Khu B có mức tiêu thụ đồng đều hơn khu A", "Khu A có mức tiêu thụ đồng đều hơn khu B", "Hai khu có khoảng biến thiên bằng nhau", "Không thể so sánh độ phân tán"], r"Khu B: $R_B=200 < 250$ và $\Delta_{Q,B}=198{,}75-131{,}67\approx67{,}1 < 80{,}4$.", "tpv([50,100,150,200,250],[3,15,20,12],3)-tpv([50,100,150,200,250],[3,15,20,12],1)<80"),
   C(r"Mẫu số liệu có $Q_1=30$, $Q_3=50$. Giá trị nào sau đây là giá trị bất thường (nằm ngoài đoạn $[Q_1-1{,}5\Delta_Q;Q_3+1{,}5\Delta_Q]$)?", ["$85$", "$75$", "$10$", "$5$"], r"$\Delta_Q=20$, đoạn là $[0;80]$."),
   C(r"Nếu mọi giá trị của mẫu số liệu (và các đầu mút nhóm) đều tăng thêm $5$ đơn vị thì khoảng tứ phân vị", ["không thay đổi", "tăng $5$", "tăng $10$", "tăng gấp $5$ lần"], r"$Q_1$ và $Q_3$ cùng tăng $5$."),
   C(r"Nếu đổi đơn vị từ mét sang centimét thì khoảng tứ phân vị của mẫu số liệu", ["tăng gấp $100$ lần", "không thay đổi", "tăng thêm $100$", "giảm $100$ lần"], r"$Q_1$ và $Q_3$ cùng nhân với $100$."),
  ],
  tf=[
   D(r"Tuổi của 60 khách tham gia mỗi tour du lịch được thống kê như sau." + bang(("Tuổi", "[20;30)", "[30;40)", "[40;50)", "[50;60)", "[60;70)"), ("Tour X", 10, 16, 20, 10, 4), ("Tour Y", 0, 20, 24, 16, 0)),
     T(r"Khoảng biến thiên của tour Y là $30$.", True, r"$60-30=30$."),
     T(r"$Q_1$ của tour Y là $37{,}5$.", True, r"$30+\dfrac{15-0}{20}\cdot10=37{,}5$.", "tpv([30,40,50,60],[20,24,16],1)==R(75,2)"),
     T(r"Khoảng tứ phân vị của tour X nhỏ hơn $16$.", False, r"$Q_1=33{,}125$; $Q_3=49{,}5$; $\Delta_Q=16{,}375$.", "tpv([20,30,40,50,60,70],[10,16,20,10,4],3)-tpv([20,30,40,50,60,70],[10,16,20,10,4],1)<16"),
     T("Tuổi khách của tour Y đồng đều hơn tour X.", True, r"$\Delta_{Q,Y}=50{,}625-37{,}5=13{,}125 < 16{,}375$.", "tpv([30,40,50,60],[20,24,16],3)-tpv([30,40,50,60],[20,24,16],1)==R(105,8)")),
  ],
  sa=[
   S(r"Mẫu số liệu có các nhóm $[0;10)$, $[10;20)$, $[20;30)$ với tần số $8$; $m$; $8$. Biết cỡ mẫu $n=32$. Tính khoảng tứ phân vị.", 10, r"$m=16$. $Q_1=0+\dfrac{8}{8}\cdot10=10$, $Q_3=10+\dfrac{24-8}{16}\cdot10=20$.", "tpv([0,10,20,30],[8,16,8],3)-tpv([0,10,20,30],[8,16,8],1)"),
   S(r"Lợi nhuận mỗi ngày (triệu đồng) của một cửa hàng trong 40 ngày: $[0;2)$: $2$ ngày; $[2;4)$: $4$; $[4;6)$: $10$; $[6;8)$: $16$; $[8;10)$: $8$. Tính khoảng tứ phân vị.", 2.95, r"$Q_1=4+\dfrac{10-6}{10}\cdot2=4{,}8$; $Q_3=6+\dfrac{30-16}{16}\cdot2=7{,}75$.", "tpv([0,2,4,6,8,10],[2,4,10,16,8],3)-tpv([0,2,4,6,8,10],[2,4,10,16,8],1)", "triệu đồng"),
  ]),
 bo("toan12-bai9-tn3", "Luyện thêm", "Vừa", 35,
  mc=[
   C(r"Số liệu về tuổi thọ bóng đèn có các nhóm $[1000;1200)$, $[1200;1400)$, $[1400;1600)$, $[1600;1800)$ với tần số $5$; $15$; $15$; $5$. Khoảng biến thiên bằng", ["$800$", "$600$", "$200$", "$400$"], r"$1800-1000$.", "1800-1000"),
   C(r"Vẫn với các nhóm $[1000;1200)$, $[1200;1400)$, $[1400;1600)$, $[1600;1800)$ và tần số $5$; $15$; $15$; $5$. Khoảng tứ phân vị (làm tròn đến hàng đơn vị) bằng", ["$267$", "$200$", "$400$", "$333$"], r"$Q_1=1200+\dfrac{10-5}{15}\cdot200\approx1266{,}7$; $Q_3=1400+\dfrac{30-20}{15}\cdot200\approx1533{,}3$.", "tron(tpv([1000,1200,1400,1600,1800],[5,15,15,5],3)-tpv([1000,1200,1400,1600,1800],[5,15,15,5],1))"),
   C(r"Cỡ mẫu $n=60$, tần số tích lũy của các nhóm lần lượt là $10$; $26$; $46$; $56$; $60$. Tứ phân vị thứ ba thuộc nhóm thứ mấy?", ["Nhóm thứ ba", "Nhóm thứ hai", "Nhóm thứ tư", "Nhóm thứ nhất"], r"$\dfrac{3n}{4}=45$ và $26 < 45\le46$."),
   C(r"Hai mẫu số liệu có cùng khoảng biến thiên nhưng $\Delta_{Q,1} < \Delta_{Q,2}$. Nhận xét nào hợp lí?", ["Nửa giữa của mẫu 1 tập trung hơn mẫu 2", "Nửa giữa của mẫu 1 phân tán hơn mẫu 2", "Hai mẫu phân tán như nhau", "Mẫu 1 có số trung bình nhỏ hơn"], "Khoảng tứ phân vị đo độ phân tán của nửa giữa."),
  ],
  tf=[
   D(r"Thời gian (phút) hoàn thành một bài tập của 30 học sinh được thống kê như sau." + bang(("Thời gian", "[0;5)", "[5;10)", "[10;15)", "[15;20)", "[20;25)"), ("Số học sinh", 2, 6, 14, 6, 2)),
     T(r"Khoảng biến thiên là $25$ phút.", True, r"$25-0$."),
     T(r"$\dfrac n4=7{,}5$ và nhóm chứa $Q_1$ là $[5;10)$.", True, r"$2 < 7{,}5\le8$."),
     T(r"$Q_3\approx15{,}42$.", True, r"$Q_3=15+\dfrac{22{,}5-22}{6}\cdot5\approx15{,}42$.", "abs(tpv([0,5,10,15,20,25],[2,6,14,6,2],3)-15.42)<0.005"),
     T(r"Khoảng tứ phân vị lớn hơn $6$ phút.", False, r"$Q_1\approx9{,}58$ nên $\Delta_Q\approx5{,}83$.", "tpv([0,5,10,15,20,25],[2,6,14,6,2],3)-tpv([0,5,10,15,20,25],[2,6,14,6,2],1)>6")),
  ],
  sa=[
   S(r"Một mẫu số liệu có $Q_1=24$, $Q_3=40$. Giá trị lớn nhất chưa bị xem là bất thường là $Q_3+1{,}5\Delta_Q$. Tính giá trị đó.", 64, r"$40+1{,}5\cdot16=64$.", "40+24"),
  ],
  es=[
   L("Doanh thu mỗi ngày (triệu đồng) của hai cửa hàng trong 40 ngày được thống kê như sau." + bang(("Doanh thu", "[0;10)", "[10;20)", "[20;30)", "[30;40)", "[40;50)"), ("Cửa hàng 1", 2, 8, 20, 8, 2), ("Cửa hàng 2", 10, 5, 10, 5, 10)) + "a) So sánh khoảng biến thiên của hai mẫu.<br>b) Tính khoảng tứ phân vị của mỗi mẫu và cho biết doanh thu cửa hàng nào ổn định hơn.", r"a) Cả hai đều có $R=50$ (triệu đồng) nên khoảng biến thiên chưa phân biệt được.<br>b) Cửa hàng 1: $Q_1=20$, $Q_3=30$, $\Delta_Q=10$.<br>Cửa hàng 2: $Q_1=10$, $Q_3=40$, $\Delta_Q=30$.<br>Doanh thu của <b>cửa hàng 1</b> ổn định hơn.", "[tpv([0,10,20,30,40,50],[2,8,20,8,2],1)==20, tpv([0,10,20,30,40,50],[2,8,20,8,2],3)==30, tpv([0,10,20,30,40,50],[10,5,10,5,10],1)==10, tpv([0,10,20,30,40,50],[10,5,10,5,10],3)==40]"),
   L(r"Cân nặng của 40 học sinh được thống kê như sau." + bang(("Cân nặng (kg)", "[40;45)", "[45;50)", "[50;55)", "[55;60)", "[60;65)"), ("Số học sinh", 3, 9, 14, 10, 4)) + r"Tính khoảng tứ phân vị (làm tròn đến hàng phần trăm). Một học sinh nặng $72$ kg có phải giá trị bất thường của mẫu không?", r"$Q_1=45+\dfrac{10-3}{9}\cdot5\approx48{,}89$; $Q_3=55+\dfrac{30-26}{10}\cdot5=57$; $\Delta_Q\approx8{,}11$.<br>$Q_3+1{,}5\Delta_Q\approx69{,}17 < 72$ nên $72$ kg là giá trị bất thường.", "[tpv([40,45,50,55,60,65],[3,9,14,10,4],3)==57, abs(tpv([40,45,50,55,60,65],[3,9,14,10,4],1)-48.89)<0.005]"),
  ]),
]
BAI_TAP = TN
PHIEU = PHIEU2
