# KHTN 8 (KNTT) - Bai 46
from khtn8_lib import *
import math
def _tm(w=430):
    """So luong tho va linh mieu dao dong (minh hoa)."""
    f = lambda a, h, tr, y0: "M" + "L".join(f"{45 + 3.3 * i:.1f} {y0 - h * math.sin((i - tr) * 2 * math.pi / 50):.1f}" for i in range(101))
    g = ten(45, 175, 400, 175) + ten(45, 175, 45, 15) + duong(f(0, 48, 0, 85), "#2563eb", 3) + duong(f(0, 25, 10, 125), "#dc2626", 3, "7 4")
    return svg(430, 215, g + chu(53, 20, "số lượng", s=12, a="start") + chu(400, 193, "thời gian", s=12, a="end") + duong("M60 204H90", "#2563eb", 3) + chu(96, 208, "thỏ", s=12, a="start") + duong("M140 204H170", "#dc2626", 3, "7 4") + chu(176, 208, "linh miêu", s=12, a="start"), w)
META, KEY, PHIEU, BAI_TAP = doc(46, r"""
TEN Cân bằng tự nhiên | ⚖️
IC ⚖️ | Cân bằng tự nhiên | Trạng thái ổn định của các cấp tổ chức sống
IC 🐇 | Khống chế sinh học | Các loài kìm hãm số lượng lẫn nhau
IC 🔥 | Mất cân bằng | Nguyên nhân và biện pháp bảo vệ
PHAN I. Hình thành kiến thức
@ kn | Hoạt động 1. Khái niệm cân bằng tự nhiên
de: Cân bằng tự nhiên là trạng thái ổn định tự nhiên của các cấp độ tổ chức sống, hướng tới sự thích nghi cao nhất với điều kiện sống.
= Số cá thể của quần thể dao động quanh mức phù hợp với nguồn sống => Cân bằng của quần thể
= Số lượng thỏ và linh miêu khống chế lẫn nhau => Khống chế sinh học trong quần xã
= Vật chất được tuần hoàn, các loài ổn định trong thời gian dài => Cân bằng của hệ sinh thái
@ qt | Hoạt động 2. Trạng thái cân bằng của quần thể
de: Một quần thể nai sống trong khu rừng có lượng cỏ nhất định.
a) Khi số nai ít, thức ăn dồi dào, tỉ lệ sinh [[tăng|giảm]], tỉ lệ tử vong [[giảm|tăng]] nên số nai [[tăng|giảm]].
b) Khi số nai quá nhiều, thức ăn thiếu, tỉ lệ sinh [[giảm|tăng]], tỉ lệ tử vong [[tăng|giảm]] nên số nai [[giảm|tăng]].
c) Nhờ cơ chế này, số lượng nai được duy trì ở mức [[phù hợp với nguồn sống|cao nhất có thể|bằng 0]].
@ kc | Hoạt động 3. Khống chế sinh học
de: Đồ thị minh họa số lượng thỏ và linh miêu (ăn thỏ) theo thời gian.{{tm}}
a) Khi thỏ tăng, linh miêu có nhiều thức ăn nên sau đó [[tăng|giảm]].
b) Linh miêu nhiều, ăn nhiều thỏ nên thỏ [[giảm|tăng]].
c) Thỏ ít, linh miêu đói nên [[giảm|tăng]], rồi thỏ lại [[tăng|giảm]].
d) Hiện tượng số lượng loài này bị loài khác kìm hãm gọi là [[khống chế sinh học|đa dạng sinh học|ô nhiễm]].
@ mc | Hoạt động 4. Nguyên nhân mất cân bằng tự nhiên
de: Xếp mỗi nguyên nhân vào nhóm phù hợp.
= Núi lửa phun trào => Do tự nhiên
= Chặt phá rừng => Do con người
= Động đất, sóng thần => Do tự nhiên
= Nhập ốc bươu vàng về nuôi => Do con người
= Săn bắt động vật hoang dã => Do con người
= Xả nước thải chưa xử lí => Do con người
= Hạn hán kéo dài tự nhiên => Do tự nhiên
ghi: Biện pháp: hạn chế ô nhiễm; bảo vệ, trồng rừng; khai thác hợp lí; kiểm soát sinh vật ngoại lai; sử dụng thiên địch; tuyên truyền.
PHAN II. Luyện tập
@ b1 | Bài 1. Dự đoán hệ quả
de: Trên một cánh đồng có lúa, sâu, chim ăn sâu, rắn, chuột. Chuột ăn lúa, rắn ăn chuột.
a) Bắt hết chim ăn sâu thì sâu [[tăng|giảm]], năng suất lúa [[giảm|tăng]].
b) Bắt hết rắn thì chuột [[tăng|giảm]].
c) Phun thuốc trừ sâu quá nhiều làm chim [[thiếu thức ăn, nhiễm độc|phát triển mạnh]].
d) Thả thêm thiên địch của sâu giúp số sâu [[giảm|tăng]] mà không [[gây ô nhiễm|tốn công]].
@ b2 | Bài 2. Giải thích
de: Ngày trước một số nơi diệt chim sẻ vì chim ăn thóc. Sau đó mùa màng lại mất nặng do châu chấu và sâu. Hãy giải thích.
mau: Chim sẻ ăn thóc nhưng cũng ăn rất nhiều châu chấu, sâu, nhất là khi nuôi con. Khi diệt hết chim sẻ, châu chấu, sâu mất kẻ khống chế nên bùng phát, phá hoại mùa màng nhiều hơn số thóc chim ăn.
mau: Bài học: trước khi tác động đến một loài phải tìm hiểu quan hệ của nó với các loài khác.
PHAN III. Vận dụng
@ vd | Bài 3. Giữ cân bằng ở địa phương em
de: Chọn một hoạt động ở địa phương có thể làm mất cân bằng tự nhiên. Mô tả và đề xuất hai biện pháp.
mau: Ví dụ: san lấp kênh rạch và dừa nước để xây nhà. Mất nơi ở của tôm, cá, chim; nước khó thoát gây ngập; nước bẩn hơn.
mau: Biện pháp: giữ hành lang cây xanh ven kênh, trồng lại dừa nước; quy hoạch xây dựng, xử lí nước thải, không xả rác xuống kênh.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Cân bằng tự nhiên là
+ trạng thái ổn định tự nhiên của các cấp độ tổ chức sống
- trạng thái mọi loài có số cá thể bằng nhau
- trạng thái số lượng sinh vật không bao giờ thay đổi
- trạng thái do con người điều khiển hoàn toàn
> Số lượng vẫn dao động nhưng quanh một mức ổn định.
? Khống chế sinh học là hiện tượng
+ số lượng loài này bị loài khác kìm hãm ở mức nhất định
- con người dùng thuốc diệt hết một loài sinh vật
- các loài sống tách biệt, không ảnh hưởng đến nhau
- một loài tăng số lượng không có giới hạn
> Ví dụ: chim sâu khống chế sâu, mèo khống chế chuột.
? Khi số lượng cá thể của quần thể tăng quá cao thì
+ tử vong tăng, sinh sản giảm
- tử vong giảm, sinh sản tăng
- nguồn sống tăng lên
- mọi cá thể đều lớn nhanh
> Thiếu thức ăn, nơi ở làm số lượng giảm về mức cân bằng.
? Hoạt động nào làm mất cân bằng tự nhiên?
+ Phá rừng đầu nguồn
- Trồng cây gây rừng
- Xử lí nước thải
- Dùng thiên địch
> Phá rừng làm mất nơi ở của sinh vật, gây lũ, xói mòn.
? Nguyên nhân tự nhiên gây mất cân bằng là
+ núi lửa phun trào
- đốt rừng làm rẫy
- đánh bắt cá quá mức
- xả rác thải nhựa
> Ba nguyên nhân còn lại do con người.
? Dùng ong mắt đỏ diệt sâu đục thân là ứng dụng của
+ khống chế sinh học
- ô nhiễm môi trường
- quang hợp
- cộng sinh
> Ong mắt đỏ đẻ trứng vào trứng sâu, làm trứng sâu không nở.
? Khi cáo giảm mạnh, số lượng thỏ thường
+ tăng lên trong thời gian đầu
- giảm ngay về 0
- không bao giờ thay đổi
- bằng số lượng cáo
> Thỏ ít bị ăn thịt hơn nên tăng, đến khi thiếu cỏ thì giảm.
? Biện pháp duy trì cân bằng tự nhiên là
+ khai thác tài nguyên hợp lí
- săn bắt tự do
- thả sinh vật ngoại lai
- tăng dùng thuốc hóa học
> Khai thác ở mức sinh vật kịp phục hồi.
? Ốc bươu vàng phát triển mạnh ở nước ta vì
+ sinh sản nhanh, ít thiên địch
- được pháp luật bảo vệ
- chúng chỉ ăn rác
- chúng không ăn lúa
> Loài ngoại lai thiếu kẻ thù tự nhiên dễ bùng phát.
? Hệ sinh thái nào dễ mất cân bằng nhất?
+ Ruộng chỉ trồng một giống lúa
- Rừng nguyên sinh
- Rừng ngập mặn tự nhiên
- Rạn san hô khỏe mạnh
> Ít loài, chuỗi thức ăn đơn giản nên kém ổn định.
? Trong một hệ sinh thái cân bằng,
+ vật chất được tuần hoàn liên tục
- không có loài nào bị ăn thịt
- không có sinh vật nào chết
- chỉ có sinh vật sản xuất
> Sinh vật sinh ra, chết đi, được phân giải và chất khoáng quay lại cho cây.
? Ếch ăn sâu bọ. Nếu bắt ếch quá nhiều thì
+ sâu bọ phát triển mạnh
- sâu bọ giảm
- cây trồng ít bị hại
- rắn tăng nhanh
> Mất thiên địch, sâu bọ tăng. Rắn ăn ếch lại thiếu thức ăn.
? Loài nào là thiên địch của chuột?
+ Rắn
- Thỏ
- Sâu
- Trâu
> Rắn bắt chuột làm thức ăn.
? Nước thải giàu chất dinh dưỡng đổ vào hồ làm tảo nở hoa, cá chết. Đó là biểu hiện của
+ mất cân bằng tự nhiên
- cân bằng tự nhiên
- đa dạng sinh học tăng
- khống chế sinh học
> Tảo tăng quá mức, khi chết bị phân hủy làm nước thiếu oxygen.
? Vai trò của cân bằng tự nhiên là
+ giúp hệ sinh thái tồn tại ổn định, lâu dài
- làm mọi loài có số lượng bằng nhau
- làm môi trường không bao giờ thay đổi
- giúp loài mạnh loại bỏ tất cả loài khác
> Nhờ cân bằng, các loài cùng tồn tại và thích nghi.
? Lập khu bảo tồn biển, cấm đánh bắt vài năm giúp
+ cá có thời gian sinh sản và phục hồi số lượng
- cá chuyển sang sống trên cạn
- giảm số loài cá
- nước biển bớt mặn
> Quần thể cá phục hồi và lan sang vùng xung quanh.
T Xét đồ thị số lượng thỏ và linh miêu.{{tm}}
+ Hai loài cùng dao động quanh một mức nhất định. | Cả hai đường đều lên xuống lặp lại.
+ Linh miêu đạt đỉnh sau thỏ. | Linh miêu cần thời gian sinh sản sau khi có nhiều thức ăn.
- Linh miêu sẽ ăn hết thỏ rồi cùng biến mất. | Khi thỏ ít, linh miêu giảm, thỏ phục hồi.
- Số lượng thỏ không ảnh hưởng đến linh miêu. | Thỏ là thức ăn của linh miêu.
T Xét khái niệm cân bằng tự nhiên.
+ Cân bằng tự nhiên là cân bằng động. | Số lượng luôn dao động quanh mức ổn định.
- Khi cân bằng, số cá thể của mỗi loài giữ nguyên từng ngày. | Vẫn có sinh ra, chết đi.
+ Hệ sinh thái có khả năng tự điều chỉnh trong giới hạn nhất định. | Nếu tác động quá mạnh thì không tự phục hồi được.
- Con người không thể làm mất cân bằng tự nhiên. | Phá rừng, ô nhiễm, săn bắt đều gây mất cân bằng.
T Xét việc dùng thiên địch thay cho thuốc trừ sâu.
+ Ít gây ô nhiễm đất, nước. | Không đưa hóa chất vào môi trường.
+ An toàn hơn cho người ăn rau. | Rau không có dư lượng thuốc.
- Diệt được toàn bộ sâu ngay trong một ngày. | Thiên địch giữ số sâu ở mức thấp, cần thời gian.
- Có thể nhập bất cứ loài thiên địch nào về thả. | Phải nghiên cứu kĩ, tránh thành loài xâm hại.
E Cân bằng tự nhiên là gì? Cho ví dụ ở quần thể và quần xã.
> Là trạng thái ổn định tự nhiên của các cấp độ tổ chức sống, hướng tới thích nghi cao nhất với điều kiện sống.
> Quần thể: số nai trong rừng dao động quanh mức phù hợp với lượng cỏ. Quần xã: số sâu và số chim ăn sâu khống chế lẫn nhau.
E Nêu các nguyên nhân gây mất cân bằng tự nhiên.
> Do tự nhiên: động đất, núi lửa, lũ lụt, hạn hán, dịch bệnh.
> Do con người: phá rừng, săn bắt quá mức, ô nhiễm, nhập loài ngoại lai, xây dựng làm mất nơi sống.
E Nêu các biện pháp bảo vệ, duy trì cân bằng tự nhiên.
> Hạn chế ô nhiễm; bảo vệ rừng, trồng cây; khai thác hợp lí; bảo vệ loài quý hiếm; kiểm soát loài ngoại lai; dùng thiên địch; ứng phó biến đổi khí hậu; giáo dục, tuyên truyền.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Đưa sói trở lại một vườn quốc gia, số hươu giảm, cây ven suối mọc lại, hải li và chim tăng. Điều này cho thấy
+ một loài ăn thịt có thể ảnh hưởng đến cả hệ sinh thái
- sói ăn cỏ nên cây mọc tốt
- hươu không liên quan đến cây ven suối
- sói là loài có hại cần loại bỏ
> Sói khống chế hươu, cây non không bị ăn hết nên phục hồi, tạo nơi sống cho loài khác.
? Quần thể thỏ có 400 con, sau một năm sinh thêm 35%, chết 20% so với số đầu năm. Cuối năm có
+ 460 con
- 480 con
- 540 con
- 455 con
> Tăng: 400 · 0,35 = 140; chết: 400 · 0,2 = 80. Cuối năm: 400 + 140 − 80 = 460 (con).
? Trong lưới thức ăn, khi loài ăn thịt đầu bảng biến mất thì
+ con mồi của nó tăng, thức ăn của con mồi giảm
- mọi loài đều tăng như nhau
- chỉ có sinh vật phân giải bị ảnh hưởng
- hệ sinh thái ổn định hơn
> Ảnh hưởng truyền xuống các bậc dinh dưỡng thấp hơn.
? Một con cú mèo mỗi đêm bắt 3 con chuột. Mỗi con chuột ăn hại khoảng 2 kg thóc một năm. Trong 30 đêm một con cú giúp giữ lại mỗi năm khoảng
+ 180 kg thóc
- 90 kg thóc
- 60 kg thóc
- 6 kg thóc
> Số chuột: 3 · 30 = 90 (con). Thóc: 90 · 2 = 180 (kg).
? Sau nhiều lần phun cùng một loại thuốc, sâu vẫn bùng phát vì
+ sâu kháng thuốc sống sót, còn thiên địch bị chết
- thuốc là thức ăn của sâu
- cây trồng tạo ra sâu
- sâu tránh nắng tốt hơn
> Nên kết hợp thiên địch, luân canh, bẫy thay vì chỉ dùng thuốc.
? Hệ sinh thái nào có khả năng tự phục hồi sau một tác động nhỏ tốt nhất?
+ Hệ có nhiều loài và lưới thức ăn phức tạp
- Hệ có một loài cây và một loài sâu
- Hệ vừa bị rải chất độc hóa học
- Hệ chỉ có sinh vật tiêu thụ
> Các loài có thể thay thế vai trò của nhau.
? Người dân đánh cá bằng mìn. Hệ quả lâu dài là
+ cá mọi cỡ và nơi ở của chúng đều bị hủy
- chỉ cá to bị bắt nên cá con lớn nhanh
- san hô phát triển nhanh hơn
- cá sinh sản nhiều hơn vì sợ
> Mìn giết cả cá con, trứng, phá rạn san hô nên quần thể khó phục hồi.
? Trồng hoa ở bờ ruộng lúa giúp giảm sâu hại vì hoa
+ thu hút ong kí sinh và côn trùng ăn sâu
- có chất độc giết mọi côn trùng
- che hết nắng của lúa
- hút hết nước của sâu
> Phấn, mật hoa là thức ăn cho thiên địch trưởng thành.
? Một khu rừng chịu nuôi tối đa 300 con hươu. Hiện có 420 con. Dự đoán hợp lí là
+ số hươu sẽ giảm do thiếu thức ăn
- số hươu sẽ tăng mãi
- số hươu giữ nguyên 420
- rừng tự mở rộng để đủ cỏ
> Số lượng vượt khả năng cung cấp nguồn sống nên cạnh tranh gay gắt, nhiều con chết hoặc di cư.
T Trên một đảo không có thú ăn thịt, 29 con tuần lộc được thả. Sau 19 năm tăng lên 6 000 con, địa y bị ăn gần hết; năm sau nữa chỉ còn 42 con.
+ Số lượng tăng nhanh vì thức ăn nhiều, không có kẻ thù. | Nguồn sống dồi dào, tử vong thấp.
+ Quần thể sụp đổ do hết thức ăn. | Địa y mọc rất chậm, bị ăn cạn.
- Nếu có chó sói, số tuần lộc chắc chắn tăng nhanh hơn. | Sói khống chế số tuần lộc, có thể tránh bùng nổ rồi sụp đổ.
- Số tuần lộc giảm 42 con. | Giảm 6 000 − 42 = 5 958 con.
T Một hồ bị nhiễm phân bón. Lượng oxygen trong nước giảm từ 8 mg/L xuống 2 mg/L, tảo tăng mạnh.
+ Oxygen giảm còn một phần tư so với ban đầu. | 2 : 8 = 0,25.
+ Vi khuẩn phân hủy xác tảo dùng nhiều oxygen. | Đây là nguyên nhân làm oxygen giảm.
- Cá phát triển mạnh vì có nhiều tảo. | Thiếu oxygen làm cá chết.
+ Giảm phân bón chảy xuống hồ là cách xử lí tận gốc. | Cắt nguồn dinh dưỡng dư thừa.
S Số sâu trên một ruộng giảm từ 2 500 con xuống 600 con sau khi thả ong mắt đỏ. Số sâu giảm bao nhiêu phần trăm?
= 76 | % | (2500-600)/2500*100
> (2 500 − 600) : 2 500 = 0,76, tức là 76%.
S Một con chim sâu ăn 120 con sâu mỗi ngày. Trong 30 ngày, 5 con chim ăn được bao nhiêu con sâu?
= 18000 | con | 120*30*5
> 120 · 30 · 5 = 18 000 (con).
E Vì sao nói cân bằng tự nhiên là trạng thái cân bằng động? Dựa vào quan hệ giữa chuột và rắn để giải thích.
> Số lượng các loài luôn thay đổi nhưng dao động quanh một mức ổn định.
> Chuột tăng, rắn có nhiều thức ăn nên tăng; rắn nhiều làm chuột giảm; chuột giảm làm rắn thiếu ăn nên giảm; chuột lại tăng. Quá trình lặp lại, không loài nào tăng mãi hay mất hẳn.
E Gia đình bác Năm muốn nhập một loài cá lạ, lớn rất nhanh, về thả ra kênh. Em sẽ khuyên bác thế nào?
> Không nên. Loài lạ có thể ăn cá, trứng cá bản địa, tranh thức ăn, sinh sản nhanh khi không có thiên địch và làm mất cân bằng hệ sinh thái kênh, rất khó diệt trừ.
> Nếu muốn nuôi phải hỏi cơ quan thủy sản xem loài đó có được phép nuôi không, nuôi trong ao kín, không để thoát ra ngoài. Tốt hơn nên chọn giống bản địa.
E Đề xuất kế hoạch giảm chuột hại lúa cho một xã mà không dùng bả độc.
> Bảo vệ rắn, cú mèo, nuôi mèo, chó; cấm bắt rắn, cú. Đặt bẫy bán nguyệt, rào nylon quanh ruộng.
> Dọn bờ bụi, đào hang bắt chuột trước vụ; gieo cấy cùng lúc để chuột không có thức ăn liên tục; cả xã cùng làm một đợt. Theo dõi số chuột bắt được mỗi tuần để đánh giá.
""", hinh=dict(tm=_tm()))
