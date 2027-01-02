from thpt import bai
B = bai("sinh10", 25, "Một số bệnh do virus và các thành tựu nghiên cứu ứng dụng virus", "💉", """
🤒 | Cơ chế gây bệnh | Phá hủy tế bào, gây đột biến, độc tố
🎗️ | HIV/AIDS và cúm | Cấu tạo, lây truyền, phòng tránh
🍅 | Bệnh ở thực vật | Triệu chứng, cách lây lan
💉 | Ứng dụng | Vaccine, thuốc trừ sâu, vector chuyển gene
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cơ chế gây bệnh và sự phát sinh chủng mới
: a) Virus nhân lên theo chu kì sinh tan gây bệnh do [[phá hủy tế bào và mô|cung cấp năng lượng cho tế bào|làm tế bào ngừng hấp thụ nước]].
: b) Virus viêm gan B, HPV tích hợp vào hệ gene tế bào chủ có thể gây [[ung thư|cận thị|sâu răng]].
: c) Virus [[RNA|DNA]] thường dễ phát sinh biến thể mới hơn vì enzyme sao chép ít có khả năng [[sửa sai|phân giải protein|tạo năng lượng]].
: d) Hai chủng virus cùng xâm nhập một tế bào có thể trao đổi vật chất di truyền, gọi là [[tái tổ hợp|biệt hóa|phân đôi]].
! vì có nhiều biến thể nên phải theo dõi dịch và cập nhật vaccine thường xuyên.
@ Hoạt động 2. HIV và hội chứng AIDS
: a) Vật chất di truyền của HIV là [[hai phân tử RNA|một phân tử DNA mạch kép|bảy đoạn DNA]].
: b) HIV tấn công chủ yếu vào [[tế bào lympho T4 (CD4) và đại thực bào|hồng cầu|tế bào thần kinh]].
: c) Enzyme [[phiên mã ngược|amylase|lipase]] tổng hợp DNA từ RNA của HIV, sau đó DNA được [[tích hợp vào DNA tế bào chủ|thải ra ngoài tế bào|biến thành protein]].
: d) Người nhiễm HIV giai đoạn cuối thường chết vì [[bệnh cơ hội|thiếu hồng cầu|suy tim bẩm sinh]].
@ Hoạt động 3. Con đường lây truyền
% Lây HIV | Không lây HIV
* Dùng chung bơm kim tiêm :: Lây HIV
* Ăn cơm chung mâm :: Không lây HIV
* Mẹ nhiễm truyền sang con khi mang thai, sinh, cho bú :: Lây HIV
* Bắt tay, ôm nhau :: Không lây HIV
* Quan hệ tình dục không an toàn :: Lây HIV
* Muỗi đốt :: Không lây HIV
! không kì thị người nhiễm HIV; họ vẫn học tập, làm việc bình thường.
@ Hoạt động 4. Virus cúm A
: a) Hệ gene của virus cúm A gồm nhiều đoạn [[RNA ngắn|DNA ngắn|protein ngắn]].
: b) Gai [[H (hemagglutinin)|N (neuraminidase)]] giúp virus bám vào tế bào niêm mạc đường hô hấp.
: c) Gai [[N (neuraminidase)|H (hemagglutinin)]] là enzyme giúp virus mới thoát khỏi tế bào chủ.
: d) Kí hiệu H5N1 cho biết [[loại gai H và N của chủng virus|số người mắc bệnh|năm phát hiện virus]].
@ Hoạt động 5. Ứng dụng của virus
% Sản xuất vaccine | Thuốc trừ sâu sinh học | Vector chuyển gene
* Dùng virus đã làm yếu để kích thích cơ thể tạo kháng thể :: Sản xuất vaccine
* Chế phẩm chứa virus NPV diệt sâu khoang :: Thuốc trừ sâu sinh học
* Virus mang gene lành vào tế bào người bệnh :: Vector chuyển gene
@@ II. Luyện tập
@ Bài 1. Ghép bệnh với cách phòng chủ yếu
% Diệt muỗi, lăng quăng | Đeo khẩu trang, tiêm vaccine cúm hằng năm | Không dùng chung kim tiêm, quan hệ tình dục an toàn | Tiêm phòng cho chó, mèo
* Sốt xuất huyết :: Diệt muỗi, lăng quăng
* Cúm A :: Đeo khẩu trang, tiêm vaccine cúm hằng năm
* HIV/AIDS :: Không dùng chung kim tiêm, quan hệ tình dục an toàn
* Bệnh dại :: Tiêm phòng cho chó, mèo
@ Bài 2. Bệnh virus ở thực vật
: a) Triệu chứng thường gặp là [[lá đốm vàng, xoăn lá, cây còi cọc|rụng hết rễ trong một ngày|lá to và xanh hơn bình thường]].
: b) Virus truyền từ cây mẹ sang cây con qua hạt, cành giâm là truyền theo [[hàng dọc|hàng ngang]].
: c) Virus truyền từ cây này sang cây khác nhờ côn trùng là truyền theo [[hàng ngang|hàng dọc]].
: d) Hiện nay [[chưa có thuốc đặc trị|có thuốc kháng sinh đặc trị]] bệnh virus ở cây, nên biện pháp chính là phòng bệnh.
@w Bài 3. Vì sao phải tiêm vaccine cúm hằng năm?
Trả lời ngắn gọn.
> Virus cúm có hệ gene RNA nhiều đoạn, hay đột biến và tái tổ hợp nên gai H, N thay đổi; kháng thể của năm trước có thể không nhận ra chủng mới. Lượng kháng thể cũng giảm dần theo thời gian. Vì vậy cần tiêm lại với vaccine cập nhật.
@@ III. Vận dụng
@w Bài 4. Xử lí tình huống
Lớp em có một bạn nhiễm HIV từ mẹ. Một số bạn xa lánh. Em sẽ làm gì? Dùng kiến thức sinh học để giải thích.
> HIV chỉ lây qua máu, quan hệ tình dục, từ mẹ sang con; không lây khi học chung, ăn chung, bắt tay, dùng chung nhà vệ sinh. Em sẽ chơi, giúp đỡ bạn bình thường, giải thích cho các bạn khác hiểu, giữ bí mật thông tin của bạn. Khi có vết thương chảy máu thì mọi người đều cần dùng găng tay xử lí.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? HIV là virus gây ra
= hội chứng suy giảm miễn dịch mắc phải ở người
- bệnh viêm gan
- bệnh sốt xuất huyết
- bệnh bại liệt
> Gọi tắt là AIDS.
? HIV tấn công chủ yếu vào tế bào nào?
= Lympho T4 và đại thực bào
- Hồng cầu
- Tế bào gan
- Tế bào biểu bì da
> Làm hệ miễn dịch suy giảm.
? HIV KHÔNG lây truyền qua con đường nào sau đây?
= Ăn uống chung, bắt tay
- Dùng chung bơm kim tiêm
- Quan hệ tình dục không an toàn
- Từ mẹ sang con
> Cần sống hòa đồng với người nhiễm HIV.
? Giai đoạn sơ nhiễm (cửa sổ) của HIV kéo dài khoảng
= 2 tuần đến 3 tháng
- 1 đến 10 năm
- 1 đến 2 ngày
- suốt đời
> Giai đoạn này thường không có triệu chứng rõ hoặc giống cúm nhẹ.
? Bệnh cúm lây truyền chủ yếu qua
= đường hô hấp
- đường máu
- muỗi đốt
- vết chó cắn
> Giọt bắn khi ho, hắt hơi mang virus.
? Chức năng của gai H ở virus cúm là
= giúp virus bám vào tế bào chủ
- giúp virus thoát ra khỏi tế bào chủ
- tổng hợp RNA của virus
- tạo năng lượng cho virus
> H nhận biết thụ thể ở tế bào niêm mạc đường hô hấp.
? Virus RNA dễ phát sinh biến thể vì
= enzyme sao chép RNA hay sai sót và ít sửa sai
- RNA bền vững hơn DNA rất nhiều
- RNA không mang thông tin di truyền
- virus RNA có nhân tế bào
> Tần số đột biến cao tạo nhiều chủng mới.
? Bệnh nào sau đây do virus gây ra?
= Sốt xuất huyết
- Lao phổi
- Tả
- Hắc lào
> Lao, tả do vi khuẩn; hắc lào do nấm.
? Vật trung gian truyền bệnh sốt xuất huyết là
= muỗi vằn
- ruồi nhà
- chuột
- bọ chét
> Muỗi Aedes đốt người bệnh rồi truyền cho người lành.
? Virus nào sau đây liên quan tới ung thư cổ tử cung?
= HPV
- HIV
- virus cúm A
- virus dại
> Có vaccine HPV để phòng bệnh.
? Vaccine có tác dụng
= kích thích cơ thể tạo kháng thể và ghi nhớ miễn dịch
- tiêu diệt ngay virus đang có trong máu
- thay thế hoàn toàn hệ miễn dịch
- cung cấp vitamin cho cơ thể
> Khi gặp virus thật, cơ thể đáp ứng nhanh và mạnh.
? Triệu chứng thường gặp ở cây bị bệnh do virus là
= lá có đốm vàng hoặc xoăn, cây còi cọc
- rễ dài và phát triển rất mạnh
- cây ra hoa sớm và nhiều quả hơn
- lá dày và xanh đậm hơn
> Ví dụ bệnh khảm thuốc lá, xoăn lá cà chua.
? Cách phòng bệnh virus ở cây trồng KHÔNG hợp lí là
= phun thuốc kháng sinh cho cây bị bệnh
- chọn giống sạch bệnh
- tiêu diệt côn trùng truyền bệnh
- nhổ bỏ, tiêu hủy cây bệnh
> Kháng sinh không có tác dụng với virus.
? Chế phẩm virus NPV được dùng để
= diệt sâu hại cây trồng
- chữa bệnh cúm ở người
- kích thích cây ra rễ
- diệt nấm mốc trong nhà
> Virus chỉ gây bệnh cho một số loài côn trùng.
? Virus được dùng làm vector chuyển gene vì
= có khả năng đưa vật chất di truyền vào tế bào chủ
- có kích thước lớn, dễ quan sát
- có ribosome để tổng hợp protein
- luôn phá vỡ tế bào chủ
> Trước khi dùng phải loại bỏ gene gây hại của virus.
?ds Xét các giai đoạn nhiễm HIV.
+ Ở giai đoạn không triệu chứng, người nhiễm vẫn có thể lây HIV cho người khác. > Virus vẫn có trong máu và dịch cơ thể.
- Xét nghiệm âm tính sau 3 ngày có nguy cơ chứng tỏ chắc chắn không nhiễm. > Có giai đoạn cửa sổ nên cần xét nghiệm lại.
+ Giai đoạn cuối có nhiều bệnh cơ hội. > Số tế bào T4 giảm rất thấp.
- Người nhiễm HIV không thể sống quá 1 năm. > Giai đoạn không triệu chứng kéo dài 1 đến 10 năm; dùng thuốc ARV giúp sống lâu, khỏe.
?ds Xét bệnh cúm.
+ Có thể phòng cúm bằng tiêm vaccine. > Nên tiêm nhắc hằng năm.
- Uống kháng sinh ngay khi bị cúm sẽ diệt được virus cúm. > Kháng sinh chỉ diệt vi khuẩn.
+ Một số chủng cúm gia cầm có thể lây sang người. > Ví dụ H5N1.
+ Che miệng khi ho giúp giảm lây bệnh. > Giảm giọt bắn mang virus.
?ds Xét thuốc trừ sâu sinh học từ virus.
+ Có tính đặc hiệu với loài sâu hại. > Ít ảnh hưởng đến thiên địch.
- Để lại nhiều dư lượng độc trong rau quả. > Ít tồn dư, an toàn với người.
+ Được sản xuất bằng cách nhân nuôi virus trong côn trùng hoặc tế bào côn trùng. > Virus cần tế bào sống.
- Tác dụng diệt sâu luôn nhanh hơn thuốc hóa học. > Thường chậm hơn, cần vài ngày.
?tl Trình bày ba con đường lây truyền HIV và biện pháp phòng tránh tương ứng.
> Đường máu: không dùng chung kim tiêm, dụng cụ xăm, dao cạo; truyền máu an toàn. Đường tình dục: chung thủy, dùng bao cao su. Mẹ sang con: xét nghiệm khi mang thai, uống thuốc ARV theo chỉ định, tư vấn khi sinh và nuôi con.
?tl Nêu ba ứng dụng của virus trong thực tiễn, mỗi ứng dụng một ví dụ.
> Sản xuất vaccine: vaccine viêm não Nhật Bản, viêm gan B. Thuốc trừ sâu sinh học: chế phẩm NPV diệt sâu khoang. Vector chuyển gene: virus mang gene lành trong liệu pháp gene hoặc tạo giống biến đổi gene.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Thứ tự đúng trong chu trình nhân lên của HIV là
= bám thụ thể → phiên mã ngược → tích hợp DNA → phiên mã, dịch mã → lắp ráp, giải phóng
- phiên mã ngược → bám thụ thể → tích hợp DNA → lắp ráp, giải phóng → phiên mã, dịch mã
- bám thụ thể → tích hợp DNA → phiên mã ngược → lắp ráp, giải phóng → phiên mã, dịch mã
- bám thụ thể → phiên mã, dịch mã → phiên mã ngược → tích hợp DNA → lắp ráp, giải phóng
> Phải có DNA từ phiên mã ngược mới tích hợp được vào hệ gene tế bào chủ.
? Thuốc ức chế integrase (enzyme tích hợp) của HIV có tác dụng
= ngăn DNA của virus gắn vào DNA của tế bào chủ
- ngăn virus bám vào tế bào T4
- ngăn tổng hợp DNA từ RNA của virus
- tiêu diệt tế bào T4 đã nhiễm virus
> Không tích hợp được thì virus không tạo được thế hệ mới.
? Vì sao người nhiễm HIV giai đoạn cuối dễ mắc lao, viêm phổi, nấm miệng?
= Số tế bào T4 giảm mạnh làm hệ miễn dịch suy yếu
- HIV biến đổi thành vi khuẩn lao và nấm
- HIV tiết độc tố phá hủy phổi và miệng
- Thuốc ARV làm vi khuẩn phát triển
> Các bệnh này gọi là bệnh cơ hội.
? Hai chủng cúm H1N1 và H5N2 cùng nhiễm vào một tế bào lợn. Chủng mới có thể xuất hiện do tái tổ hợp là
= H5N1
- H3N2
- H7N9
- H2N3
> Chủng mới mang tổ hợp các đoạn RNA của hai chủng ban đầu: H5N1 hoặc H1N2.
? Thuốc ức chế neuraminidase (gai N) có tác dụng
= ngăn virus cúm mới thoát ra khỏi tế bào đã nhiễm
- ngăn virus cúm bám vào tế bào niêm mạc
- kích thích cơ thể tạo kháng thể
- diệt vi khuẩn gây viêm phổi
> Hiệu quả nhất khi dùng trong 48 giờ đầu.
? Để tạo giống khoai tây sạch virus, người ta nuôi cấy
= mô phân sinh ngọn của cây
- mô lá già của cây bệnh
- hạt phấn của cây bệnh
- củ có vết đốm
> Virus ít có ở đỉnh sinh trưởng do chưa có mạch dẫn và tế bào phân chia nhanh.
? Bệnh bại liệt để lại di chứng lâu dài còn cảm lạnh thì không vì
= virus bại liệt phá hủy tế bào thần kinh khó tái sinh
- virus bại liệt có kích thước lớn hơn
- virus cảm lạnh không xâm nhập tế bào
- virus cảm lạnh là vi khuẩn
> Tế bào niêm mạc mũi tái tạo nhanh nên khỏi bệnh không để lại di chứng.
? Ở Việt Nam, vaccine nào được tiêm cho trẻ ngay trong 24 giờ đầu sau sinh để phòng bệnh do virus?
= Viêm gan B
- Sởi
- Viêm não Nhật Bản
- HPV
> Giúp ngăn lây truyền viêm gan B từ mẹ sang con.
? Sốt khi nhiễm virus là phản ứng có lợi ở mức vừa phải vì
= nhiệt độ cao kìm hãm virus và tăng hoạt động của hệ miễn dịch
- nhiệt độ cao giúp virus nhân lên nhanh hơn
- sốt làm cơ thể mất nước và thải virus
- sốt là dấu hiệu cơ thể đã khỏi bệnh
> Sốt quá cao (trên 39 °C) gây nguy hiểm nên phải hạ sốt.
? Virus khảm cà chua có thể lây khi người làm vườn bấm ngọn nhiều cây liên tiếp. Biện pháp phù hợp là
= khử trùng kéo sau khi cắt mỗi cây
- tưới thêm nước sau khi bấm ngọn
- bón thêm phân đạm cho cây bệnh
- phun kháng sinh lên vết cắt
> Virus theo nhựa cây trên lưỡi kéo sang cây khác.
? Vì sao hiện chưa có vaccine phòng HIV hiệu quả?
= HIV biến đổi nhanh và tấn công chính hệ miễn dịch
- HIV không có vật chất di truyền
- HIV chỉ gây bệnh cho động vật
- HIV là vi khuẩn nên không làm vaccine được
> Kháng nguyên thay đổi liên tục, kháng thể khó nhận ra.
? Khi bị chó dại cắn, người bệnh phải tiêm vaccine càng sớm càng tốt vì
= cần tạo kháng thể trước khi virus tới hệ thần kinh trung ương
- vaccine có tác dụng làm lành vết cắn
- vaccine là kháng sinh diệt virus dại
- virus dại chỉ sống được 1 giờ trong cơ thể
> Khi đã phát bệnh dại, hầu như 100% tử vong.
? Điều trị người nhiễm HIV cần phối hợp nhiều loại thuốc vì
= HIV dễ đột biến, dùng một loại thuốc dễ xuất hiện chủng kháng thuốc
- mỗi loại thuốc chữa cho một người khác nhau
- một loại thuốc không thể vào được máu
- các thuốc biến HIV thành vi khuẩn
> Các thuốc tác động vào những giai đoạn nhân lên khác nhau của virus.
? Không nên tiếp xúc, ăn thịt động vật hoang dã vì
= virus từ động vật có thể lây sang người và gây dịch mới
- thịt động vật hoang dã không có protein
- động vật hoang dã không mang mầm bệnh
- virus ở động vật không bao giờ đột biến
> Nhiều dịch bệnh mới nổi có nguồn gốc từ động vật.
?ds Bảng theo dõi một người nhiễm HIV không điều trị (số liệu minh họa).{{bang("Thời gian | 0 | 6 tuần | 3 năm | 8 năm | 10 năm;;Số tế bào T4/mm³ | 1 000 | 600 | 500 | 200 | 50;;Lượng virus | 0 | Cao | Thấp | Tăng | Rất cao")}}
+ Số tế bào T4 giảm dần theo thời gian. > Từ 1 000 còn 50.
+ Ở năm thứ 10, người này dễ mắc bệnh cơ hội. > T4 quá thấp.
- Ở năm thứ 3, người này không còn virus trong cơ thể. > Virus vẫn tồn tại ở mức thấp.
- Uống ARV ở năm thứ 1 không có lợi ích gì. > Điều trị sớm giữ được T4, giảm lây truyền.
?ds Một vùng nuôi gà phát hiện cúm A/H5N1.
+ Cần tiêu hủy đàn gà bệnh và khử trùng chuồng trại. > Cắt đứt nguồn lây.
- Có thể ăn gà bệnh nếu còn tươi. > Không giết mổ, ăn gà bệnh; giết mổ dễ lây sang người.
+ Người chăn nuôi cần đeo khẩu trang, găng tay. > Tránh tiếp xúc dịch tiết mang virus.
+ Cần báo ngay cho cơ quan thú y. > Để khoanh vùng, dập dịch.
?so Về lí thuyết, 16 loại gai H và 9 loại gai N có thể tạo ra tối đa bao nhiêu kiểu tổ hợp HxNy? | 144 | kiểu
> 16 · 9 = 144.
?so Mỗi tế bào T4 nhiễm HIV giải phóng 250 virus. Cần ít nhất bao nhiêu tế bào để tạo ra 10 000 virus? | 40 | tế bào
> 10 000 : 250 = 40.
?so Một bệnh virus có mỗi người bệnh lây cho 3 người sau 5 ngày. Bắt đầu từ 1 người, số ca mắc MỚI ở thế hệ lây thứ 4 là bao nhiêu? | 81 | người
> 3⁴ = 81.
?tl So sánh virus cúm A và HIV về vật chất di truyền, tế bào đích, đường lây, chu kì nhân lên.
> Giống: virus RNA, có vỏ ngoài với gai glycoprotein, dễ biến đổi.<br>Khác: cúm A có nhiều đoạn RNA, tấn công tế bào niêm mạc đường hô hấp, lây qua giọt bắn, tiếp xúc, chỉ theo chu kì sinh tan. HIV có hai phân tử RNA giống nhau, có phiên mã ngược, tích hợp vào DNA tế bào T4, lây qua máu, tình dục, mẹ sang con.
?tl Vì sao nói phòng bệnh là biện pháp quan trọng nhất đối với bệnh do virus?
> Virus kí sinh trong tế bào nên thuốc diệt virus dễ ảnh hưởng tế bào người; kháng sinh không có tác dụng; nhiều bệnh chưa có thuốc đặc trị; virus biến đổi nhanh. Trong khi đó vaccine, vệ sinh, cắt đường lây, diệt vật trung gian đơn giản, rẻ và hiệu quả.
?tl So sánh quá trình nhân lên của HIV và virus cúm trong tế bào chủ.
> Giống: vật chất di truyền là RNA, có vỏ ngoài và gai, gắn đặc hiệu vào thụ thể, qua năm giai đoạn hấp phụ, xâm nhập, tổng hợp, lắp ráp, phóng thích. Khác: HIV xâm nhập tế bào miễn dịch có thụ thể CD4, vỏ ngoài dung hợp với màng, phiên mã ngược RNA thành DNA rồi cài vào DNA tế bào chủ, có thể ở dạng tiềm ẩn lâu. Virus cúm vào tế bào niêm mạc hô hấp nhờ màng tế bào lõm vào (nhập bào), không phiên mã ngược, không cài vào DNA tế bào chủ, gây bệnh nhanh.
# nc | Bài tập vận dụng | Nâng cao | 30
? Vaccine mRNA phòng COVID-19 hoạt động bằng cách
= đưa mRNA mã hóa protein gai vào tế bào để tạo kháng nguyên
- đưa virus sống vào cơ thể để gây bệnh nhẹ
- chèn gene của virus vào DNA của người
- đưa kháng thể có sẵn vào máu
> mRNA bị phân hủy sau thời gian ngắn, không vào nhân và không thay đổi DNA.
? Một người tiêm vaccine cúm H3N2 nhưng vẫn mắc cúm do H1N1. Nguyên nhân là
= kháng thể chống H3N2 không nhận ra kháng nguyên của H1N1
- vaccine làm suy giảm hệ miễn dịch
- virus trong vaccine đã biến thành H1N1
- người này không có tế bào bạch cầu
> Kháng thể có tính đặc hiệu với kháng nguyên.
? Trong liệu pháp gene dùng virus làm vector, nguy cơ cần kiểm soát nhất là
= gene chèn vào vị trí gây rối loạn hoạt động của gene khác
- virus làm người bệnh bị nhiễm khuẩn
- virus lấy hết chất dinh dưỡng của người bệnh
- gene lành làm người bệnh cao hơn bình thường
> Chèn nhầm vào gene điều hòa phân bào có thể gây ung thư.
? Ở một ruộng cà chua, bệnh xoăn vàng lá tăng mạnh khi mật độ bọ phấn trắng tăng. Biện pháp nào tác động trực tiếp vào mối quan hệ này?
= Dùng lưới chắn, bẫy dính vàng và thiên địch để giảm bọ phấn
- Bón thêm phân đạm cho lá xanh trở lại
- Tưới nước nhiều hơn vào ban đêm
- Phun thuốc trị nấm định kì mỗi tuần
> Bọ phấn là vật trung gian truyền virus.
? Nếu trong một cộng đồng, tỉ lệ tiêm vaccine sởi đạt trên 95% thì người chưa tiêm (trẻ quá nhỏ) cũng được bảo vệ vì
= virus khó tìm được người dễ nhiễm để lan truyền
- vaccine từ người đã tiêm lây sang người chưa tiêm
- virus sởi bị tiêu diệt hết trong không khí
- người chưa tiêm tự tạo kháng thể khi sống gần người đã tiêm
> Đây là miễn dịch cộng đồng.
?ds Trường học có 1 000 học sinh. Trong mùa cúm, nhóm 600 em đã tiêm vaccine có 30 em mắc, nhóm 400 em chưa tiêm có 100 em mắc.
+ Tỉ lệ mắc ở nhóm đã tiêm là 5%. > 30 : 600 = 5%.
+ Tỉ lệ mắc ở nhóm chưa tiêm cao gấp 5 lần nhóm đã tiêm. > 25% so với 5%.
- Vaccine không có tác dụng vì vẫn có 30 em đã tiêm mắc bệnh. > Vaccine giảm mạnh nguy cơ chứ không bảo vệ tuyệt đối.
+ Hiệu quả bảo vệ của vaccine trong trường hợp này là 80%. > (25% − 5%) : 25% = 80%.
?so Một loại virus RNA có hệ gene 10 000 nucleotide, tần số sai sót khi sao chép là 1/10 000 mỗi nucleotide. Trung bình 500 virus mới mang tổng cộng bao nhiêu đột biến? | 500 | đột biến
> Mỗi lần sao chép trung bình có 10 000 · 1/10 000 = 1 đột biến; 500 virus có khoảng 500 đột biến.
?tl Trên mạng có bài viết "Chỉ cần ăn nhiều tỏi là không cần tiêm vaccine cúm". Em sẽ đánh giá thông tin này như thế nào?
> Kiểm tra nguồn: tác giả, cơ quan y tế, bằng chứng thử nghiệm. Tỏi có thể có chất kháng khuẩn nhẹ nhưng không tạo miễn dịch đặc hiệu với virus cúm. Vaccine kích thích tạo kháng thể và trí nhớ miễn dịch, đã được thử nghiệm lâm sàng. Kết luận: thông tin sai, không chia sẻ; nên theo khuyến cáo của Bộ Y tế.
?tl Giải thích vì sao lợn được gọi là "bình trộn" tạo chủng cúm mới nguy hiểm.
> Tế bào đường hô hấp của lợn có thụ thể cho cả virus cúm người và cúm gia cầm. Khi hai chủng cùng nhiễm một tế bào, các đoạn RNA có thể trao đổi khi lắp ráp, tạo chủng mới mang gai mới mà con người chưa có miễn dịch, lại lây được giữa người với người, dễ thành đại dịch.
""")
