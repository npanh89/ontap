from li12 import bai
B = bai(17, "Máy phát điện xoay chiều", "🔌", """
🔄 | Nguyên tắc | Khung dây quay đều trong từ trường đều
〰️ | Dòng điện xoay chiều | i = I₀cos(ωt + φ), chu kì, tần số
📏 | Giá trị hiệu dụng | I = I₀/√2, U = U₀/√2
⚙️ | Máy phát điện | Phần cảm, phần ứng, stato, rôto
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nguyên tắc tạo ra dòng điện xoay chiều
: a) Khung dây quay đều trong từ trường đều, quanh trục vuông góc với đường sức từ, thì từ thông qua khung [[biến thiên điều hòa|không đổi|tăng mãi]].
: b) Khi đó trong khung xuất hiện suất điện động [[xoay chiều|không đổi]] do hiện tượng [[cảm ứng điện từ|nhiễm điện|tỏa nhiệt]].
: c) Suất điện động cực đại của khung N vòng, diện tích S, quay với tốc độ góc ω: E₀ = [[N·B·S·ω|N·B·S/ω|B·S·ω/N]].
: d) Từ thông và suất điện động biến thiên [[vuông pha với nhau|cùng pha|ngược pha]]: khi từ thông cực đại thì suất điện động bằng [[0|E₀]].
@ Hoạt động 2. Biểu thức của dòng điện xoay chiều
{{do_thi2([(DO, "i", lambda x: 2*math.cos(2*math.pi*x/20))], "t (ms)", "i (A)", (0, 40, 5), (-3, 3, 1))}}
: a) Dòng điện xoay chiều có cường độ [[biến thiên theo quy luật hàm sin hoặc cosin|không đổi theo thời gian|tăng đều theo thời gian]].
: b) Trên đồ thị, cường độ cực đại I₀ = [[2 A|3 A|4 A]], chu kì T = [[20 ms|10 ms|40 ms]].
: c) Tần số f = 1/T = [[50 Hz|20 Hz|100 Hz]], tần số góc ω = 2πf = [[100π rad/s|50π rad/s|20π rad/s]]. ## 1/.02==50
: d) Trong mỗi chu kì dòng điện đổi chiều [[2 lần|1 lần|4 lần]], vậy mỗi giây đổi chiều [[100 lần|50 lần|25 lần]].
@ Hoạt động 3. Giá trị hiệu dụng
: a) Cường độ hiệu dụng của dòng điện xoay chiều bằng cường độ của dòng điện không đổi tỏa ra [[cùng nhiệt lượng|cùng điện tích|cùng từ thông]] trên cùng một điện trở, trong cùng thời gian.
: b) Liên hệ giữa giá trị hiệu dụng và cực đại: I = [[I₀/√2|I₀·√2|I₀/2]], U = [[U₀/√2|U₀·√2|U₀/2]].
: c) Ampe kế và vôn kế xoay chiều chỉ giá trị [[hiệu dụng|cực đại|tức thời]].
: d) Mạng điện gia đình có U = 220 V thì điện áp cực đại khoảng [[311 V|220 V|156 V]]. ## abs(220*sqrt(2)-311)<1
@ Hoạt động 4. Cấu tạo máy phát điện xoay chiều
% phần tạo ra từ trường (nam châm) | phần có suất điện động cảm ứng (cuộn dây) | bộ phận đứng yên | bộ phận quay
* Phần cảm :: phần tạo ra từ trường (nam châm)
* Phần ứng :: phần có suất điện động cảm ứng (cuộn dây)
* Stato :: bộ phận đứng yên
* Rôto :: bộ phận quay
! có hai cách: phần ứng quay (cần bộ góp gồm vành khuyên và chổi quét) hoặc phần cảm quay, phần ứng đứng yên.
@@ II. Vận dụng
@w Hoạt động 5. Viết biểu thức suất điện động
Khung dây 100 vòng, diện tích 50 cm², quay đều 50 vòng/s trong từ trường đều 0,2 T. Lúc t = 0, pháp tuyến của khung cùng hướng với vectơ cảm ứng từ. Viết biểu thức từ thông qua khung và suất điện động.
> ω = 2π · 50 = 100π rad/s. Φ = NBS cos ωt = 100 · 0,2 · 50·10⁻⁴ cos(100πt) = 0,1 cos(100πt) (Wb). E₀ = NBSω = 0,1 · 100π = 10π ≈ 31,4 V. Suất điện động e = −Φ′ = 10π sin(100πt) = 10π cos(100πt − π/2) (V).
@w Hoạt động 6. An toàn điện
Nêu bốn quy tắc an toàn khi sử dụng dòng điện xoay chiều trong gia đình.
> Ví dụ: (1) không chạm tay vào dây trần, ổ cắm, nhất là khi tay ướt; (2) ngắt cầu dao, rút phích cắm trước khi sửa chữa; (3) dùng dây dẫn có vỏ bọc tốt, đúng tiết diện, lắp cầu chì hoặc cầu dao tự động; (4) nối đất vỏ kim loại của thiết bị như tủ lạnh, máy giặt; (5) gặp người bị điện giật phải ngắt nguồn điện hoặc dùng vật cách điện tách nạn nhân ra trước khi sơ cứu.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Nguyên tắc hoạt động của máy phát điện xoay chiều dựa trên hiện tượng
= cảm ứng điện từ.
- cộng hưởng.
- tỏa nhiệt của dòng điện.
- nhiễm điện do cọ xát.
> Từ thông qua các cuộn dây biến thiên nên xuất hiện suất điện động cảm ứng.
? Cường độ dòng điện xoay chiều có biểu thức $i=I_0\cos(\omega t+\varphi)$. Đại lượng $I_0$ gọi là
= cường độ dòng điện cực đại.
- cường độ dòng điện hiệu dụng.
- cường độ dòng điện tức thời.
- pha ban đầu.
> i là giá trị tức thời, I₀ là giá trị cực đại.
? Mối liên hệ giữa cường độ hiệu dụng I và cường độ cực đại I₀ là
= $I=\dfrac{I_0}{\sqrt2}$.
- $I=I_0\sqrt2$.
- $I=\dfrac{I_0}{2}$.
- $I=2I_0$.
> Tương tự với điện áp và suất điện động.
? Số chỉ của ampe kế xoay chiều cho biết
= cường độ dòng điện hiệu dụng.
- cường độ dòng điện cực đại.
- cường độ dòng điện tức thời.
- cường độ trung bình trong một chu kì.
> Các dụng cụ đo điện xoay chiều thông thường chỉ giá trị hiệu dụng. Giá trị trung bình trong một chu kì bằng 0.
? Dòng điện xoay chiều $i=3\cos(100\pi t)$ (A) có tần số là
= 50 Hz. ## 100*pi/(2*pi)
- 100 Hz.
- 100π Hz.
- 60 Hz.
> f = ω/(2π) = 100π : 2π = 50 Hz.
? Điện áp $u=220\sqrt2\cos(100\pi t)$ (V) có giá trị hiệu dụng là
= 220 V.
- 311 V.
- 110 V.
- 440 V.
> U = U₀/√2 = 220 V.
? Khung dây N vòng, diện tích S quay đều với tốc độ góc ω trong từ trường đều B (trục quay vuông góc với $\vec B$). Suất điện động cực đại là
= $E_0=NBS\omega$.
- $E_0=\dfrac{NBS}{\omega}$.
- $E_0=\dfrac{NBS\omega}{\sqrt2}$.
- $E_0=BS\omega$.
> $e=-\Phi'$ với $\Phi=NBS\cos(\omega t+\varphi)$ nên biên độ của e là NBSω.
? Trong máy phát điện xoay chiều, phần cảm là phần
= tạo ra từ trường.
- tạo ra dòng điện cảm ứng.
- luôn đứng yên.
- đưa dòng điện ra mạch ngoài.
> Phần cảm là nam châm. Phần ứng gồm các cuộn dây có suất điện động cảm ứng.
? Rôto của máy phát điện xoay chiều
= là bộ phận quay, có thể là phần cảm hoặc phần ứng.
- luôn là phần cảm.
- luôn là phần ứng.
- là bộ phận đứng yên.
> Tên gọi stato, rôto dựa vào việc đứng yên hay quay.
? Dòng điện xoay chiều tần số 50 Hz đổi chiều bao nhiêu lần trong mỗi giây?
= 100 lần.
- 50 lần.
- 25 lần.
- 200 lần.
> Mỗi chu kì đổi chiều 2 lần, mỗi giây có 50 chu kì.
? Thiết bị nào sau đây chỉ dùng tác dụng nhiệt của dòng điện nên dùng được cả điện xoay chiều và điện một chiều (cùng giá trị hiệu dụng)?
= Ấm đun nước dùng dây điện trở.
- Máy biến áp.
- Quạt trần dùng động cơ xoay chiều.
- Bình điện phân để mạ kim loại.
> Tác dụng nhiệt không phụ thuộc chiều dòng điện. Mạ điện cần dòng điện một chiều, máy biến áp cần dòng điện xoay chiều.
? Trên một bóng đèn ghi "220 V – 40 W". Giá trị 220 V là
= điện áp hiệu dụng định mức.
- điện áp cực đại.
- điện áp tức thời.
- điện áp trung bình.
> Các thông số ghi trên thiết bị điện xoay chiều là giá trị hiệu dụng.
? Khi từ thông qua khung dây đang quay đều có độ lớn cực đại thì suất điện động cảm ứng trong khung
= bằng 0.
- có độ lớn cực đại.
- bằng giá trị hiệu dụng.
- bằng một nửa giá trị cực đại.
> Từ thông và suất điện động vuông pha nhau.
? Hành động nào sau đây bảo đảm an toàn điện?
= Ngắt cầu dao trước khi sửa chữa mạch điện.
- Dùng tay ướt để cắm phích điện.
- Dùng dây đồng to thay cho dây chì bị đứt.
- Chạm tay kéo ngay người đang bị điện giật.
> Các việc còn lại đều nguy hiểm. Khi có người bị điện giật, phải ngắt nguồn điện trước.
?ds Dòng điện $i=4\cos\left(100\pi t+\dfrac{\pi}{3}\right)$ (A).
+ Cường độ dòng điện cực đại là 4 A. > Hệ số trước hàm cosin.
+ Chu kì của dòng điện là 0,02 s. > T = 2π/ω. ## abs(2*pi/(100*pi)-.02)<1e-9
- Cường độ hiệu dụng là 4√2 A. > I = 4/√2 = 2√2 A.
- Lúc t = 0, cường độ dòng điện bằng 4 A. > i = 4cos(π/3) = 2 A. ## abs(4*cos(60)-4)<1e-9
?ds Xét máy phát điện xoay chiều.
+ Phần cảm có thể đứng yên hoặc quay. > Tùy cách bố trí máy.
+ Nếu phần ứng quay thì cần có bộ góp (vành khuyên và chổi quét) để lấy điện ra ngoài. > Để dây nối ra ngoài không bị xoắn.
- Máy phát điện biến đổi điện năng thành cơ năng. > Biến đổi cơ năng thành điện năng.
- Rôto quay càng nhanh thì tần số dòng điện phát ra càng nhỏ. > Quay càng nhanh thì tần số càng lớn.
?ds Khung dây quay đều trong từ trường đều, trục quay vuông góc với đường sức từ.
+ Từ thông qua khung biến thiên điều hòa. > Φ = NBS cos(ωt + φ).
+ Tần số suất điện động bằng số vòng quay của khung trong một giây. > Mỗi vòng quay ứng với một chu kì.
- Suất điện động cực đại không phụ thuộc tốc độ quay. > E₀ = NBSω tỉ lệ với ω.
- Suất điện động có độ lớn cực đại khi mặt khung vuông góc với đường sức từ. > Khi đó từ thông cực đại nên suất điện động bằng 0.
?tl Nêu định nghĩa cường độ hiệu dụng của dòng điện xoay chiều và cho biết vì sao cần dùng giá trị hiệu dụng.
> Cường độ hiệu dụng của dòng điện xoay chiều có giá trị bằng cường độ của một dòng điện không đổi, sao cho khi lần lượt qua cùng một điện trở trong cùng thời gian thì tỏa ra nhiệt lượng bằng nhau; I = I₀/√2. Giá trị tức thời thay đổi liên tục nên khó dùng. Giá trị hiệu dụng cho phép tính công suất tỏa nhiệt P = I²R giống như với dòng điện không đổi, và là giá trị mà các dụng cụ đo chỉ ra.
?tl Mô tả cấu tạo và nguyên tắc hoạt động của máy phát điện xoay chiều.
> Cấu tạo: phần cảm là nam châm (vĩnh cửu hoặc nam châm điện) tạo ra từ trường; phần ứng gồm các cuộn dây. Một phần đứng yên gọi là stato, phần kia quay gọi là rôto. Hoạt động: khi rôto quay, từ thông qua các cuộn dây biến thiên tuần hoàn, trong các cuộn dây xuất hiện suất điện động cảm ứng xoay chiều. Nối với mạch ngoài kín thì có dòng điện xoay chiều.
# lt | Luyện tập: các đại lượng của dòng điện xoay chiều | Trung bình | 40
? Cường độ dòng điện qua một mạch có biểu thức $i=2\sqrt2\cos(120\pi t)$ (A). Cường độ hiệu dụng và tần số lần lượt là
= 2 A và 60 Hz.
- 2√2 A và 60 Hz.
- 2 A và 120 Hz.
- 4 A và 60 Hz.
> I = 2√2/√2 = 2 A; f = 120π/(2π) = 60 Hz.
? Đồ thị điện áp theo thời gian như hình. Điện áp cực đại và chu kì là{{do_thi2([(XA, "u", lambda x: 200*math.sin(2*math.pi*x/16))], "t (ms)", "u (V)", (0, 32, 4), (-300, 300, 100))}}
= 200 V và 16 ms.
- 200 V và 8 ms.
- 300 V và 16 ms.
- 400 V và 32 ms.
> Đỉnh đồ thị ở 200 V. Đồ thị lặp lại sau 16 ms.
? Một điện áp xoay chiều có chu kì 16 ms. Tần số của nó là
= 62,5 Hz. ## 1/.016
- 16 Hz.
- 50 Hz.
- 31,25 Hz.
> f = 1 : 0,016 = 62,5 Hz.
? Khung dây 200 vòng, diện tích 100 cm², quay đều với tốc độ góc 50 rad/s trong từ trường đều 0,1 T, trục quay vuông góc với đường sức từ. Suất điện động cực đại là
= 10 V. ## 200*.1*.01*50
- 100 V.
- 7,1 V.
- 0,2 V.
> E₀ = NBSω = 200 · 0,1 · 0,01 · 50 = 10 V.
? Từ thông qua khung có biểu thức $\Phi=0,02\cos(100\pi t)$ (Wb). Suất điện động cực đại trong khung là
= 2π V.
- 2 V.
- 0,02 V.
- 200π V.
> E₀ = ωΦ₀ = 100π · 0,02 = 2π V (khoảng 6,28 V).
? Biết từ thông qua khung $\Phi=\Phi_0\cos\omega t$. Biểu thức suất điện động cảm ứng là
= $e=\omega\Phi_0\cos\left(\omega t-\dfrac{\pi}{2}\right)$.
- $e=\omega\Phi_0\cos\left(\omega t+\dfrac{\pi}{2}\right)$.
- $e=\omega\Phi_0\cos\omega t$.
- $e=-\omega\Phi_0\cos\omega t$.
> $e=-\Phi'=\omega\Phi_0\sin\omega t=\omega\Phi_0\cos\left(\omega t-\dfrac{\pi}{2}\right)$. Suất điện động trễ pha π/2 so với từ thông.
? Dòng điện xoay chiều $i=I_0\cos(\omega t)$ chạy qua điện trở R. Nhiệt lượng tỏa ra trong thời gian t (rất dài so với chu kì) là
= $Q=\dfrac{I_0^2}{2}Rt$.
- $Q=I_0^2Rt$.
- $Q=\dfrac{I_0}{\sqrt2}Rt$.
- $Q=2I_0^2Rt$.
> Q = I²Rt với I = I₀/√2.
? Đặt điện áp xoay chiều có giá trị hiệu dụng 220 V vào hai đầu điện trở 110 Ω. Cường độ dòng điện cực đại qua điện trở là
= 2√2 A.
- 2 A.
- √2 A.
- 4 A.
> I = 220 : 110 = 2 A, I₀ = 2√2 A.
? Một bếp điện 220 V – 1100 W hoạt động bình thường. Cường độ hiệu dụng qua bếp là
= 5 A. ## 1100/220
- 7,07 A.
- 0,2 A.
- 3,5 A.
> I = P : U = 1100 : 220 = 5 A (bếp điện chỉ có điện trở).
? Khung dây quay đều 600 vòng/phút trong từ trường đều. Tần số của suất điện động là
= 10 Hz. ## 600/60
- 600 Hz.
- 60 Hz.
- 100 Hz.
> f = 600 : 60 = 10 vòng/s = 10 Hz.
? Nếu tốc độ quay của khung dây trong từ trường đều tăng gấp đôi thì
= suất điện động cực đại và tần số đều tăng gấp đôi.
- chỉ tần số tăng gấp đôi.
- chỉ suất điện động cực đại tăng gấp đôi.
- suất điện động cực đại tăng gấp bốn, tần số tăng gấp đôi.
> E₀ = NBSω và f = ω/(2π) đều tỉ lệ thuận với ω.
? Tại thời điểm t, điện áp $u=200\cos\left(100\pi t\right)$ (V) có giá trị 100 V và đang giảm. Pha của điện áp lúc đó là
= π/3 rad.
- −π/3 rad.
- π/6 rad.
- 2π/3 rad.
> cos(pha) = 0,5 nên pha là ±π/3. Hàm cosin đang giảm khi pha nằm trong khoảng từ 0 đến π, nên pha bằng π/3.
?ds Đồ thị cường độ dòng điện qua điện trở R = 50 Ω như hình.{{do_thi2([(DO, "i", lambda x: 2*math.cos(2*math.pi*x/20))], "t (ms)", "i (A)", (0, 40, 5), (-3, 3, 1))}}
+ Tần số dòng điện là 50 Hz. > T = 20 ms. ## 1/.02==50
+ Cường độ hiệu dụng khoảng 1,41 A. > 2 : √2. ## abs(2/sqrt(2)-1.41)<.01
+ Công suất tỏa nhiệt trung bình trên R là 100 W. > P = I²R = 2 · 50. ## abs((2/sqrt(2))**2*50-100)<1e-6
- Biểu thức dòng điện là i = 2cos(50πt) (A). > ω = 2π · 50 = 100π rad/s nên i = 2cos(100πt) (A).
?ds Khung dây 100 vòng, diện tích 60 cm², quay đều 25 vòng/s trong từ trường đều 0,5 T, trục quay vuông góc với đường sức. Lúc t = 0, pháp tuyến cùng hướng với $\vec B$.
+ Tốc độ góc của khung là 50π rad/s. > 2π · 25.
+ Từ thông cực đại qua khung là 0,3 Wb. > 100 · 0,5 · 60·10⁻⁴. ## abs(100*.5*60e-4-.3)<1e-9
- Suất điện động cực đại là 30π V. > E₀ = 0,3 · 50π = 15π V. ## abs(.3*50-30)<1e-9
- Lúc t = 0, suất điện động có giá trị cực đại. > Lúc đó từ thông cực đại nên suất điện động bằng 0.
?ds Mạng điện gia đình ở Việt Nam có điện áp hiệu dụng 220 V, tần số 50 Hz.
+ Điện áp cực đại khoảng 311 V. > 220√2. ## abs(220*sqrt(2)-311)<.5
+ Mỗi giây điện áp tức thời bằng 0 đúng 100 lần. > Mỗi chu kì có 2 lần bằng 0.
- Vôn kế xoay chiều mắc vào ổ điện chỉ 311 V. > Vôn kế chỉ giá trị hiệu dụng 220 V.
- Chu kì của điện áp là 0,2 s. > T = 1 : 50 = 0,02 s. ## 1/50==.2
?so Dòng điện xoay chiều có cường độ cực đại 5√2 A. Cường độ hiệu dụng bằng bao nhiêu ampe? | 5 | A
> I = 5√2 : √2 = 5 A.
?so Khung dây 500 vòng, diện tích 200 cm², quay đều trong từ trường đều 0,02 T với tốc độ góc 100 rad/s, trục quay vuông góc với đường sức. Suất điện động cực đại bằng bao nhiêu vôn? | round(500*.02*.02*100,6) | V
> E₀ = 500 · 0,02 · 0,02 · 100 = 20 V.
?so Một dòng điện xoay chiều có cường độ hiệu dụng 2 A chạy qua điện trở 30 Ω trong 5 phút. Nhiệt lượng tỏa ra bằng bao nhiêu kJ? | 4*30*300/1000 | kJ
> Q = I²Rt = 4 · 30 · 300 = 36 000 J = 36 kJ.
?so Điện áp $u=100\cos(100\pi t)$ (V). Lúc t = 1/300 s, điện áp bằng bao nhiêu vôn? | 50 | V
> Pha bằng 100π/300 = π/3; u = 100 · 0,5 = 50 V.
# vd | Vận dụng, nâng cao | Nâng cao | 35
? Đèn sợi đốt dùng điện xoay chiều 50 Hz có độ sáng thực ra biến đổi theo thời gian với tần số
= 100 Hz.
- 50 Hz.
- 25 Hz.
- 0 Hz.
> Công suất tức thời p = i²R đạt cực đại 2 lần trong mỗi chu kì, nên tần số là 100 Hz. Dây tóc nóng và mắt lưu ảnh nên ta không thấy nhấp nháy.
? Máy phát điện ở nhà máy thủy điện dùng nguồn năng lượng ban đầu là
= thế năng của nước ở hồ chứa.
- hóa năng của than đá.
- năng lượng hạt nhân.
- quang năng của Mặt Trời chiếu trực tiếp vào máy.
> Nước chảy xuống làm quay tuabin nối với rôto.
? Đinamô xe đạp có nam châm quay cạnh cuộn dây. Khi xe chạy nhanh hơn thì đèn
= sáng hơn vì suất điện động cảm ứng tăng.
- tối hơn vì từ thông giảm.
- sáng không đổi vì nam châm không đổi.
- tắt vì dòng điện đổi chiều quá nhanh.
> Nam châm quay nhanh hơn thì từ thông biến thiên nhanh hơn.
? Một khung dây quay đều có suất điện động $e=E_0\cos(\omega t)$. Trong một chu kì, khoảng thời gian mà độ lớn suất điện động không nhỏ hơn $\dfrac{E_0}{2}$ là
= $\dfrac{2T}{3}$.
- $\dfrac{T}{3}$.
- $\dfrac{T}{2}$.
- $\dfrac{T}{6}$.
> |cos| từ 0,5 trở lên khi pha nằm trong ±π/3 quanh 0 và quanh π: tổng 4π/3 trên 2π, tức 2T/3.
?ds Một máy phát điện gió nhỏ có khung dây 300 vòng, diện tích 0,02 m², từ trường đều 0,25 T. Khi gió ổn định, khung quay 120 vòng/phút.
+ Tần số suất điện động là 2 Hz. > 120 : 60. ## 120/60==2
+ Suất điện động cực đại khoảng 18,8 V. > 300 · 0,25 · 0,02 · 4π. ## abs(300*.25*.02*4*pi-18.85)<.1
- Suất điện động hiệu dụng khoảng 18,8 V. > Khoảng 13,3 V. ## abs(300*.25*.02*4*pi/sqrt(2)-18.8)<.1
+ Để suất điện động cực đại tăng gấp đôi, có thể cho khung quay nhanh gấp đôi. > E₀ tỉ lệ với ω.
?ds Điện trở R = 40 Ω mắc vào điện áp $u=160\cos(100\pi t)$ (V).
+ Biểu thức dòng điện là i = 4cos(100πt) (A). > i = u/R. ## 160/40==4
+ Công suất tỏa nhiệt trung bình là 320 W. > P = I²R = 8 · 40. ## 16/2*40==320
- Công suất tức thời lớn nhất là 320 W. > p lớn nhất là I₀²R = 640 W. ## 16*40==320
- Ampe kế xoay chiều mắc nối tiếp chỉ 4 A. > Ampe kế chỉ 4/√2, khoảng 2,83 A.
?so Khung dây 50 vòng, diện tích 400 cm², từ trường đều 0,1 T. Cần suất điện động cực đại 62,8 V. Khung phải quay bao nhiêu vòng mỗi giây (lấy π = 3,14)? | round(62.8/(50*.1*.04)/6.28,6) | vòng/s
> ω = 62,8 : (50 · 0,1 · 0,04) = 314 rad/s; f = 314 : 6,28 = 50 vòng/s.
?so Bàn là 220 V – 880 W dùng đúng điện áp. Cường độ dòng điện cực đại qua bàn là bằng bao nhiêu ampe (làm tròn đến hàng phần trăm)? | round(880/220*2**.5,2) | A
> I = 880 : 220 = 4 A; I₀ = 4√2 ≈ 5,66 A.
?so Dòng điện $i=5\cos(100\pi t)$ (A). Kể từ t = 0, dòng điện có độ lớn bằng 0 lần đầu tiên sau bao nhiêu mili giây? | 5 | ms
> Từ cực đại về 0 mất T/4 = 20 : 4 = 5 ms.
?so Ấm điện có điện trở 48,4 Ω, mắc vào điện áp hiệu dụng 220 V trong 6 phút. Nhiệt lượng ấm tỏa ra bằng bao nhiêu kJ? | round(220**2/48.4*360/1000,6) | kJ
> P = 220² : 48,4 = 1000 W; Q = 1000 · 360 = 360 000 J = 360 kJ.
?tl Khung dây 80 vòng, kích thước 10 cm × 15 cm, quay đều 3000 vòng/phút trong từ trường đều 0,05 T, trục quay vuông góc với đường sức từ. Lúc t = 0, pháp tuyến cùng hướng với $\vec B$. Viết biểu thức từ thông và suất điện động, tính suất điện động hiệu dụng.
> f = 3000 : 60 = 50 Hz, ω = 100π rad/s. S = 0,015 m². NBS = 80 · 0,05 · 0,015 = 0,06 Wb. Φ = 0,06cos(100πt) (Wb). E₀ = 0,06 · 100π = 6π ≈ 18,85 V. e = 6π cos(100πt − π/2) (V). E = 18,85 : √2 ≈ 13,3 V.
?tl Vì sao trong các máy phát điện công suất lớn, người ta thường để phần ứng đứng yên, phần cảm quay?
> Nếu phần ứng quay thì dòng điện rất lớn phải lấy ra ngoài qua vành khuyên và chổi quét, gây tia lửa điện, mòn chổi, hao phí và nguy hiểm vì điện áp cao. Khi phần ứng đứng yên, dòng điện được lấy ra trực tiếp bằng dây nối cố định. Phần cảm quay chỉ cần dòng điện kích từ nhỏ qua vành khuyên nên an toàn và bền hơn.
""")
