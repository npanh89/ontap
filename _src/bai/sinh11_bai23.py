from thpt import bai
B = bai("sinh11", 23, "Thực hành: Quan sát biến thái ở động vật", "🐸", """
🐸 | Vòng đời ếch | Trứng, nòng nọc, ếch con, ếch trưởng thành
🦋 | Vòng đời bướm | Trứng, sâu, nhộng, bướm
🔍 | Quan sát | Tranh ảnh, video, mẫu vật sống
📝 | Báo cáo | Bảng mô tả và giải thích thích nghi
""", r"""
@@ I. Chuẩn bị và tiến hành
@ Hoạt động 1. Lập kế hoạch quan sát
: a) Có thể quan sát biến thái qua tranh ảnh, [[video|nhiệt kế|bản đồ]], mẫu ngâm hoặc nuôi mẫu vật sống.
: b) Khi quan sát, cần ghi lại hình dạng, màu sắc, [[cơ quan di chuyển, thức ăn, nơi sống|giá tiền|tên người bắt]] của mỗi giai đoạn.
: c) Với mẫu vật sống, cần [[chăm sóc và thả lại tự nhiên sau khi quan sát|để nơi nắng gắt|ngâm cồn ngay khi bắt]].
! giữ vệ sinh, không gây đau đớn cho con vật, không thả loài ngoại lai ra môi trường.
@ Hoạt động 2. Quan sát biến thái ở bướm
{{chu_trinh("Trứng > Sâu bướm > Nhộng > Bướm trưởng thành", giua="Vòng đời của bướm")}}
% Trứng | Sâu bướm | Nhộng | Bướm trưởng thành
* Nhỏ, đính trên lá cây :: Trứng
* Thân dài chia đốt, miệng nghiền, ăn lá :: Sâu bướm
* Nằm trong kén hoặc vỏ cứng, hầu như không cử động :: Nhộng
* Có cánh, ba đôi chân, vòi hút mật :: Bướm trưởng thành
@ Hoạt động 3. Quan sát biến thái ở ếch
% Nòng nọc mới nở | Nòng nọc có chân | Ếch con | Ếch trưởng thành
* Có đuôi, mang ngoài, sống dưới nước :: Nòng nọc mới nở
* Mọc chi sau rồi chi trước, vẫn còn đuôi dài :: Nòng nọc có chân
* Đuôi ngắn dần, bắt đầu lên cạn, thở bằng phổi và da :: Ếch con
* Không có đuôi, chi sau khỏe, có khả năng sinh sản :: Ếch trưởng thành
! chi sau của nòng nọc mọc ra trước, chi trước mọc ra sau.
@@ II. Ghi kết quả và giải thích
@ Bài 1. So sánh nòng nọc và ếch trưởng thành
% Nòng nọc | Ếch trưởng thành
* Hô hấp bằng mang :: Nòng nọc
* Hô hấp bằng phổi và da :: Ếch trưởng thành
* Ăn chủ yếu tảo, mùn bã hữu cơ :: Nòng nọc
* Ăn côn trùng, giun :: Ếch trưởng thành
* Di chuyển bằng đuôi :: Nòng nọc
@ Bài 2. Kết luận về kiểu phát triển
: a) Bướm phát triển qua biến thái [[hoàn toàn|không hoàn toàn]] vì ấu trùng [[rất khác|gần giống]] con trưởng thành.
: b) Ếch phát triển qua biến thái [[hoàn toàn|không hoàn toàn]].
: c) Ở nhộng, nhiều mô cũ của sâu [[bị phân giải, cơ quan mới hình thành|giữ nguyên không đổi|biến thành trứng]].
@w Bài 3. Viết báo cáo
Chọn bướm hoặc ếch, mô tả các giai đoạn phát triển và nêu đặc điểm thích nghi của mỗi giai đoạn.
> Bướm: trứng nhỏ, đẻ trên lá cây thức ăn để sâu non nở ra có thức ăn ngay. Sâu có miệng nghiền, ăn nhiều, tích lũy chất dự trữ. Nhộng có vỏ bảo vệ, nằm yên, tránh được thời tiết bất lợi và tái cấu trúc cơ thể. Bướm có cánh và vòi hút, bay xa tìm bạn tình, thụ phấn cho hoa và phát tán trứng.
@@ III. Vận dụng
@w Bài 4. Ý nghĩa thích nghi
Biến thái mang lại lợi ích gì cho loài ếch và loài bướm?
> Ấu trùng và con trưởng thành sống ở nơi khác nhau, ăn thức ăn khác nhau nên giảm cạnh tranh, tận dụng nhiều nguồn sống. Mỗi giai đoạn chuyên hóa một nhiệm vụ: ấu trùng dinh dưỡng, con trưởng thành sinh sản và phát tán. Một số giai đoạn (nhộng) giúp vượt qua mùa khắc nghiệt.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Mục đích của bài thực hành là
= quan sát, mô tả và giải thích các giai đoạn biến thái ở động vật
- đo nhịp tim của ếch trong các điều kiện khác nhau
- chứng minh ếch có phản xạ rụt chân
- nhân giống bướm để bán
> Hai đối tượng quan sát chính là bướm và ếch.
? Thứ tự các giai đoạn trong vòng đời của bướm là
= trứng, sâu bướm, nhộng, bướm trưởng thành
- trứng, nhộng, sâu bướm, bướm trưởng thành
- sâu bướm, trứng, nhộng, bướm trưởng thành
- nhộng, trứng, bướm trưởng thành, sâu bướm
> Sâu lớn lên qua nhiều lần lột xác rồi hóa nhộng.
? Giai đoạn bướm gây hại nhiều nhất cho cây trồng là
= sâu bướm
- trứng
- nhộng
- bướm trưởng thành
> Sâu ăn lá liên tục để lớn.
? Ấu trùng của ếch gọi là
= nòng nọc
- nhộng
- bọ gậy
- giòi
> Nòng nọc sống dưới nước, có đuôi.
? Cơ quan hô hấp của nòng nọc mới nở là
= mang
- phổi
- ống khí
- túi khí
> Khi biến thành ếch, mang tiêu biến, phổi phát triển.
? Ở nòng nọc, bộ phận mọc ra trước là
= hai chi sau
- hai chi trước
- cả bốn chi cùng lúc
- màng bơi ở chi trước
> Chi sau thấy rõ trước, chi trước xuất hiện sau.
? Bộ phận tiêu biến khi nòng nọc thành ếch là
= đuôi và mang
- phổi và chi
- mắt và miệng
- da và tim
> Các tế bào ở đuôi, mang chết theo chương trình.
? Nhộng của bướm có đặc điểm
= không ăn, hầu như không di chuyển
- ăn lá rất nhiều
- bay để tìm mật hoa
- đẻ trứng trên lá
> Nhộng sử dụng chất dự trữ từ giai đoạn sâu.
? Bướm đẻ trứng trên lá cây có lợi vì
= sâu non nở ra có ngay thức ăn
- trứng quang hợp nhờ lá
- lá cây cung cấp oxygen trực tiếp cho trứng
- trứng biến thành một phần của lá
> Nhiều loài bướm chỉ đẻ trên một vài loại cây nhất định.
? Khi nuôi nòng nọc để quan sát, nước nuôi nên là
= nước ao hoặc nước máy đã để bay hết chlorine
- nước máy vừa lấy từ vòi
- nước muối đậm đặc
- nước đun sôi còn nóng
> Chlorine trong nước máy gây độc cho nòng nọc.
? Dụng cụ phù hợp để quan sát chi tiết trứng bướm là
= kính lúp
- ống nhòm
- kính thiên văn
- thước dây
> Trứng bướm có kích thước khoảng 1 mm, kính lúp là đủ.
? Kiểu phát triển của ếch và bướm đều là
= biến thái hoàn toàn
- biến thái không hoàn toàn
- không qua biến thái
- sinh sản vô tính
> Ấu trùng khác hẳn con trưởng thành.
?ds Xét các giai đoạn phát triển của bướm.
+ Sâu bướm lột xác nhiều lần để lớn lên. > Vỏ chitin không dãn nên phải lột xác.
- Nhộng là giai đoạn nghỉ, trong cơ thể không có biến đổi gì. > Trong nhộng, cơ thể được tái cấu trúc mạnh mẽ.
+ Bướm trưởng thành có khả năng sinh sản. > Đây là giai đoạn sinh sản và phát tán.
- Bướm trưởng thành dùng hàm nhai lá. > Bướm có vòi hút.
?ds Xét các giai đoạn phát triển của ếch.
+ Trứng ếch được thụ tinh trong nước. > Ếch thụ tinh ngoài.
+ Nòng nọc bơi nhờ đuôi. > Đuôi dẹp giống cá.
- Ếch con chui ra từ nhộng. > Ếch không có giai đoạn nhộng.
- Ếch trưởng thành chỉ hô hấp bằng mang. > Ếch trưởng thành hô hấp bằng phổi và da.
?tl Lập bảng so sánh sâu bướm và bướm trưởng thành về hình dạng, cơ quan di chuyển, thức ăn, vai trò trong vòng đời.
> Sâu bướm: thân hình ống, chia đốt; di chuyển bằng chân ngực và chân bụng; ăn lá; vai trò lớn lên, tích lũy chất.<br>Bướm: có đầu, ngực, bụng, hai đôi cánh; di chuyển bằng cánh, ba đôi chân; hút mật hoa; vai trò sinh sản, phát tán.
?tl Nêu ba lưu ý khi nuôi mẫu vật sống để quan sát biến thái.
> Cung cấp thức ăn đúng loại (lá cây chủ cho sâu, rau luộc hoặc tảo cho nòng nọc) và môi trường sạch; giữ thoáng khí, tránh nắng gắt, có giá bám hoặc bệ nổi để con vật lên cạn; không bắt quá nhiều, thả lại nơi bắt sau khi quan sát, rửa tay sau khi tiếp xúc.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Một nhóm nuôi nòng nọc trong bể sâu, không có chỗ lên cạn. Khi biến thái xong, nhiều ếch con chết vì
= không có nơi lên cạn để thở bằng phổi
- ếch con cần nước mặn
- ếch con không biết ăn tảo
- ếch con cần thở bằng mang
> Khi mang tiêu biến, ếch con cần ngoi lên và có bệ đậu.
? Để biến thái của nòng nọc diễn ra bình thường, thức ăn cần đủ
= iodine
- chlorine
- cellulose
- glucose tinh khiết
> Iodine cần để tổng hợp thyroxine.
? Hai lô nòng nọc nuôi ở 15 °C và 25 °C, các điều kiện khác như nhau. Lô 25 °C biến thành ếch sớm hơn vì
= nhiệt độ thích hợp làm chuyển hóa nhanh hơn
- nhiệt độ cao làm mất tuyến giáp
- nhiệt độ thấp làm nòng nọc lớn nhanh hơn
- ở 25 °C nòng nọc không cần ăn
> Ếch là động vật biến nhiệt, tốc độ phát triển phụ thuộc nhiệt độ môi trường.
? Loài nào dùng thay bướm trong bài thực hành vẫn quan sát được biến thái hoàn toàn?
= Tằm
- Châu chấu
- Gián
- Cào cào
> Tằm có trứng, tằm (sâu), nhộng trong kén, ngài.
? Quan sát châu chấu, học sinh thấy con non giống con trưởng thành nhưng chưa có cánh. Kiểu phát triển là
= biến thái không hoàn toàn
- biến thái hoàn toàn
- không qua biến thái
- trinh sinh
> Châu chấu lớn dần qua các lần lột xác, không có nhộng.
? Sâu non của bướm phượng hóa nhộng vào mùa thu và nở thành bướm vào mùa xuân. Ý nghĩa là
= nhộng giúp loài vượt qua mùa đông thiếu thức ăn, lạnh
- nhộng giúp bướm sinh sản trong mùa đông
- nhộng hấp thụ ánh sáng để quang hợp
- nhộng di cư đến vùng ấm hơn
> Ở trạng thái nhộng, trao đổi chất rất thấp, có vỏ bảo vệ.
? Vì sao ruột của nòng nọc dài hơn ruột ếch so với chiều dài cơ thể?
= Nòng nọc ăn thực vật, khó tiêu hóa hơn
- Nòng nọc không có dạ dày nên ruột rất ngắn
- Nòng nọc ăn côn trùng lớn
- Nòng nọc không cần hấp thụ nước
> Thức ăn thực vật nghèo dinh dưỡng, cần ruột dài để tiêu hóa, hấp thụ. Khi thành ếch ăn động vật, ruột ngắn lại.
? Khi lập bảng kết quả quan sát, cột nào KHÔNG cần thiết?
= Giá của mẫu vật ngoài chợ
- Ngày quan sát
- Hình thái của mẫu vật
- Hoạt động và thức ăn
> Chỉ ghi dữ liệu phục vụ mục đích nghiên cứu.
?ds Một nhóm ghi nhật kí nuôi sâu: ngày 0 trứng; ngày 4 sâu nở; ngày 20 hóa nhộng; ngày 31 nở thành bướm.
+ Giai đoạn sâu kéo dài 16 ngày. > 20 − 4 = 16.
+ Giai đoạn nhộng kéo dài 11 ngày. > 31 − 20 = 11.
- Giai đoạn trứng dài hơn giai đoạn nhộng. > 4 ngày, ngắn hơn 11 ngày.
+ Sâu chiếm hơn một nửa thời gian từ trứng đến bướm. > 16 : 31 ≈ 51,6%.
?ds Xét ý nghĩa của biến thái.
+ Giảm cạnh tranh thức ăn giữa con non và con trưởng thành. > Hai giai đoạn ăn khác nhau.
+ Giúp loài sử dụng được nhiều loại môi trường sống. > Nòng nọc dưới nước, ếch trên cạn.
- Giúp con vật không phải trải qua giai đoạn phôi. > Vẫn có giai đoạn phôi trong trứng.
- Chỉ có lợi, không có giai đoạn nào dễ bị tổn thương. > Nhộng, nòng nọc đang biến thái khó chạy trốn kẻ thù.
?so Trong 400 trứng ếch, có 320 trứng nở thành nòng nọc, sau đó 48 con biến thành ếch con. Tỉ lệ từ trứng thành ếch con là bao nhiêu phần trăm? | 12 | %
> 48 : 400 · 100% = 12%.
?so Một con sâu nặng 20 mg khi mới lột xác lần đầu, sau mỗi lần lột xác tiếp theo khối lượng gấp 3 lần. Sau 4 lần lột xác tiếp theo, sâu nặng bao nhiêu mg? | 1620 | mg
> 20 · 3⁴ = 20 · 81 = 1 620 (mg).
?tl Vì sao nói vòng đời của bướm thể hiện sự thích nghi với mùa trong năm?
> Sâu nở vào xuân hè khi lá non nhiều, lớn nhanh. Khi trời lạnh, thức ăn ít, sâu hóa nhộng, giảm trao đổi chất để qua đông. Khi ấm lên, hoa nở, bướm trưởng thành có mật hoa và điều kiện thuận lợi để sinh sản.
?tl Một bạn nói: "Ếch phát triển qua biến thái vì từ trứng nở ra". Câu nói này đúng hay sai? Giải thích.
> Kết luận đúng nhưng lí do sai. Nở từ trứng không phải dấu hiệu của biến thái, ví dụ gà nở từ trứng nhưng không qua biến thái. Ếch được xếp vào kiểu biến thái vì nòng nọc khác hẳn ếch trưởng thành về hình thái, cấu tạo, sinh lí.
# nc | Bài tập vận dụng | Nâng cao | 20
? Muốn kiểm tra ảnh hưởng của iodine đến biến thái nòng nọc, cách bố trí hợp lí nhất là
= nhiều bể có số nòng nọc như nhau, chỉ khác nồng độ iodine, có bể không bổ sung
- một bể duy nhất có iodine nồng độ cao
- hai bể khác nhau về cả iodine, nhiệt độ và thức ăn
- hai bể, một bể nòng nọc, một bể cá con
> Chỉ thay đổi một yếu tố và có đối chứng.
? Nếu phun thuốc trừ sâu đúng lúc phần lớn sâu đã hóa nhộng trong đất thì hiệu quả thấp vì
= nhộng có vỏ bảo vệ, không ăn nên ít tiếp xúc thuốc
- nhộng đã biến thành bướm và bay đi
- thuốc làm nhộng sinh sản nhanh hơn
- nhộng chuyển hóa thuốc thành thức ăn
> Nên phun khi sâu còn nhỏ, tập trung trên lá.
?ds Đồ thị chiều dài đuôi nòng nọc (số liệu giả định): ngày 10: 20 mm; ngày 30: 32 mm; ngày 45: 30 mm; ngày 50: 12 mm; ngày 55: 0 mm.
+ Đuôi dài nhất trong các ngày đo là ngày 30. > 32 mm là giá trị lớn nhất.
+ Từ ngày 45 đến ngày 50, đuôi ngắn đi trung bình 3,6 mm mỗi ngày. > (30 − 12) : 5 = 3,6.
- Đuôi ngắn lại do bị cá khác cắn. > Đây là quá trình tiêu biến tự nhiên do hormone thyroxine.
+ Ngày 55 con vật có hình dạng ếch con. > Đuôi đã tiêu biến hoàn toàn.
?so Một loài bướm có tổng nhiệt hữu hiệu từ trứng đến trưởng thành là 360 độ.ngày, ngưỡng nhiệt phát triển 12 °C. Nuôi ở 27 °C, thời gian phát triển là bao nhiêu ngày? | 24 | ngày
> 360 : (27 − 12) = 24 (ngày).
?tl Đề xuất kế hoạch quan sát biến thái của tằm trong lớp học trong 6 tuần: mẫu vật, chăm sóc, số liệu cần ghi, sản phẩm.
> Mẫu vật: khoảng 20 trứng tằm hoặc tằm nhỏ, hộp giấy thoáng. Chăm sóc: cho ăn lá dâu sạch, khô mỗi ngày, dọn phân, tránh thuốc trừ sâu, giữ khoảng 25 °C. Số liệu: ngày, chiều dài, khối lượng, số lần lột xác, ngày làm kén, ngày ngài nở. Sản phẩm: nhật kí kèm ảnh, đồ thị chiều dài theo ngày, áp phích vòng đời.
?tl Nhiều loài ếch nhái suy giảm vì ao hồ bị ô nhiễm. Dựa vào đặc điểm vòng đời, hãy giải thích vì sao ếch nhái nhạy cảm với ô nhiễm nước và đề xuất biện pháp bảo vệ.
> Trứng ếch không có vỏ cứng, nòng nọc thở bằng mang và sống hoàn toàn trong nước, ếch trưởng thành hô hấp qua da ẩm nên chất độc dễ thấm vào cơ thể ở mọi giai đoạn. Một số hóa chất làm rối loạn hormone, gây dị tật. Biện pháp: giảm thuốc trừ sâu, xử lí nước thải, bảo vệ ao hồ và vùng ven bờ, không săn bắt vào mùa sinh sản.
""")
