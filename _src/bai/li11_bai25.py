from ly11 import bai
B = bai(25, "Năng lượng và công suất điện", "💡", """
⚡ | Năng lượng điện | A = UIt, đơn vị J và kWh
🔥 | Nhiệt lượng | Q = RI²t
💡 | Công suất điện | P = UI
🔋 | Nguồn điện | Công, công suất và hiệu suất
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Năng lượng điện
: a) Khi điện lượng q chuyển qua đoạn mạch có hiệu điện thế U, lực điện thực hiện công A = [[qU|q/U|U/q]].
: b) Vì q = It nên năng lượng điện tiêu thụ của đoạn mạch: [[A = UIt|A = UI/t|A = It/U]].
: c) 1 kWh = [[3,6·10⁶ J|3600 J|1000 J]].
: d) Dụng cụ đo năng lượng điện tiêu thụ trong gia đình là [[công tơ điện|ampe kế|vôn kế]].
@ Hoạt động 2. Nhiệt lượng tỏa ra trên vật dẫn
: a) Nếu đoạn mạch chỉ có điện trở, toàn bộ năng lượng điện chuyển hóa thành [[nhiệt năng|cơ năng|hóa năng]]: Q = [[RI²t|RIt|R²It]].
: b) Công thức khác: Q = [[(U²/R)t|U²Rt|(U/R)t]].
: c) Giữ nguyên R, tăng I gấp đôi thì nhiệt lượng tỏa ra trong cùng thời gian [[tăng 4 lần|tăng 2 lần|giảm 2 lần]].
: d) Với quạt điện, nhiệt lượng tỏa ra [[nhỏ hơn|lớn hơn|bằng]] năng lượng điện tiêu thụ vì phần lớn biến thành cơ năng.
@ Hoạt động 3. Công suất điện
: a) Công suất điện là năng lượng điện tiêu thụ trong [[một đơn vị thời gian|một đơn vị điện tích|toàn bộ thời gian]], đơn vị [[oát (W)|jun (J)|kilôoát giờ]].
: b) P = [[UI|U/I|I/U]]. Với đoạn mạch thuần điện trở: P = [[RI² = U²/R|R²I = U/R²|RI = U²R]].
: c) Bóng đèn ghi 220 V – 11 W hoạt động đúng 220 V có I = [[0,05 A|20 A|0,5 A]].
~ gan(11/220, .05)
@ Hoạt động 4. Năng lượng và công suất của nguồn điện
{{mach_er("nt","R")}}
: a) Công của nguồn điện: A<sub>ng</sub> = [[ℰIt|UIt|rI²t]], công suất của nguồn: P<sub>ng</sub> = [[ℰI|ℰ/I|I²r]].
: b) Công suất hao phí bên trong nguồn: [[rI²|RI²|ℰI]].
: c) Hiệu suất của nguồn: H = [[U/ℰ|ℰ/U|r/R]] = [[R/(R + r)|r/(R + r)|(R + r)/R]].
! năng lượng nguồn cung cấp bằng năng lượng tiêu thụ ở mạch ngoài cộng với năng lượng hao phí trong nguồn.
@@ II. Luyện tập
@ Bài 1. Mạch kín
ℰ = 12 V, r = 1 Ω, R = 5 Ω.
~ gan(10/12, .833)
: a) I = [[2 A|2,4 A|12 A]]; công suất của nguồn P<sub>ng</sub> = [[24 W|20 W|28,8 W]].
: b) Công suất tiêu thụ ở mạch ngoài P = [[20 W|24 W|4 W]]; công suất hao phí trong nguồn: [[4 W|20 W|2 W]].
: c) Hiệu suất H ≈ [[83%|17%|100%]].
@ Bài 2. Tiền điện
Một bếp điện 1500 W dùng mỗi ngày 2 giờ trong 30 ngày, giá giả định 2500 đồng/kWh.
: a) Năng lượng điện tiêu thụ: 1,5·2·30 = [[90 kWh|90 000 kWh|45 kWh]].
: b) Tiền điện: [[225 000 đồng|22 500 đồng|112 500 đồng]].
@w Bài 3. Trình bày lời giải
Ấm điện 220 V – 1000 W đun sôi 2 lít nước từ 25 °C mất bao lâu? Biết hiệu suất của ấm 90%, c = 4200 J/(kg·K), ấm dùng đúng 220 V.
~ gan(2*4200*75/.9, 7e5) and gan(7e5/1000, 700)
> Nhiệt lượng nước thu vào: Q = mcΔt = 2·4200·75 = 630 000 J.<br>Năng lượng điện cần: A = 630 000 : 0,9 = 700 000 J.<br>t = A : P = 700 s ≈ 11 phút 40 giây.
@@ III. Vận dụng
@w Bài 4. Dây nối nguội, dây may so nóng
Cùng một dòng điện chạy qua, vì sao dây may so của bếp điện nóng đỏ còn dây đồng nối tới bếp hầu như không nóng?
> Hai dây nối tiếp nên cùng I. Theo Q = RI²t, dây may so có điện trở lớn hơn dây đồng rất nhiều nên tỏa nhiệt nhiều hơn rất nhiều. Ngoài ra dây đồng dài, diện tích tỏa nhiệt lớn nên chỉ ấm nhẹ.
@w Bài 5. Tiết kiệm điện
So sánh năng lượng điện tiêu thụ trong 1000 giờ của đèn sợi đốt 60 W và đèn LED 9 W sáng tương đương. Với giá 2500 đồng/kWh thì tiết kiệm được bao nhiêu?
> Đèn sợi đốt: 60 kWh; đèn LED: 9 kWh. Tiết kiệm 51 kWh, tương ứng 51·2500 = 127 500 đồng cho mỗi bóng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Năng lượng điện tiêu thụ của một đoạn mạch là
= $A = UIt$
- $A = \dfrac{UI}{t}$
- $A = \dfrac{Ut}{I}$
- $A = UI^2t$
> A = qU, q = It.
? Công suất điện của một đoạn mạch là
= $P = UI$
- $P = \dfrac{U}{I}$
- $P = UIt$
- $P = \dfrac{I}{U}$
> P = A : t.
? Nhiệt lượng tỏa ra trên điện trở R trong thời gian t là
= $Q = RI^2t$
- $Q = R^2It$
- $Q = RIt$
- $Q = \dfrac{I^2t}{R}$
> Định luật Joule – Lenz.
? Đơn vị nào **không** phải đơn vị của năng lượng điện?
= W
- J
- kWh
- V·A·s
> W là đơn vị công suất.
? 1 kWh bằng
= 3 600 000 J
- 3600 J
- 1000 J
- 60 000 J
> 1000·3600.
? Công tơ điện dùng để đo
= năng lượng điện tiêu thụ
- cường độ dòng điện
- hiệu điện thế
- điện trở
> Số chỉ tính bằng kWh.
? Công suất của nguồn điện là
= $P_{ng} = \mathcal{E}I$
- $P_{ng} = \mathcal{E}It$
- $P_{ng} = UI$
- $P_{ng} = rI^2$
> Công của lực lạ trong một đơn vị thời gian.
? Đèn ghi 12 V – 6 W. Cường độ dòng điện định mức là
= 0,5 A
- 2 A
- 72 A
- 6 A
> I = P : U.
? Điện trở của đèn 12 V – 6 W khi sáng bình thường là
= 24 Ω
- 2 Ω
- 72 Ω
- 0,5 Ω
> R = U² : P.
? Điện trở 10 Ω có dòng 2 A chạy qua trong 1 phút tỏa nhiệt lượng
= 2400 J
- 40 J
- 1200 J
- 20 J
> 10·4·60.
? Tủ lạnh tiêu thụ công suất trung bình 50 W. Năng lượng điện tiêu thụ trong 1 ngày là
= 1,2 kWh
- 50 kWh
- 12 kWh
- 0,05 kWh
> 0,05·24.
? Thiết bị nào biến đổi gần như toàn bộ năng lượng điện thành nhiệt?
= Bàn là điện
- Quạt điện
- Đèn LED
- Máy bơm nước
> Bàn là chỉ có điện trở đốt nóng.
? Giữ nguyên U, khi điện trở của một bếp điện giảm một nửa thì công suất
= tăng gấp đôi
- giảm một nửa
- tăng gấp bốn
- không đổi
> P = U² : R.
? Hiệu suất của nguồn điện (ℰ, r) nối với điện trở R là
= $H = \dfrac{R}{R + r}$
- $H = \dfrac{r}{R + r}$
- $H = \dfrac{R + r}{R}$
- $H = \dfrac{R}{r}$
> H = U : ℰ.
? Hai điện trở R₁ < R₂ mắc nối tiếp. So sánh công suất tỏa nhiệt:
= P₁ < P₂
- P₁ > P₂
- P₁ = P₂
- không so sánh được
> Cùng I, P = RI².
?ds Một bàn là ghi 220 V – 1100 W, dùng ở hiệu điện thế 220 V.
+ Cường độ dòng điện qua bàn là bằng 5 A. > 1100 : 220.
+ Điện trở bàn là khi hoạt động là 44 Ω. > 220 : 5.
- Trong 30 phút bàn là tiêu thụ 1,1 kWh. > 0,55 kWh.
+ Trong 1 phút bàn là tỏa nhiệt 66 000 J. > 1100·60.
?ds Xét nguồn ℰ = 6 V, r = 1 Ω nối với R = 2 Ω.
+ Cường độ dòng điện bằng 2 A. > 6 : 3.
+ Công suất của nguồn là 12 W. > 6·2.
- Công suất tiêu thụ ở mạch ngoài là 12 W. > 2·4 = 8 W.
- Hiệu suất của nguồn là 50%. > 2 : 3 ≈ 66,7%.
?ds Nhận xét về năng lượng điện.
+ Số ghi trên công tơ tăng thêm 1 nghĩa là đã dùng thêm 1 kWh. > 1 số điện.
- Thiết bị công suất lớn luôn tiêu thụ nhiều năng lượng điện hơn thiết bị công suất nhỏ. > Còn phụ thuộc thời gian dùng.
+ Nhiệt lượng tỏa ra trên dây tỉ lệ với bình phương cường độ dòng điện. > Q = RI²t.
+ Dùng thiết bị ở hiệu điện thế thấp hơn định mức thì công suất nhỏ hơn định mức. > P giảm khi U giảm.
?so Máy lạnh công suất 1,2 kW chạy 5 giờ. Năng lượng điện tiêu thụ là bao nhiêu kWh? | 6 | kWh
> 1,2·5 = 6 kWh.
?so Dòng điện 0,5 A chạy qua đoạn mạch có U = 220 V. Công suất tiêu thụ là bao nhiêu? | 110 | W
> 220·0,5 = 110 W.
?so Nguồn 9 V phát dòng 0,4 A trong 5 phút. Công của nguồn điện là bao nhiêu? | 1080 | J
> A = 9·0,4·300 = 1080 J.
# vd | Bài tập vận dụng | Trung bình | 45
? Đèn 220 V – 100 W được mắc vào 110 V. Coi điện trở không đổi, công suất tiêu thụ của đèn là
= 25 W
- 50 W
- 100 W
- 200 W
> U giảm 2 lần nên P giảm 4 lần.
? Hai bóng đèn 220 V – 40 W và 220 V – 100 W mắc nối tiếp vào 220 V. Đèn nào sáng hơn (coi điện trở không đổi)?
= Đèn 40 W
- Đèn 100 W
- Sáng như nhau
- Cả hai sáng bình thường
> Cùng I, đèn 40 W có điện trở lớn hơn nên công suất lớn hơn.
? Ấm điện có hai dây điện trở. Dùng riêng dây 1 đun sôi nước mất 10 phút, dùng riêng dây 2 mất 15 phút. Mắc song song hai dây thì đun mất
= 6 phút
- 25 phút
- 12,5 phút
- 5 phút
> 1/t = 1/10 + 1/15.
? Cũng ấm trên, nếu mắc nối tiếp hai dây thì thời gian đun là (bỏ qua mất nhiệt)
= 25 phút
- 6 phút
- 12,5 phút
- 150 phút
> t = t₁ + t₂.
? Pin 3,7 V – 5000 mAh dự trữ năng lượng
= 66 600 J
- 18 500 J
- 18 000 J
- 1110 J
~ gan(3.7*5*3600, 66600)
> A = ℰq = 3,7·18 000.
? Động cơ điện dùng U = 24 V, I = 5 A, điện trở cuộn dây 0,8 Ω. Công suất cơ học động cơ sinh ra (bỏ qua ma sát) là
= 100 W
- 120 W
- 20 W
- 140 W
> UI − RI² = 120 − 20.
? Nguồn có ℰ = 10 V, r = 2 Ω. Công suất tiêu thụ ở mạch ngoài R = 3 Ω là
= 12 W
- 20 W
- 8 W
- 33 W
> I = 2 A, P = 3·4.
? Dây chì của cầu chì chịu được tối đa 10 A ở mạng 220 V. Tổng công suất tối đa của thiết bị dùng cùng lúc là
= 2200 W
- 22 W
- 220 W
- 4400 W
> P = UI.
? Nhiệt lượng tỏa ra trên dây tải điện giảm bao nhiêu lần khi cường độ dòng điện giảm 10 lần?
= 100 lần
- 10 lần
- 20 lần
- 1000 lần
> Q tỉ lệ với I².
? Một nhà dùng 5 đèn 20 W mỗi ngày 6 giờ. Trong 30 ngày, năng lượng điện tiêu thụ của các đèn là
= 18 kWh
- 180 kWh
- 3,6 kWh
- 0,6 kWh
> 0,1·6·30.
?ds Mạch gồm nguồn ℰ = 12 V, r = 1 Ω và R₁ = 6 Ω song song R₂ = 3 Ω.
+ Cường độ dòng điện mạch chính là 4 A. > R = 2 Ω; 12 : 3.
+ Công suất của nguồn là 48 W. > 12·4.
- Công suất tiêu thụ của R₁ lớn hơn của R₂. > Cùng U = 8 V, R₁ lớn hơn nên P₁ nhỏ hơn.
+ Công suất hao phí trong nguồn là 16 W. > 1·4².
?ds Bếp điện 220 V – 1600 W đun 1,5 kg nước từ 20 °C đến sôi trong 6 phút ở 220 V, c = 4200 J/(kg·K).
+ Nhiệt lượng nước thu vào là 504 kJ. > 1,5·4200·80.
+ Năng lượng điện tiêu thụ là 576 kJ. > 1600·360.
- Hiệu suất của bếp là 100%. > 504 : 576 = 87,5%.
+ Điện trở dây đốt khi hoạt động là 30,25 Ω. > 220² : 1600.
~ gan(504/576, .875) and gan(220**2/1600, 30.25)
?so Dây điện trở 50 Ω có dòng 2 A chạy qua, nhúng trong 1 kg nước (c = 4200 J/(kg·K)). Bỏ qua mất nhiệt, sau 210 s nhiệt độ nước tăng bao nhiêu độ? | 50*4*210/4200 | °C
> Q = 50·4·210 = 42 000 J; Δt = 42 000 : 4200 = 10 °C.
?so Nguồn có r = 0,5 Ω nối với R = 4,5 Ω. Hiệu suất của nguồn là bao nhiêu phần trăm? | 90 | %
> H = 4,5 : 5 = 0,9 = 90%.
?so Hai đèn giống nhau loại 6 V – 3 W mắc nối tiếp vào nguồn ℰ = 13 V thì sáng bình thường. Điện trở trong của nguồn là bao nhiêu? | 2 | Ω
> I = 0,5 A, U = 12 V; r = (13 − 12) : 0,5 = 2 Ω.
?tl Một gia đình mỗi ngày dùng: máy lạnh 900 W trong 8 giờ, tủ lạnh 60 W trong 24 giờ, đèn 100 W trong 5 giờ, nồi cơm 700 W trong 1 giờ. Tính năng lượng điện tiêu thụ trong 30 ngày và tiền điện với giá trung bình 2500 đồng/kWh (giả định).
~ gan(7.2+1.44+.5+.7, 9.84) and gan(9.84*30, 295.2) and gan(295.2*2500, 738000)
> Mỗi ngày: 7,2 + 1,44 + 0,5 + 0,7 = 9,84 kWh.<br>30 ngày: 295,2 kWh. Tiền điện: 295,2·2500 = 738 000 đồng.<br>Máy lạnh chiếm khoảng 73%, nên giảm thời gian dùng hoặc tăng nhiệt độ cài đặt là cách tiết kiệm hiệu quả nhất.
?tl Nguồn ℰ = 24 V, r = 2 Ω. Mạch ngoài gồm R₁ = 4 Ω nối tiếp đèn 12 V – 12 W. Đèn sáng thế nào? Tính công suất tiêu thụ thực tế của đèn và hiệu suất của nguồn (coi điện trở đèn không đổi).
~ gan(24/18, 4/3) and gan(12*16/9, 21.3) and gan(16/18, .889)
> R_đ = 12² : 12 = 12 Ω; I_đm = 1 A.<br>I = 24 : (2 + 4 + 12) = 4/3 ≈ 1,33 A > 1 A: đèn sáng quá mức, dễ cháy.<br>P_đ = 12·(4/3)² ≈ 21,3 W.<br>H = 16 : 18 ≈ 88,9%.
# nc | Bài tập nâng cao | Nâng cao | 40
? Nguồn (ℰ, r) nối với biến trở R. Công suất mạch ngoài lớn nhất khi
= R = r
- R = 0
- R = 2r
- R rất lớn
> $P = \dfrac{\mathcal{E}^2}{(\sqrt R + r/\sqrt R)^2}$ lớn nhất khi √R = r/√R.
? Công suất mạch ngoài lớn nhất mà nguồn ℰ = 12 V, r = 3 Ω cung cấp được là
= 12 W
- 48 W
- 24 W
- 36 W
> $P_{max} = \dfrac{\mathcal{E}^2}{4r} = \dfrac{144}{12}$.
? Khi công suất mạch ngoài lớn nhất thì hiệu suất của nguồn là
= 50%
- 100%
- 25%
- 75%
> R = r nên H = 1/2.
? Một đèn có điện trở R nối nguồn (ℰ, r) tiêu thụ cùng công suất với khi thay bằng điện trở 9 Ω; biết R = 4 Ω. Điện trở trong của nguồn là
= 6 Ω
- 6,5 Ω
- 5 Ω
- 36 Ω
> Hai giá trị R cho cùng P thỏa R₁R₂ = r².
?ds Nguồn ℰ = 20 V, r = 2 Ω nối với biến trở R.
+ Khi R = 8 Ω, công suất mạch ngoài là 32 W. > I = 2 A.
+ Khi R = 0,5 Ω, công suất mạch ngoài cũng là 32 W. > I = 8 A; 0,5·64 = 32.
- Công suất mạch ngoài lớn nhất là 100 W. > 400 : 8 = 50 W.
+ Ở hai trường hợp đầu, hiệu suất của nguồn khác nhau. > 80% và 20%.
?so Nguồn ℰ = 6 V, r = 2 Ω; điện trở R₁ = 1 Ω nối tiếp biến trở R_x. Công suất tiêu thụ trên R_x lớn nhất bằng bao nhiêu oát? | 36/12 | W
> Coi r' = r + R₁ = 3 Ω. P_max = 36 : (4·3) = 3 W khi R_x = 3 Ω.
?so Đường dây có điện trở 5 Ω truyền công suất 10 kW ở hiệu điện thế 2 kV (đầu nguồn). Công suất hao phí trên dây là bao nhiêu oát? | 125 | W
> I = 10 000 : 2000 = 5 A; ΔP = 5·25 = 125 W.
?tl Bếp điện có hai điện trở giống nhau R = 44 Ω dùng ở 220 V. Nêu các cách mắc và công suất tương ứng. Vì sao bếp thường có 3 mức nhiệt?
~ gan(220**2/44, 1100)
> Một điện trở: P = 220² : 44 = 1100 W.<br>Hai điện trở nối tiếp (88 Ω): 550 W.<br>Hai điện trở song song (22 Ω): 2200 W.<br>Công tắc xoay của bếp đổi giữa ba cách mắc này nên có ba mức nhiệt thấp, vừa, cao.
?tl Một ắc quy ℰ = 12 V, r = 0,1 Ω cấp điện cho động cơ kéo vật nặng 18 kg lên đều với tốc độ 0,25 m/s. Cuộn dây động cơ có điện trở 0,5 Ω. Lấy g = 10 m/s², bỏ qua ma sát. Tính cường độ dòng điện (lấy giá trị nhỏ hơn) và hiệu suất của cả hệ.
~ gan(.6*25+45, 60) and gan(45/60, .75)
> Công suất cơ: P = mgv = 180·0,25 = 45 W.<br>Bảo toàn năng lượng: ℰI = P + (r + R_đc)I², tức là 12I = 45 + 0,6I².<br>0,6I² − 12I + 45 = 0 có nghiệm I = 5 A và I = 15 A. Lấy I = 5 A (hao phí ít hơn).<br>H = 45 : (12·5) = 75%.
""")
