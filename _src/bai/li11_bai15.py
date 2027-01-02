from ly11 import bai
B = bai(15, "Thực hành: Đo tốc độ truyền âm", "📢", """
🎼 | Nguyên tắc | Sóng dừng trong cột khí
📏 | Phép đo | Hai vị trí âm to nhất liên tiếp
🧮 | Công thức | v = λf = 2(l₂ − l₁)f
📊 | Sai số | Cộng sai số tỉ đối
""", r"""
@@ I. Cơ sở lí thuyết
@ Hoạt động 1. Nguyên tắc đo
Ống trụ trong suốt, một đầu có pít-tông di chuyển được; đầu hở đặt gần loa phát âm có tần số f.
{{ong(2)}}
: a) Khi kéo pít-tông, độ to của âm [[lúc to lúc nhỏ|không đổi|tăng mãi]].
: b) Âm to nhất khi trong cột khí có [[sóng dừng với bụng ở miệng ống|nút ở miệng ống|không có sóng]], pít-tông là vị trí của [[nút|bụng]].
: c) Hai vị trí liên tiếp của pít-tông cho âm to nhất cách nhau [[λ/2|λ|λ/4]].
: d) Gọi l₁, l₂ là hai chiều dài cột khí đó: λ = [[2(l₂ − l₁)|l₂ − l₁|4(l₂ − l₁)]] và v = [[2(l₂ − l₁)f|(l₂ − l₁)f|2(l₂ − l₁)/f]].
@ Hoạt động 2. Dụng cụ
% Loa nối máy phát tần số (hoặc âm thoa và búa cao su) | Ống trụ có pít-tông | Thước
* Tạo âm có tần số đã biết :: Loa nối máy phát tần số (hoặc âm thoa và búa cao su)
* Thay đổi chiều dài cột không khí :: Ống trụ có pít-tông
* Đo chiều dài cột khí :: Thước
@ Hoạt động 3. Tiến hành
Chọn thứ tự đúng của mỗi việc.
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Đặt loa gần miệng ống, chỉnh máy phát tới tần số đã chọn và độ to vừa nghe :: Bước 1
* Kéo pít-tông từ sát miệng ống ra xa đến khi âm to nhất lần đầu, ghi l₁ :: Bước 2
* Tiếp tục kéo đến khi âm to nhất lần hai, ghi l₂ :: Bước 3
* Lặp lại các phép đo, tính giá trị trung bình và sai số :: Bước 4
@@ II. Xử lí số liệu
@ Hoạt động 4. Từ bảng số liệu đến kết quả
Số liệu giả định, f = 500 Hz.
{{bang("Lần đo|1|2|3;;l₁ (mm)|165|168|168;;l₂ (mm)|507|511|509")}}
~ gan((165+168+168)/3, 167, 1e-6) and gan((507+511+509)/3, 509, 1e-6) and gan(2*.342*500, 342, 1e-6)
: a) Giá trị trung bình: l₁ = [[167 mm|168 mm|165 mm]], l₂ = [[509 mm|511 mm|507 mm]].
: b) l₂ − l₁ = [[342 mm|676 mm|171 mm]], bước sóng λ = [[684 mm|342 mm|171 mm]].
: c) Tốc độ truyền âm v = [[342 m/s|171 m/s|684 m/s]].
@ Hoạt động 5. Sai số
: a) Sai số tỉ đối của v bằng [[tổng|hiệu|tích]] các sai số tỉ đối của (l₂ − l₁) và f.
: b) Nếu l₂ − l₁ = 342 ± 3 mm và f = 500 ± 5 Hz thì sai số tỉ đối của v khoảng [[1,9%|0,1%|8%]], Δv ≈ [[6 m/s|0,6 m/s|60 m/s]].
~ gan(3/342+5/500, .0188) and gan(342*.01877, 6.4)
@w Bài 1. Viết kết quả
Viết kết quả phép đo v ở trên dưới dạng v ± Δv và nhận xét, biết ở 20 °C tốc độ âm trong không khí khoảng 343 m/s.
> v = 342 ± 6 m/s. Giá trị 343 m/s nằm trong khoảng kết quả đo (336 đến 348 m/s) nên kết quả phù hợp.
@@ III. Vận dụng
@w Bài 2. Vì sao dùng hiệu l₂ − l₁?
Vì sao không tính tốc độ âm trực tiếp từ riêng l₁ (coi l₁ = λ/4)?
> Bụng sóng không nằm đúng tại miệng ống mà hơi nhô ra ngoài một đoạn nhỏ chưa biết, nên l₁ khác λ/4 một chút. Khi lấy hiệu l₂ − l₁, đoạn này bị triệt tiêu và hiệu đúng bằng λ/2, kết quả chính xác hơn.
@w Bài 3. Cách đo khác
Đề xuất một cách khác đo tốc độ âm trong không khí bằng dụng cụ dễ tìm.
> Ví dụ: đứng cách một bức tường lớn khoảng 100 m, vỗ tay theo nhịp sao cho tiếng vỗ trùng tiếng vọng của lần trước; đo thời gian của nhiều lần vỗ để tìm thời gian âm đi và về t, tính v = 2d/t.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Thí nghiệm đo tốc độ truyền âm trong cột khí dựa vào hiện tượng
= sóng dừng
- giao thoa ánh sáng
- phản xạ ánh sáng
- dao động tắt dần
> Âm to nhất khi có sóng dừng thích hợp trong ống.
? Hai vị trí liên tiếp của pít-tông cho âm to nhất cách nhau
= λ/2
- λ
- λ/4
- 2λ
> Bằng khoảng cách hai nút liên tiếp.
? Công thức tính tốc độ truyền âm từ l₁, l₂ và f là
= $v = 2(l_2-l_1)f$
- $v = (l_2-l_1)f$
- $v = 4(l_2-l_1)f$
- $v = \dfrac{2(l_2-l_1)}{f}$
> λ = 2(l₂ − l₁), v = λf.
? Mặt pít-tông là vị trí của
= nút sóng
- bụng sóng
- nguồn âm
- điểm dao động mạnh nhất
> Không khí sát vật cản cứng không dao động.
? Dụng cụ dùng để tạo âm có tần số đã biết là
= loa nối với máy phát tần số
- thước mét
- nhiệt kế
- cân điện tử
> Hoặc dùng âm thoa.
? Trong thí nghiệm, đại lượng đo trực tiếp bằng thước là
= chiều dài cột khí
- bước sóng ánh sáng
- tần số âm
- tốc độ âm
> λ và v tính gián tiếp.
? l₁ = 10 cm, l₂ = 30 cm thì bước sóng là
= 40 cm
- 20 cm
- 80 cm
- 10 cm
> 2·20.
? Cột khí một đầu kín ngắn nhất cho âm to nhất dài khoảng
= λ/4
- λ/2
- λ
- 3λ/4
> Từ bụng ở miệng ống đến nút ở pít-tông.
? Nên lặp lại phép đo nhiều lần để
= giảm sai số ngẫu nhiên
- loại bỏ hoàn toàn sai số
- làm âm to hơn
- thay đổi tần số
> Lấy trung bình của nhiều lần đo.
? Nếu tăng tần số loa, khoảng cách giữa hai vị trí âm to nhất liên tiếp
= giảm
- tăng
- không đổi
- tăng rồi giảm
> λ = v/f giảm.
? Tốc độ truyền âm trong không khí ở nhiệt độ phòng khoảng
= 340 m/s
- 34 m/s
- 3 400 m/s
- 3·10⁸ m/s
> Khoảng 343 m/s ở 20 °C.
? Với f = 440 Hz và λ = 78 cm, tốc độ truyền âm đo được khoảng
= 343 m/s
- 564 m/s
- 172 m/s
- 34 m/s
~ gan(440*.78, 343.2)
> v = λf.
? Không nên đặt thí nghiệm ở nơi ồn ào vì
= khó xác định vị trí âm to nhất
- tốc độ âm thay đổi nhiều
- ống bị biến dạng
- tần số loa thay đổi
> Người nghe khó phân biệt độ to.
? Sai số tỉ đối của v = 2df (với d = l₂ − l₁) là
= $\delta v = \delta d + \delta f$
- $\delta v = \delta d - \delta f$
- $\delta v = 2\delta d\cdot\delta f$
- $\delta v = \dfrac{\delta d}{\delta f}$
> Đại lượng là tích thì cộng sai số tỉ đối.
? Hình vẽ mô tả sóng dừng trong ống kín một đầu khi âm to nhất lần thứ{{ong(2)}}
= hai
- một
- ba
- bốn
> L = 3λ/4.
?ds Về thí nghiệm đo tốc độ truyền âm bằng ống có pít-tông.
+ Cần biết tần số của âm. > v = λf.
+ Khi kéo pít-tông, độ to của âm thay đổi. > Do sóng dừng xuất hiện ở các chiều dài thích hợp.
- Tốc độ âm đo được phụ thuộc độ to của loa. > Chỉ phụ thuộc môi trường.
- Chỉ cần đo một lần là đủ chính xác. > Cần đo nhiều lần.
?ds Với f = 850 Hz, một nhóm tìm được l₁ = 9,5 cm và l₂ = 29,7 cm.
+ Bước sóng là 40,4 cm. > 2·20,2.
+ Tốc độ âm khoảng 343 m/s. > 0,404·850.
- Vị trí âm to nhất tiếp theo khoảng 39,8 cm. > 29,7 + 20,2 = 49,9 cm.
+ Nếu ống chỉ dài 25 cm thì nhóm không đo được l₂. > l₂ lớn hơn 25 cm.
~ gan(.404*850, 343.4)
?ds Kết quả v = 345 ± 7 m/s.
+ Sai số tỉ đối khoảng 2%. > 7 : 345.
+ Giá trị 340 m/s phù hợp với kết quả. > Trong khoảng 338 đến 352.
- Giá trị 330 m/s phù hợp với kết quả. > Ngoài khoảng.
+ 345 m/s là giá trị trung bình. > Theo cách viết.
?so l₁ = 12 cm, l₂ = 37 cm. Bước sóng là bao nhiêu? | 50 | cm
> λ = 2·(37 − 12) = 50 cm.
?so f = 680 Hz, khoảng cách hai vị trí âm to nhất liên tiếp là 25 cm. Tốc độ âm là bao nhiêu? | 340 | m/s
> v = 2·0,25·680 = 340 m/s.
?so Ba lần đo l₂: 571 mm; 573 mm; 569 mm. Giá trị trung bình là bao nhiêu? | 571 | mm
> (571 + 573 + 569) : 3 = 571 mm.
# vd | Bài tập vận dụng | Trung bình | 40
? f = 512 Hz, l₁ = 15,6 cm, l₂ = 49,0 cm. Tốc độ âm khoảng
= 342 m/s
- 171 m/s
- 502 m/s
- 320 m/s
~ gan(2*.334*512, 342)
> 2·0,334·512.
? Ống dài tối đa 60 cm, v = 340 m/s, dùng âm 500 Hz. Số vị trí pít-tông cho âm to nhất (bỏ qua sai lệch ở miệng ống) là
= 2
- 1
- 3
- 4
> l = 17 cm, 51 cm, tiếp theo 85 cm.
? Muốn đo được ít nhất hai vị trí âm to nhất với ống dài 40 cm (v = 340 m/s), tần số phải lớn hơn khoảng
= 638 Hz
- 212 Hz
- 425 Hz
- 850 Hz
~ gan(3*340/(4*.4), 637.5)
> 3λ/4 < 0,4 m.
? Nếu thay không khí trong ống bằng khí heli (tốc độ âm lớn hơn) và giữ tần số thì khoảng cách l₂ − l₁
= tăng
- giảm
- không đổi
- bằng 0
> λ = v/f tăng.
? Biết l₁ = 16,6 cm và l₂ = 51,0 cm. Đoạn bụng sóng nhô ra ngoài miệng ống là
= 0,6 cm
- 1,2 cm
- 0 cm
- 17,2 cm
> λ/2 = 34,4; λ/4 = 17,2; 17,2 − 16,6.
? δd = 1%, δf = 2% thì sai số tỉ đối của v là
= 3%
- 1%
- 2%
- 0,02%
> Cộng lại.
? Để giảm sai số tỉ đối của khoảng cách đo được, có thể
= đo khoảng cách từ vị trí âm to nhất thứ nhất đến vị trí thứ ba rồi chia 2
- chỉ đo một vị trí
- dùng tần số thật cao để λ nhỏ
- dùng thước chia đến centimét
> Khoảng đo dài hơn, sai số chia nhỏ.
? Dùng âm thoa 440 Hz và ống nhúng nước, âm to nhất lần đầu khi cột khí dài 18,8 cm, lần hai 57,7 cm. Bước sóng là
= 77,8 cm
- 38,9 cm
- 75,2 cm
- 76,5 cm
> 2·38,9.
? Kết quả đo v ở phòng lạnh 10 °C nhỏ hơn ở phòng 30 °C. Nguyên nhân là
= tốc độ âm trong không khí tăng theo nhiệt độ
- tần số loa giảm khi lạnh
- thước co lại rất nhiều khi lạnh
- âm truyền bằng nước trong không khí
> Khoảng 337 m/s ở 10 °C và 349 m/s ở 30 °C.
? Một nhóm đo nhầm l₂ là vị trí âm to nhất thứ ba (bỏ sót vị trí thứ hai) thì tốc độ âm tính được
= gấp đôi giá trị thật
- bằng nửa giá trị thật
- đúng giá trị thật
- gấp 1,5 lần giá trị thật
> Khoảng cách đo được là λ thay vì λ/2.
?ds Số liệu giả định với f = 440 ± 4 Hz: l₁ = 188 ± 1 mm, l₂ = 575 ± 2 mm.
+ d = l₂ − l₁ = 387 mm. > 575 − 188.
+ Δd = 3 mm. > Cộng sai số tuyệt đối.
+ v ≈ 341 m/s. > 2·0,387·440.
- Δv ≈ 3 m/s. > δv = 0,78% + 0,91% ≈ 1,7%, Δv ≈ 6 m/s.
~ gan(2*.387*440, 340.6) and gan((3/387+4/440)*340.6, 5.74)
?ds Cho âm tần số 1000 Hz, tốc độ âm 340 m/s, ống dài 50 cm có pít-tông (bỏ qua sai lệch ở miệng ống).
+ Bước sóng là 34 cm. > 340 : 1000.
+ Các chiều dài cho âm to nhất là 8,5 cm; 25,5 cm; 42,5 cm. > (2n + 1)·8,5.
- Ống này có 4 vị trí cho âm to nhất. > Vị trí tiếp theo 59,5 cm > 50 cm.
+ Giảm tần số còn 500 Hz thì trong ống chỉ còn 1 vị trí cho âm to nhất. > 17 cm; vị trí tiếp theo 51 cm dài hơn ống.
?so f = 600 Hz, v = 342 m/s. Hai vị trí âm to nhất liên tiếp cách nhau bao nhiêu xentimét? | 28.5 | cm
> λ = 342 : 600 = 0,57 m; λ/2 = 28,5 cm.
?so Từ vị trí âm to nhất thứ nhất đến thứ ba cách nhau 68 cm, f = 500 Hz. Tốc độ âm là bao nhiêu? | 340 | m/s
> Khoảng cách đó bằng λ = 0,68 m; v = 340 m/s.
?so d = 400 mm với sai số 4 mm, f coi như chính xác. v = 344 m/s. Sai số tuyệt đối của v là bao nhiêu? | 3.44 | m/s
> δv = 1%; Δv = 3,44 m/s.
?tl Một nhóm có bảng số liệu (giả định), f = 480 Hz: l₁ = 172; 174; 173 mm; l₂ = 530; 533; 530 mm. Tính giá trị trung bình, bước sóng và tốc độ truyền âm.
~ gan((530+533+530)/3, 531, 1e-6) and gan(2*.358*480, 343.7)
> l₁ = 173 mm; l₂ = 531 mm; d = 358 mm; λ = 716 mm = 0,716 m.<br>v = 0,716·480 ≈ 344 m/s.
?tl Nêu ba nguyên nhân gây sai số trong thí nghiệm và cách khắc phục từng nguyên nhân.
> 1) Khó nghe chính xác lúc âm to nhất: dùng micro và dao động kí hoặc phần mềm đo độ to, đưa pít-tông qua lại nhiều lần.<br>2) Đọc thước sai: đặt mắt vuông góc, dùng thước chia milimét, đo nhiều lần.<br>3) Tần số loa không đúng giá trị ghi: kiểm tra bằng dao động kí hoặc ứng dụng đo tần số.
# nc | Bài tập nâng cao | Nâng cao | 35
? Gọi e là đoạn bụng sóng nhô ra ngoài miệng ống. Công thức đúng là
= $l_1 + e = \dfrac{\lambda}{4};\ l_2 + e = \dfrac{3\lambda}{4}$
- $l_1 - e = \dfrac{\lambda}{4};\ l_2 - e = \dfrac{3\lambda}{4}$
- $l_1 = \dfrac{\lambda}{4} + e;\ l_2 = \dfrac{\lambda}{2} + e$
- $l_1 + e = \dfrac{\lambda}{2};\ l_2 + e = \lambda$
> Cột khí dao động dài hơn cột khí đo được một đoạn e.
? Từ l₁ và l₂, đoạn e ở câu trên bằng
= $\dfrac{l_2 - 3l_1}{2}$
- $\dfrac{l_2 - l_1}{2}$
- $\dfrac{3l_1 - l_2}{2}$
- $l_2 - 3l_1$
> λ/4 = (l₂ − l₁)/2; e = λ/4 − l₁.
? Người ta vẽ đồ thị d = l₂ − l₁ theo 1/f với nhiều tần số khác nhau. Đồ thị là đường thẳng qua gốc có hệ số góc bằng
= v/2
- v
- 2v
- 2/v
> d = v/(2f).
? Tần số máy phát thật nhỏ hơn giá trị ghi 2% mà người đo không biết. Tốc độ âm tính được
= lớn hơn giá trị thật khoảng 2%
- nhỏ hơn giá trị thật khoảng 2%
- đúng giá trị thật
- lớn hơn khoảng 4%
> Dùng f ghi (lớn hơn) nhân với λ đo đúng.
?ds Một nhóm đo d với các tần số: 400 Hz → 429 mm; 500 Hz → 343 mm; 600 Hz → 286 mm (giả định).
+ Tích d·f gần như không đổi. > 171,6; 171,5; 171,6 (m·Hz).
+ Tốc độ âm khoảng 343 m/s. > 2·171,6.
- Tốc độ âm tăng khi tần số tăng. > Không đổi.
+ Với f = 800 Hz dự đoán d khoảng 214 mm. > 171,6 : 800.
~ gan(171.6/800, .2145) and gan(.429*400, 171.6) and gan(.286*600, 171.6)
?so l₁ = 16,0 cm; l₂ = 50,0 cm. Đoạn e là bao nhiêu? | 1 | cm
> λ/4 = (50 − 16) : 2 = 17 cm; e = 17 − 16 = 1 cm.
?so Vỗ tay cách bức tường 85 m, nhịp vỗ sao cho tiếng vỗ trùng tiếng vọng của lần trước. 20 khoảng vỗ hết 10 s. Tốc độ âm là bao nhiêu? | 340 | m/s
> Mỗi khoảng 0,5 s âm đi 170 m; v = 340 m/s.
?tl Thiết kế phương án dùng hai micro và một dao động kí (hoặc phần mềm ghi âm hai kênh) để đo tốc độ truyền âm. Nêu công thức và nguyên nhân sai số chính.
> Đặt hai micro thẳng hàng với nguồn âm, cách nhau khoảng s (ví dụ 1 m đến 2 m). Tạo tiếng gõ ngắn. Hai tín hiệu xuất hiện lệch nhau khoảng thời gian Δt trên màn hình, v = s/Δt.<br>Sai số chính: đọc thời điểm bắt đầu của tín hiệu, đo s, nguồn không thẳng hàng với hai micro. Khắc phục: tăng s, đo nhiều lần, lấy trung bình.
?tl Một học sinh dùng l₁ = λ/4 với l₁ = 16,4 cm, f = 500 Hz, được v = 328 m/s và kết luận dụng cụ hỏng. Hãy giải thích và tính lại, biết l₂ = 50,7 cm.
~ gan(4*.164*500, 328) and gan(2*.343*500, 343)
> Bụng sóng nằm ngoài miệng ống một đoạn nên l₁ nhỏ hơn λ/4, làm v tính được nhỏ hơn thật. Dụng cụ không hỏng.<br>Dùng hiệu: λ = 2·(50,7 − 16,4) = 68,6 cm; v = 0,686·500 = 343 m/s.
""")
