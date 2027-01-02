from li12 import bai
B = bai(19, "Điện từ trường. Mô hình sóng điện từ", "📡", """
🔁 | Điện từ trường | Từ trường biến thiên và điện trường biến thiên sinh ra nhau
📡 | Sóng điện từ | Điện từ trường lan truyền, là sóng ngang
🧮 | Bước sóng | λ = c/f = c·T
🌈 | Thang sóng điện từ | Từ sóng vô tuyến đến tia gamma
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Từ trường biến thiên và điện trường xoáy
: a) Khi từ trường biến thiên theo thời gian, trong vùng không gian đó xuất hiện [[điện trường xoáy|điện trường tĩnh|trọng trường]].
: b) Đường sức của điện trường xoáy là những đường [[khép kín|đi từ điện tích dương đến điện tích âm|thẳng song song]].
: c) Ngược lại, khi điện trường biến thiên theo thời gian thì xuất hiện [[từ trường|điện tích|nhiệt năng]].
: d) Điện trường biến thiên và từ trường biến thiên liên hệ mật thiết với nhau, là hai thành phần của một trường thống nhất gọi là [[điện từ trường|trường hấp dẫn|từ trường đều]].
@ Hoạt động 2. Mô hình sóng điện từ
{{song_dt()}}
: a) Sóng điện từ là [[điện từ trường lan truyền trong không gian|dòng các electron bay trong không khí|dao động của các phân tử không khí]].
: b) Tại mỗi điểm, vectơ cường độ điện trường và vectơ cảm ứng từ luôn [[vuông góc với nhau|song song với nhau]] và cùng [[vuông góc|song song]] với phương truyền sóng.
: c) Vì vậy sóng điện từ là sóng [[ngang|dọc]].
: d) Tại mỗi điểm, điện trường và từ trường biến thiên [[cùng pha|ngược pha|vuông pha]].
@ Hoạt động 3. Tính chất của sóng điện từ
: a) Sóng điện từ [[truyền được|không truyền được]] trong chân không, với tốc độ c ≈ [[3·10⁸ m/s|3·10⁶ m/s|340 m/s]].
: b) Trong các môi trường vật chất, tốc độ truyền [[nhỏ hơn c|lớn hơn c|bằng 0]].
: c) Khi gặp mặt phân cách hai môi trường, sóng điện từ có thể [[phản xạ và khúc xạ|chỉ dừng lại|biến thành sóng âm]]. Nó cũng có thể giao thoa, nhiễu xạ.
: d) Sóng điện từ mang theo [[năng lượng|điện tích|khối lượng chất khí]].
@ Hoạt động 4. Bước sóng và thang sóng điện từ
: a) Bước sóng trong chân không: λ = [[c/f|c·f|f/c]].
: b) Sóng có tần số 100 MHz có bước sóng [[3 m|30 m|0,3 m]] trong chân không. ## 3e8/1e8==3
: c) Theo thứ tự bước sóng giảm dần: sóng vô tuyến, vi sóng, [[hồng ngoại, nhìn thấy, tử ngoại|tử ngoại, nhìn thấy, hồng ngoại|nhìn thấy, hồng ngoại, tử ngoại]], tia X, tia gamma.
: d) Khi sóng điện từ truyền từ không khí vào nước, [[tần số|bước sóng|tốc độ]] không thay đổi.
! $\lambda=cT=\dfrac{c}{f}$ trong chân không (gần đúng cho không khí).
@@ II. Vận dụng
@w Hoạt động 5. So sánh sóng điện từ và sóng âm
Nêu hai điểm giống nhau và hai điểm khác nhau giữa sóng điện từ và sóng âm truyền trong không khí.
> Giống nhau: đều mang năng lượng; đều có thể phản xạ, khúc xạ, giao thoa, nhiễu xạ. Khác nhau: sóng điện từ truyền được trong chân không, sóng âm cần môi trường vật chất; sóng điện từ là sóng ngang, sóng âm trong không khí là sóng dọc; tốc độ sóng điện từ khoảng 3·10⁸ m/s, lớn hơn rất nhiều so với tốc độ âm (khoảng 340 m/s).
@w Hoạt động 6. Liên lạc với vệ tinh
Một vệ tinh địa tĩnh ở độ cao 36 000 km. Tính thời gian ngắn nhất để tín hiệu đi từ mặt đất lên vệ tinh rồi trở về mặt đất.
> Quãng đường ngắn nhất: 2 · 36 000 = 72 000 km = 7,2·10⁷ m. Thời gian: 7,2·10⁷ : 3·10⁸ = 0,24 s. Vì vậy cuộc gọi qua vệ tinh địa tĩnh có độ trễ dễ nhận thấy.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Khi từ trường tại một nơi biến thiên theo thời gian thì tại nơi đó xuất hiện
= điện trường xoáy.
- điện trường tĩnh.
- từ trường đều.
- dòng điện không đổi.
> Theo Maxwell, từ trường biến thiên sinh ra điện trường xoáy, kể cả khi không có vòng dây dẫn.
? Đường sức của điện trường xoáy có đặc điểm
= là các đường khép kín.
- bắt đầu từ điện tích dương, kết thúc ở điện tích âm.
- là các đường thẳng song song.
- luôn trùng với đường sức từ.
> Khác với điện trường tĩnh, đường sức không khép kín.
? Điện từ trường gồm
= điện trường biến thiên và từ trường biến thiên liên hệ mật thiết với nhau.
- điện trường của các điện tích đứng yên.
- từ trường của nam châm đứng yên.
- điện trường đều và từ trường đều đặt cạnh nhau.
> Hai thành phần này chuyển hóa lẫn nhau trong một trường thống nhất.
? Sóng điện từ là
= điện từ trường lan truyền trong không gian.
- dao động cơ lan truyền trong môi trường vật chất.
- dòng các hạt mang điện chuyển động.
- sự lan truyền của điện trường tĩnh.
> Định nghĩa sóng điện từ.
? Sóng điện từ là sóng ngang vì
= $\vec E$ và $\vec B$ đều vuông góc với phương truyền sóng.
- $\vec E$ vuông góc với $\vec B$.
- sóng truyền theo phương ngang.
- $\vec E$ và $\vec B$ cùng pha.
> Sóng ngang là sóng có phương dao động vuông góc với phương truyền.
? Trong sóng điện từ, tại một điểm, dao động của điện trường và của từ trường luôn
= cùng pha.
- ngược pha.
- lệch pha π/2.
- lệch pha π/4.
> Chúng đạt cực đại cùng lúc và bằng 0 cùng lúc.
? Tốc độ truyền sóng điện từ trong chân không khoảng
= 3·10⁸ m/s.
- 3·10⁶ m/s.
- 340 m/s.
- 3·10¹⁰ m/s.
> Bằng tốc độ ánh sáng trong chân không.
? Phát biểu nào về sóng điện từ là SAI?
= Sóng điện từ không truyền được trong chân không.
- Sóng điện từ mang năng lượng.
- Sóng điện từ có thể phản xạ, khúc xạ.
- Sóng điện từ có thể giao thoa, nhiễu xạ.
> Sóng điện từ truyền được trong chân không, khác với sóng cơ.
? Công thức liên hệ giữa bước sóng λ, tần số f của sóng điện từ trong chân không là
= $\lambda=\dfrac cf$.
- $\lambda=cf$.
- $\lambda=\dfrac fc$.
- $\lambda=\dfrac{c}{f^2}$.
> Bước sóng là quãng đường sóng truyền trong một chu kì: λ = cT.
? Khi sóng điện từ truyền từ môi trường này sang môi trường khác thì đại lượng không thay đổi là
= tần số.
- bước sóng.
- tốc độ truyền.
- bước sóng và tốc độ truyền.
> Tần số do nguồn quyết định.
? Trong các sóng sau, sóng nào có bước sóng dài nhất?
= Sóng vô tuyến.
- Tia hồng ngoại.
- Ánh sáng nhìn thấy.
- Tia X.
> Theo thứ tự bước sóng giảm dần: vô tuyến, vi sóng, hồng ngoại, nhìn thấy, tử ngoại, tia X, tia gamma.
? Trong thang sóng điện từ dưới đây, ô có dấu "?" là{{pho_dt("2")}}
= tia hồng ngoại.
- tia tử ngoại.
- sóng âm.
- tia catôt.
> Vùng nằm giữa vi sóng và ánh sáng nhìn thấy là hồng ngoại.
? Sóng nào sau đây KHÔNG phải sóng điện từ?
= Sóng siêu âm.
- Sóng radio.
- Tia gamma.
- Ánh sáng đỏ.
> Siêu âm là sóng cơ có tần số trên 20 kHz.
? Người đầu tiên xây dựng lí thuyết về điện từ trường là
= Maxwell.
- Newton.
- Ampere.
- Lenz.
> James Clerk Maxwell. Heinrich Hertz là người chứng minh bằng thực nghiệm sự tồn tại của sóng điện từ.
?ds Xét mô hình sóng điện từ truyền trong chân không.
+ Vectơ $\vec E$ và $\vec B$ vuông góc với nhau tại mọi điểm. > Đặc điểm của sóng điện từ.
- Khi cường độ điện trường tại một điểm cực đại thì cảm ứng từ tại đó bằng 0. > Hai đại lượng cùng pha nên cùng đạt cực đại.
+ Sóng mang năng lượng từ nguồn đi xa. > Ví dụ năng lượng Mặt Trời đến Trái Đất.
- Sóng điện từ cần một môi trường đàn hồi để truyền đi. > Sóng điện từ truyền được trong chân không.
?ds Xét mối liên hệ giữa điện trường và từ trường.
+ Từ trường biến thiên sinh ra điện trường xoáy. > Luận điểm của Maxwell.
+ Điện trường biến thiên sinh ra từ trường. > Luận điểm của Maxwell.
- Điện tích đứng yên phát ra sóng điện từ. > Điện tích đứng yên chỉ tạo điện trường tĩnh.
- Nam châm đứng yên phát ra sóng điện từ. > Từ trường không biến thiên nên không tạo ra điện trường xoáy.
?ds Một đài phát thanh phát sóng có tần số 100 MHz. Lấy c = 3·10⁸ m/s.
+ Bước sóng trong không khí khoảng 3 m. > 3·10⁸ : 10⁸. ## 3e8/1e8==3
+ Chu kì của sóng là 10⁻⁸ s. > T = 1/f.
- Khi truyền vào nước, tần số của sóng giảm. > Tần số không đổi, bước sóng và tốc độ giảm.
- Sóng này cần không khí để truyền đi. > Sóng vô tuyến là sóng điện từ, truyền được trong chân không.
?tl Nêu các đặc điểm chính của sóng điện từ.
> (1) Truyền được trong các môi trường và cả trong chân không, tốc độ trong chân không c ≈ 3·10⁸ m/s. (2) Là sóng ngang: $\vec E$ và $\vec B$ vuông góc với nhau và cùng vuông góc với phương truyền. (3) Tại mỗi điểm, điện trường và từ trường dao động cùng pha. (4) Mang năng lượng. (5) Tuân theo các quy luật truyền thẳng, phản xạ, khúc xạ, giao thoa, nhiễu xạ.
?tl Kể tên các vùng của thang sóng điện từ theo thứ tự bước sóng giảm dần và nêu một ứng dụng của mỗi vùng.
> Sóng vô tuyến: phát thanh, truyền hình. Vi sóng: lò vi sóng, rađa, liên lạc vệ tinh. Hồng ngoại: điều khiển từ xa, camera nhiệt. Ánh sáng nhìn thấy: chiếu sáng, chụp ảnh. Tử ngoại: khử khuẩn. Tia X: chụp X-quang. Tia gamma: xạ trị ung thư.
# lt | Luyện tập: bước sóng, tần số, hướng truyền | Trung bình | 35
? Sóng điện từ có tần số 12 MHz. Bước sóng trong chân không là
= 25 m. ## 3e8/12e6
- 2,5 m.
- 36 m.
- 250 m.
> λ = 3·10⁸ : 12·10⁶ = 25 m.
? Một sóng vi ba có bước sóng 12 cm trong không khí. Tần số của sóng khoảng
= 2,5 GHz. ## 3e8/.12/1e9
- 25 GHz.
- 250 MHz.
- 3,6 GHz.
> f = 3·10⁸ : 0,12 = 2,5·10⁹ Hz. Đây gần với tần số của lò vi sóng và wifi.
? Ánh sáng đỏ có bước sóng 0,75 μm trong chân không. Tần số của nó là
= 4·10¹⁴ Hz. ## 3e8/.75e-6
- 4·10¹² Hz.
- 2,25·10¹⁴ Hz.
- 4·10¹⁵ Hz.
> f = 3·10⁸ : 0,75·10⁻⁶ = 4·10¹⁴ Hz.
? Một sóng điện từ truyền theo hướng từ trái sang phải. Tại một điểm, $\vec E$ đang hướng thẳng đứng lên trên. Khi đó $\vec B$ nằm theo phương
= vuông góc với mặt phẳng chứa $\vec E$ và hướng truyền.
- thẳng đứng, hướng xuống.
- ngang, từ trái sang phải.
- ngang, từ phải sang trái.
> $\vec B$ vuông góc đồng thời với $\vec E$ và với phương truyền.
? Tại một điểm có sóng điện từ truyền qua, cường độ điện trường cực đại là E₀, cảm ứng từ cực đại là B₀. Khi cường độ điện trường bằng 0,5E₀ (và đang tăng) thì cảm ứng từ bằng
= 0,5B₀ và đang tăng.
- 0,5B₀ và đang giảm.
- B₀.
- 0.
> Hai đại lượng cùng pha nên $\dfrac{E}{E_0}=\dfrac{B}{B_0}$ tại mọi lúc.
? Một sóng điện từ có bước sóng 6 m trong chân không. Trong một môi trường mà tốc độ truyền sóng là 2·10⁸ m/s, bước sóng của nó là
= 4 m. ## 6*2/3
- 9 m.
- 6 m.
- 3 m.
> Tần số không đổi nên bước sóng tỉ lệ với tốc độ: 6 · 2/3 = 4 m.
? Khoảng cách từ Mặt Trời đến Trái Đất khoảng 1,5·10¹¹ m. Ánh sáng đi từ Mặt Trời đến Trái Đất mất khoảng
= 500 s. ## 1.5e11/3e8
- 50 s.
- 5 000 s.
- 1 năm.
> t = 1,5·10¹¹ : 3·10⁸ = 500 s, hơn 8 phút.
? Đặt một điện thoại đang có cuộc gọi vào hộp kim loại kín thì mất sóng, vì
= sóng điện từ bị kim loại phản xạ và hấp thụ.
- sóng điện từ không truyền được trong không khí trong hộp.
- hộp kim loại làm pin hết điện.
- sóng âm không ra được ngoài.
> Vỏ kim loại kín chắn sóng điện từ.
? Phát biểu nào đúng khi so sánh tia tử ngoại và tia hồng ngoại?
= Tia tử ngoại có tần số lớn hơn tia hồng ngoại.
- Tia tử ngoại có bước sóng dài hơn tia hồng ngoại.
- Hai tia có tốc độ khác nhau trong chân không.
- Chỉ tia hồng ngoại là sóng điện từ.
> Tia tử ngoại có bước sóng ngắn hơn nên tần số lớn hơn.
? Một rađa phát xung, sau 80 μs nhận được xung phản xạ từ máy bay. Khoảng cách từ rađa đến máy bay là
= 12 km. ## 3e8*80e-6/2/1000
- 24 km.
- 6 km.
- 1,2 km.
> d = ct/2 = 3·10⁸ · 80·10⁻⁶ : 2 = 12 000 m.
? Hai điểm trên cùng phương truyền sóng, cách nhau nửa bước sóng. Tại cùng một thời điểm, điện trường tại hai điểm đó
= ngược pha nhau.
- cùng pha nhau.
- vuông pha nhau.
- luôn bằng nhau và khác 0.
> Độ lệch pha là $\dfrac{2\pi d}{\lambda}=\pi$.
? Ở hình mô hình sóng điện từ, tại điểm mà $\vec E$ bằng 0 thì $\vec B${{song_dt()}}
= cũng bằng 0.
- có độ lớn cực đại.
- bằng một nửa cực đại.
- hướng theo phương truyền sóng.
> Hai đường cong cắt trục tại cùng một điểm, vì E và B cùng pha.
?ds Mạng wifi dùng sóng có tần số 2,4 GHz. Lấy c = 3·10⁸ m/s.
+ Bước sóng trong không khí là 12,5 cm. > 3·10⁸ : 2,4·10⁹ = 0,125 m. ## abs(3e8/2.4e9-.125)<1e-9
+ Sóng wifi cùng bản chất với ánh sáng. > Đều là sóng điện từ.
- Sóng wifi truyền trong không khí với tốc độ 340 m/s. > Đó là tốc độ âm, sóng điện từ truyền với tốc độ gần 3·10⁸ m/s.
- So với sóng wifi 5 GHz, sóng 2,4 GHz có bước sóng ngắn hơn. > Tần số nhỏ hơn thì bước sóng dài hơn. ## 3e8/2.4e9<3e8/5e9
?ds Một sóng điện từ có cường độ điện trường tại điểm M biến thiên theo $E=E_0\cos(2\pi\cdot10^7t)$.
+ Tần số của sóng là 10 MHz. > ω = 2π·10⁷ rad/s.
+ Bước sóng trong chân không là 30 m. > 3·10⁸ : 10⁷. ## 3e8/1e7==30
- Cảm ứng từ tại M biến thiên theo $B=B_0\cos(2\pi\cdot10^7t+\pi/2)$. > B cùng pha với E, không lệch pha π/2.
+ Sau khoảng thời gian 0,1 μs, điện trường tại M lặp lại như cũ. > T = 10⁻⁷ s = 0,1 μs. ## abs(1/1e7-1e-7)<1e-12
?ds Xét vùng không gian quanh một nam châm điện.
+ Nếu dòng điện trong nam châm điện là xoay chiều thì quanh nó có điện trường xoáy. > Từ trường biến thiên sinh điện trường xoáy.
- Nếu dòng điện không đổi thì quanh nó có sóng điện từ. > Từ trường không biến thiên.
+ Đặt vòng dây kín vào vùng có điện trường xoáy thì có thể xuất hiện dòng điện cảm ứng. > Điện trường xoáy làm electron trong dây chuyển động có hướng.
- Nếu không đặt vòng dây thì không có điện trường xoáy. > Điện trường xoáy vẫn tồn tại dù có vòng dây hay không.
?so Đài phát thanh phát sóng có bước sóng 3 m. Tần số của sóng bằng bao nhiêu MHz? Lấy c = 3·10⁸ m/s. | 100 | MHz
> f = 3·10⁸ : 3 = 10⁸ Hz = 100 MHz.
?so Khoảng cách Trái Đất – Mặt Trăng là 384 000 km. Một tín hiệu laser gửi lên Mặt Trăng và phản xạ về sau bao nhiêu giây? Lấy c = 3·10⁸ m/s. | round(2*3.84e8/3e8,2) | s
> t = 2 · 3,84·10⁸ : 3·10⁸ = 2,56 s.
?so Một sóng điện từ có tần số 7,5·10¹⁴ Hz. Bước sóng trong chân không bằng bao nhiêu nanômét? Lấy c = 3·10⁸ m/s. | round(3e8/7.5e14*1e9,6) | nm
> λ = 3·10⁸ : 7,5·10¹⁴ = 4·10⁻⁷ m = 400 nm.
?so Sóng điện từ có chu kì 0,02 μs. Bước sóng trong chân không bằng bao nhiêu mét? Lấy c = 3·10⁸ m/s. | round(3e8*2e-8,6) | m
> λ = cT = 3·10⁸ · 2·10⁻⁸ = 6 m.
# vd | Vận dụng thực tế | Nâng cao | 30
? Người ta dùng vi sóng chứ không dùng sóng âm để liên lạc với tàu vũ trụ, lí do chính là
= sóng âm không truyền được trong chân không.
- sóng âm có tần số quá cao.
- vi sóng là sóng dọc.
- vi sóng truyền chậm hơn nên dễ thu.
> Khoảng không vũ trụ gần như là chân không.
? Khi sạc điện thoại và nghe đài AM gần đó, đài bị rè lúc có tia lửa điện ở ổ cắm. Nguyên nhân là
= tia lửa điện phát ra sóng điện từ gây nhiễu.
- tia lửa điện phát ra sóng âm làm rung loa.
- tia lửa điện làm nóng không khí quanh đài.
- tia lửa điện hút hết sóng của đài.
> Dòng điện biến đổi đột ngột trong tia lửa phát ra sóng điện từ với nhiều tần số.
? Tia nào được dùng để diệt khuẩn bề mặt dụng cụ y tế trong tủ khử khuẩn thông thường?
= Tia tử ngoại.
- Tia hồng ngoại.
- Sóng vô tuyến.
- Ánh sáng đỏ.
> Tia tử ngoại có khả năng diệt khuẩn. Phải tránh để tia chiếu vào mắt và da.
? Sóng điện từ truyền thẳng đứng lên trên. Tại điểm M, vào một lúc nào đó $\vec E$ hướng về phía Đông. Khi đó $\vec B$ hướng về phía
= Bắc.
- Nam.
- Tây.
- thẳng đứng xuống dưới.
> Ba vectơ $\vec E,\vec B,\vec v$ theo thứ tự đó tạo thành tam diện thuận: quay từ $\vec E$ (Đông) sang $\vec B$ (Bắc) thì đinh ốc thuận tiến theo $\vec v$ (lên trên).
?ds Lò vi sóng dùng sóng có tần số 2,45 GHz. Lấy c = 3·10⁸ m/s.
+ Bước sóng khoảng 12,2 cm. > 3·10⁸ : 2,45·10⁹. ## abs(3e8/2.45e9-.1224)<.001
+ Sóng làm các phân tử nước trong thức ăn dao động mạnh, thức ăn nóng lên. > Năng lượng sóng chuyển thành nhiệt.
- Nên dùng hộp kim loại kín để đựng thức ăn cho nhanh nóng. > Kim loại phản xạ vi sóng, có thể gây tia lửa điện và làm hỏng lò.
- Sóng này có tần số lớn hơn ánh sáng nhìn thấy. > Ánh sáng nhìn thấy có tần số cỡ 10¹⁴ Hz. ## 2.45e9>4e14
?ds Một trạm phát sóng điện thoại gửi tín hiệu 900 MHz đến điện thoại cách 6 km. Lấy c = 3·10⁸ m/s.
+ Bước sóng của tín hiệu khoảng 33 cm. > 3·10⁸ : 9·10⁸. ## abs(3e8/9e8-.333)<.001
+ Thời gian truyền tín hiệu là 20 μs. > 6000 : 3·10⁸. ## abs(6000/3e8-2e-5)<1e-12
- Tín hiệu là sóng dọc vì truyền thẳng từ trạm đến điện thoại. > Sóng điện từ là sóng ngang.
- Khi đi qua tường nhà, tần số của tín hiệu giảm. > Tần số không đổi, biên độ giảm do bị hấp thụ.
?so Một vệ tinh ở độ cao 600 km ngay phía trên trạm mặt đất. Tín hiệu đi từ trạm đến vệ tinh mất bao nhiêu mili giây? Lấy c = 3·10⁸ m/s. | round(6e5/3e8*1000,6) | ms
> t = 6·10⁵ : 3·10⁸ = 2·10⁻³ s = 2 ms.
?so Tại một điểm, sóng điện từ có cường độ điện trường cực đại 10 V/m, cảm ứng từ cực đại B₀. Khi cường độ điện trường là 4 V/m thì cảm ứng từ bằng bao nhiêu phần trăm của B₀? | 40 | %
> E và B cùng pha: B/B₀ = E/E₀ = 4/10 = 40%.
?so Một rađa trên tàu phát xung về phía đảo và nhận xung phản xạ sau 0,1 ms. Đảo cách tàu bao nhiêu kilômét? Lấy c = 3·10⁸ m/s. | round(3e8*1e-4/2/1000,6) | km
> d = 3·10⁸ · 10⁻⁴ : 2 = 15 000 m = 15 km.
?so Sóng điện từ truyền trong nước với tốc độ 2,25·10⁸ m/s, tần số 5·10¹⁴ Hz. Bước sóng trong nước bằng bao nhiêu nanômét? | round(2.25e8/5e14*1e9,6) | nm
> λ = 2,25·10⁸ : 5·10¹⁴ = 4,5·10⁻⁷ m = 450 nm.
?tl Trong cơn dông, ta thấy tia chớp rồi 4 s sau mới nghe tiếng sấm. Tốc độ âm trong không khí là 340 m/s. Ước lượng khoảng cách từ nơi có sét đến người quan sát và giải thích vì sao có thể bỏ qua thời gian truyền của ánh sáng.
> Khoảng cách s ≈ 340 · 4 = 1360 m. Ánh sáng đi quãng đường này hết 1360 : 3·10⁸ ≈ 4,5·10⁻⁶ s, rất nhỏ so với 4 s nên coi như ta thấy tia chớp ngay khi có sét.
?tl Giải thích vì sao ăng-ten phát có dòng điện xoay chiều tần số cao thì phát ra sóng điện từ, còn dây dẫn có dòng điện không đổi thì không.
> Dòng điện xoay chiều tần số cao tạo ra từ trường biến thiên quanh ăng-ten. Từ trường biến thiên sinh ra điện trường xoáy biến thiên, điện trường này lại sinh ra từ trường biến thiên, cứ thế điện từ trường lan truyền ra xa thành sóng điện từ. Dòng điện không đổi chỉ tạo từ trường không đổi, không sinh ra điện trường xoáy nên không có sóng điện từ.
""")
