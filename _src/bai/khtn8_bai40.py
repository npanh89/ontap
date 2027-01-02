# KHTN 8 (KNTT) - Bai 40
from khtn8_lib import *
def ck():
    import math
    g = ""
    for i in range(28):
        a = math.radians(-90 + i * 360 / 28); b = math.radians(-90 + (i + 1) * 360 / 28); d = i + 1
        m = "#fca5a5" if d <= 5 else "#86efac" if d == 14 else "#bbf7d0" if 10 <= d <= 17 else "#e2e8f0"
        p = [(160 + r * math.cos(t), 150 + r * math.sin(t)) for r, t in ((128, a), (128, b), (88, b), (88, a))]
        g += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}L{p[2][0]:.1f} {p[2][1]:.1f}L{p[3][0]:.1f} {p[3][1]:.1f}Z" fill="{m}" stroke="#fff" stroke-width="2"/>'
        c = (a + b) / 2; g += chu(round(160 + 108 * math.cos(c), 1), round(154 + 108 * math.sin(c), 1), d, s=12)
    return svg(320, 300, g + chu(160, 130, "ngày 1–5:", "#b91c1c", 13) + chu(160, 148, "hành kinh", "#b91c1c", 13) + chu(160, 172, "khoảng ngày 14:", "#15803d", 13) + chu(160, 190, "trứng rụng", "#15803d", 13))
META, KEY, PHIEU, BAI_TAP = doc(40, r"""
TEN Sinh sản ở người | 👶
IC 🧬 | Hệ sinh dục | Cơ quan sinh dục nam, nữ và chức năng
IC 🌱 | Thụ tinh và thụ thai | Nơi xảy ra, điều kiện
IC 📅 | Hiện tượng kinh nguyệt | Chu kì khoảng 28 ngày
IC 🛡️ | Sức khỏe sinh sản | Phòng bệnh lây qua đường tình dục, mang thai ngoài ý muốn
PHAN I. Hình thành kiến thức
@ nam | Hoạt động 1. Cơ quan sinh dục nam
de: Ghép cơ quan với chức năng.
= Tinh hoàn => Tạo tinh trùng và hormone sinh dục nam
= Mào tinh hoàn => Nơi tinh trùng tiếp tục phát triển hoàn thiện
= Ống dẫn tinh => Dẫn tinh trùng đến túi tinh
= Túi tinh, tuyến tiền liệt => Tiết dịch tạo thành tinh dịch
= Dương vật => Có ống đái bên trong, đưa tinh dịch ra ngoài
@ nu | Hoạt động 2. Cơ quan sinh dục nữ
de: Ghép cơ quan với chức năng.
= Buồng trứng => Tạo trứng và hormone sinh dục nữ
= Ống dẫn trứng => Đưa trứng về tử cung, nơi thường xảy ra thụ tinh
= Tử cung => Nơi phôi làm tổ và phát triển thành thai
= Âm đạo => Tiếp nhận tinh trùng, là đường ra của trẻ khi sinh
@ tt | Hoạt động 3. Thụ tinh và thụ thai
de: Chọn cụm từ thích hợp.
a) Thụ tinh là quá trình [[trứng kết hợp với tinh trùng tạo thành hợp tử|phôi bám vào tử cung|trứng rụng khỏi buồng trứng]], thường xảy ra ở [[ống dẫn trứng|tử cung|âm đạo]].
b) Hợp tử vừa phân chia vừa di chuyển về [[tử cung|buồng trứng|bóng đái]].
c) Thụ thai là quá trình [[phôi bám vào và làm tổ ở lớp niêm mạc tử cung|tinh trùng gặp trứng|trứng chín]].
d) Thai phát triển trong tử cung khoảng [[40|20|60]] tuần, trao đổi chất với mẹ qua [[nhau thai và dây rốn|dạ dày|phổi của thai]].
@ kn | Hoạt động 4. Hiện tượng kinh nguyệt
de: Sơ đồ một chu kì kinh nguyệt 28 ngày.{{ck}}
a) Nếu trứng không được thụ tinh, lớp niêm mạc tử cung [[bong ra, gây chảy máu|dày thêm mãi|biến thành trứng]], gọi là hiện tượng kinh nguyệt.
b) Hiện tượng này lặp lại khoảng [[28–32|7–10|60–70]] ngày một lần.
c) Trứng thường rụng vào khoảng ngày thứ [[14|2|27]] của chu kì 28 ngày.
d) Bạn nữ lần đầu có kinh nguyệt nghĩa là cơ thể bắt đầu có khả năng [[mang thai|ngừng lớn|mất máu bệnh lí]].
ghi: Lưu ý: kinh nguyệt là hiện tượng sinh lí bình thường. Cần thay băng vệ sinh 4–6 giờ một lần, giữ sạch sẽ, không tắm lạnh quá lâu.
PHAN II. Luyện tập
@ b1 | Bài 1. Bệnh lây qua đường tình dục
de: Ghép thông tin với bệnh.
= Do virus HIV làm suy giảm miễn dịch => AIDS
= Do vi khuẩn lậu cầu, tiểu buốt, có mủ => Lậu
= Do xoắn khuẩn, có vết loét, có thể tổn thương thần kinh => Giang mai
= Do virus HPV, nổi các nốt sùi => Sùi mào gà
@ b2 | Bài 2. HIV lây và không lây qua đường nào?
de: Chọn "Lây" hoặc "Không lây".
= Dùng chung bơm kim tiêm => Lây
= Bắt tay, ôm => Không lây
= Mẹ nhiễm HIV sang con khi mang thai, sinh, cho bú => Lây
= Ăn chung mâm cơm => Không lây
= Quan hệ tình dục không an toàn => Lây
= Muỗi đốt => Không lây
@ b3 | Bài 3. Mang thai ở tuổi vị thành niên
de: Nêu ba tác hại của việc mang thai ở tuổi vị thành niên và cách phòng tránh.
mau: Tác hại: cơ thể chưa phát triển đầy đủ nên dễ sinh non, sẩy thai, con nhẹ cân, nguy hiểm cho mẹ; phải nghỉ học, mất cơ hội nghề nghiệp; khủng hoảng tâm lí. Phá thai có thể gây vô sinh, tổn thương tử cung.
mau: Phòng tránh: giữ tình bạn trong sáng, không quan hệ tình dục ở tuổi học sinh; tìm hiểu kiến thức từ nguồn đúng đắn; chia sẻ với bố mẹ, thầy cô; tránh ở nơi vắng vẻ với người không tin cậy.
PHAN III. Vận dụng
@ vd | Bài 4. Bảo vệ bản thân
de: Nếu một người có hành động đụng chạm khiến em thấy khó chịu, sợ hãi, em sẽ làm gì?
mau: Nói "Không" thật to, lùi ra xa, bỏ chạy tới nơi đông người và kêu cứu.
mau: Kể ngay với bố mẹ, thầy cô hoặc người lớn em tin tưởng, kể cho tới khi có người giúp. Có thể gọi Tổng đài quốc gia bảo vệ trẻ em 111 (miễn phí).
mau: Nhớ rằng người có lỗi là người xâm hại, không phải em.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Cơ quan tạo ra tinh trùng là
+ tinh hoàn
- túi tinh
- tuyến tiền liệt
- ống dẫn tinh
> Tinh hoàn tạo tinh trùng và hormone testosterone.
? Cơ quan tạo ra trứng là
+ buồng trứng
- tử cung
- ống dẫn trứng
- âm đạo
> Buồng trứng tạo trứng và hormone sinh dục nữ.
? Sự kết hợp giữa trứng và tinh trùng gọi là
+ thụ tinh
- thụ thai
- rụng trứng
- kinh nguyệt
> Kết quả của thụ tinh là hợp tử.
? Thụ tinh thường xảy ra ở
+ ống dẫn trứng
- tử cung
- buồng trứng
- âm đạo
> Tinh trùng gặp trứng ở khoảng 1/3 phía ngoài của ống dẫn trứng.
? Thụ thai xảy ra khi
+ phôi làm tổ ở niêm mạc tử cung
- trứng rời buồng trứng
- tinh trùng vào âm đạo
- trứng gặp tinh trùng
> Nếu phôi không làm tổ được thì không có thai.
? Thai nhi lấy chất dinh dưỡng và oxygen từ mẹ qua
+ nhau thai
- miệng
- phổi
- da
> Nhau thai nối với thai bằng dây rốn.
? Kinh nguyệt xảy ra khi
+ trứng không được thụ tinh, niêm mạc tử cung bong ra
- trứng vừa được thụ tinh
- thai làm tổ trong tử cung
- buồng trứng bị viêm
> Hormone giảm làm lớp niêm mạc bong ra kèm máu.
? Một chu kì kinh nguyệt thường kéo dài khoảng
+ 28–32 ngày
- 7–10 ngày
- 45–60 ngày
- 90 ngày
> Ở tuổi dậy thì, những năm đầu chu kì có thể chưa đều.
? Ở tuổi dậy thì, bạn nam thường có thay đổi
+ vỡ giọng, mọc râu, có thể xuất tinh
- phát triển ngực, có kinh nguyệt
- rụng hết răng
- ngừng cao ngay
> Do hormone testosterone tăng lên.
? Tác nhân gây bệnh AIDS là
+ virus HIV
- vi khuẩn lao
- nấm da
- giun sán
> HIV tấn công tế bào bạch cầu, làm suy giảm miễn dịch.
? Hành động nào <b>không</b> làm lây HIV?
+ Ngồi học chung bàn
- Dùng chung bơm kim tiêm
- Truyền máu có HIV
- Quan hệ tình dục không an toàn
> HIV không lây qua tiếp xúc thông thường. Không nên xa lánh người nhiễm HIV.
? Tinh trùng có đặc điểm
+ rất nhỏ, có đuôi, di chuyển được
- to hơn trứng, không di chuyển
- hình cầu, không có đuôi
- có nhiều nhân
> Trứng là tế bào lớn, hình cầu, không tự di chuyển.
? Thời gian mang thai bình thường ở người khoảng
+ 9 tháng 10 ngày
- 6 tháng
- 12 tháng
- 3 tháng
> Khoảng 40 tuần (280 ngày).
? Cách phòng bệnh lây truyền qua đường tình dục tốt nhất ở tuổi học sinh là
+ không quan hệ tình dục
- uống kháng sinh thường xuyên
- tắm ngay sau khi quan hệ
- chỉ tin lời bạn bè
> Kháng sinh không phòng được bệnh do virus và không được uống tùy tiện.
? Khi có kinh nguyệt, việc cần làm là
+ thay băng vệ sinh thường xuyên, giữ sạch sẽ
- nhịn tắm trong nhiều ngày
- ngâm mình lâu trong nước lạnh
- nghỉ học cả tuần
> Giữ vệ sinh giúp tránh viêm nhiễm. Vẫn học tập, vận động nhẹ bình thường.
? Cơ quan nơi thai phát triển là
+ tử cung
- buồng trứng
- bóng đái
- dạ dày
> Tử cung có thành cơ dày, niêm mạc giàu mạch máu nuôi thai.
T Xét sơ đồ chu kì kinh nguyệt 28 ngày.{{ck}}
+ Ngày đầu tiên có kinh được tính là ngày 1 của chu kì. | Theo sơ đồ, hành kinh từ ngày 1 đến ngày 5.
+ Trứng thường rụng vào giữa chu kì. | Khoảng ngày thứ 14.
- Chu kì của mọi người đều đúng 28 ngày. | Mỗi người có chu kì khác nhau, thường 28–32 ngày, có thể thay đổi.
- Có kinh nghĩa là trứng đã được thụ tinh. | Có kinh khi trứng không được thụ tinh.
T Xét sự thụ tinh và phát triển của thai.
+ Hợp tử phân chia thành phôi khi đang di chuyển về tử cung. | Khoảng vài ngày sau khi thụ tinh.
- Một trứng thường được nhiều tinh trùng thụ tinh. | Chỉ một tinh trùng vào được trứng.
+ Mẹ hút thuốc, uống rượu có hại cho thai. | Chất độc qua nhau thai vào cơ thể thai nhi.
- Máu của mẹ và thai hòa lẫn hoàn toàn. | Máu không hòa lẫn, chất được trao đổi qua nhau thai.
T Xét tuổi dậy thì.
+ Dậy thì là giai đoạn bình thường của mọi người. | Do hormone sinh dục tăng lên.
- Mộng tinh ở bạn nam là bệnh nguy hiểm. | Đó là hiện tượng sinh lí bình thường.
+ Cần giữ vệ sinh bộ phận sinh dục hằng ngày. | Phòng viêm nhiễm.
- Các bạn cùng tuổi phải dậy thì cùng lúc. | Mỗi người dậy thì ở thời điểm khác nhau.
E Phân biệt thụ tinh và thụ thai.
> Thụ tinh: trứng kết hợp với tinh trùng tạo thành hợp tử, thường ở ống dẫn trứng.
> Thụ thai: phôi bám vào và làm tổ ở lớp niêm mạc tử cung. Thụ tinh xảy ra trước, thụ thai xảy ra sau.
E Nêu chức năng của hệ sinh dục nam và nữ.
> Hệ sinh dục nam: tạo tinh trùng, tiết hormone sinh dục nam, đưa tinh trùng vào cơ quan sinh dục nữ.
> Hệ sinh dục nữ: tạo trứng, tiết hormone sinh dục nữ, là nơi xảy ra thụ tinh, nuôi dưỡng thai và sinh con.
E Nêu bốn việc cần làm để bảo vệ sức khỏe sinh sản tuổi vị thành niên.
> Giữ vệ sinh cá nhân, nhất là cơ quan sinh dục; ăn uống đủ chất, tập thể dục, ngủ đủ; tìm hiểu kiến thức từ nguồn tin cậy, không xem nội dung không lành mạnh; không quan hệ tình dục sớm, không dùng chất kích thích; đi khám khi có dấu hiệu bất thường.
=== vd | Bài tập vận dụng | Nâng cao | 30
? Một bạn nữ có chu kì đều 30 ngày, ngày đầu có kinh là 3/3. Ngày đầu của chu kì tiếp theo dự kiến là
+ 2/4
- 30/3
- 3/4
- 12/4
> Tháng 3 có 31 ngày. 3/3 cộng 30 ngày là ngày 33 tính từ đầu tháng 3, tức là 33 − 31 = 2, ngày 2/4.
? Vì sao người mẹ nhiễm HIV cần được điều trị khi mang thai?
+ Để giảm nguy cơ lây HIV sang con
- Để con sinh ra thông minh hơn
- Vì thuốc chữa khỏi hẳn HIV
- Vì HIV lây qua không khí
> Dùng thuốc kháng virus đúng cách làm tỉ lệ lây từ mẹ sang con giảm rất thấp.
? Cặp song sinh cùng trứng được tạo ra khi
+ một hợp tử tách thành hai phôi
- hai trứng thụ tinh với hai tinh trùng
- một trứng thụ tinh với hai tinh trùng
- hai hợp tử nhập làm một
> Vì từ một hợp tử nên hai trẻ cùng giới tính và rất giống nhau.
? Một phụ nữ không thể mang thai tự nhiên do tắc cả hai ống dẫn trứng vì
+ tinh trùng không gặp được trứng
- buồng trứng không có
- tử cung không có niêm mạc
- không có kinh nguyệt
> Y học có thể giúp bằng thụ tinh trong ống nghiệm rồi đưa phôi vào tử cung.
? Nếu thấy bạn cùng lớp nhiễm HIV, em nên
+ chơi, học cùng bạn bình thường và giữ bí mật cho bạn
- không ngồi gần bạn
- kể cho cả trường biết
- yêu cầu bạn nghỉ học
> HIV không lây qua giao tiếp thông thường. Kì thị làm bạn tổn thương.
? Mẹ bầu cần bổ sung sắt, acid folic, calcium vì
+ thai cần các chất này để tạo máu, hệ thần kinh, xương
- các chất này làm mẹ tăng cân nhanh
- thai tự tạo được các chất này
- để tránh có kinh nguyệt
> Thiếu acid folic dễ gây dị tật ống thần kinh, thiếu sắt gây thiếu máu.
? Vaccine HPV nên tiêm từ 9 tuổi nhằm phòng
+ ung thư cổ tử cung, sùi mào gà
- HIV/AIDS
- bướu cổ
- cận thị
> HPV là nguyên nhân chính gây ung thư cổ tử cung. Tiêm sớm trước khi tiếp xúc virus có hiệu quả cao nhất.
? Nồng độ hormone kích thích rụng trứng cao nhất khoảng ngày 13. Với chu kì 28 ngày, trứng rụng khoảng ngày
+ 14
- 1
- 5
- 28
> Hormone của tuyến yên tăng cao gây rụng trứng sau đó khoảng một ngày.
T Một bạn 13 tuổi tin rằng: "Phá thai an toàn nên không cần lo."
+ Phá thai có thể gây chảy máu, nhiễm trùng, thủng tử cung. | Nguy cơ cao hơn khi làm ở nơi không đảm bảo.
- Phá thai nhiều lần không ảnh hưởng khả năng sinh con. | Có thể gây dính, tắc ống dẫn trứng, vô sinh.
+ Phá thai để lại tổn thương tâm lí. | Nhiều người bị trầm cảm, lo âu.
- Học sinh có thể tự mua thuốc phá thai về uống. | Rất nguy hiểm, có thể băng huyết, tử vong.
T Xét số liệu một địa phương: năm 2018 có 50 ca mang thai ở tuổi vị thành niên; sau khi đưa giáo dục sức khỏe sinh sản vào trường học, năm 2023 còn 20 ca.
+ Số ca giảm 60%. | (50 − 20) : 50 = 0,6.
+ Giáo dục giới tính có thể góp phần giảm mang thai sớm. | Học sinh hiểu biết sẽ biết cách bảo vệ mình.
- Giáo dục giới tính làm học sinh quan hệ tình dục sớm hơn. | Số liệu không ủng hộ ý này.
- Vì còn 20 ca nên chương trình hoàn toàn thất bại. | Số ca đã giảm nhiều, cần tiếp tục duy trì.
S Ngày đầu của kì kinh cuối là 1/1, thời gian mang thai tính từ ngày đó là 280 ngày. Số tuần mang thai là bao nhiêu?
= 40 | tuần | 280/7
> 280 : 7 = 40 (tuần).
S Một bé sinh ra nặng 3,2 kg, sau 6 tháng nặng gấp 2,25 lần lúc sinh. Cân nặng của bé lúc 6 tháng là bao nhiêu kilôgam?
= 7,2 | kg | 3.2*2.25
> 3,2 · 2,25 = 7,2 (kg).
E Vì sao không nên sinh con quá sớm (dưới 18 tuổi) và cũng không nên sinh quá dày?
> Dưới 18 tuổi, cơ thể mẹ chưa phát triển đầy đủ, xương chậu hẹp, dễ sinh khó, con nhẹ cân; mẹ chưa đủ kiến thức, kinh tế để nuôi con.
> Sinh quá dày làm mẹ chưa kịp hồi phục, dễ thiếu máu, con được chăm sóc ít hơn. Nên cách nhau khoảng 3–5 năm.
E Hãy giải thích vì sao thai nhi được bảo vệ tốt trong tử cung.
> Thai nằm trong túi ối chứa nước ối giúp giảm chấn động, giữ nhiệt độ ổn định. Tử cung có thành cơ dày. Nhau thai cung cấp chất dinh dưỡng, oxygen, kháng thể và mang chất thải đi, ngăn một phần vi khuẩn từ mẹ.
E Một bạn nhắn tin hỏi em: "Mình bị người quen trên mạng rủ gặp riêng và xin ảnh nhạy cảm." Em sẽ tư vấn thế nào?
> Không gửi ảnh, không đi gặp; không xóa tin nhắn mà chụp lại làm bằng chứng rồi chặn tài khoản đó.
> Kể ngay với bố mẹ, thầy cô hoặc gọi 111. Nếu đã lỡ gửi ảnh hoặc bị đe dọa cũng phải báo người lớn, công an, không làm theo yêu cầu của kẻ đó.
> Nhắc bạn đặt tài khoản riêng tư, không kết bạn với người lạ.
""", hinh=dict(ck=ck()))
