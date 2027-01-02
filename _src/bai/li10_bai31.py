from ly10 import bai
B = bai(31, "Động học của chuyển động tròn đều", "🎠", """
📐 | Radian và độ dịch chuyển góc | s = θ·r
🎠 | Tốc độ góc | ω = θ/t, đơn vị rad/s
➡️ | Tốc độ và vận tốc | v = ω·r, vận tốc theo phương tiếp tuyến
🕰️ | Chu kì, tần số | ω = 2π/T = 2πf
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Radian và độ dịch chuyển góc
Vật chuyển động trên đường tròn bán kính r, trong thời gian t đi được cung dài s, bán kính nối tâm với vật quét góc θ.
: a) Góc θ gọi là [[độ dịch chuyển góc|độ dịch chuyển|quãng đường]], với θ (rad) = [[s/r|r/s|s·r]].
: b) 1 rad là góc ở tâm chắn cung có độ dài bằng [[bán kính|đường kính|chu vi]] đường tròn.
: c) Đổi đơn vị: 180° = [[π rad|2π rad|π/2 rad]]; 60° = [[π/3 rad|π/6 rad|π/4 rad]]; 1 rad ≈ [[57,3°|60°|45°]]. ~~ gan(degrees(1),57.3)
@ Hoạt động 2. Chuyển động tròn đều. Tốc độ góc
: a) Chuyển động tròn đều là chuyển động theo quỹ đạo tròn có [[tốc độ|vận tốc|gia tốc]] không thay đổi.
: b) Tốc độ góc $\omega = \dfrac{\theta}{t}$, đơn vị là [[rad/s|m/s|rad]]. Trong chuyển động tròn đều tốc độ góc [[không đổi|tăng dần|giảm dần]].
: c) Từ s = θ·r suy ra v = [[ω·r|ω/r|r/ω]].
@ Hoạt động 3. Vectơ vận tốc
{{tron(a=False)}}
: a) Vectơ vận tốc tại mỗi điểm có phương [[tiếp tuyến với đường tròn|dọc theo bán kính|thẳng đứng]] tại điểm đó.
: b) Trong chuyển động tròn đều, độ lớn vận tốc [[không đổi|luôn thay đổi]] nhưng hướng [[luôn thay đổi|không đổi]], nên vận tốc [[luôn thay đổi|không đổi]].
@ Hoạt động 4. Chu kì và tần số
: a) Chu kì T là thời gian vật đi hết [[một vòng|một giây|nửa vòng]], đơn vị là [[s|Hz|rad]].
: b) Tần số f là số vòng đi được trong [[1 giây|1 phút|1 giờ]], đơn vị là [[Hz|s|rad/s]].
: c) $f = \dfrac{1}{T}$; $\omega = \dfrac{2\pi}{T} =$ [[2πf|f/2π|2π/f]].
! quay n vòng mỗi phút thì f = n/60 (Hz).
@@ II. Luyện tập
@ Bài 1. Kim đồng hồ
% 60 s | 3 600 s | 43 200 s
* Chu kì của kim giây :: 60 s
* Chu kì của kim phút :: 3 600 s
* Chu kì của kim giờ :: 43 200 s
@ Bài 2. Đu quay
Một đu quay bán kính 5 m quay đều, mỗi vòng hết 20 s. Lấy π ≈ 3,14.
: a) Tần số là [[0,05 Hz|20 Hz|0,5 Hz]]. ~~ gan(1/20,.05)
: b) Tốc độ góc là [[0,314 rad/s|3,14 rad/s|0,628 rad/s]]. ~~ gan(2*pi/20,.314)
: c) Tốc độ của người ngồi ở mép ngoài là [[1,57 m/s|0,063 m/s|3,14 m/s]]. ~~ gan(2*pi/20*5,1.57)
@w Bài 3. Trình bày lời giải
Bánh xe đạp bán kính 33 cm lăn đều, xe chạy với tốc độ 5 m/s. Tính tốc độ góc và số vòng quay mỗi phút của bánh xe.
> Bánh xe lăn không trượt nên điểm ở vành (so với trục) có tốc độ 5 m/s.<br>ω = v/r = 5 : 0,33 ≈ 15,2 rad/s.<br>f = ω/(2π) ≈ 2,41 vòng/s, tức khoảng 145 vòng/phút. ~~ gan(5/.33,15.15) and gan(5/.33/2/pi*60,144.7)
@@ III. Vận dụng
@w Bài 4. Ngồi chỗ nào trên vòng ngựa gỗ?
Hai bạn ngồi trên vòng ngựa gỗ quay đều, một bạn ở hàng trong, một bạn ở hàng ngoài. So sánh tốc độ góc, chu kì và tốc độ của hai bạn.
> Cả hai cùng quay hết một vòng trong thời gian như nhau nên chu kì và tốc độ góc bằng nhau. Bạn ngồi ngoài có bán kính lớn hơn nên tốc độ v = ωr lớn hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Chuyển động tròn đều có
= tốc độ không đổi, hướng vận tốc thay đổi
- vận tốc không đổi ;; tốc độ thay đổi ;; quỹ đạo là đường thẳng
> Vận tốc luôn có phương tiếp tuyến nên hướng thay đổi.
? Góc 90° bằng bao nhiêu radian?
= $\dfrac{\pi}{2}$
- $\pi$ ;; $\dfrac{\pi}{4}$ ;; $\dfrac{\pi}{3}$
> 90 · π/180 = π/2.
? Góc $\dfrac{\pi}{6}$ rad bằng
= 30° ~~ degrees(pi/6)
- 60° ;; 45° ;; 15°
> π rad = 180°.
? Đơn vị của tốc độ góc là
= rad/s
- m/s ;; rad ;; Hz
> ω = θ/t.
? Liên hệ giữa tốc độ v và tốc độ góc ω trong chuyển động tròn đều là
= $v = \omega r$
- $v = \dfrac{\omega}{r}$ ;; $v = \omega r^2$ ;; $v = \omega^2 r$
> s = θr, chia hai vế cho t.
? Chu kì của chuyển động tròn đều là
= thời gian vật đi hết một vòng
- số vòng vật đi trong 1 giây ;; góc quét trong 1 giây ;; quãng đường đi trong 1 vòng
> Đơn vị chu kì là giây.
? Liên hệ giữa chu kì và tần số là
= $f = \dfrac{1}{T}$
- $f = 2\pi T$ ;; $f = T$ ;; $f = \dfrac{2\pi}{T}$
> Tần số là số vòng trong 1 giây.
? Công thức nào đúng?
= $\omega = \dfrac{2\pi}{T}$
- $\omega = 2\pi T$ ;; $\omega = \dfrac{T}{2\pi}$ ;; $\omega = \dfrac{2\pi}{f}$
> Một vòng ứng với góc 2π rad.
? Vectơ vận tốc trong chuyển động tròn đều
= có phương tiếp tuyến với quỹ đạo
- hướng vào tâm ;; hướng ra xa tâm ;; có hướng không đổi
> Vuông góc với bán kính tại điểm đang xét.
? Một vật quay 5 vòng trong 10 s. Tần số của vật là
= 0,5 Hz ~~ 5/10
- 2 Hz ;; 50 Hz ;; 5 Hz
> f = 5 : 10.
? Vật chuyển động tròn đều bán kính 0,5 m với tốc độ góc 4 rad/s. Tốc độ của vật là
= 2 m/s ~~ 4*.5
- 8 m/s ;; 0,125 m/s ;; 4 m/s
> v = 4 · 0,5.
? Vật đi được cung dài 3 m trên đường tròn bán kính 2 m. Độ dịch chuyển góc là
= 1,5 rad ~~ 3/2
- 6 rad ;; 0,67 rad ;; 1,5°
> θ = s/r = 3 : 2.
? Chuyển động nào <b>gần đúng</b> là tròn đều?
= Đầu cánh quạt trần khi quạt chạy ổn định
- Con lắc đồng hồ ;; Xe máy đang phanh khi vào cua ;; Quả bóng bị ném xiên
> Quay ổn định nên tốc độ không đổi.
? Đĩa quay 45 vòng/phút có tần số
= 0,75 Hz ~~ 45/60
- 45 Hz ;; 1,33 Hz ;; 4,7 Hz
> 45 : 60 = 0,75.
? Kim giây của đồng hồ có tốc độ góc gần bằng
= 0,105 rad/s ~~ 2*pi/60
- 6,28 rad/s ;; 0,017 rad/s ;; 1,05 rad/s
> 2π : 60.
?ds Xét chuyển động tròn đều.
+ Tốc độ góc không đổi. > Theo định nghĩa.
- Vận tốc không đổi. > Hướng thay đổi.
+ Trong những khoảng thời gian bằng nhau vật đi được những cung bằng nhau. > Tốc độ không đổi.
- Chu kì càng lớn thì vật quay càng nhanh. > Chu kì lớn thì quay chậm.
?ds Hai điểm A, B trên một đĩa đang quay đều; A cách tâm 10 cm, B cách tâm 20 cm.
+ Hai điểm có cùng chu kì. > Cùng gắn trên đĩa.
+ Hai điểm có cùng tốc độ góc. > Quét cùng góc trong cùng thời gian.
- Hai điểm có cùng tốc độ. > v<sub>B</sub> = 2v<sub>A</sub>.
- Độ dịch chuyển góc của B gấp đôi của A. > Bằng nhau.
?ds Quạt quay đều 300 vòng/phút, cánh dài 0,4 m tính từ trục đến đầu cánh.
+ Tần số là 5 Hz. > 300 : 60. ~~ 300/60==5
+ Chu kì là 0,2 s. > 1 : 5. ~~ 1/5==.2
+ Tốc độ góc là 10π rad/s. > 2π · 5.
- Tốc độ của đầu cánh khoảng 31,4 m/s. > 10π · 0,4 ≈ 12,6 m/s. ~~ gan(10*pi*.4,31.4)
?so Vật chuyển động tròn đều với chu kì 0,25 s. Tính tần số. | 1/.25 | Hz
> f = 1 : 0,25 = 4 Hz.
?so Vật chuyển động tròn đều với tốc độ 6 m/s, bán kính 1,5 m. Tính tốc độ góc. | 6/1.5 | rad/s
> ω = 6 : 1,5 = 4 rad/s.
?tl Định nghĩa radian. Chứng tỏ một vòng tròn ứng với 2π rad.
> 1 rad là góc ở tâm chắn cung có độ dài bằng bán kính. Một vòng có s = 2πr nên θ = s/r = 2π rad.
?tl Vì sao nói chuyển động tròn đều là chuyển động có vận tốc thay đổi dù tốc độ không đổi?
> Vận tốc là đại lượng vectơ. Trong chuyển động tròn đều độ lớn vận tốc không đổi nhưng phương tiếp tuyến thay đổi từ điểm này sang điểm khác, nên vectơ vận tốc thay đổi, vật có gia tốc.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Trái Đất tự quay một vòng trong 24 h, bán kính 6 400 km. Tốc độ của một điểm ở xích đạo do tự quay khoảng
= 465 m/s ~~ 2*pi*6.4e6/86400
- 1 675 m/s ;; 74 m/s ;; 267 m/s
> v = 2π · 6 400 000 : 86 400 ≈ 465 m/s.
? Kim phút dài gấp 1,5 lần kim giờ. Tỉ số tốc độ của đầu kim phút và đầu kim giờ là
= 18 ~~ 12*1.5
- 12 ;; 8 ;; 1,5
> ω kim phút gấp 12 lần; 12 · 1,5 = 18.
? Một điểm trên vành bánh xe bán kính 0,3 m có tốc độ (so với trục) 9 m/s. Chu kì quay khoảng
= 0,21 s ~~ 2*pi*.3/9
- 4,77 s ;; 0,033 s ;; 30 s
> T = 2πr/v = 1,885 : 9 ≈ 0,21 s.
? Đĩa quay đều, điểm ở mép có tốc độ 3 m/s, điểm gần tâm hơn 10 cm có tốc độ 2 m/s. Bán kính đĩa là
= 30 cm ~~ 3/((3-2)/.1)*100
- 20 cm ;; 15 cm ;; 40 cm
> ω = (3 − 2) : 0,1 = 10 rad/s; R = 3 : 10 = 0,3 m.
? Vệ tinh bay tròn đều ở độ cao 600 km, chu kì 97 phút, bán kính Trái Đất 6 400 km. Tốc độ của vệ tinh khoảng
= 7,6 km/s ~~ 2*pi*7000/(97*60)
- 6,9 km/s ;; 0,65 km/s ;; 453 km/s
> r = 7 000 km; v = 2π · 7 000 : 5 820 ≈ 7,56 km/s.
? Sau ¼ chu kì, vật chuyển động tròn đều bán kính r có độ lớn độ dịch chuyển là
= $r\sqrt 2$
- $\dfrac{\pi r}{2}$ ;; $2r$ ;; $r$
> Dây cung chắn góc 90°; πr/2 là quãng đường.
? Tốc độ góc 120 vòng/phút bằng
= 12,57 rad/s ~~ 4*pi
- 2 rad/s ;; 120 rad/s ;; 754 rad/s
> 2 vòng/s · 2π = 4π ≈ 12,57.
? Ô tô vào khúc cua là cung tròn bán kính 100 m, góc ở tâm 60°, tốc độ 36 km/h không đổi. Thời gian đi hết khúc cua khoảng
= 10,5 s ~~ 100*pi/3/10
- 6,0 s ;; 2,9 s ;; 600 s
> s = 100 · π/3 ≈ 104,7 m; t = 104,7 : 10.
? Hai bánh răng ăn khớp nhau, bánh nhỏ 20 răng quay 90 vòng/phút, bánh lớn 60 răng. Bánh lớn quay
= 30 vòng/phút ~~ 90*20/60
- 270 vòng/phút ;; 90 vòng/phút ;; 45 vòng/phút
> Số răng qua điểm khớp trong mỗi phút như nhau.
? Đồ thị góc quét θ theo thời gian t của hai vật chuyển động tròn đều như hình. Nhận xét đúng là
{{dt([("d","1",[(0,0),(4,8)]),("x","2",[(0,0),(4,4)])],"t (s)","θ (rad)",(0,4,1),(0,10,2))}}
= Tốc độ góc vật 1 gấp đôi vật 2
- Chu kì vật 1 gấp đôi vật 2 ;; Hai vật có cùng tốc độ góc ;; Bán kính quỹ đạo vật 1 gấp đôi vật 2
> ω₁ = 8 : 4 = 2 rad/s; ω₂ = 1 rad/s. Đồ thị không cho biết bán kính. ~~ 8/4==2*4/4
?ds Một vòng quay quan sát đường kính 120 m quay đều, mỗi vòng hết 30 phút.
+ Chu kì là 1 800 s. > 30 · 60. ~~ 30*60==1800
+ Tốc độ góc khoảng 0,0035 rad/s. > 2π : 1 800. ~~ gan(2*pi/1800,.0035)
- Tốc độ của cabin khoảng 0,42 m/s. > r = 60 m nên v ≈ 0,21 m/s. ~~ gan(2*pi/1800*60,.42)
+ Sau 15 phút, một cabin dịch chuyển 120 m (độ lớn độ dịch chuyển). > Nửa vòng: độ dịch chuyển bằng đường kính.
?ds Xe đạp chạy đều 18 km/h, bánh xe bán kính 0,35 m; đĩa có 48 răng, líp có 16 răng.
+ Tốc độ xe là 5 m/s. > 18 : 3,6.
+ Tốc độ góc bánh xe khoảng 14,3 rad/s. > 5 : 0,35. ~~ gan(5/.35,14.3)
- Khi bánh sau quay 1 vòng thì đĩa quay 3 vòng. > Líp 16 răng nên đĩa chỉ quay 1/3 vòng. ~~ 16/48==3
+ Mỗi vòng đạp, xe đi được khoảng 6,6 m. > 3 · 2π · 0,35. ~~ gan(3*2*pi*.35,6.6)
?so Đĩa quay đều, trong 3 s quét góc 24 rad. Tính tốc độ góc. | 24/3 | rad/s
> ω = 24 : 3 = 8 rad/s.
?so Một vật chuyển động tròn đều bán kính 2 m, tốc độ 5 m/s. Trong 4 s, độ dịch chuyển góc là bao nhiêu? | 5*4/2 | rad
> s = 20 m; θ = 20 : 2 = 10 rad.
?so Động cơ quay 1 500 vòng/phút. Tính tần số. | 1500/60 | Hz
> 1 500 : 60 = 25 Hz.
?so Quạt có tốc độ góc 40 rad/s, đầu cánh có tốc độ 14 m/s. Tính chiều dài từ trục đến đầu cánh theo cm. | 14/40*100 | cm
> r = 14 : 40 = 0,35 m = 35 cm.
?tl Kim giờ dài 8 cm, kim phút dài 12 cm. Tính tốc độ góc và tốc độ của đầu mỗi kim.
> Kim giờ: ω = 2π/43 200 ≈ 1,45 · 10⁻⁴ rad/s; v ≈ 1,16 · 10⁻⁵ m/s.<br>Kim phút: ω = 2π/3 600 ≈ 1,75 · 10⁻³ rad/s; v ≈ 2,09 · 10⁻⁴ m/s. ~~ gan(2*pi/43200*.08,1.16e-5) and gan(2*pi/3600*.12,2.09e-4)
?tl Mặt Trăng quay quanh Trái Đất với chu kì 27,3 ngày, khoảng cách tới tâm Trái Đất 384 000 km. Tính tốc độ góc và tốc độ của Mặt Trăng, coi quỹ đạo tròn.
> T = 27,3 · 86 400 ≈ 2,36 · 10⁶ s; ω ≈ 2,66 · 10⁻⁶ rad/s; v = ωr ≈ 1,02 · 10³ m/s (khoảng 1 km/s). ~~ gan(2*pi/(27.3*86400)*3.84e8,1023)
# nc | Bài tập vận dụng | Nâng cao | 35
? Lúc 12 h hai kim giờ và phút trùng nhau. Sau thời gian ngắn nhất bao lâu chúng lại trùng nhau?
= 65,5 phút ~~ 720/11
- 60 phút ;; 66,7 phút ;; 55 phút
> ω<sub>phút</sub>t − ω<sub>giờ</sub>t = 2π nên t = 12/11 h ≈ 65,5 phút.
? Hai bánh đai nối nhau bằng dây không trượt, bán kính 10 cm và 25 cm. Bánh nhỏ quay 15 vòng/s thì bánh lớn có tốc độ góc
= 37,7 rad/s ~~ 2*pi*15*10/25
- 94,2 rad/s ;; 6 rad/s ;; 235,6 rad/s
> Hai vành cùng tốc độ dài; f = 15 · 10 : 25 = 6 vòng/s; ω = 12π.
? Hai điểm ở vĩ độ 0° và 60° trên Trái Đất. Tỉ số tốc độ do Trái Đất tự quay của chúng là
= 2 ~~ 1/cd(60)
- 1 ;; 0,5 ;; 1,73
> Bán kính quỹ đạo ở vĩ độ 60° là R·cos 60°.
? Chất điểm chuyển động tròn đều, độ biến thiên vận tốc sau ½ chu kì có độ lớn
= 2v
- 0 ;; v ;; v√2
> Vận tốc đổi sang hướng ngược lại.
?ds Viên đạn bắn xuyên qua hai đĩa giấy mỏng song song cách nhau 1,2 m, cùng quay đều trên một trục với tần số 20 Hz. Hai lỗ thủng lệch nhau góc 18° (góc quay nhỏ hơn một vòng).
+ Tốc độ góc của đĩa là 40π rad/s. > 2π · 20.
+ Đĩa quay 18° trong 0,0025 s. > (18 : 360) : 20. ~~ gan(18/360/20,.0025)
+ Tốc độ của đạn là 480 m/s. > 1,2 : 0,0025. ~~ gan(1.2/.0025,480)
- Nếu đĩa quay nhanh gấp đôi, góc lệch là 9°. > Góc lệch gấp đôi, 36°.
?so Hai xe chạy trên đường đua tròn bán kính 50 m cùng chiều, cùng xuất phát một chỗ, tốc độ góc 0,30 rad/s và 0,25 rad/s. Sau 20 s, hai xe lệch nhau góc bao nhiêu rad? | (.3-.25)*20 | rad
> Δθ = 0,05 · 20 = 1 rad.
?so Xe có bánh bán kính 0,3 m lắp nhầm bánh bán kính 0,33 m, đồng hồ (đếm vòng quay, tính theo bánh 0,3 m) chỉ 60 km/h. Tốc độ thật là bao nhiêu? | 60*.33/.3 | km/h
> 60 · 0,33 : 0,3 = 66 km/h.
?tl Quan sát trong phim, bánh xe quay nhanh đôi khi trông như đứng yên. Giả sử phim quay 24 hình/giây, bánh xe có 6 nan hoa giống nhau. Giải thích và tính tần số quay nhỏ nhất (khác 0) để bánh xe trông như đứng yên.
> Giữa hai khung hình liên tiếp (1/24 s), nếu bánh quay đúng một góc bằng góc giữa hai nan hoa (60° = 1/6 vòng) thì hình ảnh giống hệt nhau nên trông như đứng yên.<br>f nhỏ nhất: (1/6) : (1/24) = 4 vòng/s. ~~ gan(24/6,4)
?tl Đề xuất cách đo tốc độ góc và tốc độ của đầu cánh quạt bàn bằng điện thoại quay video chậm 240 hình/giây và một thước.
> Dán mẩu giấy màu lên một cánh, quay video chậm vuông góc mặt quạt. Đếm số khung hình N để mẩu giấy quay trọn n vòng: T = N/(240n), ω = 2π/T. Đo khoảng cách r từ trục đến đầu cánh khi quạt đã tắt, v = ωr. Lặp lại với nhiều số vòng để giảm sai số. Không đưa thước hay tay vào khi quạt đang quay.
""")
