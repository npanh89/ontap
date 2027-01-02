from thpt import bai
B = bai("sinh11", 20, "Sinh trưởng và phát triển ở thực vật", "🌳", """
🌳 | Mô phân sinh | Đỉnh, bên, lóng
🪵 | Sơ cấp và thứ cấp | Dài ra và to ra
🧪 | Hormone thực vật | Kích thích và ức chế
🌸 | Phát triển ở cây có hoa | Tuổi, xuân hóa, quang chu kì
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Mô phân sinh
% Mô phân sinh đỉnh | Mô phân sinh bên | Mô phân sinh lóng
* Ở chồi ngọn, chồi nách, đỉnh rễ :: Mô phân sinh đỉnh
* Ở thân, rễ cây Hai lá mầm, làm cây to ra :: Mô phân sinh bên
* Ở gốc các lóng của cây Một lá mầm :: Mô phân sinh lóng
* Gồm tầng sinh mạch và tầng sinh bần :: Mô phân sinh bên
! sinh trưởng của thực vật diễn ra ở nơi có mô phân sinh, kéo dài suốt đời sống của cây.
@ Hoạt động 2. Sinh trưởng sơ cấp và thứ cấp
{{bang("Tiêu chí | Sơ cấp | Thứ cấp;;Kết quả | Tăng chiều dài thân, rễ | Tăng đường kính thân, rễ;;Mô phân sinh | Đỉnh và lóng | Bên (tầng sinh mạch, tầng sinh bần);;Nhóm cây | Một lá mầm và Hai lá mầm | Chủ yếu Hai lá mầm thân gỗ")}}
: a) Ngọn cây ổi dài thêm 10 cm là sinh trưởng [[sơ cấp|thứ cấp]].
: b) Thân cây xoài to ra theo năm là sinh trưởng [[thứ cấp|sơ cấp]].
: c) Tầng sinh mạch tạo mạch gỗ thứ cấp vào [[phía trong|phía ngoài]] và mạch rây thứ cấp ra [[phía ngoài|phía trong]].
: d) Mỗi năm, cây gỗ ở vùng có mùa rõ rệt thường tạo thêm [[một|hai|bốn]] vòng gỗ gồm phần sáng và phần sẫm.
! đếm số vòng gỗ có thể ước tính tuổi cây.
@ Hoạt động 3. Hormone thực vật
Ghép mỗi vai trò nổi bật với hormone.
% Auxin | Gibberellin | Cytokinin | Abscisic acid | Ethylene
* Gây ưu thế ngọn, kích thích ra rễ :: Auxin
* Kéo dài lóng thân, phá trạng thái ngủ của hạt :: Gibberellin
* Kích thích phân chia tế bào, tạo chồi, làm chậm già hóa :: Cytokinin
* Đóng khí khổng khi khô hạn, duy trì trạng thái ngủ của hạt :: Abscisic acid
* Thúc quả chín, gây rụng lá :: Ethylene
! nhóm kích thích: auxin, gibberellin, cytokinin. Nhóm ức chế: abscisic acid, ethylene.
@ Hoạt động 4. Phát triển ở cây có hoa
{{chuoi("Hạt > Cây non > Cây trưởng thành > Ra hoa, tạo quả > Già, chết")}}
% Tuổi của cây | Xuân hóa | Quang chu kì
* Cà chua ra hoa khi có khoảng 14 lá :: Tuổi của cây
* Lúa mì mùa đông cần qua giai đoạn lạnh mới ra hoa :: Xuân hóa
* Cây cúc ra hoa khi ngày ngắn, đêm dài :: Quang chu kì
! phytochrome là sắc tố cảm nhận quang chu kì, gồm dạng `P730` (P đỏ xa) và `P660` (P đỏ).
@@ II. Luyện tập
@ Bài 1. Cây ngày ngắn, ngày dài, trung tính
% Ngày ngắn | Ngày dài | Trung tính
* Cúc, cà phê, đậu tương :: Ngày ngắn
* Thanh long, lúa mì, củ cải đường :: Ngày dài
* Cà chua, hướng dương, lạc :: Trung tính
@ Bài 2. Tương quan hormone
: a) Mô nuôi cấy có tỉ lệ auxin/cytokinin cao thì tạo [[rễ|chồi|hoa]], tỉ lệ này thấp thì tạo [[chồi|rễ|quả]].
: b) Hạt nảy mầm khi gibberellin [[tăng|giảm]] và abscisic acid [[giảm|tăng]].
: c) Quả đang xanh có auxin nhiều hơn ethylene. Khi quả chín, ethylene [[tăng|giảm]].
@w Bài 3. Bấm ngọn
Giải thích vì sao bấm ngọn cây bí, cây mồng tơi lại ra nhiều nhánh.
> Chồi ngọn sinh auxin, auxin chuyển xuống dưới ức chế chồi bên (ưu thế ngọn). Khi bấm ngọn, nguồn auxin giảm, tương quan cytokinin/auxin ở chồi bên tăng nên chồi bên phát triển, cây ra nhiều nhánh.
@@ III. Vận dụng
@ Bài 4. Chọn hormone phù hợp
% Auxin | Gibberellin | Ethylene
* Giâm cành hoa hồng cho nhanh ra rễ :: Auxin
* Làm chuối, cà chua chín đồng loạt :: Ethylene
* Phá ngủ cho củ khoai tây giống :: Gibberellin
* Tạo nho không hạt, quả to :: Gibberellin
@w Bài 5. Thắp đèn cho thanh long
Nông dân Bình Thuận thắp đèn ban đêm cho thanh long vào mùa có ngày ngắn. Giải thích cơ sở khoa học.
> Thanh long là cây ngày dài, chỉ ra hoa khi đêm ngắn hơn một mức tới hạn. Mùa đông ngày ngắn, đêm dài nên cây không ra hoa. Thắp đèn ban đêm làm ngắt quãng đêm dài, cây nhận tín hiệu như ngày dài nên ra hoa trái vụ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Sinh trưởng của thực vật có đặc điểm
= diễn ra tại mô phân sinh và kéo dài suốt đời sống
- diễn ra ở mọi tế bào với tốc độ như nhau
- dừng lại khi cây ra lá đầu tiên
- chỉ diễn ra ở lá
> Thực vật có sinh trưởng không giới hạn nhờ mô phân sinh.
? Mô phân sinh đỉnh có ở
= đỉnh thân, chồi nách, đỉnh rễ
- lớp giữa của lá
- gốc các lóng thân
- vỏ quả
> Mô phân sinh đỉnh giúp thân, rễ dài ra.
? Mô phân sinh lóng có ở cây
= ngô
- ổi
- xoài
- đậu tương
> Mô phân sinh lóng đặc trưng cho cây Một lá mầm như ngô, lúa, tre.
? Sinh trưởng thứ cấp làm
= tăng đường kính thân và rễ
- tăng chiều dài thân và rễ
- tăng số lượng lá
- kéo dài lóng thân
> Do mô phân sinh bên hoạt động.
? Tầng sinh mạch tạo ra
= mạch gỗ thứ cấp và mạch rây thứ cấp
- lá và chồi nách
- lông hút và chóp rễ
- hoa và quả
> Mạch gỗ ở phía trong, mạch rây ở phía ngoài.
? Hormone thực vật là
= chất hữu cơ do cây tạo ra, với nồng độ rất thấp điều tiết hoạt động sống
- chất vô cơ do rễ hút từ đất với lượng lớn
- chất hữu cơ cung cấp năng lượng chính cho cây
- enzyme phân giải tinh bột trong hạt
> Hormone được vận chuyển trong cây, tính chuyên hóa thấp hơn hormone động vật bậc cao.
? Hormone thuộc nhóm ức chế sinh trưởng là
= abscisic acid
- auxin
- gibberellin
- cytokinin
> Ethylene cũng thường được xếp vào nhóm này.
? Hormone ở dạng khí, kích thích quả chín là
= ethylene
- auxin
- cytokinin
- abscisic acid
> Ethylene khuếch tán trong không khí nên quả chín làm quả xanh bên cạnh nhanh chín.
? Auxin được tổng hợp chủ yếu ở
= đỉnh chồi và lá non
- lá già
- quả chín
- mạch gỗ
> Từ đó auxin được vận chuyển xuống rễ.
? Chất thường được dùng để kích thích cành giâm ra rễ là
= auxin
- ethylene
- abscisic acid
- chất ức chế gibberellin
> Ví dụ IBA, NAA là auxin tổng hợp.
? Xuân hóa là hiện tượng cây ra hoa phụ thuộc vào
= nhiệt độ thấp
- độ dài ngày đêm
- lượng nước tưới
- độ cao của thân
> Ví dụ lúa mì mùa đông, bắp cải cần qua giai đoạn lạnh.
? Quang chu kì là
= sự ra hoa phụ thuộc vào tương quan độ dài ngày và đêm
- sự ra hoa phụ thuộc vào cường độ ánh sáng
- thời gian chiếu sáng trong một năm
- tốc độ quang hợp trong một ngày
> Theo phản ứng này chia ra cây ngày ngắn, ngày dài, trung tính.
? Cây ngày ngắn ra hoa khi
= độ dài đêm lớn hơn một mức tới hạn
- độ dài ngày lớn hơn một mức tới hạn
- nhiệt độ luôn trên 35 °C
- được chiếu sáng liên tục 24 giờ
> Thực chất đêm dài là yếu tố quyết định.
? Sắc tố tiếp nhận tín hiệu quang chu kì ở thực vật là
= phytochrome
- hemoglobin
- carotenoid
- anthocyanin
> Phytochrome chuyển đổi qua lại giữa dạng hấp thụ ánh sáng đỏ và đỏ xa.
? Giai đoạn nào đánh dấu cây chuyển từ sinh trưởng sinh dưỡng sang sinh sản?
= Ra hoa
- Nảy mầm
- Ra lá thật đầu tiên
- Rụng lá mầm
> Mô phân sinh đỉnh chuyển sang tạo hoa.
? Yếu tố bên ngoài nào vừa là nguyên liệu vừa ảnh hưởng tới mọi giai đoạn sinh trưởng của cây?
= Nước
- Tiếng ồn
- Hormone
- Kiểu gene
> Nước là nguyên liệu quang hợp, dung môi, tạo sức trương. Hormone và gene là yếu tố bên trong.
?ds So sánh sinh trưởng sơ cấp và thứ cấp.
+ Sinh trưởng sơ cấp có ở cả cây Một lá mầm và Hai lá mầm. > Mọi cây đều dài ra nhờ mô phân sinh đỉnh.
- Cây lúa có tầng sinh mạch nên thân to dần theo năm. > Lúa là cây Một lá mầm, không có tầng sinh mạch.
+ Tầng sinh bần tạo lớp bần bảo vệ thân. > Tầng sinh bần tạo bần phía ngoài và thịt vỏ phía trong.
- Sinh trưởng thứ cấp do mô phân sinh đỉnh tạo ra. > Do mô phân sinh bên.
?ds Xét vai trò của hormone.
+ Gibberellin kích thích thân dài ra. > Tăng phân chia, dãn dài tế bào ở lóng.
+ Cytokinin làm chậm sự già hóa của lá. > Lá cắt rời xử lí cytokinin xanh lâu hơn.
- Abscisic acid làm khí khổng mở rộng khi cây thiếu nước. > Abscisic acid làm khí khổng đóng.
- Nồng độ auxin càng cao thì cây càng phát triển tốt. > Nồng độ quá cao gây ức chế, thậm chí làm chết cây.
?ds Xét các nhân tố chi phối sự ra hoa.
+ Cây cà chua ra hoa chủ yếu theo tuổi cây. > Cây trung tính không phụ thuộc độ dài ngày.
+ Một số cây chỉ ra hoa sau thời gian nhiệt độ thấp. > Đó là xuân hóa.
- Cây ngày dài ra hoa khi đêm dài hơn mức tới hạn. > Cây ngày dài ra hoa khi đêm ngắn hơn mức tới hạn.
- Dinh dưỡng không ảnh hưởng đến ra hoa. > Thừa đạm làm cây tốt lá, chậm ra hoa.
?tl Phân biệt sinh trưởng sơ cấp và sinh trưởng thứ cấp.
> Sơ cấp: do mô phân sinh đỉnh, mô phân sinh lóng; làm thân, rễ dài ra; có ở cây Một lá mầm và phần non của cây Hai lá mầm.<br>Thứ cấp: do mô phân sinh bên (tầng sinh mạch, tầng sinh bần); làm thân, rễ to ra; có ở cây Hai lá mầm, nhất là cây thân gỗ.
?tl Kể tên năm nhóm hormone thực vật, mỗi loại nêu một vai trò chính.
> Auxin: dãn dài tế bào, ưu thế ngọn, ra rễ. Gibberellin: kéo dài thân, phá ngủ. Cytokinin: phân chia tế bào, tạo chồi, làm chậm già hóa. Abscisic acid: gây ngủ của hạt, chồi, đóng khí khổng. Ethylene: thúc quả chín, rụng lá.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Quả cà chua xanh để chung với quả chuối chín sẽ nhanh chín hơn vì
= chuối chín tỏa ra ethylene
- chuối chín tỏa ra oxygen
- chuối chín hút hết nước của cà chua
- cà chua nhận auxin từ chuối
> Ethylene là hormone dạng khí, thúc đẩy quá trình chín.
? Muốn có cây lấy gỗ cao, thẳng, người trồng rừng thường
= không bấm ngọn, tỉa bớt cành bên
- bấm ngọn từ khi cây còn nhỏ
- cắt hết rễ bên
- thu hoạch khi cây vừa ra lá
> Giữ chồi ngọn để duy trì ưu thế ngọn, tỉa cành để gỗ ít mắt.
? Với cây chè, cây hoa cần nhiều cành, người ta thường bấm ngọn để
= loại bỏ ưu thế ngọn, chồi bên phát triển
- tăng lượng auxin ở ngọn
- làm cây ngừng quang hợp
- cây chỉ phát triển theo chiều cao
> Nhiều chồi bên cho nhiều búp, nhiều hoa.
? Hạt lúa mới thu hoạch thường khó nảy mầm do
= hàm lượng abscisic acid cao, gibberellin thấp
- hàm lượng gibberellin cao, abscisic acid thấp
- hàm lượng auxin bằng 0
- phôi chưa hình thành
> Tỉ lệ giữa hai hormone quyết định trạng thái ngủ của hạt.
? Cúc là cây ngày ngắn. Muốn cúc chưa ra hoa vào mùa thu để bán dịp Tết, người ta
= thắp đèn vào ban đêm trong một thời gian
- che tối thêm vào ban ngày
- hạ nhiệt độ xuống dưới 0 °C
- ngừng tưới nước hoàn toàn
> Thắp đèn làm đêm bị ngắt quãng nên cúc không ra hoa sớm. Dừng thắp đèn đúng lúc, cây sẽ ra hoa.
? Nông dân trồng mía thắp đèn đêm hoặc bắn pháo sáng ban đêm vào mùa thu để
= ngăn mía ra hoa, tránh giảm lượng đường
- kích thích mía ra hoa sớm
- giúp mía quang hợp cả đêm
- diệt sâu đục thân
> Mía là cây ngày ngắn. Ra hoa làm tiêu hao đường trong thân.
? Một cây có đêm tới hạn là 13 giờ và là cây ngày ngắn. Cây ra hoa trong chế độ sáng – tối nào?
= 10 giờ sáng – 14 giờ tối liên tục
- 12 giờ sáng – 12 giờ tối
- 14 giờ sáng – 10 giờ tối
- 16 giờ sáng – 8 giờ tối
> Cây ngày ngắn cần đêm liên tục dài hơn đêm tới hạn: 14 > 13.
? Khi đêm dài 14 giờ bị ngắt giữa chừng bởi vài phút chiếu sáng đỏ, cây ngày ngắn (đêm tới hạn 13 giờ) sẽ
= không ra hoa
- ra hoa sớm hơn
- ra hoa nhiều hơn
- chết ngay
> Hai đoạn tối, mỗi đoạn đều ngắn hơn 13 giờ. Cây cần đêm liên tục.
? Thân cây gỗ bị bóc một khoanh vỏ quanh thân (đến tầng sinh mạch). Sau một thời gian, mép vỏ phía trên phình to vì
= chất hữu cơ từ lá theo mạch rây bị ứ lại
- nước từ rễ bị ứ lại
- mô phân sinh đỉnh chuyển xuống
- vòng gỗ mới mọc ở ngoài vỏ
> Mạch rây nằm trong phần vỏ bị bóc. Dòng mạch gỗ bên trong vẫn hoạt động.
? Trên lát cắt thân gỗ, vòng sáng rộng, vòng sẫm hẹp. Vòng sáng được tạo vào
= mùa mưa, nước nhiều, mạch gỗ có đường kính lớn
- mùa khô, mạch gỗ có đường kính nhỏ
- ban đêm
- năm cây ra hoa
> Gỗ sớm có mạch rộng, thành mỏng nên màu sáng. Gỗ muộn mạch hẹp, thành dày nên sẫm.
? Một vòng gỗ rất hẹp ở năm thứ 8 cho thấy năm đó
= điều kiện sống không thuận lợi, ví dụ hạn hán
- cây ra nhiều lá nhất
- mưa nhiều và đất giàu dinh dưỡng
- cây không có tầng sinh mạch
> Tầng sinh mạch hoạt động kém nên tạo ít gỗ.
? Nguyên tắc nào KHÔNG đúng khi dùng chất điều hòa sinh trưởng?
= Dùng nồng độ càng cao càng hiệu quả
- Dùng đúng nồng độ, đúng thời điểm
- Chú ý sự phối hợp, đối kháng giữa các hormone
- Kết hợp cung cấp đủ nước và phân bón
> Nồng độ cao gây ức chế và có thể để lại tồn dư có hại.
?ds Nuôi cấy mô thuốc lá với các tỉ lệ auxin : cytokinin khác nhau.
+ Tỉ lệ auxin cao hơn cytokinin nhiều thì mô ra rễ. > Auxin kích thích tạo rễ.
+ Tỉ lệ cytokinin cao hơn auxin nhiều thì mô ra chồi. > Cytokinin kích thích tạo chồi.
- Khi auxin và cytokinin tương đương nhau, mô luôn chết. > Mô phát triển thành mô sẹo (callus).
- Chỉ cần một trong hai loại hormone là đủ tạo cây hoàn chỉnh. > Cần thay đổi tỉ lệ cả hai ở từng giai đoạn.
?ds Ba lô đậu lùn cùng giống: lô 1 phun nước, lô 2 phun gibberellin nồng độ thích hợp, lô 3 phun chất ức chế tổng hợp gibberellin.
+ Lô 1 là đối chứng. > Lô này chỉ phun nước.
+ Lô 2 có thân cao nhất. > Gibberellin kích thích kéo dài lóng.
- Lô 3 cao hơn lô 1. > Thiếu gibberellin nên lô 3 thấp hơn hoặc bằng lô 1.
- Cây cao lên nhờ gibberellin sẽ truyền tính trạng cao cho đời sau. > Gibberellin không làm đổi kiểu gene của cây.
?so Một cây thông có 32 vòng gỗ ở mặt cắt sát gốc và 26 vòng ở độ cao 3 m. Cây cần khoảng bao nhiêu năm để cao đến 3 m? | 6 | năm
> Tuổi cây 32 năm, phần thân ở độ cao 3 m có 26 tuổi, nên mất 32 − 26 = 6 (năm).
?so Thân một cây gỗ có đường kính 20 cm khi 10 tuổi và 44 cm khi 22 tuổi. Trung bình mỗi năm đường kính tăng bao nhiêu cm? | 2 | cm
> (44 − 20) : (22 − 10) = 24 : 12 = 2 (cm/năm).
?so Cần pha 2 lít dung dịch auxin nồng độ 50 mg/L để ngâm cành giâm. Khối lượng auxin cần dùng là bao nhiêu mg? | 100 | mg
> 50 · 2 = 100 (mg).
?tl Trình bày ba ứng dụng hiểu biết về sinh trưởng, phát triển trong trồng trọt liên quan đến ánh sáng, nhiệt độ, hormone.
> Ánh sáng: thắp đèn cho thanh long ra hoa trái vụ, cho cúc nở chậm. Nhiệt độ: xử lí lạnh củ giống hoa li, loa kèn để ra hoa đúng dịp. Hormone: dùng auxin kích thích cành giâm ra rễ, gibberellin phá ngủ khoai tây, ethylene thúc quả chín.
?tl Vì sao không nên dùng cây dứa hay quả đã phun chất điều hòa sinh trưởng tổng hợp khi chưa đủ thời gian cách li?
> Chất tổng hợp không bị enzyme của cây phân giải nhanh như hormone tự nhiên nên có thể tồn dư trong nông sản, gây hại sức khỏe khi tích lũy. Cần dùng chất được phép, đúng liều lượng, đủ thời gian cách li trước khi thu hoạch.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một cây ngày dài có đêm tới hạn 11 giờ. Chế độ nào làm cây ra hoa?
= 9 giờ sáng – 15 giờ tối, giữa đêm chiếu ánh sáng đỏ
- 9 giờ sáng – 15 giờ tối liên tục
- 10 giờ sáng – 14 giờ tối liên tục
- 12 giờ sáng – 12 giờ tối liên tục
> Ngắt đêm bằng ánh sáng đỏ chia đêm thành hai đoạn 7,5 giờ, đều ngắn hơn 11 giờ nên cây ngày dài ra hoa.
? Trong thí nghiệm ngắt đêm, chiếu lần lượt ánh sáng đỏ rồi đỏ xa. Cây ngày ngắn phản ứng theo lần chiếu cuối (đỏ xa) nên
= vẫn ra hoa như khi đêm không bị ngắt
- không ra hoa
- chết vì ánh sáng đỏ xa
- chuyển thành cây ngày dài
> Ánh sáng đỏ xa đưa phytochrome trở về dạng `P660`, hủy tác dụng của ánh sáng đỏ.
? Một đinh được đóng vào thân cây gỗ ở độ cao 1 m. Sau 10 năm cây cao thêm 5 m. Khoảng cách từ đinh đến mặt đất
= vẫn khoảng 1 m
- khoảng 6 m
- khoảng 3,5 m
- khoảng 2 m
> Thân chỉ dài ra ở phần ngọn nhờ mô phân sinh đỉnh, phần thân đã hình thành không kéo dài nữa.
? Cắt ngọn một cây rồi bôi lên vết cắt chất bột chứa auxin. Chồi bên của cây
= tiếp tục bị ức chế
- phát triển rất mạnh
- biến thành rễ
- rụng ngay lập tức
> Auxin thay thế vai trò của chồi ngọn trong ưu thế ngọn.
?ds Hai cây bàng cùng tuổi: cây 1 mọc giữa rừng rậm, cây 2 mọc đơn lẻ giữa đồng trống.
+ Cây 1 thường cao, thân thẳng, ít cành dưới. > Cây vươn lên lấy ánh sáng, cành dưới thiếu sáng rụng sớm.
+ Cây 2 thường có tán rộng, nhiều cành thấp. > Ánh sáng đủ ở mọi phía.
- Khác biệt này chứng tỏ hai cây có kiểu gene khác nhau. > Môi trường cũng tạo ra khác biệt hình thái.
- Cây 1 không có sinh trưởng thứ cấp. > Cả hai đều là cây thân gỗ Hai lá mầm, có sinh trưởng thứ cấp.
?so Một cây tre tăng trưởng trung bình 2,5 cm mỗi giờ. Để cao thêm 9 m trong điều kiện đó, cây cần bao nhiêu ngày? | 15 | ngày
> 900 : 2,5 = 360 (giờ); 360 : 24 = 15 (ngày).
?tl Một người trồng hoa loa kèn muốn hoa nở vào đầu tháng 4 thay vì để hoa nở tự nhiên muộn hơn. Dựa vào xuân hóa, hãy đề xuất quy trình và lưu ý.
> Bảo quản củ giống ở nhiệt độ thấp (khoảng 5–10 °C) trong vài tuần để hoàn thành xuân hóa, sau đó trồng vào thời điểm tính lùi từ ngày cần nở hoa. Giữ nhiệt độ, nước, ánh sáng thích hợp. Lưu ý: nhiệt độ quá thấp làm hỏng củ; cần thử với số lượng nhỏ trước; điều chỉnh bằng che phủ hoặc tưới khi cây phát triển nhanh hay chậm hơn dự kiến.
?tl Một cành có 6 chồi bên. Hãy thiết kế thí nghiệm chứng minh auxin từ chồi ngọn ức chế chồi bên.
> Chia cây cùng giống, cùng tuổi thành ba lô: lô 1 để nguyên ngọn; lô 2 cắt ngọn, bôi chất nền (lanolin) không có auxin; lô 3 cắt ngọn, bôi chất nền có auxin. Chăm sóc như nhau, sau 2 tuần đếm và đo chồi bên. Nếu chồi bên ở lô 2 phát triển mạnh, còn lô 1 và lô 3 bị ức chế thì auxin từ ngọn là nguyên nhân gây ưu thế ngọn.
""")
