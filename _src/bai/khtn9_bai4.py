from k9 import bai
B = bai(4, "Công và công suất", "🏗️", """
💪 | Công cơ học | A = F·s khi lực cùng hướng dịch chuyển
⏱️ | Công suất | Tốc độ thực hiện công
🐎 | Đơn vị | J, W, kW, mã lực, kWh
🧗 | Vận dụng | Cần cẩu, động cơ, leo cầu thang
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khi nào có công cơ học?
% Có công cơ học | Không có công cơ học
* Ngựa kéo xe chạy trên đường (công của lực kéo) :: Có công cơ học
* Người đứng yên giữ quả tạ trên cao :: Không có công cơ học
* Đẩy tường mà tường không dịch chuyển :: Không có công cơ học
* Cần cẩu kéo vật lên cao :: Có công cơ học
* Trọng lực tác dụng lên xe chạy trên đường nằm ngang :: Không có công cơ học
! có công cơ học khi lực tác dụng vào vật và làm vật dịch chuyển theo hướng của lực.
@ Hoạt động 2. Công thức tính công
: a) Khi lực F cùng hướng với chuyển động, vật dịch chuyển quãng đường s thì [[A = F·s|A = F : s|A = F + s]].
: b) Đơn vị của công là joule: 1 J = [[1 N·m|1 N/m|1 N·s]].
: c) Lực 50 N đẩy thùng hàng đi 8 m theo hướng của lực, công là [[400 J|58 J|6,25 J]].
: d) Nếu hướng của lực vuông góc với hướng dịch chuyển thì công của lực [[bằng 0|lớn nhất|bằng F·s]].
@ Hoạt động 3. Công suất
Hai công nhân đưa gạch lên tầng: anh Ba thực hiện 6 000 J trong 50 s, anh Tư thực hiện 7 500 J trong 75 s.
: a) Công suất của anh Ba là [[120 W|100 W|300 000 W]], của anh Tư là [[100 W|120 W|75 W]].
: b) Người làm việc nhanh hơn là [[anh Ba|anh Tư]].
: c) Công suất là đại lượng đặc trưng cho [[tốc độ thực hiện công|độ lớn của lực|quãng đường đi được]], công thức $\mathcal P = \dfrac{A}{t}$.
! 1 W = 1 J/s; 1 kW = 1 000 W; 1 MW = 1 000 000 W; 1 mã lực HP ≈ 746 W, 1 CV ≈ 736 W.
@ Hoạt động 4. Ý nghĩa của số ghi trên máy
% 75 J mỗi giây | 1 500 J mỗi giây | 373 W
* Quạt điện ghi 75 W :: 75 J mỗi giây
* Máy bơm ghi 1,5 kW :: 1 500 J mỗi giây
* Động cơ ghi 0,5 HP :: 373 W
@@ II. Luyện tập
@ Bài 1. Điền số
: a) Cần cẩu nâng vật 2 000 N lên cao 15 m, công là [[30 000 J|3 000 J|133 J]].
: b) Nếu thời gian là 60 s thì công suất là [[500 W|1 800 000 W|50 W]].
: c) Máy 2 kW hoạt động 1 phút thực hiện công [[120 000 J|2 000 J|120 J]].
@w Bài 2. Leo cầu thang
Bạn Hà 45 kg chạy lên cầu thang cao 6 m trong 12 s. Tính công và công suất của Hà.
> P = 450 N; A = 450 · 6 = 2 700 J. Công suất $\mathcal P = \dfrac{2\,700}{12} = 225$ W.
@@ III. Vận dụng
@w Bài 3. Chọn máy bơm
Nhà em cần bơm 1 m³ nước lên bể cao 10 m trong tối đa 10 phút. Máy bơm cần có công suất có ích ít nhất bao nhiêu? Nên mua máy 125 W hay 200 W nếu hiệu suất khoảng 60%?
> A = 10 000 · 10 = 100 000 J; t = 600 s; công suất có ích tối thiểu ≈ 167 W. Máy 200 W hiệu suất 60% chỉ có 120 W có ích, máy 125 W chỉ 75 W. Cả hai đều chưa đủ, cần máy từ khoảng 280 W trở lên, hoặc chấp nhận bơm lâu hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Công cơ học xuất hiện khi
= có lực tác dụng và vật dịch chuyển theo hướng của lực
- có lực tác dụng nhưng vật đứng yên
- vật chuyển động mà không có lực nào
- người cảm thấy mệt mỏi
> Cần cả lực và quãng đường dịch chuyển.
? Công thức tính công khi lực cùng hướng dịch chuyển là
= A = F·s
- A = F : s
- A = s : F
- A = F·t
> F (N), s (m), A (J).
? Đơn vị của công là
= joule (J)
- watt (W)
- newton (N)
- mét trên giây (m/s)
> 1 J = 1 N·m.
? Công suất là đại lượng đặc trưng cho
= tốc độ thực hiện công
- độ lớn của lực tác dụng
- quãng đường vật đi được
- khối lượng của vật
> Công thực hiện trong một đơn vị thời gian.
? Công thức tính công suất là
= $\mathcal P = \dfrac{A}{t}$
- $\mathcal P = A \cdot t$
- $\mathcal P = \dfrac{t}{A}$
- $\mathcal P = F \cdot s$
> A (J), t (s), công suất (W).
? Lực 200 N kéo xe đi 30 m theo hướng của lực. Công của lực là
= 6 000 J
- 230 J
- 6,7 J
- 600 J
> 200 · 30 = 6 000.
? Một máy thực hiện công 12 000 J trong 40 s. Công suất là
= 300 W
- 480 000 W
- 30 W
- 3 000 W
> 12 000 : 40 = 300.
? 1 kW bằng
= 1 000 W
- 100 W
- 1 000 000 W
- 0,001 W
> Tiền tố k nghĩa là một nghìn.
? Trường hợp nào người thực hiện công cơ học lên vật?
= Đẩy xe hàng chạy trên sàn
- Đứng yên đeo ba lô
- Ngồi học bài
- Đẩy bức tường không dịch chuyển
> Xe dịch chuyển theo hướng lực đẩy.
? Khi vật dịch chuyển theo phương vuông góc với lực thì công của lực đó
= bằng 0
- lớn nhất
- bằng F·s
- bằng 2F·s
> Ví dụ trọng lực khi vật chuyển động trên mặt phẳng ngang.
? Máy A có công suất 500 W, máy B có công suất 1 000 W. Trong cùng thời gian
= máy B thực hiện công gấp đôi máy A
- máy A thực hiện công nhiều hơn
- hai máy thực hiện công bằng nhau
- máy B thực hiện công bằng một nửa
> A = công suất · t.
? Trên một động cơ ghi 2 HP. Công suất của động cơ khoảng
= 1 492 W
- 2 W
- 746 W
- 2 000 W
> 2 · 746 = 1 492.
? kWh là đơn vị của
= công (năng lượng)
- công suất
- lực
- thời gian
> 1 kWh = 3 600 000 J.
? Hai bạn cùng cân nặng leo cùng một cầu thang, An mất 10 s, Bình mất 15 s. Phát biểu đúng là
= công bằng nhau, công suất của An lớn hơn
- công của An lớn hơn
- công suất của Bình lớn hơn
- công và công suất đều bằng nhau
> Cùng trọng lượng, cùng độ cao nên cùng công.
? Công của lực nâng vật 50 N lên cao 2 m là
= 100 J
- 25 J
- 52 J
- 1 000 J
> 50 · 2 = 100.
?ds Xét công cơ học.
+ Công phụ thuộc vào lực tác dụng và quãng đường dịch chuyển. > A = F·s.
- Người giữ yên quả tạ trên cao 5 phút thực hiện công cơ học lên tạ. > Tạ không dịch chuyển.
+ Trọng lực thực hiện công khi vật rơi. > Vật dịch chuyển theo hướng trọng lực.
- Đẩy vật càng lâu thì công càng lớn dù vật đứng yên. > Quãng đường bằng 0 nên công bằng 0.
?ds Xét công suất.
+ Công suất 100 W nghĩa là mỗi giây thực hiện công 100 J. > 1 W = 1 J/s.
- Máy công suất lớn luôn thực hiện công lớn hơn. > Còn phụ thuộc thời gian.
+ Cùng một công, thời gian càng ngắn thì công suất càng lớn. > Tỉ lệ nghịch.
- Đơn vị của công suất là J. > Là W.
?ds Cần cẩu nâng kiện hàng 5 000 N lên cao 12 m trong 30 s.
+ Công của lực nâng là 60 000 J. > 5 000 · 12.
+ Công suất là 2 000 W. > 60 000 : 30.
- Nếu nâng trong 60 s thì công tăng gấp đôi. > Công không đổi, công suất giảm một nửa.
+ Công suất bằng 2 kW. > 2 000 W.
?tl Phát biểu khái niệm công suất, viết công thức và các đơn vị thường dùng.
> Công suất đặc trưng cho tốc độ thực hiện công, xác định bằng công thực hiện trong một đơn vị thời gian: $\mathcal P = \dfrac{A}{t}$.<br>Đơn vị: W (J/s), kW = 1 000 W, MW = 1 000 000 W, HP ≈ 746 W, CV ≈ 736 W, BTU/h ≈ 0,293 W.
?tl Nêu hai ví dụ có lực tác dụng nhưng không sinh công và giải thích.
> Người xách cặp đứng yên: cặp không dịch chuyển nên s = 0, A = 0.<br>Trọng lực tác dụng lên hòn bi lăn trên mặt bàn nằm ngang: phương của lực vuông góc với phương dịch chuyển nên không sinh công.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Xe máy chạy đều với lực kéo 150 N, đi 4 km. Công của lực kéo là
= 600 kJ
- 600 J
- 60 kJ
- 37,5 J
> 150 · 4 000 = 600 000 J.
? Máy bơm đưa 5 m³ nước lên cao 8 m. Công có ích là
= 400 000 J
- 40 000 J
- 40 J
- 4 000 000 J
> P = 50 000 N; 50 000 · 8 = 400 000.
? Ô tô chạy đều 20 m/s với lực kéo 600 N. Công suất là
= 12 kW
- 30 W
- 1,2 kW
- 120 kW
> Công suất = F·v = 600 · 20 = 12 000 W.
? Động cơ 1,5 kW hoạt động trong 2 phút thực hiện công
= 180 kJ
- 3 kJ
- 3 000 J
- 750 J
> 1 500 · 120 = 180 000 J.
? Một người thực hiện công 90 kJ với công suất 75 W trong thời gian
= 20 phút
- 1,2 phút
- 12 phút
- 1 200 phút
> 90 000 : 75 = 1 200 s = 20 phút.
? Kéo vật 400 N lên bằng mặt phẳng nghiêng dài 5 m, cao 2 m, bỏ qua ma sát. Lực kéo song song mặt phẳng là
= 160 N
- 400 N
- 1 000 N
- 80 N
> Công 400 · 2 = 800 J; F = 800 : 5 = 160.
? Con ngựa kéo xe với lực 300 N, đi 1,8 km trong 15 phút. Công suất là
= 600 W
- 36 W
- 540 W
- 60 W
> A = 300 · 1 800 = 540 000 J; t = 900 s; 600 W.
? Trái tim mỗi lần đập thực hiện công khoảng 1 J, mỗi phút đập 72 lần. Công suất của tim là
= 1,2 W
- 72 W
- 0,83 W
- 12 W
> 72 J trong 60 s.
? Máy điều hòa ghi 9 000 BTU/h (1 BTU/h ≈ 0,293 W). Công suất làm lạnh khoảng
= 2 637 W
- 9 000 W
- 30 717 W
- 263 W
> 9 000 · 0,293 = 2 637.
? Nâng vật 20 kg lên cao 1,5 m rồi đi ngang 10 m với tay xách. Công của lực nâng là
= 300 J
- 2 300 J
- 2 000 J
- 30 J
> Chỉ tính phần đi lên: 200 · 1,5 = 300 J; khi đi ngang lực nâng vuông góc với dịch chuyển.
? Một thang máy 800 kg (cả người) đi lên đều 24 m trong 20 s. Công suất của động cơ (bỏ qua hao phí) là
= 9 600 W
- 960 W
- 192 000 W
- 19 200 W
> A = 8 000 · 24 = 192 000 J; chia 20 s.
? Dùng máy tời thay cho kéo tay, công để đưa cùng vật lên cùng độ cao (bỏ qua hao phí)
= không đổi
- giảm đi một nửa
- tăng gấp đôi
- bằng 0
> Máy giúp làm nhanh hơn hoặc đỡ lực, không cho lợi về công.
?ds Hai máy cày: máy I cày xong sào đất trong 20 phút, máy II cày xong sào đất giống hệt trong 30 phút.
+ Hai máy thực hiện công bằng nhau. > Cùng một việc.
+ Công suất máy I lớn hơn 1,5 lần. > 30 : 20 = 1,5.
- Máy II có công suất lớn hơn vì làm lâu hơn. > Làm lâu hơn nghĩa là công suất nhỏ hơn.
- Nếu làm cùng 1 giờ, hai máy cày được diện tích như nhau. > Máy I được 3 sào, máy II được 2 sào.
?ds Một người dùng lực 250 N kéo thùng 50 kg lên sàn xe cao 1 m bằng tấm ván dài 2,5 m.
+ Công của lực kéo là 625 J. > 250 · 2,5.
+ Công để nâng trực tiếp thùng lên là 500 J. > 500 · 1.
+ Công hao phí do ma sát là 125 J. > 625 − 500.
- Dùng tấm ván cho lợi về công. > Lợi về lực, thiệt về đường đi, tốn thêm công do ma sát.
?so Máy khoan có công suất 800 W làm việc 5 phút. Tính công theo kJ. | 240 | kJ
> 800 · 300 = 240 000 J = 240 kJ.
?so Xe tải leo dốc, lực kéo 2 000 N, tốc độ 36 km/h. Tính công suất theo kW. | 20 | kW
> 2 000 · 10 = 20 000 W = 20 kW.
?so Người thợ kéo đều gầu nước 15 kg từ giếng sâu 6 m trong 30 s. Tính công suất. | 30 | W
> A = 150 · 6 = 900 J; 900 : 30 = 30 W.
?so Đổi 2,5 kWh ra MJ. | 9 | MJ
> 2,5 · 3,6 = 9.
?tl Một thác nước cao 30 m, mỗi phút có 120 m³ nước đổ xuống. a) Tính công của trọng lực trong 1 phút. b) Tính công suất của thác. c) Nếu dùng 60% công suất để phát điện thì thắp được bao nhiêu bóng đèn 20 W?
> a) 120 m³ nước nặng 1 200 000 N; A = 1 200 000 · 30 = 36 000 000 J.<br>b) 36 000 000 : 60 = 600 000 W = 600 kW.<br>c) 60% là 360 000 W; 360 000 : 20 = 18 000 bóng.
?tl Một máy bơm có công suất 750 W bơm nước lên bể cao 12 m, hiệu suất 80%. Tính thể tích nước bơm được trong 10 phút.
> Công toàn phần: 750 · 600 = 450 000 J. Công có ích: 80% · 450 000 = 360 000 J.<br>Trọng lượng nước: 360 000 : 12 = 30 000 N, khối lượng 3 000 kg, thể tích 3 m³.
# nc | Bài tập vận dụng | Nâng cao | 35
? Ô tô có động cơ 60 kW chạy đều 72 km/h. Lực cản tổng cộng lên xe là
= 3 000 N
- 833 N
- 1 200 N
- 30 000 N
> v = 20 m/s; F = 60 000 : 20 = 3 000.
? Khi lên dốc, người lái xe máy thường về số thấp vì
= công suất có hạn, giảm tốc độ để tăng lực kéo
- số thấp làm tăng công suất tối đa của động cơ
- số thấp làm xe nhẹ đi
- số thấp làm giảm trọng lực
> Công suất = F·v, v giảm thì F tăng.
? Lực F tác dụng lên vật 2 kg đang đứng yên trên sàn nhẵn, sinh công 100 J. Tốc độ vật đạt được là
= 10 m/s
- 50 m/s
- 100 m/s
- 7 m/s
> Công chuyển thành động năng: 1/2 · 2 · v² = 100.
? Một người ăn cái bánh 840 kJ, cơ thể chuyển 25% thành công leo núi. Người 60 kg có thể lên thêm độ cao
= 350 m
- 1 400 m
- 35 m
- 84 m
> 210 000 : 600 = 350.
?ds Một thang cuốn đưa 30 người, mỗi người 50 kg, lên cao 6 m mỗi 20 s.
+ Công có ích để nâng 30 người là 90 000 J. > 15 000 · 6.
+ Công suất có ích là 4,5 kW. > 90 000 : 20.
- Nếu hiệu suất 75%, động cơ cần 3,4 kW. > Cần 4,5 : 0,75 = 6 kW.
+ Nếu không có người, động cơ vẫn tốn điện do ma sát. > Vẫn phải kéo bậc thang.
?so Xe đạp và người có lực cản 20 N chạy đều 18 km/h trong 1 giờ. Tính năng lượng tiêu tốn theo kJ để thắng lực cản. | 360 | kJ
> s = 18 000 m; 20 · 18 000 = 360 000 J = 360 kJ.
?tl Lập kế hoạch đo công suất của bản thân khi chạy lên cầu thang: dụng cụ, các bước, công thức, cách giảm sai số.
> Dụng cụ: cân, thước dây, đồng hồ bấm giây.<br>Bước 1: cân khối lượng m, tính P = 10m. Bước 2: đo chiều cao một bậc, nhân số bậc được h. Bước 3: nhờ bạn bấm giờ từ lúc bắt đầu đến khi tới bậc cuối, làm 3 lần lấy trung bình.<br>Công thức: $\mathcal P = \dfrac{P h}{t}$.<br>Giảm sai số: đo nhiều lần, chiều cao đủ lớn, xuất phát từ đứng yên; lưu ý an toàn, không chạy khi bậc trơn.
?tl So sánh dùng ròng rọc động và kéo trực tiếp để đưa bao xi măng 50 kg lên cao 6 m: lực kéo, quãng đường kéo, công (bỏ qua ma sát và khối lượng ròng rọc). Rút ra kết luận.
> Kéo trực tiếp: F = 500 N, s = 6 m, A = 3 000 J.<br>Dùng một ròng rọc động: F = 250 N, s = 12 m, A = 3 000 J.<br>Kết luận: lợi hai lần về lực thì thiệt hai lần về đường đi, không lợi về công. Thực tế còn tốn thêm công do ma sát.
""")
