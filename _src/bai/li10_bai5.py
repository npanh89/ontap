from ly10 import bai
B = bai(5, "Tốc độ và vận tốc", "🚴", """
⏱️ | Tốc độ trung bình | Quãng đường chia thời gian
➡️ | Vận tốc trung bình | Độ dịch chuyển chia thời gian, là vectơ
📟 | Tốc độ, vận tốc tức thời | Giá trị tại một thời điểm
🚤 | Tổng hợp vận tốc | v₁₃ = v₁₂ + v₂₃
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Tốc độ trung bình
: a) Tốc độ trung bình đặc trưng cho [[sự nhanh, chậm của chuyển động|hướng chuyển động|khối lượng của vật]]: $v = \dfrac{s}{\Delta t}$, s là [[quãng đường|độ dịch chuyển]].
: b) 1 m/s = [[3,6 km/h|36 km/h|0,28 km/h]]; 54 km/h = [[15 m/s|194 m/s|5,4 m/s]]. ~~ gan(54/3.6,15)
: c) Số chỉ trên tốc kế của xe máy là [[tốc độ tức thời|tốc độ trung bình|vận tốc trung bình]].
@ Hoạt động 2. Vận tốc trung bình
: a) $\vec v = \dfrac{\vec d}{\Delta t}$ trong đó $\vec d$ là [[độ dịch chuyển|quãng đường|tọa độ]].
: b) Vận tốc là đại lượng [[vectơ|vô hướng]], có hướng của [[độ dịch chuyển|quãng đường|lực]].
: c) Vận tốc tức thời là vận tốc tại [[một thời điểm xác định|cả chuyến đi|một vị trí bất kì được chọn sau]], tính bằng vận tốc trung bình trong khoảng thời gian [[rất nhỏ|rất lớn]].
@ Hoạt động 3. Khi nào tốc độ bằng độ lớn vận tốc?
An đi thẳng từ nhà về phía đông 600 m hết 8 phút, rồi quay lại 200 m hết 2 phút.
: a) Tốc độ trung bình: [[1,33 m/s|0,67 m/s|80 m/s]]. ~~ gan(800/600,1.333)
: b) Vận tốc trung bình: [[0,67 m/s, hướng đông|1,33 m/s, hướng đông|0,67 m/s, hướng tây]]. ~~ gan(400/600,.667)
: c) Hai giá trị bằng nhau khi vật chuyển động [[thẳng, không đổi chiều|tròn|thẳng, có đổi chiều]].
@ Hoạt động 4. Tổng hợp vận tốc
Kí hiệu: 1 là vật chuyển động, 2 là hệ quy chiếu chuyển động, 3 là hệ quy chiếu đứng yên.
% Vận tốc tuyệt đối v₁₃ | Vận tốc tương đối v₁₂ | Vận tốc kéo theo v₂₃
* Vận tốc của thuyền so với bờ :: Vận tốc tuyệt đối v₁₃
* Vận tốc của thuyền so với nước :: Vận tốc tương đối v₁₂
* Vận tốc của nước so với bờ :: Vận tốc kéo theo v₂₃
! $\vec v_{13} = \vec v_{12} + \vec v_{23}$.
@@ II. Luyện tập
@ Bài 1. Xuôi dòng, ngược dòng, sang ngang
Ca nô có tốc độ so với nước 8 m/s, nước chảy 6 m/s.
: a) Xuôi dòng, tốc độ so với bờ là [[14 m/s|2 m/s|10 m/s]].
: b) Ngược dòng, tốc độ so với bờ là [[2 m/s|14 m/s|10 m/s]].
: c) Hướng mũi vuông góc với bờ, tốc độ so với bờ là [[10 m/s|14 m/s|2 m/s]]. ~~ hypot(8,6)==10
@w Bài 2. Trình bày lời giải
Một ô tô đi nửa quãng đường đầu với tốc độ 40 km/h, nửa quãng đường sau với tốc độ 60 km/h. Tính tốc độ trung bình trên cả quãng đường.
> Gọi nửa quãng đường là s. Thời gian: t₁ = s/40, t₂ = s/60.<br>v = 2s/(s/40 + s/60) = 2 · 40 · 60/(40 + 60) = 48 km/h.<br>Lưu ý: không phải trung bình cộng 50 km/h. ~~ gan(2/(1/40+1/60),48)
@@ III. Vận dụng
@w Bài 3. Người bơi qua sông
Muốn bơi sang đúng điểm đối diện bên kia sông khi nước chảy, người bơi phải hướng cơ thể thế nào? Vì sao?
> Phải hướng chếch về phía ngược dòng, sao cho thành phần vận tốc so với nước dọc theo dòng cân bằng với vận tốc của nước. Khi đó vận tốc tổng hợp so với bờ vuông góc với bờ. Nếu hướng thẳng sang bờ đối diện thì sẽ bị trôi xuôi dòng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Công thức tính tốc độ trung bình là
= $v = \dfrac{s}{\Delta t}$
- $v = s\Delta t$ ;; $v = \dfrac{\Delta t}{s}$ ;; $v = \dfrac{d}{s}$
> s là quãng đường đi được.
? Vận tốc trung bình được tính bằng
= độ dịch chuyển chia cho thời gian
- quãng đường chia cho thời gian ;; quãng đường nhân thời gian ;; thời gian chia độ dịch chuyển
> Là đại lượng vectơ.
? 72 km/h bằng
= 20 m/s ~~ 72/3.6
- 72 m/s ;; 259 m/s ;; 7,2 m/s
> 72 : 3,6.
? 5 m/s bằng
= 18 km/h ~~ 5*3.6
- 1,4 km/h ;; 5 km/h ;; 50 km/h
> 5 · 3,6.
? Số chỉ của tốc kế trên ô tô cho biết
= tốc độ tức thời
- vận tốc trung bình ;; tốc độ trung bình cả chuyến đi ;; độ dịch chuyển
> Giá trị tại thời điểm đang xét, không cho biết hướng.
? Điểm khác nhau giữa vận tốc và tốc độ là
= vận tốc có hướng, tốc độ không có hướng
- vận tốc không có đơn vị ;; tốc độ có thể âm ;; vận tốc luôn lớn hơn tốc độ
> Vận tốc là vectơ.
? Một người chạy 400 m hết 80 s. Tốc độ trung bình là
= 5 m/s ~~ 400/80
- 0,2 m/s ;; 32 m/s ;; 320 m/s
> 400 : 80.
? Chạy đúng một vòng sân 400 m hết 80 s thì vận tốc trung bình có độ lớn
= 0 m/s
- 5 m/s ;; 10 m/s ;; 2,5 m/s
> Độ dịch chuyển bằng 0.
? Xe chạy thẳng với tốc độ 15 m/s trong 20 s thì đi được
= 300 m ~~ 15*20
- 0,75 m ;; 35 m ;; 1,33 m
> s = vt.
? Công thức cộng vận tốc là
= $\vec v_{13} = \vec v_{12} + \vec v_{23}$
- $v_{13} = v_{12} - v_{23}$ trong mọi trường hợp ;; $\vec v_{12} = \vec v_{13} + \vec v_{23}$ ;; $v_{13} = v_{12} \cdot v_{23}$
> Cộng vectơ.
? Thuyền đi xuôi dòng, tốc độ so với nước 5 m/s, nước chảy 2 m/s. Tốc độ so với bờ là
= 7 m/s ~~ 5+2
- 3 m/s ;; 10 m/s ;; 5,4 m/s
> Cùng hướng thì cộng.
? Thuyền đó (5 m/s so với nước, nước chảy 2 m/s) đi ngược dòng có tốc độ so với bờ là
= 3 m/s ~~ 5-2
- 7 m/s ;; 2,5 m/s ;; 5,4 m/s
> Ngược hướng thì trừ.
? Hai ô tô chạy cùng chiều trên đường thẳng với tốc độ 60 km/h và 50 km/h. Tốc độ của xe nhanh đối với xe chậm là
= 10 km/h ~~ 60-50
- 110 km/h ;; 55 km/h ;; 3 000 km/h
> Cùng chiều thì trừ.
? Hai ô tô đó (60 km/h, 50 km/h) chạy ngược chiều. Tốc độ của xe này đối với xe kia là
= 110 km/h ~~ 60+50
- 10 km/h ;; 55 km/h ;; 78 km/h
> Ngược chiều thì cộng.
? Người ngồi trên tàu thấy cây bên đường chạy lùi vì
= người đó chọn tàu làm hệ quy chiếu
- cây thật sự chuyển động so với đất ;; tàu đứng yên so với đất ;; mắt bị nhòe
> Chuyển động có tính tương đối.
?ds Xét tốc độ và vận tốc.
+ Tốc độ trung bình không âm. > Quãng đường và thời gian đều không âm.
- Độ lớn vận tốc trung bình luôn bằng tốc độ trung bình. > Chỉ khi đi thẳng, không đổi chiều.
+ Vận tốc tức thời của xe đang vào cua có hướng thay đổi. > Theo phương tiếp tuyến.
- Hai xe cùng chạy 40 km/h thì có vận tốc bằng nhau. > Còn cần cùng hướng.
?ds Một người đi thang cuốn lên với tốc độ 0,5 m/s so với thang, thang chạy 0,7 m/s.
+ Tốc độ của người so với mặt đất là 1,2 m/s. > 0,5 + 0,7. ~~ gan(.5+.7,1.2)
- Nếu người đứng yên trên thang thì tốc độ so với đất bằng 0. > Bằng 0,7 m/s.
+ Thang dài 12 m, người đó lên hết trong 10 s. > 12 : 1,2. ~~ gan(12/1.2,10)
- Nếu người đi ngược xuống với tốc độ 0,7 m/s so với thang thì sẽ xuống tới nơi. > Người đứng yên so với đất.
?ds Xe máy đi 30 km trong 45 phút, trong đó có 9 phút dừng đổ xăng.
+ Tốc độ trung bình cả chuyến là 40 km/h. > 30 : 0,75. ~~ 30/.75==40
+ Nếu không tính thời gian dừng, tốc độ trung bình là 50 km/h. > 30 : 0,6. ~~ gan(30/.6,50)
- Tốc độ tức thời của xe luôn là 40 km/h. > Thay đổi, có lúc bằng 0.
+ 40 km/h ≈ 11,1 m/s. > 40 : 3,6. ~~ gan(40/3.6,11.1)
?so Đổi 90 km/h ra m/s. | 90/3.6 | m/s
> 90 : 3,6 = 25 m/s.
?so Một người đi 1,8 km trong 20 phút. Tính tốc độ trung bình theo m/s. | 1800/1200 | m/s
> 1 800 : 1 200 = 1,5 m/s.
?tl Phân biệt tốc độ trung bình và vận tốc trung bình. Cho ví dụ hai đại lượng này khác nhau.
> Tốc độ trung bình: quãng đường chia thời gian, vô hướng. Vận tốc trung bình: độ dịch chuyển chia thời gian, vectơ.<br>Ví dụ bơi đi và về bể 50 m hết 100 s: tốc độ 1 m/s, vận tốc trung bình 0.
?tl Viết công thức tổng hợp vận tốc, giải thích kí hiệu, nêu hai trường hợp cùng chiều và ngược chiều.
> $\vec v_{13} = \vec v_{12} + \vec v_{23}$: vận tốc tuyệt đối bằng tổng vận tốc tương đối và vận tốc kéo theo.<br>Cùng chiều: v₁₃ = v₁₂ + v₂₃. Ngược chiều: v₁₃ = |v₁₂ − v₂₃|.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Ô tô đi nửa thời gian đầu với tốc độ 60 km/h, nửa thời gian sau 40 km/h. Tốc độ trung bình là
= 50 km/h ~~ 50
- 48 km/h ;; 52 km/h ;; 100 km/h
> Chia theo thời gian thì lấy trung bình cộng.
? Ô tô đi nửa quãng đường đầu 30 km/h, nửa sau 60 km/h. Tốc độ trung bình là
= 40 km/h ~~ 2/(1/30+1/60)
- 45 km/h ;; 42 km/h ;; 50 km/h
> 2 · 30 · 60 : 90.
? Một người bơi dọc bể 50 m hết 40 s, bơi về hết 42 s. Tốc độ trung bình cả đi và về khoảng
= 1,22 m/s ~~ 100/82
- 0 m/s ;; 1,25 m/s ;; 0,61 m/s
> 100 : 82.
? Ca nô xuôi dòng từ A đến B hết 2 h, ngược dòng từ B về A hết 3 h. Tốc độ so với nước 30 km/h. Khoảng cách AB là
= 72 km ~~ 30*2*(1+1/5)
- 60 km ;; 75 km ;; 90 km
> (30 + u)·2 = (30 − u)·3 nên u = 6; AB = 72.
? Trong câu trên (xuôi 2 h, ngược 3 h, tốc độ so với nước 30 km/h), một khúc gỗ trôi từ A đến B hết
= 12 h ~~ 72/6
- 5 h ;; 6 h ;; 2,5 h
> u = 6 km/h; 72 : 6.
? Máy bay bay về hướng bắc với tốc độ 200 m/s so với không khí, gió thổi từ tây sang đông 20 m/s. Tốc độ máy bay so với đất khoảng
= 201 m/s ~~ hypot(200,20)
- 220 m/s ;; 180 m/s ;; 210 m/s
> √(200² + 20²).
? Thuyền hướng vuông góc bờ với tốc độ 4 m/s so với nước, nước chảy 3 m/s, sông rộng 120 m. Thuyền bị trôi xuôi dòng
= 90 m ~~ 3*120/4
- 120 m ;; 150 m ;; 40 m
> Thời gian sang sông 120 : 4 = 30 s; trôi 3 · 30.
? Người lái xe trong mưa thấy giọt mưa rơi xiên về phía mình vì
= vận tốc của mưa so với xe có thành phần ngược hướng xe chạy
- gió luôn thổi ngược chiều xe ;; trọng lực kéo mưa về phía xe ;; mưa thật sự rơi xiên so với đất
> Cộng vận tốc khi đổi hệ quy chiếu.
? Đoàn tàu dài 150 m chạy 54 km/h qua cầu dài 300 m. Thời gian từ lúc đầu tàu lên cầu đến lúc đuôi tàu rời cầu là
= 30 s ~~ 450/15
- 20 s ;; 10 s ;; 8,3 s
> (300 + 150) : 15.
? Vận động viên chạy 100 m trong 10 s rồi đi bộ quay lại 40 m hết 30 s. Độ lớn vận tốc trung bình là
= 1,5 m/s ~~ 60/40
- 3,5 m/s ;; 2,5 m/s ;; 10 m/s
> d = 60 m, t = 40 s.
?ds Một người đi từ A đến B theo đường vòng dài 6 km hết 1,5 h; khoảng cách thẳng AB là 4,5 km về hướng đông.
+ Tốc độ trung bình là 4 km/h. > 6 : 1,5. ~~ 6/1.5==4
+ Vận tốc trung bình có độ lớn 3 km/h. > 4,5 : 1,5. ~~ 4.5/1.5==3
+ Vận tốc trung bình hướng về phía đông. > Cùng hướng độ dịch chuyển.
- Nếu đi đường khác dài 9 km trong 1,5 h thì vận tốc trung bình là 6 km/h. > Vẫn 3 km/h; tốc độ trung bình mới là 6 km/h.
?ds Thuyền máy có tốc độ so với nước 10 m/s, sông rộng 200 m, nước chảy 6 m/s, muốn sang đúng điểm đối diện.
- Phải hướng mũi thuyền vuông góc với bờ. > Phải chếch ngược dòng.
+ Tốc độ so với bờ là 8 m/s. > √(10² − 6²). ~~ sqrt(64)==8
+ Thời gian sang sông là 25 s. > 200 : 8. ~~ 200/8==25
- Nếu hướng mũi vuông góc bờ thì thời gian sang sông dài hơn 25 s. > 200 : 10 = 20 s, ngắn hơn. ~~ 200/10>25
?so Xe đi 20 km đầu với tốc độ 40 km/h, 30 km sau với tốc độ 60 km/h. Tính tốc độ trung bình. | 50/(20/40+30/60) | km/h
> t = 0,5 + 0,5 = 1 h; v = 50 km/h.
?so Ca nô ngược dòng với tốc độ 14 km/h so với bờ, nước chảy 3 km/h. Tính tốc độ ca nô so với nước. | 14+3 | km/h
> 14 + 3 = 17 km/h.
?so Thuyền đi vuông góc với dòng với tốc độ 2,4 m/s so với nước, nước chảy 1,0 m/s. Tính tốc độ so với bờ. | sqrt(2.4**2+1) | m/s
> √(5,76 + 1) = 2,6 m/s.
?so Hai tàu chạy ngược chiều 20 m/s và 15 m/s, tàu thứ hai dài 140 m. Hành khách ở tàu thứ nhất thấy tàu thứ hai lướt qua mình trong bao nhiêu giây? | 140/35 | s
> 140 : (20 + 15) = 4 s.
?tl Một người đi xe máy từ A đến B dài 60 km: 1/3 quãng đường đầu tốc độ 30 km/h, phần còn lại 40 km/h. Tính tốc độ trung bình.
> t₁ = 20 : 30 = 2/3 h; t₂ = 40 : 40 = 1 h; v = 60 : (5/3) = 36 km/h. ~~ gan(60/(20/30+1),36)
?tl Máy bay bay từ A đến B cách 900 km về phía đông, tốc độ so với không khí 240 m/s, gió thổi về phía tây 15 m/s. Tính thời gian bay đi và bay về (gió không đổi), ra phút.
> Đi ngược gió: 225 m/s, t = 900 000 : 225 = 4 000 s ≈ 66,7 phút.<br>Về xuôi gió: 255 m/s, t ≈ 3 529 s ≈ 58,8 phút. ~~ gan(900000/225/60,66.7) and gan(900000/255/60,58.8)
# nc | Bài tập vận dụng | Nâng cao | 35
? Đi lên dốc tốc độ 4 km/h, xuống dốc cùng đường 12 km/h. Tốc độ trung bình cả đi và về là
= 6 km/h ~~ 2*4*12/16
- 8 km/h ;; 7 km/h ;; 0 km/h
> 2 · 4 · 12 : 16.
? Đi nửa quãng đường đầu với tốc độ 20 km/h. Muốn tốc độ trung bình cả quãng đường là 40 km/h thì nửa sau phải đi với tốc độ
= không thể đạt được
- 60 km/h ;; 80 km/h ;; 120 km/h
> Thời gian nửa đầu đã bằng thời gian cho phép của cả đoạn.
? Đi thang cuốn đang chạy lên: đứng yên mất 60 s, tự đi bộ khi thang dừng mất 90 s. Vừa đi vừa để thang chạy mất
= 36 s ~~ 1/(1/60+1/90)
- 30 s ;; 75 s ;; 150 s
> 1/t = 1/60 + 1/90.
? Mưa rơi thẳng đứng 8 m/s so với đất. Người đi xe 6 m/s thấy mưa rơi với tốc độ
= 10 m/s ~~ hypot(8,6)
- 14 m/s ;; 2 m/s ;; 8 m/s
> Hai thành phần vuông góc.
?ds Ca nô xuôi dòng từ A đến B 24 km hết 1 h, quay về ngay hết 1,5 h.
+ Tốc độ so với bờ khi xuôi là 24 km/h, khi ngược là 16 km/h. > 24 : 1 và 24 : 1,5. ~~ 24/1.5==16
+ Tốc độ nước là 4 km/h. > (24 − 16) : 2. ~~ (24-16)/2==4
- Tốc độ ca nô so với nước là 24 km/h. > 20 km/h. ~~ (24+16)/2==24
- Tốc độ trung bình cả đi và về là 20 km/h. > 48 : 2,5 = 19,2 km/h. ~~ gan(48/2.5,20)
?so Lúc 7 h, xe A rời M chạy 40 km/h đến N; cùng lúc xe B rời N chạy 60 km/h về M. MN = 150 km. Sau bao nhiêu giờ hai xe gặp nhau? | 150/100 | h
> 150 : (40 + 60) = 1,5 h.
?so Một chiếc phao rơi khỏi thuyền đang chạy ngược dòng. Sau 30 phút người lái mới biết, quay lại đuổi và gặp phao cách chỗ rơi 4 km. Động cơ không đổi chế độ. Tính tốc độ dòng nước theo km/h. | 4/1 | km/h
> Trong hệ quy chiếu gắn với nước, thuyền đi xa 0,5 h thì quay lại mất 0,5 h; phao trôi 4 km trong 1 h nên u = 4 km/h.
?tl Trên đường cao tốc, hai xe cùng chạy 100 km/h cách nhau 100 m. Vì sao nói hai xe "đứng yên" đối với nhau nhưng vẫn phải giữ khoảng cách an toàn?
> Vận tốc tương đối bằng 0 nên khoảng cách không đổi. Nhưng khi xe trước phanh gấp, xe sau còn đi tiếp trong thời gian phản ứng khoảng 1–2 s: 100 km/h ≈ 27,8 m/s, tức 28–56 m, cộng thêm quãng đường phanh. Giữ khoảng cách để đủ thời gian xử lí.
?tl Từ bờ sông rộng 100 m, người bơi có tốc độ 1,5 m/s so với nước, nước chảy 0,9 m/s. a) Tính thời gian ngắn nhất để sang sông và độ trôi. b) Tính góc bơi và thời gian để sang đúng điểm đối diện.
> a) Bơi vuông góc dòng: t = 100 : 1,5 ≈ 66,7 s; trôi 0,9 · 66,7 = 60 m.<br>b) Chếch ngược dòng góc α so với phương vuông góc bờ: sin α = 0,9 : 1,5 = 0,6; α ≈ 37°; v = 1,2 m/s; t ≈ 83,3 s. ~~ gan(.9*100/1.5,60) and gan(100/1.2,83.3) and gan(degrees(asin(.6)),36.9)
""")
