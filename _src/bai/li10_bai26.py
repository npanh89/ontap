from ly10 import bai
B = bai(26, "Cơ năng và định luật bảo toàn cơ năng", "🎡", """
🔄 | Chuyển hóa | Động năng và thế năng chuyển hóa qua lại
⚖️ | Cơ năng | W = ½mv² + mgh
🎢 | Định luật bảo toàn cơ năng | Khi chỉ có lực thế sinh công
🔥 | Khi có ma sát | Phần cơ năng giảm chuyển thành nhiệt
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sự chuyển hóa giữa động năng và thế năng
Ném một quả bóng thẳng đứng lên cao, bỏ qua lực cản không khí, mốc thế năng ở mặt đất.
: a) Khi bóng đi lên: động năng [[giảm|tăng|không đổi]], thế năng [[tăng|giảm|không đổi]], trọng lực sinh công [[âm|dương]].
: b) Ở vị trí cao nhất: động năng [[bằng 0|cực đại]], thế năng [[cực đại|bằng 0]].
: c) Khi bóng rơi xuống: [[thế năng chuyển hóa thành động năng|động năng chuyển hóa thành thế năng]].
@ Hoạt động 2. Cơ năng
: a) Cơ năng của vật là [[tổng động năng và thế năng|hiệu động năng và thế năng|tích động năng và thế năng]] của vật.
: b) Với vật chuyển động trong trọng trường: $W = \dfrac{1}{2}mv^2 +$ [[mgh|mg|mh]].
: c) Giá trị của cơ năng [[phụ thuộc|không phụ thuộc]] cách chọn mốc thế năng.
@ Hoạt động 3. Định luật bảo toàn cơ năng
{{duong_ray("A,40,110 B,170,0 C,290,110",chu="Bỏ qua ma sát, mốc thế năng ở B")}}Viên bi được thả nhẹ từ A trên máng cong nhẵn.
: a) Từ A đến B, thế năng [[giảm|tăng]], động năng [[tăng|giảm]], cơ năng [[không đổi|tăng|giảm]].
: b) Tại B động năng [[cực đại|bằng 0]]. Viên bi lên đến điểm C có độ cao [[bằng A|lớn hơn A|bằng nửa A]].
: c) Khi một vật chuyển động trong trọng trường chỉ chịu tác dụng của [[trọng lực|lực ma sát|lực kéo]] (hoặc các lực khác không sinh công) thì cơ năng của vật được [[bảo toàn|chuyển hết thành nhiệt]].
! $\dfrac{1}{2}mv_1^2 + mgh_1 = \dfrac{1}{2}mv_2^2 + mgh_2$.
@ Hoạt động 4. Cơ năng có bảo toàn không?
% Bảo toàn | Không bảo toàn
* Vật rơi tự do trong chân không :: Bảo toàn
* Chiếc lá rơi trong không khí :: Không bảo toàn
* Con lắc đơn dao động, bỏ qua mọi lực cản :: Bảo toàn
* Ô tô chạy lên dốc nhờ lực kéo của động cơ :: Không bảo toàn
* Vật trượt trên dốc có ma sát :: Không bảo toàn
! khi có lực ma sát, lực cản, độ biến thiên cơ năng bằng công của các lực đó.
@@ II. Luyện tập
@ Bài 1. Vật rơi
Vật 2 kg được thả rơi từ độ cao 20 m, g = 10 m/s², bỏ qua lực cản, mốc thế năng ở mặt đất.
: a) Cơ năng của vật là [[400 J|200 J|800 J]]. ~~ 2*10*20==400
: b) Khi vật ở độ cao 5 m: thế năng [[100 J|300 J|400 J]], động năng [[300 J|100 J|400 J]]. ~~ 2*10*5==100
: c) Tốc độ khi chạm đất là [[20 m/s|400 m/s|14,1 m/s]]. ~~ sqrt(2*10*20)==20
@w Bài 2. Trình bày lời giải
Một vật được ném thẳng đứng lên từ mặt đất với tốc độ 12 m/s, g = 10 m/s², bỏ qua lực cản. Tính độ cao cực đại và độ cao tại đó động năng bằng thế năng.
> Chọn mốc thế năng ở mặt đất, cơ năng bảo toàn.<br>Độ cao cực đại: $\dfrac{1}{2}mv_0^2 = mgH$, suy ra $H = \dfrac{12^2}{2 \cdot 10} = 7,2$ m.<br>Khi W<sub>đ</sub> = W<sub>t</sub>: W = 2W<sub>t</sub>, mgH = 2mgh nên h = H/2 = 3,6 m. ~~ gan(144/20,7.2)
@@ III. Vận dụng
@w Bài 3. Tàu lượn siêu tốc
Vì sao đoạn dốc đầu tiên của đường tàu lượn luôn là đoạn cao nhất, và các đỉnh sau thấp dần?
> Tàu được kéo lên đỉnh đầu tiên, tại đó có cơ năng lớn nhất (chủ yếu là thế năng). Sau đó tàu chạy không có động cơ, thế năng và động năng chuyển hóa qua lại, đồng thời ma sát và lực cản không khí làm cơ năng giảm dần. Các đỉnh sau phải thấp hơn để tàu đủ cơ năng vượt qua.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Cơ năng của vật chuyển động trong trọng trường bằng
= tổng động năng và thế năng của vật
- hiệu thế năng và động năng ;; chỉ động năng của vật ;; công của trọng lực
> W = W<sub>đ</sub> + W<sub>t</sub>.
? Cơ năng của vật được bảo toàn khi vật
= chỉ chịu tác dụng của trọng lực
- chịu thêm lực ma sát trượt ;; chịu lực kéo của động cơ ;; chịu lực cản của không khí
> Trọng lực là lực thế.
? Biểu thức cơ năng là
= $W = \dfrac{1}{2}mv^2 + mgh$
- $W = mv^2 + mgh$ ;; $W = \dfrac{1}{2}mv + mgh$ ;; $W = \dfrac{1}{2}mv^2 - mgh$
> Tổng động năng và thế năng.
? Khi một vật rơi tự do thì
= thế năng giảm, động năng tăng, cơ năng không đổi
- thế năng giảm, động năng tăng, cơ năng tăng ;; thế năng tăng, động năng giảm, cơ năng không đổi ;; cả thế năng và động năng đều giảm
> Thế năng chuyển hóa thành động năng.
? Con lắc đơn dao động không ma sát. Tại vị trí thấp nhất
= động năng cực đại, thế năng cực tiểu
- động năng cực tiểu, thế năng cực đại ;; cả hai cực đại ;; cả hai bằng 0
> Toàn bộ độ giảm thế năng đã thành động năng.
? Vật 1 kg ở độ cao 3 m có tốc độ 4 m/s, g = 10 m/s², mốc thế năng ở mặt đất. Cơ năng của vật là
= 38 J ~~ .5*16+30
- 30 J ;; 46 J ;; 8 J
> 8 + 30 = 38 J.
? Thả vật rơi từ độ cao h không vận tốc đầu, bỏ qua lực cản. Tốc độ khi chạm đất là
= $v = \sqrt{2gh}$
- $v = 2gh$ ;; $v = \sqrt{gh}$ ;; $v = \sqrt{\dfrac{2h}{g}}$
> $mgh = \dfrac{1}{2}mv^2$.
? Vật được ném thẳng đứng lên với tốc độ 10 m/s, g = 10 m/s², bỏ qua cản. Độ cao cực đại so với chỗ ném là
= 5 m ~~ 100/20
- 10 m ;; 1 m ;; 20 m
> h = v²/(2g) = 100 : 20 = 5 m.
? Khi có lực cản của không khí, cơ năng của vật rơi
= giảm dần
- tăng dần ;; không đổi ;; bằng 0
> Một phần cơ năng chuyển thành nhiệt.
? Phần cơ năng giảm khi vật trượt có ma sát chủ yếu chuyển thành
= nhiệt năng
- hóa năng ;; quang năng ;; điện năng
> Vật và mặt tiếp xúc nóng lên.
? Ở nhà máy thủy điện, khi nước chảy từ hồ cao xuống tua bin thì
= thế năng của nước chuyển hóa thành động năng
- động năng của nước chuyển hóa thành thế năng ;; hóa năng của nước chuyển hóa thành động năng ;; nhiệt năng chuyển hóa thành thế năng
> Sau đó động năng của nước làm quay tua bin.
? Một vật có cơ năng 50 J, tại vị trí có thế năng 20 J thì động năng là
= 30 J ~~ 50-20
- 70 J ;; 20 J ;; 50 J
> W<sub>đ</sub> = W − W<sub>t</sub>.
? Lúc nào thì vật được ném thẳng đứng lên có động năng nhỏ nhất (bỏ qua cản)?
= Ở vị trí cao nhất
- Ngay sau khi ném ;; Ngay trước khi chạm đất ;; Khi đi được nửa đường lên
> Tại đó v = 0.
? Hai vật khối lượng khác nhau được thả từ cùng độ cao, bỏ qua lực cản. Khi chạm đất hai vật có
= cùng tốc độ
- cùng động năng ;; cùng cơ năng ;; cùng trọng lượng
> v = √(2gh) không phụ thuộc khối lượng.
? Cơ năng của vật có giá trị phụ thuộc vào
= cách chọn mốc thế năng
- màu sắc của vật ;; hình dạng đường đi ;; thời gian chuyển động
> Thế năng phụ thuộc mốc nên cơ năng cũng vậy.
?ds Một quả bóng được ném thẳng đứng lên, bỏ qua lực cản không khí, mốc thế năng ở chỗ ném.
+ Cơ năng của bóng lúc lên và lúc xuống bằng nhau. > Cơ năng bảo toàn.
+ Khi về chỗ ném, tốc độ bóng bằng tốc độ lúc ném. > Thế năng như cũ nên động năng như cũ.
- Ở vị trí cao nhất, cơ năng bằng 0. > Cơ năng bằng thế năng cực đại.
- Khi đi lên, trọng lực sinh công dương. > Trọng lực ngược hướng nên sinh công âm.
?ds Viên bi 0,2 kg lăn không ma sát từ đỉnh máng cao 1,8 m, thả nhẹ, g = 10 m/s², coi bi như chất điểm trượt, mốc ở chân máng.
+ Cơ năng của bi là 3,6 J. > 0,2 · 10 · 1,8. ~~ gan(.2*10*1.8,3.6)
+ Tốc độ ở chân máng là 6 m/s. > √(2 · 10 · 1,8) = 6. ~~ gan(sqrt(36),6)
- Nếu khối lượng bi gấp đôi, tốc độ ở chân máng gấp đôi. > Tốc độ không phụ thuộc khối lượng.
+ Ở độ cao 0,8 m, động năng của bi là 2 J. > 3,6 − 1,6 = 2 J. ~~ gan(.2*10*(1.8-.8),2)
?ds Xét sự bảo toàn cơ năng.
+ Vật trượt trên mặt phẳng nghiêng nhẵn có cơ năng bảo toàn. > Phản lực vuông góc không sinh công.
- Người nhảy dù rơi đều thì cơ năng bảo toàn. > Động năng không đổi, thế năng giảm nên cơ năng giảm.
- Thang máy đi lên đều có cơ năng bảo toàn. > Thế năng tăng, động năng không đổi.
+ Khi cơ năng giảm thì năng lượng vẫn được bảo toàn. > Cơ năng chuyển thành dạng năng lượng khác.
?so Vật 0,5 kg bay ở độ cao 6 m với tốc độ 10 m/s, g = 10 m/s², mốc ở mặt đất. Tính cơ năng. | .5*.5*100+.5*60 | J
> 25 + 30 = 55 J.
?so Thả vật từ độ cao 45 m, g = 10 m/s², bỏ qua cản. Tính tốc độ khi chạm đất. | sqrt(900) | m/s
> v = √(2 · 10 · 45) = 30 m/s.
?tl Phát biểu định luật bảo toàn cơ năng và viết biểu thức cho hai vị trí bất kì.
> Khi một vật chuyển động trong trọng trường chỉ chịu tác dụng của trọng lực thì cơ năng của vật được bảo toàn: $\dfrac{1}{2}mv_1^2 + mgh_1 = \dfrac{1}{2}mv_2^2 + mgh_2$.
?tl Mô tả sự chuyển hóa năng lượng của một con lắc đơn trong một lần đi từ biên này sang biên kia (bỏ qua lực cản).
> Từ biên về vị trí cân bằng: thế năng giảm, động năng tăng. Tại vị trí cân bằng động năng cực đại. Từ vị trí cân bằng lên biên kia: động năng giảm, thế năng tăng. Ở biên tốc độ bằng 0, thế năng cực đại. Tổng động năng và thế năng không đổi.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Ném vật thẳng đứng lên với tốc độ 20 m/s từ mặt đất, g = 10 m/s², bỏ qua cản. Độ cao tại đó động năng bằng thế năng là
= 10 m ~~ 400/20/2
- 20 m ;; 5 m ;; 15 m
> H = 20 m; W<sub>đ</sub> = W<sub>t</sub> tại h = H/2.
? Thả vật từ độ cao 12 m. Tại vị trí động năng bằng 3 lần thế năng (mốc ở mặt đất), vật có độ cao
= 3 m ~~ 12/4
- 4 m ;; 9 m ;; 8 m
> W = 4W<sub>t</sub> nên h = 12 : 4 = 3 m.
? Từ độ cao 10 m, ném vật với tốc độ 5 m/s, g = 10 m/s², bỏ qua cản. Tốc độ khi chạm đất là
= 15 m/s ~~ sqrt(25+200)
- 14,1 m/s ;; 20 m/s ;; 19,1 m/s
> v² = 25 + 2 · 10 · 10 = 225.
? Con lắc đơn dài 1 m được kéo lệch 60° rồi thả nhẹ, g = 10 m/s², bỏ qua cản. Tốc độ ở vị trí thấp nhất là
= 3,16 m/s ~~ sqrt(2*10*(1-cd(60)))
- 10 m/s ;; 4,47 m/s ;; 2,24 m/s
> h = 1 − cos 60° = 0,5 m; v = √(2 · 10 · 0,5) = √10 ≈ 3,16 m/s.
? Vật 2 kg thả từ độ cao 5 m, chạm đất với tốc độ 9 m/s, g = 10 m/s². Cơ năng đã giảm
= 19 J ~~ 100-81
- 81 J ;; 100 J ;; 10 J
> 100 − ½ · 2 · 81 = 19 J.
? Viên bi thả nhẹ từ A trên máng nhẵn như hình (A cao 3,2 m, C cao 1,4 m), g = 10 m/s². Tốc độ tại C là
{{duong_ray("A,40,112 B,160,0 C,290,50",chu="Bỏ qua ma sát")}}
= 6 m/s ~~ sqrt(2*10*(3.2-1.4))
- 8 m/s ;; 5,3 m/s ;; 36 m/s
> v² = 2 · 10 · (3,2 − 1,4) = 36.
? Vật trượt từ nghỉ xuống dốc nhẵn dài 10 m, nghiêng 30°, g = 10 m/s². Tốc độ ở chân dốc là
= 10 m/s ~~ sqrt(2*10*10*sd(30))
- 14,1 m/s ;; 5 m/s ;; 7,1 m/s
> h = 5 m; v = √100 = 10 m/s.
? Khi vật đang rơi đi được ¼ độ cao ban đầu thì tỉ số động năng và thế năng (mốc ở mặt đất) là
= 1/3
- 1/4 ;; 3 ;; 4
> Độ cao còn ¾h: W<sub>đ</sub> = ¼W, W<sub>t</sub> = ¾W.
? Ném ba vật giống nhau từ cùng độ cao, cùng tốc độ: lên thẳng đứng, ngang và xuống thẳng đứng. Bỏ qua cản, tốc độ khi chạm đất
= của ba vật bằng nhau
- của vật ném lên lớn nhất ;; của vật ném xuống lớn nhất ;; của vật ném ngang nhỏ nhất
> Cơ năng ban đầu như nhau nên động năng lúc chạm đất như nhau.
? Đồ thị động năng, thế năng theo độ cao h của vật rơi tự do như hình. Cơ năng của vật bằng
{{dt([("d","Wₜ",[(0,0),(8,40)]),("x","Wđ",[(0,40),(8,0)])],"h (m)","W (J)",(0,8,2),(0,50,10))}}
= 40 J
- 80 J ;; 20 J ;; 50 J
> Ở h = 0 thế năng bằng 0, động năng 40 J. Tổng luôn bằng 40 J.
?ds Vật 1 kg được ném thẳng đứng lên từ độ cao 2 m với tốc độ 8 m/s, g = 10 m/s², bỏ qua cản, mốc ở mặt đất.
+ Cơ năng của vật là 52 J. > 32 + 20. ~~ 32+20==52
+ Độ cao cực đại so với mặt đất là 5,2 m. > 52 : 10. ~~ gan(5.2,2+64/20)
- Tốc độ khi chạm đất là 8 m/s. > √(2 · 52) ≈ 10,2 m/s. ~~ gan(sqrt(104),8)
+ Khi động năng là 12 J thì vật ở độ cao 4 m. > W<sub>t</sub> = 40 J. ~~ (52-12)/10==4
?ds Một người 50 kg trượt từ đỉnh cầu trượt cao 4 m, thả nhẹ, tới chân có tốc độ 6 m/s, g = 10 m/s².
+ Cơ năng ở đỉnh (mốc ở chân) là 2 000 J. > 500 · 4. ~~ 500*4==2000
+ Động năng ở chân là 900 J. > ½ · 50 · 36. ~~ .5*50*36==900
- Cơ năng của người được bảo toàn. > Giảm từ 2 000 J còn 900 J.
- Công của lực ma sát là −900 J. > 900 − 2 000 = −1 100 J. ~~ 900-2000==-900
?so Một vật được thả từ độ cao 7,2 m, g = 10 m/s², bỏ qua cản. Tính tốc độ khi chạm đất. | 12 | m/s
> v = √(2 · 10 · 7,2) = 12 m/s. ~~ gan(sqrt(144),12)
?so Vật được ném thẳng đứng lên từ mặt đất với tốc độ 6 m/s, g = 10 m/s², bỏ qua cản. Tính độ cao cực đại. | 36/20 | m
> H = 36 : 20 = 1,8 m.
?so Vật có cơ năng 120 J được thả rơi từ độ cao 6 m so với mặt đất (mốc ở mặt đất), g = 10 m/s². Tính khối lượng vật. | 120/60 | kg
> m = 120 : (10 · 6) = 2 kg.
?so Một vật 0,2 kg rơi từ độ cao 15 m, khi chạm đất có động năng 27 J, g = 10 m/s². Tính phần cơ năng chuyển thành nhiệt. | .2*10*15-27 | J
> 30 − 27 = 3 J.
?tl Một vật 0,4 kg trượt không vận tốc đầu từ đỉnh dốc nhẵn cao 1,25 m, tới chân dốc trượt tiếp trên mặt ngang có hệ số ma sát 0,25, g = 10 m/s². Tính tốc độ ở chân dốc và quãng đường trượt trên mặt ngang.
> Trên dốc cơ năng bảo toàn: v = √(2 · 10 · 1,25) = 5 m/s.<br>Trên mặt ngang: −μmg·s = −½mv², s = v²/(2μg) = 25 : 5 = 5 m. ~~ sqrt(25)==5 and 25/(2*.25*10)==5
?tl Một quả cầu 0,5 kg treo ở đầu dây dài 0,8 m. Kéo lệch để dây nằm ngang rồi thả nhẹ, g = 10 m/s², bỏ qua cản. Tính tốc độ ở vị trí thấp nhất và ở vị trí dây hợp với phương thẳng đứng góc 60°.
> Mốc ở vị trí thấp nhất, W = mgl.<br>Thấp nhất: v = √(2 · 10 · 0,8) = 4 m/s.<br>Ở góc 60°: độ giảm độ cao là l cos 60° = 0,4 m nên v = √(2 · 10 · 0,4) ≈ 2,83 m/s. ~~ gan(sqrt(16),4) and gan(sqrt(8),2.83)
# nc | Bài tập vận dụng | Nâng cao | 35
? Từ mặt đất ném vật lên thẳng đứng với tốc độ v₀, lực cản không khí không đổi bằng 0,25 trọng lượng. Độ cao cực đại bằng bao nhiêu phần độ cao khi không có lực cản?
= 80% ~~ 100/1.25
- 75% ;; 25% ;; 125%
> ½mv₀² = (mg + 0,25mg)H' nên H' = H/1,25 = 0,8H.
? Một quả bóng mỗi lần nảy giữ lại 81% cơ năng. Thả từ độ cao 1 m, sau lần nảy thứ hai bóng lên cao khoảng
= 0,66 m ~~ .81**2
- 0,81 m ;; 0,62 m ;; 0,90 m
> 0,81² ≈ 0,656 m.
? Vòng xiếc bán kính R nhẵn nối với dốc. Vật trượt từ nghỉ muốn có tốc độ tối thiểu √(gR) tại đỉnh vòng thì phải thả từ độ cao tối thiểu
= 2,5R ~~ 2+.5
- 2R ;; 3R ;; 1,5R
> mgh = mg·2R + ½m·gR nên h = 2,5R.
? Tại độ cao h, vật rơi tự do có động năng bằng nửa thế năng (mốc ở mặt đất). Độ cao lúc thả là
= 1,5h ~~ 1+.5
- 2h ;; 3h ;; 1,25h
> W = W<sub>t</sub> + 0,5W<sub>t</sub> = 1,5mgh.
?ds Xe trượt 40 kg (kể cả người) thả nhẹ từ A cao 15 m, qua B ở chân dốc với tốc độ 16 m/s, rồi lên dốc C và dừng ở độ cao 11 m, g = 10 m/s².
+ Cơ năng ở A (mốc ở B) là 6 000 J. > 400 · 15. ~~ 400*15==6000
+ Cơ năng hao hụt từ A đến B là 880 J. > 6 000 − ½ · 40 · 256 = 880. ~~ 6000-.5*40*256==880
- Cơ năng hao hụt từ B đến C là 1 600 J. > 5 120 − 4 400 = 720 J. ~~ 5120-4400==1600
+ Tổng nhiệt tỏa ra trên cả đường khoảng 1 600 J. > 6 000 − 4 400. ~~ 6000-4400==1600
?so Vật 1 kg được thả từ độ cao 8 m, lực cản không khí trung bình 1 N, g = 10 m/s². Tính tốc độ khi chạm đất. | sqrt(2*9*8) | m/s
> ½v² = (10 − 1) · 8 = 72 nên v = 12 m/s.
?so Người chơi bungee 60 kg nhảy từ cầu, dây bắt đầu căng sau khi rơi 20 m, g = 10 m/s², bỏ qua cản. Tính động năng lúc dây bắt đầu căng theo kJ. | 600*20/1000 | kJ
> W<sub>đ</sub> = 600 · 20 = 12 000 J = 12 kJ.
?tl Một vật nhỏ trượt không ma sát từ đỉnh dốc cao h = 2 m nối với một mặt phẳng nghiêng khác góc 30° có hệ số ma sát trượt 0,2. Tính quãng đường vật đi lên được trên mặt phẳng nghiêng thứ hai, g = 10 m/s².
> Cơ năng ở chân dốc: mgh. Khi đi lên đoạn s: mgh = mg s sin 30° + μmg s cos 30°.<br>$s = \dfrac{h}{\sin 30^\circ + 0,2 \cos 30^\circ} = \dfrac{2}{0,5 + 0,173} \approx 2,97$ m. ~~ gan(2/(sd(30)+.2*cd(30)),2.97)
?tl Thiết kế một thí nghiệm đơn giản (dùng con lắc và thước) để kiểm tra định luật bảo toàn cơ năng. Nêu cách làm và dự đoán kết quả.
> Treo quả nặng nhỏ bằng dây mảnh trước một tấm bìa có kẻ vạch ngang. Kéo quả nặng đến độ cao h₁ (đánh dấu) rồi thả nhẹ, quan sát độ cao h₂ ở phía bên kia.<br>Dự đoán: h₂ xấp xỉ h₁, nhỏ hơn một chút do lực cản. Có thể chặn dây bằng một cái đinh ở giữa: quả nặng vẫn lên xấp xỉ độ cao cũ. Lặp lại nhiều lần, lấy trung bình để giảm sai số.
""")
