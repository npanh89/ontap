from k9 import bai
B = bai(15, "Tác dụng của dòng điện xoay chiều", "🔦", """
🔥 | Tác dụng nhiệt | Bàn là, bếp điện, nồi cơm
💡 | Tác dụng phát sáng | Đèn sợi đốt, đèn huỳnh quang, LED
🧲 | Tác dụng từ | Nam châm điện, chuông, động cơ
🩺 | Tác dụng sinh lí | Châm cứu điện, máy khử rung tim, điện giật
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Các tác dụng của dòng điện xoay chiều
% Tác dụng nhiệt | Tác dụng phát sáng | Tác dụng từ | Tác dụng sinh lí
* Bàn là nóng lên :: Tác dụng nhiệt
* Đèn LED, đèn huỳnh quang sáng :: Tác dụng phát sáng
* Cần cẩu điện từ hút sắt vụn, tàu đệm từ :: Tác dụng từ
* Máy chụp cộng hưởng từ trong bệnh viện :: Tác dụng từ
* Dòng điện làm co cơ, tê liệt thần kinh :: Tác dụng sinh lí
* Cầu chì đứt khi dòng điện quá lớn :: Tác dụng nhiệt
* Máy khử rung tim cấp cứu người bệnh :: Tác dụng sinh lí
! dòng điện xoay chiều có các tác dụng nhiệt, phát sáng, từ, sinh lí như dòng điện một chiều.
@ Hoạt động 2. Tác dụng từ
Đặt thanh nam châm vĩnh cửu gần đầu cuộn dây có lõi sắt.
: a) Nối cuộn dây với pin (một chiều): cực từ của cuộn dây [[không đổi|đổi luân phiên]], nam châm bị hút hoặc bị đẩy.
: b) Nối cuộn dây với nguồn xoay chiều: lực từ [[đổi chiều luân phiên|không đổi chiều|luôn bằng 0]], nam châm [[dao động|đứng yên hoàn toàn|nóng chảy]].
: c) Cuộn dây có dòng xoay chiều vẫn hút được đinh sắt vì đinh sắt bị hút bởi [[cả hai cực từ|chỉ cực Bắc|chỉ cực Nam]].
@ Hoạt động 3. Năng lượng điện chuyển hóa thành dạng nào?
% Nhiệt năng | Cơ năng | Quang năng | Năng lượng âm
* Nồi cơm điện :: Nhiệt năng
* Máy giặt, quạt điện :: Cơ năng
* Đèn LED :: Quang năng
* Loa, chuông điện :: Năng lượng âm
@ Hoạt động 4. An toàn điện
% Nên làm | Không nên làm
* Ngắt cầu dao trước khi sửa điện :: Nên làm
* Cắm phích khi tay ướt :: Không nên làm
* Dùng vật khô cách điện tách người bị giật khỏi nguồn :: Nên làm
* Thả diều gần đường dây điện :: Không nên làm
* Lắp thiết bị chống giật, dây nối đất :: Nên làm
@@ II. Luyện tập
@ Bài 1. Điền từ
: a) Dòng điện 220 V có thể gây nguy hiểm vì tác dụng [[sinh lí|phát sáng|từ]].
: b) Bóng đèn sợi đốt phát sáng vì dây tóc bị [[đốt nóng đến nhiệt độ rất cao|nhiễm từ|oxi hóa]].
: c) Đo cường độ dòng điện xoay chiều phải dùng ampe kế có kí hiệu [[AC hoặc ~|DC hoặc −|+ và −]].
@w Bài 2. Chuông điện
Giải thích vì sao khi nhấn nút, búa chuông gõ liên tục.
> Nhấn nút, dòng điện qua nam châm điện, nam châm hút miếng sắt gắn búa làm búa gõ vào chuông. Khi miếng sắt bị hút, mạch hở, nam châm mất từ tính, lá thép đàn hồi kéo búa về, mạch lại kín. Quá trình lặp lại nên chuông kêu liên tục.
@@ III. Vận dụng
@w Bài 3. Cấp cứu điện giật
Nêu thứ tự các việc cần làm khi thấy người bị điện giật.
> Ngắt cầu dao hoặc rút phích; nếu không được, đứng trên vật khô cách điện, dùng cây gỗ khô gạt dây điện. Không chạm tay trực tiếp vào nạn nhân. Gọi 115 và người lớn; nếu nạn nhân ngừng thở, ngừng tim thì hô hấp nhân tạo, ép tim đến khi có nhân viên y tế.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dòng điện xoay chiều làm nóng bàn là nhờ tác dụng
= nhiệt
- từ
- sinh lí
- hóa học
> Dây đốt nóng có điện trở suất lớn.
? Dòng điện xoay chiều chạy qua cuộn dây có lõi sắt làm hút đinh sắt nhờ tác dụng
= từ
- nhiệt
- phát sáng
- sinh lí
> Cuộn dây trở thành nam châm điện.
? Tác dụng sinh lí của dòng điện được dùng trong
= máy khử rung tim, châm cứu điện
- nồi cơm điện
- đèn bàn
- quạt điện
> Nhưng cũng gây nguy hiểm khi bị điện giật.
? Thiết bị hoạt động dựa vào tác dụng nhiệt là
= ấm điện
- chuông điện
- đèn LED
- quạt điện
> Điện năng biến thành nhiệt năng.
? Khi đổi chiều dòng điện trong cuộn dây thì
= lực từ tác dụng lên nam châm vĩnh cửu đổi chiều
- cuộn dây ngừng nóng
- lực từ không thay đổi
- cuộn dây mất điện trở
> Cực từ của cuộn dây đổi.
? Dòng điện xoay chiều qua cuộn dây đặt gần nam châm vĩnh cửu nhẹ treo trên dây, nam châm sẽ
= dao động qua lại
- chỉ bị hút
- chỉ bị đẩy
- phát sáng
> Lực từ đổi chiều luân phiên.
? Dụng cụ đo hiệu điện thế xoay chiều là vôn kế có kí hiệu
= ~ hoặc AC
- − hoặc DC
- + và −
- Ω
> Không cần phân biệt chốt cộng, trừ.
? Đèn nào dựa trên tác dụng nhiệt để phát sáng?
= Đèn sợi đốt
- Đèn LED
- Đèn huỳnh quang
- Màn hình điện thoại
> Dây tóc nóng khoảng 2 500 °C thì phát sáng.
? Khi sửa chữa điện trong nhà, việc đầu tiên là
= ngắt cầu dao tổng
- đeo đồng hồ
- lau tay bằng khăn ướt
- bật tất cả các đèn
> Đảm bảo không có điện.
? Quạt điện chủ yếu biến đổi điện năng thành
= cơ năng
- quang năng
- hóa năng
- thế năng
> Nhờ tác dụng từ làm quay động cơ.
? Cầu chì bảo vệ mạch điện dựa trên tác dụng
= nhiệt
- từ
- sinh lí
- phát sáng
> Dòng quá lớn làm dây chì nóng chảy, ngắt mạch.
? Thấy người bị điện giật, <b>không</b> được
= dùng tay trần kéo nạn nhân
- ngắt cầu dao
- gọi cấp cứu 115
- dùng cây gỗ khô gạt dây điện
> Người cứu cũng sẽ bị điện giật.
? Hiệu điện thế được coi là an toàn với người trong điều kiện thường là
= dưới 40 V
- 220 V
- 110 V
- 380 V
> Trong môi trường ẩm ướt, mức an toàn còn thấp hơn.
? Cần cẩu điện từ nhấc các khối thép nhờ
= nam châm điện mạnh
- dây đốt nóng
- đèn công suất lớn
- keo dán
> Ngắt điện thì thả vật.
? Bóng đèn LED dùng điện 220 V xoay chiều cần có bộ phận
= chuyển đổi thành dòng điện một chiều điện áp thấp
- làm nóng đèn trước khi phát sáng
- tạo ra từ trường mạnh để phát sáng
- biến dòng điện thành hóa năng
> LED chỉ cho dòng điện đi theo một chiều.
?ds So sánh tác dụng của dòng điện một chiều và xoay chiều.
+ Cả hai đều có tác dụng nhiệt. > Không phụ thuộc chiều dòng điện.
+ Cả hai đều có tác dụng từ. > Tạo ra từ trường quanh dây dẫn.
- Lực từ của dòng điện xoay chiều lên nam châm không đổi chiều. > Đổi chiều luân phiên.
- Chỉ dòng điện một chiều mới gây điện giật. > Cả hai đều nguy hiểm.
?ds Xét các thiết bị dùng điện xoay chiều trong nhà.
+ Máy sấy tóc có cả tác dụng nhiệt và tác dụng từ. > Dây nóng và quạt thổi.
+ Nồi cơm điện chủ yếu dùng tác dụng nhiệt. > Nấu chín cơm.
- Đèn LED nóng khoảng 2 500 °C khi sáng. > Đó là đèn sợi đốt.
+ Máy giặt có động cơ điện. > Tác dụng từ.
?ds Xét an toàn điện.
+ Dây nối đất giúp giảm nguy cơ điện giật khi vỏ thiết bị rò điện. > Dòng điện truyền xuống đất.
- Tay ướt giúp tăng điện trở cơ thể. > Làm giảm điện trở, nguy hiểm hơn.
+ Không chơi gần trạm biến áp, đường dây cao thế. > Có thể bị phóng điện.
- Dây điện hở có thể dùng tạm bằng cách quấn giấy. > Phải quấn băng keo cách điện hoặc thay dây.
?tl Nêu bốn tác dụng của dòng điện xoay chiều, mỗi tác dụng hai ứng dụng.
> Nhiệt: bàn là, ấm điện. Phát sáng: đèn LED, đèn huỳnh quang. Từ: nam châm điện, động cơ quạt. Sinh lí: máy khử rung tim, châm cứu điện.
?tl Mô tả thí nghiệm chứng tỏ dòng điện xoay chiều có tác dụng từ và lực từ đổi chiều.
> Treo nam châm nhẹ gần đầu cuộn dây có lõi sắt. Nối cuộn dây với nguồn xoay chiều điện áp thấp (6 V đến 12 V): nam châm bị hút, đẩy liên tục nên rung (dao động), chứng tỏ có lực từ và lực từ đổi chiều theo chiều dòng điện.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Dây đốt nóng của bếp điện làm bằng hợp kim có
= điện trở suất lớn, nhiệt độ nóng chảy cao
- điện trở suất nhỏ, nhiệt độ nóng chảy thấp
- điện trở suất nhỏ, nhẹ
- điện trở bằng 0
> Ví dụ nikrom.
? Bóng đèn sợi đốt 12 V mắc vào acquy 12 V hoặc vào nguồn xoay chiều 12 V thì
= đèn đều sáng bình thường như nhau
- chỉ sáng khi mắc vào acquy
- chỉ sáng khi mắc vào nguồn xoay chiều
- sáng gấp đôi khi mắc vào nguồn xoay chiều
> Tác dụng nhiệt không phụ thuộc vào chiều dòng điện.
? Một bạn mắc nhầm ampe kế một chiều vào mạch xoay chiều 50 Hz, kim
= hầu như đứng yên ở vạch 0
- chỉ đúng giá trị
- quay liên tục một chiều
- chỉ gấp đôi giá trị
> Kim không kịp đổi chiều theo dòng điện.
? Loa điện động hoạt động khi có dòng điện xoay chiều chạy qua cuộn dây đặt trong từ trường làm
= cuộn dây và màng loa dao động
- nam châm nóng chảy
- màng loa phát sáng
- cuộn dây đứng yên
> Lực từ đổi chiều làm màng loa rung phát ra âm.
? Bếp điện 1 000 W hoạt động 30 phút tỏa nhiệt lượng
= 1 800 kJ
- 30 kJ
- 500 kJ
- 33,3 kJ
> 1 000 · 1 800 = 1 800 000 J.
? Vì sao chim đậu trên một dây điện trần không bị giật?
= Hai chân chim có hiệu điện thế gần bằng 0 nên hầu như không có dòng điện qua chim
- Chân chim là vật cách điện hoàn hảo với mọi hiệu điện thế
- Dòng điện trên dây điện cao thế rất nhỏ nên không nguy hiểm
- Chim bay nhanh nên dòng điện không kịp đi qua cơ thể
> Nếu chạm cùng lúc hai dây thì rất nguy hiểm.
? Bút thử điện phát sáng khi chạm vào dây pha nhờ tác dụng
= phát sáng của dòng điện trong đèn neon
- từ của dòng điện
- nhiệt làm nóng đầu bút
- hóa học của dung dịch trong bút
> Dòng điện rất nhỏ đi qua người, không gây nguy hiểm.
? Rơ le nhiệt trong bàn là có chức năng
= tự ngắt mạch khi nhiệt độ đủ cao
- làm bàn là nóng nhanh hơn
- tạo ra từ trường hút vải
- đổi dòng xoay chiều thành một chiều
> Dựa vào sự giãn nở khác nhau của hai kim loại.
? Dòng điện qua cơ thể người khoảng 70 mA trở lên có thể làm tim ngừng đập. Với điện trở cơ thể 2 000 Ω, hiệu điện thế ứng với 70 mA là
= 140 V
- 28,6 V
- 35 V
- 220 V
> 0,07 · 2 000.
? Khi điện trở người giảm còn 1 000 Ω do tay ướt, chạm vào 220 V thì dòng điện qua người là
= 220 mA
- 22 mA
- 2,2 mA
- 0,22 mA
> 220 : 1 000 = 0,22 A.
? Máy hàn điện dùng dòng điện rất lớn để
= làm nóng chảy kim loại tại chỗ hàn
- tạo từ trường hút hai tấm kim loại dính vào nhau
- chiếu sáng nơi làm việc
- làm lạnh mối hàn
> Tác dụng nhiệt.
? Khi thay bóng đèn, cách làm an toàn là
= tắt công tắc, ngắt cầu dao, chờ bóng nguội, đứng trên vật cách điện
- bật đèn để nhìn rõ hơn rồi vặn bóng
- dùng khăn ướt để vặn bóng cho mát
- đứng chân trần trên nền ẩm
> Tránh điện giật và bỏng.
?ds Cho cuộn dây có lõi sắt nối với nguồn 12 V xoay chiều.
+ Cuộn dây hút được các đinh sắt. > Tác dụng từ.
+ Dùng lâu cuộn dây nóng lên. > Tác dụng nhiệt.
- Cực từ ở mỗi đầu cuộn dây không thay đổi. > Đổi 100 lần mỗi giây với dòng 50 Hz.
- Thay lõi sắt bằng lõi gỗ thì lực hút mạnh hơn. > Yếu hơn nhiều.
?ds Một hộ gia đình lắp cầu dao chống rò (ngắt khi dòng rò vượt 30 mA).
+ Giúp bảo vệ người khi có dòng điện rò qua cơ thể. > Ngắt rất nhanh.
- Cầu dao chống rò làm tăng công suất thiết bị. > Không.
+ Nên kiểm tra định kì bằng nút thử trên cầu dao. > Đảm bảo hoạt động tốt.
- Có cầu dao chống rò thì có thể sửa điện mà không cần ngắt mạch. > Vẫn phải ngắt.
?so Điện trở cơ thể 1 500 Ω, chạm vào hiệu điện thế 36 V. Dòng điện qua người là bao nhiêu mA? | 24 | mA
> 36 : 1 500 = 0,024 A = 24 mA.
?so Máy nước nóng 2 500 W dùng 12 phút mỗi ngày. Điện năng tiêu thụ trong 30 ngày là bao nhiêu kWh? | 15 | kWh
> 2,5 · 0,2 · 30 = 15.
?so Ấm điện có hiệu suất 90%, tiêu thụ 560 kJ. Nhiệt lượng nước nhận được là bao nhiêu kJ? | 504 | kJ
> 560 · 90% = 504.
?tl Hãy chỉ ra các tác dụng của dòng điện trong một chiếc máy sấy tóc và một chiếc lò vi sóng có đèn, quạt.
> Máy sấy tóc: tác dụng nhiệt (dây nóng), tác dụng từ (động cơ quạt), phát sáng (đèn báo nếu có).<br>Lò vi sóng: tác dụng từ (động cơ quay đĩa, quạt, biến áp), phát sáng (đèn), điện năng được biến thành năng lượng sóng vi ba làm nóng thức ăn.
?tl Vì sao dùng cùng lúc nhiều thiết bị như bếp điện, máy nước nóng, điều hòa trên một dây dẫn nhỏ lại dễ gây cháy? Đề xuất cách phòng tránh.
> Dòng điện tổng lớn, dây nhỏ có điện trở lớn nên tỏa nhiều nhiệt, vỏ cách điện nóng chảy, chập mạch gây cháy. Phòng tránh: dùng dây đủ tiết diện, chia nhiều đường riêng, lắp cầu dao tự động phù hợp, không dùng nhiều thiết bị lớn cùng lúc, kiểm tra ổ cắm định kì.
# nc | Bài tập vận dụng | Nâng cao | 30
? Trong khung giờ cao điểm, điện áp lưới giảm còn 200 V. Công suất tỏa nhiệt của bếp 220 V – 1 000 W (điện trở không đổi) khoảng
= 826 W
- 909 W
- 1 000 W
- 1 210 W
> 1 000 · (200 : 220)².
? Đèn sợi đốt mắc vào điện 50 Hz nhưng ta không thấy nhấp nháy vì
= dây tóc chưa kịp nguội và mắt có hiện tượng lưu ảnh
- dòng điện 50 Hz là dòng điện một chiều
- dây tóc ngừng nóng khi dòng điện đổi chiều
- đèn có pin dự trữ bên trong
> Dòng đổi chiều 100 lần mỗi giây.
? Tàu đệm từ chạy êm và rất nhanh vì
= lực từ nâng tàu lên khỏi đường ray nên ma sát rất nhỏ
- dòng điện làm đường ray nóng chảy và trơn hơn
- tàu được thắp sáng bằng đèn công suất lớn
- bánh tàu làm bằng chất cách điện
> Đây là ứng dụng tác dụng từ của dòng điện chạy trong các cuộn dây.
? Một người đứng trên ghế nhựa khô chạm một tay vào dây pha, không chạm vật nào khác thì
= ít bị giật vì mạch điện không kín, nhưng vẫn không được thử
- chắc chắn bị giật rất mạnh vì điện áp là 220 V
- dòng điện đi qua ghế nhựa xuống đất dễ dàng
- cơ thể trở thành nam châm
> Chỉ cần chạm tường ẩm hay người khác là nguy hiểm.
?ds Máy châm cứu điện dùng xung điện nhỏ.
+ Ứng dụng tác dụng sinh lí của dòng điện. > Kích thích cơ, thần kinh.
+ Cường độ dòng điện phải rất nhỏ và được kiểm soát. > Để an toàn.
- Có thể tự nối hai kim châm vào ổ điện 220 V. > Gây chết người.
+ Chỉ nên thực hiện bởi người có chuyên môn. > Bảo đảm an toàn y tế.
?so Một mạch có cầu dao chống rò ngắt ở 30 mA. Dây pha chạm vỏ máy giặt và người có điện trở 2 200 Ω chạm vào vỏ (220 V). Dòng điện qua người (trước khi cầu dao ngắt) là bao nhiêu mA? | 100 | mA
> 220 : 2 200 = 0,1 A = 100 mA, lớn hơn 30 mA nên cầu dao ngắt ngay.
?tl Viết kế hoạch kiểm tra an toàn điện cho lớp học của em gồm ít nhất năm mục, nêu cách xử lí mỗi mục.
> Dây điện có hở, nứt không: báo thợ thay. Ổ cắm lỏng, cháy đen: ngừng dùng, thay. Quạt trần rung lắc: tắt, báo bảo vệ. Cầu dao tự động hoạt động không: thử nút kiểm tra. Ổ cắm gần chỗ ẩm: di dời, lắp nắp che. Quá nhiều thiết bị chung một ổ: phân bố lại. Giao người phụ trách tắt điện khi ra về.
?tl Giải thích cách hoạt động của nồi cơm điện dùng rơ le từ tự ngắt khi cơm chín.
> Dưới đáy nồi có nam châm và miếng hợp kim từ. Khi còn nước, nhiệt độ đáy nồi khoảng 100 °C, miếng hợp kim bị hút, mạch kín, dây đốt nóng. Khi nước cạn, nhiệt độ tăng khoảng 103 đến 105 °C, hợp kim mất từ tính, lò xo đẩy ra làm ngắt mạch nấu, chuyển sang chế độ giữ ấm.
""")
