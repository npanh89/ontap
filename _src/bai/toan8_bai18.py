from t8 import doc
KEY, PHIEU, BAI_TAP = doc(18, r"""
== I. Hình thành kiến thức
# c tt Hoạt động 1. Cách thu thập dữ liệu
Chọn cách thu thập: trực tiếp (tự quan sát, làm thí nghiệm, phỏng vấn, lập phiếu hỏi) hay gián tiếp (lấy từ sách báo, internet, tài liệu có sẵn).
- a) Đo chiều cao các bạn trong tổ :: [[Trực tiếp|Gián tiếp]]
- b) Tra dân số các tỉnh trên trang web thống kê :: [[Gián tiếp|Trực tiếp]]
- c) Phát phiếu hỏi về môn thể thao yêu thích :: [[Trực tiếp|Gián tiếp]]
- d) Lấy nhiệt độ từng ngày trong tháng trước từ một bài báo :: [[Gián tiếp|Trực tiếp]]
# c dd Hoạt động 2. Dữ liệu có đại diện không?
Muốn biết thời gian tự học của học sinh <b>toàn trường</b>, cách chọn người để hỏi nào hợp lí?
- a) Chỉ hỏi các bạn đội tuyển học sinh giỏi :: [[Không đại diện|Đại diện]]
- b) Mỗi lớp bốc thăm ngẫu nhiên 5 bạn :: [[Đại diện|Không đại diện]]
- c) Chỉ hỏi các bạn lớp 9 :: [[Không đại diện|Đại diện]]
! Để rút ra kết luận hợp lí, dữ liệu thu được phải có tính <b>đại diện</b> cho toàn bộ đối tượng đang được quan tâm.
# c pl Hoạt động 3. Phân loại dữ liệu
Dữ liệu là số (số liệu) gồm số liệu rời rạc và số liệu liên tục. Dữ liệu không là số có thể sắp thứ tự được hoặc không.
- a) Số anh chị em ruột của mỗi bạn :: [[Số liệu rời rạc|Số liệu liên tục|Không là số, sắp thứ tự được|Không là số, không sắp thứ tự được]]
- b) Cân nặng (kg) của mỗi bạn :: [[Số liệu liên tục|Số liệu rời rạc|Không là số, sắp thứ tự được|Không là số, không sắp thứ tự được]]
- c) Xếp loại: Tốt, Khá, Đạt, Chưa đạt :: [[Không là số, sắp thứ tự được|Không là số, không sắp thứ tự được|Số liệu rời rạc|Số liệu liên tục]]
- d) Màu sắc yêu thích :: [[Không là số, không sắp thứ tự được|Không là số, sắp thứ tự được|Số liệu rời rạc|Số liệu liên tục]]
! Số liệu <b>liên tục</b> có thể nhận mọi giá trị trong một khoảng nào đó (chiều cao, cân nặng, thời gian, nhiệt độ…). Số liệu <b>rời rạc</b> thường là kết quả của phép đếm.
== II. Luyện tập
# c b1 Bài 1. Rời rạc hay liên tục?
Phân loại mỗi số liệu sau.
- a) Số trang sách đọc được mỗi ngày :: [[Rời rạc|Liên tục]]
- b) Thời gian chạy 100 m :: [[Liên tục|Rời rạc]]
- c) Lượng mưa trong tháng (mm) :: [[Liên tục|Rời rạc]]
- d) Số bàn thắng mỗi trận :: [[Rời rạc|Liên tục]]
# v b2 Bài 2. Tìm dữ liệu không hợp lí
Chiều cao (cm) của 8 bạn được ghi lại: 152; 160; 148; 1,55; 157; −150; 163; 149. Giá trị nào không hợp lí? Vì sao, và nên xử lí thế nào?
> Giá trị 1,55 có lẽ ghi theo đơn vị mét, cần đo lại hoặc đổi thành 155 cm sau khi xác nhận.<br>Giá trị −150 không hợp lí vì chiều cao không thể âm, cần đo lại.
# v b3 Bài 3. Nhận xét cách khảo sát
Một siêu thị muốn biết mức độ hài lòng của khách hàng nên chỉ phỏng vấn khách đến vào sáng thứ Hai. Dữ liệu thu được có đại diện không? Đề xuất cách tốt hơn.
> Không đại diện, vì khách đi chợ buổi sáng ngày làm việc có thể khác nhóm khách buổi tối và cuối tuần.<br>Nên chọn ngẫu nhiên khách hàng ở nhiều khung giờ, nhiều ngày trong tuần.
== III. Vận dụng
# v vd Bài 4. Lập kế hoạch khảo sát
Em được giao tìm hiểu phương tiện đến trường của học sinh trong trường. Hãy nêu: dữ liệu cần thu thập, loại dữ liệu, cách thu thập và cách chọn người trả lời.
> Dữ liệu: phương tiện đến trường của từng bạn (đi bộ, xe đạp, xe buýt, người nhà chở…).<br>Loại: dữ liệu không là số, không sắp thứ tự được.<br>Cách thu thập: trực tiếp, bằng phiếu hỏi.<br>Chọn ngẫu nhiên một số bạn ở mọi lớp, hoặc hỏi tất cả nếu trường nhỏ.
""", r"""
== cb 35
? Cách nào là thu thập dữ liệu <b>trực tiếp</b>?
> Đo nhiệt độ nước bằng nhiệt kế | Đọc số liệu trong sách giáo khoa | Tra cứu trên internet | Chép từ một bài báo
= Tự đo đạc, quan sát là thu thập trực tiếp: đo nhiệt độ nước bằng nhiệt kế.
? Cách nào là thu thập dữ liệu <b>gián tiếp</b>?
> Lấy số dân các tỉnh từ niên giám thống kê | Phỏng vấn các bạn trong lớp | Đếm số xe qua cổng trường | Cân từng quả cam
= Dùng nguồn có sẵn là gián tiếp: lấy số dân các tỉnh từ niên giám thống kê.
? Dữ liệu nào là số liệu rời rạc?
> Số học sinh vắng mỗi ngày | Chiều cao của cây | Thời gian làm bài | Khối lượng trứng gà
= Số học sinh vắng mỗi ngày là kết quả của phép đếm.
? Dữ liệu nào là số liệu liên tục?
> Nhiệt độ cơ thể | Số con trong gia đình | Số bài tập đã làm | Số ghế trong phòng
= Nhiệt độ cơ thể có thể nhận mọi giá trị trong một khoảng.
? Dữ liệu nào không phải là số?
> Nhóm máu của các bạn trong lớp | Số đo giày | Điểm kiểm tra | Cân nặng
= Nhóm máu của các bạn trong lớp là A, B, AB, O: không phải số.
? Dữ liệu nào không là số nhưng có thể sắp thứ tự?
> Mức độ hài lòng: kém, bình thường, tốt | Môn học yêu thích | Tên các tỉnh đã đến | Loại nhạc yêu thích
= Mức độ hài lòng: kém, bình thường, tốt sắp được từ thấp đến cao.
? Để biết ý kiến học sinh toàn trường về thực đơn bán trú, nên hỏi
> ngẫu nhiên một số học sinh ở mỗi lớp bán trú | chỉ học sinh một lớp | chỉ các bạn trong ban cán sự | chỉ các bạn nữ
= Cần có tính đại diện: ngẫu nhiên một số học sinh ở mỗi lớp bán trú.
? Khi đo cân nặng của 5 bạn lớp 8 được: 45; 48; 51; 4,7; 50 (kg). Giá trị không hợp lí là
> 4,7 | 45 | 51 | 48
= Học sinh lớp 8 không thể nặng 4,7 kg.
? Màu mắt của người là dữ liệu
> không là số, không sắp thứ tự được | không là số, sắp thứ tự được | số liệu rời rạc | số liệu liên tục
= Các màu không có thứ tự: không là số, không sắp thứ tự được.
? Số điện thoại nhà của các bạn trong lớp nên được coi là
> dữ liệu không dùng để tính toán, chỉ để nhận biết | số liệu liên tục | số liệu dùng để tính trung bình | số đo
= Số điện thoại chỉ để nhận biết, cộng hay lấy trung bình đều vô nghĩa.
? Muốn biết thời gian nước sôi của 1 lít nước trên bếp, cách phù hợp nhất là
> làm thí nghiệm | phỏng vấn các bạn | lập phiếu hỏi | đoán
= Đây là kết quả đo được khi làm thí nghiệm.
? Muốn biết bạn cùng lớp thích đi tham quan ở đâu, cách phù hợp nhất là
> lập phiếu hỏi | làm thí nghiệm | tra từ điển | đo đạc
= Ý kiến cá nhân được thu thập bằng cách lập phiếu hỏi.
? Số liệu “số lần đập của tim trong một phút” là
> số liệu rời rạc | số liệu liên tục | dữ liệu không là số | dữ liệu không sắp thứ tự được
= Đếm số lần nên là số liệu rời rạc.
? Số liệu “quãng đường từ nhà đến trường” là
> số liệu liên tục | số liệu rời rạc | dữ liệu không là số | dữ liệu sắp thứ tự được nhưng không là số
= Độ dài có thể nhận mọi giá trị trong một khoảng: số liệu liên tục.
?? Xét việc thu thập và phân loại dữ liệu.
+ Chiều cao là số liệu liên tục. :: Nhận mọi giá trị trong một khoảng.
- Mọi dữ liệu là số đều là số liệu liên tục. :: Số đếm được là rời rạc.
+ Quan sát và ghi lại là cách thu thập trực tiếp. :: Người thu thập tự lấy dữ liệu.
- Dữ liệu lấy trên internet luôn chính xác. :: Cần chọn nguồn đáng tin cậy và kiểm tra lại.
?? Lớp 8A khảo sát: tên, số anh chị em, chiều cao, môn học yêu thích.
+ “Môn học yêu thích” là dữ liệu không là số. :: Câu trả lời là tên môn học.
+ “Số anh chị em” là số liệu rời rạc. :: Kết quả phép đếm.
- “Chiều cao” là số liệu rời rạc. :: Là số liệu liên tục.
- “Tên” là dữ liệu sắp thứ tự được theo mức độ. :: Tên chỉ dùng để nhận biết.
?= Trong các dữ liệu: cân nặng, số con vật nuôi, màu tóc, nhiệt độ, số quyển vở, thời gian ngủ, có bao nhiêu số liệu liên tục? :: 3
= Cân nặng, nhiệt độ, thời gian ngủ: 3.
?= Trong các dữ liệu: quốc tịch, xếp loại học lực, số chị gái, loại quả yêu thích, số tầng nhà, có bao nhiêu dữ liệu không là số? :: 3
= Quốc tịch, xếp loại học lực, loại quả yêu thích: 3.
?= Trường có 18 lớp, mỗi lớp bốc thăm 4 bạn để hỏi. Có bao nhiêu bạn được hỏi? :: 72
= $18*4=72$.
?= Nhiệt độ buổi trưa các ngày mùa hè ở một nơi được ghi: 33; 35; 3,4; 36; 350; 34 (°C). Có bao nhiêu giá trị không hợp lí? :: 2
= 3,4 và 350 không hợp lí: 2 giá trị.
?! Nêu một ví dụ về mỗi loại: số liệu rời rạc, số liệu liên tục, dữ liệu không là số sắp thứ tự được, dữ liệu không là số không sắp thứ tự được.
= Ví dụ: số quyển sách trên mỗi kệ; chiều dài các cây thước; mức độ yêu thích (không thích, bình thường, thích); tên loài hoa yêu thích.
?! Bạn Nam muốn biết trung bình mỗi ngày học sinh trong trường dùng điện thoại bao lâu nên hỏi 10 bạn thân của mình.<br>a) Nam thu thập trực tiếp hay gián tiếp?<br>b) Dữ liệu có đại diện không? Vì sao?
= a) Trực tiếp.<br>b) Không đại diện, vì nhóm bạn thân thường có thói quen giống nhau, không phản ánh được toàn trường.
?! Cho biết nên dùng cách nào để thu thập: a) số xe máy qua cổng trường từ 6 giờ 30 đến 7 giờ; b) diện tích các châu lục; c) ý kiến của phụ huynh về giờ tan học.
= a) Quan sát trực tiếp và đếm.<br>b) Gián tiếp, tra sách địa lí hoặc trang web tin cậy.<br>c) Trực tiếp, lập phiếu hỏi hoặc phỏng vấn.
== lt 40
? Một trang web đăng câu hỏi “Bạn có dùng internet hằng ngày không?” và 98% trả lời có. Kết luận “98% người dân dùng internet hằng ngày” là
> không hợp lí vì người trả lời đều đang dùng internet | hợp lí vì số người trả lời đông | hợp lí vì tỉ lệ cao | không hợp lí vì phải đạt 100%
= Nhóm trả lời không đại diện cho mọi người dân.
? Câu hỏi khảo sát nào <b>không</b> định hướng người trả lời?
> Bạn thích môn học nào nhất? | Bạn có đồng ý rằng Toán là môn hay nhất không? | Vì sao bạn ghét môn Văn? | Chắc bạn cũng thích bóng đá chứ?
= Câu hỏi cần trung lập: “Bạn thích môn học nào nhất?”.
? Cửa hàng ghi size áo bán ra: S, M, L, XL. Đây là dữ liệu
> không là số, sắp thứ tự được | không là số, không sắp thứ tự được | số liệu rời rạc | số liệu liên tục
= Size áo sắp được từ nhỏ đến lớn: không là số, sắp thứ tự được.
? Tuổi của các bạn được ghi 13, 14, 13… (làm tròn đến năm). Xét đúng bản chất là thời gian đã sống thì tuổi là số liệu
> liên tục | rời rạc | không là số | không sắp thứ tự được
= Thời gian có thể nhận mọi giá trị trong một khoảng nên là liên tục, dù thường ghi bằng số nguyên.
? Để ước lượng số cá trong hồ, nên lấy mẫu
> ở nhiều vị trí khác nhau trong hồ | chỉ ở chỗ cho ăn | chỉ sát bờ | chỉ vào lúc cho ăn
= Lấy mẫu ở nhiều vị trí khác nhau trong hồ thì mẫu mới đại diện.
? Một trường có 400 nam và 600 nữ. Chọn 50 bạn khảo sát theo đúng tỉ lệ nam, nữ thì số bạn nam là
> 20 | 25 | 30 | 40
= $50*\f{400}{1000}=20$.
? Dãy dữ liệu về số bạn mỗi tổ: 9; 10; 8,5; 11. Giá trị 8,5 không hợp lí vì
> số bạn phải là số tự nhiên | quá nhỏ | quá lớn | không cùng đơn vị
= Số đếm phải là số tự nhiên.
? Trong bảng hỏi có các mục: họ tên, ngày sinh, chiều cao, số giờ ngủ, món ăn yêu thích. Mục thích hợp để tính số trung bình là
> chiều cao, số giờ ngủ | họ tên, ngày sinh | món ăn yêu thích | họ tên, món ăn yêu thích
= Chỉ số liệu mới tính được số trung bình: chiều cao, số giờ ngủ.
? Thăm dò ý kiến về việc xây sân bóng ở một khu phố. Cách chọn nào đại diện nhất?
> Bốc thăm ngẫu nhiên một số hộ trong khu phố | Hỏi các thành viên câu lạc bộ bóng đá | Hỏi những người gần khu đất | Hỏi trẻ em ở công viên
= Mỗi hộ có cơ hội như nhau: bốc thăm ngẫu nhiên một số hộ trong khu phố.
? Dữ liệu “thứ tự về đích: nhất, nhì, ba” là dữ liệu
> không là số, sắp thứ tự được | số liệu liên tục | không sắp thứ tự được | số liệu dùng để tính tổng
= Nhất, nhì, ba có thứ tự: không là số, sắp thứ tự được.
?? Một nhà máy kiểm tra chất lượng bóng đèn.
- Nên thắp sáng tất cả bóng đèn đến khi hỏng để biết tuổi thọ. :: Khi đó không còn bóng để bán.
+ Nên chọn ngẫu nhiên một số bóng ở nhiều lô để thử. :: Mẫu có tính đại diện.
+ Tuổi thọ bóng đèn là số liệu liên tục. :: Là thời gian.
- Chỉ cần thử 10 bóng sản xuất đầu tiên. :: Không đại diện cho cả quá trình sản xuất.
?? Bảng điều tra gia đình có: số người, diện tích nhà, loại nhà, mức sống (khó khăn, trung bình, khá).
+ Số người là số liệu rời rạc. :: Phép đếm.
+ Diện tích nhà là số liệu liên tục. :: Phép đo.
+ Mức sống sắp thứ tự được. :: Từ khó khăn đến khá.
- Loại nhà (nhà phố, chung cư, nhà vườn) là số liệu. :: Là dữ liệu không là số.
?= Trường có 240 bạn lớp 6, 200 bạn lớp 7, 200 bạn lớp 8, 160 bạn lớp 9. Chọn 80 bạn theo đúng tỉ lệ các khối. Có bao nhiêu bạn lớp 6? :: 24
= Tổng 800; $80*\f{240}{800}=24$.
?= Khảo sát 40 bạn, 36 phiếu hợp lệ. Tỉ lệ phiếu hợp lệ là bao nhiêu phần trăm? :: 90 :: %
= $36:40=90%$.
?= Người ta bắt 60 con cá, đánh dấu rồi thả lại. Sau đó bắt 50 con thì có 5 con có dấu. Ước lượng số cá trong hồ. :: 600 :: con
= Tỉ lệ có dấu $\f{5}{50}=\f{1}{10}$ nên có khoảng $60*10=600$ con.
?= Bảng ghi số giờ ngủ: 7; 8; 7,5; 26; 9; −1; 8. Bỏ các giá trị không hợp lí, tính trung bình các giá trị còn lại. :: 7,9 :: giờ
= Bỏ 26 và −1: $(7+8+7,5+9+8):5=39,5:5=7,9$.
?! Thiết kế một phiếu hỏi gồm 4 câu về thói quen đọc sách của học sinh, có đủ: một số liệu rời rạc, một số liệu liên tục, một dữ liệu sắp thứ tự được và một dữ liệu không sắp thứ tự được.
= Ví dụ: 1) Tháng trước bạn đọc mấy quyển sách? (rời rạc) 2) Mỗi ngày bạn đọc sách trong bao lâu? (liên tục) 3) Bạn thích đọc sách ở mức nào: không thích, bình thường, thích, rất thích? (sắp thứ tự được) 4) Bạn thích thể loại nào? (không sắp thứ tự được)
?! Nhận xét mỗi cách lấy mẫu để tìm hiểu chiều cao trung bình của học sinh lớp 8 toàn trường: a) đo đội bóng rổ; b) đo các bạn có số thứ tự 5, 15, 25 ở mỗi lớp 8; c) đo các bạn nữ.
= a) Không đại diện, đội bóng rổ thường cao hơn.<br>b) Có thể coi là đại diện, vì số thứ tự trong danh sách không liên quan đến chiều cao và lớp nào cũng có.<br>c) Không đại diện, thiếu các bạn nam.
?! Bạn Hoa hỏi 30 bạn: “Mỗi ngày bạn tập thể dục bao nhiêu phút?”, trong đó có các câu trả lời: 20; 30; “nhiều lắm”; 15; 0; 2000.<br>a) Câu trả lời nào không dùng được?<br>b) Nên sửa câu hỏi thế nào để hạn chế lỗi đó?
= a) “Nhiều lắm” (không phải số) và 2000 (một ngày chỉ có 1440 phút).<br>b) Ghi rõ “Ghi một số từ 0 đến 180 (phút)” hoặc cho chọn một trong các khoảng thời gian có sẵn.
== nc 45
? Khảo sát gửi cho 1000 người, chỉ 80 người trả lời. Điều cần lưu ý nhất là
> nhóm trả lời có thể không đại diện cho cả 1000 người | số 80 là số chẵn | kết quả chắc chắn đúng | phải nhân kết quả với 1000
= Người chịu trả lời có thể khác nhóm không trả lời nên không đại diện.
? Hai cuộc khảo sát cùng chọn ngẫu nhiên trong cùng một trường: cuộc thứ nhất 20 bạn, cuộc thứ hai 200 bạn. Kết quả đáng tin hơn là
> cuộc thứ hai | cuộc thứ nhất | như nhau | không cuộc nào
= Cùng chọn ngẫu nhiên, mẫu lớn hơn phản ánh toàn trường tốt hơn: cuộc thứ hai.
? Một lớp có 24 nam, 16 nữ. Chọn một nhóm đại diện có 9 nam theo đúng tỉ lệ thì số nữ là
> 6 | 7 | 8 | 9
= $9*\f{16}{24}=6$.
? Mã số học sinh gồm 6 chữ số. Lấy trung bình cộng các mã số là việc
> vô nghĩa vì mã số chỉ dùng để nhận biết | hợp lí vì mã số là số | hợp lí khi lớp có số chẵn học sinh | cần thiết để xếp loại
= Mã số không đo hay đếm điều gì nên phép tính đó vô nghĩa.
? Ba xã có 1200, 1800, 3000 hộ. Chọn 120 hộ theo tỉ lệ. Số hộ của xã thứ hai là
> 36 | 24 | 60 | 40
= $120*\f{1800}{6000}=36$.
? Số đo giày (35, 36, 36,5, 37…) là số liệu rời rạc vì
> chỉ nhận một số giá trị tách rời nhau | không thể đo được | luôn là số nguyên | không sắp thứ tự được
= Số đo giày chỉ nhận một số giá trị tách rời nhau, không nhận mọi giá trị trong khoảng.
? Khảo sát ở cổng một phòng tập cho thấy 85% người được hỏi tập thể dục hằng ngày. Muốn kết luận về người dân cả quận thì cần
> chọn ngẫu nhiên người dân ở nhiều nơi trong quận | hỏi thêm người ở phòng tập khác | hỏi lại nhóm người cũ | tăng giá trị 85%
= Người ở phòng tập không đại diện cho quận, nên chọn ngẫu nhiên người dân ở nhiều nơi trong quận.
? Trong 200 phiếu, 15% không hợp lệ, 40% số phiếu hợp lệ chọn phương án A. Số phiếu chọn A là
> 68 | 80 | 30 | 170
= Hợp lệ $200*0,85=170$; $170*0,4=68$.
?? Để tìm hiểu thời gian tự học của 900 học sinh, trường chọn ngẫu nhiên 90 bạn từ danh sách.
+ Mỗi khối lớp đều có cơ hội được chọn. :: Chọn từ danh sách toàn trường.
+ Thời gian tự học là số liệu liên tục. :: Số đo thời gian.
- Trung bình của 90 bạn chắc chắn bằng trung bình của 900 bạn. :: Chỉ là giá trị ước lượng.
+ Nếu 27 bạn tự học trên 2 giờ thì ước lượng toàn trường có khoảng 270 bạn. :: $\f{27}{90}*900=270$.
?? Một bài báo viết: “9 trên 10 người dùng khen sản phẩm X”, số liệu lấy từ 10 người do hãng mời.
- Dữ liệu có tính đại diện cao. :: Người được mời do hãng chọn.
+ Số người được hỏi quá ít. :: Chỉ 10 người.
+ Nên tìm thêm nguồn độc lập để kiểm tra. :: Hãng có lợi ích liên quan.
- Có thể kết luận 90% người dân dùng sản phẩm X. :: Khảo sát chỉ nói về người đã dùng và được mời.
?= Một mẫu 150 người có 60 nam. Muốn bổ sung chỉ nam để nam chiếm 50% mẫu thì cần thêm bao nhiêu người? :: 30
= Số nữ là 90, nam cần 90 nên thêm 30 người.
?= Đánh dấu 80 con chim, lần sau bắt 120 con có 16 con mang dấu. Ước lượng số chim. :: 600
= $80*\f{120}{16}=600$.
?= Khối 8 có 5 lớp sĩ số 40, 42, 38, 40, 40. Chọn 10% học sinh. Có bao nhiêu bạn được chọn? :: 20
= Tổng 200, $200*10%=20$.
?! Một trường có 480 nam và 320 nữ. Ban tổ chức muốn chọn 60 bạn để khảo sát, giữ đúng tỉ lệ nam, nữ.<br>a) Mỗi nhóm chọn bao nhiêu bạn?<br>b) Nêu một cách chọn ngẫu nhiên.
= a) Nam: $60*\f{480}{800}=36$; nữ: $60-36=24$.<br>b) Đánh số danh sách nam từ 1 đến 480 rồi bốc thăm 36 số, danh sách nữ từ 1 đến 320 rồi bốc thăm 24 số.
?! Trong một cuộc khảo sát 50 bạn về số giờ xem tivi mỗi tuần, Minh tính được trung bình 30,2 giờ. Kiểm tra lại, Minh phát hiện ghi nhầm một giá trị 8 thành 800. Tính số trung bình đúng.
= Tổng sai: $30,2*50=1510$. Tổng đúng: $1510-800+8=718$. Trung bình đúng: $718:50=14,36$ (giờ).
?! Hai bạn tìm hiểu “học sinh trường mình đi học bằng gì”. Bạn A đứng ở nhà xe ghi lại 100 bạn gửi xe. Bạn B chọn ngẫu nhiên 100 bạn từ danh sách toàn trường.<br>a) Kết quả của ai đáng tin hơn? Vì sao?<br>b) Kết quả của A lệch theo hướng nào?
= a) Của B, vì mọi học sinh đều có cơ hội được chọn.<br>b) A bỏ sót các bạn đi bộ, đi xe buýt, được đưa đón nên tỉ lệ đi xe đạp, xe điện bị cao hơn thực tế.
?! Một cửa hàng ghi lại số khách mỗi giờ: 12; 15; 14; 150; 13; 16; 14.<br>a) Giá trị nào đáng nghi ngờ?<br>b) Nên bỏ ngay giá trị đó không? Trình bày cách xử lí.
= a) 150 khác xa các giá trị còn lại.<br>b) Không nên bỏ ngay. Cần kiểm tra: nếu là lỗi ghi (15 thành 150) thì sửa lại; nếu có lí do thật (một đoàn khách lớn ghé vào) thì giữ và ghi chú.
""")
