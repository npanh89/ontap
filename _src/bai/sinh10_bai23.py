from thpt import bai
B = bai("sinh10", 23, "Thực hành: Một số phương pháp nghiên cứu vi sinh vật thông dụng, tìm hiểu về các sản phẩm công nghệ vi sinh vật và làm một số sản phẩm lên men từ vi sinh vật", "🥛", """
🔬 | Quan sát vi khuẩn | Làm tiêu bản sữa chua, nước dưa
🥛 | Làm sữa chua | Lên men lactic từ sữa
🥬 | Làm dưa chua | Lên men lactic từ rau cải
📰 | Tìm hiểu sản phẩm | Thu thập tư liệu, viết báo cáo
""", r"""
@@ I. Chuẩn bị và quy trình
@ Hoạt động 1. Làm tiêu bản quan sát vi khuẩn trong sữa chua
: a) Lấy một thìa sữa chua [[không đường|đông lạnh|đã hấp chín]] pha với 10 mL nước cất, khuấy đều.
: b) Nhỏ một giọt dịch lên [[lam kính|lamen|đĩa Petri]], đậy [[lamen|lam kính|nắp đĩa]] và thấm bớt nước thừa.
: c) Quan sát ở vật kính [[10× rồi chuyển sang vật kính lớn hơn|100× rồi chuyển sang 10×|4× là đủ]].
: d) Thấy vi khuẩn lactic có dạng que hoặc cầu, đứng riêng rẽ hoặc xếp thành [[chuỗi|hai hàng đối xứng|hình xoắn ốc]].
@ Hoạt động 2. Mục đích từng thao tác khi làm sữa chua
% Để vi khuẩn lactic không bị chết vì nóng | Cung cấp vi khuẩn lactic giống | Tạo nhiệt độ thích hợp cho lên men | Làm chậm lên men, giữ sữa không quá chua
* Pha sữa bằng nước ấm 50–55 °C, không dùng nước sôi khi cho men :: Để vi khuẩn lactic không bị chết vì nóng
* Thêm một hộp sữa chua vào sữa đã pha :: Cung cấp vi khuẩn lactic giống
* Ủ ở khoảng 40 °C trong 8–10 giờ :: Tạo nhiệt độ thích hợp cho lên men
* Cho sữa chua đã đông vào tủ lạnh :: Làm chậm lên men, giữ sữa không quá chua
! sữa đông lại vì lactic acid làm pH giảm, protein của sữa bị biến tính và kết tủa.
@ Hoạt động 3. Mục đích từng thao tác khi làm dưa chua
% Giảm lượng nước trong rau, dưa giòn | Cung cấp nguồn carbon cho vi khuẩn lactic | Tạo môi trường kị khí, ức chế vi khuẩn gây thối
* Phơi cải héo trước khi muối :: Giảm lượng nước trong rau, dưa giòn
* Thêm một ít đường vào nước muối :: Cung cấp nguồn carbon cho vi khuẩn lactic
* Nén chặt, để nước ngập hết rau và đậy kín :: Tạo môi trường kị khí, ức chế vi khuẩn gây thối
! muối rút nước và đường từ rau ra, đồng thời hạn chế vi khuẩn gây thối lúc đầu.
@@ II. Xử lí kết quả
@ Bài 1. So sánh trước và sau lên men
% Tăng | Giảm
* Độ chua của sữa :: Tăng
* Độ pH của sữa :: Giảm
* Độ đặc của sữa :: Tăng
* Lượng đường trong sữa :: Giảm
@ Bài 2. Tìm nguyên nhân thất bại
% Men bị chết vì sữa quá nóng | Nhiệt độ ủ quá thấp | Ủ quá lâu | Dụng cụ nhiễm vi sinh vật lạ
* Sữa không đông, để thêm nhiều giờ cũng không chua :: Men bị chết vì sữa quá nóng
* Sữa đông rất chậm, sau khi ủ ấm thì đông :: Nhiệt độ ủ quá thấp
* Sữa chua gắt, tách nước nhiều :: Ủ quá lâu
* Sữa có mùi lạ, nổi đốm mốc :: Dụng cụ nhiễm vi sinh vật lạ
@w Bài 3. Viết kết luận
Dưa chua và sữa chua đều dựa trên quá trình nào? Giải thích vì sao hai sản phẩm đều có vị chua và để được lâu hơn nguyên liệu ban đầu.
> Cả hai dựa trên lên men lactic: vi khuẩn lactic biến đường thành lactic acid trong điều kiện thiếu oxygen. Lactic acid tạo vị chua; pH thấp ức chế phần lớn vi khuẩn gây thối nên sản phẩm giữ được lâu hơn.
@@ III. Vận dụng
@w Bài 4. Báo cáo tìm hiểu sản phẩm
Chọn một sản phẩm công nghệ vi sinh vật (rượu, bia, kháng sinh, vaccine, phân vi sinh…). Viết 5 đến 7 dòng: vi sinh vật sử dụng, nguyên liệu, quá trình chính, công dụng, lưu ý khi dùng.
> Ví dụ nước tương: nấm mốc Aspergillus oryzae; đậu nành, bột mì, muối; nấm mốc tiết protease, amylase phân giải protein và tinh bột, sau đó ủ với nước muối nhiều tháng; dùng làm gia vị giàu amino acid; chọn sản phẩm rõ nguồn gốc, không dùng quá mặn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Khi làm sữa chua, hộp sữa chua thêm vào sữa có vai trò
= cung cấp giống vi khuẩn lactic
- cung cấp đường cho sữa
- làm nguội sữa nhanh hơn
- tạo màu trắng cho sản phẩm
> Vi khuẩn lactic từ hộp men sinh sôi và lên men sữa.
? Nhiệt độ ủ sữa chua thích hợp là khoảng
= 40 °C
- 4 °C
- 80 °C
- 100 °C
> Vi khuẩn lactic làm sữa chua sinh trưởng tốt ở khoảng 40 đến 45 °C.
? Sữa đông lại khi lên men vì
= lactic acid làm protein của sữa kết tủa
- đường trong sữa kết tinh
- nước trong sữa bay hơi hết
- chất béo trong sữa đóng băng
> pH giảm làm casein đông tụ.
? Khi làm dưa chua, cần để nước ngập kín rau nhằm
= tạo điều kiện kị khí cho vi khuẩn lactic
- cung cấp oxygen cho vi khuẩn lactic
- làm rau xanh trở lại
- làm tăng nhiệt độ của bình
> Thiếu oxygen, nấm mốc và nhiều vi khuẩn gây thối bị hạn chế.
? Phơi héo rau trước khi muối dưa giúp
= giảm lượng nước trong rau, dưa giòn và ít bị khú
- tăng lượng nước trong rau
- tiêu diệt toàn bộ vi khuẩn lactic trên rau
- tăng lượng protein trong rau
> Nồng độ đường trong rau tăng lên, thuận lợi cho lên men.
? Thêm đường khi muối dưa là để
= cung cấp nguyên liệu lên men cho vi khuẩn lactic
- làm dưa có vị ngọt khi ăn
- diệt vi khuẩn lactic
- làm nước muối có màu vàng
> Nhất là với loại rau có ít đường.
? Vi khuẩn lactic trong dưa chua có nguồn gốc chủ yếu từ
= bề mặt lá rau
- muối hạt
- nước đun sôi để nguội
- thành bình thủy tinh đã khử trùng
> Vì vậy không chần rau bằng nước sôi trước khi muối.
? Làm tiêu bản quan sát vi khuẩn sữa chua, cần pha loãng sữa chua với nước cất để
= các tế bào tách rời nhau, dễ quan sát
- nuôi vi khuẩn phát triển nhanh
- tiêu diệt vi khuẩn
- làm vi khuẩn phồng to gấp nhiều lần
> Mẫu quá đặc thì tế bào và protein sữa che lấp nhau.
? Sữa chua sau khi đông được cho vào tủ lạnh nhằm
= kìm hãm hoạt động của vi khuẩn lactic
- tiêu diệt hết vi khuẩn lactic
- làm vi khuẩn lactic sinh sản mạnh hơn
- chuyển lactic acid thành đường
> Nhiệt độ thấp làm chậm lên men, sữa không bị quá chua.
? Sản phẩm nào sau đây KHÔNG phải sản phẩm của quá trình lên men nhờ vi sinh vật?
= Nước cam vắt
- Nem chua
- Dưa cải muối
- Rượu nếp
> Nước cam vắt là dịch quả tươi.
? Sản phẩm của lên men lactic làm pH môi trường
= giảm
- tăng
- không đổi
- tăng rồi trở về ban đầu
> Lactic acid là acid nên pH giảm.
? Dụng cụ làm sữa chua cần được tráng nước sôi và để khô nhằm
= hạn chế vi sinh vật lạ nhiễm vào sữa
- làm sữa nóng lâu hơn
- diệt vi khuẩn lactic trong men
- làm tăng lượng đường của sữa
> Vi sinh vật lạ có thể làm hỏng mẻ sữa hoặc gây bệnh.
?ds Xét quy trình làm sữa chua.
+ Có thể dùng sữa chua mẻ trước làm men cho mẻ sau. > Trong đó vẫn còn vi khuẩn lactic sống.
- Dùng sữa chua đã tiệt trùng ở nhiệt độ cao làm men vẫn được. > Vi khuẩn đã chết.
+ Không nên lắc, di chuyển lọ sữa khi đang ủ. > Làm vỡ khối đông, sữa bị tách nước.
- Sữa càng chua chứng tỏ lượng đường càng tăng. > Đường bị biến thành lactic acid nên giảm.
?ds Xét quy trình muối dưa.
+ Nồng độ muối quá cao làm lên men chậm. > Vi khuẩn lactic cũng bị ức chế.
+ Dưa mới muối 1 đến 2 ngày còn xanh, cay thì chưa nên ăn. > Lúc đầu nitrite trong dưa tăng cao, khi dưa chín vàng thì giảm.
- Nên mở nắp bình liên tục cho thoáng. > Làm oxygen vào, nấm váng phát triển.
- Váng trắng nổi trên mặt bình là vi khuẩn lactic. > Chủ yếu là nấm men, nấm mốc hiếu khí.
?tl Trình bày các bước làm sữa chua từ sữa đặc có đường.
> Khử trùng dụng cụ. Pha sữa đặc với nước ấm 50 đến 55 °C, khuấy đều. Cho một hộp sữa chua (để hết lạnh) vào, khuấy nhẹ. Rót vào lọ, đậy nắp. Ủ khoảng 40 °C trong 8 đến 10 giờ, không lắc. Khi sữa đông, cho vào tủ lạnh.
?tl Nêu cách làm tiêu bản và quan sát vi khuẩn trong sữa chua.
> Pha một thìa sữa chua không đường với 10 mL nước cất, khuấy đều. Dùng ống hút nhỏ một giọt lên lam kính, đậy lamen, thấm nước thừa. Quan sát ở vật kính 10× để tìm vùng rõ, chuyển sang vật kính lớn hơn, vẽ hình dạng, cách sắp xếp vi khuẩn.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Một bạn cho men vào sữa đang ở 90 °C, ủ 10 giờ sữa vẫn lỏng. Cách khắc phục cho mẻ sau là
= để sữa nguội còn khoảng 40 đến 50 °C rồi mới cho men
- đun sữa nóng hơn nữa trước khi cho men
- cho sữa vào tủ lạnh ngay sau khi cho men
- bỏ hẳn bước cho men vào sữa
> Nhiệt độ cao đã giết chết vi khuẩn lactic.
? Vì sao không dùng sữa có chứa dư lượng kháng sinh để làm sữa chua?
= Kháng sinh ức chế vi khuẩn lactic nên sữa không lên men được
- Kháng sinh làm sữa có quá nhiều đường
- Kháng sinh làm vi khuẩn lactic sinh sản quá nhanh
- Kháng sinh làm protein sữa biến mất
> Đây cũng là một cách phát hiện sữa có dư lượng kháng sinh.
? Ba bình dưa: bình 1 nước muối 3%, bình 2 nước muối 20%, bình 3 không có muối. Kết quả thường gặp là
= bình 1 chua ngon, bình 2 rất lâu chua, bình 3 dễ bị thối
- bình 1 bị thối, bình 2 chua ngon, bình 3 rất lâu chua
- cả ba bình đều chua ngon như nhau
- bình 3 chua ngon nhất vì không có muối
> Muối vừa phải hạn chế vi khuẩn gây thối mà vẫn cho vi khuẩn lactic hoạt động.
? Khi muối dưa, thêm một ít nước dưa chua cũ giúp
= dưa nhanh chua vì bổ sung vi khuẩn lactic và làm pH giảm sớm
- dưa lâu chua vì vi khuẩn lactic bị cạnh tranh
- dưa không cần muối và đường
- dưa xanh trở lại như rau tươi
> Tương tự việc cho men giống khi làm sữa chua.
? Rau cải chuyển từ xanh sang vàng khi thành dưa chủ yếu vì
= diệp lục bị biến đổi trong môi trường acid
- vi khuẩn lactic có màu vàng
- muối có màu vàng
- đường bị cháy thành caramel
> Acid làm diệp lục mất magnesium, màu xanh mất đi.
? Để so sánh ảnh hưởng của nhiệt độ ủ tới thời gian đông của sữa chua, cần giữ giống nhau các yếu tố
= loại sữa, lượng men, thể tích sữa trong lọ
- chỉ nhiệt độ ủ
- chỉ màu sắc của lọ
- không cần giữ yếu tố nào
> Chỉ thay đổi nhiệt độ thì kết quả mới đáng tin.
? Làm rượu nếp cần rắc bánh men lên cơm nếp. Trong bánh men có
= nấm mốc phân giải tinh bột và nấm men lên men rượu
- chỉ có vi khuẩn lactic
- vi khuẩn lam và tảo
- virus và vi khuẩn gây bệnh
> Tinh bột phải được đường hóa trước rồi nấm men mới lên men.
?ds Một nhóm theo dõi pH khi làm sữa chua ở ba nhiệt độ (số liệu giả định).{{bang("Thời gian | 20 °C | 42 °C | 65 °C;;0 giờ | 6,6 | 6,6 | 6,6;;4 giờ | 6,5 | 5,2 | 6,6;;8 giờ | 6,2 | 4,4 | 6,6")}}
+ Lên men nhanh nhất ở 42 °C. > pH giảm nhiều nhất.
+ Ở 65 °C vi khuẩn lactic bị ức chế hoặc chết. > pH không đổi.
- Ở 20 °C không có lên men. > pH giảm nhẹ từ 6,6 xuống 6,2, lên men chậm.
- Sau 8 giờ, mẫu ở 65 °C đông đặc nhất. > pH chưa giảm nên protein chưa đông tụ.
?so Pha nước muối dưa nồng độ 3% (khối lượng) để được 2 kg dung dịch. Cần bao nhiêu gam muối? | 60 | g
> 2 000 · 3% = 60 g.
?so Làm 2 lít sữa chua với tỉ lệ men bằng 5% thể tích. Cần bao nhiêu mL sữa chua làm men? | 100 | mL
> 2 000 · 5% = 100 mL.
?so Một giọt dịch sữa chua 0,05 mL có 400 000 vi khuẩn. 1 mL dịch có bao nhiêu triệu vi khuẩn? | 8 | triệu
> 400 000 : 0,05 = 8 000 000, tức 8 triệu vi khuẩn.
?tl Giải thích vì sao người bị viêm loét dạ dày nên hạn chế ăn dưa quá chua và người cao huyết áp nên hạn chế dưa muối mặn.
> Dưa quá chua chứa nhiều acid, làm tăng kích ứng vết loét. Dưa muối chứa nhiều NaCl, ăn nhiều làm tăng lượng `Na^+`, cơ thể giữ nước, huyết áp tăng.
?tl So sánh quy trình làm sữa chua và dưa chua về nguyên liệu, nguồn vi khuẩn, điều kiện lên men.
> Nguyên liệu: sữa (đường lactose, saccharose) và rau cải (đường trong rau, thêm đường). Nguồn vi khuẩn: men giống thêm vào; vi khuẩn có sẵn trên rau. Điều kiện: cả hai kị khí, không cần ánh sáng; sữa chua ủ khoảng 40 °C trong 8 đến 10 giờ, dưa để nhiệt độ phòng khoảng 2 đến 3 ngày, có muối.
# nc | Bài tập vận dụng | Nâng cao | 20
? Nhóm học sinh muốn chứng minh vi khuẩn lactic (chứ không phải bản thân sữa) tạo ra vị chua. Thí nghiệm đối chứng phù hợp là
= ủ lọ sữa không cho men trong cùng điều kiện
- ủ lọ sữa có gấp đôi lượng men
- ủ lọ nước lọc có men
- uống thử sữa trước khi ủ
> Hai lọ chỉ khác nhau ở có hay không có men.
? Người không tiêu hóa được lactose thường ăn sữa chua dễ chịu hơn uống sữa tươi vì
= một phần lactose đã bị vi khuẩn lactic phân giải
- sữa chua không có protein
- sữa chua có nhiều lactose hơn
- vi khuẩn lactic tạo thêm lactose trong ruột
> Lượng lactose còn lại ít hơn, vi khuẩn còn mang enzyme lactase.
?ds Một bạn làm hai lọ dưa: lọ A nén ngập nước, đậy kín; lọ B để rau nổi trên mặt nước, mở nắp. Sau 3 ngày lọ A chua thơm, lọ B có váng và mùi hôi.
+ Lọ A có điều kiện kị khí tốt hơn. > Rau ngập nước, đậy kín.
+ Váng ở lọ B gồm các vi sinh vật hiếu khí. > Chúng phát triển ở mặt thoáng.
- Lọ B hỏng vì thiếu oxygen. > Ngược lại, lọ B có nhiều oxygen.
- Dưa ở lọ B vẫn ăn được nếu thêm đường. > Dưa đã bị vi sinh vật gây thối, có thể có độc tố.
?so Đếm vi khuẩn: pha loãng sữa chua 1 triệu lần, cấy 0,1 mL được 32 khuẩn lạc. Mật độ vi khuẩn là bao nhiêu triệu tế bào trong 1 mL? | 320 | triệu
> 32 : 0,1 · 1 000 000 = 320 000 000, tức 320 triệu tế bào/mL.
?tl Thiết kế thí nghiệm tìm nồng độ muối thích hợp nhất để muối dưa cải.
> Chuẩn bị 4 lọ giống nhau, cùng khối lượng cải đã phơi héo, cùng lượng đường và nước; nồng độ muối 1%, 3%, 6%, 10%. Nén chặt, đậy kín, để cùng nơi. Mỗi ngày đo pH bằng giấy chỉ thị, ghi màu, mùi, độ giòn trong 4 ngày. Chọn nồng độ cho pH giảm nhanh, dưa vàng giòn, thơm, không váng. Lặp lại ít nhất 2 lần.
?tl Vì sao nhãn nhiều hộp sữa chua ghi "bảo quản ở 6–8 °C" và có hạn dùng ngắn hơn sữa tiệt trùng?
> Sữa chua chứa vi khuẩn lactic sống. Ở nhiệt độ cao hơn, chúng tiếp tục lên men làm sữa quá chua, tách nước, hộp phồng; nhiệt độ thấp làm chậm quá trình này nhưng không dừng hẳn nên hạn dùng ngắn. Sữa tiệt trùng đã diệt hết vi sinh vật nên để được lâu ở nhiệt độ thường.
""")
