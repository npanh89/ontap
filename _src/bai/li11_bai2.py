from ly11 import bai
B = bai(2, "Mô tả dao động điều hòa", "📈", """
⏱️ | Chu kì, tần số, tần số góc | ω = 2π/T = 2πf
🎯 | Pha ban đầu | Cho biết trạng thái lúc t = 0
↔️ | Độ lệch pha | Sớm pha, trễ pha, cùng pha, ngược pha
⭕ | Liên hệ chuyển động tròn đều | Giải nhanh bài toán thời gian
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Chu kì, tần số, tần số góc
: a) Chu kì T là khoảng thời gian để vật thực hiện [[một dao động toàn phần|một nửa dao động|một giây dao động]], đơn vị [[giây (s)|héc (Hz)|rad/s]].
: b) Tần số f là [[số dao động toàn phần trong một giây|thời gian của một dao động|số giây trong một dao động]], f = [[1/T|T|2π/T]], đơn vị [[héc (Hz)|giây (s)|mét (m)]].
: c) Tần số góc ω = [[2π/T|T/2π|2πT]] = [[2πf|f/2π|π/f]], đơn vị [[rad/s|rad|Hz]].
: d) Vật thực hiện 20 dao động trong 10 s thì T = [[0,5 s|2 s|200 s]], f = [[2 Hz|0,5 Hz|20 Hz]], ω = [[4π rad/s|2π rad/s|π rad/s]].
@ Hoạt động 2. Đọc đồ thị
{{dh(10,.4,-pi/2,.8,.1,5)}}
~ gan(2*pi/.4, 5*pi)
: a) Biên độ A = [[10 cm|20 cm|5 cm]].
: b) Hai đỉnh liên tiếp cách nhau một chu kì, nên T = [[0,4 s|0,8 s|0,2 s]].
: c) Tần số góc ω = [[5π rad/s|2,5π rad/s|0,8π rad/s]].
: d) Lúc t = 0 vật ở [[vị trí cân bằng|biên dương|biên âm]] và đang đi theo chiều [[dương|âm]], nên φ = [[−π/2|π/2|0]].
: e) Phương trình: [[x = 10cos(5πt − π/2) (cm)|x = 10cos(5πt + π/2) (cm)|x = 20cos(2,5πt) (cm)]].
@ Hoạt động 3. Pha ban đầu theo trạng thái lúc t = 0
% φ = 0 | φ = π | φ = −π/2 | φ = π/2
* Vật ở biên dương :: φ = 0
* Vật ở biên âm :: φ = π
* Vật qua vị trí cân bằng theo chiều dương :: φ = −π/2
* Vật qua vị trí cân bằng theo chiều âm :: φ = π/2
@ Hoạt động 4. Độ lệch pha
Hai dao động cùng chu kì: Δφ = φ₁ − φ₂.{{dt([(DO,"(1)",cos_(4,2)),(XA,"(2)",cos_(4,2,-pi/2))],(0,4,.5),(-4,4,2))}}
: a) Dao động (1) đạt cực đại trước dao động (2) một khoảng thời gian [[0,5 s|1 s|2 s]], bằng [[T/4|T/2|T]].
: b) Độ lệch pha: Δφ = 2π·Δt/T = [[π/2|π|π/4]]. Dao động (1) [[sớm pha|trễ pha]] hơn dao động (2).
: c) Hai dao động cùng pha khi Δφ = [[2kπ|(2k + 1)π|π/2]]; ngược pha khi Δφ = [[(2k + 1)π|2kπ|π/2]].
@ Hoạt động 5. Liên hệ với chuyển động tròn đều
{{tron(60)}}
: a) Điểm M chuyển động tròn đều trên đường tròn bán kính A với tốc độ góc ω, hình chiếu của M lên trục Ox [[dao động điều hòa|chuyển động thẳng đều|đứng yên]].
: b) M quay ngược chiều kim đồng hồ. Khi M ở nửa trên đường tròn, hình chiếu đi theo chiều [[âm|dương]].
: c) Thời gian M quay được góc Δα (rad) là Δt = [[Δα/ω|Δα·ω|ω/Δα]].
@@ II. Luyện tập
@ Bài 1. Khoảng thời gian đặc biệt
% T/4 | T/2 | T/12 | T/6
* Từ biên đến vị trí cân bằng :: T/4
* Từ biên này đến biên kia :: T/2
* Từ vị trí cân bằng đến li độ A/2 :: T/12
* Từ li độ A/2 đến biên dương :: T/6
@w Bài 2. Trình bày lời giải
Một vật dao động điều hòa với biên độ 5 cm, chu kì 2 s. Tại t = 0 vật qua vị trí có li độ 2,5 cm theo chiều dương. Viết phương trình dao động.
> ω = 2π : 2 = π rad/s. cosφ = 2,5 : 5 = 0,5 nên φ = ±π/3. Vật đi theo chiều dương nên φ = −π/3.<br>x = 5cos(πt − π/3) (cm).
@@ III. Vận dụng
@w Bài 3. Nhịp tim
Một người có nhịp tim 75 nhịp mỗi phút. Tính chu kì và tần số của nhịp tim.
> f = 75 : 60 = 1,25 Hz; T = 1 : 1,25 = 0,8 s.
@w Bài 4. Hai xích đu
Hai xích đu giống nhau dao động cùng chu kì 3 s. Khi xích đu thứ nhất ở biên bên phải thì xích đu thứ hai ở biên bên trái. Độ lệch pha là bao nhiêu? Nếu xích đu thứ hai được thả chậm hơn 0,75 s so với xích đu thứ nhất từ cùng một biên thì độ lệch pha là bao nhiêu?
> Trường hợp đầu: lệch nửa chu kì nên Δφ = π (ngược pha).<br>Trường hợp sau: Δφ = 2π·0,75 : 3 = π/2, xích đu thứ nhất sớm pha hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Chu kì dao động điều hòa là
= khoảng thời gian để vật thực hiện được một dao động toàn phần
- số dao động toàn phần trong một giây
- thời gian vật đi từ biên này đến biên kia
- khoảng thời gian vật đi được quãng đường 2A
> Trong một chu kì vật đi được 4A.
? Liên hệ giữa tần số góc và chu kì là
= $\omega = \dfrac{2\pi}{T}$
- $\omega = 2\pi T$
- $\omega = \dfrac{T}{2\pi}$
- $\omega = \dfrac{\pi}{T}$
> Trong một chu kì pha tăng 2π.
? Đơn vị của tần số là
= Hz
- rad/s
- s
- rad
> 1 Hz = 1 dao động trong một giây.
? Vật dao động x = 5cos(4πt) (cm), t tính bằng giây. Chu kì dao động là
= 0,5 s
- 2 s
- 4 s
- 0,25 s
> T = 2π : 4π.
? Vật dao động với tần số 5 Hz. Tần số góc là
= 10π rad/s
- 5π rad/s
- 2,5π rad/s
- 0,4π rad/s
> ω = 2πf.
? Vật thực hiện 30 dao động trong 1 phút. Chu kì dao động là
= 2 s
- 0,5 s
- 30 s
- 1 s
> 60 : 30.
? Quãng đường vật dao động điều hòa biên độ A đi được trong một chu kì là
= 4A
- 2A
- A
- 8A
> Hai lượt đi qua toàn bộ quỹ đạo 2A.
? Hai dao động cùng tần số có độ lệch pha Δφ = π. Hai dao động này
= ngược pha
- cùng pha
- vuông pha
- lệch pha π/2
> Theo định nghĩa.
? Lúc t = 0, vật dao động điều hòa qua vị trí cân bằng theo chiều dương. Pha ban đầu là
= −π/2
- π/2
- 0
- π
> cosφ = 0, chiều dương ứng với φ < 0.
? Đồ thị li độ của một vật như hình. Chu kì dao động là{{dh(2,4,0,8,1,1)}}
= 4 s
- 8 s
- 2 s
- 1 s
> Hai đỉnh liên tiếp cách nhau 4 s.
? Trong nửa chu kì, vật dao động điều hòa biên độ 6 cm đi được quãng đường
= 12 cm
- 6 cm
- 24 cm
- 18 cm
> Luôn là 2A.
? Dao động x₁ = 3cos(πt + π/2), x₂ = 3cos(πt) (cm). Nhận xét đúng là
= x₁ sớm pha π/2 so với x₂
- x₁ trễ pha π/2 so với x₂
- hai dao động cùng pha
- hai dao động ngược pha
> Δφ = π/2 − 0 > 0.
? Khi một chất điểm chuyển động tròn đều tốc độ góc ω trên đường tròn bán kính R, hình chiếu của nó lên một đường kính dao động điều hòa với biên độ
= R
- 2R
- ωR
- R/2
> Hình chiếu đi từ −R đến R.
? Thời gian ngắn nhất vật đi từ vị trí cân bằng đến biên là
= T/4
- T/2
- T
- T/8
> Pha thay đổi π/2.
? Vật dao động điều hòa có chu kì 0,2 s. Trong 1 phút vật thực hiện được
= 300 dao động
- 12 dao động
- 5 dao động
- 60 dao động
> 60 : 0,2.
?ds Vật dao động x = 8cos(πt − π/2) (cm).
+ Chu kì dao động là 2 s. > 2π : π.
+ Tại t = 0 vật qua vị trí cân bằng theo chiều dương. > φ = −π/2.
- Tần số dao động là 2 Hz. > 0,5 Hz.
+ Trong 1 chu kì vật đi được 32 cm. > 4·8.
?ds Đồ thị li độ của hai dao động như hình.{{dt([(DO,"(1)",cos_(6,4)),(XA,"(2)",cos_(3,4,pi))],(0,8,1),(-6,6,3))}}
+ Hai dao động có cùng chu kì 4 s. > Đọc đồ thị.
+ Hai dao động ngược pha. > (1) ở đỉnh thì (2) ở đáy.
- Hai dao động có cùng biên độ. > 6 cm và 3 cm.
- Dao động (2) có pha ban đầu bằng 0. > Tại t = 0 ở biên âm nên φ = π.
?ds Xét các đại lượng đặc trưng của dao động điều hòa.
+ Tần số là nghịch đảo của chu kì. > f = 1/T.
+ Tần số góc tỉ lệ thuận với tần số. > ω = 2πf.
- Chu kì càng lớn vật dao động càng nhanh. > Dao động càng chậm.
+ Pha ban đầu phụ thuộc cách chọn gốc thời gian. > Chọn gốc thời gian khác thì φ khác.
?so Một vật thực hiện 45 dao động trong 18 s. Tần số dao động là bao nhiêu? | 2.5 | Hz
> f = 45 : 18 = 2,5 Hz.
?so Một vật dao động điều hòa với chu kì 1,2 s. Thời gian đi từ biên này đến biên kia là bao nhiêu? | .6 | s
> T/2 = 0,6 s.
?so Vật dao động biên độ 3 cm, chu kì 0,5 s. Quãng đường đi được trong 2 s là bao nhiêu? | 48 | cm
> 2 s là 4 chu kì: 4·4·3 = 48 cm.
# vd | Bài tập vận dụng | Trung bình | 45
? Vật dao động điều hòa với biên độ 4 cm, tần số 2 Hz. Lúc t = 0 vật ở biên âm. Phương trình dao động là
= x = 4cos(4πt + π) (cm)
- x = 4cos(4πt) (cm)
- x = 4cos(2πt + π) (cm)
- x = 4cos(4πt − π/2) (cm)
> ω = 4π; biên âm nên φ = π.
? Hai dao động cùng chu kì 1,2 s, dao động 1 đạt cực đại trước dao động 2 là 0,2 s. Độ lệch pha là
= π/3
- π/6
- π/2
- 2π/3
> 2π·0,2 : 1,2.
? Thời gian ngắn nhất để vật dao động điều hòa chu kì T đi từ li độ −A/2 đến A/2 là
= T/6
- T/12
- T/3
- T/4
> Hai đoạn T/12.
? Vật dao động điều hòa chu kì 3 s. Thời gian ngắn nhất đi từ biên dương đến li độ −A/2 là
= 1 s
- 0,5 s
- 0,75 s
- 1,5 s
> Pha đi từ 0 đến 2π/3, tức T/3.
? Lúc t = 0, vật ở li độ A/2 và chuyển động theo chiều âm. Pha ban đầu là
= π/3
- −π/3
- π/6
- 2π/3
> cosφ = 1/2, chiều âm nên φ > 0.
? Đồ thị li độ của vật như hình. Phương trình dao động là{{dh(5,.8,pi/2,1.6,.2,2.5)}}
= x = 5cos(2,5πt + π/2) (cm)
- x = 5cos(2,5πt − π/2) (cm)
- x = 5cos(1,25πt + π/2) (cm)
- x = 5cos(0,8πt + π/2) (cm)
> T = 0,8 s, ω = 2,5π; lúc đầu x = 0, đi xuống (chiều âm).
? Vật dao động biên độ A, chu kì T. Quãng đường lớn nhất vật đi được trong T/4 là
= A√2
- A
- A(2 − √2)
- A√3
> Đi quanh vị trí cân bằng: 2A·sin(π/4).
? Một vật dao động x = 6cos(2πt − π/3) (cm). Trong 1 s đầu tiên số lần vật qua vị trí cân bằng là
= 2
- 1
- 3
- 4
> Mỗi chu kì qua vị trí cân bằng 2 lần, T = 1 s.
? Chất điểm M chuyển động tròn đều trên đường tròn đường kính 10 cm với tốc độ 2 vòng/s. Hình chiếu của M lên đường kính dao động với
= A = 5 cm, f = 2 Hz
- A = 10 cm, f = 2 Hz
- A = 5 cm, f = 4π Hz
- A = 5 cm, f = 0,5 Hz
> A = R, tần số bằng số vòng mỗi giây.
? Cho x₁ = 5cos(2πt + π/4), x₂ = 5sin(2πt + π/4) (cm). Độ lệch pha của x₁ so với x₂ là
= π/2
- 0
- π/4
- −π/2
> sin(α) = cos(α − π/2).
?ds Vật dao động điều hòa trên đoạn thẳng dài 16 cm, chu kì 2 s. Lúc t = 0 vật ở li độ 4 cm và đi theo chiều âm.
+ Biên độ là 8 cm. > 16 : 2.
+ Phương trình: x = 8cos(πt + π/3) (cm). > cosφ = 1/2, chiều âm.
- Vật đến vị trí cân bằng lần đầu lúc t = 1/3 s. > πt + π/3 = π/2 nên t = 1/6 s.
+ Vật đến biên âm lần đầu lúc t = 2/3 s. > πt + π/3 = π.
?ds Vật dao động có đồ thị như hình.{{dh(4,1.2,-pi/3,2.4,.2,2)}}
+ Lúc t = 0 vật ở li độ 2 cm. > Đọc đồ thị.
+ Lúc t = 0 vật đang đi theo chiều dương. > Đồ thị đi lên.
+ Vật đến biên dương lần đầu lúc t = 0,2 s. > T/6 = 0,2 s.
- Chu kì dao động là 2,4 s. > 1,2 s.
?so Vật dao động x = 10cos(5πt) (cm). Thời điểm đầu tiên vật qua li độ 5 cm là bao nhiêu giây? (Làm tròn đến hàng phần trăm.) | 1/15 | s
> 5πt = π/3 nên t = 1/15 ≈ 0,07 s.
?so Hai vật dao động cùng chu kì 4 s, dao động thứ hai trễ pha π/4 so với dao động thứ nhất. Thời gian dao động thứ hai đạt cực đại sau dao động thứ nhất là bao nhiêu? | .5 | s
> Δt = ΔφT/2π = 4 : 8 = 0,5 s.
?so Vật dao động biên độ 5 cm, chu kì 2 s. Quãng đường vật đi được trong 9 s là bao nhiêu? | 90 | cm
> 9 s = 4,5T: 4·20 + 10 = 90 cm.
?tl Từ đồ thị hai dao động sau, hãy viết phương trình mỗi dao động và cho biết độ lệch pha.{{dt([(DO,"(1)",cos_(6,4)),(XA,"(2)",cos_(6,4,-pi/2))],(0,8,1),(-6,6,3))}}
> T = 4 s, ω = π/2 rad/s.<br>(1): tại t = 0, x = 6 cm nên x₁ = 6cos(πt/2) (cm).<br>(2): tại t = 0, x = 0, đi lên nên x₂ = 6cos(πt/2 − π/2) (cm).<br>Dao động (1) sớm pha π/2 so với dao động (2).
?tl Vật dao động x = 4cos(πt + π/6) (cm). Dùng vòng tròn hoặc phương trình, tìm hai thời điểm đầu tiên vật qua li độ 2 cm.
> πt + π/6 = ±π/3 + 2kπ.<br>Lần 1: πt + π/6 = π/3 nên t = 1/6 s (chiều âm).<br>Lần 2: πt + π/6 = 2π − π/3 = 5π/3 nên t = 3/2 s (chiều dương).
# nc | Bài tập nâng cao | Nâng cao | 35
? Vật dao động biên độ A, chu kì T. Trong một chu kì, thời gian vật có li độ thỏa |x| ≤ A/2 là
= T/3
- T/6
- 2T/3
- T/2
> 4 lần T/12.
? Vật dao động x = 4cos(2πt/3) (cm). Thời điểm vật qua vị trí cân bằng lần thứ 2027 là
= 3039,75 s
- 3040,5 s
- 2027 s
- 3039 s
~ gan(.75+2026*1.5, 3039.75, 1e-9)
> Lần đầu t = T/4 = 0,75 s, sau đó cứ T/2 = 1,5 s qua một lần: 0,75 + 2026·1,5.
? Hai chất điểm dao động cùng biên độ A, cùng tần số trên cùng trục, gặp nhau ở li độ A/2 khi chuyển động ngược chiều. Độ lệch pha của chúng là
= 2π/3
- π/3
- π/2
- π
> Hai pha tương ứng là π/3 và −π/3.
? Quãng đường nhỏ nhất vật dao động biên độ A đi được trong thời gian T/3 là
= A
- A√3
- A/2
- 2A
> 2A(1 − cos(π/3)) = A.
?ds Hai điểm M, N chuyển động tròn đều cùng chiều trên một đường tròn bán kính 10 cm, cùng tốc độ góc 2π rad/s, M đi trước N góc 60°. P, Q là hình chiếu của M, N lên trục Ox.
+ P và Q dao động cùng chu kì 1 s. > 2π : 2π.
+ Dao động của P sớm pha π/3 so với Q. > M đi trước.
+ Khoảng cách lớn nhất giữa P và Q là 10 cm. > Bằng MN = 10 cm khi MN song song Ox.
- P và Q gặp nhau 4 lần trong một chu kì. > 2 lần (khi MN vuông góc Ox).
?so Vật dao động điều hòa, thời gian ngắn nhất đi từ x = 0 đến x = A√3/2 là 0,2 s. Chu kì dao động là bao nhiêu? | 1.2 | s
> Pha thay đổi π/3, tức T/6 = 0,2 s nên T = 1,2 s.
?so Vật dao động biên độ 6 cm, chu kì 2 s. Tốc độ trung bình lớn nhất trong khoảng thời gian 1/3 s là bao nhiêu cm/s? | 18 | cm/s
> Trong T/6, s_max = 2A·sin(π/6) = A = 6 cm; 6 : (1/3) = 18 cm/s.
?tl Một vật dao động điều hòa. Lúc t = 0 vật qua vị trí cân bằng theo chiều âm; sau 1/12 s vật đến li độ −3 cm lần đầu và sau 1/4 s (kể từ t = 0) vật đến biên âm lần đầu. Viết phương trình dao động.
> Từ vị trí cân bằng đến biên âm mất T/4 = 1/4 s nên T = 1 s, ω = 2π.<br>Sau 1/12 s = T/12 vật có |x| = A/2 = 3 cm nên A = 6 cm.<br>Qua vị trí cân bằng theo chiều âm: φ = π/2. x = 6cos(2πt + π/2) (cm).
?tl Hai vật dao động điều hòa x₁ = 5cos(3πt − π/2) và x₂ = 5cos(3πt + π/6) (cm) trên hai trục song song, gốc tọa độ ngang nhau. Tính độ lệch pha và tìm thời điểm đầu tiên hai vật ngang nhau (x₁ = x₂).
~ gan(cos(3*pi/18-pi/2), cos(3*pi/18+pi/6))
> Δφ = π/6 − (−π/2) = 2π/3, vật 2 sớm pha hơn.<br>cosα = cosβ khi α = −β + 2kπ: 3πt − π/2 = −3πt − π/6 + 2kπ nên 6πt = π/3 + 2kπ, t = 1/18 + k/3.<br>Lần đầu t = 1/18 s.
""")
