from thpt import bai
B = bai("sinh10", 12, "Truyền tin tế bào", "📡", """
📡 | Truyền tin giữa các tế bào | Khái niệm, tín hiệu, bốn hình thức
📥 | Tiếp nhận | Thụ thể trên màng, trong tế bào chất
🔁 | Truyền tín hiệu | Chuỗi các phân tử hoạt hóa nhau
🎯 | Đáp ứng | Thay đổi hoạt động của tế bào
""", r"""
@@ I. Truyền tin giữa các tế bào
@ Hoạt động 1. Khái niệm
: a) Truyền tin tế bào là quá trình tế bào [[phát ra và tiếp nhận các phân tử tín hiệu|tổng hợp lipid|phân giải glucose]].
: b) Tín hiệu giữa các tế bào chủ yếu là tín hiệu [[hóa học|âm thanh|ánh sáng]], ví dụ amino acid, peptide, protein, hormone, khí NO.
: c) Ở cơ thể đa bào, truyền tin giúp các tế bào [[phối hợp hoạt động thống nhất|hoạt động riêng rẽ|ngừng phân chia]].
@ Hoạt động 2. Bốn hình thức truyền tin ở cơ thể đa bào
% Trực tiếp | Cận tiết | Nội tiết | Qua synapse
* Qua cầu sinh chất ở thực vật, mối nối giữa các tế bào động vật :: Trực tiếp
* Tín hiệu tiết ra tác động lên các tế bào ở gần :: Cận tiết
* Hormone theo máu đến tế bào đích ở xa :: Nội tiết
* Chất dẫn truyền thần kinh từ tế bào thần kinh sang tế bào khác :: Qua synapse
@@ II. Truyền tin trong tế bào
@ Hoạt động 3. Ba giai đoạn
{{so_do("Tiếp nhận tín hiệu > Truyền tín hiệu > Đáp ứng tín hiệu", 130)}}
% Tiếp nhận tín hiệu | Truyền tín hiệu | Đáp ứng tín hiệu
* Phân tử tín hiệu liên kết đặc hiệu với thụ thể :: Tiếp nhận tín hiệu
* Các phân tử trong tế bào hoạt hóa lần lượt nhau :: Truyền tín hiệu
* Tế bào tổng hợp protein, thay đổi hoạt động :: Đáp ứng tín hiệu
@ Hoạt động 4. Hai loại thụ thể
% Thụ thể trên màng | Thụ thể trong tế bào chất
* Tiếp nhận tín hiệu tan trong nước, không qua được màng :: Thụ thể trên màng
* Tiếp nhận tín hiệu tan trong lipid như hormone steroid :: Thụ thể trong tế bào chất
* Insulin (protein) :: Thụ thể trên màng
* Aldosterone (steroid) :: Thụ thể trong tế bào chất
! thụ thể là phân tử protein, liên kết với tín hiệu theo kiểu "chìa khóa – ổ khóa".
@ Hoạt động 5. Đường đi của aldosterone
: a) Aldosterone đi qua màng, liên kết với thụ thể trong [[tế bào chất|ti thể|thành tế bào]].
: b) Phức hợp đi vào [[nhân|lysosome|Golgi]] và hoạt hóa [[gene|enzyme tiêu hóa|ribosome]].
: c) mRNA tạo ra đến [[ribosome|trung thể|không bào]] để tổng hợp protein.
@@ III. Luyện tập và vận dụng
@w Bài 1. Cùng một tín hiệu, đáp ứng khác nhau
Vì sao cùng một hormone nhưng tế bào gan và tế bào cơ tim đáp ứng khác nhau?
> Vì các loại tế bào có thụ thể khác nhau, con đường truyền tín hiệu khác nhau, protein tham gia đáp ứng khác nhau. Do đó cùng tín hiệu có thể gây đáp ứng khác nhau.
@w Bài 2. Tín hiệu có thụ thể trong tế bào chất
Phân tử tín hiệu này phải có đặc tính gì?
> Phải tan được trong lipid (kị nước) hoặc có kích thước nhỏ để đi qua lớp kép phospholipid vào trong tế bào, ví dụ hormone steroid, khí NO.
@w Bài 3. Liên hệ
Vì sao một số người bị tiểu đường dù tuyến tụy vẫn tiết đủ insulin?
> Có thể do thụ thể insulin trên màng tế bào bị hỏng, thiếu hoặc đáp ứng kém. Tế bào không nhận được tín hiệu nên không tăng lấy glucose từ máu, đường huyết vẫn cao.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Truyền tin tế bào là
= sự phát ra và tiếp nhận các phân tử tín hiệu giữa các tế bào
- sự vận chuyển nước qua màng tế bào
- sự phân chia nhân và tế bào chất
- sự tổng hợp glucose từ `CO2`
> Nhờ đó các tế bào phối hợp hoạt động.
? Tín hiệu truyền giữa các tế bào chủ yếu là
= tín hiệu hóa học
- tín hiệu âm thanh
- tín hiệu ánh sáng
- tín hiệu từ trường
> Ví dụ hormone, chất dẫn truyền thần kinh.
? Hormone được tiết vào máu rồi đến tế bào đích ở xa là hình thức truyền tin
= nội tiết
- cận tiết
- trực tiếp
- qua synapse
> Ví dụ insulin từ tuyến tụy đến gan, cơ.
? Tế bào thực vật truyền tin trực tiếp cho nhau qua
= cầu sinh chất
- khe synapse
- mạch máu
- khí khổng
> Cầu sinh chất nối tế bào chất của hai tế bào cạnh nhau.
? Ba giai đoạn truyền tin trong tế bào theo thứ tự là
= tiếp nhận, truyền tín hiệu, đáp ứng
- truyền tín hiệu, tiếp nhận, đáp ứng
- đáp ứng, tiếp nhận, truyền tín hiệu
- tiếp nhận, đáp ứng, truyền tín hiệu
> Tín hiệu phải được thụ thể tiếp nhận trước.
? Thụ thể tế bào có bản chất là
= protein
- lipid
- carbohydrate
- nucleic acid
> Có cấu trúc không gian đặc hiệu với tín hiệu.
? Sự liên kết giữa phân tử tín hiệu và thụ thể có tính
= đặc hiệu
- ngẫu nhiên
- không thuận nghịch
- không chọn lọc
> Giống chìa khóa và ổ khóa.
? Hormone nào sau đây liên kết với thụ thể trong tế bào chất?
= Hormone steroid
- Insulin
- Hormone tăng trưởng
- Glucagon
> Steroid tan trong lipid nên đi qua màng; ba hormone còn lại là protein hoặc peptide.
? Tế bào đích của một hormone là tế bào
= có thụ thể đặc hiệu với hormone đó
- nằm gần tuyến tiết nhất
- có kích thước lớn nhất
- đang phân chia
> Không có thụ thể thì không tiếp nhận được tín hiệu.
? Đáp ứng của tế bào KHÔNG bao gồm
= giải phóng thụ thể ra khỏi cơ thể
- tổng hợp protein mới
- thay đổi hình dạng
- thay đổi hoạt động chuyển hóa
> Ba ý còn lại là các kiểu đáp ứng thường gặp.
? Chất dẫn truyền thần kinh được giải phóng vào
= khe synapse
- mạch bạch huyết
- cầu sinh chất
- dịch nhân
> Sau đó gắn vào thụ thể của tế bào sau synapse.
? Các phân tử trong tế bào lần lượt hoạt hóa nhau thuộc giai đoạn
= truyền tín hiệu
- tiếp nhận
- đáp ứng
- phân bào
> Tín hiệu được truyền từ thụ thể đến phân tử đích.
?ds Xét các hình thức truyền tin.
+ Cận tiết tác động lên các tế bào ở gần. > Tín hiệu khuếch tán trong dịch ngoại bào.
- Nội tiết không cần máu. > Hormone được máu vận chuyển.
+ Truyền tin qua synapse gặp ở tế bào thần kinh. > Nhờ chất dẫn truyền thần kinh.
- Vi khuẩn không có khả năng truyền tin. > Vi khuẩn cũng tiết phân tử tín hiệu để phối hợp, tập hợp thành cụm.
?ds Xét thụ thể.
+ Thụ thể có thể nằm trên màng hoặc trong tế bào chất. > Tùy đặc tính của tín hiệu.
- Một thụ thể liên kết được với mọi tín hiệu. > Có tính đặc hiệu.
+ Insulin gắn với thụ thể trên màng. > Insulin là protein, không qua được lớp phospholipid.
- Hormone steroid cần xuất bào để vào tế bào. > Chúng khuếch tán qua màng.
?tl Trình bày ba giai đoạn của quá trình truyền tin trong tế bào.
> Tiếp nhận: phân tử tín hiệu liên kết đặc hiệu với thụ thể làm thụ thể được hoạt hóa. Truyền tín hiệu: thụ thể hoạt hóa phân tử kế tiếp, cứ thế đến phân tử đích. Đáp ứng: phân tử đích gây ra thay đổi như hoạt hóa gene, tổng hợp protein, thay đổi chuyển hóa, hình dạng, phân chia.
?tl Phân biệt truyền tin cận tiết và nội tiết, cho ví dụ.
> Cận tiết: tín hiệu tác động lên tế bào ở gần nơi tiết, khuếch tán qua dịch ngoại bào, ví dụ yếu tố tăng trưởng ở vết thương. Nội tiết: hormone theo máu đến tế bào đích ở xa, tác động rộng, ví dụ insulin.
# lt | Luyện tập tổng hợp | Trung bình | 25
? Hormone X tan trong nước, hormone Y tan trong lipid. Nhận xét đúng là
= thụ thể của X ở trên màng, thụ thể của Y ở trong tế bào
- thụ thể của X ở trong tế bào, thụ thể của Y ở trên màng
- cả hai đều có thụ thể trên màng
- cả hai đều không cần thụ thể
> Chất tan trong nước không qua được phần kị nước của màng.
? Một loại thuốc có hình dạng giống phân tử tín hiệu, gắn vào thụ thể nhưng không hoạt hóa thụ thể. Kết quả là
= tín hiệu thật bị chặn, tế bào không đáp ứng
- tế bào đáp ứng mạnh hơn bình thường
- thụ thể nhân lên nhiều lần
- tín hiệu thật đi thẳng vào nhân
> Thuốc chiếm chỗ của tín hiệu trên thụ thể.
? Hormone được máu đưa đến khắp cơ thể nhưng chỉ một số tế bào đáp ứng vì
= chỉ tế bào đích có thụ thể phù hợp
- hormone chỉ đi đến một cơ quan
- các tế bào khác không có màng sinh chất
- các tế bào khác không có ATP
> Liên kết tín hiệu và thụ thể có tính đặc hiệu.
? Tế bào gan và tế bào cơ tim đều có thụ thể với adrenaline, nhưng gan phân giải glycogen còn tim đập nhanh hơn. Nguyên nhân là
= con đường truyền tin và protein đáp ứng trong hai tế bào khác nhau
- adrenaline biến đổi thành hai chất khác nhau trong máu
- tế bào cơ tim không có nhân
- gan không nhận được adrenaline
> Cùng tín hiệu, mỗi loại tế bào đáp ứng theo cách riêng.
? Một phân tử tín hiệu hoạt hóa nhiều phân tử kế tiếp, mỗi phân tử lại hoạt hóa nhiều phân tử khác. Ý nghĩa là
= khuếch đại tín hiệu, lượng tín hiệu nhỏ gây đáp ứng lớn
- làm chậm đáp ứng của tế bào
- làm mất tính đặc hiệu của thụ thể
- làm tế bào không cần thụ thể
> Vì vậy hormone có nồng độ rất thấp vẫn có hiệu quả.
? Vi khuẩn bị đột biến mất thụ thể nhận tín hiệu của đồng loại sẽ
= không phối hợp tạo cụm với các tế bào khác
- phân chia nhanh gấp đôi
- không tổng hợp được protein
- không còn màng sinh chất
> Không tiếp nhận được tín hiệu nên không đáp ứng.
?ds Insulin gắn vào thụ thể trên màng tế bào cơ, sau đó các protein vận chuyển glucose được đưa ra màng, glucose vào tế bào tăng.
+ Insulin là phân tử tín hiệu. > Do tuyến tụy tiết vào máu.
+ Đáp ứng của tế bào là tăng lấy glucose. > Nhờ có thêm protein vận chuyển trên màng.
- Insulin phải đi vào nhân mới gây đáp ứng. > Insulin gắn thụ thể trên màng.
- Nếu thụ thể insulin bị hỏng, đường huyết sẽ giảm. > Đường huyết tăng vì tế bào không lấy glucose.
?so Một phân tử tín hiệu hoạt hóa 1 thụ thể; mỗi thụ thể hoạt hóa 10 phân tử A; mỗi phân tử A hoạt hóa 20 phân tử B. Một phân tử tín hiệu hoạt hóa bao nhiêu phân tử B? | 200 | phân tử
> 1 · 10 · 20 = 200.
? Khi da bị xước, tiểu cầu tiết yếu tố tăng trưởng làm các tế bào da ngay cạnh vết thương phân chia. Đây là hình thức truyền tin
= cận tiết
- nội tiết
- qua synapse
- trực tiếp qua cầu sinh chất
> Tín hiệu khuếch tán trong dịch ngoại bào và chỉ tác động lên các tế bào ở gần.
?ds Xét truyền tin bằng hormone ở cơ thể người.
+ Người bị cắt bỏ tuyến tụy cần được bổ sung insulin. > Tuyến tụy là nơi tiết insulin.
- Insulin chỉ tác động lên các tế bào nằm sát tuyến tụy. > Insulin theo máu đến tế bào đích ở xa như gan, cơ.
+ Tế bào không có thụ thể với insulin thì không đáp ứng với insulin. > Phải có thụ thể đặc hiệu mới tiếp nhận được tín hiệu.
- Mỗi tế bào chỉ có một loại thụ thể. > Một tế bào có nhiều loại thụ thể để nhận nhiều tín hiệu khác nhau.
?so Một tế bào có 20 000 thụ thể với hormone M, trong đó 15% đang gắn hormone. Số thụ thể đang gắn hormone là bao nhiêu? | 3000 | thụ thể
> 20 000 · 15% = 3000.
?tl Trình bày con đường tác động của hormone aldosterone.
> Aldosterone là steroid, khuếch tán qua màng vào tế bào chất, liên kết đặc hiệu với thụ thể. Phức hợp hormone – thụ thể đi vào nhân, hoạt hóa gene phiên mã tạo mRNA. mRNA ra tế bào chất, đến ribosome để dịch mã tạo protein, gây đáp ứng của tế bào.
?tl Nếu một người có lượng hormone tăng trưởng bình thường nhưng vẫn rất thấp, hãy nêu một cách giải thích.
> Có thể thụ thể của hormone tăng trưởng trên tế bào đích bị hỏng hoặc thiếu, hoặc các phân tử truyền tin phía sau bị lỗi. Tín hiệu có nhưng không được tiếp nhận hoặc truyền đi, nên tế bào không đáp ứng. Khi đó tiêm thêm hormone thường ít hiệu quả.
# nc | Bài tập vận dụng | Nâng cao | 20
? Một đột biến làm thụ thể của yếu tố tăng trưởng luôn ở trạng thái hoạt hóa dù không có tín hiệu. Hậu quả có thể là
= tế bào phân chia liên tục, nguy cơ hình thành khối u
- tế bào ngừng phân chia vĩnh viễn
- tế bào không tiếp nhận được oxygen
- tế bào mất toàn bộ DNA
> Tín hiệu "phân chia" được truyền đi liên tục.
? Ức chế tổng hợp mRNA trong tế bào đích. Hormone bị mất tác dụng nhiều nhất là
= hormone steroid, vì đáp ứng dựa vào hoạt hóa gene
- hormone gây mở ngay kênh ion trên màng
- chất dẫn truyền thần kinh ở synapse
- tín hiệu làm enzyme có sẵn hoạt động
> Không có mRNA thì không tổng hợp được protein mới.
? Chất độc X gắn chặt vào thụ thể của chất dẫn truyền thần kinh trên tế bào cơ và không hoạt hóa thụ thể. Hậu quả là
= cơ không nhận được tín hiệu nên không co
- cơ co liên tục vì nhận nhiều tín hiệu hơn
- tế bào thần kinh ngừng tạo ra màng sinh chất
- chất dẫn truyền thần kinh đi vào máu thành hormone
> Chất độc chiếm chỗ ở thụ thể, giai đoạn tiếp nhận bị chặn nên không có đáp ứng.
?ds Thử hormone H trên ba loại tế bào. Tế bào 1: có thụ thể trên màng, có đáp ứng. Tế bào 2: không có thụ thể. Tế bào 3: có thụ thể, thiếu protein truyền tín hiệu.
+ Tế bào 2 không đáp ứng với H. > Không tiếp nhận được tín hiệu.
+ Tế bào 3 không đáp ứng bình thường với H. > Tín hiệu không truyền đến phân tử đích.
- Tăng nồng độ H sẽ làm tế bào 2 đáp ứng. > Không có thụ thể thì tăng bao nhiêu cũng vô ích.
+ H nhiều khả năng là chất tan trong nước. > Thụ thể nằm trên màng.
?tl Vẽ sơ đồ bằng lời so sánh quá trình truyền tin của insulin và của một hormone steroid.
> Insulin: máu → gắn thụ thể trên màng → chuỗi phân tử hoạt hóa nhau trong tế bào chất → đưa protein vận chuyển glucose ra màng → tế bào lấy glucose. Steroid: máu → khuếch tán qua màng → gắn thụ thể trong tế bào → vào nhân hoạt hóa gene → tạo mRNA → tổng hợp protein → thay đổi hoạt động. Giống: đều có thụ thể đặc hiệu và ba giai đoạn. Khác: vị trí thụ thể, cách truyền, tốc độ đáp ứng.
""")
