from k9 import bai
B = bai(14, "Cảm ứng điện từ. Nguyên tắc tạo ra dòng điện xoay chiều", "🧲", """
🧲 | Cảm ứng điện từ | Nam châm và cuộn dây tạo ra dòng điện
🔄 | Điều kiện | Số đường sức từ qua cuộn dây biến thiên
〰️ | Dòng điện xoay chiều | Dòng điện đổi chiều luân phiên
🏭 | Máy phát điện | Nam châm hoặc cuộn dây quay
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thí nghiệm với nam châm và cuộn dây
Hai đèn LED mắc song song, ngược cực.{{cam_ung(">")}}
% Một đèn LED lóe sáng | Đèn LED còn lại lóe sáng | Không đèn nào sáng
* Đưa nhanh nam châm vào lòng cuộn dây :: Một đèn LED lóe sáng
* Rút nhanh nam châm ra khỏi cuộn dây :: Đèn LED còn lại lóe sáng
* Để nam châm đứng yên trong cuộn dây :: Không đèn nào sáng
! dòng điện xuất hiện trong cuộn dây kín gọi là dòng điện cảm ứng. Hiện tượng này gọi là cảm ứng điện từ.
@ Hoạt động 2. Điều kiện xuất hiện dòng điện cảm ứng
: a) Khi đưa nam châm lại gần, số đường sức từ xuyên qua tiết diện cuộn dây [[tăng|giảm|không đổi]]; khi đưa ra xa thì [[giảm|tăng|không đổi]].
: b) Dòng điện cảm ứng xuất hiện trong cuộn dây [[dẫn kín|hở]] khi số đường sức từ xuyên qua tiết diện cuộn dây [[biến thiên|không đổi|bằng 0]].
: c) Khi số đường sức từ chuyển từ tăng sang giảm thì dòng điện cảm ứng [[đổi chiều|giữ nguyên chiều|mất hẳn]].
@ Hoạt động 3. Có dòng điện cảm ứng không?
% Có | Không
* Nam châm quay trước cuộn dây dẫn kín :: Có
* Cuộn dây kín chuyển động lại gần nam châm đứng yên :: Có
* Nam châm và cuộn dây cùng chuyển động như nhau :: Không
* Đóng, ngắt dòng điện của nam châm điện đặt trong cuộn dây kín :: Có
* Cuộn dây kín mềm đặt trong từ trường đang bị bóp cho diện tích nhỏ lại :: Có
* Nam châm rất mạnh nằm yên trong cuộn dây :: Không
@ Hoạt động 4. Dòng điện xoay chiều
: a) Dòng điện xoay chiều là dòng điện có [[chiều và cường độ|chỉ cường độ|chỉ hiệu điện thế]] biến đổi luân phiên theo thời gian.
: b) Cách 1: cho [[nam châm|nguồn pin|bóng đèn]] quay trước cuộn dây dẫn kín. Cách 2: cho [[cuộn dây|ampe kế|công tắc]] quay trong từ trường.
: c) Mạng điện gia đình ở Việt Nam là điện xoay chiều 220 V, tần số [[50 Hz|60 Hz|220 Hz]].
! máy phát điện xoay chiều có hai bộ phận chính: nam châm và cuộn dây. Bộ phận quay gọi là roto, bộ phận đứng yên gọi là stato. Nếu cuộn dây quay thì cần thêm vành khuyên và chổi quét để lấy dòng điện ra ngoài.
@@ II. Luyện tập
@ Bài 1. Một chiều hay xoay chiều?
% Một chiều | Xoay chiều
* Dòng điện từ pin :: Một chiều
* Dòng điện từ ổ cắm trong nhà :: Xoay chiều
* Dòng điện từ acquy xe máy :: Một chiều
* Dòng điện trong cuộn dây khi nam châm quay đều trước nó :: Xoay chiều
@w Bài 2. Dynamo xe đạp
Dynamo gồm nam châm gắn với núm quay và cuộn dây quấn quanh lõi sắt. Giải thích vì sao khi đạp xe, đèn sáng.
> Bánh xe làm núm và nam châm quay. Số đường sức từ xuyên qua cuộn dây tăng giảm liên tục, tạo ra dòng điện cảm ứng xoay chiều làm đèn sáng. Đạp càng nhanh, đèn càng sáng. Dừng xe thì đèn tắt.
@@ III. Vận dụng
@w Bài 3. Sạc không dây
Dựa vào cảm ứng điện từ, giải thích hoạt động của đế sạc điện thoại không dây.
> Trong đế sạc có cuộn dây nối với dòng điện xoay chiều, tạo ra từ trường biến thiên. Trong điện thoại có một cuộn dây khác, số đường sức từ qua nó biến thiên nên xuất hiện dòng điện cảm ứng, được chỉnh thành dòng một chiều nạp cho pin.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Hiện tượng xuất hiện dòng điện trong cuộn dây dẫn kín khi số đường sức từ xuyên qua nó biến thiên gọi là
= cảm ứng điện từ
- nhiễm điện do cọ xát
- đoản mạch
- phản xạ toàn phần
> Michael Faraday phát hiện năm 1831.
? Cách nào tạo ra dòng điện cảm ứng trong cuộn dây dẫn kín?
= Đưa nam châm lại gần cuộn dây
- Đặt nam châm đứng yên cạnh cuộn dây
- Nối hai đầu cuộn dây với nhau rồi để yên
- Nung nóng cuộn dây
> Số đường sức từ qua cuộn dây tăng.
? Điều kiện xuất hiện dòng điện cảm ứng trong cuộn dây dẫn kín là số đường sức từ xuyên qua tiết diện cuộn dây
= biến thiên
- rất lớn
- không đổi
- bằng 0
> Lớn mà không đổi thì không có dòng cảm ứng.
? Dòng điện xoay chiều là dòng điện
= có chiều và cường độ biến đổi luân phiên theo thời gian
- có chiều không đổi
- có cường độ luôn bằng 0
- chỉ chạy trong pin
> Ví dụ điện lưới gia đình.
? Hai bộ phận chính của máy phát điện xoay chiều là
= nam châm và cuộn dây
- pin và bóng đèn
- cuộn dây và cầu chì
- nam châm và vôn kế
> Một bộ phận quay, một bộ phận đứng yên.
? Nam châm đặt đứng yên trong lòng cuộn dây dẫn kín thì
= không có dòng điện cảm ứng
- có dòng điện cảm ứng một chiều
- có dòng điện cảm ứng xoay chiều
- cuộn dây bị nóng chảy
> Số đường sức từ không đổi.
? Nguồn nào cho dòng điện xoay chiều?
= Máy phát điện ở nhà máy thủy điện
- Pin tiểu
- Acquy
- Pin mặt trời
> Các nguồn còn lại cho dòng một chiều.
? Trong thí nghiệm, đưa nam châm vào thì LED 1 sáng. Khi rút nam châm ra{{cam_ung("<")}}
= LED 2 sáng
- LED 1 vẫn sáng
- cả hai LED cùng sáng
- không LED nào sáng
> Dòng điện cảm ứng đổi chiều.
? Kí hiệu AC (hoặc dấu ~) trên thiết bị điện chỉ
= dòng điện xoay chiều
- dòng điện một chiều
- công suất lớn
- thiết bị dùng pin
> DC là một chiều.
? Dynamo xe đạp biến đổi
= cơ năng thành điện năng
- điện năng thành cơ năng
- hóa năng thành điện năng
- quang năng thành điện năng
> Nhờ cảm ứng điện từ.
? Khi cho nam châm quay đều trước cuộn dây dẫn kín, số đường sức từ qua cuộn dây
= luân phiên tăng, giảm
- luôn tăng
- luôn giảm
- không đổi
> Nên dòng điện cảm ứng đổi chiều liên tục.
? Trong máy phát điện, bộ phận quay gọi là
= roto
- stato
- cuộn cảm
- công tắc
> Bộ phận đứng yên là stato.
? Nhà khoa học phát hiện hiện tượng cảm ứng điện từ là
= Faraday
- Ohm
- Newton
- Darwin
> Ông phát hiện năm 1831.
? Mạng điện gia đình ở Việt Nam có tần số
= 50 Hz
- 60 Hz
- 220 Hz
- 100 Hz
> Dòng điện đổi chiều 100 lần mỗi giây.
? Dòng điện cảm ứng <b>không</b> xuất hiện khi
= cuộn dây kín và nam châm cùng chuyển động với tốc độ như nhau
- nam châm quay trước cuộn dây kín
- cuộn dây kín quay trong từ trường
- rút nam châm ra khỏi cuộn dây kín
> Vị trí tương đối không đổi nên số đường sức từ không đổi.
?ds Xét thí nghiệm với nam châm và cuộn dây có hai đèn LED ngược cực.
+ Đưa nam châm vào, rút ra làm hai đèn lần lượt sáng. > Dòng điện đổi chiều.
- Nam châm đứng yên trong cuộn dây thì hai đèn cùng sáng. > Không đèn nào sáng.
+ Giữ nam châm, di chuyển cuộn dây cũng làm đèn sáng. > Số đường sức từ qua cuộn dây vẫn biến thiên.
+ Đưa nam châm nhanh hơn thì đèn sáng hơn. > Số đường sức từ biến thiên nhanh hơn.
?ds Xét dòng điện xoay chiều.
+ Có thể tạo ra bằng cách cho cuộn dây quay trong từ trường. > Nguyên tắc máy phát điện.
- Dòng điện do pin cung cấp là xoay chiều. > Là một chiều.
+ Chiều dòng điện thay đổi luân phiên. > Định nghĩa.
+ Tần số 50 Hz nghĩa là mỗi giây có 50 chu kì. > Mỗi chu kì đổi chiều 2 lần.
?ds Xét máy phát điện xoay chiều.
+ Hoạt động dựa trên hiện tượng cảm ứng điện từ. > Số đường sức từ qua cuộn dây biến thiên.
- Chỉ cuộn dây mới được phép quay. > Nam châm cũng có thể quay.
+ Trong nhà máy nhiệt điện, hơi nước làm quay tua bin. > Tua bin kéo roto.
- Biến đổi điện năng thành cơ năng. > Ngược lại.
?tl Nêu hai cách tạo ra dòng điện xoay chiều trong cuộn dây dẫn kín.
> Cách 1: cho nam châm quay trước cuộn dây dẫn kín. Cách 2: cho cuộn dây dẫn kín quay trong từ trường của nam châm. Ở cả hai cách, số đường sức từ xuyên qua tiết diện cuộn dây luân phiên tăng, giảm nên dòng điện cảm ứng luân phiên đổi chiều.
?tl Phân biệt dòng điện một chiều và dòng điện xoay chiều, cho mỗi loại hai ví dụ nguồn.
> Một chiều: chiều không đổi theo thời gian, ví dụ pin, acquy. Xoay chiều: chiều và cường độ thay đổi luân phiên, ví dụ ổ cắm điện trong nhà, dynamo xe đạp.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Muốn đèn nối với cuộn dây sáng hơn khi dùng cùng nam châm, ta có thể
= tăng số vòng dây hoặc cho nam châm chuyển động nhanh hơn
- giảm số vòng dây của cuộn dây đi một nửa
- giữ nam châm đứng yên lâu hơn trong lòng cuộn dây
- thay dây đồng bằng dây cao su
> Làm số đường sức từ biến thiên nhanh hơn, hiệu điện thế cảm ứng lớn hơn.
? Đặt nam châm điện (dùng pin) bên trong cuộn dây kín. Dòng điện cảm ứng xuất hiện khi
= đóng hoặc ngắt công tắc của nam châm điện
- dòng điện qua nam châm điện đã ổn định
- nam châm điện không nối với pin
- cuộn dây và nam châm điện đứng yên lâu
> Từ trường xuất hiện hoặc mất đi.
? Nếu dùng dòng điện xoay chiều cho nam châm điện đặt trong cuộn dây kín thì trong cuộn dây
= có dòng điện cảm ứng xoay chiều
- không có dòng điện
- có dòng điện một chiều không đổi
- chỉ có dòng điện lúc mới cắm điện
> Từ trường của nam châm điện biến thiên liên tục nên số đường sức từ qua cuộn dây cũng biến thiên liên tục.
? Nối cuộn dây dẫn mềm với điện kế rồi đặt trong từ trường của nam châm. Dùng tay bóp cho cuộn dây hẹp lại thì kim điện kế lệch, vì
= diện tích cuộn dây giảm làm số đường sức từ xuyên qua nó giảm
- tay người truyền điện sang cuộn dây
- nam châm mất từ tính khi cuộn dây bị bóp
- cuộn dây nóng lên do ma sát
> Số đường sức từ biến thiên thì xuất hiện dòng điện cảm ứng, dù nam châm và cuộn dây không lại gần hay ra xa nhau.
? Trong máy phát điện có khung dây quay, vành khuyên và chổi quét có vai trò
= đưa dòng điện từ khung dây đang quay ra mạch ngoài
- tạo ra từ trường cho máy phát
- làm khung dây quay nhanh hơn
- biến dòng điện thành cơ năng
> Chổi quét luôn tì vào vành khuyên nên mạch vẫn kín khi khung dây quay.
? Micro điện động có màng gắn cuộn dây nhỏ nằm trong từ trường. Khi có âm thanh
= cuộn dây dao động, sinh ra dòng điện cảm ứng theo âm thanh
- nam châm mất từ tính nên không có dòng điện trong cuộn dây
- cuộn dây nóng lên và phát ra âm thanh to hơn nhiều lần
- màng micro phát sáng theo nhịp của âm thanh truyền tới
> Cơ năng của âm chuyển thành tín hiệu điện.
? Bếp từ làm nóng nồi vì
= từ trường biến thiên tạo dòng điện cảm ứng trong đáy nồi làm đáy nồi nóng lên
- mặt kính của bếp được đốt nóng trước rồi truyền nhiệt sang nồi
- bếp phát ra ngọn lửa nhỏ ở bên dưới mặt kính
- nam châm trong bếp hút nồi làm nồi bị cọ xát nóng lên
> Vì vậy cần nồi có đáy nhiễm từ, dẫn điện.
? Cuộn dây hở (chưa nối kín) có nam châm chuyển động qua thì
= không có dòng điện cảm ứng
- có dòng điện cảm ứng lớn
- dòng điện chạy một chiều
- dây bị nóng chảy
> Mạch phải kín mới có dòng điện.
? Trong nhà máy điện gió, thứ tự biến đổi năng lượng là
= động năng của gió, cơ năng của roto, điện năng
- điện năng, cơ năng, động năng của gió
- hóa năng, nhiệt năng, điện năng
- thế năng nước, cơ năng, điện năng
> Gió quay cánh quạt, kéo máy phát.
? Thẻ từ ATM quẹt qua đầu đọc mới nhận được thông tin vì
= chuyển động của thẻ làm từ trường qua cuộn dây đầu đọc biến thiên
- đầu đọc cần ma sát để làm nóng thẻ
- ánh sáng phản xạ khi quẹt
- thẻ tạo ra dòng điện một chiều mạnh
> Nếu để yên thẻ thì không có dòng cảm ứng.
? Hai đèn LED khác màu mắc song song ngược cực vào cuộn dây kín. Quay đều nam châm trước cuộn dây, ta thấy
= hai đèn luân phiên sáng, tắt
- chỉ một đèn sáng liên tục
- hai đèn luôn sáng cùng lúc, cùng tắt
- không đèn nào sáng
> Dòng điện cảm ứng đổi chiều liên tục, mỗi chiều chỉ đi qua được một LED.
? Dùng dụng cụ nào phân biệt được dòng một chiều và xoay chiều tần số thấp?
= Hai đèn LED mắc song song ngược cực
- Bóng đèn sợi đốt
- Dây đốt nóng
- Cầu chì
> Một chiều: chỉ một LED sáng; xoay chiều: hai LED luân phiên sáng.
?ds Cho nam châm quay đều trước cuộn dây kín có nối với hai đèn LED ngược cực.
+ Hai đèn luân phiên nhau sáng. > Dòng điện đổi chiều.
+ Quay nhanh thì mắt thấy cả hai đèn sáng liên tục. > Hiện tượng lưu ảnh của mắt.
- Đổi cực nam châm thì không có dòng điện. > Vẫn có dòng điện.
- Thay nam châm bằng thanh gỗ thì kết quả vẫn như cũ. > Gỗ không có từ trường.
?ds Một khung dây dẫn kín quay đều trong từ trường của nam châm, nối với mạch ngoài qua vành khuyên và chổi quét.
+ Số đường sức từ xuyên qua khung dây luân phiên tăng, giảm. > Do vị trí của khung thay đổi.
+ Dòng điện trong khung là dòng điện xoay chiều. > Chiều dòng điện thay đổi luân phiên.
- Khung dây quay tạo ra dòng điện, nam châm quay thì không. > Cả hai cách đều được.
- Máy tự quay mãi mà không cần cung cấp năng lượng. > Cần cơ năng từ bên ngoài.
?so Nam châm điện đặt trong cuộn dây kín nối với điện kế. Đóng rồi ngắt công tắc của nam châm điện 4 lần. Kim điện kế lệch tất cả bao nhiêu lần? | 8 | lần
> Mỗi lần đóng hoặc ngắt, kim lệch một lần: 4 · 2 = 8.
?so Cuộn dây kín nối với hai LED mắc song song ngược cực. Đưa nhanh nam châm vào rồi rút nhanh ra, làm như vậy 5 lần. Mỗi đèn LED lóe sáng bao nhiêu lần? | 5 | lần
> Mỗi lần đưa vào một đèn sáng, mỗi lần rút ra đèn kia sáng, nên mỗi đèn sáng 5 lần.
?so Máy phát điện nhận cơ năng 500 J mỗi giây, hiệu suất 84%. Công suất điện phát ra là bao nhiêu? | 420 | W
> 500 · 84% = 420.
?tl Mô tả thí nghiệm dùng nam châm điện để tạo dòng điện cảm ứng mà không có bộ phận nào chuyển động.
> Đặt nam châm điện cạnh (hoặc trong lòng) cuộn dây kín nối với đèn LED. Khi đóng công tắc, từ trường từ 0 tăng lên, số đường sức từ qua cuộn dây tăng, LED lóe sáng. Khi dòng điện ổn định LED tắt. Khi ngắt công tắc, số đường sức từ giảm, LED ngược cực lóe sáng.
?tl Giải thích vì sao nhà máy thủy điện, nhiệt điện, điện gió tuy dùng nguồn năng lượng khác nhau nhưng đều có máy phát điện giống nhau về nguyên tắc.
> Các nhà máy đều dùng năng lượng ban đầu (nước, hơi nước, gió) để quay tua bin. Tua bin làm quay roto của máy phát, số đường sức từ qua cuộn dây biến thiên, sinh ra dòng điện xoay chiều nhờ cảm ứng điện từ.
# nc | Bài tập vận dụng | Nâng cao | 30
? Khung dây kín rơi thẳng đứng trong vùng có từ trường đều (không đổi, mặt khung luôn vuông góc đường sức và nằm trọn trong vùng). Trong khung
= không có dòng điện cảm ứng
- có dòng điện cảm ứng tăng dần
- có dòng điện xoay chiều
- có dòng điện một chiều lớn
> Số đường sức từ qua khung không đổi.
? Khung dây kín đi từ ngoài vào một vùng có từ trường, qua vùng đó rồi ra ngoài. Dòng điện cảm ứng xuất hiện khi
= khung đang đi vào và đang đi ra khỏi vùng từ trường
- khung nằm hoàn toàn bên trong vùng từ trường đều
- khung ở hoàn toàn bên ngoài vùng từ trường
- khung dừng lại ở giữa vùng từ trường
> Lúc đó số đường sức từ qua khung thay đổi.
? Kim điện kế lệch sang phải khi đưa cực Bắc của nam châm lại gần một đầu cuộn dây kín. Khi đưa cực Bắc ra xa đầu đó, kim điện kế
= lệch sang trái
- vẫn lệch sang phải
- đứng yên ở vạch 0
- lệch sang phải nhiều hơn
> Số đường sức từ chuyển từ tăng sang giảm nên dòng điện cảm ứng đổi chiều.
? Ghi-ta điện có các cuộn dây quấn quanh nam châm đặt dưới dây đàn bằng thép. Khi gảy đàn
= dây đàn bị nhiễm từ dao động làm từ trường qua cuộn dây biến thiên
- dây đàn phát ra dòng điện từ tay người chơi
- cuộn dây rung mạnh và phát ra âm thanh
- nam châm hút đứt dây đàn
> Tạo tín hiệu điện đưa ra loa. Dây ni-lông không dùng được.
?ds Bạn Minh làm đèn lắc tay: nam châm trượt qua lại trong ống có quấn 500 vòng dây nối với hai LED ngược cực.
+ Lắc càng nhanh đèn càng sáng. > Số đường sức từ biến thiên nhanh.
+ Năng lượng thắp sáng lấy từ cơ bắp của người lắc. > Cơ năng thành điện năng.
- Dùng 50 vòng dây đèn sẽ sáng hơn 500 vòng. > Hiệu điện thế giảm 10 lần.
- Khi ngừng lắc, đèn vẫn sáng mãi. > Cần có bộ phận tích điện mới sáng thêm được một lúc.
?so Máy phát điện gia đình có công suất phát điện 2 kW chạy liên tục 3 giờ. Điện năng máy cung cấp là bao nhiêu kWh? | 6 | kWh
> 2 · 3 = 6.
?tl Thiết kế mô hình máy phát điện gió mini từ vật liệu dễ kiếm: nêu vật liệu, các bước và cách kiểm tra.
> Vật liệu: nam châm viên, dây đồng tráng men (khoảng 400 vòng), ống giấy, trục que tre, cánh quạt bìa cứng, 2 đèn LED.<br>Các bước: quấn dây quanh khung, gắn nam châm vào trục quay trong lòng khung, gắn cánh quạt vào trục, cạo men hai đầu dây và nối hai LED ngược cực.<br>Kiểm tra: dùng quạt điện thổi, quan sát đèn. Nếu không sáng: tăng số vòng, dùng nam châm mạnh hơn, cho quay nhanh hơn, kiểm tra mối nối.
?tl Khi mất điện, gia đình dùng máy phát chạy xăng đặt trong phòng kín. Nêu nguyên tắc hoạt động của máy và cảnh báo an toàn.
> Xăng cháy làm động cơ quay roto, cảm ứng điện từ tạo ra dòng điện xoay chiều. Máy thải khí CO không màu, không mùi, rất độc, trong phòng kín có thể gây tử vong. Phải đặt máy ngoài trời, nơi thoáng; không đổ xăng khi máy đang chạy; ngắt cầu dao điện lưới trước khi dùng.
""")
