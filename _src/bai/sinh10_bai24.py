from thpt import bai
B = bai("sinh10", 24, "Khái quát về virus", "🧿", """
🧿 | Đặc điểm chung | Chưa có cấu tạo tế bào, kí sinh nội bào bắt buộc
🧩 | Cấu trúc | Lõi nucleic acid, vỏ capsid, vỏ ngoài
🔁 | Chu trình nhân lên | Năm giai đoạn
💥 | Sinh tan và tiềm tan | So sánh hai chu kì
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Đặc điểm chung của virus
: a) Virus là thực thể [[chưa có cấu tạo tế bào|có cấu tạo tế bào nhân sơ|có cấu tạo tế bào nhân thực]].
: b) Kích thước của phần lớn virus khoảng [[20–300 nm|20–300 µm|1–5 mm]], phải dùng kính hiển vi [[điện tử|quang học|lúp]] mới quan sát được.
: c) Virus chỉ nhân lên được [[bên trong tế bào sống|trên đĩa thạch dinh dưỡng|trong nước cất]].
: d) Hệ gene của virus là [[DNA hoặc RNA|luôn là DNA|luôn là protein]].
! vì sống kí sinh bắt buộc trong tế bào nên virus không được coi là vật sống hoàn chỉnh.
@ Hoạt động 2. Cấu trúc virus
Quan sát hình một virus kí sinh ở động vật.<br>{{virus()}}
% Gai glycoprotein | Vỏ ngoài | Vỏ capsid | Lõi nucleic acid
* (1) Giúp virus bám vào tế bào chủ :: Gai glycoprotein
* (2) Lớp kép phospholipid, chỉ có ở một số virus :: Vỏ ngoài
* (3) Cấu tạo từ các đơn vị protein, bảo vệ lõi :: Vỏ capsid
* (4) Mang thông tin di truyền :: Lõi nucleic acid
! mọi virus đều có lõi nucleic acid và vỏ capsid; vỏ ngoài chỉ có ở một số virus.
@ Hoạt động 3. Năm giai đoạn nhân lên
% Hấp phụ | Xâm nhập | Tổng hợp | Lắp ráp | Giải phóng
* Virus bám đặc hiệu vào thụ thể trên bề mặt tế bào chủ :: Hấp phụ
* Vật chất di truyền của virus đi vào tế bào chủ :: Xâm nhập
* Tạo ra nucleic acid và protein của virus nhờ nguyên liệu của tế bào chủ :: Tổng hợp
* Gắn lõi nucleic acid vào vỏ protein tạo virus hoàn chỉnh :: Lắp ráp
* Các virus mới thoát ra khỏi tế bào :: Giải phóng
@ Hoạt động 4. Chu kì sinh tan và chu kì tiềm tan
% Sinh tan | Tiềm tan
* Nhân lên độc lập, tạo nhiều virus mới :: Sinh tan
* Tế bào chủ bị phá vỡ :: Sinh tan
* Hệ gene virus tích hợp vào hệ gene tế bào chủ :: Tiềm tan
* Tế bào chủ vẫn sinh trưởng, phân chia bình thường :: Tiềm tan
! khi gặp tác nhân kích thích (ví dụ tia UV), virus ôn hòa có thể chuyển từ tiềm tan sang sinh tan.
@@ II. Luyện tập
@ Bài 1. Thực khuẩn thể
{{virus("phage")}}
: a) Bộ phận (1) là [[vỏ capsid (đầu)|sợi đuôi|bao đuôi]], bên trong chứa (2) là [[DNA|protein|phospholipid]].
: b) Bộ phận (4) là [[sợi đuôi|bao đuôi|vỏ ngoài]], giúp phage [[bám vào vi khuẩn|quang hợp|tổng hợp protein]].
: c) Khi xâm nhập, phage [[bơm DNA vào tế bào, để vỏ protein ở ngoài|đưa cả hạt virus vào tế bào|dung hợp vỏ ngoài với màng tế bào]].
@ Bài 2. So sánh virus và vi khuẩn
% Virus | Vi khuẩn | Cả hai
* Chưa có cấu tạo tế bào :: Virus
* Có ribosome, tự tổng hợp protein :: Vi khuẩn
* Có vật chất di truyền là nucleic acid :: Cả hai
* Chỉ chứa DNA hoặc RNA :: Virus
* Một số loài gây bệnh cho người :: Cả hai
@w Bài 3. Vì sao mỗi loại virus chỉ xâm nhập được một số loại tế bào nhất định?
Trả lời ngắn gọn.
> Gai glycoprotein hoặc protein bề mặt của virus phải khớp đặc hiệu với thụ thể trên bề mặt tế bào chủ, giống chìa khóa với ổ khóa. Tế bào không có thụ thể phù hợp thì virus không bám và không xâm nhập được.
@@ III. Vận dụng
@w Bài 4. Xà phòng và virus
Vì sao rửa tay bằng xà phòng có thể làm bất hoạt các virus có vỏ ngoài như virus cúm, SARS-CoV-2?
> Vỏ ngoài của các virus này là lớp kép phospholipid có gai glycoprotein. Xà phòng hòa tan lipid, phá vỡ vỏ ngoài, làm virus mất gai bám nên không xâm nhập được vào tế bào. Đồng thời nước rửa trôi virus khỏi tay.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Virus là
= thực thể chưa có cấu tạo tế bào, kí sinh nội bào bắt buộc
- sinh vật nhân sơ có kích thước nhỏ nhất
- sinh vật nhân thực đơn bào
- tế bào không có màng sinh chất
> Virus chỉ nhân lên trong tế bào sống.
? Hai thành phần có ở mọi virus là
= lõi nucleic acid và vỏ capsid
- vỏ ngoài và gai glycoprotein
- màng sinh chất và ribosome
- lõi nucleic acid và vỏ ngoài
> Lõi và capsid hợp thành nucleocapsid.
? Vỏ capsid được cấu tạo từ
= protein
- phospholipid
- cellulose
- peptidoglycan
> Gồm nhiều đơn vị capsomer.
? Vỏ ngoài của một số virus có bản chất là
= lớp kép phospholipid có gai glycoprotein
- lớp peptidoglycan
- lớp cellulose có gai protein
- lớp RNA mạch kép
> Vỏ ngoài thường có nguồn gốc từ màng tế bào chủ.
? Kích thước virus thường được đo bằng đơn vị
= nm
- µm
- mm
- cm
> Phần lớn từ 20 đến 300 nm.
? Trình tự các giai đoạn nhân lên của virus là
= hấp phụ → xâm nhập → tổng hợp → lắp ráp → giải phóng
- xâm nhập → hấp phụ → lắp ráp → tổng hợp → giải phóng
- hấp phụ → tổng hợp → xâm nhập → lắp ráp → giải phóng
- hấp phụ → xâm nhập → lắp ráp → tổng hợp → giải phóng
> Phải bám được vào tế bào chủ thì mới xâm nhập.
? Ở giai đoạn hấp phụ, virus
= bám vào thụ thể đặc hiệu trên bề mặt tế bào chủ
- bơm vật chất di truyền vào tế bào chủ
- tổng hợp vỏ protein mới
- phá vỡ tế bào chủ để ra ngoài
> Sự phù hợp giữa gai và thụ thể quyết định loại tế bào bị nhiễm.
? Giai đoạn nào virus sử dụng nguyên liệu và enzyme của tế bào chủ để tạo nucleic acid, protein?
= Tổng hợp
- Hấp phụ
- Xâm nhập
- Giải phóng
> Virus không có bộ máy trao đổi chất riêng.
? Chu kì nhân lên làm tan tế bào chủ gọi là
= chu kì sinh tan
- chu kì tiềm tan
- chu kì tế bào
- chu kì sinh trưởng
> Virus gây chu kì này gọi là virus độc.
? Trong chu kì tiềm tan, hệ gene của virus
= tích hợp vào hệ gene của tế bào chủ
- bị enzyme tế bào chủ phân hủy hết
- được giải phóng ngay ra ngoài
- nhân lên độc lập và phá vỡ tế bào
> Khi tế bào chủ phân chia, hệ gene virus cũng được nhân lên.
? Virus kí sinh ở vi khuẩn gọi là
= phage (thực khuẩn thể)
- prion
- plasmid
- nấm men
> Ví dụ phage T4 kí sinh ở E. coli.
? Hình dạng của virus khảm thuốc lá là
= hình trụ xoắn
- hình khối đa diện
- hình cầu có gai
- dạng phức tạp có đuôi
> Các đơn vị protein xếp xoắn quanh RNA.
? Dựa vào vật chất di truyền, virus được chia thành
= virus DNA và virus RNA
- virus nhân sơ và virus nhân thực
- virus có ribosome và không có ribosome
- virus tự dưỡng và virus dị dưỡng
> Mỗi virus chỉ có một trong hai loại nucleic acid.
? Virus KHÔNG thể nuôi trên
= môi trường thạch chỉ có chất dinh dưỡng
- phôi trứng gà
- tế bào động vật nuôi cấy
- vi khuẩn sống (với phage)
> Virus cần tế bào sống để nhân lên.
? Tập hợp các loài sinh vật mà một virus có thể lây nhiễm gọi là
= phổ vật chủ
- ổ chứa
- vật trung gian truyền bệnh
- quần thể
> Ví dụ virus dại có phổ vật chủ rộng, gồm nhiều loài thú.
?ds Quan sát hình một virus.<br>{{virus()}}
+ Số (2) là vỏ ngoài. > Bao bên ngoài capsid.
+ Nếu bị mất bộ phận (1), virus khó bám vào tế bào chủ. > (1) là gai glycoprotein.
- Số (3) được cấu tạo từ phospholipid. > Vỏ capsid cấu tạo từ protein.
- Mọi virus đều có đủ 4 bộ phận như hình. > Virus trần không có vỏ ngoài và gai trên vỏ ngoài.
?ds Xét đặc điểm của virus.
+ Ở ngoài tế bào chủ, virus không có hoạt động trao đổi chất. > Khi đó virus chỉ là hạt virus (virion).
- Virus sinh sản bằng cách phân đôi. > Virus nhân lên bằng cách tổng hợp thành phần rồi lắp ráp.
+ Virus phụ thuộc hoàn toàn vào tế bào chủ để nhân lên. > Dùng ribosome, nguyên liệu, năng lượng của tế bào chủ.
- Có thể thấy rõ virus cúm bằng kính hiển vi quang học của trường. > Kích thước khoảng 100 nm, cần kính hiển vi điện tử.
?ds Xét chu kì sinh tan và tiềm tan ở phage.
+ Chu kì sinh tan kết thúc bằng việc tế bào vi khuẩn bị phá vỡ. > Giải phóng nhiều phage mới.
+ Ở chu kì tiềm tan, vi khuẩn mang hệ gene phage vẫn phân chia. > Hệ gene phage truyền cho tế bào con.
- Phage đã ở chu kì tiềm tan thì không bao giờ chuyển sang sinh tan. > Có thể chuyển khi có tác nhân như tia UV.
- Chu kì tiềm tan tạo ra nhiều phage mới hơn chu kì sinh tan. > Chu kì tiềm tan không tạo phage mới.
?tl Trình bày cấu trúc chung của virus.
> Gồm hai thành phần chính: lõi nucleic acid (DNA hoặc RNA, mạch đơn hoặc kép) mang thông tin di truyền; vỏ capsid bằng protein bảo vệ lõi. Một số virus có thêm vỏ ngoài là lớp kép phospholipid gắn gai glycoprotein giúp virus bám vào tế bào chủ.
?tl Nêu năm giai đoạn trong chu trình nhân lên của virus.
> Hấp phụ: virus bám vào thụ thể đặc hiệu. Xâm nhập: vật chất di truyền vào tế bào (phage bơm DNA; virus động vật đưa cả nucleocapsid rồi cởi vỏ). Tổng hợp: tạo nucleic acid, protein của virus nhờ tế bào chủ. Lắp ráp: nucleic acid vào vỏ protein. Giải phóng: virus phá vỡ tế bào hoặc nảy chồi, xuất bào ra ngoài.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Trong thí nghiệm của Franklin và Conrat, lai RNA của chủng virus khảm A với vỏ protein của chủng B, rồi cho nhiễm vào cây. Virus mới phân lập từ cây bệnh là
= chủng A
- chủng B
- chủng mang RNA của A và vỏ của B
- không tạo ra virus nào
> RNA mang thông tin di truyền nên quyết định cả loại vỏ protein của virus thế hệ sau.
? Điểm khác nhau khi xâm nhập của phage T4 và virus cúm là
= phage chỉ bơm DNA vào, virus cúm đưa cả nucleocapsid vào tế bào
- phage đưa cả hạt virus vào, virus cúm chỉ bơm RNA vào
- cả hai đều để vỏ protein ở bên ngoài
- cả hai đều không cần bám vào tế bào chủ
> Virus cúm vào bằng nhập bào, sau đó RNA được giải phóng khỏi vỏ.
? Phage lambda đang ở chu kì tiềm tan trong vi khuẩn. Từ một vi khuẩn này, sau 3 lần phân đôi số vi khuẩn mang hệ gene phage là
= 8
- 1
- 3
- 0
> Hệ gene phage nhân đôi cùng DNA vi khuẩn: 2³ = 8.
? Enzyme phiên mã ngược ở một số virus RNA giúp
= tổng hợp DNA từ khuôn RNA
- tổng hợp RNA từ khuôn DNA
- tổng hợp protein từ khuôn DNA
- phân giải màng tế bào chủ
> Ví dụ ở HIV.
? Virus có vỏ ngoài dễ bị cồn 70° bất hoạt hơn virus trần vì
= cồn phá vỡ lớp lipid của vỏ ngoài
- cồn làm virus phân chia quá nhanh
- virus trần có kích thước lớn hơn
- cồn không thấm được vào virus trần
> Mất vỏ ngoài và gai, virus không còn bám được vào tế bào.
? Có thể nói virus nằm ở "ranh giới giữa vật sống và vật không sống" vì
= trong tế bào nhân lên và biến đổi được, ngoài tế bào không có dấu hiệu sống
- có cấu tạo tế bào nhưng không có nhân
- sống được cả trong nước và trên cạn
- luôn sinh trưởng và cảm ứng như sinh vật khác
> Virus có tính di truyền, biến dị nhưng chỉ thể hiện trong tế bào chủ.
? Một virus có 20% A, 30% U, 15% G và 35% C. Hệ gene của virus này là
= RNA mạch đơn
- RNA mạch kép
- DNA mạch đơn
- DNA mạch kép
> Có U nên là RNA; A khác U và G khác C nên là mạch đơn.
? Trong nuôi cấy phage với vi khuẩn trên đĩa thạch, xuất hiện các đốm trong suốt trên thảm vi khuẩn. Các đốm này là nơi
= vi khuẩn bị phage làm tan
- vi khuẩn phát triển mạnh nhất
- phage tạo thành khuẩn lạc
- thạch bị khô lại
> Gọi là vết tan (plaque), xuất phát từ một phage ban đầu.
? Dơi mang nhiều virus nhưng ít bị bệnh, từ đó virus có thể lây sang loài khác. Dơi được gọi là
= ổ chứa virus
- virus ôn hòa
- kháng nguyên
- vật chủ cuối cùng
> Biết ổ chứa giúp chủ động ngăn lây truyền sang người.
? Người ta không dùng kháng sinh để diệt virus vì virus
= không có thành tế bào, ribosome riêng để kháng sinh tác động
- có thành tế bào dày hơn vi khuẩn rất nhiều
- có enzyme phân hủy mọi loại kháng sinh
- có kích thước lớn hơn phân tử kháng sinh
> Đích tác động của kháng sinh là các cấu trúc chỉ có ở vi khuẩn.
? Một loại virus bám vào thụ thể ACE2 có ở tế bào phổi người. Nếu dùng thuốc che kín thụ thể này thì giai đoạn bị ngăn chặn đầu tiên là
= hấp phụ
- tổng hợp
- lắp ráp
- giải phóng
> Không bám được thì không xâm nhập.
? So với vi khuẩn E. coli dài 2 µm, virus có đường kính 100 nm nhỏ hơn khoảng
= 20 lần
- 2 lần
- 200 lần
- 50 lần
> 2 µm = 2 000 nm; 2 000 : 100 = 20.
? Người ta phun chế phẩm chứa thể thực khuẩn lên rau quả nhằm
= tiêu diệt vi khuẩn gây hại mà không hại người ăn
- diệt sâu ăn lá
- làm rau quả chín nhanh
- diệt nấm mốc và virus
> Thể thực khuẩn chỉ xâm nhập vi khuẩn chủ đặc hiệu, không xâm nhập tế bào người.
?ds Nuôi vi khuẩn bị nhiễm phage ôn hòa ở 37 °C trong tối, sau đó chiếu tia UV.
+ Trước khi chiếu UV, hệ gene phage nằm trong DNA vi khuẩn. > Đó là trạng thái tiềm tan.
+ Sau khi chiếu UV, số phage trong môi trường có thể tăng mạnh. > Phage chuyển sang chu kì sinh tan.
- Tia UV biến phage thành vi khuẩn. > UV chỉ kích hoạt hệ gene phage tách ra.
- Trước khi chiếu UV, dịch nuôi trong suốt vì vi khuẩn bị tan hết. > Vi khuẩn vẫn phân chia, dịch đục.
?ds Ba mẫu chứa tác nhân gây bệnh: mẫu 1 mọc trên thạch dinh dưỡng; mẫu 2 không mọc trên thạch, đi qua màng lọc 0,2 µm và nhân lên trong phôi trứng; mẫu 3 mọc trên thạch, dạng sợi xốp.
+ Mẫu 2 nhiều khả năng là virus. > Rất nhỏ và chỉ nhân lên trong tế bào sống.
+ Mẫu 1 có thể là vi khuẩn. > Mọc trên môi trường nhân tạo.
+ Mẫu 3 có thể là nấm mốc. > Khuẩn lạc dạng sợi xốp.
- Có thể chữa bệnh do mẫu 2 bằng kháng sinh penicillin. > Kháng sinh không tác dụng với virus.
?so Một phage nhiễm vào vi khuẩn, sau mỗi chu kì 30 phút tạo 100 phage mới. Nếu mọi phage đều nhiễm vi khuẩn mới, sau 60 phút có bao nhiêu phage? | 10000 | phage
> Sau 2 chu kì: 100 · 100 = 10000.
?so Một virus hình cầu có đường kính 120 nm. Trên ảnh kính hiển vi điện tử, đường kính đo được là 12 mm. Độ phóng đại là bao nhiêu nghìn lần? | 100 | nghìn lần
> 12 mm = 12 000 000 nm; 12 000 000 : 120 = 100 000, tức 100 nghìn lần.
?so Hệ gene của một virus là DNA mạch kép có 48 000 cặp nucleotide, trong đó A chiếm 25%. Số nucleotide loại G là bao nhiêu? | 24000 | nucleotide
> Tổng số nucleotide: 96 000; G = 50% − 25% = 25% nên G = 24000.
?tl Lập bảng so sánh chu kì sinh tan và chu kì tiềm tan (loại virus, trạng thái hệ gene virus, tạo virus mới, số phận tế bào chủ).
> Sinh tan: virus độc; hệ gene nhân lên độc lập; tạo nhiều virus mới; tế bào chủ bị tan.<br>Tiềm tan: virus ôn hòa; hệ gene tích hợp vào hệ gene tế bào chủ và nhân lên cùng; không tạo virus mới; tế bào chủ vẫn sống, phân chia. Virus ôn hòa có thể chuyển sang sinh tan.
?tl Vì sao nói virus là thực thể kí sinh nội bào bắt buộc?
> Virus chưa có cấu tạo tế bào, không có ribosome, không có hệ enzyme chuyển hóa và không tự tạo năng lượng. Muốn nhân lên, virus phải dùng nguyên liệu, enzyme, ribosome, năng lượng của tế bào chủ. Ngoài tế bào sống, virus không có biểu hiện sống.
?tl Dựa vào năm giai đoạn nhân lên của virus, đề xuất cách tác động của thuốc chống virus.
> Ngăn hấp phụ: chất che thụ thể hoặc che gai virus. Ngăn xâm nhập: ngăn vỏ ngoài dung hợp với màng tế bào. Ngăn tổng hợp: ức chế enzyme sao chép vật chất di truyền của virus. Ngăn lắp ráp: ức chế enzyme cắt protein tạo vỏ. Ngăn phóng thích: ức chế enzyme giúp virus rời khỏi tế bào. Thuốc cần tác động vào thành phần riêng của virus để ít hại tế bào người.
# nc | Bài tập vận dụng | Nâng cao | 30
? Đường cong số lượng phage trong môi trường nuôi vi khuẩn: 20 phút đầu gần như không đổi, sau đó tăng vọt từ 10³ lên 10⁵, rồi ổn định. Giai đoạn tăng vọt ứng với
= tế bào vi khuẩn bị phá vỡ, giải phóng phage
- phage bám vào bề mặt vi khuẩn
- phage phân đôi liên tục trong môi trường
- vi khuẩn phân đôi mạnh
> Mỗi vi khuẩn nhiễm giải phóng trung bình khoảng 100 phage cùng lúc.
? Một chủng vi khuẩn đột biến mất protein màng mà phage T bám vào. Khi thêm phage T, chủng này sẽ
= không bị phage T xâm nhập
- bị phage T xâm nhập nhanh hơn
- chết ngay vì thiếu protein màng
- biến đổi phage T thành phage ôn hòa
> Đây là một cơ chế vi khuẩn kháng phage.
? Hershey và Chase đánh dấu DNA của phage bằng ³²P và protein bằng ³⁵S rồi cho nhiễm vi khuẩn. Chất phóng xạ tìm thấy chủ yếu bên trong vi khuẩn là
= ³²P
- ³⁵S
- cả hai loại bằng nhau
- không có loại nào
> Chỉ DNA được bơm vào tế bào, chứng minh DNA là vật chất di truyền.
? Virus khảm thuốc lá đi từ tế bào này sang tế bào khác trong lá chủ yếu qua
= cầu sinh chất
- thành cellulose nguyên vẹn
- khí khổng
- lục lạp
> Virus thực vật không tự xuyên qua được thành cellulose.
? Vì sao virus gây bệnh khảm ở cây thường cần côn trùng chích hút hoặc vết xước để xâm nhập?
= Tế bào thực vật có thành cellulose dày, virus không tự xuyên qua được
- Tế bào thực vật không có màng sinh chất để virus bám
- Virus thực vật chỉ nhân lên được trong côn trùng
- Côn trùng tạo ra virus mới từ nhựa cây
> Côn trùng tạo vết thương và mang virus vào tế bào.
?ds Một virus RNA mạch đơn dùng RNA của mình làm mRNA để dịch mã ngay khi vào tế bào chủ.
+ Virus này cần ribosome của tế bào chủ. > Virus không có ribosome.
- Virus này bắt buộc phải có enzyme phiên mã ngược. > RNA dịch mã trực tiếp, không cần tạo DNA.
+ Virus này có thể nhân lên trong tế bào chất. > RNA không cần vào nhân để phiên mã.
- Hệ gene của virus này có thành phần A = T. > RNA không có T.
?so Trộn 10⁷ phage với 10⁸ vi khuẩn. Sau 10 phút, trong môi trường còn 2 · 10⁶ phage tự do. Tỉ lệ phần trăm phage đã hấp phụ vào vi khuẩn là bao nhiêu? | 80 | %
> Số đã hấp phụ: 10⁷ − 2 · 10⁶ = 8 · 10⁶; tỉ lệ 80%.
?tl Một bạn nói: "Virus nhỏ và đơn giản nên chắc chắn là tổ tiên của mọi tế bào." Dựa vào đặc điểm kí sinh bắt buộc, hãy nhận xét.
> Ý kiến này chưa có cơ sở vững. Virus hiện nay không nhân lên được nếu không có tế bào, nên khó tồn tại trước khi có tế bào. Các giả thuyết cho rằng virus có thể bắt nguồn từ đoạn nucleic acid thoát ra khỏi tế bào hoặc từ tế bào kí sinh bị đơn giản hóa; nguồn gốc virus vẫn đang được nghiên cứu.
?tl Đề xuất ba điểm trong chu trình nhân lên của virus mà thuốc kháng virus có thể tác động.
> Ví dụ: ngăn hấp phụ (che thụ thể hoặc gai virus bằng kháng thể); ức chế enzyme tổng hợp nucleic acid của virus (như enzyme phiên mã ngược của HIV); ức chế protease nên không lắp ráp được; ức chế enzyme neuraminidase làm virus cúm không thoát ra khỏi tế bào.
""")
