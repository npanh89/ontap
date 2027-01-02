from ly11 import bai
B = bai(4, "Bài tập về dao động điều hòa", "🧮", """
📈 | Từ đồ thị đến phương trình | Đọc A, T, trạng thái lúc t = 0
✍️ | Từ phương trình đến đồ thị | Tính x, v, a tại thời điểm bất kì
⭕ | Bài toán thời gian | Dùng đường tròn
""", r"""
@@ I. Ôn kiến thức
@ Hoạt động 1. Bảng tóm tắt
% A | 0 | ωA | ω²A
* Độ lớn li độ ở biên :: A
* Tốc độ ở biên :: 0
* Tốc độ ở vị trí cân bằng :: ωA
* Độ lớn gia tốc ở biên :: ω²A
* Độ lớn gia tốc ở vị trí cân bằng :: 0
@ Hoạt động 2. Các bước viết phương trình dao động
: a) Bước 1: tìm biên độ A từ [[chiều dài quỹ đạo, đồ thị hoặc hệ thức A² = x² + v²/ω²|pha ban đầu|chu kì]].
: b) Bước 2: tìm ω = [[2π/T = 2πf|T/2π|2πT]].
: c) Bước 3: thay t = 0: cosφ = [[x₀/A|A/x₀|v₀/A]]; nếu v₀ > 0 thì φ [[< 0|> 0]], nếu v₀ < 0 thì φ [[> 0|< 0]].
@@ II. Các dạng bài tập
@ Dạng 1. Từ phương trình tìm các đại lượng
Một vật dao động x = 2cos(4πt − π/3) (cm).
~ gan(2*cos(-pi/3), 1) and gan(-8*pi*sin(-pi/3), 4*pi*sqrt(3))
: a) A = [[2 cm|4 cm|1 cm]]; T = [[0,5 s|2 s|4 s]]; f = [[2 Hz|0,5 Hz|4 Hz]].
: b) Lúc t = 0: x₀ = [[1 cm|−1 cm|2 cm]], vật đi theo chiều [[dương|âm]].
: c) v<sub>max</sub> = [[8π cm/s|2π cm/s|32π cm/s]].
@ Dạng 2. Từ đồ thị viết phương trình
{{dh(10,1,pi/2,2,.25,5)}}
: a) A = [[10 cm|20 cm|5 cm]]; T = [[1 s|2 s|0,5 s]]; ω = [[2π rad/s|π rad/s|4π rad/s]].
: b) Lúc t = 0 vật qua [[vị trí cân bằng|biên dương|biên âm]] theo chiều [[âm|dương]] nên φ = [[π/2|−π/2|π]].
: c) Phương trình: [[x = 10cos(2πt + π/2) (cm)|x = 10cos(2πt − π/2) (cm)|x = 20cos(πt + π/2) (cm)]].
@ Dạng 3. Tìm thời gian bằng đường tròn
Vật dao động biên độ 8 cm, T = 1,2 s. Tìm thời gian ngắn nhất đi từ x = 4 cm đến x = −4 cm.{{tron(60,"8",goc2=120)}}
: a) Điểm M ứng với x = 4 cm có góc [[60°|30°|45°]]; điểm N ứng với x = −4 cm có góc [[120°|150°|90°]].
: b) Góc quét được: [[60°|120°|90°]] = [[T/6|T/3|T/4]].
: c) Thời gian: [[0,2 s|0,4 s|0,3 s]].
@w Dạng 4. Trình bày lời giải
Vật dao động điều hòa, tần số 1 Hz. Lúc t = 0 vật có li độ 5 cm và vận tốc −10π√3 cm/s. Viết phương trình dao động.
~ gan(sqrt(25+(10*pi*sqrt(3)/(2*pi))**2), 10)
> ω = 2π rad/s. A² = 5² + (10π√3 : 2π)² = 25 + 75 = 100, A = 10 cm.<br>cosφ = 0,5, v₀ < 0 nên φ = π/3. x = 10cos(2πt + π/3) (cm).
@@ III. Vận dụng
@w Bài 1. Thủy triều
Mực nước tại một cảng dao động gần đúng điều hòa quanh mức 3 m, cao nhất 4,5 m, chu kì 12 giờ. Lúc 0 giờ mực nước cao nhất. Viết phương trình mực nước h theo t (giờ). Tàu cần mực nước ít nhất 3,75 m để vào cảng thì vào được trong khoảng thời gian nào sau 0 giờ?
~ gan(3+1.5*cos(pi*2/6), 3.75)
> A = 1,5 m, ω = π/6 rad/h: h = 3 + 1,5cos(πt/6) (m).<br>h ≥ 3,75 khi cos(πt/6) ≥ 0,5, tức πt/6 ≤ π/3, t ≤ 2. Tàu vào được từ 0 giờ đến 2 giờ (và từ 10 giờ đến 14 giờ).
@w Bài 2. Kiểm tra lời giải của bạn
Bạn An giải: "Vật dao động x = 4cos(πt), t = 1/3 s thì x = 4cos60 = −3,8 cm". An sai ở đâu? Sửa lại.
~ gan(4*cos(60), -3.81)
> An để máy tính ở chế độ rađian nhưng lại nhập 60 (độ). Pha là π/3 rad, tương ứng 60°. Đúng: x = 4cos(π/3) = 2 cm.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Vật dao động x = 6cos(4πt + π/3) (cm). Biên độ và tần số là
= 6 cm; 2 Hz
- 6 cm; 4 Hz
- 12 cm; 2 Hz
- 6 cm; 0,5 Hz
> f = 4π : 2π.
? Một vật dao động điều hòa có quỹ đạo dài 20 cm và thực hiện 120 dao động mỗi phút. Tốc độ cực đại là
= 40π cm/s
- 20π cm/s
- 80π cm/s
- 20 cm/s
> A = 10, f = 2 Hz, ω = 4π.
? Vật dao động biên độ 5 cm. Quãng đường đi được trong 3 chu kì là
= 60 cm
- 30 cm
- 15 cm
- 20 cm
> 3·4·5.
? Vật dao động x = 4cos(πt − π/2) (cm). Lúc t = 0,5 s vật ở
= biên dương
- vị trí cân bằng
- biên âm
- li độ 2 cm
> Pha bằng 0.
? Vật dao động có ω = 4 rad/s, x = 2 cm. Gia tốc của vật là
= −32 cm/s²
- 32 cm/s²
- −8 cm/s²
- 8 cm/s²
> a = −16·2.
? Vật dao động biên độ 13 cm, ω = 2 rad/s. Tốc độ khi li độ 5 cm là
= 24 cm/s
- 12 cm/s
- 26 cm/s
- 16 cm/s
> 2√(169 − 25) = 24.
? Thời gian ngắn nhất vật đi từ biên dương đến li độ A/2 với T = 3 s là
= 0,5 s
- 0,25 s
- 0,75 s
- 1 s
> T/6.
? Lúc t = 0, vật ở vị trí cân bằng và đi theo chiều dương, A = 3 cm, T = 2 s. Phương trình dao động là
= x = 3cos(πt − π/2) (cm)
- x = 3cos(πt + π/2) (cm)
- x = 3cos(2πt − π/2) (cm)
- x = 3cos(πt) (cm)
> φ = −π/2, ω = π.
? Đồ thị li độ cho biết phương trình dao động là{{dh(8,.5,pi,1,.125,4)}}
= x = 8cos(4πt + π) (cm)
- x = 8cos(4πt) (cm)
- x = 8cos(2πt + π) (cm)
- x = 8cos(πt + π) (cm)
> T = 0,5 s; lúc đầu ở biên âm.
? Khi pha dao động là π/6 thì li độ 5√3 cm. Biên độ là
= 10 cm
- 5 cm
- 15 cm
- 20 cm
> A = 5√3 : (√3/2).
? Vật dao động có v_max = 20π cm/s, A = 10 cm. Chu kì là
= 1 s
- 2 s
- 0,5 s
- 2π s
> ω = 2π.
? Trong một chu kì, số lần vật đi qua li độ A/2 là
= 2
- 1
- 4
- 3
> Một lần theo mỗi chiều.
? Vật dao động x = 5cos(2πt) (cm). Vận tốc tại t = 0,25 s là
= −10π cm/s
- 10π cm/s
- 0
- −5π cm/s
> v = −10πsin(π/2).
? Hai dao động x₁ = 2cos(5t), x₂ = 7cos(5t + 2π) (cm)
= cùng pha
- ngược pha
- vuông pha
- lệch pha π/3
> Δφ = 2π.
? Khi vật đi qua vị trí cân bằng theo chiều âm thì pha dao động (trong khoảng −π đến π) là
= π/2
- −π/2
- 0
- π
> cos = 0 và sin > 0.
?ds Vật dao động x = 10cos(2πt + π/6) (cm).
+ Lúc t = 0, vật đi theo chiều âm. > v₀ = −20πsin(π/6) < 0.
+ Lúc t = 0, li độ là 5√3 cm. > 10cos(π/6).
- Vật qua vị trí cân bằng lần đầu lúc t = 1/12 s. > 2πt = π/2 − π/6 = π/3 nên t = 1/6 s.
+ Trong 1 s đầu vật đi được 40 cm. > Một chu kì.
?ds Vật dao động với đồ thị vận tốc có tốc độ cực đại 30 cm/s, chu kì 0,628 s. Lấy π = 3,14.
+ Tần số góc là 10 rad/s. > 6,28 : 0,628.
+ Biên độ là 3 cm. > 30 : 10.
+ Gia tốc cực đại là 3 m/s². > 100·3 = 300 cm/s².
- Khi li độ 3 cm thì tốc độ là 30 cm/s. > Ở biên, tốc độ bằng 0.
?ds So sánh hai dao động cùng biên độ 5 cm: vật 1 có T₁ = 1 s, vật 2 có T₂ = 2 s.
+ Tốc độ cực đại của vật 1 gấp đôi vật 2. > ω gấp đôi.
- Gia tốc cực đại của vật 1 gấp đôi vật 2. > Gấp 4 lần.
+ Trong 2 s, vật 1 đi được 40 cm. > 2 chu kì.
- Hai vật luôn cùng pha. > Tần số khác nhau nên pha không thể luôn bằng nhau.
?so Vật dao động có ω = 5π rad/s. Thời gian ngắn nhất từ vị trí cân bằng đến biên là bao nhiêu? | .1 | s
> T = 0,4 s; T/4 = 0,1 s.
?so Vật dao động x = 12cos(πt/6) (cm). Li độ lúc t = 2 s là bao nhiêu? | 6 | cm
> 12cos(π/3) = 6 cm.
?so Vật dao động có v_max = 50 cm/s và ω = 10 rad/s. Quỹ đạo dài bao nhiêu xentimét? | 10 | cm
> A = 5 cm; 2A = 10 cm.
# vd | Bài tập vận dụng | Trung bình | 45
? Vật dao động x = 6cos(πt − π/3) (cm). Quãng đường vật đi được trong 4/3 s đầu là
= 15 cm
- 12 cm
- 18 cm
- 9 cm
> t = 0: x = 3, đi lên biên 6 (3 cm), rồi đến pha π: x = −6 (12 cm).
? Vật dao động biên độ 4 cm, trong 1 chu kì thời gian |x| ≥ 2 cm là 0,8 s. Chu kì là
= 1,2 s
- 2,4 s
- 1,6 s
- 0,6 s
> |x| ≥ A/2 chiếm 2T/3.
? Vật dao động, hai lần liên tiếp vận tốc bằng 0 cách nhau 0,5 s, hai vị trí đó cách nhau 16 cm. Tốc độ cực đại là
= 16π cm/s
- 8π cm/s
- 32π cm/s
- 4π cm/s
> T = 1 s, A = 8 cm.
? Vật dao động x = 5cos(20t) (cm). Tốc độ khi gia tốc có độ lớn 12 m/s² là
= 80 cm/s
- 60 cm/s
- 100 cm/s
- 40 cm/s
> |x| = 1200/400 = 3 cm; v = 20·4.
? Chất điểm dao động trên đoạn MN, O là trung điểm, thời gian đi từ O đến trung điểm I của ON là 0,1 s. Thời gian đi từ I đến N là
= 0,2 s
- 0,1 s
- 0,3 s
- 0,05 s
> T/12 và T/6.
? Hai vật cùng xuất phát từ biên dương với chu kì 2 s và 3 s. Sau thời gian ngắn nhất bao lâu cả hai cùng ở biên dương lần nữa?
= 6 s
- 5 s
- 3 s
- 12 s
> Bội chung nhỏ nhất của 2 và 3.
? Đồ thị hai dao động như hình. Độ lệch pha của (1) so với (2) là{{dt([(DO,"(1)",cos_(4,6)),(XA,"(2)",cos_(4,6,-pi/3))],(0,9,1),(-4,4,2))}}
= π/3
- π/6
- −π/3
- π/2
> (1) đạt đỉnh trước 1 s, T = 6 s: 2π/6.
? Vật dao động x = 8cos(2πt − π/2) (cm). Thời điểm đầu tiên vật có li độ 4 cm là
= 1/12 s
- 1/6 s
- 1/4 s
- 5/12 s
> Từ vị trí cân bằng theo chiều dương đến A/2: T/12.
? Vận tốc trung bình của vật dao động điều hòa trong một chu kì bằng
= 0
- 4A/T
- 2A/T
- ωA
> Độ dịch chuyển bằng 0.
? Gia tốc của vật dao động biến thiên theo a = 2cos(10t) (m/s²). Phương trình li độ là
= x = 2cos(10t + π) (cm)
- x = 2cos(10t) (cm)
- x = 20cos(10t + π) (cm)
- x = 0,2cos(10t) (cm)
> A = 2/100 m = 2 cm, ngược pha.
?ds Vật dao động có đồ thị như hình.{{dh(6,3,pi/3,6,.5,3)}}
+ Chu kì dao động là 3 s. > Đọc đồ thị.
+ Phương trình: x = 6cos(2πt/3 + π/3) (cm). > x₀ = 3, đi xuống.
+ Vật đến biên âm lần đầu lúc t = 1 s. > 2πt/3 = 2π/3.
- Tốc độ cực đại là 6 cm/s. > 4π ≈ 12,6 cm/s.
?ds Vật dao động có biên độ 10 cm, T = 2 s, gốc thời gian lúc vật ở biên dương. Lấy π² = 10.
+ Lúc t = 1/3 s, li độ là 5 cm. > 10cos(π/3).
+ Lúc t = 1/3 s, gia tốc là −50 cm/s². > −10·5.
- Lúc t = 1/3 s, vật đi theo chiều dương. > v = −10πsin(π/3) < 0.
+ Tốc độ trung bình trong 1/3 s đầu là 15 cm/s. > 5 : (1/3).
?so Vật dao động x = 4cos(πt/2) (cm). Quãng đường vật đi trong 5 s đầu là bao nhiêu? | 20 | cm
> T = 4 s; 5 s = T + T/4: 16 + 4 = 20 cm.
?so Vật dao động có A = 6 cm, T = 1 s. Tốc độ trung bình khi đi từ biên dương đến li độ −3 cm theo đường ngắn nhất là bao nhiêu cm/s? | 27 | cm/s
> Quãng đường 9 cm, thời gian T/3: 9·3 = 27 cm/s.
?so Một vật dao động 2 Hz, biên độ 5 cm. Gia tốc cực đại là bao nhiêu m/s²? Lấy π² = 10. | 160*.05 | m/s²
> ω² = 16π² = 160; 160·0,05 = 8 m/s².
?tl Một vật dao động điều hòa: trong 10 s thực hiện 20 dao động; khi qua vị trí cân bằng có tốc độ 24π cm/s. Lúc t = 0 vật qua li độ 3√2 cm theo chiều dương. Viết phương trình dao động.
> f = 2 Hz, ω = 4π rad/s; A = 24π : 4π = 6 cm.<br>cosφ = 3√2 : 6 = √2/2, chiều dương nên φ = −π/4.<br>x = 6cos(4πt − π/4) (cm).
?tl Vật dao động x = 10cos(πt + π/3) (cm). Tính quãng đường vật đi được từ t₁ = 0 đến t₂ = 3,5 s và tốc độ trung bình trong khoảng đó.
~ gan(10*cos(3.5*pi+pi/3), 8.66) and gan(40+20+5+8.66, 73.66)
> T = 2 s; 3,5 s = T + T/2 + T/4. Trong T + T/2: 40 + 20 = 60 cm.<br>Sau 1,5T vật ở pha 3π + π/3, x = −5 cm, đang đi theo chiều dương (trạng thái đối xứng với lúc đầu). Trong T/4 còn lại pha đến 7π/2 + π/3, x = 10cos(23π/6) ≈ 8,66 cm: đi được 5 + 8,66 = 13,66 cm.<br>Tổng s ≈ 73,7 cm; tốc độ trung bình ≈ 21,0 cm/s.
# nc | Bài tập nâng cao | Nâng cao | 40
? Vật dao động x = 4cos(4πt/3 + π/6) (cm). Trong 6 s đầu vật qua li độ 2 cm số lần là
= 8
- 4
- 6
- 9
> T = 1,5 s; 6 s = 4T; mỗi chu kì 2 lần.
? Hai vật dao động cùng tần số trên hai đường song song sát nhau, biên độ 3 cm và 4 cm, vuông pha. Khoảng cách lớn nhất theo phương dao động là
= 5 cm
- 7 cm
- 1 cm
- 3,5 cm
> √(3² + 4²).
? Vật dao động biên độ A, trong T/6 quãng đường lớn nhất và nhỏ nhất đi được lần lượt là
= A và A(2 − √3)
- A√3 và A
- A và A/2
- A√2 và A(2 − √2)
> 2Asin(π/6) và 2A(1 − cos(π/6)).
? Một vật dao động có tốc độ v₁ tại x₁ và tốc độ v₂ tại x₂. Tần số góc là
= $\sqrt{\dfrac{v_1^2 - v_2^2}{x_2^2 - x_1^2}}$
- $\sqrt{\dfrac{v_1^2 - v_2^2}{x_1^2 - x_2^2}}$
- $\sqrt{\dfrac{x_2^2 - x_1^2}{v_1^2 - v_2^2}}$
- $\dfrac{v_1 - v_2}{x_2 - x_1}$
> Trừ hai hệ thức v² = ω²(A² − x²).
?ds Lúc t = 0, hai chất điểm cùng qua vị trí cân bằng theo chiều dương, cùng biên độ, T₁ = 1 s, T₂ = 1,5 s.
+ Sau 3 s hai chất điểm lại cùng qua vị trí cân bằng theo chiều dương. > Bội chung nhỏ nhất của 1 và 1,5.
+ Lúc t = 0,25 s chất điểm 1 ở biên dương. > T₁/4.
+ Lúc t = 0,25 s chất điểm 2 có li độ A√3/2. > Pha tăng 60° kể từ vị trí cân bằng.
- Hai chất điểm gặp nhau lần đầu (sau t = 0) lúc t = 0,5 s. > sin(2πt) = sin(4πt/3): 2πt = π − 4πt/3, t = 0,3 s.
?so Vật dao động x = 6cos(10πt/3) (cm). Từ t = 0, thời điểm vật qua li độ −3 cm lần thứ 5 là bao nhiêu? | 1.4 | s
> T = 0,6 s. Lần 1 lúc T/3 = 0,2 s. Lần 5 = lần 1 sau 2 chu kì: 0,2 + 1,2 = 1,4 s.
?so Chất điểm dao động với biên độ 4 cm. Trong một chu kì, tổng thời gian tốc độ không vượt quá 8π cm/s bằng T/3. Tần số dao động là bao nhiêu? | 2 | Hz
~ gan(2*pi*2*4/2, 8*pi)
> Tốc độ |v| ≤ v₁ trong T/3 ứng với v₁ = v_max/2 (tương tự |x| ≤ A/2). v_max = 16π = 2πf·4 nên f = 2 Hz.
?tl Hai chất điểm dao động điều hòa trên cùng trục Ox, cùng vị trí cân bằng: x₁ = 4cos(4πt), x₂ = 4cos(4πt + 2π/3) (cm). Tìm khoảng cách lớn nhất giữa chúng và các thời điểm chúng gặp nhau.
~ gan(2*4*sin(pi/3), 6.93) and gan(cos(4*pi/6), cos(4*pi/6+2*pi/3)) and gan(cos(4*pi*5/12), cos(4*pi*5/12+2*pi/3))
> Dùng đường tròn: M₁, M₂ cách nhau góc 120° nên M₁M₂ = 2·4·sin60° = 4√3 ≈ 6,93 cm, đó là khoảng cách lớn nhất.<br>Gặp nhau khi 4πt = −(4πt + 2π/3) + 2kπ nên t = −1/12 + k/4; t > 0: t = 1/6 s; 5/12 s; …
?tl Một cảm biến ghi li độ của vật dao động điều hòa tại ba thời điểm cách đều nhau 0,1 s là 3 cm; 5 cm; 3 cm, trong khoảng đó vật chưa đi hết một chu kì, lần đo thứ hai vật ở biên. Tính biên độ, tần số góc và tốc độ lúc đo lần đầu.
~ gan(acos(.6)/.1, 9.27) and gan(9.27*4, 37.1)
> Lần hai ở biên nên A = 5 cm. Lần đầu: 5cos(ω·0,1) = 3 nên ω·0,1 = arccos0,6 ≈ 0,927 rad, ω ≈ 9,27 rad/s.<br>|v| = ω√(25 − 9) = 9,27·4 ≈ 37,1 cm/s.
""")
