# Toan 11 (KNTT, tap 1) - Bai 9. Cac so dac trung do xu the trung tam: phieu hoc tap + bai tap
from t11 import *
from tk11 import bang, A, B, D, V
KEY = "toan11-bai9"
PHIEU = [
 chon("tb", "Hoạt động 1. Số trung bình", r"Cho bảng thời gian tự học." + A + r"Mỗi nhóm được đại diện bởi trung điểm của nhóm.", r"""
  a) Giá trị đại diện của nhóm $[20;40)$ là [[30|20|40]], của nhóm $[80;100)$ là [[90|80|100]].
  b) $\overline x=\dfrac1{40}(4\cdot10+8\cdot30+14\cdot50+10\cdot70+4\cdot90)=$ [[51|50|52]] (phút).
  c) Số trung bình của mẫu ghép nhóm là giá trị [[gần đúng|chính xác]] cho số trung bình của mẫu số liệu gốc.""", phan=I),
 chon("tv", "Hoạt động 2. Trung vị và tứ phân vị", r"Vẫn với bảng trên, $n=40$. Nhóm chứa trung vị $[a_p;a_{p+1})$: $M_e=a_p+\dfrac{\dfrac n2-(m_1+\ldots+m_{p-1})}{m_p}\cdot(a_{p+1}-a_p)$.", r"""
  a) $\dfrac n2=20$. Hai nhóm đầu có tổng tần số [[12|8|26]], ba nhóm đầu có tổng tần số [[26|14|22]], nên trung vị thuộc nhóm [[[40; 60)|[20; 40)|[60; 80)]].
  b) $M_e=40+\dfrac{20-12}{14}\cdot20\approx$ [[51,4|50,0|53,6]].
  c) Với $Q_1$, thay $\dfrac n2$ bởi $\dfrac n4=10$: $Q_1=20+\dfrac{10-4}8\cdot20=$ [[35|30|38]].
  d) Với $Q_3$, thay bởi $\dfrac{3n}4=30$: $Q_3=60+\dfrac{30-26}{10}\cdot20=$ [[68|70|64]]."""),
 chon("mot", "Hoạt động 3. Mốt", r"Nhóm chứa mốt $[a_j;a_{j+1})$ là nhóm có tần số lớn nhất: $M_o=a_j+\dfrac{m_j-m_{j-1}}{(m_j-m_{j-1})+(m_j-m_{j+1})}\cdot h$ với $h$ là độ dài nhóm.", r"""
  a) Nhóm chứa mốt là [[[40; 60)|[60; 80)|[20; 40)]] vì có tần số lớn nhất là 14.
  b) $m_j-m_{j-1}=$ [[6|4|8]], $m_j-m_{j+1}=$ [[4|6|10]].
  c) $M_o=40+\dfrac6{6+4}\cdot20=$ [[52|50|48]] (phút)."""),
 viet("b1", "Bài 1. Tính các số đặc trưng", r"Cho bảng chiều cao của 40 học sinh." + B + r"Tính số trung bình, trung vị, mốt (làm tròn đến hàng phần trăm nếu cần).",
      r"$\overline x=\dfrac1{40}(4\cdot152,5+10\cdot157,5+16\cdot162,5+8\cdot167,5+2\cdot172,5)=161,75$ (cm).<br>$M_e=160+\dfrac{20-14}{16}\cdot5=161,875$ (cm).<br>$M_o=160+\dfrac6{6+8}\cdot5\approx162,14$ (cm).", phan=II),
 viet("b2", "Bài 2. Tứ phân vị", r"Với bảng chiều cao ở Bài 1, tính $Q_1$, $Q_3$ và nêu ý nghĩa.",
      r"$Q_1=155+\dfrac{10-4}{10}\cdot5=158$ (cm); $Q_3=160+\dfrac{30-14}{16}\cdot5=165$ (cm).<br>Khoảng 25% số học sinh cao dưới 158 cm và khoảng 25% số học sinh cao từ 165 cm."),
 viet("vd", "Bài 3. Giá tiền điện", r"Bảng lượng điện tiêu thụ trong một tháng của 50 hộ." + D + r"a) Trung bình mỗi hộ dùng bao nhiêu kWh?<br>b) Công ty muốn khen 25% số hộ dùng ít điện nhất. Nên lấy mốc khoảng bao nhiêu kWh?",
      r"a) $\overline x=\dfrac1{50}(6\cdot75+12\cdot125+20\cdot175+8\cdot225+4\cdot275)=167$ (kWh).<br>b) Mốc là $Q_1=100+\dfrac{12,5-6}{12}\cdot50\approx127$ (kWh).", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Giá trị đại diện của nhóm $[160;165)$ là", "$162,5$", ["$160$", "$165$", "$5$"], r"Trung bình cộng hai đầu mút."),
  C(r"Nhóm chứa mốt của mẫu số liệu ghép nhóm là nhóm", "có tần số lớn nhất", ["có giá trị đại diện lớn nhất", "đứng chính giữa bảng", "có tần số nhỏ nhất"], r"Định nghĩa."),
  C(r"Trung vị của mẫu số liệu trùng với", "tứ phân vị thứ hai", ["tứ phân vị thứ nhất", "tứ phân vị thứ ba", "mốt"], r"$Q_2=M_e$."),
  C(r"Với bảng tốc độ sau, nhóm chứa trung vị là" + V, "$[60;70)$", ["$[50;60)$", "$[70;80)$", "$[40;50)$"], r"$\dfrac n2=50$; $10+20=30<50\le65$."),
  C(r"Với bảng tốc độ sau, mốt của mẫu số liệu là" + V, "$66$", ["$65$", "$64$", "$35$"], r"$60+\dfrac{15}{15+10}\cdot10$."),
  C(r"Với bảng tốc độ sau, số trung bình là" + V, "$65,5$", ["$65$", "$66$", "$60,5$"], r"$\dfrac{450+1100+2275+1875+850}{100}$."),
  C(r"Với bảng tốc độ sau, tứ phân vị thứ nhất là" + V, "$57,5$", ["$55$", "$52,5$", "$60$"], r"$50+\dfrac{25-10}{20}\cdot10$."),
  C(r"Với bảng tốc độ sau, tứ phân vị thứ ba là" + V, "$74$", ["$75$", "$72$", "$76$"], r"$70+\dfrac{75-65}{25}\cdot10$."),
  C(r"Với bảng điện năng sau, số trung bình là" + D, "$167$ kWh", ["$175$ kWh", "$170$ kWh", "$162$ kWh"], r"Dùng giá trị đại diện $75;125;175;225;275$."),
  C(r"Với bảng điện năng sau, mốt là" + D, "$170$", ["$175$", "$180$", "$167$"], r"$150+\dfrac8{8+12}\cdot50$."),
  C(r"Khoảng bao nhiêu phần trăm số liệu nhỏ hơn tứ phân vị thứ ba?", r"$75\%$", [r"$25\%$", r"$50\%$", r"$30\%$"], r"Ý nghĩa của $Q_3$."),
  C(r"Mẫu có cỡ 60. Để tìm nhóm chứa $Q_1$, ta so sánh tổng tần số với", "$15$", ["$30$", "$45$", "$20$"], r"$\dfrac{60}4$."),
 ], tf=[
  F(r"Cho bảng điểm của 50 học sinh." + bang("Điểm", 0, 2, [3, 7, 15, 20, 5], "Số học sinh"), (r"Giá trị đại diện của nhóm $[6;8)$ là 7.", 1, r"$\dfrac{6+8}2$."), (r"Số trung bình là 5,68.", 1, r"$\dfrac{3+21+75+140+45}{50}$."), (r"Trung vị của mẫu là 7.", 0, r"$3+7+15=25=\dfrac n2$ nên $M_e=4+\dfrac{25-10}{15}\cdot2=6$."), (r"Mốt của mẫu là 6,5.", 1, r"$6+\dfrac5{5+15}\cdot2$.")),
  F(r"Xét các số đặc trưng của mẫu ghép nhóm.", (r"Số trung bình tính theo giá trị đại diện của các nhóm.", 1, r"Công thức."), (r"Khoảng 50% số liệu nhỏ hơn trung vị.", 1, r"Ý nghĩa trung vị."), (r"Mốt luôn bằng giá trị đại diện của nhóm chứa mốt.", 0, r"Tính theo công thức, phụ thuộc hai nhóm bên cạnh."), (r"Các số này là giá trị chính xác của mẫu số liệu gốc.", 0, r"Chỉ là giá trị gần đúng.")),
 ], sa=[
  S(r"Với bảng điện năng sau, trung vị bằng bao nhiêu?" + D, 167.5, r"$150+\dfrac{25-18}{20}\cdot50$.", "kWh"),
  S(r"Với bảng thời gian tự học sau, tứ phân vị thứ ba là bao nhiêu phút?" + A, 68, r"$60+\dfrac{30-26}{10}\cdot20$.", "phút"),
  S(r"Với bảng chiều cao sau, tứ phân vị thứ nhất là bao nhiêu?" + B, 158, r"$155+\dfrac{10-4}{10}\cdot5$.", "cm"),
 ], es=[
  E(r"Cho bảng khối lượng của 40 quả xoài." + bang("Khối lượng (g)", 250, 50, [5, 9, 14, 8, 4], "Số quả") + r"Tính số trung bình, trung vị và mốt (làm tròn đến hàng phần mười).", r"$\overline x=\dfrac1{40}(5\cdot275+9\cdot325+14\cdot375+8\cdot425+4\cdot475)=371,25\approx371,3$ (g).<br>$M_e=350+\dfrac{20-14}{14}\cdot50\approx371,4$ (g).<br>$M_o=350+\dfrac5{5+6}\cdot50\approx372,7$ (g)."),
  E(r"Cho bảng khối lượng của 40 quả xoài. Tính $Q_1$ và $Q_3$." + bang("Khối lượng (g)", 250, 50, [5, 9, 14, 8, 4], "Số quả"), r"$Q_1=300+\dfrac{10-5}9\cdot50\approx327,8$ (g).<br>$Q_3=400+\dfrac{30-28}8\cdot50=412,5$ (g)."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Mẫu ghép nhóm có các nhóm $[0;10)$, $[10;20)$, $[20;30)$ với tần số $5;x;5$. Số trung bình bằng", "$15$ với mọi $x$", ["$10$ với mọi $x$", "phụ thuộc $x$", "$x$"], r"Bảng đối xứng quanh 15."),
  C(r"Các nhóm $[0;4)$, $[4;8)$, $[8;12)$ có tần số $6;m;8$. Số trung bình bằng 6,4. Giá trị của $m$ là", "$6$", ["$5$", "$8$", "$4$"], r"$\dfrac{12+6m+80}{14+m}=6,4\iff0,4m=2,4$."),
  C(r"Mốt của mẫu có $m_{j-1}=m_{j+1}$ bằng", "giá trị đại diện của nhóm chứa mốt", ["đầu mút trái của nhóm chứa mốt", "đầu mút phải của nhóm chứa mốt", "tần số của nhóm chứa mốt"], r"Phân số trong công thức bằng $\dfrac12$."),
  C(r"Nếu nhóm đầu tiên $[10;20)$ có tần số lớn nhất là 12, nhóm thứ hai có tần số 8 thì mốt bằng", "$17,5$", ["$15$", "$12,5$", "$16$"], r"$m_0=0$: $10+\dfrac{12}{12+4}\cdot10$."),
  C(r"Một mẫu có $Q_1=40$, $Q_3=70$. Khoảng bao nhiêu phần trăm số liệu thuộc nửa khoảng $[40;70)$?", r"$50\%$", [r"$25\%$", r"$75\%$", r"$30\%$"], r"$75\%-25\%$."),
  C(r"Cửa hàng giày muốn nhập nhiều nhất cỡ giày được mua nhiều nhất. Nên quan tâm đến", "mốt", ["số trung bình", "trung vị", "tứ phân vị thứ nhất"], r"Mốt cho biết giá trị phổ biến nhất."),
  C(r"Cho bảng sau. Số trung bình bằng" + bang("Giá trị", 10, 4, [2, 6, 8, 4]), "$18,8$", ["$18$", "$19,2$", "$16,8$"], r"$\dfrac{24+96+160+96}{20}=18,8$."),
  C(r"Cho bảng sau. Trung vị bằng" + bang("Giá trị", 10, 4, [2, 6, 8, 4]), "$19$", ["$20$", "$18$", "$18,8$"], r"$18+\dfrac{10-8}8\cdot4$."),
 ], tf=[
  F(r"Tuổi thọ (giờ) của 100 bóng đèn được cho trong bảng." + bang("Tuổi thọ", 1000, 100, [10, 25, 40, 20, 5], "Số bóng"), (r"Tuổi thọ trung bình là 1235 giờ.", 1, r"$1250+100\cdot\dfrac{-20-25+20+10}{100}=1235$."), (r"Mốt xấp xỉ 1243 giờ.", 1, r"$1200+\dfrac{15}{15+20}\cdot100\approx1242,9$."), (r"Trung vị là 1237,5 giờ.", 1, r"$1200+\dfrac{50-35}{40}\cdot100$."), (r"$Q_1=1150$ giờ.", 0, r"$1100+\dfrac{25-10}{25}\cdot100=1160$.")),
  F(r"Hai lớp có cùng bảng chia nhóm điểm $[4;6)$, $[6;8)$, $[8;10)$. Lớp A có tần số $10;20;10$; lớp B có tần số $5;20;15$.", (r"Điểm trung bình lớp A là 7.", 1, r"Bảng đối xứng."), (r"Điểm trung bình lớp B là 7,5.", 1, r"$\dfrac{25+140+135}{40}$."), (r"Mốt của hai lớp bằng nhau.", 0, r"Lớp A: 7; lớp B: $6+\dfrac{15}{15+5}\cdot2=7,5$."), (r"Trung vị lớp B là 7,5.", 1, r"$6+\dfrac{20-5}{20}\cdot2$.")),
 ], sa=[
  S(r"Các nhóm $[0;10)$, $[10;20)$, $[20;30)$, $[30;40)$ có tần số $4;m;10;6$ và trung vị là 21. Tìm $m$.", 10, r"$20+\dfrac{\frac{20+m}2-4-m}{10}\cdot10=21\iff6-\dfrac m2=1$."),
  S(r"Với bảng sau, mốt bằng bao nhiêu (làm tròn đến hàng phần mười)?" + bang("Thời gian (phút)", 5, 5, [3, 9, 15, 11, 2], "Số khách"), 18.0, r"$15+\dfrac6{6+4}\cdot5$.", "phút"),
  S(r"Với bảng sau, số trung bình bằng bao nhiêu phút?" + bang("Thời gian (phút)", 5, 5, [3, 9, 15, 11, 2], "Số khách"), 17.5, r"Bảng có tổng lệch: $17,5+5\cdot\dfrac{-6-9+11+4}{40}=17,5$.", "phút"),
 ], es=[
  E(r"Lương tháng (triệu đồng) của nhân viên một công ty." + bang("Lương", 5, 5, [20, 15, 8, 4, 3], "Số nhân viên") + r"a) Tính số trung bình và trung vị.<br>b) Số nào phản ánh tốt hơn mức lương của đa số nhân viên? Vì sao?", r"a) $\overline x=\dfrac1{50}(20\cdot7,5+15\cdot12,5+8\cdot17,5+4\cdot22,5+3\cdot27,5)=13$.<br>$M_e=10+\dfrac{25-20}{15}\cdot5\approx11,67$.<br>b) Trung vị, vì số trung bình bị kéo lên bởi một số ít người lương cao."),
  E(r"Lương tháng (triệu đồng) của nhân viên một công ty được cho trong bảng sau. Khoảng 25% nhân viên có lương cao nhất nhận từ khoảng bao nhiêu triệu đồng?" + bang("Lương", 5, 5, [20, 15, 8, 4, 3], "Số nhân viên"), r"$Q_3=15+\dfrac{37,5-35}8\cdot5\approx16,56$.<br>Khoảng từ 16,6 triệu đồng trở lên."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
  C(r"Một trường muốn trao học bổng cho 25% học sinh có điểm cao nhất. Ngưỡng điểm nên lấy là", "$Q_3$", ["$Q_1$", "$M_e$", "$M_o$"], r"Khoảng 25% số liệu lớn hơn $Q_3$."),
  C(r"Mẫu A (30 số liệu) có trung bình 12, mẫu B (20 số liệu) có trung bình 17. Trung bình của mẫu gộp là", "$14$", ["$14,5$", "$15$", "$13$"], r"$\dfrac{360+340}{50}$."),
  C(r"Nếu mọi số liệu và các đầu mút nhóm đều tăng thêm 5 thì số trung bình, trung vị, mốt", "đều tăng thêm 5", ["không đổi", "chỉ số trung bình tăng", "đều tăng gấp 5"], r"Các công thức đều dịch chuyển theo đầu mút."),
 ], tf=[
  F(r"Thời gian chờ (phút) của 80 bệnh nhân tại một phòng khám." + bang("Thời gian", 0, 10, [12, 20, 28, 14, 6], "Số bệnh nhân"), (r"Thời gian chờ trung bình là 22,75 phút.", 1, r"$25+10\cdot\dfrac{-24-20+14+12}{80}=22,75$."), (r"Một nửa số bệnh nhân chờ dưới khoảng 22,9 phút.", 1, r"$20+\dfrac{40-32}{28}\cdot10\approx22,86$."), (r"Khoảng 25% số bệnh nhân chờ trên 30 phút.", 1, r"$Q_3=30$ vì $12+20+28=60=\dfrac{3n}4$."), (r"Mốt lớn hơn 25 phút.", 0, r"$20+\dfrac8{8+14}\cdot10\approx23,6$.")),
 ], sa=[
  S(r"Một mẫu cỡ 40 có nhóm chứa trung vị $[30;40)$, tổng tần số các nhóm trước là 14, trung vị bằng 35. Tần số của nhóm $[30;40)$ là bao nhiêu?", 12, r"$30+\dfrac{20-14}m\cdot10=35\iff m=12$."),
  S(r"Nhóm chứa mốt $[20;30)$ có tần số 18, nhóm trước có tần số 10, mốt bằng 24. Tần số nhóm sau là bao nhiêu?", 6, r"$\dfrac8{8+(18-m)}=0,4\iff18-m=12$."),
 ], es=[
  E(r"Một hãng xe đo quãng đường đi được (km) với 1 lít xăng của 50 xe." + bang("Quãng đường", 40, 4, [5, 11, 18, 12, 4], "Số xe") + r"a) Tính số trung bình.<br>b) Hãng quảng cáo “75% số xe đi được trên 46 km với 1 lít xăng”. Quảng cáo này có phù hợp không?", r"a) $\overline x=50+4\cdot\dfrac{-10-11+12+8}{50}=49,92$ (km).<br>b) $Q_1=44+\dfrac{12,5-5}{11}\cdot4\approx46,7$ (km). Khoảng 75% số xe đi được trên 46,7 km nên quảng cáo phù hợp."),
  E(r"Cho bảng điểm của 40 học sinh với các nhóm $[0;2)$, $[2;4)$, $[4;6)$, $[6;8)$, $[8;10)$ có tần số $2;a;12;b;6$. Biết điểm trung bình là 6. Tìm $a$, $b$.", r"$a+b=20$ và $2\cdot1+3a+12\cdot5+7b+6\cdot9=240\iff3a+7b=124$.<br>Suy ra $4b=64$, $b=16$, $a=4$."),
 ]),
]
