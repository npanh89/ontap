from ly11 import bai
B = bai(12, "Giao thoa sóng", "🌀", """
🌀 | Giao thoa sóng mặt nước | Chỗ mạnh, chỗ yếu cố định
🤝 | Điều kiện | Hai nguồn kết hợp
📐 | Vị trí cực đại, cực tiểu | Dựa vào hiệu đường đi
🔦 | Thí nghiệm Young | i = λD/a
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thí nghiệm giao thoa sóng mặt nước
Cần rung gắn hai quả cầu nhỏ chạm mặt nước tại S₁ và S₂, dao động giống hệt nhau.
: a) Trên mặt nước xuất hiện những chỗ dao động rất mạnh và những chỗ [[gần như đứng yên|chảy xiết|sôi lên]], có vị trí [[cố định|thay đổi liên tục]].
: b) Ở chỗ dao động mạnh, hai sóng gặp nhau [[cùng pha|ngược pha]]; ở chỗ đứng yên, hai sóng gặp nhau [[ngược pha|cùng pha]].
: c) Hiện tượng hai sóng gặp nhau tạo nên các gợn sóng ổn định gọi là [[giao thoa sóng|phản xạ sóng|cộng hưởng]].
@ Hoạt động 2. Điều kiện cực đại, cực tiểu
Điểm M cách hai nguồn cùng pha S₁, S₂ các khoảng d₁, d₂ (k là số nguyên).
% d₂ − d₁ = kλ | d₂ − d₁ = (k + 0,5)λ
* M dao động với biên độ cực đại :: d₂ − d₁ = kλ
* M dao động với biên độ cực tiểu :: d₂ − d₁ = (k + 0,5)λ
* Đường trung trực của S₁S₂ :: d₂ − d₁ = kλ
@ Hoạt động 3. Điều kiện để có giao thoa
: a) Hai nguồn phải dao động cùng phương, cùng [[tần số|biên độ|khối lượng]] và có độ lệch pha [[không đổi theo thời gian|thay đổi liên tục|luôn bằng π]].
: b) Hai nguồn như vậy gọi là hai nguồn [[kết hợp|độc lập|trùng nhau]].
@ Hoạt động 4. Thí nghiệm Young về giao thoa ánh sáng
{{young()}}
Chiếu chùm sáng laze (đơn sắc) tới hai khe hẹp S₁, S₂.
{{van(40,3)}}
: a) Trên màn có [[các vạch sáng và tối xen kẽ, cách đều|một vệt sáng liên tục|hai vệt sáng]]. Hiện tượng chứng tỏ ánh sáng có tính chất [[sóng|hạt]].
: b) Khoảng vân i là khoảng cách giữa [[hai vân sáng liên tiếp|vân sáng và vân tối liền kề|vân trung tâm và mép màn]].
: c) Công thức khoảng vân: i = [[λD/a|λa/D|aD/λ]], suy ra λ = [[ai/D|aD/i|iD/a]].
: d) Trong đó a là [[khoảng cách hai khe|khoảng cách từ khe đến màn]], D là [[khoảng cách từ hai khe đến màn|khoảng cách hai khe]].
! vân sáng tại x = ki, vân tối tại x = (k + 0,5)i, với k = 0; ±1; ±2…
@@ II. Luyện tập
@ Bài 1. Hai nguồn trên mặt nước
Hai nguồn cùng pha, f = 20 Hz, tốc độ truyền sóng 40 cm/s.
: a) Bước sóng: [[2 cm|0,5 cm|800 cm]].
: b) Điểm M có d₁ = 10 cm, d₂ = 14 cm: d₂ − d₁ = [[2λ|1,5λ|4λ]], M thuộc [[cực đại|cực tiểu]].
: c) Điểm N có d₁ = 9 cm, d₂ = 12 cm: N thuộc [[cực tiểu|cực đại]].
@ Bài 2. Tính khoảng vân
a = 0,5 mm; D = 2 m; λ = 0,6 μm.
~ gan(.6e-6*2/.5e-3, 2.4e-3)
: a) i = [[2,4 mm|0,24 mm|24 mm]].
: b) Vân sáng bậc 3 cách vân trung tâm [[7,2 mm|4,8 mm|9,6 mm]].
: c) Vân tối gần vân trung tâm nhất cách nó [[1,2 mm|2,4 mm|0,6 mm]].
@w Bài 3. Trình bày lời giải
Thí nghiệm Young với a = 0,2 mm, D = 1,5 m. Khoảng cách giữa 9 vân sáng liên tiếp là 36 mm. Tính bước sóng ánh sáng.
~ gan(.2e-3*4.5e-3/1.5, 6e-7)
> 9 vân sáng liên tiếp có 8 khoảng vân: i = 36 : 8 = 4,5 mm.<br>λ = ai/D = 0,2·10⁻³·4,5·10⁻³ : 1,5 = 6·10⁻⁷ m = 0,6 μm.
@@ III. Vận dụng
@w Bài 4. Hai loa giống nhau
Hai loa giống nhau phát cùng một âm. Một người đi song song với đường nối hai loa nghe âm lúc to lúc nhỏ. Giải thích.
> Hai loa là hai nguồn kết hợp. Ở chỗ hai sóng âm tới cùng pha thì tăng cường nhau, âm to; ở chỗ hai sóng tới ngược pha thì làm yếu nhau, âm nhỏ. Người đi qua lần lượt các chỗ cực đại và cực tiểu nên nghe to, nhỏ xen kẽ.
@w Bài 5. Dùng ánh sáng trắng
Thay laze bằng ánh sáng trắng thì vân trung tâm và các vân bên cạnh có màu thế nào?
> Vân trung tâm màu trắng vì vân sáng của mọi màu đều nằm ở đó. Hai bên là các dải màu như cầu vồng, tím ở trong (gần vân trung tâm), đỏ ở ngoài vì ánh sáng đỏ có bước sóng lớn hơn nên khoảng vân lớn hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Hai nguồn kết hợp là hai nguồn dao động cùng phương và có
= cùng tần số, độ lệch pha không đổi theo thời gian
- cùng biên độ nhưng khác tần số
- tần số khác nhau, cùng pha ban đầu
- độ lệch pha thay đổi theo thời gian
> Điều kiện để có giao thoa ổn định.
? Giao thoa sóng là hiện tượng
= hai sóng kết hợp gặp nhau tạo nên các chỗ dao động mạnh, yếu cố định
- sóng bị bật trở lại khi gặp vật cản
- biên độ tăng mạnh khi tần số bằng tần số riêng
- sóng truyền từ môi trường này sang môi trường khác
> Theo định nghĩa.
? Với hai nguồn cùng pha, điểm M có biên độ cực đại khi
= $d_2 - d_1 = k\lambda$
- $d_2 - d_1 = (k+0,5)\lambda$
- $d_2 - d_1 = \dfrac{k\lambda}{4}$
- $d_2 + d_1 = k\lambda$
> Hai sóng tới M cùng pha.
? Với hai nguồn cùng pha, điểm M có biên độ cực tiểu khi
= $d_2 - d_1 = (k+0,5)\lambda$
- $d_2 - d_1 = k\lambda$
- $d_2 - d_1 = 2k\lambda$
- $d_2 + d_1 = (k+0,5)\lambda$
> Hai sóng tới M ngược pha.
? Công thức tính khoảng vân trong thí nghiệm Young là
= $i = \dfrac{\lambda D}{a}$
- $i = \dfrac{\lambda a}{D}$
- $i = \dfrac{aD}{\lambda}$
- $i = \dfrac{a}{\lambda D}$
> a: khoảng cách hai khe, D: khoảng cách khe đến màn.
? Hiện tượng giao thoa ánh sáng chứng tỏ ánh sáng
= có tính chất sóng
- truyền thẳng
- luôn có màu trắng
- là sóng âm
> Giao thoa là tính chất đặc trưng của sóng.
? Khoảng cách giữa 5 vân sáng liên tiếp bằng
= 4i
- 5i
- 6i
- 2,5i
> n vân có n − 1 khoảng.
? Vân sáng trung tâm ứng với hiệu đường đi
= bằng 0
- bằng λ
- bằng λ/2
- bằng 2λ
> Cách đều hai khe.
? Khoảng cách giữa vân sáng và vân tối liền kề bằng
= i/2
- i
- 2i
- i/4
> Vân tối nằm chính giữa hai vân sáng.
? Thí nghiệm Young có a = 1 mm, D = 2 m, λ = 0,5 μm. Khoảng vân là
= 1 mm
- 0,1 mm
- 10 mm
- 0,25 mm
> 0,5·10⁻⁶·2 : 10⁻³.
? Khi thay ánh sáng đỏ bằng ánh sáng lam, giữ nguyên các điều kiện khác, khoảng vân
= giảm
- tăng
- không đổi
- bằng 0
> Bước sóng nhỏ hơn.
? Đưa màn ra xa hai khe thì khoảng vân
= tăng
- giảm
- không đổi
- lúc tăng lúc giảm
> i tỉ lệ thuận với D.
? Hai nguồn nước cùng pha có bước sóng 3 cm. Điểm có d₂ − d₁ = 6 cm thuộc
= cực đại
- cực tiểu
- không xác định
- đường trung trực
> 6 = 2·3.
? Dùng ánh sáng trắng trong thí nghiệm Young, vân trung tâm có màu
= trắng
- đỏ
- tím
- đen
> Mọi màu đều có vân sáng ở đó.
? Hình vẽ là hệ vân trên màn, O là vân trung tâm. Điểm M là{{van(40,3,[(2,"M")])}}
= vân sáng bậc 2
- vân tối thứ 2
- vân sáng bậc 1
- vân sáng bậc 3
> Đếm từ O.
?ds Hai nguồn kết hợp cùng pha trên mặt nước, λ = 4 cm.
+ Điểm cách đều hai nguồn dao động với biên độ cực đại. > Hiệu đường đi bằng 0.
+ Điểm có d₂ − d₁ = 2 cm dao động với biên độ cực tiểu. > 0,5λ.
- Điểm có d₂ − d₁ = 8 cm dao động với biên độ cực tiểu. > 2λ: cực đại.
- Nếu hai nguồn có tần số khác nhau vẫn có hệ gợn sóng ổn định. > Phải cùng tần số.
?ds Thí nghiệm Young có khoảng vân 1,5 mm.
+ Vân sáng bậc 2 cách vân trung tâm 3 mm. > 2·1,5.
+ Vân tối gần vân trung tâm nhất cách nó 0,75 mm. > i/2.
- Khoảng cách giữa 4 vân sáng liên tiếp là 6 mm. > 3·1,5 = 4,5 mm.
+ Điểm cách vân trung tâm 3,75 mm là vân tối. > 2,5i.
?ds Các cách làm thay đổi khoảng vân.
+ Tăng khoảng cách D lên 2 lần thì i tăng 2 lần. > Tỉ lệ thuận.
- Tăng khoảng cách hai khe lên 2 lần thì i tăng 2 lần. > Giảm 2 lần.
+ Dùng ánh sáng có bước sóng lớn hơn thì i tăng. > Tỉ lệ thuận với λ.
+ Tăng cả a và D lên 2 lần thì i không đổi. > i = λD/a.
?so a = 0,4 mm; D = 1,6 m; λ = 0,5 μm. Khoảng vân là bao nhiêu milimét? | 2 | mm
> i = 0,5·10⁻⁶·1,6 : (0,4·10⁻³) = 2·10⁻³ m = 2 mm.
?so Hai nguồn có f = 25 Hz, tốc độ truyền sóng 0,5 m/s. Bước sóng bao nhiêu xentimét? | 2 | cm
> λ = 0,5 : 25 = 0,02 m = 2 cm.
?so Khoảng cách giữa 11 vân sáng liên tiếp là 15 mm. Khoảng vân là bao nhiêu? | 1.5 | mm
> i = 15 : 10 = 1,5 mm.
# vd | Bài tập vận dụng | Trung bình | 45
? Trên đoạn thẳng nối hai nguồn kết hợp cùng pha, khoảng cách giữa hai cực đại liên tiếp bằng
= λ/2
- λ
- λ/4
- 2λ
> Dịch một đoạn x thì hiệu đường đi đổi 2x.
? Hai nguồn cùng pha có f = 40 Hz, v = 0,24 m/s. Khoảng cách giữa hai cực đại liên tiếp trên đoạn nối hai nguồn là
= 3 mm
- 6 mm
- 1,5 mm
- 12 mm
> λ = 6 mm.
? Trong thí nghiệm Young a = 0,3 mm, D = 1,5 m, i = 3 mm. Bước sóng ánh sáng là
= 0,6 μm
- 0,45 μm
- 0,15 μm
- 0,67 μm
~ gan(.3e-3*3e-3/1.5, 6e-7)
> λ = ai/D.
? Khoảng vân 1,2 mm. Tại điểm cách vân trung tâm 4,2 mm có
= vân tối
- vân sáng bậc 3
- vân sáng bậc 4
- vân sáng bậc 2
> 4,2 : 1,2 = 3,5.
? Khoảng cách từ vân sáng bậc 2 đến vân sáng bậc 5 cùng phía là 4,5 mm. Khoảng vân là
= 1,5 mm
- 0,9 mm
- 0,64 mm
- 2,25 mm
> 3i = 4,5.
? Khoảng cách từ vân sáng bậc 3 bên trái đến vân sáng bậc 4 bên phải vân trung tâm là
= 7i
- i
- 6i
- 8i
> 3i + 4i.
? Hai nguồn cùng pha tạo giao thoa. Tại M (d₁ = 16 cm, d₂ = 20 cm) có cực đại, giữa M và đường trung trực còn 1 dãy cực đại khác. Bước sóng là
= 2 cm
- 4 cm
- 1 cm
- 1,33 cm
> M thuộc cực đại bậc 2: 4 = 2λ.
? Ánh sáng dùng trong thí nghiệm Young có a = 0,5 mm, D = 1 m, i = 1,1 mm. Ánh sáng thuộc vùng
= nhìn thấy, λ = 0,55 μm
- hồng ngoại, λ = 2,2 μm
- tử ngoại, λ = 0,055 μm
- nhìn thấy, λ = 0,45 μm
~ gan(.5e-3*1.1e-3, 5.5e-7)
> λ = ai/D.
? Thay ánh sáng λ₁ = 0,6 μm bằng λ₂ thì khoảng vân giảm từ 1,8 mm còn 1,2 mm. λ₂ bằng
= 0,4 μm
- 0,9 μm
- 0,5 μm
- 0,45 μm
> i tỉ lệ với λ.
? Trong vùng giao thoa rộng 12 mm (vân trung tâm ở chính giữa), khoảng vân 2 mm, tính cả hai mép có số vân sáng là
= 7
- 6
- 5
- 13
> x từ −6 đến 6 mm: k từ −3 đến 3.
?ds Thí nghiệm Young: a = 0,6 mm, D = 1,2 m, λ = 0,5 μm.
~ gan(.5e-6*1.2/.6e-3, 1e-3)
+ Khoảng vân là 1 mm. > λD/a.
+ Tại x = 2,5 mm là vân tối. > 2,5i.
- Hiệu đường đi tới vân sáng bậc 2 là 2 μm. > 2λ = 1 μm.
+ Nếu dịch màn ra xa thêm 0,6 m thì i = 1,5 mm. > D = 1,8 m.
?ds Hai nguồn kết hợp cùng pha S₁, S₂ cách nhau 9 cm trên mặt nước, λ = 2 cm.
+ Khoảng cách giữa hai cực đại liên tiếp trên đoạn S₁S₂ là 1 cm. > λ/2.
+ Trên đoạn S₁S₂ có 9 cực đại. > |kλ| < 9 nên k từ −4 đến 4.
- Trung điểm của S₁S₂ là cực tiểu. > Cực đại vì hai nguồn cùng pha.
+ Điểm cách S₁ 12 cm, cách S₂ 15 cm là cực tiểu. > Hiệu 3 cm = 1,5λ.
?so a = 0,2 mm; D = 1,2 m; khoảng vân 3,6 mm. Bước sóng ánh sáng là bao nhiêu micrômét? | .6 | μm
~ gan(.2e-3*3.6e-3/1.2, 6e-7)
> λ = 0,2·10⁻³·3,6·10⁻³ : 1,2 = 6·10⁻⁷ m = 0,6 μm.
?so Ánh sáng có λ = 0,6 μm trong chân không. Tần số là bao nhiêu (đơn vị 10¹⁴ Hz)? | 5 | ·10¹⁴ Hz
> f = 3·10⁸ : (6·10⁻⁷) = 5·10¹⁴ Hz.
?so Khoảng cách từ vân trung tâm đến vân sáng bậc 4 là 6,8 mm. Khoảng vân là bao nhiêu? | 1.7 | mm
> i = 6,8 : 4 = 1,7 mm.
?tl Thí nghiệm Young: a = 0,25 mm, D = 1,5 m. Khoảng cách giữa 12 vân sáng liên tiếp là 36,3 mm. a) Tính khoảng vân, bước sóng. b) Tại điểm cách vân trung tâm 9,9 mm có vân sáng hay vân tối?
~ gan(.25e-3*3.3e-3/1.5, 5.5e-7)
> a) i = 36,3 : 11 = 3,3 mm; λ = ai/D = 0,25·10⁻³·3,3·10⁻³ : 1,5 = 5,5·10⁻⁷ m = 0,55 μm.<br>b) 9,9 : 3,3 = 3: vân sáng bậc 3.
?tl Hai nguồn A, B cùng pha, f = 50 Hz. Trên đoạn AB, khoảng cách giữa hai cực đại liên tiếp là 4 mm. Tính bước sóng, tốc độ truyền sóng và cho biết điểm M cách A 10 cm, cách B 12 cm là cực đại hay cực tiểu.
> λ/2 = 4 mm nên λ = 8 mm = 0,8 cm; v = 0,008·50 = 0,4 m/s.<br>d₂ − d₁ = 2 cm = 2,5λ: M là cực tiểu.
# nc | Bài tập nâng cao | Nâng cao | 40
? Dịch màn lại gần hai khe 25 cm thì khoảng vân giảm từ 1 mm còn 0,8 mm, a = 0,6 mm. Bước sóng là
= 0,48 μm
- 0,60 μm
- 0,75 μm
- 0,40 μm
~ gan(.6e-3*.2e-3/.25, 4.8e-7)
> Δi = λ·ΔD/a nên λ = 0,6·10⁻³·0,2·10⁻³ : 0,25.
? Thí nghiệm Young với hai ánh sáng λ₁ = 0,4 μm và λ₂ = 0,6 μm cùng lúc. Vân sáng cùng màu vân trung tâm và gần nó nhất ứng với
= bậc 3 của λ₁ và bậc 2 của λ₂
- bậc 2 của λ₁ và bậc 3 của λ₂
- bậc 1 của cả hai
- bậc 4 của λ₁ và bậc 6 của λ₂
> k₁λ₁ = k₂λ₂.
? Ánh sáng trắng (0,38–0,76 μm), a = 1 mm, D = 2 m. Bề rộng dải màu (quang phổ) bậc 1 là
= 0,76 mm
- 1,52 mm
- 0,38 mm
- 1,14 mm
> ΔλD/a = 0,38·10⁻³·2 m.
? Hai nguồn cùng pha S₁, S₂ cách nhau 10λ. Số cực đại trên đoạn S₁S₂, không kể hai nguồn, là
= 19
- 21
- 20
- 10
> |k| < 10 nên k từ −9 đến 9.
?ds Hai loa giống nhau cùng pha đặt cách nhau 1,5 m, phát âm tần số 680 Hz, tốc độ âm 340 m/s. Một micro di chuyển trên đoạn nối hai loa.
+ Bước sóng là 0,5 m. > 340 : 680.
+ Trung điểm của đoạn nối là chỗ âm to. > Hiệu đường đi bằng 0.
+ Hai chỗ âm to liên tiếp cách nhau 25 cm. > λ/2.
- Điểm cách trung điểm 25 cm là chỗ âm rất nhỏ. > Hiệu đường đi 50 cm = λ: âm to. Âm nhỏ cách trung điểm 12,5 cm.
?so Trên màn có vùng giao thoa rộng 20 mm đối xứng qua vân trung tâm, khoảng vân 1,8 mm. Có bao nhiêu vân sáng? | 11 | vân
> 10 : 1,8 ≈ 5,6 nên k từ −5 đến 5: có 11 vân.
?so Hai nguồn cùng pha cách nhau 13 cm, λ = 4 cm. Trên đoạn nối hai nguồn có bao nhiêu cực tiểu? | 6 | cực tiểu
> |(k + 0,5)·4| < 13 nên |k + 0,5| < 3,25: k từ −3 đến 2, có 6 cực tiểu.
?tl Trong thí nghiệm Young, khi tăng khoảng cách hai khe thêm 0,1 mm thì khoảng vân giảm từ 2 mm còn 1,6 mm. Biết D = 1,2 m. Tính khoảng cách hai khe ban đầu và bước sóng.
~ gan(.4e-3*2e-3/1.2, 6.67e-7)
> λD = ai không đổi: 2a = 1,6(a + 0,1) nên 0,4a = 0,16, a = 0,4 mm.<br>λ = ai/D = 0,4·10⁻³·2·10⁻³ : 1,2 ≈ 6,67·10⁻⁷ m ≈ 0,67 μm.
?tl Hai nguồn A, B cùng pha cách nhau 8 cm trên mặt nước, λ = 2 cm. Xét điểm M trên đường vuông góc với AB tại A, AM = 6 cm. M thuộc cực đại hay cực tiểu? Giữa M và đường trung trực của AB còn bao nhiêu dãy cực đại khác?
> MB = √(8² + 6²) = 10 cm; MB − MA = 4 cm = 2λ: M thuộc cực đại bậc 2.<br>Giữa M và đường trung trực (bậc 0) còn 1 dãy cực đại (bậc 1).
""")
