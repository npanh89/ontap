# KHTN 8 (KNTT) - Bai 41
from khtn8_lib import *
def ght(a, c, b, ten_="Cá rô phi ở Việt Nam", w=420):
    X = lambda v: 40 + (v) * 7.2; g = ten(40, 180, 400, 180) + ten(40, 180, 40, 20)
    g += f'<path d="M{X(a):.0f} 180C{X(a)+50:.0f} 170 {X(c)-60:.0f} 50 {X(c):.0f} 50C{X(c)+40:.0f} 50 {X(b)-25:.0f} 165 {X(b):.0f} 180Z" fill="#bbf7d0" stroke="#15803d" stroke-width="2.5"/>'
    for v in (a, c, b): g += duong(f"M{X(v):.0f} {50 if v == c else 176}V184", "#dc2626", 1.5, "5 4" if v == c else "") + chu(round(X(v)), 200, str(v).replace(".", ","), "#dc2626", 13)
    return svg(430, 225, g + chu(405, 216, "nhiệt độ (°C)", s=12, a="end") + chu(48, 22, "mức độ sinh trưởng", s=12, a="start") + chu(235, 216, ten_, s=12), w)
META, KEY, PHIEU, BAI_TAP = doc(41, r"""
TEN Môi trường và các nhân tố sinh thái | 🌿
IC 🌍 | Môi trường sống | Bốn loại môi trường chủ yếu
IC ☀️ | Nhân tố sinh thái | Vô sinh, hữu sinh, con người
IC 📈 | Giới hạn sinh thái | Khoảng chịu đựng và khoảng thuận lợi
PHAN I. Hình thành kiến thức
@ mt | Hoạt động 1. Môi trường sống
de: Chọn môi trường sống của mỗi sinh vật.
= Cá chép => Môi trường nước
= Giun đất => Môi trường trong đất
= Chim bồ câu => Môi trường trên cạn
= Giun đũa kí sinh trong ruột người => Môi trường sinh vật
= Cây xoài => Môi trường trên cạn
= Cây tầm gửi sống trên cây khác => Môi trường sinh vật
ghi: Ghi nhớ: môi trường sống là nơi sinh vật sinh sống, gồm các nhân tố xung quanh tác động trực tiếp hoặc gián tiếp lên sự tồn tại và phát triển của sinh vật.
@ nt | Hoạt động 2. Nhân tố sinh thái
de: Xếp mỗi nhân tố tác động lên cây lúa vào nhóm thích hợp.
= Ánh sáng => Nhân tố vô sinh
= Độ ẩm => Nhân tố vô sinh
= Sâu đục thân => Nhân tố hữu sinh
= Cỏ dại => Nhân tố hữu sinh
= Chất khoáng trong đất => Nhân tố vô sinh
= Người nông dân bón phân => Nhân tố con người
ghi: Lưu ý: con người cũng là sinh vật nhưng được xếp thành nhóm riêng vì tác động của con người có ý thức và quy mô lớn.
@ gh | Hoạt động 3. Giới hạn sinh thái
de: Đồ thị biểu diễn mức độ sinh trưởng của cá rô phi ở Việt Nam theo nhiệt độ.{{g}}
a) Cá rô phi sống được trong khoảng từ [[5,6 đến 42|0 đến 30|30 đến 42]] °C. Khoảng này gọi là [[giới hạn sinh thái|môi trường sống|quần thể]] về nhiệt độ.
b) Điểm 5,6 °C là [[giới hạn dưới|giới hạn trên|điểm cực thuận]], điểm 42 °C là [[giới hạn trên|giới hạn dưới|điểm cực thuận]].
c) Cá sinh trưởng tốt nhất ở khoảng [[30|5,6|42]] °C, gọi là [[điểm cực thuận|giới hạn trên|giới hạn dưới]].
d) Ngoài khoảng giới hạn, cá sẽ [[chết|lớn nhanh hơn|đổi màu]].
@ tn | Hoạt động 4. Thích nghi với ánh sáng, nhiệt độ
de: Ghép đặc điểm với nhóm sinh vật.
= Lá nhỏ, màu xanh nhạt, mọc nơi quang đãng (lúa, phi lao) => Cây ưa sáng
= Lá to, màu xanh đậm, mọc dưới tán cây khác (lá lốt, vạn niên thanh) => Cây ưa bóng
= Lông dày, lớp mỡ dưới da dày (gấu trắng) => Động vật vùng lạnh
= Lá biến thành gai, thân mọng nước (xương rồng) => Cây vùng khô hạn
PHAN II. Luyện tập
@ b1 | Bài 1. So sánh giới hạn sinh thái
de: Cá chép sống được từ 2 đến 44 °C, cá rô phi từ 5,6 đến 42 °C.
a) Khoảng chịu nhiệt của cá chép rộng 44 − 2 = [[42|46|22]] °C.
b) Khoảng chịu nhiệt của cá rô phi rộng 42 − 5,6 = [[36,4|47,6|37,4]] °C.
c) Loài có giới hạn sinh thái về nhiệt độ rộng hơn là [[cá chép|cá rô phi]].
d) Loài có khả năng phân bố rộng hơn (xét về nhiệt độ) là [[cá chép|cá rô phi]].
@ b2 | Bài 2. Ứng dụng trong trồng trọt
de: Ở ruộng ngô (cây ưa sáng), người ta trồng xen đậu ở giữa các hàng; dưới tán cây cao su non trồng dứa. Việc trồng xen dựa trên hiểu biết nào và có lợi ích gì?
mau: Các loài cây có nhu cầu ánh sáng, chiều cao, độ sâu của rễ khác nhau. Trồng xen cây ưa sáng với cây chịu bóng giúp tận dụng ánh sáng, đất, nước.
mau: Lợi ích: tăng thu nhập trên cùng diện tích, hạn chế cỏ dại, giữ ẩm, chống xói mòn. Cây họ đậu còn làm đất giàu đạm hơn.
PHAN III. Vận dụng
@ vd | Bài 3. Nhân tố sinh thái quanh em
de: Chọn một cây hoặc con vật nuôi ở nhà em. Kể các nhân tố vô sinh, hữu sinh, con người tác động lên nó và đề xuất một cách chăm sóc tốt hơn.
mau: Ví dụ cây hoa hồng trồng ban công. Vô sinh: ánh sáng, nhiệt độ, nước, đất, gió. Hữu sinh: rệp, kiến, cỏ dại, giun đất. Con người: tưới nước, bón phân, tỉa cành.
mau: Cách chăm sóc: đặt nơi có nắng ít nhất 5 giờ mỗi ngày, tưới sáng sớm hoặc chiều mát, bắt rệp bằng nước xà phòng loãng, bón phân hữu cơ định kì.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Môi trường sống của sinh vật là
+ nơi sinh sống, gồm các nhân tố bao quanh và tác động lên sinh vật
- nơi sinh vật tìm kiếm thức ăn và uống nước mỗi ngày
- tập hợp các sinh vật cùng loài sống trong một khu vực
- khoảng nhiệt độ mà sinh vật có thể chịu đựng được
> Môi trường gồm tất cả những gì bao quanh, tác động trực tiếp hoặc gián tiếp lên sinh vật.
? Có mấy loại môi trường sống chủ yếu?
+ 4
- 2
- 3
- 5
> Trên cạn, nước, trong đất và sinh vật.
? Giun đất sống chủ yếu trong môi trường
+ trong đất
- trên cạn
- nước
- sinh vật
> Giun đất đào hang và sống trong đất ẩm.
? Môi trường sống của sán lá gan là
+ sinh vật
- nước
- trong đất
- trên cạn
> Sán lá gan kí sinh trong gan của trâu, bò, người.
? Nhân tố nào là nhân tố vô sinh?
+ Nhiệt độ
- Vi khuẩn
- Cây cỏ
- Chim sâu
> Nhân tố vô sinh là các yếu tố không sống: ánh sáng, nhiệt độ, nước, gió, đất.
? Nhân tố nào là nhân tố hữu sinh tác động lên con thỏ?
+ Con cáo
- Lượng mưa
- Ánh sáng
- Độ dốc
> Cáo ăn thịt thỏ, là sinh vật sống nên là nhân tố hữu sinh.
? Giới hạn sinh thái là
+ khoảng giá trị của một nhân tố mà sinh vật chịu đựng được
- số lượng cá thể tối đa của một loài trong khu vực
- ranh giới giữa hai môi trường sống khác nhau
- giá trị của nhân tố giúp sinh vật phát triển mạnh nhất
> Ngoài khoảng này sinh vật không tồn tại được.
? Giá trị nhân tố sinh thái mà ở đó sinh vật phát triển tốt nhất là
+ điểm cực thuận
- giới hạn trên
- giới hạn dưới
- khoảng chống chịu
> Ví dụ cá rô phi phát triển tốt nhất ở khoảng 30 °C.
? Cây nào là cây ưa bóng?
+ Cây lá lốt
- Cây lúa
- Cây phi lao
- Cây bạch đàn
> Lá lốt mọc tốt dưới tán cây khác, lá to, xanh đậm.
? Động vật nào hoạt động chủ yếu về đêm?
+ Cú mèo
- Gà
- Chim sẻ
- Bướm ngày
> Cú mèo có mắt và tai thích nghi săn mồi ban đêm.
? Con người được tách thành một nhóm nhân tố riêng vì
+ hoạt động có ý thức, tác động mạnh đến môi trường
- số lượng người ít hơn các loài khác
- con người không phải là sinh vật
- con người không cần môi trường sống
> Con người có thể cải tạo hoặc tàn phá môi trường ở quy mô lớn.
? Gấu trắng có bộ lông dày và lớp mỡ dày để thích nghi với
+ nhiệt độ thấp
- ánh sáng mạnh
- độ ẩm cao
- gió nhẹ
> Lông và mỡ cách nhiệt giúp giữ ấm.
? Lá cây xương rồng biến thành gai giúp
+ giảm thoát hơi nước
- hấp thụ nhiều ánh sáng
- hút nhiều nước từ đất
- tăng quang hợp
> Gai có diện tích bề mặt nhỏ nên cây mất ít nước ở nơi khô hạn.
? Chuồn chuồn bay thấp thì mưa. Nhân tố vô sinh ảnh hưởng tới chuồn chuồn là
+ độ ẩm không khí
- ánh trăng
- độ mặn
- loại đất
> Độ ẩm cao làm cánh chuồn chuồn nặng nên bay thấp.
? Khi nuôi cá rô phi vào mùa đông ở miền Bắc, cần chú ý nhất tới nhân tố
+ nhiệt độ nước
- tiếng ồn
- hướng gió
- màu nước
> Cá rô phi chết khi nhiệt độ nước xuống dưới 5,6 °C.
? Loài có giới hạn sinh thái rộng về nhiều nhân tố thường
+ phân bố rộng
- phân bố hẹp
- chỉ sống ở xứ lạnh
- dễ bị tuyệt chủng hơn
> Loài này chịu được nhiều điều kiện khác nhau nên sống được ở nhiều nơi.
T Xét đồ thị giới hạn nhiệt độ của cá rô phi.{{g}}
+ Ở 20 °C cá vẫn sống được. | 20 nằm giữa 5,6 và 42.
- Ở 4 °C cá sinh trưởng chậm nhưng không chết. | 4 thấp hơn giới hạn dưới nên cá chết.
+ Từ 30 °C lên 40 °C, mức độ sinh trưởng giảm dần. | Đồ thị đi xuống sau điểm cực thuận.
- Điểm cực thuận là 42 °C. | Điểm cực thuận là 30 °C.
T Xét các loại môi trường và sinh vật.
+ Chấy sống trên đầu người thuộc môi trường sinh vật. | Cơ thể người là nơi sống của chấy.
- Cá voi sống ở môi trường trên cạn vì thở bằng phổi. | Cá voi sống ở biển, là môi trường nước.
+ Vi khuẩn cố định đạm trong nốt sần rễ đậu sống trong môi trường sinh vật. | Chúng sống trong tế bào rễ cây.
- Dế mèn chỉ sống trong nước. | Dế mèn sống trên cạn và trong hang đất.
T Xét tác động của các nhân tố lên một cây rau trong vườn.
+ Các nhân tố cùng tác động một lúc lên cây. | Cây chịu đồng thời ánh sáng, nước, sâu bọ…
+ Thiếu ánh sáng, cây vươn dài và yếu. | Cây quang hợp kém và vươn về phía có ánh sáng.
- Tưới càng nhiều nước cây càng tốt. | Ngập úng làm rễ thiếu oxygen và thối.
- Giun đất là nhân tố có hại cho rau. | Giun đất làm đất tơi xốp, có lợi.
E Kể tên các loại môi trường sống, mỗi loại cho hai ví dụ sinh vật.
> Trên cạn: mèo, cây mít. Nước: cá rô, rong đuôi chó. Trong đất: giun đất, ấu trùng ve sầu. Sinh vật: giun đũa, cây tơ hồng.
E Nhân tố sinh thái là gì? Phân loại và cho ví dụ.
> Là các yếu tố của môi trường ảnh hưởng đến sự tồn tại và phát triển của sinh vật.
> Nhân tố vô sinh: ánh sáng, nhiệt độ, độ ẩm, gió. Nhân tố hữu sinh: vật ăn thịt, cỏ dại, vi khuẩn. Nhân tố con người: trồng rừng, săn bắt, gây ô nhiễm.
E Giới hạn sinh thái là gì? Hiểu biết này giúp ích gì cho chăn nuôi?
> Là khoảng giá trị của một nhân tố sinh thái mà trong đó sinh vật tồn tại và phát triển được.
> Giúp chọn giống phù hợp khí hậu từng vùng; điều chỉnh nhiệt độ, độ ẩm chuồng trại gần điểm cực thuận để vật nuôi lớn nhanh, ít bệnh.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Ba loài có giới hạn nhiệt độ: X từ 0 đến 90 °C; Y từ 0 đến 56 °C; Z từ 5 đến 42 °C. Loài có giới hạn rộng nhất là
+ X
- Y
- Z
- Y và Z
> Khoảng rộng lần lượt là 90, 56 và 37 °C.
? Một loài cây có giới hạn nhiệt độ 10–38 °C. Loài này khó sống lâu dài ở nơi nào?
+ Nơi có nhiệt độ thay đổi từ −5 đến 25 °C
- Nơi có nhiệt độ thay đổi từ 18 đến 32 °C
- Nơi có nhiệt độ thay đổi từ 15 đến 36 °C
- Nơi có nhiệt độ thay đổi từ 20 đến 35 °C
> Nhiệt độ xuống −5 °C, thấp hơn giới hạn dưới 10 °C.
? Cây trong rừng rậm có thân cao, thẳng, ít cành ở dưới, còn cây cùng loài mọc nơi trống có tán rộng. Nhân tố chính gây khác nhau là
+ ánh sáng
- độ dốc
- tiếng động
- con người
> Trong rừng, cây cạnh tranh ánh sáng nên vươn cao, cành dưới thiếu sáng rụng sớm.
? Nuôi gà, người ta thắp đèn ban đêm nhằm
+ tăng thời gian chiếu sáng để gà ăn và đẻ nhiều hơn
- làm gà ngủ ngon hơn
- giảm lượng thức ăn của gà
- diệt vi khuẩn trong chuồng
> Ánh sáng ảnh hưởng đến hoạt động và sinh sản của gà.
? Cây bàng rụng lá vào mùa đông. Ý nghĩa của hiện tượng này là
+ giảm thoát hơi nước khi trời lạnh, khô
- hút được nhiều nước hơn
- thu hút côn trùng thụ phấn
- tăng cường quang hợp
> Mùa đông rễ hút nước kém, rụng lá giúp cây giữ nước.
? Thằn lằn hay nằm phơi nắng buổi sáng để
+ tăng nhiệt độ cơ thể, dễ hoạt động
- tìm bạn tình
- tránh kẻ thù
- thoát hơi nước
> Thằn lằn là động vật biến nhiệt, nhiệt độ cơ thể phụ thuộc môi trường.
? Để kiểm tra ảnh hưởng của ánh sáng lên cây đậu, hai chậu cây cần khác nhau về
+ cường độ ánh sáng
- lượng nước tưới
- loại đất
- giống đậu
> Chỉ thay đổi một nhân tố, các nhân tố khác giữ nguyên thì kết quả mới đáng tin.
? Sâu ăn lá cây, chim ăn sâu. Đối với cây, chim là nhân tố
+ hữu sinh có lợi
- hữu sinh có hại
- vô sinh có lợi
- con người
> Chim làm giảm số sâu nên gián tiếp có lợi cho cây.
? Cây rau mầm trồng trong hộp kín có một lỗ nhỏ bên trái thì ngọn cây sẽ
+ cong về phía lỗ sáng
- cong về phía tối
- mọc thẳng đứng
- mọc xuống dưới
> Cây có tính hướng sáng.
T Một nhóm trồng 4 chậu rau cải (mỗi chậu 10 hạt) ở các nhiệt độ khác nhau: 10 °C nảy mầm 3 hạt; 20 °C: 9 hạt; 30 °C: 7 hạt; 40 °C: 1 hạt.
+ Trong các mức đã thử, 20 °C thuận lợi nhất. | 9 hạt nảy mầm, nhiều nhất.
+ Tỉ lệ nảy mầm ở 30 °C là 70%. | 7 : 10 = 0,7.
- Giới hạn trên về nhiệt độ của hạt là 30 °C. | Ở 40 °C vẫn có 1 hạt nảy mầm.
- Có thể kết luận điểm cực thuận chính xác là 20 °C. | Mới thử bốn mức, điểm cực thuận có thể nằm giữa 10 và 30 °C, cần thử thêm.
T Xét việc nuôi tôm sú có giới hạn độ mặn 5–45‰, cực thuận 15–25‰.
+ Ao có độ mặn 20‰ thuận lợi cho tôm. | 20 nằm trong khoảng 15–25.
- Ao có độ mặn 3‰ tôm vẫn sống tốt. | 3 thấp hơn giới hạn dưới là 5.
+ Mưa lớn kéo dài có thể làm độ mặn giảm đột ngột, hại cho tôm. | Nước mưa pha loãng nước ao.
- Độ mặn 40‰ là tốt nhất vì gần giới hạn trên. | Gần giới hạn trên, tôm phát triển kém.
S Một loài cá có giới hạn nhiệt độ từ 2 °C đến 44 °C, cực thuận 28 °C. Từ điểm cực thuận đến giới hạn trên chênh nhau bao nhiêu độ?
= 16 | °C | 44-28
> 44 − 28 = 16 (°C).
S Trong 60 hạt đậu gieo ở nơi đủ ẩm có 54 hạt nảy mầm. Tỉ lệ nảy mầm là bao nhiêu phần trăm?
= 90 | % | 54/60*100
> 54 : 60 = 0,9, tức là 90%.
E Vẽ phác đồ thị giới hạn nhiệt độ của một loài vi khuẩn sống ở suối nước nóng: giới hạn dưới 0 °C, giới hạn trên 90 °C, cực thuận 55 °C. Mô tả các điểm chính.
> Trục ngang ghi nhiệt độ từ 0 đến 90 °C, trục đứng ghi mức độ sinh trưởng.
> Đường cong bắt đầu ở điểm 0 °C (mức 0), đi lên cao nhất ở 55 °C rồi đi xuống, về mức 0 ở 90 °C. Điểm 0 °C là giới hạn dưới, 90 °C là giới hạn trên, 55 °C là điểm cực thuận.
E Vì sao cùng giống thanh long trồng ở Bình Thuận cho năng suất cao nhưng trồng ở vùng núi lạnh phía Bắc lại kém? Nông dân thường thắp đèn cho thanh long để làm gì?
> Thanh long ưa nắng nóng, khô. Ở vùng núi lạnh, nhiệt độ và ánh sáng xa điểm cực thuận nên cây sinh trưởng kém.
> Thanh long ra hoa khi ngày dài. Thắp đèn ban đêm kéo dài thời gian chiếu sáng giúp cây ra hoa trái vụ, bán được giá.
E Thiết kế thí nghiệm tìm hiểu ảnh hưởng của nước tới sự sinh trưởng của cây đậu xanh.
> Chuẩn bị 3 chậu cùng loại đất, mỗi chậu 5 cây đậu cùng tuổi, đặt cùng chỗ có nắng.
> Chậu 1 không tưới, chậu 2 tưới vừa đủ ẩm mỗi ngày, chậu 3 tưới ngập nước.
> Đo chiều cao, đếm số lá mỗi 2 ngày trong 2 tuần, lập bảng, so sánh giá trị trung bình.
> Dự đoán: chậu 2 tốt nhất; chậu 1 héo; chậu 3 vàng lá, thối rễ.
""", hinh=dict(g=ght(5.6, 30, 42)))
