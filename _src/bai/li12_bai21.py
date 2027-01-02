from li12 import bai
B = bai(21, "Cấu trúc hạt nhân", "⚛️", """
🎯 | Thí nghiệm tán xạ α | Rutherford phát hiện hạt nhân nguyên tử
⚛️ | Cấu tạo hạt nhân | Proton và neutron, kí hiệu hạt nhân
🔢 | Đồng vị | Cùng số proton, khác số neutron
📏 | Kích thước, khối lượng | R = 1,2·10⁻¹⁵·A^(1/3) m, đơn vị amu
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thí nghiệm tán xạ hạt α
Rutherford cùng cộng sự bắn chùm hạt α vào một lá vàng rất mỏng.
: a) Hầu hết các hạt α [[đi thẳng|bị bật ngược lại|dừng lại trong lá vàng]], chứng tỏ phần lớn thể tích nguyên tử là [[khoảng trống|vật chất đặc]].
: b) Một số ít hạt bị lệch hướng, một số rất ít bị bật ngược lại, chứng tỏ trong nguyên tử có một vùng rất nhỏ mang điện [[dương|âm]] và tập trung [[gần như toàn bộ khối lượng|rất ít khối lượng]] nguyên tử.
: c) Vùng đó gọi là [[hạt nhân|electron|neutron]]. Hạt α bị lệch là do lực [[đẩy tĩnh điện|hút tĩnh điện|từ]] giữa nó và vùng này.
@ Hoạt động 2. Cấu tạo hạt nhân
{{nguyen_tu(3, 4)}}
: a) Hạt nhân được tạo thành từ hai loại hạt là [[proton và neutron|proton và electron|neutron và electron]], gọi chung là [[nucleon|ion|đồng vị]].
: b) Proton mang điện tích [[+e|−e|bằng 0]], neutron có điện tích [[bằng 0|+e|−e]].
: c) Hình vẽ nguyên tử lithium có [[3|4|7]] proton, [[4|3|7]] neutron, số khối A = [[7|3|4]].
: d) Kí hiệu hạt nhân gồm: số khối A ghi ở [[phía trên|phía dưới]], số hiệu nguyên tử Z ghi ở [[phía dưới|phía trên]], bên trái kí hiệu nguyên tố.
! A = Z + N, với Z là số proton, N là số neutron.
@ Hoạt động 3. Đồng vị
: a) Các đồng vị của cùng một nguyên tố có cùng số [[proton|neutron|nucleon]] nhưng khác số [[neutron|proton|electron]].
: b) Hydrogen có ba đồng vị: ¹H (protium), ²H ([[deuterium|tritium|helium]]), ³H ([[tritium|deuterium|helium]]).
: c) Các đồng vị của cùng nguyên tố có tính chất hóa học [[giống nhau|khác hẳn nhau]] vì có cùng số [[electron|neutron]].
@ Hoạt động 4. Kích thước và khối lượng
: a) Bán kính hạt nhân cỡ [[10⁻¹⁵ m|10⁻¹⁰ m|10⁻⁶ m]], bán kính nguyên tử cỡ [[10⁻¹⁰ m|10⁻¹⁵ m|10⁻⁶ m]].
: b) Công thức gần đúng R = 1,2·10⁻¹⁵·A^(1/3) m. Với A = 27 thì R ≈ [[3,6·10⁻¹⁵ m|32,4·10⁻¹⁵ m|1,2·10⁻¹⁵ m]]. ## abs(1.2*27**(1/3)-3.6)<1e-9
: c) 1 amu bằng 1/12 khối lượng nguyên tử [[¹²C|¹H|¹⁶O]], khoảng [[1,66·10⁻²⁷ kg|9,1·10⁻³¹ kg|1,6·10⁻¹⁹ kg]].
: d) Hạt nhân có số khối A có khối lượng gần bằng [[A (amu)|Z (amu)|N (amu)]].
@@ II. Vận dụng
@w Hoạt động 5. Khối lượng riêng của hạt nhân
Chứng minh rằng mọi hạt nhân có khối lượng riêng gần bằng nhau và ước lượng giá trị đó.
> Khối lượng hạt nhân m ≈ A·1,66·10⁻²⁷ kg. Thể tích $V=\dfrac43\pi R^3=\dfrac43\pi(1,2\cdot10^{-15})^3A$. Khối lượng riêng $D=\dfrac mV=\dfrac{1,66\cdot10^{-27}}{\frac43\pi(1,2\cdot10^{-15})^3}\approx2,3\cdot10^{17}$ kg/m³, không phụ thuộc A nên mọi hạt nhân có khối lượng riêng gần bằng nhau, lớn hơn khối lượng riêng của nước khoảng 2,3·10¹⁴ lần.
@w Hoạt động 6. Khối lượng nguyên tử trung bình
Chlorine có hai đồng vị bền: ³⁵Cl (khối lượng 34,97 amu, chiếm 75,8%) và ³⁷Cl (36,97 amu, chiếm 24,2%). Tính khối lượng nguyên tử trung bình của chlorine.
> m = 0,758 · 34,97 + 0,242 · 36,97 ≈ 26,51 + 8,95 = 35,45 amu, đúng với giá trị 35,5 thường dùng trong bảng tuần hoàn.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Trong thí nghiệm tán xạ hạt α của Rutherford, hiện tượng một số rất ít hạt α bị bật ngược trở lại chứng tỏ
= trong nguyên tử có hạt nhân rất nhỏ, mang điện dương, chứa gần như toàn bộ khối lượng.
- điện tích dương phân bố đều trong toàn bộ nguyên tử.
- nguyên tử là một khối đặc.
- electron có khối lượng lớn hơn hạt α.
> Chỉ khi gặp vùng rất nhỏ mang điện dương và nặng thì hạt α mới bị bật ngược.
? Hạt nhân nguyên tử được cấu tạo từ
= proton và neutron.
- proton và electron.
- neutron và electron.
- proton, neutron và electron.
> Hai loại hạt này gọi chung là nucleon.
? Hạt nhân $_{11}^{23}\text{Na}$ có
= 11 proton và 12 neutron.
- 12 proton và 11 neutron.
- 11 proton và 23 neutron.
- 23 proton và 11 neutron.
> Z = 11, N = 23 − 11 = 12.
? Số nucleon trong hạt nhân $_{13}^{27}\text{Al}$ là
= 27.
- 13.
- 14.
- 40.
> Số nucleon bằng số khối A.
? Các đồng vị của cùng một nguyên tố hóa học có cùng
= số proton.
- số neutron.
- số nucleon.
- khối lượng nguyên tử.
> Cùng Z, khác N nên khác A.
? Cặp hạt nhân nào sau đây là đồng vị của nhau?
= $_{6}^{12}\text{C}$ và $_{6}^{14}\text{C}$.
- $_{6}^{14}\text{C}$ và $_{7}^{14}\text{N}$.
- $_{1}^{3}\text{H}$ và $_{2}^{3}\text{He}$.
- $_{8}^{16}\text{O}$ và $_{7}^{15}\text{N}$.
> Hai hạt nhân đồng vị có cùng Z.
? Kí hiệu hạt nhân của nguyên tử có 8 proton và 9 neutron là
= $_{8}^{17}\text{O}$.
- $_{9}^{17}\text{O}$.
- $_{8}^{9}\text{O}$.
- $_{9}^{8}\text{O}$.
> Z = 8, A = 8 + 9 = 17.
? Bán kính hạt nhân có cỡ
= 10⁻¹⁵ m.
- 10⁻¹⁰ m.
- 10⁻¹⁹ m.
- 10⁻⁶ m.
> Nhỏ hơn bán kính nguyên tử (cỡ 10⁻¹⁰ m) khoảng 10⁴ đến 10⁵ lần.
? Đơn vị khối lượng nguyên tử (amu) bằng
= 1/12 khối lượng của một nguyên tử $_{6}^{12}\text{C}$.
- khối lượng của một nguyên tử $_{6}^{12}\text{C}$.
- khối lượng của một electron.
- 1/16 khối lượng của một nguyên tử $_{8}^{17}\text{O}$.
> 1 amu ≈ 1,66·10⁻²⁷ kg.
? So với khối lượng proton, khối lượng neutron
= lớn hơn một chút.
- nhỏ hơn rất nhiều.
- lớn gấp đôi.
- bằng 0.
> mₙ ≈ 1,00866 amu, mₚ ≈ 1,00728 amu.
? Điện tích của hạt nhân $_{26}^{56}\text{Fe}$ là
= +26e.
- +56e.
- +30e.
- −26e.
> Chỉ proton mang điện, mỗi proton có điện tích +e.
? Nguyên tử trung hòa về điện có Z proton thì số electron ở lớp vỏ là
= Z.
- A.
- A − Z.
- 2Z.
> Tổng điện tích bằng 0 nên số electron bằng số proton.
? Hạt nhân tritium $_{1}^{3}\text{H}$ có
= 1 proton và 2 neutron.
- 2 proton và 1 neutron.
- 3 proton.
- 1 proton và 3 neutron.
> N = 3 − 1 = 2.
? Lực giữ các nucleon liên kết với nhau trong hạt nhân là
= lực hạt nhân (tương tác mạnh).
- lực tĩnh điện.
- lực hấp dẫn.
- lực từ.
> Lực hạt nhân rất mạnh nhưng chỉ tác dụng trong phạm vi kích thước hạt nhân.
?ds Xét hạt nhân uranium $_{92}^{235}\text{U}$ và $_{92}^{238}\text{U}$.
+ Hai hạt nhân là đồng vị của nhau. > Cùng Z = 92.
+ $_{92}^{238}\text{U}$ có nhiều hơn 3 neutron. > 146 so với 143. ## (238-92)-(235-92)==3
- Hai hạt nhân có số nucleon bằng nhau. > Số nucleon là 235 và 238.
- Hai nguyên tử tương ứng có tính chất hóa học khác hẳn nhau. > Cùng số electron nên tính chất hóa học giống nhau.
?ds Thí nghiệm tán xạ hạt α lên lá vàng mỏng.
+ Phần lớn hạt α đi thẳng qua lá vàng. > Nguyên tử có cấu tạo gần như rỗng.
- Hạt α bị lệch chủ yếu do va chạm với electron. > Electron quá nhẹ so với hạt α, hạt α bị lệch do lực đẩy của hạt nhân.
+ Hạt α đi càng gần hạt nhân thì bị lệch càng nhiều. > Lực đẩy tĩnh điện càng lớn khi khoảng cách càng nhỏ.
- Kết quả thí nghiệm chứng tỏ hạt nhân mang điện âm. > Hạt α mang điện dương bị đẩy nên hạt nhân mang điện dương.
?ds Xét kích thước và khối lượng hạt nhân, R = 1,2·10⁻¹⁵·A^(1/3) m.
+ Hạt nhân có số khối càng lớn thì bán kính càng lớn. > R tăng theo căn bậc ba của A.
- Số khối tăng 8 lần thì bán kính tăng 8 lần. > Bán kính tăng 2 lần. ## 8**(1/3)>7
+ Thể tích hạt nhân tỉ lệ thuận với số khối. > V tỉ lệ với R³, tức là tỉ lệ với A.
- Khối lượng electron chiếm phần lớn khối lượng nguyên tử. > Khối lượng tập trung ở hạt nhân.
?tl Mô tả thí nghiệm tán xạ hạt α và rút ra kết luận về cấu trúc nguyên tử.
> Chùm hạt α được bắn vào lá vàng rất mỏng, xung quanh đặt màn huỳnh quang để đếm số hạt bay theo các hướng. Kết quả: hầu hết hạt α đi thẳng, một số bị lệch, rất ít hạt bật ngược lại. Kết luận: nguyên tử có cấu tạo rỗng; ở giữa có hạt nhân rất nhỏ mang điện tích dương, tập trung gần như toàn bộ khối lượng; electron chuyển động quanh hạt nhân.
?tl Đồng vị là gì? Cho ví dụ hai đồng vị của carbon và nêu số proton, neutron của mỗi đồng vị.
> Đồng vị là các nguyên tử mà hạt nhân có cùng số proton nhưng khác số neutron. Ví dụ $_{6}^{12}\text{C}$ có 6 proton, 6 neutron; $_{6}^{14}\text{C}$ có 6 proton, 8 neutron.
# lt | Luyện tập: cấu tạo, số hạt, kích thước | Trung bình | 40
? Hạt nhân X có 20 proton và số neutron bằng số proton. Kí hiệu của X là
= $_{20}^{40}\text{Ca}$.
- $_{40}^{20}\text{Ca}$.
- $_{20}^{20}\text{Ca}$.
- $_{40}^{80}\text{Zr}$.
> A = 20 + 20 = 40.
? Bán kính hạt nhân $_{29}^{64}\text{Cu}$ theo công thức R = 1,2·10⁻¹⁵·A^(1/3) m là
= 4,8·10⁻¹⁵ m. ## 1.2e-15*64**(1/3)
- 7,68·10⁻¹⁴ m.
- 1,2·10⁻¹⁵ m.
- 3,7·10⁻¹⁵ m.
> $\sqrt[3]{64}=4$ nên R = 1,2·10⁻¹⁵ · 4 = 4,8·10⁻¹⁵ m.
? Tỉ số bán kính hạt nhân $_{13}^{27}\text{Al}$ và bán kính hạt nhân $_{29}^{64}\text{Cu}$ là
= 0,75. ## 3/4
- 0,42.
- 1,33.
- 0,45.
> $\sqrt[3]{27/64}=\dfrac34$.
? Số nguyên tử trong 6 g carbon $_{6}^{12}\text{C}$ là (N_A = 6,02·10²³ mol⁻¹)
= 3,01·10²³. ## 6/12*6.02e23
- 6,02·10²³.
- 1,2·10²⁴.
- 3,61·10²⁴.
> N = (6/12) · 6,02·10²³.
? Số neutron có trong 23,8 g $_{92}^{238}\text{U}$ khoảng (N_A = 6,02·10²³ mol⁻¹)
= 8,79·10²⁴. ## 23.8/238*6.02e23*146
- 6,02·10²².
- 5,54·10²⁴.
- 1,43·10²⁵.
> Số hạt nhân: 0,1 · 6,02·10²³ = 6,02·10²². Mỗi hạt có 146 neutron.
? Số proton trong 16 g khí oxygen $_{8}^{16}\text{O}$ là
= 4,82·10²⁴. ## 6.02e23*8
- 6,02·10²³.
- 9,63·10²⁴.
- 7,5·10²².
> 16 g ứng với 1 mol nguyên tử O, mỗi nguyên tử 8 proton: 8 · 6,02·10²³ ≈ 4,82·10²⁴.
? Hai hạt nhân A₁, A₂ có bán kính hơn kém nhau 2 lần (R₁ = 2R₂). Tỉ số số khối A₁/A₂ là
= 8.
- 2.
- 4.
- 6.
> A tỉ lệ với R³ nên tỉ số là 2³ = 8.
? Khối lượng hạt nhân $_{2}^{4}\text{He}$ là 4,0015 amu. Tính theo kilôgam, khối lượng này khoảng
= 6,64·10⁻²⁷ kg. ## 4.0015*1.66e-27
- 1,66·10⁻²⁷ kg.
- 2,41·10⁻²⁷ kg.
- 6,64·10⁻²⁴ kg.
> 4,0015 · 1,66·10⁻²⁷ ≈ 6,64·10⁻²⁷ kg.
? Ion $_{20}^{40}\text{Ca}^{2+}$ có tổng số proton, neutron, electron là
= 58. ## 20+20+18
- 60.
- 62.
- 40.
> 20 proton, 20 neutron, 18 electron.
? Nguyên tố boron có hai đồng vị $^{10}\text{B}$ (10,013 amu) và $^{11}\text{B}$ (11,009 amu), khối lượng trung bình 10,811 amu. Phần trăm số nguyên tử $^{10}\text{B}$ khoảng
= 19,9%. ## (11.009-10.811)/(11.009-10.013)*100
- 80,1%.
- 50%.
- 18,0%.
> x · 10,013 + (1 − x) · 11,009 = 10,811 nên x = 0,198 : 0,996 ≈ 0,199.
? Nếu phóng to hạt nhân (bán kính 10⁻¹⁵ m) thành quả bóng bán kính 10 cm thì nguyên tử (bán kính 10⁻¹⁰ m) sẽ có bán kính
= 10 km. ## .1*1e5/1000
- 1 km.
- 100 m.
- 100 km.
> Nguyên tử lớn hơn hạt nhân 10⁵ lần: 0,1 m · 10⁵ = 10⁴ m = 10 km.
? Hạt nhân nào sau đây có số neutron bằng số neutron của $_{6}^{14}\text{C}$?
= $_{8}^{16}\text{O}$.
- $_{7}^{14}\text{N}$.
- $_{6}^{12}\text{C}$.
- $_{5}^{11}\text{B}$.
> ¹⁴C có 8 neutron; ¹⁶O có 16 − 8 = 8 neutron.
?ds Xét hạt nhân $_{82}^{208}\text{Pb}$.
+ Hạt nhân có 126 neutron. > 208 − 82. ## 208-82==126
+ Điện tích hạt nhân khoảng 1,31·10⁻¹⁷ C. > 82 · 1,6·10⁻¹⁹. ## abs(82*1.6e-19-1.312e-17)<1e-19
- Bán kính hạt nhân khoảng 2,5·10⁻¹³ m. > R = 1,2·10⁻¹⁵ · 5,92 ≈ 7,1·10⁻¹⁵ m. ## 1.2e-15*208**(1/3)>1e-13
- Nguyên tử chì trung hòa có 126 electron. > Có 82 electron.
?ds Oxygen trong tự nhiên gồm ba đồng vị $^{16}\text{O}$ (99,76%), $^{17}\text{O}$ (0,04%), $^{18}\text{O}$ (0,20%).
+ Cả ba đồng vị đều có 8 proton. > Cùng là nguyên tố oxygen.
+ Số neutron lần lượt là 8, 9 và 10. > N = A − 8.
- Khối lượng nguyên tử trung bình của oxygen khoảng 17 amu. > Khoảng 16,004 amu vì hầu hết là ¹⁶O. ## .9976*16+.0004*17+.002*18>16.5
- Phân tử nước tạo từ ¹⁸O không có tính chất hóa học của nước. > Tính chất hóa học như nhau.
?ds Một mẫu chứa 1 g $_{53}^{127}\text{I}$, N_A = 6,02·10²³ mol⁻¹.
+ Số hạt nhân trong mẫu khoảng 4,74·10²¹. > 6,02·10²³ : 127. ## abs(6.02e23/127-4.74e21)<1e19
+ Mỗi hạt nhân có 74 neutron. > 127 − 53. ## 127-53==74
- Tổng số proton trong mẫu khoảng 6,02·10²³. > 53 · 4,74·10²¹ ≈ 2,51·10²³. ## 53*6.02e23/127>5e23
+ Tổng số nucleon trong mẫu khoảng 6,02·10²³. > 127 · 4,74·10²¹, tức là cứ 1 g vật chất có khoảng N_A nucleon. ## abs(127*6.02e23/127-6.02e23)<1e20
?so Hạt nhân $_{47}^{107}\text{Ag}$ có bao nhiêu neutron? | 107-47 | neutron
> N = 107 − 47 = 60.
?so Một hạt nhân có bán kính 6·10⁻¹⁵ m. Dùng công thức R = 1,2·10⁻¹⁵·A^(1/3) m, số khối của hạt nhân bằng bao nhiêu? | 125 |
> A^(1/3) = 6 : 1,2 = 5 nên A = 125.
?so Đồng trong tự nhiên gồm $^{63}\text{Cu}$ (62,93 amu, 69,15%) và $^{65}\text{Cu}$ (64,93 amu, 30,85%). Khối lượng nguyên tử trung bình bằng bao nhiêu amu (làm tròn đến hàng phần trăm)? | round(.6915*62.93+.3085*64.93,2) | amu
> 0,6915 · 62,93 + 0,3085 · 64,93 ≈ 43,516 + 20,031 ≈ 63,55 amu.
?so Số neutron trong 1 mol $_{3}^{7}\text{Li}$ bằng x·10²⁴. Tìm x (làm tròn đến hàng phần trăm), N_A = 6,02·10²³ mol⁻¹. | round(4*.602,2) |
> Mỗi hạt nhân có 4 neutron: 4 · 6,02·10²³ = 2,408·10²⁴, x ≈ 2,41.
# vd | Vận dụng, nâng cao | Nâng cao | 30
? Sao neutron có khối lượng riêng cỡ khối lượng riêng hạt nhân, 2,3·10¹⁷ kg/m³. Khối lượng của 1 cm³ chất này khoảng
= 2,3·10¹¹ kg. ## 2.3e17*1e-6
- 2,3·10¹⁵ kg.
- 2,3·10⁸ kg.
- 2,3·10¹⁴ kg.
> 1 cm³ = 10⁻⁶ m³, nên m = 2,3·10¹⁷ · 10⁻⁶ = 2,3·10¹¹ kg, khoảng 230 triệu tấn.
? Hạt α (điện tích +2e) có động năng 5 MeV bay thẳng vào hạt nhân vàng (Z = 79). Lấy ke² = 1,44 MeV·fm (1 fm = 10⁻¹⁵ m), coi hạt nhân vàng đứng yên. Khoảng cách gần nhất khoảng
= 45,5 fm. ## 2*79*1.44/5
- 7 fm.
- 22,8 fm.
- 91 fm.
> Động năng chuyển hết thành thế năng: $\dfrac{k\cdot2e\cdot79e}{r}=5$ MeV nên r = 158 · 1,44 : 5 ≈ 45,5 fm, lớn hơn bán kính hạt nhân vàng (khoảng 7 fm).
? Dùng máy quang phổ khối, các ion cùng điện tích, cùng tốc độ của hai đồng vị bay vào từ trường đều sẽ chuyển động trên các cung tròn bán kính khác nhau là do khác nhau về
= khối lượng.
- điện tích.
- số proton.
- số electron.
> Bán kính quỹ đạo tỉ lệ với khối lượng khi điện tích, tốc độ và cảm ứng từ như nhau.
? Nước nặng D₂O khác nước thường H₂O ở chỗ
= hydrogen được thay bằng đồng vị deuterium $_{1}^{2}\text{H}$.
- có thêm một nguyên tử oxygen.
- có nhiều muối khoáng hơn.
- hydrogen được thay bằng helium.
> Deuterium nặng gấp đôi hydrogen thường nên phân tử D₂O nặng hơn (20 amu so với 18 amu).
?ds Chlorine có khối lượng nguyên tử trung bình 35,45 amu, gồm $^{35}\text{Cl}$ (34,97 amu) và $^{37}\text{Cl}$ (36,97 amu).
+ Tỉ lệ số nguyên tử ³⁵Cl khoảng 76%. > (36,97 − 35,45) : 2 = 0,76. ## abs((36.97-35.45)/2-.76)<1e-9
+ Trong 1000 nguyên tử chlorine có khoảng 240 nguyên tử ³⁷Cl. > 24%. ## abs((35.45-34.97)/2*1000-240)<1e-6
- Hạt nhân ³⁷Cl có nhiều hơn ³⁵Cl hai proton. > Nhiều hơn hai neutron.
+ Phân tử Cl₂ có thể có ba giá trị khối lượng khác nhau. > ³⁵Cl³⁵Cl, ³⁵Cl³⁷Cl, ³⁷Cl³⁷Cl.
?ds Xét mô hình nguyên tử vàng $_{79}^{197}\text{Au}$, bán kính nguyên tử 1,4·10⁻¹⁰ m.
+ Bán kính hạt nhân khoảng 7·10⁻¹⁵ m. > 1,2·10⁻¹⁵ · 5,82. ## abs(1.2*197**(1/3)-7)<.05
+ Bán kính nguyên tử lớn hơn bán kính hạt nhân khoảng 20 000 lần. > 1,4·10⁻¹⁰ : 7·10⁻¹⁵. ## abs(1.4e-10/7e-15-2e4)<1
- Thể tích hạt nhân chiếm khoảng 1/20 000 thể tích nguyên tử. > Tỉ lệ thể tích là lập phương tỉ lệ bán kính, khoảng 1/(8·10¹²).
- Khối lượng hạt nhân chiếm khoảng một nửa khối lượng nguyên tử. > Chiếm hơn 99,9%.
?so Tổng số hạt proton, neutron, electron trong một nguyên tử là 82, số hạt mang điện nhiều hơn số hạt không mang điện là 22. Số khối A bằng bao nhiêu? | 56 |
> 2Z + N = 82; 2Z − N = 22 nên Z = 26, N = 30, A = 56 (sắt).
?so Hạt nhân X có khối lượng 3,32·10⁻²⁶ kg. Số khối của X gần bằng bao nhiêu? Lấy 1 amu = 1,66·10⁻²⁷ kg. | 20 |
> A ≈ 3,32·10⁻²⁶ : 1,66·10⁻²⁷ = 20.
?so Hai hạt nhân có tỉ số số khối 125 : 27. Tỉ số bán kính của chúng bằng bao nhiêu (làm tròn đến hàng phần trăm)? | round(5/3,2) |
> Tỉ số bán kính bằng căn bậc ba của tỉ số số khối: 5 : 3 ≈ 1,67.
?tl Mẫu nguyên tử của Thomson ("bánh mì nho") coi điện tích dương phân bố đều trong toàn nguyên tử. Giải thích vì sao mẫu này không giải thích được kết quả thí nghiệm tán xạ hạt α.
> Nếu điện tích dương phân bố đều trong cả nguyên tử thì điện trường trong nguyên tử yếu, hạt α có động năng lớn chỉ bị lệch góc rất nhỏ, không thể bật ngược lại. Thực tế có một số hạt α bị lệch góc lớn hơn 90°. Điều này chỉ xảy ra khi điện tích dương và khối lượng tập trung trong vùng rất nhỏ (hạt nhân), nơi hạt α đến gần chịu lực đẩy rất lớn.
?tl Tính số proton, neutron, electron trong 9 g nước H₂O (chỉ gồm $^{1}\text{H}$ và $^{16}\text{O}$). Lấy N_A = 6,02·10²³ mol⁻¹.
> Số phân tử: 9/18 · 6,02·10²³ = 3,01·10²³. Mỗi phân tử có 1 + 1 + 8 = 10 proton, 8 neutron, 10 electron. Số proton = số electron = 3,01·10²⁴; số neutron = 2,408·10²⁴.
""")
