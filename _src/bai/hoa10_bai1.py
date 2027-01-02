from h10 import bai
B = bai(1, "Thành phần của nguyên tử", "⚛️", """
🔬 | Các loại hạt | Electron, proton, neutron
🎯 | Cấu trúc rỗng | Thí nghiệm bắn phá lá vàng
📏 | Kích thước và khối lượng | Nanomet, angstrom, đơn vị amu
🧮 | Bài toán tổng số hạt | Lập hệ phương trình tìm p, n, e
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Ba loại hạt cơ bản
{{bang("Hạt|Vị trí|Điện tích tương đối|Khối lượng (amu);;Proton (p)|Hạt nhân|+1|≈ 1;;Neutron (n)|Hạt nhân|0|≈ 1;;Electron (e)|Vỏ nguyên tử|−1|≈ 0,00055")}}
: a) Hạt nhân nguyên tử gồm [[proton và neutron|proton và electron|electron và neutron]].
: b) Vỏ nguyên tử gồm các hạt [[electron|proton|neutron]] chuyển động xung quanh hạt nhân.
: c) Hạt mang điện tích dương là [[proton|neutron|electron]], hạt không mang điện là [[neutron|proton|electron]].
: d) Nguyên tử trung hòa về điện nên số [[proton|neutron]] bằng số [[electron|neutron]].
! điện tích của proton là +1,602·10⁻¹⁹ C, của electron là −1,602·10⁻¹⁹ C, viết gọn là 1+ và 1−.
@ Hoạt động 2. Ai đã tìm ra?
% Thomson | Rutherford | Chadwick
* Phát hiện electron khi nghiên cứu tia âm cực (1897) :: Thomson
* Khám phá hạt nhân nguyên tử từ thí nghiệm bắn phá lá vàng (1911) :: Rutherford
* Phát hiện neutron khi bắn phá beryllium bằng hạt α (1932) :: Chadwick
@ Hoạt động 3. Thí nghiệm bắn phá lá vàng
Chiếu chùm hạt α (mang điện tích dương) vào một lá vàng rất mỏng.
: a) Hầu hết hạt α [[đi thẳng|bật ngược trở lại|dừng lại]], chứng tỏ nguyên tử có cấu tạo [[rỗng|đặc]].
: b) Một số ít hạt α bị lệch hướng hoặc bật lại vì gặp phần mang điện tích [[dương|âm]], có kích thước [[rất nhỏ|rất lớn]] và khối lượng lớn.
: c) Phần đó được gọi là [[hạt nhân|lớp vỏ|neutron]].
@ Hoạt động 4. Kích thước và khối lượng
: a) 1 nm = [[10|100|0,1]] Å; đường kính nguyên tử khoảng [[10⁻¹⁰|10⁻¹⁴|10⁻³]] m, đường kính hạt nhân khoảng [[10⁻¹⁴|10⁻¹⁰|10⁻⁶]] m.
: b) Đường kính nguyên tử lớn hơn đường kính hạt nhân khoảng [[10 000|10|1 000 000 000]] lần.
: c) 1 amu = [[1/12|1/16|1/2]] khối lượng một nguyên tử ¹²C ≈ 1,661·10⁻²⁷ kg.
: d) Khối lượng nguyên tử tập trung ở [[hạt nhân|lớp vỏ]] vì khối lượng electron [[rất nhỏ|rất lớn]] so với proton, neutron.
! có thể coi khối lượng nguyên tử (amu) gần bằng số proton cộng số neutron.
@@ II. Luyện tập
@ Bài 1. Đếm hạt
Nguyên tử sodium có 11 proton và 12 neutron.
: a) Số electron là [[11|12|23]], điện tích hạt nhân là [[+11|+12|−11]].
: b) Tổng số hạt p, n, e là [[34|23|22]].
: c) Khối lượng nguyên tử khoảng [[23|34|12]] amu.
: d) Số hạt mang điện nhiều hơn số hạt không mang điện là [[10|12|1]].
@w Bài 2. Bài toán tổng số hạt
Nguyên tử X có tổng số hạt p, n, e là 40, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là 12. Tìm số hạt mỗi loại.
> Gọi số p = số e = Z, số n = N.<br>2Z + N = 40 và 2Z − N = 12, suy ra 4Z = 52, Z = 13; N = 14.<br>Vậy X có 13 proton, 13 electron, 14 neutron (nhôm).
@@ III. Vận dụng
@w Bài 3. Phóng to nguyên tử
Nếu phóng đại hạt nhân thành một quả bóng có đường kính 10 cm thì đường kính nguyên tử khoảng bao nhiêu? Em rút ra nhận xét gì?
> Đường kính nguyên tử lớn gấp khoảng 10⁴ lần: 10 cm · 10⁴ = 10⁵ cm = 1 000 m = 1 km.<br>Nguyên tử có cấu tạo rỗng, hạt nhân vô cùng nhỏ so với nguyên tử.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Hạt nhân của hầu hết các nguyên tử được tạo bởi các hạt
= proton và neutron
- electron và proton
- electron và neutron
- electron, proton và neutron
> Trừ hydrogen thường (¹H) chỉ có 1 proton.
? Hạt mang điện tích âm trong nguyên tử là
= electron
- proton
- neutron
- hạt nhân
> Electron có điện tích 1−.
? Hạt không mang điện trong nguyên tử là
= neutron
- proton
- electron
- proton và electron
> Neutron trung hòa về điện.
? Trong nguyên tử, số proton luôn bằng
= số electron
- số neutron
- tổng số electron và neutron
- hiệu số neutron và electron
> Vì nguyên tử trung hòa về điện.
? Người phát hiện ra electron là
= J. J. Thomson
- E. Rutherford
- J. Chadwick
- N. Bohr
> Thomson phát hiện electron năm 1897 khi nghiên cứu sự phóng điện trong chân không.
? Khối lượng của nguyên tử tập trung chủ yếu ở
= hạt nhân
- lớp vỏ electron
- các electron lớp ngoài cùng
- khoảng trống giữa hạt nhân và lớp vỏ
> Khối lượng electron chỉ bằng khoảng 1/1 840 khối lượng proton.
? Đơn vị thường dùng để đo kích thước nguyên tử là
= nm hoặc Å
- cm
- mm
- km
> 1 nm = 10⁻⁹ m, 1 Å = 10⁻¹⁰ m.
? 1 amu có giá trị xấp xỉ
= 1,661 · 10⁻²⁷ kg
- 1,661 · 10⁻²⁴ kg
- 9,109 · 10⁻³¹ kg
- 6,022 · 10²³ kg
> 1 amu = 1,661 · 10⁻²⁷ kg = 1,661 · 10⁻²⁴ g.
? Nguyên tử oxygen có 8 proton. Số electron của nguyên tử này là
= 8
- 16
- 4
- 10
> Số electron bằng số proton.
? Trong thí nghiệm của Rutherford, hầu hết hạt α đi thẳng qua lá vàng chứng tỏ
= nguyên tử có cấu tạo rỗng
- nguyên tử là quả cầu đặc
- hạt α không có khối lượng
- electron nằm trong hạt nhân
> Hạt nhân chiếm thể tích rất nhỏ so với nguyên tử.
? Nguyên tử có 6 proton và 6 neutron thì khối lượng nguyên tử khoảng
= 12 amu
- 6 amu
- 18 amu
- 24 amu
> Khối lượng ≈ số p + số n = 12 (amu).
? Điện tích của hạt nhân nguyên tử nitrogen (7 proton, 7 neutron) là
= +7
- −7
- +14
- 0
> Chỉ proton mang điện tích dương trong hạt nhân.
? Hạt nào có khối lượng nhỏ nhất?
= Electron
- Proton
- Neutron
- Hạt nhân hydrogen
> m(e) ≈ 0,00055 amu.
? 0,1 nm bằng bao nhiêu Å?
= 1 Å
- 10 Å
- 0,1 Å
- 0,01 Å
> 1 nm = 10 Å.
? Hình vẽ mô tả nguyên tử có bao nhiêu electron? {{bohr(7, [2, 5])}}
= 7
- 2
- 5
- 14
> 2 + 5 = 7 electron, bằng điện tích hạt nhân +7.
?ds Xét nguyên tử helium có 2 proton, 2 neutron và 2 electron.
+ Điện tích hạt nhân là +2. > Có 2 proton.
- Tổng điện tích của nguyên tử là +2. > 2 proton và 2 electron trung hòa nhau, tổng bằng 0.
+ Khối lượng nguyên tử khoảng 4 amu. > 2 + 2 = 4.
- Khối lượng của 2 electron chiếm một nửa khối lượng nguyên tử. > Khối lượng electron không đáng kể.
?ds Xét các phát biểu về cấu tạo nguyên tử.
+ Proton và neutron có khối lượng gần bằng nhau. > Đều xấp xỉ 1 amu.
+ Hạt nhân có kích thước rất nhỏ so với nguyên tử. > Nhỏ hơn khoảng 10 000 lần.
- Mọi nguyên tử đều có số neutron bằng số proton. > Ví dụ Na có 11 proton, 12 neutron.
- Electron đứng yên xung quanh hạt nhân. > Electron chuyển động rất nhanh xung quanh hạt nhân.
?tl Nêu thành phần cấu tạo của nguyên tử, điện tích và khối lượng (amu) của mỗi loại hạt.
> Hạt nhân gồm proton (1+, khoảng 1 amu) và neutron (không mang điện, khoảng 1 amu). Vỏ gồm electron (1−, khoảng 0,00055 amu).
?tl Vì sao có thể coi khối lượng nguyên tử bằng khối lượng hạt nhân?
> Mỗi electron có khối lượng chỉ bằng khoảng 1/1 840 khối lượng proton hoặc neutron nên tổng khối lượng electron không đáng kể so với hạt nhân.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Nguyên tử X có 15 proton và 16 neutron. Phát biểu nào đúng?
= X có 15 electron và khối lượng khoảng 31 amu
- X có 16 electron và khối lượng khoảng 31 amu
- X có 15 electron và khối lượng khoảng 46 amu
- X có 31 electron và khối lượng khoảng 15 amu
> Số e = số p = 15; m ≈ 15 + 16 = 31 amu.
? Tổng số hạt p, n, e của nguyên tử có 17 proton và 18 neutron là
= 52
- 35
- 53
- 34
> 17 + 17 + 18 = 52.
? Nguyên tử Y có tổng số hạt là 34, số hạt mang điện nhiều hơn số hạt không mang điện là 10. Số proton của Y là
= 11
- 12
- 10
- 17
> 2Z + N = 34; 2Z − N = 10 nên Z = 11.
? Nguyên tử X có tổng số hạt là 28, trong đó số hạt không mang điện chiếm khoảng 35,7%. Số electron của X là
= 9
- 10
- 18
- 8
> N = 28 · 35,7% ≈ 10; 2Z = 18, Z = 9.
? Khối lượng của một nguyên tử carbon gồm 6 p, 6 n, 6 e (tính theo kg) gần với giá trị nào?
= 1,99 · 10⁻²⁶ kg
- 1,99 · 10⁻²³ kg
- 9,96 · 10⁻²⁷ kg
- 1,66 · 10⁻²⁷ kg
> 12 · 1,661 · 10⁻²⁷ ≈ 1,99 · 10⁻²⁶ (kg).
? Tỉ số giữa khối lượng electron và khối lượng proton xấp xỉ
= 1/1 840
- 1/184
- 1/12
- 1/1 000 000
> 0,00055 : 1 ≈ 1/1 840.
? Ion nào sau đây có số electron lớn hơn số proton?
= Ion được tạo ra khi nguyên tử nhận thêm electron
- Ion được tạo ra khi nguyên tử nhường electron
- Ion có điện tích dương
- Không ion nào
> Nhận thêm electron tạo ion âm (anion).
? Nguyên tử sodium (11 p) nhường 1 electron tạo thành ion `Na^+`. Ion này có
= 11 proton, 10 electron
- 10 proton, 11 electron
- 11 proton, 12 electron
- 10 proton, 10 electron
> Số proton không đổi, số electron giảm 1.
? Một nguyên tử có đường kính 0,2 nm, hạt nhân có đường kính 2 · 10⁻⁵ nm. Đường kính nguyên tử gấp đường kính hạt nhân
= 10 000 lần
- 1 000 lần
- 100 000 lần
- 100 lần
> 0,2 : (2 · 10⁻⁵) = 10⁴.
? Khi các hạt α bị bật ngược trở lại trong thí nghiệm của Rutherford, nguyên nhân là
= hạt α va chạm gần hoặc trực diện với hạt nhân mang điện dương
- hạt α bị electron hút lại
- hạt α va chạm với neutron nằm ở lớp vỏ
- lá vàng quá dày
> Hạt α mang điện dương bị hạt nhân vàng (điện dương, khối lượng lớn) đẩy mạnh.
? Tổng số hạt mang điện trong ion `Mg^2+` (Mg có 12 proton) là
= 22
- 24
- 26
- 20
> 12 proton + 10 electron = 22.
? Phân tử nước `H2O` gồm nguyên tử H có 1 proton, không có neutron; nguyên tử O có 8 proton, 8 neutron. Tổng số hạt p, n, e trong một phân tử là
= 28
- 18
- 20
- 10
> Proton: 10; electron: 10; neutron: 8. Tổng 28.
?ds Nguyên tử X có tổng số hạt là 46, số hạt không mang điện bằng 8/15 số hạt mang điện.
+ Số hạt mang điện là 30. > Gọi số hạt mang điện là a: a + 8a/15 = 46, a = 30.
- X có 16 proton. > Z = 30 : 2 = 15.
+ X có 16 neutron. > 46 − 30 = 16.
- Khối lượng nguyên tử X khoảng 46 amu. > 15 + 16 = 31 (amu).
?ds Một nguyên tử có bán kính khoảng 0,1 nm.
+ Đường kính nguyên tử khoảng 2 Å. > 0,2 nm = 2 Å.
- Nếu xếp 5 triệu nguyên tử này thẳng hàng, sát nhau thì dài 1 cm. > 5 · 10⁶ · 0,2 nm = 10⁶ nm = 1 mm.
+ Bán kính này bằng 10⁻¹⁰ m. > 0,1 · 10⁻⁹ m.
- Hạt nhân của nguyên tử này có đường kính khoảng 0,01 nm. > Nhỏ hơn 10 000 lần: khoảng 2 · 10⁻⁵ nm.
?so Nguyên tử aluminium có 13 proton và 14 neutron. Tính tổng số hạt p, n, e. | 40 |
> 13 · 2 + 14 = 40.
?so Nguyên tử X có tổng số hạt 58, số proton kém số neutron 1 hạt. Tính số proton của X. | 19 |
> 2Z + Z + 1 = 58 nên 3Z = 57, Z = 19.
?so Nguyên tử Y có tổng số hạt là 115, số hạt mang điện nhiều hơn số hạt không mang điện là 25. Tính số neutron của Y. | 45 |
> 2Z + N = 115; 2Z − N = 25 nên 2N = 90, N = 45.
?so Cần bao nhiêu electron để tổng khối lượng xấp xỉ bằng một proton? Cho m(p) = 1 amu, m(e) = 0,0005 amu (làm tròn số liệu). | 2000 |
> 1 : 0,0005 = 2 000.
?tl Nguyên tử iron có 26 proton và 30 neutron. a) Tính tổng số hạt. b) Tính khối lượng nguyên tử theo amu và theo gam.
> a) 26 · 2 + 30 = 82 hạt.<br>b) m ≈ 26 + 30 = 56 (amu) ≈ 56 · 1,661 · 10⁻²⁴ ≈ 9,30 · 10⁻²³ (g).
?tl Tổng số hạt trong nguyên tử X là 82, số hạt mang điện nhiều hơn số hạt không mang điện là 22. Tìm số p, n, e.
> 2Z + N = 82; 2Z − N = 22 nên 4Z = 104, Z = 26; N = 30.<br>X có 26 proton, 26 electron, 30 neutron (iron).
# nc | Bài tập vận dụng | Nâng cao | 40
? Phân tử `XY2` có tổng số hạt mang điện là 76, số hạt mang điện của X ít hơn tổng số hạt mang điện của hai nguyên tử Y là 52. Số proton của X và Y lần lượt là
= 6 và 16
- 16 và 6
- 12 và 13
- 8 và 15
> 2Z(X) + 4Z(Y) = 76 và 4Z(Y) − 2Z(X) = 52 nên Z(Y) = 128 : 8 = 16; Z(X) = (76 − 64) : 2 = 6. Đó là `CS2`.
? Hợp chất `M2X` có tổng số hạt là 140, số hạt mang điện nhiều hơn số hạt không mang điện là 44. Tổng số proton trong `M2X` là
= 46
- 48
- 92
- 44
> 2P + N = 140; 2P − N = 44 nên 4P = 184, P = 46.
? Khối lượng riêng của hạt nhân rất lớn vì
= khối lượng nguyên tử tập trung trong một thể tích cực nhỏ
- hạt nhân chứa nhiều electron
- hạt nhân có điện tích dương lớn
- neutron nặng hơn proton rất nhiều
> Hạt nhân chứa gần như toàn bộ khối lượng nhưng thể tích chỉ bằng khoảng 10⁻¹² thể tích nguyên tử.
? Nguyên tử X có tổng số hạt là 13. Số proton của X là
= 4
- 5
- 3
- 6
> Với các nguyên tử bền: 1 ≤ N : Z ≤ 1,5 nên 13 : 3,5 ≤ Z ≤ 13 : 3, tức 3,7 ≤ Z ≤ 4,33. Z = 4.
?ds Coi nguyên tử và hạt nhân là hình cầu. Nguyên tử zinc có bán kính 0,135 nm, khối lượng 65 amu.
+ Khối lượng nguyên tử khoảng 1,08 · 10⁻²² g. > 65 · 1,661 · 10⁻²⁴ ≈ 1,08 · 10⁻²² (g).
+ Thể tích nguyên tử khoảng 1,03 · 10⁻²³ cm³. > 4/3 · 3,14 · (1,35 · 10⁻⁸)³ ≈ 1,03 · 10⁻²³ (cm³).
- Khối lượng riêng của nguyên tử zinc khoảng 1,05 g/cm³. > 1,08 · 10⁻²² : 1,03 · 10⁻²³ ≈ 10,5 (g/cm³).
- Khối lượng riêng của hạt nhân zinc nhỏ hơn của nguyên tử. > Hạt nhân có thể tích nhỏ hơn rất nhiều nên khối lượng riêng lớn hơn rất nhiều.
?so Tổng số hạt p, n, e trong hai nguyên tử X và Y là 142, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là 42. Số hạt mang điện của Y nhiều hơn của X là 12. Tính số proton của X. | 20 |
> 2(Zx + Zy) + N = 142; 2(Zx + Zy) − N = 42 nên Zx + Zy = 46. 2Zy − 2Zx = 12 nên Zy − Zx = 6. Zx = 20; Zy = 26.
?so Một hạt bụi carbon có khối lượng 1,2 · 10⁻⁹ g. Hạt bụi chứa số nguyên tử carbon bằng a · 10¹³. Tính a, biết khối lượng một nguyên tử C là 2 · 10⁻²³ g. | 6 |
> 1,2 · 10⁻⁹ : (2 · 10⁻²³) = 6 · 10¹³ nên a = 6.
?tl Vì sao Rutherford dùng lá vàng rất mỏng trong thí nghiệm? Nếu nguyên tử là quả cầu đặc mang điện dương đều như mô hình “bánh pudding” thì kết quả thí nghiệm sẽ thế nào?
> Vàng dễ dát rất mỏng nên hạt α chỉ đi qua một số ít lớp nguyên tử, dễ quan sát đường đi của từng hạt.<br>Nếu điện tích dương phân bố đều thì lực đẩy lên hạt α rất yếu, tất cả hạt α sẽ đi qua gần như thẳng, không có hạt nào bị bật ngược lại. Thực tế có hạt bật lại nên mô hình đó không phù hợp.
?tl Phân tử `MX3` có tổng số hạt p, n, e là 196, số hạt mang điện nhiều hơn số hạt không mang điện là 60. Số hạt mang điện trong nguyên tử X nhiều hơn trong nguyên tử M là 8. Tìm số proton của M và X.
> 2P + N = 196; 2P − N = 60 nên P = 64: Z(M) + 3Z(X) = 64.<br>2Z(X) − 2Z(M) = 8 nên Z(X) − Z(M) = 4.<br>Giải ra Z(M) = 13 (Al), Z(X) = 17 (Cl).
""")
