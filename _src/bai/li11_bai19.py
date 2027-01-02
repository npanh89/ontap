from ly11 import bai
B = bai(19, "Thế năng điện", "⛰️", """
🛤️ | Công của lực điện | Không phụ thuộc hình dạng đường đi
⛰️ | Thế năng điện | Giống thế năng trọng trường
🔁 | Liên hệ | Công của lực điện bằng độ giảm thế năng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Công của lực điện trong điện trường đều
{{ban(M1="M",N1="N")}}
Điện tích q > 0 dịch chuyển từ M đến N dọc theo đường sức trong điện trường đều E.
: a) Lực điện F = qE có chiều [[từ M đến N|từ N đến M]].
: b) Công của lực điện: A = [[qEd|qE/d|Ed/q|qd/E]], với d là [[độ dài hình chiếu của đường đi trên phương đường sức|độ dài của đường đi|khoảng cách giữa hai bản]].
: c) Nếu dịch chuyển theo đường cong bất kì từ M đến N thì công của lực điện [[không thay đổi|lớn hơn|nhỏ hơn]].
: d) Điện tích dịch chuyển vuông góc với đường sức thì công của lực điện bằng [[0|qEd|−qEd]].
! công của lực điện chỉ phụ thuộc vị trí điểm đầu và điểm cuối, nên điện trường tĩnh là trường thế.
@ Hoạt động 2. So sánh với trọng trường
% Lực thế | mgh | qEd | Bằng 0
* Lực điện và trọng lực đều là :: Lực thế
* Thế năng trọng trường của vật ở độ cao h :: mgh
* Thế năng của điện tích dương q cách bản âm một khoảng d :: qEd
* Công của lực điện khi điện tích đi theo đường khép kín :: Bằng 0
@ Hoạt động 3. Thế năng điện
: a) Thế năng của điện tích trong điện trường đặc trưng cho khả năng [[sinh công của điện trường khi đặt điện tích tại điểm xét|sinh nhiệt của điện tích|chuyển động đều của điện tích]].
: b) Trong điện trường đều, chọn mốc thế năng ở bản âm: W<sub>M</sub> = [[qEd|qE/d|Ed]].
: c) Với điện trường bất kì, chọn mốc ở vô cực: W<sub>M</sub> = A<sub>M∞</sub>, là công của lực điện khi dịch chuyển q từ M ra [[vô cực|bản âm|điểm gần nhất]].
: d) Thế năng [[tỉ lệ thuận|tỉ lệ nghịch]] với điện tích q, đơn vị là [[jun (J)|vôn (V)|V/m]].
@ Hoạt động 4. Công và độ giảm thế năng
$A_{MN} = W_M - W_N$
: a) Lực điện sinh công dương thì thế năng điện [[giảm|tăng|không đổi]].
: b) Thả tự do một điện tích từ nghỉ trong điện trường, nó chuyển động theo chiều làm thế năng của nó [[giảm|tăng]].
: c) W<sub>M</sub> = 5 J, W<sub>N</sub> = 2 J thì A<sub>MN</sub> = [[3 J|−3 J|7 J]].
@@ II. Luyện tập
@ Bài 1. Dấu của công
Điện trường đều hướng từ trái sang phải. Chọn dấu của công lực điện.
% A > 0 | A < 0 | A = 0
* q > 0 dịch chuyển sang phải :: A > 0
* q < 0 dịch chuyển sang phải :: A < 0
* q > 0 dịch chuyển thẳng lên trên :: A = 0
* q < 0 dịch chuyển sang trái :: A > 0
@ Bài 2. Tính công theo từng bước
Điện tích q = 4·10⁻⁸ C dịch chuyển trong điện trường đều E = 1000 V/m theo đường gấp khúc ABC. AB = 20 cm hợp với đường sức góc 60°, BC = 40 cm hợp với đường sức góc 120°.
~ gan(4e-8*1000*.1, 4e-6) and gan(4e-8*1000*-.2, -8e-6)
: a) Hình chiếu của AB lên đường sức: 20·cos60° = [[10 cm|17,3 cm|20 cm]], A<sub>AB</sub> = [[4·10⁻⁶ J|8·10⁻⁶ J|4·10⁻⁴ J]].
: b) Hình chiếu của BC lên đường sức: 40·cos120° = [[−20 cm|20 cm|−34,6 cm]], A<sub>BC</sub> = [[−8·10⁻⁶ J|8·10⁻⁶ J|−4·10⁻⁶ J]].
: c) Công trên cả đường gấp khúc: [[−4·10⁻⁶ J|12·10⁻⁶ J|4·10⁻⁶ J]].
@w Bài 3. Trình bày lời giải
Electron dịch chuyển 1 cm dọc theo một đường sức, ngược chiều đường sức, trong điện trường đều E = 2000 V/m. Tính công của lực điện. Thế năng của electron tăng hay giảm bao nhiêu?
~ gan(e_*2000*.01, 3.2e-18)
> d = −0,01 m (ngược chiều đường sức). A = qEd = (−1,6·10⁻¹⁹)·2000·(−0,01) = 3,2·10⁻¹⁸ J.<br>A > 0 nên thế năng của electron giảm 3,2·10⁻¹⁸ J.
@@ III. Vận dụng
@w Bài 4. So sánh với leo núi
Hai bạn đi từ chân núi lên cùng một đỉnh, một bạn đi đường mòn vòng quanh, một bạn leo thẳng. Công của trọng lực trong hai trường hợp thế nào? Liên hệ với công của lực điện.
> Nếu hai bạn có cùng khối lượng thì công của trọng lực bằng nhau vì chỉ phụ thuộc độ cao đầu và cuối. Tương tự, công của lực điện chỉ phụ thuộc điểm đầu và điểm cuối, không phụ thuộc hình dạng đường đi.
@w Bài 5. Công âm
Hai điện tích dương được đưa lại gần nhau. Lực điện sinh công dương hay âm? Thế năng của hệ tăng hay giảm? Ai cung cấp năng lượng?
> Lực đẩy ngược chiều dịch chuyển nên lực điện sinh công âm, thế năng của hệ tăng. Năng lượng do ngoại lực (người hoặc máy đẩy chúng lại gần) cung cấp.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Công của lực điện trong điện trường đều khi điện tích q dịch chuyển từ M đến N là
= $A_{MN} = qEd$
- $A_{MN} = \dfrac{qE}{d}$
- $A_{MN} = qE$
- $A_{MN} = \dfrac{Ed}{q}$
> d là hình chiếu của MN lên phương đường sức (có dấu).
? Công của lực điện **không** phụ thuộc vào
= hình dạng đường đi của điện tích
- vị trí điểm đầu và điểm cuối
- độ lớn của điện tích
- cường độ điện trường
> Lực điện là lực thế.
? Trong công thức A = qEd, d là
= độ dài đại số hình chiếu của độ dịch chuyển lên phương đường sức
- độ dài đường đi của điện tích
- khoảng cách giữa hai điện tích
- khoảng cách giữa hai bản tích điện trong mọi trường hợp
> Lấy chiều dương theo chiều đường sức.
? Điện tích dịch chuyển trong điện trường theo một đường cong khép kín thì công của lực điện
= bằng 0
- luôn dương
- luôn âm
- phụ thuộc độ dài đường cong
> Điểm đầu trùng điểm cuối.
? Đơn vị của thế năng điện là
= jun
- vôn
- culông
- vôn trên mét
> Thế năng là năng lượng.
? Thế năng của điện tích q trong điện trường tỉ lệ
= thuận với q
- nghịch với q
- thuận với q²
- với khối lượng của q
> W = qEd với điện trường đều.
? Liên hệ giữa công của lực điện và thế năng điện là
= $A_{MN} = W_M - W_N$
- $A_{MN} = W_N - W_M$
- $A_{MN} = W_M + W_N$
- $A_{MN} = W_M\cdot W_N$
> Công bằng độ giảm thế năng.
? Khi lực điện sinh công âm, thế năng của điện tích
= tăng
- giảm
- không đổi
- bằng 0
> W_N = W_M − A, A âm nên tăng.
? Điện tích dương dịch chuyển dọc theo chiều đường sức thì lực điện
= sinh công dương
- sinh công âm
- không sinh công
- lúc sinh công dương, lúc sinh công âm
> Lực cùng chiều dịch chuyển.
? Điện tích dịch chuyển trong điện trường đều theo phương vuông góc với đường sức thì công của lực điện
= bằng 0
- lớn nhất
- bằng qEs
- âm
> Hình chiếu lên đường sức bằng 0.
? Điện tích 2·10⁻⁶ C dịch chuyển 5 cm dọc theo đường sức trong điện trường đều E = 4000 V/m. Công của lực điện là
= 4·10⁻⁴ J
- 4·10⁻² J
- 1,6·10⁻¹ J
- 8·10⁻³ J
~ gan(2e-6*4000*.05, 4e-4)
> A = qEd.
? Hai điểm M, N trong điện trường đều. Điện tích q đi từ M đến N theo ba đường khác nhau: thẳng, gấp khúc, nửa đường tròn. Công của lực điện
= như nhau ở cả ba đường
- lớn nhất ở đường nửa đường tròn
- lớn nhất ở đường gấp khúc
- nhỏ nhất ở đường thẳng
> Chỉ phụ thuộc điểm đầu, điểm cuối.
? Lực điện giống trọng lực ở chỗ
= đều là lực thế
- đều chỉ là lực hút
- đều phụ thuộc vào khối lượng vật
- đều phụ thuộc vào điện tích của vật
> Công không phụ thuộc đường đi.
? Thế năng của một electron tại M là −3,2·10⁻¹⁹ J, tại N là −4,8·10⁻¹⁹ J. Công của lực điện khi electron đi từ M đến N là
= 1,6·10⁻¹⁹ J
- −1,6·10⁻¹⁹ J
- −8·10⁻¹⁹ J
- 8·10⁻¹⁹ J
~ gan(-3.2+4.8, 1.6)
> A = W_M − W_N.
? Thế năng điện của điện tích dương q trong điện trường đều giữa hai bản (mốc ở bản âm) lớn nhất khi q ở
= sát bản dương
- sát bản âm
- chính giữa hai bản
- mọi nơi như nhau
> W = qEd, d tính từ bản âm.
?ds Điện tích q = 5·10⁻⁶ C di chuyển trong điện trường đều E = 2000 V/m từ M đến N, MN = 10 cm.
+ Nếu MN cùng chiều đường sức thì công của lực điện là 10⁻³ J. > 5·10⁻⁶·2000·0,1.
+ Nếu MN vuông góc với đường sức thì công bằng 0. > d = 0.
- Nếu MN ngược chiều đường sức thì công là 10⁻³ J. > Công là −10⁻³ J.
+ Nếu MN hợp với đường sức góc 60° thì công là 5·10⁻⁴ J. > d = 10cos60° = 5 cm.
~ gan(5e-6*2000*.1, 1e-3)
?ds Xét thế năng điện.
+ Là dạng năng lượng của điện tích đặt trong điện trường. > Đúng bản chất.
- Giá trị thế năng không phụ thuộc cách chọn mốc. > Có phụ thuộc mốc thế năng.
+ Hiệu thế năng giữa hai điểm không phụ thuộc cách chọn mốc. > Hằng số chọn mốc bị triệt tiêu.
- Điện tích âm luôn có thế năng dương. > Thế năng có thể âm, dương hoặc bằng 0.
?ds Một điện tích dương được thả nhẹ trong điện trường (chỉ chịu lực điện).
+ Điện tích chuyển động theo chiều lực điện. > Từ nghỉ nên theo chiều lực.
+ Động năng của nó tăng. > Lực điện sinh công dương.
- Thế năng điện của nó tăng. > Thế năng giảm.
+ Tổng động năng và thế năng điện của nó không đổi. > Chỉ lực thế sinh công.
?so Thế năng của điện tích tại M là 12 mJ, tại N là 4,5 mJ. Công của lực điện khi điện tích đi từ M đến N là bao nhiêu? | 12-4.5 | mJ
> 12 − 4,5 = 7,5 mJ.
?so Điện tích 3 μC dịch chuyển 20 cm cùng chiều đường sức trong điện trường đều E = 5000 V/m. Công của lực điện là bao nhiêu mJ? | 3e-6*5000*.2*1e3 | mJ
> A = 3·10⁻⁶·5000·0,2 = 3·10⁻³ J = 3 mJ.
?so Công của lực điện khi dịch chuyển q = 2 μC dọc đường sức một đoạn 4 cm là 0,8 mJ. Cường độ điện trường là bao nhiêu V/m? | .8e-3/(2e-6*.04) | V/m
> E = A : (qd) = 0,8·10⁻³ : (2·10⁻⁶·0,04) = 10 000 V/m.
# vd | Bài tập vận dụng | Trung bình | 45
? Điện tích q dịch chuyển trong điện trường đều giữa hai bản cách nhau d từ bản dương sang bản âm, hiệu điện thế U. Công của lực điện là
= qU
- qU/d
- qUd
- U/q
> A = qEd = q(U/d)d.
? Công của lực điện khi q dịch chuyển dọc đường sức 10 cm là 1 J. Nếu dịch chuyển trên đoạn 10 cm hợp với đường sức góc 60° thì công là
= 0,5 J
- 0,87 J
- 1 J
- 2 J
> A = qEs·cos60°.
? Electron di chuyển 0,6 cm ngược chiều đường sức dưới tác dụng của lực điện thì lực điện sinh công 9,6·10⁻¹⁸ J. Cường độ điện trường bằng
= 10⁴ V/m
- 10³ V/m
- 10² V/m
- 10⁵ V/m
~ gan(9.6e-18/(e_*.006), 1e4)
> E = A : (ed).
? Tiếp câu trên, electron di chuyển tiếp 0,4 cm theo cùng phương và chiều đó thì lực điện sinh thêm công
= 6,4·10⁻¹⁸ J
- 9,6·10⁻¹⁸ J
- 1,6·10⁻¹⁷ J
- 3,2·10⁻¹⁸ J
~ gan(e_*1e4*.004, 6.4e-18)
> A = 1,6·10⁻¹⁹·10⁴·0,004.
? Tam giác ABC vuông tại A đặt trong điện trường đều có đường sức song song với AB, chiều từ A đến B. AB = 6 cm, AC = 8 cm. Điện tích q = 10⁻⁹ C đi từ C đến B, E = 5000 V/m. Công của lực điện là
= 3·10⁻⁷ J
- 4·10⁻⁷ J
- 5·10⁻⁷ J
- −3·10⁻⁷ J
~ gan(1e-9*5000*.06, 3e-7)
> Hình chiếu của CB lên phương đường sức là AB = 6 cm, cùng chiều.
? Một hạt mang điện chỉ chịu lực điện, khi đi từ M đến N động năng tăng 4·10⁻⁶ J. Thế năng điện của hạt
= giảm 4·10⁻⁶ J
- tăng 4·10⁻⁶ J
- không đổi
- giảm 8·10⁻⁶ J
> Tổng động năng và thế năng không đổi.
? Đưa một electron từ bản âm sang bản dương, thế năng điện của electron
= giảm
- tăng
- không đổi
- bằng 0
> Lực điện kéo electron về bản dương, sinh công dương.
? Điện tích q đi từ M đến N rồi từ N về M theo đường khác. Nếu A_MN = 3 J thì A_NM bằng
= −3 J
- 3 J
- 0 J
- phụ thuộc đường đi
> Tổng công trên đường kín bằng 0.
? Một điện tích âm dịch chuyển trong điện trường đều từ bản âm đến bản dương. Nhận xét đúng là
= lực điện sinh công dương
- lực điện sinh công âm
- lực điện không sinh công
- phải có ngoại lực kéo mới dịch chuyển được
> Điện tích âm bị hút về bản dương.
? Hai điện tích trái dấu được đưa ra xa nhau. Thế năng của hệ
= tăng vì lực hút sinh công âm
- giảm vì lực hút sinh công dương
- không đổi
- giảm vì khoảng cách tăng
> Dịch chuyển ngược chiều lực hút.
?ds Giữa hai bản phẳng cách nhau 2 cm có điện trường đều E = 3000 V/m. Một proton đi từ bản dương đến bản âm, không vận tốc đầu.
+ Công của lực điện là 9,6·10⁻¹⁸ J. > 1,6·10⁻¹⁹·3000·0,02.
+ Động năng của proton ở bản âm là 9,6·10⁻¹⁸ J. > Bằng công của lực điện.
- Thế năng của proton tăng 9,6·10⁻¹⁸ J. > Giảm.
- Nếu hai bản cách nhau 4 cm và E giữ nguyên thì công không đổi. > d tăng gấp đôi nên công tăng gấp đôi.
~ gan(e_*3000*.02, 9.6e-18)
?ds Hình chữ nhật ABCD trong điện trường đều, đường sức song song AB, chiều A đến B. AB = 8 cm, BC = 6 cm, E = 1000 V/m, q = 2·10⁻⁶ C.
+ Công khi q đi từ B đến C bằng 0. > BC vuông góc đường sức.
+ Công khi q đi từ A đến C là 1,6·10⁻⁴ J. > Hình chiếu AC là AB = 8 cm.
- Công khi q đi từ A đến C là 2·10⁻⁴ J vì AC = 10 cm. > Phải dùng hình chiếu lên đường sức.
+ Công khi q đi từ C đến D là −1,6·10⁻⁴ J. > Ngược chiều đường sức.
~ gan(2e-6*1000*.08, 1.6e-4)
?so Điện tích 4·10⁻⁶ C dịch chuyển 30 cm theo hướng hợp với đường sức góc 60° trong điện trường đều E = 10⁴ V/m. Công của lực điện bằng bao nhiêu mJ? | 4e-6*1e4*.3*.5*1e3 | mJ
> A = 4·10⁻⁶·10⁴·0,3·cos60° = 6·10⁻³ J = 6 mJ.
?so Một hạt có điện tích 2 μC ở nghỉ tại M, chỉ chịu lực điện, đến N có động năng 5 mJ. Biết thế năng tại M là 8 mJ. Thế năng tại N là bao nhiêu? | 3 | mJ
> W_N = 8 − 5 = 3 mJ.
?so Công của ngoại lực cần để dịch chuyển đều điện tích 5 μC ngược chiều đường sức 10 cm trong điện trường E = 2000 V/m là bao nhiêu mJ? | 5e-6*2000*.1*1e3 | mJ
> Lực điện sinh công −1 mJ, ngoại lực cân bằng với lực điện nên sinh công 1 mJ.
?tl Tam giác đều ABC cạnh 10 cm trong điện trường đều E = 3000 V/m, vectơ cường độ điện trường song song với BC, chiều từ B đến C. Tính công của lực điện khi q = 10⁻⁸ C đi theo các cạnh AB, BC, CA và trên cả chu vi.
~ gan(1e-8*3000*.05, 1.5e-6) and gan(1e-8*3000*.1, 3e-6)
> Hình chiếu của AB lên phương BC: −5 cm, A_AB = 10⁻⁸·3000·(−0,05) = −1,5·10⁻⁶ J.<br>A_BC = 10⁻⁸·3000·0,1 = 3·10⁻⁶ J.<br>Hình chiếu của CA: −5 cm, A_CA = −1,5·10⁻⁶ J.<br>Tổng công trên chu vi bằng 0, phù hợp với tính chất lực thế.
?tl Electron bắt đầu chuyển động từ nghỉ dưới tác dụng của điện trường đều E = 1000 V/m. Tính động năng và tốc độ của electron sau khi đi được 4,55 mm. Cho m = 9,1·10⁻³¹ kg.
~ gan(e_*1000*4.55e-3, 7.28e-19) and gan(sqrt(2*7.28e-19/me), 1.26e6, .01)
> A = eEs = 1,6·10⁻¹⁹·1000·4,55·10⁻³ = 7,28·10⁻¹⁹ J. Động năng W_đ = A = 7,28·10⁻¹⁹ J.<br>$v = \sqrt{\dfrac{2W_đ}{m}} = \sqrt{1,6\cdot 10^{12}} \approx 1,26\cdot 10^6$ m/s.
# nc | Bài tập nâng cao | Nâng cao | 40
? Thế năng của hệ hai điện tích điểm cùng dấu khi khoảng cách giữa chúng giảm thì
= tăng, vì phải có ngoại lực sinh công chống lại lực đẩy
- giảm, vì lực đẩy sinh công dương
- không đổi, vì điện tích không đổi
- bằng 0
> Lực đẩy sinh công âm khi lại gần.
? Hạt bụi khối lượng m, điện tích q > 0 được thả trong điện trường đều thẳng đứng hướng xuống E. Khi hạt bụi rơi đoạn h, động năng của nó tăng
= (mg + qE)h
- mgh
- qEh
- (mg − qE)h
> Cả hai lực đều sinh công dương.
? Một electron có động năng ban đầu 3,2·10⁻¹⁷ J bay cùng chiều đường sức trong điện trường đều E = 2000 V/m. Nó dừng lại sau khi đi được
= 10 cm
- 1 cm
- 20 cm
- 5 cm
~ gan(3.2e-17/(e_*2000), .1)
> s = W_đ : (eE).
? Một điện tích q = 1 μC dịch chuyển trong điện trường từ A đến B, thế năng giảm 2 mJ, rồi từ B đến C thế năng tăng 5 mJ. Công của lực điện trên cả đoạn A đến C là
= −3 mJ
- 3 mJ
- 7 mJ
- −7 mJ
> A = 2 − 5.
?ds Hai bản phẳng nằm ngang cách nhau 4 cm, E = 5000 V/m hướng xuống. Hạt khối lượng 10⁻⁸ kg, điện tích 2·10⁻¹¹ C được thả từ sát bản trên. Lấy g = 10 m/s².
+ Lực điện lên hạt là 10⁻⁷ N. > 2·10⁻¹¹·5000.
+ Lực điện và trọng lực có độ lớn bằng nhau. > P = 10⁻⁷ N.
- Hạt nằm cân bằng. > Hai lực cùng hướng xuống.
+ Động năng khi chạm bản dưới là 8·10⁻⁹ J. > 2·10⁻⁷·0,04.
?so Điện tích q = 10⁻⁸ C di chuyển theo các cạnh tam giác vuông ABC (vuông tại C, AC = 4 cm, BC = 3 cm) trong điện trường đều E = 4000 V/m, đường sức song song với AC, chiều từ A đến C. Công của lực điện khi q đi từ A đến B bằng bao nhiêu μJ? | 1e-8*4000*.04*1e6 | μJ
> Hình chiếu của AB lên phương AC là AC = 4 cm. A = 10⁻⁸·4000·0,04 = 1,6·10⁻⁶ J = 1,6 μJ.
?so Proton có động năng 8·10⁻¹⁸ J bay vào điện trường đều, ngược chiều đường sức, E = 1000 V/m. Nó đi được tối đa bao nhiêu xentimét? | 8e-18/(e_*1000)*100 | cm
> s = 8·10⁻¹⁸ : (1,6·10⁻¹⁹·1000) = 0,05 m = 5 cm.
?tl Một quả cầu nhỏ khối lượng 5 g, điện tích 4 μC treo bằng dây dài 50 cm trong điện trường đều nằm ngang E = 10⁴ V/m. Ban đầu giữ cho dây thẳng đứng rồi thả nhẹ. Lấy g = 10 m/s². Tính tốc độ quả cầu khi dây lệch góc 53° (cos53° = 0,6; sin53° = 0,8).
~ gan(4e-6*1e4*.4-.05*.2, 6e-3) and gan(sqrt(2*6e-3/5e-3), 1.55)
> Công lực điện: A₁ = qE·l·sin53° = 0,04·0,4 = 0,016 J.<br>Công trọng lực: A₂ = −mgl(1 − cos53°) = −0,05·0,2 = −0,01 J. Lực căng không sinh công.<br>½mv² = 0,016 − 0,01 = 0,006 J nên $v = \sqrt{2,4} \approx 1,55$ m/s.
?tl Chứng minh rằng trong điện trường đều, công của lực điện khi dịch chuyển điện tích theo đường gấp khúc M → P → N bằng công khi đi thẳng M → N.
> Gọi hình chiếu của MP, PN, MN lên phương đường sức (có dấu) là d₁, d₂, d.<br>A_MPN = qEd₁ + qEd₂ = qE(d₁ + d₂). Vì d₁ + d₂ = d (tính chất hình chiếu của tổng vectơ) nên A_MPN = qEd = A_MN.<br>Chia đường cong thành nhiều đoạn thẳng nhỏ, kết quả đúng cho mọi đường đi.
""")
