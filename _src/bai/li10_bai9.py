from ly10 import bai
B = bai(9, "Chuyển động thẳng biến đổi đều", "🚄", """
🚄 | Gia tốc không đổi | Nhanh dần đều, chậm dần đều
📉 | Đồ thị v – t | Độ dốc là gia tốc, diện tích là độ dịch chuyển
🧮 | Ba công thức | v = v₀ + at; d = v₀t + ½at²; v² − v₀² = 2ad
🛑 | Vận dụng | Quãng đường phanh, đuổi nhau
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Gia tốc của chuyển động thẳng biến đổi đều
: a) Chuyển động thẳng biến đổi đều có gia tốc [[không đổi theo thời gian|tăng đều|bằng 0]].
: b) Vận tốc tăng đều theo thời gian: chuyển động thẳng [[nhanh dần đều|chậm dần đều|đều]]; vận tốc giảm đều: [[chậm dần đều|nhanh dần đều|đều]].
@ Hoạt động 2. Vận tốc tức thời
: a) Từ $a = \dfrac{v_t - v_0}{t}$ suy ra $v_t =$ [[v₀ + at|v₀ − at|v₀·at]].
: b) Nếu vật bắt đầu chuyển động từ trạng thái nghỉ thì v₀ = [[0|a|t]].
: c) Đồ thị vận tốc – thời gian là [[đường thẳng|đường parabol|đường tròn]], độ dốc của nó bằng [[gia tốc|vận tốc|độ dịch chuyển]].
@ Hoạt động 3. Tính độ dịch chuyển từ đồ thị v – t
{{dt([("x","",[(0,4),(6,16)])],"t (s)","v (m/s)",(0,6,1),(0,20,4))}}
: a) Độ dịch chuyển có độ lớn bằng [[diện tích giới hạn bởi đồ thị và trục thời gian|độ dốc của đồ thị|chiều dài đoạn thẳng]].
: b) Với đồ thị trên: gia tốc a = [[2 m/s²|12 m/s²|2,67 m/s²]]; độ dịch chuyển trong 6 s là [[60 m|96 m|36 m]]. ~~ (16-4)/6==2 and (4+16)/2*6==60
@ Hoạt động 4. Các công thức
: a) $d = v_0 t +$ [[½at²|at²|½at]].
: b) $v_t^2 - v_0^2 =$ [[2ad|ad|2a/d]].
: c) Chọn chiều dương là chiều v₀: nhanh dần đều thì a [[dương|âm]], chậm dần đều thì a [[âm|dương]].
! khi chuyển động thẳng theo một chiều thì d = s.
@@ II. Luyện tập
@ Bài 1. Ô tô tăng tốc
Ô tô đang chạy 10 m/s thì tăng tốc đều với a = 2 m/s².
: a) Sau 5 s vận tốc là [[20 m/s|15 m/s|12 m/s]]. ~~ 10+2*5==20
: b) Trong 5 s đó đi được [[75 m|50 m|100 m]]. ~~ 10*5+.5*2*25==75
: c) Khi đạt 30 m/s ô tô đã đi được [[200 m|400 m|100 m]]. ~~ (900-100)/4==200
@w Bài 2. Trình bày lời giải
Tàu hỏa đang chạy 54 km/h thì hãm phanh, chuyển động chậm dần đều và dừng lại sau 30 s. Tính gia tốc và quãng đường tàu đi được.
> v₀ = 15 m/s. a = (0 − 15) : 30 = −0,5 m/s².<br>s = v₀t + ½at² = 15 · 30 − ½ · 0,5 · 900 = 225 m. ~~ 15*30-.25*900==225
@@ III. Vận dụng
@w Bài 3. Khoảng cách an toàn
Xe chạy 72 km/h, người lái mất 1 s để phản ứng, sau đó phanh với gia tốc độ lớn 5 m/s². Tính quãng đường từ lúc thấy nguy hiểm đến lúc dừng. So với chạy 36 km/h.
> 72 km/h = 20 m/s: phản ứng 20 m, phanh 20² : (2 · 5) = 40 m, tổng 60 m.<br>36 km/h = 10 m/s: 10 + 10 = 20 m. Tốc độ gấp đôi, quãng đường dừng gấp 3, vì quãng đường phanh tỉ lệ với bình phương tốc độ. ~~ 20+400/10==60 and 10+100/10==20
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Chuyển động thẳng biến đổi đều có
= gia tốc không đổi
- vận tốc không đổi ;; tốc độ không đổi ;; gia tốc tăng đều
> Theo định nghĩa.
? Công thức vận tốc của chuyển động thẳng biến đổi đều là
= $v_t = v_0 + at$
- $v_t = v_0 t + a$ ;; $v_t = v_0 + at^2$ ;; $v_t = v_0 + \dfrac{1}{2}at$
> Từ định nghĩa gia tốc.
? Công thức độ dịch chuyển là
= $d = v_0 t + \dfrac{1}{2}at^2$
- $d = v_0 t + at^2$ ;; $d = v_0 + \dfrac{1}{2}at^2$ ;; $d = v_0 t + \dfrac{1}{2}at$
> Suy ra từ diện tích dưới đồ thị v – t.
? Công thức liên hệ không chứa thời gian là
= $v_t^2 - v_0^2 = 2ad$
- $v_t - v_0 = 2ad$ ;; $v_t^2 + v_0^2 = 2ad$ ;; $v_t^2 - v_0^2 = ad$
> Khử t từ hai công thức trên.
? Đồ thị v – t của chuyển động thẳng biến đổi đều là
= đường thẳng xiên góc
- đường parabol ;; đường thẳng song song trục thời gian ;; đường tròn
> v là hàm bậc nhất theo t.
? Diện tích giới hạn bởi đồ thị v – t và trục thời gian cho biết
= độ dịch chuyển
- gia tốc ;; vận tốc trung bình ;; lực tác dụng
> Diện tích bằng v·t.
? Độ dốc của đồ thị v – t cho biết
= gia tốc
- độ dịch chuyển ;; vận tốc ;; quãng đường
> a = Δv/Δt.
? Xe từ nghỉ tăng tốc đều 3 m/s². Sau 4 s vận tốc là
= 12 m/s ~~ 3*4
- 7 m/s ;; 24 m/s ;; 0,75 m/s
> v = at.
? Xe từ nghỉ tăng tốc đều 3 m/s². Trong 4 s đi được
= 24 m ~~ .5*3*16
- 12 m ;; 48 m ;; 6 m
> ½ · 3 · 16.
? Xe đang chạy 8 m/s, chậm dần đều với a = −2 m/s². Xe dừng sau
= 4 s ~~ 8/2
- 16 s ;; 6 s ;; 10 s
> t = −v₀/a.
? Cũng xe chạy 8 m/s, a = −2 m/s², quãng đường đến khi dừng là
= 16 m ~~ 64/4
- 32 m ;; 64 m ;; 4 m
> v₀²/(2|a|).
? Vật có v = 5 + 2t (m/s, s). Vận tốc đầu và gia tốc là
= 5 m/s và 2 m/s²
- 2 m/s và 5 m/s² ;; 5 m/s và 4 m/s² ;; 5 m/s và 1 m/s²
> So với v = v₀ + at.
? Vật có d = 3t + 2t² (m, s). Gia tốc của vật là
= 4 m/s² ~~ 2*2
- 2 m/s² ;; 3 m/s² ;; 1 m/s²
> ½a = 2.
? Trong chuyển động chậm dần đều theo chiều dương thì
= a < 0, v > 0
- a > 0, v > 0 ;; a < 0, v < 0 ;; a = 0, v > 0
> a và v trái dấu.
? Vật chuyển động thẳng nhanh dần đều từ 4 m/s đến 10 m/s. Vận tốc trung bình là
= 7 m/s ~~ 7
- 6 m/s ;; 14 m/s ;; 5 m/s
> Với chuyển động biến đổi đều: (v₀ + v)/2.
?ds Ô tô có v = 20 − 4t (m/s, s).
+ Ô tô chuyển động chậm dần đều. > a = −4, ngược dấu v₀.
+ Ô tô dừng lại lúc t = 5 s. > 20 : 4. ~~ 20/4==5
- Quãng đường đến khi dừng là 100 m. > ½ · 20 · 5 = 50 m. ~~ .5*20*5==100
+ Sau 2 s vận tốc là 12 m/s. > 20 − 8. ~~ 20-8==12
?ds Xét đồ thị v – t của chuyển động thẳng.
+ Đường nằm ngang cho biết vật chuyển động đều. > v không đổi (khác 0).
- Hai đường cắt nhau nghĩa là hai vật gặp nhau. > Hai vật có cùng vận tốc.
+ Đường dốc hơn có độ lớn gia tốc lớn hơn. > Cùng tỉ lệ trục.
- Khi đồ thị dốc xuống nhưng vẫn ở trên trục t thì vật đổi chiều. > v vẫn dương, vật chậm dần.
?ds Xe máy khởi hành từ nghỉ, chuyển động nhanh dần đều, sau 5 s đi được 25 m.
+ Gia tốc là 2 m/s². > 2 · 25 : 25. ~~ 2*25/25==2
+ Vận tốc ở cuối giây thứ 5 là 10 m/s. > 2 · 5.
- Trong giây thứ 5 xe đi được 5 m. > 25 − 16 = 9 m. ~~ 25-16==5
+ Vận tốc trung bình trong 5 s là 5 m/s. > 25 : 5.
?so Xe từ nghỉ tăng tốc đều 1,6 m/s². Tính quãng đường trong 10 s. | .5*1.6*100 | m
> ½ · 1,6 · 100 = 80 m.
?so Xe tăng từ 6 m/s lên 14 m/s trên đoạn 40 m. Tính gia tốc. | (196-36)/80 | m/s²
> (196 − 36) : 80 = 2 m/s².
?tl Viết ba công thức của chuyển động thẳng biến đổi đều, nêu quy ước dấu.
> $v_t = v_0 + at$; $d = v_0 t + \dfrac{1}{2}at^2$; $v_t^2 - v_0^2 = 2ad$. Chọn chiều dương (thường là chiều v₀): đại lượng cùng chiều mang dấu dương, ngược chiều mang dấu âm; nhanh dần đều a·v > 0, chậm dần đều a·v < 0.
?tl Dùng diện tích dưới đồ thị v – t để chứng minh $d = v_0 t + \dfrac{1}{2}at^2$.
> Hình dưới đồ thị là hình thang vuông có hai đáy v₀ và v₀ + at, chiều cao t. Diện tích: $\dfrac{(v_0 + v_0 + at)t}{2} = v_0 t + \dfrac{1}{2}at^2$.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Xe hãm phanh từ 20 m/s, đi được 50 m thì dừng. Gia tốc là
= −4 m/s² ~~ -400/100
- −2 m/s² ;; 4 m/s² ;; −0,4 m/s²
> −400 : (2 · 50).
? Máy bay cần đạt 80 m/s để cất cánh, gia tốc 2,5 m/s². Đường băng tối thiểu dài
= 1 280 m ~~ 6400/5
- 2 560 m ;; 1 000 m ;; 32 m
> 80² : (2 · 2,5).
? Đồ thị v – t của vật như hình. Độ dịch chuyển trong 10 s là
{{dt([("x","",[(0,0),(4,8),(8,8),(10,0)])],"t (s)","v (m/s)",(0,10,2),(0,10,2))}}
= 56 m ~~ 16+32+8
- 80 m ;; 64 m ;; 48 m
> 16 + 32 + 8.
? Vật nhanh dần đều từ nghỉ. Quãng đường đi trong giây thứ nhất là 2 m. Trong giây thứ ba đi được
= 10 m ~~ 2*9-2*4
- 6 m ;; 18 m ;; 8 m
> a = 4 m/s²; s₃ − s₂ = 18 − 8.
? Xe đang chạy 15 m/s, người lái thấy vật cản cách 30 m, phanh ngay với a = −4 m/s². Xe dừng cách vật cản
= 1,9 m ~~ 30-225/8
- 0 m, vừa chạm ;; 28,1 m ;; 7,5 m
> s = 225 : 8 ≈ 28,1 m.
? Nếu cũng xe đó (15 m/s, a = −4 m/s², vật cản cách 30 m) nhưng người lái phản ứng chậm 0,5 s thì
= xe đâm vào vật cản
- xe vẫn dừng kịp ;; xe dừng cách vật cản 5 m ;; không xác định được
> Đi thêm 7,5 m: 28,1 + 7,5 = 35,6 m > 30 m. ~~ gan(225/8+7.5,35.6)
? Vật có d = 10t − t² (m, s). Vật đổi chiều chuyển động lúc
= t = 5 s ~~ 10/2
- t = 10 s ;; t = 2 s ;; t = 20 s
> v = 10 − 2t = 0.
? Quãng đường vật có d = 10t − t² đi được trong 8 s đầu là
= 34 m ~~ 25+9
- 16 m ;; 25 m ;; 80 m
> Đi 25 m trong 5 s, quay lại 9 m trong 3 s.
? Viên bi lăn lên máng nghiêng với 4 m/s, a = −2 m/s². Sau 3 s vận tốc là
= −2 m/s ~~ 4-6
- 2 m/s ;; 10 m/s ;; 0 m/s
> Bi đã đổi chiều, lăn xuống.
? Xe tăng tốc đều, đi qua hai điểm cách nhau 60 m trong 5 s, vận tốc ở điểm sau 16 m/s. Vận tốc ở điểm đầu là
= 8 m/s ~~ 2*60/5-16
- 12 m/s ;; 4 m/s ;; 10 m/s
> (v₁ + 16)/2 = 12.
?ds Xe buýt rời trạm với a = 1,2 m/s² đến khi đạt 12 m/s, chạy đều 30 s rồi phanh với a = −2 m/s² đến khi dừng.
+ Thời gian tăng tốc là 10 s. > 12 : 1,2. ~~ gan(12/1.2,10)
+ Quãng đường tăng tốc là 60 m. > 144 : 2,4. ~~ gan(144/2.4,60)
- Quãng đường phanh là 72 m. > 144 : 4 = 36 m. ~~ 144/4==72
+ Khoảng cách hai trạm là 456 m. > 60 + 360 + 36. ~~ 60+360+36==456
?ds Lúc đèn xanh, ô tô khởi hành với a = 3 m/s²; cùng lúc xe tải vượt qua ô tô với tốc độ không đổi 12 m/s.
+ Ô tô đuổi kịp xe tải sau 8 s. > ½ · 3t² = 12t. ~~ 24/3==8
+ Chỗ đuổi kịp cách đèn 96 m. > 12 · 8. ~~ 12*8==96
- Lúc đuổi kịp, ô tô có tốc độ 12 m/s. > 3 · 8 = 24 m/s. ~~ 3*8==12
+ Hai xe cách xa nhau nhất lúc t = 4 s. > Khi hai vận tốc bằng nhau: 3t = 12. ~~ 12/3==4
?so Xe đang chạy 25 m/s phanh đều, dừng sau 62,5 m. Tính độ lớn gia tốc. | 625/125 | m/s²
> 625 : 125 = 5 m/s².
?so Vật từ nghỉ nhanh dần đều, sau 6 s đạt 9 m/s. Tính quãng đường trong 6 s. | 4.5*6 | m
> (0 + 9)/2 · 6 = 27 m.
?so Vật có v₀ = 3 m/s, a = 0,5 m/s². Tính vận tốc khi đi được 16 m. | sqrt(9+16) | m/s
> v² = 9 + 2 · 0,5 · 16 = 25; v = 5 m/s.
?so Xe chạy 10 m/s tăng tốc đều, trong 4 s đi được 56 m. Tính gia tốc. | 2*(56-40)/16 | m/s²
> 56 = 40 + 8a nên a = 2 m/s².
?tl Một người lái xe chạy 54 km/h thấy đèn đỏ cách 45 m, mất 0,8 s phản ứng rồi phanh đều. Tính độ lớn gia tốc tối thiểu để dừng đúng vạch.
> v = 15 m/s; quãng đường phản ứng 12 m; còn 33 m. |a| = 225 : (2 · 33) ≈ 3,4 m/s². ~~ gan(225/66,3.41)
?tl Hai xe cách nhau 100 m trên đường thẳng, khởi hành cùng lúc từ nghỉ ngược chiều về phía nhau với gia tốc 1 m/s² và 3 m/s². Tìm thời điểm, vị trí và vận tốc mỗi xe khi gặp nhau.
> ½ · 1 · t² + ½ · 3 · t² = 100; 2t² = 100; t ≈ 7,07 s.<br>Xe 1 đi 25 m, xe 2 đi 75 m. v₁ ≈ 7,07 m/s, v₂ ≈ 21,2 m/s. ~~ gan(.5*50,25) and gan(3*sqrt(50),21.2)
# nc | Bài tập vận dụng | Nâng cao | 35
? Vật nhanh dần đều từ nghỉ trên đoạn đường s. Thời gian đi nửa đoạn đầu so với nửa đoạn sau gấp
= 2,41 lần ~~ 1/(sqrt(2)-1)
- 1,41 lần ;; 2 lần ;; 4 lần
> t₁ = t/√2, t₂ = t − t/√2.
? Tàu đi qua một người đứng cạnh đường: toa 1 qua trong 4 s. Tàu nhanh dần đều từ nghỉ, đầu toa 1 ngang người lúc bắt đầu chạy, các toa dài bằng nhau. Toa thứ 4 qua trong
= 1,07 s ~~ 4*(2-sqrt(3))
- 2 s ;; 1 s ;; 4 s
> 4(√4 − √3).
? Tốc độ xe ở giữa đoạn đường khi tăng tốc đều từ 6 m/s đến 8 m/s là
= 7,07 m/s ~~ sqrt((36+64)/2)
- 7 m/s ;; 7,5 m/s ;; 6,93 m/s
> v² = (v₁² + v₂²)/2.
? Xe chạy 30 m/s đuổi theo xe chạy đều 20 m/s phía trước 50 m cùng làn. Để không va chạm, xe sau phải giảm tốc với |a| tối thiểu
= 1 m/s² ~~ 100/100
- 9 m/s² ;; 4 m/s² ;; 2 m/s²
> Trong hệ quy chiếu xe trước: 10² = 2|a|·50.
?ds Chất điểm chuyển động thẳng với đồ thị v – t: (0 s; 6 m/s) đến (6 s; −6 m/s) là đoạn thẳng.
+ Gia tốc là −2 m/s². > −12 : 6. ~~ -12/6==-2
+ Vật đổi chiều lúc t = 3 s. > v = 0.
+ Độ dịch chuyển trong 6 s bằng 0. > Hai tam giác bằng nhau, trái dấu.
- Quãng đường trong 6 s là 9 m. > 9 + 9 = 18 m. ~~ 9+9==9
?so Giây cuối cùng trước khi dừng, xe chậm dần đều đi được 1,5 m. Tính độ lớn gia tốc. | 3 | m/s²
> Đảo ngược thời gian: ½ · a · 1² = 1,5 nên a = 3 m/s².
?so Xe tăng tốc đều từ nghỉ đến 20 m/s rồi chậm dần đều đến khi dừng, tổng thời gian 30 s. Tính tổng quãng đường. | .5*20*30 | m
> Diện tích tam giác: ½ · 20 · 30 = 300 m.
?tl Một học sinh đo quãng đường xe lăn trên máng nghiêng theo thời gian từ nghỉ: t = 1; 2; 3 s thì s = 0,20; 0,79; 1,81 m. Chuyển động có phải nhanh dần đều không? Tính gia tốc.
> Nếu nhanh dần đều từ nghỉ thì s/t² không đổi: 0,200; 0,198; 0,201 m/s², gần bằng nhau trong phạm vi sai số. Vậy là nhanh dần đều, a = 2s/t² ≈ 0,40 m/s². ~~ gan(.79/4,.1975) and gan(1.81/9,.201)
?tl Vì sao trên đường cao tốc, biển báo quy định khoảng cách tối thiểu tăng theo tốc độ? Dùng công thức để giải thích và tính với 100 km/h, |a| = 6 m/s², thời gian phản ứng 1 s.
> Quãng đường dừng = vt + v²/(2|a|), tăng nhanh theo v. Với v = 27,8 m/s: 27,8 + 772 : 12 ≈ 92 m. Nếu xe trước dừng đột ngột (va chạm) cần khoảng cách cỡ này; biển báo thường quy định 70–100 m. ~~ gan(27.78+27.78**2/12,92.1)
""")
