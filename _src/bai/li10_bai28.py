from ly10 import bai
B = bai(28, "Động lượng", "🎳", """
🎳 | Động lượng | p = m·v, là đại lượng vectơ
👊 | Xung lượng của lực | Tích F·Δt
🔗 | Độ biến thiên động lượng | Δp = F·Δt
⛑️ | Vận dụng | Mũ bảo hiểm, túi khí, đệm nhảy cao
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khả năng truyền chuyển động
Thả các viên bi lăn xuống máng nghiêng, va vào một khối gỗ đặt ở chân máng rồi đo quãng đường khối gỗ dịch chuyển.
: a) Cùng độ cao thả (cùng tốc độ), bi có khối lượng lớn hơn đẩy khối gỗ đi [[xa hơn|gần hơn|như nhau]].
: b) Cùng một bi, thả ở độ cao lớn hơn (tốc độ lớn hơn) thì khối gỗ đi [[xa hơn|gần hơn|như nhau]].
: c) Vậy khả năng truyền chuyển động phụ thuộc cả [[khối lượng và vận tốc|khối lượng và thể tích|vận tốc và màu sắc]] của vật.
@ Hoạt động 2. Khái niệm động lượng
: a) Động lượng của vật khối lượng m chuyển động với vận tốc $\vec v$ là $\vec p = m\vec v$, là đại lượng [[vectơ|vô hướng]].
: b) Vectơ động lượng [[cùng hướng|ngược hướng|vuông góc]] với vectơ vận tốc.
: c) Đơn vị của động lượng là [[kg·m/s|kg·m/s²|kg·m²/s]], cũng viết được là [[N·s|N/s|N·m]].
: d) Động lượng [[phụ thuộc|không phụ thuộc]] hệ quy chiếu.
@ Hoạt động 3. Xung lượng của lực
: a) Khi lực $\vec F$ không đổi tác dụng lên vật trong khoảng thời gian ngắn Δt thì tích $\vec F \cdot \Delta t$ gọi là [[xung lượng của lực|công của lực|công suất của lực]].
: b) Từ định luật 2 Newton $\vec F = m\dfrac{\vec v_2 - \vec v_1}{\Delta t}$ suy ra $\vec F \cdot \Delta t = m\vec v_2 - m\vec v_1 =$ [[độ biến thiên động lượng|độ biến thiên động năng|độ dịch chuyển]].
: c) Dạng tổng quát của định luật 2 Newton: lực tổng hợp tác dụng lên vật bằng [[tốc độ thay đổi động lượng|động lượng|độ biến thiên động năng]] của vật.
! $\Delta \vec p = \vec F \cdot \Delta t$, hay $\vec F = \dfrac{\Delta \vec p}{\Delta t}$.
@ Hoạt động 4. Chọn chiều dương rồi tính
Quả bóng 0,2 kg bay ngang với tốc độ 10 m/s, đập vuông góc vào tường và bật lại với tốc độ 8 m/s. Chọn chiều dương là chiều bay tới.
: a) Động lượng trước va chạm: [[2 kg·m/s|−2 kg·m/s|20 kg·m/s]]; sau va chạm: [[−1,6 kg·m/s|1,6 kg·m/s|16 kg·m/s]]. ~~ gan(.2*10,2) and gan(.2*8,1.6)
: b) Độ biến thiên động lượng: [[−3,6 kg·m/s|−0,4 kg·m/s|0,4 kg·m/s]]. ~~ gan(-1.6-2,-3.6)
: c) Thời gian va chạm 0,02 s thì lực trung bình của tường lên bóng có độ lớn [[180 N|20 N|72 N]]. ~~ gan(3.6/.02,180)
@@ II. Luyện tập
@ Bài 1. So sánh động lượng
* Ô tô 1 000 kg chạy 2 m/s :: 2 000 kg·m/s
* Cầu thủ 80 kg chạy 5 m/s :: 400 kg·m/s
* Viên đạn 10 g bay 800 m/s :: 8 kg·m/s
* Xe máy 150 kg chạy 36 km/h :: 1 500 kg·m/s
@w Bài 2. Trình bày lời giải
Một quả bóng golf 46 g đang nằm yên, sau cú đánh bay đi với tốc độ 50 m/s. Thời gian tác dụng của gậy là 0,5 ms. Tính lực trung bình của gậy lên bóng.
> Δp = mv − 0 = 0,046 · 50 = 2,3 kg·m/s.<br>F = Δp/Δt = 2,3 : 0,0005 = 4 600 N. ~~ gan(.046*50/.0005,4600)
@@ III. Vận dụng
@w Bài 3. Vì sao cần túi khí, đệm nhảy?
Dùng công thức F = Δp/Δt giải thích tác dụng của túi khí trong ô tô và đệm dày ở hố nhảy cao.
> Khi dừng lại, độ biến thiên động lượng của người là như nhau dù có hay không có túi khí, đệm. Túi khí và đệm mềm làm thời gian dừng Δt dài hơn nhiều lần nên lực trung bình F = Δp/Δt tác dụng lên người nhỏ đi, giảm chấn thương. Túi khí còn phân bố lực trên diện tích lớn hơn.
""".replace("* Ô tô 1 000", "% 2 000 kg·m/s | 400 kg·m/s | 8 kg·m/s | 1 500 kg·m/s\n* Ô tô 1 000"), r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Động lượng của vật khối lượng m chuyển động với vận tốc $\vec v$ là
= $\vec p = m\vec v$
- $p = \dfrac{1}{2}mv^2$ ;; $\vec p = m\vec a$ ;; $\vec p = \dfrac{\vec v}{m}$
> Định nghĩa động lượng.
? Đơn vị của động lượng là
= kg·m/s
- kg·m/s² ;; N·m ;; J
> m (kg) nhân v (m/s).
? Vectơ động lượng của một vật luôn
= cùng hướng với vận tốc
- cùng hướng với gia tốc ;; ngược hướng với vận tốc ;; cùng hướng với hợp lực
> Vì m > 0.
? Xe 1 500 kg chạy với tốc độ 20 m/s có động lượng là
= 30 000 kg·m/s ~~ 1500*20
- 300 000 kg·m/s ;; 75 kg·m/s ;; 15 000 kg·m/s
> p = 1 500 · 20.
? Xung lượng của lực bằng
= tích của lực và thời gian tác dụng
- tích của lực và quãng đường ;; thương của lực và thời gian ;; tích của lực và tốc độ
> $\vec F \cdot \Delta t$.
? Đơn vị của xung lượng của lực là
= N·s
- N·m ;; N/s ;; W
> N·s = kg·m/s.
? Lực 50 N tác dụng trong 0,1 s có xung lượng
= 5 N·s ~~ 50*.1
- 500 N·s ;; 0,5 N·s ;; 50 N·s
> 50 · 0,1 = 5 N·s.
? Độ biến thiên động lượng của vật trong khoảng thời gian Δt bằng
= xung lượng của tổng các lực tác dụng lên vật
- công của lực ;; động năng của vật ;; trọng lượng của vật
> $\Delta\vec p = \vec F\Delta t$.
? Động lượng của vật không đổi khi vật
= chuyển động thẳng đều
- rơi tự do ;; chuyển động tròn đều ;; chuyển động thẳng nhanh dần đều
> Chuyển động tròn đều có hướng vận tốc thay đổi.
? Hai vật có khối lượng m và 2m, cùng tốc độ v. Động lượng của vật 2m
= lớn gấp 2 lần
- lớn gấp 4 lần ;; bằng nhau ;; nhỏ hơn 2 lần
> p tỉ lệ với m.
? Vật 2 kg có động lượng 6 kg·m/s. Tốc độ của vật là
= 3 m/s ~~ 6/2
- 12 m/s ;; 4 m/s ;; 0,33 m/s
> v = 6 : 2.
? Bắt bóng nhanh, cầu thủ thường rụt tay về theo hướng bay của bóng để
= tăng thời gian va chạm, giảm lực tác dụng
- giảm thời gian va chạm, giảm lực tác dụng ;; tăng độ biến thiên động lượng ;; giảm động lượng ban đầu của bóng
> Δp không đổi, Δt tăng thì F giảm.
? Động lượng và động năng khác nhau ở chỗ
= động lượng là vectơ, động năng là vô hướng
- động lượng là vô hướng, động năng là vectơ ;; động lượng không phụ thuộc vận tốc ;; động năng có đơn vị kg·m/s
> Động lượng có hướng của vận tốc.
? Một vật chuyển động thẳng theo chiều âm của trục toạ độ thì giá trị động lượng của vật trên trục đó
= âm
- dương ;; bằng 0 ;; không xác định
> v < 0 nên p = mv < 0.
? Quả bóng 0,4 kg đang nằm yên được sút bay đi với tốc độ 25 m/s. Độ biến thiên động lượng là
= 10 kg·m/s ~~ .4*25
- 62,5 kg·m/s ;; 125 kg·m/s ;; 0 kg·m/s
> 0,4 · 25 − 0 = 10.
?ds Xét khái niệm động lượng.
+ Vật đứng yên trong hệ quy chiếu đang xét có động lượng bằng 0. > v = 0.
- Hai vật cùng khối lượng, cùng tốc độ thì có động lượng bằng nhau. > Còn phụ thuộc hướng.
+ Vật nhẹ có thể có động lượng lớn hơn vật nặng. > Nếu tốc độ đủ lớn.
- Động lượng của vật rơi tự do không đổi. > Vận tốc tăng nên động lượng tăng.
?ds Một vật 3 kg chuyển động thẳng, tốc độ tăng từ 2 m/s lên 6 m/s trong 4 s, không đổi hướng.
+ Động lượng ban đầu 6 kg·m/s. > 3 · 2. ~~ 3*2==6
+ Độ biến thiên động lượng 12 kg·m/s. > 3 · (6 − 2). ~~ 3*4==12
- Hợp lực tác dụng lên vật là 4,5 N. > 12 : 4 = 3 N. ~~ 12/4==4.5
+ Xung lượng của hợp lực là 12 N·s. > Bằng độ biến thiên động lượng.
?ds Xét xung lượng của lực.
+ Lực lớn tác dụng trong thời gian ngắn có thể làm động lượng thay đổi đáng kể. > Ví dụ cú đá bóng.
- Xung lượng của lực là đại lượng vô hướng. > Là vectơ cùng hướng với lực.
+ Cùng độ biến thiên động lượng, thời gian càng ngắn lực càng lớn. > F = Δp/Δt.
- Lực nhỏ tác dụng rất lâu thì không làm thay đổi động lượng. > Xung lượng vẫn có thể lớn.
?so Một người 50 kg chạy với tốc độ 4 m/s. Tính động lượng. | 200 | kg·m/s
> p = 50 · 4 = 200 kg·m/s.
?so Động lượng của vật thay đổi 24 kg·m/s trong 0,6 s. Tính lực trung bình. | 24/.6 | N
> F = 24 : 0,6 = 40 N.
?tl Định nghĩa động lượng và xung lượng của lực; viết hệ thức liên hệ giữa chúng.
> Động lượng: $\vec p = m\vec v$ (kg·m/s), đặc trưng cho khả năng truyền chuyển động của vật. Xung lượng của lực: $\vec F\Delta t$ (N·s).<br>Liên hệ: $\vec F \Delta t = \vec p_2 - \vec p_1 = \Delta\vec p$.
?tl Chứng tỏ rằng 1 N·s = 1 kg·m/s.
> 1 N = 1 kg·m/s² nên 1 N·s = 1 kg·m/s² · 1 s = 1 kg·m/s.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Bóng 0,5 kg đập vuông góc vào tường với tốc độ 12 m/s và bật ngược lại với cùng tốc độ. Độ lớn độ biến thiên động lượng là
= 12 kg·m/s ~~ 2*.5*12
- 6 kg·m/s ;; 0 kg·m/s ;; 24 kg·m/s
> Δp = −mv − mv, độ lớn 2mv = 12.
? Một vật 2 kg rơi tự do. Sau 3 s (g = 10 m/s²) kể từ lúc thả, động lượng của vật là
= 60 kg·m/s ~~ 2*10*3
- 20 kg·m/s ;; 6 kg·m/s ;; 90 kg·m/s
> Δp = mgΔt = 20 · 3.
? Vật có động lượng 20 kg·m/s và động năng 50 J. Khối lượng của vật là
= 4 kg ~~ 20**2/(2*50)
- 5 kg ;; 2,5 kg ;; 8 kg
> W<sub>đ</sub> = p²/(2m) nên m = 400 : 100 = 4 kg.
? Xe tải 5 000 kg đang chạy 15 m/s phanh và dừng trong 10 s. Lực hãm trung bình là
= 7 500 N ~~ 5000*15/10
- 75 000 N ;; 750 N ;; 3 300 N
> F = 75 000 : 10.
? Viên đạn 20 g bay 600 m/s xuyên qua cửa, còn 400 m/s trong 0,001 s. Lực cản trung bình của cửa là
= 4 000 N ~~ .02*200/.001
- 400 N ;; 20 000 N ;; 12 000 N
> Δp = 0,02 · 200 = 4 kg·m/s; F = 4 : 0,001.
? Một vật chịu hợp lực F theo thời gian như hình. Độ biến thiên động lượng của vật trong 6 s là
{{dt([("d","F",[(0,10),(4,10),(6,0)])],"t (s)","F (N)",(0,6,1),(0,15,5))}}
= 50 kg·m/s ~~ 40+10
- 60 kg·m/s ;; 40 kg·m/s ;; 30 kg·m/s
> Diện tích dưới đồ thị: 10 · 4 + ½ · 10 · 2 = 50.
? Tốc độ của vật tăng gấp đôi thì
= động lượng tăng 2 lần, động năng tăng 4 lần
- động lượng tăng 4 lần, động năng tăng 2 lần ;; cả hai tăng 2 lần ;; cả hai tăng 4 lần
> p tỉ lệ với v, W<sub>đ</sub> tỉ lệ với v².
? Vật 1 kg chuyển động tròn đều tốc độ 5 m/s. Sau nửa vòng, độ lớn độ biến thiên động lượng là
= 10 kg·m/s ~~ 2*5
- 0 kg·m/s ;; 5 kg·m/s ;; 7,1 kg·m/s
> Vận tốc đổi sang hướng ngược lại: 2mv.
? Cũng chuyển động tròn đều m = 1 kg, v = 5 m/s, sau một phần tư vòng độ lớn độ biến thiên động lượng là
= 7,1 kg·m/s ~~ 5*sqrt(2)
- 5 kg·m/s ;; 10 kg·m/s ;; 0 kg·m/s
> Hai vectơ vuông góc nhau: 5√2 ≈ 7,1.
? Người 60 kg nhảy từ độ cao xuống đất với tốc độ chạm đất 5 m/s. Co gối nên dừng sau 0,5 s thay vì 0,05 s. Lực tổng hợp trung bình lên người giảm từ 6 000 N xuống còn
= 600 N ~~ 60*5/.5
- 300 N ;; 60 N ;; 3 000 N
> F = 300 : 0,5 = 600 N.
?ds Quả bóng tennis 60 g bay đến vợt với tốc độ 20 m/s và bật ngược lại với tốc độ 30 m/s, thời gian chạm vợt 5 ms. Chiều dương là chiều bóng bật ra.
+ Động lượng trước va chạm là −1,2 kg·m/s. > 0,06 · (−20). ~~ gan(.06*-20,-1.2)
+ Độ biến thiên động lượng là 3 kg·m/s. > 1,8 − (−1,2) = 3. ~~ gan(1.8+1.2,3)
- Lực trung bình của vợt lên bóng là 120 N. > 3 : 0,005 = 600 N. ~~ gan(3/.005,120)
+ Lực của bóng lên vợt có độ lớn bằng lực của vợt lên bóng. > Định luật 3 Newton.
?ds Hai xe A (1 000 kg, 10 m/s) và B (2 000 kg, 5 m/s) chạy cùng hướng.
+ Hai xe có động lượng bằng nhau. > Đều 10 000 kg·m/s, cùng hướng. ~~ 1000*10==2000*5
- Hai xe có động năng bằng nhau. > 50 kJ và 25 kJ. ~~ 1000*100==2000*25
+ Nếu cùng lực hãm, hai xe dừng lại sau thời gian như nhau. > Δt = Δp/F.
- Nếu cùng lực hãm, hai xe trượt quãng đường như nhau. > s = W<sub>đ</sub>/F, xe A trượt xa gấp đôi.
?so Ô tô 1 200 kg tăng tốc từ 36 km/h lên 72 km/h trong 8 s. Tính hợp lực trung bình. | 1200*10/8 | N
> Δp = 1 200 · (20 − 10) = 12 000; F = 12 000 : 8 = 1 500 N.
?so Búa 2 kg đập vào đinh với tốc độ 6 m/s và dừng lại sau 0,01 s (bỏ qua trọng lực). Tính lực trung bình của búa lên đinh. | 2*6/.01 | N
> F = 12 : 0,01 = 1 200 N.
?so Vật 0,5 kg chịu lực không đổi 4 N cùng hướng chuyển động trong 3 s, tốc độ ban đầu 2 m/s. Tính động lượng lúc sau. | .5*2+12 | kg·m/s
> p = 0,5 · 2 + 4 · 3 = 13 kg·m/s.
?so Một vật có động lượng 12 kg·m/s, khối lượng 3 kg. Tính động năng. | 144/6 | J
> W<sub>đ</sub> = p²/(2m) = 144 : 6 = 24 J.
?tl Chứng minh công thức $W_đ = \dfrac{p^2}{2m}$. Áp dụng: hai vật có cùng động lượng, vật nào có động năng lớn hơn?
> p = mv nên v = p/m; $W_đ = \dfrac{1}{2}m\dfrac{p^2}{m^2} = \dfrac{p^2}{2m}$. Cùng động lượng thì vật có khối lượng nhỏ hơn có động năng lớn hơn.
?tl Một vận động viên 75 kg ngã từ xà cao, chạm đệm với tốc độ 8 m/s và dừng sau 0,4 s. Tính lực trung bình của đệm lên người (kể cả trọng lực, g = 10 m/s²). So sánh với trường hợp không đệm, dừng sau 0,02 s.
> (F − mg)Δt = mv, F = mg + mv/Δt = 750 + 600 : 0,4 = 2 250 N.<br>Không đệm: F = 750 + 600 : 0,02 = 30 750 N, lớn gấp gần 14 lần, rất nguy hiểm. ~~ gan(750+600/.4,2250) and gan(30750/2250,13.7)
# nc | Bài tập vận dụng | Nâng cao | 35
? Bóng 0,3 kg bay với tốc độ 10 m/s đập vào tường dưới góc 30° so với mặt tường rồi bật ra đối xứng, tốc độ không đổi. Độ lớn độ biến thiên động lượng là
= 3 kg·m/s ~~ 2*.3*10*sd(30)
- 5,2 kg·m/s ;; 6 kg·m/s ;; 0 kg·m/s
> Chỉ thành phần vuông góc với tường đổi chiều: 2mv sin 30° = 3.
? Nước phun từ vòi 2 kg mỗi giây, tốc độ 15 m/s, đập vuông góc vào tường và chảy xuống (không bắn ngược). Lực trung bình nước tác dụng lên tường là
= 30 N ~~ 2*15
- 15 N ;; 60 N ;; 7,5 N
> Mỗi giây động lượng giảm 2 · 15 = 30 kg·m/s.
? Hai vật có cùng động năng, khối lượng m₁ = 4m₂. Tỉ số động lượng p₁ : p₂ bằng
= 2 ~~ sqrt(4)
- 4 ;; 1 ;; 0,5
> p = √(2mW<sub>đ</sub>).
? Vật 0,1 kg được ném thẳng đứng lên với tốc độ 10 m/s, g = 10 m/s², bỏ qua cản. Độ lớn độ biến thiên động lượng từ lúc ném đến lúc rơi về chỗ cũ là
= 2 kg·m/s ~~ .1*10*2
- 0 kg·m/s ;; 1 kg·m/s ;; 20 kg·m/s
> Thời gian bay 2 s: mgΔt = 1 · 2 = 2 (cũng bằng 2mv).
?ds Lực F tác dụng lên bóng 0,4 kg đang đứng yên tăng đều từ 0 đến 800 N trong 0,01 s rồi giảm đều về 0 trong 0,01 s tiếp theo.
+ Xung lượng của lực là 8 N·s. > ½ · 800 · 0,02. ~~ gan(.5*800*.02,8)
+ Lực trung bình là 400 N. > 8 : 0,02. ~~ gan(8/.02,400)
- Tốc độ của bóng sau cú sút là 40 m/s. > 8 : 0,4 = 20 m/s. ~~ gan(8/.4,40)
+ Động năng bóng nhận được là 80 J. > ½ · 0,4 · 400. ~~ gan(.5*.4*400,80)
?so Súng máy bắn 600 viên đạn mỗi phút, mỗi viên 10 g, tốc độ 800 m/s. Tính lực giật trung bình lên súng. | 10*.01*800 | N
> Mỗi giây 10 viên: Δp = 10 · 0,01 · 800 = 80 kg·m/s nên F = 80 N.
?so Người 65 kg (cả mũ bảo hiểm) ngồi xe chạy 10 m/s, đâm vào vật cản. Dây an toàn giữ người dừng sau 0,13 s. Tính lực trung bình theo kN. | 65*10/.13/1000 | kN
> F = 650 : 0,13 = 5 000 N = 5 kN.
?tl Một quả trứng rơi từ cùng độ cao: rơi xuống nền gạch thì vỡ, rơi lên tấm nệm dày thì không vỡ. Giải thích và đề xuất thiết kế "hộp bảo vệ trứng" khi thả từ tầng 2.
> Tốc độ chạm như nhau nên Δp như nhau. Trên nền gạch Δt rất nhỏ nên lực F = Δp/Δt lớn, vượt quá độ bền vỏ trứng; trên nệm Δt lớn nên lực nhỏ.<br>Thiết kế: bọc trứng bằng xốp, bông, đặt trong khung ống hút có thể biến dạng để kéo dài Δt; thêm dù để giảm tốc độ chạm đất, tức giảm Δp.
?tl Tên lửa mô hình phụt khí 0,05 kg mỗi giây với tốc độ 400 m/s so với tên lửa. Tính lực đẩy. Tên lửa khối lượng 1,2 kg có rời bệ được không, g = 10 m/s²? Gia tốc lúc đầu bằng bao nhiêu?
> Mỗi giây khí nhận động lượng 0,05 · 400 = 20 kg·m/s nên lực đẩy 20 N.<br>Trọng lượng 12 N < 20 N nên tên lửa rời bệ được; a = (20 − 12) : 1,2 ≈ 6,7 m/s². ~~ gan(8/1.2,6.67)
""")
