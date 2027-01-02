from thpt import bai
B = bai("sinh10", 26, "Thực hành: Điều tra một số bệnh do virus và tuyên truyền phòng chống bệnh", "📋", """
📋 | Lập kế hoạch điều tra | Mục tiêu, đối tượng, phiếu hỏi
📊 | Xử lí số liệu | Tính tỉ lệ mắc, vẽ bảng, biểu đồ
🦟 | Vật trung gian | Tìm điểm yếu để cắt đường lây
📣 | Tuyên truyền | Tờ rơi, thông điệp đúng khoa học
""", r"""
@@ I. Chuẩn bị điều tra
@ Hoạt động 1. Sắp xếp các bước điều tra
: Bước 1: [[chọn bệnh và xác định mục tiêu điều tra|viết báo cáo|làm tờ rơi]].
: Bước 2: [[lập phiếu hỏi, phân công nhóm|báo cáo trước lớp|viết kết luận]].
: Bước 3: [[thu thập thông tin từ người dân, trạm y tế, sách báo|viết kết luận|thiết kế tờ rơi]].
: Bước 4: [[xử lí số liệu, viết báo cáo|chọn bệnh điều tra|lập phiếu hỏi]].
: Bước 5: [[tuyên truyền bằng tờ rơi, bài trình bày|lập phiếu hỏi|chọn bệnh điều tra]].
@ Hoạt động 2. Thông tin cần có về mỗi bệnh
% Tác nhân | Đường lây | Triệu chứng | Cách phòng
* Virus Dengue :: Tác nhân
* Muỗi vằn đốt người bệnh rồi đốt người lành :: Đường lây
* Sốt cao đột ngột, đau đầu, chấm xuất huyết dưới da :: Triệu chứng
* Ngủ màn, đậy kín dụng cụ chứa nước, diệt lăng quăng :: Cách phòng
! bốn nhóm thông tin này là khung của bản báo cáo.
@ Hoạt động 3. Nguồn thông tin nào đáng tin?
% Đáng tin | Cần kiểm chứng
* Trang web của Bộ Y tế, Tổ chức Y tế Thế giới :: Đáng tin
* Số liệu của trạm y tế phường :: Đáng tin
* Bài đăng trên mạng xã hội không ghi nguồn :: Cần kiểm chứng
* Lời kể của người bán thuốc gia truyền trên mạng :: Cần kiểm chứng
@@ II. Phân tích và báo cáo
@ Bài 1. Ghép bệnh với đường lây
% Giọt bắn, tiếp xúc | Muỗi truyền | Động vật cắn | Máu, mẹ sang con, tình dục | Đường tiêu hóa, tiếp xúc
* COVID-19, cúm, sởi :: Giọt bắn, tiếp xúc
* Sốt xuất huyết, viêm não Nhật Bản :: Muỗi truyền
* Bệnh dại :: Động vật cắn
* Viêm gan B, HIV/AIDS :: Máu, mẹ sang con, tình dục
* Tay chân miệng :: Đường tiêu hóa, tiếp xúc
@ Bài 2. Đọc số liệu
Kết quả điều tra sốt xuất huyết ở hai khu phố (số liệu giả định).{{bang("Khu phố | Số hộ | Số hộ có lăng quăng | Số hộ có người mắc;;A | 50 | 20 | 10;;B | 80 | 8 | 4")}}
: a) Tỉ lệ hộ có lăng quăng ở khu A là [[40%|20%|25%]], ở khu B là [[10%|8%|80%]].
: b) Tỉ lệ hộ có người mắc ở khu A là [[20%|10%|40%]], ở khu B là [[5%|4%|10%]].
: c) Nhận xét: nơi có nhiều lăng quăng thì tỉ lệ mắc bệnh [[cao hơn|thấp hơn|như nhau]].
! so sánh hai nhóm khác cỡ phải dùng tỉ lệ phần trăm, không dùng số tuyệt đối.
@w Bài 3. Viết một câu hỏi trong phiếu điều tra
Soạn 4 câu hỏi để điều tra hiểu biết của người dân về phòng chống sốt xuất huyết.
> Ví dụ: (1) Theo ông/bà, sốt xuất huyết lây qua đường nào? (2) Gia đình có thường xuyên lật úp, đậy kín dụng cụ chứa nước không? Mấy lần mỗi tuần? (3) Trong 12 tháng qua nhà có ai mắc sốt xuất huyết không? (4) Khi sốt cao 2 ngày chưa hạ, ông/bà sẽ làm gì?
@@ III. Tuyên truyền
@w Bài 4. Thiết kế nội dung tờ rơi
Viết nội dung tờ rơi phòng chống một bệnh do virus (tên bệnh, nguyên nhân, dấu hiệu, cách phòng, khi nào đến bệnh viện).
> Ví dụ bệnh tay chân miệng. Nguyên nhân: enterovirus, lây qua tiếp xúc dịch tiết, đồ chơi. Dấu hiệu: sốt, loét miệng, bóng nước ở tay, chân, mông. Phòng: rửa tay xà phòng, lau đồ chơi bằng dung dịch khử khuẩn, cho trẻ bệnh nghỉ học 10 ngày. Đến viện ngay khi trẻ sốt cao khó hạ, giật mình nhiều, run tay chân.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 20
? Việc cần làm đầu tiên khi điều tra một bệnh do virus ở địa phương là
= xác định bệnh và mục tiêu điều tra
- viết báo cáo kết quả
- phát tờ rơi cho người dân
- tính tỉ lệ người mắc bệnh
> Có mục tiêu rõ mới biết cần thu thập thông tin gì.
? Nguồn nào cung cấp số liệu bệnh tật ở địa phương đáng tin cậy nhất?
= Trạm y tế, trung tâm kiểm soát bệnh tật
- Bình luận trên mạng xã hội
- Quảng cáo thuốc gia truyền
- Tin nhắn chuyển tiếp không rõ nguồn
> Đây là cơ quan theo dõi, thống kê dịch bệnh.
? Bệnh sốt xuất huyết được phòng hiệu quả nhất bằng
= diệt muỗi, diệt lăng quăng
- uống kháng sinh định kì
- ăn chín, uống sôi
- tránh ăn thịt gia cầm
> Cắt đứt vật trung gian truyền bệnh.
? Bệnh tay chân miệng thường gặp nhất ở
= trẻ nhỏ dưới 5 tuổi
- người già trên 70 tuổi
- phụ nữ mang thai
- nam giới trung niên
> Trẻ nhỏ hay đưa tay, đồ chơi vào miệng, miễn dịch chưa hoàn thiện.
? Vật trung gian truyền bệnh vàng lùn, lùn xoắn lá ở lúa là
= rầy nâu
- ốc bươu vàng
- chuột đồng
- bọ xít
> Rầy nâu chích hút cây bệnh rồi truyền virus sang cây khỏe.
? Bệnh nào sau đây ở vật nuôi do virus gây ra?
= Dịch tả lợn châu Phi
- Tụ huyết trùng
- Đóng dấu lợn
- Bệnh ghẻ
> Tụ huyết trùng, đóng dấu lợn do vi khuẩn; ghẻ do kí sinh trùng.
? Trong phiếu điều tra, câu hỏi tốt cần
= ngắn gọn, rõ ràng, không gợi ý sẵn câu trả lời
- thật dài và dùng nhiều thuật ngữ khó
- chỉ hỏi về thông tin riêng tư
- có một đáp án đúng duy nhất được in đậm
> Giúp người trả lời hiểu đúng và trả lời khách quan.
? Trong báo cáo điều tra bệnh, phần nào nêu đề xuất cách phòng chống phù hợp địa phương?
= Kết luận và kiến nghị
- Tên đề tài
- Danh sách nhóm
- Tài liệu tham khảo
> Đề xuất phải dựa trên kết quả đã điều tra.
? Khi dọn lăng quăng, cần ưu tiên nơi nào?
= Chậu cây, lốp xe, lon đựng nước mưa đọng
- Nước đang chảy ở kênh, rạch
- Nước sôi trong ấm
- Nước biển ven bờ
> Muỗi vằn đẻ trứng ở nơi nước sạch đọng, quanh nhà.
? Khi phỏng vấn người bệnh, học sinh cần
= xin phép, giữ bí mật thông tin cá nhân và đeo khẩu trang
- chụp ảnh đăng lên mạng xã hội
- ghi rõ họ tên người bệnh trong tờ rơi
- khuyên họ ngừng uống thuốc
> Đảm bảo đạo đức nghiên cứu và an toàn cho bản thân.
?ds Xét kế hoạch điều tra bệnh sốt xuất huyết ở khu phố.
+ Cần khảo sát cả nơi sinh sản của muỗi. > Muỗi là vật trung gian truyền bệnh.
+ Nên phân công rõ nhiệm vụ cho từng thành viên. > Công việc đúng tiến độ.
- Chỉ cần hỏi một gia đình là kết luận được cho cả khu phố. > Mẫu quá nhỏ, không đại diện.
- Có thể tự thêm số liệu nếu còn thiếu. > Số liệu phải trung thực.
?ds Xét nội dung tuyên truyền.
+ "Sốt cao trên 2 ngày, hãy đến cơ sở y tế." > Giúp phát hiện sớm biến chứng.
- "Uống kháng sinh để phòng cúm." > Kháng sinh không có tác dụng với virus.
+ "Rửa tay bằng xà phòng trước khi ăn." > Giảm lây nhiều bệnh.
- "Người nhiễm HIV cần được cách li khỏi lớp học." > HIV không lây qua sinh hoạt thông thường; đây là kì thị.
?tl Nêu các bước điều tra một bệnh do virus ở địa phương em.
> Chọn bệnh, nêu mục tiêu → tìm hiểu lí thuyết về bệnh → lập phiếu điều tra, chọn đối tượng, phân công → thu thập thông tin (phỏng vấn, trạm y tế, quan sát thực địa) → xử lí số liệu, lập bảng, biểu đồ → viết báo cáo, kết luận, kiến nghị → làm tờ rơi, tuyên truyền.
?tl Nêu tên virus hoặc tác nhân, đường lây, cách phòng của bệnh cúm, sốt xuất huyết, bệnh dại.
> Cúm: virus cúm; giọt bắn, tiếp xúc; vaccine, khẩu trang, rửa tay. Sốt xuất huyết: virus Dengue; muỗi vằn đốt; diệt muỗi, lăng quăng, ngủ màn. Dại: virus dại; vết cắn, liếm của chó, mèo bệnh; tiêm phòng cho chó mèo, rọ mõm, tiêm vaccine ngay khi bị cắn.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Lớp 10A có 40 học sinh, 6 em mắc cúm; lớp 10B có 45 học sinh, 6 em mắc cúm. Nhận xét đúng là
= tỉ lệ mắc cúm ở lớp 10A cao hơn lớp 10B
- tỉ lệ mắc cúm ở hai lớp bằng nhau
- tỉ lệ mắc cúm ở lớp 10B cao hơn lớp 10A
- không thể so sánh được hai lớp
> 6/40 = 15%; 6/45 ≈ 13,3%.
? Muốn biểu diễn số ca sốt xuất huyết của từng tháng trong năm để thấy xu hướng, nên dùng
= biểu đồ đường
- biểu đồ hình quạt
- sơ đồ tư duy
- bảng phân loại loài
> Biểu đồ đường thể hiện rõ sự thay đổi theo thời gian.
? Ở miền Nam, số ca sốt xuất huyết thường tăng vào mùa mưa vì
= có nhiều nơi nước đọng cho muỗi vằn đẻ trứng
- virus Dengue sống tự do trong nước mưa
- nước mưa làm giảm số lượng hồng cầu
- người dân uống nhiều nước mưa hơn
> Mật độ muỗi tăng nên khả năng lây truyền tăng.
? Nhóm học sinh thả cá bảy màu vào bể nước trong khu phố. Cơ sở khoa học là
= cá ăn lăng quăng, làm giảm số lượng muỗi trưởng thành
- cá ăn virus Dengue trong nước
- cá tiết chất xua đuổi muỗi trưởng thành
- cá làm nước bể nóng lên
> Đây là biện pháp sinh học.
? Nếu một điều tra cho thấy 80% người mắc cúm chưa tiêm vaccine, để kết luận về hiệu quả của vaccine cần biết thêm
= tỉ lệ người đã tiêm vaccine trong cả cộng đồng
- màu sắc của lọ vaccine
- tên của từng người bệnh
- số lượng bệnh viện trong vùng
> Nếu cả cộng đồng có 80% chưa tiêm thì số liệu này chưa chứng tỏ gì.
? Bệnh khảm lá sắn (khoai mì) ở Việt Nam lây do bọ phấn trắng và hom giống nhiễm bệnh. Biện pháp quan trọng nhất trước khi trồng là
= chọn hom giống sạch bệnh, giống kháng bệnh
- bón nhiều phân đạm cho hom giống
- ngâm hom giống trong kháng sinh
- trồng với mật độ thật dày
> Hom giống nhiễm virus sẽ truyền bệnh theo hàng dọc.
? Một tờ rơi ghi: "Virus Dengue lây trực tiếp từ người sang người qua nói chuyện." Cần sửa thành
= "Virus Dengue lây qua vết đốt của muỗi vằn mang virus."
- "Virus Dengue lây qua ăn uống chung."
- "Virus Dengue lây qua không khí khi hắt hơi."
- "Virus Dengue không lây dưới bất kì hình thức nào."
> Sốt xuất huyết không lây qua tiếp xúc thông thường.
? Bệnh nào sau đây do virus gây ra và đã có vaccine phòng?
= Ung thư cổ tử cung do HPV
- Lao phổi
- Tả
- Sốt rét
> Lao, tả do vi khuẩn; sốt rét do kí sinh trùng.
?ds Số ca sốt xuất huyết ở một phường trong 6 tháng (số liệu giả định).{{bang("Tháng | 4 | 5 | 6 | 7 | 8 | 9;;Số ca | 5 | 8 | 20 | 45 | 40 | 30")}}
+ Tháng 7 có số ca cao nhất. > 45 ca.
+ Từ tháng 5 đến tháng 6 số ca tăng 2,5 lần. > 20 : 8 = 2,5.
- Tổng số ca trong 6 tháng là 158. > 5 + 8 + 20 + 45 + 40 + 30 = 148.
+ Nên tổ chức diệt lăng quăng mạnh từ tháng 4, tháng 5. > Chủ động trước khi dịch tăng vào mùa mưa.
?so Một phường có 12 000 dân, trong năm có 90 ca sốt xuất huyết. Tính số ca trên 100 000 dân. | 750 | ca
> 90 : 12 000 · 100 000 = 750.
?so Điều tra 120 hộ, 78 hộ trả lời đúng về đường lây của bệnh. Tỉ lệ trả lời đúng là bao nhiêu phần trăm? | 65 | %
> 78 : 120 · 100% = 65%.
?tl Phân tích số liệu: trước tuyên truyền, 30 trong 100 hộ có lăng quăng; sau một tháng còn 12 trong 100 hộ. Rút ra kết luận và nêu điều cần làm tiếp.
> Tỉ lệ hộ có lăng quăng giảm từ 30% còn 12%, giảm 18 điểm phần trăm (giảm 60% so với ban đầu), cho thấy tuyên truyền có hiệu quả. Cần tiếp tục kiểm tra hằng tuần, tập trung 12 hộ còn lại, theo dõi cả yếu tố thời tiết để kết luận chắc hơn.
?tl Vì sao cần điều tra cả vật trung gian và ổ chứa khi tìm hiểu một bệnh do virus?
> Biết vật trung gian, ổ chứa và tập tính của chúng giúp tìm điểm yếu để cắt đường lây, ví dụ diệt lăng quăng ngăn sốt xuất huyết, tiêm phòng chó ngăn bệnh dại. Nếu chỉ chữa người bệnh mà không xử lí vật trung gian thì bệnh tiếp tục lây.
# nc | Bài tập vận dụng | Nâng cao | 20
? Một bệnh mới xuất hiện, mỗi người bệnh lây cho trung bình 2 người. Để dịch giảm dần, cần làm cho trung bình mỗi người bệnh lây cho
= ít hơn 1 người
- đúng 2 người
- đúng 1 người
- nhiều hơn 1 người
> Khi hệ số lây nhỏ hơn 1, số ca mới giảm dần qua các thế hệ.
? Hai nhóm điều tra cùng khu phố cho kết quả khác xa nhau. Nguyên nhân KHÔNG hợp lí là
= bệnh do virus thì không điều tra được
- hai nhóm chọn đối tượng phỏng vấn khác nhau
- số người được hỏi quá ít
- câu hỏi của hai nhóm có cách diễn đạt khác nhau
> Cần chọn mẫu ngẫu nhiên, đủ lớn và dùng chung phiếu hỏi.
?ds Khu phố X thử hai biện pháp trong 3 tháng (số liệu giả định): tổ 1 chỉ phun thuốc diệt muỗi, số ca giảm từ 20 còn 14; tổ 2 phun thuốc kết hợp diệt lăng quăng, số ca giảm từ 25 còn 5.
+ Tổ 2 giảm 80% số ca. > (25 − 5) : 25 = 80%.
+ Tổ 1 giảm 30% số ca. > (20 − 14) : 20 = 30%.
- Chỉ phun thuốc diệt muỗi hiệu quả hơn kết hợp hai biện pháp. > 30% thấp hơn 80%.
+ Diệt lăng quăng giúp ngăn thế hệ muỗi mới. > Phun thuốc chỉ diệt muỗi trưởng thành.
?so Một khu có 500 hộ. Chi phí diệt lăng quăng mỗi hộ 20 000 đồng, giúp giảm 40 ca bệnh. Nếu mỗi ca điều trị tốn 1,5 triệu đồng thì địa phương tiết kiệm được bao nhiêu triệu đồng? | 50 | triệu đồng
> Chi phí: 500 · 0,02 = 10 triệu. Tiết kiệm điều trị: 40 · 1,5 = 60 triệu. Lợi: 60 − 10 = 50 triệu đồng.
?tl Lập kế hoạch tuyên truyền phòng bệnh cúm cho trường em trong một tuần.
> Gợi ý: Thứ hai, phát động dưới cờ với số liệu cụ thể. Thứ ba đến thứ năm, dán áp phích rửa tay, che miệng khi ho; phát tờ rơi; hướng dẫn rửa tay 6 bước ở từng lớp. Thứ sáu, thi đố vui. Cuối tuần, khảo sát lại hiểu biết của học sinh, so với trước tuyên truyền, rút kinh nghiệm. Nội dung phải do giáo viên hoặc nhân viên y tế kiểm tra.
?tl Có ý kiến cho rằng nên giấu thông tin dịch bệnh để người dân không hoang mang. Em nhận xét.
> Không đúng. Giấu dịch làm người dân không biết để phòng tránh, dịch lan rộng, khó kiểm soát. Cần thông tin nhanh, chính xác, kèm hướng dẫn phòng bệnh từ cơ quan y tế; không đăng tin chưa kiểm chứng và bảo vệ thông tin cá nhân người bệnh.
""")
