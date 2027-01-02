# KHTN 8 (KNTT) - Bai 20
from khtn8_lib import *
def _hat(x, y, am): return tron(x, y, 8, "#bfdbfe" if am else "#fecaca", "#2563eb" if am else "#dc2626", 1.5) + chu(x, y + 5, "−" if am else "+", "#1d4ed8" if am else "#b91c1c", 15)
def _co(w=460):
    def doi(x0, t, a, b):
        g = hcn(x0, 30, 62, 110, "#fef3c7", "#92400e", 6) + hcn(x0 + 110, 30, 62, 110, "#e0e7ff", "#3730a3", 6) + chu(x0 + 31, 22, "thanh A", s=12) + chu(x0 + 141, 22, "mảnh B", s=12) + chu(x0 + 86, 162, t, s=13)
        for k in range(4): g += _hat(x0 + 16, 50 + 24 * k, False) + _hat(x0 + 126, 50 + 24 * k, False)
        for k in range(a): g += _hat(x0 + 40, 43 + 17 * k if a > 4 else 50 + 24 * k, True)
        for k in range(b): g += _hat(x0 + 154, 50 + 24 * k, True)
        return g
    return svg(470, 172, doi(15, "Trước khi cọ xát", 4, 4) + doi(275, "Sau khi cọ xát", 6, 2), w)
META, KEY, PHIEU, BAI_TAP = doc(20, r"""
TEN Hiện tượng nhiễm điện do cọ xát | ⚡
IC 🧶 | Nhiễm điện do cọ xát | Vật nhiễm điện hút các vật nhẹ
IC ➕ | Hai loại điện tích | Cùng dấu đẩy nhau, khác dấu hút nhau
IC ⚛️ | Giải thích | Electron dịch chuyển từ vật này sang vật khác
PHAN I. Hình thành kiến thức
@ tn | Hoạt động 1. Làm vật nhiễm điện
de: Cọ xát thước nhựa vào mảnh len rồi đưa lại gần các vụn giấy.
a) Trước khi cọ xát, thước nhựa [[không hút|hút]] vụn giấy.
b) Sau khi cọ xát, thước nhựa [[hút|không hút]] vụn giấy.
c) Ta nói thước nhựa đã bị [[nhiễm điện|nhiễm từ|nóng chảy]] hay mang [[điện tích|ánh sáng|nhiệt độ]].
d) Có thể làm nhiễm điện nhiều vật bằng cách [[cọ xát|ngâm nước|làm lạnh]].
@ hai | Hoạt động 2. Hai loại điện tích
de: Quy ước: điện tích của thanh thủy tinh cọ xát vào lụa là dương (+); của thanh nhựa cọ xát vào len (dạ) là âm (−). Điền “đẩy nhau” hoặc “hút nhau”.
= Hai thanh thủy tinh cùng cọ vào lụa => Đẩy nhau
= Hai thước nhựa cùng cọ vào len => Đẩy nhau
= Thanh thủy tinh (cọ lụa) và thước nhựa (cọ len) => Hút nhau
ghi: Ghi nhớ: có hai loại điện tích: dương và âm. Các vật nhiễm điện cùng dấu thì đẩy nhau, khác dấu thì hút nhau.
@ gt | Hoạt động 3. Giải thích sự nhiễm điện
de: Thanh A và mảnh B trước và sau khi cọ xát. Dấu + là điện tích dương của hạt nhân, dấu − là electron.{{co}}
a) Trước khi cọ xát, mỗi vật có số điện tích dương và âm [[bằng nhau|khác nhau]] nên [[trung hòa về điện|nhiễm điện dương]].
b) Khi cọ xát, có [[2|4|6]] electron chuyển từ [[mảnh B sang thanh A|thanh A sang mảnh B]].
c) Thanh A thừa electron nên nhiễm điện [[âm|dương]], mảnh B thiếu electron nên nhiễm điện [[dương|âm]].
d) Hạt dịch chuyển được khi cọ xát là [[electron|hạt nhân|neutron]].
@ ud | Hoạt động 4. Nhiễm điện trong đời sống
de: Ghép hiện tượng với cách giải thích.
= Cánh quạt điện bám nhiều bụi => Cánh quạt cọ xát với không khí nên nhiễm điện, hút bụi
= Tia chớp trong cơn dông => Phóng điện giữa các đám mây tích điện trái dấu
= Xe bồn chở xăng có dây xích chạm đất => Truyền điện tích xuống đất, tránh tia lửa điện
= Cột thu lôi trên nóc nhà => Dẫn dòng điện sét xuống đất
PHAN II. Luyện tập
@ b1 | Bài 1. Xác định dấu điện tích
de: Bốn quả cầu A, B, C, D nhiễm điện. A hút B, B đẩy C, C hút D. Biết A nhiễm điện dương.
a) B nhiễm điện [[âm|dương]].
b) C nhiễm điện [[âm|dương]].
c) D nhiễm điện [[dương|âm]].
d) Đưa A lại gần D thì chúng [[đẩy nhau|hút nhau]].
@ b2 | Bài 2. Giải thích
de: Vào những ngày hanh khô, khi chải tóc bằng lược nhựa, nhiều sợi tóc bị lược hút thẳng ra. Hãy giải thích. Vì sao ngày ẩm ít thấy hiện tượng này?
mau: Khi chải, lược nhựa cọ xát với tóc, electron chuyển từ vật này sang vật kia, lược và tóc nhiễm điện trái dấu nên hút nhau.
mau: Ngày ẩm, hơi nước bám trên tóc, lược làm điện tích truyền đi nhanh nên khó tích tụ.
PHAN III. Vận dụng
@ vd | Bài 3. Phòng chống sét
de: Trời đang có dông, em và bạn đang đá bóng ngoài sân. Nêu những việc nên làm và không nên làm, giải thích.
mau: Nên: vào nhà hoặc ô tô kín; nếu không kịp thì ngồi xổm, chụm chân, cúi đầu, cách xa nhau; rút phích cắm thiết bị điện.
mau: Không nên: trú dưới cây cao, đứng nơi trống trải, cầm vật kim loại dài, bơi lội, vì sét thường đánh vào vật cao và vật dẫn điện tốt.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Có thể làm thước nhựa nhiễm điện bằng cách
+ cọ xát vào mảnh len khô
- nhúng vào nước ấm
- phơi dưới nắng
- đặt gần nam châm
> Cọ xát làm electron dịch chuyển.
? Vật nhiễm điện có khả năng
+ hút các vật nhẹ
- hút mọi vật dù rất nặng
- phát ra âm thanh to
- tự chuyển động trên mặt đất
> Ví dụ vụn giấy, sợi tóc.
? Có mấy loại điện tích?
+ 2
- 1
- 3
- 4
> Điện tích dương và điện tích âm.
? Hai vật nhiễm điện cùng dấu đặt gần nhau thì
+ đẩy nhau
- hút nhau
- không tác dụng lên nhau
- lúc hút lúc đẩy
> Khác dấu thì hút nhau.
? Thanh thủy tinh cọ xát vào lụa nhiễm điện
+ dương
- âm
- trung hòa
- cả dương và âm như nhau
> Theo quy ước.
? Vật nhận thêm electron sẽ nhiễm điện
+ âm
- dương
- trung hòa
- không xác định
> Electron mang điện tích âm.
? Khi cọ xát, hạt dịch chuyển từ vật này sang vật khác là
+ electron
- proton
- neutron
- hạt nhân nguyên tử
> Electron ở lớp ngoài dễ bị bứt ra.
? Bình thường nguyên tử trung hòa về điện vì
+ tổng điện tích âm bằng tổng điện tích dương
- không có hạt mang điện
- chỉ có neutron
- electron không mang điện
> Số electron bằng số proton.
? Cánh quạt điện quay lâu ngày bám nhiều bụi vì
+ cánh quạt nhiễm điện do cọ xát với không khí
- gió thổi bụi dính keo vào
- cánh quạt bị nóng
- cánh quạt có từ tính
> Mép cánh cọ xát mạnh nhất nên bám bụi nhiều nhất.
? Sau khi cọ xát với len, thước nhựa nhiễm điện âm thì mảnh len
+ nhiễm điện dương
- nhiễm điện âm
- không nhiễm điện
- mất hết electron
> Len mất bớt electron.
? Hai quả cầu nhẹ treo cạnh nhau bị đẩy ra xa nhau. Kết luận đúng là
+ chúng nhiễm điện cùng dấu
- chúng nhiễm điện khác dấu
- chỉ một quả nhiễm điện
- cả hai không nhiễm điện
> Chỉ có điện tích cùng dấu mới đẩy nhau.
? Hiện tượng nào do nhiễm điện?
+ Cởi áo len nghe tiếng lách tách
- Nam châm hút đinh sắt
- Táo rơi xuống đất
- Nước chảy xuống dốc
> Các tia lửa điện nhỏ phóng giữa áo len và áo trong.
? Dây xích kéo lê dưới xe chở xăng có tác dụng
+ truyền điện tích xuống đất để tránh cháy nổ
- làm xe chạy chậm lại
- đo độ cao mặt đường
- tạo tiếng kêu báo hiệu
> Xăng cọ xát với bồn sinh ra điện tích.
? Sét là hiện tượng
+ phóng điện giữa đám mây và mặt đất
- mây va chạm nhau gây ra lửa
- ánh sáng Mặt Trời phản xạ trên mây
- nước mưa bốc cháy
> Do các đám mây tích điện rất lớn.
? Đưa vật nhiễm điện âm lại gần một vật nhiễm điện dương thì chúng
+ hút nhau
- đẩy nhau
- không tương tác
- cùng mất điện ngay
> Điện tích khác dấu hút nhau.
? Trường hợp nào thước nhựa chắc chắn không bị nhiễm điện?
+ Nhúng thước vào nước rồi vớt ra
- Cọ thước vào tóc khô
- Cọ thước vào len
- Cọ thước vào vải lụa khô
> Nước làm điện tích truyền đi, lại không có sự cọ xát mạnh.
T Xét hình thanh A và mảnh B.{{co}}
+ Trước khi cọ xát cả hai trung hòa về điện. | Mỗi vật có 4 dấu + và 4 dấu −.
+ Sau khi cọ xát, A nhiễm điện âm. | A có 6 electron, 4 điện tích dương.
- Điện tích dương đã chuyển từ A sang B. | Chỉ electron di chuyển.
+ Sau khi cọ xát, A và B hút nhau. | Nhiễm điện trái dấu.
T Xét hai quả bóng bay cọ vào tóc khô rồi treo gần nhau.
+ Hai quả bóng nhiễm điện cùng dấu. | Cùng chất, cùng cọ vào một loại vật.
- Hai quả bóng hút nhau. | Cùng dấu nên đẩy nhau.
+ Đưa bóng lại gần tóc, tóc bị hút. | Tóc và bóng nhiễm điện trái dấu.
- Bóng dính được vào tường là do nam châm. | Do điện tích trên bóng hút tường.
T Xét việc phòng tránh sét.
+ Nhà cao tầng nên có cột thu lôi. | Dẫn dòng điện sét xuống đất.
- Trú dưới cây to đơn độc khi có dông là an toàn. | Cây cao dễ bị sét đánh.
+ Nên rút phích cắm ti vi khi có dông. | Tránh hỏng thiết bị, giật điện.
- Đứng giữa cánh đồng trống là an toàn nhất. | Người trở thành điểm cao nhất, rất nguy hiểm.
E Nêu hai cách nhận biết một vật có nhiễm điện hay không.
> Đưa vật lại gần vụn giấy, sợi tóc: nếu hút thì vật nhiễm điện.
> Chạm bút thử điện thông mạch vào mảnh kim loại đặt trên vật nhiễm điện: bóng đèn bút loé sáng.
E Giải thích sự nhiễm điện khi cọ thước nhựa vào len.
> Ban đầu hai vật trung hòa về điện. Khi cọ xát, một số electron từ len chuyển sang thước nhựa.
> Thước nhựa thừa electron nên nhiễm điện âm, len thiếu electron nên nhiễm điện dương.
E Kể ba ví dụ nhiễm điện do cọ xát trong đời sống, nêu một lợi ích và một tác hại.
> Lược hút tóc, màn hình tivi bám bụi, cởi áo len có tiếng lách tách.
> Lợi ích: sơn tĩnh điện, máy lọc bụi. Tác hại: gây cháy nổ xăng dầu, hỏng linh kiện điện tử.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Quả cầu nhẹ M bị thước nhựa nhiễm điện âm hút. Kết luận chắc chắn đúng là
+ M nhiễm điện dương hoặc không nhiễm điện
- M nhiễm điện dương
- M nhiễm điện âm
- M không nhiễm điện
> Vật nhiễm điện hút được cả vật nhẹ trung hòa.
? Bốn vật A, B, C, D nhiễm điện: A đẩy B, B hút C, C đẩy D. Vậy A và D
+ hút nhau
- đẩy nhau
- không tương tác
- chưa biết được
> A, B cùng dấu; C, D cùng dấu và khác dấu với A, B.
? Trong nhà máy dệt, người ta phun hơi nước vào không khí nhằm
+ hạn chế nhiễm điện làm sợi dính, rối
- làm sợi vải to ra
- tăng nhiệt độ nhà xưởng
- làm vải đổi màu
> Không khí ẩm giúp điện tích truyền đi nhanh.
? Trong sơn tĩnh điện, bột sơn và vật cần sơn được làm nhiễm điện
+ trái dấu để sơn bám đều, ít hao
- cùng dấu để sơn bay xa
- bằng nhau để không hút nhau
- bằng từ tính
> Sơn bị hút về mọi phía của vật.
? Quả cầu kim loại nhiễm điện âm, sau đó được nối với đất và trở nên trung hòa vì
+ electron thừa truyền xuống đất
- proton từ đất truyền lên
- hạt nhân truyền xuống đất
- electron bị mất điện tích
> Đất là vật dẫn rất lớn nhận electron.
? Nguyên tử oxygen có 8 proton, nhận thêm 2 electron. Tổng số electron lúc này là
+ 10
- 8
- 6
- 16
> 8 + 2 = 10, nguyên tử trở thành ion âm O²⁻.
? Thanh A mất 5 tỉ electron khi cọ xát với B. Nếu chỉ hai vật trao đổi với nhau thì B
+ nhận thêm 5 tỉ electron
- mất thêm 5 tỉ electron
- nhận 5 tỉ proton
- không thay đổi
> Electron chỉ chuyển từ A sang B.
? Nhìn thấy chớp sau 6 s thì nghe tiếng sấm, tốc độ âm trong không khí 340 m/s. Nơi có sét cách em khoảng
+ 2 040 m
- 340 m
- 57 m
- 20 400 m
> 340 · 6 = 2 040 (m), coi ánh sáng truyền đến tức thì.
? Vì sao khi bơm xăng, cấm dùng lửa và phải nối đất ống bơm?
+ Xăng chảy cọ xát sinh điện tích, tia lửa điện gây cháy
- Xăng dẫn điện rất tốt
- Xăng bị điện phân thành nước
- Ống bơm có từ tính
> Nối đất để điện tích không tích tụ.
T Một bạn cọ thước nhựa vào len 5, 10, 20, 30 lần rồi đếm số vụn giấy bị hút: 3, 7, 12, 13 vụn.
+ Cọ nhiều lần thì thước nhiễm điện mạnh hơn. | Số vụn bị hút tăng.
+ Cần dùng vụn giấy cùng cỡ. | Chỉ thay đổi số lần cọ.
- Cọ 60 lần chắc chắn hút được 26 vụn. | Từ 20 lên 30 lần chỉ tăng 1 vụn, gần tới giới hạn.
- Làm thí nghiệm ngày mưa ẩm sẽ cho kết quả tốt hơn. | Ngày ẩm điện tích dễ mất.
T Treo quả cầu bấc nhẹ nhiễm điện dương. Đưa vật X lại gần thấy quả cầu bị đẩy; đưa vật Y lại gần thấy bị hút.
+ X nhiễm điện dương. | Cùng dấu đẩy nhau.
- Y chắc chắn nhiễm điện âm. | Y có thể không nhiễm điện.
+ X có ít electron hơn khi còn trung hòa. | Mất electron nên nhiễm điện dương.
- X và Y chắc chắn đẩy nhau. | Nếu Y nhiễm điện âm hoặc trung hòa thì hút nhau.
S Nguyên tử sodium có 11 proton, mất đi 1 electron. Nguyên tử còn lại bao nhiêu electron?
= 10 | electron | 11-1
> 11 − 1 = 10, trở thành ion dương Na⁺.
S Sét đánh cách nơi quan sát 1 700 m. Biết tốc độ âm là 340 m/s, sau bao nhiêu giây kể từ khi thấy chớp thì nghe tiếng sấm?
= 5 | s | 1700/340
> 1 700 : 340 = 5 (s).
E Có ba vật nhiễm điện A, B, C và một thanh thủy tinh đã cọ vào lụa. Nêu cách xác định dấu điện tích của mỗi vật.
> Thanh thủy tinh cọ lụa nhiễm điện dương. Treo từng vật bằng sợi chỉ, đưa thanh thủy tinh lại gần.
> Vật bị đẩy nhiễm điện dương. Vật bị hút nhiễm điện âm (vì đề đã cho cả ba vật đều nhiễm điện).
E Giải thích nguyên lí của máy lọc bụi tĩnh điện trong ống khói nhà máy.
> Khói bụi đi qua lưới tích điện, các hạt bụi bị nhiễm điện (thường là âm).
> Sau đó đi giữa các tấm kim loại nhiễm điện trái dấu, bụi bị hút vào tấm. Người ta gõ rung để bụi rơi xuống phễu thu, khí sạch thoát ra ngoài.
E Dùng chai nhựa, dây đồng, giấy nhôm mỏng, em hãy làm dụng cụ phát hiện vật nhiễm điện (điện nghiệm) và giải thích.
> Xuyên dây đồng qua nắp nhựa, đầu dưới treo hai lá giấy nhôm mỏng cạnh nhau, đầu trên cuộn tròn. Đậy nắp vào chai khô.
> Chạm vật nhiễm điện vào đầu trên, điện tích truyền xuống hai lá nhôm. Hai lá nhiễm điện cùng dấu nên đẩy nhau, xoè ra. Xoè càng rộng điện tích càng nhiều.
""", hinh=dict(co=_co()))
