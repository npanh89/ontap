from ly11 import bai
B = bai(1, "Dao động điều hòa", "〰️", """
🎸 | Dao động cơ | Chuyển động qua lại quanh vị trí cân bằng
📈 | Đồ thị li độ – thời gian | Đường hình sin
✍️ | Phương trình | x = A cos(ωt + φ)
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Dao động cơ
: a) Dao động cơ là chuyển động [[qua lại quanh một vị trí cân bằng|tròn đều quanh một điểm|thẳng đều theo một chiều]].
: b) Vị trí cân bằng thường là vị trí của vật khi [[đứng yên, chưa dao động|đi nhanh nhất theo một chiều|lệch xa nhất]].
: c) Dây đàn ghi ta rung, quả lắc đồng hồ đong đưa là các ví dụ về [[dao động cơ|chuyển động tròn|chuyển động thẳng đều]].
: d) Dao động của vật chỉ dưới tác dụng của nội lực trong hệ sau khi được kích thích gọi là dao động [[tự do|cưỡng bức|tắt dần]].
@ Hoạt động 2. Dao động tuần hoàn
: a) Dao động mà trạng thái chuyển động của vật (vị trí và vận tốc) lặp lại như cũ sau những khoảng thời gian bằng nhau gọi là dao động [[tuần hoàn|tắt dần|hỗn loạn]].
: b) Dao động tuần hoàn đơn giản nhất là [[dao động điều hòa|dao động của lá cây trong gió|dao động tắt dần]].
@ Hoạt động 3. Đồ thị dao động
Một vật dao động điều hòa có đồ thị li độ – thời gian như hình.{{dh(4,2,0,4)}}
: a) Đồ thị có dạng một đường [[hình sin|thẳng|parabol|gấp khúc]].
: b) Li độ lớn nhất của vật là [[4 cm|8 cm|2 cm]], gọi là [[biên độ|chu kì|pha]].
: c) Tại t = 0, li độ x = [[4 cm|0|−4 cm]]; tại t = 0,5 s, x = [[0|4 cm|−4 cm]]; tại t = 1 s, x = [[−4 cm|4 cm|0]].
: d) Khoảng cách giữa hai vị trí biên bằng [[8 cm|4 cm|16 cm]].
@ Hoạt động 4. Phương trình dao động điều hòa
$x = A\cos(\omega t + \varphi)$
% Li độ | Biên độ | Pha của dao động tại thời điểm t | Pha ban đầu
* x :: Li độ
* A :: Biên độ
* ωt + φ :: Pha của dao động tại thời điểm t
* φ :: Pha ban đầu
! dao động điều hòa là dao động trong đó li độ của vật là một hàm côsin (hay sin) của thời gian. A luôn dương; pha tính bằng rađian.
@@ II. Luyện tập
@ Bài 1. Đọc phương trình
Vật dao động theo phương trình x = 6cos(4πt + π/3) (cm), t tính bằng giây.
~ gan(6*cos(pi/3), 3) and gan(6*cos(4*pi*.25+pi/3), -3)
: a) Biên độ A = [[6 cm|4π cm|12 cm]], pha ban đầu φ = [[π/3|4π|4πt + π/3]].
: b) Pha của dao động tại t = 0,25 s là [[4π/3|π/3|π]].
: c) Li độ tại t = 0 là [[3 cm|6 cm|0]]; tại t = 0,25 s là [[−3 cm|3 cm|−6 cm]].
: d) Chiều dài quỹ đạo của vật là [[12 cm|6 cm|24 cm]].
@ Bài 2. Li độ và pha
Với x = A cos(ωt + φ), ghép pha với li độ.
% A | 0 | −A | A/2
* Pha bằng 0 :: A
* Pha bằng π/2 :: 0
* Pha bằng π :: −A
* Pha bằng π/3 :: A/2
@w Bài 3. Trình bày lời giải
Một vật dao động điều hòa với phương trình x = 5cos(10πt + π/2) (cm). a) Xác định biên độ, pha ban đầu. b) Tính li độ tại t = 0,15 s.
~ gan(5*cos(1.5*pi+pi/2), 5)
> a) A = 5 cm, φ = π/2.<br>b) Pha: 10π·0,15 + π/2 = 2π. x = 5cos2π = 5 cm, vật ở biên dương.
@@ III. Vận dụng
@w Bài 4. Tìm dao động quanh em
Nêu ba ví dụ về dao động cơ trong đời sống, chỉ ra vị trí cân bằng của mỗi dao động. Ví dụ nào gần với dao động điều hòa?
> Ví dụ: quả lắc đồng hồ (vị trí dây treo thẳng đứng), vật treo ở lò xo (vị trí đứng yên khi treo), dây đàn rung (vị trí dây thẳng).<br>Con lắc lò xo và quả lắc dao động góc nhỏ, ma sát nhỏ gần với dao động điều hòa.
@w Bài 5. Vẽ phác đồ thị
Nêu cách vẽ phác đồ thị x theo t của dao động x = 3cos(πt) (cm) trong 2 s đầu bằng cách lập bảng giá trị tại t = 0; 0,5; 1; 1,5; 2 s.
> x lần lượt: 3; 0; −3; 0; 3 (cm). Đánh dấu 5 điểm rồi nối bằng đường cong trơn dạng côsin, tròn ở các điểm biên, không vẽ nhọn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dao động cơ là
= chuyển động qua lại của vật quanh một vị trí cân bằng
- chuyển động của vật theo một chiều
- chuyển động tròn đều
- chuyển động có vận tốc không đổi
> Theo định nghĩa.
? Dao động điều hòa là dao động trong đó li độ của vật là
= hàm côsin (hay sin) của thời gian
- hàm bậc nhất của thời gian
- hàm bậc hai của thời gian
- hằng số
> Theo định nghĩa.
? Trong phương trình x = A cos(ωt + φ), đại lượng φ gọi là
= pha ban đầu
- pha của dao động tại thời điểm t
- li độ
- biên độ
> Pha tại t = 0.
? Trong phương trình x = A cos(ωt + φ), đại lượng ωt + φ gọi là
= pha của dao động tại thời điểm t
- pha ban đầu
- tần số góc
- biên độ
> Xác định trạng thái của vật tại t.
? Biên độ dao động là
= độ dịch chuyển cực đại của vật tính từ vị trí cân bằng
- khoảng cách giữa hai vị trí biên
- quãng đường vật đi trong một giây
- li độ tại thời điểm ban đầu
> A = |x| lớn nhất.
? Vật dao động theo phương trình x = 8cos(2πt) (cm). Biên độ dao động là
= 8 cm
- 16 cm
- 2π cm
- 4 cm
> Đọc trực tiếp.
? Vật dao động theo phương trình x = 5cos(πt + π/6) (cm). Pha ban đầu là
= π/6
- π
- πt + π/6
- 5
> Đơn vị rađian.
? Đồ thị li độ – thời gian của vật dao động điều hòa là
= đường hình sin
- đường thẳng
- đường parabol
- đường tròn
> x là hàm côsin của t.
? Vật dao động điều hòa trên đoạn thẳng dài 10 cm. Biên độ dao động là
= 5 cm
- 10 cm
- 20 cm
- 2,5 cm
> Chiều dài quỹ đạo bằng 2A.
? Đồ thị sau cho biết biên độ dao động là{{dh(6,1.2,-pi/2,2.4,.3,3)}}
= 6 cm
- 12 cm
- 3 cm
- 1,2 cm
> Li độ cực đại là 6 cm.
? Chuyển động nào sau đây **không** phải dao động cơ?
= Ô tô chạy thẳng trên đường
- Quả lắc đồng hồ đong đưa
- Dây đàn rung
- Xích đu đang đung đưa
> Ô tô không chuyển động qua lại quanh vị trí cân bằng.
? Vật dao động theo phương trình x = 4cos(πt) (cm). Tại t = 0 vật ở
= biên dương
- vị trí cân bằng
- biên âm
- li độ 2 cm
> x = 4cos0 = 4 cm.
? Vật dao động x = 10cos(2πt + π/3) (cm). Li độ tại t = 0 là
= 5 cm
- 10 cm
- 0
- 8,66 cm
> 10cos(π/3).
? Dao động tuần hoàn là dao động
= mà trạng thái chuyển động lặp lại như cũ sau những khoảng thời gian bằng nhau
- có biên độ giảm dần
- chỉ xảy ra một lần
- có đồ thị là đường thẳng
> Theo định nghĩa.
? Li độ của vật dao động điều hòa có giá trị
= từ −A đến A
- từ 0 đến A
- luôn dương
- luôn bằng A
> Vì côsin nằm giữa −1 và 1.
?ds Vật dao động điều hòa theo phương trình x = 3cos(5πt + π/2) (cm).
+ Biên độ dao động là 3 cm. > Đọc trực tiếp.
+ Tại t = 0 vật ở vị trí cân bằng. > 3cos(π/2) = 0.
- Chiều dài quỹ đạo là 3 cm. > 2A = 6 cm.
- Tại t = 0,1 s, li độ của vật là 3 cm. > Pha bằng π nên x = −3 cm.
~ gan(3*cos(.5*pi+pi/2), -3)
?ds Xét dao động điều hòa.
+ Dao động điều hòa là một dao động tuần hoàn. > Hàm côsin tuần hoàn.
- Mọi dao động tuần hoàn đều là dao động điều hòa. > Chỉ khi li độ là hàm côsin hay sin.
+ Biên độ luôn có giá trị dương. > Quy ước A > 0.
- Li độ luôn có giá trị dương. > Li độ có thể âm.
?ds Đồ thị li độ – thời gian của một vật như hình.{{dh(5,4,pi,8,1,2.5)}}
+ Biên độ là 5 cm. > Đỉnh đồ thị ở 5 cm.
+ Tại t = 0 vật ở biên âm. > x = −5 cm.
+ Tại t = 1 s vật qua vị trí cân bằng. > x = 0.
- Tại t = 2 s vật lại ở biên âm. > Ở biên dương, x = 5 cm.
?so Vật dao động x = 12cos(3πt) (cm). Chiều dài quỹ đạo là bao nhiêu? | 24 | cm
> 2A = 24 cm.
?so Vật dao động x = 8cos(πt − π/3) (cm). Li độ tại t = 0 là bao nhiêu? | 8*cos(pi/3) | cm
> x = 8cos(−π/3) = 4 cm.
?so Vật dao động x = 6cos(2πt) (cm). Li độ tại t = 1/6 s là bao nhiêu? | 6*cos(pi/3) | cm
> x = 6cos(π/3) = 3 cm.
# vd | Bài tập vận dụng | Trung bình | 40
? Vật dao động x = −5cos(πt) (cm). Pha ban đầu của dao động là
= π
- 0
- −π/2
- −5
> −5cos(πt) = 5cos(πt + π).
? Dao động x = 4sin(2πt) (cm) viết dưới dạng côsin là
= x = 4cos(2πt − π/2)
- x = 4cos(2πt + π/2)
- x = 4cos(2πt + π)
- x = 4cos(2πt)
> sinα = cos(α − π/2).
? Vật dao động điều hòa biên độ 10 cm. Khi pha dao động là 2π/3 thì li độ là
= −5 cm
- 5 cm
- −8,66 cm
- 0
~ gan(10*cos(2*pi/3), -5)
> 10cos(2π/3) = −5.
? Vật dao động điều hòa biên độ A có li độ x = A/√2 (dương). Pha dao động có thể là
= π/4
- π/3
- π/6
- π/2
> cos(π/4) = 1/√2.
? Vật dao động x = 6cos(πt + π/3) (cm). Thời điểm đầu tiên vật qua vị trí cân bằng (t > 0) là
= 1/6 s
- 1/3 s
- 1/2 s
- 2/3 s
> πt + π/3 = π/2 nên t = 1/6 s.
? Vật dao động x = 4cos(2πt) (cm). Thời điểm đầu tiên vật đến biên âm là
= 0,5 s
- 1 s
- 0,25 s
- 2 s
> 2πt = π.
? Từ phương trình x = 2cos(5t) + 1 (cm), vị trí cân bằng của vật ở tọa độ
= x = 1 cm
- x = 0
- x = 3 cm
- x = −1 cm
> x − 1 = 2cos(5t) dao động quanh 0.
? Trong phương trình x = A cos(ωt + φ), các đại lượng không đổi theo thời gian là
= A, ω, φ
- x, A, ω
- A, ω và pha ωt + φ
- x và pha
> x và pha thay đổi theo t.
? Vật dao động điều hòa theo đồ thị hình bên. Phương trình dao động là{{dh(3,2,0,4,.5,1.5)}}
= x = 3cos(πt) (cm)
- x = 3cos(2πt) (cm)
- x = 3cos(πt + π) (cm)
- x = 6cos(πt) (cm)
> Tại t = 0, x = 3; tại t = 1 s, x = −3 nên ω·1 = π.
? Tại thời điểm t, pha dao động tăng thêm 2π so với lúc đầu thì vật
= trở về trạng thái ban đầu
- ở vị trí đối xứng với vị trí ban đầu
- luôn ở vị trí cân bằng
- luôn ở biên
> Hàm côsin tuần hoàn 2π.
?ds Vật dao động x = 10cos(πt − π/6) (cm).
+ Tại t = 0, li độ khoảng 8,66 cm. > 10cos(π/6).
+ Vật đến biên dương lần đầu lúc t = 1/6 s. > πt − π/6 = 0.
- Vật qua vị trí cân bằng lần đầu lúc t = 0,5 s. > πt − π/6 = π/2 nên t = 2/3 s.
+ Tại t = 1 s, li độ khoảng −8,66 cm. > Pha tăng π so với lúc đầu.
~ gan(10*cos(pi/6), 8.66)
?ds Hai vật dao động: x₁ = 4cos(2πt) (cm), x₂ = 4cos(2πt + π) (cm).
+ Hai vật có cùng biên độ. > 4 cm.
+ Tại mọi thời điểm x₂ = −x₁. > cos(α + π) = −cosα.
- Hai vật luôn có cùng li độ. > Chỉ bằng nhau khi cùng qua vị trí cân bằng.
+ Khoảng cách lớn nhất giữa hai vật theo trục Ox là 8 cm. > |x₁ − x₂| = 8|cos2πt|.
?so Vật dao động x = 5cos(2πt + π/2) (cm). Thời điểm đầu tiên vật đến biên âm là bao nhiêu giây?| .25 | s
> 2πt + π/2 = π nên t = 1/4 = 0,25 s.
?so Vật dao động điều hòa có biên độ 20 cm. Khi pha dao động bằng π/3 thì li độ là bao nhiêu? | 10 | cm
> 20cos(π/3) = 10 cm.
?so Vật dao động x = 7cos(ωt) (cm). Quãng đường vật đi được từ lúc ở biên dương đến lúc lần đầu trở lại biên dương là bao nhiêu? | 28 | cm
> 4A = 28 cm.
?tl Một vật dao động điều hòa trên đoạn thẳng MN dài 12 cm. Chọn gốc tọa độ ở vị trí cân bằng, chiều dương từ M đến N, gốc thời gian khi vật ở M. Xác định biên độ và pha ban đầu.
> Biên độ A = 12 : 2 = 6 cm. M là biên âm vì chiều dương từ M đến N.<br>Tại t = 0: x = −6 = 6cosφ nên cosφ = −1, φ = π.
?tl Vật dao động theo phương trình x = 8cos(2πt − π/3) (cm). a) Tính li độ tại t = 0; 1/6 s; 2/3 s. b) Tìm các thời điểm vật ở biên dương.
~ gan(8*cos(2*pi/6-pi/3), 8) and gan(8*cos(4*pi/3-pi/3), -8)
> a) t = 0: x = 8cos(−π/3) = 4 cm. t = 1/6 s: x = 8cos0 = 8 cm. t = 2/3 s: x = 8cosπ = −8 cm.<br>b) 2πt − π/3 = 2kπ nên t = 1/6 + k (s), k = 0, 1, 2…
# nc | Bài tập nâng cao | Nâng cao | 30
? Phương trình nào sau đây biểu diễn một dao động điều hòa?
= x = 3sin(2πt) + 4cos(2πt)
- x = 3t·cos(2πt)
- x = 2cos(2πt²)
- x = 5 + 3t
> Tổng hai hàm sin, côsin cùng ω là một hàm côsin, biên độ √(3² + 4²) = 5.
? Dao động x = 2cos²(πt) (cm) có vị trí cân bằng và biên độ là
= x₀ = 1 cm, A = 1 cm
- x₀ = 0, A = 2 cm
- x₀ = 2 cm, A = 1 cm
- x₀ = 1 cm, A = 2 cm
> 2cos²α = 1 + cos2α.
? Vật dao động x = A cos(ωt + φ). Tại t = 0 vật có li độ A/2 và đang đi về phía vị trí cân bằng. Pha ban đầu là
= π/3
- −π/3
- 2π/3
- π/6
> Đi về vị trí cân bằng thì pha tăng làm cos giảm: φ = π/3.
? Một vật dao động x = 4cos(πt) (cm). Trong 1/3 s đầu tiên vật đi được quãng đường
= 2 cm
- 4 cm
- 3,46 cm
- 1,33 cm
> x(1/3) = 4cos(π/3) = 2 cm; đi từ 4 về 2.
?ds Vật dao động x = 6cos(2πt + 2π/3) (cm).
+ Tại t = 0 vật ở li độ −3 cm. > 6cos(2π/3).
+ Ngay sau t = 0 vật đi về phía biên âm. > Pha tăng từ 2π/3 đến π, li độ giảm.
+ Vật đến biên âm lúc t = 1/6 s. > 2πt = π/3.
- Quãng đường vật đi trong 1/6 s đầu là 9 cm. > Từ −3 đến −6: 3 cm.
?so Vật dao động x = 10cos(πt/3) (cm). Từ t = 0 đến t = 4 s vật đi được quãng đường bao nhiêu xentimét? | 25 | cm
> Pha lúc 4 s là 4π/3: x = −5 cm. Vật đi từ 10 đến −10 (20 cm) rồi quay lại −5 (5 cm): 25 cm.
?so Hai chất điểm dao động: x₁ = 3cos(πt), x₂ = 4cos(πt + π/2) (cm) trên cùng trục Ox, cùng vị trí cân bằng. Khoảng cách lớn nhất giữa chúng là bao nhiêu? | 5 | cm
> x₁ − x₂ = 3cosπt + 4sinπt có biên độ √(3² + 4²) = 5 cm.
?tl Chiếu bóng của một chất điểm M chuyển động tròn đều bán kính A, tốc độ góc ω xuống một trục đi qua tâm. Chứng minh bóng P của M dao động điều hòa.{{tron(50)}}
> Tại t = 0, OM hợp với Ox góc φ. Tại thời điểm t, góc là ωt + φ.<br>Tọa độ hình chiếu của M: x = OM·cos(ωt + φ) = A cos(ωt + φ).<br>Li độ là hàm côsin của thời gian nên P dao động điều hòa với biên độ bằng bán kính A.
?tl Một chiếc phao nổi lên xuống theo sóng, khoảng cách giữa điểm cao nhất và thấp nhất là 40 cm, thời gian đi từ điểm cao nhất xuống điểm thấp nhất là 1,5 s. Coi phao dao động điều hòa, chọn gốc thời gian lúc phao ở điểm cao nhất, trục Ox hướng lên. Viết phương trình dao động.
> A = 20 cm, φ = 0. Từ biên này đến biên kia pha tăng π trong 1,5 s: ω = π : 1,5 = 2π/3 rad/s.<br>x = 20cos(2πt/3) (cm).
""")
