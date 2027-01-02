from ly11 import bai
B = bai(3, "Vận tốc, gia tốc trong dao động điều hòa", "🏎️", """
🏎️ | Vận tốc | v = −ωA sin(ωt + φ), cực đại ở vị trí cân bằng
🎢 | Gia tốc | a = −ω²x, luôn hướng về vị trí cân bằng
🔗 | Hệ thức độc lập với thời gian | v² = ω²(A² − x²)
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Vận tốc
Từ phương trình x = A cos(ωt + φ): v = −ωA sin(ωt + φ).
: a) Trên đồ thị x – t, vận tốc tại thời điểm t bằng [[độ dốc của tiếp tuyến|diện tích dưới đồ thị|giá trị li độ]].
: b) Ở hai vị trí biên, vận tốc bằng [[0|ωA|−ωA]].
: c) Khi qua vị trí cân bằng, tốc độ [[lớn nhất, bằng ωA|nhỏ nhất, bằng 0|bằng ω²A]].
: d) Vận tốc [[sớm pha π/2|trễ pha π/2|ngược pha]] so với li độ.
@ Hoạt động 2. Gia tốc
$a = -\omega^2A\cos(\omega t + \varphi) = -\omega^2x$
: a) Gia tốc luôn [[ngược dấu|cùng dấu]] với li độ, nên luôn hướng về [[vị trí cân bằng|vị trí biên]].
: b) Độ lớn gia tốc [[tỉ lệ thuận|tỉ lệ nghịch]] với độ lớn li độ.
: c) Gia tốc có độ lớn cực đại a<sub>max</sub> = [[ω²A|ωA|ωA²]] tại [[hai biên|vị trí cân bằng]].
: d) Gia tốc [[ngược pha|cùng pha|vuông pha]] với li độ và [[sớm pha π/2|trễ pha π/2|cùng pha]] so với vận tốc.
@ Hoạt động 3. Đồ thị của x, v, a
{{dt([(DO,"x",cos_(1,2)),(XA,"v",cos_(1,2,pi/2)),(LA,"a",cos_(1,2,pi))],(0,4,.5),(-1,1,.5),"t (s)","x/A; v/(ωA); a/(ω²A)")}}
: a) Ba đồ thị có cùng [[chu kì|biên độ|pha ban đầu]].
: b) Lúc t = 0,5 s: x = [[0|cực đại|cực tiểu]], v có giá trị [[cực tiểu (−ωA)|0|cực đại (ωA)]], a = [[0|cực đại|cực tiểu]].
: c) Lúc t = 1 s: x = −A, v = [[0|ωA|−ωA]], a = [[ω²A|−ω²A|0]].
@ Hoạt động 4. Chuyển động nhanh dần, chậm dần
: a) Khi vật đi từ vị trí cân bằng ra biên: tốc độ [[giảm|tăng]], v và a [[trái dấu|cùng dấu]].
: b) Khi vật đi từ biên về vị trí cân bằng: tốc độ [[tăng|giảm]], v và a [[cùng dấu|trái dấu]].
: c) Chuyển động này [[không phải là chuyển động biến đổi đều|là chuyển động nhanh dần đều]], vì gia tốc thay đổi theo li độ.
@ Hoạt động 5. Hệ thức độc lập với thời gian
Từ sin²α + cos²α = 1 suy ra $\dfrac{x^2}{A^2} + \dfrac{v^2}{\omega^2A^2} = 1$.
: a) Biến đổi được v² = [[ω²(A² − x²)|ω²(A² + x²)|ω(A − x)]].
: b) Với A = 5 cm, ω = 4 rad/s, x = 3 cm: |v| = [[16 cm/s|20 cm/s|12 cm/s]].
@@ II. Luyện tập
@ Bài 1. Tính theo phương trình
Vật dao động x = 4cos(5πt) (cm). Lấy π² = 10.
: a) Tốc độ cực đại: v<sub>max</sub> = [[20π cm/s|4π cm/s|100π cm/s]].
: b) Gia tốc cực đại: a<sub>max</sub> = [[1000 cm/s²|200 cm/s²|20π cm/s²]] = [[10 m/s²|100 m/s²|1 m/s²]].
: c) Phương trình vận tốc: [[v = −20π sin(5πt) (cm/s)|v = 20π cos(5πt) (cm/s)|v = −4 sin(5πt) (cm/s)]].
: d) Khi x = 2 cm, a = [[−500 cm/s²|500 cm/s²|−1000 cm/s²]].
@w Bài 2. Trình bày lời giải
Một vật dao động điều hòa có tốc độ cực đại 31,4 cm/s và gia tốc cực đại 98,6 cm/s². Lấy π = 3,14. Tính tần số góc, biên độ và chu kì.
~ gan(98.6/31.4, 3.14) and gan(31.4/3.14, 10)
> ω = a_max : v_max = 98,6 : 31,4 ≈ 3,14 rad/s = π rad/s. A = v_max : ω = 10 cm. T = 2π : ω = 2 s.
@@ III. Vận dụng
@w Bài 3. Pít-tông động cơ
Pít-tông trong xi lanh động cơ chuyển động gần đúng là dao động điều hòa với biên độ 4 cm, tần số 50 Hz. Tính tốc độ cực đại và gia tốc cực đại. So sánh gia tốc này với g = 9,8 m/s².
~ gan(2*pi*50*.04, 12.6) and gan((100*pi)**2*.04, 3948) and gan(3948/9.8, 403)
> ω = 100π rad/s. v_max = 0,04·100π ≈ 12,6 m/s. a_max = ω²A = (100π)²·0,04 ≈ 3950 m/s², gấp khoảng 400 lần g. Vì vậy pít-tông phải nhẹ và bền.
@w Bài 4. Vật trên sàn rung
Một đồng xu đặt trên tấm ván nằm ngang dao động điều hòa theo phương thẳng đứng. Với điều kiện nào thì đồng xu bắt đầu nảy khỏi ván? Ở vị trí nào?
> Ván đi lên rồi chậm lại với gia tốc hướng xuống lớn nhất ω²A ở vị trí cao nhất. Khi ω²A > g, trọng lực không đủ tạo gia tốc đó cho đồng xu nên đồng xu rời ván. Hiện tượng bắt đầu ở vị trí biên trên khi ω²A vừa vượt g.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Vật dao động x = A cos(ωt + φ). Vận tốc của vật là
= v = −ωA sin(ωt + φ)
- v = ωA sin(ωt + φ)
- v = −ω²A cos(ωt + φ)
- v = ωA cos(ωt + φ)
> Đạo hàm của x theo t.
? Gia tốc của vật dao động điều hòa liên hệ với li độ theo
= a = −ω²x
- a = ω²x
- a = −ωx
- a = −ω²x²
> Gia tốc luôn trái dấu với li độ.
? Tốc độ cực đại của vật dao động điều hòa là
= ωA
- ω²A
- ωA²
- A/ω
> Khi |sin| = 1.
? Độ lớn gia tốc cực đại của vật dao động điều hòa là
= ω²A
- ωA
- ωA²
- ω²A²
> Khi vật ở biên.
? Khi vật dao động điều hòa qua vị trí cân bằng thì
= tốc độ cực đại, gia tốc bằng 0
- tốc độ bằng 0, gia tốc cực đại
- tốc độ và gia tốc đều cực đại
- tốc độ và gia tốc đều bằng 0
> x = 0 nên a = 0, |v| = ωA.
? Khi vật dao động điều hòa ở vị trí biên thì
= vận tốc bằng 0, độ lớn gia tốc cực đại
- vận tốc cực đại, gia tốc bằng 0
- vận tốc và gia tốc đều bằng 0
- vận tốc và gia tốc đều cực đại
> |x| = A.
? Vectơ gia tốc của vật dao động điều hòa luôn
= hướng về vị trí cân bằng
- hướng ra xa vị trí cân bằng
- cùng chiều chuyển động
- ngược chiều chuyển động
> a = −ω²x.
? So với li độ, vận tốc trong dao động điều hòa
= sớm pha π/2
- trễ pha π/2
- cùng pha
- ngược pha
> −sinα = cos(α + π/2).
? So với li độ, gia tốc trong dao động điều hòa
= ngược pha
- cùng pha
- sớm pha π/2
- trễ pha π/2
> a = −ω²x.
? Vật dao động x = 5cos(10t) (cm). Tốc độ cực đại là
= 50 cm/s
- 5 cm/s
- 500 cm/s
- 15 cm/s
> ωA = 10·5.
? Vật dao động x = 2cos(10t) (cm). Gia tốc cực đại là
= 2 m/s²
- 20 m/s²
- 0,2 m/s²
- 200 m/s²
> 100·2 = 200 cm/s².
? Hệ thức đúng giữa li độ và vận tốc là
= $A^2 = x^2 + \dfrac{v^2}{\omega^2}$
- $A^2 = x^2 + \omega^2v^2$
- $A^2 = v^2 + \dfrac{x^2}{\omega^2}$
- $A^2 = x^2 - \dfrac{v^2}{\omega^2}$
> Từ sin² + cos² = 1.
? Khi vật dao động điều hòa đi từ vị trí cân bằng ra biên thì
= tốc độ giảm, độ lớn gia tốc tăng
- tốc độ tăng, độ lớn gia tốc giảm
- tốc độ và độ lớn gia tốc đều tăng
- tốc độ và độ lớn gia tốc đều giảm
> |x| tăng.
? Đồ thị gia tốc a theo li độ x của vật dao động điều hòa là
= đoạn thẳng có độ dốc âm, đi qua gốc tọa độ
- đường hình sin
- đường elip
- đường parabol
> a = −ω²x với x từ −A đến A.
? Vật có ω = 2π rad/s, li độ x = −3 cm. Lấy π² = 10. Gia tốc của vật là
= 1,2 m/s²
- −1,2 m/s²
- 0,12 m/s²
- 12 m/s²
> −40·(−3) = 120 cm/s².
?ds Vật dao động x = 6cos(2πt) (cm), lấy π² = 10.
+ Tốc độ cực đại là 12π cm/s. > 2π·6.
+ Gia tốc cực đại là 240 cm/s². > 40·6.
- Lúc t = 0 vận tốc của vật là 12π cm/s. > Lúc t = 0 vật ở biên, v = 0.
- Lúc t = 0,25 s gia tốc của vật là −240 cm/s². > x = 0 nên a = 0.
?ds Xét chuyển động của vật dao động điều hòa.
+ Vận tốc đổi chiều tại hai vị trí biên. > Vật dừng rồi quay lại.
+ Gia tốc đổi chiều khi vật qua vị trí cân bằng. > x đổi dấu.
- Từ biên về vị trí cân bằng vật chuyển động nhanh dần đều. > Nhanh dần nhưng gia tốc thay đổi.
+ Vận tốc và gia tốc cùng dấu khi vật đi về vị trí cân bằng. > Chuyển động nhanh dần.
?ds Đồ thị vận tốc của một vật dao động điều hòa như hình.{{dt([(XA,"",cos_(20,2))],(0,4,.5),(-20,20,10),"t (s)","v (cm/s)")}}
+ Tốc độ cực đại là 20 cm/s. > Đỉnh đồ thị.
+ Chu kì dao động là 2 s. > Hai đỉnh liên tiếp cách nhau 2 s.
- Lúc t = 0 vật ở biên dương. > Tốc độ cực đại nên vật ở vị trí cân bằng.
+ Biên độ dao động khoảng 6,4 cm. > 20 : π.
~ gan(20/pi, 6.37)
?so Vật dao động biên độ 8 cm, tần số góc 5 rad/s. Tốc độ cực đại là bao nhiêu cm/s? | 40 | cm/s
> 5·8 = 40 cm/s.
?so Vật dao động có ω = 10 rad/s, A = 5 cm. Tốc độ khi x = 4 cm là bao nhiêu cm/s? | 30 | cm/s
> v = 10√(25 − 16) = 30 cm/s.
?so Vật có gia tốc −80 cm/s² khi li độ 5 cm. Tần số góc là bao nhiêu? | 4 | rad/s
> ω² = 80 : 5 = 16, ω = 4 rad/s.
# vd | Bài tập vận dụng | Trung bình | 45
? Vật dao động có v_max = 60 cm/s, a_max = 3 m/s². Biên độ dao động là
= 12 cm
- 20 cm
- 5 cm
- 18 cm
> ω = 300 : 60 = 5 rad/s; A = 60 : 5.
? Vật dao động điều hòa biên độ A. Khi tốc độ bằng nửa tốc độ cực đại thì độ lớn li độ là
= A√3/2
- A/2
- A√2/2
- A/4
> x² = A² − A²/4.
? Vật dao động x = 10cos(2πt + π/3) (cm). Vận tốc tại t = 0 là
= −10π√3 cm/s
- 10π√3 cm/s
- −10π cm/s
- −20π cm/s
~ gan(-20*pi*sin(pi/3), -10*pi*sqrt(3))
> v = −20πsin(π/3).
? Khi li độ là 3 cm thì tốc độ là 40 cm/s, khi li độ là 4 cm thì tốc độ là 30 cm/s. Tần số góc là
= 10 rad/s
- 5 rad/s
- 7 rad/s
- 50 rad/s
> ω² = (1600 − 900) : (16 − 9) = 100.
? Tiếp câu trên, biên độ dao động là
= 5 cm
- 7 cm
- 6 cm
- 10 cm
> A² = 9 + 1600/100 = 25.
? Đồ thị gia tốc theo li độ của một vật là đoạn thẳng qua hai điểm (−2 cm; 8 m/s²) và (2 cm; −8 m/s²). Tần số góc là
= 20 rad/s
- 400 rad/s
- 4 rad/s
- 2 rad/s
> ω² = 8 : 0,02 = 400.
? Lúc t = 0, vật có li độ x₀ = 0 và vận tốc v₀ < 0. Pha ban đầu là
= π/2
- −π/2
- 0
- π
> v₀ = −ωAsinφ < 0 nên sinφ > 0.
? Trong một chu kì, tốc độ trung bình của vật dao động có tốc độ cực đại v_max là
= 2v_max/π
- v_max/2
- v_max/π
- v_max
> 4A/T = 4A·ω/(2π).
? Đồ thị của vận tốc v theo li độ x của vật dao động điều hòa là
= đường elip
- đoạn thẳng
- đường hình sin
- đường parabol
> x²/A² + v²/(ωA)² = 1.
? Vật dao động chu kì T. Trong một chu kì, thời gian gia tốc và vận tốc cùng dấu là
= T/2
- T/4
- T
- 3T/4
> Hai đoạn từ biên về vị trí cân bằng, mỗi đoạn T/4.
?ds Vật dao động có gia tốc a = −100x (x tính bằng m, a tính bằng m/s²), biên độ 6 cm.
+ Tần số góc là 10 rad/s. > ω² = 100.
+ Tốc độ cực đại là 0,6 m/s. > 10·0,06.
- Chu kì dao động là 10 s. > 2π/10 ≈ 0,63 s.
+ Khi x = −6 cm, gia tốc là 6 m/s². > −100·(−0,06).
?ds Vật dao động x = 5cos(4πt − π/2) (cm).
+ Lúc t = 0 vận tốc của vật là 20π cm/s. > v = −20πsin(−π/2).
+ Phương trình vận tốc: v = 20πcos(4πt) (cm/s). > Sớm pha π/2 so với x.
- Lúc t = 0,125 s tốc độ của vật cực đại. > Pha 0, vật ở biên, v = 0.
+ Lúc t = 0,125 s gia tốc có độ lớn cực đại. > Vật ở biên dương.
?so Một vật dao động với chu kì 0,314 s, biên độ 8 cm. Lấy π = 3,14. Tốc độ khi qua vị trí cân bằng là bao nhiêu m/s? | 1.6 | m/s
> ω = 6,28 : 0,314 = 20 rad/s; v = 20·8 = 160 cm/s = 1,6 m/s.
?so Vật dao động có biên độ 10 cm, ω = 5 rad/s. Khi tốc độ là 30 cm/s thì độ lớn li độ là bao nhiêu? | 8 | cm
> x² = 100 − (30/5)² = 64 nên |x| = 8 cm.
?so Vật dao động có v_max = 40 cm/s. Khi gia tốc bằng nửa giá trị cực đại thì tốc độ là bao nhiêu cm/s? (Làm tròn đến hàng phần trăm.) | 20*sqrt(3) | cm/s
> |x| = A/2 nên |v| = v_max·√3/2 ≈ 34,64 cm/s.
?tl Vật dao động x = 2cos(10πt + π/3) (cm), lấy π² = 10. Viết phương trình vận tốc, gia tốc; tính vận tốc, gia tốc tại t = 0 và nhận xét chuyển động lúc đó.
~ gan(20*pi*sin(pi/3), 54.4)
> v = −20πsin(10πt + π/3) (cm/s); a = −2000cos(10πt + π/3) (cm/s²).<br>t = 0: v = −20π·(√3/2) = −10π√3 ≈ −54,4 cm/s; a = −1000 cm/s² = −10 m/s².<br>v và a cùng dấu âm: vật đi theo chiều âm, nhanh dần về vị trí cân bằng (x = 1 cm).
?tl Một vật dao động điều hòa. Đồ thị li độ cho thấy A = 4 cm, T = 0,4 s. Lúc t = 0 vật qua vị trí cân bằng theo chiều dương. Viết phương trình x, v và tính tốc độ trung bình trong một chu kì.
> ω = 5π rad/s, φ = −π/2. x = 4cos(5πt − π/2) (cm); v = 20πcos(5πt) (cm/s).<br>Tốc độ trung bình: 4A : T = 16 : 0,4 = 40 cm/s.
# nc | Bài tập nâng cao | Nâng cao | 40
? Vật dao động chu kì T. Trong một chu kì, thời gian tốc độ không nhỏ hơn nửa tốc độ cực đại là
= 2T/3
- T/3
- T/2
- T/6
> |v| ≥ v_max/2 khi |x| ≤ A√3/2: 4·T/6.
? Gia tốc và vận tốc của vật dao động điều hòa liên hệ theo
= $\dfrac{v^2}{\omega^2} + \dfrac{a^2}{\omega^4} = A^2$
- $\dfrac{v^2}{\omega^4} + \dfrac{a^2}{\omega^2} = A^2$
- $v^2 + a^2 = A^2$
- $\dfrac{v^2}{\omega^2} - \dfrac{a^2}{\omega^4} = A^2$
> Thay x = −a/ω² vào hệ thức.
? Tại thời điểm t, vật có li độ 3 cm và vận tốc v. Sau nửa chu kì vật có
= li độ −3 cm, vận tốc −v
- li độ 3 cm, vận tốc −v
- li độ −3 cm, vận tốc v
- li độ 3 cm, vận tốc v
> Pha tăng π.
? Tại thời điểm t vật có li độ x₁ = 3 cm, sau đó T/4 vật có tốc độ 12 cm/s. Tần số góc là
= 4 rad/s
- 36 rad/s
- 2 rad/s
- 0,25 rad/s
> Sau T/4 tốc độ |v₂| = ω|x₁|.
?ds Hệ thức 25x² + v² = 2500 mô tả một vật dao động điều hòa (x: cm, v: cm/s).
+ Tốc độ cực đại là 50 cm/s. > x = 0.
+ Biên độ là 10 cm. > v = 0: x² = 100.
+ Tần số góc là 5 rad/s. > 50 : 10.
- Gia tốc cực đại là 50 cm/s². > 25·10 = 250 cm/s².
?so Vật dao động chu kì 2 s. Trong mỗi chu kì, thời gian độ lớn gia tốc không vượt quá nửa gia tốc cực đại là bao nhiêu giây? (Làm tròn đến hàng phần trăm.) | 2/3 | s
> |x| ≤ A/2: 4·T/12 = T/3 ≈ 0,67 s.
?so Một vật nhỏ đặt trên tấm ván dao động điều hòa theo phương ngang với biên độ 5 cm. Hệ số ma sát nghỉ 0,2, g = 10 m/s². Tần số góc lớn nhất để vật không trượt trên ván là bao nhiêu? (Làm tròn đến hàng phần trăm.) | sqrt(2/.05) | rad/s
> ω²A ≤ μg = 2 m/s² nên ω ≤ √40 ≈ 6,32 rad/s.
?tl Vật dao động điều hòa. Tại t₁ vật có x₁ = 6 cm, v₁ = −80 cm/s; tại t₂ vật có x₂ = −8 cm, v₂ = 60 cm/s. Tìm ω, A, và tính gia tốc tại t₁.
> ω² = (v₁² − v₂²) : (x₂² − x₁²) = (6400 − 3600) : (64 − 36) = 100, ω = 10 rad/s.<br>A² = 36 + 6400/100 = 100, A = 10 cm.<br>a₁ = −100·6 = −600 cm/s² = −6 m/s².
?tl Chứng minh: nếu hợp lực tác dụng lên vật khối lượng m là F = −kx (k > 0) thì vật dao động điều hòa. Xác định ω.
> Định luật II Newton: ma = −kx nên a = −(k/m)x.<br>So sánh với a = −ω²x của dao động điều hòa: đặt ω² = k/m, phương trình x'' = −ω²x có nghiệm x = A cos(ωt + φ).<br>Vậy vật dao động điều hòa với $\omega = \sqrt{\dfrac{k}{m}}$.
""")
