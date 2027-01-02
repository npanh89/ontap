from ly10 import bai
B = bai(4, "Độ dịch chuyển và quãng đường đi được", "🧭", """
📍 | Vị trí của vật | Vật làm gốc, hệ tọa độ, hệ quy chiếu
➡️ | Độ dịch chuyển | Vectơ nối vị trí đầu với vị trí cuối
🛤️ | Quãng đường | Độ dài đường đi, luôn không âm
➕ | Tổng hợp độ dịch chuyển | Cộng vectơ, dùng định lí Pythagore
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Xác định vị trí của vật
: a) Để xác định vị trí của vật cần chọn một [[vật làm gốc|đồng hồ|đơn vị khối lượng]] và hệ trục tọa độ gắn với nó, với tỉ xích thích hợp.
: b) Để xác định thời điểm cần chọn [[mốc thời gian và đồng hồ|vật làm gốc|trục tọa độ]].
: c) Hệ tọa độ gắn với vật làm gốc cùng với đồng hồ và mốc thời gian gọi là [[hệ quy chiếu|chất điểm|quỹ đạo]].
: d) Vật được coi là chất điểm khi kích thước của nó [[rất nhỏ so với độ dài đường đi|rất lớn|bằng độ dài đường đi]].
@ Hoạt động 2. Độ dịch chuyển
{{vec("0,120,d,d",w=260,h=70,x=60,y=36)}}
: a) Độ dịch chuyển cho biết [[độ dài và hướng của sự thay đổi vị trí|chỉ độ dài đường đi|tốc độ chuyển động]].
: b) Độ dịch chuyển là đại lượng [[vectơ|vô hướng]], được biểu diễn bằng mũi tên nối [[vị trí đầu với vị trí cuối|vị trí cuối với vị trí đầu]].
: c) Khi vật chuyển động trên một đường thẳng, chọn chiều dương, giá trị của độ dịch chuyển có thể [[dương, âm hoặc bằng 0|chỉ dương]].
@ Hoạt động 3. Phân biệt độ dịch chuyển và quãng đường
Một người đi từ nhà (O) về phía đông 400 m đến siêu thị, rồi quay lại phía tây 100 m đến bưu điện. Chọn chiều dương là chiều từ tây sang đông.
: a) Quãng đường đi được là [[500 m|300 m|400 m]]. ~~ 400+100==500
: b) Độ dịch chuyển là [[300 m|500 m|−300 m]], hướng [[đông|tây]]. ~~ 400-100==300
: c) Nếu người đó quay về đến nhà thì độ dịch chuyển bằng [[0|800 m|400 m]].
! độ lớn độ dịch chuyển luôn nhỏ hơn hoặc bằng quãng đường; hai giá trị bằng nhau khi vật chuyển động thẳng và không đổi chiều.
@ Hoạt động 4. Tổng hợp độ dịch chuyển
{{vec("0,120,d₁,x 90,80,d₂,l",hbh=True,x=70,y=130,w=280,h=170)}}Một người đi 4 km về phía đông rồi đi 3 km về phía bắc.
: a) Độ dịch chuyển tổng hợp: $\vec d =$ [[d₁ + d₂ (cộng vectơ)|d₁ − d₂ (trừ vectơ)|d₁ · d₂]].
: b) Độ lớn: d = [[5 km|7 km|1 km]]. ~~ hypot(4,3)==5
: c) Quãng đường đi được là [[7 km|5 km|12 km]].
: d) Hướng của độ dịch chuyển: đông bắc, lệch khoảng [[37°|53°|45°]] so với hướng đông. ~~ gan(degrees(atan(3/4)),37)
@@ II. Luyện tập
@ Bài 1. Đại lượng nào?
% Độ dịch chuyển | Quãng đường
* Số đo trên đồng hồ công-tơ-mét của xe :: Quãng đường
* "Cách đây 3 km về hướng nam" :: Độ dịch chuyển
* Luôn tăng khi vật chuyển động :: Quãng đường
* Có thể bằng 0 dù vật đã đi rất xa :: Độ dịch chuyển
@w Bài 2. Trình bày lời giải
Một vận động viên bơi hết chiều dài bể 50 m rồi quay lại bơi tiếp 20 m. Tính quãng đường và độ dịch chuyển.
> Chọn chiều dương theo chiều bơi ban đầu. Quãng đường: s = 50 + 20 = 70 m. Độ dịch chuyển: d = 50 − 20 = 30 m, theo chiều dương.
@@ III. Vận dụng
@w Bài 3. Từ nhà đến trường
Mở bản đồ trên điện thoại, xem đường đi từ nhà em đến trường. So sánh quãng đường và độ dịch chuyển. Vì sao ứng dụng gọi xe tính tiền theo quãng đường?
> Quãng đường là độ dài đường đi theo các con phố, thường lớn hơn độ dài đoạn thẳng nối nhà và trường (độ lớn độ dịch chuyển). Ứng dụng tính tiền theo quãng đường vì nhiên liệu và thời gian tiêu tốn phụ thuộc vào đường xe thật sự đi, không phụ thuộc khoảng cách thẳng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Độ dịch chuyển là
= đại lượng vectơ nối vị trí đầu và vị trí cuối của vật
- độ dài đường đi của vật ;; đại lượng vô hướng luôn dương ;; khoảng thời gian chuyển động
> Cho biết cả độ dài và hướng của sự thay đổi vị trí.
? Độ dịch chuyển và quãng đường có độ lớn bằng nhau khi vật
= chuyển động thẳng, không đổi chiều
- chuyển động thẳng có đổi chiều ;; chuyển động tròn ;; quay về vị trí ban đầu
> Các trường hợp khác độ lớn độ dịch chuyển nhỏ hơn.
? Đại lượng nào không thể có giá trị âm?
= Quãng đường
- Độ dịch chuyển trên một trục ;; Tọa độ của vật ;; Giá trị vận tốc trên một trục
> Quãng đường là độ dài đường đi.
? Hệ quy chiếu gồm
= vật làm gốc, hệ tọa độ gắn với vật làm gốc, mốc thời gian và đồng hồ
- chỉ hệ tọa độ ;; chỉ mốc thời gian và đồng hồ ;; vật chuyển động và quỹ đạo
> Xác định được cả vị trí và thời điểm.
? Trường hợp nào có thể coi vật là chất điểm?
= Ô tô chạy từ TPHCM đến Cần Thơ
- Ô tô đang vào chỗ đỗ ;; Cánh cửa đang quay quanh bản lề ;; Trái Đất tự quay quanh trục
> Chiều dài ô tô rất nhỏ so với quãng đường.
? Một người đi bộ 30 m về phía bắc rồi đi 30 m về phía nam. Độ dịch chuyển là
= 0 m
- 60 m ;; 30 m, hướng bắc ;; 30 m, hướng nam
> Trở về chỗ cũ.
? Cũng trong chuyến đi 30 m về bắc rồi 30 m về nam, quãng đường đi được là
= 60 m ~~ 30+30
- 0 m ;; 30 m ;; 900 m
> Cộng độ dài từng đoạn.
? Xe đi 8 km về phía đông rồi 3 km về phía tây. Độ dịch chuyển là
= 5 km, hướng đông ~~ 8-3
- 11 km, hướng đông ;; 5 km, hướng tây ;; 11 km, hướng tây
> 8 − 3 = 5.
? Một vật đi 6 m về hướng đông rồi 8 m về hướng nam. Độ lớn độ dịch chuyển là
= 10 m ~~ hypot(6,8)
- 14 m ;; 2 m ;; 48 m
> √(6² + 8²).
? Chạy đúng một vòng quanh sân vận động 400 m thì
= quãng đường 400 m, độ dịch chuyển 0
- quãng đường 0, độ dịch chuyển 400 m ;; cả hai bằng 400 m ;; cả hai bằng 0
> Vị trí cuối trùng vị trí đầu.
? Độ dịch chuyển có đơn vị là
= mét (m)
- mét trên giây (m/s) ;; giây (s) ;; không có đơn vị
> Cùng đơn vị với độ dài.
? Trên trục Ox, vật đi từ x₁ = 2 m đến x₂ = −5 m. Độ dịch chuyển là
= −7 m ~~ -5-2
- 7 m ;; −3 m ;; 3 m
> d = x₂ − x₁ = −5 − 2.
? Kim giờ của đồng hồ chỉ 7 h, xe xuất phát lúc đó và đến nơi lúc 9 h 30 min. Khoảng thời gian chuyển động là
= 2,5 h ~~ 9.5-7
- 9,5 h ;; 16,5 h ;; 2,3 h
> Khác nhau giữa thời điểm và khoảng thời gian.
? Câu nào mô tả đủ vị trí của một ngôi nhà so với bưu điện?
= Cách bưu điện 500 m về hướng bắc
- Cách bưu điện 500 m ;; Ở hướng bắc ;; Ở gần bưu điện
> Cần cả khoảng cách và hướng.
? Trên bản đồ tỉ lệ 1 : 100 000, hai điểm cách nhau 5 cm. Khoảng cách thực là
= 5 km ~~ 5*100000/100/1000
- 500 m ;; 50 km ;; 5 m
> 5 · 100 000 = 500 000 cm.
?ds Xét độ dịch chuyển và quãng đường.
+ Quãng đường là đại lượng vô hướng. > Chỉ có độ lớn.
- Độ dịch chuyển luôn lớn hơn quãng đường. > Độ lớn nhỏ hơn hoặc bằng.
+ Hai đường đi khác nhau giữa hai điểm A, B có cùng độ dịch chuyển. > Cùng vị trí đầu và cuối.
+ Độ dịch chuyển có thể bằng 0 khi quãng đường khác 0. > Khi quay về chỗ cũ.
?ds Một thang máy đi từ tầng trệt lên tầng 9 rồi xuống tầng 4, mỗi tầng cao 3 m, chiều dương hướng lên.
+ Đoạn đi lên có độ dịch chuyển 27 m. > 9 · 3. ~~ 9*3==27
- Đoạn đi xuống có độ dịch chuyển 15 m. > −15 m, hướng xuống. ~~ -5*3==15
+ Quãng đường tổng cộng là 42 m. > 27 + 15. ~~ 27+15==42
+ Độ dịch chuyển cả quá trình là 12 m, hướng lên. > 4 · 3. ~~ 27-15==12
?ds Xét hệ quy chiếu.
+ Hành khách ngồi yên trên tàu đang chạy: so với tàu, độ dịch chuyển bằng 0. > Vị trí so với tàu không đổi.
+ So với sân ga, hành khách đó có độ dịch chuyển khác 0. > Chuyển động cùng tàu.
- Kết quả xác định vị trí không phụ thuộc vật làm gốc. > Phụ thuộc vật làm gốc.
- Chỉ được chọn mốc thời gian là 0 giờ. > Có thể chọn mốc tùy ý.
?so Một người đi 120 m về hướng bắc rồi 50 m về hướng đông. Tính độ lớn độ dịch chuyển. | 130 | m
> √(120² + 50²) = 130 m. ~~ hypot(120,50)==130
?so Vật đi từ tọa độ −4 m đến 9 m trên trục Ox. Tính độ dịch chuyển. | 13 | m
> d = 9 − (−4) = 13 m.
?tl So sánh độ dịch chuyển và quãng đường đi được.
> Độ dịch chuyển: vectơ, có hướng từ vị trí đầu đến vị trí cuối, trên một trục có thể âm, dương, bằng 0, không phụ thuộc hình dạng đường đi.<br>Quãng đường: vô hướng, độ dài đường đi, không âm. Bằng nhau về độ lớn khi vật đi thẳng, không đổi chiều.
?tl Hãy chọn hệ tọa độ và mô tả vị trí chỗ ngồi của em trong lớp học.
> Ví dụ: gốc O ở góc cửa ra vào, trục Ox dọc theo tường bảng, trục Oy dọc theo tường cửa, đơn vị mét. Chỗ ngồi của em có tọa độ (x = 3 m; y = 4 m).
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đi 1/4 đường tròn bán kính 10 m, độ lớn độ dịch chuyển là
= 14,1 m ~~ 10*sqrt(2)
- 15,7 m ;; 10 m ;; 20 m
> Dây cung chắn góc 90°: r√2; quãng đường là 15,7 m.
? Chạy nửa vòng tròn bán kính 20 m. Quãng đường và độ lớn độ dịch chuyển lần lượt là
= 62,8 m và 40 m ~~ pi*20
- 40 m và 62,8 m ;; 62,8 m và 0 m ;; 125,6 m và 40 m
> πr và 2r.
? Ca nô đi 300 m theo hướng bắc, 400 m theo hướng tây rồi dừng. Độ dịch chuyển lệch so với hướng bắc về phía tây góc khoảng
= 53° ~~ degrees(atan(400/300))
- 37° ;; 45° ;; 60°
> tan α = 400/300.
? Hai độ dịch chuyển 5 m và 12 m. Độ lớn độ dịch chuyển tổng hợp <b>không thể</b> là
= 18 m
- 7 m ;; 13 m ;; 17 m
> Nằm trong khoảng từ 7 m đến 17 m.
? Một người đi thẳng 60 m theo hướng bắc, rồi 80 m theo hướng đông, rồi 60 m theo hướng nam. Độ dịch chuyển là
= 80 m, hướng đông
- 200 m, hướng đông ;; 100 m, hướng đông bắc ;; 0 m
> Hai đoạn bắc và nam bù nhau.
? Tàu thủy đi theo hướng đông bắc (45°) 20 km. Tàu đã dịch chuyển về phía đông
= 14,1 km ~~ 20*cd(45)
- 10 km ;; 20 km ;; 28,3 km
> 20 · cos 45°.
? Một con kiến bò trên trục Ox: từ 0 đến 10 cm, về 4 cm, rồi đến 7 cm. Quãng đường đi được là
= 19 cm ~~ 10+6+3
- 7 cm ;; 21 cm ;; 13 cm
> 10 + 6 + 3.
? Với con kiến ở câu trên (0 → 10 → 4 → 7 cm), độ dịch chuyển là
= 7 cm
- 19 cm ;; 3 cm ;; −7 cm
> x cuối trừ x đầu.
? Đường bộ từ A đến B dài 90 km, đường chim bay dài 60 km. Máy bay trực thăng bay thẳng từ A đến B, ô tô đi đường bộ. So sánh đúng là
= độ dịch chuyển bằng nhau, quãng đường khác nhau
- độ dịch chuyển khác nhau, quãng đường bằng nhau ;; cả hai đều bằng nhau ;; cả hai đều khác nhau
> Cùng vị trí đầu, cuối.
? Kim phút dài 10 cm. Từ 7 h 00 đến 7 h 10, đầu kim phút có độ lớn độ dịch chuyển là
= 10 cm ~~ 2*10*sd(30)
- 10,5 cm ;; 20 cm ;; 5 cm
> Góc quét 60°, tam giác đều nên dây cung bằng bán kính.
?ds Bạn An đi xe đạp từ nhà: 2 km về hướng đông, 1,5 km về hướng bắc, tới trường hết 15 phút.
+ Quãng đường là 3,5 km. > 2 + 1,5.
+ Độ lớn độ dịch chuyển là 2,5 km. > √(4 + 2,25). ~~ hypot(2,1.5)==2.5
- Hướng dịch chuyển lệch 45° so với hướng đông. > tan α = 0,75; α ≈ 37°. ~~ gan(degrees(atan(.75)),45)
+ Buổi chiều An về nhà theo đường cũ, độ dịch chuyển cả ngày bằng 0. > Về chỗ xuất phát.
?ds Vận động viên bơi 3 lượt dọc bể dài 25 m (đi, về, đi).
+ Quãng đường là 75 m. > 3 · 25.
+ Độ lớn độ dịch chuyển là 25 m. > Kết thúc ở đầu bể bên kia.
- Sau 2 lượt, độ dịch chuyển là 50 m. > Bằng 0.
- Nếu bơi 4 lượt thì độ dịch chuyển là 100 m. > Bằng 0, về chỗ xuất phát.
?so Một người đi bộ 0,9 km hướng nam rồi 1,2 km hướng tây. Tính độ lớn độ dịch chuyển theo km. | 1.5 | km
> √(0,81 + 1,44) = 1,5 km. ~~ gan(hypot(.9,1.2),1.5)
?so Xe đi từ cột mốc km 12 đến km 47 rồi quay lại km 30. Tính quãng đường. | 35+17 | km
> 35 + 17 = 52 km.
?so Với chuyến xe km 12 → km 47 → km 30, độ dịch chuyển (chiều dương theo chiều tăng số km) bằng bao nhiêu? | 30-12 | km
> 30 − 12 = 18 km.
?so Hai độ dịch chuyển vuông góc có độ lớn 7 m và 24 m. Tính độ lớn độ dịch chuyển tổng hợp. | 25 | m
> √(49 + 576) = 25 m. ~~ hypot(7,24)==25
?tl Một người chèo thuyền qua sông rộng 300 m theo hướng vuông góc bờ, nhưng nước đẩy trôi xuôi dòng 400 m. Vẽ giản đồ và tính độ dịch chuyển của thuyền.
> Hai độ dịch chuyển thành phần vuông góc: 300 m sang sông và 400 m dọc dòng. d = √(300² + 400²) = 500 m, lệch so với phương vuông góc bờ góc α với tan α = 4/3, α ≈ 53° về phía xuôi dòng. ~~ hypot(300,400)==500
?tl Xe xuất phát từ bến đi 10 km theo hướng đông rồi 10 km theo hướng đông bắc (45°). Tính độ lớn độ dịch chuyển.
> Theo phương đông: 10 + 10 cos 45° ≈ 17,07 km; theo phương bắc: 10 sin 45° ≈ 7,07 km.<br>d = √(17,07² + 7,07²) ≈ 18,5 km. ~~ gan(hypot(17.07,7.07),18.48)
# nc | Bài tập vận dụng | Nâng cao | 35
? Hai độ dịch chuyển cùng độ lớn 10 m hợp với nhau góc 120°. Độ lớn tổng hợp là
= 10 m ~~ 2*10*cd(60)
- 20 m ;; 17,3 m ;; 0 m
> d = 2 · 10 · cos 60°.
? Con ruồi bay từ một góc phòng hình hộp 4 m × 3 m × 2,4 m đến góc đối diện. Độ lớn độ dịch chuyển khoảng
= 5,5 m ~~ sqrt(16+9+5.76)
- 5 m ;; 9,4 m ;; 7,4 m
> √(4² + 3² + 2,4²).
? Một vật đi quãng đường 14 m gồm hai đoạn vuông góc, độ lớn độ dịch chuyển là 10 m. Độ dài hai đoạn là
= 6 m và 8 m
- 7 m và 7 m ;; 4 m và 10 m ;; 5 m và 9 m
> a + b = 14, a² + b² = 100. ~~ 36+64==100
? Kiến bò trên mặt hình lập phương cạnh 1 m từ một đỉnh đến đỉnh đối diện (qua tâm) theo đường ngắn nhất dài
= 2,24 m ~~ sqrt(5)
- 1,73 m ;; 3 m ;; 2,41 m
> Trải hai mặt thành hình chữ nhật 1 × 2; 1,73 m là độ lớn độ dịch chuyển.
?ds Chuyển động của xe trên trục Ox: lúc 0 s ở x = 5 m, lúc 4 s ở x = 25 m, lúc 6 s ở x = 15 m, lúc 9 s ở x = −3 m. Giữa các thời điểm đó xe không đổi chiều.
+ Độ dịch chuyển trong 9 s là −8 m. > −3 − 5. ~~ -3-5==-8
+ Quãng đường trong 9 s là 48 m. > 20 + 10 + 18. ~~ 20+10+18==48
- Xe đổi chiều 2 lần. > Chỉ một lần, tại t = 4 s.
+ Từ 4 s đến 9 s xe đi theo chiều âm. > x giảm từ 25 xuống −3.
?so Một người đi 100 m theo hướng bắc 30° lệch về đông. Người đó dịch chuyển về phía đông bao nhiêu mét? | 50 | m
> 100 · sin 30° = 50 m. ~~ gan(100*sd(30),50)
?so Đường tròn đua xe dài 3 km. Xe chạy 5,5 vòng. Độ lớn độ dịch chuyển bằng bao nhiêu km? Làm tròn đến hàng phần trăm. | round(3/pi,2) | km
> Kết thúc ở điểm đối diện: d = 2r = 3/π ≈ 0,95 km.
?tl Robot hút bụi đi theo các lệnh: 3 m đông, 2 m bắc, 5 m tây, 2 m nam. Tính quãng đường, độ dịch chuyển và nêu lệnh để nó về chỗ cũ theo đường ngắn nhất.
> Quãng đường: 12 m. Theo đông: 3 − 5 = −2 m; theo bắc: 2 − 2 = 0. Độ dịch chuyển 2 m, hướng tây. Lệnh về: đi 2 m theo hướng đông. ~~ 3+2+5+2==12
?tl Giải thích vì sao độ lớn độ dịch chuyển không bao giờ lớn hơn quãng đường.
> Độ lớn độ dịch chuyển là độ dài đoạn thẳng nối vị trí đầu và vị trí cuối. Trong mọi đường nối hai điểm, đoạn thẳng là đường ngắn nhất, nên độ dài đường đi thực tế luôn lớn hơn hoặc bằng nó. Dấu bằng xảy ra khi vật đi thẳng, không đổi chiều.
""")
