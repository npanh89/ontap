from ly11 import bai
B = bai(5, "Động năng. Thế năng. Sự chuyển hóa năng lượng trong dao động điều hòa", "🔄", """
🏃 | Động năng | Cực đại ở vị trí cân bằng
🗻 | Thế năng | Cực đại ở hai biên
⚖️ | Cơ năng | W = ½mω²A², được bảo toàn
🕰️ | Con lắc lò xo, con lắc đơn | Tần số góc và chu kì
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Động năng và thế năng
$W_đ = \dfrac12mv^2 = \dfrac12m\omega^2(A^2 - x^2)$; $W_t = \dfrac12m\omega^2x^2$
: a) Ở vị trí cân bằng, động năng [[cực đại|bằng 0|bằng thế năng]], thế năng (mốc ở vị trí cân bằng) [[bằng 0|cực đại]].
: b) Ở hai biên, động năng [[bằng 0|cực đại]], thế năng [[cực đại|bằng 0]].
: c) Khi vật đi từ biên về vị trí cân bằng, [[thế năng chuyển hóa thành động năng|động năng chuyển hóa thành thế năng]].
: d) Đồ thị của thế năng theo li độ là một phần đường [[parabol|thẳng|hình sin|elip]].
@ Hoạt động 2. Cơ năng
{{dt([(DO,"Wđ",lambda x: 1-x*x/16),(XA,"Wt",lambda x: x*x/16),(LA,"W",lambda x: 1)],(-4,4,1),(0,1,.25),"x (cm)","W (J)")}}
: a) Cơ năng W = W<sub>đ</sub> + W<sub>t</sub> = [[½mω²A²|½mωA|mω²A²|½mω²A]].
: b) Khi bỏ qua ma sát, cơ năng [[không đổi|tăng dần|giảm dần]].
: c) Biên độ tăng gấp đôi thì cơ năng [[tăng 4 lần|tăng 2 lần|không đổi]].
: d) Từ đồ thị: W = [[1 J|0,5 J|4 J]], A = [[4 cm|8 cm|2 cm]]; khi x = 2 cm thì W<sub>t</sub> = [[0,25 J|0,5 J|0,75 J]].
! động năng và thế năng biến thiên tuần hoàn với tần số gấp đôi tần số dao động (chu kì T/2).
@ Hoạt động 3. Con lắc lò xo
{{lo_xo()}}
: a) Con lắc lò xo gồm vật khối lượng m gắn vào lò xo độ cứng k. Bỏ qua ma sát, tần số góc ω = [[√(k/m)|√(m/k)|k/m]], chu kì $T = 2\pi\sqrt{\dfrac mk}$.
: b) Thế năng đàn hồi: W<sub>t</sub> = [[½kx²|kx²|½kx]], cơ năng W = [[½kA²|½kA|kA²]].
: c) Tăng khối lượng vật lên 4 lần thì chu kì [[tăng 2 lần|tăng 4 lần|giảm 2 lần]].
@ Hoạt động 4. Con lắc đơn
{{don()}}
: a) Với dao động biên độ góc nhỏ (khoảng dưới 10°), con lắc đơn dao động điều hòa với ω = [[√(g/l)|√(l/g)|g/l]], chu kì $T = 2\pi\sqrt{\dfrac lg}$.
: b) Chu kì con lắc đơn [[không phụ thuộc|phụ thuộc]] khối lượng vật nặng.
: c) Thế năng của con lắc đơn là thế năng [[trọng trường|đàn hồi|điện]]. Ở vị trí A (biên), vật có [[thế năng cực đại|động năng cực đại]].
: d) Tăng chiều dài dây lên 4 lần thì chu kì [[tăng 2 lần|tăng 4 lần|không đổi]].
@@ II. Luyện tập
@ Bài 1. Con lắc lò xo
m = 400 g, k = 40 N/m, A = 8 cm.
~ gan(sqrt(40/.4), 10) and gan(.5*40*.08**2, .128) and gan(.5*40*.04**2, .032)
: a) ω = [[10 rad/s|100 rad/s|0,1 rad/s]]; v<sub>max</sub> = [[0,8 m/s|8 m/s|0,08 m/s]].
: b) Cơ năng W = [[0,128 J|0,256 J|1280 J]].
: c) Khi x = 4 cm: W<sub>t</sub> = [[0,032 J|0,064 J|0,128 J]], W<sub>đ</sub> = [[0,096 J|0,064 J|0,032 J]].
@w Bài 2. Trình bày lời giải
Một vật 200 g dao động điều hòa x = 5cos(10t) (cm). Tính cơ năng; tìm li độ tại đó động năng bằng 3 lần thế năng.
~ gan(.5*.2*100*.0025, .025)
> W = ½mω²A² = ½·0,2·100·0,05² = 0,025 J.<br>W_đ = 3W_t nên W = 4W_t, A² = 4x², x = ±A/2 = ±2,5 cm.
@@ III. Vận dụng
@w Bài 3. Đồng hồ quả lắc
Đồng hồ quả lắc (coi như con lắc đơn) chạy chậm. Cần tăng hay giảm chiều dài con lắc để đồng hồ chạy đúng? Vì sao?
> Đồng hồ chạy chậm nghĩa là chu kì con lắc lớn hơn chu kì đúng. Vì T = 2π√(l/g), cần giảm chiều dài l (vặn ốc cho quả lắc lên cao một chút) để T giảm.
@w Bài 4. Đo g bằng con lắc đơn
Con lắc đơn dài 1,00 m dao động góc nhỏ thực hiện 50 dao động trong 100,4 s. Tính gia tốc rơi tự do.
~ gan(4*pi**2/2.008**2, 9.79)
> T = 100,4 : 50 = 2,008 s. g = 4π²l : T² = 39,48 : 4,032 ≈ 9,79 m/s².
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Cơ năng của vật dao động điều hòa bằng
= $W = \dfrac12m\omega^2A^2$
- $W = \dfrac12m\omega A^2$
- $W = m\omega^2A^2$
- $W = \dfrac12m\omega^2A$
> Bằng động năng cực đại ½m(ωA)².
? Khi vật dao động điều hòa qua vị trí cân bằng thì
= động năng cực đại, thế năng bằng 0
- động năng bằng 0, thế năng cực đại
- động năng bằng thế năng
- cả hai đều cực đại
> Mốc thế năng ở vị trí cân bằng.
? Khi vật đi từ vị trí cân bằng ra biên thì
= động năng chuyển hóa thành thế năng
- thế năng chuyển hóa thành động năng
- cả động năng và thế năng đều tăng
- cơ năng giảm dần
> Tốc độ giảm, |x| tăng.
? Bỏ qua ma sát, cơ năng của vật dao động điều hòa
= không đổi theo thời gian
- biến thiên với chu kì T
- biến thiên với chu kì T/2
- giảm dần
> Cơ năng được bảo toàn.
? Biên độ dao động tăng 3 lần (tần số không đổi) thì cơ năng
= tăng 9 lần
- tăng 3 lần
- tăng 6 lần
- không đổi
> W tỉ lệ với A².
? Tần số góc của con lắc lò xo là
= $\omega = \sqrt{\dfrac km}$
- $\omega = \sqrt{\dfrac mk}$
- $\omega = 2\pi\sqrt{\dfrac km}$
- $\omega = \dfrac km$
> Từ a = −(k/m)x.
? Chu kì dao động nhỏ của con lắc đơn là
= $T = 2\pi\sqrt{\dfrac lg}$
- $T = 2\pi\sqrt{\dfrac gl}$
- $T = \sqrt{\dfrac lg}$
- $T = \dfrac{1}{2\pi}\sqrt{\dfrac lg}$
> ω = √(g/l).
? Thế năng của con lắc lò xo nằm ngang (mốc ở vị trí cân bằng) là
= $W_t = \dfrac12kx^2$
- $W_t = kx^2$
- $W_t = \dfrac12kx$
- $W_t = \dfrac12mx^2$
> Thế năng đàn hồi.
? Con lắc lò xo k = 100 N/m, A = 4 cm có cơ năng
= 0,08 J
- 0,16 J
- 800 J
- 2 J
~ gan(.5*100*.0016, .08)
> ½·100·0,04².
? Con lắc lò xo có m = 0,25 kg, k = 25 N/m. Tần số góc là
= 10 rad/s
- 100 rad/s
- 0,1 rad/s
- 5 rad/s
> √(25 : 0,25).
? Chu kì con lắc đơn **không** phụ thuộc vào
= khối lượng vật nặng
- chiều dài dây treo
- gia tốc trọng trường
- vị trí địa lí đặt con lắc
> T = 2π√(l/g).
? Động năng của vật dao động điều hòa với chu kì T biến thiên tuần hoàn với chu kì
= T/2
- T
- 2T
- T/4
> Mỗi chu kì động năng cực đại hai lần.
? Đồ thị động năng của vật dao động điều hòa theo li độ có dạng
= một phần parabol, bề lõm hướng xuống
- một phần parabol, bề lõm hướng lên
- đoạn thẳng
- đường elip
> W_đ = ½mω²(A² − x²).
? Con lắc đơn dài 1 m ở nơi có g = π² m/s² có chu kì
= 2 s
- 1 s
- 2π s
- 0,5 s
> T = 2π√(1/π²).
? Vật 0,1 kg dao động điều hòa có tốc độ cực đại 2 m/s. Cơ năng là
= 0,2 J
- 0,4 J
- 0,1 J
- 2 J
> ½·0,1·4.
?ds Con lắc lò xo nằm ngang m = 100 g, k = 40 N/m, A = 5 cm, bỏ qua ma sát.
+ Tần số góc là 20 rad/s. > √(40 : 0,1).
+ Cơ năng là 0,05 J. > ½·40·0,0025.
- Tốc độ cực đại là 10 m/s. > 20·0,05 = 1 m/s.
+ Khi x = 3 cm, động năng là 0,032 J. > 0,05 − ½·40·0,0009 = 0,05 − 0,018.
?ds Con lắc đơn dao động nhỏ, bỏ qua lực cản.
+ Tại vị trí thấp nhất, động năng cực đại. > Tốc độ lớn nhất.
- Tại vị trí biên, cơ năng bằng 0. > Cơ năng bằng thế năng cực đại.
- Tăng khối lượng vật gấp đôi thì chu kì tăng. > Chu kì không đổi.
+ Đưa con lắc lên núi cao thì chu kì tăng nhẹ. > g giảm.
?ds Đồ thị thế năng theo li độ của một vật như hình.{{dt([(XA,"",lambda x: 8*x*x/100)],(-10,10,5),(0,8,2),"x (cm)","Wt (mJ)")}}
+ Biên độ dao động là 10 cm. > Li độ xa nhất.
+ Cơ năng của vật là 8 mJ. > Thế năng cực đại.
- Khi x = 5 cm, động năng là 2 mJ. > W_t = 2 mJ, W_đ = 6 mJ.
+ Khi x = 0, động năng là 8 mJ. > Bằng cơ năng.
?so Con lắc lò xo k = 50 N/m dao động biên độ 6 cm. Cơ năng bằng bao nhiêu mJ? | .5*50*.0036*1e3 | mJ
> W = ½·50·0,06² = 0,09 J = 90 mJ.
?so Con lắc có cơ năng 0,5 J. Khi thế năng là 0,18 J thì động năng là bao nhiêu? | .32 | J
> 0,5 − 0,18 = 0,32 J.
?so Con lắc đơn dài 1,6 m ở nơi g = 10 m/s². Tần số góc là bao nhiêu? | 2.5 | rad/s
> ω = √(10 : 1,6) = 2,5 rad/s.
# vd | Bài tập vận dụng | Trung bình | 45
? Vật dao động điều hòa biên độ A. Động năng bằng thế năng tại li độ có độ lớn
= A/√2
- A/2
- A√3/2
- A/4
> W = 2W_t nên A² = 2x².
? Khi li độ bằng một phần ba biên độ thì tỉ số động năng và thế năng là
= 8
- 9
- 3
- 1/8
> W_t = W/9, W_đ = 8W/9.
? Con lắc lò xo treo vật m₁ thì chu kì 0,6 s, treo vật m₂ thì chu kì 0,8 s. Treo cả hai vật thì chu kì là
= 1 s
- 1,4 s
- 0,2 s
- 0,48 s
> T² = T₁² + T₂².
? Con lắc đơn dài l có chu kì 2 s. Tăng chiều dài thêm 21% thì chu kì là
= 2,2 s
- 2,42 s
- 2,1 s
- 1,82 s
> √1,21 = 1,1.
? Trong cùng thời gian, con lắc đơn dài l₁ thực hiện 6 dao động, con lắc dài l₂ thực hiện 5 dao động. Tỉ số l₁/l₂ là
= 25/36
- 36/25
- 5/6
- 6/5
> T₁/T₂ = 5/6, l tỉ lệ với T².
? Vật dao động có đồ thị động năng theo thời gian với chu kì 0,5 s. Chu kì dao động của li độ là
= 1 s
- 0,5 s
- 0,25 s
- 2 s
> T = 2T_đ.
? Khoảng thời gian ngắn nhất giữa hai lần động năng bằng thế năng là
= T/4
- T/2
- T/8
- T
> Các vị trí ±A/√2 cách đều nhau góc 90°.
? Vật 500 g dao động với cơ năng 10 mJ. Tốc độ cực đại là
= 0,2 m/s
- 0,04 m/s
- 2 m/s
- 0,4 m/s
~ gan(sqrt(2*.01/.5), .2)
> v² = 2·0,01 : 0,5 = 0,04.
? Con lắc đơn có chiều dài l, biên độ góc α₀. Tốc độ vật khi qua vị trí cân bằng là
= $v = \sqrt{2gl(1-\cos\alpha_0)}$
- $v = \sqrt{gl(1-\cos\alpha_0)}$
- $v = \sqrt{2gl\cos\alpha_0}$
- $v = 2gl(1-\cos\alpha_0)$
> Bảo toàn cơ năng: mgl(1 − cosα₀) = ½mv².
? Một vật dao động điều hòa, khi x = 2 cm thì động năng bằng 0,6W (W là cơ năng). Khi x = 1 cm, động năng bằng
= 0,9W
- 0,8W
- 0,3W
- 0,7W
> W_t(2) = 0,4W nên W_t(1) = 0,1W.
?ds Con lắc lò xo có đồ thị động năng, thế năng theo li độ như hình, k = 50 N/m.{{dt([(DO,"Wđ",lambda x: 40-.4*x*x),(XA,"Wt",lambda x: .4*x*x)],(-10,10,5),(0,40,10),"x","W (mJ)",vx=["−A","−A/2","O","A/2","A"])}}
+ Cơ năng của con lắc là 40 mJ. > Giá trị cực đại của W_đ.
+ Biên độ dao động là 4 cm. > ½·50·A² = 0,04 nên A² = 1,6·10⁻³ m².
+ Hai đồ thị cắt nhau ở mức 20 mJ. > W_đ = W_t = W/2.
- Tại x bằng nửa biên độ, động năng là 20 mJ. > W_t = 10 mJ, W_đ = 30 mJ.
?ds Con lắc đơn dài 90 cm, vật 200 g, kéo lệch góc 60° rồi thả nhẹ, g = 10 m/s², bỏ qua lực cản.
+ Cơ năng (mốc ở vị trí cân bằng) là 0,9 J. > 0,2·10·0,9·(1 − 0,5).
+ Tốc độ khi qua vị trí cân bằng là 3 m/s. > √(2·10·0,45).
- Dao động này là dao động điều hòa. > Góc 60° lớn nên chỉ tuần hoàn, không điều hòa.
+ Khi dây lệch 60° phía bên kia, vật dừng lại tức thời. > Cơ năng bảo toàn.
?so Con lắc lò xo m = 200 g dao động với T = 0,4 s. Lấy π² = 10. Độ cứng lò xo là bao nhiêu? | .2*40/.16 | N/m
> k = 4π²m : T² = 40·0,2 : 0,16 = 50 N/m.
?so Vật dao động biên độ 10 cm. Li độ dương tại đó thế năng bằng 1/4 cơ năng là bao nhiêu? | 5 | cm
> x = A/2 = 5 cm.
?so Con lắc lò xo k = 100 N/m dao động biên độ 5 cm. Động năng khi li độ 3 cm là bao nhiêu mJ? | 80 | mJ
> ½·100·(0,0025 − 0,0009) = 0,08 J = 80 mJ.
?tl Con lắc lò xo nằm ngang k = 20 N/m, m = 200 g. Kéo vật lệch 6 cm khỏi vị trí cân bằng rồi truyền cho vật tốc độ 80 cm/s hướng về vị trí cân bằng. Tính cơ năng, biên độ và tốc độ cực đại.
~ gan(.5*20*.0036+.5*.2*.64, .1) and gan(sqrt(2*.1/20), .1)
> W = ½·20·0,06² + ½·0,2·0,8² = 0,036 + 0,064 = 0,1 J.<br>A = √(2W/k) = √0,01 = 0,1 m = 10 cm.<br>v_max = √(2W/m) = 1 m/s.
?tl Vật 100 g dao động điều hòa, đồ thị động năng theo thời gian có giá trị cực đại 20 mJ và chu kì 0,1π s. Tính chu kì, tần số góc và biên độ dao động.
~ gan(sqrt(2*.02/.1)/10, .0632)
> Chu kì dao động T = 2·0,1π = 0,2π s, ω = 10 rad/s.<br>½mω²A² = 0,02 J: A² = 0,04 : (0,1·100) = 4·10⁻³, A ≈ 0,063 m = 6,3 cm.
# nc | Bài tập nâng cao | Nâng cao | 40
? Với con lắc đơn dao động góc nhỏ, li độ cong s, thế năng (mốc ở vị trí cân bằng) gần đúng bằng
= $\dfrac12 m\dfrac gl s^2$
- $\dfrac12 mgl s^2$
- $\dfrac12 m\dfrac lg s^2$
- $mgls$
> 1 − cosα ≈ α²/2 và α = s/l.
? Thay vật của con lắc lò xo bằng vật nặng gấp 4 lần, kéo lệch cùng biên độ A rồi thả nhẹ. So với trước, tốc độ cực đại của vật
= giảm 2 lần
- giảm 4 lần
- tăng 2 lần
- không đổi
> Cơ năng ½kA² không đổi, v_max = A√(k/m).
? Lúc t = 0 vật ở biên dương. Thời điểm đầu tiên động năng bằng thế năng là
= T/8
- T/4
- T/6
- T/2
> |x| = A/√2, pha quay được 45°.
? Trong một chu kì, thời gian động năng lớn hơn hoặc bằng 3 lần thế năng là
= T/3
- T/2
- T/6
- 2T/3
> W_t ≤ W/4 khi |x| ≤ A/2.
?ds Con lắc đơn dài 1 m, vật 200 g, kéo lệch góc 0,1 rad rồi thả nhẹ, g = 9,8 m/s², bỏ qua lực cản.
+ Biên độ cong là 10 cm. > s₀ = lα₀ = 1·0,1.
+ Cơ năng khoảng 9,8 mJ. > ½·0,2·(9,8/1)·0,1².
+ Tốc độ cực đại khoảng 0,31 m/s. > ωs₀ = 3,13·0,1.
- Khi dây lệch 0,05 rad, động năng bằng thế năng. > Thế năng bằng 1/4 cơ năng nên động năng gấp 3 lần thế năng.
~ gan(.5*.2*9.8*.01, 9.8e-3) and gan(sqrt(9.8)*.1, .313)
?so Con lắc lò xo có k = 100 N/m, m = 250 g. Tại li độ 3 cm vật có tốc độ 80 cm/s. Biên độ dao động là bao nhiêu? | 5 | cm
~ gan(sqrt(.03**2+.64/400), .05)
> ω = √(100 : 0,25) = 20 rad/s. A² = x² + v²/ω² = 3² + (80 : 20)² = 25 nên A = 5 cm.
?so Hai con lắc đơn có chiều dài hơn kém nhau 30 cm. Trong cùng thời gian con lắc thứ nhất thực hiện 10 dao động, con lắc thứ hai 20 dao động. Chiều dài con lắc thứ hai là bao nhiêu? | 10 | cm
> l₁/l₂ = 4; l₁ − l₂ = 30 nên l₂ = 10 cm.
?tl Con lắc lò xo nằm ngang k = 100 N/m, m = 400 g, kéo lệch 6 cm rồi thả nhẹ. a) Tính cơ năng và tốc độ cực đại. b) Tìm li độ và tốc độ khi thế năng bằng 8 lần động năng.
~ gan(.5*100*.0036, .18) and gan(sqrt(2*.18/.4), .949) and gan(sqrt(2*.02/.4), .316)
> a) W = ½·100·0,06² = 0,18 J. v_max = √(2W/m) = √0,9 ≈ 0,95 m/s.<br>b) W_t = 8W_đ nên W_đ = W/9 = 0,02 J, W_t = 8W/9. Tốc độ v = v_max/3 ≈ 0,32 m/s.<br>x = ±A√(8/9) ≈ ±5,7 cm.
?tl Chứng minh rằng với góc nhỏ, con lắc đơn dao động điều hòa và tìm tần số góc.
> Thành phần trọng lực theo phương tiếp tuyến: F_t = −mg·sinα. Với α nhỏ (rad), sinα ≈ α = s/l, s là li độ cong.<br>ma = −mg·s/l nên a = −(g/l)s, có dạng a = −ω²s.<br>Vậy con lắc dao động điều hòa với $\omega = \sqrt{\dfrac gl}$, $T = 2\pi\sqrt{\dfrac lg}$.
""")
