# KHTN 8 (KNTT) - Bai 37
from khtn8_lib import *
def mat(kieu="", w=300):
    """So do mat va hoi tu: '' binh thuong, 'can' can thi, 'vien' vien thi; them kinh: 'can+', 'vien+'."""
    L = {"": 0, "c": 26, "v": -22}[kieu[:1]]; g = f'<ellipse cx="{230+L/2}" cy="90" rx="{62+L/2}" ry="58" fill="#f8fafc" stroke="#0f172a" stroke-width="2.5"/>'
    xm = 292 + L; F = 292 if not kieu.endswith("+") else xm; V = F; lens = 186
    g += f'<ellipse cx="{lens}" cy="90" rx="8" ry="24" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/>'
    for s in (-1, 1):
        y = 90 + 18 * s; yl = y
        if kieu.endswith("+"): yl = y + (5 * s if kieu[0] == "c" else -4 * s)
        g += duong(f"M20 {y}H110L{lens} {yl}", "#dc2626", 2) if kieu.endswith("+") else duong(f"M20 {y}H{lens}", "#dc2626", 2)
        e = xm - 3; ye = yl + (90 - yl) * (e - lens) / (F - lens); g += duong(f"M{lens} {yl}L{e} {ye:.1f}", "#dc2626", 2)
        if kieu == "v": g += duong(f"M{e} {ye:.1f}L292 90", "#dc2626", 1.5, "4 4")
    if kieu == "c+": g += '<path d="M104 52C112 76 112 104 104 128H120C112 104 112 76 120 52Z" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>'
    if kieu == "v+": g += '<path d="M112 52C98 76 98 104 112 128C126 104 126 76 112 52Z" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>'
    return svg(345, 170, g + chu(186, 168, "thể thủy tinh", s=12) + chu(290, 20, "màng lưới", s=12) + duong(f"M300 26L{xm-8 if L<=0 else xm-12} 58", w=1), w)
META, KEY, PHIEU, BAI_TAP = doc(37, r"""
TEN Hệ thần kinh và các giác quan ở người | 🧠
IC 🧠 | Hệ thần kinh | Não, tuỷ sống, dây thần kinh, hạch thần kinh
IC 🚫 | Chất gây nghiện | Tác hại và cách phòng tránh
IC 👁️ | Thị giác | Cấu tạo mắt, cận thị, viễn thị, loạn thị
IC 👂 | Thính giác | Cấu tạo tai, quá trình thu nhận âm thanh
PHAN I. Hình thành kiến thức
@ tk | Hoạt động 1. Hệ thần kinh
de: Chọn cụm từ thích hợp.
a) Hệ thần kinh gồm bộ phận trung ương là [[não và tuỷ sống|tim và phổi|dây thần kinh và hạch thần kinh]], bộ phận ngoại biên là [[dây thần kinh và hạch thần kinh|não và tuỷ sống|mắt và tai]].
b) Não nằm trong [[hộp sọ|ống xương sống|lồng ngực]], tuỷ sống nằm trong [[ống xương sống|hộp sọ|khoang bụng]].
c) Hệ thần kinh có chức năng [[điều khiển, điều hòa, phối hợp|tiêu hóa, hấp thụ|lọc, thải chất độc]] hoạt động của các cơ quan, hệ cơ quan.
@ gn | Hoạt động 2. Bệnh và chất gây nghiện
de: Ghép nội dung tương ứng.
= Run tay chân, khó giữ thăng bằng, thường gặp ở người già => Parkinson
= Co giật, mất ý thức tạm thời từng cơn => Động kinh
= Giảm trí nhớ, mất dần nhận thức ở người cao tuổi => Alzheimer
= Heroin, ma túy đá, cần sa => Chất gây nghiện bị cấm
= Nicotine trong thuốc lá, cồn trong rượu => Chất gây nghiện thường gặp
ghi: Ghi nhớ: chất gây nghiện làm hệ thần kinh lệ thuộc, hủy hoại sức khỏe và tương lai. Không thử dù chỉ một lần.
@ mat | Hoạt động 3. Mắt và sự nhìn
de: Hình vẽ tia sáng đi vào mắt bình thường khi nhìn vật ở xa.{{m0}}
a) Ánh sáng từ vật đi qua giác mạc, [[đồng tử|màng nhĩ|ốc tai]], [[thể thủy tinh|xương tai|dây thần kinh]] rồi hội tụ trên [[màng lưới|lòng đen|mí mắt]].
b) Tế bào thụ cảm ở màng lưới tạo xung thần kinh, theo dây thần kinh [[thị giác|thính giác|vị giác]] về [[não|tuỷ sống|tim]] cho ta cảm nhận hình ảnh.
c) Trời quá sáng, đồng tử [[thu nhỏ|mở rộng]]; trong bóng tối, đồng tử [[mở rộng|thu nhỏ]].
@ tat | Hoạt động 4. Tật khúc xạ
de: So sánh hai mắt sau với mắt bình thường.{{mc}}{{mv}}
a) Hình thứ nhất: ảnh của vật ở xa nằm [[trước màng lưới|sau màng lưới]], đó là mắt [[cận thị|viễn thị|loạn thị]], chỉ nhìn rõ vật ở [[gần|xa]].
b) Hình thứ hai: ảnh nằm [[sau màng lưới|trước màng lưới]], đó là mắt [[viễn thị|cận thị|loạn thị]], nhìn không rõ vật ở gần.
c) Người cận thị đeo kính [[phân kì (lõm)|hội tụ (lồi)]], người viễn thị đeo kính [[hội tụ (lồi)|phân kì (lõm)]].
d) Loạn thị do [[giác mạc cong không đều|màng nhĩ bị thủng|đọc sách quá gần]], ảnh bị mờ, nhòe.
@ tai | Hoạt động 5. Tai và sự nghe
de: Chọn đường truyền của âm thanh theo đúng thứ tự.
Nguồn âm → [[vành tai, ống tai|ốc tai|dây thần kinh]] → [[màng nhĩ|ống tai|vòi tai]] → [[chuỗi xương tai|vành tai|dây thần kinh]] → [[ốc tai|ống tai|màng nhĩ]] → [[dây thần kinh thính giác, não|vòi tai, họng|vành tai]].
ghi: Ghi nhớ: tai gồm tai ngoài, tai giữa, tai trong. Vòi tai nối tai giữa với khoang họng, giúp cân bằng áp suất hai bên màng nhĩ.
PHAN II. Luyện tập
@ b1 | Bài 1. Giác quan nào?
de: Ghép tình huống với giác quan chính được dùng.
= Nhận ra bạn từ xa => Thị giác
= Phân biệt tiếng trống và tiếng sáo => Thính giác
= Biết canh bị mặn => Vị giác
= Ngửi thấy mùi cháy => Khứu giác
= Biết nước nóng khi nhúng tay => Xúc giác
@ b2 | Bài 2. Bảo vệ mắt và tai
de: Nên hay không nên?
= Đọc sách khi nằm, trong phòng tối => Không nên
= Sau 20 phút nhìn gần, nghỉ mắt nhìn xa => Nên
= Dùng tăm, vật nhọn ngoáy tai => Không nên
= Ăn thực phẩm giàu vitamin A => Nên
= Nghe tai nghe âm lượng tối đa nhiều giờ => Không nên
@ b3 | Bài 3. Viêm họng và viêm tai
de: Vì sao trẻ bị viêm họng hay bị viêm tai giữa?
mau: Tai giữa thông với họng qua vòi tai. Vi khuẩn gây viêm họng có thể theo vòi tai vào khoang tai giữa. Ở trẻ nhỏ vòi tai ngắn, nằm ngang hơn người lớn nên vi khuẩn càng dễ đi vào. Vì vậy cần điều trị sớm viêm họng, giữ vệ sinh mũi họng.
PHAN III. Vận dụng
@ vd | Bài 4. Nói không với chất gây nghiện
de: Một người quen mời em thử một loại "kẹo" lạ, nói là giúp tỉnh táo để học. Em sẽ làm gì? Giải thích.
mau: Từ chối dứt khoát, không ăn, rời khỏi chỗ đó và báo ngay cho bố mẹ, thầy cô.
mau: "Kẹo", nước uống lạ có thể chứa ma túy. Chất gây nghiện kích thích hoặc ức chế mạnh hệ thần kinh, có thể gây nghiện ngay những lần đầu, gây ảo giác, hỏng não, suy tim, tử vong. Có thể gọi Tổng đài bảo vệ trẻ em 111 khi cần giúp đỡ.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Bộ phận trung ương của hệ thần kinh gồm
+ não và tuỷ sống
- não và dây thần kinh
- tuỷ sống và hạch thần kinh
- dây thần kinh và hạch thần kinh
> Dây thần kinh và hạch thần kinh thuộc bộ phận ngoại biên.
? Chức năng của hệ thần kinh là
+ điều khiển, điều hòa, phối hợp hoạt động các cơ quan
- vận chuyển oxygen và chất dinh dưỡng tới tế bào
- tạo ra hormone đưa vào máu để nuôi cơ thể
- lọc chất độc và thải nước tiểu ra ngoài
> Nhờ hệ thần kinh, cơ thể hoạt động thống nhất và thích nghi với môi trường.
? Tuỷ sống nằm trong
+ ống xương sống
- hộp sọ
- lồng ngực
- xương chậu
> Các đốt sống tạo thành ống bảo vệ tuỷ sống.
? Chất nào <b>không</b> phải là chất gây nghiện?
+ Vitamin C
- Nicotine
- Heroin
- Rượu
> Vitamin C là chất dinh dưỡng cần thiết cho cơ thể.
? Ảnh của vật được tạo ra ở bộ phận nào của mắt?
+ Màng lưới
- Giác mạc
- Đồng tử
- Thể thủy tinh
> Màng lưới có các tế bào thụ cảm ánh sáng.
? Bộ phận điều chỉnh lượng ánh sáng vào mắt là
+ đồng tử
- màng lưới
- dây thần kinh thị giác
- màng cứng
> Đồng tử thu nhỏ khi sáng mạnh, mở rộng khi tối.
? Người cận thị nhìn rõ vật ở
+ gần
- xa
- cả gần và xa
- không nhìn rõ vật nào
> Ảnh của vật ở xa nằm trước màng lưới nên bị mờ.
? Người cận thị cần đeo
+ kính phân kì
- kính hội tụ
- kính râm
- kính lúp
> Kính phân kì (thấu kính lõm) làm ảnh lùi về đúng màng lưới.
? Màng nhĩ có vai trò
+ rung động khi sóng âm truyền tới
- tạo ra dịch nhầy cho mũi
- hứng sóng âm từ bên ngoài
- truyền xung thần kinh về não
> Màng nhĩ rung rồi truyền rung động qua chuỗi xương tai vào tai trong.
? Chuỗi xương tai nằm ở
+ tai giữa
- tai ngoài
- tai trong
- vòi tai
> Ba xương nhỏ là xương búa, xương đe, xương bàn đạp.
? Tế bào thụ cảm âm thanh nằm ở
+ ốc tai
- màng nhĩ
- ống tai
- vành tai
> Rung động làm kích thích các tế bào thụ cảm trong ốc tai, tạo xung thần kinh truyền về não.
? Vòi tai nối tai giữa với
+ khoang họng
- khoang mũi trước
- ốc tai
- não
> Nhờ vòi tai, áp suất không khí hai bên màng nhĩ cân bằng.
? Nguyên nhân phổ biến gây cận thị ở học sinh là
+ nhìn gần quá lâu, thiếu ánh sáng
- ăn nhiều rau xanh
- chơi thể thao ngoài trời
- ngủ đủ 8 tiếng
> Mắt phải điều tiết liên tục khi nhìn gần.
? Thiếu vitamin A lâu ngày dễ bị
+ quáng gà, khô mắt
- điếc
- bướu cổ
- còi xương
> Vitamin A cần cho tế bào thụ cảm ánh sáng yếu.
? Bệnh đau mắt đỏ lây qua
+ dịch tiết từ mắt khi dùng chung khăn, chậu
- nhìn vào mắt người bệnh
- đọc chung một cuốn sách điện tử
- muỗi đốt
> Cần rửa tay, không dụi mắt, dùng khăn riêng.
? Ngủ đủ giấc giúp hệ thần kinh
+ được nghỉ ngơi và phục hồi
- ngừng hoạt động vĩnh viễn
- chỉ làm việc ban đêm
- bị suy yếu
> Thiếu ngủ làm giảm trí nhớ, khó tập trung, dễ cáu gắt.
T Xét hình sau: tia sáng từ vật ở xa đi vào một mắt không đeo kính.{{mc}}
+ Ảnh của vật hội tụ trước màng lưới. | Hai tia gặp nhau trước khi tới màng lưới.
+ Mắt này bị cận thị. | Nhìn vật ở xa không rõ.
- Mắt này cần đeo kính hội tụ. | Cần đeo kính phân kì để ảnh lùi về màng lưới.
- Mắt này có cầu mắt ngắn hơn bình thường. | Cầu mắt dài hơn bình thường.
T Xét tác hại của chất gây nghiện.
+ Rượu làm giảm khả năng phản xạ nên không được lái xe sau khi uống. | Cồn ức chế hệ thần kinh.
- Dùng thử ma túy một lần thì không sao. | Có loại gây nghiện hoặc gây sốc ngay lần đầu.
+ Người nghiện khi ngừng dùng thuốc thường vật vã, khó chịu. | Cơ thể đã lệ thuộc vào chất gây nghiện.
- Thuốc lá điện tử không chứa chất gây nghiện. | Phần lớn có nicotine, một số loại còn bị trộn ma túy.
T Xét cấu tạo và hoạt động của tai.
+ Vành tai hứng sóng âm. | Sóng âm theo ống tai tới màng nhĩ.
- Âm thanh truyền thẳng từ màng nhĩ tới não. | Phải qua chuỗi xương tai, ốc tai, dây thần kinh thính giác.
+ Tiếng ồn lớn kéo dài làm giảm khả năng nghe. | Tế bào thụ cảm trong ốc tai bị tổn thương và khó phục hồi.
- Nước vào tai thì nên dùng que nhọn để lấy ra. | Dễ thủng màng nhĩ. Nên nghiêng đầu cho nước chảy ra, lau khô.
E Nêu cấu tạo và chức năng của hệ thần kinh.
> Cấu tạo: bộ phận trung ương (não, tuỷ sống) và bộ phận ngoại biên (dây thần kinh, hạch thần kinh).
> Chức năng: điều khiển, điều hòa và phối hợp hoạt động của các cơ quan, hệ cơ quan thành một thể thống nhất.
E Mô tả quá trình ta nhìn thấy một bông hoa.
> Ánh sáng từ bông hoa qua giác mạc, đồng tử, thể thủy tinh, hội tụ tạo ảnh trên màng lưới. Tế bào thụ cảm tạo xung thần kinh truyền theo dây thần kinh thị giác về não, não phân tích cho ta cảm nhận hình dạng, màu sắc của hoa.
E Nêu năm việc giúp phòng cận thị.
> Ngồi học đúng khoảng cách 25–30 cm, đủ sáng; nghỉ mắt sau mỗi 20–30 phút; hạn chế dùng điện thoại, không dùng trong bóng tối; chơi ngoài trời mỗi ngày; ăn đủ vitamin A, khám mắt 6 tháng một lần.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Hình nào là cách sửa tật cận thị đúng?
+ {{kc}}
- {{kv}}
- {{xc}}
- {{xv}}
> Mắt cận thị có cầu mắt dài, đeo kính phân kì (mỏng ở giữa) để ảnh rơi đúng trên màng lưới.
? Đang ở ngoài nắng bước vào phòng tối, lúc đầu không nhìn thấy gì, sau đó thấy dần vì
+ đồng tử mở rộng và tế bào thụ cảm thích nghi dần
- thể thủy tinh tự phát ra ánh sáng
- ánh sáng trong phòng mạnh dần lên
- màng lưới di chuyển về phía trước
> Cần thời gian để đồng tử mở rộng và tế bào nhạy sáng yếu hoạt động.
? Khi máy bay cất cánh, ta thấy ù tai. Nhai kẹo hoặc nuốt nước bọt giúp đỡ ù vì
+ vòi tai mở ra, cân bằng áp suất hai bên màng nhĩ
- nước bọt chảy vào tai làm sạch tai
- màng nhĩ ngừng rung
- ốc tai tiết thêm dịch
> Khi nuốt, vòi tai mở, không khí thông giữa họng và tai giữa.
? Bạn Lan đọc chữ ở bảng phải nheo mắt, nhưng đọc sách rất rõ. Lan có thể bị
+ cận thị
- viễn thị
- đục thủy tinh thể
- mù màu
> Nhìn gần rõ, nhìn xa mờ là dấu hiệu cận thị. Cần đi khám mắt.
? Người già đọc báo thường đưa ra xa hoặc đeo kính lão (hội tụ) vì
+ thể thủy tinh kém đàn hồi, khó nhìn gần
- cầu mắt dài ra
- màng lưới bị mất
- đồng tử luôn đóng kín
> Thể thủy tinh không phồng lên đủ nên ảnh của vật gần nằm sau màng lưới.
? Một lớp có 45 học sinh, 18 em bị cận thị. Tỉ lệ cận thị là
+ 40%
- 18%
- 25%
- 45%
> 18 : 45 = 0,4, tức là 40%.
? Người say rượu đi loạng choạng vì rượu ảnh hưởng đến
+ não, nhất là phần giữ thăng bằng
- xương chân
- màng nhĩ
- dạ dày
> Tiểu não điều hòa cử động và giữ thăng bằng bị cồn ức chế.
? Một người bị tai nạn tổn thương tuỷ sống ở vùng thắt lưng có thể bị
+ liệt hai chân
- mù mắt
- điếc
- mất trí nhớ
> Tuỷ sống dẫn xung thần kinh giữa não và phần cơ thể phía dưới chỗ tổn thương.
? Mức âm trên 85 dB kéo dài làm hại tai. Cứ tăng thêm 3 dB thì thời gian nghe an toàn giảm một nửa; ở 85 dB là 8 giờ. Ở 91 dB, thời gian an toàn là
+ 2 giờ
- 4 giờ
- 1 giờ
- 6 giờ
> 91 − 85 = 6 (dB), tức là hai lần tăng 3 dB. 8 : 2 : 2 = 2 (giờ).
T Bảng khảo sát thời gian dùng màn hình mỗi ngày và tỉ lệ cận thị: dưới 1 giờ 15%; 1–3 giờ 28%; trên 3 giờ 46%.
+ Dùng màn hình càng nhiều thì tỉ lệ cận thị càng cao trong khảo sát này. | 15%, 28%, 46% tăng dần.
- Mọi bạn dùng màn hình trên 3 giờ đều bị cận. | Chỉ 46%.
+ Giảm thời gian dùng màn hình là một lời khuyên hợp lí. | Số liệu cho thấy có liên quan.
- Khảo sát chứng minh màn hình là nguyên nhân duy nhất gây cận thị. | Còn có di truyền, tư thế, ánh sáng, ít hoạt động ngoài trời.
T Xét một người đeo kính hội tụ để đọc sách nhưng nhìn xa không cần kính.
+ Người này có thể bị viễn thị hoặc lão thị. | Cả hai đều khó nhìn vật ở gần.
- Người này bị cận thị. | Người cận thị cần kính phân kì để nhìn xa.
+ Nếu không đeo kính, ảnh của trang sách nằm sau màng lưới. | Kính hội tụ làm ảnh tiến về đúng màng lưới.
- Kính hội tụ có phần giữa mỏng hơn phần rìa. | Kính hội tụ dày ở giữa, mỏng ở rìa.
E Khi đi dự đám cưới, chú của Hoàng uống 3 lon bia rồi định lái xe máy về. Em hãy dùng kiến thức về hệ thần kinh để thuyết phục chú không lái xe.
> Cồn ức chế não: phản xạ chậm, nhìn mờ, ước lượng khoảng cách sai, giữ thăng bằng kém, hay chủ quan. Chỉ một phút không kiểm soát có thể gây tai nạn cho mình và người khác.
> Pháp luật cấm lái xe khi trong máu hoặc hơi thở có nồng độ cồn. Chú nên đi taxi, xe ôm hoặc nhờ người không uống chở về.
E So sánh cận thị và viễn thị về vị trí ảnh, nguyên nhân và cách khắc phục.
> Cận thị: ảnh nằm trước màng lưới; cầu mắt dài bẩm sinh hoặc thể thủy tinh luôn phồng do nhìn gần nhiều; đeo kính phân kì.
> Viễn thị: ảnh nằm sau màng lưới; cầu mắt ngắn bẩm sinh hoặc thể thủy tinh lão hóa, kém đàn hồi; đeo kính hội tụ.
E Bạn Khánh đeo tai nghe khi ngủ với âm lượng lớn. Phân tích tác hại và đề xuất cách nghe nhạc an toàn.
> Âm lớn kéo dài làm tổn thương tế bào thụ cảm trong ốc tai, không phục hồi được, gây ù tai, giảm thính lực. Tai bị bí, ẩm dễ viêm ống tai. Não không được nghỉ ngơi nên giấc ngủ kém.
> Cách an toàn: âm lượng không quá 60% mức tối đa, không nghe quá 60 phút liên tục, không đeo khi ngủ và khi đi đường, vệ sinh tai nghe.
""", hinh=dict(m0=mat(), mc=mat("c"), mv=mat("v"), kc=mat("c+", 230), kv=mat("v+", 230), xc=mat("c", 230), xv=mat("v", 230)))
