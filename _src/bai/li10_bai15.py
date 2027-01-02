from ly10 import bai
B = bai(15, "Định luật 2 Newton", "🚀", """
🚀 | Định luật 2 Newton | a = F/m
🧪 | Thí nghiệm | a tỉ lệ thuận với F, tỉ lệ nghịch với m
🐘 | Khối lượng và quán tính | Khối lượng càng lớn, mức quán tính càng lớn
🧮 | Vận dụng | Tính lực, gia tốc, khối lượng, vận tốc
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Gia tốc phụ thuộc vào gì?
: a) Đẩy cùng một xe, lực đẩy càng lớn thì gia tốc càng [[lớn|nhỏ]].
: b) Với cùng lực đẩy, xe chở hàng càng nặng thì gia tốc càng [[nhỏ|lớn]].
@ Hoạt động 2. Định luật 2 Newton
! gia tốc của một vật cùng hướng với lực tác dụng lên vật; độ lớn của gia tốc tỉ lệ thuận với độ lớn của lực và tỉ lệ nghịch với khối lượng của vật: $\vec a = \dfrac{\vec F}{m}$.
: a) Nếu có nhiều lực tác dụng thì $\vec F$ là [[hợp lực của các lực đó|lực lớn nhất|lực nhỏ nhất]].
: b) Đơn vị của lực: 1 N = [[1 kg·m/s²|1 kg·m/s|1 kg/m]]. Lực 1 N truyền cho vật 1 kg gia tốc [[1 m/s²|9,8 m/s²|10 m/s²]].
@ Hoạt động 3. Khối lượng và quán tính
: a) Cùng chịu một lực, vật có khối lượng lớn hơn thì thay đổi vận tốc [[khó hơn|dễ hơn]], nghĩa là có mức quán tính [[lớn hơn|nhỏ hơn]].
: b) Khối lượng là đại lượng [[vô hướng, luôn dương|vectơ|có thể âm]], [[không đổi|thay đổi]] đối với mỗi vật và có tính chất cộng được.
@ Hoạt động 4. Thí nghiệm minh họa định luật 2
Xe trượt trên đệm khí được kéo bằng quả nặng. Tổng khối lượng của hệ là 0,5 kg, kết quả (minh họa): {{bang("F (N)|1|2|3;;a (m/s²)|1,99|4,01|6,02")}}{{dt([("d","",[(0,0),(3,6.02)])],"F (N)","a (m/s²)",(0,3,1),(0,7,1))}}
: a) Đồ thị a theo F là đường [[thẳng qua gốc tọa độ|cong|nằm ngang]], vậy a [[tỉ lệ thuận|tỉ lệ nghịch]] với F.
: b) Tỉ số F/a khoảng [[0,5 kg|2 kg|1 kg]], đúng bằng [[khối lượng của hệ|trọng lượng của hệ|vận tốc của hệ]]. ~~ gan(3/6.02,.498)
: c) Giữ F = 1 N, tăng khối lượng của hệ lên gấp đôi thì gia tốc [[giảm còn một nửa|tăng gấp đôi|không đổi]].
@@ II. Luyện tập
@ Bài 1. Tính nhanh
: a) Lực 30 N tác dụng lên vật 6 kg gây gia tốc [[5 m/s²|180 m/s²|0,2 m/s²]]. ~~ 30/6==5
: b) Xe 1 000 kg tăng tốc 1,5 m/s² cần hợp lực [[1 500 N|667 N|150 N]]. ~~ 1000*1.5==1500
@w Bài 2. Trình bày lời giải
Quả bóng 0,4 kg đang nằm yên, cầu thủ đá với lực 300 N trong 0,03 s. Tính gia tốc và vận tốc quả bóng ngay sau khi đá.
> a = F/m = 300 : 0,4 = 750 m/s². v = at = 750 · 0,03 = 22,5 m/s. ~~ 300/.4*.03==22.5 or gan(300/.4*.03,22.5)
@@ III. Vận dụng
@w Bài 3. Đường băng
Vì sao máy bay có khối lượng càng lớn thì đường băng phải càng dài?
> Với cùng lực đẩy của động cơ, khối lượng lớn thì gia tốc a = F/m nhỏ. Để đạt vận tốc cất cánh v, quãng đường cần thiết s = v²/(2a) sẽ lớn hơn. Máy bay nặng còn cần vận tốc cất cánh lớn hơn, nên đường băng phải dài hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Biểu thức của định luật 2 Newton là
= $\vec a = \dfrac{\vec F}{m}$
- $\vec a = m\vec F$ ;; $\vec a = \dfrac{m}{\vec F}$ ;; $\vec F = -m\vec a$
> Gia tốc tỉ lệ thuận với lực, tỉ lệ nghịch với khối lượng.
? Gia tốc của vật luôn cùng hướng với
= hợp lực tác dụng lên vật
- vận tốc của vật ;; độ dịch chuyển của vật ;; trọng lực
> $\vec F = m\vec a$.
? Đơn vị newton (N) bằng
= kg·m/s²
- kg·m/s ;; kg·m²/s² ;; kg/s²
> Từ F = ma.
? Đại lượng đặc trưng cho mức quán tính của vật là
= khối lượng
- trọng lượng ;; vận tốc ;; lực
> Khối lượng càng lớn càng khó thay đổi vận tốc.
? Vật 2 kg chịu hợp lực 10 N có gia tốc
= 5 m/s² ~~ 10/2
- 20 m/s² ;; 0,2 m/s² ;; 12 m/s²
> a = F/m.
? Vật chịu hợp lực 15 N chuyển động với gia tốc 3 m/s². Khối lượng của vật là
= 5 kg ~~ 15/3
- 45 kg ;; 0,2 kg ;; 18 kg
> m = F/a.
? Khi lực tăng gấp 3, khối lượng không đổi thì gia tốc
= tăng gấp 3
- giảm 3 lần ;; không đổi ;; tăng gấp 9
> a tỉ lệ thuận với F.
? Cùng một lực tác dụng lên vật có khối lượng gấp đôi thì gia tốc
= giảm một nửa
- tăng gấp đôi ;; không đổi ;; giảm 4 lần
> a tỉ lệ nghịch với m.
? Hợp lực tác dụng lên vật bằng 0 thì
= gia tốc của vật bằng 0
- vận tốc của vật bằng 0 ;; vật chắc chắn đứng yên ;; khối lượng của vật bằng 0
> Vật đứng yên hoặc chuyển động thẳng đều.
? Xe tải và xe con chịu cùng một hợp lực. Xe tăng tốc nhanh hơn là
= xe con
- xe tải ;; hai xe như nhau ;; xe có vận tốc ban đầu lớn hơn
> Khối lượng nhỏ hơn.
? Lực 2 N tác dụng lên vật 500 g đang đứng yên. Sau 2 s vận tốc của vật là
= 8 m/s ~~ 2/.5*2
- 4 m/s ;; 2 m/s ;; 0,008 m/s
> a = 4 m/s².
? Đồ thị gia tốc theo lực tác dụng lên một vật như hình. Khối lượng vật là
{{dt([("d","",[(0,0),(2,4)])],"F (N)","a (m/s²)",(0,2,.5),(0,5,1),diem="A:1.5,3")}}
= 0,5 kg ~~ 1.5/3
- 2 kg ;; 4,5 kg ;; 1 kg
> Điểm A: F = 1,5 N, a = 3 m/s².
? Khi ném một vật, vật chuyển động chậm dần. Hợp lực tác dụng lên vật
= ngược hướng với vận tốc
- cùng hướng với vận tốc ;; bằng 0 ;; vuông góc với vận tốc
> Gia tốc ngược chiều vận tốc.
? Tính chất nào <b>không</b> phải của khối lượng?
= Là đại lượng vectơ
- Luôn dương ;; Có tính cộng được ;; Đặc trưng cho mức quán tính
> Khối lượng là đại lượng vô hướng.
? Ô tô 1,2 tấn tăng tốc với a = 0,5 m/s². Hợp lực tác dụng lên ô tô là
= 600 N ~~ 1200*.5
- 2 400 N ;; 0,6 N ;; 6 000 N
> 1 200 · 0,5.
?ds Xét định luật 2 Newton.
+ Lực là nguyên nhân gây ra gia tốc. > a = F/m.
- Lực tác dụng càng lớn thì vận tốc của vật càng lớn. > Lực quyết định gia tốc chứ không trực tiếp quyết định vận tốc.
+ Cùng một lực, vật có khối lượng nhỏ thu gia tốc lớn hơn. > Tỉ lệ nghịch.
- Vật luôn chuyển động theo hướng của lực tác dụng. > Ví dụ khi phanh, lực ngược hướng chuyển động.
?ds Xe 800 kg đang đứng yên, chịu hợp lực 1 600 N không đổi.
+ Gia tốc của xe là 2 m/s². > 1 600 : 800.
+ Sau 5 s vận tốc là 10 m/s. > 2 · 5.
- Trong 5 s xe đi được 50 m. > ½ · 2 · 25 = 25 m. ~~ .5*2*25==50
+ Nếu chở thêm 800 kg thì gia tốc là 1 m/s². > 1 600 : 1 600.
?ds Hai vật chịu hai lực bằng nhau, vật 1 có a₁ = 2 m/s², vật 2 có a₂ = 6 m/s².
+ m₁ = 3m₂. > Khối lượng tỉ lệ nghịch với gia tốc.
- Vật 2 có mức quán tính lớn hơn. > Vật 1 có khối lượng lớn hơn.
+ Nếu ghép hai vật, chịu cùng lực đó thì gia tốc là 1,5 m/s². > 1/a = 1/2 + 1/6. ~~ 1/(1/2+1/6)==1.5 or gan(1/(1/2+1/6),1.5)
- Nếu ghép hai vật thì gia tốc là 8 m/s². > Khối lượng cộng lại nên gia tốc giảm.
?so Hợp lực 24 N tác dụng lên vật 6 kg. Tính gia tốc. | 4 | m/s²
> 24 : 6 = 4 m/s².
?so Vật 3 kg tăng tốc từ 2 m/s lên 8 m/s trong 4 s. Tính hợp lực. | 4.5 | N
> a = 1,5 m/s²; F = 4,5 N.
?tl Phát biểu định luật 2 Newton, viết biểu thức và nêu ý nghĩa của khối lượng trong định luật.
> Gia tốc của vật cùng hướng với lực tác dụng, độ lớn tỉ lệ thuận với lực và tỉ lệ nghịch với khối lượng: $\vec a = \dfrac{\vec F}{m}$ ($\vec F$ là hợp lực). Khối lượng đặc trưng cho mức quán tính: cùng lực, khối lượng lớn thì gia tốc nhỏ, vận tốc khó thay đổi.
?tl Lấy hai ví dụ trong đời sống cho thấy vật có khối lượng lớn hơn thì khó thay đổi vận tốc hơn.
> Đẩy xe máy từ nghỉ dễ hơn đẩy ô tô. Xe tải chở nặng cần quãng đường phanh dài hơn xe con chạy cùng tốc độ với cùng lực hãm; vì vậy xe tải bị giới hạn tốc độ thấp hơn.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Vật 2 kg chịu hai lực cùng phương ngược chiều 12 N và 4 N. Gia tốc của vật là
= 4 m/s² ~~ 8/2
- 8 m/s² ;; 6 m/s² ;; 2 m/s²
> Hợp lực 8 N.
? Vật 5 kg chịu hai lực vuông góc 30 N và 40 N. Gia tốc của vật là
= 10 m/s² ~~ 50/5
- 14 m/s² ;; 2 m/s² ;; 7 m/s²
> Hợp lực 50 N.
? Xe 1 500 kg đang chạy 20 m/s thì phanh với lực hãm 6 000 N. Quãng đường đến khi dừng là
= 50 m ~~ 400/8
- 100 m ;; 5 m ;; 25 m
> a = −4 m/s²; s = 400 : 8.
? Ô tô 1 000 kg chịu lực kéo 2 500 N và lực cản 500 N. Từ nghỉ, sau 6 s ô tô đạt vận tốc
= 12 m/s ~~ 2*6
- 15 m/s ;; 18 m/s ;; 3 m/s
> a = 2 m/s².
? Lực F truyền cho m₁ gia tốc 3 m/s², truyền cho m₂ gia tốc 6 m/s². Lực F truyền cho vật (m₁ + m₂) gia tốc
= 2 m/s² ~~ 1/(1/3+1/6)
- 9 m/s² ;; 4,5 m/s² ;; 3 m/s²
> 1/a = 1/3 + 1/6.
? Quả bóng 0,5 kg đang nằm yên, bị đá với lực 200 N trong 0,02 s, bay đi với tốc độ
= 8 m/s ~~ 200/.5*.02
- 4 m/s ;; 2 m/s ;; 80 m/s
> a = 400 m/s².
? Vật 4 kg chuyển động trên đường thẳng có đồ thị v – t như hình. Hợp lực tác dụng lên vật là
{{dt([("x","",[(0,2),(4,10)])],"t (s)","v (m/s)",(0,4,1),(0,12,2))}}
= 8 N ~~ 4*2
- 10 N ;; 2 N ;; 32 N
> a = (10 − 2) : 4 = 2 m/s².
? Vật 0,2 kg chuyển động từ nghỉ, đi được 1 m trong 1 s đầu dưới tác dụng của hợp lực không đổi. Hợp lực bằng
= 0,4 N ~~ .2*2
- 0,2 N ;; 0,1 N ;; 2 N
> a = 2 m/s².
? Cùng lực hãm, xe chở hàng có khối lượng gấp 1,5 lần xe không tải, chạy cùng tốc độ. Quãng đường phanh
= dài gấp 1,5 lần ~~ 1.5
- không đổi ;; ngắn hơn 1,5 lần ;; dài gấp 2,25 lần
> s = mv²/(2F).
? Dưới tác dụng của lực F, vật m có gia tốc a. Nếu F tăng gấp 2 và m giảm một nửa thì gia tốc là
= 4a
- a ;; 2a ;; a/4
> 2F : (m/2).
?ds Xe máy và người tổng khối lượng 150 kg, tăng tốc đều từ nghỉ đạt 36 km/h sau 5 s, lực cản 50 N.
+ Gia tốc của xe là 2 m/s². > 10 : 5.
+ Hợp lực tác dụng lên xe là 300 N. > 150 · 2.
- Lực kéo của động cơ là 300 N. > 300 + 50 = 350 N. ~~ 300+50==300
+ Quãng đường trong 5 s là 25 m. > ½ · 2 · 25.
?ds Một vật 2 kg đang chuyển động thẳng đều 6 m/s thì chịu lực 4 N ngược chiều chuyển động.
+ Gia tốc có độ lớn 2 m/s². > 4 : 2.
+ Vật dừng lại sau 3 s. > 6 : 2.
+ Nếu lực vẫn giữ nguyên sau khi dừng, vật chuyển động ngược lại. > Lực vẫn gây gia tốc.
- Quãng đường tới khi dừng là 18 m. > 36 : 4 = 9 m. ~~ 36/4==18
?so Xe 2 tấn đang chạy 54 km/h, hãm phanh và dừng sau 5 s. Tính độ lớn lực hãm. | 6000 | N
> a = 3 m/s²; F = 2 000 · 3 = 6 000 N.
?so Lực 45 N kéo vật từ nghỉ, sau 2 s đi được 6 m. Tính khối lượng vật (bỏ qua ma sát). | 15 | kg
> a = 3 m/s²; m = 45 : 3 = 15 kg.
?so Vật 1,5 kg chịu lực kéo ngang 9 N, lực ma sát trượt 3 N. Tính gia tốc. | 4 | m/s²
> (9 − 3) : 1,5 = 4 m/s².
?so Một lực làm vật 40 kg có gia tốc 0,6 m/s². Nếu lực đó là 60 N thì gia tốc là bao nhiêu? | 1.5 | m/s²
> 60 : 40 = 1,5 m/s².
?tl Một lực 30 N truyền cho xe đẩy không chở hàng gia tốc 1,5 m/s². Khi xe chở hàng, lực 30 N chỉ gây gia tốc 0,5 m/s². Tính khối lượng xe và khối lượng hàng (bỏ qua ma sát).
> Xe: m = 30 : 1,5 = 20 kg. Xe và hàng: 30 : 0,5 = 60 kg. Khối lượng hàng: 40 kg. ~~ 30/.5-30/1.5==40
?tl Mô tả thí nghiệm kiểm tra: a) a tỉ lệ thuận với F khi m không đổi; b) a tỉ lệ nghịch với m khi F không đổi.
> Dùng xe trên đệm khí, kéo bằng quả nặng qua ròng rọc, đo gia tốc bằng cổng quang điện.<br>a) Giữ tổng khối lượng hệ không đổi bằng cách chuyển dần quả nặng từ xe sang móc treo để tăng F; vẽ đồ thị a – F, được đường thẳng qua gốc.<br>b) Giữ nguyên quả nặng ở móc (F không đổi), thêm gia trọng lên xe; vẽ đồ thị a theo 1/m, được đường thẳng qua gốc.
# nc | Bài tập vận dụng | Nâng cao | 30
? Vật 1 kg đang chuyển động 4 m/s theo hướng đông thì chịu lực 3 N hướng bắc trong 1 s. Tốc độ sau đó là
= 5 m/s ~~ hypot(4,3)
- 7 m/s ;; 1 m/s ;; 4 m/s
> Vận tốc hướng bắc tăng 3 m/s.
? Viên đạn 10 g bay 400 m/s xuyên vào gỗ sâu 20 cm thì dừng. Lực cản trung bình của gỗ là
= 4 000 N ~~ .01*160000/.4
- 400 N ;; 8 000 N ;; 40 N
> a = 400² : 0,4 = 400 000 m/s².
? Xe A khối lượng m₁ va vào xe B đang đứng yên. Trong thời gian va chạm, gia tốc xe A là −2 m/s² và xe B là 5 m/s², hai lực tác dụng cùng độ lớn. Tỉ số m₁ : m₂ là
= 2,5 ~~ 5/2
- 0,4 ;; 10 ;; 1
> m₁ · 2 = m₂ · 5.
? Hai lực không đổi F₁, F₂ lần lượt làm vận tốc cùng một vật tăng từ 0 đến 2 m/s trong 1 s và từ 0 đến 3 m/s trong 2 s. Tỉ số F₁ : F₂ là
= 1,33 ~~ 2/1.5
- 0,67 ;; 0,75 ;; 1,5
> a₁ = 2; a₂ = 1,5 m/s².
?ds Tên lửa mô hình 0,5 kg, lực đẩy 20 N thẳng đứng lên trong 2 s, trọng lượng 5 N, bỏ qua sức cản không khí và sự giảm khối lượng, g = 10 m/s².
+ Hợp lực khi động cơ hoạt động là 15 N. > 20 − 5.
+ Gia tốc là 30 m/s². > 15 : 0,5.
+ Sau 2 s tên lửa ở độ cao 60 m. > ½ · 30 · 4.
- Khi tắt động cơ, tên lửa rơi xuống ngay. > Vẫn bay lên chậm dần do đang có vận tốc 60 m/s.
?so Vật 2 kg chịu hai lực 10 N hợp nhau góc 120°. Tính gia tốc. | 5 | m/s²
> Hợp lực 10 N; a = 5 m/s².
?so Xe chở cát khối lượng 400 kg chịu lực kéo không đổi, a = 0,6 m/s². Khi đổ thêm cát, a còn 0,4 m/s². Tính khối lượng cát thêm. | 200 | kg
> F = 240 N; 240 : 0,4 = 600 kg; thêm 200 kg.
?tl Người ngồi xe máy có và không đội mũ bảo hiểm, đầu (5 kg) đang chuyển động 6 m/s đập vào vật cứng. Có mũ, quãng đường dừng 3 cm; không mũ, 0,3 cm. So sánh lực trung bình lên đầu.
> a = v²/(2s). Có mũ: a = 36 : 0,06 = 600 m/s², F = 3 000 N. Không mũ: a = 6 000 m/s², F = 30 000 N, lớn gấp 10 lần. Lớp xốp của mũ kéo dài quãng đường dừng nên giảm lực. ~~ gan(36/.06*5,3000)
?tl Phi hành gia trong trạm vũ trụ không dùng cân thông thường được. Đề xuất cách đo khối lượng dựa vào định luật 2 Newton.
> Tác dụng một lực đã biết F (ví dụ lực lò xo hoặc động cơ không đổi) lên phi hành gia ngồi trên ghế trượt, đo gia tốc a qua quãng đường và thời gian, suy ra m = F/a (trừ khối lượng ghế). Cách này không cần trọng lực.
""")
