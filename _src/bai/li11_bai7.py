from ly11 import bai
B = bai(7, "Bài tập về sự chuyển hóa năng lượng trong dao động điều hòa", "🧮", """
📊 | Đồ thị năng lượng | Đọc W, A, chu kì từ đồ thị
🔢 | Tỉ số động năng, thế năng | Tìm li độ, tốc độ
🕰️ | Con lắc lò xo, con lắc đơn | Tính k, m, l, g
""", r"""
@@ I. Ôn kiến thức
@ Hoạt động 1. Vị trí đặc biệt
Chọn li độ ứng với mỗi tỉ số (A là biên độ).
% A | A/√2 | A/2 | A√3/2 | 0
* Động năng bằng 0: độ lớn li độ bằng :: A
* Động năng bằng thế năng: độ lớn li độ bằng :: A/√2
* Động năng bằng 3 lần thế năng: độ lớn li độ bằng :: A/2
* Thế năng bằng 3 lần động năng: độ lớn li độ bằng :: A√3/2
* Thế năng bằng 0: độ lớn li độ bằng :: 0
@ Hoạt động 2. Công thức cần nhớ
: a) Cơ năng: W = ½mω²A² = ½m·[[(v cực đại)²|(a cực đại)²|A²]].
: b) Con lắc lò xo: k = [[mω²|m/ω²|mω]]; W = [[½kA²|½kA|kA²]].
: c) Con lắc đơn góc nhỏ: ω² = [[g/l|l/g|gl]]; thế năng W<sub>t</sub> = [[mgl(1 − cosα)|mglcosα|mgl]].
: d) Động năng và thế năng biến thiên với chu kì [[T/2|T|2T]].
@@ II. Các dạng bài tập
@ Dạng 1. Cho phương trình dao động
Con lắc lò xo m = 1 kg, x = 10cos(10t) (cm).
~ gan(.5*100*.01, .5)
: a) k = [[100 N/m|10 N/m|1000 N/m]]; W = [[0,5 J|5 J|1 J]].
: b) Động năng cực đại bằng [[0,5 J|1 J|0,25 J]], tại x = [[0|±10 cm|±5 cm]].
: c) Khi x = 6 cm: W<sub>t</sub> = [[0,18 J|0,36 J|0,3 J]], W<sub>đ</sub> = [[0,32 J|0,14 J|0,2 J]].
@ Dạng 2. Đọc đồ thị năng lượng theo thời gian
{{dt([(DO,"Wđ",lambda s: 20*(1-cos(2*pi*s/.4))),(XA,"Wt",lambda s: 20*(1+cos(2*pi*s/.4)))],(0,1,.1),(0,40,10),"t (s)","W (mJ)")}}
: a) Cơ năng: [[40 mJ|20 mJ|80 mJ]].
: b) Chu kì của động năng: [[0,4 s|0,8 s|0,2 s]] nên chu kì dao động T = [[0,8 s|0,4 s|0,2 s]].
: c) Lúc t = 0 thế năng cực đại nên vật ở [[biên|vị trí cân bằng]].
: d) Hai đồ thị cắt nhau lần đầu lúc t = [[0,1 s|0,2 s|0,4 s]], khi đó W<sub>đ</sub> = W<sub>t</sub> = [[20 mJ|40 mJ|10 mJ]].
@ Dạng 3. Tìm đại lượng chưa biết
Vật 200 g dao động với cơ năng 90 mJ, tần số góc 10 rad/s.
~ gan(sqrt(2*.09/.2)/10, .0949) and gan(sqrt(.9), .949)
: a) v<sub>max</sub> = √(2W/m) ≈ [[0,95 m/s|0,9 m/s|0,3 m/s]].
: b) A = v<sub>max</sub>/ω ≈ [[9,5 cm|0,95 cm|95 cm]].
@w Dạng 4. Trình bày lời giải
Con lắc đơn dài 1 m, vật 100 g, dao động với biên độ góc 0,1 rad, g = 9,8 m/s². Tính cơ năng và tốc độ cực đại (dùng 1 − cosα₀ ≈ α₀²/2).
~ gan(.1*9.8*.005, 4.9e-3) and gan(sqrt(2*.0049/.1), .313)
> W = mgl(1 − cosα₀) ≈ ½mglα₀² = ½·0,1·9,8·1·0,01 = 4,9·10⁻³ J.<br>v_max = √(2W/m) = √0,098 ≈ 0,31 m/s.
@@ III. Vận dụng
@w Bài 1. Đo khối lượng trong trạng thái không trọng lượng
Trên tàu vũ trụ không dùng cân thường được. Phi hành gia ngồi vào ghế gắn lò xo và đo chu kì dao động. Ghế không người có chu kì 1,0 s, có phi hành gia chu kì 2,5 s, lò xo k = 600 N/m. Tính khối lượng phi hành gia.
~ gan(600/(4*pi**2)*(6.25-1), 79.8)
> m = kT² : 4π². Ghế: m₀ = 600·1 : 39,48 ≈ 15,2 kg. Cả hai: 600·6,25 : 39,48 ≈ 95,0 kg.<br>Khối lượng phi hành gia ≈ 79,8 kg.
@w Bài 2. Phân tích chuyển hóa năng lượng
Mô tả sự chuyển hóa năng lượng khi một em bé chơi xích đu, từ biên này sang biên kia (bỏ qua lực cản). Thực tế thì sao?
> Từ biên xuống vị trí thấp nhất: thế năng trọng trường giảm, động năng tăng, cực đại ở vị trí thấp nhất. Từ đó lên biên kia: động năng giảm, thế năng tăng. Cơ năng không đổi.<br>Thực tế có lực cản không khí, ma sát ở chỗ treo nên cơ năng giảm dần thành nhiệt, xích đu dừng nếu không được đẩy thêm.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Vật 0,2 kg dao động điều hòa với ω = 10 rad/s, A = 10 cm. Cơ năng là
= 0,1 J
- 0,2 J
- 1 J
- 0,01 J
~ gan(.5*.2*100*.01, .1)
> ½·0,2·100·0,01.
? Con lắc lò xo có cơ năng 0,08 J, biên độ 4 cm. Độ cứng lò xo là
= 100 N/m
- 50 N/m
- 200 N/m
- 4 N/m
~ gan(2*.08/.0016, 100)
> k = 2W : A².
? Khi vật có li độ bằng nửa biên độ thì thế năng bằng
= 1/4 cơ năng
- 1/2 cơ năng
- 3/4 cơ năng
- cơ năng
> W_t tỉ lệ với x².
? Khi vật có tốc độ bằng nửa tốc độ cực đại thì động năng bằng
= 1/4 cơ năng
- 1/2 cơ năng
- 3/4 cơ năng
- cơ năng
> W_đ tỉ lệ với v².
? Vật có thế năng bằng 3 lần động năng tại li độ có độ lớn
= A√3/2
- A/2
- A/√2
- A/3
> W_t = 3W/4.
? Đồ thị thế năng theo li độ của vật như hình. Cơ năng của vật là{{dt([(XA,"",lambda x: 3*x*x/4)],(-4,4,2),(0,12,3),"x (cm)","Wt (mJ)")}}
= 12 mJ
- 6 mJ
- 3 mJ
- 24 mJ
> Thế năng ở biên x = ±4 cm.
? Dao động x = 5cos(4πt) (cm). Động năng biến thiên với tần số
= 4 Hz
- 2 Hz
- 1 Hz
- 8 Hz
> f = 2 Hz, tần số động năng là 2f.
? Con lắc lò xo m = 0,5 kg, tốc độ cực đại 0,4 m/s. Thế năng cực đại là
= 0,04 J
- 0,08 J
- 0,1 J
- 0,2 J
~ gan(.25*.16, .04)
> Bằng động năng cực đại.
? Khi tăng khối lượng vật của con lắc lò xo lên 2 lần, giữ nguyên k và A thì cơ năng
= không đổi
- tăng 2 lần
- giảm 2 lần
- tăng 4 lần
> W = ½kA².
? Hai vật cùng khối lượng, cùng tần số, biên độ A₁ = 2A₂. Tỉ số cơ năng W₁/W₂ là
= 4
- 2
- 1/4
- 1/2
> W tỉ lệ với A².
? Con lắc đơn có chu kì 2 s ở nơi g = 9,8 m/s². Chiều dài dây khoảng
= 0,99 m
- 1,56 m
- 3,1 m
- 0,5 m
~ gan(9.8*4/(4*pi**2), .993)
> l = gT² : 4π².
? Con lắc lò xo có T = 0,2 s, m = 100 g. Lấy π² = 10. Độ cứng lò xo là
= 100 N/m
- 10 N/m
- 50 N/m
- 200 N/m
> k = 40·0,1 : 0,04.
? Một vật đang dao động điều hòa không ma sát có W_đ = 30 mJ, W_t = 10 mJ. Động năng cực đại là
= 40 mJ
- 30 mJ
- 20 mJ
- 10 mJ
> Bằng cơ năng.
? Trong một chu kì dao động, số lần động năng bằng thế năng là
= 4
- 2
- 1
- 8
> Mỗi vị trí ±A/√2 qua 2 lần.
? Con lắc lò xo k = 200 N/m, khi lò xo nằm ngang bị nén 3 cm thì thế năng đàn hồi là
= 0,09 J
- 0,18 J
- 6 J
- 900 J
~ gan(100*.0009, .09)
> ½·200·0,03².
?ds Vật 400 g dao động x = 6cos(10t + π/3) (cm).
+ Cơ năng là 72 mJ. > ½·0,4·100·0,0036.
+ Lúc t = 0 thế năng là 18 mJ. > x = A/2.
- Lúc t = 0 động năng là 18 mJ. > 72 − 18 = 54 mJ.
+ Tốc độ cực đại là 0,6 m/s. > 10·0,06.
~ gan(.5*.4*100*.0036, .072)
?ds Đồ thị động năng theo li độ của một con lắc lò xo như hình.{{dt([(DO,"",lambda x: 80-80*x*x/16)],(-4,4,2),(0,80,20),"x (cm)","Wđ (mJ)")}}
+ Biên độ là 4 cm. > Động năng bằng 0 tại ±4 cm.
+ Cơ năng là 80 mJ. > Đỉnh đồ thị.
+ Độ cứng lò xo là 100 N/m. > 2·0,08 : 0,0016.
- Tại x = 2 cm, thế năng là 40 mJ. > 80 : 4 = 20 mJ.
?ds Con lắc đơn dao động điều hòa, bỏ qua lực cản.
+ Cơ năng tỉ lệ với bình phương biên độ góc. > W ≈ ½mglα₀².
- Lực căng dây sinh công làm vật chuyển động. > Lực căng vuông góc với vận tốc, không sinh công.
+ Khi đi lên, động năng chuyển thành thế năng. > Tốc độ giảm, độ cao tăng.
- Chu kì con lắc phụ thuộc biên độ góc khi góc nhỏ. > Không phụ thuộc.
?so Vật 50 g dao động với tốc độ cực đại 0,8 m/s. Cơ năng là bao nhiêu mJ? | 16 | mJ
> ½·0,05·0,64 = 0,016 J = 16 mJ.
?so Con lắc có cơ năng 0,2 J. Động năng tại li độ x = A/2 là bao nhiêu? | .15 | J
> 3/4·0,2 = 0,15 J.
?so Con lắc lò xo k = 80 N/m có cơ năng 0,1 J. Biên độ là bao nhiêu xentimét? | 5 | cm
> A = √(0,2 : 80) = 0,05 m = 5 cm.
# vd | Bài tập vận dụng | Trung bình | 45
? Vật dao động biên độ 10 cm. Khi tốc độ bằng 60% tốc độ cực đại thì độ lớn li độ là
= 8 cm
- 6 cm
- 4 cm
- 5 cm
> W_t = 0,64W.
? Khoảng thời gian ngắn nhất giữa hai lần liên tiếp động năng bằng thế năng là 0,2 s. Tần số dao động là
= 1,25 Hz
- 5 Hz
- 2,5 Hz
- 0,8 Hz
> T/4 = 0,2 nên T = 0,8 s.
? Con lắc lò xo dao động biên độ 6 cm. Khi động năng bằng 2 lần thế năng thì độ lớn li độ là
= 2√3 cm
- 3 cm
- 2 cm
- 3√2 cm
> W_t = W/3, |x| = 6/√3.
? Vật 1 kg dao động có đồ thị li độ với A = 2 cm, T = 0,5 s. Lấy π² = 10. Cơ năng là
= 32 mJ
- 16 mJ
- 64 mJ
- 320 mJ
~ gan(.5*160*4e-4, .032)
> ω² = 160.
? Con lắc lò xo nằm ngang, khi vật ở vị trí x = 3 cm thì v = 40 cm/s, k = 50 N/m, m = 500 g. Cơ năng là
= 62,5 mJ
- 22,5 mJ
- 40 mJ
- 125 mJ
~ gan(.5*50*.0009+.25*.16, .0625)
> 22,5 + 40.
? Con lắc đơn dài 0,4 m, kéo lệch rồi thả nhẹ ở độ cao 5 cm so với vị trí thấp nhất. Lấy g = 10 m/s². Tốc độ khi qua vị trí thấp nhất là
= 1 m/s
- 2 m/s
- 0,5 m/s
- 2,8 m/s
> v = √(2·10·0,05).
? Hai con lắc lò xo giống nhau, biên độ 3 cm và 6 cm, cùng pha. Khi động năng con lắc 1 là 2 mJ thì động năng con lắc 2 là
= 8 mJ
- 4 mJ
- 2 mJ
- 1 mJ
> v₂ = 2v₁ tại mọi thời điểm.
? Dao động của vật có W_đ = 0,02sin²(5πt) (J). Chu kì dao động của vật là
= 0,4 s
- 0,2 s
- 0,8 s
- 5 s
> v tỉ lệ với sin(5πt) nên ω = 5π.
? Một vật dao động điều hòa, thế năng bằng động năng lần đầu lúc t = 0,05 s kể từ lúc ở biên. Chu kì là
= 0,4 s
- 0,2 s
- 0,1 s
- 0,8 s
> Từ A đến A/√2 mất T/8.
? Con lắc lò xo dao động biên độ A. Khi vật ở biên, giữ chặt điểm chính giữa lò xo. Sau đó thế năng đàn hồi của phần lò xo còn dao động bằng
= một nửa cơ năng ban đầu
- cơ năng ban đầu
- một phần tư cơ năng ban đầu
- hai lần cơ năng ban đầu
> Thế năng phân bố đều trên lò xo, nửa lò xo giữ một nửa năng lượng.
?ds Con lắc lò xo có đồ thị động năng theo thời gian như hình, m = 200 g, lúc t = 0 vật ở biên dương. Lấy π² = 10.{{dt([(DO,"",lambda s: 8*(1-cos(2*pi*s/.5)))],(0,1,.125),(0,16,4),"t (s)","Wđ (mJ)")}}
+ Chu kì dao động là 1 s. > Chu kì động năng là 0,5 s.
+ Cơ năng là 16 mJ. > Giá trị cực đại.
+ Biên độ khoảng 6,3 cm. > A² = 2·0,016 : (0,2·40) = 0,004 m².
- Lúc t = 0,25 s vật ở biên âm. > T/4, vật ở vị trí cân bằng.
~ gan(sqrt(.004), .0632)
?ds Con lắc lò xo nằm ngang k = 100 N/m, m = 1 kg. Từ vị trí cân bằng, truyền cho vật tốc độ 0,5 m/s.
+ Tần số góc là 10 rad/s. > √100.
+ Biên độ là 5 cm. > 0,5 : 10.
+ Cơ năng là 0,125 J. > ½·1·0,25.
- Khi lò xo dãn 3 cm, tốc độ là 0,3 m/s. > v = 10·√(25 − 9) = 40 cm/s.
?so Con lắc lò xo treo vật 100 g thì T = 0,3 s. Phải treo vật bao nhiêu gam để T = 0,6 s? | 400 | g
> T tỉ lệ với √m: m = 4·100 = 400 g.
?so Vật dao động có cơ năng 50 mJ. Khi x = 2 cm thì thế năng là 8 mJ. Biên độ là bao nhiêu xentimét? | 5 | cm
> A² = x²·W/W_t = 4·50 : 8 = 25, A = 5 cm.
?so Con lắc đơn dài 1 m ở nơi có g = 10 m/s², tốc độ cực đại 0,4 m/s. Độ cao lớn nhất so với vị trí cân bằng là bao nhiêu milimét? | 8 | mm
> h = v² : 2g = 0,16 : 20 = 0,008 m = 8 mm.
?tl Con lắc lò xo nằm ngang m = 250 g, k = 100 N/m. Kéo vật khỏi vị trí cân bằng 5 cm rồi thả nhẹ lúc t = 0. a) Viết phương trình dao động. b) Tính động năng lúc t = π/60 s.
~ gan(5*cos(pi/3), 2.5) and gan(50*(.0025-.000625), .09375)
> a) ω = 20 rad/s, A = 5 cm, chọn chiều dương theo chiều kéo: φ = 0, x = 5cos(20t) (cm).<br>b) x = 5cos(π/3) = 2,5 cm = A/2 nên W_đ = ¾W. W = ½·100·0,05² = 0,125 J, W_đ ≈ 0,094 J.
?tl Một con lắc đơn có dây dài 1,2 m, vật 50 g. Kéo dây lệch 30° rồi thả nhẹ, g = 9,8 m/s². Tính tốc độ tại vị trí cân bằng và khi dây lệch 15°.
~ gan(sqrt(2*9.8*1.2*(1-cos(pi/6))), 1.775) and gan(sqrt(2*9.8*1.2*(cos(pi/12)-cos(pi/6))), 1.53)
> Vị trí cân bằng: v = √[2gl(1 − cos30°)] = √(23,52·0,134) ≈ 1,78 m/s.<br>Tại 15°: v = √[2gl(cos15° − cos30°)] = √(23,52·0,0999) ≈ 1,53 m/s.
# nc | Bài tập nâng cao | Nâng cao | 40
? Con lắc lò xo dao động biên độ A. Khi vật qua vị trí cân bằng, giữ chặt điểm chính giữa lò xo. Biên độ mới là
= A/√2
- A/2
- A√2
- A
> v không đổi, độ cứng mới 2k: ½·2k·A'² = ½kA².
? Hai dao động có W₁ = 4W₂, cùng khối lượng, T₁ = T₂/2. Tỉ số biên độ A₁/A₂ là
= 1
- 2
- 4
- 1/2
> W tỉ lệ với A²/T²: 4 = (A₁/A₂)²·4.
? Tại thời điểm t, W_đ = 3W_t; sau đó 0,1 s lần đầu tiên W_đ = W_t, vật đi ra biên trong khoảng đó. Chu kì là
= 2,4 s
- 1,2 s
- 0,8 s
- 0,6 s
> Từ A/2 đến A/√2: pha đổi từ 60° xuống 45°, tức 15° = T/24 = 0,1 s.
? Con lắc lò xo thẳng đứng dao động biên độ A nhỏ hơn độ dãn Δl₀ ở vị trí cân bằng. Chọn mốc thế năng tại vị trí cân bằng thì tổng thế năng (trọng trường và đàn hồi) tại li độ x là
= ½kx²
- ½k(Δl₀ + x)²
- mgx
- ½kx² + mgx
> Phần mgx và kΔl₀x triệt tiêu.
?ds Con lắc lò xo k = 50 N/m, vật m₁ = 300 g trên mặt ngang nhẵn, đang dao động biên độ 10 cm. Khi vật ở biên, đặt nhẹ vật m₂ = 200 g dính lên m₁.
+ Biên độ dao động vẫn là 10 cm. > Tại biên vận tốc bằng 0.
+ Cơ năng không đổi. > ½kA².
- Tốc độ cực đại không đổi. > ω giảm nên v_max giảm.
+ Tần số góc mới là 10 rad/s. > √(50 : 0,5).
?so Con lắc lò xo có W = 0,1 J. Trong một chu kì T = 1,2 s, khoảng thời gian động năng không nhỏ hơn 0,075 J là bao nhiêu? | .4 | s
> W_đ ≥ ¾W khi |x| ≤ A/2, thời gian T/3 = 0,4 s.
?so Con lắc lò xo dao động có đồ thị W_đ và W_t theo t cắt nhau tại các thời điểm liên tiếp cách nhau 0,05 s, m = 100 g. Lấy π² = 10. Độ cứng lò xo là bao nhiêu? | 100 | N/m
> T = 0,2 s; k = mω² = 0,1·1000 = 100 N/m.
?tl Con lắc lò xo nằm ngang dao động. Lúc t₁ vật có động năng 27 mJ, thế năng 9 mJ và đang đi ra biên. Tìm khoảng thời gian ngắn nhất (theo T) đến khi động năng bằng 9 mJ, thế năng bằng 27 mJ. Nếu m = 200 g, khoảng thời gian đó là 0,05 s thì biên độ là bao nhiêu (π² = 10)?
~ gan(sqrt(.00324), .0569) and gan(2*.036/.2/(40/.36), .00324)
> W = 36 mJ. Lúc đầu W_t = W/4: |x| = A/2. Lúc sau W_t = ¾W: |x| = A√3/2. Pha đổi từ 60° xuống 30°: T/12.<br>T = 0,6 s, ω² = 40 : 0,36 ≈ 111 (rad/s)².<br>A² = 2W : (mω²) = 0,072 : 22,2 ≈ 3,24·10⁻³, A ≈ 5,7 cm.
?tl Viên đạn 10 g bay ngang với tốc độ v₀ cắm vào khối gỗ 990 g gắn với lò xo k = 100 N/m nằm ngang trên mặt nhẵn. Lò xo bị nén nhiều nhất 20 cm. Tính v₀.
~ gan(.2*10*100, 200)
> Sau va chạm khối lượng 1 kg, ω = 10 rad/s, V = ωA = 10·0,2 = 2 m/s.<br>Bảo toàn động lượng: 0,01·v₀ = 1·2 nên v₀ = 200 m/s.
""")
