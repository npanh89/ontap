from ly11 import bai
B = bai(17, "Khái niệm điện trường", "🌐", """
🌐 | Điện trường | Môi trường vật chất truyền tương tác điện
➡️ | Cường độ điện trường | Đại lượng vectơ, đơn vị V/m
➕ | Điện trường tổng hợp | Cộng vectơ các điện trường thành phần
〰️ | Đường sức điện | Ra từ điện tích dương, vào điện tích âm
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Điện trường là gì?
: a) Điện trường là dạng vật chất [[bao quanh điện tích|nằm bên trong dây dẫn|chỉ có giữa hai điện tích]], truyền tương tác giữa các điện tích.
: b) Tính chất cơ bản của điện trường là [[tác dụng lực điện lên điện tích đặt trong nó|làm nóng mọi vật đặt trong nó|hút mọi vật có khối lượng]].
: c) Để phát hiện điện trường tại một điểm, người ta đặt tại đó một [[điện tích thử|nam châm thử|nhiệt kế]].
! nơi nào có điện tích thì xung quanh nơi đó có điện trường.
@ Hoạt động 2. Cường độ điện trường
Tại một điểm trong điện trường, lần lượt đặt các điện tích thử dương khác nhau rồi đo lực.{{bang("q (10⁻⁸ C)|1|2|3;;F (10⁻⁴ N)|2|4|6;;F/q (N/C)|?|?|?")}}
~ gan(2e-4/1e-8, 2e4) and gan(6e-4/3e-8, 2e4)
: a) Tỉ số F/q trong ba lần đo đều bằng [[2·10⁴ N/C|2·10⁻⁴ N/C|2·10⁻¹² N/C]].
: b) Tỉ số này [[không phụ thuộc|phụ thuộc]] vào điện tích thử q, đặc trưng cho điện trường [[về phương diện tác dụng lực|về phương diện năng lượng|về khối lượng]].
: c) Cường độ điện trường: $\vec E = \dfrac{\vec F}{q}$. Đơn vị là [[vôn trên mét (V/m)|vôn (V)|niutơn (N)|culông (C)]].
: d) Nếu q > 0 thì lực điện [[cùng chiều|ngược chiều]] với cường độ điện trường; nếu q < 0 thì [[ngược chiều|cùng chiều]].
@ Hoạt động 3. Điện trường của điện tích điểm
Trong chân không: $E = k\dfrac{|Q|}{r^2}$.
: a) Nếu Q > 0, cường độ điện trường tại M hướng [[ra xa Q|lại gần Q|vuông góc với QM]].
: b) Nếu Q < 0, cường độ điện trường tại M hướng [[lại gần Q|ra xa Q|vuông góc với QM]].
: c) Khoảng cách r tăng 3 lần thì E [[giảm 9 lần|giảm 3 lần|tăng 9 lần]].
: d) Q = 2·10⁻⁹ C, r = 10 cm: E = [[1800 V/m|180 V/m|18 000 V/m]].
~ gan(k*2e-9/.01, 1800)
@ Hoạt động 4. Đường sức điện
{{suc("+")}}{{suc("-")}}
: a) Hình thứ nhất là điện trường của điện tích [[dương|âm]], hình thứ hai là của điện tích [[âm|dương]].
: b) Tiếp tuyến với đường sức tại mỗi điểm trùng với [[phương của cường độ điện trường tại điểm đó|phương của trọng lực|phương vuông góc với lực điện]].
: c) Qua mỗi điểm trong điện trường vẽ được [[một và chỉ một|hai|vô số]] đường sức điện.
: d) Nơi các đường sức dày hơn thì điện trường [[mạnh hơn|yếu hơn|bằng 0]].
! đường sức của điện trường tĩnh không khép kín, xuất phát từ điện tích dương (hoặc vô cực), kết thúc ở điện tích âm (hoặc vô cực).
@@ II. Luyện tập
@ Bài 1. Lực điện trong điện trường
Tại M có cường độ điện trường 5000 V/m, hướng sang phải.
: a) Đặt q = 2·10⁻⁶ C tại M, lực điện bằng [[0,01 N|0,1 N|2,5·10⁹ N]], hướng [[sang phải|sang trái]].
: b) Đặt q = −4·10⁻⁶ C tại M, lực điện bằng [[0,02 N|0,2 N|−0,02 N]], hướng [[sang trái|sang phải]].
: c) Lấy điện tích ra khỏi M, cường độ điện trường tại M [[vẫn bằng 5000 V/m|bằng 0|giảm một nửa]].
~ gan(5000*2e-6, .01) and gan(5000*4e-6, .02)
@ Bài 2. Điện trường thay đổi thế nào?
Điện tích điểm Q gây ra tại M cách nó r điện trường E. Chọn kết quả mới trong mỗi trường hợp.
% E/4 | 9E | 2E | E
* Dời điểm xét ra khoảng cách 2r :: E/4
* Dời điểm xét về khoảng cách r/3 :: 9E
* Thay Q bằng 2Q, giữ nguyên r :: 2E
* Đổi dấu Q, giữ nguyên r (xét độ lớn) :: E
@w Bài 3. Trình bày lời giải
Hai điện tích q₁ = 4·10⁻⁹ C và q₂ = −4·10⁻⁹ C đặt tại A và B cách nhau 20 cm trong không khí. Tính cường độ điện trường tại trung điểm M của AB.
~ gan(k*4e-9/.01, 3600)
> E₁ = E₂ = 9·10⁹·4·10⁻⁹ : 0,1² = 3600 V/m.<br>Vectơ E₁ hướng ra xa A, tức là về phía B. Vectơ E₂ hướng về phía B. Hai vectơ cùng chiều nên E = 7200 V/m, hướng từ A đến B.
@@ III. Vận dụng
@w Bài 4. Máy lọc bụi tĩnh điện
Trong ống khói nhà máy, người ta đặt một dây dẫn và các tấm kim loại được nối với nguồn điện cao thế. Hãy giải thích vì sao khói đi qua thì bụi bị giữ lại.
> Giữa dây và tấm kim loại có điện trường mạnh, làm không khí bị ion hóa. Hạt bụi bám ion nên tích điện. Điện trường tác dụng lực lên hạt bụi tích điện, kéo chúng về tấm kim loại trái dấu, bụi bám lại rồi được rũ xuống.
@w Bài 5. Tìm điểm điện trường bằng 0
Hai điện tích q₁ = 1 μC tại A và q₂ = 9 μC tại B, AB = 40 cm. Tìm điểm M có cường độ điện trường tổng hợp bằng 0.
> Hai điện tích cùng dấu nên M nằm giữa A và B. $\dfrac{1}{x^2} = \dfrac{9}{(40-x)^2}$ nên 40 − x = 3x, x = 10 cm. M cách A 10 cm, cách B 30 cm.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Điện trường tồn tại ở
= xung quanh các điện tích
- chỉ bên trong các vật dẫn
- chỉ nơi có dòng điện
- mọi nơi có không khí
> Điện tích tạo ra điện trường trong không gian bao quanh nó.
? Cường độ điện trường tại một điểm đặc trưng cho
= khả năng tác dụng lực của điện trường tại điểm đó
- tốc độ dịch chuyển của điện tích tại điểm đó
- thể tích vùng có điện trường
- độ lớn của điện tích thử đặt tại đó
> Đó là đại lượng đặc trưng về phương diện tác dụng lực.
? Đơn vị của cường độ điện trường là
= V/m
- V·m
- C/m
- N·m
> 1 V/m = 1 N/C.
? Công thức đúng liên hệ lực điện và cường độ điện trường là
= $\vec F = q\vec E$
- $\vec E = q\vec F$
- $\vec F = \dfrac{\vec E}{q}$
- $\vec F = q^2\vec E$
> Suy từ định nghĩa E = F/q.
? Cường độ điện trường do điện tích điểm Q gây ra tại điểm cách nó r trong chân không có độ lớn
= $E = k\dfrac{|Q|}{r^2}$
- $E = k\dfrac{|Q|}{r}$
- $E = k\dfrac{Q^2}{r^2}$
- $E = k|Q|r^2$
> Từ định luật Coulomb chia cho điện tích thử.
? Đặt điện tích âm vào điện trường, lực điện tác dụng lên nó
= ngược chiều cường độ điện trường
- cùng chiều cường độ điện trường
- vuông góc với cường độ điện trường
- bằng 0
> Vì q < 0.
? Hình sau vẽ đường sức điện của{{suc("-")}}
= một điện tích điểm âm
- một điện tích điểm dương
- hai điện tích trái dấu
- hai bản phẳng tích điện
> Đường sức hướng vào điện tích.
? Phát biểu nào về đường sức điện của điện trường tĩnh là **sai**?
= Các đường sức là những đường cong khép kín
- Qua mỗi điểm chỉ có một đường sức
- Đường sức ra từ điện tích dương, vào điện tích âm
- Đường sức dày hơn ở nơi điện trường mạnh hơn
> Đường sức của điện trường tĩnh không khép kín.
? Cường độ điện trường tại một điểm phụ thuộc vào
= điện tích gây ra điện trường và vị trí của điểm đó
- độ lớn điện tích thử
- dấu của điện tích thử
- khối lượng điện tích thử
> E không phụ thuộc điện tích thử.
? Điện tích q = 3·10⁻⁶ C đặt tại nơi có E = 2000 V/m chịu lực điện
= 6·10⁻³ N
- 6·10³ N
- 1,5·10⁻⁹ N
- 6,7·10⁸ N
~ gan(3e-6*2000, 6e-3)
> F = qE = 3·10⁻⁶·2000.
? Điện tích thử 2·10⁻⁷ C chịu lực 4·10⁻³ N tại M. Cường độ điện trường tại M là
= 2·10⁴ V/m
- 8·10⁻¹⁰ V/m
- 2·10³ V/m
- 5·10⁻⁵ V/m
~ gan(4e-3/2e-7, 2e4)
> E = F : q.
? Cường độ điện trường do Q = 5·10⁻⁹ C gây ra tại điểm cách nó 30 cm trong không khí là
= 500 V/m
- 150 V/m
- 5000 V/m
- 50 V/m
~ gan(k*5e-9/.09, 500)
> E = 9·10⁹·5·10⁻⁹ : 0,09.
? Tại M cách điện tích điểm Q một khoảng r thì E = 900 V/m. Tại N cách Q một khoảng 3r thì cường độ điện trường là
= 100 V/m
- 300 V/m
- 2700 V/m
- 8100 V/m
> E giảm 3² = 9 lần.
? Nếu thay điện tích thử q tại một điểm bằng điện tích thử 2q thì cường độ điện trường tại đó
= không đổi
- tăng gấp đôi
- giảm một nửa
- tăng gấp bốn
> E không phụ thuộc điện tích thử.
? Điện trường tổng hợp tại một điểm do nhiều điện tích gây ra được tính bằng
= tổng vectơ các cường độ điện trường thành phần
- tổng độ lớn các cường độ điện trường thành phần
- cường độ điện trường lớn nhất
- trung bình cộng các cường độ điện trường
> Nguyên lí chồng chất điện trường.
?ds Điện tích điểm Q = +8·10⁻⁹ C đặt trong không khí tại O. Điểm M cách O 20 cm.
+ Cường độ điện trường tại M là 1800 V/m. > 72 : 0,04 = 1800.
+ Vectơ cường độ điện trường tại M hướng ra xa O. > Q > 0.
- Đặt tại M điện tích q = −10⁻⁹ C thì cường độ điện trường do Q gây ra tại M đổi chiều. > E tại M do Q gây ra không đổi, chỉ lực điện lên q hướng về O.
- Ra xa gấp đôi, cường độ điện trường còn 900 V/m. > Giảm 4 lần, còn 450 V/m.
~ gan(k*8e-9/.04, 1800)
?ds Xét đường sức điện.
+ Tại mỗi điểm, đường sức cho biết phương và chiều của cường độ điện trường. > Tiếp tuyến và chiều mũi tên.
- Hai đường sức có thể cắt nhau tại điểm không có điện tích. > Nếu cắt thì tại đó E có hai hướng, vô lí.
+ Đường sức của điện tích điểm là các nửa đường thẳng. > Xuất phát từ hoặc đi vào điện tích.
- Nơi đường sức thưa thì điện trường mạnh. > Thưa thì yếu.
?ds Đặt điện tích q tại điểm M có cường độ điện trường E.
+ Độ lớn lực điện tỉ lệ thuận với |q|. > F = |q|E.
+ Nếu q dương thì lực cùng hướng với E. > F = qE.
- Bỏ q đi thì tại M không còn điện trường. > Điện trường do các điện tích khác gây ra vẫn còn.
+ 1 V/m tương đương 1 N/C. > Từ E = F : q.
?so Tại một điểm, điện tích 5 μC chịu lực điện 0,02 N. Cường độ điện trường tại đó bằng bao nhiêu V/m? | .02/5e-6 | V/m
> E = 0,02 : (5·10⁻⁶) = 4000 V/m.
?so Hai điện trường thành phần tại M cùng hướng, có độ lớn 300 V/m và 450 V/m. Cường độ điện trường tổng hợp là bao nhiêu? | 750 | V/m
> Cùng hướng: 300 + 450 = 750 V/m.
?so Hai điện trường thành phần tại M vuông góc nhau, có độ lớn 600 V/m và 800 V/m. Cường độ điện trường tổng hợp là bao nhiêu? | hypot(600,800) | V/m
> $\sqrt{600^2+800^2} = 1000$ V/m.
# vd | Bài tập vận dụng | Trung bình | 45
? Tại điểm cách điện tích điểm Q 10 cm trong không khí, cường độ điện trường là 9000 V/m, hướng về phía Q. Điện tích Q bằng
= −10⁻⁸ C
- 10⁻⁸ C
- −10⁻⁷ C
- 10⁻⁷ C
~ gan(9000*.01/k, 1e-8)
> |Q| = Er² : k = 90 : (9·10⁹) = 10⁻⁸ C; hướng về Q nên Q âm.
? Hai điện tích +q và −q đặt tại A và B. Tại trung điểm AB, điện trường tổng hợp
= hướng từ A đến B
- bằng 0
- hướng từ B đến A
- vuông góc với AB
> Cả hai điện trường thành phần đều hướng từ + sang −.
? Hai điện tích bằng nhau, cùng dấu đặt tại A và B. Cường độ điện trường tại trung điểm AB
= bằng 0
- gấp đôi cường độ do một điện tích gây ra
- hướng về A
- hướng về B
> Hai vectơ bằng nhau, ngược chiều.
? Một giọt dầu khối lượng 2·10⁻⁹ kg nằm cân bằng trong điện trường thẳng đứng hướng xuống có E = 10⁴ V/m. Lấy g = 10 m/s². Điện tích giọt dầu là
= −2·10⁻¹² C
- 2·10⁻¹² C
- −2·10⁻¹¹ C
- 5·10⁻¹² C
~ gan(2e-9*10/1e4, 2e-12)
> Lực điện hướng lên, ngược chiều E nên q âm; |q| = mg : E.
? Electron đặt trong điện trường E = 1000 V/m chịu lực điện có độ lớn
= 1,6·10⁻¹⁶ N
- 1,6·10⁻²² N
- 1,6·10⁻¹⁹ N
- 6,25·10²¹ N
~ gan(e_*1000, 1.6e-16)
> F = eE.
? Hai điện tích điểm Q₁ = 4Q₂ > 0. Tại điểm M cách đều hai điện tích, E₁ so với E₂ thì
= E₁ = 4E₂
- E₁ = 2E₂
- E₁ = 16E₂
- E₁ = E₂
> Cùng r nên E tỉ lệ với Q.
? Đường sức điện ở hình sau cho thấy điện trường giữa hai bản là{{suc("ban")}}
= điện trường đều, hướng từ bản dương sang bản âm
- điện trường đều, hướng từ bản âm sang bản dương
- điện trường mạnh dần về phía bản âm
- điện trường bằng 0 ở chính giữa
> Các đường sức song song, cách đều, cùng chiều.
? Một điện tích điểm đặt trong điện môi có ε = 2. So với trong không khí, cường độ điện trường tại cùng khoảng cách
= giảm 2 lần
- tăng 2 lần
- giảm 4 lần
- không đổi
> E = k|Q| : (εr²).
? Tại M, E = 400 V/m do điện tích Q gây ra. Muốn cường độ điện trường do Q gây ra là 1600 V/m phải di chuyển đến điểm có khoảng cách tới Q
= bằng một nửa khoảng cách cũ
- bằng hai lần khoảng cách cũ
- bằng một phần tư khoảng cách cũ
- bằng bốn lần khoảng cách cũ
> E tăng 4 lần thì r giảm 2 lần.
? Hai điện trường thành phần cùng độ lớn E₀ hợp với nhau góc 120°. Cường độ điện trường tổng hợp có độ lớn
= E₀
- 2E₀
- √3E₀
- 0
> E = 2E₀cos60° = E₀.
?ds Tại A và B cách nhau 10 cm trong không khí đặt q₁ = 2·10⁻⁹ C, q₂ = −2·10⁻⁹ C. M là trung điểm AB.
+ Điện trường do q₁ gây ra tại M là 7200 V/m. > 18 : 0,0025 = 7200.
+ Tại M, hai điện trường thành phần cùng chiều. > Đều hướng từ A đến B.
- Cường độ điện trường tổng hợp tại M bằng 0. > E = 14 400 V/m.
- Đặt electron tại M thì lực điện hướng từ A đến B. > Electron mang điện âm, lực hướng từ B đến A.
~ gan(k*2e-9/.0025, 7200)
?ds Điện trường gần mặt đất có cường độ khoảng 150 V/m, hướng thẳng đứng xuống dưới. Một hạt bụi có điện tích −1,6·10⁻¹⁶ C.
+ Lực điện lên hạt bụi có độ lớn 2,4·10⁻¹⁴ N. > 150·1,6·10⁻¹⁶.
- Lực điện lên hạt bụi hướng xuống. > q âm nên lực hướng lên.
+ Hạt bụi thừa 1000 electron. > 1,6·10⁻¹⁶ : 1,6·10⁻¹⁹.
+ Mặt đất mang điện tích âm. > Đường sức đi vào mặt đất.
~ gan(150*1.6e-16, 2.4e-14)
?so Cường độ điện trường của điện tích điểm tại nơi cách nó 5 cm là 7200 V/m. Tại nơi cách nó 15 cm, cường độ điện trường là bao nhiêu V/m? | 7200/9 | V/m
> Khoảng cách tăng 3 lần nên E giảm 9 lần: 7200 : 9 = 800 V/m.
?so Điện tích Q trong không khí gây ra tại điểm cách nó 30 cm điện trường 3000 V/m. Tính |Q| theo nC. | 3000*.09/k*1e9 | nC
> |Q| = 3000·0,09 : (9·10⁹) = 3·10⁻⁸ C = 30 nC.
?so Hai điện trường thành phần tại một điểm ngược chiều, độ lớn 1200 V/m và 500 V/m. Điện tích 2 μC đặt tại đó chịu lực bao nhiêu mN? | 700*2e-6*1e3 | mN
> E = 700 V/m; F = 2·10⁻⁶·700 = 1,4·10⁻³ N = 1,4 mN.
?tl Hai điện tích q₁ = 9·10⁻⁹ C đặt tại A và q₂ = 16·10⁻⁹ C đặt tại B trong không khí, AB = 5 cm. Điểm C có CA = 3 cm, CB = 4 cm. Tính cường độ điện trường tại C.
~ gan(k*9e-9/9e-4, 9e4) and gan(k*16e-9/16e-4, 9e4) and gan(9e4*sqrt(2), 1.27e5)
> 3² + 4² = 5² nên tam giác ABC vuông tại C, hai vectơ thành phần vuông góc nhau.<br>E₁ = 81 : (9·10⁻⁴) = 9·10⁴ V/m; E₂ = 144 : (16·10⁻⁴) = 9·10⁴ V/m.<br>$E = \sqrt{E_1^2+E_2^2} = 9\sqrt2\cdot 10^4 \approx 1,27\cdot 10^5$ V/m.
?tl Một quả cầu nhỏ khối lượng 0,2 g, điện tích 10⁻⁸ C treo bằng sợi chỉ trong điện trường nằm ngang. Khi cân bằng, dây lệch góc 45° so với phương thẳng đứng. Lấy g = 10 m/s². Tính cường độ điện trường và lực căng dây.
~ gan(2e-4*10/1e-8, 2e5) and gan(2e-3*sqrt(2), 2.83e-3)
> tan45° = qE : (mg) nên qE = mg = 2·10⁻⁴·10 = 2·10⁻³ N, E = 2·10⁻³ : 10⁻⁸ = 2·10⁵ V/m.<br>Lực căng T = mg : cos45° ≈ 2,83·10⁻³ N.
# nc | Bài tập nâng cao | Nâng cao | 40
? Hai điện tích q₁ = 4 μC tại A và q₂ = −1 μC tại B, AB = 10 cm. Điểm có cường độ điện trường bằng 0 nằm trên đường thẳng AB,
= ngoài đoạn AB, cách B 10 cm, cách A 20 cm
- trong đoạn AB, cách B 2 cm
- ngoài đoạn AB, cách A 10 cm, cách B 20 cm
- tại trung điểm AB
> Trái dấu nên M ở ngoài đoạn AB, gần điện tích nhỏ hơn: (10 + x)² = 4x² nên x = 10 cm.
? Ba điện tích điểm cùng q đặt tại ba đỉnh một tam giác đều. Cường độ điện trường tại tâm tam giác
= bằng 0
- bằng 3kq/a²
- hướng về một đỉnh
- bằng kq/a²
> Ba vectơ bằng nhau, từng đôi hợp góc 120° nên tổng bằng 0.
? Bốn điện tích cùng độ lớn q đặt ở bốn đỉnh hình vuông theo thứ tự +, +, −, −. Điện trường tại tâm
= khác 0, hướng về phía cạnh nối hai điện tích âm
- bằng 0
- khác 0, hướng về phía cạnh nối hai điện tích dương
- song song với cạnh nối hai điện tích âm
> Mỗi đường chéo nối một điện tích + với một điện tích −, hai điện trường cộng lại hướng về cạnh âm.
? Hai điện tích dương bằng nhau đặt tại A, B. Khi điểm M đi từ trung điểm AB ra xa theo đường trung trực, cường độ điện trường
= tăng từ 0 đến cực đại rồi giảm dần
- giảm dần
- tăng dần
- luôn bằng 0
> Tại trung điểm E = 0, ở rất xa E → 0, nên có cực đại ở giữa.
?ds Hai điện tích q₁ = q₂ = 5·10⁻⁹ C đặt tại A, B cách nhau 6 cm trong không khí. C nằm trên trung trực AB, cách AB 4 cm.
+ CA = CB = 5 cm. > √(3² + 4²) = 5.
+ E₁ = E₂ = 1,8·10⁴ V/m. > 45 : (25·10⁻⁴).
- Cường độ điện trường tổng hợp tại C là 3,6·10⁴ V/m. > E = 2·1,8·10⁴·0,8 = 2,88·10⁴ V/m.
+ Vectơ điện trường tổng hợp vuông góc với AB. > Hai thành phần song song AB triệt tiêu.
~ gan(k*5e-9/25e-4, 1.8e4)
?so Một quả cầu khối lượng 3 g, điện tích 10⁻⁶ C treo bằng dây trong điện trường nằm ngang E = 4·10⁴ V/m. Lấy g = 10 m/s². Lực căng dây bằng bao nhiêu mN? | hypot(.03,.04)*1e3 | mN
> P = 0,03 N; F = 0,04 N; T = √(0,03² + 0,04²) = 0,05 N = 50 mN.
?so Hai điện tích q₁ = 1 nC và q₂ = 4 nC đặt tại A, B cách nhau 12 cm. Điểm M có cường độ điện trường bằng 0 cách A bao nhiêu xentimét? | 4 | cm
> M nằm giữa A và B: 12 − x = 2x nên x = 4 cm.
?tl Hai điện tích q₁ = 10⁻⁸ C và q₂ = −10⁻⁸ C đặt tại A và B cách nhau 6 cm trong không khí. H là trung điểm AB, M nằm trên trung trực của AB, cách H 4 cm. a) Tính cường độ điện trường tại H. b) Tính cường độ điện trường tại M, nêu hướng.
~ gan(2*k*1e-8/.03**2, 2e5)
~ gan(k*1e-8/.05**2, 3.6e4)
~ gan(2*3.6e4*3/5, 43200)
> a) Tại H hai vectơ cùng hướng từ A đến B: E = 2·9·10⁹·10⁻⁸ : 0,03² = 2·10⁵ V/m.<br>b) MA = MB = √(3² + 4²) = 5 cm; E₁ = E₂ = 90 : (25·10⁻⁴) = 3,6·10⁴ V/m. E₁ hướng ra xa A, E₂ hướng về B.<br>Hai thành phần vuông góc với AB triệt tiêu, hai thành phần song song với AB cộng lại: E = 2E₁·(3 : 5) = 4,32·10⁴ V/m, song song với AB, hướng từ A sang B.
?tl Điện tích q₁ = 2·10⁻⁸ C đặt tại A, q₂ đặt tại B trong không khí, AB = 10 cm. Cường độ điện trường tại C trên đoạn AB, CA = 4 cm, bằng 0. Tính q₂.
~ gan(2e-8*36/16, 4.5e-8)
> C nằm giữa A và B nên hai điện trường ngược chiều khi q₂ cùng dấu q₁: q₂ > 0.<br>CB = 6 cm. $\dfrac{q_1}{16} = \dfrac{q_2}{36}$ nên q₂ = 2,25q₁ = 4,5·10⁻⁸ C.
""")
