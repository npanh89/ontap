from ly10 import bai
B = bai(10, "Sự rơi tự do", "🍎", """
🍂 | Sự rơi trong không khí | Lực cản làm các vật rơi nhanh, chậm khác nhau
🍎 | Sự rơi tự do | Chỉ chịu tác dụng của trọng lực
⬇️ | Đặc điểm | Thẳng đứng, từ trên xuống, nhanh dần đều với gia tốc g
🧮 | Công thức | v = gt; s = ½gt²; v² = 2gs
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sự rơi trong không khí
Thả đồng thời từ cùng độ cao: (1) viên bi và chiếc lá; (2) tờ giấy vo tròn và tờ giấy phẳng cùng loại; (3) viên bi sắt và viên bi thủy tinh cùng kích thước.
: a) Ở (1), vật chạm đất trước là [[viên bi|chiếc lá]]; ở (2) là [[tờ giấy vo tròn|tờ giấy phẳng]]; ở (3) hai viên bi chạm đất [[gần như cùng lúc|cách nhau rất lâu]].
: b) Các vật rơi nhanh, chậm khác nhau là do [[lực cản của không khí so với trọng lượng|màu sắc của vật|nhiệt độ của vật]].
: c) Lực cản càng nhỏ so với trọng lực thì vật rơi càng [[nhanh|chậm]].
: d) Trong ống đã hút hết không khí, viên bi và chiếc lá rơi [[nhanh như nhau|viên bi nhanh hơn|chiếc lá nhanh hơn]].
@ Hoạt động 2. Thế nào là rơi tự do?
! sự rơi tự do là sự rơi chỉ dưới tác dụng của trọng lực. Khi lực cản không khí không đáng kể so với trọng lượng, cũng coi là rơi tự do.
% Coi là rơi tự do | Không coi là rơi tự do
* Quả tạ rơi từ độ cao 2 m :: Coi là rơi tự do
* Người đang bung dù rơi xuống :: Không coi là rơi tự do
* Chiếc lá vàng rơi trong gió :: Không coi là rơi tự do
* Hòn sỏi nhỏ được thả xuống giếng cạn :: Coi là rơi tự do
@ Hoạt động 3. Đặc điểm của chuyển động rơi tự do
: a) Phương [[thẳng đứng|nằm ngang|bất kì]], chiều [[từ trên xuống dưới|từ dưới lên trên]]. Có thể kiểm tra bằng [[dây dọi|nhiệt kế|lực kế]].
: b) Là chuyển động thẳng [[nhanh dần đều|đều|chậm dần đều]].
: c) Gia tốc rơi tự do kí hiệu g, phụ thuộc [[vị trí địa lí và độ cao|khối lượng vật|hình dạng vật]]; ở gần mặt đất thường lấy g ≈ [[9,8 m/s²|98 m/s²|0,98 m/s²]].
@ Hoạt động 4. Xử lí số liệu rơi
{{bang("t (s)|0,1|0,2|0,3|0,4|0,5;;s (m)|0,049|0,197|0,441|0,785|1,227")}}
: a) Quãng đường rơi trong từng khoảng 0,1 s liên tiếp [[tăng dần|giảm dần|không đổi]], nên vật chuyển động [[nhanh dần|chậm dần|đều]].
: b) Lập tỉ số 2s/t² ở các cột, ta thấy giá trị [[gần như không đổi|tăng dần|giảm dần]], khoảng [[9,8 m/s²|4,9 m/s²|19,6 m/s²]]. ~~ gan(2*.197/.04,9.8) and gan(2*1.227/.25,9.8)
@ Hoạt động 5. Công thức rơi tự do
Vật được thả không vận tốc đầu (v₀ = 0), chọn chiều dương hướng xuống.
: a) Vận tốc: v = [[g·t|½g·t²|g/t]].
: b) Độ dịch chuyển, quãng đường: $d = s =$ [[½g·t²|g·t²|g·t]].
: c) Liên hệ: $v^2 =$ [[2gs|gs|gs/2]].
: d) Khi rơi tự do, độ dịch chuyển và quãng đường có cùng độ lớn vì vật chuyển động thẳng và [[không đổi chiều|đổi chiều|đứng yên]].
@@ II. Luyện tập
@ Bài 1. Thả bi từ tầng cao
Thả hòn bi từ trên cao xuống đất, đo được thời gian rơi là 2,0 s. Bỏ qua sức cản không khí, g = 9,8 m/s².
: a) Độ cao nơi thả là [[19,6 m|9,8 m|39,2 m]]. ~~ gan(.5*9.8*4,19.6)
: b) Vận tốc lúc chạm đất là [[19,6 m/s|9,8 m/s|4,9 m/s]]. ~~ gan(9.8*2,19.6)
@w Bài 2. Trình bày lời giải
Với hòn bi ở Bài 1, tính quãng đường rơi trong 0,5 s cuối trước khi chạm đất.
> Trong 1,5 s đầu: s₁ = ½ · 9,8 · 1,5² = 11,025 m.<br>Trong 0,5 s cuối: 19,6 − 11,025 = 8,575 m ≈ 8,6 m. ~~ gan(.5*9.8*(4-2.25),8.575)
@@ III. Vận dụng
@w Bài 3. Đo độ sâu giếng cạn
Chỉ có một hòn sỏi và đồng hồ bấm giây, hãy nêu cách đo gần đúng độ sâu của một giếng cạn.
> Thả nhẹ hòn sỏi từ miệng giếng, bấm đồng hồ lúc thả và lúc nghe tiếng chạm đáy, được thời gian t. Nếu giếng không quá sâu, bỏ qua thời gian âm truyền: h ≈ ½gt².<br>Chính xác hơn: t = t₁ + t₂, t₁ = √(2h/g) là thời gian rơi, t₂ = h/v với v là tốc độ truyền âm (khoảng 340 m/s). Đo nhiều lần rồi lấy trung bình; chú ý an toàn khi đứng gần miệng giếng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Sự rơi tự do là sự rơi
= chỉ dưới tác dụng của trọng lực
- chỉ dưới tác dụng của lực cản không khí ;; của các vật nhẹ ;; của các vật từ độ cao rất lớn
> Theo định nghĩa.
? Chuyển động nào có thể coi là rơi tự do?
= Quả tạ rơi trong không khí
- Chiếc lá rơi ;; Hạt bụi bay xuống ;; Người nhảy dù đang mở dù
> Lực cản không khí lên quả tạ không đáng kể so với trọng lượng của nó.
? Trong không khí, các vật rơi nhanh chậm khác nhau chủ yếu vì
= lực cản không khí tác dụng lên các vật khác nhau so với trọng lượng của chúng
- vật nặng luôn có gia tốc lớn hơn ;; gia tốc rơi tự do của mỗi vật khác nhau ;; vật nhẹ không chịu trọng lực
> Nếu loại bỏ không khí, mọi vật rơi nhanh như nhau.
? Phương của chuyển động rơi tự do là
= phương thẳng đứng
- phương nằm ngang ;; phương vuông góc với mặt đất dốc ;; phương bất kì
> Trùng với phương dây dọi.
? Chuyển động rơi tự do là chuyển động
= thẳng nhanh dần đều
- thẳng đều ;; thẳng chậm dần đều ;; tròn đều
> Gia tốc g không đổi, cùng chiều vận tốc.
? Tại cùng một nơi trên Trái Đất, gần mặt đất, mọi vật rơi tự do với
= cùng gia tốc
- gia tốc tỉ lệ với khối lượng ;; vận tốc không đổi ;; gia tốc khác nhau tùy hình dạng
> Gia tốc rơi tự do không phụ thuộc vật.
? Vật rơi tự do không vận tốc đầu. Công thức tính vận tốc là
= $v = gt$
- $v = \dfrac{1}{2}gt^2$ ;; $v = 2gt$ ;; $v = \dfrac{g}{t}$
> Công thức v = v₀ + at với v₀ = 0, a = g.
? Công thức tính quãng đường rơi tự do theo thời gian là
= $s = \dfrac{1}{2}gt^2$
- $s = gt$ ;; $s = gt^2$ ;; $s = 2gt^2$
> v₀ = 0, a = g.
? Vật rơi tự do từ độ cao h. Vận tốc lúc chạm đất là
= $v = \sqrt{2gh}$
- $v = 2gh$ ;; $v = \sqrt{gh}$ ;; $v = \dfrac{1}{2}gh$
> Từ v² = 2gs.
? Gia tốc rơi tự do phụ thuộc vào
= vị trí trên Trái Đất (vĩ độ, độ cao)
- khối lượng của vật ;; thời gian rơi ;; kích thước của vật
> Ví dụ ở Hà Nội và ở xích đạo g hơi khác nhau.
? Vật rơi tự do trong 3 s, g = 9,8 m/s². Vận tốc lúc đó là
= 29,4 m/s ~~ 9.8*3
- 3,27 m/s ;; 44,1 m/s ;; 14,7 m/s
> 9,8 · 3.
? Vật rơi tự do trong 3 s, g = 9,8 m/s². Quãng đường rơi là
= 44,1 m ~~ .5*9.8*9
- 29,4 m ;; 88,2 m ;; 14,7 m
> ½ · 9,8 · 9.
? Một vật rơi tự do từ độ cao 20 m, g = 10 m/s². Thời gian rơi là
= 2 s ~~ sqrt(2*20/10)
- 4 s ;; 1,4 s ;; 20 s
> t = √(2h/g).
? Trên Mặt Trăng (không có không khí), thả cùng lúc chiếc búa và chiếc lông chim từ cùng độ cao thì
= hai vật chạm mặt đất cùng lúc
- búa chạm trước ;; lông chim chạm trước ;; hai vật không rơi
> Không có lực cản, các vật rơi với cùng gia tốc.
? Muốn kiểm tra một bức tường có thẳng đứng không, người thợ xây dùng
= dây dọi
- thước cuộn ;; lực kế ;; đồng hồ bấm giây
> Dây dọi cho biết phương của trọng lực, tức phương thẳng đứng.
?ds Xét sự rơi của các vật.
+ Trong chân không, hòn đá và sợi bông rơi như nhau. > Không có lực cản.
- Trong không khí, vật nặng hơn luôn rơi nhanh hơn vật nhẹ. > Còn tùy lực cản: hai tờ giấy nặng như nhau, tờ vo tròn rơi nhanh hơn.
+ Gia tốc rơi tự do hướng thẳng đứng từ trên xuống. > Cùng hướng với trọng lực.
- Vật rơi tự do có vận tốc không đổi. > Vận tốc tăng đều.
?ds Một vật rơi tự do từ độ cao 45 m, g = 10 m/s².
+ Thời gian rơi là 3 s. > √(90 : 10). ~~ sqrt(90/10)==3
+ Vận tốc lúc chạm đất là 30 m/s. > 10 · 3.
- Sau 1 s vật rơi được 10 m. > ½ · 10 · 1 = 5 m. ~~ .5*10==10
+ Sau 2 s vật còn cách đất 25 m. > 45 − 20. ~~ 45-.5*10*4==25
?ds Bảng số liệu một vật rơi: {{bang("t (s)|0|0,2|0,4|0,6;;s (m)|0|0,20|0,78|1,76")}}
+ Quãng đường rơi trong 0,2 s thứ hai lớn hơn trong 0,2 s thứ nhất. > 0,58 m so với 0,20 m.
+ Tỉ số s/t² gần như không đổi. > 5,0; 4,9; 4,9 m/s². ~~ gan(.78/.16,4.9) and gan(1.76/.36,4.9)
- Gia tốc rơi khoảng 4,9 m/s². > g = 2s/t² ≈ 9,8 m/s². ~~ gan(2*1.76/.36,4.9)
- Vật chuyển động thẳng đều. > s tỉ lệ với t².
?so Vật rơi tự do từ độ cao 80 m, g = 10 m/s². Tính thời gian rơi. | sqrt(16) | s
> t = √(160 : 10) = 4 s.
?so Vật rơi tự do chạm đất với vận tốc 12 m/s, g = 10 m/s². Tính độ cao ban đầu. | 144/20 | m
> h = v²/(2g) = 144 : 20 = 7,2 m.
?tl Nêu đặc điểm của chuyển động rơi tự do và các công thức (chọn chiều dương hướng xuống).
> Phương thẳng đứng, chiều từ trên xuống, là chuyển động thẳng nhanh dần đều với gia tốc g, tại một nơi gần mặt đất mọi vật rơi tự do có cùng g.<br>v = gt; $d = s = \dfrac{1}{2}gt^2$; $v^2 = 2gs$.
?tl Giải thích vì sao tờ giấy vo tròn rơi nhanh hơn tờ giấy để phẳng dù chúng nặng như nhau.
> Trọng lượng hai tờ như nhau nhưng tờ giấy phẳng có diện tích cản gió lớn hơn nên chịu lực cản không khí lớn hơn. Lực cản so với trọng lượng ở tờ vo tròn nhỏ hơn nên nó rơi nhanh hơn.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Hòn đá rơi tự do, trong giây cuối rơi được 25 m, g = 10 m/s². Thời gian rơi là
= 3 s ~~ 25/10+.5
- 2,5 s ;; 2 s ;; 5 s
> 5t² − 5(t − 1)² = 25; 10t − 5 = 25.
? Vật rơi tự do. Quãng đường trong giây thứ nhất là 4,9 m. Quãng đường trong giây thứ hai là
= 14,7 m ~~ 4.9*3
- 9,8 m ;; 19,6 m ;; 4,9 m
> 19,6 − 4,9.
? Hai vật được thả từ độ cao h và 4h. Tỉ số thời gian rơi của vật thứ hai so với vật thứ nhất là
= 2 ~~ sqrt(4)
- 4 ;; 16 ;; 1,41
> t tỉ lệ với √h.
? Hai vật được thả từ độ cao h và 4h. Tỉ số vận tốc chạm đất của vật thứ hai so với vật thứ nhất là
= 2 ~~ sqrt(4)
- 4 ;; 1,41 ;; 1
> v tỉ lệ với √h.
? Đồ thị vận tốc – thời gian của vật rơi tự do (chiều dương hướng xuống) như hình. Gia tốc rơi tự do tại đó là
{{dt([("x","",[(0,0),(2,19.6)])],"t (s)","v (m/s)",(0,2,.5),(0,25,5),diem="A:2,19.6")}}
= 9,8 m/s² ~~ 19.6/2
- 19,6 m/s² ;; 4,9 m/s² ;; 39,2 m/s²
> Điểm A(2 s; 19,6 m/s): 19,6 : 2.
? Thả viên đá thứ nhất, 1 s sau thả viên đá thứ hai từ cùng chỗ, g = 10 m/s². Lúc viên thứ nhất rơi được 2 s, hai viên cách nhau
= 15 m ~~ 20-5
- 5 m ;; 10 m ;; 20 m
> 20 − 5.
? Trong khi cả hai viên đá ở câu trên còn đang rơi, khoảng cách giữa chúng
= tăng dần
- không đổi ;; giảm dần ;; tăng rồi giảm
> Viên thứ nhất luôn nhanh hơn viên thứ hai 10 m/s.
? Quả bóng rơi từ độ cao 1,8 m, g = 10 m/s². Vận tốc ngay trước khi chạm sàn là
= 6 m/s ~~ sqrt(36)
- 18 m/s ;; 3,6 m/s ;; 4,2 m/s
> √(2 · 10 · 1,8).
? Thả hòn sỏi xuống giếng cạn, sau 1,5 s nghe tiếng chạm đáy. Bỏ qua thời gian âm truyền, g = 9,8 m/s². Giếng sâu khoảng
= 11,0 m ~~ .5*9.8*2.25
- 14,7 m ;; 22,1 m ;; 7,4 m
> ½ · 9,8 · 2,25.
? Nếu kể cả thời gian âm truyền từ đáy giếng lên thì độ sâu thực của giếng ở câu trên
= nhỏ hơn kết quả vừa tính
- lớn hơn kết quả vừa tính ;; đúng bằng kết quả vừa tính ;; gấp đôi kết quả vừa tính
> Thời gian rơi thực nhỏ hơn 1,5 s.
?ds Hòn bi rơi tự do từ độ cao h, chạm đất sau 2,5 s, g = 9,8 m/s².
+ h ≈ 30,6 m. > ½ · 9,8 · 6,25. ~~ gan(.5*9.8*6.25,30.6)
+ Vận tốc chạm đất là 24,5 m/s. > 9,8 · 2,5. ~~ gan(9.8*2.5,24.5)
- Quãng đường trong 0,5 s cuối là 6,1 m. > 30,6 − 19,6 = 11,0 m. ~~ gan(.5*9.8*(6.25-4),6.1)
+ Sau một nửa thời gian rơi, vật đi được một phần tư độ cao. > s tỉ lệ t².
?ds Nhà du hành thả vật từ độ cao 1,6 m trên Mặt Trăng, ở đó gia tốc rơi tự do là 1,6 m/s².
+ Thời gian rơi khoảng 1,41 s. > √(3,2 : 1,6). ~~ gan(sqrt(2),1.414)
+ Vận tốc chạm đất khoảng 2,26 m/s. > 1,6 · 1,41. ~~ gan(1.6*sqrt(2),2.26)
- Vật nặng rơi nhanh hơn vật nhẹ. > Mọi vật rơi tự do như nhau.
- Thời gian rơi trên Mặt Trăng ngắn hơn trên Trái Đất. > g nhỏ hơn nên rơi lâu hơn.
?so Vật rơi tự do từ độ cao 31,25 m, g = 10 m/s². Tính vận tốc lúc chạm đất. | sqrt(625) | m/s
> √(2 · 10 · 31,25) = √625 = 25 m/s.
?so Thả vật từ độ cao 20 m, g = 10 m/s². Khi vật có vận tốc 10 m/s, nó cách mặt đất bao nhiêu mét? | 20-5 | m
> Đã rơi 100 : 20 = 5 m; còn 15 m.
?so Vật rơi tự do trong 4 s, g = 10 m/s². Tính quãng đường rơi trong giây cuối. | 80-45 | m
> 80 − 45 = 35 m.
?so Đo được vật rơi 0,800 m trong 0,404 s. Tính g theo m/s² (làm tròn 1 chữ số thập phân). | round(2*.8/.404**2,1) | m/s²
> g = 2s/t² = 1,6 : 0,1632 ≈ 9,8 m/s².
?tl Một vật rơi tự do, trong 2 s cuối rơi được 60 m, g = 10 m/s². Tính thời gian rơi và độ cao ban đầu.
> 5t² − 5(t − 2)² = 60 ⇒ 20t − 20 = 60 ⇒ t = 4 s.<br>h = 5 · 16 = 80 m. ~~ 5*16-5*4==60
?tl Vì sao không thể coi chuyển động của người nhảy dù sau khi mở dù là rơi tự do? Trước khi mở dù, khi vừa rời máy bay thì sao?
> Sau khi mở dù, lực cản không khí lên dù rất lớn, so được với trọng lượng nên không phải rơi tự do. Lúc vừa rời máy bay, tốc độ rơi còn nhỏ nên lực cản theo phương thẳng đứng nhỏ, có thể coi gần đúng là rơi tự do trong thời gian rất ngắn; khi tốc độ tăng, lực cản tăng nên không coi được nữa.
# nc | Bài tập vận dụng | Nâng cao | 35
? Giọt nước rơi đều đặn từ mái nhà cao 16 m; khi giọt thứ nhất chạm đất thì giọt thứ năm bắt đầu rơi. Lúc đó giọt thứ nhất và giọt thứ hai cách nhau
= 7 m ~~ 16-9
- 4 m ;; 9 m ;; 5 m
> Có 4 khoảng thời gian bằng nhau; tỉ lệ quãng đường 1 : 4 : 9 : 16.
? Thước dài 20 cm được thả rơi thẳng đứng, một bạn bắt được khi thước rơi 15 cm, g = 9,8 m/s². Thời gian phản xạ của bạn là
= 0,175 s ~~ sqrt(.3/9.8)
- 0,15 s ;; 0,031 s ;; 0,35 s
> √(2 · 0,15 : 9,8).
? Vật rơi tự do qua cửa sổ cao 1,8 m trong 0,2 s, g = 10 m/s². Vận tốc khi tới mép trên cửa sổ là
= 8 m/s ~~ (1.8-.2)/.2
- 9 m/s ;; 10 m/s ;; 7 m/s
> 1,8 = 0,2v + 0,2.
? Một vật rơi tự do đạt nửa vận tốc chạm đất khi đã rơi được
= 1/4 độ cao ban đầu
- 1/2 độ cao ban đầu ;; 3/4 độ cao ban đầu ;; 1/8 độ cao ban đầu
> s tỉ lệ với v².
?ds Từ một tầng cao, người ta thả viên bi A, sau 0,5 s thả viên bi B, g = 10 m/s², cả hai đều còn đang rơi.
+ Vận tốc của A luôn lớn hơn B là 5 m/s. > g · 0,5.
+ Khi A rơi được 1,5 s, hai viên cách nhau 6,25 m. > 11,25 − 5. ~~ 5*2.25-5==6.25
- Khoảng cách hai viên không đổi vì cùng gia tốc. > Vận tốc khác nhau nên khoảng cách tăng.
+ A chạm đất trước B 0,5 s. > Thời gian rơi như nhau.
?so Vật rơi tự do đi được 3/4 độ cao trong giây cuối cùng. Tính thời gian rơi. | 2 | s
> (t − 1)² = t²/4 nên t − 1 = t/2, t = 2 s.
?so Thả vật rơi, ở 1 s cuối vật rơi được nửa quãng đường. Tính thời gian rơi, làm tròn hai chữ số thập phân. | round(1/(1-1/sqrt(2)),2) | s
> t − 1 = t/√2 nên t = 1 : (1 − 0,7071) ≈ 3,41 s.
?tl Nghe tiếng hòn đá chạm đáy giếng 2,5 s sau khi thả. Tốc độ truyền âm 340 m/s, g = 9,8 m/s². Lập phương trình và tính độ sâu giếng.
> √(2h/g) + h/340 = 2,5. Đặt t₁ là thời gian rơi: 4,9t₁² = 340(2,5 − t₁) ⇒ 4,9t₁² + 340t₁ − 850 = 0 ⇒ t₁ ≈ 2,416 s.<br>h = 4,9 · 2,416² ≈ 28,6 m. ~~ gan((-340+sqrt(340**2+4*4.9*850))/9.8,2.416) and gan(4.9*2.416**2,28.6)
?tl Thiết kế trò chơi đo thời gian phản xạ bằng một cây thước 30 cm: nêu cách làm, công thức và cách đánh vạch thời gian lên thước.
> Bạn A giữ đầu trên thước, bạn B để hai ngón tay ngang vạch 0. A thả bất ngờ, B kẹp lại, đọc quãng đường rơi s. Thời gian phản xạ t = √(2s/g).<br>Đánh vạch: t = 0,10 s ở 4,9 cm; 0,15 s ở 11,0 cm; 0,20 s ở 19,6 cm. Làm nhiều lần rồi lấy trung bình. ~~ gan(.5*980*.01,4.9) and gan(490*.0225,11.0) and gan(490*.04,19.6)
""")
