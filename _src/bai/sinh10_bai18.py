from thpt import bai
B = bai("sinh10", 18, "Thực hành: Làm và quan sát tiêu bản quá trình nguyên phân và giảm phân", "🔬", """
🧅 | Tiêu bản nguyên phân | Đầu rễ hành, acetocarmine
🦗 | Tiêu bản giảm phân | Ống sinh tinh của châu chấu đực
👁️ | Quan sát và nhận dạng | Vật kính 10×, rồi 40×
📝 | Xử lí kết quả | Đếm tế bào, tính tỉ lệ từng kì
""", r"""
@@ I. Chuẩn bị và quy trình
@ Hoạt động 1. Chọn mẫu vật và hóa chất
% Mẫu quan sát nguyên phân | Mẫu quan sát giảm phân | Dung dịch cố định | Thuốc nhuộm
* Đầu rễ hành tây, hành ta, tỏi :: Mẫu quan sát nguyên phân
* Ống sinh tinh của châu chấu đực :: Mẫu quan sát giảm phân
* Hỗn hợp ethanol và acetic acid (3 : 1) :: Dung dịch cố định
* Acetocarmine :: Thuốc nhuộm
! chọn mẫu có nhiều tế bào đang phân chia thì mới dễ tìm thấy các kì.
@ Hoạt động 2. Mục đích của từng thao tác
% Giữ nguyên trạng thái tế bào và NST | Làm NST bắt màu rõ | Dàn mỏng thành một lớp tế bào | Làm tế bào trương lên, NST tách rời nhau
* Ngâm mẫu trong dung dịch cố định :: Giữ nguyên trạng thái tế bào và NST
* Đun nóng nhẹ mẫu với acetocarmine :: Làm NST bắt màu rõ
* Gõ nhẹ lên lamen :: Dàn mỏng thành một lớp tế bào
* Ngâm ống sinh tinh trong dung dịch nhược trương :: Làm tế bào trương lên, NST tách rời nhau
@ Hoạt động 3. Các bước làm tiêu bản rễ hành
: a) Bước 1: cắt khoảng 5 mm [[đầu rễ|gốc rễ|thân hành]], ngâm trong dung dịch [[cố định|iodine|nước muối đặc]].
: b) Bước 2: cho rễ vào acetocarmine, đun [[nóng nhẹ, không để sôi|sôi mạnh|lạnh trong nước đá]].
: c) Bước 3: cắt đoạn rễ sát chóp khoảng 3 mm đặt lên [[lam kính|đĩa Petri|ống nghiệm]], nhỏ nước, đậy lamen, thấm nước thừa rồi gõ nhẹ.
: d) Bước 4: quan sát ở vật kính [[10× trước, 40× sau|40× trước, 10× sau|100× ngay từ đầu]].
! vật kính nhỏ có vùng nhìn rộng nên dễ tìm vùng có nhiều tế bào đang phân chia.
@ Hoạt động 4. Nhận dạng kì qua hình
Tế bào 2n = 4 ở rễ cây.<br>{{cac_ki(("giua","Hình 1"),("cuoi","Hình 2"),("dau","Hình 3"),("sau","Hình 4"))}}
% Kì đầu | Kì giữa | Kì sau | Kì cuối
* Hình 1 :: Kì giữa
* Hình 2 :: Kì cuối
* Hình 3 :: Kì đầu
* Hình 4 :: Kì sau
@@ II. Xử lí kết quả
@ Bài 1. Đếm tế bào
Một nhóm đếm 200 tế bào rễ hành: kì trung gian 176, kì đầu 12, kì giữa 5, kì sau 3, kì cuối 4.
: a) Số tế bào đang nguyên phân là [[24|176|12]].
: b) Tỉ lệ tế bào đang nguyên phân là [[12%|24%|88%]].
: c) Kì chiếm ít tế bào nhất là [[kì sau|kì đầu|kì giữa]], chứng tỏ kì này diễn ra [[nhanh nhất|chậm nhất]].
! số tế bào đếm được ở mỗi kì tỉ lệ với thời gian của kì đó.
@ Bài 2. Tìm nguyên nhân tiêu bản chưa đạt
% Gõ lamen chưa đều, mẫu quá dày | Nhuộm chưa đủ thời gian | Cắt nhầm phần rễ già | Chưa thấm bớt nước thừa
* Tế bào chồng lên nhau nhiều lớp :: Gõ lamen chưa đều, mẫu quá dày
* NST nhạt màu, khó thấy :: Nhuộm chưa đủ thời gian
* Không thấy tế bào nào đang phân chia, tế bào dài :: Cắt nhầm phần rễ già
* Lamen trôi, mẫu di chuyển khi quan sát :: Chưa thấm bớt nước thừa
@w Bài 3. Vì sao lấy đầu rễ mà không lấy đoạn rễ già?
Trả lời ngắn gọn.
> Đầu rễ có mô phân sinh ngọn, tế bào phân chia liên tục nên dễ gặp các kì nguyên phân. Đoạn rễ già gồm tế bào đã biệt hóa, hầu như không phân chia.
@@ III. Báo cáo
@w Bài 4. Viết phần kết quả và kết luận cho bài báo cáo
Dựa vào số liệu Bài 1, viết nhận xét về thời gian tương đối của các kì.
> Số tế bào ở kì trung gian chiếm 88%, nhiều nhất, nên kì trung gian dài nhất. Trong nguyên phân, kì đầu dài nhất (6%), kì giữa 2,5%, kì cuối 2%, kì sau ngắn nhất (1,5%).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Để quan sát nguyên phân, người ta thường dùng đầu rễ hành vì ở đó có
= mô phân sinh với nhiều tế bào đang phân chia
- nhiều tế bào đang giảm phân tạo giao tử
- nhiều lục lạp giúp dễ quan sát nhiễm sắc thể
- nhiều tế bào chết có thành dày
> Mô phân sinh ngọn rễ nguyên phân liên tục.
? Mẫu vật thích hợp để quan sát giảm phân là
= ống sinh tinh của châu chấu đực
- cánh của châu chấu đực
- đầu rễ của cây hành
- biểu bì vảy hành
> Ống sinh tinh chứa các tế bào sinh tinh đang giảm phân.
? Thuốc nhuộm dùng để làm rõ nhiễm sắc thể trong bài thực hành là
= acetocarmine
- iodine (Lugol)
- dung dịch Benedict
- nước vôi trong
> Acetocarmine làm NST bắt màu đỏ.
? Mục đích của việc ngâm mẫu trong dung dịch cố định là
= làm tế bào ngừng hoạt động, giữ nguyên cấu trúc NST
- làm tế bào phân chia nhanh hơn
- làm NST bắt màu đỏ đậm
- cung cấp chất dinh dưỡng cho tế bào
> Nhờ đó ta quan sát được các kì đúng như lúc mẫu còn sống.
? Dung dịch cố định trong bài gồm
= ethanol và acetic acid
- nước cất và muối ăn
- iodine và ethanol
- acetocarmine và nước vôi
> Tỉ lệ 3 phần ethanol, 1 phần acetic acid.
? Khi nhuộm rễ hành với acetocarmine, cần
= đun nóng nhẹ, không để sôi
- đun sôi mạnh thật lâu
- làm lạnh dưới 0 °C
- phơi trực tiếp dưới nắng
> Đun nhẹ giúp thuốc nhuộm thấm nhanh; đun sôi làm hỏng mẫu.
? Gõ nhẹ lên lamen nhằm mục đích
= dàn mẫu thành một lớp tế bào mỏng
- làm vỡ toàn bộ nhân tế bào
- làm thuốc nhuộm bay hơi hết
- diệt vi khuẩn trên lamen
> Một lớp tế bào mỏng giúp ánh sáng đi qua, dễ quan sát.
? Khi quan sát tiêu bản, thứ tự dùng vật kính là
= 10× rồi 40×
- 40× rồi 10×
- 100× rồi 10×
- chỉ dùng 4×
> Dùng vật kính nhỏ để tìm vùng cần xem, sau đó chuyển sang vật kính lớn.
? Nhận biết tế bào ở kì giữa nguyên phân dựa vào dấu hiệu
= các NST xếp một hàng ở giữa tế bào
- các NST ở hai cực, có hai nhân mới
- NST chưa rõ, nhân tròn nguyên vẹn
- NST tạo hai nhóm đang đi về hai cực
> Đó là mặt phẳng xích đạo của thoi phân bào.
? Dung dịch KCl nhược trương dùng cho ống sinh tinh châu chấu có tác dụng
= làm tế bào trương nước, NST tách rời nhau dễ quan sát
- làm tế bào co lại, NST dính sát vào nhau
- nhuộm đỏ toàn bộ tế bào chất
- làm tế bào bắt đầu giảm phân
> Nước đi vào tế bào làm tế bào phồng lên.
? Khi mổ châu chấu lấy ống sinh tinh, cần loại bỏ phần nào bám quanh?
= Mỡ màu vàng
- Máu màu đỏ
- Dịch màu xanh lục
- Lớp kitin màu đen
> Ống sinh tinh có màu trắng đục, mỡ màu vàng bám quanh phải gỡ bỏ.
? Biện pháp an toàn nào cần thực hiện khi dùng acetic acid đặc?
= Đeo găng tay, kính bảo hộ, làm nơi thoáng khí
- Ngửi trực tiếp để kiểm tra nồng độ
- Dùng tay không để lấy mẫu cho nhanh
- Đổ hóa chất thừa vào bồn rửa tay
> Acetic acid đặc gây bỏng da và kích ứng đường hô hấp.
?ds Xét quy trình làm tiêu bản rễ hành.
+ Nên cắt lấy phần chóp rễ dài vài milimet. > Mô phân sinh nằm ở đó.
- Có thể bỏ qua bước nhuộm vì NST tự có màu đỏ. > NST không màu, phải nhuộm.
+ Cần thấm bớt nước thừa ở mép lamen. > Để lamen không trôi và hình rõ hơn.
- Cần quan sát ngay ở vật kính 100× để tìm tế bào. > Phải tìm ở vật kính nhỏ trước.
?ds Xét tiêu bản giảm phân ở châu chấu đực.
+ Có thể gặp tế bào có NST kép xếp hai hàng ở giữa. > Đó là kì giữa I.
+ Có thể gặp cả tế bào đang ở giảm phân I và giảm phân II. > Các tế bào không phân chia đồng thời.
- Mọi tế bào quan sát được đều có số NST bằng nhau. > Tế bào sau giảm phân I có số NST giảm một nửa.
+ Dùng châu chấu đực vì số tế bào sinh tinh nhiều hơn số tế bào sinh trứng. > Dễ gặp các kì giảm phân hơn.
?tl Nêu các bước làm tiêu bản quan sát nguyên phân ở rễ hành.
> (1) Cắt khoảng 5 mm đầu rễ, ngâm dung dịch cố định ít nhất 24 giờ.<br>(2) Chuyển rễ sang acetocarmine, đun nóng nhẹ vài phút (không để sôi).<br>(3) Đặt rễ lên lam kính, cắt lấy đoạn sát chóp khoảng 3 mm, nhỏ nước cất, đậy lamen, thấm nước thừa, gõ nhẹ để dàn mỏng tế bào.<br>(4) Quan sát ở vật kính 10× rồi 40×, vẽ các kì.
?tl Nêu dấu hiệu nhận biết bốn kì của nguyên phân trên tiêu bản.
> Kì đầu: NST dạng sợi co xoắn, nằm rối trong vùng nhân. Kì giữa: NST xếp một hàng ở giữa tế bào. Kì sau: hai nhóm NST tách ra, đi về hai cực. Kì cuối: hai khối nhân mới ở hai cực, có thể thấy vách ngăn đang hình thành.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Trên tiêu bản rễ hành, phần lớn tế bào có nhân tròn, chưa thấy rõ NST. Giải thích đúng là
= phần lớn tế bào đang ở kì trung gian vì kì này dài nhất
- phần lớn tế bào đã chết do dung dịch cố định
- phần lớn tế bào đang ở kì giữa của nguyên phân
- rễ hành không có khả năng nguyên phân
> Số tế bào ở mỗi giai đoạn tỉ lệ với thời gian của giai đoạn đó.
? Một học sinh cố định rễ hành vào lúc 14 giờ và thấy rất ít tế bào phân chia. Cách cải tiến hợp lí là
= thử lấy rễ ở các thời điểm khác nhau trong ngày
- tăng thời gian đun sôi rễ lên 1 giờ
- thay rễ non bằng rễ già dài hơn
- bỏ bước ngâm dung dịch cố định
> Tỉ lệ tế bào phân chia ở rễ thay đổi theo giờ, thường nhiều vào buổi sáng.
? Hành ta có 2n = 16. Ở kì giữa nguyên phân, trên tiêu bản tế bào rễ có
= 16 NST kép
- 16 NST đơn
- 8 NST kép
- 32 NST đơn
> Kì giữa các NST ở trạng thái kép.
? Hành ta có 2n = 16. Số NST đơn đi về mỗi cực của tế bào rễ ở kì sau nguyên phân là
= 16
- 8
- 32
- 4
> Tổng 32 NST đơn chia đều cho hai cực.
? Một nhóm quên đun nóng nhẹ và chỉ ngâm rễ trong acetocarmine 30 giây. Kết quả dễ gặp là
= NST bắt màu rất nhạt, khó phân biệt các kì
- NST bị vỡ thành nhiều đoạn nhỏ
- tế bào phân chia nhanh gấp đôi
- tế bào biến thành tế bào động vật
> Thuốc nhuộm chưa kịp thấm vào NST.
? Nhìn qua kính thấy tế bào có hai nhóm NST đơn ở hai cực và vách ngăn đang hình thành ở giữa. Tế bào này là
= tế bào thực vật ở kì cuối nguyên phân
- tế bào động vật ở kì cuối nguyên phân
- tế bào thực vật ở kì giữa nguyên phân
- tế bào động vật ở kì đầu giảm phân I
> Vách ngăn chỉ hình thành ở tế bào thực vật.
? Nếu muốn có nhiều tế bào dừng ở kì giữa để làm tiêu bản đếm NST, người ta thường xử lí mẫu bằng
= colchicine
- saccharose
- nước cất
- iodine
> Colchicine ức chế hình thành thoi nên tế bào dừng lại khi NST co xoắn.
? Ở châu chấu, con đực có bộ NST 2n = 23 (XO), con cái 2n = 24 (XX). Số NST trong các tinh trùng bình thường là
= 11 hoặc 12
- luôn là 12
- luôn là 23
- 23 hoặc 24
> 22 NST thường chia đều thành 11; NST X chỉ vào một nửa số tinh trùng.
? Vì sao không dùng vảy hành để làm tiêu bản quan sát nguyên phân?
= Tế bào vảy hành đã biệt hóa, hầu như không phân chia
- Tế bào vảy hành không có nhân và nhiễm sắc thể
- Tế bào vảy hành quá nhỏ, không thấy dưới kính hiển vi
- Tế bào vảy hành là tế bào nhân sơ
> Vảy hành thích hợp để quan sát cấu tạo tế bào hoặc co nguyên sinh.
?ds Một nhóm đếm được 400 tế bào rễ hành: kì trung gian 352, kì đầu 24, kì giữa 10, kì sau 6, kì cuối 8.
+ Tỉ lệ tế bào đang nguyên phân là 12%. > (400 − 352) : 400 = 48 : 400 = 12%.
+ Kì sau có thời gian ngắn nhất trong nguyên phân. > Chỉ có 6 tế bào.
- Kì đầu dài gấp đôi kì giữa. > 24 : 10 = 2,4 lần.
- Nếu chu kì tế bào là 20 giờ thì nguyên phân kéo dài 4 giờ. > 12% · 20 = 2,4 giờ.
?so Đếm 250 tế bào đầu rễ tỏi thấy 30 tế bào đang nguyên phân. Tỉ lệ tế bào đang nguyên phân là bao nhiêu phần trăm? | 12 | %
> 30 : 250 · 100% = 12%.
?so Cần pha 200 mL dung dịch cố định gồm ethanol và acetic acid theo tỉ lệ thể tích 3 : 1. Cần bao nhiêu mL acetic acid? | 50 | mL
> 200 : 4 = 50 mL acetic acid (và 150 mL ethanol).
?so Kính hiển vi có thị kính 10×, vật kính 40×. Độ phóng đại là bao nhiêu lần? | 400 | lần
> 10 · 40 = 400 lần.
?tl Vì sao phải cố định mẫu ngay sau khi cắt rễ?
> Sau khi cắt, tế bào vẫn tiếp tục các hoạt động hoặc bắt đầu bị phân hủy bởi enzyme. Cố định ngay làm tế bào ngừng hoạt động đột ngột, protein và NST được giữ nguyên trạng thái, nhờ vậy quan sát được đúng các kì phân bào.
?tl So sánh hình ảnh kì giữa của nguyên phân ở rễ hành và kì giữa I của giảm phân ở châu chấu.
> Giống: NST kép co xoắn cực đại, nằm ở mặt phẳng xích đạo. Khác: ở kì giữa nguyên phân, NST kép xếp một hàng, không bắt cặp tương đồng; ở kì giữa I, các NST kép xếp thành từng cặp tương đồng, hai hàng.
# nc | Bài tập vận dụng | Nâng cao | 20
? Rễ hành mọc trong nước có pha thuốc trừ cỏ có tỉ lệ tế bào nguyên phân là 2%, rễ đối chứng là 11%. Kết luận hợp lí nhất là
= thuốc ức chế phân bào ở đầu rễ hành
- thuốc kích thích phân bào ở đầu rễ hành
- thuốc không ảnh hưởng tới rễ hành
- thuốc làm rễ hành chuyển sang giảm phân
> Tỉ lệ tế bào phân chia giảm mạnh so với đối chứng.
? Trong thí nghiệm trên, lô "đối chứng" cần được bố trí
= giống lô thí nghiệm ở mọi điều kiện, chỉ khác là không có thuốc
- khác lô thí nghiệm ở tất cả các điều kiện
- với nồng độ thuốc cao hơn lô thí nghiệm
- với loài cây khác để so sánh được nhiều hơn
> Chỉ thay đổi một yếu tố thì mới kết luận được nguyên nhân.
?ds Bảng kết quả đếm tế bào rễ hành ở hai thời điểm lấy mẫu (số liệu giả định).{{bang("Giờ lấy mẫu | Tổng số tế bào | Số tế bào nguyên phân;;8 giờ | 500 | 60;;15 giờ | 600 | 36")}}
+ Tỉ lệ tế bào nguyên phân lúc 8 giờ là 12%. > 60 : 500 = 12%.
+ Lấy mẫu lúc 8 giờ thuận lợi hơn để quan sát nguyên phân. > Tỉ lệ 12% cao hơn 6%.
- Lúc 15 giờ, rễ hành có nhiều tế bào nguyên phân hơn vì đếm được 600 tế bào. > Phải so tỉ lệ: 36 : 600 = 6%.
- Hai lần đếm phải có tổng số tế bào bằng nhau thì mới so sánh được. > Dùng tỉ lệ phần trăm thì so sánh được.
?so Đếm 1 200 tế bào rễ, có 18 tế bào ở kì giữa. Chu kì tế bào dài 16 giờ. Kì giữa kéo dài bao nhiêu phút? | 14.4 | phút
> 18 : 1 200 · 16 = 0,24 giờ = 14,4 phút.
?tl Thiết kế thí nghiệm kiểm tra ảnh hưởng của nhiệt độ nước (15 °C, 25 °C, 35 °C) tới tốc độ nguyên phân ở rễ hành.
> Chọn các củ hành đồng đều, chia 3 nhóm, ngâm gốc trong nước ở 15, 25, 35 °C, các điều kiện khác giống nhau. Sau 3 ngày, cùng một giờ cắt đầu rễ, cố định, nhuộm, làm tiêu bản. Mỗi nhóm đếm ít nhất 500 tế bào trên nhiều tiêu bản, tính tỉ lệ phần trăm tế bào nguyên phân, lập bảng so sánh và rút ra kết luận.
?tl Một bạn vẽ tế bào rễ hành ở kì sau với 16 NST kép đang đi về hai cực (hành 2n = 16). Chỉ ra chỗ sai và sửa lại.
> Ở kì sau nguyên phân, hai chromatid chị em đã tách nhau nên NST ở trạng thái đơn, không còn NST kép. Hình đúng: 32 NST đơn chia thành hai nhóm, mỗi nhóm 16 NST đơn đi về một cực.
""")
