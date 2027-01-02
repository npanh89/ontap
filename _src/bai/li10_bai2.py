from ly10 import bai
B = bai(2, "Các quy tắc an toàn trong phòng thực hành Vật lí", "🦺", """
⚠️ | Kí hiệu cảnh báo | Chất dễ cháy, điện áp cao, chất độc, tia phóng xạ
🔌 | An toàn điện | Chọn đúng thang đo, ngắt nguồn khi lắp mạch
🔥 | Nguy cơ hỏng thiết bị, cháy nổ | Nhận biết thao tác sai
📋 | Quy tắc chung | Trước, trong và sau khi làm thí nghiệm
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Kí hiệu trên thiết bị thí nghiệm
% Dòng điện một chiều | Dòng điện xoay chiều | Cực dương | Cực âm
* DC hoặc dấu – :: Dòng điện một chiều
* AC hoặc dấu ~ :: Dòng điện xoay chiều
* Dấu + hoặc màu đỏ ở chốt nối :: Cực dương
* Dấu − hoặc màu xanh (đen) ở chốt nối :: Cực âm
@ Hoạt động 2. Biển cảnh báo
% Nơi có điện nguy hiểm | Chất dễ cháy | Chất độc | Khu vực có chất phóng xạ
* Hình tia sét trong tam giác :: Nơi có điện nguy hiểm
* Hình ngọn lửa :: Chất dễ cháy
* Hình đầu lâu xương chéo :: Chất độc
* Hình ba cánh quạt quanh một chấm tròn :: Khu vực có chất phóng xạ
@ Hoạt động 3. Dùng thiết bị điện đúng cách
: a) Trước khi cắm thiết bị vào nguồn điện phải kiểm tra [[hiệu điện thế của nguồn có phù hợp hay không|màu của dây dẫn|khối lượng thiết bị]].
: b) Khi lắp hoặc tháo mạch điện phải [[ngắt nguồn điện|giữ nguyên nguồn điện|tăng hiệu điện thế]].
: c) Khi đo bằng đồng hồ đa năng, nên bắt đầu từ thang đo [[lớn nhất|nhỏ nhất]] rồi giảm dần.
: d) Ampe kế được mắc [[nối tiếp|song song]], vôn kế được mắc [[song song|nối tiếp]] với đoạn mạch cần đo.
: e) Khi rút phích cắm phải cầm vào [[phần vỏ nhựa của phích|dây điện|chốt kim loại]].
@ Hoạt động 4. Nên hay không nên?
% Nên | Không nên
* Đọc kĩ hướng dẫn sử dụng thiết bị trước khi làm :: Nên
* Để cốc nước cạnh ổ cắm điện :: Không nên
* Dùng tay trần cầm ống nghiệm đang đun nóng :: Không nên
* Đeo găng tay, kính bảo hộ khi làm với vật nóng, hóa chất :: Nên
* Nhìn thẳng vào tia laser :: Không nên
* Sắp xếp dụng cụ, dọn vệ sinh khi làm xong :: Nên
! chỉ làm thí nghiệm khi có sự cho phép và hướng dẫn của giáo viên.
@@ II. Luyện tập
@ Bài 1. Xử lí tình huống
: a) Thấy bạn bị điện giật, việc đầu tiên là [[ngắt nguồn điện|dùng tay kéo bạn ra|đổ nước lên bạn]].
: b) Không ngắt được nguồn thì dùng vật [[cách điện khô|kim loại|ẩm ướt]] để tách người bị nạn khỏi dây điện.
: c) Khi cháy do điện, phải [[ngắt điện rồi dùng bình chữa cháy phù hợp|dội nước ngay khi điện còn bật]].
: d) Bị bỏng do nhiệt, cần [[làm mát vết bỏng bằng nước sạch, mát|bôi kem đánh răng|chườm đá lạnh trực tiếp]].
@w Bài 2. Giải thích số liệu
Ampe kế của nhóm em có giới hạn đo 3 A, nhưng dòng điện trong mạch có thể lên tới 5 A. Nếu vẫn dùng thì điều gì xảy ra? Cần làm gì?
> Dòng điện vượt giới hạn đo làm kim lệch quá thang, cuộn dây trong ampe kế có thể nóng, cháy hỏng. Cần ước lượng dòng điện trước, chọn ampe kế có giới hạn đo lớn hơn 5 A (ví dụ 10 A) hoặc giảm hiệu điện thế, tăng điện trở để dòng nhỏ hơn 3 A.
@@ III. Vận dụng
@w Bài 3. Nội quy cho phòng thực hành
Hãy viết 5 quy tắc an toàn ngắn gọn để dán ở phòng thực hành Vật lí của trường.
> Gợi ý: 1. Đọc kĩ hướng dẫn, chỉ làm khi thầy cô cho phép. 2. Kiểm tra dụng cụ, nguồn điện trước khi dùng. 3. Ngắt điện khi lắp, tháo mạch. 4. Không để nước, chất dễ cháy gần thiết bị điện và nguồn nhiệt. 5. Báo ngay cho thầy cô khi có sự cố; dọn dẹp, tắt nguồn khi xong.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trước khi làm thí nghiệm, việc cần làm đầu tiên là
= đọc kĩ hướng dẫn và tìm hiểu thiết bị
- cắm điện ngay cho thiết bị nóng máy ;; tự ý tháo thiết bị ra xem ;; bật nguồn ở mức cao nhất
> Hiểu cách dùng mới tránh được hỏng hóc và tai nạn.
? Kí hiệu DC trên bộ nguồn cho biết
= dòng điện một chiều
- dòng điện xoay chiều ;; điện áp cao nguy hiểm ;; chốt nối đất
> AC là xoay chiều.
? Kí hiệu AC trên bộ nguồn cho biết
= dòng điện xoay chiều
- dòng điện một chiều ;; cực dương ;; nguồn đã tắt
> Mạng điện gia đình là dòng xoay chiều.
? Biển báo hình tam giác có tia sét cảnh báo
= nơi có điện nguy hiểm
- chất dễ cháy ;; chất độc ;; vật dễ vỡ
> Nguy cơ điện giật.
? Biển báo có hình ngọn lửa cảnh báo
= chất dễ cháy
- nhiệt độ thấp ;; tia laser ;; chất ăn mòn
> Để xa nguồn lửa.
? Khi thay đổi cách mắc trong mạch điện cần
= ngắt nguồn điện trước
- làm thật nhanh khi điện vẫn bật ;; đeo kính râm ;; tăng hiệu điện thế
> Tránh điện giật, chập mạch.
? Nên chọn thang đo nào khi chưa ước lượng được độ lớn của đại lượng cần đo?
= Thang đo lớn nhất
- Thang đo nhỏ nhất ;; Thang đo bất kì ;; Thang đo ở giữa
> Tránh vượt giới hạn đo, sau đó giảm dần để đọc chính xác hơn.
? Hành động nào <b>mất</b> an toàn khi dùng điện?
= Cắm phích điện khi tay đang ướt
- Ngắt cầu dao trước khi sửa mạch ;; Cầm vỏ nhựa khi rút phích ;; Dùng dây có vỏ cách điện tốt
> Nước làm giảm điện trở của da, dễ bị điện giật.
? Khi đun nóng chất lỏng trong ống nghiệm, miệng ống phải hướng về phía
= không có người
- bạn bên cạnh ;; mặt mình để dễ quan sát ;; màn hình máy tính
> Chất lỏng có thể bắn ra.
? Khi sử dụng đèn laser cần chú ý
= không chiếu vào mắt người
- chiếu thẳng vào mắt để kiểm tra độ sáng ;; luôn nhúng đèn vào nước ;; để gần chất dễ cháy
> Tia laser có thể gây tổn thương mắt.
? Khi phát hiện sự cố trong phòng thực hành, học sinh phải
= báo ngay cho giáo viên
- tự sửa chữa ;; im lặng rời đi ;; quay video đăng mạng
> Để xử lí kịp thời, đúng cách.
? Đám cháy do chập điện, khi nguồn chưa được ngắt thì tuyệt đối <b>không</b>
= dùng nước dập lửa
- báo cho mọi người ;; ngắt cầu dao ;; gọi 114
> Nước thường dẫn điện, gây điện giật.
? Số điện thoại gọi cứu hỏa ở Việt Nam là
= 114
- 113 ;; 115 ;; 112
> 113 công an, 115 cấp cứu, 112 yêu cầu trợ giúp, tìm kiếm cứu nạn.
? Ampe kế mắc trực tiếp vào hai cực của nguồn điện sẽ
= dễ bị hỏng vì dòng điện rất lớn
- đo được hiệu điện thế ;; không có dòng điện chạy qua ;; đo chính xác hơn
> Ampe kế có điện trở rất nhỏ, gây đoản mạch.
? Sau khi làm xong thí nghiệm cần
= tắt nguồn, sắp xếp dụng cụ gọn gàng, vệ sinh chỗ làm
- để nguyên cho lớp sau dùng ;; chỉ rút dây, không tắt nguồn ;; mang dụng cụ về nhà
> Là một quy tắc an toàn của phòng thực hành.
?ds Xét việc sử dụng đồng hồ đa năng.
+ Phải chọn đúng chức năng đo (dòng điện, hiệu điện thế…). > Chọn sai dễ hỏng đồng hồ.
- Khi đo hiệu điện thế thì mắc đồng hồ nối tiếp. > Mắc song song.
+ Khi chưa biết độ lớn cần đo, chọn thang lớn nhất trước. > Rồi giảm dần.
- Đang đo dòng điện thì có thể xoay ngay sang chức năng khác khi vẫn nối mạch. > Phải ngắt mạch trước khi đổi chức năng.
?ds Xét việc dùng thiết bị nhiệt trong phòng thực hành.
+ Dùng kẹp để gắp vật nóng. > Tránh bỏng.
- Đun nóng cồn trực tiếp trên ngọn lửa. > Cồn rất dễ cháy, phải đun cách thủy.
- Chạm tay vào bình đun để xem đã nóng chưa. > Dùng nhiệt kế.
+ Đặt đèn cồn xa giấy, rèm cửa. > Là vật dễ cháy.
?ds Xét nguyên nhân gây hỏng thiết bị.
+ Dùng nguồn 220 V cho thiết bị ghi 110 V làm thiết bị dễ cháy. > Hiệu điện thế vượt định mức.
+ Đo dòng điện vượt giới hạn đo làm ampe kế dễ hỏng. > Dòng quá lớn.
- Thiết bị quang học (thấu kính) nên lau bằng giấy nhám cho sạch. > Gây xước, phải dùng khăn mềm chuyên dụng.
- Để máy đo nơi ẩm ướt giúp máy bền hơn. > Ẩm làm chập mạch, gỉ sét.
?tl Nêu ba quy tắc an toàn khi làm việc với nguồn điện trong phòng thực hành.
> Ví dụ: chỉ cắm thiết bị khi hiệu điện thế nguồn phù hợp định mức; ngắt nguồn trước khi lắp, tháo mạch; giữ tay và chỗ làm khô ráo, không chạm phần kim loại hở; dùng dây còn nguyên vỏ cách điện.
?tl Vì sao không được để chất lỏng gần thiết bị điện?
> Nước và nhiều dung dịch dẫn điện. Nếu đổ vào thiết bị sẽ gây chập mạch, hỏng thiết bị, cháy nổ và làm người sử dụng bị điện giật.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Bóng đèn ghi 6 V – 3 W. Bộ nguồn có các mức 3 V, 6 V, 9 V, 12 V. Để đèn sáng bình thường phải chọn mức
= 6 V
- 9 V ;; 12 V ;; 3 V
> Đúng hiệu điện thế định mức.
? Dòng điện cần đo khoảng 0,25 A. Ampe kế có các thang 0,1 A; 0,5 A; 3 A. Chọn thang nào phù hợp nhất?
= 0,5 A
- 0,1 A ;; 3 A ;; thang nào cũng như nhau
> Lớn hơn giá trị cần đo và gần nhất để đọc chính xác.
? Một ổ cắm chịu dòng tối đa 10 A, điện áp 220 V. Tổng công suất thiết bị cắm vào không được vượt quá
= 2 200 W ~~ 220*10
- 220 W ;; 22 W ;; 22 000 W
> 𝒫 = UI.
? Cắm bếp điện 1 500 W và ấm điện 1 000 W vào cùng ổ cắm chịu tối đa 10 A (220 V). Kết luận là
= ổ cắm bị quá tải
- an toàn vì mỗi thiết bị chưa quá 2 200 W ;; dòng điện chỉ khoảng 5 A ;; ổ cắm chỉ nóng nhẹ, không sao
> Tổng 2 500 W ứng với khoảng 11,4 A > 10 A. ~~ gan(2500/220,11.4)
? Người ta dùng thiết bị chống giật để
= tự động ngắt điện khi có dòng rò qua người
- tăng hiệu điện thế ;; làm đèn sáng hơn ;; đo điện năng
> Bảo vệ người sử dụng.
? Khi làm thí nghiệm với nhiệt kế thủy ngân, chẳng may làm vỡ thì nên
= không chạm tay, báo giáo viên, mở cửa thông gió và thu gom đúng cách
- dùng tay nhặt các giọt thủy ngân ;; quét đổ xuống cống ;; dùng máy hút bụi
> Hơi thủy ngân rất độc.
? Tại phòng có biển cảnh báo phóng xạ, biện pháp giảm nguy hiểm đúng là
= giảm thời gian tiếp xúc, tăng khoảng cách, dùng che chắn
- bật quạt mạnh ;; đeo khẩu trang vải là đủ ;; uống nhiều nước
> Ba nguyên tắc bảo vệ khỏi bức xạ.
? Khi dùng bình chữa cháy khí CO₂, <b>không</b> nên
= cầm vào phần loa phun bằng tay trần
- đứng đầu hướng gió ;; ngắt điện trước ;; hướng loa vào gốc lửa
> Khí phun ra rất lạnh, gây bỏng lạnh.
? Một học sinh nối nhầm vôn kế (thang 10 V) vào nguồn 24 V. Hậu quả là
= vôn kế bị quá thang, có thể hỏng
- vôn kế chỉ đúng 24 V ;; nguồn điện tự giảm còn 10 V ;; không có gì xảy ra
> Vượt giới hạn đo.
? Việc nối đất vỏ kim loại của thiết bị điện nhằm
= dẫn dòng rò xuống đất, tránh điện giật
- làm thiết bị chạy nhanh hơn ;; tiết kiệm điện ;; tăng hiệu điện thế
> Khi vỏ bị rò điện, dòng đi xuống đất thay vì qua người.
?ds Tình huống: nhóm bạn Nam lắp mạch gồm nguồn 12 V, bóng đèn 6 V, công tắc, ampe kế.
+ Nên mở công tắc trong khi lắp mạch. > Không có dòng điện khi chưa kiểm tra xong.
- Đóng mạch với nguồn 12 V cho bóng 6 V là an toàn. > Đèn dễ cháy vì vượt định mức.
+ Ampe kế phải mắc nối tiếp với bóng đèn. > Đúng cách đo cường độ dòng điện.
+ Cần nhờ giáo viên kiểm tra mạch trước khi đóng điện. > Phát hiện lỗi mắc mạch.
?ds Xét việc sơ cứu khi có tai nạn.
+ Ngắt nguồn điện trước khi cứu người bị điện giật. > Tránh người cứu cũng bị giật.
- Dùng thanh sắt gạt dây điện ra khỏi người bị nạn. > Sắt dẫn điện.
+ Bị hóa chất bắn vào mắt thì rửa ngay bằng nhiều nước sạch rồi đến cơ sở y tế. > Làm loãng, rửa trôi hóa chất.
- Bị bỏng thì bôi mỡ trăn, kem đánh răng ngay. > Có thể gây nhiễm trùng, phải làm mát bằng nước sạch.
?so Một thiết bị ghi 220 V – 880 W. Tính cường độ dòng điện khi hoạt động bình thường. | 880/220 | A
> I = 880 : 220 = 4 A.
?so Dây dẫn chịu dòng tối đa 16 A ở 220 V. Tổng công suất tối đa (theo W) là bao nhiêu? | 220*16 | W
> 220 · 16 = 3 520 W.
?tl Phân tích lỗi sai: bạn An vừa uống nước vừa lắp mạch điện, dây bị hở vỏ một đoạn, nguồn vẫn đang bật. Nêu cách sửa từng lỗi.
> Uống nước trong phòng thực hành: dễ đổ nước vào mạch; phải để đồ ăn, thức uống bên ngoài.<br>Dây hở vỏ: có thể chập mạch, giật điện; thay dây khác.<br>Nguồn đang bật khi lắp mạch: phải tắt nguồn, lắp xong, kiểm tra rồi mới bật.
?tl Vì sao không nên cắm nhiều thiết bị công suất lớn vào cùng một ổ cắm?
> Dòng điện tổng bằng tổng dòng qua các thiết bị. Khi vượt dòng cho phép, dây và ổ cắm tỏa nhiệt mạnh, chảy vỏ nhựa, có thể gây chập và cháy.
# nc | Bài tập vận dụng | Nâng cao | 30
? Điện trở cơ thể người khi da khô khoảng 100 kΩ, khi da ướt khoảng 1 kΩ. Chạm vào 220 V khi da ướt, dòng điện qua người vào khoảng
= 220 mA ~~ 220
- 2,2 mA ;; 22 mA ;; 2 200 mA
> I = 220 : 1 000 = 0,22 A = 220 mA, rất nguy hiểm đến tính mạng. ~~ gan(220/1000*1000,220)
? Cũng theo số liệu (da khô 100 kΩ), chạm vào nguồn 12 V thì dòng qua người khoảng
= 0,12 mA ~~ 12/100
- 12 mA ;; 1,2 A ;; 120 mA
> 12 : 100 000 = 0,000 12 A, hầu như không cảm thấy.
? Cầu chì cho thiết bị 220 V – 1 100 W nên chọn loại nào?
= 6 A
- 1 A ;; 3 A ;; 30 A
> I = 5 A; chọn cầu chì lớn hơn một chút để không đứt khi chạy bình thường, nhưng đứt khi quá tải.
? Hai bạn cùng làm thí nghiệm, một bạn muốn bỏ bước kiểm tra để kịp giờ. Cách xử lí đúng là
= giữ nguyên bước kiểm tra, xin thêm thời gian hoặc giảm số lần đo
- đồng ý vì kết quả quan trọng hơn ;; chép số liệu nhóm khác ;; bỏ qua nhưng không ghi vào báo cáo
> An toàn và trung thực được đặt lên trước.
?ds Phòng thực hành có 6 nhóm, mỗi nhóm dùng một bếp điện 500 W và một bộ nguồn 100 W, điện áp 220 V, cầu dao chung 16 A.
+ Tổng công suất là 3 600 W. > 6 · 600. ~~ 6*600==3600
- Tổng dòng điện khoảng 12 A. > 3 600 : 220 ≈ 16,4 A. ~~ gan(3600/220,12)
+ Cầu dao có thể ngắt khi cả 6 nhóm cùng bật. > 16,4 A > 16 A.
+ Chỉ 5 nhóm cùng bật thì dòng điện khoảng 13,6 A. > 3 000 : 220. ~~ gan(3000/220,13.6)
?so Bộ nguồn có cầu chì 2 A, hiệu điện thế 12 V. Mạch có điện trở nhỏ nhất bao nhiêu ôm để cầu chì không đứt? | 12/2 | Ω
> R = 12 : 2 = 6 Ω.
?tl Lập bảng đánh giá rủi ro cho thí nghiệm đun sôi nước bằng bếp điện: nguy cơ, hậu quả, cách phòng tránh (ít nhất ba dòng).
> 1. Bình nóng: bỏng; dùng kẹp, găng cách nhiệt.<br>2. Nước tràn vào bếp điện: chập, điện giật; không đổ quá 2/3 bình, đặt dây điện xa chỗ nước.<br>3. Nhiệt kế rơi vỡ: thương tích, chất độc; kẹp nhiệt kế vào giá.<br>4. Bếp quá tải ổ cắm: cháy; kiểm tra công suất, cắm ổ riêng.
?tl Thiết kế một poster cảnh báo cho góc thí nghiệm laser: nêu nội dung chữ, hình và lí do chọn.
> Gợi ý: tam giác vàng viền đen có biểu tượng tia laser; dòng chữ "Tia laser! Không nhìn trực tiếp vào chùm tia"; chú thích "Tháo đồ trang sức phản xạ, đeo kính bảo hộ, tắt laser khi không dùng". Màu vàng đen dễ thấy, hình giúp nhận biết nhanh, câu chữ ngắn và là chỉ dẫn hành động.
""")
