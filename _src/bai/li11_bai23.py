from ly11 import bai
B = bai(23, "Điện trở. Định luật Ohm", "Ω", """
Ω | Điện trở | R = U/I, đơn vị ôm
📈 | Đường đặc trưng vôn–ampe | Đồ thị I theo U
🔥 | Điện trở và nhiệt độ | Kim loại, nhiệt điện trở NTC và PTC
🔀 | Ghép điện trở | Nối tiếp, song song
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Điện trở và định luật Ohm
Đo hiệu điện thế và cường độ dòng điện qua một vật dẫn kim loại ở nhiệt độ không đổi.{{bang("U (V)|2|4|6|8;;I (A)|0,1|0,2|0,3|0,4")}}
: a) Tỉ số U/I trong các lần đo bằng [[20 Ω|0,05 Ω|2 Ω]] và [[không đổi|tăng dần|giảm dần]].
: b) Điện trở R = U/I đặc trưng cho [[mức độ cản trở dòng điện của vật dẫn|khả năng tích điện của vật dẫn|độ nóng của vật dẫn]].
: c) Đơn vị điện trở là ôm: 1 Ω = [[1 V/A|1 A/V|1 V·A]].
: d) Định luật Ohm: cường độ dòng điện chạy qua vật dẫn kim loại (nhiệt độ không đổi) [[tỉ lệ thuận|tỉ lệ nghịch]] với hiệu điện thế và [[tỉ lệ nghịch|tỉ lệ thuận]] với điện trở.
@ Hoạt động 2. Đường đặc trưng vôn–ampe
{{dt([(DO,"(1)",[(0,0),(8,.8)]),(XA,"(2)",[(0,0),(8,.4)])],(0,8,2),(0,1,.2),"U (V)","I (A)")}}
: a) Đường đặc trưng vôn–ampe của vật dẫn kim loại ở nhiệt độ xác định là [[đoạn thẳng qua gốc tọa độ|đường cong|đường thẳng song song trục U]].
: b) Điện trở của vật (1) là [[10 Ω|0,1 Ω|8 Ω]], của vật (2) là [[20 Ω|0,05 Ω|4 Ω]].
: c) Trên đồ thị I theo U, đường càng dốc thì điện trở càng [[nhỏ|lớn]].
@ Hoạt động 3. Ảnh hưởng của nhiệt độ
% Tăng khi nhiệt độ tăng | Giảm mạnh khi nhiệt độ tăng | Tăng rất mạnh khi vượt một nhiệt độ nhất định
* Điện trở dây kim loại, dây tóc bóng đèn :: Tăng khi nhiệt độ tăng
* Điện trở nhiệt NTC :: Giảm mạnh khi nhiệt độ tăng
* Điện trở nhiệt PTC :: Tăng rất mạnh khi vượt một nhiệt độ nhất định
! kim loại nóng lên thì các ion ở nút mạng dao động mạnh hơn, cản trở electron nhiều hơn. Vì vậy đường đặc trưng vôn–ampe của đèn sợi đốt là đường cong.
@ Hoạt động 4. Điện trở của dây dẫn và ghép điện trở
: a) $R = \rho\dfrac{\ell}{S}$: dây càng dài thì R càng [[lớn|nhỏ]], dây càng to thì R càng [[nhỏ|lớn]].
: b) R₁ = 6 Ω nối tiếp R₂ = 3 Ω: R = [[9 Ω|2 Ω|18 Ω]].
: c) R₁ = 6 Ω song song R₂ = 3 Ω: R = [[2 Ω|9 Ω|4,5 Ω]].
@@ II. Luyện tập
@ Bài 1. Mạch hỗn hợp
{{mach_dt("hh","R₁","R₂","R₃")}}
R₁ = 5 Ω, R₂ = 10 Ω, R₃ = 15 Ω, U = 22 V.
~ gan(150/25, 6) and gan(22/11, 2)
: a) R₂₃ = [[6 Ω|25 Ω|12,5 Ω]], điện trở tương đương R = [[11 Ω|30 Ω|6 Ω]].
: b) Cường độ dòng điện mạch chính I = [[2 A|0,73 A|3,7 A]].
: c) U₁ = [[10 V|12 V|22 V]], U₂₃ = [[12 V|10 V|22 V]].
: d) I₂ = [[1,2 A|0,8 A|2 A]], I₃ = [[0,8 A|1,2 A|2 A]].
@w Bài 2. Trình bày lời giải
Một dây đồng dài 100 m, tiết diện 2 mm², điện trở suất của đồng 1,7·10⁻⁸ Ω·m. Tính điện trở của dây và hiệu điện thế hai đầu dây khi có dòng 4 A.
~ gan(1.7e-8*100/2e-6, .85)
> R = ρℓ : S = 1,7·10⁻⁸·100 : (2·10⁻⁶) = 0,85 Ω. U = IR = 4·0,85 = 3,4 V.
@w Bài 3. Nhận xét đồ thị
Đường đặc trưng vôn–ampe của một bóng đèn sợi đốt cong dần về phía trục U khi U tăng. Giải thích.
> Khi U tăng, dòng điện tăng làm dây tóc nóng lên, điện trở dây tóc tăng. Vì vậy I tăng chậm hơn so với tỉ lệ thuận, đồ thị I theo U cong về phía trục U.
@@ III. Vận dụng
@ Bài 4. Nhiệt điện trở trong đời sống
% NTC | PTC
* Cảm biến nhiệt độ, nhiệt kế điện tử: nhiệt độ tăng thì điện trở giảm rõ rệt :: NTC
* Bảo vệ mạch: quá nóng thì điện trở tăng vọt, gần như ngắt dòng điện :: PTC
@w Bài 5. Đèn hay cháy lúc vừa bật
Vì sao bóng đèn sợi đốt thường bị đứt dây tóc đúng lúc vừa bật công tắc?
> Khi nguội, điện trở dây tóc nhỏ hơn nhiều lần so với khi sáng. Vừa bật, dòng điện qua đèn lớn hơn nhiều dòng điện định mức, dây tóc nóng đột ngột. Chỗ dây đã mòn, mảnh sẽ dễ bị đứt.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Điện trở của một vật dẫn được xác định bằng công thức
= $R = \dfrac{U}{I}$
- $R = UI$
- $R = \dfrac{I}{U}$
- $R = \dfrac{U}{I^2}$
> Theo định nghĩa.
? Đơn vị của điện trở là
= ôm
- ampe
- vôn
- fara
> Kí hiệu Ω.
? Theo định luật Ohm, cường độ dòng điện qua vật dẫn kim loại ở nhiệt độ không đổi
= tỉ lệ thuận với hiệu điện thế hai đầu vật dẫn
- tỉ lệ nghịch với hiệu điện thế hai đầu vật dẫn
- tỉ lệ thuận với điện trở
- không phụ thuộc hiệu điện thế
> I = U : R.
? Đường đặc trưng vôn–ampe của vật dẫn kim loại ở nhiệt độ không đổi là
= đoạn thẳng đi qua gốc tọa độ
- đường parabol
- đường hypebol
- đường thẳng song song với trục hiệu điện thế
> I tỉ lệ thuận với U.
? Khi nhiệt độ tăng, điện trở của dây kim loại
= tăng
- giảm
- không đổi
- bằng 0
> Các ion mạng tinh thể dao động mạnh hơn, cản trở electron nhiều hơn.
? Điện trở nhiệt NTC có đặc điểm
= điện trở giảm khi nhiệt độ tăng
- điện trở tăng khi nhiệt độ tăng
- điện trở không phụ thuộc nhiệt độ
- điện trở luôn bằng 0
> NTC: hệ số nhiệt âm.
? Điện trở của dây dẫn hình trụ đồng chất được tính bằng
= $R = \rho\dfrac{\ell}{S}$
- $R = \rho\dfrac{S}{\ell}$
- $R = \rho\ell S$
- $R = \dfrac{\ell}{\rho S}$
> ρ là điện trở suất.
? Vật dẫn có điện trở 15 Ω đặt vào hiệu điện thế 6 V. Cường độ dòng điện là
= 0,4 A
- 2,5 A
- 90 A
- 9 A
> 6 : 15.
? Dòng điện 0,3 A chạy qua điện trở 40 Ω. Hiệu điện thế hai đầu điện trở là
= 12 V
- 133 V
- 40,3 V
- 1,2 V
> U = IR.
? Nếu hiệu điện thế hai đầu một điện trở tăng 3 lần thì cường độ dòng điện
= tăng 3 lần
- giảm 3 lần
- tăng 9 lần
- không đổi
> I tỉ lệ thuận với U.
? Hai điện trở 8 Ω và 12 Ω nối tiếp có điện trở tương đương
= 20 Ω
- 4,8 Ω
- 96 Ω
- 4 Ω
> 8 + 12.
? Hai điện trở 8 Ω và 24 Ω song song có điện trở tương đương
= 6 Ω
- 32 Ω
- 16 Ω
- 3 Ω
> 192 : 32.
? Nguyên nhân chính gây ra điện trở của kim loại là
= va chạm của electron tự do với các ion ở nút mạng tinh thể
- lực hấp dẫn giữa các electron
- electron tự do bị mất đi
- các proton chuyển động ngược chiều
> Va chạm làm cản trở chuyển động có hướng.
? Đường đặc trưng vôn–ampe của đèn sợi đốt không phải là đường thẳng vì
= nhiệt độ dây tóc thay đổi khi dòng điện thay đổi
- dây tóc không phải kim loại
- hiệu điện thế không đổi
- dây tóc quá ngắn
> Nhiệt độ thay đổi làm R thay đổi.
? Kéo một dây kim loại đều thành dây dài gấp đôi (thể tích không đổi), điện trở của dây
= tăng 4 lần
- tăng 2 lần
- giảm 2 lần
- không đổi
> ℓ tăng 2, S giảm 2.
?ds Đặt U = 9 V vào hai đầu một điện trở thì I = 0,6 A.
+ Điện trở có giá trị 15 Ω. > 9 : 0,6.
+ Khi U = 12 V thì I = 0,8 A. > 12 : 15.
- Khi I = 1 A thì điện trở có giá trị 9 Ω. > Điện trở không đổi, 15 Ω.
+ Đồ thị I theo U là đoạn thẳng qua gốc tọa độ. > Nhiệt độ coi như không đổi.
?ds Xét điện trở của kim loại.
+ Điện trở kim loại tăng theo nhiệt độ. > Kim loại có hệ số nhiệt điện trở dương.
- Dây tóc bóng đèn khi sáng có điện trở nhỏ hơn khi nguội. > Lớn hơn nhiều.
+ Dây đồng dẫn điện tốt hơn dây sắt cùng kích thước. > Điện trở suất của đồng nhỏ hơn.
- Dây càng to thì điện trở càng lớn. > Càng nhỏ.
?ds Hai điện trở R₁ = 4 Ω, R₂ = 6 Ω.
+ Mắc nối tiếp: R = 10 Ω. > 4 + 6.
+ Mắc song song: R = 2,4 Ω. > 24 : 10.
- Khi mắc nối tiếp, cường độ dòng điện qua R₁ lớn hơn qua R₂. > Bằng nhau.
+ Khi mắc song song, cường độ dòng điện qua R₁ lớn hơn qua R₂. > Cùng U, R₁ nhỏ hơn.
?so Một điện trở có I = 0,25 A khi U = 10 V. Tính giá trị điện trở. | 40 | Ω
> R = 10 : 0,25 = 40 Ω.
?so Ba điện trở 12 Ω mắc song song có điện trở tương đương bằng bao nhiêu? | 4 | Ω
> 12 : 3 = 4 Ω.
?so Một dây dẫn dài 20 m có điện trở 5 Ω. Dây cùng loại, cùng tiết diện dài 48 m có điện trở bao nhiêu? | 12 | Ω
> 5·48 : 20 = 12 Ω.
# vd | Bài tập vận dụng | Trung bình | 45
? Đồ thị I theo U của hai điện trở như hình. Kết luận đúng là{{dt([(DO,"R₁",[(0,0),(6,.6)]),(XA,"R₂",[(0,0),(6,.2)])],(0,6,2),(0,.8,.2),"U (V)","I (A)")}}
= R₂ = 3R₁
- R₁ = 3R₂
- R₁ = R₂
- R₁ = 2R₂
> R₁ = 10 Ω, R₂ = 30 Ω.
? Dây nichrome dài 2 m, tiết diện 0,1 mm², điện trở suất 1,1·10⁻⁶ Ω·m có điện trở
= 22 Ω
- 2,2 Ω
- 220 Ω
- 0,22 Ω
~ gan(1.1e-6*2/.1e-6, 22)
> R = ρℓ : S.
? Mạch gồm R₁ = 4 Ω nối tiếp với cụm (R₂ = 6 Ω song song R₃ = 12 Ω), U = 16 V. Cường độ dòng điện mạch chính là
= 2 A
- 0,73 A
- 4 A
- 1 A
> R₂₃ = 4 Ω, R = 8 Ω.
? Hai điện trở R₁ = 2R₂ mắc nối tiếp vào U = 18 V. Hiệu điện thế hai đầu R₁ là
= 12 V
- 6 V
- 9 V
- 18 V
> U₁ = 2U₂, tổng 18 V.
? Hai điện trở R₁ = 2R₂ mắc song song, cường độ mạch chính 1,5 A. Cường độ dòng điện qua R₁ là
= 0,5 A
- 1 A
- 0,75 A
- 1,5 A
> I₂ = 2I₁, tổng 1,5 A.
? Bóng đèn sợi đốt có điện trở 40 Ω khi nguội. Khi sáng bình thường ở 220 V dòng qua đèn là 0,5 A. Điện trở khi sáng gấp bao nhiêu lần khi nguội?
= 11 lần
- 5,5 lần
- 1 lần
- 4 lần
> 440 : 40.
? Dây đồng và dây nhôm cùng chiều dài, cùng điện trở. Biết điện trở suất của nhôm gấp 1,6 lần của đồng. Tiết diện dây nhôm so với dây đồng
= lớn gấp 1,6 lần
- nhỏ hơn 1,6 lần
- bằng nhau
- lớn gấp 2,56 lần
> S tỉ lệ với ρ khi R, ℓ không đổi.
? Có 4 điện trở 10 Ω. Cách mắc cho điện trở tương đương 10 Ω là
= hai nhánh song song, mỗi nhánh hai điện trở nối tiếp
- bốn điện trở nối tiếp
- bốn điện trở song song
- ba điện trở nối tiếp rồi song song với điện trở còn lại
> 20 Ω song song 20 Ω là 10 Ω.
? Một mạch cảm biến gồm nhiệt điện trở NTC nối tiếp điện trở cố định R, hiệu điện thế hai đầu mạch không đổi. Khi nhiệt độ tăng thì hiệu điện thế hai đầu R
= tăng
- giảm
- không đổi
- bằng 0
> R_NTC giảm nên I tăng, U_R = IR tăng.
? Dòng điện 50 mA qua cơ thể người đã rất nguy hiểm. Điện trở cơ thể khi da ướt khoảng 1000 Ω. Hiệu điện thế ứng với dòng điện đó là
= 50 V
- 5 V
- 20 V
- 500 V
> U = 0,05·1000.
?ds Mạch gồm R₁ = 10 Ω nối tiếp với cụm R₂ = 20 Ω song song R₃ = 20 Ω, U = 24 V.
+ Điện trở tương đương bằng 20 Ω. > 10 + 10.
+ Cường độ dòng điện qua R₁ là 1,2 A. > 24 : 20.
- Hiệu điện thế hai đầu R₂ là 24 V. > 1,2·10 = 12 V.
+ Cường độ dòng điện qua R₃ là 0,6 A. > 12 : 20.
?ds Một nhiệt điện trở có điện trở 5 kΩ ở 25 °C và 1 kΩ ở 70 °C, nối vào U = 5 V.
+ Đây là nhiệt điện trở loại NTC. > Điện trở giảm khi nhiệt độ tăng.
+ Ở 25 °C, cường độ dòng điện là 1 mA. > 5 : 5000.
- Ở 70 °C, cường độ dòng điện giảm 5 lần so với ở 25 °C. > Tăng 5 lần, 5 mA.
- Có thể dùng nó làm cầu chì tự ngắt khi quá nóng. > Loại tự ngắt khi nóng là PTC.
?so Dây dẫn đồng chất dài 50 m, tiết diện 0,5 mm², điện trở 2,8 Ω. Điện trở suất bằng bao nhiêu (đơn vị 10⁻⁸ Ω·m)? | 2.8*.5e-6/50/1e-8 | ·10⁻⁸ Ω·m
> ρ = RS : ℓ = 2,8·0,5·10⁻⁶ : 50 = 2,8·10⁻⁸ Ω·m.
?so Phải mắc song song với điện trở 30 Ω một điện trở bao nhiêu để điện trở tương đương là 12 Ω? | 20 | Ω
> 1/R = 1/12 − 1/30 = 1/20 nên R = 20 Ω.
?so Một biến trở nối tiếp với đèn loại 6 V – 0,5 A vào nguồn 9 V. Để đèn sáng bình thường, biến trở có giá trị bao nhiêu? | 6 | Ω
> U_b = 3 V; R = 3 : 0,5 = 6 Ω.
?tl Cho mạch: R₁ = 6 Ω nối tiếp R₂ = 4 Ω, cả hai mắc song song với R₃ = 15 Ω, U = 12 V. Tính điện trở tương đương và cường độ dòng điện qua mỗi điện trở.
> R₁₂ = 10 Ω; R = 10·15 : 25 = 6 Ω; I = 12 : 6 = 2 A.<br>I₁ = I₂ = 12 : 10 = 1,2 A; I₃ = 12 : 15 = 0,8 A. Kiểm tra: 1,2 + 0,8 = 2 A.
?tl Một đường dây tải điện bằng nhôm (ρ = 2,8·10⁻⁸ Ω·m) dài tổng cộng 10 km, tiết diện 70 mm². Tính điện trở đường dây và độ giảm hiệu điện thế trên dây khi dòng điện là 50 A. Nêu hai cách giảm độ giảm hiệu điện thế này.
~ gan(2.8e-8*1e4/70e-6, 4)
> R = 2,8·10⁻⁸·10⁴ : (70·10⁻⁶) = 4 Ω. ΔU = 50·4 = 200 V.<br>Cách giảm: tăng tiết diện dây hoặc dùng vật liệu có điện trở suất nhỏ hơn; giảm cường độ dòng điện bằng cách tải điện ở hiệu điện thế cao.
# nc | Bài tập nâng cao | Nâng cao | 40
? Điện trở của dây kim loại ở nhiệt độ t là R = R₀[1 + α(t − t₀)]. Dây bạch kim có R₀ = 100 Ω ở 0 °C, α = 3,9·10⁻³ K⁻¹. Khi điện trở là 139 Ω thì nhiệt độ là
= 100 °C
- 39 °C
- 139 °C
- 50 °C
~ gan(.39/3.9e-3, 100)
> 0,39 = αt.
? Một dây dẫn đều điện trở R được cắt thành 5 đoạn bằng nhau rồi chập lại song song. Điện trở của bó dây là
= R/25
- R/5
- R
- 5R
> Mỗi đoạn R/5, song song 5 đoạn.
? Cho 3 điện trở giống nhau 6 Ω. Ghép theo mọi cách dùng đủ cả ba, số giá trị điện trở tương đương khác nhau là
= 4
- 2
- 3
- 6
> 18 Ω, 2 Ω, 9 Ω (hai song song nối tiếp một), 4 Ω (hai nối tiếp song song một).
? Hai dây dẫn cùng chất, cùng khối lượng, dây thứ nhất dài gấp 3 dây thứ hai. Tỉ số điện trở R₁/R₂ là
= 9
- 3
- 1/3
- 1
> Cùng thể tích nên S₁ = S₂/3.
?ds Hai điện trở R₁ và R₂ mắc nối tiếp có điện trở 50 Ω, mắc song song có điện trở 12 Ω.
+ Tích R₁R₂ = 600 Ω². > 50·12.
+ Hai điện trở là 20 Ω và 30 Ω. > Tổng 50, tích 600.
- Mắc song song vào 12 V thì cường độ qua điện trở 30 Ω là 0,6 A. > 12 : 30 = 0,4 A.
+ Mắc nối tiếp vào 50 V thì hiệu điện thế hai đầu điện trở 20 Ω là 20 V. > I = 1 A.
?so Ampe kế có điện trở 0,9 Ω đo được tối đa 0,1 A. Muốn đo đến 1 A phải mắc song song với nó một điện trở (sơn) bao nhiêu ôm? | .09/.9 | Ω
> Dòng qua sơn 0,9 A, U = 0,1·0,9 = 0,09 V; R_s = 0,09 : 0,9 = 0,1 Ω.
?so Vôn kế có điện trở 5 kΩ đo được tối đa 10 V. Muốn đo đến 50 V phải mắc nối tiếp với nó điện trở phụ bao nhiêu kilôôm? | 20 | kΩ
> I = 10 : 5000 = 2 mA; R_p = 40 V : 2 mA = 20 kΩ.
?tl Bóng đèn sợi đốt 12 V có dòng điện 0,5 A khi sáng bình thường. Dây tóc vonfram có α = 4,5·10⁻³ K⁻¹, điện trở ở 20 °C là 2 Ω. Tính nhiệt độ của dây tóc khi sáng, dùng R = R₀[1 + α(t − t₀)].
~ gan(11/4.5e-3+20, 2464)
> Khi sáng R = 12 : 0,5 = 24 Ω.<br>24 = 2[1 + α(t − 20)] nên α(t − 20) = 11, t = 20 + 11 : (4,5·10⁻³) ≈ 2464 °C (khoảng 2500 °C).
?tl Thiết kế mạch báo nóng đơn giản gồm nguồn 6 V, nhiệt điện trở NTC (10 kΩ ở 25 °C, 2 kΩ ở 60 °C) nối tiếp điện trở R = 4 kΩ. Tính hiệu điện thế hai đầu R ở hai nhiệt độ và nêu cách dùng tín hiệu này.
~ gan(6*4/14, 1.71) and gan(6*4/6, 4)
> Ở 25 °C: U_R = 6·4 : 14 ≈ 1,7 V. Ở 60 °C: U_R = 6·4 : 6 = 4 V.<br>Nối hai đầu R với mạch điều khiển chuông; chọn ngưỡng khoảng 3 V, khi U_R vượt ngưỡng thì chuông báo.
""")
