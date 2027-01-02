# KHTN 8 (KNTT) - Bai 42
from khtn8_lib import *
def thap(ds, w=430):
    """Thap tuoi: [(nhan, truoc, dang, sau)] = be rong moi nhom."""
    g = ""
    for i, (t, a, b, c) in enumerate(ds):
        x = 75 + 145 * i
        for y, v, m in ((60, c, "#94a3b8"), (95, b, "#60a5fa"), (130, a, "#34d399")): g += hcn(x - v / 2, y, v, 33, m, "#0f172a", dw=1.2) + chu(x, y + 21, v // 2, s=12)
        g += chu(x, 185, t, s=13)
    g += hcn(12, 8, 14, 14, "#34d399", dw=1) + chu(30, 20, "trước sinh sản", s=12, a="start") + hcn(145, 8, 14, 14, "#60a5fa", dw=1) + chu(163, 20, "sinh sản", s=12, a="start") + hcn(245, 8, 14, 14, "#94a3b8", dw=1) + chu(263, 20, "sau sinh sản", s=12, a="start")
    return svg(145 * len(ds) + 10, 198, g, w)
META, KEY, PHIEU, BAI_TAP = doc(42, r"""
TEN Quần thể sinh vật | 🐘
IC 🐘 | Khái niệm quần thể | Cùng loài, cùng nơi, cùng thời gian, sinh sản được
IC 📊 | Các đặc trưng | Kích thước, mật độ, giới tính, nhóm tuổi, phân bố
IC 🛡️ | Bảo vệ quần thể | Bảo vệ môi trường sống, khai thác hợp lí
PHAN I. Hình thành kiến thức
@ kn | Hoạt động 1. Quần thể sinh vật là gì?
de: Tập hợp nào sau đây là quần thể sinh vật?
= Các cây cọ trên một quả đồi ở Phú Thọ => Là quần thể
= Các con cá trong một hồ tự nhiên => Không phải quần thể
= Đàn voi rừng ở Vườn quốc gia Yok Đôn => Là quần thể
= Gà trống và gà mái nhốt trong lồng ngoài chợ => Không phải quần thể
= Các cây cỏ trong sân trường => Không phải quần thể
= Đàn chim cánh cụt hoàng đế trên một vùng băng Nam Cực => Là quần thể
ghi: Ghi nhớ: quần thể là tập hợp các cá thể cùng loài, sống trong một khoảng không gian xác định, ở một thời điểm nhất định, có khả năng sinh sản tạo thế hệ mới.
@ dt | Hoạt động 2. Các đặc trưng của quần thể
de: Ghép nội dung với đặc trưng.
= Số cá thể phân bố trong khoảng không gian của quần thể => Kích thước quần thể
= Số cá thể trên một đơn vị diện tích hoặc thể tích => Mật độ cá thể
= Tỉ số giữa số cá thể đực và cá thể cái => Tỉ lệ giới tính
= Tỉ lệ các nhóm trước sinh sản, sinh sản, sau sinh sản => Nhóm tuổi
= Kiểu đều, ngẫu nhiên hoặc theo nhóm => Phân bố cá thể
@ tu | Hoạt động 3. Tháp tuổi
de: Ba dạng tháp tuổi của quần thể. Số ghi trong mỗi ô là số cá thể của nhóm tuổi.{{t3}}
a) Tháp A có nhóm trước sinh sản [[lớn hơn|nhỏ hơn|bằng]] nhóm sinh sản. Đó là dạng [[phát triển|ổn định|suy giảm]], số lượng cá thể sẽ [[tăng|giảm]].
b) Tháp B có hai nhóm này [[xấp xỉ nhau|chênh lệch rất lớn]]. Đó là dạng [[ổn định|phát triển|suy giảm]].
c) Tháp C có nhóm trước sinh sản [[nhỏ hơn|lớn hơn]] nhóm sinh sản. Đó là dạng [[suy giảm|phát triển|ổn định]].
@ pb | Hoạt động 4. Kiểu phân bố
de: Ghép ví dụ với kiểu phân bố của quần thể.
= Chim hải âu làm tổ cách đều nhau, tranh giành lãnh thổ => Phân bố đều
= Đàn trâu rừng sống quây quần để chống kẻ thù => Phân bố theo nhóm
= Cây gỗ mọc rải rác trong rừng mưa nhiệt đới => Phân bố ngẫu nhiên
= Các cây thông cách đều nhau vì cạnh tranh nước, chất khoáng => Phân bố đều
= Các cây cỏ lào mọc thành từng đám ở ven rừng => Phân bố theo nhóm
PHAN II. Luyện tập
@ b1 | Bài 1. Tính mật độ
de: Tính mật độ của mỗi quần thể.
a) 3 600 cây keo trên 2 ha: [[1 800|7 200|3 598]] cây/ha.
b) 50 con sâu trên 10 m² ruộng rau: [[5|500|0,2]] con/m².
c) 600 con cá mè trong ao 300 m³: [[2|0,5|180]] con/m³.
d) Ao trên có thể nuôi tối đa 3 con/m³. Có thể thả thêm [[300|900|100]] con.
@ b2 | Bài 2. Khai thác cá
de: Trong một mẻ lưới bắt được nhiều cá con, rất ít cá lớn. Theo em ngư dân nên tiếp tục đánh bắt hay không? Vì sao?
mau: Nên dừng hoặc giảm đánh bắt. Cá lớn còn rất ít chứng tỏ quần thể cá đã bị khai thác quá mức.
mau: Nếu đánh bắt tiếp cả cá con thì không còn cá trưởng thành để sinh sản, quần thể sẽ suy giảm. Cần dùng lưới mắt to, cấm đánh bắt vào mùa sinh sản, để cá có thời gian hồi phục.
mau: Ngược lại, nếu mẻ lưới chủ yếu là cá lớn, ít cá con thì nghề cá chưa khai thác hết tiềm năng.
PHAN III. Vận dụng
@ vd | Bài 3. Bảo vệ quần thể voi
de: Việt Nam hiện chỉ còn khoảng hơn 100 cá thể voi hoang dã sống rải rác. Nêu nguyên nhân và ít nhất ba biện pháp bảo vệ.
mau: Nguyên nhân: rừng bị phá, chia cắt làm mất nơi ở, nguồn thức ăn; săn trộm lấy ngà; xung đột giữa voi và người; các đàn quá nhỏ nên khó sinh sản.
mau: Biện pháp: giữ và trồng rừng, lập hành lang nối các khu rừng; xử lí nghiêm săn bắt, buôn bán ngà voi; theo dõi bằng thiết bị định vị, hỗ trợ người dân phòng tránh voi; chăm sóc voi con, voi bị thương; tuyên truyền không mua đồ làm từ ngà voi.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Tập hợp nào là một quần thể sinh vật?
+ Các con ốc bươu vàng trong một ruộng lúa
- Các con chim trong một khu rừng
- Các cây trong một công viên
- Các con cá trong một bể cá cảnh nhiều loài
> Chúng cùng loài, cùng sống ở một ruộng và sinh sản được. Ba tập hợp còn lại gồm nhiều loài.
? Các cá thể trong quần thể có đặc điểm chung là
+ cùng loài
- cùng tuổi
- cùng giới tính
- cùng kích thước
> Quần thể gồm các cá thể cùng loài, có thể khác tuổi, khác giới.
? Mật độ của quần thể là
+ số cá thể trên một đơn vị diện tích hoặc thể tích
- tổng số cá thể của tất cả các loài
- số cá thể đực chia cho số cá thể cái
- số cá thể mới sinh trong một năm
> Ví dụ 1 000 cây/ha, 2 con/m³.
? Đặc trưng nào <b>không</b> phải của quần thể?
+ Độ đa dạng loài
- Mật độ
- Tỉ lệ giới tính
- Nhóm tuổi
> Độ đa dạng loài là đặc trưng của quần xã vì quần thể chỉ có một loài.
? Có mấy nhóm tuổi chính trong quần thể?
+ 3
- 2
- 4
- 5
> Trước sinh sản, sinh sản và sau sinh sản.
? Quần thể đang phát triển có
+ nhóm trước sinh sản nhiều hơn nhóm sinh sản
- nhóm trước sinh sản ít hơn nhóm sinh sản
- chỉ có nhóm sau sinh sản
- ba nhóm tuổi bằng nhau
> Nhiều cá thể non sẽ lớn lên và sinh sản, số lượng tăng.
? Kiểu phân bố phổ biến nhất trong tự nhiên là
+ theo nhóm
- đều
- ngẫu nhiên
- thẳng hàng
> Cá thể thường tập trung ở nơi có điều kiện thuận lợi và hỗ trợ nhau.
? Phân bố đều thường gặp khi
+ điều kiện sống đồng đều và cá thể cạnh tranh gay gắt
- điều kiện sống không đều, cá thể thích sống bầy đàn
- điều kiện sống đồng đều và không có cạnh tranh
- quần thể chỉ có một cá thể
> Cạnh tranh làm các cá thể giữ khoảng cách với nhau.
? Ở đàn gà, người ta thường nuôi ít trống, nhiều mái. Việc này dựa vào đặc trưng
+ tỉ lệ giới tính
- mật độ
- kiểu phân bố
- kích thước
> Một gà trống có thể phối với nhiều gà mái nên giảm bớt trống để tiết kiệm thức ăn.
? Mật độ quá cao dẫn đến
+ cạnh tranh thức ăn, nơi ở và dễ lây bệnh
- các cá thể lớn nhanh hơn
- thức ăn tăng lên
- không còn bệnh tật
> Khi mật độ quá cao, một số cá thể chết hoặc di cư, mật độ giảm xuống.
? Một khu rừng 5 ha có 40 con nai. Mật độ nai là
+ 8 con/ha
- 200 con/ha
- 35 con/ha
- 0,125 con/ha
> 40 : 5 = 8 (con/ha).
? Yếu tố nào làm tăng số lượng cá thể của quần thể?
+ Sinh sản và nhập cư
- Tử vong và xuất cư
- Sinh sản và xuất cư
- Tử vong và nhập cư
> Cá thể mới sinh ra và cá thể từ nơi khác đến làm quần thể tăng.
? Biện pháp nào bảo vệ quần thể sinh vật hoang dã?
+ Bảo vệ môi trường sống và chống săn bắt trái phép
- Bắt hết về nuôi trong nhà
- Cho tự do khai thác
- Chặt rừng lấy đất làm nương
> Giữ nơi sống và ngăn săn bắt giúp quần thể duy trì số lượng.
? Khi tới mùa khô, thức ăn cạn, số lượng thỏ trong một khu đồi thường
+ giảm
- tăng nhanh
- luôn không đổi
- tăng gấp đôi
> Thiếu thức ăn làm tỉ lệ sống sót và sinh sản giảm.
? Các cây lúa trong cùng một ruộng là một quần thể vì
+ cùng loài, cùng nơi, cùng thời gian, có thể sinh sản
- cùng do một người trồng
- cùng màu lá
- cùng được tưới nước
> Đáp ứng đủ các dấu hiệu của quần thể.
? Chim sẻ sống thành đàn có lợi vì
+ dễ phát hiện kẻ thù và tìm thức ăn
- không phải cạnh tranh
- mỗi con ăn nhiều gấp đôi
- không bao giờ bị bệnh
> Các cá thể cùng loài hỗ trợ nhau. Khi quá đông thì có cạnh tranh.
T Xét ba tháp tuổi A, B, C.{{t3}}
+ Tháp A là dạng phát triển. | Nhóm trước sinh sản nhiều nhất.
+ Quần thể có tháp C cần được bảo vệ. | Ít cá thể non, số lượng sẽ giảm.
- Tháp B cho biết quần thể chắc chắn tuyệt chủng. | Tháp B là dạng ổn định.
- Nhóm sau sinh sản quyết định chính đến sự tăng số lượng. | Nhóm trước sinh sản và sinh sản mới quyết định.
T Xét khái niệm quần thể.
+ Đàn cá rô phi trong một ao là quần thể. | Cùng loài, cùng ao, sinh sản được.
- Hai đàn voi ở Việt Nam và châu Phi là một quần thể. | Khác loài và cách xa nhau.
+ Các cây tràm ở rừng U Minh là quần thể. | Cùng loài, cùng khu vực.
- Bầy chó con cùng lứa bán ở chợ là quần thể. | Chúng bị tách ra tạm thời, không có điều kiện sinh sản tự nhiên.
T Xét mật độ quần thể.
+ Mật độ có thể thay đổi theo mùa. | Phụ thuộc thức ăn, sinh sản, thời tiết.
+ Mật độ ảnh hưởng đến mức độ sử dụng nguồn sống. | Càng đông, nguồn sống cho mỗi cá thể càng ít.
- Nuôi cá càng dày càng cho năng suất cao. | Quá dày thì cá thiếu oxygen, chậm lớn, dễ bệnh.
- Mật độ của mọi loài trong một khu rừng bằng nhau. | Mỗi loài có mật độ khác nhau.
E Quần thể sinh vật là gì? Cho hai ví dụ tập hợp là quần thể và hai ví dụ không phải.
> Quần thể là tập hợp các cá thể cùng loài, sống trong một không gian xác định, ở một thời điểm nhất định, có khả năng sinh sản tạo thế hệ mới.
> Là quần thể: đàn sếu đầu đỏ ở Tràm Chim, rừng thông Đà Lạt. Không phải: các loài hoa trong vườn, đàn vịt trống nuôi trong chuồng.
E Nêu các đặc trưng cơ bản của quần thể và ý nghĩa của mật độ.
> Kích thước, mật độ, tỉ lệ giới tính, nhóm tuổi, kiểu phân bố.
> Mật độ cho biết mức độ sử dụng nguồn sống, khả năng gặp nhau để sinh sản, mức cạnh tranh và nguy cơ lây bệnh.
E Nêu bốn biện pháp bảo vệ quần thể sinh vật.
> Bảo vệ môi trường sống; khai thác hợp lí, không đánh bắt con non và vào mùa sinh sản; nghiêm cấm săn bắt, buôn bán động vật hoang dã; thành lập vườn quốc gia, khu bảo tồn; tuyên truyền nâng cao ý thức.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Một quần thể chuột có 50 con trước sinh sản, 48 con sinh sản, 10 con sau sinh sản. Dạng tháp tuổi là
+ ổn định
- phát triển
- suy giảm
- không xác định được
> Nhóm trước sinh sản xấp xỉ nhóm sinh sản.
? Năm đầu một quần thể hươu có 120 con. Trong năm có 30 con sinh ra, 12 con chết, 5 con di cư đi, 3 con nhập cư. Cuối năm có
+ 136 con
- 150 con
- 138 con
- 104 con
> 120 + 30 − 12 − 5 + 3 = 136 (con).
? Một ruộng rau 200 m². Đếm ở 5 ô, mỗi ô 1 m² được 4, 6, 5, 7, 3 con sâu. Ước tính cả ruộng có
+ 1 000 con
- 25 con
- 5 000 con
- 200 con
> Trung bình: (4 + 6 + 5 + 7 + 3) : 5 = 5 (con/m²). Cả ruộng: 5 · 200 = 1 000 (con).
? Để ước lượng cá trong hồ, người ta bắt 100 con, đánh dấu rồi thả. Lần sau bắt 80 con thì có 8 con có dấu. Hồ có khoảng
+ 1 000 con
- 800 con
- 188 con
- 10 000 con
> Tỉ lệ cá có dấu là 8 : 80 = 0,1. Số cá trong hồ khoảng 100 : 0,1 = 1 000 (con).
? Ở một số loài rùa, nhiệt độ ấp trứng quyết định giới tính: nhiệt độ cao nở ra nhiều con cái. Trái Đất nóng lên có thể làm
+ mất cân bằng tỉ lệ đực cái
- rùa sống lâu gấp đôi
- tăng số con đực
- trứng rùa to hơn
> Quá nhiều con cái, thiếu con đực làm sinh sản giảm.
? Trồng rừng phòng hộ, người ta tỉa thưa bớt cây khi rừng khép tán để
+ giảm cạnh tranh ánh sáng, nước, chất khoáng
- tăng số loài cây
- làm đất bạc màu
- giảm chiều cao của cây
> Mật độ hợp lí giúp các cây còn lại lớn nhanh.
? Hai quần thể cùng loài: P có 500 cá thể trên 100 ha; Q có 300 cá thể trên 40 ha. Nhận xét đúng là
+ kích thước của P lớn hơn, mật độ của Q cao hơn
- kích thước và mật độ của P đều lớn hơn
- kích thước và mật độ của Q đều lớn hơn
- mật độ hai quần thể bằng nhau
> Mật độ P: 500 : 100 = 5 (cá thể/ha). Mật độ Q: 300 : 40 = 7,5 (cá thể/ha).
? Loài có quần thể kích thước quá nhỏ dễ tuyệt chủng vì
+ khó gặp nhau để sinh sản, dễ giao phối cận huyết
- có quá nhiều thức ăn
- không còn kẻ thù
- mỗi cá thể lớn quá nhanh
> Số lượng ít cũng làm giảm khả năng chống chịu thay đổi môi trường.
? Một quần thể vi khuẩn cứ 20 phút tăng gấp đôi. Từ 100 tế bào, sau 1 giờ có
+ 800 tế bào
- 300 tế bào
- 600 tế bào
- 400 tế bào
> 1 giờ có 60 : 20 = 3 lần nhân đôi: 100 · 2 · 2 · 2 = 800 (tế bào).
T Số lượng sếu đầu đỏ ghi nhận ở một khu bảo tồn: 2010: 100 con; 2014: 60 con; 2018: 11 con; 2022: 0 con.
+ Từ 2010 đến 2018 số lượng giảm 89 con. | 100 − 11 = 89.
+ Nơi kiếm ăn bị thu hẹp có thể là một nguyên nhân. | Đồng cỏ năng bị suy giảm làm sếu thiếu thức ăn.
- Không còn sếu năm 2022 chứng tỏ loài sếu đã tuyệt chủng trên thế giới. | Chúng có thể bay tới nơi khác.
+ Phục hồi đồng cỏ ngập nước là biện pháp phù hợp. | Tạo lại nơi kiếm ăn để sếu trở về.
T Ba ao nuôi cá giống nhau, thả 2, 4, 8 con/m³. Sau 4 tháng, khối lượng trung bình mỗi con là 600 g, 500 g, 180 g.
+ Sản lượng của ao thả 4 con/m³ là 2 000 g/m³. | 4 · 500 = 2 000 (g).
- Ao thả 8 con/m³ cho sản lượng cao nhất. | 8 · 180 = 1 440 (g/m³), thấp hơn 2 000 g/m³.
+ Mật độ càng cao thì cá càng nhỏ. | 600 g, 500 g rồi 180 g.
- Ao thả 2 con/m³ có sản lượng cao hơn ao 4 con/m³. | 2 · 600 = 1 200 (g/m³), thấp hơn.
S Khu rừng 120 ha có mật độ khỉ 1,5 con/ha. Quần thể có bao nhiêu con khỉ?
= 180 | con | 120*1.5
> 120 · 1,5 = 180 (con).
S Một đàn gà có 8 trống và 72 mái. Cứ một gà trống ứng với bao nhiêu gà mái?
= 9 | con | 72/8
> 72 : 8 = 9 (con).
E Một quần thể có 75 cá thể trước sinh sản, 25 sinh sản, 5 sau sinh sản; một quần thể khác có 20, 40, 15. Xác định dạng tháp tuổi và dự đoán sự thay đổi số lượng.
> Quần thể thứ nhất: 75 lớn hơn 25 nhiều nên là dạng phát triển, số lượng có xu hướng tăng.
> Quần thể thứ hai: 20 nhỏ hơn 40 nên là dạng suy giảm, số lượng có xu hướng giảm, cần có biện pháp bảo vệ.
E Em hãy nêu cách ước tính số cây cỏ mần trầu trong sân bóng 800 m² mà không cần đếm hết.
> Dùng khung vuông 1 m² đặt ngẫu nhiên ở ít nhất 10 vị trí, đếm số cây trong mỗi khung.
> Tính số cây trung bình trên 1 m² rồi nhân với 800. Ví dụ trung bình 12 cây/m² thì cả sân có khoảng 12 · 800 = 9 600 (cây).
> Đặt càng nhiều khung, rải đều khắp sân thì kết quả càng chính xác.
E Vì sao quần thể có thể tự điều chỉnh số lượng? Lấy ví dụ.
> Khi số lượng ít, nguồn sống dồi dào, sinh sản tăng, tử vong giảm nên số lượng tăng. Khi quá đông, thiếu thức ăn, nơi ở, bệnh tật và kẻ thù tăng nên tử vong, xuất cư tăng, sinh sản giảm, số lượng giảm.
> Ví dụ: đàn nai trong rừng tăng nhanh làm cỏ bị ăn hết, nhiều con đói, chết, số lượng giảm về mức phù hợp với lượng cỏ.
""", hinh=dict(t3=thap([("Tháp A", 120, 70, 30), ("Tháp B", 80, 76, 36), ("Tháp C", 40, 80, 50)])))
