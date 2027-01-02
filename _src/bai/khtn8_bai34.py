# KHTN 8 (KNTT) - Bai 34
from khtn8_lib import *
def pn():
    R, B = "#dc2626", "#2563eb"
    g = tron(190, 85, 62, "#e0f2fe", "#0369a1", 3) + duong("M172 26V4M208 26V4", "#0369a1", 3) + chu(190, 66, "phế nang", "#0369a1", 14)
    g += duong("M30 185C90 120 110 170 190 168C270 170 290 120 350 185", "#fecaca", 26) + ten(190, 95, 225, 160, R, 3) + ten(155, 165, 172, 100, B, 3)
    return svg(400, 215, g + chu(224, 112, "O₂", R, 14) + chu(151, 112, "CO₂", B, 14) + ten(40, 205, 105, 205) + chu(165, 210, "máu từ tim tới", s=12) + chu(300, 210, "máu về tim", s=12))
META, KEY, PHIEU, BAI_TAP = doc(34, r"""
TEN Hệ hô hấp ở người | 🫁
IC 👃 | Cấu tạo | Đường dẫn khí và hai lá phổi
IC 🔄 | Chức năng | Thông khí ở phổi, trao đổi khí
IC 🚭 | Bảo vệ hệ hô hấp | Khói thuốc lá, ô nhiễm không khí, bệnh đường hô hấp
IC 🆘 | Hô hấp nhân tạo | Cấp cứu người bị đuối nước, điện giật
PHAN I. Hình thành kiến thức
@ ct | Hoạt động 1. Cấu tạo của hệ hô hấp
de: Ghép đặc điểm, chức năng với cơ quan.
= Có lông mũi, lớp niêm mạc tiết nhầy, mao mạch dày: lọc bụi, làm ẩm, làm ấm không khí => Mũi
= Ngã tư của đường tiêu hóa và đường hô hấp => Họng
= Có nắp đậy khi nuốt, có dây thanh để phát âm => Thanh quản
= Ống dẫn khí gồm các vòng sụn hở phía sau, có lông mao đẩy bụi ra => Khí quản
= Hai ống dẫn khí vào hai lá phổi, chia nhánh nhỏ dần => Phế quản
= Túi khí rất nhỏ trong phổi, bao quanh bởi mao mạch => Phế nang
@ tk | Hoạt động 2. Thông khí ở phổi
de: Đặt tay lên lồng ngực rồi hít vào thật sâu, thở ra từ từ.
a) Khi hít vào, cơ liên sườn ngoài và cơ hoành [[co|dãn]], lồng ngực [[mở rộng|thu hẹp]], không khí đi [[vào phổi|ra ngoài]].
b) Khi thở ra bình thường, các cơ này [[dãn|co]], lồng ngực [[thu hẹp|mở rộng]], không khí đi ra ngoài.
c) Một lần hít vào và một lần thở ra gọi là một [[cử động hô hấp|chu kì tim|vòng tuần hoàn]]. Số lần này trong một phút gọi là [[nhịp hô hấp|nhịp tim|huyết áp]].
@ td | Hoạt động 3. Trao đổi khí ở phổi và tế bào
de: Hình vẽ sự trao đổi khí ở phế nang.{{pn}}
a) Ở phổi, oxygen khuếch tán từ [[phế nang vào máu|máu vào phế nang]], carbon dioxide khuếch tán từ [[máu vào phế nang|phế nang vào máu]].
b) Các khí khuếch tán từ nơi có nồng độ [[cao sang thấp|thấp sang cao]].
c) Ở tế bào, oxygen đi từ [[máu vào tế bào|tế bào vào máu]], carbon dioxide đi từ [[tế bào vào máu|máu vào tế bào]].
d) Tế bào dùng oxygen để giải phóng [[năng lượng|chất khoáng|nước tiểu]] từ chất dinh dưỡng.
@ tl | Hoạt động 4. Tác hại của khói thuốc lá
de: Ghép mỗi chất trong khói thuốc với tác hại chính.
= Carbon monoxide (CO) => Chiếm chỗ oxygen trong hồng cầu, cơ thể thiếu oxygen
= Nicotine => Gây nghiện, làm tim đập nhanh, tăng huyết áp
= Hắc ín (tar) => Làm tê liệt lông mao đường dẫn khí, có thể gây ung thư phổi
PHAN II. Luyện tập
@ b1 | Bài 1. Đường đi của không khí
de: Sắp xếp đúng đường đi của không khí khi hít vào.
Mũi → [[họng|phế quản|phế nang]] → [[thanh quản|phế nang|thực quản]] → [[khí quản|dạ dày|phế nang]] → [[phế quản|thanh quản|thực quản]] → [[phế nang|khí quản|họng]].
@ b2 | Bài 2. So sánh khí hít vào và thở ra
de: Bảng thành phần không khí (theo thể tích).<div class="tkwrap"><table class="tk"><tr><th>Khí</th><th>Hít vào</th><th>Thở ra</th></tr><tr><td>Oxygen</td><td>20,96%</td><td>16,40%</td></tr><tr><td>Carbon dioxide</td><td>0,03%</td><td>4,10%</td></tr><tr><td>Nitrogen</td><td>79,01%</td><td>79,50%</td></tr></table></div>
a) Tỉ lệ oxygen trong khí thở ra [[giảm|tăng]] 20,96 − 16,40 = [[4,56|4,07|5,46]] %.
b) Tỉ lệ carbon dioxide trong khí thở ra [[tăng|giảm]] vì CO₂ từ [[máu|ruột|xương]] khuếch tán vào phế nang.
c) Tỉ lệ nitrogen gần như [[không đổi|giảm mạnh]] vì cơ thể [[không sử dụng|sử dụng rất nhiều]] khí này.
@ b3 | Bài 3. Hô hấp nhân tạo
de: Nêu các bước sơ cứu một người vừa được vớt lên từ dưới nước, bất tỉnh và ngừng thở (có người lớn hỗ trợ).
mau: 1. Gọi người giúp và gọi 115. Đặt nạn nhân nằm ngửa trên nền cứng, khô, thoáng.
mau: 2. Ngửa đầu, nâng cằm, lấy hết bùn đất, dị vật trong miệng để đường thở thông thoáng.
mau: 3. Bịt mũi nạn nhân, áp kín miệng, thổi ngạt 2 lần, mỗi lần khoảng 1 giây, thấy lồng ngực phồng lên.
mau: 4. Nếu không có mạch, ép tim ngoài lồng ngực 30 lần (100–120 lần/phút) rồi thổi ngạt 2 lần, lặp lại tới khi nạn nhân thở lại hoặc nhân viên y tế đến.
mau: Không dốc ngược nạn nhân vì làm chậm việc cấp cứu.
PHAN III. Vận dụng
@ vd | Bài 4. Tuyên truyền phòng chống thuốc lá
de: Viết một thông điệp ngắn (3–5 câu) gửi các bạn cùng lớp về tác hại của thuốc lá, kể cả thuốc lá điện tử, và cách từ chối khi bị rủ rê.
mau: Ví dụ: "Mỗi điếu thuốc chứa hàng nghìn chất, nhiều chất gây ung thư. Thuốc lá điện tử cũng có nicotine gây nghiện, hại phổi và não của tuổi đang lớn. Người hít khói thuốc bên cạnh cũng bị hại. Khi bị rủ, mình nói rõ: Cảm ơn, mình không hút, rồi đi chỗ khác và báo thầy cô nếu bị ép."
=== cb | Bài tập cơ bản | Cơ bản | 35
? Hệ hô hấp gồm
+ đường dẫn khí và hai lá phổi
- tim và hai lá phổi
- miệng, thực quản, dạ dày
- khí quản và thực quản
> Đường dẫn khí gồm mũi, họng, thanh quản, khí quản, phế quản.
? Nơi trao đổi khí giữa cơ thể và môi trường là
+ phế nang
- khí quản
- phế quản
- mũi
> Phế nang có thành mỏng, mao mạch dày đặc bao quanh.
? Cơ quan nào có dây thanh giúp phát ra âm thanh?
+ Thanh quản
- Khí quản
- Phế quản
- Họng
> Luồng khí đi qua làm dây thanh rung, tạo ra âm thanh.
? Không khí qua mũi <b>không</b> được
+ tăng thêm oxygen
- làm ấm
- làm ẩm
- lọc bớt bụi
> Mũi có mao mạch sưởi ấm, niêm mạc làm ẩm, lông và chất nhầy giữ bụi. Mũi không tạo ra oxygen.
? Khi hít vào, cơ hoành
+ co và hạ xuống
- dãn và nâng lên
- không hoạt động
- co và nâng lên
> Cơ hoành co làm khoang ngực rộng ra theo chiều trên xuống.
? Khí khuếch tán từ máu vào phế nang là
+ carbon dioxide
- oxygen
- nitrogen
- carbon monoxide
> Nồng độ CO₂ trong máu đến phổi cao hơn trong phế nang.
? Các khí trao đổi ở phổi theo cơ chế
+ khuếch tán từ nơi nồng độ cao sang nơi nồng độ thấp
- được tim bơm từ máu vào phổi
- được cơ hoành đẩy từng phân tử
- hòa tan trong nước tiểu
> Khí tự đi từ nơi nồng độ cao sang nơi nồng độ thấp qua thành phế nang, mao mạch.
? Nhịp hô hấp là số cử động hô hấp trong
+ một phút
- một giờ
- một giây
- một ngày
> Ở người trưởng thành lúc nghỉ, nhịp hô hấp khoảng 12–20 lần/phút.
? Chất gây nghiện trong thuốc lá là
+ nicotine
- hắc ín
- carbon dioxide
- hơi nước
> Nicotine tác động lên hệ thần kinh gây nghiện.
? Khí CO trong khói thuốc lá, khói than tổ ong nguy hiểm vì
+ kết hợp chặt với hemoglobin, ngăn vận chuyển oxygen
- làm phổi to ra
- biến máu thành nước
- làm tăng lượng oxygen trong máu
> Hồng cầu gắn CO thì không chở được oxygen, cơ thể bị ngạt.
? Bệnh nào là bệnh của đường hô hấp?
+ Viêm phế quản
- Viêm loét dạ dày
- Sỏi thận
- Loãng xương
> Viêm phế quản làm đường dẫn khí sưng, tiết nhiều dịch, gây ho.
? Biện pháp nào giúp bảo vệ hệ hô hấp?
+ Đeo khẩu trang khi ra đường nhiều bụi
- Đốt rác trong sân nhà
- Để than tổ ong trong phòng kín
- Thở bằng miệng thường xuyên
> Khẩu trang ngăn bớt bụi. Đốt rác, đốt than sinh khí độc.
? Nắp thanh quản có vai trò
+ đậy đường hô hấp khi nuốt thức ăn
- lọc bụi
- trao đổi khí
- làm ấm không khí
> Nhờ vậy thức ăn đi vào thực quản, không lọt vào khí quản.
? Phổi người lớn có khoảng vài trăm triệu phế nang. Điều này giúp
+ tăng diện tích trao đổi khí
- phổi nặng hơn
- lọc bụi tốt hơn
- phát âm rõ hơn
> Diện tích bề mặt trao đổi khí lớn nên lấy được nhiều oxygen.
? Bệnh lao phổi lây chủ yếu qua
+ không khí khi người bệnh ho, hắt hơi
- muỗi đốt
- dùng chung sách vở
- thức ăn nấu chín
> Vi khuẩn lao có trong giọt bắn li ti. Người bệnh cần đeo khẩu trang và điều trị đủ thời gian.
? Khi chạy, nhịp thở tăng nhằm
+ lấy thêm oxygen và thải nhanh carbon dioxide
- giữ ấm cho phổi
- làm chậm nhịp tim
- giảm nhu cầu năng lượng
> Cơ hoạt động mạnh cần nhiều oxygen và tạo ra nhiều CO₂.
T Xét sự trao đổi khí ở phế nang.{{pn}}
+ Máu rời phổi về tim giàu oxygen. | Oxygen đã khuếch tán từ phế nang vào máu.
- Máu tới phổi có nồng độ CO₂ thấp hơn trong phế nang. | Cao hơn nên CO₂ mới khuếch tán từ máu vào phế nang.
+ Thành phế nang và mao mạch rất mỏng. | Giúp khí khuếch tán nhanh.
- Nitrogen được máu hấp thụ nhiều nhất. | Cơ thể không sử dụng khí nitrogen.
T Xét cử động hô hấp.
+ Khi hít vào, thể tích lồng ngực tăng. | Cơ liên sườn ngoài và cơ hoành co.
- Phổi tự co bóp để hút khí vào. | Phổi không có cơ để tự co bóp, phổi nở theo lồng ngực.
+ Thở sâu và giảm nhịp thở làm tăng hiệu quả hô hấp. | Lượng khí mới vào tới phế nang nhiều hơn.
- Khi ngủ, cơ thể ngừng hô hấp. | Hô hấp diễn ra liên tục, khi ngủ nhịp thở chỉ chậm lại.
T Xét việc đốt than sưởi ấm trong phòng kín.
+ Có thể sinh ra khí carbon monoxide. | Do thiếu oxygen, than cháy không hoàn toàn.
- Khí CO có mùi hắc nên dễ phát hiện. | CO không màu, không mùi nên rất nguy hiểm.
+ Người ngạt khí cần được đưa ra nơi thoáng khí ngay. | Để ngừng hít khí độc và có đủ oxygen.
- Chỉ cần ngủ xa bếp than là an toàn. | Khí CO lan khắp phòng kín.
E Nêu đặc điểm của đường dẫn khí giúp làm sạch, làm ấm, làm ẩm không khí.
> Làm sạch: lông mũi cản bụi lớn; chất nhầy giữ bụi nhỏ; lông mao ở khí quản, phế quản quét bụi ra ngoài.
> Làm ấm: lớp mao mạch dày dưới niêm mạc mũi. Làm ẩm: niêm mạc tiết chất nhầy.
E Nêu tác hại của thuốc lá đối với hệ hô hấp và tuần hoàn.
> Hắc ín làm hỏng lông mao, gây ho, viêm phế quản, ung thư phổi. CO làm giảm khả năng vận chuyển oxygen. Nicotine gây nghiện, tăng nhịp tim, tăng huyết áp, hẹp mạch máu.
E Kể năm việc em làm để bảo vệ hệ hô hấp của mình và người thân.
> Không hút thuốc và vận động người thân không hút; đeo khẩu trang nơi nhiều bụi; trồng cây xanh, không đốt rác; giữ nhà cửa sạch, thoáng; tập thể dục, tập thở sâu, tiêm vaccine cúm.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Bạn Tâm có nhịp thở 18 lần/phút, mỗi lần hít vào 400 ml, trong đó 150 ml nằm ở đường dẫn khí. Lượng khí tới phế nang mỗi phút là
+ 4 500 ml
- 7 200 ml
- 2 700 ml
- 9 900 ml
> Mỗi lần có 400 − 150 = 250 (ml) tới phế nang. Mỗi phút: 18 · 250 = 4 500 (ml).
? Một bạn tập thở sâu: 12 lần/phút, mỗi lần 600 ml, 150 ml nằm ở đường dẫn khí. Lượng khí tới phế nang mỗi phút là
+ 5 400 ml
- 7 200 ml
- 1 800 ml
- 4 500 ml
> 12 · (600 − 150) = 5 400 (ml), nhiều hơn khi thở nông 18 lần/phút, mỗi lần 400 ml (chỉ 4 500 ml).
? Thở vào nước vôi trong thấy nước vôi vẩn đục. Thí nghiệm chứng tỏ khí thở ra có
+ carbon dioxide
- oxygen
- nitrogen
- hơi nước
> Carbon dioxide phản ứng với nước vôi trong tạo chất không tan màu trắng.
? Người bị hen suyễn khó thở chủ yếu vì
+ phế quản bị co thắt, hẹp lại
- phế nang quá nhiều
- mũi không có lông
- cơ hoành biến mất
> Lòng phế quản hẹp và nhiều dịch nhầy làm không khí khó ra vào.
? Không nên trồng nhiều cây xanh trong phòng ngủ đóng kín ban đêm vì
+ cây hô hấp lấy oxygen và thải carbon dioxide
- cây thải nhiều oxygen làm khó ngủ
- cây hút hết hơi nước
- cây tỏa nhiệt rất lớn
> Ban đêm cây không quang hợp, chỉ hô hấp nên cạnh tranh oxygen với người.
? Khi thấy người bị điện giật ngừng thở, việc phải làm trước khi hô hấp nhân tạo là
+ ngắt nguồn điện
- thổi ngạt ngay
- đổ nước vào mặt
- bế nạn nhân chạy đi
> Nếu chưa ngắt điện, người cứu cũng bị điện giật.
? Mỗi phút một người hít vào 8 lít không khí, oxygen chiếm khoảng 21% và khí thở ra còn 16% oxygen (coi thể tích khí thở ra bằng hít vào). Lượng oxygen cơ thể dùng mỗi phút khoảng
+ 0,4 lít
- 1,68 lít
- 1,28 lít
- 4 lít
> 8 · (21 − 16) : 100 = 0,4 (lít).
? Một bạn đeo cùng một khẩu trang y tế suốt năm ngày. Việc này
+ không tốt vì khẩu trang bẩn, giảm khả năng lọc và chứa vi khuẩn
- tốt vì tiết kiệm
- tốt vì khẩu trang càng dùng lâu càng lọc tốt
- không ảnh hưởng gì
> Khẩu trang y tế nên thay mỗi ngày hoặc khi bị ẩm, bẩn.
? Một người hút 10 điếu thuốc mỗi ngày, mỗi bao 20 điếu giá 25 000 đồng. Trong 30 ngày người đó tốn
+ 375 000 đồng
- 750 000 đồng
- 250 000 đồng
- 37 500 đồng
> Số điếu: 10 · 30 = 300. Số bao: 300 : 20 = 15. Số tiền: 15 · 25 000 = 375 000 (đồng).
T Bảng nồng độ bụi mịn PM2.5 trung bình: nơi A 12 µg/m³; nơi B 55 µg/m³; nơi C 130 µg/m³. Mức khuyến cáo an toàn trong ngày là không quá 50 µg/m³.
+ Chỉ nơi A đạt mức an toàn. | 12 nhỏ hơn 50; 55 và 130 đều vượt.
+ Ở nơi C, người già và trẻ em nên hạn chế ra ngoài. | Nồng độ gấp 130 : 50 = 2,6 lần mức khuyến cáo.
- Khẩu trang vải mỏng lọc được hết bụi mịn. | Bụi PM2.5 rất nhỏ, cần khẩu trang chuyên dụng (N95).
- Bụi mịn chỉ nằm lại ở mũi. | Bụi mịn đi sâu vào phế nang, có thể vào máu.
T Xét việc cấp cứu người đuối nước, ngừng thở.
+ Cần khai thông đường thở trước khi thổi ngạt. | Có dị vật thì khí không vào được phổi.
+ Khi thổi ngạt phải bịt mũi nạn nhân. | Để khí không thoát ra qua mũi.
- Nên vác ngược nạn nhân chạy để nước chảy ra. | Việc này mất thời gian vàng cấp cứu, không có tác dụng.
- Chỉ nhân viên y tế mới được gọi 115. | Ai phát hiện cũng cần gọi ngay.
S Nhịp thở của một học sinh là 20 lần/phút, mỗi lần hít vào 0,4 lít. Trong 1 giờ học sinh đó hít vào bao nhiêu lít không khí?
= 480 | lít | 20*0.4*60
> Mỗi phút: 20 · 0,4 = 8 (lít). Mỗi giờ: 8 · 60 = 480 (lít).
E Vì sao luyện tập thể thao đều đặn từ nhỏ giúp hô hấp hiệu quả hơn?
> Luyện tập làm cơ hô hấp khỏe, lồng ngực phát triển, phổi chứa được nhiều khí hơn. Mỗi lần thở lấy được nhiều khí tới phế nang nên nhịp thở giảm mà vẫn đủ oxygen. Khung xương sườn phát triển mạnh ở tuổi đang lớn nên cần tập từ sớm.
E Nhà bạn Yến ở cạnh xưởng gỗ, bố hút thuốc trong nhà, em gái hay ho. Hãy phân tích nguyên nhân và đề xuất biện pháp.
> Bụi gỗ và khói thuốc kích thích đường hô hấp, làm hại lông mao, dễ viêm phế quản. Trẻ nhỏ hít khói thuốc thụ động cũng bị hại như người hút.
> Biện pháp: bố không hút thuốc, ít nhất không hút trong nhà; đóng cửa phía xưởng, trồng cây, lau nhà bằng khăn ẩm; đề nghị xưởng lắp quạt hút bụi; đưa em đi khám.
E So sánh sự trao đổi khí ở phổi và ở tế bào.
> Giống nhau: các khí đều khuếch tán từ nơi nồng độ cao sang nơi nồng độ thấp qua thành mao mạch.
> Khác nhau: ở phổi, O₂ từ phế nang vào máu, CO₂ từ máu vào phế nang; ở tế bào, O₂ từ máu vào tế bào, CO₂ từ tế bào vào máu.
""", hinh=dict(pn=pn()))
