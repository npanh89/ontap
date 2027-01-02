from li12 import bai
B = bai(20, "Bài tập về từ trường", "🧮", """
🖐️ | Dạng 1. Lực từ | Thanh dẫn cân bằng, khung dây trong từ trường
📐 | Dạng 2. Từ thông, suất điện động | Tính Φ, e, dòng điện cảm ứng
〰️ | Dạng 3. Dòng điện xoay chiều | Khung quay, đồ thị, giá trị hiệu dụng
🔁 | Dạng 4. Máy biến áp, sóng điện từ | Tỉ số vòng dây, bước sóng
""", r"""
@@ I. Ôn lại công thức
@ Hoạt động 1. Ghép đại lượng với công thức
% B·I·L·sin θ | N·B·S·cos α | −N·ΔΦ/Δt | N·B·S·ω | I₀/√2 | c/f
* Lực từ lên đoạn dây :: B·I·L·sin θ
* Từ thông qua khung N vòng :: N·B·S·cos α
* Suất điện động cảm ứng :: −N·ΔΦ/Δt
* Suất điện động cực đại của khung quay :: N·B·S·ω
* Cường độ hiệu dụng :: I₀/√2
* Bước sóng trong chân không :: c/f
@ Hoạt động 2. Chọn quy tắc đúng
: a) Tìm chiều đường sức từ của dòng điện thẳng: dùng [[quy tắc nắm tay phải|quy tắc bàn tay trái|định luật Lenz]].
: b) Tìm chiều lực từ tác dụng lên dòng điện: dùng [[quy tắc bàn tay trái|quy tắc nắm tay phải|định luật Lenz]].
: c) Tìm chiều dòng điện cảm ứng trong mạch kín: dùng [[định luật Lenz|quy tắc bàn tay trái|định luật Ohm]], sau đó dùng [[quy tắc nắm tay phải|quy tắc hình bình hành]].
@ Hoạt động 3. Ví dụ: thanh dẫn treo trong từ trường
{{luc_tu("vao", "phai", "len")}}
Thanh dài 40 cm, khối lượng 16 g treo nằm ngang, B = 0,2 T hướng vào trong giấy, dòng điện 1 A chạy sang phải, g = 10 m/s².
: a) Lực từ hướng [[lên trên|xuống dưới]], độ lớn F = [[0,08 N|0,8 N|0,2 N]]. ## abs(.2*1*.4-.08)<1e-9
: b) Trọng lượng của thanh P = [[0,16 N|1,6 N|0,016 N]]. ## abs(.016*10-.16)<1e-9
: c) Tổng lực căng của hai dây treo T = [[0,08 N|0,24 N|0,16 N]], mỗi dây chịu [[0,04 N|0,12 N|0,08 N]].
: d) Muốn lực căng bằng 0 thì dòng điện phải là [[2 A|1,5 A|4 A]]. ## abs(.16/(.2*.4)-2)<1e-9
@ Hoạt động 4. Ví dụ: thanh trượt trên hai ray
{{thanh_ray("phai", "vao")}}
Thanh MN dài 50 cm, tốc độ 2 m/s, B = 0,4 T, R = 0,8 Ω, bỏ qua các điện trở khác.
: a) Suất điện động cảm ứng |e| = BLv = [[0,4 V|0,2 V|4 V]]. ## abs(.4*.5*2-.4)<1e-9
: b) Dòng điện cảm ứng I = [[0,5 A|0,32 A|2 A]], qua thanh theo chiều [[từ N đến M|từ M đến N]]. ## abs(.4/.8-.5)<1e-9
: c) Lực từ tác dụng lên thanh có độ lớn [[0,1 N|0,2 N|0,4 N]], [[ngược chiều|cùng chiều]] chuyển động. ## abs(.4*.5*.5-.1)<1e-9
: d) Để thanh chuyển động đều cần lực kéo [[0,1 N|0|0,2 N]], công suất của lực kéo là [[0,2 W|0,1 W|0,05 W]], đúng bằng công suất tỏa nhiệt I²R. ## abs(.1*2-.5**2*.8)<1e-9
@@ II. Tự giải
@w Hoạt động 5. Khung dây quay
Khung dây 100 vòng, diện tích 0,02 m² quay đều 1500 vòng/phút trong từ trường đều 0,1 T, trục quay vuông góc với đường sức. Tính tần số, suất điện động cực đại và hiệu dụng.
> f = 1500 : 60 = 25 Hz; ω = 50π rad/s. E₀ = NBSω = 100 · 0,1 · 0,02 · 50π = 10π ≈ 31,4 V. E = 31,4 : √2 ≈ 22,2 V.
@w Hoạt động 6. Tự rút kinh nghiệm
Ghi lại ba lỗi em hay mắc khi làm bài tập chương Từ trường và cách tránh.
> Ví dụ: (1) nhầm góc α (giữa vectơ cảm ứng từ và pháp tuyến) với góc giữa vectơ cảm ứng từ và mặt khung; (2) quên đổi cm² ra m² (1 cm² = 10⁻⁴ m²); (3) nhầm bàn tay trái với tay phải; (4) lấy giá trị cực đại thay cho giá trị hiệu dụng khi tính công suất.
""", r"""
# cb | Dạng cơ bản | Cơ bản | 35
? Đoạn dây dài 80 cm có dòng điện 2 A vuông góc với từ trường đều chịu lực từ 0,4 N. Cảm ứng từ là
= 0,25 T. ## .4/(2*.8)
- 0,64 T.
- 2,5 T.
- 0,0025 T.
> B = 0,4 : (2 · 0,8) = 0,25 T.
? Quy tắc xác định chiều lực từ tác dụng lên dòng điện trong từ trường là
= quy tắc bàn tay trái.
- quy tắc nắm tay phải.
- định luật Lenz.
- định luật Faraday.
> Đường sức hướng vào lòng bàn tay trái.
? Từ thông qua khung dây 10 vòng, diện tích 30 cm² đặt vuông góc với từ trường đều 0,4 T là
= 0,012 Wb. ## 10*30e-4*.4
- 0,0012 Wb.
- 120 Wb.
- 0,12 Wb.
> Φ = NBS = 10 · 0,4 · 30·10⁻⁴ = 0,012 Wb.
? Từ thông qua khung giảm từ 0,05 Wb về 0,01 Wb trong 0,08 s. Độ lớn suất điện động cảm ứng là
= 0,5 V. ## .04/.08
- 0,75 V.
- 0,125 V.
- 2 V.
> |e| = 0,04 : 0,08 = 0,5 V.
? Dòng điện $i=6\cos(100\pi t)$ (A) có cường độ hiệu dụng là
= 3√2 A.
- 6 A.
- 6√2 A.
- 3 A.
> I = 6/√2 = 3√2 A (khoảng 4,24 A).
? Máy biến áp lí tưởng có tỉ số N₁/N₂ = 10. Nối cuộn sơ cấp với điện áp 220 V thì điện áp thứ cấp là
= 22 V. ## 220/10
- 2200 V.
- 11 V.
- 44 V.
> U₂ = 220 : 10 = 22 V.
? Sóng điện từ có tần số 60 MHz có bước sóng trong chân không là
= 5 m. ## 3e8/6e7
- 18 m.
- 0,2 m.
- 50 m.
> λ = 3·10⁸ : 6·10⁷ = 5 m.
? Hướng của từ trường tại một điểm trùng với
= hướng Nam – Bắc của kim nam châm nhỏ nằm cân bằng tại đó.
- hướng của lực từ tác dụng lên dòng điện tại đó.
- hướng của dòng điện sinh ra từ trường.
- hướng từ cực Bắc đến cực Nam của kim nam châm tại đó.
> Theo quy ước về hướng của từ trường.
? Trong hình, lực từ tác dụng lên đoạn dây có dòng điện hướng{{luc_tu("vao", "trai")}}
= xuống dưới.
- lên trên.
- ra ngoài mặt giấy.
- sang phải.
> Dòng điện sang phải thì lực hướng lên, nên dòng điện sang trái thì lực hướng xuống.
? Khi khung dây quay đều trong từ trường đều, suất điện động trong khung đạt cực đại khi
= mặt phẳng khung song song với đường sức từ.
- mặt phẳng khung vuông góc với đường sức từ.
- từ thông qua khung cực đại.
- khung vừa đổi chiều quay.
> Lúc đó từ thông bằng 0 và biến thiên nhanh nhất.
? Một vòng dây kín nằm trong từ trường đều hướng ra ngoài mặt giấy, vòng dây nằm trong mặt giấy. Khi cảm ứng từ giảm, dòng điện cảm ứng có chiều
= ngược chiều kim đồng hồ.
- cùng chiều kim đồng hồ.
- lúc đầu cùng chiều, sau ngược chiều kim đồng hồ.
- không có dòng điện.
> Từ thông hướng ra giảm nên từ trường cảm ứng cũng hướng ra, theo quy tắc nắm tay phải dòng điện ngược chiều kim đồng hồ.
? Biện pháp nào làm tăng suất điện động cực đại của máy phát điện (khung dây quay)?
= Tăng số vòng dây của khung.
- Giảm tốc độ quay.
- Giảm diện tích khung.
- Giảm cảm ứng từ.
> E₀ = NBSω.
?ds Một đoạn dây dài 30 cm, dòng điện 4 A trong từ trường đều 0,5 T.
+ Khi dây vuông góc với đường sức, lực từ là 0,6 N. > 0,5 · 4 · 0,3. ## abs(.5*4*.3-.6)<1e-9
+ Khi dây hợp với đường sức góc 30°, lực từ là 0,3 N. > 0,6 · 0,5. ## abs(.6*.5-.3)<1e-9
- Khi dây song song với đường sức, lực từ là 0,6 N. > Lực từ bằng 0.
- Lực từ có thể cùng phương với dây. > Lực từ luôn vuông góc với dây.
?ds Khung dây tròn 20 vòng, diện tích 50 cm², điện trở 0,5 Ω, nối kín, đặt vuông góc với từ trường. Cảm ứng từ tăng đều từ 0,1 T đến 0,6 T trong 0,2 s.
+ Độ lớn suất điện động cảm ứng là 0,25 V. > 20 · 50·10⁻⁴ · 0,5 : 0,2. ## abs(20*50e-4*.5/.2-.25)<1e-9
+ Dòng điện cảm ứng là 0,5 A. > 0,25 : 0,5. ## .25/.5==.5
- Nhiệt lượng tỏa ra trong 0,2 s là 0,25 J. > Q = I²Rt = 0,25 · 0,5 · 0,2 = 0,025 J. ## abs(.25*.5*.2-.25)<1e-9
+ Từ trường cảm ứng ngược chiều với từ trường ngoài. > Từ thông đang tăng.
?ds Điện áp hai đầu điện trở 100 Ω là $u=200\cos(100\pi t)$ (V).
+ Điện áp hiệu dụng là 100√2 V. > 200/√2.
+ Cường độ hiệu dụng khoảng 1,41 A. > √2 A. ## abs(200/sqrt(2)/100-1.41)<.01
- Công suất tỏa nhiệt là 400 W. > P = I²R = 2 · 100 = 200 W. ## abs(2*100-400)<1
- Dòng điện đổi chiều 50 lần mỗi giây. > 100 lần mỗi giây.
?tl Đoạn dây MN dài 20 cm, khối lượng 10 g treo nằm ngang bằng hai sợi chỉ trong từ trường đều nằm ngang vuông góc với MN, B = 0,25 T. Lấy g = 10 m/s². Tìm cường độ dòng điện để lực căng mỗi sợi chỉ là 0,03 N, biết lực từ hướng lên.
> Cân bằng: 2T + F = P nên F = 0,1 − 0,06 = 0,04 N. $I=\dfrac{F}{BL}=\dfrac{0,04}{0,25\cdot0,2}=0,8$ A.
# lt | Dạng tổng hợp | Trung bình | 45
? Cho đồ thị từ thông qua một khung dây kín (1 vòng). Độ lớn suất điện động cảm ứng trong khoảng từ 0,2 s đến 0,3 s là{{do_thi2([(XA, "", [(0, 0), (0.1, 6), (0.2, 6), (0.3, 0)])], "t (s)", "Φ (mWb)", (0, 0.4, 0.1), (0, 8, 2))}}
= 0,06 V. ## .006/.1
- 0,6 V.
- 0.
- 0,02 V.
> |e| = 6·10⁻³ : 0,1 = 0,06 V.
? Một khung dây kín được kéo đều ra khỏi vùng từ trường đều. Lực từ tác dụng lên khung trong lúc đi ra
= ngược chiều chuyển động.
- cùng chiều chuyển động.
- bằng 0.
- vuông góc với mặt khung.
> Theo định luật Lenz, lực từ cản trở sự biến thiên từ thông nên cản trở chuyển động.
? Khi tốc độ thanh MN trượt trên hai ray (nối với điện trở R) tăng gấp đôi thì công suất tỏa nhiệt trên R
= tăng 4 lần.
- tăng 2 lần.
- không đổi.
- tăng 8 lần.
> e và I tỉ lệ với v, mà P = I²R nên tăng 4 lần.
? Một khung dây 150 vòng, diện tích 0,01 m² quay đều 20 vòng/s trong từ trường 0,2 T. Suất điện động cực đại khoảng
= 37,7 V. ## 150*.2*.01*2*pi*20
- 6 V.
- 26,7 V.
- 75,4 V.
> ω = 40π rad/s; E₀ = 150 · 0,2 · 0,01 · 40π = 12π ≈ 37,7 V.
? Đồ thị hai điện áp u₁, u₂ như hình. Kết luận nào đúng?{{do_thi2([(XA, "u₁", lambda x: 4*math.cos(2*math.pi*x/20)), (DO, "u₂", lambda x: 2*math.cos(2*math.pi*x/20), "6 4")], "t (ms)", "u (V)", (0, 30, 5), (-5, 5, 2.5))}}
= Hai điện áp cùng tần số, giá trị hiệu dụng của u₁ gấp đôi u₂.
- Hai điện áp có tần số khác nhau.
- Hai điện áp có giá trị hiệu dụng bằng nhau.
- Hai điện áp ngược pha nhau.
> Cùng chu kì 20 ms, cùng đạt cực đại một lúc, biên độ 4 V và 2 V.
? Nối cuộn thứ cấp của máy biến áp lí tưởng (N₁ = 2000, N₂ = 100) với điện trở 5 Ω. Cuộn sơ cấp nối với điện áp 200 V. Công suất tiêu thụ trên điện trở là
= 20 W. ## (200*100/2000)**2/5
- 2 W.
- 40 W.
- 8 kW.
> U₂ = 10 V; P = 10² : 5 = 20 W.
? Thanh dẫn treo bằng hai dây nhẹ trong từ trường đều thẳng đứng bị lệch góc 30° khi có dòng điện. Biết trọng lượng thanh là 0,3 N. Lực từ tác dụng lên thanh khoảng
= 0,173 N. ## .3*sin(30)/cos(30)
- 0,15 N.
- 0,26 N.
- 0,52 N.
> F = P tan 30° ≈ 0,173 N.
? Một nam châm rơi xuyên qua một vòng dây kín nằm ngang. Trong quá trình đó, dòng điện cảm ứng trong vòng dây
= đổi chiều một lần khi nam châm đi qua vòng dây.
- có chiều không đổi.
- bằng 0 trong suốt quá trình.
- chỉ xuất hiện khi nam châm lại gần.
> Khi lại gần từ thông tăng, khi ra xa từ thông giảm nên dòng điện cảm ứng đổi chiều.
? Một sóng vô tuyến trong chân không có bước sóng 250 m. Tần số của nó là
= 1,2 MHz. ## 3e8/250/1e6
- 12 MHz.
- 750 kHz.
- 120 kHz.
> f = 3·10⁸ : 250 = 1,2·10⁶ Hz.
?ds Thanh MN dài 1 m, điện trở 0,5 Ω, trượt đều trên hai ray nối với R = 1,5 Ω, từ trường đều 0,5 T vuông góc mặt phẳng ray, tốc độ 4 m/s.
+ Suất điện động cảm ứng là 2 V. > 0,5 · 1 · 4. ## .5*4==2
+ Cường độ dòng điện là 1 A. > 2 : (1,5 + 0,5). ## 2/2==1
- Hiệu điện thế giữa hai đầu R là 2 V. > U = IR = 1,5 V. ## 1*1.5==2
+ Lực kéo thanh (bỏ qua ma sát) là 0,5 N. > F = BIL = 0,5 · 1 · 1. ## .5*1*1==.5
?ds Máy phát điện có khung dây tạo ra suất điện động như đồ thị.{{do_thi2([(DO, "e", lambda x: 30*math.sin(2*math.pi*x/40))], "t (ms)", "e (V)", (0, 60, 10), (-40, 40, 20))}}
+ Suất điện động cực đại là 30 V. > Đỉnh đồ thị ở giữa 20 V và 40 V.
+ Tần số là 25 Hz. > T = 40 ms. ## 1/.04==25
- Từ thông qua khung lúc t = 0 bằng 0. > Lúc e = 0 thì từ thông có độ lớn cực đại.
- Nếu khung quay nhanh gấp đôi thì suất điện động cực đại vẫn là 30 V. > E₀ tăng thành 60 V.
?ds Một bộ sạc dùng máy biến áp lí tưởng hạ điện áp từ 220 V xuống 11 V, cung cấp dòng điện 2 A cho tải điện trở.
+ Tỉ số N₁/N₂ = 20. > 220 : 11. ## 220/11==20
+ Dòng điện sơ cấp là 0,1 A. > 22 : 220. ## 22/220==.1
- Công suất nguồn cung cấp là 440 W. > 220 · 0,1 = 22 W. ## 220*.1==440
- Có thể cắm bộ sạc này vào acquy 220 V để dùng như bình thường. > Máy biến áp không hoạt động với điện áp không đổi, còn có thể cháy cuộn sơ cấp.
?so Khung dây 400 vòng, diện tích 25 cm² đặt vuông góc với từ trường đều 0,3 T. Cắt từ trường về 0 đều đặn trong 0,05 s. Độ lớn suất điện động cảm ứng bằng bao nhiêu vôn? | round(400*25e-4*.3/.05,6) | V
> |e| = 400 · 25·10⁻⁴ · 0,3 : 0,05 = 6 V.
?so Một thanh dẫn dài 60 cm, dòng điện 5 A, hợp với đường sức từ góc 30°, B = 0,4 T. Lực từ bằng bao nhiêu niutơn? | round(.4*5*.6*.5,6) | N
> F = 0,4 · 5 · 0,6 · 0,5 = 0,6 N.
?so Dòng điện $i=I_0\cos(100\pi t)$ chạy qua điện trở 20 Ω tỏa nhiệt lượng 9 600 J trong 2 phút. Cường độ dòng điện hiệu dụng bằng bao nhiêu ampe? | (9600/20/120)**.5 | A
> I² = Q/(Rt) = 9600 : (20 · 120) = 4 nên I = 2 A.
?so Truyền công suất 1 200 kW dưới điện áp 60 kV, điện trở đường dây 50 Ω, hệ số công suất bằng 1. Hao phí chiếm bao nhiêu phần trăm công suất truyền đi (làm tròn đến hàng phần mười)? | round(20**2*50/1.2e6*100,1) | %
> I = 1200 : 60 = 20 A; ΔP = 20² · 50 = 20 kW; 20 : 1200 ≈ 1,67% ≈ 1,7%.
?tl Khung dây hình chữ nhật 10 cm × 20 cm, 60 vòng, điện trở 3 Ω nối kín, đặt trong từ trường đều, pháp tuyến hợp với $\vec B$ góc 60°. Cảm ứng từ tăng đều từ 0 đến 0,5 T trong 0,1 s. Tính suất điện động và dòng điện cảm ứng.
> S = 0,02 m². ΔΦ (1 vòng) = 0,5 · 0,02 · cos 60° = 0,005 Wb. |e| = 60 · 0,005 : 0,1 = 3 V. I = 3 : 3 = 1 A.
# vd | Dạng nâng cao | Nâng cao | 40
? Thanh MN khối lượng m, chiều dài L, điện trở R trượt không ma sát xuống theo hai ray thẳng đứng nối nhau ở đầu trên bằng dây không điện trở, trong từ trường đều B vuông góc mặt phẳng ray. Tốc độ lớn nhất của thanh là
= $v=\dfrac{mgR}{B^2L^2}$.
- $v=\dfrac{mg}{B^2L^2R}$.
- $v=\dfrac{B^2L^2}{mgR}$.
- $v=\dfrac{mgR}{BL}$.
> Khi tốc độ không đổi: mg = BIL với I = BLv/R nên $v=\dfrac{mgR}{B^2L^2}$.
? Khung dây vuông cạnh a đi đều với tốc độ v vào vùng từ trường đều rộng hơn a. Đồ thị dòng điện cảm ứng theo thời gian, từ lúc bắt đầu vào đến khi ra hẳn, gồm
= hai xung dòng điện có độ lớn bằng nhau, ngược chiều nhau.
- hai xung dòng điện cùng chiều.
- một xung dòng điện duy nhất.
- dòng điện không đổi trong suốt quá trình.
> Khi đi vào và đi ra |e| = Bav, hai chiều ngược nhau. Khi nằm trọn trong vùng thì dòng điện bằng 0.
? Dòng điện xoay chiều 50 Hz, lúc t = 0 có giá trị cực đại. Thời điểm đầu tiên dòng điện có giá trị bằng giá trị hiệu dụng là
= 2,5 ms. ## 20/8
- 5 ms.
- 1,25 ms.
- 3,3 ms.
> i = I₀/√2 khi pha bằng π/4, ứng với T/8 = 20 : 8 = 2,5 ms.
? Hai đoạn dây dẫn cùng chiều dài, cùng dòng điện, đặt trong cùng từ trường đều: dây 1 vuông góc với $\vec B$, dây 2 hợp với $\vec B$ góc 30°. Tỉ số lực từ F₁/F₂ là
= 2.
- 0,5.
- √3.
- 2/√3.
> F₁/F₂ = sin 90° : sin 30° = 2.
?ds Nhà máy điện công suất 10 MW truyền điện qua đường dây 20 Ω ở điện áp 100 kV, hệ số công suất bằng 1.
+ Cường độ dòng điện trên dây là 100 A. > 10⁷ : 10⁵. ## 1e7/1e5==100
+ Hao phí là 200 kW, chiếm 2%. > 100² · 20. ## 100**2*20==2e5
- Nếu điện áp giảm còn 50 kV thì hao phí là 400 kW. > Hao phí tăng 4 lần thành 800 kW. ## 200**2*20==4e5
+ Độ giảm điện áp trên đường dây là 2 kV. > 100 · 20. ## 100*20==2000
?ds Một khung dây kín rơi trong mặt phẳng thẳng đứng, đi vào vùng từ trường đều nằm ngang vuông góc với mặt khung.
+ Khi cạnh dưới vừa vào vùng từ trường, trong khung có dòng điện cảm ứng. > Từ thông bắt đầu tăng.
+ Lực từ tác dụng lên khung lúc đó hướng lên trên. > Lực từ cản trở chuyển động vào.
- Khi khung nằm hoàn toàn trong từ trường, khung rơi với gia tốc nhỏ hơn g do lực từ. > Từ thông không đổi, không có dòng điện cảm ứng nên gia tốc bằng g (bỏ qua lực cản không khí).
- Nếu khung bị cắt hở, khi vào từ trường nó vẫn bị lực từ cản lại như cũ. > Khung hở không có dòng điện nên không có lực từ.
?so Thanh MN dài 50 cm, khối lượng 20 g, điện trở 0,5 Ω trượt thẳng đứng không ma sát trên hai ray (nối nhau ở đầu trên bằng dây không điện trở), từ trường đều 0,4 T vuông góc mặt phẳng ray. Lấy g = 10 m/s². Tốc độ lớn nhất bằng bao nhiêu m/s? | round(.02*10*.5/(.4**2*.5**2),6) | m/s
> $v=\dfrac{mgR}{B^2L^2}=\dfrac{0,2\cdot0,5}{0,16\cdot0,25}=2,5$ m/s.
?so Khung dây 200 vòng, diện tích 50 cm² quay đều trong từ trường đều 0,3 T, suất điện động hiệu dụng đo được là 66,6 V. Tốc độ quay bằng bao nhiêu vòng/giây (làm tròn đến hàng đơn vị)? | round(66.6*2**.5/(200*.3*50e-4)/6.2832) | vòng/s
> E₀ = 66,6√2 ≈ 94,2 V; ω = 94,2 : (200 · 0,3 · 0,005) ≈ 314 rad/s; f ≈ 50 vòng/s.
?so Cuộn dây 50 vòng, diện tích 20 cm², điện trở 2 Ω, nối kín, đặt vuông góc với từ trường 0,8 T. Rút nhanh cuộn dây ra khỏi từ trường. Điện lượng chạy qua cuộn dây bằng bao nhiêu mC? | round(50*.8*20e-4/2*1000,6) | mC
> q = NBS/R = 50 · 0,8 · 20·10⁻⁴ : 2 = 0,04 C = 40 mC.
?so Trên mặt phẳng ngang, thanh kim loại dài 20 cm, khối lượng 50 g đặt trên hai ray, hệ số ma sát trượt 0,2, từ trường đều thẳng đứng 0,5 T. Lấy g = 10 m/s². Để thanh trượt đều, cường độ dòng điện bằng bao nhiêu ampe? | round(.2*.05*10/(.5*.2),6) | A
> BIL = μmg nên I = 0,2 · 0,05 · 10 : (0,5 · 0,2) = 1 A.
?tl Thanh MN dài 40 cm, điện trở 0,2 Ω trượt đều với tốc độ 5 m/s trên hai ray nằm ngang nối với điện trở R = 0,8 Ω, từ trường đều thẳng đứng 0,5 T. Tính suất điện động, dòng điện, lực kéo thanh (bỏ qua ma sát), và kiểm tra lại định luật bảo toàn năng lượng.
> |e| = 0,5 · 0,4 · 5 = 1 V. I = 1 : (0,8 + 0,2) = 1 A. Lực kéo F = BIL = 0,5 · 1 · 0,4 = 0,2 N. Công suất lực kéo: Fv = 0,2 · 5 = 1 W. Công suất tỏa nhiệt toàn mạch: I²(R + r) = 1 W. Hai công suất bằng nhau, đúng với định luật bảo toàn năng lượng.
?tl Một học sinh đo lực từ bằng cân điện tử, thu được bảng số liệu với đoạn dây dài 6 cm vuông góc với từ trường.{{bang("I (A) | 0,5 | 1,0 | 1,5 | 2,0;;F (mN) | 1,5 | 3,1 | 4,4 | 6,0")}}Tính cảm ứng từ ở mỗi lần đo và giá trị trung bình.
> B = F/(IL). Lần 1: 1,5·10⁻³ : (0,5 · 0,06) = 0,050 T. Lần 2: 3,1·10⁻³ : 0,06 ≈ 0,052 T. Lần 3: 4,4·10⁻³ : 0,09 ≈ 0,049 T. Lần 4: 6,0·10⁻³ : 0,12 = 0,050 T. Trung bình: B ≈ 0,050 T.
""")
