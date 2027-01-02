from ly10 import bai
B = bai(19, "Lực cản và lực nâng", "🪂", """
🪂 | Lực cản của chất lưu | Chống lại chuyển động của vật trong nước, không khí
🚴 | Yếu tố ảnh hưởng | Hình dạng và tốc độ của vật
🛩️ | Lực nâng của chất lưu | Giữ máy bay, khí cầu, chuồn chuồn không rơi
🌧️ | Rơi trong không khí | Nhanh dần rồi rơi đều
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Lực cản của chất lưu
! chất lưu là tên gọi chung của chất lỏng và chất khí. Vật chuyển động trong chất lưu luôn chịu lực cản của chất lưu.
: a) Lực cản của chất lưu có tác dụng như [[lực ma sát|trọng lực|lực đẩy]], luôn [[ngược chiều|cùng chiều|vuông góc]] với chuyển động của vật.
: b) Thả tờ giấy phẳng và tờ giấy vo tròn cùng loại: tờ phẳng rơi [[chậm hơn|nhanh hơn]], chứng tỏ lực cản phụ thuộc [[hình dạng của vật|màu sắc của vật|khối lượng của vật]].
: c) Đạp xe càng nhanh, gió tạt vào người càng mạnh, chứng tỏ lực cản [[tăng theo tốc độ|giảm theo tốc độ|không phụ thuộc tốc độ]].
@ Hoạt động 2. Giảm hay tăng lực cản?
% Giảm lực cản | Tăng lực cản
* Ô tô, máy bay có dạng thon dài (dạng khí động học) :: Giảm lực cản
* Vận động viên đua xe đạp cúi thấp người :: Giảm lực cản
* Mở dù khi nhảy dù :: Tăng lực cản
* Mũi tàu thủy làm nhọn :: Giảm lực cản
* Máy bay bật dù hãm khi hạ cánh :: Tăng lực cản
@ Hoạt động 3. Vật rơi trong không khí
{{dt([("x","",cong(lambda t:5*(1-2.718**(-t/1.2)),0,8))],"t (s)","v (m/s)",(0,8,2),(0,6,1))}}
: a) Lúc mới rơi, trọng lực [[lớn hơn|nhỏ hơn|bằng]] lực cản nên vật chuyển động [[nhanh dần|chậm dần|đều]].
: b) Tốc độ tăng thì lực cản [[tăng|giảm|không đổi]]. Khi lực cản cân bằng với trọng lực, vật rơi [[đều|nhanh dần|chậm dần]].
: c) Trên đồ thị, tốc độ rơi đều khoảng [[5 m/s|8 m/s|1 m/s]].
@ Hoạt động 4. Lực nâng của chất lưu
: a) Khí cầu lơ lửng, máy bay bay ngang được trên không là nhờ [[lực nâng của không khí|lực hút của Mặt Trời|lực ma sát nghỉ]].
: b) Khi máy bay bay ngang với tốc độ không đổi, lực nâng có độ lớn [[bằng trọng lượng của máy bay|lớn hơn trọng lượng|nhỏ hơn trọng lượng]].
: c) Lực đẩy Archimedes của nước lên con tàu cũng là [[lực nâng|lực cản|lực ma sát]].
@@ II. Luyện tập
@ Bài 1. Máy bay bay ngang
Máy bay có tổng khối lượng 300 tấn bay ngang với tốc độ không đổi, g = 10 m/s².
: a) Lực nâng của không khí lên máy bay là [[3 · 10⁶ N|3 · 10³ N|3 · 10⁵ N]]. ~~ 300e3*10==3e6
: b) Lực đẩy của động cơ 2 · 10⁵ N thì lực cản của không khí là [[2 · 10⁵ N|3 · 10⁶ N|0 N]].
@w Bài 2. Trình bày lời giải
Giọt mưa khối lượng 4 mg rơi đều gần mặt đất. Tính lực cản của không khí lên giọt mưa, g = 10 m/s². Vì sao giọt mưa không rơi nhanh dần mãi?
> Rơi đều: lực cản bằng trọng lượng F = mg = 4 · 10⁻⁶ · 10 = 4 · 10⁻⁵ N.<br>Khi tốc độ tăng, lực cản không khí tăng. Đến lúc lực cản cân bằng với trọng lực thì hợp lực bằng 0, giọt mưa rơi với tốc độ không đổi. ~~ gan(4e-6*10,4e-5)
@@ III. Vận dụng
@w Bài 3. So sánh lực cản và lực nâng
So sánh tác dụng của lực cản và lực nâng lên một vật chuyển động trong không khí. Lấy ví dụ với máy bay giấy.
> Lực cản ngược chiều chuyển động, làm vật chậm lại. Lực nâng có chiều hướng lên, giữ vật không rơi hoặc rơi chậm. Máy bay giấy: sau khi phóng, lực cản làm nó chậm dần; cánh phẳng rộng tạo lực nâng giúp nó lượn lâu hơn tờ giấy vo tròn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Lực cản của chất lưu tác dụng lên vật có chiều
= ngược với chiều chuyển động của vật
- cùng chiều chuyển động ;; luôn hướng lên ;; luôn hướng xuống
> Cản trở chuyển động.
? Độ lớn lực cản của chất lưu phụ thuộc vào
= hình dạng và tốc độ của vật
- chỉ khối lượng của vật ;; màu sắc của vật ;; nhiệt độ của vật
> Ngoài ra còn phụ thuộc loại chất lưu, kích thước vật.
? Cùng đi trong nước và trong không khí với tốc độ như nhau, lực cản của nước so với không khí
= lớn hơn nhiều
- nhỏ hơn ;; bằng nhau ;; bằng 0
> Vì thế lội nước khó hơn đi trên bờ.
? Máy bay, ô tô đua được thiết kế dạng khí động học để
= giảm lực cản của không khí
- tăng lực cản ;; tăng trọng lượng ;; giảm trọng lực
> Tiết kiệm nhiên liệu, chạy nhanh hơn.
? Khi vận động viên nhảy dù mở dù, lực cản không khí
= tăng mạnh
- giảm ;; không đổi ;; bằng 0
> Diện tích cản gió lớn.
? Lực giữ khinh khí cầu lơ lửng trên không là
= lực nâng của không khí
- lực cản của không khí ;; trọng lực ;; lực căng của dây
> Cân bằng với trọng lực của khí cầu.
? Máy bay bay ngang với tốc độ không đổi, lực nâng
= bằng trọng lượng máy bay
- lớn hơn trọng lượng máy bay ;; nhỏ hơn trọng lượng máy bay ;; bằng lực đẩy của động cơ
> Hợp lực theo phương thẳng đứng bằng 0.
? Chuồn chuồn bay lượn mà không rơi vì có
= lực nâng của không khí
- lực ma sát nghỉ ;; lực căng ;; lực hút của Mặt Trời
> Cánh tác dụng lên không khí, không khí nâng chuồn chuồn.
? Vật rơi trong không khí sau một thời gian đủ dài sẽ
= rơi với tốc độ không đổi
- rơi nhanh dần mãi ;; dừng lại trên không ;; rơi chậm dần rồi bay lên
> Khi lực cản cân bằng với trọng lực.
? Cá có thân hình thon, đầu nhọn giúp
= giảm lực cản của nước
- tăng lực cản của nước ;; tăng trọng lượng ;; giảm lực đẩy của nước
> Dạng thủy động học.
? Trường hợp nào người ta lợi dụng lực cản của không khí?
= Thả dù cứu trợ hàng hóa
- Đua xe đạp ;; Phóng tên lửa ;; Chạy nước rút
> Dù làm hàng rơi chậm.
? Lực nâng và trọng lực của khí cầu đang bay lên nhanh dần có quan hệ
= lực nâng lớn hơn trọng lực
- lực nâng bằng trọng lực ;; lực nâng nhỏ hơn trọng lực ;; không có lực nâng
> Hợp lực hướng lên.
? Nhóm chất lưu gồm
= chất lỏng và chất khí
- chất rắn và chất lỏng ;; chỉ chất lỏng ;; chỉ chất khí
> Đều có thể chảy.
? Ô tô chạy đều, lực đẩy về phía trước là 900 N. Tổng lực cản là
= 900 N ~~ 900
- 0 N ;; lớn hơn 900 N ;; 450 N
> Hai lực cân bằng.
? Hai ô tô cùng kích thước chạy cùng tốc độ: xe A thân thấp, mui cong thoải; xe B thân vuông, kính trước dựng đứng. Lực cản của không khí lên
= xe A nhỏ hơn
- xe B nhỏ hơn ;; hai xe bằng nhau ;; xe A bằng 0
> Dạng thon giúp luồng khí đi qua dễ dàng.
?ds Xét lực cản và lực nâng của chất lưu.
+ Lực cản xuất hiện khi vật chuyển động trong chất lưu. > Và ngược chiều chuyển động.
- Lực nâng luôn ngược chiều chuyển động. > Lực nâng hướng lên.
+ Lực đẩy Archimedes là một ví dụ về lực nâng. > Giữ tàu, khí cầu.
- Chạy càng nhanh lực cản không khí càng giảm. > Lực cản tăng.
?ds Người nhảy dù tổng trọng lượng 800 N.
+ Khi rơi đều, lực cản tổng cộng bằng 800 N. > Hợp lực bằng 0.
+ Ngay sau khi mở dù, lực cản lớn hơn 800 N nên người rơi chậm dần. > Hợp lực hướng lên.
- Ngay sau khi mở dù, người bay ngược lên trên. > Vẫn đi xuống nhưng chậm lại.
+ Nhờ mở dù, tốc độ chạm đất nhỏ, an toàn. > Khoảng vài m/s.
?ds Tàu ngầm đang đi ngang thẳng đều dưới nước.
+ Lực đẩy của chân vịt cân bằng với lực cản của nước. > Theo phương ngang.
+ Lực nâng của nước cân bằng với trọng lực của tàu. > Theo phương thẳng đứng.
- Lực cản của nước bằng 0 vì tàu chạy đều. > Lực cản khác 0.
- Muốn chạy nhanh hơn chỉ cần giữ nguyên lực đẩy. > Lực cản tăng theo tốc độ, cần lực đẩy lớn hơn.
?so Máy bay 60 tấn bay ngang, tốc độ không đổi, g = 10 m/s². Tính lực nâng theo kN. | 600 | kN
> 60 000 · 10 = 600 000 N = 600 kN.
?so Viên bi 20 g rơi đều trong dầu, g = 10 m/s², bỏ qua lực đẩy Archimedes. Tính lực cản. | .2 | N
> 0,02 · 10 = 0,2 N.
?tl Nêu hai yếu tố ảnh hưởng tới lực cản của không khí và cách kiểm tra từng yếu tố.
> Hình dạng: thả hai tờ giấy giống nhau, một tờ vo tròn, từ cùng độ cao, tờ vo rơi nhanh hơn. Tốc độ: gắn tờ bìa lên xe, đẩy xe với tốc độ khác nhau, hoặc đưa tay ra ngoài khi đi xe (người ngồi sau, an toàn), cảm nhận lực cản tăng theo tốc độ.
?tl Kể hai ví dụ về lực nâng của không khí và một ví dụ về lực nâng của nước.
> Không khí: lực nâng lên cánh máy bay, diều, khinh khí cầu, chuồn chuồn. Nước: lực nâng con tàu nổi trên mặt nước, nâng người khi bơi.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Đồ thị tốc độ của một vật rơi trong không khí theo thời gian như hình. Trong khoảng nào lực cản cân bằng trọng lực?
{{dt([("x","",[(0,0),(1,8),(2,13),(3,16),(4,17.5),(5,18),(8,18)])],"t (s)","v (m/s)",(0,8,1),(0,20,4))}}
= Từ 5 s đến 8 s
- Từ 0 đến 1 s ;; Từ 1 s đến 3 s ;; Từ 3 s đến 5 s
> Tốc độ không đổi.
? Trong đồ thị trên, gia tốc của vật trong 5 s đầu
= giảm dần về 0
- không đổi ;; tăng dần ;; bằng 9,8 m/s²
> Độ dốc giảm dần.
? Vật 0,5 kg rơi trong không khí, tại một lúc lực cản bằng 2 N, g = 10 m/s². Gia tốc của vật lúc đó là
= 6 m/s² ~~ 3/.5
- 10 m/s² ;; 4 m/s² ;; 14 m/s²
> (5 − 2) : 0,5.
? Ô tô 1 000 kg, lực kéo 1 800 N, tổng lực cản 600 N. Gia tốc là
= 1,2 m/s² ~~ 1200/1000
- 1,8 m/s² ;; 0,6 m/s² ;; 2,4 m/s²
> 1 200 : 1 000.
? Khí cầu tổng khối lượng 400 kg đang bay lên nhanh dần với a = 0,5 m/s², g = 10 m/s², bỏ qua lực cản. Lực nâng là
= 4 200 N ~~ 400*10.5
- 4 000 N ;; 3 800 N ;; 200 N
> F − P = ma.
? Khi máy bay bay ngang tăng tốc, quan hệ giữa các lực là
= lực đẩy lớn hơn lực cản, lực nâng bằng trọng lực
- lực đẩy bằng lực cản, lực nâng lớn hơn trọng lực ;; lực đẩy bằng lực nâng ;; lực cản bằng trọng lực
> Chỉ tăng tốc theo phương ngang.
? Hai viên bi cùng kích thước, bi sắt nặng hơn bi nhựa, rơi trong không khí từ rất cao. Tốc độ rơi đều cuối cùng của bi sắt
= lớn hơn bi nhựa
- nhỏ hơn bi nhựa ;; bằng bi nhựa ;; bằng 0
> Cần lực cản lớn hơn để cân bằng với trọng lực lớn hơn.
? Người đi xe đạp cúi thấp người khi gió ngược vì
= giảm diện tích cản gió nên giảm lực cản
- tăng trọng lượng ;; tăng ma sát với đường ;; tăng lực nâng
> Hình dạng ảnh hưởng đến lực cản.
? Chiếc thuyền chạy thẳng đều, lực đẩy động cơ 2 000 N. Tăng lực đẩy lên 2 600 N, ngay lúc đó thuyền 1 200 kg có gia tốc
= 0,5 m/s² ~~ 600/1200
- 2,2 m/s² ;; 1,7 m/s² ;; 0 m/s²
> Lúc đó lực cản vẫn là 2 000 N.
? Sau khi tăng lực đẩy như câu trên, về sau thuyền sẽ
= đạt tốc độ không đổi lớn hơn trước
- nhanh dần mãi ;; trở lại tốc độ cũ ;; dừng lại
> Lực cản tăng theo tốc độ đến khi bằng 2 600 N.
?ds Người nhảy dù rời máy bay, rơi 60 s trước khi mở dù, tốc độ tối đa đạt được khoảng 55 m/s; sau khi mở dù, rơi đều 5 m/s. Tổng trọng lượng 850 N.
+ Ở tốc độ 55 m/s lực cản là 850 N. > Rơi đều.
- Ở tốc độ 5 m/s (đã mở dù) lực cản nhỏ hơn 850 N. > Cũng rơi đều nên bằng 850 N.
+ Dù làm lực cản ở cùng tốc độ lớn hơn nhiều. > Nên cân bằng ở tốc độ nhỏ hơn.
- Nếu không có không khí thì tốc độ sau 60 s vẫn là 55 m/s. > Sẽ khoảng 590 m/s. ~~ gan(9.8*60,55)
?ds Khí cầu có trọng lượng 3 000 N, lực nâng của không khí 3 000 N.
+ Khí cầu có thể đang lơ lửng đứng yên. > Hợp lực bằng 0.
+ Nếu bỏ bớt 10 kg hàng, khí cầu bay lên. > Trọng lực giảm.
- Nếu bỏ bớt 10 kg hàng, gia tốc ban đầu lớn hơn 1 m/s². > 100 : 290 ≈ 0,34 m/s² (g = 10 m/s²). ~~ 100/290>1
+ Muốn hạ xuống, có thể giảm nhiệt độ khí trong khí cầu hoặc xả bớt khí nóng. > Lực nâng giảm so với trọng lượng.
?so Máy bay mô hình 2 kg bay ngang đều, g = 9,8 m/s². Tính lực nâng. | 19.6 | N
> 2 · 9,8 = 19,6 N.
?so Xe 900 kg chạy trên đường ngang, lực kéo 1 500 N, gia tốc 1 m/s². Tính tổng lực cản. | 600 | N
> 1 500 − 900 = 600 N.
?so Viên bi 0,1 kg rơi trong nước, lực đẩy Archimedes 0,4 N, lực cản 0,35 N, g = 10 m/s². Tính gia tốc. | 2.5 | m/s²
> (1 − 0,4 − 0,35) : 0,1 = 2,5 m/s².
?so Hàng cứu trợ 50 kg cùng dù 5 kg rơi đều, g = 10 m/s². Tính lực cản của không khí lên hệ. | 550 | N
> 55 · 10 = 550 N.
?tl Mô tả chuyển động của người nhảy dù từ lúc rời máy bay đến khi chạm đất, giải thích bằng lực.
> Mới rời máy bay: tốc độ nhỏ, lực cản nhỏ, người rơi nhanh dần. Tốc độ tăng, lực cản tăng, gia tốc giảm, đến khi lực cản bằng trọng lượng thì rơi đều với tốc độ lớn. Mở dù: lực cản tăng vọt lớn hơn trọng lượng, người chậm dần; khi tốc độ giảm, lực cản giảm về bằng trọng lượng, người và dù rơi đều với tốc độ nhỏ đến khi chạm đất.
?tl Thiết kế thí nghiệm tìm hiểu lực cản của nước phụ thuộc hình dạng vật.
> Lấy cùng lượng đất nặn nặn thành khối cầu, khối lập phương, khối thon dài, miếng dẹt. Thả từng vật vào ống nước cao, bấm thời gian rơi qua cùng quãng đường. Vật rơi lâu hơn chịu lực cản lớn hơn. Giữ nguyên khối lượng, độ cao thả, loại nước; đo nhiều lần.
# nc | Bài tập vận dụng | Nâng cao | 30
? Ở tốc độ nhất định, lực cản không khí lên ô tô tỉ lệ với bình phương tốc độ. Khi tốc độ tăng từ 60 lên 90 km/h, lực cản tăng
= 2,25 lần ~~ 1.5**2
- 1,5 lần ;; 3 lần ;; 1,22 lần
> (90/60)².
? Giọt nước rơi đều với tốc độ 6 m/s, lực cản tỉ lệ với bình phương tốc độ. Khi giọt nước mới đạt 3 m/s, gia tốc của nó (g = 10 m/s²) là
= 7,5 m/s² ~~ 10*(1-.25)
- 5 m/s² ;; 2,5 m/s² ;; 10 m/s²
> Lực cản bằng 1/4 trọng lượng.
? Với giọt nước trên, ở tốc độ nào thì gia tốc bằng g/2?
= 4,24 m/s ~~ 6/sqrt(2)
- 3 m/s ;; 4,5 m/s ;; 6 m/s
> (v/6)² = 1/2.
? Ném thẳng đứng lên quả bóng nhẹ trong không khí. So thời gian đi lên và đi xuống về chỗ ném:
= thời gian đi lên ngắn hơn
- thời gian đi lên dài hơn ;; bằng nhau ;; tùy khối lượng
> Khi lên gia tốc lớn hơn g, khi xuống nhỏ hơn g.
?ds Một quả bóng bay 2 g, lực nâng của không khí 0,03 N, g = 10 m/s².
+ Trọng lượng quả bóng là 0,02 N. > 0,002 · 10. ~~ gan(.002*10,.02)
+ Khi thả ra, bóng bay lên. > Lực nâng lớn hơn trọng lượng.
+ Gia tốc ban đầu là 5 m/s². > 0,01 : 0,002. ~~ gan(.01/.002,5)
- Bóng sẽ bay nhanh dần mãi với gia tốc này. > Lực cản tăng theo tốc độ nên gia tốc giảm.
?so Người và xe đạp tổng 80 kg thả trôi xuống dốc nghiêng có sin α = 0,05, đạt tốc độ không đổi. Tính tổng lực cản, g = 10 m/s². | 40 | N
> P sin α = 800 · 0,05 = 40 N.
?so Lực cản lên ca nô tỉ lệ với bình phương tốc độ; ở 10 m/s lực cản 2 000 N. Muốn chạy đều 12 m/s thì lực đẩy bao nhiêu N? | 2880 | N
> 2 000 · 1,44 = 2 880 N.
?tl Vì sao xe tải thùng vuông thường gắn tấm chắn gió cong trên nóc cabin?
> Tấm cong dẫn luồng không khí đi lên trên thùng xe, tránh để gió đập thẳng vào mặt trước thùng vuông. Hình dạng thon hơn làm giảm lực cản, nhất là ở tốc độ cao, nhờ đó tiết kiệm nhiên liệu.
?tl Dự án: làm dù giấy cho "quả trứng rơi an toàn" từ tầng 2. Nêu các biến có thể thay đổi, cách đo và dự đoán.
> Biến: diện tích dù, vật liệu, chiều dài dây, khối lượng hộp trứng. Đo: thời gian rơi trên đoạn cuối để tính tốc độ rơi đều, kết quả trứng vỡ hay không. Dự đoán: dù rộng hơn, hộp nhẹ hơn thì tốc độ rơi đều nhỏ hơn, trứng an toàn hơn. Mỗi lần chỉ đổi một biến; lót xốp quanh trứng; bảo đảm không có người phía dưới.
""")
