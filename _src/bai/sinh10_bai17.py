from thpt import bai
B = bai("sinh10", 17, "Giảm phân", "🧬", """
1️⃣ | Giảm phân I | Tiếp hợp, trao đổi chéo, tách cặp tương đồng
2️⃣ | Giảm phân II | Tách hai chromatid chị em
⚙️ | Yếu tố ảnh hưởng | Di truyền, hormone, môi trường, tuổi
🌈 | Ý nghĩa | Ổn định bộ NST và tạo biến dị tổ hợp
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái quát về giảm phân
: a) Giảm phân xảy ra ở [[tế bào sinh dục chín trong cơ quan sinh sản|mọi tế bào sinh dưỡng|tế bào vi khuẩn]].
: b) Giảm phân gồm [[hai|một|bốn]] lần phân bào liên tiếp nhưng NST chỉ nhân đôi [[một|hai|bốn]] lần.
: c) NST nhân đôi ở [[kì trung gian trước giảm phân I|kì trung gian trước giảm phân II|kì đầu II]].
: d) Từ một tế bào 2n, giảm phân tạo ra [[bốn tế bào n|hai tế bào 2n|hai tế bào n|bốn tế bào 2n]].
! nhân đôi một lần, chia hai lần nên số NST giảm đi một nửa.
@ Hoạt động 2. Các kì của giảm phân I
% Kì đầu I | Kì giữa I | Kì sau I | Kì cuối I
* Các NST kép tương đồng tiếp hợp, có thể trao đổi chéo :: Kì đầu I
* Các cặp NST kép tương đồng xếp hai hàng ở mặt phẳng xích đạo :: Kì giữa I
* Hai NST kép trong mỗi cặp tương đồng tách nhau, đi về hai cực :: Kì sau I
* Hai nhân mới hình thành, mỗi nhân có n NST kép :: Kì cuối I
! giảm phân I là lần phân bào làm giảm số lượng NST.
@ Hoạt động 3. Các kì của giảm phân II
% Kì đầu II | Kì giữa II | Kì sau II | Kì cuối II
* n NST kép co xoắn lại, thoi phân bào hình thành :: Kì đầu II
* n NST kép xếp một hàng ở mặt phẳng xích đạo :: Kì giữa II
* Hai chromatid chị em tách nhau thành NST đơn, đi về hai cực :: Kì sau II
* Nhân mới hình thành, mỗi nhân có n NST đơn :: Kì cuối II
! diễn biến giảm phân II giống nguyên phân nhưng tế bào chỉ có n NST kép.
@ Hoạt động 4. Nhận dạng hình vẽ
Tế bào của loài có 2n = 4 đang giảm phân.<br>{{cac_ki(("sau2","Hình 1"),("giua1","Hình 2"),("giua2","Hình 3"),("sau1","Hình 4"))}}
% Kì giữa I | Kì sau I | Kì giữa II | Kì sau II
* Hình 1 :: Kì sau II
* Hình 2 :: Kì giữa I
* Hình 3 :: Kì giữa II
* Hình 4 :: Kì sau I
! nhìn số hàng ở mặt phẳng xích đạo và trạng thái NST (kép hay đơn) để nhận dạng.
@ Hoạt động 5. Giao tử và các yếu tố ảnh hưởng
: a) Ở động vật, một tế bào sinh tinh giảm phân tạo ra [[4 tinh trùng|1 tinh trùng|2 tinh trùng]].
: b) Một tế bào sinh trứng giảm phân tạo ra [[1 trứng và 3 thể cực|4 trứng|2 trứng và 2 thể cực]].
: c) Ở phụ nữ, tuổi càng cao, nhất là sau 35 tuổi, nguy cơ rối loạn giảm phân càng [[tăng|giảm]].
: d) Nhiều loài cây chỉ ra hoa khi có nhiệt độ, ánh sáng thích hợp, đó là ảnh hưởng của yếu tố [[môi trường|di truyền|tuổi tác]].
! giảm phân chịu ảnh hưởng của di truyền, hormone sinh dục, môi trường và tuổi.
@@ II. Luyện tập
@ Bài 1. So sánh nguyên phân và giảm phân
% Nguyên phân | Giảm phân | Cả hai
* Có một lần phân bào :: Nguyên phân
* NST nhân đôi một lần :: Cả hai
* Có thể xảy ra trao đổi chéo giữa các chromatid không chị em :: Giảm phân
* Tế bào con có bộ NST giống tế bào mẹ :: Nguyên phân
* Có thoi phân bào xuất hiện rồi tiêu biến :: Cả hai
@ Bài 2. Số NST qua các kì
Một tế bào sinh tinh của gà (2n = 78) giảm phân bình thường.
: a) Kì giữa I: tế bào có [[78 NST kép|39 NST kép|156 NST đơn]].
: b) Kì giữa II: mỗi tế bào có [[39 NST kép|78 NST kép|39 NST đơn]].
: c) Kì sau II: mỗi tế bào có [[78 NST đơn|39 NST đơn|78 NST kép]].
: d) Mỗi tinh trùng có [[39 NST đơn|78 NST đơn|39 NST kép]].
@w Bài 3. Vì sao các tế bào con sinh ra từ giảm phân khác nhau về vật chất di truyền?
Nêu hai nguyên nhân và chỉ rõ xảy ra ở kì nào.
> Nguyên nhân 1: trao đổi chéo giữa các chromatid không chị em trong cặp NST kép tương đồng ở kì đầu I, tạo ra các chromatid mang tổ hợp gene mới.<br>Nguyên nhân 2: sự phân li độc lập và tổ hợp ngẫu nhiên của các cặp NST tương đồng ở kì sau I (do cách sắp xếp ngẫu nhiên ở kì giữa I).
@@ III. Vận dụng
@w Bài 4. Bộ NST của loài được giữ ổn định như thế nào?
Giải thích vai trò của nguyên phân, giảm phân và thụ tinh ở loài sinh sản hữu tính.
> Giảm phân tạo giao tử có bộ NST n. Thụ tinh kết hợp giao tử đực n với giao tử cái n tạo hợp tử 2n, khôi phục bộ NST của loài. Hợp tử nguyên phân nhiều lần và biệt hóa thành cơ thể, mọi tế bào sinh dưỡng đều có 2n. Nhờ vậy bộ NST ổn định qua các thế hệ.
@w Bài 5. Vì sao bác sĩ khuyên phụ nữ nên sinh con trước 35 tuổi?
Trả lời dựa vào kiến thức về giảm phân.
> Tuổi mẹ càng cao, giảm phân tạo trứng càng dễ rối loạn, NST dễ không phân li, tỉ lệ trứng thừa hoặc thiếu NST tăng. Ví dụ trứng có 2 NST số 21 được thụ tinh tạo hợp tử có 3 NST số 21, gây hội chứng Down.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Giảm phân là hình thức phân bào xảy ra ở
= tế bào sinh dục chín
- tế bào sinh dưỡng
- tế bào sinh dục sơ khai
- hợp tử
> Giảm phân tạo giao tử (hoặc bào tử) ở cơ quan sinh sản.
? Trong giảm phân, NST nhân đôi mấy lần và phân chia mấy lần?
= Nhân đôi 1 lần, phân chia 2 lần
- Nhân đôi 2 lần, phân chia 1 lần
- Nhân đôi 1 lần, phân chia 1 lần
- Nhân đôi 2 lần, phân chia 2 lần
> Vì vậy số NST trong tế bào con giảm một nửa.
? Sự tiếp hợp và trao đổi chéo giữa các NST kép tương đồng xảy ra ở
= kì đầu I
- kì giữa I
- kì đầu II
- kì sau II
> Hai NST kép tương đồng bắt cặp dọc theo chiều dài ở kì đầu I.
? Ở kì giữa I, các NST kép xếp thành mấy hàng ở mặt phẳng xích đạo?
= 2 hàng
- 1 hàng
- 3 hàng
- 4 hàng
> Các cặp NST kép tương đồng đối diện nhau thành hai hàng.
? Sự kiện xảy ra ở kì sau I là
= hai NST kép của mỗi cặp tương đồng tách nhau về hai cực
- hai chromatid chị em tách nhau về hai cực
- các NST đơn nhân đôi thành NST kép
- các NST kép tương đồng tiếp hợp với nhau
> Chromatid chị em chưa tách ở giảm phân I.
? Sự kiện xảy ra ở kì sau II là
= hai chromatid chị em tách nhau, đi về hai cực
- hai NST kép tương đồng tách nhau, đi về hai cực
- NST kép xếp thành hai hàng
- trao đổi chéo giữa các chromatid
> Giống kì sau của nguyên phân.
? Kết quả của giảm phân từ một tế bào 2n là
= 4 tế bào con, mỗi tế bào có n NST đơn
- 4 tế bào con, mỗi tế bào có 2n NST đơn
- 2 tế bào con, mỗi tế bào có n NST đơn
- 2 tế bào con, mỗi tế bào có 2n NST đơn
> Qua hai lần phân bào nên có 4 tế bào con.
? Kết thúc giảm phân I, mỗi tế bào con có
= n NST kép
- n NST đơn
- 2n NST kép
- 2n NST đơn
> Mỗi tế bào nhận một NST kép của mỗi cặp tương đồng.
? Một tế bào sinh trứng giảm phân tạo ra
= 1 trứng và 3 thể cực
- 4 trứng
- 2 trứng và 2 thể cực
- 3 trứng và 1 thể cực
> Các thể cực nhỏ và tiêu biến.
? Một tế bào sinh tinh giảm phân bình thường tạo ra
= 4 tinh trùng
- 1 tinh trùng
- 2 tinh trùng
- 8 tinh trùng
> Cả bốn tế bào con đều phát triển thành tinh trùng.
? Bộ NST 2n của loài được khôi phục nhờ quá trình
= thụ tinh
- giảm phân
- nguyên phân
- trao đổi chéo
> Giao tử n kết hợp với giao tử n tạo hợp tử 2n.
? Biến dị tổ hợp có ý nghĩa
= cung cấp nguyên liệu cho tiến hóa và chọn giống
- làm cho mọi cá thể trong loài giống hệt nhau
- làm tăng số lượng NST của loài qua các thế hệ
- làm cho loài mất khả năng thích nghi
> Sự đa dạng giúp loài thích nghi khi môi trường thay đổi.
? Yếu tố nào sau đây KHÔNG thuộc các yếu tố ảnh hưởng đến giảm phân được nêu trong bài?
= Màu mắt của cơ thể
- Hormone sinh dục
- Tuổi của cơ thể
- Nhiệt độ, ánh sáng
> Giảm phân chịu ảnh hưởng của di truyền, hormone, môi trường và tuổi.
? Hội chứng Down ở người thường do rối loạn giảm phân ở cặp NST số
= 21
- 23
- 13
- 18
> Người bệnh có 3 NST số 21.
? Điểm giống nhau giữa nguyên phân và giảm phân là
= NST đều nhân đôi một lần
- đều có hai lần phân bào
- đều tạo ra tế bào con có bộ NST n
- đều có trao đổi chéo ở kì đầu
> Cả hai đều có một lần nhân đôi NST ở kì trung gian.
?ds Quan sát hình tế bào của loài có 2n = 4.<br>{{cac_ki(("giua1","Tế bào P"),("giua2","Tế bào Q"))}}
+ Tế bào P đang ở kì giữa I. > Các cặp NST kép tương đồng xếp hai hàng.
+ Tế bào Q đang ở kì giữa II. > Hai NST kép không tương đồng xếp một hàng.
- Tế bào P có 4 chromatid. > 4 NST kép có 8 chromatid.
- Tế bào Q có 2n NST kép. > Tế bào Q chỉ có n = 2 NST kép.
?ds Xét quá trình giảm phân.
+ Giảm phân I làm số lượng NST giảm một nửa. > Từ 2n kép thành n kép.
- Giữa giảm phân I và giảm phân II, NST nhân đôi thêm một lần. > NST không nhân đôi giữa hai lần phân bào.
+ Trao đổi chéo tạo ra các chromatid mang tổ hợp gene mới. > Các chromatid không chị em trao đổi đoạn tương ứng.
- Các tế bào con luôn giống hệt nhau về di truyền. > Chúng thường khác nhau do trao đổi chéo và tổ hợp ngẫu nhiên.
?ds Xét các yếu tố ảnh hưởng đến giảm phân.
+ Có thể tiêm hormone sinh dục để kích thích vật nuôi sinh sản. > Hormone điều khiển quá trình tạo giao tử.
+ Mỗi loài có độ tuổi bắt đầu giảm phân đặc trưng. > Do yếu tố di truyền quy định.
- Tuổi của người mẹ không ảnh hưởng tới sự phân li của NST. > Tuổi cao làm tăng nguy cơ rối loạn phân li NST.
+ Chiếu sáng ban đêm có thể điều khiển cây thanh long ra hoa trái vụ. > Ánh sáng là yếu tố môi trường ảnh hưởng tới sự ra hoa, giảm phân.
?tl Lập bảng so sánh nguyên phân và giảm phân theo các ý: loại tế bào, số lần phân bào, trao đổi chéo, số tế bào con, bộ NST của tế bào con.
> Nguyên phân: tế bào sinh dưỡng, tế bào sinh dục sơ khai; 1 lần; không có trao đổi chéo (bình thường); 2 tế bào con; 2n.<br>Giảm phân: tế bào sinh dục chín; 2 lần; có thể có trao đổi chéo ở kì đầu I; 4 tế bào con; n.
?tl Trình bày ý nghĩa của giảm phân.
> Giảm phân tạo giao tử đơn bội n; kết hợp với thụ tinh và nguyên phân giúp duy trì ổn định bộ NST 2n của loài sinh sản hữu tính. Trao đổi chéo và tổ hợp ngẫu nhiên các NST tạo nhiều loại giao tử, qua thụ tinh tạo biến dị tổ hợp, là nguyên liệu cho tiến hóa và chọn giống.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Một tế bào của người (2n = 46) ở kì sau I có
= 46 NST kép
- 92 NST đơn
- 23 NST kép
- 46 NST đơn
> Các NST kép đang về hai cực trong cùng một tế bào, chưa tách chromatid.
? Ở loài có 2n = 20, số chromatid trong mỗi tế bào ở kì giữa II là
= 20
- 10
- 40
- 0
> Có n = 10 NST kép nên có 20 chromatid.
? Một tế bào có các NST đơn đang đi về hai cực, đếm được tổng 24 NST đơn. Biết loài có 2n = 24. Tế bào đang ở
= kì sau II của giảm phân
- kì sau I của giảm phân
- kì sau của nguyên phân
- kì giữa I của giảm phân
> Kì sau nguyên phân sẽ có 48 NST đơn; kì sau I là NST kép.
? Hàm lượng DNA trong nhân tế bào ở pha G1 là 2C. Hàm lượng DNA trong nhân của mỗi tế bào con sau giảm phân I là
= 2C
- C
- 4C
- 0,5C
> Sau pha S là 4C; giảm phân I chia đôi còn 2C; sau giảm phân II còn C.
? Nếu không có trao đổi chéo, loài có 2n = 6 (các cặp NST khác nhau về cấu trúc) tạo ra tối đa bao nhiêu loại giao tử về nguồn gốc NST?
= 8
- 6
- 3
- 64
> Số loại tối đa là 2ⁿ = 2³ = 8.
? Một cặp NST số 21 không phân li trong giảm phân I ở người mẹ. Trứng tạo ra có thể có
= 2 hoặc 0 NST số 21
- luôn có 1 NST số 21
- 4 NST số 21
- 3 NST số 21
> Cả hai NST kép cùng về một cực nên một tế bào nhận cả cặp, tế bào kia không nhận.
? Ở loài có 2n = 8, kì nào sau đây tế bào có 8 NST kép xếp một hàng ở mặt phẳng xích đạo?
= Kì giữa của nguyên phân
- Kì giữa I của giảm phân
- Kì giữa II của giảm phân
- Kì đầu I của giảm phân
> Kì giữa I xếp hai hàng; kì giữa II chỉ có 4 NST kép.
? Lai lừa với ngựa tạo ra con la thường bất thụ. Nguyên nhân chủ yếu là
= các NST trong tế bào sinh dục của la không bắt cặp tương đồng bình thường
- các tế bào sinh dưỡng của la không nguyên phân được
- con la không có cơ quan sinh sản
- con la có quá nhiều tinh trùng nên bị thoái hóa
> Bộ NST gồm n của lừa và n của ngựa không tương đồng nên giảm phân bị rối loạn.
? Ba tế bào sinh tinh và ba tế bào sinh trứng cùng giảm phân bình thường. Tổng số giao tử được tạo ra là
= 15
- 24
- 12
- 6
> 3 · 4 + 3 · 1 = 15 giao tử.
? Ý nào sau đây giải thích đúng vì sao giảm phân II không làm giảm số lượng NST so với tế bào sau giảm phân I?
= n NST kép tách thành n NST đơn cho mỗi tế bào con
- NST nhân đôi thêm một lần trước giảm phân II
- Các tế bào con kết hợp lại với nhau
- NST không di chuyển về hai cực của tế bào
> Số NST vẫn là n, chỉ chuyển từ trạng thái kép sang đơn.
? Ở cây ngô, tế bào sinh dưỡng có 20 NST. Số NST trong hạt phấn (giao tử đực) bình thường là
= 10
- 20
- 40
- 5
> Giao tử có bộ NST n = 10.
? Sinh sản hữu tính tạo ra đời con đa dạng hơn sinh sản vô tính là do có
= giảm phân và thụ tinh
- nguyên phân và biệt hóa
- nhân đôi DNA chính xác
- phân chia tế bào chất
> Giảm phân tạo nhiều loại giao tử, thụ tinh tổ hợp ngẫu nhiên các giao tử.
? Cây hoa giấy trồng nơi khô cằn thường ra hoa nhiều hơn cây được tưới đủ nước. Điều này cho thấy
= điều kiện môi trường ảnh hưởng đến sự ra hoa và giảm phân
- nước làm mất khả năng giảm phân ở mọi loài
- giảm phân chỉ do gene quyết định
- cây thiếu nước không nguyên phân
> Giảm phân chịu ảnh hưởng của yếu tố bên trong (gene, hormone) và bên ngoài (nước, ánh sáng, nhiệt độ).
?ds Một tế bào sinh tinh của loài có 2n = 12 giảm phân bình thường.
+ Ở kì đầu I, tế bào có 24 chromatid. > 12 NST kép · 2 = 24.
+ Ở kì giữa I có 6 cặp NST kép tương đồng. > n = 6.
- Ở kì sau II, mỗi tế bào có 24 NST đơn. > Mỗi tế bào có 6 NST kép tách thành 12 NST đơn.
+ Bốn tinh trùng tạo ra, mỗi tinh trùng có 6 NST. > Giao tử có n NST.
?ds Đồ thị mô tả hàm lượng DNA trong nhân của một tế bào qua các giai đoạn: từ 2C lên 4C, rồi giảm còn 2C, rồi còn C.
+ Đây là quá trình giảm phân. > DNA giảm hai lần liên tiếp.
+ Giai đoạn từ 2C lên 4C ứng với pha S. > DNA nhân đôi.
- Giai đoạn từ 4C xuống 2C ứng với giảm phân II. > Đó là giảm phân I.
+ Tế bào có hàm lượng C là giao tử hoặc thể cực. > Là sản phẩm cuối của giảm phân.
?so Một tế bào sinh dục chín của loài có 2n = 38 giảm phân. Ở kì giữa I tế bào có bao nhiêu chromatid? | 76 | chromatid
> 38 NST kép · 2 = 76.
?so Có 50 tế bào sinh trứng của một loài động vật giảm phân bình thường. Tính số thể cực được tạo ra. | 150 | thể cực
> Mỗi tế bào tạo 3 thể cực: 50 · 3 = 150.
?so Một tế bào sinh dục sơ khai đực nguyên phân 4 lần, tất cả tế bào con đều thành tế bào sinh tinh và giảm phân. Tính số tinh trùng tạo thành. | 64 | tinh trùng
> 2⁴ = 16 tế bào sinh tinh; 16 · 4 = 64 tinh trùng.
?so Nếu không có trao đổi chéo, một loài có 2n = 10 (các cặp NST khác nhau về cấu trúc) tạo tối đa bao nhiêu loại giao tử về nguồn gốc NST? | 32 | loại
> n = 5, số loại tối đa là 2⁵ = 32.
?tl Phân biệt kì sau I và kì sau II của giảm phân về: cấu trúc tách nhau, trạng thái NST, số NST trong tế bào (theo n).
> Kì sau I: hai NST kép trong cặp tương đồng tách nhau; NST ở trạng thái kép; tế bào có 2n NST kép.<br>Kì sau II: hai chromatid chị em của mỗi NST kép tách nhau; NST ở trạng thái đơn; mỗi tế bào có 2n NST đơn (n đơn về mỗi cực).
?tl Một tế bào sinh tinh có hai cặp NST kí hiệu Aa và Bb. Không có trao đổi chéo. Viết các loại giao tử có thể tạo ra từ tế bào này.
> Kì giữa I có hai cách sắp xếp. Cách 1: tạo 2 AB và 2 ab. Cách 2: tạo 2 Ab và 2 aB. Một tế bào chỉ theo một trong hai cách nên chỉ tạo 2 loại giao tử (mỗi loại 2 tinh trùng): AB và ab, hoặc Ab và aB.
?tl Nhà em có một cây cam quả ngon, sai quả. Muốn có nhiều cây giữ đúng đặc điểm đó, nên nhân giống bằng hạt hay chiết, ghép cành? Giải thích.
> Nên chiết hoặc ghép cành. Hạt tạo ra nhờ giảm phân và thụ tinh nên cây con có tổ hợp gene mới, có thể khác cây mẹ. Cành chiết, cành ghép lớn lên nhờ nguyên phân nên giữ nguyên vật chất di truyền, giữ được đặc điểm tốt của cây mẹ.
# nc | Bài tập vận dụng | Nâng cao | 30
? Trao đổi chéo giữa các NST tương đồng ở kì đầu I có ý nghĩa là
= tạo các NST mang tổ hợp gene mới, làm giao tử đa dạng hơn
- làm số NST trong giao tử tăng gấp đôi
- làm mọi giao tử mang gene giống hệt nhau
- làm tế bào bỏ qua giảm phân II
> Các đoạn chromatid của NST từ bố và từ mẹ đổi chỗ cho nhau.
? Một người đàn ông có bộ NST bình thường. Trong giảm phân, cặp XY không phân li ở giảm phân I, giảm phân II bình thường. Các loại tinh trùng về NST giới tính là
= XY và O
- XX và O
- YY và O
- X và Y
> X kép và Y kép cùng về một tế bào, giảm phân II tách chromatid tạo tinh trùng XY; tế bào kia không có NST giới tính.
? Người mắc hội chứng Klinefelter có bộ NST giới tính XXY. Cách hình thành nào sau đây phù hợp?
= Trứng XX kết hợp với tinh trùng Y
- Trứng X kết hợp với tinh trùng Y
- Trứng X kết hợp với tinh trùng YY
- Trứng O kết hợp với tinh trùng XY
> Trứng XX do rối loạn giảm phân ở mẹ. (X kết hợp XY cũng tạo XXY nhưng không có trong các phương án.)
? Trên tiêu bản tinh hoàn châu chấu, học sinh thấy một tế bào có các NST kép xếp thành hai hàng ở giữa tế bào. Kết luận hợp lí là tế bào đang ở
= kì giữa I
- kì giữa II
- kì giữa nguyên phân
- kì cuối II
> Chỉ kì giữa I mới xếp hai hàng.
? Một loài có 2n = 4. Tế bào sinh giao tử có trao đổi chéo ở một cặp NST. So với không có trao đổi chéo, số loại giao tử tối đa từ MỘT tế bào sinh tinh sẽ
= tăng từ 2 lên 4
- giữ nguyên là 2
- tăng từ 4 lên 16
- tăng từ 2 lên 8
> Một tế bào sinh tinh chỉ tạo 4 tinh trùng nên tối đa 4 loại.
? Ở ong mật, con đực phát triển từ trứng không thụ tinh (n). Ong đực tạo tinh trùng có bộ NST n. Sự phân bào tạo tinh trùng ở ong đực có kết quả giống với
= nguyên phân
- giảm phân bình thường từ tế bào 2n
- phân đôi của vi khuẩn
- thụ tinh kép
> Từ tế bào n tạo tinh trùng n thì số NST được giữ nguyên, như kết quả của nguyên phân.
?ds Một cặp vợ chồng bình thường sinh con mắc hội chứng Down (3 NST số 21). Xét nghiệm cho thấy hai NST số 21 nhận từ mẹ khác nhau (có nguồn gốc từ cả cặp của mẹ).
+ Rối loạn xảy ra trong giảm phân tạo trứng của mẹ. > Con nhận hai NST số 21 từ mẹ.
+ Rối loạn xảy ra ở giảm phân I. > Cả hai NST của cặp tương đồng cùng về một tế bào.
- Tinh trùng của bố có 2 NST số 21. > Bố chỉ góp 1 NST số 21.
- Tế bào sinh dưỡng của con có 45 NST. > Con có 47 NST.
?so Ở một trại gà, 40 trứng được thụ tinh. Hiệu suất thụ tinh của tinh trùng là 0,01% (số tinh trùng thụ tinh trên tổng số tinh trùng tham gia). Tính số tế bào sinh tinh cần thiết. | 100000 | tế bào
> Số tinh trùng: 40 : 0,0001 = 400 000. Số tế bào sinh tinh: 400 000 : 4 = 100 000.
?tl Giải thích vì sao trong nhân giống cây ăn quả bằng hạt, đời con thường không đồng đều, còn nhân giống bằng chiết cành thì đồng đều.
> Hạt tạo thành qua giảm phân và thụ tinh; trao đổi chéo, phân li ngẫu nhiên của NST tạo nhiều loại giao tử, thụ tinh ngẫu nhiên nên kiểu gene đời con đa dạng. Chiết cành dựa trên nguyên phân nên các cây con giống nhau và giống cây mẹ.
?tl Một tế bào sinh dục sơ khai cái của loài có 2n = 78 nguyên phân 5 lần, các tế bào con đều thành tế bào sinh trứng và giảm phân. Tính số trứng, số thể cực và tổng số NST trong các trứng.
> Số tế bào sinh trứng: 2⁵ = 32. Số trứng: 32. Số thể cực: 32 · 3 = 96. Mỗi trứng có 39 NST, tổng số NST trong các trứng: 32 · 39 = 1 248.
""")
