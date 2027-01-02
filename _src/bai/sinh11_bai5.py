from thpt import bai
B = bai("sinh11", 5, "Thực hành: Quang hợp ở thực vật", "🔬", """
🔬 | Lục lạp | Quan sát ở rong mái chèo, thài lài tía
🎨 | Sắc tố | Chiết rút và sắc kí giấy
🍠 | Tinh bột | Che lá, nhuộm iodine
🫧 | Oxygen | Rong đuôi chó và que đóm
""", r"""
@@ I. Chuẩn bị
@ Hoạt động 1. Chọn mẫu vật, hóa chất cho từng thí nghiệm
% Quan sát lục lạp | Tách chiết sắc tố | Chứng minh tạo tinh bột | Chứng minh thải oxygen
* Lá rong mái chèo, kính hiển vi :: Quan sát lục lạp
* Lá rau, acetone 80%, giấy sắc kí :: Tách chiết sắc tố
* Chậu khoai tây, băng giấy đen, cồn 90°, iodine :: Chứng minh tạo tinh bột
* Rong đuôi chó, phễu, ống nghiệm, que đóm :: Chứng minh thải oxygen
! acetone, petroleum ether, cồn đều dễ cháy: tránh xa lửa, làm ở nơi thoáng, đun cách thủy khi dùng cồn.
@@ II. Tiến hành và giải thích
@ Hoạt động 2. Quan sát lục lạp
: a) Lá rong mái chèo mỏng, ít lớp tế bào nên [[dễ quan sát trực tiếp|không có lục lạp|không cần kính hiển vi]].
: b) Lục lạp có dạng hạt màu [[lục|đỏ|nâu]], số lượng [[nhiều trong mỗi tế bào|một trong mỗi tế bào]], di chuyển theo dòng [[tế bào chất|mạch gỗ]].
@ Hoạt động 3. Tách chiết sắc tố
{{chuoi("Cắt nhỏ 2 g lá, bỏ gân > Ngâm 20 mL acetone 80% trong 1 giờ > Chấm dịch lên vạch chì của giấy sắc kí > Đặt giấy thẳng đứng trong dung môi > Sau 10 phút quan sát các vệt màu")}}
: a) Dùng acetone vì sắc tố [[tan trong dung môi hữu cơ|tan tốt trong nước|không tan]].
: b) Vệt chấm sắc tố phải nằm [[trên|dưới]] mặt dung môi, nếu không sắc tố sẽ [[tan vào dung môi trong bình|bay hơi]].
: c) Kẻ vạch bằng bút chì vì mực bút bi [[tan trong dung môi, làm sai kết quả|làm rách giấy]].
: d) Các sắc tố tách nhau vì khác nhau về [[độ tan trong dung môi và khả năng bám giấy|nhiệt độ sôi|khả năng quang hợp]].
@ Hoạt động 4. Đọc kết quả sắc kí
% Diệp lục a | Diệp lục b | Carotene | Xanthophyll
* Vệt màu xanh lục hơi lam :: Diệp lục a
* Vệt màu xanh lục hơi vàng, di chuyển chậm nhất :: Diệp lục b
* Vệt màu vàng cam, di chuyển xa nhất :: Carotene
* Vệt màu vàng, nằm giữa carotene và diệp lục a :: Xanthophyll
! thứ tự từ cao xuống thấp trên giấy: carotene, xanthophyll, diệp lục a, diệp lục b.
@ Hoạt động 5. Sự tạo thành tinh bột
% Để cây trong tối 2 ngày | Che một phần lá bằng giấy đen | Đun cách thủy lá trong cồn 90° | Nhúng lá vào iodine
* Tiêu hết tinh bột có sẵn trong lá :: Để cây trong tối 2 ngày
* Tạo phần lá không nhận ánh sáng để đối chứng :: Che một phần lá bằng giấy đen
* Tẩy diệp lục để dễ thấy màu :: Đun cách thủy lá trong cồn 90°
* Nhận biết tinh bột :: Nhúng lá vào iodine
: a) Phần lá được chiếu sáng có màu [[xanh tím|nâu vàng|đỏ]]; phần bị che có màu [[vàng nâu của iodine|xanh tím]].
! có ánh sáng, lá mới tổng hợp được tinh bột.
@ Hoạt động 6. Sự thải oxygen
: a) Ống nghiệm ở cốc [[để sáng|để tối]] có bọt khí đẩy nước xuống.
: b) Đưa que đóm còn tàn đỏ vào, que đóm [[bùng cháy|tắt ngay]], chứng tỏ khí đó là [[O₂|CO₂|N₂]].
: c) Cốc để tối là [[đối chứng|thí nghiệm chính]], hầu như không có khí vì rong [[không quang hợp|không hô hấp]].
@@ III. Báo cáo
@w Bài 1. Vì sao để chậu cây trong tối 2 ngày?
Giải thích và dự đoán kết quả nếu bỏ qua bước này.
> Trong tối, cây không quang hợp, tinh bột có sẵn được phân giải và chuyển đi nơi khác. Nếu bỏ qua, phần lá bị che vẫn còn tinh bột cũ, nhuộm iodine cũng ra xanh tím nên không kết luận được.
@w Bài 2. Rong trong bể cá
Thả rong, cây thủy sinh vào bể cá có tác dụng gì? Cần chú ý điều gì vào ban đêm?
> Ban ngày rong quang hợp thải `O2` cho cá, hấp thụ `CO2` và một phần chất thải, làm nước trong, là nơi ẩn nấp. Ban đêm rong chỉ hô hấp, dùng `O2`, nên không thả quá dày và nên sục khí.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Mẫu vật thích hợp để quan sát lục lạp trong tế bào là
= lá rong mái chèo
- rễ cây hành
- củ khoai tây
- cánh hoa trắng
> Lá mỏng, tế bào có nhiều lục lạp dễ quan sát.
? Trước khi quan sát ở vật kính 40×, cần
= quan sát ở vật kính 10× để tìm vùng có tế bào rõ
- bỏ lamen ra
- đun nóng tiêu bản
- nhuộm iodine bắt buộc
> Lục lạp có màu sẵn nên không cần nhuộm.
? Dung môi dùng để chiết sắc tố từ lá trong bài thực hành là
= acetone 80%
- nước cất
- nước vôi trong
- dung dịch iodine
> Sắc tố quang hợp tan trong dung môi hữu cơ.
? Khi chiết sắc tố, cần bỏ cuống và gân chính của lá vì các phần này
= chứa ít lục lạp
- chứa quá nhiều diệp lục
- làm acetone bốc cháy
- chứa nhiều oxygen
> Dùng phần phiến lá sẽ thu được nhiều sắc tố hơn.
? Dung môi chạy sắc kí trong bài gồm
= petroleum ether và ethanol
- nước và muối
- iodine và cồn
- nước vôi trong và acetone
> Pha theo tỉ lệ 14 : 1.
? Khi chạy sắc kí giấy lá rau xanh, số vệt sắc tố thường tách được là
= 4
- 1
- 2
- 10
> Carotene, xanthophyll, diệp lục a, diệp lục b.
? Vệt sắc tố di chuyển xa nhất trên giấy sắc kí là
= carotene
- diệp lục b
- diệp lục a
- xanthophyll
> Carotene tan tốt nhất trong petroleum ether và ít bám giấy.
? Thuốc thử nhận biết tinh bột là
= dung dịch iodine
- nước vôi trong
- cobalt chloride
- acetone
> Tinh bột gặp iodine có màu xanh tím.
? Đun lá cách thủy trong cồn 90° nhằm
= tẩy hết diệp lục ra khỏi lá
- tạo ra tinh bột
- giết vi khuẩn trên lá
- làm lá có thêm màu xanh
> Lá mất màu thì dễ thấy màu xanh tím khi nhuộm iodine.
? Phải đun cách thủy cồn thay vì đun trực tiếp vì
= cồn dễ cháy
- cồn không sôi được
- lá sẽ xanh hơn
- cồn đông đặc khi đun
> Đảm bảo an toàn.
? Phần lá bị che băng giấy đen sau khi nhuộm iodine có màu
= vàng nâu
- xanh tím
- đỏ tươi
- xanh lục
> Không có ánh sáng nên không tạo tinh bột, chỉ có màu của iodine.
? Khí sinh ra từ cành rong để ngoài sáng làm que đóm còn tàn đỏ
= bùng cháy
- tắt ngay
- chuyển màu xanh
- không thay đổi
> Khí đó là `O2` do quang hợp.
? Trong thí nghiệm thải oxygen, cốc rong để tối có vai trò
= đối chứng về ánh sáng
- cung cấp `CO2` cho cốc kia
- dự trữ oxygen
- làm mát
> Hai cốc chỉ khác nhau điều kiện chiếu sáng.
?ds Xét thí nghiệm tách chiết sắc tố.
+ Cắt nhỏ lá giúp sắc tố tan ra nhanh hơn. > Tăng diện tích tiếp xúc với dung môi.
- Có thể thay acetone bằng nước cất. > Sắc tố quang hợp hầu như không tan trong nước.
+ Chấm nhiều lần để vệt sắc tố đậm. > Khoảng 10 lần, để khô giữa các lần.
- Vệt chấm phải ngập trong dung môi. > Phải nằm trên mặt dung môi.
?ds Xét thí nghiệm tạo tinh bột ở lá khoai tây.
+ Để cây trong tối 2 ngày để lá hết tinh bột. > Tinh bột được phân giải, chuyển đi.
+ Cần che giấy đen ở cả hai mặt lá. > Ngăn hoàn toàn ánh sáng vào phần lá đó.
- Chiếu sáng 1 phút là đủ có kết quả rõ. > Cần khoảng 4–6 giờ.
- Nhỏ iodine ngay lên lá tươi cho màu rõ nhất. > Phải tẩy diệp lục trước.
?tl Trình bày các bước thí nghiệm chứng minh quang hợp thải oxygen.
> Cho hai cành rong đuôi chó vào hai phễu, úp phễu vào hai cốc nước, ngọn rong hướng về miệng phễu. Đổ đầy nước vào hai ống nghiệm, bịt miệng, úp lên cuống phễu. Một cốc để tối, một cốc để sáng. Sau 30 phút (hoặc lâu hơn) quan sát lượng khí, lấy ống nghiệm ra, đưa que đóm tàn đỏ vào miệng ống. Ống để sáng làm que đóm bùng cháy.
?tl Nhận xét về hình dạng, số lượng và sự phân bố của lục lạp trong tế bào rong mái chèo. Điều đó có lợi gì cho quang hợp?
> Lục lạp hình bầu dục, màu lục, số lượng nhiều, thường nằm sát thành tế bào và di chuyển theo dòng tế bào chất. Nhờ vậy tổng diện tích hấp thụ ánh sáng lớn, lục lạp có thể chuyển đến vị trí nhận ánh sáng phù hợp.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Sắc kí dịch chiết lá rau dền đỏ bằng dung môi hữu cơ vẫn thấy vệt xanh lục, chứng tỏ
= lá rau dền đỏ vẫn có diệp lục
- lá rau dền đỏ không quang hợp
- giấy sắc kí bị bẩn
- sắc tố đỏ biến thành diệp lục
> Màu đỏ do sắc tố tan trong nước che lấp.
? Một bạn kẻ vạch bằng bút mực, khi chạy sắc kí thấy thêm vệt màu lạ. Nguyên nhân là
= mực tan trong dung môi và di chuyển theo
- lá có sắc tố mới
- diệp lục bị phân hủy
- giấy quá dài
> Phải dùng bút chì.
? Trong thí nghiệm rong, thêm một ít baking soda (`NaHCO3`) vào nước thì bọt khí nhiều hơn vì
= tăng lượng `CO2` hòa tan cung cấp cho quang hợp
- baking soda tự sinh oxygen
- rong hô hấp mạnh hơn
- nước sôi lên
> `CO2` là nguyên liệu của quang hợp.
? Đưa đèn lại gần cốc rong hơn, số bọt khí mỗi phút tăng từ 10 lên 25. Yếu tố thay đổi là
= cường độ ánh sáng
- nồng độ `O2` trong khí quyển
- loài rong
- kích thước phễu
> Cần giữ nhiệt độ nước ổn định để kết luận đúng.
? Nếu dùng nước đun sôi để nguội cho thí nghiệm rong thì bọt khí ít hơn vì
= nước đun sôi mất gần hết `CO2` hòa tan
- nước đun sôi có quá nhiều `O2`
- rong không sống được trong nước
- nước đun sôi không truyền ánh sáng
> Thiếu nguyên liệu quang hợp.
? Lá trúc cảnh có viền trắng, phần giữa xanh. Sau khi để sáng rồi thử iodine, kết quả là
= phần giữa xanh tím, phần viền vàng nâu
- cả lá xanh tím
- cả lá vàng nâu
- phần viền xanh tím, phần giữa vàng nâu
> Viền trắng không có diệp lục nên không tạo tinh bột.
? Để chứng minh quang hợp cần `CO2`, có thể đặt cây trong chuông kín có
= nước vôi trong (so sánh với chuông không có nước vôi trong)
- cốc nước cất
- que đóm đang cháy
- túi oxygen
> Nước vôi trong hấp thụ `CO2`; lá ở chuông đó không tạo tinh bột.
? Khi thu khí trong ống nghiệm, phải đổ đầy nước vào ống trước vì
= loại hết không khí để khí thu được là khí do rong thải ra
- nước giúp rong lớn
- nước tạo ra oxygen khi chiếu sáng
- tránh ống nghiệm bị vỡ
> Nếu còn không khí thì thí nghiệm que đóm không chính xác.
?ds Một bạn làm thí nghiệm tinh bột nhưng cả phần che và phần không che đều xanh tím.
+ Có thể bạn chưa để cây trong tối đủ lâu. > Tinh bột cũ còn trong lá.
+ Có thể băng giấy đen không kín. > Ánh sáng lọt vào phần che.
- Kết quả chứng tỏ quang hợp không cần ánh sáng. > Thí nghiệm có sai sót, chưa kết luận được.
- Nên bỏ bước tẩy diệp lục để cải thiện. > Bước này cần thiết để thấy màu rõ.
?ds Đếm bọt khí từ cành rong trong 5 phút với ba màu đèn có cùng cường độ: đỏ 60 bọt, xanh tím 50 bọt, lục 12 bọt (số liệu giả định).
+ Ánh sáng đỏ hiệu quả nhất trong ba màu. > Số bọt nhiều nhất.
- Rong không quang hợp dưới ánh sáng lục. > Vẫn có 12 bọt, chỉ yếu hơn.
+ Kết quả phù hợp với phổ hấp thụ của diệp lục. > Diệp lục hấp thụ mạnh đỏ, xanh tím.
- Mỗi phút dưới đèn đỏ có 20 bọt. > 60 : 5 = 12 (bọt/phút).
?so Cần pha 150 mL dung môi petroleum ether : ethanol theo tỉ lệ thể tích 14 : 1. Cần bao nhiêu mL ethanol? | 10 | mL
> 150 : (14 + 1) = 10 (mL).
?so Cần acetone 80% với tỉ lệ 2 g lá dùng 20 mL. Lớp có 6 nhóm, mỗi nhóm 3 g lá. Cần tất cả bao nhiêu mL acetone 80%? | 180 | mL
> Mỗi gam cần 10 mL; 6 · 3 · 10 = 180 (mL).
?so Trên giấy sắc kí, dung môi đi được 8 cm, vệt carotene đi được 7,6 cm. Tỉ số quãng đường của carotene so với dung môi là bao nhiêu? | 0.95 |
> 7,6 : 8 = 0,95.
?tl Thiết kế thí nghiệm chứng minh diệp lục cần cho quang hợp.
> Chọn cây có lá đốm trắng xanh (trúc viền trắng, lá lốm đốm). Để trong tối 2 ngày, đưa ra nắng 4–6 giờ, ngắt một lá, vẽ lại vị trí phần xanh và trắng. Đun cách thủy trong cồn 90°, rửa nước ấm, nhúng iodine. Chỉ phần vốn có màu xanh chuyển sang xanh tím, chứng tỏ cần diệp lục để tạo tinh bột.
?tl Nêu ba nguồn sai sót có thể gặp trong thí nghiệm sắc kí và cách khắc phục.
> Dịch sắc tố quá loãng: dùng lá xanh đậm, chấm nhiều lần, để khô giữa các lần. Vệt chấm quá to hoặc bị ngập trong dung môi: dùng ống mao dẫn, kẻ vạch cao hơn mặt dung môi. Bình không đậy kín làm dung môi bay hơi: đậy nắp trong khi chạy.
# nc | Bài tập vận dụng | Nâng cao | 20
? Một nhóm đặt rong ở cách đèn 10 cm, 20 cm, 30 cm và đếm bọt khí. Để kết quả chỉ phản ánh ánh sáng, cần
= đặt tấm kính hoặc cốc nước chắn nhiệt giữa đèn và rong
- thay cành rong khác nhau cho mỗi lần
- thêm baking soda ở lần đo cuối
- đo lần đầu buổi sáng, lần sau buổi tối
> Đèn gần làm nước nóng lên, nhiệt độ cũng ảnh hưởng quang hợp.
? Cho hai cành rong như nhau vào hai ống nghiệm kín, để tối và để sáng, nước có chất chỉ thị chuyển vàng khi nhiều `CO2`, chuyển tím khi ít `CO2`. Kết quả là
= ống để tối chuyển vàng, ống để sáng chuyển tím
- ống để tối chuyển tím, ống để sáng chuyển vàng
- cả hai chuyển vàng
- cả hai không đổi màu
> Trong tối rong chỉ hô hấp thải `CO2`; ngoài sáng quang hợp mạnh hơn hô hấp nên `CO2` giảm.
?ds Ba lá khoai tây cùng cây đã để tối 2 ngày: lá 1 che kín, lá 2 để sáng bình thường, lá 3 để sáng nhưng bọc trong túi kín có nước vôi trong.
+ Lá 2 chuyển xanh tím khi thử iodine. > Có đủ ánh sáng và `CO2`.
- Lá 3 chuyển xanh tím đậm nhất. > Thiếu `CO2` nên hầu như không tạo tinh bột.
+ So sánh lá 2 và lá 3 cho thấy vai trò của `CO2`. > Hai lá chỉ khác nhau về `CO2`.
- So sánh lá 1 và lá 3 cho kết luận chắc chắn về vai trò ánh sáng. > Hai lá khác nhau ở cả ánh sáng và `CO2`.
?so Một cành rong thải 0,6 mL `O2` trong 20 phút. Ở tốc độ đó, để thu được 9 mL `O2` cần bao nhiêu giờ? | 5 | giờ
> 9 : 0,6 · 20 = 300 (phút) = 5 (giờ).
?tl Một người nuôi cá cảnh thấy buổi sáng sớm cá nổi đầu, dù bể có rất nhiều rong. Giải thích và đề xuất cách xử lí.
> Ban đêm rong, cá, vi khuẩn đều hô hấp, lấy `O2`, thải `CO2`; không có quang hợp nên đến sáng sớm `O2` hòa tan thấp nhất, cá phải ngoi lên. Xử lí: tỉa bớt rong, không nuôi quá nhiều cá, sục khí ban đêm, hút cặn thức ăn thừa.
?tl Từ kết quả các thí nghiệm trong bài, hãy lập luận để viết lại phương trình tổng quát của quang hợp và chỉ ra bằng chứng cho từng thành phần.
> Ánh sáng: phần lá bị che không có tinh bột, rong để tối không thải khí. Diệp lục: sắc tố chiết được từ lục lạp, phần lá không có màu xanh không tạo tinh bột. Chất hữu cơ: iodine làm phần lá được chiếu sáng có màu xanh tím (tinh bột tạo từ glucose). Oxygen: khí làm que đóm bùng cháy. `CO2`: lá trong chuông có nước vôi trong không tạo tinh bột. Phương trình: 6`CO2` + 12`H2O` → `C6H12O6` + 6`O2` + 6`H2O` (ánh sáng, diệp lục).
""")
