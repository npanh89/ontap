from ly11 import bai
B = bai(11, "Sóng điện từ", "📡", """
📡 | Sóng điện từ | Sóng ngang, truyền được trong chân không
💨 | Tốc độ trong chân không | c = 3·10⁸ m/s
🌈 | Thang sóng điện từ | Từ sóng vô tuyến đến tia gamma
🏥 | Ứng dụng | Liên lạc, sưởi ấm, chụp X quang…
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sóng điện từ
: a) Sóng điện từ là [[điện từ trường lan truyền trong không gian|dao động của các phân tử không khí|dòng electron chuyển động]].
: b) Sóng điện từ là sóng [[ngang|dọc]], [[truyền được|không truyền được]] trong chân không.
: c) Trong chân không, mọi sóng điện từ truyền với tốc độ [[3·10⁸ m/s|340 m/s|3·10⁵ m/s]], bằng tốc độ ánh sáng.
: d) Ánh sáng [[là|không phải là]] sóng điện từ.
! trong chân không $\lambda = \dfrac cf$.
@ Hoạt động 2. Thang sóng điện từ
{{thang()}}
: a) Đi từ trái sang phải, bước sóng [[giảm|tăng]], tần số [[tăng|giảm]].
: b) Giữa các vùng [[không có ranh giới rõ rệt|có ranh giới tuyệt đối]].
: c) Các sóng khác nhau trên thang đều có cùng [[bản chất|tần số|bước sóng]].
@ Hoạt động 3. Ánh sáng nhìn thấy
Bước sóng trong chân không từ khoảng 0,38 μm đến 0,76 μm.
: a) Ánh sáng tím có bước sóng khoảng [[0,38 μm|0,76 μm]]; ánh sáng đỏ khoảng [[0,76 μm|0,38 μm]].
: b) Tần số của ánh sáng đỏ [[nhỏ hơn|lớn hơn|bằng]] tần số của ánh sáng tím.
@ Hoạt động 4. Nhận ra các loại sóng
% Sóng vô tuyến | Tia hồng ngoại | Tia tử ngoại | Tia X | Tia gamma
* Phát thanh, truyền hình, điện thoại di động, Wi-Fi :: Sóng vô tuyến
* Điều khiển tivi từ xa, sưởi ấm, camera nhiệt :: Tia hồng ngoại
* Diệt khuẩn, tìm vết nứt trên mặt kim loại, làm da rám nắng :: Tia tử ngoại
* Chụp chẩn đoán xương, soi hành lí ở sân bay :: Tia X
* Phát ra từ chất phóng xạ, dùng phẫu thuật, diệt tế bào ung thư :: Tia gamma
@@ II. Luyện tập
@ Bài 1. Dựa vào bước sóng hay tần số
Cho các vùng: vô tuyến (1 mm – 100 km), hồng ngoại (0,76 μm – 1 mm), nhìn thấy (0,38 – 0,76 μm), tử ngoại (10 nm – 0,4 μm), tia X (30 pm – 3 nm).
~ gan(3e8/91e6, 3.297) and gan(3e8/6e14, 5e-7)
% Sóng vô tuyến | Tia hồng ngoại | Ánh sáng nhìn thấy | Tia tử ngoại | Tia X
* λ = 2 km :: Sóng vô tuyến
* λ = 10 μm :: Tia hồng ngoại
* λ = 100 nm :: Tia tử ngoại
* λ = 0,1 nm :: Tia X
* f = 91 MHz :: Sóng vô tuyến
* f = 6·10¹⁴ Hz :: Ánh sáng nhìn thấy
@w Bài 2. Trình bày lời giải
Ánh sáng có bước sóng trong chân không 600 nm. Tính tần số. Ánh sáng này thuộc vùng nào?
> f = c/λ = 3·10⁸ : (6·10⁻⁷) = 5·10¹⁴ Hz. Bước sóng 0,6 μm thuộc vùng ánh sáng nhìn thấy (màu cam).
@@ III. Vận dụng
@w Bài 3. Thợ hàn và tia tử ngoại
Vì sao thợ hàn hồ quang phải dùng mặt nạ? Vì sao ở mặt đất ta vẫn sống được dưới ánh nắng dù Mặt Trời phát nhiều tia tử ngoại?
> Hồ quang phát ra nhiều tia tử ngoại và ánh sáng rất mạnh, gây hại mắt và da nên cần mặt nạ có kính lọc.<br>Tầng ozon và khí quyển hấp thụ phần lớn tia tử ngoại của Mặt Trời, chỉ một phần nhỏ tới mặt đất. Tuy vậy vẫn nên che chắn khi nắng gắt.
@w Bài 4. Liên lạc với tàu vũ trụ
Mặt Trăng cách Trái Đất khoảng 384 000 km. Người ở Trái Đất hỏi, phi hành gia trên Mặt Trăng trả lời ngay. Sau ít nhất bao lâu người hỏi nghe được câu trả lời?
~ gan(2*3.84e8/3e8, 2.56)
> Sóng vô tuyến đi và về: t = 2·3,84·10⁸ : (3·10⁸) = 2,56 s.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong chân không, mọi sóng điện từ đều có cùng
= tốc độ
- tần số
- bước sóng
- chu kì
> c = 3·10⁸ m/s.
? Sóng điện từ là sóng
= ngang, truyền được trong chân không
- dọc, truyền được trong chân không
- ngang, không truyền được trong chân không
- dọc, chỉ truyền được trong chất rắn
> Khác sóng cơ, không cần môi trường vật chất.
? Sóng nào sau đây **không** phải là sóng điện từ?
= Sóng âm
- Sóng vô tuyến
- Ánh sáng đỏ
- Tia X
> Sóng âm là sóng cơ.
? Ánh sáng nhìn thấy có bước sóng trong chân không khoảng
= 0,38 μm đến 0,76 μm
- 0,38 mm đến 0,76 mm
- 38 nm đến 76 nm
- 3,8 μm đến 7,6 μm
> Từ tím đến đỏ.
? Sóng điện từ dùng trong điều khiển tivi từ xa là
= tia hồng ngoại
- tia tử ngoại
- tia X
- tia gamma
> Điều khiển thông dụng dùng đèn LED hồng ngoại.
? Chụp chẩn đoán gãy xương dùng
= tia X
- tia hồng ngoại
- sóng vô tuyến
- ánh sáng nhìn thấy
> Tia X xuyên qua mô mềm, bị xương cản nhiều.
? Loại sóng có bước sóng ngắn nhất là
= tia gamma
- tia tử ngoại
- ánh sáng tím
- sóng vô tuyến
> Theo thang sóng điện từ.
? Loại sóng dùng để diệt khuẩn, tiệt trùng dụng cụ là
= tia tử ngoại
- sóng vô tuyến
- ánh sáng đỏ
- tia hồng ngoại
> Tia tử ngoại hủy diệt tế bào vi khuẩn.
? Sóng có bước sóng 500 nm là
= ánh sáng nhìn thấy
- tia hồng ngoại
- tia X
- sóng vô tuyến
> 0,5 μm nằm trong vùng 0,38–0,76 μm.
? Một đài phát sóng có tần số 100 MHz. Bước sóng trong chân không là
= 3 m
- 30 m
- 0,3 m
- 300 m
> 3·10⁸ : 10⁸.
? So với ánh sáng tím, ánh sáng đỏ trong chân không có
= bước sóng dài hơn, tần số nhỏ hơn
- bước sóng ngắn hơn, tần số lớn hơn
- tốc độ lớn hơn
- cùng bước sóng
> f = c/λ.
? Vật ở nhiệt độ thường như cơ thể người phát ra chủ yếu
= tia hồng ngoại
- tia X
- tia gamma
- ánh sáng tím
> Camera nhiệt ghi tia hồng ngoại này.
? Thứ tự bước sóng giảm dần đúng là
= vô tuyến, hồng ngoại, nhìn thấy, tử ngoại, tia X, gamma
- gamma, tia X, tử ngoại, nhìn thấy, hồng ngoại, vô tuyến
- vô tuyến, nhìn thấy, hồng ngoại, tử ngoại, tia X, gamma
- hồng ngoại, vô tuyến, nhìn thấy, tia X, tử ngoại, gamma
> Theo thang sóng.
? Vệ tinh truyền tín hiệu về Trái Đất bằng
= sóng vô tuyến
- sóng âm
- sóng siêu âm
- sóng nước
> Sóng âm không truyền qua chân không.
? Tầng ozon bảo vệ sinh vật nhờ hấp thụ phần lớn
= tia tử ngoại
- ánh sáng nhìn thấy
- sóng vô tuyến
- sóng âm
> Tia tử ngoại mạnh gây hại tế bào.
?ds So sánh sóng cơ và sóng điện từ.
+ Cả hai đều truyền năng lượng. > Tính chất chung của sóng.
- Cả hai đều truyền được trong chân không. > Sóng cơ thì không.
+ Sóng âm trong không khí là sóng dọc, sóng điện từ là sóng ngang. > Đúng.
+ Trong không khí sóng điện từ truyền nhanh hơn sóng âm rất nhiều. > 3·10⁸ m/s so với khoảng 340 m/s.
?ds Về tia hồng ngoại và tia tử ngoại.
+ Cả hai đều không nhìn thấy được. > Nằm ngoài vùng nhìn thấy.
+ Tia hồng ngoại có tác dụng nhiệt rõ rệt. > Dùng để sưởi, sấy.
- Tia tử ngoại có bước sóng lớn hơn tia hồng ngoại. > Nhỏ hơn.
- Hai tia này truyền trong chân không với tốc độ khác nhau. > Cùng là c.
?ds Sóng có tần số 2 GHz dùng cho điện thoại di động.
+ Bước sóng trong chân không là 15 cm. > 3·10⁸ : (2·10⁹).
+ Sóng này thuộc vùng sóng vô tuyến. > Bước sóng trên 1 mm.
- Sóng này không truyền được trong không khí. > Truyền được.
+ Chu kì sóng là 0,5 ns. > 1 : (2·10⁹).
?so Ánh sáng có tần số 6·10¹⁴ Hz. Bước sóng trong chân không là bao nhiêu nanômét? | 500 | nm
> λ = 3·10⁸ : (6·10¹⁴) = 5·10⁻⁷ m = 500 nm.
?so Ánh sáng từ Mặt Trời tới Trái Đất mất khoảng 500 s. Khoảng cách là bao nhiêu triệu kilômét? | 150 | triệu km
> d = 3·10⁸·500 = 1,5·10¹¹ m = 150 triệu km.
?so Sóng vô tuyến có bước sóng 25 m. Tần số là bao nhiêu megahéc? | 12 | MHz
> f = 3·10⁸ : 25 = 12·10⁶ Hz = 12 MHz.
# vd | Bài tập vận dụng | Trung bình | 40
? Tia X có bước sóng 0,1 nm có tần số
= 3·10¹⁸ Hz
- 3·10¹⁶ Hz
- 3·10⁹ Hz
- 3·10¹⁵ Hz
> 3·10⁸ : 10⁻¹⁰.
? Ra-đa phát sóng và nhận sóng phản xạ từ máy bay sau 0,2 ms. Máy bay cách ra-đa
= 30 km
- 60 km
- 15 km
- 300 km
> d = 3·10⁸·2·10⁻⁴ : 2.
? Sóng có tần số 5·10¹⁵ Hz thuộc vùng
= tia tử ngoại
- ánh sáng nhìn thấy
- tia hồng ngoại
- sóng vô tuyến
> λ = 60 nm.
? Thời gian ngắn nhất để tín hiệu từ trạm mặt đất lên vệ tinh ở độ cao 36 000 km rồi về trạm là
= 0,24 s
- 0,12 s
- 2,4 s
- 0,012 s
> 2·3,6·10⁷ : (3·10⁸).
? Sóng có bước sóng 3 cm trong chân không có tần số
= 10 GHz
- 1 GHz
- 100 MHz
- 9 MHz
> 3·10⁸ : 0,03.
? Lò vi sóng dùng sóng có tần số 2,45 GHz. Bước sóng khoảng
= 12,2 cm
- 1,22 cm
- 8,2 cm
- 1,22 m
~ gan(3e8/2.45e9, .1224)
> 3·10⁸ : (2,45·10⁹).
? Trong cuộc thi chạy, người xem ở cách nơi phát lệnh 340 m thấy khói súng trước rồi 1 s sau mới nghe tiếng. Nguyên nhân là
= ánh sáng truyền nhanh hơn âm rất nhiều
- âm phát ra sau ánh sáng 1 s
- âm là sóng ngang
- tai phản ứng chậm hơn mắt 1 s
> Âm đi 340 m mất 1 s.
? Khi truyền từ chân không vào nước, tốc độ ánh sáng giảm còn 2,25·10⁸ m/s, tần số không đổi. Ánh sáng có bước sóng 600 nm trong chân không có bước sóng trong nước là
= 450 nm
- 600 nm
- 800 nm
- 225 nm
> λ tỉ lệ với v.
? Để tìm vết nứt nhỏ trên bề mặt kim loại, người ta phủ chất phát quang rồi chiếu
= tia tử ngoại
- tia hồng ngoại
- sóng vô tuyến
- ánh sáng đỏ
> Tia tử ngoại làm chất trong vết nứt phát quang.
? Một bức xạ có bước sóng 2 μm. Nhận xét đúng là
= là tia hồng ngoại, mắt không nhìn thấy
- là tia tử ngoại, diệt khuẩn mạnh
- là ánh sáng đỏ
- là tia X
> 0,76 μm đến 1 mm là hồng ngoại.
?ds Bốn sóng điện từ trong chân không: (1) λ = 300 m; (2) λ = 0,9 μm; (3) λ = 0,55 μm; (4) λ = 0,2 nm.
+ Sóng (1) là sóng vô tuyến có tần số 1 MHz. > 3·10⁸ : 300.
+ Sóng (2) là tia hồng ngoại. > Lớn hơn 0,76 μm.
- Sóng (4) truyền nhanh hơn sóng (1). > Cùng tốc độ c.
+ Sóng (3) nhìn thấy được. > Nằm trong 0,38–0,76 μm.
?ds Một trạm ra-đa phát sóng có tần số 6 GHz.
+ Bước sóng là 5 cm. > 3·10⁸ : (6·10⁹).
+ Sóng phản xạ từ vật cách 45 km trở về sau 0,3 ms. > 2·4,5·10⁴ : (3·10⁸).
- Sóng ra-đa là sóng siêu âm. > Là sóng điện từ.
+ Trong 1 μs sóng đi được 300 m. > 3·10⁸·10⁻⁶.
?so Khoảng cách từ Hỏa tinh tới Trái Đất lúc gần nhất khoảng 5,4·10⁷ km. Tín hiệu vô tuyến đi một chiều mất bao nhiêu giây? | 180 | s
> t = 5,4·10¹⁰ : (3·10⁸) = 180 s.
?so Tần số của ánh sáng có bước sóng 0,4 μm gấp bao nhiêu lần tần số ánh sáng có bước sóng 0,7 μm? | 1.75 | lần
> f tỉ lệ nghịch với λ: 0,7 : 0,4 = 1,75 lần.
?so Ăng-ten dài bằng một phần tư bước sóng của sóng 75 MHz. Chiều dài ăng-ten là bao nhiêu? | 1 | m
> λ = 3·10⁸ : (75·10⁶) = 4 m; λ/4 = 1 m.
?tl Vệ tinh địa tĩnh ở độ cao 35 800 km. Người ở Hà Nội gọi điện qua vệ tinh cho người ở một thành phố khác, coi cả hai gần như ở ngay dưới vệ tinh. a) Tính thời gian tín hiệu đi một chiều từ người gọi đến người nghe. b) Vì sao khi phỏng vấn qua vệ tinh ta thấy người trả lời chậm một chút?
~ gan(2*3.58e7/3e8, .239)
> a) Quãng đường 2·35 800 km = 7,16·10⁷ m; t = 7,16·10⁷ : (3·10⁸) ≈ 0,24 s.<br>b) Câu hỏi đi mất khoảng 0,24 s, câu trả lời về mất thêm 0,24 s, cộng lại khoảng 0,5 s nên thấy chậm.
?tl Lập bảng so sánh tia hồng ngoại, tia tử ngoại và tia X về bước sóng, nguồn phát và hai ứng dụng của mỗi loại.
> Hồng ngoại: 0,76 μm – 1 mm; mọi vật nóng (người, bếp, Mặt Trời); sưởi, sấy, điều khiển từ xa.<br>Tử ngoại: 10 nm – 400 nm; vật rất nóng (Mặt Trời, hồ quang), đèn thủy ngân; diệt khuẩn, tìm vết nứt.<br>Tia X: 30 pm – 3 nm; ống phát tia X (chùm electron nhanh đập vào kim loại); chụp X quang, soi hành lí.
# nc | Bài tập nâng cao | Nâng cao | 35
? Vệ tinh địa tĩnh ở độ cao h, Trái Đất bán kính R. Quãng đường dài nhất theo đường thẳng từ vệ tinh tới một điểm trên mặt đất nhận được tín hiệu là
= $\sqrt{(R+h)^2 - R^2}$
- $\sqrt{(R+h)^2 + R^2}$
- $R + h$
- $h$
> Tia sóng tiếp xúc mặt đất, vuông góc với bán kính.
? Trong phổ ánh sáng nhìn thấy (0,38–0,76 μm), tần số lớn nhất gấp bao nhiêu lần tần số nhỏ nhất?
= 2
- 0,5
- 4
- 1,5
> 0,76 : 0,38.
? Nguồn phát sóng vô tuyến đều mọi hướng. Một đầu thu cách nguồn 10 km nhận cường độ I. Ở cách 30 km cường độ là
= I/9
- I/3
- I/6
- 3I
> Cường độ tỉ lệ nghịch với r².
? Độ phân giải thời gian của ra-đa là 0,1 μs. Nó phân biệt được hai vật cách nhau (dọc theo phương truyền) ít nhất
= 15 m
- 30 m
- 1,5 m
- 150 m
> Δd = cΔt/2.
?ds Một xe tự hành trên Mặt Trăng (cách Trái Đất 3,84·10⁸ m) được điều khiển từ Trái Đất, xe đi với tốc độ 0,2 m/s.
+ Lệnh tới xe sau 1,28 s. > 3,84·10⁸ : (3·10⁸).
+ Trong thời gian từ lúc camera ghi hình chướng ngại đến lúc xe nhận lệnh dừng (phát ngay khi thấy hình), ít nhất 2,56 s. > Hình đi về rồi lệnh đi tới.
+ Trong thời gian đó xe đi được khoảng 0,51 m. > 0,2·2,56.
- Dùng tia X thay sóng vô tuyến thì lệnh tới nhanh hơn. > Cùng tốc độ c.
?so Hai tín hiệu từ một ra-đa phản xạ về từ cùng một máy bay ở hai thời điểm cách nhau 2 s, thời gian đi về lần lượt là 120 μs và 117 μs. Máy bay bay thẳng về phía ra-đa với tốc độ bao nhiêu? | 225 | m/s
> Khoảng cách giảm Δd = 3·10⁸·3·10⁻⁶ : 2 = 450 m; v = 450 : 2 = 225 m/s.
?so Máy GPS cần xác định vị trí chính xác đến 3 m. Thời gian truyền tín hiệu phải đo chính xác đến bao nhiêu nanô giây? | 10 | ns
> t = 3 : (3·10⁸) = 10⁻⁸ s = 10 ns.
?tl Trái Đất có bán kính 6 400 km, vệ tinh địa tĩnh cách mặt đất 35 800 km. Tính thời gian truyền tín hiệu dài nhất từ vệ tinh tới một điểm trên mặt đất nhận được sóng trực tiếp.
~ gan(sqrt(42200**2-6400**2), 41712) and gan(41712/3e5, .139)
> Khoảng cách dài nhất theo tiếp tuyến: L = √[(R + h)² − R²] = √(42 200² − 6 400²) ≈ 41 700 km.<br>t = 4,17·10⁷ : (3·10⁸) ≈ 0,139 s.
?tl Bạn An nói: "Tia X nguy hiểm nên phải cấm dùng trong bệnh viện." Hãy nêu ý kiến của em, có dẫn chứng về lợi ích, nguy cơ và cách phòng tránh.
> Tia X có lợi: chẩn đoán gãy xương, bệnh phổi, kiểm tra vật đúc, an ninh sân bay. Nguy cơ: liều lớn hoặc chiếu nhiều lần có thể hủy hoại tế bào.<br>Cách phòng tránh: chỉ chụp khi bác sĩ chỉ định, che chắn bằng chì, nhân viên đứng ở phòng cách li, hạn chế với phụ nữ mang thai. Vì vậy không cần cấm mà phải dùng đúng liều, đúng quy tắc an toàn.
""")
