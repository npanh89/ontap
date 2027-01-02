from sinh12 import bai
B = bai(25, "Thực hành: Xác định một số đặc trưng của quần thể", "📏", """
🔲 | Ô tiêu chuẩn | Ước tính mật độ sinh vật ít di chuyển
🏷️ | Bắt – đánh dấu – thả lại | Ước tính kích thước quần thể động vật
🧮 | Xử lí số liệu | Tính mật độ, số cá thể, nhận xét kiểu phân bố
📝 | Báo cáo | Trình bày kết quả và sai số
""", r"""
@@ I. Chuẩn bị kiến thức
@ Hoạt động 1. Chọn phương pháp
% Ô tiêu chuẩn | Bắt – đánh dấu – thả lại | Đếm toàn bộ
* Cỏ lồng vực trong ruộng lúa 2 ha :: Ô tiêu chuẩn
* Cá rô trong ao lớn :: Bắt – đánh dấu – thả lại
* Cây bàng trong sân trường :: Đếm toàn bộ
* Ốc bươu vàng bò chậm trên ruộng :: Ô tiêu chuẩn
* Chuột đồng trên cánh đồng :: Bắt – đánh dấu – thả lại
! ô tiêu chuẩn dùng cho thực vật và động vật ít di chuyển; bắt – đánh dấu – thả lại dùng cho động vật di chuyển nhiều.
@ Hoạt động 2. Phương pháp ô tiêu chuẩn
: a) Ô tiêu chuẩn phải được đặt [[ngẫu nhiên|ở nơi có nhiều cây nhất|ở nơi dễ đi nhất]] trong khu vực nghiên cứu để kết quả khách quan.
: b) Số ô càng nhiều thì kết quả ước tính càng [[chính xác|sai lệch]].
: c) Mật độ = [[tổng số cá thể đếm được : tổng diện tích các ô|tổng diện tích các ô : tổng số cá thể|số ô : số cá thể]].
: d) Kích thước quần thể ước tính = mật độ [[nhân với|chia cho]] diện tích khu vực.
@ Hoạt động 3. Phương pháp bắt – đánh dấu – thả lại
Lần 1 bắt M cá thể, đánh dấu rồi thả. Lần 2 bắt C cá thể, trong đó có R cá thể mang dấu. N là kích thước quần thể.
: a) Giả định: tỉ lệ cá thể mang dấu trong mẫu lần 2 [[bằng|lớn hơn|nhỏ hơn]] tỉ lệ cá thể mang dấu trong cả quần thể.
: b) Do đó R/C = [[M/N|N/M|C/M]], suy ra N = [[M · C : R|M · R : C|C · R : M]].
: c) Giữa hai lần bắt cần đủ thời gian để cá thể mang dấu [[trộn đều vào quần thể|chết bớt|sinh sản]].
: d) Dấu không được làm [[ảnh hưởng đến sức sống, khả năng vận động|thay đổi khối lượng thức ăn|ô nhiễm không khí]] của con vật.
! công thức Seber: N = (M + 1)(C + 1) : (R + 1) − 1, cho kết quả tốt hơn khi mẫu nhỏ.
@@ II. Thực hành trên số liệu
@ Bài 1. Mật độ cỏ
Một nhóm đặt 5 ô tiêu chuẩn, mỗi ô 1 m², trong sân cỏ 200 m². Số cây mã đề trong các ô: 6; 9; 4; 7; 4.
: a) Tổng số cây đếm được là [[30|25|35]].
: b) Mật độ trung bình là [[6 cây/m²|5 cây/m²|30 cây/m²]].
: c) Ước tính cả sân có [[1 200 cây|1 000 cây|150 cây]].
@ Bài 2. Số hạt đậu trong hộp
Mô phỏng quần thể bằng hộp hạt đậu: lấy 50 hạt, tô màu rồi trả lại, trộn đều. Lấy lần hai 60 hạt thì có 10 hạt màu.
: a) M = [[50|60|10]], C = [[60|50|10]], R = [[10|50|60]].
: b) Ước tính số hạt trong hộp: [[300|360|500]].
: c) Nếu không trộn đều, kết quả có thể [[sai lệch nhiều|chính xác hơn|không đổi]].
@w Bài 3. Nhận xét kiểu phân bố
Mười ô tiêu chuẩn cho số cây lần lượt: 0; 0; 14; 1; 0; 17; 0; 0; 12; 0. Cây có kiểu phân bố nào? Vì sao?
> Phân bố theo nhóm: phần lớn các ô không có cây, một vài ô tập trung rất nhiều cây. Nguyên nhân có thể do nguồn sống không đều (chỗ ẩm, chỗ khô), hạt rơi gần cây mẹ hoặc cây sinh sản bằng thân rễ.
@@ III. Báo cáo và vận dụng
@w Bài 4. Lập kế hoạch
Em hãy lập kế hoạch ước tính số lượng ốc sên trong vườn trường rộng 400 m².
> Mục tiêu: ước tính mật độ, kích thước quần thể ốc sên.<br>Dụng cụ: khung 1 m × 1 m, thước dây, bảng ghi số liệu, găng tay, máy ảnh.<br>Cách làm: chia vườn thành lưới, bốc thăm chọn 20 ô; đi vào sáng sớm hoặc sau mưa khi ốc hoạt động; đếm số ốc trong mỗi ô, kể cả dưới lá; tính mật độ trung bình rồi nhân với 400.<br>Lưu ý: không giẫm phá cây, rửa tay sau khi làm, lặp lại vào ngày khác để so sánh.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Phương pháp ô tiêu chuẩn phù hợp nhất để ước tính mật độ của
= cây cỏ trên đồng cỏ
- chim trong rừng
- cá trong hồ
- hươu trong khu bảo tồn
> Dùng cho thực vật và động vật ít di chuyển.
? Phương pháp bắt – đánh dấu – thả lại phù hợp nhất để ước tính số lượng
= cá trong ao
- rêu trên đá
- cây thông trên đồi
- san hô ở đáy biển
> Dùng cho động vật di chuyển.
? Các ô tiêu chuẩn cần được đặt ngẫu nhiên nhằm
= tránh sai lệch do chủ quan của người nghiên cứu
- đếm được nhiều cá thể nhất có thể
- giảm số lượng ô cần khảo sát xuống còn một
- làm cho các ô có số cá thể bằng nhau
> Nếu chỉ chọn chỗ nhiều cây, mật độ sẽ bị ước tính quá cao.
? Trong phương pháp bắt – đánh dấu – thả lại, công thức ước tính đơn giản là
= N = M · C : R
- N = M · R : C
- N = C · R : M
- N = M + C − R
> Từ R : C = M : N.
? Trong công thức trên, R là
= số cá thể có dấu trong lần bắt thứ hai
- số cá thể đánh dấu ở lần thứ nhất
- tổng số cá thể bắt được ở lần thứ hai
- kích thước của quần thể
> M: số đánh dấu lần 1; C: tổng số bắt lần 2; N: kích thước quần thể.
? Đơn vị phù hợp cho mật độ của cỏ trong vườn là
= cây/m²
- cây
- m²/cây/năm
- cây/ngày
> Mật độ là số cá thể trên một đơn vị diện tích hoặc thể tích.
? Yêu cầu nào KHÔNG cần thiết với dấu đánh trên động vật?
= Có màu sắc thật sặc sỡ để kẻ thù dễ thấy
- Không làm con vật bị thương
- Không bị mất trong thời gian nghiên cứu
- Dễ nhận biết khi bắt lại
> Dấu sặc sỡ làm con vật dễ bị ăn thịt, kết quả sai.
? Mật độ tảo trong một bể nước thường được biểu diễn bằng
= số tế bào/mL
- số tế bào/m²
- số tế bào/giờ
- số tế bào/người
> Sinh vật sống lơ lửng trong nước tính theo thể tích.
? Việc tăng số ô tiêu chuẩn từ 3 lên 30 có tác dụng
= làm kết quả ước tính đáng tin cậy hơn
- làm mật độ thật của quần thể tăng
- làm diện tích khu vực nghiên cứu giảm
- làm kiểu phân bố của loài thay đổi
> Mẫu lớn hơn đại diện tốt hơn cho quần thể.
? Một ô tiêu chuẩn 2 m × 2 m có 20 cây. Mật độ trong ô là
= 5 cây/m²
- 10 cây/m²
- 20 cây/m²
- 80 cây/m²
> 20 : 4 = 5 cây/m².
? Khi đếm cây nằm trên cạnh ô tiêu chuẩn, cách làm hợp lí là
= quy ước thống nhất, ví dụ chỉ đếm cây nằm trên hai cạnh kề nhau
- đếm tất cả các cây nằm trên cả bốn cạnh ở mọi ô
- đếm hay không tuỳ ý từng bạn trong nhóm
- nhổ bỏ các cây này rồi mới đếm
> Quy ước thống nhất giúp không đếm thừa hay thiếu một cách hệ thống.
? Bước nào được thực hiện ngay sau khi đánh dấu động vật ở lần bắt thứ nhất?
= Thả lại đúng nơi đã bắt
- Nuôi nhốt đến khi bắt lần hai
- Thả sang một khu vực khác xa hơn
- Cân rồi loại khỏi quần thể
> Để cá thể trộn lại vào quần thể ban đầu.
?ds Xét phương pháp bắt – đánh dấu – thả lại.
+ Giả định trong thời gian nghiên cứu không có nhập cư, xuất cư, sinh, tử đáng kể. > Nếu có, tỉ lệ cá thể mang dấu thay đổi.
- Nên bắt lần hai ngay sau khi thả vài phút. > Cá thể mang dấu chưa kịp trộn đều.
+ Nếu con vật từng bị bắt trở nên sợ bẫy thì kích thước ước tính sẽ lớn hơn thực tế. > R nhỏ đi nên N tăng.
- Phương pháp này cho số lượng chính xác tuyệt đối. > Chỉ là ước tính, có sai số.
?ds Xét phương pháp ô tiêu chuẩn.
+ Kích thước ô cần phù hợp với kích thước sinh vật. > Cỏ: 1 m²; cây gỗ: hàng trăm m².
+ Dựa vào số cá thể ở từng ô có thể nhận xét về kiểu phân bố. > Các ô gần bằng nhau: phân bố đều; chênh lệch lớn: theo nhóm.
- Chỉ cần một ô là đủ cho mọi khu vực. > Cần nhiều ô để đại diện.
- Nên đặt tất cả các ô ở chỗ cây mọc dày. > Phải đặt ngẫu nhiên.
?tl Trình bày các bước ước tính mật độ của một loài cỏ bằng phương pháp ô tiêu chuẩn.
> 1) Xác định khu vực và diện tích nghiên cứu. 2) Chọn kích thước ô, số ô; đặt ô ngẫu nhiên. 3) Đếm số cá thể của loài trong từng ô, ghi bảng. 4) Tính mật độ = tổng số cá thể : tổng diện tích các ô. 5) Ước tính số cá thể toàn khu vực, nhận xét kiểu phân bố, nêu sai số.
# lt | Xử lí số liệu | Trung bình | 35
? Đặt 10 ô, mỗi ô 0,25 m², đếm được tổng 45 cây. Mật độ trung bình là
= 18 cây/m²
- 4,5 cây/m²
- 11,25 cây/m²
- 180 cây/m²
> 45 : (10 · 0,25) = 45 : 2,5 = 18 cây/m².
? Lần 1 đánh dấu 40 con cua, lần 2 bắt 50 con có 8 con mang dấu. Kích thước quần thể ước tính là
= 250 con
- 320 con
- 90 con
- 400 con
> 40 · 50 : 8 = 250.
? Số cá thể trong 8 ô: 5; 6; 5; 5; 6; 5; 6; 5. Kiểu phân bố phù hợp nhất là
= phân bố đều
- phân bố theo nhóm
- phân bố theo tầng
- không đủ cơ sở để dự đoán gì
> Số cá thể các ô gần như bằng nhau.
? Một nhóm ước tính ao có 500 con cá; khi tát ao đếm được 430 con. Nguyên nhân có thể là
= một số cá mang dấu đã chết hoặc mất dấu trước lần bắt thứ hai
- nhiều cá mang dấu bị bắt lại hơn so với tỉ lệ thật
- cá mang dấu sinh sản thêm nhiều con cũng mang dấu
- lần bắt thứ hai bắt được toàn bộ cá trong ao
> R giảm làm N ước tính lớn hơn thực tế. Các ý còn lại làm R tăng hoặc cho kết quả đúng.
? Để so sánh mật độ cỏ ở nơi nắng và nơi râm, cần
= dùng cùng kích thước ô và số ô như nhau, đặt ngẫu nhiên ở mỗi nơi
- dùng ô lớn ở nơi nắng và ô nhỏ ở nơi râm cho dễ đếm
- đếm ở nơi nắng vào mùa hè, nơi râm vào mùa đông
- chỉ đếm ở một nơi rồi suy ra nơi kia
> Chỉ thay đổi yếu tố cần so sánh, giữ nguyên các yếu tố khác.
? Trong 1 mL nước hồ pha loãng 10 lần đếm được 250 tế bào tảo. Mật độ tảo trong nước hồ là
= 2 500 tế bào/mL
- 250 tế bào/mL
- 25 tế bào/mL
- 25 000 tế bào/mL
> Nhân với hệ số pha loãng: 250 · 10 = 2 500.
? Ở lần bắt thứ hai không có cá thể nào mang dấu (R = 0). Cách xử lí hợp lí là
= tăng số cá thể đánh dấu và số cá thể bắt lại, rồi làm lại
- kết luận quần thể có 0 cá thể
- kết luận quần thể có vô số cá thể
- tự đổi R thành 1 để có kết quả đẹp
> Với R = 0, công thức đơn giản không tính được; mẫu quá nhỏ so với quần thể.
? Quần thể ước tính theo công thức Seber N = (M + 1)(C + 1) : (R + 1) − 1, với M = 19, C = 29, R = 5 là
= 99
- 110
- 100
- 116
> 20 · 30 : 6 − 1 = 99.
?ds Kết quả đếm cây trinh nữ trong 6 ô (mỗi ô 4 m²) ở bãi cỏ 1 500 m²: 8; 0; 21; 2; 0; 17.
+ Tổng số cây trong 6 ô là 48. > 8 + 0 + 21 + 2 + 0 + 17 = 48.
+ Mật độ trung bình là 2 cây/m². > 48 : 24 = 2.
- Ước tính bãi cỏ có 1 500 cây. > 2 · 1 500 = 3 000 cây.
- Cây phân bố đều. > Số cây giữa các ô rất chênh lệch: phân bố theo nhóm.
?ds Hai nhóm học sinh cùng ước tính số cá trong một ao. Nhóm 1: M = 100, C = 90, R = 18. Nhóm 2: M = 20, C = 25, R = 2.
+ Nhóm 1 ước tính 500 con. > 100 · 90 : 18 = 500.
+ Nhóm 2 ước tính 250 con. > 20 · 25 : 2 = 250.
- Kết quả nhóm 2 đáng tin hơn vì tốn ít công hơn. > Mẫu quá nhỏ, chỉ cần thêm bớt 1 con mang dấu là kết quả đổi rất nhiều.
- Lấy trung bình cộng 375 chắc chắn là số cá thật. > Không có cơ sở; nên tin vào kết quả mẫu lớn hoặc làm lại.
?so Đặt 20 ô, mỗi ô 1 m², trong ruộng rộng 1 ha, đếm được 70 con ốc bươu vàng. Ước tính ruộng có bao nhiêu nghìn con ốc? | 35 | nghìn con
> Mật độ: 70 : 20 = 3,5 con/m². 3,5 · 10 000 = 35 000 con, tức 35 nghìn con.
?so Bắt lần 1 được 75 con chuột, đánh dấu và thả. Bắt lần 2 được 60 con, có 9 con mang dấu. Ước tính quần thể có bao nhiêu con? | 500 | con
> 75 · 60 : 9 = 500.
?so Nếu đã biết một ao có 800 con cá, trong đó 120 con mang dấu, thì khi bắt ngẫu nhiên 40 con, dự kiến có bao nhiêu con mang dấu? | 6 | con
> 40 · 120 : 800 = 6.
?so Kết quả ước tính là 460 cá thể, số thật là 400. Sai số tương đối là bao nhiêu phần trăm? | 15 | %
> (460 − 400) : 400 = 15%.
?tl Nêu các giả định của phương pháp bắt – đánh dấu – thả lại. Điều gì xảy ra nếu có nhiều cá thể không mang dấu nhập cư trước lần bắt thứ hai?
> Giả định: cá thể mang dấu trộn đều; mọi cá thể có khả năng bị bắt như nhau; dấu không mất và không ảnh hưởng sức sống; không có sinh, tử, nhập cư, xuất cư đáng kể.<br>Nếu có nhập cư: tỉ lệ cá thể mang dấu giảm, R nhỏ đi nên N ước tính lớn hơn kích thước ban đầu (phản ánh quần thể đã thêm cá thể mới).
# nc | Thiết kế và đánh giá | Nâng cao | 30
? Người ta đánh dấu bướm bằng chấm sơn đỏ nổi bật. Chim ăn nhiều bướm có dấu hơn. Kết quả ước tính sẽ
= lớn hơn số thật vì R giảm
- nhỏ hơn số thật vì R giảm
- nhỏ hơn số thật vì M tăng
- không bị ảnh hưởng
> N = M · C : R, R giảm thì N tăng.
? Một số loài thú "nghiện bẫy" vì có mồi ngon, con đã bị bắt dễ bị bắt lại. Kết quả ước tính sẽ
= nhỏ hơn số thật
- lớn hơn số thật
- đúng bằng số thật
- bằng 0
> R tăng làm N giảm.
? Để khảo sát sự thay đổi mật độ của cây từ bờ hồ ra xa bờ, cách bố trí ô hợp lí là
= đặt các ô dọc theo một đường từ bờ hồ ra xa với khoảng cách đều
- đặt tất cả các ô sát mép nước
- đặt ngẫu nhiên mà không ghi lại vị trí
- chỉ đặt một ô ở giữa khu vực
> Lát cắt (đường cắt ngang) cho thấy sự thay đổi theo khoảng cách.
? Để biết sau bao lâu nên bắt lần hai, yếu tố cần cân nhắc nhất là
= tốc độ di chuyển và vòng đời của loài
- màu sắc của dụng cụ bẫy
- số học sinh trong nhóm
- diện tích của trang báo cáo
> Đủ lâu để trộn đều, nhưng không quá lâu để tránh sinh, tử, di cư.
?ds Khảo sát một loài cỏ dại trước và sau khi dùng một biện pháp làm cỏ. Trước: 10 ô 1 m² có 120 cây. Sau 2 tuần: 10 ô 1 m² có 30 cây.
+ Mật độ giảm 75%. > (12 − 3) : 12 = 75%.
- Có thể khẳng định chắc chắn cỏ giảm chỉ do biện pháp làm cỏ. > Cần ô đối chứng không làm cỏ để loại trừ yếu tố khác.
+ Nên đặt ô ngẫu nhiên ở cả hai lần đếm. > Để so sánh khách quan.
- Chỉ cần đếm 1 ô sau khi làm cỏ là đủ. > Số ô cần tương đương.
?so Một khu rừng có hai sinh cảnh: ven suối 20 ha, mật độ loài A là 15 cây/ha; sườn đồi 80 ha, mật độ loài A là 2,5 cây/ha. Mật độ trung bình của loài A trong cả khu là bao nhiêu cây/ha? | 5 | cây/ha
> (20 · 15 + 80 · 2,5) : 100 = 500 : 100 = 5 cây/ha.
?tl Hãy phê bình thiết kế sau và sửa lại: "Để ước tính số lượng dế trong sân vận động, nhóm bắt 10 con, buộc dây đỏ dài 20 cm vào chân, thả ra rồi 5 phút sau bắt lại 10 con ở đúng chỗ đó."
> Sai sót: số lượng đánh dấu quá ít; dây dài cản trở vận động, dễ bị kẻ thù phát hiện; 5 phút chưa đủ để trộn đều; bắt lại đúng chỗ vừa thả làm R quá cao.<br>Sửa: bắt nhiều hơn (ví dụ 50 con trở lên) ở nhiều vị trí, chấm một chấm sơn nhỏ không độc lên lưng, thả lại nơi bắt, sau 1 – 2 ngày bắt lại ngẫu nhiên ở nhiều vị trí trong sân rồi tính N = M · C : R.
?tl Vì sao biết đặc trưng quần thể lại cần cho việc quyết định có phun thuốc trừ sâu hay không?
> Mật độ sâu hại cho biết mức thiệt hại. Khi mật độ còn thấp hơn ngưỡng gây hại kinh tế, phun thuốc tốn kém, giết thiên địch, gây ô nhiễm và tăng nguy cơ kháng thuốc. Điều tra bằng ô tiêu chuẩn giúp chỉ phun khi vượt ngưỡng. Nhóm tuổi của sâu (sâu non, trưởng thành) giúp chọn đúng thời điểm.
""")
