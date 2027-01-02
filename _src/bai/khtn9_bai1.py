from k9 import bai
B = bai(1, "Nhận biết một số dụng cụ, hóa chất. Thuyết trình một vấn đề khoa học", "🔭", """
🔬 | Dụng cụ | Quang học, điện từ, hóa học, sinh học
⚗️ | Hóa chất | Nhận biết, lấy và bảo quản an toàn
📝 | Báo cáo khoa học | Các phần của bài báo cáo
🎤 | Thuyết trình | Chuẩn bị và trình bày trước lớp
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nhận biết dụng cụ thí nghiệm
% Quang học | Điện từ | Hóa học | Sinh học
* Đèn tạo chùm sáng hẹp, bản bán trụ, bảng chia độ :: Quang học
* Thấu kính hội tụ, màn chắn, giá quang học :: Quang học
* Cuộn dây dẫn có hai đèn LED mắc song song ngược cực :: Điện từ
* Đồng hồ đo điện đa năng, điện kế :: Điện từ
* Phễu chiết, bình cầu, lưới tản nhiệt :: Hóa học
* Kính hiển vi, tiêu bản nhiễm sắc thể :: Sinh học
! mỗi dụng cụ có công dụng riêng, cần đọc kĩ hướng dẫn trước khi dùng.
@ Hoạt động 2. Công dụng của dụng cụ
: a) Phễu chiết dùng để [[tách hai chất lỏng không tan vào nhau|đo thể tích chính xác|đun nóng chất rắn]].
: b) Lưới tản nhiệt đặt dưới cốc thủy tinh khi đun giúp [[nhiệt phân bố đều, tránh vỡ cốc|đun nhanh gấp đôi|cốc đẹp hơn]].
: c) Hai đèn LED mắc song song ngược cực nối với cuộn dây giúp nhận biết [[dòng điện cảm ứng đổi chiều|nhiệt độ của cuộn dây|khối lượng cuộn dây]].
: d) Điện kế có vạch 0 ở giữa thang đo, dùng để [[phát hiện dòng điện cảm ứng|đo khối lượng|đo góc khúc xạ]].
: e) Đồng hồ đo điện đa năng có thể đo [[hiệu điện thế, cường độ dòng điện, điện trở|khối lượng, thể tích|nhiệt độ sôi]].
@ Hoạt động 3. Hóa chất
Xếp các hóa chất thường dùng trong phòng thí nghiệm lớp 9.
% Kim loại | Acid | Base | Muối | Chất hữu cơ
* `Na`, `Fe`, `Cu` :: Kim loại
* `HCl`, `H2SO4` :: Acid
* `NaOH` :: Base
* `CuSO4`, `CaCO3` :: Muối
* `C2H5OH`, `CH3COOH` :: Chất hữu cơ
! hóa chất phải đựng trong lọ kín, có nhãn ghi tên, công thức, nồng độ. Không dùng hóa chất mất nhãn.
@ Hoạt động 4. Cấu trúc bài báo cáo khoa học
% Giới thiệu | Phương pháp | Kết quả | Kết luận
* Nêu lí do, mục đích, câu hỏi nghiên cứu :: Giới thiệu
* Nêu dụng cụ, hóa chất, các bước thí nghiệm :: Phương pháp
* Trình bày số liệu bằng bảng, biểu đồ :: Kết quả
* Khẳng định giả thuyết đúng hay sai, đề xuất :: Kết luận
! báo cáo thường gồm: tiêu đề, tóm tắt, giới thiệu, phương pháp, kết quả, thảo luận, kết luận, tài liệu tham khảo, phụ lục (nếu có).
@@ II. Luyện tập
@ Bài 1. An toàn: nên hay không nên?
% Nên | Không nên
* Đeo kính bảo hộ khi làm với acid :: Nên
* Nếm thử hóa chất để nhận biết :: Không nên
* Đổ từ từ acid đặc vào nước và khuấy đều :: Nên
* Đổ hóa chất thừa trở lại lọ gốc :: Không nên
* Nhìn trực tiếp vào chùm tia laser :: Không nên
@ Bài 2. Sắp xếp các bước thuyết trình
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Chọn vấn đề, xác định người nghe :: Bước 1
* Thu thập thông tin, xử lí số liệu, lập dàn ý :: Bước 2
* Thiết kế bài trình chiếu hoặc poster, tập nói thử :: Bước 3
* Trình bày và trả lời câu hỏi :: Bước 4
@@ III. Vận dụng
@w Bài 3. Viết dàn ý
Lập dàn ý bài thuyết trình 5 phút về chủ đề "Ảnh hưởng của ánh sáng đến sự nảy mầm của hạt đậu".
> Mở đầu: vì sao chọn đề tài, câu hỏi nghiên cứu. Phương pháp: hai cốc hạt như nhau, một cốc để nơi sáng, một cốc nơi tối, cùng lượng nước. Kết quả: bảng số hạt nảy mầm, chiều cao mầm mỗi ngày, biểu đồ. Thảo luận: giải thích sự khác nhau. Kết luận và lời cảm ơn, trả lời câu hỏi.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dụng cụ dùng để tách hai chất lỏng không tan vào nhau là
= phễu chiết
- ống đong
- bát sứ
- nhiệt kế
> Chất lỏng nặng hơn ở dưới được mở khóa cho chảy ra trước.
? Để khảo sát hiện tượng khúc xạ ánh sáng, ta dùng
= đèn tạo tia sáng, bản bán trụ, bảng chia độ
- ampe kế, biến trở, pin
- kính hiển vi, tiêu bản
- phễu chiết, bình cầu
> Bảng chia độ giúp đo góc tới, góc khúc xạ.
? Dụng cụ nào dùng quan sát nhiễm sắc thể?
= Kính hiển vi
- Kính lúp
- Lăng kính
- Kính mát
> NST rất nhỏ, cần độ phóng đại lớn.
? Đồng hồ đo điện đa năng <b>không</b> đo được
= khối lượng
- hiệu điện thế
- cường độ dòng điện
- điện trở
> Khối lượng đo bằng cân.
? Bình cầu thường dùng để
= chứa chất lỏng khi đun hoặc thực hiện phản ứng
- đo thể tích chính xác
- cân hóa chất
- nghiền chất rắn
> Hình cầu giúp nhiệt phân bố đều.
? Khi pha loãng sulfuric acid đặc, phải
= rót từ từ acid vào nước, khuấy đều
- rót nhanh nước vào acid
- rót từ từ nước vào acid
- đổ cùng lúc hai chất rồi lắc mạnh
> Nếu đổ nước vào acid, nước sôi đột ngột làm bắn acid.
? Kim loại sodium (Na) được bảo quản bằng cách
= ngâm trong dầu hỏa
- ngâm trong nước
- để ngoài không khí
- ngâm trong dung dịch acid
> Na phản ứng mạnh với nước và oxygen trong không khí.
? Hóa chất nào dễ cháy, phải để xa ngọn lửa?
= Ethylic alcohol
- Nước cất
- Muối ăn
- Calcium carbonate
> Cồn dễ bay hơi và bắt cháy.
? Khi muốn ngửi một khí, ta nên
= để xa và dùng tay phẩy nhẹ hơi về phía mũi
- đưa mũi sát miệng ống nghiệm
- hít thật sâu
- thử nếm
> Tránh hít phải lượng lớn khí độc.
? Phần nào của bài báo cáo nêu các bước thí nghiệm?
= Phương pháp
- Tóm tắt
- Kết luận
- Tài liệu tham khảo
> Giúp người khác có thể làm lại thí nghiệm.
? Phần "Kết quả" trong báo cáo thường có
= bảng số liệu, biểu đồ, hình ảnh
- lời cảm ơn
- danh sách sách đã đọc
- lí do chọn đề tài
> Trình bày khách quan các số liệu thu được.
? Phần "Tài liệu tham khảo" nhằm
= ghi nguồn thông tin đã sử dụng
- nêu kết quả thí nghiệm
- trình bày ý kiến cá nhân
- kể tên các bạn trong lớp
> Tôn trọng bản quyền và giúp kiểm chứng.
? Loại biểu đồ thích hợp nhất để biểu diễn sự thay đổi nhiệt độ theo thời gian là
= biểu đồ đường
- biểu đồ hình tròn
- biểu đồ tranh
- sơ đồ cây
> Biểu đồ đường thể hiện rõ xu hướng.
? Khi thuyết trình, nên
= nói rõ ràng, nhìn người nghe, đúng thời gian
- đọc nguyên văn mọi chữ trên slide
- quay lưng lại người nghe
- nói thật nhanh cho xong
> Giúp người nghe theo dõi và tương tác.
? Nếu acid loãng bắn vào da, việc đầu tiên cần làm là
= rửa ngay bằng nhiều nước sạch
- lau bằng giấy khô rồi bỏ qua
- đổ sodium hydroxide lên
- băng kín lại ngay
> Rửa dưới vòi nước nhiều phút rồi báo giáo viên.
?ds Xét việc sử dụng dụng cụ.
+ Chọn thang đo phù hợp trước khi đo bằng đồng hồ đa năng. > Tránh hỏng đồng hồ.
- Có thể đun trực tiếp cốc thủy tinh trên ngọn lửa mà không cần lưới. > Cốc dễ nứt vỡ vì nóng không đều.
+ Thấu kính cần lau bằng khăn mềm. > Tránh xước.
- Có thể nhìn thẳng vào đèn laser để kiểm tra đèn sáng chưa. > Gây hại võng mạc.
?ds Xét hóa chất.
+ Nhãn lọ cần ghi tên, công thức, nồng độ. > Tránh dùng nhầm.
- Hóa chất mất nhãn có thể dùng theo phỏng đoán. > Rất nguy hiểm, phải báo giáo viên.
+ Chất rắn được lấy bằng thìa. > Không dùng tay.
+ Kí hiệu ngọn lửa trên nhãn cho biết chất dễ cháy. > Biển cảnh báo.
?ds Xét bài báo cáo khoa học.
+ Tiêu đề cần ngắn gọn, nêu rõ vấn đề. > Người đọc biết ngay nội dung.
- Có thể sửa số liệu cho khớp giả thuyết. > Vi phạm trung thực khoa học.
+ Phần thảo luận giải thích kết quả và nêu hạn chế. > Giúp cải tiến nghiên cứu.
- Không cần ghi nguồn hình ảnh lấy từ mạng. > Phải ghi nguồn.
?tl Nêu cấu trúc của một bài báo cáo về vấn đề khoa học.
> Tiêu đề; tóm tắt; giới thiệu (lí do, mục đích, câu hỏi); phương pháp (dụng cụ, hóa chất, các bước); kết quả (bảng, biểu đồ); thảo luận; kết luận; tài liệu tham khảo; phụ lục nếu có.
?tl Kể tên và công dụng của ba dụng cụ dùng trong phần Ánh sáng và hai dụng cụ dùng trong phần Điện từ.
> Ánh sáng: đèn tạo tia sáng hẹp; bản bán trụ và bảng chia độ để đo góc; thấu kính, màn chắn, giá quang học để quan sát ảnh.<br>Điện từ: cuộn dây có đèn LED để phát hiện dòng điện cảm ứng; đồng hồ đo điện đa năng để đo U, I, R.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Bạn Nam muốn tách dầu ăn ra khỏi nước. Bạn nên dùng
= phễu chiết
- giấy lọc
- nam châm
- bát sứ và đèn cồn
> Dầu không tan, nhẹ hơn nước nên nổi lên trên.
? Hai đèn LED mắc song song ngược cực vào hai đầu cuộn dây lần lượt sáng khi đưa nam châm vào và rút ra. Điều này cho biết
= dòng điện trong cuộn dây đổi chiều
- dòng điện chạy một chiều không đổi
- đèn LED bị hỏng
- cuộn dây nóng lên
> Mỗi LED chỉ cho dòng điện đi theo một chiều.
? Một chai hóa chất có biểu tượng hình bàn tay và kim loại bị chất lỏng ăn mòn. Chất đó
= có tính ăn mòn
- dễ cháy
- dễ nổ
- phóng xạ
> Cần đeo găng, kính khi dùng.
? Muốn đo góc khúc xạ chính xác hơn, học sinh nên
= đo nhiều lần rồi lấy giá trị trung bình
- đo một lần thật nhanh
- đoán góc bằng mắt
- chỉ ghi kết quả giống sách
> Giảm sai số ngẫu nhiên.
? Trong khảo sát ảnh hưởng của nhiệt độ đến tốc độ tan của đường, yếu tố cần thay đổi là
= nhiệt độ nước
- khối lượng đường
- thể tích nước
- loại đường
> Các yếu tố khác phải giữ nguyên.
? Phần tóm tắt của báo cáo nên
= ngắn gọn, nêu mục đích, cách làm, kết quả chính
- dài hơn phần kết quả
- chép lại toàn bộ số liệu
- chỉ gồm các hình ảnh minh họa
> Giúp người đọc nắm nhanh nội dung.
? Để so sánh tỉ lệ phần trăm các loại rác thải của một trường, biểu đồ phù hợp nhất là
= biểu đồ hình tròn
- biểu đồ đường
- bảng cửu chương
- đồ thị tọa độ thời gian
> Biểu đồ tròn thể hiện tỉ lệ các phần trong tổng thể.
? Một slide thuyết trình tốt nên
= ít chữ, hình rõ, một ý chính
- chép hết bài báo cáo lên slide
- dùng thật nhiều hiệu ứng động
- dùng chữ nhỏ để chứa nhiều thông tin
> Người nghe dễ theo dõi.
? Ba bạn đo cùng một hiệu điện thế được 2,9 V; 3,0 V; 3,1 V. Giá trị trung bình là
= 3,0 V
- 2,9 V
- 3,1 V
- 9,0 V
> (2,9 + 3,0 + 3,1) : 3 = 3,0.
? Cần lấy 50 mL dung dịch, dụng cụ phù hợp nhất là
= ống đong 50 mL hoặc 100 mL
- cốc 1 000 mL
- ống nhỏ giọt
- thìa nhựa
> Chọn dụng cụ có giới hạn đo gần thể tích cần lấy.
? Khi cháy cồn lan ra bàn thí nghiệm, nên
= dùng khăn ướt hoặc cát phủ kín đám cháy
- thổi mạnh vào đám cháy
- tạt thật nhiều cồn vào
- chạy thật nhanh quanh bàn
> Ngăn đám cháy tiếp xúc oxygen.
? Muốn quan sát rõ NST, sau khi tìm được tế bào ở vật kính 10x ta
= chuyển sang vật kính 40x và chỉnh ốc vi cấp
- tháo thị kính ra
- tắt đèn kính hiển vi
- nâng tiêu bản khỏi bàn kính
> Quan sát từ độ phóng đại nhỏ đến lớn.
?ds Nhóm An nghiên cứu "Muối làm đá tan nhanh hơn không?". Cốc 1: 50 g đá; cốc 2: 50 g đá và 5 g muối.
+ Cốc 1 là mẫu đối chứng. > Không có muối.
+ Hai cốc cần đặt ở cùng nhiệt độ phòng. > Chỉ khác nhau ở muối.
- Nên dùng lượng đá khác nhau ở hai cốc. > Lượng đá phải bằng nhau.
+ Nên ghi thời gian đá tan hết ở mỗi cốc. > Là số liệu để so sánh.
?ds Xét buổi thuyết trình của một nhóm có 5 phút.
+ Nên phân công người nói, người điều khiển máy chiếu. > Phối hợp nhịp nhàng.
- Nên chuẩn bị 60 slide. > Quá nhiều so với thời gian.
+ Nên tập trước và bấm giờ. > Đảm bảo thời lượng.
- Không trả lời được câu hỏi thì nên bịa câu trả lời. > Nên thành thật và hứa tìm hiểu thêm.
?so Kính hiển vi có thị kính 10x và vật kính 40x. Độ phóng đại là bao nhiêu lần? | 400 | lần
> 10 · 40 = 400.
?so Hạt đậu: gieo 40 hạt, nảy mầm 34 hạt. Tính tỉ lệ nảy mầm. | 85 | %
> 34 : 40 = 0,85 = 85%.
?so Đo thời gian đá tan ba lần: 12 phút, 14 phút, 13 phút. Tính giá trị trung bình. | 13 | phút
> (12 + 14 + 13) : 3 = 13.
?tl Nêu cách chuẩn bị một bài thuyết trình khoa học hiệu quả.
> Xác định mục tiêu, người nghe, thời gian; chọn ý chính, lập dàn ý; chọn số liệu, hình ảnh đáng tin cậy, ghi nguồn; thiết kế slide hoặc poster ngắn gọn; tập trình bày, bấm giờ; dự đoán câu hỏi và chuẩn bị câu trả lời.
?tl Phòng thí nghiệm có ba lọ mất nhãn đựng dung dịch `HCl`, `NaOH`, `NaCl`. Nêu cách nhận biết an toàn bằng một loại thuốc thử.
> Trích mỗi lọ một ít làm mẫu thử, dùng quỳ tím: quỳ chuyển đỏ là `HCl`, chuyển xanh là `NaOH`, không đổi màu là `NaCl`. Dán nhãn lại. Không ngửi, không nếm.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một bạn kết luận "ánh sáng đỏ giúp cây cao hơn" chỉ từ hai cây đậu, mỗi loại ánh sáng một cây. Hạn chế lớn nhất là
= số cây quá ít nên kết quả có thể do ngẫu nhiên
- cây đậu không cần ánh sáng
- đo chiều cao không thể dùng thước
- không được dùng đèn màu cho cây
> Cần nhiều cây mỗi nhóm và lặp lại thí nghiệm.
? Trong biểu đồ cột so sánh 50 và 52, trục đứng bắt đầu từ 49. Cách vẽ này
= làm người xem tưởng sự chênh lệch rất lớn
- giúp số liệu chính xác hơn
- làm sai số giảm đi
- là cách duy nhất đúng
> Cột 52 cao gấp 3 lần cột 50 dù chỉ hơn 4%. Cần ghi rõ trục bắt đầu từ đâu.
? Nguồn thông tin nào đáng tin cậy nhất cho báo cáo khoa học?
= Bài báo khoa học hoặc trang web của cơ quan nhà nước
- Bài đăng ẩn danh trên mạng xã hội
- Lời đồn của hàng xóm
- Quảng cáo sản phẩm
> Được kiểm duyệt, có tác giả và số liệu rõ ràng.
? Khi dùng ampe kế đo dòng điện chưa biết độ lớn, nên bắt đầu ở
= thang đo lớn nhất
- thang đo nhỏ nhất
- thang đo điện trở
- bất kì thang đo nào
> Tránh quá giới hạn đo làm hỏng dụng cụ, rồi giảm dần thang.
?ds Kết quả thí nghiệm về độ cao cây đậu (cm) sau 10 ngày.{{bang("Lượng nước mỗi ngày (mL) | 5 | 10 | 20 | 40;;Chiều cao trung bình (cm) | 8 | 15 | 21 | 12")}}
+ Trong các mức đã thử, 20 mL cho cây cao nhất. > 21 cm.
- Càng tưới nhiều nước, cây càng cao. > Ở 40 mL cây thấp hơn.
+ Tưới quá nhiều có thể làm rễ thiếu oxygen. > Giải thích cho mức 40 mL.
+ Muốn tìm mức tối ưu chính xác hơn, nên thử thêm 15, 25, 30 mL. > Thu hẹp khoảng quanh 20 mL.
?so Một phép đo cho kết quả 24,5 cm, giá trị đúng là 25 cm. Sai lệch bằng bao nhiêu phần trăm giá trị đúng? | 2 | %
> (25 − 24,5) : 25 = 0,02 = 2%.
?tl Thiết kế thí nghiệm trả lời câu hỏi: "Nhiệt độ nước có ảnh hưởng đến tốc độ tan của viên sủi không?"
> Giả thuyết: nước càng nóng viên sủi tan càng nhanh.<br>Chuẩn bị: 9 viên sủi cùng loại, cốc, nước 10 °C, 30 °C, 50 °C, nhiệt kế, đồng hồ.<br>Tiến hành: mỗi cốc 200 mL nước, thả một viên, đo thời gian tan hết; mỗi nhiệt độ làm 3 lần, lấy trung bình.<br>Giữ nguyên: thể tích nước, loại viên, không khuấy. Lập bảng, vẽ biểu đồ, kết luận.
?tl Một bài báo mạng viết: "Uống nước chanh buổi sáng chữa khỏi ung thư". Là người học khoa học, em kiểm tra thông tin này thế nào?
> Xem tác giả, nguồn gốc, ngày đăng; tìm nghiên cứu gốc, số người tham gia, có nhóm đối chứng không; so sánh với thông tin từ Bộ Y tế, bệnh viện, tổ chức y tế; xem bài có nhằm bán hàng không. Không có bằng chứng thì không tin, không chia sẻ, khuyên người bệnh theo chỉ định bác sĩ.
""")
