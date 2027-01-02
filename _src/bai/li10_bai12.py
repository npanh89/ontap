from ly10 import bai
B = bai(12, "Chuyển động ném", "🏀", """
➡️ | Chuyển động ném ngang | Ngang: thẳng đều; đứng: rơi tự do
📐 | Tầm xa ném ngang | t = √(2h/g); L = v₀·√(2h/g)
🏹 | Chuyển động ném xiên | Tầm cao H, tầm xa L
🎯 | Vận dụng | Thả hàng cứu trợ, ném bóng, nhảy xa
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Ném ngang
Từ cùng độ cao, cùng lúc: thả viên bi A rơi tự do, bắn viên bi B theo phương nằm ngang. Chụp ảnh hai viên bi sau những khoảng thời gian bằng nhau.{{nem(thanh=True)}}
: a) Ở mỗi thời điểm, hai viên bi luôn ở [[cùng độ cao|hai độ cao khác nhau]], chạm đất [[cùng lúc|khác lúc]] (bỏ qua sức cản không khí).
: b) Vậy theo phương thẳng đứng, bi B chuyển động [[rơi tự do|thẳng đều|chậm dần đều]].
: c) Sau các khoảng thời gian bằng nhau, bi B đi được những đoạn theo phương ngang [[bằng nhau|tăng dần|giảm dần]], nên theo phương ngang bi B chuyển động [[thẳng đều|nhanh dần đều|chậm dần đều]].
! chuyển động ném có thể phân tích thành hai chuyển động thành phần vuông góc, độc lập với nhau.
@ Hoạt động 2. Công thức ném ngang
Vật được ném ngang với vận tốc v₀ từ độ cao h.
: a) Thời gian rơi: t = [[√(2h/g)|√(h/g)|2h/g]], chỉ phụ thuộc [[độ cao h|vận tốc ném v₀|khối lượng vật]].
: b) Tầm xa: L = [[v₀·√(2h/g)|v₀·2h/g|h·v₀/g]].
: c) Ở cùng độ cao, ném càng mạnh (v₀ càng lớn) thì tầm xa càng [[lớn|nhỏ]], thời gian rơi [[không đổi|tăng|giảm]].
@ Hoạt động 3. Ném xiên
Vật được ném từ mặt đất với vận tốc v₀ hợp với phương ngang góc α.{{nem(("H","L"),kieu="xien")}}
: a) Vận tốc ban đầu có thành phần ngang [[v₀·cosα|v₀·sinα|v₀·tanα]] và thành phần thẳng đứng [[v₀·sinα|v₀·cosα|v₀·tanα]].
: b) Theo phương ngang vật chuyển động [[đều|chậm dần đều]]; theo phương thẳng đứng khi đi lên vật chuyển động [[chậm dần đều|đều|nhanh dần đều]] với gia tốc có độ lớn g.
: c) Ở điểm cao nhất, thành phần thẳng đứng của vận tốc bằng [[0|v₀|g]], thành phần ngang [[khác 0|bằng 0]].
: d) Tầm cao: $H = \dfrac{v_0^2 \sin^2\alpha}{2g}$; tầm xa: $L = \dfrac{v_0^2 \sin 2\alpha}{g}$. Với cùng v₀, tầm xa lớn nhất khi α = [[45°|30°|90°]].
@@ II. Luyện tập
@ Bài 1. Thả hàng cứu trợ
Máy bay bay ngang ở độ cao 500 m với tốc độ 60 m/s thả một thùng hàng. Lấy g = 10 m/s², bỏ qua sức cản không khí.
: a) Thời gian rơi của thùng hàng là [[10 s|50 s|7,07 s]]. ~~ sqrt(1000/10)==10
: b) Tầm xa của thùng hàng là [[600 m|500 m|3 000 m]]. ~~ 60*10==600
: c) Vận tốc khi chạm đất có độ lớn khoảng [[117 m/s|160 m/s|100 m/s]]. ~~ gan(hypot(60,100),117)
@w Bài 2. Trình bày lời giải
Viên bi được bắn từ mặt sàn với v₀ = 6 m/s, góc 30° so với phương ngang, g = 9,8 m/s². Tính thời gian lên tới điểm cao nhất, tầm cao và tầm xa.
> v<sub>0y</sub> = 6 · sin 30° = 3 m/s; v<sub>0x</sub> = 6 · cos 30° ≈ 5,20 m/s.<br>Lên cao nhất: t = 3 : 9,8 ≈ 0,31 s; H = 9 : 19,6 ≈ 0,46 m.<br>Chạm sàn sau 0,61 s; L = 5,20 · 0,61 ≈ 3,18 m. ~~ gan(3/9.8,.306) and gan(9/19.6,.459) and gan(36*sd(60)/9.8,3.18)
@@ III. Vận dụng
@w Bài 3. Nhảy xa
Những yếu tố nào ảnh hưởng tới thành tích nhảy xa? Vận động viên cần làm gì?
> Coi gần đúng cơ thể là vật bị ném xiên: tầm xa phụ thuộc tốc độ lúc giậm nhảy v₀, góc giậm nhảy α và độ cao trọng tâm lúc rời đất, lúc chạm cát; ngoài ra còn sức cản không khí. Vì vậy vận động viên chạy đà nhanh để tăng v₀, giậm nhảy mạnh để tạo góc hợp lí (thực tế nhỏ hơn 45° vì khó giữ tốc độ khi bật quá cao), co và duỗi chân về trước khi tiếp đất.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Chuyển động ném ngang là chuyển động có
= vận tốc ban đầu theo phương nằm ngang và chỉ chịu tác dụng của trọng lực
- vận tốc ban đầu bằng 0 ;; vận tốc không đổi ;; vận tốc ban đầu theo phương thẳng đứng
> Bỏ qua sức cản không khí.
? Trong chuyển động ném ngang, theo phương nằm ngang vật chuyển động
= thẳng đều
- nhanh dần đều ;; chậm dần đều ;; rơi tự do
> Không có lực theo phương ngang.
? Trong chuyển động ném ngang, theo phương thẳng đứng vật chuyển động
= rơi tự do
- thẳng đều ;; chậm dần đều ;; đứng yên
> Vận tốc ban đầu theo phương đứng bằng 0, gia tốc g.
? Thời gian rơi của vật ném ngang từ độ cao h là
= $t = \sqrt{\dfrac{2h}{g}}$
- $t = \sqrt{\dfrac{h}{g}}$ ;; $t = \dfrac{2h}{g}$ ;; $t = \sqrt{2gh}$
> Giống vật rơi tự do từ độ cao h.
? Tầm xa của vật ném ngang là
= $L = v_0\sqrt{\dfrac{2h}{g}}$
- $L = v_0\sqrt{\dfrac{h}{g}}$ ;; $L = \dfrac{v_0^2}{2g}$ ;; $L = v_0\sqrt{2gh}$
> L = v₀t.
? Quỹ đạo của vật bị ném ngang có dạng
= một phần đường parabol
- đường thẳng ;; đường tròn ;; đường gấp khúc
> Đều theo phương ngang, nhanh dần đều theo phương đứng.
? Cùng độ cao, cùng lúc, bi A được thả rơi, bi B được ném ngang. Bỏ qua sức cản không khí thì
= hai bi chạm đất cùng lúc
- bi A chạm đất trước ;; bi B chạm đất trước ;; tùy khối lượng mỗi bi
> Thời gian rơi chỉ phụ thuộc độ cao.
? Để tăng tầm xa của vật ném ngang mà giữ nguyên độ cao, cần
= tăng vận tốc ném
- tăng khối lượng vật ;; giảm vận tốc ném ;; giảm khối lượng vật
> L tỉ lệ thuận với v₀.
? Ném ngang từ độ cao 1,25 m, g = 10 m/s². Thời gian rơi là
= 0,5 s ~~ sqrt(.25)
- 0,25 s ;; 0,125 s ;; 1 s
> √(2,5 : 10).
? Vật ném ngang với v₀ = 8 m/s, rơi trong 1,5 s. Tầm xa là
= 12 m ~~ 8*1.5
- 11,25 m ;; 5,3 m ;; 18 m
> L = v₀t.
? Ném xiên góc α với vận tốc v₀, thành phần vận tốc theo phương ngang là
= $v_0\cos\alpha$
- $v_0\sin\alpha$ ;; $v_0\tan\alpha$ ;; $v_0 - gt$
> Không đổi trong suốt quá trình.
? Ở điểm cao nhất của chuyển động ném xiên, gia tốc của vật
= bằng g, hướng thẳng đứng xuống
- bằng 0 ;; hướng theo phương ngang ;; hướng thẳng đứng lên
> Vật vẫn chỉ chịu trọng lực.
? Trong chuyển động ném xiên (bỏ qua sức cản không khí), vận tốc của vật nhỏ nhất
= ở điểm cao nhất
- lúc vừa ném ;; lúc chạm đất ;; ở giữa đường đi lên
> Khi đó thành phần thẳng đứng bằng 0.
? Với cùng vận tốc ban đầu từ mặt đất, tầm xa lớn nhất khi góc ném là
= 45°
- 30° ;; 60° ;; 90°
> sin 2α = 1.
? Chuyển động nào <b>không</b> phải là chuyển động ném?
= Viên bi lăn trên máng nghiêng
- Quả bóng rổ rời tay bay vào rổ ;; Quả cầu lông vừa rời vợt ;; Viên đạn rời nòng súng
> Viên bi còn chịu lực của máng.
?ds Xét chuyển động ném ngang, bỏ qua sức cản không khí.
+ Hai chuyển động thành phần độc lập với nhau. > Theo phương ngang và phương thẳng đứng.
- Ném càng mạnh thì vật rơi càng lâu. > Thời gian rơi chỉ phụ thuộc độ cao.
+ Vận tốc của vật tăng dần trong khi rơi. > Thành phần thẳng đứng tăng.
- Vật nặng có tầm xa nhỏ hơn vật nhẹ. > Tầm xa không phụ thuộc khối lượng.
?ds Quả bóng được ném ngang 10 m/s từ độ cao 5 m, g = 10 m/s².
+ Thời gian rơi là 1 s. > √(10 : 10). ~~ sqrt(2*5/10)==1
+ Tầm xa là 10 m. > 10 · 1.
- Vận tốc chạm đất là 20 m/s. > √(10² + 10²) ≈ 14,1 m/s. ~~ gan(hypot(10,10),20)
+ Lúc chạm đất vận tốc hợp với phương ngang góc 45°. > Hai thành phần bằng nhau.
?ds Vật ném xiên từ mặt đất với v₀ = 20 m/s, góc 30°, g = 10 m/s².
+ Thành phần thẳng đứng của vận tốc đầu là 10 m/s. > 20 · sin 30°. ~~ gan(20*sd(30),10)
+ Vật lên tới điểm cao nhất sau 1 s. > 10 : 10.
+ Tầm cao là 5 m. > 100 : 20. ~~ gan((20*sd(30))**2/20,5)
- Ở điểm cao nhất vận tốc bằng 0. > Còn thành phần ngang 17,3 m/s.
?so Ném ngang từ độ cao 45 m, g = 10 m/s². Tính thời gian rơi. | 3 | s
> √(90 : 10) = 3 s.
?so Ném ngang vật từ độ cao 20 m, v₀ = 15 m/s, g = 10 m/s². Tính tầm xa. | 30 | m
> t = 2 s; L = 15 · 2 = 30 m.
?tl Phân tích chuyển động ném ngang thành hai chuyển động thành phần và viết công thức thời gian rơi, tầm xa.
> Phương ngang: thẳng đều với v₀, d<sub>x</sub> = v₀t. Phương thẳng đứng: rơi tự do, d<sub>y</sub> = ½gt², v<sub>y</sub> = gt.<br>Chạm đất khi ½gt² = h: $t = \sqrt{\dfrac{2h}{g}}$; $L = v_0\sqrt{\dfrac{2h}{g}}$.
?tl Ba viên bi sắt, thủy tinh, gỗ cùng kích thước được gạt khỏi mép bàn cùng lúc với cùng vận tốc ngang. Dự đoán thời gian rơi, tầm xa và nêu cách kiểm tra.
> Bỏ qua sức cản không khí: thời gian rơi và tầm xa như nhau vì cùng h, cùng v₀, không phụ thuộc khối lượng. Kiểm tra: dùng thước gạt đồng thời ba bi, nghe tiếng chạm sàn (gần như một tiếng), đánh dấu điểm chạm bằng giấy than hoặc khay cát rồi đo khoảng cách.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Hai quả bóng ném ngang cùng vận tốc từ độ cao h và 4h. Tầm xa quả thứ hai so với quả thứ nhất gấp
= 2 lần ~~ sqrt(4)
- 4 lần ;; 16 lần ;; 1 lần
> L tỉ lệ với √h.
? Viên bi lăn khỏi mép bàn cao 0,80 m, rơi cách chân bàn 1,2 m, g = 10 m/s². Vận tốc lúc rời bàn là
= 3 m/s ~~ 1.2/.4
- 1,5 m/s ;; 4,8 m/s ;; 0,48 m/s
> t = 0,4 s.
? Cũng viên bi trên, tốc độ khi chạm đất là
= 5 m/s ~~ hypot(3,4)
- 7 m/s ;; 4 m/s ;; 3 m/s
> √(3² + 4²).
? Máy bay bay ngang ở độ cao 720 m với tốc độ 360 km/h, g = 10 m/s². Để thùng hàng rơi trúng đích, phải thả khi còn cách đích theo phương ngang
= 1 200 m ~~ 100*12
- 720 m ;; 4 320 m ;; 600 m
> t = 12 s; v₀ = 100 m/s.
? Nếu bỏ qua sức cản không khí, người phi công bay thẳng đều sẽ thấy thùng hàng
= luôn ở ngay phía dưới máy bay
- lùi dần về phía sau ;; bay vượt lên trước ;; đứng yên trên không
> Thùng hàng có cùng vận tốc ngang với máy bay.
? Vật ném xiên từ mặt đất với v₀ = 10 m/s, α = 60°, g = 10 m/s². Tầm cao là
= 3,75 m ~~ 100*.75/20
- 2,5 m ;; 5 m ;; 7,5 m
> 100 · 0,75 : 20.
? Vật ném xiên từ mặt đất với v₀ = 10 m/s, α = 15°, g = 10 m/s². Tầm xa là
= 5 m ~~ 100*sd(30)/10
- 10 m ;; 8,7 m ;; 2,6 m
> 100 · sin 30° : 10.
? Hai vật ném từ mặt đất cùng tốc độ với góc 30° và 60°. So sánh tầm xa:
= bằng nhau
- góc 60° xa hơn ;; góc 30° xa hơn ;; góc 30° xa gấp đôi
> sin 60° = sin 120°.
? Vật ném xiên lên rồi trở về mặt đất sau 3 s, g = 10 m/s². Tầm cao là
= 11,25 m ~~ .5*10*1.5**2
- 15 m ;; 45 m ;; 22,5 m
> Thời gian rơi từ đỉnh là 1,5 s.
? Vật ném ngang với v₀ = 20 m/s. Sau 1,5 s (g = 10 m/s²) tốc độ của vật là
= 25 m/s ~~ hypot(20,15)
- 35 m/s ;; 15 m/s ;; 20 m/s
> √(20² + 15²).
?ds Bóng được đá từ mặt đất với v₀ = 25 m/s, góc α có sin α = 0,6 và cos α = 0,8, g = 10 m/s².
+ Thành phần ngang của vận tốc là 20 m/s. > 25 · 0,8.
+ Bóng chạm đất sau 3 s. > 2 · 15 : 10. ~~ 2*25*.6/10==3
- Tầm cao của bóng là 22,5 m. > 225 : 20 = 11,25 m. ~~ 225/20==22.5
+ Tầm xa là 60 m. > 20 · 3.
?ds Hai bạn ném ngang hai quả bóng giống nhau cùng lúc: A từ độ cao h với v₀; B từ độ cao h với 2v₀.
+ Hai quả chạm đất cùng lúc. > Cùng độ cao.
+ Tầm xa của B gấp 2 lần A. > L tỉ lệ v₀.
- Tốc độ chạm đất của B gấp 2 lần A. > Thành phần thẳng đứng như nhau nên không gấp đôi.
- Gia tốc của B lớn hơn A. > Đều bằng g.
?so Ném ngang từ độ cao 80 m, tầm xa 100 m, g = 10 m/s². Tính v₀. | 25 | m/s
> t = 4 s; v₀ = 100 : 4 = 25 m/s.
?so Vật ném xiên có v₀ = 12 m/s, góc 30°, g = 10 m/s². Tính thời gian từ lúc ném đến khi chạm đất (cùng độ cao). | 2*6/10 | s
> v<sub>0y</sub> = 6 m/s; t = 12 : 10 = 1,2 s.
?so Tầm xa cực đại của một người ném bóng là 40 m (g = 10 m/s², bỏ qua độ cao tay). Tính tốc độ ném. | 20 | m/s
> v₀² = Lg = 400; v₀ = 20 m/s.
?so Vòi nước phun ngang ở độ cao 1,8 m, nước chạm đất cách 4,2 m, g = 10 m/s². Tính tốc độ nước ra khỏi vòi. | 7 | m/s
> t = 0,6 s; v₀ = 4,2 : 0,6 = 7 m/s.
?tl Máy bay ở độ cao 490 m bay ngang 80 m/s thả hàng, g = 9,8 m/s². a) Tính thời gian rơi, tầm xa. b) Tính vận tốc khi chạm đất.
> a) t = √(980 : 9,8) = 10 s; L = 800 m.<br>b) v<sub>y</sub> = 98 m/s; v = √(80² + 98²) ≈ 126,5 m/s. ~~ gan(hypot(80,98),126.5)
?tl Viên bi bắn lên với v₀ = 5 m/s, góc 45° so với phương ngang, g = 9,8 m/s². Tính hai thành phần vận tốc lúc bắn và sau 0,2 s; thời điểm và độ cao của điểm cao nhất; tầm xa.
> v<sub>x</sub> = v<sub>0y</sub> ≈ 3,54 m/s. Sau 0,2 s: v<sub>x</sub> = 3,54 m/s; v<sub>y</sub> = 3,54 − 1,96 = 1,58 m/s.<br>Lên cao nhất: t ≈ 0,36 s; H = 12,5 : 19,6 ≈ 0,64 m. Tầm xa: L = 25 : 9,8 ≈ 2,55 m. ~~ gan(5*sd(45),3.54) and gan(5*sd(45)/9.8,.361) and gan(12.5/19.6,.638) and gan(25/9.8,2.55)
# nc | Bài tập vận dụng | Nâng cao | 35
? Từ độ cao 15 m, ném xiên lên với v₀ = 20 m/s, góc 30°, g = 10 m/s². Thời gian tới khi chạm đất là
= 3 s ~~ (10+sqrt(100+300))/10
- 2 s ;; 1 s ;; 4 s
> −15 = 10t − 5t².
? Cũng vật ở câu trên, tầm xa (tính theo phương ngang) là
= 52 m ~~ 20*cd(30)*3
- 34,6 m ;; 60 m ;; 30 m
> 17,3 · 3.
? Vận động viên bóng rổ ném bóng từ độ cao 2 m với góc 45°, rổ cao 3 m cách 5 m, g = 10 m/s². Tốc độ ném cần thiết là
= 7,9 m/s ~~ sqrt(10*25/(5-1))
- 7,1 m/s ;; 10 m/s ;; 5 m/s
> y = x tan α − gx²/(2v₀²cos²α): 1 = 5 − 250/v₀².
? Xe mô tô bay ngang qua hào rộng 12 m, bờ bên kia thấp hơn 1,8 m, g = 10 m/s². Vận tốc tối thiểu là
= 20 m/s ~~ 12/.6
- 12 m/s ;; 6,7 m/s ;; 36 m/s
> t = 0,6 s.
?ds Hai vật ném ngang ngược chiều nhau từ cùng một điểm ở độ cao 20 m với 3 m/s và 4 m/s, g = 10 m/s².
+ Cả hai chạm đất sau 2 s. > √(40 : 10). ~~ sqrt(40/10)==2
+ Khi chạm đất, hai vật cách nhau 14 m. > 7 · 2. ~~ 7*2==14
- Trong khi bay, hai vật ở độ cao khác nhau. > Luôn cùng độ cao.
- Tốc độ chạm đất của hai vật bằng nhau. > √409 và √416 m/s, khác nhau. ~~ hypot(3,20)==hypot(4,20)
?so Ném ngang với v₀ = 10√3 m/s, g = 10 m/s². Sau bao nhiêu giây vận tốc hợp với phương ngang góc 30°? | 1 | s
> v<sub>y</sub> = 10√3 · tan 30° = 10 m/s; t = 10 : 10 = 1 s.
?so Ném xiên với góc 45° được tầm xa 40 m. Tính tầm cao. | 10 | m
> H/L = tan α : 4 = 1/4 nên H = 10 m.
?tl Dự án: làm máy bắn bóng bằng lò xo, đo tầm xa theo góc bắn. Nêu cách làm và dự đoán kết quả; nếu miệng máy cao hơn mặt đất thì góc cho tầm xa lớn nhất thay đổi thế nào?
> Giữ nguyên độ nén lò xo để v₀ không đổi, đổi góc 15°, 30°, 45°, 60°, 75°, mỗi góc bắn nhiều lần, rải cát hoặc giấy than đánh dấu điểm rơi, lập bảng và vẽ đồ thị L theo α. Dự đoán: L tăng đến khoảng 45° rồi giảm, các góc phụ nhau cho tầm xa gần bằng nhau. Nếu điểm bắn cao hơn điểm rơi, góc tối ưu nhỏ hơn 45°.
?tl Từ độ cao h ném ngang vật với v₀. Chứng minh tốc độ chạm đất $v = \sqrt{v_0^2 + 2gh}$. Tốc độ này có phụ thuộc hướng ném không nếu giữ nguyên v₀ và h?
> Khi chạm đất v<sub>x</sub> = v₀, v<sub>y</sub>² = 2gh nên v² = v₀² + 2gh.<br>Với ném xiên góc α: v<sub>x</sub> = v₀cosα; v<sub>y</sub>² = v₀²sin²α + 2gh, cộng lại vẫn được v₀² + 2gh. Vậy tốc độ không phụ thuộc hướng ném, nhưng hướng vận tốc khi chạm đất thì phụ thuộc.
""")
