from ly10 import bai
B = bai(25, "Động năng, thế năng", "🎢", """
🏃 | Động năng | Wđ = ½mv²
⚖️ | Động năng và công | Độ biến thiên động năng bằng công của các lực tác dụng
⛰️ | Thế năng trọng trường | Wt = mgh, phụ thuộc gốc thế năng
🔁 | Công của trọng lực | Không phụ thuộc hình dạng đường đi
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Động năng
: a) Động năng là năng lượng vật có được do [[chuyển động|độ cao|biến dạng]].
: b) Công thức: $W_đ = \dfrac{1}{2}mv^2$. Khi tốc độ tăng gấp 3 lần thì động năng tăng [[9 lần|3 lần|6 lần]].
: c) Động năng là đại lượng [[vô hướng, không âm|vectơ|vô hướng, có thể âm]].
: d) Vì tốc độ có tính tương đối nên động năng [[phụ thuộc|không phụ thuộc]] hệ quy chiếu.
@ Hoạt động 2. Liên hệ giữa động năng và công của lực
Vật khối lượng m đang có tốc độ v₀, chịu hợp lực F không đổi cùng hướng chuyển động, đi được quãng đường s và đạt tốc độ v.
: a) Theo động học: $v^2 - v_0^2 =$ [[2as|as|as²]]. Theo định luật 2 Newton: a = [[F/m|F·m|m/F]].
: b) Suy ra $\dfrac{1}{2}mv^2 - \dfrac{1}{2}mv_0^2 =$ [[F·s|F/s|F·v]], tức là bằng [[công của hợp lực|công suất của lực|trọng lượng của vật]].
: c) Nếu vật bắt đầu từ trạng thái đứng yên thì động năng của vật có giá trị [[bằng công|lớn hơn công|nhỏ hơn công]] của hợp lực tác dụng lên vật.
! công của hợp lực dương thì động năng tăng, công của hợp lực âm thì động năng giảm.
@ Hoạt động 3. Thế năng trọng trường
: a) Vật ở độ cao h so với mốc thế năng có thế năng $W_t =$ [[mgh|mh|½mgh]].
: b) Chọn mốc thế năng khác nhau thì giá trị thế năng [[khác nhau|như nhau]], còn độ chênh lệch thế năng giữa hai vị trí [[không đổi|cũng thay đổi]].
: c) Vật ở dưới mốc thế năng thì thế năng có giá trị [[âm|dương|bằng 0]].
@ Hoạt động 4. Công của trọng lực
: a) Khi vật đi từ độ cao h₁ xuống độ cao h₂, công của trọng lực bằng [[mg(h₁ − h₂)|mg(h₁ + h₂)|mg(h₂ − h₁)]], tức bằng [[độ giảm thế năng|độ tăng thế năng|động năng của vật]].
: b) Công của trọng lực [[không phụ thuộc|phụ thuộc]] hình dạng đường đi, chỉ phụ thuộc [[vị trí đầu và vị trí cuối|tốc độ của vật|thời gian chuyển động]].
: c) Lực có tính chất này gọi là [[lực thế|lực ma sát|lực cản]]. Lực ma sát [[không phải|cũng là]] lực thế.
@@ II. Luyện tập
@ Bài 1. Xe tăng tốc
Xe máy và người khối lượng 150 kg tăng tốc từ 5 m/s đến 15 m/s.
: a) Động năng lúc đầu là [[1 875 J|3 750 J|375 J]], lúc sau là [[16 875 J|33 750 J|1 125 J]]. ~~ .5*150*25==1875 and .5*150*225==16875
: b) Công của hợp lực tác dụng lên xe là [[15 000 J|18 750 J|7 500 J]]. ~~ 16875-1875==15000
: c) Nếu xe đi được 75 m thì hợp lực có độ lớn [[200 N|20 N|1 125 N]]. ~~ 15000/75==200
@w Bài 2. Trình bày lời giải
Ô tô 1 200 kg chạy 72 km/h thì tắt máy, phanh và dừng lại sau 40 m. Dùng liên hệ giữa động năng và công để tính lực hãm trung bình.
> v₀ = 20 m/s. Động năng ban đầu: ½ · 1 200 · 20² = 240 000 J, động năng lúc sau bằng 0.<br>Công của lực hãm: −F·40 = 0 − 240 000, suy ra F = 6 000 N. ~~ .5*1200*400/40==6000
@@ III. Vận dụng
@w Bài 3. Búa máy
Búa máy đóng cọc hoạt động bằng cách nâng quả nặng lên cao rồi thả rơi vào đầu cọc. Hãy chỉ ra sự chuyển hóa giữa công, thế năng và động năng trong một chu kì làm việc.
> Khi nâng, lực kéo của máy thực hiện công làm thế năng của búa tăng. Khi thả, trọng lực sinh công, thế năng giảm và chuyển thành động năng. Khi chạm cọc, động năng của búa chuyển thành công đẩy cọc lún vào đất, một phần thành nhiệt và âm thanh. Búa càng nặng, nâng càng cao thì cọc lún càng sâu.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Động năng của vật khối lượng m chuyển động với tốc độ v là
= $W_đ = \dfrac{1}{2}mv^2$
- $W_đ = mv^2$ ;; $W_đ = \dfrac{1}{2}mv$ ;; $W_đ = mv$
> Công thức định nghĩa động năng.
? Động năng của vật phụ thuộc vào
= khối lượng và tốc độ
- chỉ khối lượng ;; khối lượng và độ cao ;; lực tác dụng và thời gian
> Theo công thức $W_đ = \dfrac{1}{2}mv^2$.
? Vật 0,5 kg chuyển động với tốc độ 8 m/s có động năng
= 16 J ~~ .5*.5*64
- 32 J ;; 4 J ;; 2 J
> ½ · 0,5 · 64 = 16 J.
? Thế năng trọng trường của vật m ở độ cao h so với mốc thế năng là
= $W_t = mgh$
- $W_t = mh$ ;; $W_t = \dfrac{1}{2}mgh$ ;; $W_t = mgh^2$
> Mốc thế năng có h = 0.
? Vật 3 kg ở độ cao 4 m so với mặt đất (mốc thế năng ở mặt đất), g = 9,8 m/s². Thế năng của vật là
= 117,6 J ~~ 3*9.8*4
- 120 J ;; 11,76 J ;; 58,8 J
> 3 · 9,8 · 4 = 117,6 J.
? Khi tốc độ của vật giảm một nửa, động năng của vật
= giảm 4 lần
- giảm 2 lần ;; không đổi ;; giảm 8 lần
> Động năng tỉ lệ với v².
? Độ biến thiên động năng của vật bằng
= công của các lực tác dụng lên vật
- công của riêng trọng lực ;; công suất của lực kéo ;; độ biến thiên vận tốc
> Mọi lực tác dụng đều phải kể đến.
? Đại lượng nào có thể nhận giá trị âm?
= Thế năng trọng trường
- Động năng ;; Khối lượng ;; Tốc độ
> Vật ở dưới mốc thế năng có thế năng âm.
? Công của trọng lực khi vật đi từ A đến B
= chỉ phụ thuộc độ cao của A và B
- phụ thuộc chiều dài đường đi ;; phụ thuộc tốc độ của vật ;; luôn dương
> Trọng lực là lực thế.
? Khi vật được nâng lên cao thì
= thế năng tăng, trọng lực sinh công âm
- thế năng tăng, trọng lực sinh công dương ;; thế năng giảm, trọng lực sinh công âm ;; thế năng không đổi
> Trọng lực ngược hướng đi lên.
? Vật 2 kg rơi từ độ cao 10 m xuống độ cao 4 m, g = 10 m/s². Độ giảm thế năng là
= 120 J ~~ 2*10*6
- 200 J ;; 80 J ;; 280 J
> 20 · (10 − 4) = 120 J.
? Trường hợp nào động năng của vật không đổi?
= Vật chuyển động thẳng đều
- Vật rơi tự do ;; Vật chuyển động thẳng nhanh dần ;; Vật bị ném thẳng đứng lên
> Tốc độ không đổi nên động năng không đổi.
? Một ô tô 1 tấn chạy 36 km/h có động năng
= 50 kJ ~~ .5*1000*100/1000
- 100 kJ ;; 648 kJ ;; 5 kJ
> v = 10 m/s; ½ · 1 000 · 100 = 50 000 J.
? Lực nào sau đây là lực thế?
= Trọng lực
- Lực ma sát trượt ;; Lực cản không khí ;; Lực kéo của động cơ
> Công của trọng lực không phụ thuộc đường đi.
? Hợp lực tác dụng lên vật sinh công dương thì
= động năng của vật tăng
- động năng của vật giảm ;; thế năng của vật tăng ;; vật chuyển động đều
> ΔW<sub>đ</sub> = A > 0.
?ds Xét động năng.
- Hai vật có cùng khối lượng và cùng động năng thì có cùng vận tốc. > Chỉ có cùng tốc độ, hướng có thể khác.
+ Động năng của một hành khách ngồi yên trên tàu đang chạy, xét với đường ray, khác 0. > Hành khách chuyển động cùng tàu so với đường ray.
+ Động năng không bao giờ âm. > v² ≥ 0.
- Khối lượng tăng gấp đôi, tốc độ giảm một nửa thì động năng không đổi. > Động năng còn 2 · ¼ = ½. ~~ 2*.25==1
?ds Quyển sách 0,5 kg đặt trên bàn cao 0,8 m; sàn phòng cao 6 m so với mặt đất; g = 10 m/s².
+ Chọn mốc ở sàn phòng, thế năng của sách là 4 J. > 5 · 0,8. ~~ .5*10*.8==4
+ Chọn mốc ở mặt đất, thế năng của sách là 34 J. > 5 · 6,8 = 34. ~~ gan(5*6.8,34)
- Chọn mốc ở mặt bàn, thế năng của sách là 4 J. > Bằng 0.
+ Khi sách rơi từ bàn xuống sàn, độ giảm thế năng không phụ thuộc cách chọn mốc. > Luôn bằng mgΔh = 4 J.
?ds Một hòn đá được ném xiên lên rồi rơi xuống đất, bỏ qua lực cản.
+ Khi đi lên, động năng giảm, thế năng tăng. > Trọng lực sinh công âm.
- Ở điểm cao nhất, động năng bằng 0. > Vẫn còn thành phần vận tốc nằm ngang.
+ Khi đi xuống, trọng lực sinh công dương. > Cùng hướng với thành phần dịch chuyển đi xuống.
- Công của trọng lực trong quá trình rơi phụ thuộc dạng quỹ đạo. > Chỉ phụ thuộc độ chênh lệch độ cao.
?so Một vận động viên 60 kg chạy 9 m/s. Tính động năng. | .5*60*81 | J
> ½ · 60 · 81 = 2 430 J.
?so Vật 4 kg có động năng 200 J. Tính tốc độ của vật. | (2*200/4)**.5 | m/s
> v² = 2 · 200 : 4 = 100, v = 10 m/s.
?tl Phát biểu mối liên hệ giữa độ biến thiên động năng và công của lực tác dụng, viết biểu thức.
> Độ biến thiên động năng của vật bằng công của tất cả các lực tác dụng lên vật: $\dfrac{1}{2}mv^2 - \dfrac{1}{2}mv_0^2 = A$. Công dương thì động năng tăng, công âm thì động năng giảm.
?tl Thế nào là mốc thế năng? Vì sao khi nói thế năng của một vật phải nói rõ mốc?
> Mốc thế năng là vị trí quy ước có thế năng bằng 0. Độ cao h được tính từ mốc nên cùng một vị trí, chọn mốc khác nhau thì thế năng có giá trị khác nhau; không nêu mốc thì giá trị thế năng không có ý nghĩa xác định.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Viên đạn 20 g bay với tốc độ 400 m/s xuyên qua tấm gỗ, ra khỏi gỗ với tốc độ 100 m/s. Công của lực cản của gỗ là
= −1 500 J ~~ .5*.02*(100**2-400**2)
- 1 500 J ;; −900 J ;; −3 J
> ½ · 0,02 · (100² − 400²) = −1 500 J.
? Nếu tấm gỗ ở câu trên dày 5 cm thì lực cản trung bình của gỗ là
= 30 000 N ~~ 1500/.05
- 300 N ;; 7 500 N ;; 75 N
> F = 1 500 : 0,05 = 30 000 N.
? Một vật đang đứng yên trên sàn ngang nhẵn chịu lực ngang 10 N, đi được 5 m. Khối lượng vật 4 kg, tốc độ lúc đó là
= 5 m/s ~~ (2*50/4)**.5
- 12,5 m/s ;; 25 m/s ;; 3,5 m/s
> 50 = ½ · 4 · v² nên v = 5 m/s.
? Xe A và xe B có cùng động năng, khối lượng xe A gấp 4 lần xe B. Tốc độ xe A so với xe B là
= bằng một nửa
- gấp đôi ;; bằng một phần tư ;; gấp bốn
> 4v<sub>A</sub>² = v<sub>B</sub>².
? Với cùng lực hãm, ô tô chạy 40 km/h trượt 10 m thì dừng. Chạy 80 km/h thì trượt
= 40 m ~~ 10*4
- 20 m ;; 80 m ;; 30 m
> Quãng đường tỉ lệ với động năng, tức với v².
? Động năng ban đầu của xe là 30 kJ, sau khi đi một đoạn là 12 kJ. Công của các lực tác dụng lên xe là
= −18 kJ ~~ 12-30
- 18 kJ ;; 42 kJ ;; −42 kJ
> A = W<sub>đ sau</sub> − W<sub>đ đầu</sub>.
? Vật 1 kg trượt từ A (cao 5 m) qua B (cao 1 m) đến C (cao 3 m) như hình, g = 10 m/s². Công của trọng lực từ A đến C là
{{duong_ray("A,40,110 B,170,25 C,290,70")}}
= 20 J ~~ 10*(5-3)
- 40 J ;; 50 J ;; 30 J
> Chỉ phụ thuộc độ cao đầu và cuối: 10 · (5 − 3) = 20 J.
? Người 50 kg đi thang máy từ tầng 2 lên tầng 7, mỗi tầng cao 3,2 m, g = 10 m/s². Thế năng của người tăng
= 8 000 J ~~ 500*5*3.2
- 11 200 J ;; 1 600 J ;; 9 600 J
> Lên 5 tầng: h = 16 m; 500 · 16 = 8 000 J.
? Vật rơi tự do từ nghỉ, sau khi rơi được quãng đường 1,8 m thì có tốc độ (g = 10 m/s²)
= 6 m/s ~~ sqrt(2*10*1.8)
- 18 m/s ;; 3,6 m/s ;; 36 m/s
> mgh = ½mv² nên v = √(2 · 10 · 1,8) = 6 m/s.
? Một vật được thả rơi từ độ cao h. Khi động năng bằng 30 J thì thế năng (mốc ở mặt đất) đã giảm
= 30 J
- 15 J ;; 60 J ;; 0 J
> Bỏ qua lực cản, công của trọng lực bằng độ giảm thế năng và bằng độ tăng động năng.
?ds Xe đẩy 20 kg đang đứng yên, được đẩy bằng lực ngang 50 N trên quãng đường 8 m, lực ma sát 10 N.
+ Công của lực đẩy là 400 J. > 50 · 8. ~~ 50*8==400
+ Công của lực ma sát là −80 J. > −10 · 8. ~~ -10*8==-80
- Động năng của xe sau 8 m là 400 J. > 400 − 80 = 320 J. ~~ 400-80==400
+ Tốc độ của xe khi đó khoảng 5,7 m/s. > √(2 · 320 : 20) = √32 ≈ 5,7. ~~ gan(32**.5,5.66)
?ds Cần cẩu nâng kiện hàng 400 kg từ mặt đất lên 5 m, rồi di chuyển ngang 10 m và hạ xuống sàn cao 2 m, g = 10 m/s², mốc thế năng ở mặt đất.
+ Thế năng ở độ cao 5 m là 20 kJ. > 4 000 · 5. ~~ 4000*5==20000
- Khi di chuyển ngang, trọng lực sinh công 40 kJ. > Trọng lực vuông góc với độ dịch chuyển, công bằng 0.
+ Khi hạ từ 5 m xuống 2 m, trọng lực sinh công 12 kJ. > 4 000 · 3. ~~ 4000*3==12000
+ Trong cả quá trình, trọng lực sinh công −8 kJ. > 4 000 · (0 − 2). ~~ 4000*(0-2)==-8000
?so Một ô tô 1 600 kg tăng tốc từ 10 m/s đến 20 m/s. Tính công của hợp lực theo kJ. | .5*1600*(400-100)/1000 | kJ
> ½ · 1 600 · (400 − 100) = 240 000 J = 240 kJ.
?so Vật 2 kg trượt từ nghỉ xuống dốc cao 5 m, đến chân dốc có tốc độ 8 m/s, g = 10 m/s². Tính độ lớn công của lực ma sát. | 2*10*5-.5*2*64 | J
> A<sub>P</sub> = 100 J; W<sub>đ</sub> = 64 J; |A<sub>ms</sub>| = 100 − 64 = 36 J.
?so Máy bay 60 tấn cất cánh với tốc độ 80 m/s. Tính động năng theo MJ. | .5*60000*6400/1e6 | MJ
> ½ · 60 000 · 6 400 = 192 000 000 J = 192 MJ.
?so Một vật có thế năng 90 J ở độ cao 6 m so với mốc, g = 10 m/s². Tính khối lượng vật. | 90/60 | kg
> m = 90 : (10 · 6) = 1,5 kg.
?tl Xe ô tô 1 000 kg chạy 54 km/h, người lái thấy chướng ngại vật cách xe 30 m và phanh ngay (bỏ qua thời gian phản ứng). Lực hãm 4 500 N. Xe có đâm vào chướng ngại vật không?
> v = 15 m/s, W<sub>đ</sub> = ½ · 1 000 · 225 = 112 500 J.<br>Quãng đường trượt: s = 112 500 : 4 500 = 25 m < 30 m nên xe dừng kịp, còn cách chướng ngại vật 5 m. ~~ 112500/4500==25
?tl Một người đẩy thùng 30 kg lên mặt phẳng nghiêng dài 4 m, cao 1 m với tốc độ không đổi bằng lực 120 N song song mặt nghiêng, g = 10 m/s². Tính công của lực đẩy, công của trọng lực và công của lực ma sát.
> A<sub>đẩy</sub> = 120 · 4 = 480 J; A<sub>P</sub> = −300 · 1 = −300 J.<br>Tốc độ không đổi nên tổng công bằng 0: A<sub>ms</sub> = −(480 − 300) = −180 J, tức lực ma sát 45 N. ~~ 180/4==45
# nc | Bài tập vận dụng | Nâng cao | 35
? Động năng của xe tăng thêm 44% thì tốc độ của xe tăng thêm
= 20% ~~ (sqrt(1.44)-1)*100
- 44% ;; 22% ;; 12%
> √1,44 = 1,2.
? Để tăng tốc xe từ 0 đến v cần công A (bỏ qua cản). Để tăng tốc từ v đến 2v cần công
= 3A ~~ 4-1
- A ;; 2A ;; 4A
> ½m(4v² − v²) = 3 · ½mv².
? Một vật được ném ngang từ độ cao 5 m với tốc độ 10 m/s, g = 10 m/s², bỏ qua lực cản. Tốc độ lúc chạm đất là
= 14,1 m/s ~~ sqrt(100+100)
- 10 m/s ;; 20 m/s ;; 15 m/s
> ½v² = ½ · 100 + 10 · 5 nên v = √200 ≈ 14,1 m/s.
? Đồ thị hợp lực F theo quãng đường s như hình, vật 2 kg bắt đầu từ nghỉ. Tốc độ của vật khi s = 4 m là
{{dt([("d","F",[(0,16),(2,16),(4,0)])],"s (m)","F (N)",(0,4,1),(0,20,4))}}
= 6,9 m/s ~~ sqrt(2*48/2)
- 8 m/s ;; 5,7 m/s ;; 48 m/s
> A = 16 · 2 + ½ · 16 · 2 = 48 J; v = √(2 · 48 : 2) ≈ 6,9 m/s.
?ds Vận động viên 70 kg trượt tuyết từ nghỉ xuống dốc cao 20 m, tốc độ ở chân dốc 18 m/s, rồi trượt tiếp trên mặt ngang và dừng sau 81 m, g = 10 m/s².
+ Công của trọng lực khi xuống dốc là 14 kJ. > 700 · 20. ~~ 700*20==14000
+ Động năng ở chân dốc là 11 340 J. > ½ · 70 · 324. ~~ .5*70*324==11340
- Lực cản sinh công −11 340 J khi xuống dốc. > 11 340 − 14 000 = −2 660 J. ~~ 11340-14000==-11340
+ Lực cản trung bình trên đoạn ngang là 140 N. > 11 340 : 81 = 140. ~~ 11340/81==140
?so Viên bi 100 g thả từ độ cao 2 m xuống cát (tính từ mặt cát), lún sâu 4 cm, g = 10 m/s². Tính lực cản trung bình của cát. | .1*10*2.04/.04 | N
> Tổng công từ lúc thả đến lúc dừng bằng 0: mg(2 + 0,04) = F · 0,04; F = 2,04 : 0,04 = 51 N.
?so Một xe 500 kg chạy trên đường ngang, động cơ sinh công 80 kJ, lực cản sinh công −24 kJ, tốc độ ban đầu 5 m/s. Tính tốc độ lúc sau. Làm tròn đến hàng phần mười. | round((25+2*56000/500)**.5,1) | m/s
> ½ · 500 · (v² − 25) = 56 000; v² = 249; v ≈ 15,8 m/s.
?tl Quả bóng 0,45 kg rơi từ độ cao 2 m, nảy lên đến độ cao 1,4 m, g = 10 m/s². a) Tính tốc độ ngay trước và ngay sau khi chạm đất. b) Tính phần động năng bị hao hụt khi va chạm và cho biết nó chuyển thành dạng nào.
> a) Trước: v = √(2 · 10 · 2) ≈ 6,3 m/s; sau: v' = √(2 · 10 · 1,4) ≈ 5,3 m/s.<br>b) Hao hụt: mg(2 − 1,4) = 4,5 · 0,6 = 2,7 J, chuyển thành nhiệt làm nóng bóng, mặt đất và một phần thành âm thanh. ~~ gan(4.5*.6,2.7) and gan(40**.5,6.32) and gan(28**.5,5.29)
?tl Dùng kiến thức động năng giải thích: a) vì sao khi trời mưa phải giảm tốc độ nhiều hơn; b) vì sao có đường cứu nạn đổ cát, sỏi dốc lên ở cuối các đèo dài.
> a) Trời mưa hệ số ma sát giảm, lực hãm giảm nên quãng đường dừng s = W<sub>đ</sub>/F tăng; giảm tốc độ làm động năng giảm theo bình phương, giữ quãng đường dừng đủ ngắn.<br>b) Xe mất phanh xuống đèo có động năng rất lớn. Đường dốc lên làm động năng chuyển thành thế năng, cát và sỏi tạo lực cản lớn sinh công âm, nhờ đó xe dừng trên đoạn đường ngắn mà không lật.
""")
