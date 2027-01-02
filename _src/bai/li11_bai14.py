from ly11 import bai
B = bai(14, "Bài tập về sóng", "🧮", """
🌊 | Dạng 1 | Đại lượng đặc trưng, đồ thị sóng
🌀 | Dạng 2 | Giao thoa, khoảng vân
🎸 | Dạng 3 | Sóng dừng
""", r"""
@@ I. Ôn kiến thức
@ Hoạt động 1. Ghép công thức
% λ = v/f | i = λD/a | L = nλ/2 | L = (2n + 1)λ/4 | I = E/(SΔt)
* Liên hệ bước sóng, tốc độ, tần số :: λ = v/f
* Khoảng vân trong thí nghiệm Young :: i = λD/a
* Sóng dừng trên dây hai đầu cố định :: L = nλ/2
* Sóng dừng trong cột khí một đầu kín, một đầu hở :: L = (2n + 1)λ/4
* Cường độ sóng :: I = E/(SΔt)
@ Hoạt động 2. Khoảng cách cần nhớ
: a) Hai điểm gần nhau nhất trên phương truyền sóng dao động cùng pha cách nhau [[λ|λ/2|λ/4]], ngược pha cách nhau [[λ/2|λ|λ/4]].
: b) Hai nút sóng dừng liên tiếp cách nhau [[λ/2|λ|λ/4]].
: c) Hai cực đại giao thoa liên tiếp trên đoạn nối hai nguồn cách nhau [[λ/2|λ|2λ]].
: d) Hai vân sáng liên tiếp cách nhau [[i|i/2|2i]].
@@ II. Các dạng bài tập
@ Dạng 1. Đọc đồ thị sóng
Sóng hình sin truyền theo chiều dương Ox, chu kì 2 s.
{{dt([(DO,"",lambda x: 4*sin(2*pi*x/60))],(0,120,15),(-4,4,2),"x (cm)","u (cm)")}}
: a) Biên độ: [[4 cm|8 cm|2 cm]]; bước sóng: [[60 cm|30 cm|120 cm]].
: b) Tốc độ truyền sóng: [[0,3 m/s|1,2 m/s|30 m/s]].
: c) Nếu tần số tăng lên 2 Hz (tốc độ không đổi) thì bước sóng là [[15 cm|30 cm|60 cm]].
@ Dạng 2. Sóng dừng trên lò xo
Lò xo dài 0,9 m, hai đầu coi là nút, rung với tần số 40 Hz thì có một bụng duy nhất.
: a) λ = [[1,8 m|0,9 m|0,45 m]]; v = [[72 m/s|36 m/s|18 m/s]].
: b) Để có hai bụng, tần số phải là [[80 Hz|20 Hz|60 Hz]].
@ Dạng 3. Thí nghiệm Young
Với a = 0,5 mm, khoảng vân là 1,2 mm. Dịch màn ra xa hai khe thêm 50 cm thì khoảng vân là 1,8 mm.
~ gan(.5e-3*.6e-3/.5, 6e-7) and gan(.5e-3*1.2e-3/6e-7, 1)
: a) Độ tăng khoảng vân: [[0,6 mm|3 mm|1,5 mm]] ứng với ΔD = 0,5 m.
: b) λ = a·Δi/ΔD = [[0,6 μm|0,5 μm|0,06 μm]].
: c) Khoảng cách ban đầu từ khe đến màn: D = [[1 m|1,5 m|0,5 m]].
@w Dạng 4. Trình bày lời giải
Trong một thí nghiệm giao thoa sóng nước, hai nguồn cùng pha có f = 10 Hz, M cách hai nguồn 15 cm và 21 cm là cực đại, giữa M và đường trung trực có một dãy cực đại khác. Tính tốc độ truyền sóng.
> M là cực đại bậc 2: d₂ − d₁ = 2λ = 6 cm nên λ = 3 cm. v = λf = 3·10 = 30 cm/s.
@@ III. Vận dụng
@w Bài 1. Các bước giải bài tập sóng
Nêu các bước em thường làm khi giải một bài tập về sóng dừng hoặc giao thoa.
> 1) Xác định loại hiện tượng, điều kiện biên (đầu cố định hay tự do, nguồn cùng pha).<br>2) Đổi đơn vị, vẽ hình đánh dấu nút, bụng hoặc vân.<br>3) Viết điều kiện (L = nλ/2, d₂ − d₁ = kλ, x = ki…), tìm λ hoặc n.<br>4) Dùng v = λf để tìm đại lượng còn lại, kiểm tra xem kết quả có hợp lí không.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Sóng có chu kì 0,2 s, tốc độ 3 m/s. Bước sóng là
= 0,6 m
- 15 m
- 0,07 m
- 6 m
> λ = vT.
? Trong 4 s có 8 dao động của nguồn, bước sóng 15 cm. Tốc độ truyền sóng là
= 30 cm/s
- 7,5 cm/s
- 60 cm/s
- 120 cm/s
> f = 2 Hz.
? Khoảng cách giữa 7 vân sáng liên tiếp là 9 mm. Khoảng vân là
= 1,5 mm
- 1,29 mm
- 1,125 mm
- 3 mm
> 6 khoảng.
? Dây hai đầu cố định dài 1 m, λ = 40 cm. Số bụng là
= 5
- 4
- 6
- 2
> 100 : 20.
? Đồ thị u – x như hình. Sóng có tốc độ 6 m/s. Tần số là{{dt([(DO,"",lambda x: 2*cos(2*pi*x/3))],(0,6,.75),(-2,2,1),"x (m)","u (cm)")}}
= 2 Hz
- 0,5 Hz
- 18 Hz
- 1 Hz
> λ = 3 m.
? Ánh sáng vàng có bước sóng 0,6 μm trong chân không có tần số
= 5·10¹⁴ Hz
- 5·10¹² Hz
- 2·10¹⁴ Hz
- 1,8·10² Hz
> c/λ.
? Hai nguồn cùng pha, λ = 1,5 cm. Điểm có hiệu đường đi 3,75 cm là
= cực tiểu
- cực đại bậc 2
- cực đại bậc 3
- điểm thuộc trung trực
> 3,75 = 2,5·1,5.
? Hai khe Young cách nhau 0,8 mm, màn cách 1,6 m, λ = 0,45 μm. Khoảng vân là
= 0,9 mm
- 0,225 mm
- 1,8 mm
- 9 mm
~ gan(.45e-6*1.6/.8e-3, 9e-4)
> λD/a.
? Trên dây có sóng dừng, nút và bụng liền kề cách nhau 6 cm. Bước sóng là
= 24 cm
- 12 cm
- 6 cm
- 18 cm
> λ/4 = 6 cm.
? Sóng nào sau đây truyền được trong chân không?
= Sóng vô tuyến
- Sóng âm
- Sóng trên lò xo
- Sóng trên mặt nước
> Sóng điện từ.
? Sóng ngang và sóng dọc khác nhau ở
= phương dao động của phần tử so với phương truyền sóng
- tốc độ truyền sóng
- khả năng truyền năng lượng
- tần số
> Theo định nghĩa.
? Cột khí một đầu kín dài 20 cm có âm trầm nhất với bước sóng
= 80 cm
- 40 cm
- 20 cm
- 10 cm
> λ = 4L.
? Loa phát âm có tần số 680 Hz, v = 340 m/s. Hai điểm gần nhau nhất trên phương truyền dao động ngược pha cách nhau
= 25 cm
- 50 cm
- 12,5 cm
- 1 m
> λ/2.
? Khi dùng ánh sáng có bước sóng lớn hơn trong thí nghiệm Young, hệ vân
= giãn rộng ra
- co lại
- không đổi
- biến mất
> i tỉ lệ với λ.
? Năng lượng 3 J truyền qua diện tích 0,5 m² trong 20 s. Cường độ sóng là
= 0,3 W/m²
- 30 W/m²
- 0,075 W/m²
- 120 W/m²
> 3 : (0,5·20).
?ds Sóng có đồ thị như hình, truyền với tốc độ 20 cm/s.{{dt([(DO,"",lambda x: 3*cos(2*pi*x/10))],(0,20,2.5),(-3,3,1.5),"x (cm)","u (cm)")}}
+ Biên độ là 3 cm. > Đọc trên trục đứng.
+ Chu kì là 0,5 s. > 10 : 20.
- Hai điểm x = 0 và x = 5 cm dao động cùng pha. > Ngược pha.
+ Hai điểm x = 0 và x = 20 cm dao động cùng pha. > Cách nhau 2λ.
?ds Dây hai đầu cố định dài 2 m, v = 40 m/s.
+ Tần số nhỏ nhất có sóng dừng là 10 Hz. > v/(2L).
+ Ở 30 Hz dây có 3 bụng. > n = 3.
- Ở 25 Hz dây có sóng dừng. > 25 không chia hết cho 10.
+ Khi có 4 bụng thì có 5 nút. > n + 1.
?ds Thí nghiệm Young có a = 1 mm, D = 2 m, i = 1,2 mm.
+ Bước sóng là 0,6 μm. > ai/D.
+ Vân sáng bậc 3 cách vân trung tâm 3,6 mm. > 3i.
- Điểm cách vân trung tâm 3 mm là vân sáng. > 2,5i: vân tối.
+ Giảm a còn 0,5 mm thì i = 2,4 mm. > Tỉ lệ nghịch.
?so Sóng truyền 45 m trong 15 s, tần số 2 Hz. Bước sóng là bao nhiêu? | 1.5 | m
> v = 3 m/s; λ = 3 : 2 = 1,5 m.
?so Dây dài 75 cm, hai đầu cố định, có 3 bụng. Bước sóng là bao nhiêu? | 50 | cm
> λ = 2·75 : 3 = 50 cm.
?so a = 0,6 mm; D = 1,5 m; i = 1,2 mm. Bước sóng là bao nhiêu micrômét? | .48 | μm
> λ = 0,6·10⁻³·1,2·10⁻³ : 1,5 = 4,8·10⁻⁷ m = 0,48 μm.
# vd | Bài tập vận dụng | Trung bình | 45
? Thuyền đậu thấy ngọn sóng đập vào mạn 10 lần trong 27 s. Khoảng cách giữa hai ngọn sóng là 6 m. Tốc độ sóng là
= 2 m/s
- 2,2 m/s
- 18 m/s
- 0,5 m/s
> T = 27 : 9 = 3 s.
? Hai điểm M, N trên phương truyền sóng cách nhau 2,5λ thì dao động
= ngược pha
- cùng pha
- lệch pha π/2
- lệch pha π/3
> Số bán nguyên lần bước sóng.
? Trên đoạn thẳng nối hai nguồn cùng pha, hai cực tiểu liên tiếp cách nhau 6 mm, f = 30 Hz. Tốc độ truyền sóng là
= 36 cm/s
- 18 cm/s
- 72 cm/s
- 9 cm/s
> λ = 12 mm.
? Dây đàn hồi có sóng dừng 2 bụng ở f₁, giữ dây, tăng tần số thêm 20 Hz thì có 3 bụng. f₁ bằng
= 40 Hz
- 20 Hz
- 60 Hz
- 30 Hz
> Mỗi bụng ứng với 20 Hz.
? Dịch màn từ vị trí cách khe 1,2 m ra 1,8 m thì khoảng vân
= tăng 1,5 lần
- giảm 1,5 lần
- tăng 0,6 lần
- không đổi
> Tỉ lệ với D.
? Cùng thiết bị Young, ánh sáng λ₁ = 0,5 μm cho i₁ = 1 mm. Ánh sáng λ₂ cho 5 vân sáng liên tiếp trải trên 5,2 mm. λ₂ bằng
= 0,65 μm
- 0,52 μm
- 0,60 μm
- 0,38 μm
> i₂ = 1,3 mm.
? Một sóng khi truyền từ nước ra không khí có bước sóng giảm 4,4 lần. Tốc độ âm trong không khí là 340 m/s. Tốc độ âm trong nước là
= 1 496 m/s
- 77 m/s
- 344 m/s
- 1 360 m/s
> v tỉ lệ với λ.
? Dao động kí đặt 2 ms/ô, một chu kì chiếm 2,5 ô. Âm này trong không khí (340 m/s) có bước sóng
= 1,7 m
- 0,85 m
- 3,4 m
- 68 m
> T = 5 ms.
? Dây một đầu cố định, một đầu tự do dài 1,05 m có sóng dừng với 4 nút (kể cả đầu cố định). Bước sóng là
= 0,6 m
- 0,7 m
- 0,3 m
- 1,2 m
> L = 7λ/4.
? Trong miền giao thoa, cực đại bậc 3 (d₂ − d₁ = 3λ) có hiệu đường đi 6,6 cm. Cực tiểu gần đường trung trực nhất có hiệu đường đi
= 1,1 cm
- 2,2 cm
- 3,3 cm
- 0,55 cm
> 0,5λ với λ = 2,2 cm.
?ds Hai nguồn sóng nước cùng pha A, B cách nhau 15 cm, f = 20 Hz, v = 60 cm/s.
+ λ = 3 cm. > 60 : 20.
+ Trên đoạn AB, cực đại liên tiếp cách nhau 1,5 cm. > λ/2.
+ Trung điểm AB là cực đại. > Hai nguồn cùng pha.
- Điểm M có MA = 8 cm, MB = 12,5 cm là cực đại. > 4,5 = 1,5λ: cực tiểu.
?ds Ống khí kín một đầu, v = 340 m/s, ở tần số 850 Hz có hai vị trí mặt nước liên tiếp cho âm to nhất.
+ Bước sóng là 40 cm. > 340 : 850.
+ Hai vị trí đó cách nhau 20 cm. > λ/2.
- Cột khí ngắn nhất cho âm to nhất dài 20 cm. > λ/4 = 10 cm.
+ Tăng tần số thì hai vị trí gần nhau hơn. > λ giảm.
?so Sóng có tốc độ 12 m/s, hai điểm gần nhau nhất dao động ngược pha cách nhau 30 cm. Tần số là bao nhiêu? | 20 | Hz
> λ = 0,6 m; f = 12 : 0,6 = 20 Hz.
?so Vân sáng bậc 5 và vân sáng bậc 2 khác phía vân trung tâm cách nhau 9,8 mm. Khoảng vân là bao nhiêu? | 1.4 | mm
> 7i = 9,8 nên i = 1,4 mm.
?so Dây đàn 66 cm phát âm trầm nhất 196 Hz. Muốn phát 220 Hz, phần dây dao động phải dài bao nhiêu? | 58.8 | cm
> 66·196 : 220 = 58,8 cm.
?tl Một sóng có bước sóng 0,4 m, chu kì 1 s. a) Tính tốc độ. b) Cho tần số nguồn tăng thành 4 Hz trong cùng môi trường, tính bước sóng mới và nêu cách vẽ lại đồ thị u – x.
> a) v = 0,4 m/s.<br>b) λ' = v/f = 0,4 : 4 = 0,1 m. Đồ thị mới có các đỉnh cách nhau 10 cm thay vì 40 cm, tức trên cùng đoạn trục x có số dao động gấp 4 lần (biên độ giữ như đề cho).
?tl Thí nghiệm Young: a = 0,4 mm, λ = 0,6 μm, trên màn khoảng cách từ vân sáng bậc 1 đến vân sáng bậc 6 cùng phía là 9 mm. Tính khoảng vân và khoảng cách D.
~ gan(.4e-3*1.8e-3/.6e-6, 1.2)
> 5i = 9 nên i = 1,8 mm. D = ai/λ = 0,4·10⁻³·1,8·10⁻³ : (0,6·10⁻⁶) = 1,2 m.
# nc | Bài tập nâng cao | Nâng cao | 40
? Dây hai đầu cố định dài L có sóng dừng. Khoảng thời gian giữa hai lần liên tiếp dây duỗi thẳng là 5 ms, khoảng cách hai nút liên tiếp 20 cm. Tốc độ truyền sóng là
= 40 m/s
- 20 m/s
- 80 m/s
- 4 m/s
> T = 10 ms, λ = 40 cm.
? Thí nghiệm Young với λ₁ = 0,48 μm và λ₂ cùng lúc; vân sáng bậc 5 của λ₁ trùng vân sáng bậc 4 của λ₂. λ₂ bằng
= 0,60 μm
- 0,384 μm
- 0,64 μm
- 0,72 μm
> 5·0,48 : 4.
? Hai điểm trên phương truyền sóng cách nhau 28 cm, lệch pha (2k + 1)π/2. Tốc độ truyền 4 m/s, tần số trong khoảng 22 Hz đến 26 Hz. Tần số là
= 25 Hz
- 24 Hz
- 23 Hz
- 22,5 Hz
> d = (2k + 1)λ/4 nên f = (2k + 1)·4 : 1,12 = 3,571(2k + 1); k = 3.
? Trong thí nghiệm Young a = 1 mm, D = 2 m, ánh sáng trắng 0,38–0,76 μm. Tại điểm cách vân trung tâm 3 mm, số bức xạ cho vân sáng là
= 2
- 1
- 3
- 4
> λ = 1,5/k (μm): k = 2 → 0,75; k = 3 → 0,5.
~ gan(1e-3*3e-3/2, 1.5e-6)
?ds Sóng dừng trên dây hai đầu cố định dài 1,2 m với hai tần số liên tiếp 40 Hz và 50 Hz.
+ Tần số nhỏ nhất có sóng dừng là 10 Hz. > Hiệu hai tần số.
+ Tốc độ truyền sóng là 24 m/s. > 2·1,2·10.
+ Ở 40 Hz có 4 bụng. > 40 : 10.
- Ở 50 Hz bước sóng là 24 cm. > 24 : 50 = 48 cm.
?so Hai nguồn cùng pha cách nhau 12 cm, λ = 1,6 cm. Số cực đại trên đoạn nối hai nguồn là bao nhiêu? | 15 | cực đại
> |k| < 12 : 1,6 = 7,5 nên k từ −7 đến 7: 15 cực đại.
?so Thí nghiệm Young: màn dịch lại gần 30 cm thì khoảng vân giảm 0,15 mm, λ = 0,5 μm. Khoảng cách hai khe là bao nhiêu milimét? | 1 | mm
> a = λ·ΔD/Δi = 0,5·10⁻⁶·0,3 : (0,15·10⁻³) = 10⁻³ m = 1 mm.
?tl Một sóng truyền theo chiều dương Ox với tốc độ 1 m/s. Lúc t = 0 đồ thị có ngọn sóng ở x = 0; 40 cm; 80 cm. Hỏi sau 0,1 s ngọn sóng ở những vị trí nào? Điểm x = 20 cm lúc này có li độ bao nhiêu, nếu biên độ là 2 cm?
> λ = 40 cm. Sau 0,1 s sóng dịch đi 10 cm: ngọn sóng ở x = 10 cm, 50 cm, 90 cm.<br>Điểm x = 20 cm cách ngọn sóng 10 cm = λ/4 nên li độ bằng 0.
?tl Trong thí nghiệm Young, khoảng cách hai khe 0,5 mm, D = 2 m, dùng đồng thời λ₁ = 0,5 μm và λ₂ = 0,6 μm. a) Tính khoảng vân của mỗi bức xạ. b) Tìm khoảng cách nhỏ nhất từ vân trung tâm đến vân sáng cùng màu với nó.
~ gan(.5e-6*2/.5e-3, 2e-3) and gan(.6e-6*2/.5e-3, 2.4e-3)
> a) i₁ = 2 mm; i₂ = 2,4 mm.<br>b) k₁·2 = k₂·2,4 nên k₁ : k₂ = 6 : 5. Khoảng cách nhỏ nhất: 6·2 = 12 mm.
""")
