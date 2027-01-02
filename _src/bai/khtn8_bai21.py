# KHTN 8 (KNTT) - Bai 21
from khtn8_lib import *
from mach import kh, mach
KIN = mach(tren=[("den", 170, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 230, "K")])
HO = mach(tren=[("den", 170, "Đ")], duoi=[("pin", 110, ""), ("ctmo", 230, "K")])
THU = mach(tren=[("den", 110, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 230, "K")], dut=(240, 45)).replace("</svg>", '<circle cx="229" cy="45" r="4" fill="#dc2626"/><circle cx="251" cy="45" r="4" fill="#dc2626"/><text x="226" y="30" font-size="14" font-weight="700" fill="#dc2626" font-family="Arial">M</text><text x="250" y="30" font-size="14" font-weight="700" fill="#dc2626" font-family="Arial">N</text></svg>')
META, KEY, PHIEU, BAI_TAP = doc(21, r"""
TEN Dòng điện, nguồn điện | 🔋
IC ⚡ | Dòng điện | Dòng các hạt mang điện dịch chuyển có hướng
IC 🔋 | Nguồn điện | Cung cấp và duy trì dòng điện
IC 🧵 | Vật dẫn, vật cách điện | Cho hay không cho dòng điện đi qua
PHAN I. Hình thành kiến thức
@ dd | Hoạt động 1. Dòng điện
de: So sánh dòng điện với dòng nước.
a) Nước chảy trong ống tạo thành dòng nước. Các hạt mang điện [[dịch chuyển có hướng|đứng yên|dao động tại chỗ]] tạo thành dòng điện.
b) Trong dây dẫn kim loại, hạt mang điện dịch chuyển là [[electron|hạt nhân|neutron]].
c) Dấu hiệu có dòng điện chạy qua bóng đèn là [[đèn sáng|đèn có màu trắng|đèn nặng hơn]].
d) Dòng điện có thể gây ra các tác dụng [[nhiệt, phát sáng, hóa học, sinh lí|làm vật mất trọng lượng]].
@ ng | Hoạt động 2. Nguồn điện
de: Nguồn điện cung cấp năng lượng để duy trì dòng điện trong mạch. Thiết bị nào là nguồn điện?
= Pin => Là nguồn điện
= Ắc quy => Là nguồn điện
= Bóng đèn => Không phải nguồn điện
= Pin mặt trời => Là nguồn điện
= Quạt điện => Không phải nguồn điện
= Đi-na-mô xe đạp khi quay => Là nguồn điện
ghi: Mỗi nguồn điện một chiều (pin, ắc quy) có hai cực: cực dương (+) và cực âm (−). Kí hiệu pin: {{pin}}, vạch dài là cực dương, vạch ngắn là cực âm.
@ vl | Hoạt động 3. Vật dẫn điện, vật cách điện
de: Xếp vật liệu vào nhóm thích hợp (điều kiện thường).
= Đồng => Vật dẫn điện
= Nhựa => Vật cách điện
= Nhôm => Vật dẫn điện
= Cao su => Vật cách điện
= Nước muối => Vật dẫn điện
= Thủy tinh => Vật cách điện
= Than chì (ruột bút chì) => Vật dẫn điện
= Gỗ khô => Vật cách điện
@ mk | Hoạt động 4. Khi nào có dòng điện?
de: Quan sát mạch điện gồm pin, công tắc K, bóng đèn Đ.{{ho}}
a) Trong hình, công tắc K đang [[mở|đóng]], mạch [[hở|kín]] nên đèn [[không sáng|sáng]].
b) Đóng công tắc K thì mạch [[kín|hở]], đèn [[sáng|không sáng]].
c) Muốn có dòng điện trong mạch cần có [[nguồn điện|nam châm|nước]] và mạch phải [[kín|hở]].
PHAN II. Luyện tập
@ b1 | Bài 1. Kiểm tra vật dẫn điện
de: Nối lần lượt các vật vào giữa hai điểm M, N của mạch.{{thu}}
= Thìa inox => Đèn sáng
= Thước nhựa => Đèn không sáng
= Dây đồng => Đèn sáng
= Cục tẩy => Đèn không sáng
= Giấy nhôm => Đèn sáng
= Đũa tre khô => Đèn không sáng
@ b2 | Bài 2. Tìm lỗi
de: Bạn Hà lắp đèn pin nhưng đèn không sáng. Kể bốn nguyên nhân có thể và cách kiểm tra.
mau: Pin hết điện: thay pin mới. Lắp ngược cực pin: lắp lại cho đúng chiều + và −.
mau: Bóng đèn bị đứt dây tóc hoặc hỏng: thay bóng khác. Công tắc hoặc chỗ tiếp xúc bị gỉ, hở: lau sạch, vặn chặt.
PHAN III. Vận dụng
@ vd | Bài 3. An toàn điện
de: Vì sao dây điện có lõi đồng, vỏ nhựa? Vì sao không chạm tay ướt vào ổ điện? Nêu cách cứu người bị điện giật.
mau: Đồng dẫn điện tốt; nhựa cách điện, tránh điện giật và chập mạch. Nước máy, mồ hôi dẫn điện nên tay ướt dễ bị điện giật.
mau: Ngắt cầu dao ngay. Nếu không ngắt được thì đứng trên vật khô cách điện, dùng cây gỗ khô gạt dây điện ra, không chạm trực tiếp vào người bị nạn. Gọi 115, hô hấp nhân tạo nếu ngừng thở.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Dòng điện là
+ dòng các hạt mang điện dịch chuyển có hướng
- dòng các nguyên tử dịch chuyển hỗn loạn
- dòng các phân tử nước chảy trong ống
- dòng ánh sáng truyền trong dây dẫn
> Trong kim loại, các hạt đó là electron tự do.
? Nguồn điện có tác dụng
+ cung cấp năng lượng, duy trì dòng điện trong mạch
- làm giảm dòng điện trong mạch
- ngắt dòng điện khi có sự cố
- biến ánh sáng thành âm thanh
> Ví dụ pin, ắc quy, máy phát điện.
? Thiết bị nào là nguồn điện?
+ Ắc quy
- Bóng đèn
- Công tắc
- Bếp điện
> Ắc quy tích trữ năng lượng hóa học, chuyển thành điện.
? Pin có hai cực là
+ cực dương và cực âm
- cực bắc và cực nam
- cực nóng và cực lạnh
- cực to và cực nhỏ
> Kí hiệu + và −.
? Trong dây dẫn kim loại, dòng điện là dòng
+ electron tự do dịch chuyển có hướng
- hạt nhân dịch chuyển có hướng
- nguyên tử dịch chuyển có hướng
- ion dương dịch chuyển có hướng
> Ion kim loại chỉ dao động quanh vị trí cố định.
? Vật nào dẫn điện tốt?
+ Dây đồng
- Dây nylon
- Ống nhựa
- Thanh thủy tinh
> Kim loại dẫn điện tốt.
? Vật liệu nào cách điện?
+ Sứ
- Bạc
- Nhôm
- Than chì
> Sứ dùng làm vật cách điện trên cột điện.
? Nhóm nào gồm toàn vật dẫn điện?
+ Đồng, sắt, nước muối
- Đồng, nhựa, sắt
- Gỗ khô, sắt, nhôm
- Cao su, bạc, vàng
> Nhựa, gỗ khô, cao su là vật cách điện.
? Đèn trong mạch điện sáng khi
+ mạch kín và có nguồn điện
- mạch hở và có nguồn điện
- mạch kín nhưng không có nguồn điện
- chỉ cần có dây dẫn
> Cần đủ hai điều kiện.
? Trong kí hiệu {{pin}}, vạch dài biểu diễn
+ cực dương
- cực âm
- dây dẫn
- công tắc
> Vạch ngắn là cực âm.
? Vỏ dây điện làm bằng nhựa vì nhựa
+ cách điện
- dẫn điện tốt
- phát sáng
- có từ tính
> Bảo vệ người dùng và tránh chập mạch.
? Dấu hiệu nào cho thấy có dòng điện chạy qua quạt điện?
+ Cánh quạt quay
- Quạt có màu xanh
- Quạt được cắm vào ổ nhưng đứng yên
- Quạt đặt trên bàn
> Dòng điện làm động cơ quay.
? Nguồn điện nào sử dụng năng lượng ánh sáng?
+ Pin mặt trời
- Ắc quy
- Pin con thỏ
- Đi-na-mô
> Chuyển quang năng thành điện năng.
? Pin đồng hồ ghi 1,5 V. Khi hết pin thì
+ pin không duy trì được dòng điện
- dây dẫn trong đồng hồ bị mất
- đồng hồ nặng hơn
- pin có dòng điện mạnh hơn
> Các chất trong pin đã phản ứng gần hết.
? Cơ thể người
+ dẫn điện
- cách điện hoàn toàn
- là nguồn điện 220 V
- chỉ dẫn điện khi trời nóng
> Vì vậy chạm vào điện 220 V rất nguy hiểm.
? Pin đã dùng hết nên
+ bỏ vào điểm thu gom pin
- đốt chung với rác
- ném xuống ao
- chôn trong vườn
> Pin chứa kim loại nặng gây ô nhiễm.
T Xét mạch điện sau (pin, đèn còn tốt).{{kin}}
+ Công tắc K đang đóng. | Thanh công tắc nối hai tiếp điểm.
+ Có dòng điện chạy qua đèn. | Mạch kín, có nguồn điện.
- Tháo pin ra, đèn vẫn sáng. | Không còn nguồn điện.
- Thay một đoạn dây đồng bằng dây nylon, đèn vẫn sáng. | Nylon cách điện, mạch hở.
T Xét vật dẫn điện và vật cách điện.
+ Kim loại dẫn điện vì có nhiều electron tự do. | Chúng dịch chuyển có hướng khi nối với nguồn.
- Vật cách điện không chứa electron. | Mọi chất đều có electron, nhưng ở vật cách điện rất ít electron tự do.
+ Gỗ ướt dẫn điện tốt hơn gỗ khô. | Nước có lẫn chất tan dẫn điện.
- Không khí bình thường dẫn điện rất tốt. | Bình thường không khí cách điện.
T Xét việc dùng pin.
+ Lắp pin đúng cực theo chỉ dẫn. | Lắp ngược thiết bị có thể không hoạt động.
- Nối trực tiếp hai cực pin bằng dây đồng để kiểm tra pin. | Gây đoản mạch, pin nóng, có thể cháy nổ.
+ Lâu không dùng nên tháo pin ra khỏi thiết bị. | Tránh pin chảy nước làm hỏng thiết bị.
- Pin tiểu 1,5 V gây giật chết người khi chạm tay. | Điện áp quá nhỏ, không nguy hiểm.
E Dòng điện là gì? Nêu điều kiện để có dòng điện trong mạch.
> Dòng điện là dòng các hạt mang điện dịch chuyển có hướng.
> Điều kiện: có nguồn điện và mạch điện kín gồm các vật dẫn điện.
E Kể năm nguồn điện và một thiết bị dùng mỗi nguồn.
> Pin tiểu: điều khiển ti vi; pin cúc áo: đồng hồ; ắc quy: xe máy; pin mặt trời: máy tính bỏ túi; máy phát điện: thắp sáng khi mất điện.
E Kể tên các bộ phận dẫn điện và cách điện của một phích cắm điện.
> Dẫn điện: hai chốt cắm bằng kim loại, lõi dây đồng. Cách điện: vỏ nhựa của phích, vỏ dây.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Mạch có đèn không sáng, nối hai đầu M, N bằng thìa inox thì đèn sáng, bằng thước gỗ khô thì không. Kết luận:{{thu}}
+ inox dẫn điện, gỗ khô cách điện
- inox cách điện, gỗ khô dẫn điện
- cả hai đều dẫn điện
- đèn bị hỏng
> Đèn sáng chứng tỏ mạch kín.
? Chim đậu trên một dây điện cao thế không bị giật vì
+ hai chân ở cùng một dây, hầu như không có dòng điện qua chim
- chân chim là vật cách điện hoàn toàn
- dây cao thế không có điện
- chim có lông dày
> Nếu chim chạm cùng lúc hai dây hoặc dây và cột thì sẽ bị điện giật.
? Ghép nối tiếp 3 pin 1,5 V đúng chiều được bộ nguồn
+ 4,5 V
- 1,5 V
- 3 V
- 0,5 V
> 1,5 · 3 = 4,5 (V).
? Một đèn pin dùng 2 pin 1,5 V. Nếu lắp ngược một pin thì đèn không sáng vì
+ tác dụng của hai pin triệt tiêu nhau
- hai pin bị hết điện ngay
- bóng đèn bị đứt
- vỏ đèn cách điện
> Tổng hiệu điện thế của hai pin bằng 0.
? Nước tinh khiết dẫn điện rất kém, còn nước máy, nước muối dẫn điện vì
+ có các ion hòa tan
- có nhiều electron tự do như kim loại
- có bọt khí
- có nhiệt độ cao hơn
> Ion dịch chuyển có hướng tạo thành dòng điện.
? Cắm hai thanh kim loại khác nhau (đồng và kẽm) vào quả chanh làm đồng hồ nhỏ chạy được vì
+ tạo thành một pin từ phản ứng hóa học
- quả chanh tích trữ ánh sáng
- kim loại tự sinh ra nước
- đồng hồ chạy nhờ trọng lực
> Năng lượng hóa học chuyển thành điện năng.
? Sạc dự phòng ghi 10 000 mAh. Điện thoại có pin 4 000 mAh, mỗi lần sạc hao phí 20% dung lượng lấy ra. Số lần sạc đầy là
+ 2 lần
- 2,5 lần
- 3 lần
- 1 lần
> Dung lượng dùng được: 10 000 · 0,8 = 8 000; 8 000 : 4 000 = 2.
? Thợ điện đeo găng tay cao su, đi ủng cao su để
+ ngăn dòng điện đi qua cơ thể
- tăng ma sát khi trèo
- giữ ấm tay chân
- dẫn điện xuống đất nhanh hơn
> Cao su cách điện.
? Mạch gồm pin, công tắc, hai đèn. Khi đóng công tắc cả hai đèn đều không sáng, thay pin mới cả hai vẫn không sáng. Nguyên nhân <b>không</b> hợp lí là
+ pin hết điện
- dây dẫn bị đứt ngầm
- công tắc tiếp xúc kém
- bóng đèn bị đứt dây tóc
> Pin đã được thay mới.
T Một nhóm thử độ sáng của đèn khi nối các vật vào giữa M, N: dây đồng (sáng rõ), ruột bút chì (sáng yếu), nước muối (sáng yếu), dây nylon (không sáng).{{thu}}
+ Ruột bút chì là vật dẫn điện. | Đèn sáng, dù yếu.
+ Dây đồng dẫn điện tốt hơn ruột bút chì. | Đèn sáng rõ hơn.
- Dây nylon làm pin hết điện nên đèn tắt. | Nylon cách điện.
+ Cho thêm muối vào nước, đèn có thể sáng hơn. | Nhiều ion hơn, dẫn điện tốt hơn.
T Xét xe đạp điện dùng ắc quy.
+ Khi chạy, ắc quy là nguồn điện. | Cung cấp điện cho động cơ.
+ Khi sạc, điện năng được chuyển thành năng lượng hóa học trong ắc quy. | Ắc quy tích trữ năng lượng.
- Xe chạy được mãi mà không cần sạc. | Năng lượng dự trữ cạn dần.
- Nên sạc qua đêm, phủ chăn kín lên bộ sạc. | Bộ sạc nóng, dễ cháy, cần để nơi thoáng.
S Một bộ nguồn cần 9 V, ghép nối tiếp từ các pin 1,5 V. Cần bao nhiêu pin?
= 6 | pin | 9/1.5
> 9 : 1,5 = 6 (pin).
S Đèn ngủ dùng pin sạc hoạt động được 12 giờ mỗi lần sạc. Mỗi đêm bật 1,5 giờ thì sau bao nhiêu đêm phải sạc lại?
= 8 | đêm | 12/1.5
> 12 : 1,5 = 8 (đêm).
E Trong phòng có một bóng đèn được điều khiển từ hai đầu cầu thang. Theo em, vì sao phải dùng công tắc đặc biệt thay cho công tắc thường?
> Công tắc thường chỉ đóng hoặc ngắt mạch. Nếu mắc hai công tắc thường nối tiếp, khi một cái mở thì cái kia không bật được đèn.
> Công tắc ba cực (công tắc cầu thang) chuyển dòng điện sang một trong hai nhánh dây, nên bật tắt được ở cả hai đầu.
E Em hãy thiết kế dụng cụ báo mưa đơn giản dùng pin, chuông điện, hai bản kim loại, giấy thấm có tẩm muối khô. Giải thích hoạt động.
> Mắc pin, chuông, hai bản kim loại nối tiếp; kẹp giấy thấm tẩm muối khô vào giữa hai bản, đặt ngoài trời.
> Khi khô, giấy cách điện, mạch hở, chuông không kêu. Khi mưa, nước hòa tan muối tạo dung dịch dẫn điện, mạch kín, chuông kêu.
E Giải thích vì sao khi sửa chữa điện trong nhà phải ngắt cầu dao, treo biển báo và đứng trên ghế gỗ khô.
> Ngắt cầu dao để mạch hở, không còn dòng điện. Treo biển để người khác không đóng lại.
> Ghế gỗ khô cách điện với đất, nếu lỡ chạm dây có điện thì khó có dòng điện qua người xuống đất. Vẫn phải dùng bút thử điện kiểm tra trước khi chạm.
""", hinh=dict(pin=kh("pin", 80), ho=fig(HO), kin=fig(KIN), thu=fig(THU)))
