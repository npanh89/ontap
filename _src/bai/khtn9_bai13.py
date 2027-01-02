from k9 import bai
B = bai(13, "Năng lượng của dòng điện và công suất điện", "💡", """
⚡ | Năng lượng điện | W = U·I·t
🔆 | Công suất điện | P = U·I
🏷️ | Giá trị định mức | Số vôn và số oát ghi trên thiết bị
💰 | Tiền điện | 1 số điện = 1 kWh
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Dòng điện mang năng lượng
Cho biết năng lượng điện chủ yếu chuyển hóa thành dạng nào.
% Nhiệt năng | Cơ năng | Quang năng | Hóa năng
* Ấm đun nước, bàn là :: Nhiệt năng
* Quạt điện, máy bơm :: Cơ năng
* Đèn LED :: Quang năng
* Nạp điện cho acquy :: Hóa năng
@ Hoạt động 2. Công thức
: a) Năng lượng điện mà đoạn mạch tiêu thụ trong thời gian t: $W = U \cdot I \cdot t$, đơn vị là [[J|W|V]].
: b) Công suất điện: $\mathcal P = \dfrac{W}{t} =$ [[U·I|U : I|U + I]], đơn vị là [[W|J|Ω]].
: c) Với đoạn mạch chỉ có điện trở: $\mathcal P = I^2R =$ [[U²/R|U·R|R/U²]].
: d) 1 kWh = [[3 600 000 J|3 600 J|1 000 J]] = 3,6 MJ.
! số đếm của công tơ điện (1 số) ứng với 1 kWh.
@ Hoạt động 3. Giá trị định mức
Bóng đèn ghi 220 V – 11 W.
: a) 220 V là [[hiệu điện thế định mức|cường độ dòng điện định mức|điện trở]], 11 W là [[công suất định mức|năng lượng định mức|hiệu điện thế]].
: b) Khi dùng đúng 220 V, cường độ dòng điện qua đèn là [[0,05 A|20 A|0,5 A]].
: c) Nếu U nhỏ hơn 220 V, đèn sáng [[yếu hơn|mạnh hơn|bình thường]]; nếu U lớn hơn nhiều, đèn [[dễ bị hỏng|sáng yếu đi]].
@ Hoạt động 4. Tính điện năng tiêu thụ trong gia đình
% 1,5 kWh | 0,6 kWh | 0,4 kWh
* Ấm điện 1 500 W dùng 1 giờ :: 1,5 kWh
* Quạt 60 W dùng 10 giờ :: 0,6 kWh
* Tivi 100 W dùng 4 giờ :: 0,4 kWh
! điện năng (kWh) = công suất (kW) × thời gian (h).
@@ II. Luyện tập
@ Bài 1. Tính toán
: a) Bàn là 220 V, dòng điện 4 A có công suất [[880 W|55 W|224 W]].
: b) Điện trở 10 Ω có dòng 3 A chạy qua tiêu thụ công suất [[90 W|30 W|300 W]].
: c) Bếp 1 000 W dùng 30 phút tiêu thụ [[0,5 kWh|30 kWh|5 kWh]] = [[1 800 000 J|30 000 J|500 J]].
@w Bài 2. Tính tiền điện
Một gia đình dùng tủ lạnh 120 W chạy liên tục 24 giờ và 5 đèn 10 W mỗi ngày 6 giờ. Tính điện năng tiêu thụ trong 30 ngày và số tiền nếu giá 2 000 đồng/kWh.
> Tủ lạnh: 0,12 · 24 · 30 = 86,4 kWh. Đèn: 5 · 0,01 · 6 · 30 = 9 kWh. Tổng 95,4 kWh. Số tiền: 95,4 · 2 000 = 190 800 đồng.
@@ III. Vận dụng
@w Bài 3. Tiết kiệm điện
Nêu bốn biện pháp tiết kiệm điện năng ở nhà và trường em.
> Tắt thiết bị khi không dùng; dùng đèn LED, thiết bị có nhãn tiết kiệm năng lượng; để điều hòa từ 26 °C, kết hợp quạt; tận dụng ánh sáng, gió tự nhiên; không mở tủ lạnh nhiều lần; hạn chế dùng thiết bị công suất lớn vào giờ cao điểm.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Năng lượng điện đoạn mạch tiêu thụ được tính bằng
= W = U·I·t
- W = U·I
- W = U : I
- W = I·R
> U (V), I (A), t (s), W (J).
? Công suất điện của đoạn mạch là
= $\mathcal P = U \cdot I$
- $\mathcal P = \dfrac{U}{I}$
- $\mathcal P = U \cdot I \cdot t$
- $\mathcal P = I \cdot R$
> Năng lượng điện tiêu thụ trong 1 giây.
? 1 kWh bằng
= 3 600 000 J
- 3 600 J
- 1 000 J
- 36 000 J
> 1 000 W · 3 600 s.
? Dụng cụ đo điện năng tiêu thụ trong gia đình là
= công tơ điện
- ampe kế
- vôn kế
- cầu chì
> Số đếm tính theo kWh.
? Bóng đèn ghi 220 V – 15 W. Con số 15 W cho biết
= công suất của đèn khi dùng ở 220 V
- đèn luôn tiêu thụ 15 J
- hiệu điện thế nhỏ nhất của đèn
- cường độ dòng điện qua đèn là 15 A
> Đó là công suất định mức.
? Quạt điện 220 V, I = 0,25 A có công suất
= 55 W
- 880 W
- 220 W
- 5,5 W
> 220 · 0,25.
? Thiết bị biến điện năng chủ yếu thành nhiệt năng là
= nồi cơm điện
- quạt điện
- máy bơm nước
- loa
> Dây đốt nóng tỏa nhiệt.
? Điện trở 20 Ω mắc vào 10 V có công suất
= 5 W
- 200 W
- 2 W
- 0,5 W
> 100 : 20.
? Dòng điện 2 A chạy qua điện trở 15 Ω. Công suất tỏa nhiệt là
= 60 W
- 30 W
- 7,5 W
- 450 W
> 4 · 15.
? Tivi 80 W hoạt động 5 giờ tiêu thụ
= 0,4 kWh
- 400 kWh
- 16 kWh
- 4 kWh
> 0,08 · 5.
? Hai đèn 220 V – 40 W và 220 V – 75 W mắc song song vào 220 V. Đèn sáng hơn là
= đèn 75 W
- đèn 40 W
- hai đèn sáng như nhau
- không đèn nào sáng
> Cả hai đều sáng bình thường, công suất lớn hơn thì sáng hơn (cùng loại đèn).
? Đèn LED tiết kiệm điện hơn đèn sợi đốt cùng độ sáng vì
= phần lớn điện năng biến thành quang năng, ít tỏa nhiệt
- dùng hiệu điện thế cao hơn nhiều so với đèn sợi đốt
- không cần dùng điện để phát ra ánh sáng
- tỏa nhiệt nhiều hơn nên làm căn phòng ấm lên
> Đèn sợi đốt biến trên 90% điện năng thành nhiệt.
? Công tơ điện cuối tháng 1 chỉ 1 250, cuối tháng 2 chỉ 1 390. Điện năng tiêu thụ trong tháng 2 là
= 140 kWh
- 1 390 kWh
- 2 640 kWh
- 14 kWh
> 1 390 − 1 250.
? Đơn vị nào <b>không</b> phải đơn vị của năng lượng điện?
= kW
- kWh
- J
- MJ
> kW là đơn vị công suất.
? Khi dùng thiết bị điện với hiệu điện thế thấp hơn định mức, công suất của thiết bị
= nhỏ hơn công suất định mức
- lớn hơn công suất định mức
- bằng công suất định mức
- bằng 0
> Thiết bị hoạt động yếu.
?ds Một bếp điện ghi 220 V – 1 100 W dùng ở 220 V.
+ Cường độ dòng điện qua bếp là 5 A. > 1 100 : 220.
+ Điện trở của bếp là 44 Ω. > 220 : 5.
- Trong 2 giờ bếp tiêu thụ 1,1 kWh. > 2,2 kWh.
+ Mỗi giây bếp tiêu thụ 1 100 J. > Ý nghĩa công suất.
?ds Xét năng lượng điện.
+ Dòng điện có năng lượng vì có thể thực hiện công, tỏa nhiệt. > Ví dụ quạt, bếp.
- Toàn bộ điện năng của quạt biến thành cơ năng. > Một phần thành nhiệt.
+ Cùng công suất, dùng càng lâu điện năng tiêu thụ càng nhiều. > W = P·t.
- 1 số điện bằng 1 000 J. > Bằng 3 600 000 J.
?ds Đèn pin: bóng ghi 3 V – 0,6 W.
+ Dòng điện định mức là 0,2 A. > 0,6 : 3.
+ Điện trở khi sáng bình thường là 15 Ω. > 3 : 0,2.
- Mắc vào nguồn 6 V đèn vẫn sáng bình thường. > Đèn dễ cháy.
+ Dùng 2 pin 1,5 V mắc nối tiếp là phù hợp. > 3 V.
?tl Nêu ý nghĩa của số vôn và số oát ghi trên thiết bị điện. Lấy ví dụ với nồi cơm điện 220 V – 700 W.
> Số vôn là hiệu điện thế định mức cần đặt vào thiết bị để nó hoạt động bình thường; số oát là công suất định mức, công suất tiêu thụ khi dùng đúng hiệu điện thế đó. Nồi 220 V – 700 W: dùng ở 220 V thì tiêu thụ 700 J mỗi giây, dòng điện khoảng 3,2 A.
?tl Máy sấy tóc 220 V – 1 200 W dùng mỗi ngày 10 phút. Tính cường độ dòng điện và điện năng tiêu thụ trong 30 ngày (kWh).
> I = 1 200 : 220 ≈ 5,45 A. Thời gian: 300 phút = 5 giờ. W = 1,2 · 5 = 6 kWh.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đèn 220 V – 100 W được dùng ở 110 V (coi điện trở không đổi). Công suất của đèn là
= 25 W
- 50 W
- 100 W
- 200 W
> U giảm 2 lần, công suất giảm 4 lần.
? Hai điện trở R₁ = 2R₂ mắc nối tiếp. So sánh công suất:
= P₁ = 2P₂
- P₂ = 2P₁
- P₁ = P₂
- P₁ = 4P₂
> Cùng I, P = I²R.
? Hai điện trở R₁ = 2R₂ mắc song song. So sánh công suất:
= P₂ = 2P₁
- P₁ = 2P₂
- P₁ = P₂
- P₂ = 4P₁
> Cùng U, P = U² : R.
? Ấm điện 2 000 W đun sôi nước trong 5 phút. Điện năng tiêu thụ là
= 600 kJ
- 10 kJ
- 400 kJ
- 6 000 kJ
> 2 000 · 300 = 600 000 J.
? Thay 10 bóng sợi đốt 60 W bằng 10 bóng LED 9 W, mỗi ngày dùng 5 giờ. Trong 30 ngày tiết kiệm được
= 76,5 kWh
- 90 kWh
- 13,5 kWh
- 7,65 kWh
> 10 · 0,051 · 5 · 30.
? Máy điều hòa 900 W chạy 8 giờ mỗi đêm, giá điện 2 500 đồng/kWh. Tiền điện mỗi đêm là
= 18 000 đồng
- 22 500 đồng
- 2 250 đồng
- 7 200 đồng
> 0,9 · 8 = 7,2 kWh.
? Trên mạng 220 V, cầu chì chịu tối đa 10 A. Tổng công suất thiết bị dùng cùng lúc không được quá
= 2 200 W
- 22 W
- 220 W
- 22 000 W
> 220 · 10.
? Để giảm nhiệt tỏa ra trên dây tải điện (P = I²R) khi truyền cùng công suất, người ta
= tăng hiệu điện thế để giảm cường độ dòng điện
- giảm hiệu điện thế để tăng cường độ dòng điện
- dùng dây dẫn nhỏ hơn
- dùng dây sắt thay dây đồng
> I giảm 10 lần thì hao phí giảm 100 lần.
? Mạch gồm R₁ = 6 Ω, R₂ = 3 Ω mắc song song vào 6 V. Công suất toàn mạch là
= 18 W
- 4 W
- 6 W
- 12 W
> 36 : 6 + 36 : 3.
? Bếp điện có điện trở 80 Ω, dòng 2,5 A. Nhiệt tỏa ra trong 1 giây là
= 500 J
- 200 J
- 32 J
- 1 250 J
> 6,25 · 80.
? Pin điện thoại ghi 3,85 V – 4 000 mAh. Năng lượng của pin khoảng
= 15,4 Wh
- 1 039 Wh
- 15 400 Wh
- 0,96 Wh
> 3,85 · 4.
? Bàn là 1 000 W và quạt 50 W. Dùng bàn là 15 phút tốn điện bằng dùng quạt trong
= 5 giờ
- 15 phút
- 20 giờ
- 1 giờ
> 250 Wh : 50 W.
?ds Ấm điện 220 V – 1 760 W đun 2 lít nước từ 20 °C đến 100 °C mất 7 phút. Nước cần nhiệt lượng 672 000 J.
+ Điện năng ấm tiêu thụ là 739 200 J. > 1 760 · 420.
+ Hiệu suất của ấm khoảng 91%. > 672 : 739,2.
- Điện trở của ấm là 8 Ω. > 220² : 1 760 = 27,5 Ω.
+ Cường độ dòng điện qua ấm là 8 A. > 1 760 : 220.
?ds Hai đèn Đ₁ 6 V – 3 W và Đ₂ 6 V – 6 W mắc nối tiếp vào 12 V (coi điện trở không đổi).
+ R₁ = 12 Ω và R₂ = 6 Ω. > 36 : 3; 36 : 6.
- Hai đèn đều sáng bình thường. > U₁ = 8 V, U₂ = 4 V.
+ Đèn Đ₁ có nguy cơ cháy. > 8 V lớn hơn 6 V.
+ Đèn Đ₁ sáng hơn Đ₂. > P₁ = 64 : 12 ≈ 5,3 W; P₂ = 16 : 6 ≈ 2,7 W.
?so Đèn 220 V – 44 W. Tính điện trở của đèn khi sáng bình thường. | 1100 | Ω
> 220² : 44 = 1100.
?so Gia đình dùng 180 kWh/tháng, giá trung bình 2 100 đồng/kWh. Tính tiền điện (nghìn đồng). | 378 | nghìn đồng
> 180 · 2 100 = 378 000 đồng, tức 378 nghìn đồng.
?so Điện trở 25 Ω mắc vào 50 V trong 2 phút tỏa nhiệt lượng bao nhiêu kJ? | 12 | kJ
> 2 500 : 25 = 100 W; 100 · 120 = 12 000 J = 12 kJ.
?so Một trường lắp 100 tấm pin mặt trời 400 W, mỗi ngày phát đủ công suất 4 giờ. Mỗi ngày thu được bao nhiêu kWh? | 160 | kWh
> 100 · 0,4 · 4 = 160.
?tl Một lớp học có 8 bóng đèn 36 W, 4 quạt 70 W dùng 5 giờ mỗi ngày, 24 ngày mỗi tháng. a) Tính điện năng tiêu thụ. b) Tính tiền điện với giá 2 000 đồng/kWh. c) Nếu thay đèn 36 W bằng đèn LED 18 W thì tiết kiệm bao nhiêu tiền?
> a) Công suất: 8 · 36 + 4 · 70 = 568 W = 0,568 kW; W = 0,568 · 120 = 68,16 kWh.<br>b) 68,16 · 2 000 = 136 320 đồng.<br>c) 8 · 0,018 · 120 = 17,28 kWh, tiết kiệm 34 560 đồng.
?tl Cho mạch gồm R₁ = 8 Ω nối tiếp với (R₂ = 6 Ω song song R₃ = 12 Ω), U = 24 V. Tính công suất toàn mạch và công suất tiêu thụ của mỗi điện trở.
> R₂₃ = 4 Ω; Rtđ = 12 Ω; I = 2 A. P = 24 · 2 = 48 W.<br>P₁ = 4 · 8 = 32 W. U₂₃ = 8 V: P₂ = 64 : 6 ≈ 10,7 W; P₃ = 64 : 12 ≈ 5,3 W. Tổng 48 W.
# nc | Bài tập vận dụng | Nâng cao | 35
? Bếp có hai dây điện trở. Dùng dây 1 đun sôi ấm nước mất 15 phút, dây 2 mất 10 phút. Dùng hai dây song song thì mất (bỏ qua hao phí)
= 6 phút
- 12,5 phút
- 25 phút
- 5 phút
> 1/t = 1/15 + 1/10.
? Bếp có hai dây điện trở, dùng riêng dây 1 đun sôi ấm nước mất 15 phút, dùng riêng dây 2 mất 10 phút. Nếu mắc nối tiếp hai dây (bỏ qua hao phí) thì thời gian đun là
= 25 phút
- 6 phút
- 12,5 phút
- 30 phút
> R cộng lại nên thời gian cộng lại.
? Tăng hiệu điện thế truyền tải từ 22 kV lên 110 kV, cùng công suất truyền, hao phí trên dây giảm
= 25 lần
- 5 lần
- 10 lần
- 50 lần
> I giảm 5 lần.
? Biến trở R nối tiếp điện trở r = 4 Ω vào U = 12 V. Công suất trên R khi R = 4 Ω là
= 9 W
- 36 W
- 18 W
- 4,5 W
> I = 1,5 A; 2,25 · 4.
?ds Nhà em muốn mua tủ lạnh: loại A giá 6 triệu, tiêu thụ 500 kWh/năm; loại B giá 7,5 triệu, tiêu thụ 300 kWh/năm; giá điện 2 500 đồng/kWh.
+ Mỗi năm loại B tiết kiệm 500 000 đồng tiền điện. > 200 · 2 500.
+ Sau 3 năm, tổng chi phí hai loại bằng nhau. > Chênh 1,5 triệu.
- Dùng 10 năm, loại A rẻ hơn. > A: 6 + 12,5 = 18,5 triệu; B: 7,5 + 7,5 = 15 triệu.
+ Nhãn năng lượng nhiều sao giúp tiết kiệm lâu dài. > Hiệu suất cao hơn.
?so Đường dây có điện trở 5 Ω truyền công suất 100 kW ở 10 kV. Tính công suất hao phí trên dây. | 500 | W
> I = 100 000 : 10 000 = 10 A; 100 · 5 = 500.
?tl Ấm điện 220 V – 1 500 W có hiệu suất 90% dùng để đun 1,5 kg nước từ 25 °C. Nhiệt dung riêng của nước 4 200 J/(kg·K). a) Tính thời gian đun sôi. b) Nếu điện áp chỉ còn 200 V, thời gian thay đổi thế nào?
> a) Q = 1,5 · 4 200 · 75 = 472 500 J; điện năng 472 500 : 0,9 = 525 000 J; t = 525 000 : 1 500 = 350 s (5 phút 50 giây).<br>b) P = 1 500 · (200 : 220)² ≈ 1 240 W; t ≈ 525 000 : 1 240 ≈ 423 s, lâu hơn khoảng 73 s.
?tl Lập kế hoạch "Tuần lễ tiết kiệm điện" cho gia đình em: cách đo, biện pháp, cách đánh giá.
> Đo: ghi số công tơ cùng một giờ mỗi ngày trong tuần đầu (chưa áp dụng) và tuần thứ hai (có áp dụng).<br>Biện pháp: tắt thiết bị chờ, điều hòa 26 °C kèm quạt, thay đèn LED, gom quần áo để là một lần, hạn chế mở tủ lạnh.<br>Đánh giá: lập bảng, tính số kWh giảm, phần trăm giảm, số tiền tiết kiệm trong tháng, thời tiết hai tuần có giống nhau không.
""")
