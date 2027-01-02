# KHTN 8 (KNTT) - Bai 44
from khtn8_lib import *
L1 = luoi({"Cỏ": (50, 195), "Châu chấu": (80, 112), "Thỏ": (275, 165), "Chuột": (190, 120), "Ếch": (85, 42), "Rắn": (190, 52), "Cáo": (345, 95), "Đại bàng": (310, 22)},
    [("Cỏ", "Châu chấu"), ("Cỏ", "Chuột"), ("Cỏ", "Thỏ"), ("Châu chấu", "Ếch"), ("Ếch", "Rắn"), ("Chuột", "Rắn"), ("Thỏ", "Cáo"), ("Rắn", "Đại bàng"), ("Thỏ", "Đại bàng")], 380, 220)
def thapst(rows, w=400):
    g = ""
    for i, (t, v, b) in enumerate(rows): g += hcn(150 - b / 2, 130 - 38 * i, b, 36, ("#86efac", "#fde68a", "#fdba74", "#fca5a5")[i], dw=1.5) + chu(300, 153 - 38 * i, f"{t}: {v}", s=13, a="start")
    return svg(520, 178, g, w)
META, KEY, PHIEU, BAI_TAP = doc(44, r"""
TEN Hệ sinh thái | 🕸️
IC 🏞️ | Hệ sinh thái | Quần xã sinh vật và môi trường sống
IC 🔗 | Chuỗi và lưới thức ăn | Quan hệ dinh dưỡng giữa các loài
IC 🔺 | Tháp sinh thái | Số lượng, sinh khối, năng lượng
IC ♻️ | Trao đổi chất, năng lượng | Tuần hoàn vật chất, dòng năng lượng một chiều
PHAN I. Hình thành kiến thức
@ kn | Hoạt động 1. Thành phần của hệ sinh thái
de: Xếp các yếu tố của một hồ nước vào thành phần tương ứng.
= Nước, ánh sáng, chất khoáng => Thành phần vô sinh
= Tảo, rong, sen => Sinh vật sản xuất
= Cá, tôm, chim bói cá => Sinh vật tiêu thụ
= Vi khuẩn, nấm trong bùn => Sinh vật phân giải
ghi: Ghi nhớ: hệ sinh thái gồm quần xã sinh vật và môi trường sống của chúng. Có hệ sinh thái tự nhiên (rừng, biển) và nhân tạo (ruộng lúa, bể cá, đô thị).
@ ca | Hoạt động 2. Chuỗi thức ăn
de: Xét chuỗi: Lúa → Chuột → Rắn → Đại bàng.
a) Mũi tên chỉ chiều từ sinh vật [[bị ăn sang sinh vật ăn nó|ăn sang sinh vật bị ăn]].
b) Lúa là sinh vật [[sản xuất|tiêu thụ bậc 1|phân giải]].
c) Chuột là sinh vật tiêu thụ [[bậc 1|bậc 2|bậc 3]], rắn là sinh vật tiêu thụ [[bậc 2|bậc 1|bậc 3]], đại bàng là sinh vật tiêu thụ [[bậc 3|bậc 2|bậc 1]].
d) Nếu rắn bị bắt hết thì số chuột sẽ [[tăng|giảm]], lúa bị phá [[nhiều hơn|ít hơn]].
@ la | Hoạt động 3. Lưới thức ăn
de: Quan sát lưới thức ăn của một đồng cỏ.{{l1}}
a) Sinh vật sản xuất là [[cỏ|châu chấu|đại bàng]].
b) Sinh vật tiêu thụ bậc 1 gồm châu chấu, chuột và [[thỏ|rắn|ếch]].
c) Chuỗi thức ăn dài nhất là: cỏ → châu chấu → [[ếch|chuột|thỏ]] → [[rắn|cáo|cỏ]] → đại bàng.
d) Loài tham gia nhiều chuỗi thức ăn gọi là [[mắt xích chung|sinh vật phân giải|loài ngoại lai]]; ví dụ: rắn.
e) Nhiều chuỗi thức ăn có mắt xích chung tạo thành [[lưới thức ăn|tháp tuổi|quần thể]].
@ nl | Hoạt động 4. Tháp sinh thái và dòng năng lượng
de: Tháp năng lượng của một đồng cỏ (kcal/m²/năm).{{t}}
a) Năng lượng giảm dần từ bậc [[thấp lên cao|cao xuống thấp]].
b) Từ cỏ sang thỏ, năng lượng còn lại 1 200 : 12 000 = [[10|1|90]] %.
c) Phần lớn năng lượng mất đi do [[hô hấp, tỏa nhiệt, chất thải|quang hợp|ánh sáng]].
d) Năng lượng truyền theo [[một chiều|vòng tuần hoàn]], còn các chất được [[tuần hoàn|mất đi hoàn toàn]] nhờ sinh vật phân giải.
PHAN II. Luyện tập
@ b1 | Bài 1. Lập chuỗi thức ăn
de: Hoàn thành mỗi chuỗi thức ăn.
a) Lá cây → [[sâu|hổ|nấm]] → chim sâu → mèo rừng.
b) Tảo → tôm nhỏ → [[cá con|rong|vi khuẩn]] → cá lớn → người.
c) [[Lá khô|Ếch|Rắn]] → giun đất → gà → cáo.
d) Cỏ → bò → [[người|cỏ|sâu]].
@ b2 | Bài 2. Vòng tuần hoàn carbon
de: Chọn cụm từ thích hợp.
a) Cây lấy khí CO₂ từ không khí nhờ quá trình [[quang hợp|hô hấp|phân giải]].
b) Động vật nhận carbon từ [[thức ăn|ánh sáng|nước]] và trả lại CO₂ qua [[hô hấp|quang hợp]].
c) Xác sinh vật được [[vi khuẩn, nấm|động vật ăn thịt|cây xanh]] phân giải, trả carbon về môi trường.
d) Đốt than, dầu làm lượng CO₂ trong không khí [[tăng|giảm]].
@ bv | Bài 3. Bảo vệ hệ sinh thái
de: Ghép biện pháp với hệ sinh thái được bảo vệ chủ yếu.
= Phòng chống cháy rừng, cấm chặt phá, lập khu bảo tồn => Hệ sinh thái rừng
= Không xả rác nhựa ra biển, cấm đánh cá bằng chất nổ => Hệ sinh thái biển
= Trồng và giữ rừng ngập mặn ven bờ => Hệ sinh thái biển
= Bón phân hợp lí, luân canh, chống xói mòn đất trồng => Hệ sinh thái nông nghiệp
= Trồng cây gây rừng, phủ xanh đồi trọc => Hệ sinh thái rừng
@ b3 | Bài 4. Vì sao chuỗi thức ăn không quá dài?
de: Trong tự nhiên, chuỗi thức ăn trên cạn thường chỉ có 3–5 mắt xích. Hãy giải thích.
mau: Qua mỗi bậc dinh dưỡng chỉ còn khoảng 10% năng lượng, phần lớn mất do hô hấp, tỏa nhiệt, chất thải. Sau vài bậc, năng lượng còn lại quá ít, không đủ nuôi thêm một quần thể ở bậc cao hơn.
PHAN III. Vận dụng
@ vd | Bài 5. Mô hình vườn – ao – chuồng
de: Hãy mô tả các mối liên hệ vật chất trong mô hình VAC và lợi ích với môi trường.
mau: Vườn cung cấp rau, cỏ cho vật nuôi và cá. Chuồng cung cấp phân (ủ hoai) bón cho vườn, làm thức ăn cho cá. Ao cung cấp nước tưới, bùn bón vườn và cá làm thực phẩm.
mau: Lợi ích: chất thải của phần này là nguyên liệu cho phần kia nên tuần hoàn vật chất khép kín hơn, giảm ô nhiễm, giảm chi phí phân bón, thức ăn, tăng thu nhập.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Hệ sinh thái bao gồm
+ quần xã sinh vật và môi trường sống của chúng
- các cá thể cùng loài và nơi ở
- các loài thực vật trong một khu vực
- đất, nước, không khí và ánh sáng
> Hệ sinh thái có thành phần vô sinh và thành phần hữu sinh.
? Sinh vật nào là sinh vật sản xuất?
+ Cây lúa
- Con trâu
- Nấm rơm
- Con ếch
> Cây lúa tự tổng hợp chất hữu cơ nhờ quang hợp.
? Nấm và vi khuẩn hoại sinh thuộc nhóm
+ sinh vật phân giải
- sinh vật sản xuất
- sinh vật tiêu thụ bậc 1
- sinh vật tiêu thụ bậc 2
> Chúng phân giải xác, chất thải thành chất vô cơ.
? Động vật ăn thực vật là sinh vật tiêu thụ
+ bậc 1
- bậc 2
- bậc 3
- bậc cao nhất
> Chúng ăn trực tiếp sinh vật sản xuất.
? Hệ sinh thái nào là nhân tạo?
+ Ruộng lúa
- Rừng nguyên sinh
- Rạn san hô
- Đồng cỏ tự nhiên
> Ruộng lúa do con người tạo ra và chăm sóc.
? Chuỗi thức ăn nào viết đúng?
+ Cỏ → thỏ → cáo
- Cáo → thỏ → cỏ
- Thỏ → cỏ → cáo
- Cỏ → cáo → thỏ
> Mũi tên đi từ sinh vật bị ăn đến sinh vật ăn nó.
? Trong chuỗi: rau → sâu → chim sâu → diều hâu, chim sâu là
+ sinh vật tiêu thụ bậc 2
- sinh vật tiêu thụ bậc 1
- sinh vật sản xuất
- sinh vật tiêu thụ bậc 3
> Sâu là bậc 1, chim sâu ăn sâu nên là bậc 2.
? Lưới thức ăn là
+ nhiều chuỗi thức ăn có mắt xích chung
- một chuỗi thức ăn rất dài
- danh sách các loài trong quần xã
- đường đi của ánh sáng
> Một loài có thể ăn nhiều loài và bị nhiều loài ăn.
? Nguồn năng lượng ban đầu của hầu hết hệ sinh thái là
+ ánh sáng mặt trời
- gió
- nhiệt trong lòng đất
- thức ăn do người cho
> Cây xanh dùng năng lượng ánh sáng để tổng hợp chất hữu cơ.
? Qua mỗi bậc dinh dưỡng, năng lượng
+ giảm dần
- tăng dần
- không đổi
- giảm rồi tăng
> Phần lớn năng lượng mất qua hô hấp, chất thải.
? Các chất trong hệ sinh thái được
+ tuần hoàn
- truyền một chiều rồi mất
- tạo ra từ không có gì
- giữ mãi trong cơ thể động vật
> Sinh vật phân giải trả các chất về môi trường để cây dùng lại.
? Thành phần vô sinh của một khu rừng là
+ đất, nước, ánh sáng, không khí
- cây gỗ, dây leo, cỏ
- nấm, vi khuẩn
- hươu, nai, hổ
> Ba nhóm còn lại là sinh vật.
? Chuỗi thức ăn có thể bắt đầu bằng
+ thực vật hoặc mùn bã hữu cơ
- chỉ động vật ăn thịt
- chỉ vi khuẩn gây bệnh
- chỉ động vật ăn cỏ
> Ví dụ: lá khô → mối → gà rừng.
? Nếu không có sinh vật phân giải thì
+ xác và chất thải tích tụ, cây thiếu chất khoáng
- cây quang hợp mạnh hơn
- động vật sống lâu hơn
- năng lượng tăng lên
> Vòng tuần hoàn vật chất bị gián đoạn.
? Tháp sinh thái luôn có đáy rộng, đỉnh hẹp là
+ tháp năng lượng
- tháp số lượng
- tháp sinh khối
- tháp tuổi
> Năng lượng luôn giảm qua mỗi bậc. Tháp số lượng, sinh khối đôi khi bị đảo ngược.
? Trong lưới thức ăn, nếu một loài có nhiều nguồn thức ăn khác nhau thì
+ dễ tồn tại khi một nguồn thức ăn bị giảm
- dễ tuyệt chủng hơn
- luôn là sinh vật sản xuất
- không bị loài nào ăn
> Loài đó có thể chuyển sang nguồn thức ăn khác.
T Xét lưới thức ăn của một đồng cỏ.{{l1}}
+ Cáo và đại bàng đều ăn thỏ. | Có mũi tên từ thỏ tới cáo và tới đại bàng.
+ Rắn có hai nguồn thức ăn là ếch và chuột. | Có hai mũi tên đi vào rắn.
- Ếch là sinh vật tiêu thụ bậc 1. | Ếch ăn châu chấu nên là bậc 2.
- Nếu thỏ biến mất, cáo không bị ảnh hưởng. | Trong lưới này cáo chỉ ăn thỏ nên bị ảnh hưởng nặng.
T Xét các thành phần của hệ sinh thái.
+ Bể cá cảnh có cây thủy sinh là một hệ sinh thái nhân tạo. | Có sinh vật và môi trường nước, do con người tạo ra.
- Sinh vật tiêu thụ tự tổng hợp được chất hữu cơ từ chất vô cơ. | Chúng lấy chất hữu cơ từ thức ăn.
+ Sinh vật sản xuất chủ yếu là thực vật và tảo. | Chúng quang hợp được.
- Hệ sinh thái chỉ tồn tại khi có con người. | Hệ sinh thái tự nhiên không cần con người.
T Xét dòng năng lượng và tuần hoàn vật chất.
+ Năng lượng truyền theo một chiều. | Từ sinh vật sản xuất qua các bậc tiêu thụ rồi tỏa ra dưới dạng nhiệt.
- Năng lượng nhiệt động vật tỏa ra được cây dùng để quang hợp. | Cây dùng năng lượng ánh sáng.
+ Nước bay hơi, ngưng tụ, rơi thành mưa là một vòng tuần hoàn. | Nước quay lại mặt đất.
- Hiệu suất truyền năng lượng giữa hai bậc thường trên 90%. | Trung bình chỉ khoảng 10%.
E Nêu các thành phần chủ yếu của một hệ sinh thái, lấy ví dụ ở rừng.
> Thành phần vô sinh: đất, nước, ánh sáng, không khí, lá mục.
> Sinh vật sản xuất: cây gỗ, cỏ, rêu. Sinh vật tiêu thụ: sâu, hươu, chim, hổ. Sinh vật phân giải: nấm, vi khuẩn.
E Viết ba chuỗi thức ăn, mỗi chuỗi có ít nhất bốn mắt xích.
> Cỏ → châu chấu → ếch → rắn.
> Lúa → rệp → bọ rùa → chim sẻ → mèo.
> Tảo → tôm → cá rô → cò. Em viết chuỗi khác đúng quan hệ thức ăn là được.
E Nêu vai trò của sinh vật phân giải.
> Phân giải xác sinh vật, chất thải thành chất vô cơ (chất khoáng, CO₂, nước), trả lại cho môi trường để cây hấp thụ. Nhờ đó vật chất được tuần hoàn và môi trường được làm sạch.
E Lớp em điều tra thành phần quần xã trong một khu vườn. Nêu dụng cụ và các bước làm, cách tính độ nhiều của một loài cây.
> Dụng cụ: dây và cọc để tạo ô vuông 1 m × 1 m, vợt bắt côn trùng, kính lúp, sổ ghi chép, máy ảnh.
> Các bước: chọn khu vực; đặt ngẫu nhiên nhiều ô vuông; đếm và ghi số loài, số cá thể mỗi loài trong từng ô; quan sát thêm động vật; lập bảng, nhận xét loài ưu thế và độ đa dạng.
> Số cá thể trung bình của loài trong một ô = tổng số cá thể đếm được chia cho số ô. Xong việc trả sinh vật và khu vườn về như cũ.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Sinh vật sản xuất có năng lượng 10 000 kcal, mỗi bậc chỉ nhận 10% của bậc dưới. Sinh vật tiêu thụ bậc 2 nhận
+ 100 kcal
- 1 000 kcal
- 10 kcal
- 9 000 kcal
> Bậc 1: 10 000 · 0,1 = 1 000 (kcal). Bậc 2: 1 000 · 0,1 = 100 (kcal).
? Để nuôi được nhiều người nhất từ cùng một lượng ngô, nên
+ người ăn ngô trực tiếp
- nuôi gà bằng ngô rồi ăn gà
- nuôi bò bằng ngô rồi ăn bò
- nuôi cá bằng ngô rồi ăn cá
> Chuỗi càng ngắn, năng lượng mất đi càng ít.
? Trong chuỗi tảo → tôm → cá → chim, thuốc trừ sâu khó phân hủy tích tụ nhiều nhất ở
+ chim
- tảo
- tôm
- cá
> Chất độc tích lũy tăng dần qua mỗi bậc dinh dưỡng, cao nhất ở bậc cuối.
? Ở một hồ, người ta đánh bắt hết cá ăn tôm. Điều xảy ra trước tiên là
+ tôm tăng, tảo giảm
- tôm giảm, tảo tăng
- tôm và tảo đều tăng
- tôm và tảo không đổi
> Không bị cá ăn, tôm tăng nhanh và ăn nhiều tảo hơn.
? Trên một cây sồi có 200 000 con sâu, 300 con chim sâu. Tháp số lượng (cây, sâu, chim) có dạng
+ đáy hẹp, giữa rộng, đỉnh hẹp
- đáy rộng, đỉnh hẹp dần
- ba tầng bằng nhau
- đáy hẹp, đỉnh rộng nhất
> Chỉ có 1 cây nhưng rất nhiều sâu. Tháp năng lượng thì vẫn có đáy rộng.
? Từ lưới thức ăn sau, số chuỗi thức ăn kết thúc ở đại bàng là{{l1}}
+ 3
- 2
- 4
- 1
> Cỏ → châu chấu → ếch → rắn → đại bàng; cỏ → chuột → rắn → đại bàng; cỏ → thỏ → đại bàng.
? Bỏ vỏ trái cây, lá khô vào thùng ủ phân là ứng dụng hoạt động của
+ sinh vật phân giải
- sinh vật sản xuất
- sinh vật tiêu thụ bậc 1
- ánh sáng mặt trời
> Vi khuẩn, nấm phân giải chất hữu cơ thành phân bón.
? Bể cá kín có cây thủy sinh, ốc, cá nhỏ, vi khuẩn, đặt nơi có sáng có thể tồn tại lâu vì
+ các chất được tuần hoàn giữa các sinh vật
- năng lượng được tạo ra từ nước
- cá không cần oxygen
- ốc tự quang hợp
> Cây tạo oxygen, chất hữu cơ; cá, ốc thải CO₂, chất thải; vi khuẩn phân giải chất thải cho cây dùng. Ánh sáng vẫn phải được cung cấp liên tục.
? Nông dân thả vịt vào ruộng lúa. Vịt ăn ốc, sâu, cỏ non. Việc này giúp
+ giảm thuốc trừ sâu và bón thêm phân cho lúa
- tăng số lượng ốc hại lúa
- làm chuỗi thức ăn biến mất
- giảm độ phì của đất
> Vịt khống chế sâu, ốc; phân vịt cung cấp chất dinh dưỡng cho lúa.
T Xét tháp năng lượng sau (kcal/m²/năm).{{t}}
+ Từ thỏ sang cáo, hiệu suất truyền năng lượng là 8%. | 96 : 1 200 = 0,08.
+ Năng lượng ở cỏ lớn nhất. | Cỏ là sinh vật sản xuất.
- Phần năng lượng không truyền lên bậc trên đều được cỏ dùng lại. | Phần đó chủ yếu mất đi dưới dạng nhiệt.
- Nếu có thêm bậc ăn cáo thì bậc đó sẽ có hơn 1 200 kcal. | Phải nhỏ hơn 96 kcal.
T Một khu đồng có lưới thức ăn: lúa → chuột → rắn; lúa → sâu → ếch → rắn; lúa → sâu → chim sẻ.
+ Rắn là mắt xích chung. | Rắn có trong hai chuỗi.
+ Nếu ếch bị bắt hết, sâu có thể tăng. | Ếch ăn sâu.
- Chim sẻ là sinh vật tiêu thụ bậc 1 trong chuỗi có sâu. | Sâu là bậc 1, chim sẻ là bậc 2.
- Trong lưới này có hai sinh vật sản xuất. | Chỉ có lúa.
S Một đồng cỏ có năng lượng ở sinh vật sản xuất là 25 000 kcal, ở sinh vật tiêu thụ bậc 1 là 3 000 kcal. Hiệu suất truyền năng lượng là bao nhiêu phần trăm?
= 12 | % | 3000/25000*100
> 3 000 : 25 000 = 0,12, tức là 12%.
S Để tăng 1 kg, một con bò cần ăn 8 kg cỏ khô. Để tăng 15 kg, bò cần bao nhiêu kilôgam cỏ khô?
= 120 | kg | 15*8
> 15 · 8 = 120 (kg).
E Cho các sinh vật: cỏ, sâu, chuột, gà, rắn, diều hâu, vi khuẩn. Hãy lập một lưới thức ăn và chỉ ra các bậc dinh dưỡng.
> Ví dụ: cỏ → sâu → gà → diều hâu; cỏ → chuột → rắn → diều hâu; cỏ → gà → rắn. Vi khuẩn phân giải xác của tất cả các loài.
> Sinh vật sản xuất: cỏ. Tiêu thụ bậc 1: sâu, chuột, gà (khi ăn cỏ). Bậc 2: gà (khi ăn sâu), rắn. Bậc 3: diều hâu, rắn (khi ăn gà đã ăn sâu). Sinh vật phân giải: vi khuẩn.
E Một khu rừng bị cháy trụi. Theo em hệ sinh thái có thể phục hồi không? Sinh vật nào xuất hiện trước? Con người nên làm gì?
> Có thể phục hồi nhưng mất nhiều năm. Trước hết là vi khuẩn, nấm, cỏ, cây bụi ưa sáng; sau đó côn trùng, chim, thú nhỏ; cuối cùng là cây gỗ lớn và động vật lớn.
> Con người nên ngăn cháy tiếp, không chăn thả, trồng bổ sung cây bản địa, chống xói mòn, bảo vệ nguồn hạt giống và chim thú.
E Ở một trang trại, người ta phun thuốc diệt hết côn trùng. Hãy phân tích các hệ quả đối với lưới thức ăn và năng suất cây trồng.
> Mất cả sâu hại lẫn côn trùng có ích (ong, bọ rùa). Chim, ếch, thằn lằn thiếu thức ăn nên giảm số lượng.
> Cây thụ phấn nhờ ong ra ít quả. Sau đó sâu hại kháng thuốc phát triển trở lại nhanh vì không còn thiên địch. Thuốc tích tụ trong đất, nước và cơ thể sinh vật bậc cao, cả con người.
> Nên dùng thiên địch, bẫy, luân canh, chỉ dùng thuốc khi thật cần và đúng liều.
""", hinh=dict(l1=L1, t=thapst([("Cỏ", "12 000", 260), ("Thỏ", "1 200", 110), ("Cáo", "96", 40)])))
