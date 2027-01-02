from ly11 import bai
B = bai(21, "Tụ điện", "🔌", """
🔌 | Tụ điện | Hai vật dẫn ngăn cách bởi điện môi
📦 | Điện dung | C = Q/U, đơn vị fara
🔀 | Ghép tụ điện | Nối tiếp và song song
📸 | Năng lượng | Đèn flash, máy khử rung tim
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Tụ điện
: a) Tụ điện gồm hai [[vật dẫn|vật cách điện|nam châm]] đặt gần nhau, ngăn cách nhau bằng môi trường [[cách điện (điện môi)|dẫn điện|chân không tuyệt đối]].
: b) Nối hai bản tụ với hai cực của nguồn điện là [[tích điện|phóng điện]] cho tụ điện.
: c) Hai bản tụ khi đã tích điện có điện tích [[bằng nhau về độ lớn, trái dấu|bằng nhau, cùng dấu|khác nhau về độ lớn]].
: d) Điện tích của tụ điện được quy ước là điện tích của bản [[dương|âm]].
@ Hoạt động 2. Điện dung
Thay đổi hiệu điện thế đặt vào một tụ điện và đo điện tích.{{bang("U (V)|10|20|30;;Q (μC)|47|94|141")}}
: a) Tỉ số Q/U trong các lần đo bằng [[4,7 μF|470 μF|0,21 μF]], [[không đổi|tăng theo U|giảm theo U]].
: b) Điện dung: C = [[Q/U|U/Q|Q·U]], đặc trưng cho khả năng [[tích điện của tụ điện|dẫn điện của tụ điện|cách điện của tụ điện]].
: c) Đơn vị điện dung là [[fara (F)|culông (C)|vôn (V)]].
: d) 1 μF = [[10⁻⁶ F|10⁻³ F|10⁻⁹ F]]; 1 pF = [[10⁻¹² F|10⁻⁶ F|10⁻⁹ F]].
! trên vỏ tụ điện thường ghi điện dung và hiệu điện thế lớn nhất được đặt vào. Vượt quá giá trị này, lớp điện môi có thể bị đánh thủng.
@ Hoạt động 3. Ghép tụ điện
{{tu("nt","C₁","C₂")}}{{tu("ss","C₁","C₂")}}
% U = U₁ = U₂ | U = U₁ + U₂ | C = C₁ + C₂ | 1/C = 1/C₁ + 1/C₂ | Q = Q₁ = Q₂ | Q = Q₁ + Q₂
* Ghép song song, hiệu điện thế :: U = U₁ = U₂
* Ghép song song, điện tích :: Q = Q₁ + Q₂
* Ghép song song, điện dung tương đương :: C = C₁ + C₂
* Ghép nối tiếp, hiệu điện thế :: U = U₁ + U₂
* Ghép nối tiếp, điện tích :: Q = Q₁ = Q₂
* Ghép nối tiếp, điện dung tương đương :: 1/C = 1/C₁ + 1/C₂
! nhớ ngược với điện trở: tụ ghép song song thì cộng điện dung.
@ Hoạt động 4. Năng lượng của tụ điện
$W = \dfrac{1}{2}QU = \dfrac{1}{2}CU^2 = \dfrac{Q^2}{2C}$
: a) Tụ điện tích điện có dự trữ năng lượng, dưới dạng [[năng lượng điện trường|năng lượng hóa học|nhiệt năng]].
: b) Tăng U gấp đôi thì năng lượng [[tăng 4 lần|tăng 2 lần|không đổi]].
: c) C = 10 μF, U = 200 V: W = [[0,2 J|2·10⁻³ J|0,4 J|200 J]].
~ gan(.5*10e-6*200**2, .2)
@@ II. Luyện tập
@ Bài 1. Đọc thông số tụ điện
Trên vỏ một tụ điện ghi 220 μF – 25 V.
~ gan(220e-6*25, 5.5e-3) and gan(.5*220e-6*625, .069, .01)
: a) 220 μF là [[điện dung|điện tích|năng lượng]] của tụ điện.
: b) 25 V là hiệu điện thế [[lớn nhất được đặt vào hai bản tụ|nhỏ nhất để tụ hoạt động|luôn có giữa hai bản tụ]].
: c) Điện tích lớn nhất tụ tích được là [[5,5 mC|8,8 μC|5,5 μC]].
: d) Nối tụ với nguồn 12 V, điện tích của tụ là [[2,64 mC|5,5 mC|18,3 μC]].
@ Bài 2. Bộ tụ điện hỗn hợp
{{tu("hh","C₁","C₂","C₃")}}
C₁ = 6 μF, C₂ = 1 μF, C₃ = 2 μF, U = 12 V.
~ gan(6*3/9, 2) and gan(24/6, 4) and gan(24/3, 8)
: a) C₂₃ = [[3 μF|0,67 μF|2 μF]].
: b) Điện dung của bộ tụ C = [[2 μF|9 μF|18 μF]].
: c) Điện tích bộ tụ Q = [[24 μC|108 μC|6 μC]] = Q₁.
: d) U₁ = [[4 V|8 V|12 V]], U₂ = U₃ = [[8 V|4 V|12 V]].
@w Bài 3. Trình bày lời giải
Hai tụ điện C₁ = 3 μF và C₂ = 6 μF ghép nối tiếp vào hiệu điện thế 90 V. Tính điện dung tương đương, điện tích và hiệu điện thế mỗi tụ.
> C = 3·6 : 9 = 2 μF. Q = CU = 180 μC = Q₁ = Q₂.<br>U₁ = 180 : 3 = 60 V; U₂ = 180 : 6 = 30 V. Kiểm tra: 60 + 30 = 90 V.
@@ III. Vận dụng
@w Bài 4. Đèn flash máy ảnh
Vì sao đèn flash cần tụ điện mà không nối thẳng bóng đèn với pin?
> Đèn flash cần năng lượng lớn trong thời gian rất ngắn. Pin chỉ cung cấp công suất nhỏ. Tụ điện tích năng lượng từ pin trong vài giây rồi phóng điện rất nhanh qua đèn, tạo công suất lớn nên đèn lóe sáng mạnh.
@w Bài 5. An toàn
Vì sao khi sửa ti vi, lò vi sóng dù đã rút phích cắm vẫn có thể bị điện giật?
> Trong máy có các tụ điện điện dung lớn, hiệu điện thế cao, còn giữ điện tích sau khi ngắt nguồn. Chạm vào hai bản tụ, tụ sẽ phóng điện qua người. Thợ sửa phải cho tụ phóng hết điện trước.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Tụ điện là hệ thống gồm
= hai vật dẫn đặt gần nhau, ngăn cách bằng điện môi
- hai vật dẫn đặt tiếp xúc nhau
- hai điện môi đặt gần nhau
- một vật dẫn đặt trong điện môi
> Theo định nghĩa.
? Điện dung của tụ điện được tính bằng
= $C = \dfrac{Q}{U}$
- $C = \dfrac{U}{Q}$
- $C = QU$
- $C = \dfrac{1}{2}QU$
> Theo định nghĩa.
? Đơn vị của điện dung là
= fara
- culông
- vôn
- jun
> 1 F = 1 C/V.
? Điện dung của một tụ điện xác định
= không phụ thuộc Q và U
- tỉ lệ thuận với Q
- tỉ lệ nghịch với U
- tỉ lệ thuận với U
> Tỉ số Q/U không đổi.
? 1 nF bằng
= 10⁻⁹ F
- 10⁻¹² F
- 10⁻⁶ F
- 10⁻³ F
> nano là 10⁻⁹.
? Tụ điện 20 μF nối với hiệu điện thế 12 V có điện tích
= 240 μC
- 1,67 μC
- 0,6 μC
- 32 μC
> Q = CU.
? Năng lượng của tụ điện tích điện là
= $W = \dfrac{1}{2}CU^2$
- $W = CU^2$
- $W = \dfrac{1}{2}CU$
- $W = \dfrac{1}{2}QU^2$
> W = QU/2 = CU²/2.
? Hai tụ điện ghép song song có điện dung tương đương
= $C = C_1 + C_2$
- $C = \dfrac{C_1C_2}{C_1 + C_2}$
- $C = C_1 - C_2$
- $C = \dfrac{C_1 + C_2}{2}$
> Điện dung cộng lại khi ghép song song.
? Hai tụ điện ghép nối tiếp có điện dung tương đương
= $C = \dfrac{C_1C_2}{C_1 + C_2}$
- $C = C_1 + C_2$
- $C = \dfrac{C_1 + C_2}{C_1C_2}$
- $C = C_1C_2$
> Từ 1/C = 1/C₁ + 1/C₂.
? Hai tụ điện 4 μF ghép nối tiếp có điện dung tương đương
= 2 μF
- 8 μF
- 4 μF
- 16 μF
> 4 : 2.
? Khi ghép nối tiếp các tụ điện (ban đầu chưa tích điện), các tụ có cùng
= điện tích
- hiệu điện thế
- điện dung
- năng lượng
> Q = Q₁ = Q₂.
? Trên vỏ tụ điện ghi 100 μF – 16 V. Số 16 V cho biết
= hiệu điện thế lớn nhất được đặt vào tụ
- hiệu điện thế luôn có giữa hai bản
- hiệu điện thế nhỏ nhất để tụ tích điện
- điện thế của bản dương
> Vượt quá thì có thể hỏng tụ.
? Khi tụ điện phóng điện thì
= điện tích và hiệu điện thế giữa hai bản giảm dần về 0
- điện dung giảm dần về 0
- điện tích tăng dần
- hiệu điện thế không đổi
> Điện dung không đổi, Q và U cùng giảm.
? Chất nào thích hợp để đặt giữa hai bản của tụ điện?
= Giấy tẩm paraffin
- Nhôm
- Nước muối
- Than chì
> Phải là điện môi.
? Ứng dụng nào sau đây **không** dựa vào tụ điện?
= Dây tóc bóng đèn sợi đốt
- Đèn flash máy ảnh
- Máy khử rung tim
- Mạch lọc trong bộ sạc
> Bóng sợi đốt dựa vào tác dụng nhiệt của dòng điện.
?ds Tụ điện có điện dung 50 μF được nối vào nguồn 20 V.
+ Điện tích của tụ là 10⁻³ C. > 50·10⁻⁶·20.
+ Năng lượng của tụ là 0,01 J. > ½·10⁻³·20.
- Tăng U lên 40 V thì điện dung thành 100 μF. > Điện dung không đổi.
+ Hai bản tụ mang điện tích trái dấu, cùng độ lớn. > Đặc điểm của tụ tích điện.
~ gan(50e-6*20, 1e-3) and gan(.5*1e-3*20, .01)
?ds Hai tụ điện C₁ = 2 μF, C₂ = 3 μF ghép song song vào U = 10 V.
+ Điện dung tương đương là 5 μF. > 2 + 3.
+ Hiệu điện thế hai tụ bằng nhau. > Đều bằng 10 V.
- Điện tích hai tụ bằng nhau. > Q₁ = 20 μC, Q₂ = 30 μC.
+ Điện tích của bộ tụ là 50 μC. > 5·10.
?ds Xét đồ thị điện tích Q theo hiệu điện thế U của một tụ điện.{{dt([(DO,"",[(0,0),(6,120)])],(0,6,2),(0,120,40),"U (V)","Q (μC)")}}
+ Đồ thị là đường thẳng qua gốc tọa độ. > Q = CU.
+ Điện dung của tụ là 20 μF. > 120 : 6.
- Độ dốc của đồ thị càng lớn thì điện dung càng nhỏ. > Độ dốc chính là C.
+ Ở U = 4 V, năng lượng của tụ là 160 μJ. > ½·20·4² = 160.
?so Tụ điện 47 μF được tích điện đến 10 V. Điện tích của tụ là bao nhiêu μC? | 470 | μC
> Q = 47·10 = 470 μC.
?so Ba tụ điện 2 μF, 3 μF, 5 μF ghép song song. Điện dung tương đương là bao nhiêu? | 10 | μF
> 2 + 3 + 5 = 10 μF.
?so Tụ điện 200 μF được tích điện đến 30 V. Năng lượng của tụ là bao nhiêu jun? | .5*200e-6*900 | J
> W = ½·200·10⁻⁶·30² = 0,09 J.
# vd | Bài tập vận dụng | Trung bình | 45
? Hai tụ điện 10 μF và 15 μF ghép nối tiếp vào 50 V. Điện tích mỗi tụ là
= 300 μC
- 500 μC
- 750 μC
- 1250 μC
> C = 150 : 25 = 6 μF; Q = 6·50.
? Hai tụ điện C₁ = 1 μF, C₂ = 4 μF ghép nối tiếp vào 10 V. Hiệu điện thế hai đầu C₁ là
= 8 V
- 2 V
- 5 V
- 10 V
> Cùng Q nên U tỉ lệ nghịch với C: U₁ = 4U₂.
? Có ba tụ điện giống nhau 6 μF. Để được bộ tụ có điện dung 4 μF phải ghép
= hai tụ song song rồi nối tiếp với tụ thứ ba
- ba tụ nối tiếp
- ba tụ song song
- hai tụ nối tiếp rồi song song với tụ thứ ba
> 12 nối tiếp 6: 72 : 18 = 4.
? Bộ tụ điện ở hình sau có C₁ = C₂ = 4 μF, C₃ = 3 μF. Điện dung tương đương là{{tu("hs","C₁","C₂","C₃")}}
= 5 μF
- 11 μF
- 2,2 μF
- 7 μF
> C₁₂ = 2 μF, song song với 3 μF.
? Tụ điện được tích điện đến hiệu điện thế U rồi ngắt khỏi nguồn. Nối hai bản tụ này với hai bản của một tụ giống hệt chưa tích điện. Hiệu điện thế sau khi nối là
= U/2
- U
- 2U
- U/4
> Điện tích chia đôi cho hai tụ giống nhau.
? Tăng hiệu điện thế giữa hai bản tụ điện từ 10 V lên 30 V thì năng lượng của tụ
= tăng 9 lần
- tăng 3 lần
- tăng 6 lần
- không đổi
> W tỉ lệ với U².
? Máy khử rung tim có tụ điện 20 μF tích điện đến 6000 V. Năng lượng tích trữ là
= 360 J
- 720 J
- 0,06 J
- 120 J
~ gan(.5*20e-6*36e6, 360)
> W = ½CU².
? Hai tụ C₁ = 2 μF (chịu được tối đa 100 V) và C₂ = 3 μF (chịu được tối đa 60 V) ghép song song. Hiệu điện thế lớn nhất đặt vào bộ tụ là
= 60 V
- 100 V
- 160 V
- 80 V
> Hiệu điện thế hai tụ bằng nhau nên lấy giá trị nhỏ hơn.
? Một tụ điện có C = 5 nF, khoảng cách hai bản 2 mm, điện tích 10⁻⁶ C. Cường độ điện trường giữa hai bản là
= 10⁵ V/m
- 200 V/m
- 10² V/m
- 4·10⁵ V/m
~ gan(1e-6/5e-9/2e-3, 1e5)
> U = Q : C = 200 V; E = 200 : 0,002.
? Một đèn flash có tụ 100 μF tích điện đến 300 V, phóng hết trong 1 ms. Công suất phóng điện trung bình là
= 4500 W
- 4,5 W
- 9000 W
- 30 W
~ gan(.5*100e-6*9e4/1e-3, 4500)
> W = 4,5 J; P = 4,5 : 10⁻³.
?ds Hai tụ điện C₁ = 4 μF, C₂ = 12 μF ghép nối tiếp vào U = 24 V.
+ Điện dung tương đương là 3 μF. > 48 : 16.
+ Điện tích mỗi tụ là 72 μC. > 3·24.
- Hiệu điện thế hai đầu C₁ là 6 V. > 72 : 4 = 18 V.
+ Năng lượng của tụ C₁ lớn hơn tụ C₂. > W = Q²/(2C), C nhỏ hơn thì W lớn hơn.
?ds Tụ C₁ = 3 μF tích điện đến 100 V, ngắt khỏi nguồn rồi nối song song với tụ C₂ = 2 μF chưa tích điện.
+ Điện tích ban đầu của C₁ là 300 μC. > 3·100.
+ Hiệu điện thế chung sau khi nối là 60 V. > 300 : 5.
- Điện tích của C₂ sau khi nối là 180 μC. > 2·60 = 120 μC.
- Tổng năng lượng của hệ được giữ nguyên. > Trước 15 mJ, sau ½·5·60² = 9 mJ, phần còn lại tỏa nhiệt ở dây nối.
~ gan(.5*3e-6*1e4, 15e-3) and gan(.5*5e-6*3600, 9e-3)
?so Hai tụ điện ghép nối tiếp có điện dung 6 μF và 3 μF, hiệu điện thế hai đầu bộ là 18 V. Hiệu điện thế hai đầu tụ 6 μF là bao nhiêu? | 6 | V
> C = 2 μF, Q = 36 μC, U₁ = 36 : 6 = 6 V.
?so Một tụ điện có điện tích 6 mC khi hiệu điện thế là 120 V. Điện dung của tụ là bao nhiêu μF? | 6e-3/120*1e6 | μF
> C = 6·10⁻³ : 120 = 5·10⁻⁵ F = 50 μF.
?so Cần ghép song song một tụ bao nhiêu μF với tụ 15 μF để được bộ tụ tích điện tích 300 μC ở hiệu điện thế 12 V? | 300/12-15 | μF
> C = 300 : 12 = 25 μF; cần thêm 25 − 15 = 10 μF.
?tl Cho bộ tụ như hình: C₁ = 3 μF, C₂ = 6 μF, C₃ = 4 μF, U_AB = 30 V. Tính điện dung bộ tụ, điện tích và hiệu điện thế mỗi tụ.{{tu("hs","C₁","C₂","C₃")}}
> C₁₂ = 18 : 9 = 2 μF; C = 2 + 4 = 6 μF.<br>Q₃ = 4·30 = 120 μC, U₃ = 30 V.<br>Q₁ = Q₂ = 2·30 = 60 μC; U₁ = 60 : 3 = 20 V; U₂ = 60 : 6 = 10 V.
?tl Trên vỏ hai tụ điện ghi 2 μF – 50 V và 4 μF – 50 V. Ghép nối tiếp hai tụ. Tính hiệu điện thế lớn nhất được đặt vào bộ tụ.
> Ghép nối tiếp: Q₁ = Q₂. Q₁max = 2·50 = 100 μC, Q₂max = 4·50 = 200 μC. Vì hai tụ cùng điện tích nên Q ≤ 100 μC.<br>C = 2·4 : 6 = 4/3 μF. U_max = 100 : (4/3) = 75 V (U₁ = 50 V, U₂ = 25 V).
# nc | Bài tập nâng cao | Nâng cao | 40
? Tụ điện phẳng nối với nguồn rồi ngắt khỏi nguồn, sau đó đưa hai bản ra xa nhau (điện dung giảm). Khi đó
= điện tích không đổi, hiệu điện thế tăng
- điện tích giảm, hiệu điện thế không đổi
- điện tích không đổi, hiệu điện thế giảm
- điện tích tăng, hiệu điện thế tăng
> Q không đổi vì cô lập; U = Q/C tăng.
? Tụ điện vẫn nối với nguồn, đưa chất điện môi vào giữa hai bản làm điện dung tăng gấp 3. Năng lượng của tụ
= tăng gấp 3
- giảm 3 lần
- không đổi
- tăng gấp 9
> U không đổi, W = CU²/2.
? Có n tụ điện giống nhau điện dung C. Điện dung khi ghép song song gấp bao nhiêu lần khi ghép nối tiếp?
= n²
- n
- 2n
- 1/n
> nC : (C/n).
? Bộ tụ gồm hai tụ giống nhau ghép song song có năng lượng W₁, ghép nối tiếp có năng lượng W₂ (cùng hiệu điện thế nguồn). Tỉ số W₁/W₂ bằng
= 4
- 2
- 1
- 1/4
> C₁ = 2C, C₂ = C/2.
?ds Tụ điện phẳng trong không khí có $C = \dfrac{\varepsilon_0S}{d}$, S là diện tích mỗi bản, d là khoảng cách giữa hai bản.
+ Giảm d một nửa thì C tăng gấp đôi. > C tỉ lệ nghịch với d.
+ Tăng S gấp đôi thì C tăng gấp đôi. > C tỉ lệ thuận với S.
- Tăng U gấp đôi thì C tăng gấp đôi. > C không phụ thuộc U.
+ Tụ xoay trong máy thu thanh thay đổi điện dung bằng cách thay đổi phần diện tích đối diện của các bản. > Nguyên lí tụ xoay.
?so Tụ C₁ = 2 μF tích điện đến 300 V, tụ C₂ = 3 μF tích điện đến 200 V. Nối các bản cùng dấu với nhau. Hiệu điện thế của bộ tụ là bao nhiêu? | 1200/5 | V
> Q = 600 + 600 = 1200 μC; C = 5 μF; U = 1200 : 5 = 240 V.
?so Với hai tụ ở câu trên (cùng giá trị ban đầu), nếu nối bản dương của tụ này với bản âm của tụ kia thì hiệu điện thế cuối cùng là bao nhiêu? | 0 | V
> Hai điện tích 600 μC và 600 μC trung hòa hết nên U = 0 V.
?tl Một tụ điện 1000 μF nạp đến 12 V được dùng thắp một đèn LED tiêu thụ công suất trung bình 20 mW, đèn tắt khi hiệu điện thế tụ còn 2 V. Ước tính thời gian đèn sáng.
~ gan(.5*1e-3*(144-4), .07) and gan(.07/.02, 3.5)
> Năng lượng tụ cung cấp: W = ½C(U₁² − U₂²) = ½·10⁻³·(144 − 4) = 0,07 J.<br>t = 0,07 : 0,02 = 3,5 s.
?tl Cho 4 tụ điện giống nhau, điện dung 12 μF. Nêu cách ghép để được bộ tụ có điện dung (a) 12 μF, (b) 16 μF, (c) 9 μF.
~ gan(24*24/48, 12) and gan(12+12/3, 16) and gan(36*12/48, 9)
> a) Hai cặp, mỗi cặp 2 tụ song song (24 μF), hai cặp nối tiếp: 24 : 2 = 12 μF.<br>b) Ba tụ nối tiếp (4 μF) rồi song song với tụ thứ tư: 4 + 12 = 16 μF.<br>c) Ba tụ song song (36 μF) nối tiếp với tụ thứ tư: 36·12 : 48 = 9 μF.
""")
