# KHTN 8 (KNTT) - Bai 29
from khtn8_lib import *
def bk(cong=0, w=230):
    """Bang kep dong (tren) - thep (duoi). cong=1: cong xuong (nong), -1: cong len (lanh)."""
    f = lambda y, d: f"M40 {y}Q170 {y} 290 {y + d}"
    d = 70 * cong; y = 60 if cong >= 0 else 110
    g = hcn(18, y - 22, 22, 50, "#94a3b8") + duong(f(y - 3, d), "#d97706", 9).replace('round"/>', 'butt"/>') + duong(f(y + 6, d), "#475569", 9).replace('round"/>', 'butt"/>')
    return svg(320, 160, g + chu(105, y - 16 + 4 * cong, "đồng", "#b45309", 13) + chu(95, y + 30 + 6 * max(cong, 0), "thép", "#334155", 13), w)
def binh(ds, w=420):
    g = ""
    for i, (t, h, m) in enumerate(ds):
        x = 60 + 130 * i
        g += tron(x, 165, 34, m) + hcn(x - 5, 30, 10, 104, "#fff", dw=1.5) + f'<rect x="{x-4}" y="{134-h}" width="8" height="{h+4}" fill="{m}"/>' + hcn(x - 13, 126, 26, 10, "#78716c", dw=1) + chu(x, 218, t, s=13)
    return svg(130 * len(ds) + 10, 228, g, w)
BANG = '<div class="tkwrap"><table class="tk"><tr><th>Chất (1 000 cm³, nóng thêm 50 °C)</th><th>Thể tích tăng thêm (cm³)</th></tr><tr><td>Nhôm</td><td>3,45</td></tr><tr><td>Đồng</td><td>2,55</td></tr><tr><td>Sắt</td><td>1,80</td></tr><tr><td>Rượu</td><td>58</td></tr><tr><td>Dầu hỏa</td><td>55</td></tr><tr><td>Thủy ngân</td><td>9</td></tr><tr><td>Không khí</td><td>183</td></tr></table></div>'
META, KEY, PHIEU, BAI_TAP = doc(29, r"""
TEN Sự nở vì nhiệt | 🎈
IC 🧱 | Chất rắn | Nở ra khi nóng lên, các chất nở khác nhau
IC 💧 | Chất lỏng | Nở nhiều hơn chất rắn
IC 💨 | Chất khí | Nở nhiều nhất, các khí nở gần như nhau
IC 🛤️ | Công dụng và tác hại | Băng kép, khe hở đường ray, nhiệt kế
PHAN I. Hình thành kiến thức
@ ran | Hoạt động 1. Chất rắn nở vì nhiệt
de: Quả cầu kim loại khi nguội lọt vừa khít qua vòng kim loại. Đun nóng quả cầu rồi thử lại, sau đó nhúng quả cầu vào nước lạnh.
a) Khi được đun nóng, quả cầu [[không lọt qua vòng|vẫn lọt qua vòng]] vì nó đã [[nở ra|co lại|nặng thêm]].
b) Sau khi nhúng vào nước lạnh, quả cầu [[lại lọt qua vòng|vẫn không lọt qua vòng]] vì nó đã [[co lại|nở ra]].
c) Chất rắn nở ra khi [[nóng lên|lạnh đi]] và co lại khi [[lạnh đi|nóng lên]].
d) Theo bảng sau, trong ba kim loại nhôm, đồng, sắt thì [[nhôm|đồng|sắt]] nở nhiều nhất.{{BANG}}
ghi: Ghi nhớ: các chất rắn khác nhau nở vì nhiệt khác nhau.
@ bk | Hoạt động 2. Băng kép
de: Băng kép gồm một thanh đồng và một thanh thép tán chặt vào nhau. Đồng nở vì nhiệt nhiều hơn thép. Hình 1: nhiệt độ thường. Hình 2: sau khi hơ nóng.{{b0}}{{b1}}
a) Khi hơ nóng, thanh [[đồng|thép]] dài ra nhiều hơn.
b) Băng kép cong về phía thanh [[thép|đồng]].
c) Khi làm lạnh dưới nhiệt độ thường, thanh đồng co lại [[nhiều hơn|ít hơn]] nên băng kép cong về phía thanh [[đồng|thép]].
d) Băng kép được dùng để [[đóng, ngắt tự động mạch điện|đo khối lượng|tạo ra dòng điện]] trong bàn là, nồi cơm điện.
@ long | Hoạt động 3. Chất lỏng nở vì nhiệt
de: Ba bình giống nhau đựng rượu, dầu hỏa, nước, lúc đầu mực chất lỏng trong ống bằng nhau. Nhúng cả ba bình vào nước nóng, sau một lúc mực chất lỏng như hình.{{cl}}
a) Mực chất lỏng trong các ống đều [[dâng lên|hạ xuống|không đổi]], chứng tỏ chất lỏng nở ra khi nóng lên.
b) Chất nở nhiều nhất là [[rượu|dầu hỏa|nước]], ít nhất là [[nước|rượu|dầu hỏa]].
c) Vậy các chất lỏng khác nhau nở vì nhiệt [[khác nhau|giống nhau]].
d) Dụng cụ hoạt động dựa vào sự nở vì nhiệt của chất lỏng là [[nhiệt kế rượu|cân|vôn kế]].
@ khi | Hoạt động 4. Chất khí nở vì nhiệt
de: Áp hai bàn tay vào bình cầu chứa không khí, giọt nước màu trong ống thủy tinh gắn trên nút bình dịch chuyển ra phía ngoài.
a) Không khí trong bình [[nóng lên và nở ra|lạnh đi và co lại]] nên đẩy giọt nước màu.
b) Thả tay ra, giọt nước màu [[dịch chuyển trở lại|đứng yên|đi ra tiếp]].
c) So với cùng thể tích ban đầu và cùng độ tăng nhiệt độ, chất khí nở [[nhiều hơn|ít hơn]] chất lỏng, chất lỏng nở [[nhiều hơn|ít hơn]] chất rắn.
ghi: Ghi nhớ: các chất khí khác nhau nở vì nhiệt gần như giống nhau.
PHAN II. Luyện tập
@ b1 | Bài 1. Công dụng hay tác hại?
de: Trong mỗi trường hợp, sự nở vì nhiệt là có ích hay gây hại?
= Rơle nhiệt trong bàn là tự ngắt điện => Có ích
= Đường ray bị cong khi trời nắng gắt => Gây hại
= Rượu dâng lên trong nhiệt kế => Có ích
= Cốc thủy tinh dày bị nứt khi rót nước sôi => Gây hại
= Nung nóng vành sắt rồi lắp vào bánh xe gỗ => Có ích
= Nắp chai nước ngọt bật ra khi để ngoài nắng => Gây hại
@ b2 | Bài 2. Tính độ nở
de: Dùng số liệu ở bảng trong Hoạt động 1 (ứng với 1 000 cm³, nóng thêm 50 °C).
a) 2 000 cm³ dầu hỏa nóng thêm 50 °C thì thể tích tăng [[110|55|27,5]] cm³.
b) 500 cm³ rượu nóng thêm 50 °C thì thể tích tăng [[29|58|116]] cm³.
c) 1 000 cm³ nhôm nóng thêm 50 °C có thể tích mới là [[1 003,45|1 345|996,55]] cm³.
d) Với cùng thể tích ban đầu, không khí nở gấp khoảng [[102|10|3]] lần sắt.
@ b3 | Bài 3. Khe hở trên đường ray
de: Vì sao ở chỗ nối hai thanh ray xe lửa người ta để một khe hở? Nếu không có khe hở thì sao?
mau: Khi trời nóng, thanh ray bằng thép nở dài ra. Khe hở để thanh ray có chỗ nở.
mau: Nếu không có khe hở, các thanh ray nở ra sẽ đẩy nhau với lực rất lớn làm đường ray bị cong, tàu dễ trật bánh.
mau: Với đường ray hàn liền hiện nay, người ta dùng cách ghìm chặt và khe co giãn đặc biệt ở hai đầu.
@ b4 | Bài 4. Cốc dày, cốc mỏng
de: Rót nước sôi vào cốc thủy tinh dày và cốc thủy tinh mỏng, cốc nào dễ vỡ hơn? Vì sao? Nêu cách tránh vỡ cốc.
mau: Cốc dày dễ vỡ hơn. Lớp thủy tinh bên trong tiếp xúc nước sôi, nóng lên và nở ra trước, lớp bên ngoài chưa kịp nóng nên chưa nở. Lớp trong đẩy lớp ngoài làm cốc nứt vỡ. Cốc mỏng nóng đều nhanh nên ít vỡ.
mau: Cách tránh: tráng cốc bằng nước ấm trước, rót từ từ, hoặc để muỗng kim loại trong cốc khi rót.
PHAN III. Vận dụng
@ vd | Bài 5. Lọ thủy tinh bị kẹt nút
de: Một lọ thủy tinh có nút thủy tinh bị kẹt. Nên hơ nóng phần nào để mở: nút, cổ lọ hay đáy lọ? Giải thích.
mau: Hơ nóng cổ lọ. Cổ lọ nóng lên, nở rộng ra trong khi nút chưa kịp nóng nên nút lỏng ra và dễ mở.
mau: Nếu hơ nóng nút thì nút nở ra, càng kẹt chặt hơn. Hơ đáy lọ không có tác dụng với chỗ kẹt.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Khi nung nóng một vật rắn thì
+ thể tích của vật tăng
- khối lượng của vật tăng
- thể tích của vật giảm
- khối lượng của vật giảm
> Vật rắn nở ra khi nóng lên. Khối lượng của vật không đổi.
? Trong các chất rắn, lỏng, khí, chất nở vì nhiệt nhiều nhất là
+ chất khí
- chất lỏng
- chất rắn
- cả ba như nhau
> Với cùng thể tích ban đầu và cùng độ tăng nhiệt độ, chất khí nở nhiều nhất, chất rắn nở ít nhất.
? Sắp xếp theo thứ tự nở vì nhiệt từ ít đến nhiều:
+ sắt, đồng, nhôm
- nhôm, đồng, sắt
- đồng, sắt, nhôm
- sắt, nhôm, đồng
> Cùng 1 000 cm³ nóng thêm 50 °C: sắt tăng 1,80 cm³; đồng 2,55 cm³; nhôm 3,45 cm³.
? Băng kép được cấu tạo từ
+ hai thanh kim loại khác nhau gắn chặt với nhau
- hai thanh kim loại giống nhau gắn chặt với nhau
- một thanh kim loại và một thanh gỗ
- một thanh kim loại uốn cong
> Hai kim loại khác nhau nở khác nhau nên băng kép cong khi nhiệt độ thay đổi.
? Khi hơ nóng băng kép đồng và thép, băng kép cong về phía
+ thanh thép
- thanh đồng
- không cong
- lúc về phía đồng, lúc về phía thép
> Đồng nở nhiều hơn nên dài hơn và nằm phía ngoài đường cong, băng kép cong về phía thép.
? Khi đun nước, không nên đổ đầy ấm vì
+ nước nở ra khi nóng lên sẽ tràn ra ngoài
- ấm co lại khi nóng lên
- nước nặng thêm khi nóng
- nước sẽ lâu bay hơi
> Nước nở nhiều hơn ấm nên tràn ra ngoài, có thể làm tắt bếp hoặc gây chập điện.
? Quả bóng bàn bị móp (không thủng) được thả vào nước nóng sẽ phồng lên vì
+ không khí trong bóng nóng lên, nở ra
- nước nóng thấm vào bóng
- vỏ bóng co lại
- không khí trong bóng co lại
> Không khí trong bóng nở ra đẩy vỏ bóng trở lại hình tròn.
? Vì sao các khí khác nhau có thể dùng như nhau khi nói về sự nở vì nhiệt?
+ Các chất khí nở vì nhiệt gần như giống nhau
- Các chất khí không nở vì nhiệt
- Các chất khí có cùng khối lượng
- Các chất khí có cùng màu sắc
> Cùng thể tích và độ tăng nhiệt độ, các khí tăng thể tích gần như nhau.
? Giữa hai đầu thanh ray xe lửa có khe hở để
+ thanh ray có chỗ nở khi trời nóng
- tiết kiệm thép
- tàu chạy êm hơn
- thoát nước mưa
> Thép nở ra khi nóng, khe hở giúp ray không bị cong.
? Nhiệt kế rượu hoạt động dựa trên
+ sự nở vì nhiệt của chất lỏng
- sự nở vì nhiệt của chất khí
- sự bay hơi của rượu
- sự dẫn điện của rượu
> Rượu nở ra khi nóng, mực rượu trong ống dâng lên.
? Các tấm tôn lợp nhà thường có dạng lượn sóng để
+ dễ co dãn khi nhiệt độ thay đổi
- giảm khối lượng tôn
- hấp thụ nhiều nắng hơn
- dẫn điện tốt hơn
> Dạng lượn sóng giúp tôn nở ra khi nắng nóng mà không bị rách, bung đinh.
? Thiết bị nào dùng băng kép?
+ Bàn là tự động ngắt khi đủ nóng
- Đèn LED
- Cân đồng hồ
- Nam châm điện
> Khi đủ nóng, băng kép cong lên làm ngắt tiếp điểm, mạch điện hở.
? Làm lạnh một lượng chất lỏng thì đại lượng nào giảm?
+ Thể tích
- Khối lượng
- Số phân tử
- Trọng lượng
> Chất lỏng co lại khi lạnh đi, khối lượng, số phân tử và trọng lượng không đổi.
? Không khí nóng nhẹ hơn không khí lạnh (cùng thể tích) vì khi nóng lên không khí
+ nở ra, khối lượng riêng giảm
- co lại, khối lượng riêng tăng
- mất bớt khối lượng
- biến thành chất khác
> Cùng khối lượng nhưng thể tích lớn hơn nên khối lượng riêng nhỏ hơn.
? Để quả cầu kim loại lọt qua vòng kim loại mà lúc đầu không lọt, có thể
+ hơ nóng vòng kim loại
- hơ nóng quả cầu
- làm lạnh vòng kim loại
- hơ nóng quả cầu và làm lạnh vòng
> Hơ nóng vòng thì vòng nở rộng ra, quả cầu lọt qua được.
? Không nên để bình gas, chai xịt ngoài nắng gắt vì
+ khí trong bình nóng lên, nở ra có thể làm nổ bình
- vỏ bình sẽ mất màu
- khí trong bình bị đông đặc
- khí trong bình co lại làm móp vỏ
> Khí bị nung nóng trong bình kín gây ra lực rất lớn lên vỏ bình.
T Quan sát băng kép đồng và thép sau khi thay đổi nhiệt độ.{{b1}}
+ Băng kép đã được hơ nóng. | Thanh đồng ở phía ngoài đường cong nên dài hơn, tức là đã nóng lên.
- Thép nở vì nhiệt nhiều hơn đồng. | Đồng nở nhiều hơn thép.
+ Khi trở lại nhiệt độ ban đầu, băng kép thẳng lại. | Hai thanh co về chiều dài ban đầu.
- Nếu thay thép bằng một thanh đồng nữa thì vẫn cong khi nóng. | Hai thanh cùng chất nở như nhau nên không cong.
T Nhúng ba bình đựng rượu, dầu hỏa, nước (lúc đầu mực chất lỏng bằng nhau) vào nước nóng, kết quả như hình.{{cl}}
+ Cả ba chất lỏng đều nở ra. | Mực chất lỏng trong ba ống đều dâng lên.
+ Rượu nở nhiều hơn dầu hỏa. | Mực rượu dâng cao hơn.
- Nước nở nhiều nhất. | Mực nước dâng thấp nhất.
- Khối lượng của chất lỏng trong mỗi bình tăng lên. | Chỉ thể tích tăng, khối lượng không đổi.
T Xét ứng dụng và tác hại của sự nở vì nhiệt.
+ Cầu thép dài có một đầu đặt trên con lăn để cầu co dãn được. | Nhờ vậy cầu không bị biến dạng khi nhiệt độ thay đổi.
- Dây điện mùa hè căng hơn mùa đông. | Mùa hè dây nóng, dài ra nên chùng hơn.
+ Bê tông và thép nở gần như nhau nên dùng chung được trong cột nhà. | Nếu nở khác nhau nhiều, bê tông sẽ bị nứt.
- Khi bơm bánh xe lúc trời nắng nóng nên bơm thật căng. | Không khí trong ruột xe nở ra có thể làm nổ lốp.
E So sánh sự nở vì nhiệt của chất rắn, chất lỏng, chất khí.
> Giống nhau: đều nở ra khi nóng lên, co lại khi lạnh đi.
> Khác nhau: chất khí nở nhiều nhất, rồi đến chất lỏng, chất rắn nở ít nhất. Các chất rắn khác nhau, các chất lỏng khác nhau nở khác nhau; các chất khí khác nhau nở gần như giống nhau.
E Vì sao người ta không đóng chai nước ngọt thật đầy?
> Khi nhiệt độ tăng, nước ngọt nở ra nhiều hơn vỏ chai. Nếu đóng thật đầy, nước không có chỗ nở sẽ đẩy bật nắp hoặc làm vỡ chai. Khoảng trống trong chai là chỗ cho nước nở ra.
E Nêu hai công dụng và hai tác hại của sự nở vì nhiệt trong đời sống.
> Công dụng: nhiệt kế, băng kép đóng ngắt mạch điện, lắp vành sắt vào bánh xe.
> Tác hại: đường ray cong khi nắng nóng, cốc thủy tinh nứt khi gặp nước sôi, mặt đường bê tông bị nứt.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Một băng kép đồng và thép ở nhiệt độ thường thì thẳng, đặt vào ngăn đá thì có dạng nào? (Thanh đồng ở trên.)
+ {{bl}}
- {{bn}}
- {{bt}}
- Băng kép bị đứt rời
> Khi lạnh, đồng co lại nhiều hơn nên ngắn hơn, nằm phía trong đường cong. Băng kép cong về phía đồng, tức là cong lên trên.
? Một thanh thép dài 1 m, khi nóng thêm 1 °C thì dài thêm 0,012 mm. Thanh ray dài 25 m nóng thêm 40 °C thì dài thêm
+ 12 mm
- 0,48 mm
- 1,2 mm
- 120 mm
> 0,012 · 25 · 40 = 12 (mm).
? Tháp Eiffel bằng thép cao khoảng 324 m. Mỗi mét thép nóng thêm 1 °C dài thêm 0,012 mm. Từ mùa đông 0 °C tới mùa hè 35 °C, tháp cao thêm khoảng
+ 136 mm
- 1,36 mm
- 13,6 mm
- 1 360 mm
> 0,012 · 324 · 35 ≈ 136 (mm), tức là gần 14 cm.
? Nhúng bầu nhiệt kế vào nước nóng, lúc đầu mực chất lỏng hạ xuống một chút rồi mới dâng lên. Nguyên nhân là
+ vỏ thủy tinh nóng và nở ra trước chất lỏng
- chất lỏng co lại khi gặp nóng
- chất lỏng bay hơi
- thủy tinh nở nhiều hơn chất lỏng
> Vỏ thủy tinh tiếp xúc nước nóng trước nên nở ra, mực chất lỏng hạ xuống. Sau đó chất lỏng nóng lên, nở nhiều hơn thủy tinh nên dâng lên.
? Một bình cầu chứa 1 000 cm³ không khí ở 20 °C. Khi nóng tới 70 °C (áp suất không đổi), thể tích khí là bao nhiêu? Biết 1 000 cm³ khí nóng thêm 50 °C nở thêm 183 cm³.
+ 1 183 cm³
- 183 cm³
- 817 cm³
- 1 050 cm³
> Nhiệt độ tăng 70 − 20 = 50 (°C) nên thể tích là 1 000 + 183 = 1 183 (cm³).
? Người thợ muốn lắp một vành sắt vừa khít vào bánh xe gỗ. Cách làm đúng là
+ nung nóng vành sắt, lắp vào rồi dội nước lạnh
- làm lạnh vành sắt rồi lắp vào
- nung nóng bánh xe gỗ rồi lắp vành sắt
- lắp vành sắt ở nhiệt độ thường rồi nung nóng
> Vành sắt nóng nở rộng, dễ lắp. Khi nguội, vành co lại siết chặt bánh xe.
? Hai cốc thủy tinh chồng lên nhau bị kẹt. Cách tách hợp lí là
+ đổ nước lạnh vào cốc trong, nhúng cốc ngoài vào nước nóng
- đổ nước nóng vào cốc trong, nhúng cốc ngoài vào nước lạnh
- đổ nước nóng vào cốc trong và nhúng cả hai vào nước nóng
- cho cả hai vào ngăn đá
> Cốc trong lạnh co lại, cốc ngoài nóng nở ra nên hai cốc rời nhau.
? Khinh khí cầu bay lên được nhờ đốt nóng không khí bên trong. Khi đó không khí trong khí cầu
+ nở ra, một phần thoát ra ngoài, khối lượng riêng giảm
- co lại, khối lượng riêng tăng
- có khối lượng riêng không đổi
- biến thành khí nhẹ khác
> Không khí nóng có khối lượng riêng nhỏ hơn không khí lạnh bên ngoài nên khí cầu bay lên.
? Ở 4 °C, một lượng nước có thể tích nhỏ nhất. Khi hồ nước lạnh từ 4 °C xuống 0 °C, lớp nước sát mặt hồ
+ nở ra, nhẹ hơn nên ở lại phía trên
- co lại, nặng hơn nên chìm xuống
- co lại nên ở phía trên
- không thay đổi thể tích
> Sự nở vì nhiệt của nước đặc biệt: dưới 4 °C, nước lạnh đi lại nở ra. Nhờ vậy mặt hồ đóng băng trước, cá vẫn sống được ở dưới.
T Dựa vào bảng số liệu sau.{{BANG}}
+ Cùng điều kiện, rượu nở nhiều hơn thủy ngân. | 58 cm³ so với 9 cm³.
+ Không khí nở gấp hơn 3 lần rượu. | 183 : 58 ≈ 3,2.
- Băng kép làm từ nhôm và đồng, khi nóng cong về phía nhôm. | Nhôm nở nhiều hơn nên băng kép cong về phía đồng.
- 2 000 cm³ thủy ngân nóng thêm 50 °C nở thêm 9 cm³. | Thể tích gấp đôi nên nở thêm 2 · 9 = 18 (cm³).
T Một thanh nhôm và một thanh đồng đều dài 100 cm ở 20 °C. Khi nóng tới 70 °C, chúng dài thêm lần lượt 0,120 cm và 0,086 cm.
+ Ở 70 °C, thanh nhôm dài 100,12 cm. | 100 + 0,120 = 100,12 (cm).
+ Ở 70 °C, hai thanh dài hơn kém nhau 0,034 cm. | 0,120 − 0,086 = 0,034 (cm).
- Thanh nhôm dài 200 cm nóng thêm 50 °C cũng chỉ dài thêm 0,120 cm. | Dài gấp đôi thì độ nở gấp đôi: 0,240 cm.
- Khi lạnh xuống 0 °C, thanh nhôm dài hơn thanh đồng. | Nhôm co lại nhiều hơn nên ngắn hơn thanh đồng.
S Biết 1 000 cm³ dầu hỏa nóng thêm 50 °C thì nở thêm 55 cm³. Một can chứa 4 000 cm³ dầu hỏa nóng thêm 50 °C thì thể tích dầu tăng bao nhiêu cm³?
= 220 | cm³ | 4*55
> 4 000 : 1 000 = 4 nên thể tích tăng 4 · 55 = 220 (cm³).
S Mỗi mét dây đồng nóng thêm 1 °C dài thêm 0,017 mm. Một dây đồng dài 50 m nóng thêm 20 °C thì dài thêm bao nhiêu milimét?
= 17 | mm | 0.017*50*20
> 0,017 · 50 · 20 = 17 (mm).
E Một can nhựa 10 lít chứa 9,5 lít dầu hỏa ở 20 °C. Trời nắng, dầu nóng tới 70 °C. Dầu có tràn ra khỏi can không? Biết 1 lít dầu hỏa nóng thêm 50 °C nở thêm 0,055 lít, bỏ qua sự nở của can.
> Nhiệt độ tăng 70 − 20 = 50 (°C).
> Dầu nở thêm: 9,5 · 0,055 = 0,5225 (lít).
> Thể tích dầu lúc này: 9,5 + 0,5225 = 10,0225 (lít), lớn hơn 10 lít nên dầu tràn ra một ít. Vì vậy không nên đổ quá đầy và không để can dầu ngoài nắng.
E Hãy giải thích cách hoạt động của bàn là tự động ngắt điện khi đủ nóng nhờ băng kép.
> Băng kép là một phần của mạch điện. Khi bàn là nguội, băng kép thẳng, tiếp điểm chạm nhau, mạch kín, dòng điện làm nóng bàn là.
> Khi đủ nóng, băng kép cong lên do hai kim loại nở khác nhau, tiếp điểm rời ra, mạch hở, bàn là ngừng nóng thêm.
> Khi nguội bớt, băng kép thẳng lại, mạch kín và bàn là nóng trở lại.
E Một bạn đổ đầy nước vào chai thủy tinh, vặn chặt nắp rồi để vào ngăn đá. Hôm sau chai bị vỡ. Vì sao? Điều này có giống các chất lỏng khác không?
> Khi đông đặc thành nước đá, thể tích của nước tăng lên. Chai đầy và kín nên nước đá không có chỗ nở, đẩy vỡ chai.
> Phần lớn chất lỏng khác co lại khi lạnh và đông đặc. Nước là trường hợp đặc biệt. Muốn làm đá nên để chừa khoảng trống và dùng chai nhựa.
E Giải thích vì sao mùa hè ta nghe tiếng "lách tách" trên mái tôn vào lúc trưa nắng và lúc chiều tối.
> Buổi trưa, tôn nóng lên và nở ra; chiều tối, tôn nguội và co lại. Khi co dãn, các tấm tôn cọ vào nhau và vào đinh vít, xà gồ nên phát ra tiếng "lách tách".
""".replace("{{BANG}}", BANG), hinh=dict(b0=bk(0), b1=bk(1), bl=bk(-1, 200), bn=bk(1, 200), bt=bk(0, 200), cl=binh([("rượu", 80, "#fca5a5"), ("dầu hỏa", 66, "#fde68a"), ("nước", 34, "#bfdbfe")], 360)))
