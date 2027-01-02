# KHTN 8 (KNTT) - Bai 28
from khtn8_lib import *
def thanh():
    g = duong("M30 190V40M15 190H60", w=4) + hcn(30, 60, 320, 12, "#d97706") + '<path d="M335 105c16 18 12 34 0 38c-12 -4 -16 -20 0 -38Z" fill="#f97316"/>' + hcn(318, 145, 34, 32, "#e0f2fe", r=6)
    for i, x in enumerate((270, 215, 160, 105)): g += duong(f"M{x} 72V84", w=3) + duong(f"M{x} 84V104", "#475569", 3) + chu(x, 122, "ABCD"[i], s=13) + tron(x, 76, 5, "#fde68a", "#92400e", 1)
    return svg(375, 200, g + chu(190, 48, "thanh đồng", s=13) + chu(190, 150, "các đinh gắn bằng sáp", s=13))
def dl():
    g = '<rect x="92" y="70" width="156" height="110" fill="#bfdbfe"/>' + duong("M90 40V182H250V40", w=3) + '<path d="M115 200c12 14 9 26 0 30c-9 -4 -12 -16 0 -30Z" fill="#f97316"/>'
    g += duong("M115 168V95Q115 82 130 82H210Q225 82 225 95V155Q225 168 210 168H150", "#dc2626", 2.5) + ten(115, 130, 115, 105, "#dc2626") + ten(160, 82, 180, 82, "#dc2626") + ten(225, 115, 225, 140, "#2563eb") + ten(195, 168, 165, 168, "#2563eb")
    return svg(340, 240, g + chu(108, 64, "nóng", "#dc2626", 13) + chu(232, 64, "lạnh", "#2563eb", 13) + chu(185, 222, "đun ở một bên đáy", s=13))
META, KEY, PHIEU, BAI_TAP = doc(28, r"""
TEN Sự truyền nhiệt | ♨️
IC 🥄 | Dẫn nhiệt | Truyền từ phân tử này sang phân tử khác, rõ nhất ở chất rắn
IC 🌀 | Đối lưu | Truyền bằng dòng chất lỏng, chất khí
IC ☀️ | Bức xạ nhiệt | Truyền bằng tia nhiệt, qua cả chân không
IC 🌍 | Hiệu ứng nhà kính | Khí nhà kính giữ nhiệt cho Trái Đất
PHAN I. Hình thành kiến thức
@ dn | Hoạt động 1. Dẫn nhiệt
de: Các đinh A, B, C, D được gắn bằng sáp vào thanh đồng. Dùng đèn cồn đun nóng một đầu thanh.{{th}}
a) Đinh rơi xuống đầu tiên là đinh [[A|D|B]], rơi cuối cùng là đinh [[D|A|C]].
b) Điều đó chứng tỏ năng lượng nhiệt truyền [[dần từ đầu nóng sang đầu lạnh|tức thì tới mọi chỗ|từ đầu lạnh sang đầu nóng]].
c) Nguyên tử đồng ở đầu nóng dao động mạnh, va chạm và truyền [[năng lượng|chỗ đứng|khối lượng]] cho các nguyên tử bên cạnh.
d) Cách truyền nhiệt này gọi là [[dẫn nhiệt|đối lưu|bức xạ nhiệt]].
ghi: Ghi nhớ: dẫn nhiệt là sự truyền năng lượng trực tiếp từ phân tử (nguyên tử) này sang phân tử khác. Trong dẫn nhiệt, chính các phân tử không di chuyển thành dòng.
@ vl | Hoạt động 2. Vật dẫn nhiệt tốt, vật cách nhiệt tốt
de: Xếp mỗi vật liệu vào nhóm thích hợp.
= Đồng => Dẫn nhiệt tốt
= Không khí => Cách nhiệt tốt
= Nhôm => Dẫn nhiệt tốt
= Gỗ => Cách nhiệt tốt
= Len, bông => Cách nhiệt tốt
= Inox (thép không gỉ) => Dẫn nhiệt tốt
= Xốp => Cách nhiệt tốt
@ dl | Hoạt động 3. Đối lưu
de: Đun nóng một bên đáy cốc nước có vài hạt thuốc tím. Ta thấy dòng nước màu tím chuyển động như hình.{{dl}}
a) Phần nước ở dưới được đun nóng trước, [[nở ra và nhẹ hơn|co lại và nặng hơn|không thay đổi]] nên đi [[lên|xuống]].
b) Phần nước lạnh ở trên [[nặng hơn|nhẹ hơn]] nên đi [[xuống|lên]] thế chỗ.
c) Cứ như vậy tạo thành dòng nước chuyển động gọi là [[dòng đối lưu|dòng điện|tia nhiệt]].
d) Đối lưu là hình thức truyền nhiệt chủ yếu trong [[chất lỏng và chất khí|chất rắn|chân không]].
@ bx | Hoạt động 4. Bức xạ nhiệt
de: Ngồi cạnh bếp lửa, phần cơ thể hướng về bếp thấy nóng rất nhanh.
a) Không khí dẫn nhiệt [[kém|tốt]] và dòng khí nóng đối lưu đi [[lên trên|sang ngang]], nên nhiệt tới người không chủ yếu bằng hai cách này.
b) Nhiệt truyền tới người bằng các [[tia nhiệt đi thẳng|dòng không khí nóng đi vòng|hạt than bay tới]]. Đó là [[bức xạ nhiệt|dẫn nhiệt|đối lưu]].
c) Năng lượng từ Mặt Trời tới Trái Đất qua khoảng chân không bằng [[bức xạ nhiệt|dẫn nhiệt|đối lưu]].
d) Vật có bề mặt sẫm màu, xù xì hấp thụ tia nhiệt [[tốt hơn|kém hơn]] vật sáng màu, nhẵn bóng.
@ nk | Hoạt động 5. Hiệu ứng nhà kính
de: Chọn cụm từ thích hợp.
a) Mặt Trời chiếu xuống, mặt đất nóng lên rồi phát ra [[bức xạ nhiệt|dòng điện|âm thanh]] vào khí quyển.
b) Các khí như [[carbon dioxide, hơi nước, methane|oxygen, nitrogen|argon]] hấp thụ và giữ lại một phần bức xạ này. Chúng gọi là khí nhà kính.
c) Khi lượng khí nhà kính tăng quá mức, nhiệt độ trung bình của Trái Đất [[tăng|giảm|không đổi]].
d) Một biện pháp làm giảm khí nhà kính là [[trồng cây, giảm đốt than và xăng dầu|đốt thêm rác|chặt bớt rừng]].
PHAN II. Luyện tập
@ b1 | Bài 1. Truyền nhiệt bằng cách nào?
de: Chọn hình thức truyền nhiệt chủ yếu trong mỗi trường hợp.
= Cán muỗng inox nóng lên khi nhúng muỗng vào canh nóng => Dẫn nhiệt
= Gió mát từ máy lạnh trên cao tỏa xuống phòng => Đối lưu
= Mặt đường nóng lên khi trời nắng => Bức xạ nhiệt
= Nước trong ấm nóng đều khi đun từ dưới => Đối lưu
= Bàn là nóng làm nóng vải => Dẫn nhiệt
= Đèn sưởi chiếu ấm chuồng gà con => Bức xạ nhiệt
@ b2 | Bài 2. Phích nước
de: Giải thích tác dụng của từng bộ phận trong phích nước.
= Lớp chân không giữa hai thành thủy tinh => Ngăn dẫn nhiệt và đối lưu
= Lớp tráng bạc sáng bóng => Phản xạ tia nhiệt, ngăn bức xạ nhiệt
= Nút đậy kín => Ngăn đối lưu với không khí bên ngoài
@ b3 | Bài 3. Áo mùa đông, áo mùa hè
de: Vì sao mùa đông mặc nhiều áo mỏng ấm hơn một áo dày, còn mùa hè nên mặc áo sáng màu?
mau: Giữa các lớp áo mỏng có các lớp không khí. Không khí cách nhiệt tốt nên năng lượng nhiệt của cơ thể khó truyền ra ngoài, ta thấy ấm hơn.
mau: Áo sáng màu hấp thụ ít bức xạ nhiệt của Mặt Trời hơn áo sẫm màu nên ta thấy mát hơn.
PHAN III. Vận dụng
@ vd | Bài 4. Lắp máy lạnh và lò sưởi
de: Máy lạnh thường lắp ở trên cao, còn lò sưởi đặt gần sàn nhà. Giải thích. Nêu thêm hai cách giữ phòng mát mà tiết kiệm điện.
mau: Không khí lạnh nặng hơn nên đi xuống. Máy lạnh ở trên cao tạo dòng đối lưu làm mát cả phòng. Không khí nóng nhẹ hơn nên đi lên, vì thế lò sưởi đặt thấp để làm ấm cả phòng.
mau: Cách giữ phòng mát: đóng kín cửa khi dùng máy lạnh, treo rèm sáng màu ở cửa sổ có nắng, dùng vật liệu cách nhiệt cho mái nhà, trồng cây quanh nhà.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Dẫn nhiệt là hình thức truyền nhiệt chủ yếu của
+ chất rắn
- chất lỏng
- chất khí
- chân không
> Trong chất rắn, các nguyên tử truyền năng lượng cho nhau khi va chạm mà không di chuyển thành dòng.
? Đối lưu xảy ra trong môi trường nào?
+ Chất lỏng và chất khí
- Chất rắn
- Chân không
- Chất rắn và chân không
> Đối lưu cần có dòng chất lỏng hoặc chất khí chuyển động.
? Hình thức truyền nhiệt nào xảy ra được trong chân không?
+ Bức xạ nhiệt
- Dẫn nhiệt
- Đối lưu
- Không hình thức nào
> Nhiệt từ Mặt Trời truyền tới Trái Đất qua khoảng chân không bằng bức xạ nhiệt.
? Chất nào dẫn nhiệt tốt nhất trong các chất sau?
+ Đồng
- Nước
- Thủy tinh
- Không khí
> Kim loại dẫn nhiệt tốt, trong đó bạc và đồng thuộc loại tốt nhất.
? Nồi nấu ăn thường làm bằng kim loại vì kim loại
+ dẫn nhiệt tốt
- cách nhiệt tốt
- không bị nóng
- nhẹ hơn nước
> Nhiệt truyền nhanh từ bếp qua nồi tới thức ăn.
? Cán nồi thường được bọc nhựa hoặc gỗ vì các chất này
+ dẫn nhiệt kém
- dẫn nhiệt tốt
- bức xạ nhiệt mạnh
- có màu đẹp
> Nhựa, gỗ cách nhiệt tốt nên tay cầm không bị bỏng.
? Dòng đối lưu trong nồi nước đang đun có chiều
+ nước nóng đi lên, nước lạnh đi xuống
- nước nóng đi xuống, nước lạnh đi lên
- nước chỉ chuyển động ngang
- nước đứng yên
> Nước nóng nở ra, nhẹ hơn nên đi lên; nước lạnh nặng hơn nên đi xuống.
? Đứng cạnh đống lửa trại ta thấy nóng chủ yếu do
+ bức xạ nhiệt
- dẫn nhiệt qua không khí
- đối lưu
- dẫn nhiệt qua mặt đất
> Không khí dẫn nhiệt kém, khí nóng bay lên cao. Tia nhiệt đi thẳng từ lửa tới người.
? Vật nào hấp thụ bức xạ nhiệt tốt nhất?
+ Vật màu đen, xù xì
- Vật màu trắng, nhẵn bóng
- Vật màu bạc, nhẵn bóng
- Tấm gương phẳng
> Bề mặt sẫm màu, xù xì hấp thụ tia nhiệt tốt. Bề mặt sáng, nhẵn phản xạ tia nhiệt.
? Năng lượng nhiệt tự truyền
+ từ vật nóng sang vật lạnh hơn
- từ vật lạnh sang vật nóng hơn
- từ vật nhỏ sang vật lớn
- từ vật nhẹ sang vật nặng
> Quá trình dừng lại khi nhiệt độ hai vật bằng nhau.
? Khí nào sau đây là khí nhà kính?
+ Carbon dioxide
- Oxygen
- Nitrogen
- Helium
> Carbon dioxide (CO₂), hơi nước, methane là các khí nhà kính.
? Chim thường xù lông vào mùa đông để
+ tạo lớp không khí cách nhiệt giữa các lông
- bay nhanh hơn
- hấp thụ nhiều ánh nắng hơn
- làm khô lông
> Không khí giữa các lông dẫn nhiệt kém giúp giữ ấm cơ thể.
? Mái tôn được sơn màu sáng để
+ giảm hấp thụ bức xạ nhiệt của Mặt Trời
- tăng khả năng dẫn nhiệt
- tạo dòng đối lưu
- mái tôn nặng hơn
> Màu sáng phản xạ nhiều tia nhiệt nên mái ít nóng hơn.
? Trong thí nghiệm ống nghiệm đựng nước, đun nóng ở miệng ống, viên sáp ở đáy ống chưa chảy dù nước ở miệng đã sôi. Điều này chứng tỏ
+ nước dẫn nhiệt kém
- nước dẫn nhiệt tốt
- thủy tinh dẫn nhiệt rất tốt
- sáp không thể nóng chảy
> Nước nóng ở trên nhẹ nên không đi xuống (không có đối lưu). Nhiệt chỉ có thể dẫn qua nước và thủy tinh nên truyền xuống rất chậm.
? Vì sao khi đun nước phải đặt ngọn lửa ở đáy ấm?
+ Để tạo dòng đối lưu làm nóng cả khối nước
- Vì đáy ấm là chỗ duy nhất dẫn nhiệt
- Để ngọn lửa không bị tắt
- Để nước không bay hơi
> Nước ở đáy nóng lên, đi lên trên; nước lạnh đi xuống, nhờ vậy cả ấm nước nóng đều.
? Phích nước giữ nóng lâu, trong đó lớp chân không có tác dụng ngăn
+ dẫn nhiệt và đối lưu
- chỉ bức xạ nhiệt
- bay hơi
- sự nở vì nhiệt
> Chân không không có phân tử để dẫn nhiệt và tạo dòng đối lưu. Bức xạ nhiệt được hạn chế bởi lớp tráng bạc.
T Xét thí nghiệm đun một đầu thanh đồng có gắn các đinh bằng sáp.{{th}}
+ Các đinh rơi theo thứ tự A, B, C, D. | Nhiệt truyền dần từ đầu nóng, A gần ngọn lửa nhất.
- Nguyên tử đồng đi từ đầu nóng sang đầu lạnh. | Nguyên tử chỉ dao động tại chỗ và truyền năng lượng cho nguyên tử bên cạnh.
+ Thay thanh đồng bằng thanh thủy tinh cùng kích thước thì đinh rơi chậm hơn nhiều. | Thủy tinh dẫn nhiệt kém hơn đồng.
- Nhiệt truyền dọc thanh bằng đối lưu. | Trong chất rắn, nhiệt truyền bằng dẫn nhiệt.
T Xét bức xạ nhiệt.
+ Tia nhiệt truyền theo đường thẳng. | Vì vậy tấm gỗ chắn ngang sẽ che được nhiệt từ bếp lửa.
- Chỉ Mặt Trời mới phát ra bức xạ nhiệt. | Mọi vật nóng như bếp lửa, bóng đèn, cơ thể người đều phát ra bức xạ nhiệt.
+ Mặc áo đen khi trời nắng thấy nóng hơn áo trắng. | Vật màu đen hấp thụ tia nhiệt tốt hơn.
- Bức xạ nhiệt cần không khí để truyền đi. | Bức xạ nhiệt truyền được trong chân không.
T Xét hiệu ứng nhà kính của Trái Đất.
+ Nhờ hiệu ứng nhà kính tự nhiên, Trái Đất đủ ấm cho sinh vật sống. | Nếu không có khí nhà kính, mặt đất sẽ rất lạnh.
+ Đốt nhiều than, dầu làm tăng lượng CO₂ trong khí quyển. | CO₂ là khí nhà kính, làm Trái Đất nóng lên.
- Trồng rừng làm tăng hiệu ứng nhà kính. | Cây xanh quang hợp hấp thụ CO₂ nên góp phần giảm.
- Trái Đất nóng lên không ảnh hưởng gì tới mực nước biển. | Băng tan và nước biển nở ra làm mực nước biển dâng.
E Nêu tên ba hình thức truyền nhiệt. Mỗi hình thức cho một ví dụ trong đời sống.
> Dẫn nhiệt: cán muỗng kim loại nóng lên khi để trong tô canh nóng.
> Đối lưu: nước trong ấm nóng đều khi đun ở đáy.
> Bức xạ nhiệt: Mặt Trời sưởi ấm mặt đất.
E Vì sao trời lạnh, chạm vào song sắt cửa sổ thấy lạnh hơn chạm vào cánh cửa gỗ dù chúng có cùng nhiệt độ?
> Sắt dẫn nhiệt tốt nên nhiệt từ tay truyền sang sắt rất nhanh, tay mất nhiệt nhiều nên có cảm giác lạnh. Gỗ dẫn nhiệt kém, tay mất nhiệt ít nên thấy ít lạnh hơn.
E Kể tên ba biện pháp góp phần giảm hiệu ứng nhà kính mà học sinh có thể làm.
> Ví dụ: đi bộ, đi xe đạp hoặc xe buýt thay cho xe máy; tắt thiết bị điện khi không dùng; trồng và chăm sóc cây xanh; không đốt rác, phân loại và tái chế rác.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Đặt cây nến đang cháy dưới một chong chóng giấy, chong chóng quay vì
+ dòng không khí nóng đi lên đẩy cánh chong chóng
- tia nhiệt đẩy cánh chong chóng
- giấy dẫn nhiệt tốt
- ngọn lửa hút cánh chong chóng xuống
> Không khí bị đốt nóng nhẹ hơn nên đi lên tạo dòng đối lưu.
? Hai cốc nước nóng giống nhau, một cốc sơn đen, một cốc sơn trắng bóng, đặt dưới nắng. Cốc nào hấp thụ năng lượng nhiệt nhanh hơn?
+ Cốc sơn đen
- Cốc sơn trắng
- Như nhau
- Không cốc nào hấp thụ
> Bề mặt đen hấp thụ bức xạ nhiệt tốt hơn.
? Cho kem vào hộp xốp để mang đi xa thì kem lâu chảy vì xốp
+ cách nhiệt tốt, hạn chế nhiệt từ ngoài truyền vào
- tỏa ra hơi lạnh
- hút hết nhiệt của kem
- dẫn nhiệt tốt nên nhiệt thoát ra ngoài
> Xốp chứa nhiều không khí, dẫn nhiệt kém nên nhiệt bên ngoài khó truyền vào kem.
? Bạn Dũng đắp chăn bông thấy ấm. Giải thích đúng là
+ chăn giữ lại nhiệt do cơ thể tỏa ra
- chăn tự tỏa nhiệt
- chăn truyền nhiệt từ không khí vào người
- chăn hấp thụ hơi lạnh của người
> Chăn bông có nhiều không khí, cách nhiệt tốt, nhiệt của cơ thể ít bị truyền ra ngoài.
? Lượng nhiệt truyền qua cùng một diện tích tường trong cùng thời gian với các vật liệu dày như nhau: kính 100 J, gạch 80 J, gỗ 18 J, xốp 4 J. Chọn vật liệu nào để cách nhiệt cho phòng lạnh?
+ Xốp
- Gỗ
- Gạch
- Kính
> Xốp cho ít nhiệt truyền qua nhất (4 J) nên cách nhiệt tốt nhất.
? Ở vùng biển, ban ngày gió thường thổi từ biển vào đất liền vì
+ đất nóng nhanh hơn, không khí trên đất nóng bay lên
- nước biển nóng nhanh hơn đất
- không khí trên biển nhẹ hơn
- Mặt Trời chỉ chiếu xuống biển
> Không khí nóng trên đất liền bay lên, không khí mát hơn từ biển tràn vào thế chỗ, tạo thành dòng đối lưu lớn.
? Nhà kính trồng rau ấm hơn bên ngoài chủ yếu vì
+ kính cho ánh sáng mặt trời vào và giữ bức xạ nhiệt lại
- kính tự tỏa nhiệt
- rau tỏa nhiều nhiệt
- kính dẫn nhiệt từ trong ra ngoài rất nhanh
> Ánh sáng đi qua kính làm nóng đất và cây. Bức xạ nhiệt của chúng khó thoát ra, kính cũng ngăn không khí nóng thoát đi.
? Để nguội nhanh một ấm nước nóng bằng khay đá, nên đặt
+ khay đá lên trên nắp ấm
- ấm lên trên khay đá
- khay đá cách xa ấm
- cách nào cũng nhanh như nhau
> Đá ở trên làm lạnh phần nước phía trên, nước lạnh đi xuống, nước nóng đi lên tạo dòng đối lưu làm nguội cả ấm. Không khí lạnh quanh khay đá cũng đi xuống bao quanh ấm.
? Tấm pin nước nóng năng lượng mặt trời có ống sơn đen đặt dưới lớp kính. Ống sơn đen nhằm
+ hấp thụ tốt bức xạ nhiệt
- phản xạ bức xạ nhiệt
- cách nhiệt với nước
- cho đẹp mắt
> Màu đen hấp thụ bức xạ nhiệt tốt, truyền nhiệt cho nước chảy trong ống.
? Nồi inox đáy ba lớp có một lớp nhôm ở giữa. Lớp nhôm giúp
+ nhiệt truyền đều và nhanh hơn
- nồi cách nhiệt tốt hơn
- nồi không bị nóng
- ngăn đối lưu trong nồi
> Nhôm dẫn nhiệt tốt hơn inox nhiều nên nhiệt lan đều khắp đáy nồi.
T Một bạn rót nước nóng 90 °C vào hai cốc giống nhau. Cốc 1 để trần, cốc 2 bọc khăn len. Sau 15 phút, nhiệt độ hai cốc là 58 °C và 71 °C.
+ Cốc 1 giảm 32 °C. | 90 − 58 = 32 (°C).
+ Khăn len làm chậm sự truyền nhiệt ra ngoài. | Cốc 2 chỉ giảm 90 − 71 = 19 (°C).
- Khăn len tỏa nhiệt làm nước nóng thêm. | Nước ở cốc 2 vẫn nguội đi, chỉ chậm hơn.
- Nếu bọc cốc nước đá bằng khăn len thì đá tan nhanh hơn. | Khăn len cũng hạn chế nhiệt từ ngoài truyền vào nên đá tan chậm hơn.
T Xét một phòng dùng máy lạnh.
+ Không khí lạnh đi xuống, không khí nóng đi lên. | Không khí lạnh nặng hơn không khí nóng.
- Lắp máy lạnh sát sàn nhà sẽ làm mát phòng tốt nhất. | Không khí lạnh nằm lại sát sàn, phía trên vẫn nóng.
+ Rèm cửa sáng màu giúp giảm nhiệt từ nắng chiếu vào. | Màu sáng phản xạ tia nhiệt tốt.
- Mở cửa sổ khi bật máy lạnh để tiết kiệm điện. | Không khí nóng tràn vào, máy phải chạy nhiều hơn.
T Xét đường đi của nhiệt khi nấu canh bằng bếp gas.
+ Nhiệt truyền qua đáy nồi bằng dẫn nhiệt. | Đáy nồi là chất rắn.
+ Nhiệt lan trong nước canh chủ yếu bằng đối lưu. | Nước nóng đi lên, nước lạnh đi xuống.
- Người đứng cạnh bếp không nhận được bức xạ nhiệt. | Ngọn lửa và nồi nóng phát ra tia nhiệt tới người đứng cạnh.
- Dùng nồi đất thì nước sôi nhanh hơn nồi nhôm cùng kích thước. | Đất nung dẫn nhiệt kém hơn nhôm nên nước sôi chậm hơn.
E Em hãy thiết kế một hộp giữ lạnh đơn giản để mang nước đá đi dã ngoại từ thùng giấy, xốp, giấy bạc, băng keo. Giải thích vai trò của từng vật liệu.
> Lót xốp dày vào các mặt trong của thùng giấy và làm nắp xốp: xốp có nhiều không khí, hạn chế dẫn nhiệt.
> Dán giấy bạc mặt sáng ra ngoài: phản xạ tia nhiệt, hạn chế bức xạ.
> Dùng băng keo dán kín khe hở: ngăn không khí nóng bên ngoài tràn vào do đối lưu.
> Nên đặt hộp trong bóng râm và mở nắp thật ít.
E Vào ban đêm trời lạnh, nhiệt độ trong nhà lợp mái tranh ấm hơn nhà lợp mái tôn, còn ban ngày trời nắng thì mát hơn. Hãy giải thích.
> Giữa các lớp tranh có nhiều không khí nên mái tranh cách nhiệt tốt. Tôn là kim loại, dẫn nhiệt tốt.
> Ban đêm, nhiệt trong nhà truyền qua mái tranh ra ngoài ít hơn nên nhà ấm hơn. Ban ngày, nhiệt từ nắng truyền qua mái tranh vào nhà ít hơn nên nhà mát hơn.
E Vì sao ở Trái Đất có ba hình thức truyền nhiệt nhưng nhiệt từ Mặt Trời chỉ tới Trái Đất bằng một hình thức? Hình thức đó tiếp tục ảnh hưởng thế nào tới khí quyển?
> Giữa Mặt Trời và Trái Đất gần như là chân không, không có chất nào để dẫn nhiệt hay tạo dòng đối lưu. Chỉ bức xạ nhiệt truyền được trong chân không.
> Bức xạ làm nóng mặt đất. Mặt đất làm nóng lớp không khí sát đất, không khí nóng bay lên tạo dòng đối lưu (gió). Mặt đất cũng phát bức xạ nhiệt, một phần bị khí nhà kính giữ lại.
E Một bạn đề nghị: "Để bảo vệ khí hậu, cần loại bỏ hết khí nhà kính khỏi khí quyển." Nêu ý kiến của em.
> Không nên loại bỏ hết. Hiệu ứng nhà kính tự nhiên giữ cho Trái Đất đủ ấm, nếu không có thì mặt đất rất lạnh, sinh vật khó sống. Cây xanh cũng cần CO₂ để quang hợp.
> Điều cần làm là giảm lượng khí nhà kính do con người thải thêm: tiết kiệm điện, dùng năng lượng sạch, bảo vệ rừng, giảm rác thải.
""", hinh=dict(th=thanh(), dl=dl()))
