from k9 import bai
B = bai(12, "Đoạn mạch nối tiếp, song song", "🔀", """
➡️ | Nối tiếp | I như nhau, U chia ra, R cộng lại
🔀 | Song song | U như nhau, I chia ra
🧮 | Điện trở tương đương | Thay nhiều điện trở bằng một điện trở
🏠 | Mạng điện gia đình | Các thiết bị mắc song song
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Đoạn mạch nối tiếp
{{mach_dt("nt","R₁","R₂")}}
: a) Cường độ dòng điện tại mọi điểm [[bằng nhau: I = I₁ = I₂|khác nhau: I = I₁ + I₂]].
: b) Hiệu điện thế: [[U = U₁ + U₂|U = U₁ = U₂]].
: c) Điện trở tương đương: [[Rtđ = R₁ + R₂|1/Rtđ = 1/R₁ + 1/R₂|Rtđ = R₁ − R₂]].
: d) Với R₁ = 6 Ω, R₂ = 4 Ω, U = 5 V: Rtđ = [[10 Ω|2,4 Ω|2 Ω]], I = [[0,5 A|2 A|50 A]], U₁ = [[3 V|2 V|5 V]], U₂ = [[2 V|3 V|5 V]].
! trong mạch nối tiếp, hiệu điện thế tỉ lệ thuận với điện trở: U₁ : U₂ = R₁ : R₂.
@ Hoạt động 2. Đoạn mạch song song
{{mach_dt("ss","R₁","R₂")}}
: a) Hiệu điện thế: [[U = U₁ = U₂|U = U₁ + U₂]].
: b) Cường độ dòng điện mạch chính: [[I = I₁ + I₂|I = I₁ = I₂]].
: c) Điện trở tương đương: [[1/Rtđ = 1/R₁ + 1/R₂|Rtđ = R₁ + R₂]], nhỏ hơn mỗi điện trở thành phần.
: d) Với R₁ = 6 Ω, R₂ = 3 Ω, U = 6 V: Rtđ = [[2 Ω|9 Ω|4,5 Ω]], I₁ = [[1 A|2 A|3 A]], I₂ = [[2 A|1 A|3 A]], I = [[3 A|1 A|0,67 A]].
! với hai điện trở song song: $R_{td} = \dfrac{R_1R_2}{R_1 + R_2}$. Cường độ tỉ lệ nghịch với điện trở.
@ Hoạt động 3. Nối tiếp hay song song?
% Nối tiếp | Song song
* Các đèn trong nhà, hỏng một đèn thì đèn khác vẫn sáng :: Song song
* Cầu chì với thiết bị cần bảo vệ :: Nối tiếp
* Ampe kế với đèn cần đo cường độ :: Nối tiếp
* Vôn kế với đèn cần đo hiệu điện thế :: Song song
* Công tắc với đèn nó điều khiển :: Nối tiếp
@@ II. Luyện tập
@ Bài 1. Tính điện trở tương đương
% 30 Ω | 5 Ω | 15 Ω
* 10 Ω nối tiếp 20 Ω :: 30 Ω
* 10 Ω song song 10 Ω :: 5 Ω
* 30 Ω song song 30 Ω :: 15 Ω
@ Bài 2. Mạch hỗn hợp
R₁ = 4 Ω nối tiếp với đoạn mạch gồm R₂ = 12 Ω song song R₃ = 6 Ω; U = 12 V.{{mach_dt("hh","R₁","R₂","R₃")}}
: a) R₂₃ = [[4 Ω|18 Ω|9 Ω]], Rtđ = [[8 Ω|22 Ω|4 Ω]].
: b) Cường độ mạch chính I = [[1,5 A|0,55 A|3 A]].
: c) U₁ = [[6 V|12 V|4 V]], U₂₃ = [[6 V|12 V|8 V]].
: d) I₂ = [[0,5 A|1 A|1,5 A]], I₃ = [[1 A|0,5 A|1,5 A]].
@w Bài 3. Trình bày lời giải
Hai điện trở 8 Ω và 24 Ω mắc song song vào nguồn 12 V. Tính Rtđ và cường độ dòng điện qua mỗi điện trở, qua mạch chính.
> Rtđ = 8 · 24 : 32 = 6 Ω. I₁ = 12 : 8 = 1,5 A; I₂ = 12 : 24 = 0,5 A; I = 2 A (kiểm tra 12 : 6 = 2).
@@ III. Vận dụng
@w Bài 4. Mạng điện trong nhà
Vì sao các thiết bị điện trong gia đình được mắc song song?
> Mỗi thiết bị được đặt đúng hiệu điện thế định mức 220 V, hoạt động độc lập: bật, tắt hoặc hỏng một thiết bị không ảnh hưởng đến thiết bị khác.
@w Bài 5. Quá tải
Vì sao cắm quá nhiều thiết bị công suất lớn vào một ổ cắm dễ gây cháy?
> Các thiết bị mắc song song, cường độ dòng điện trong dây nối vào ổ bằng tổng cường độ qua các thiết bị. Nhiều thiết bị thì dòng điện rất lớn, dây nóng mạnh, vỏ cách điện chảy, gây cháy.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong đoạn mạch nối tiếp, cường độ dòng điện
= có giá trị như nhau tại mọi điểm
- lớn hơn ở điện trở lớn
- bằng tổng cường độ qua các điện trở
- nhỏ dần về cuối mạch
> I = I₁ = I₂.
? Trong đoạn mạch song song, hiệu điện thế
= giữa hai đầu mỗi nhánh bằng nhau
- bằng tổng hiệu điện thế các nhánh
- lớn hơn ở nhánh có điện trở lớn
- bằng 0 ở nhánh có điện trở nhỏ
> U = U₁ = U₂.
? Điện trở tương đương của hai điện trở mắc nối tiếp là
= $R_{td} = R_1 + R_2$
- $R_{td} = \dfrac{R_1R_2}{R_1+R_2}$
- $R_{td} = R_1 - R_2$
- $R_{td} = R_1R_2$
> Lớn hơn mỗi điện trở thành phần.
? Điện trở tương đương của hai điện trở mắc song song là
= $R_{td} = \dfrac{R_1R_2}{R_1+R_2}$
- $R_{td} = R_1 + R_2$
- $R_{td} = \dfrac{R_1+R_2}{R_1R_2}$
- $R_{td} = \dfrac{R_1+R_2}{2}$
> Từ 1/Rtđ = 1/R₁ + 1/R₂.
? Hai điện trở 5 Ω và 7 Ω mắc nối tiếp có điện trở tương đương
= 12 Ω
- 2,9 Ω
- 35 Ω
- 2 Ω
> 5 + 7.
? Hai điện trở 12 Ω mắc song song có điện trở tương đương
= 6 Ω
- 24 Ω
- 12 Ω
- 144 Ω
> Hai điện trở bằng nhau mắc song song: R : 2.
? Hai điện trở 20 Ω và 30 Ω mắc song song có điện trở tương đương
= 12 Ω
- 50 Ω
- 25 Ω
- 10 Ω
> 600 : 50.
? Mạch nối tiếp có U₁ = 4 V, U₂ = 5 V. Hiệu điện thế cả mạch là
= 9 V
- 1 V
- 20 V
- 4,5 V
> U = U₁ + U₂.
? Mạch song song có I₁ = 0,3 A, I₂ = 0,5 A. Cường độ mạch chính là
= 0,8 A
- 0,2 A
- 0,15 A
- 0,4 A
> I = I₁ + I₂.
? Mạch sau có hai bóng đèn mắc{{mach_dt("nt","Đ₁","Đ₂",den=True,ampe=False)}}
= nối tiếp
- song song
- hỗn hợp
- hở mạch
> Dòng điện đi lần lượt qua hai đèn.
? Nếu một đèn trong mạch nối tiếp bị đứt dây tóc thì các đèn còn lại
= đều tắt
- sáng bình thường
- sáng mạnh hơn
- sáng yếu hơn
> Mạch bị hở.
? Các thiết bị điện trong gia đình thường được mắc
= song song
- nối tiếp
- lúc nối tiếp, lúc song song tùy ý
- không cần nối với nhau
> Mỗi thiết bị hoạt động độc lập ở 220 V.
? Điện trở tương đương của mạch song song so với mỗi điện trở thành phần
= nhỏ hơn
- lớn hơn
- bằng trung bình cộng
- bằng nhau
> Giống như tăng tiết diện dây.
? Ampe kế phải được mắc
= nối tiếp với vật cần đo
- song song với vật cần đo
- trực tiếp vào hai cực của nguồn
- ở bên ngoài mạch điện
> Mắc trực tiếp vào nguồn có thể làm hỏng ampe kế.
? Ba điện trở 6 Ω mắc nối tiếp có điện trở tương đương
= 18 Ω
- 2 Ω
- 6 Ω
- 216 Ω
> 6 + 6 + 6.
?ds Hai điện trở R₁ = 10 Ω, R₂ = 15 Ω mắc nối tiếp vào nguồn 5 V.
+ Rtđ = 25 Ω. > 10 + 15.
+ I = 0,2 A. > 5 : 25.
- U₁ = U₂ = 5 V. > U₁ = 2 V, U₂ = 3 V.
+ Hiệu điện thế hai đầu R₂ lớn hơn R₁. > R₂ lớn hơn.
?ds Hai điện trở R₁ = 10 Ω, R₂ = 15 Ω mắc song song vào nguồn 6 V.
+ Rtđ = 6 Ω. > 150 : 25.
+ I₁ = 0,6 A. > 6 : 10.
- I₂ lớn hơn I₁. > I₂ = 0,4 A.
+ I mạch chính = 1 A. > 0,6 + 0,4.
?ds Xét mắc thêm điện trở.
+ Mắc nối tiếp thêm điện trở thì Rtđ tăng. > Cộng thêm điện trở.
- Mắc song song thêm điện trở thì Rtđ tăng. > Rtđ giảm.
+ Cùng nguồn, mắc thêm đèn song song thì dòng mạch chính tăng. > Rtđ giảm.
- Mắc thêm đèn nối tiếp thì các đèn sáng hơn. > I giảm nên đèn tối hơn.
?tl Viết các công thức về I, U, Rtđ cho đoạn mạch gồm hai điện trở mắc nối tiếp và song song.
> {{bang(" | Nối tiếp | Song song;;Cường độ | I = I₁ = I₂ | I = I₁ + I₂;;Hiệu điện thế | U = U₁ + U₂ | U = U₁ = U₂;;Điện trở | Rtđ = R₁ + R₂ | 1/Rtđ = 1/R₁ + 1/R₂")}}
?tl R₁ = 5 Ω mắc nối tiếp R₂ = 15 Ω vào nguồn 10 V. Tính cường độ dòng điện và hiệu điện thế hai đầu mỗi điện trở.
> Rtđ = 20 Ω; I = 10 : 20 = 0,5 A; U₁ = 0,5 · 5 = 2,5 V; U₂ = 0,5 · 15 = 7,5 V.
# lt | Luyện tập tổng hợp | Trung bình | 40
? R₁ = 8 Ω nối tiếp R₂, U = 12 V, I = 0,6 A. Giá trị R₂ là
= 12 Ω
- 20 Ω
- 8 Ω
- 28 Ω
> Rtđ = 20; 20 − 8.
? R₁ = 30 Ω song song R₂, điện trở tương đương 20 Ω. Giá trị R₂ là
= 60 Ω
- 10 Ω
- 12 Ω
- 50 Ω
> 1/R₂ = 1/20 − 1/30 = 1/60.
? Hai điện trở nối tiếp, R₁ = 3R₂. Nếu U = 12 V thì U₁ là
= 9 V
- 3 V
- 4 V
- 8 V
> Chia theo tỉ lệ 3 : 1.
? Hai điện trở song song, R₁ = 2R₂. Nếu I = 1,5 A thì I₁ là
= 0,5 A
- 1 A
- 0,75 A
- 3 A
> I₁ : I₂ = 1 : 2.
? Mạch điện có R₁ nối tiếp (R₂ song song R₃), R₁ = 5 Ω, R₂ = R₃ = 10 Ω. Điện trở tương đương là{{mach_dt("hh","R₁","R₂","R₃")}}
= 10 Ω
- 25 Ω
- 15 Ω
- 3,3 Ω
> R₂₃ = 5; 5 + 5.
? Đèn ghi 6 V – 0,5 A được mắc vào nguồn 9 V. Để đèn sáng bình thường cần mắc nối tiếp thêm điện trở
= 6 Ω
- 12 Ω
- 18 Ω
- 3 Ω
> (9 − 6) : 0,5.
? Hai bóng đèn giống nhau 110 V. Để dùng ở mạng 220 V, phải
= mắc nối tiếp hai đèn
- mắc song song hai đèn
- chỉ mắc một đèn
- không thể dùng được
> Mỗi đèn nhận 110 V.
? Có ba điện trở 12 Ω. Cách mắc nào cho điện trở tương đương 4 Ω?
= Ba điện trở song song
- Ba điện trở nối tiếp
- Hai song song rồi nối tiếp điện trở thứ ba
- Hai nối tiếp rồi song song điện trở thứ ba
> 12 : 3.
? Có ba điện trở 12 Ω. Mắc hai điện trở nối tiếp, rồi song song với điện trở thứ ba, Rtđ là
= 8 Ω
- 18 Ω
- 36 Ω
- 6 Ω
> 24 · 12 : 36.
? Mạch song song có R₁ = 6 Ω, I₁ = 2 A, R₂ = 4 Ω. Cường độ I₂ là
= 3 A
- 2 A
- 1,33 A
- 5 A
> U = 12 V; 12 : 4.
? Dây đèn trang trí gồm 40 bóng giống nhau mắc nối tiếp vào 220 V. Hiệu điện thế mỗi bóng là
= 5,5 V
- 220 V
- 40 V
- 8 800 V
> 220 : 40.
? Cầu dao tự động (aptomat) 20 A bảo vệ mạch. Khi bật thêm thiết bị làm dòng tổng lên 25 A thì
= cầu dao tự ngắt mạch
- các thiết bị chạy mạnh hơn
- hiệu điện thế tăng gấp đôi
- cầu dao cho dòng 25 A chạy bình thường mãi
> Dòng điện vượt mức cho phép.
?ds Cho mạch: R₁ = 6 Ω nối tiếp (R₂ = 20 Ω // R₃ = 5 Ω), U = 15 V.
+ R₂₃ = 4 Ω. > 100 : 25.
+ I = 1,5 A. > 15 : 10.
+ U₁ = 9 V. > 1,5 · 6.
- I₂ lớn hơn I₃. > I₂ = 6 : 20 = 0,3 A, I₃ = 1,2 A.
?ds Trong nhà mắc song song: đèn (0,2 A), quạt (0,3 A), ấm điện (5 A) vào 220 V.
+ Khi cả ba hoạt động, dòng mạch chính là 5,5 A. > 0,2 + 0,3 + 5.
- Tắt ấm điện thì quạt ngừng chạy. > Các nhánh độc lập.
+ Điện trở của ấm là 44 Ω. > 220 : 5.
- Điện trở của đèn nhỏ hơn điện trở của ấm. > Đèn: 220 : 0,2 = 1 100 Ω.
?so R₁ = 40 Ω, R₂ = 60 Ω mắc song song vào 12 V. Tính cường độ dòng điện mạch chính. | 0.5 | A
> Rtđ = 24 Ω; 12 : 24 = 0,5.
?so Hai điện trở mắc song song, cường độ dòng điện qua R₁ là 0,3 A, mạch chính là 0,8 A. Biết R₂ = 24 Ω. Tính hiệu điện thế hai đầu đoạn mạch. | 12 | V
> I₂ = 0,8 − 0,3 = 0,5 A; U = 0,5 · 24 = 12.
?so Ba điện trở 3 Ω, 6 Ω, 2 Ω mắc song song. Tính điện trở tương đương. | 1 | Ω
> 1/3 + 1/6 + 1/2 = 1 nên Rtđ = 1.
?so Mắc nối tiếp R₁ = 7 Ω, R₂ = 8 Ω, R₃ = 9 Ω vào 12 V. Tính hiệu điện thế hai đầu R₂. | 4 | V
> I = 12 : 24 = 0,5 A; 0,5 · 8 = 4.
?tl Cho mạch gồm R₁ = 10 Ω nối tiếp với (R₂ = 30 Ω song song R₃ = 15 Ω). Ampe kế ở mạch chính chỉ 0,6 A. Tính a) Rtđ, b) U toàn mạch, c) cường độ dòng điện qua R₂, R₃.
> a) R₂₃ = 30 · 15 : 45 = 10 Ω; Rtđ = 20 Ω.<br>b) U = 0,6 · 20 = 12 V.<br>c) U₂₃ = 0,6 · 10 = 6 V; I₂ = 6 : 30 = 0,2 A; I₃ = 6 : 15 = 0,4 A.
?tl Hai đèn Đ₁ (6 V – 0,5 A) và Đ₂ (6 V – 0,3 A). Mắc nối tiếp vào 12 V thì hai đèn có sáng bình thường không? Giải thích bằng tính toán.
> R₁ = 12 Ω; R₂ = 20 Ω; Rtđ = 32 Ω; I = 12 : 32 = 0,375 A. Dòng này nhỏ hơn 0,5 A nên Đ₁ sáng yếu, lớn hơn 0,3 A nên Đ₂ sáng quá mức, có thể cháy. Không nên mắc như vậy.
# nc | Bài tập vận dụng | Nâng cao | 35
? Có hai điện trở 4 Ω và 12 Ω. Điện trở tương đương nhỏ nhất có thể có khi mắc cả hai là
= 3 Ω
- 16 Ω
- 8 Ω
- 4 Ω
> Mắc song song: 4 · 12 : 16 = 3.
? Đèn 6 V – 0,5 A mắc song song với điện trở R = 24 Ω vào nguồn 6 V. Cường độ dòng điện mạch chính là
= 0,75 A
- 0,25 A
- 0,5 A
- 1,25 A
> Qua R: 6 : 24 = 0,25 A; mạch chính: 0,5 + 0,25.
? Hai điện trở R₁ = R và R₂ = 3R mắc nối tiếp vào hiệu điện thế 12 V. Hiệu điện thế hai đầu R₂ là
= 9 V
- 3 V
- 4 V
- 12 V
> Trong mạch nối tiếp, U tỉ lệ thuận với R: 12 · 3 : 4.
? Mạch gồm hai đèn mắc song song, mỗi đèn có một công tắc riêng. Khi tắt một đèn thì
= đèn còn lại vẫn sáng bình thường, dòng điện mạch chính giảm
- cả hai đèn cùng tắt
- đèn còn lại sáng gấp đôi
- dòng điện mạch chính tăng lên
> Hiệu điện thế hai đầu đèn còn lại không đổi; mạch chính mất đi phần dòng điện của nhánh đã tắt.
?ds Hai điện trở R₁ = 15 Ω, R₂ = 30 Ω được mắc vào hiệu điện thế 18 V, lúc đầu nối tiếp, sau đó song song.
+ Khi mắc nối tiếp, cường độ dòng điện là 0,4 A. > 18 : 45.
+ Khi mắc song song, điện trở tương đương là 10 Ω. > 15 · 30 : 45.
- Khi mắc song song, dòng điện mạch chính là 0,6 A. > 18 : 10 = 1,8 A.
- Khi mắc song song, hiệu điện thế hai đầu R₂ gấp đôi hai đầu R₁. > Bằng nhau, đều là 18 V.
?so Mắc song song ba điện trở giống nhau, mỗi điện trở 12 Ω, vào hiệu điện thế 6 V. Tính cường độ dòng điện mạch chính. | 1.5 | A
> Rtđ = 12 : 3 = 4 Ω; 6 : 4 = 1,5.
?tl Một phòng có 3 đèn, 1 quạt, 1 ổ cắm. Vẽ (mô tả) sơ đồ mắc điện để mỗi đèn, quạt có công tắc riêng và cả phòng có một cầu dao tổng.
> Từ nguồn: dây pha qua cầu dao tổng rồi chia nhánh. Mỗi nhánh: công tắc nối tiếp với đèn (hoặc quạt); các nhánh mắc song song giữa dây pha và dây trung tính. Ổ cắm mắc song song trực tiếp sau cầu dao. Công tắc đặt trên dây pha để an toàn.
?tl Người ta muốn dùng nguồn 12 V thắp 3 đèn loại 6 V – 1 A sáng bình thường và được phép dùng thêm một điện trở. Đề xuất một cách mắc và tính điện trở cần thêm.
> Cách 1: ba đèn song song (6 V, dòng tổng 3 A) nối tiếp điện trở R = (12 − 6) : 3 = 2 Ω.<br>Cách 2: hai đèn song song (2 A) nối tiếp với cụm gồm đèn thứ ba song song điện trở R; cụm này có U = 6 V, dòng qua R là 2 − 1 = 1 A nên R = 6 Ω. Cách 2 ít hao phí hơn.
""")
