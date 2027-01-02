from ly10 import bai
B = bai(29, "Định luật bảo toàn động lượng", "💥", """
🔒 | Hệ kín | Không có ngoại lực hoặc ngoại lực cân bằng
♾️ | Định luật bảo toàn động lượng | Động lượng toàn phần của hệ kín không đổi
💥 | Va chạm mềm, va chạm đàn hồi | Động năng có bảo toàn không?
🚀 | Chuyển động bằng phản lực | Súng giật, tên lửa, mực bơi
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Hệ kín
: a) Một hệ nhiều vật được gọi là hệ kín khi [[không có ngoại lực tác dụng lên hệ hoặc các ngoại lực cân bằng nhau|các vật trong hệ đứng yên|các vật trong hệ không tương tác nhau]].
: b) Trong hệ kín, các vật chỉ tương tác với nhau bằng [[nội lực|ngoại lực|trọng lực]].
: c) Trong vụ nổ, va chạm xảy ra rất nhanh, nội lực [[rất lớn so với ngoại lực|rất nhỏ so với ngoại lực]] nên có thể coi hệ là [[gần đúng kín|không kín]].
@ Hoạt động 2. Định luật bảo toàn động lượng
Hai vật m₁, m₂ va chạm trên mặt phẳng nhẵn.
: a) Theo định luật 3 Newton, lực hai vật tác dụng lên nhau [[cùng độ lớn, ngược chiều|cùng độ lớn, cùng chiều|khác độ lớn]] nên xung lượng của chúng [[đối nhau|bằng nhau]].
: b) Suy ra độ biến thiên động lượng của hai vật thỏa mãn $\Delta\vec p_1 =$ [[−Δp₂|Δp₂|0]] (dạng vectơ), động lượng toàn phần [[không đổi|tăng|giảm]].
! động lượng toàn phần của hệ kín là một đại lượng bảo toàn: $\vec p_1 + \vec p_2 = \vec p_1' + \vec p_2'$.
@ Hoạt động 3. Hai loại va chạm
% Va chạm mềm | Va chạm đàn hồi | Cả hai loại
* Sau va chạm hai vật dính vào nhau, chuyển động cùng vận tốc :: Va chạm mềm
* Động lượng của hệ được bảo toàn :: Cả hai loại
* Động năng của hệ được bảo toàn :: Va chạm đàn hồi
* Động năng của hệ giảm, chuyển một phần thành nhiệt :: Va chạm mềm
* Viên đạn găm vào khối gỗ :: Va chạm mềm
* Hai viên bi thép va chạm rồi nảy ra (gần đúng) :: Va chạm đàn hồi
@ Hoạt động 4. Chuyển động bằng phản lực
: a) Hệ súng và đạn ban đầu đứng yên nên động lượng toàn phần bằng [[0|mv|2mv]].
: b) Khi đạn bay ra phía trước, súng bị giật [[lùi lại|tiến lên|đứng yên]] để động lượng toàn phần [[vẫn bằng 0|khác 0]].
: c) Tên lửa bay lên được nhờ [[phụt khí ra phía sau|cánh quạt đẩy không khí|lực đẩy của không khí]], vì vậy tên lửa [[bay được|không bay được]] trong chân không.
@@ II. Luyện tập
@ Bài 1. Va chạm mềm
{{hai_xe("2 kg","1 kg","3 m/s","")}}Xe 2 kg chạy 3 m/s đến móc vào xe 1 kg đang đứng yên rồi cả hai cùng chuyển động, bỏ qua ma sát.
: a) Động lượng của hệ trước va chạm là [[6 kg·m/s|9 kg·m/s|3 kg·m/s]].
: b) Tốc độ chung sau va chạm là [[2 m/s|3 m/s|1 m/s]]. ~~ 2*3/3==2
: c) Động năng của hệ giảm [[3 J|6 J|0 J]]. ~~ .5*2*9-.5*3*4==3
@w Bài 2. Trình bày lời giải
Khẩu súng 4 kg bắn viên đạn 10 g theo phương ngang với tốc độ 800 m/s. Tính tốc độ giật lùi của súng.
> Hệ súng và đạn trước khi bắn đứng yên, động lượng bằng 0. Theo phương ngang động lượng bảo toàn: $m\vec v + M\vec V = \vec 0$.<br>V = mv/M = 0,01 · 800 : 4 = 2 m/s, súng giật ngược hướng bay của đạn. ~~ gan(.01*800/4,2)
@@ III. Vận dụng
@w Bài 3. Nhảy khỏi thuyền
Khi nhảy từ một chiếc thuyền nhỏ lên bờ, vì sao thuyền bị đẩy lùi ra xa? Làm thế nào để lên bờ an toàn?
> Hệ người và thuyền ban đầu đứng yên, động lượng bằng 0; bỏ qua lực cản của nước thì động lượng theo phương ngang bảo toàn. Người nhảy về phía bờ thì thuyền phải có động lượng ngược lại, tức bị đẩy lùi. Thuyền càng nhẹ càng lùi nhanh, người dễ hụt chân. Cần buộc thuyền vào bờ hoặc có người giữ, bước từ từ thay vì nhảy mạnh.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Hệ nào sau đây là hệ kín?
= Hai viên bi va chạm trên mặt phẳng ngang nhẵn
- Một vật rơi tự do ;; Xe chịu lực kéo của động cơ đang tăng tốc ;; Hai vật trượt trên mặt sàn rất nhám
> Trọng lực và phản lực cân bằng nhau, không có ma sát.
? Định luật bảo toàn động lượng áp dụng cho
= hệ kín
- mọi hệ vật ;; chỉ hệ gồm hai vật ;; chỉ vật đứng yên
> Hệ không chịu ngoại lực hoặc ngoại lực cân bằng.
? Biểu thức định luật bảo toàn động lượng cho hệ kín hai vật là
= $m_1\vec v_1 + m_2\vec v_2 = m_1\vec v_1' + m_2\vec v_2'$
- $m_1 v_1^2 + m_2 v_2^2 = 0$ ;; $m_1\vec v_1 = m_2\vec v_2$ ;; $\vec v_1 + \vec v_2 = \vec v_1' + \vec v_2'$
> Tổng vectơ động lượng trước bằng sau.
? Trong va chạm mềm của hệ kín
= động lượng bảo toàn, động năng không bảo toàn
- động năng bảo toàn, động lượng không bảo toàn ;; cả hai đều bảo toàn ;; cả hai đều không bảo toàn
> Một phần động năng chuyển thành nhiệt.
? Trong va chạm đàn hồi của hệ kín
= cả động lượng và động năng đều bảo toàn
- chỉ động lượng bảo toàn ;; chỉ động năng bảo toàn ;; hai vật dính vào nhau
> Đặc điểm của va chạm đàn hồi.
? Chuyển động nào dựa trên nguyên tắc phản lực?
= Chuyển động của tên lửa
- Chuyển động của con lắc ;; Chuyển động của vật rơi ;; Chuyển động của khinh khí cầu đang lơ lửng
> Tên lửa phụt khí ra sau, nhận động lượng về phía trước.
? Khi bắn súng, súng giật lùi vì
= động lượng của hệ súng và đạn bảo toàn
- trọng lực của súng lớn ;; cơ năng của hệ bảo toàn ;; đạn có khối lượng rất nhỏ
> Tổng động lượng trước bằng 0 nên sau cũng bằng 0.
? Xe 3 kg chạy 4 m/s đến dính vào xe 1 kg đứng yên. Tốc độ chung là
= 3 m/s ~~ 12/4
- 4 m/s ;; 1 m/s ;; 12 m/s
> 3 · 4 = (3 + 1)v.
? Hai vật cùng khối lượng chuyển động ngược chiều với cùng tốc độ. Động lượng toàn phần của hệ bằng
= 0
- 2mv ;; mv ;; ½mv
> Hai vectơ động lượng đối nhau.
? Loài vật nào di chuyển bằng phản lực?
= Mực
- Cá chép ;; Cua ;; Chim sẻ
> Mực hút nước vào khoang rồi phụt mạnh ra ngoài.
? Khi người đứng trên xe trượt ném một vật nặng về phía trước thì xe
= chuyển động lùi về sau
- chuyển động về phía trước ;; đứng yên ;; nảy lên trên
> Động lượng toàn phần vẫn bằng 0 (bỏ qua ma sát).
? Viên đạn đang bay nổ thành nhiều mảnh. Ngay trước và ngay sau khi nổ, đại lượng nào của hệ gần như không đổi?
= Động lượng toàn phần
- Động năng toàn phần ;; Tốc độ của từng mảnh ;; Cơ năng của hệ
> Nội lực rất lớn so với trọng lực.
? Nội lực trong hệ kín
= không làm thay đổi động lượng toàn phần của hệ
- làm động lượng toàn phần tăng ;; làm động lượng toàn phần giảm ;; luôn bằng 0
> Các nội lực xuất hiện từng cặp đối nhau.
? Đơn vị của động lượng toàn phần của hệ là
= kg·m/s
- J ;; N ;; kg·m²/s²
> Tổng của các động lượng.
? Súng 5 kg bắn đạn 20 g với tốc độ 500 m/s. Tốc độ giật của súng là
= 2 m/s ~~ .02*500/5
- 10 m/s ;; 0,2 m/s ;; 5 m/s
> V = 0,02 · 500 : 5 = 2.
?ds Xét định luật bảo toàn động lượng.
- Động lượng của mỗi vật trong hệ kín luôn không đổi. > Chỉ động lượng toàn phần không đổi.
+ Động lượng bảo toàn cả về độ lớn lẫn hướng. > Là đại lượng vectơ.
+ Có thể áp dụng gần đúng cho hệ khi nổ trong không khí. > Nội lực rất lớn, thời gian rất ngắn.
- Định luật chỉ đúng khi hai vật chuyển động trên cùng một đường thẳng. > Đúng cho mọi hướng.
?ds Xe A (m = 1 kg, tốc độ 6 m/s) đến dính vào xe B (m = 2 kg) đang đứng yên trên đường nhẵn.
+ Động lượng của hệ sau va chạm là 6 kg·m/s. > Bằng trước va chạm. ~~ 1*6==6
+ Tốc độ chung là 2 m/s. > 6 : 3. ~~ 6/3==2
- Động năng của hệ sau va chạm là 18 J. > ½ · 3 · 4 = 6 J. ~~ .5*3*4==18
+ 12 J động năng đã chuyển thành dạng năng lượng khác. > 18 − 6. ~~ 18-6==12
?ds Xét chuyển động bằng phản lực.
+ Quả bóng bay bị tuột miệng bay đi nhờ phụt khí ra phía sau. > Nguyên tắc phản lực.
- Tên lửa cần không khí ở ngoài để đẩy vào mới chuyển động được. > Trong chân không tên lửa vẫn bay.
+ Khí phụt ra càng nhanh thì tên lửa nhận động lượng càng lớn (cùng khối lượng khí). > p = mv.
- Chân vịt tàu thủy hoạt động theo nguyên tắc phản lực giống hệt tên lửa vì mang theo nước trong tàu. > Chân vịt đẩy nước ở bên ngoài, tàu không mang theo nước để phụt ra.
?so Toa xe 20 tấn chạy 1,5 m/s móc vào toa xe 10 tấn đứng yên. Tính tốc độ chung. | 20*1.5/30 | m/s
> v = 20 · 1,5 : 30 = 1 m/s.
?so Người 50 kg nhảy khỏi thuyền 200 kg đang đứng yên với tốc độ 2 m/s theo phương ngang so với bờ. Tính tốc độ lùi của thuyền (bỏ qua cản). | 50*2/200 | m/s
> V = 50 · 2 : 200 = 0,5 m/s.
?tl Phát biểu định luật bảo toàn động lượng. Nêu điều kiện áp dụng.
> Động lượng toàn phần của hệ kín là một đại lượng bảo toàn. Điều kiện: hệ không chịu ngoại lực, hoặc các ngoại lực cân bằng; gần đúng khi nội lực rất lớn so với ngoại lực (va chạm, nổ). Nếu theo một phương tổng ngoại lực bằng 0 thì động lượng theo phương đó bảo toàn.
?tl So sánh va chạm mềm và va chạm đàn hồi.
> Giống: động lượng của hệ bảo toàn.<br>Khác: va chạm mềm, hai vật dính nhau, động năng giảm; va chạm đàn hồi, hai vật tách ra, tổng động năng trước và sau bằng nhau.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Vật 2 kg chạy 5 m/s và vật 3 kg chạy 2 m/s ngược chiều nhau, va chạm mềm. Tốc độ chung sau va chạm là
= 0,8 m/s ~~ (10-6)/5
- 3,2 m/s ;; 1,4 m/s ;; 0 m/s
> (2 · 5 − 3 · 2) : 5 = 0,8, theo chiều vật 2 kg.
? Viên đạn 10 g bay 400 m/s găm vào khối gỗ 1,99 kg đứng yên trên mặt nhẵn. Tốc độ của khối gỗ sau đó là
= 2 m/s ~~ 4/2
- 4 m/s ;; 20 m/s ;; 0,2 m/s
> 0,01 · 400 : 2 = 2.
? Trong câu trên (đạn 10 g, 400 m/s găm vào gỗ 1,99 kg), phần động năng chuyển thành nhiệt và làm biến dạng gỗ là
= 796 J ~~ .5*.01*160000-.5*2*4
- 800 J ;; 4 J ;; 400 J
> 800 − 4 = 796 J.
? Một viên bi trắng chạy 3 m/s đến va chạm đàn hồi, xuyên tâm với bi đen cùng khối lượng đang đứng yên. Sau va chạm
= bi trắng dừng, bi đen chạy 3 m/s
- hai bi cùng chạy 1,5 m/s ;; bi trắng bật lại 3 m/s, bi đen đứng yên ;; bi trắng chạy 1 m/s, bi đen chạy 2 m/s
> Hai vật cùng khối lượng trao đổi vận tốc cho nhau. Phương án 1 và 2 m/s bảo toàn động lượng nhưng không bảo toàn động năng.
? Một quả đạn 2 kg đang đứng yên nổ thành hai mảnh, mảnh 0,5 kg bay với tốc độ 60 m/s. Mảnh kia bay với tốc độ
= 20 m/s, ngược hướng ~~ .5*60/1.5
- 20 m/s, cùng hướng ;; 60 m/s, ngược hướng ;; 15 m/s, ngược hướng
> 0,5 · 60 : 1,5 = 20.
? Tên lửa 500 kg (kể cả khí) đang bay 200 m/s phụt tức thời 50 kg khí ra sau với tốc độ 700 m/s so với mặt đất (ngược chiều bay). Tốc độ tên lửa sau đó là
= 300 m/s ~~ (500*200+50*700)/450
- 270 m/s ;; 222 m/s ;; 144 m/s
> 500 · 200 = 450v − 50 · 700 nên v = 135 000 : 450 = 300.
? Người 60 kg chạy 4 m/s nhảy lên xe goòng 90 kg đang chạy cùng chiều 1,5 m/s. Tốc độ xe sau đó là
= 2,5 m/s ~~ (240+135)/150
- 2,75 m/s ;; 1,6 m/s ;; 5,5 m/s
> (240 + 135) : 150.
? Xe cát 40 kg chạy 3 m/s trên đường nhẵn, một bao cát 10 kg rơi thẳng đứng vào xe và nằm yên trong đó. Tốc độ xe sau đó là
= 2,4 m/s ~~ 120/50
- 3 m/s ;; 3,75 m/s ;; 0,6 m/s
> Động lượng theo phương ngang bảo toàn: 120 : 50.
? Hai xe cùng khối lượng m: xe 1 chạy v, xe 2 đứng yên, va chạm mềm. Tỉ lệ động năng hao hụt là
= 50%
- 25% ;; 75% ;; 0%
> Trước ½mv²; sau ½·2m·(v/2)² = ¼mv².
? Đồ thị động lượng theo thời gian của hai xe trong một va chạm như hình. Nhận xét đúng là
{{dt([("d","Xe 1",[(0,6),(2,6),(3,2),(5,2)]),("x","Xe 2",[(0,0),(2,0),(3,4),(5,4)])],"t (s)","p (kg·m/s)",(0,5,1),(0,8,2))}}
= Động lượng toàn phần của hệ bảo toàn
- Động lượng của xe 1 bảo toàn ;; Động lượng của hệ giảm ;; Xe 2 truyền động lượng cho xe 1
> Trước: 6 + 0; sau: 2 + 4 = 6 kg·m/s. ~~ 6+0==2+4
?ds Xe A 0,5 kg chạy 2 m/s đến va chạm với xe B 0,3 kg đang đứng yên. Sau va chạm A chạy 0,5 m/s, B chạy 2,5 m/s, đều cùng chiều ban đầu của A.
+ Động lượng hệ trước va chạm là 1 kg·m/s. > 0,5 · 2. ~~ .5*2==1
+ Động lượng của hệ được bảo toàn. > 0,25 + 0,75 = 1. ~~ gan(.5*.5+.3*2.5,1)
+ Động năng của hệ được bảo toàn. > Trước 1 J; sau 0,0625 + 0,9375 = 1 J. ~~ gan(.5*.5*.25+.5*.3*6.25,1)
- Đây là va chạm mềm. > Hai xe tách nhau, động năng bảo toàn nên là va chạm đàn hồi.
?ds Một người 50 kg đứng trên xe trượt 10 kg đang đứng yên trên băng nhẵn, ném hòn đá 2 kg về phía trước với tốc độ 9 m/s so với mặt băng (khối lượng người chưa kể đá).
+ Trước khi ném, động lượng của hệ bằng 0. > Hệ đứng yên.
+ Xe và người lùi lại với tốc độ 0,3 m/s. > 18 : 60. ~~ gan(18/60,.3)
- Động năng của hệ được bảo toàn. > Ban đầu bằng 0, sau khác 0 do người sinh công.
- Nếu ném hòn đá ra sau thì xe đứng yên. > Xe sẽ tiến về trước.
?so Viên bi 200 g chạy 5 m/s va vào viên bi 300 g đang đứng yên; sau va chạm bi 300 g chạy 3 m/s cùng chiều. Tính tốc độ của bi 200 g sau va chạm. | (1-.9)/.2 | m/s
> 0,2 · 5 = 0,2v + 0,9 nên v = 0,5 m/s.
?so Xe 1 (2 kg, 3 m/s) và xe 2 (1 kg, 4,5 m/s) chạy ngược chiều, va chạm mềm. Tính tốc độ chung. | (6-4.5)/3 | m/s
> (6 − 4,5) : 3 = 0,5 m/s, theo chiều xe 1.
?so Khẩu pháo 1 000 kg bắn viên đạn 5 kg theo phương ngang với tốc độ 600 m/s. Tính tốc độ giật lùi của pháo (bỏ qua ma sát). | 5*600/1000 | m/s
> V = 3 000 : 1 000 = 3 m/s.
?so Hai vật dính nhau sau va chạm mềm có động lượng chung 15 kg·m/s, khối lượng tổng 6 kg. Tính động năng của hệ sau va chạm, làm tròn đến hàng phần trăm. | round(225/12,2) | J
> W<sub>đ</sub> = p²/(2M) = 225 : 12 = 18,75 J.
?tl Toa tàu 15 tấn chạy 4 m/s móc vào toa tàu 25 tấn chạy cùng chiều 2 m/s. Tính tốc độ chung và phần động năng hao hụt.
> v = (15 · 4 + 25 · 2) : 40 = 2,75 m/s.<br>Động năng trước: ½ · 15 000 · 16 + ½ · 25 000 · 4 = 170 000 J; sau: ½ · 40 000 · 2,75² = 151 250 J. Hao hụt 18 750 J. ~~ gan(110/40,2.75) and 170000-.5*40000*2.75**2==18750
?tl Viên đạn 1 kg bay ngang với tốc độ 100 m/s thì nổ thành hai mảnh bằng nhau. Một mảnh bay thẳng đứng lên trên với tốc độ 100 m/s. Tìm vận tốc của mảnh còn lại.
> Động lượng trước: p = 100 kg·m/s, hướng ngang. Mảnh 1: p₁ = 0,5 · 100 = 50, hướng lên.<br>$\vec p_2 = \vec p - \vec p_1$ nên p₂ = √(100² + 50²) ≈ 111,8 kg·m/s; v₂ ≈ 223,6 m/s.<br>Hướng chếch xuống dưới góc α so với phương ngang, tan α = 50 : 100, α ≈ 26,6°. ~~ gan(sqrt(12500)/.5,223.6) and gan(degrees(atan(.5)),26.6)
# nc | Bài tập vận dụng | Nâng cao | 35
? Hai vật cùng khối lượng m, cùng tốc độ v chuyển động theo hai hướng vuông góc, va chạm mềm. Tốc độ chung là
= $\dfrac{v\sqrt 2}{2}$
- $\dfrac{v}{2}$ ;; $v\sqrt 2$ ;; $v$
> p = mv√2 = 2mV.
? Con lắc thử đạn: đạn 10 g găm vào bao cát 1,99 kg, hệ lên cao 0,2 m, g = 10 m/s². Tốc độ của đạn là
= 400 m/s ~~ 2*sqrt(2*10*.2)/.01
- 200 m/s ;; 40 m/s ;; 800 m/s
> Sau va chạm V = √(2 · 10 · 0,2) = 2 m/s; v = 2 · 2 : 0,01 = 400.
? Vật m chạy tốc độ v va chạm đàn hồi xuyên tâm với vật 3m đứng yên. Sau va chạm
= m bật lại với tốc độ v/2, 3m chạy với tốc độ v/2
- m dừng lại, 3m chạy với tốc độ v/3 ;; m bật lại với tốc độ v, 3m đứng yên ;; hai vật cùng chạy v/4
> Kiểm tra: mv = −mv/2 + 3mv/2; động năng: ⅛ + ⅜ = ½ (đơn vị mv²).
? Người 50 kg đứng ở đầu thuyền dài 4 m, khối lượng 150 kg, đi đến cuối thuyền. Bỏ qua cản của nước, thuyền dịch chuyển so với bờ
= 1 m ~~ 50*4/200
- 4 m ;; 1,33 m ;; 3 m
> m(L − x) = Mx nên x = 50 · 4 : 200 = 1 m.
?ds Ô tô A 1 000 kg chạy hướng đông 20 m/s, ô tô B 1 500 kg chạy hướng bắc 10 m/s, đâm nhau ở ngã tư và dính vào nhau.
+ Động lượng của A là 20 000 kg·m/s. > 1 000 · 20.
+ Động lượng của hệ ngay sau va chạm là 25 000 kg·m/s. > √(20 000² + 15 000²). ~~ gan(hypot(20000,15000),25000)
+ Tốc độ chung ngay sau va chạm là 10 m/s. > 25 000 : 2 500. ~~ 25000/2500==10
- Sau va chạm hai xe chuyển động theo hướng đông bắc, lệch 45° so với hướng đông. > tan α = 15/20, α ≈ 37°. ~~ gan(degrees(atan(.75)),45)
?so Một quả lựu đạn 0,6 kg đang bay ngang 10 m/s nổ thành hai mảnh; mảnh 0,2 kg bay tới với tốc độ 50 m/s cùng hướng cũ. Tính tốc độ mảnh còn lại (nhập số dương). | abs(6-10)/.4 | m/s
> 6 = 0,2 · 50 + 0,4v nên v = −10 m/s: mảnh kia bay ngược lại với tốc độ 10 m/s.
?so Hai bạn A (40 kg) và B (60 kg) đứng trên sân băng, đẩy nhau. A lùi với tốc độ 1,5 m/s. Tính tổng động năng hai bạn nhận được. | .5*40*2.25+.5*60 | J
> v<sub>B</sub> = 60 : 60 = 1 m/s; W = 45 + 30 = 75 J.
?tl Vì sao trong đường ray thí nghiệm hoặc bàn bi-a, khi bi trắng chạm thẳng vào bi màu cùng khối lượng đang đứng yên thì bi trắng gần như dừng lại? Chứng minh bằng hai định luật bảo toàn.
> Gọi v là tốc độ bi trắng, v₁, v₂ là vận tốc hai bi sau va chạm đàn hồi.<br>Động lượng: v = v₁ + v₂. Động năng: v² = v₁² + v₂².<br>Bình phương phương trình đầu: v² = v₁² + v₂² + 2v₁v₂, suy ra v₁v₂ = 0. Bi màu phải chuyển động nên v₁ = 0, v₂ = v. Thực tế bi còn lăn, xoáy và có ma sát nên chỉ gần đúng.
?tl Một phi hành gia 80 kg (cả đồ) trôi cách tàu 20 m, đứng yên so với tàu, trong tay có bình khí 2 kg. Phi hành gia làm cách nào để về tàu? Nếu ném bình với tốc độ 8 m/s so với tàu thì mất bao lâu để về tới tàu? (80 kg chưa kể bình)
> Ném bình khí theo hướng ngược với hướng về tàu, động lượng của hệ bảo toàn nên người nhận vận tốc về phía tàu.<br>V = 2 · 8 : 80 = 0,2 m/s; t = 20 : 0,2 = 100 s. ~~ gan(20/(16/80),100)
""")
