from ly11 import bai
B = bai(20, "Điện thế", "🔋", """
🔋 | Điện thế | Công trên một đơn vị điện tích
↕️ | Hiệu điện thế | U = V₁ − V₂, đơn vị vôn
🔗 | Liên hệ E và U | E = U/d trong điện trường đều
⚡ | Năng lượng | A = qU
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Điện thế tại một điểm
$V_M = \dfrac{W_M}{q} = \dfrac{A_{M\infty}}{q}$
: a) Điện thế tại M đặc trưng cho điện trường về phương diện [[thế năng|tác dụng lực|nhiệt độ]].
: b) Điện thế là đại lượng [[vô hướng, có thể dương, âm hoặc bằng 0|vô hướng, luôn dương|vectơ]].
: c) Đơn vị của điện thế là [[vôn (V)|jun (J)|V/m]], 1 V = [[1 J/C|1 C/J|1 N/C]].
: d) Điện thế tại M [[không phụ thuộc|phụ thuộc]] vào điện tích thử q đặt tại M.
! điện thế của đất và của một điểm ở vô cực thường được chọn bằng 0.
@ Hoạt động 2. Hiệu điện thế
$U_{MN} = V_M - V_N = \dfrac{A_{MN}}{q}$
: a) V<sub>M</sub> = 12 V, V<sub>N</sub> = 3 V thì U<sub>MN</sub> = [[9 V|−9 V|15 V]], U<sub>NM</sub> = [[−9 V|9 V|15 V]].
: b) Hiệu điện thế đặc trưng cho khả năng [[sinh công của điện trường khi dịch chuyển điện tích giữa hai điểm|tạo ra điện tích của điện trường|làm điện tích chuyển động tròn]].
: c) Giá trị hiệu điện thế [[không phụ thuộc|phụ thuộc]] cách chọn mốc điện thế.
: d) Điện tích q = 2 C đi từ M đến N thì công của lực điện là [[18 J|4,5 J|−18 J]].
@ Hoạt động 3. Liên hệ giữa điện thế và cường độ điện trường
{{ban(M1="M",N1="N")}}
: a) Trong điện trường đều: U<sub>MN</sub> = [[E·d|E/d|d/E]], với d = MN dọc theo đường sức.
: b) Đi theo chiều đường sức thì điện thế [[giảm|tăng|không đổi]], nên V<sub>M</sub> [[lớn hơn|nhỏ hơn|bằng]] V<sub>N</sub>.
: c) Hai điểm nằm trên đường vuông góc với đường sức có điện thế [[bằng nhau|khác nhau]].
: d) Chọn bản âm có điện thế 0, bản dương có U = 100 V, hai bản cách nhau 5 cm. Điểm cách bản âm 2 cm có điện thế [[40 V|60 V|20 V|200 V]].
~ gan(100/5*2, 40)
! vectơ cường độ điện trường hướng từ nơi có điện thế cao sang nơi có điện thế thấp.
@ Hoạt động 4. Điện thế gần mặt đất
Gần mặt đất, điện trường có thể coi là đều, hướng thẳng đứng xuống dưới, E ≈ 114 V/m. Chọn mốc điện thế ở mặt đất.
: a) Lên càng cao (ngược chiều đường sức) thì điện thế càng [[lớn|nhỏ]].
: b) Điểm cách mặt đất 5 m có điện thế V = E·h = [[570 V|22,8 V|119 V]].
@@ II. Luyện tập
@ Bài 1. Ghép công thức
% V = W/q | U = A/q | E = U/d | A = qU
* Điện thế tại một điểm :: V = W/q
* Hiệu điện thế tính theo công của lực điện :: U = A/q
* Cường độ điện trường đều theo hiệu điện thế :: E = U/d
* Công của lực điện theo hiệu điện thế :: A = qU
@ Bài 2. Electron và hiệu điện thế
Electron đi từ A đến B, V<sub>A</sub> = 20 V, V<sub>B</sub> = 70 V.
~ gan(-e_*(20-70), 8e-18)
: a) U<sub>AB</sub> = [[−50 V|50 V|90 V]].
: b) Công của lực điện: A = −1,6·10⁻¹⁹·(−50) = [[8·10⁻¹⁸ J|−8·10⁻¹⁸ J|3,2·10⁻²¹ J]].
: c) Động năng của electron [[tăng|giảm|không đổi]] một lượng [[8·10⁻¹⁸ J|50 J|1,6·10⁻¹⁹ J]].
@w Bài 3. Trình bày lời giải
Hai bản phẳng song song cách nhau 4 cm, hiệu điện thế 240 V. Chọn điện thế bản âm bằng 0. Tính điện thế tại điểm M cách bản dương 1 cm và công của lực điện khi điện tích q = 3·10⁻⁸ C đi từ M đến bản âm.
~ gan(240/4*3, 180) and gan(3e-8*180, 5.4e-6)
> E = 240 : 0,04 = 6000 V/m. M cách bản âm 3 cm: V_M = 6000·0,03 = 180 V.<br>A = qU = 3·10⁻⁸·180 = 5,4·10⁻⁶ J.
@@ III. Vận dụng
@w Bài 4. Chim đậu trên dây điện
Vì sao con chim đậu trên một dây điện cao thế không bị điện giật?
> Hai chân chim ở trên cùng một dây, rất gần nhau nên điện thế gần như bằng nhau, hiệu điện thế giữa hai chân rất nhỏ. Dòng điện qua cơ thể chim không đáng kể. Nếu chim chạm đồng thời hai dây hoặc dây và cột nối đất thì sẽ bị giật.
@w Bài 5. Nối đất
Vì sao vỏ kim loại của máy giặt, tủ lạnh nên được nối đất?
> Khi có dây điện hở chạm vỏ, vỏ máy có thể có điện thế cao so với đất. Nối đất làm điện thế vỏ gần bằng điện thế của đất (coi là 0), dòng rò chạy xuống đất, nên người chạm vào an toàn hơn, thiết bị bảo vệ cũng dễ ngắt mạch.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Điện thế tại một điểm trong điện trường đặc trưng cho điện trường về phương diện
= thế năng
- tác dụng lực
- chuyển động
- tác dụng nhiệt
> Theo định nghĩa V = W/q.
? Biểu thức điện thế tại M là
= $V_M = \dfrac{W_M}{q}$
- $V_M = qW_M$
- $V_M = \dfrac{F}{q}$
- $V_M = \dfrac{q}{W_M}$
> W_M là thế năng của q tại M.
? Đơn vị của hiệu điện thế là
= vôn
- vôn trên mét
- jun
- culông
> 1 V = 1 J/C.
? Hiệu điện thế giữa hai điểm M và N là
= $U_{MN} = V_M - V_N$
- $U_{MN} = V_N - V_M$
- $U_{MN} = V_M + V_N$
- $U_{MN} = V_MV_N$
> Theo định nghĩa.
? Liên hệ giữa công của lực điện và hiệu điện thế là
= $A_{MN} = qU_{MN}$
- $A_{MN} = \dfrac{U_{MN}}{q}$
- $A_{MN} = \dfrac{q}{U_{MN}}$
- $A_{MN} = q^2U_{MN}$
> Suy từ U = A/q.
? V_A = 10 V, V_B = 25 V thì U_AB bằng
= −15 V
- 15 V
- 35 V
- 2,5 V
> 10 − 25.
? Đi theo chiều đường sức điện thì điện thế
= giảm dần
- tăng dần
- không đổi
- lúc tăng lúc giảm
> E hướng từ nơi điện thế cao sang nơi điện thế thấp.
? Liên hệ giữa cường độ điện trường đều và hiệu điện thế giữa hai điểm M, N trên một đường sức cách nhau d là
= $E = \dfrac{U_{MN}}{d}$
- $E = U_{MN}d$
- $E = \dfrac{d}{U_{MN}}$
- $E = qU_{MN}$
> Chiều dương từ M đến N theo chiều đường sức.
? Hiệu điện thế giữa hai điểm M, N là 4 V nghĩa là
= khi điện tích 1 C đi từ M đến N, lực điện sinh công 4 J
- điện thế tại M bằng 4 V
- điện thế tại N bằng 4 V
- lực điện tác dụng lên điện tích 1 C là 4 N
> U = A : q.
? Điện tích 2·10⁻⁶ C đi từ M đến N, lực điện sinh công 6·10⁻⁵ J. U_MN bằng
= 30 V
- 12 V
- 3 V
- −30 V
~ gan(6e-5/2e-6, 30)
> U = A : q.
? Thế năng của điện tích 4·10⁻⁸ C tại M là 2·10⁻⁶ J. Điện thế tại M là
= 50 V
- 5 V
- 80 V
- 500 V
~ gan(2e-6/4e-8, 50)
> V = W : q.
? Công của lực điện khi điện tích q = −3 μC đi qua hiệu điện thế U = 20 V là
= −6·10⁻⁵ J
- 6·10⁻⁵ J
- −6,7·10⁶ J
- 1,5·10⁻⁷ J
~ gan(-3e-6*20, -6e-5)
> A = qU.
? Dụng cụ đo hiệu điện thế giữa hai điểm của mạch điện là
= vôn kế
- ampe kế
- oát kế
- nhiệt kế
> Mắc song song với đoạn cần đo.
? Một electron dịch chuyển giữa hai điểm có hiệu điện thế 1 V thì công của lực điện có độ lớn
= 1,6·10⁻¹⁹ J
- 1,6·10¹⁹ J
- 1 J
- 9,1·10⁻³¹ J
> |A| = e·U = 1,6·10⁻¹⁹·1.
? Nếu thay đổi cách chọn mốc điện thế thì
= điện thế tại mỗi điểm thay đổi, hiệu điện thế giữa hai điểm không đổi
- điện thế và hiệu điện thế đều thay đổi
- điện thế không đổi, hiệu điện thế thay đổi
- cả hai đều không đổi
> Hằng số mốc triệt tiêu khi lấy hiệu.
?ds Trong điện trường, V_M = 30 V, V_N = −10 V.
+ U_MN = 40 V. > 30 − (−10).
- U_NM = 40 V. > U_NM = −40 V.
+ Proton đi từ M đến N thì lực điện sinh công 6,4·10⁻¹⁸ J. > A = eU_MN = 1,6·10⁻¹⁹·40.
+ Electron đi từ N đến M thì lực điện sinh công dương. > A = (−e)(−40) = 6,4·10⁻¹⁸ J > 0.
?ds Hai bản phẳng cách nhau 10 cm, hiệu điện thế 500 V, bản âm nối đất.
+ Cường độ điện trường giữa hai bản là 5000 V/m. > 500 : 0,1.
+ Điện thế của bản âm bằng 0. > Nối đất.
- Điểm cách bản âm 4 cm có điện thế 300 V. > 5000·0,04 = 200 V.
+ Điểm chính giữa hai bản có điện thế 250 V. > 5000·0,05.
?ds Xét điện thế và hiệu điện thế.
+ Điện thế là đại lượng vô hướng. > Không có hướng.
- Điện thế tại một điểm tỉ lệ thuận với điện tích thử đặt tại đó. > Không phụ thuộc điện tích thử.
- Điểm có cường độ điện trường lớn thì điện thế nhất thiết lớn. > Hai đại lượng khác nhau, điện thế còn phụ thuộc mốc.
+ 1 V = 1 J/C. > Từ V = W : q.
?so Điện trường đều E = 2000 V/m. Hai điểm M, N trên một đường sức cách nhau 15 cm. Hiệu điện thế giữa hai điểm có độ lớn bao nhiêu? | 2000*.15 | V
> U = Ed = 2000·0,15 = 300 V.
?so Lực điện sinh công 0,6 mJ khi điện tích 5 μC đi từ A đến B. Tính U_AB. | .6e-3/5e-6 | V
> 0,6·10⁻³ : (5·10⁻⁶) = 120 V.
?so Biết V_A = 45 V và U_AB = −20 V. Điện thế tại B là bao nhiêu? | 65 | V
> V_B = V_A − U_AB = 45 − (−20) = 65 V.
# vd | Bài tập vận dụng | Trung bình | 45
? Hai bản phẳng cách nhau 6 cm, hiệu điện thế 300 V. Hiệu điện thế giữa hai điểm trên cùng một đường sức cách nhau 2 cm là
= 100 V
- 150 V
- 600 V
- 50 V
> U tỉ lệ với khoảng cách: 300·2/6.
? Electron chuyển động từ nghỉ qua hiệu điện thế 200 V. Động năng nó thu được là
= 3,2·10⁻¹⁷ J
- 3,2·10⁻²¹ J
- 200 J
- 8·10⁻²² J
~ gan(200*e_, 3.2e-17)
> W = eU = 1,6·10⁻¹⁹·200.
? Trong điện trường đều, M, N, P nằm trên một đường sức theo thứ tự đó, MN = 2 cm, NP = 3 cm, U_MN = 40 V. U_MP bằng
= 100 V
- 60 V
- 40 V
- 20 V
> E = 2000 V/m, MP = 5 cm.
? Khi một điện tích dương di chuyển từ nơi có điện thế thấp đến nơi có điện thế cao thì lực điện
= sinh công âm
- sinh công dương
- không sinh công
- sinh công dương rồi âm
> A = qU, U âm.
? Ion dương được thả nhẹ trong điện trường (chỉ chịu lực điện) sẽ
= chuyển động về nơi có điện thế thấp hơn
- chuyển động về nơi có điện thế cao hơn
- đứng yên
- chuyển động dọc theo nơi có điện thế như nhau
> Theo chiều E, điện thế giảm.
? Electron được thả nhẹ trong điện trường sẽ
= chuyển động từ nơi có điện thế thấp đến nơi có điện thế cao
- chuyển động từ nơi có điện thế cao đến nơi có điện thế thấp
- đứng yên
- chuyển động tròn đều
> Ngược chiều E.
? Giữa hai điểm M và N có U_MN = 100 V. Một electron đi từ N đến M thì công của lực điện là
= 1,6·10⁻¹⁷ J
- −1,6·10⁻¹⁷ J
- 1,6·10⁻²¹ J
- 100 J
~ gan(-e_*-100, 1.6e-17)
> A = (−e)·U_NM = (−e)(−100).
? Tia sét có điện lượng 25 C phóng giữa đám mây và mặt đất với hiệu điện thế 1,4·10⁸ V. Năng lượng của tia sét là
= 3,5·10⁹ J
- 5,6·10⁶ J
- 3,5·10⁷ J
- 1,8·10⁻⁷ J
~ gan(25*1.4e8, 3.5e9)
> A = qU.
? Một proton và một electron cùng được tăng tốc từ nghỉ qua hiệu điện thế có độ lớn U. Khi đó
= động năng bằng nhau, electron có tốc độ lớn hơn
- động năng bằng nhau, tốc độ bằng nhau
- proton có động năng lớn hơn
- electron có động năng lớn hơn
> W = eU như nhau, m khác nhau.
? Đồ thị điện thế V theo khoảng cách x tính từ bản dương giữa hai bản phẳng như hình. Cường độ điện trường bằng{{dt([(DO,"",[(0,60),(3,0)])],(0,3,1),(0,60,20),"x (cm)","V (V)")}}
= 2000 V/m
- 20 V/m
- 180 V/m
- 200 V/m
> E = 60 V : 0,03 m.
?ds Một electron bay từ bản âm sang bản dương của hai bản phẳng cách nhau 2 cm, U = 400 V, vận tốc đầu bằng 0.
+ Cường độ điện trường bằng 2·10⁴ V/m. > 400 : 0,02.
+ Động năng của electron tại bản dương là 6,4·10⁻¹⁷ J. > W = eU = 1,6·10⁻¹⁹·400.
- Thế năng của electron tăng 6,4·10⁻¹⁷ J. > Lực điện sinh công dương nên thế năng giảm 6,4·10⁻¹⁷ J.
- Nếu khoảng cách hai bản tăng gấp đôi, U giữ nguyên thì động năng tại bản dương giảm một nửa. > Động năng chỉ phụ thuộc U.
?ds Ba điểm A, B, C trong điện trường đều tạo thành tam giác vuông tại B. Đường sức song song với AB, chiều từ A đến B. AB = 4 cm, BC = 3 cm, E = 5000 V/m.
+ U_AB = 200 V. > 5000·0,04.
+ U_BC = 0. > BC vuông góc với đường sức.
- U_AC = 250 V. > U_AC = U_AB + U_BC = 200 V.
+ V_B = V_C. > Vì U_BC = 0.
?so Proton (m = 1,67·10⁻²⁷ kg, bỏ qua trọng lực) từ nghỉ qua hiệu điện thế 500 V. Động năng thu được bằng bao nhiêu (đơn vị 10⁻¹⁷ J)? | 8 | ·10⁻¹⁷ J
> W = eU = 1,6·10⁻¹⁹·500 = 8·10⁻¹⁷ J.
?so Hai bản phẳng cách nhau 5 cm có U = 200 V, bản âm nối đất. Điểm M cách bản dương 2 cm có điện thế bao nhiêu vôn? | 200/5*3 | V
> M cách bản âm 3 cm: V = 200·3 : 5 = 120 V.
?so Một hạt điện tích 2 μC đi từ A (V_A = 150 V) đến B, lực điện sinh công 0,1 mJ. Điện thế tại B là bao nhiêu? | 150-.1e-3/2e-6 | V
> U_AB = 10⁻⁴ : (2·10⁻⁶) = 50 V; V_B = 150 − 50 = 100 V.
?tl Trong điện trường đều E = 2500 V/m, hai điểm A, B cách nhau 8 cm, AB hợp với chiều đường sức góc 60°. Tính U_AB và công của lực điện khi electron đi từ A đến B.
~ gan(2500*.04, 100)
> d = AB·cos60° = 4 cm. U_AB = 2500·0,04 = 100 V.<br>A = −1,6·10⁻¹⁹·100 = −1,6·10⁻¹⁷ J. Lực điện cản trở chuyển động.
?tl Một electron có tốc độ 10⁷ m/s tại M bay đến N trong điện trường và dừng lại tại N. Biết m = 9,1·10⁻³¹ kg. Tính U_MN và cho biết điểm nào có điện thế cao hơn.
~ gan(.5*me*1e14, 4.55e-17) and gan(4.55e-17/e_, 284)
> Định lí động năng: 0 − ½mv² = (−e)U_MN nên U_MN = mv² : (2e) = 9,1·10⁻³¹·10¹⁴ : (3,2·10⁻¹⁹) ≈ 284 V.<br>U_MN > 0 nên M có điện thế cao hơn N.
# nc | Bài tập nâng cao | Nâng cao | 40
? Điện trường gần mặt đất coi là đều, hướng thẳng đứng xuống, E = 114 V/m. Chọn điện thế ở mặt đất bằng 0. Điện thế tại đỉnh một cột cao 3,5 m là
= 399 V
- −399 V
- 32,6 V
- 117,5 V
~ gan(114*3.5, 399)
> V = E·h = 114·3,5 = 399 V. Đi lên là ngược chiều đường sức nên điện thế tăng, V > 0.
? Trong điện trường đều, hai điểm M và N có V_M = V_N. Điện tích q đi từ M đến N theo một đường cong bất kì thì
= công của lực điện bằng 0
- lực điện tác dụng lên q luôn bằng 0
- công của lực điện phụ thuộc độ dài đường cong
- cường độ điện trường tại M bằng 0
> A_MN = q(V_M − V_N) = 0. Lực điện qE vẫn khác 0 dọc đường đi.
? Hạt alpha (điện tích 2e) từ nghỉ qua hiệu điện thế U có động năng so với proton qua cùng hiệu điện thế là
= gấp 2 lần
- gấp 4 lần
- bằng nhau
- bằng một nửa
> W = qU.
? Để tăng tốc electron từ nghỉ đạt tốc độ gấp đôi thì hiệu điện thế tăng tốc phải (bỏ qua hiệu ứng tương đối tính)
= tăng gấp bốn
- tăng gấp đôi
- tăng √2 lần
- giữ nguyên
> eU = ½mv² nên U tỉ lệ với v².
?ds Giọt thủy ngân điện tích q cân bằng giữa hai bản nằm ngang cách nhau d, hiệu điện thế U, bản dưới dương.
- Giọt thủy ngân mang điện âm. > E hướng lên, lực điện hướng lên nên q dương.
+ Khối lượng giọt: m = qU/(gd). > Từ qU/d = mg.
+ Tăng U thì giọt đi lên. > Lực điện lớn hơn trọng lực.
+ Giữ nguyên U, kéo hai bản ra xa hơn thì giọt rơi xuống. > E giảm.
?so Hạt bụi khối lượng 2·10⁻⁹ g cân bằng giữa hai bản nằm ngang cách nhau 1 cm, U = 250 V. Lấy g = 10 m/s². Điện tích hạt bụi bằng bao nhiêu (đơn vị 10⁻¹⁶ C)? | 2e-12*10*.01/250/1e-16 | ·10⁻¹⁶ C
> q = mgd : U = 2·10⁻¹²·10·0,01 : 250 = 8·10⁻¹⁶ C.
?so Electron bay qua hai điểm A, B, tốc độ tăng từ 2·10⁶ m/s lên 4·10⁶ m/s. Lấy m = 9,1·10⁻³¹ kg. Hiệu điện thế U_BA bằng bao nhiêu vôn? (Làm tròn đến hàng phần mười.) | round(.5*me*12e12/e_, 1) | V
> eU_BA = ½m(v_B² − v_A²) = ½·9,1·10⁻³¹·12·10¹² = 5,46·10⁻¹⁸ J; U_BA = 5,46·10⁻¹⁸ : 1,6·10⁻¹⁹ ≈ 34,1 V.
?tl Ba bản phẳng A, B, C song song, B ở giữa, AB = 5 cm, BC = 8 cm. Điện trường trong hai khoảng đều, E₁ = 4·10⁴ V/m hướng từ A đến B, E₂ = 5·10⁴ V/m hướng từ C đến B. Chọn điện thế bản A bằng 0, tính điện thế bản B và bản C.
~ gan(4e4*.05, 2000) and gan(5e4*.08, 4000)
> V_A − V_B = E₁·AB = 2000 V nên V_B = −2000 V.<br>V_C − V_B = E₂·BC = 4000 V nên V_C = 2000 V.
?tl Một quả cầu khối lượng 1 g mang điện tích 10⁻⁸ C đi từ M (V_M = 600 V) đến N (V_N = 0) trong điện trường, chỉ chịu lực điện. Tại N tốc độ là 20 cm/s. Tính tốc độ tại M.
~ gan(sqrt(.04-2*6e-6/1e-3), .167)
> A = q(V_M − V_N) = 6·10⁻⁶ J = ½m(v_N² − v_M²).<br>v_M² = 0,2² − 2·6·10⁻⁶ : 10⁻³ = 0,04 − 0,012 = 0,028 nên v_M ≈ 0,167 m/s = 16,7 cm/s.
""")
