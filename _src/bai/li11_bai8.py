from ly11 import bai
B = bai(8, "Mô tả sóng", "🌊", """
🪵 | Thí nghiệm tạo sóng | Phần tử dao động tại chỗ, sóng truyền đi
🔗 | Giải thích | Lực liên kết giữa các phần tử
📏 | Bước sóng, chu kì, tốc độ | v = λ/T = λf
🔊 | Cường độ sóng | I = E/(S·Δt)
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thí nghiệm tạo sóng mặt nước
Thả một miếng xốp nhỏ lên mặt nước yên lặng rồi cho nguồn O dao động lên xuống chạm mặt nước.
: a) Sóng truyền từ O ra xa còn miếng xốp [[nhấp nhô tại chỗ|trôi ra xa cùng sóng|đứng yên hoàn toàn]].
: b) Điểm O gọi là [[nguồn sóng|phương truyền sóng|môi trường truyền sóng]]; nước là [[môi trường truyền sóng|nguồn sóng]].
: c) Cắt mặt nước theo một phương truyền sóng, ta thấy đường cắt có dạng [[hình sin|đường thẳng|đường tròn]].
@ Hoạt động 2. Giải thích sự tạo thành sóng
: a) Phần tử nước tại O dao động kéo các phần tử lân cận dao động theo nhờ [[lực liên kết giữa các phần tử|trọng lực|lực ma sát với không khí]].
: b) Phần tử càng xa O bắt đầu dao động càng [[muộn|sớm]], nên dao động [[trễ pha|sớm pha]] so với O.
: c) Sóng cơ là [[dao động lan truyền trong một môi trường|sự di chuyển của các phần tử môi trường đi xa|chuyển động của nguồn sóng]].
@ Hoạt động 3. Các đại lượng đặc trưng của sóng
% A | λ | T | f | v
* Độ lệch lớn nhất của phần tử sóng khỏi vị trí cân bằng :: A
* Quãng đường sóng truyền được trong một chu kì :: λ
* Thời gian để một phần tử thực hiện một dao động :: T
* Số dao động của phần tử trong 1 giây :: f
* Tốc độ lan truyền dao động trong không gian :: v
! $v = \dfrac{\lambda}{T} = \lambda f$
@ Hoạt động 4. Đọc đồ thị của sóng
Đồ thị u theo x là hình ảnh sóng tại một thời điểm, sóng truyền theo chiều dương trục Ox.
{{dt([(DO,"",lambda x: 3*cos(2*pi*x/40))],(0,80,10),(-3,3,1.5),"x (cm)","u (cm)",diem=[(20,-3,"M"),(40,3,"N"),(50,0,"P")])}}
: a) Biên độ sóng: [[3 cm|6 cm|1,5 cm]]. Bước sóng: [[40 cm|20 cm|80 cm]].
: b) M và N dao động [[ngược pha|cùng pha|lệch pha π/2]]; N và P dao động [[lệch pha π/2|ngược pha|cùng pha]].
: c) Hai điểm gần nhau nhất trên phương truyền sóng dao động cùng pha cách nhau [[một bước sóng|nửa bước sóng|một phần tư bước sóng]].
@ Hoạt động 5. Cường độ sóng
Cường độ sóng I là năng lượng sóng truyền qua một đơn vị diện tích vuông góc với phương truyền sóng trong một đơn vị thời gian: $I = \dfrac{E}{S\cdot\Delta t}$.
: a) Đơn vị của cường độ sóng là [[W/m²|J/m²|W/m|N/m²]].
: b) Trong 10 s có 0,6 J truyền qua diện tích 0,2 m²: I = [[0,3 W/m²|3 W/m²|1,2 W/m²]].
@@ II. Luyện tập
@ Bài 1. Người chèo thuyền tạo sóng
Một người làm thuyền dao động 20 lần trong 40 s trên mặt hồ. Ngọn sóng tới bờ cách thuyền 12 m sau 8 s.
: a) Chu kì dao động của thuyền: [[2 s|0,5 s|4 s]].
: b) Tốc độ truyền sóng: [[1,5 m/s|96 m/s|0,67 m/s]].
: c) Bước sóng: [[3 m|0,75 m|6 m]].
@w Bài 2. Trình bày lời giải
Người ta thấy 6 ngọn sóng biển liên tiếp đi qua trước mặt trong 15 s, khoảng cách giữa hai ngọn sóng liền nhau là 9 m. Tính chu kì và tốc độ truyền sóng.
> 6 ngọn sóng ứng với 5 chu kì: T = 15 : 5 = 3 s. λ = 9 m. v = λ : T = 3 m/s.
@@ III. Vận dụng
@w Bài 3. Đề xuất cách đo
Nêu cách đo chu kì, bước sóng và tốc độ truyền của sóng trên mặt một hồ nước.
> Chu kì: thả một vật nổi, dùng đồng hồ đo thời gian n lần nhấp nhô rồi chia cho n. Bước sóng: dùng thước (hoặc ảnh chụp có vật làm chuẩn) đo khoảng cách giữa nhiều ngọn sóng rồi chia cho số khoảng. Tốc độ: v = λ/T, hoặc đo thời gian một ngọn sóng đi hết quãng đường đã biết.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Sóng cơ là
= dao động lan truyền trong một môi trường
- sự di chuyển của các phần tử môi trường ra xa nguồn
- chuyển động tròn của các phần tử
- dao động của riêng nguồn sóng
> Phần tử môi trường chỉ dao động tại chỗ.
? Khi sóng nước truyền qua, chiếc lá nổi trên mặt nước
= dao động quanh một vị trí cân bằng
- trôi theo sóng với tốc độ truyền sóng
- đứng yên
- trôi ngược chiều truyền sóng
> Sóng không mang phần tử môi trường đi xa.
? Các phần tử nước ở xa nguồn dao động theo nguồn là nhờ
= lực liên kết giữa các phần tử nước
- lực đẩy của gió
- trọng lực của nguồn
- áp suất khí quyển
> Phần tử này kéo phần tử lân cận dao động.
? Bước sóng là
= quãng đường sóng truyền được trong một chu kì
- quãng đường sóng truyền được trong một giây
- khoảng cách giữa ngọn sóng và hõm sóng liền kề
- độ lệch lớn nhất của phần tử sóng
> λ = vT.
? Hệ thức đúng giữa tốc độ truyền sóng, bước sóng và tần số là
= $v = \lambda f$
- $v = \dfrac{\lambda}{f}$
- $v = \dfrac{f}{\lambda}$
- $v = \lambda T$
> v = λ/T và f = 1/T.
? Biên độ của sóng là
= độ lệch lớn nhất của phần tử sóng khỏi vị trí cân bằng
- khoảng cách giữa hai ngọn sóng
- quãng đường sóng đi trong một chu kì
- khoảng cách từ nguồn đến bờ
> Biên độ sóng là biên độ dao động của phần tử.
? Khoảng cách giữa hai ngọn sóng liên tiếp bằng
= một bước sóng
- nửa bước sóng
- hai bước sóng
- một phần tư bước sóng
> Hai ngọn sóng liên tiếp dao động cùng pha.
? Khoảng cách từ một ngọn sóng đến hõm sóng gần nhất bằng
= nửa bước sóng
- một bước sóng
- một phần tư bước sóng
- hai bước sóng
> Hai điểm đó dao động ngược pha.
? Sóng có tần số 5 Hz, bước sóng 0,4 m. Tốc độ truyền sóng là
= 2 m/s
- 12,5 m/s
- 0,08 m/s
- 5,4 m/s
> 0,4·5.
? Sóng truyền với tốc độ 340 m/s, tần số 170 Hz. Bước sóng là
= 2 m
- 0,5 m
- 510 m
- 57 800 m
> 340 : 170.
? Đơn vị của cường độ sóng là
= W/m²
- J
- W
- J/m²
> Năng lượng chia cho diện tích và thời gian.
? Khi thay đổi tần số dao động của nguồn tạo sóng trên mặt nước, đại lượng coi như không đổi là
= tốc độ truyền sóng
- bước sóng
- chu kì sóng
- tần số sóng
> Tốc độ truyền sóng phụ thuộc môi trường.
? Chu kì dao động của mỗi phần tử môi trường khi có sóng truyền qua
= bằng chu kì dao động của nguồn
- lớn hơn chu kì của nguồn
- nhỏ hơn chu kì của nguồn
- phụ thuộc khoảng cách đến nguồn
> Các phần tử dao động theo nguồn.
? Đồ thị u – x của một sóng như hình. Bước sóng là{{dt([(DO,"",lambda x: 2*cos(2*pi*x/6))],(0,12,1.5),(-2,2,1),"x (m)","u (cm)")}}
= 6 m
- 3 m
- 12 m
- 1,5 m
> Khoảng cách hai đỉnh liên tiếp.
? Đồ thị u – t của một phần tử sóng như hình. Tần số của sóng là{{dt([(DO,"",lambda x: 5*sin(2*pi*x/.2))],(0,.4,.05),(-5,5,2.5),"t (s)","u (mm)")}}
= 5 Hz
- 0,2 Hz
- 10 Hz
- 2,5 Hz
> T = 0,2 s.
?ds Về sự tạo thành sóng trên mặt nước.
+ Nguồn sóng dao động làm các phần tử nước lân cận dao động theo. > Nhờ lực liên kết.
- Các phần tử nước chuyển động từ nguồn ra bờ. > Chúng chỉ dao động quanh vị trí cân bằng.
+ Phần tử ở xa nguồn dao động trễ pha hơn phần tử ở gần nguồn. > Sóng cần thời gian để truyền tới.
+ Trong một chu kì sóng truyền đi được quãng đường bằng bước sóng. > Định nghĩa bước sóng.
?ds Một sóng có bước sóng 20 cm, chu kì 0,5 s, biên độ 2 cm.
+ Tần số sóng là 2 Hz. > 1 : 0,5.
+ Tốc độ truyền sóng là 40 cm/s. > 20 : 0,5.
- Trong một chu kì mỗi phần tử đi được quãng đường 20 cm. > Phần tử đi 4A = 8 cm.
+ Khoảng cách giữa 3 ngọn sóng liên tiếp là 40 cm. > Hai lần bước sóng.
?ds Cường độ sóng.
+ Là năng lượng sóng truyền qua một đơn vị diện tích vuông góc với phương truyền trong một đơn vị thời gian. > Định nghĩa.
- Có đơn vị là W. > W/m².
+ Ở gần loa cường độ âm lớn hơn ở xa loa. > Năng lượng trải ra diện tích lớn hơn khi đi xa.
- Không liên quan đến năng lượng của sóng. > I = E/(S·Δt).
?so Sóng truyền được 15 m trong 6 s. Tốc độ truyền sóng là bao nhiêu? | 2.5 | m/s
> v = 15 : 6 = 2,5 m/s.
?so Một phao nhấp nhô 12 lần trong 30 s. Tần số sóng là bao nhiêu? | .4 | Hz
> f = 12 : 30 = 0,4 Hz.
?so Trong 5 s, năng lượng sóng truyền vuông góc qua diện tích 2 m² là 8 J. Cường độ sóng là bao nhiêu? | .8 | W/m²
> I = 8 : (2·5) = 0,8 W/m².
# vd | Bài tập vận dụng | Trung bình | 40
? Một người thấy 10 ngọn sóng đi qua trước mặt trong 18 s. Chu kì sóng là
= 2 s
- 1,8 s
- 0,5 s
- 1,64 s
> 10 ngọn ứng với 9 chu kì.
? Khoảng cách giữa 5 ngọn sóng liên tiếp là 24 m. Bước sóng là
= 6 m
- 4,8 m
- 4 m
- 24 m
> 4 bước sóng.
? Hai điểm trên cùng phương truyền sóng cách nhau 15 cm, bước sóng 30 cm thì dao động
= ngược pha
- cùng pha
- lệch pha π/2
- lệch pha π/4
> Cách nhau nửa bước sóng.
? Hai điểm trên cùng phương truyền cách nhau 5 cm, bước sóng 20 cm. Độ lệch pha là
= π/2
- π/4
- π
- 2π
> Cách nhau một phần tư bước sóng.
? Sóng từ không khí truyền vào nước thì tần số không đổi, tốc độ tăng. Bước sóng
= tăng
- giảm
- không đổi
- bằng 0
> λ = v/f.
? Một sóng có f = 50 Hz, v = 4 m/s. Khoảng cách gần nhất giữa hai điểm trên phương truyền dao động ngược pha là
= 4 cm
- 8 cm
- 2 cm
- 16 cm
> λ = 8 cm, nửa bước sóng là 4 cm.
? Một nguồn dao động 120 lần mỗi phút tạo sóng nước có bước sóng 25 cm. Tốc độ truyền sóng là
= 0,5 m/s
- 30 m/s
- 0,125 m/s
- 5 m/s
> f = 2 Hz.
? Đồ thị u – x của sóng lan truyền theo chiều dương Ox như hình. Ngay sau đó, phần tử tại M sẽ{{dt([(DO,"",lambda x: 4*cos(2*pi*x/8))],(0,16,2),(-4,4,2),"x (cm)","u (cm)",diem=[(2,0,"M")])}}
= đi lên
- đi xuống
- đứng yên
- đi sang phải
> Ngọn sóng bên trái M đang tiến tới M.
? Cường độ sóng tại một nơi là 0,02 W/m². Năng lượng truyền qua diện tích 50 cm² đặt vuông góc với phương truyền trong 1 phút là
= 6 mJ
- 60 mJ
- 0,1 mJ
- 1 J
~ gan(.02*50e-4*60, 6e-3)
> 0,02·5·10⁻³·60.
? Trong thời gian 2,5T sóng truyền được 50 cm. Bước sóng là
= 20 cm
- 125 cm
- 25 cm
- 10 cm
> 50 : 2,5.
?ds Một sóng truyền trên mặt nước theo chiều dương Ox có đồ thị u – x như hình, tốc độ truyền 30 cm/s.{{dt([(DO,"",lambda x: 1.5*sin(2*pi*x/12))],(0,24,3),(-1.5,1.5,.75),"x (cm)","u (cm)")}}
+ Bước sóng là 12 cm. > Khoảng cách hai đỉnh liên tiếp: từ 3 cm đến 15 cm.
+ Tần số sóng là 2,5 Hz. > 30 : 12.
- Biên độ sóng là 3 cm. > 1,5 cm.
+ Hai điểm x = 3 cm và x = 9 cm dao động ngược pha. > Cách nhau 6 cm = λ/2.
?ds Một người quan sát một phao trên biển, thấy phao nhô lên 16 lần trong 30 s và khoảng cách giữa hai ngọn sóng kề nhau là 10 m.
+ Chu kì sóng là 2 s. > 30 : 15.
+ Tốc độ truyền sóng là 5 m/s. > 10 : 2.
- Sau 1 phút phao trôi được 300 m. > Phao chỉ dao động tại chỗ.
+ Khoảng cách từ ngọn sóng đến hõm sóng gần nhất là 5 m. > λ/2.
?so Sóng âm truyền trong nước biển với tốc độ 1500 m/s, tần số 25 kHz. Bước sóng bao nhiêu xentimét? | 6 | cm
> λ = 1500 : 25000 = 0,06 m = 6 cm.
?so Sóng có tần số 4 Hz truyền với tốc độ 2 m/s. Khoảng cách gần nhất giữa hai điểm trên phương truyền dao động lệch pha π/2 là bao nhiêu? | 12.5 | cm
> λ = 50 cm, λ/4 = 12,5 cm.
?so Mặt Trời chiếu vuông góc tới tấm pin 1,6 m² với cường độ 800 W/m². Năng lượng tới tấm pin trong 1 phút là bao nhiêu kilôjun? | 76.8 | kJ
> E = 800·1,6·60 = 76800 J = 76,8 kJ.
?tl Một sóng nước có biên độ 3 cm, bước sóng 16 cm truyền theo chiều dương Ox. Tại thời điểm t, điểm O có ngọn sóng. a) Mô tả (hoặc vẽ) đồ thị u – x từ x = 0 đến x = 32 cm. b) Những điểm nào trong đoạn này ở vị trí thấp nhất?
> a) Đồ thị hình sin biên độ 3 cm: ngọn sóng tại x = 0, 16, 32 cm; qua vị trí cân bằng tại x = 4, 12, 20, 28 cm.<br>b) Hõm sóng tại x = 8 cm và x = 24 cm.
?tl Sóng truyền trên dây với tốc độ 6 m/s. Hai điểm gần nhau nhất trên dây dao động cùng pha cách nhau 40 cm. a) Tính tần số sóng. b) Tìm khoảng cách giữa hai điểm gần nhau nhất dao động ngược pha và lệch pha π/2.
> a) λ = 0,4 m; f = 6 : 0,4 = 15 Hz.<br>b) Ngược pha: λ/2 = 20 cm. Lệch pha π/2: λ/4 = 10 cm.
# nc | Bài tập nâng cao | Nâng cao | 35
? Sóng có bước sóng λ. Hai điểm trên cùng phương truyền cách nhau khoảng d. Độ lệch pha giữa chúng là
= $\Delta\varphi = \dfrac{2\pi d}{\lambda}$
- $\Delta\varphi = \dfrac{\pi d}{\lambda}$
- $\Delta\varphi = \dfrac{2\pi\lambda}{d}$
- $\Delta\varphi = \dfrac{d}{\lambda}$
> Cách nhau λ thì lệch pha 2π.
? Đồ thị nét liền là sóng tại t = 0, nét xanh là sóng tại t = 0,1 s (sóng truyền theo chiều dương, chu kì lớn hơn 0,1 s). Tốc độ truyền sóng là{{dt([(DO,"t = 0",lambda x: 2*cos(2*pi*x/8)),(XA,"t = 0,1 s",lambda x: 2*cos(2*pi*(x-2)/8))],(0,16,2),(-2,2,1),"x (cm)","u (cm)")}}
= 20 cm/s
- 80 cm/s
- 40 cm/s
- 10 cm/s
> Ngọn sóng dịch 2 cm trong 0,1 s.
? Một nguồn âm nhỏ phát đều theo mọi hướng. Năng lượng trải trên mặt cầu diện tích 4πr². Ra xa gấp 2 lần thì cường độ âm
= giảm 4 lần
- giảm 2 lần
- giảm 8 lần
- không đổi
> I = P/(4πr²).
? Hai điểm M, N trên cùng phương truyền sóng cách nhau 9 cm, luôn dao động ngược pha. Trong khoảng giữa M và N có đúng 1 điểm dao động cùng pha với M. Bước sóng là
= 6 cm
- 18 cm
- 9 cm
- 3 cm
> Cách nhau 1,5λ = 9 cm.
?ds Sóng ngang truyền trên dây theo chiều dương Ox, λ = 24 cm, T = 0,6 s. Lúc t = 0, M đang ở vị trí cao nhất; N cách M 6 cm theo chiều truyền sóng.
+ Tốc độ truyền sóng là 40 cm/s. > 24 : 0,6.
+ N trễ pha π/2 so với M. > 6 cm = λ/4.
- N đạt vị trí cao nhất lúc t = 0,3 s. > Sau T/4 = 0,15 s.
+ Lúc t = 0, N đang qua vị trí cân bằng và đi lên. > Ngọn sóng đang tiến tới N.
?so Loa nhỏ phát âm đều mọi hướng với công suất 2 W. Lấy π = 3,14. Cường độ âm cách loa 5 m là bao nhiêu milioát trên mét vuông (làm tròn đến phần trăm)? | 6.37 | mW/m²
~ gan(2/(4*3.14*25)*1000, 6.37)
> I = 2 : (4·3,14·25) = 6,37·10⁻³ W/m² = 6,37 mW/m².
?so Sóng có f = 10 Hz. Hai điểm gần nhau nhất trên phương truyền dao động lệch pha π/2 cách nhau 25 cm. Tốc độ truyền sóng là bao nhiêu? | 10 | m/s
> λ/4 = 25 cm nên λ = 1 m, v = 1·10 = 10 m/s.
?tl Trận động đất phát ra hai loại sóng có tốc độ 8 km/s và 5 km/s. Trạm quan sát ghi nhận sóng thứ nhất đến trước sóng thứ hai 24 s. Tính khoảng cách từ tâm chấn tới trạm.
~ gan(320/5-320/8, 24)
> d/5 − d/8 = 24 nên d·(3/40) = 24, d = 320 km.
?tl Hai điểm M, N trên cùng phương truyền sóng cách nhau 20 cm, luôn dao động ngược pha. Tần số sóng 15 Hz, tốc độ truyền sóng nằm trong khoảng từ 1,5 m/s đến 2,5 m/s. Tính tốc độ và bước sóng.
~ gan(6/1.5/2, 2) and gan(6/2.5, 2.4)
> Ngược pha: d = (k + 0,5)λ nên v = λf = 0,2·15 : (k + 0,5) = 3 : (k + 0,5).<br>k = 1: v = 2 m/s (thỏa mãn); k = 0: 6 m/s; k = 2: 1,2 m/s (loại).<br>Vậy v = 2 m/s, λ = 2 : 15 ≈ 0,133 m = 13,3 cm.
""")
