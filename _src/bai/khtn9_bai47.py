from k9 import bai
B = bai(47, "Di truyền học với con người", "👨‍👩‍👧", """
👁️ | Tính trạng ở người | Màu mắt, nhóm máu, tóc, tật di truyền
🏥 | Bệnh và tật di truyền | Bạch tạng, câm điếc bẩm sinh, Down
💍 | Hôn nhân | Cơ sở khoa học của luật hôn nhân và gia đình
🌿 | Phòng tránh | Hạn chế phát sinh bệnh di truyền
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Một số tính trạng ở người
% Tính trạng bình thường | Bệnh di truyền | Tật di truyền
* Tóc thẳng, tóc xoăn :: Tính trạng bình thường
* Bạch tạng :: Bệnh di truyền
* Dính ngón tay, thừa ngón tay :: Tật di truyền
* Nhóm máu A, B, AB, O :: Tính trạng bình thường
* Câm điếc bẩm sinh do gene :: Bệnh di truyền
* Hở khe môi, hở hàm :: Tật di truyền
! bệnh di truyền là các rối loạn sinh lí bẩm sinh, tật di truyền là các khiếm khuyết về hình thái bẩm sinh; cả hai do đột biến gene hoặc đột biến NST.
@ Hoạt động 2. Nguyên nhân của một số bệnh, tật
% Đột biến gene | Đột biến NST
* Hội chứng Down :: Đột biến NST
* Bệnh bạch tạng :: Đột biến gene
* Hội chứng Turner (nữ, chỉ có một NST X) :: Đột biến NST
* Hội chứng Klinefelter (nam, XXY) và hội chứng siêu nữ (XXX) :: Đột biến NST
* Bệnh máu khó đông :: Đột biến gene
* Bệnh mù màu đỏ – lục :: Đột biến gene
@ Hoạt động 3. Đọc sơ đồ phả hệ
Sơ đồ về bệnh bạch tạng (gene lặn a trên NST thường) trong một gia đình.{{pha_he("1:80,0,m 2:180,0,f 3:60,1,f 4:130,1,m* 5:200,1,m","1+2=3,4,5")}}
: a) Người số 4 là [[nam, bị bệnh|nữ, bị bệnh|nam, bình thường]], có kiểu gene [[aa|Aa|AA]].
: b) Người số 1 và 2 bình thường nhưng sinh con bị bệnh nên đều có kiểu gene [[Aa|AA|aa]].
: c) Xác suất để cặp vợ chồng này sinh con bị bệnh ở mỗi lần sinh là [[25%|50%|75%]].
! bố mẹ bình thường sinh con bị bệnh chứng tỏ gene gây bệnh là gene lặn.
@ Hoạt động 4. Di truyền học với hôn nhân
: a) Luật Hôn nhân và gia đình Việt Nam cấm kết hôn giữa những người có họ trong phạm vi [[ba đời|một đời|bảy đời]].
: b) Tuổi kết hôn theo luật: nam từ đủ [[20|18|22]] tuổi, nữ từ đủ [[18|16|20]] tuổi.
: c) Kết hôn gần làm tăng khả năng các gene [[lặn có hại|trội có lợi]] gặp nhau ở thể [[đồng hợp|dị hợp]], con dễ mắc bệnh di truyền.
: d) Mỗi người chỉ được kết hôn một vợ một chồng; về mặt sinh học, tỉ lệ nam : nữ ở tuổi trưởng thành xấp xỉ [[1 : 1|2 : 1|1 : 3]].
: e) Cấm [[lựa chọn giới tính thai nhi|khám thai định kì]] để tránh mất cân bằng giới tính.
@@ II. Luyện tập
@ Bài 1. Nên hay không nên?
% Nên | Không nên
* Tư vấn di truyền trước khi kết hôn, sinh con :: Nên
* Kết hôn với anh, chị em họ gần :: Không nên
* Sử dụng thuốc trừ sâu quá liều :: Không nên
* Sàng lọc trước sinh và sơ sinh :: Nên
* Trồng cây xanh, bảo vệ môi trường :: Nên
@w Bài 2. Tính toán
Bệnh bạch tạng do gene lặn a trên NST thường. Người chồng Aa, người vợ aa. Xác định tỉ lệ con bị bệnh.
> P: Aa × aa. Giao tử: A, a ; a. Con: 1 Aa : 1 aa. Xác suất con bị bệnh là 50%.
@@ III. Vận dụng
@w Bài 3. Tư vấn
Anh T. và chị H. là con của hai anh em ruột, muốn kết hôn. Em hãy đưa ra lời khuyên và giải thích bằng kiến thức di truyền và pháp luật.
> Hai người có họ trong phạm vi ba đời nên pháp luật cấm kết hôn. Về di truyền, họ có chung ông bà nên có thể cùng mang gene lặn có hại; nếu kết hôn, con dễ nhận hai gene lặn giống nhau và mắc bệnh, tật di truyền.
@w Bài 4. Chất độc da cam
Nêu tác hại lâu dài của chất độc da cam (dioxin) đối với di truyền người và việc em có thể làm để chia sẻ với nạn nhân.
> Dioxin gây đột biến gene, đột biến NST, làm tăng tỉ lệ dị tật bẩm sinh, ung thư, có thể ảnh hưởng nhiều thế hệ. Có thể tham gia quyên góp, thăm hỏi, không kì thị, tuyên truyền về hậu quả chiến tranh và bảo vệ môi trường.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Bệnh di truyền ở người là
= bệnh do biến đổi vật chất di truyền gây ra
- mọi bệnh mà người trong một nhà cùng mắc
- bệnh lây từ người này sang người khác
- bệnh do ăn uống thiếu chất
> Vật chất di truyền biến đổi ở mức gene hoặc NST.
? Bệnh nào do đột biến gene lặn trên NST thường?
= Bạch tạng
- Hội chứng Down
- Hội chứng Turner
- Cúm mùa
> Người bệnh aa không tổng hợp được sắc tố melanin.
? Người mắc bệnh bạch tạng có biểu hiện
= da, tóc trắng, mắt hồng
- da vàng, tóc đen
- thừa ngón tay
- không nghe được âm thanh
> Do thiếu sắc tố melanin.
? Tật nào sau đây là tật di truyền?
= Dính ngón tay bẩm sinh do đột biến
- Gãy tay do tai nạn
- Sẹo do bỏng
- Cận thị do đọc sách thiếu sáng
> Các trường hợp còn lại do tác động sau khi sinh.
? Hội chứng nào liên quan đến NST giới tính?
= Turner
- Down
- Tiếng mèo kêu
- Bạch tạng
> Người bệnh chỉ có một NST X.
? Pháp luật Việt Nam cấm kết hôn giữa những người có họ trong phạm vi
= 3 đời
- 1 đời
- 5 đời
- 7 đời
> Theo Luật Hôn nhân và gia đình năm 2014.
? Kết hôn gần có hại vì
= làm tăng tỉ lệ con đồng hợp về gene lặn có hại
- làm gene trội biến thành gene lặn
- làm thay đổi số lượng NST của con
- làm con có quá nhiều kiểu gene dị hợp
> Hai người cùng họ có thể cùng mang gene lặn từ tổ tiên chung.
? Bố và mẹ bình thường sinh con bị bạch tạng. Kiểu gene bố mẹ là
= Aa × Aa
- AA × Aa
- AA × aa
- AA × AA
> Con aa nhận a từ cả bố và mẹ.
? Trong sơ đồ phả hệ, hình vuông thường kí hiệu cho
= nam
- nữ
- người bị bệnh
- cặp song sinh
> Hình tròn là nữ.
? Việc nào <b>không</b> giúp hạn chế phát sinh bệnh, tật di truyền?
= Dùng thuốc không theo chỉ định khi mang thai
- Tránh xa nguồn phóng xạ
- Tư vấn di truyền trước khi sinh con
- Xử lí chất thải độc hại đúng quy định
> Một số thuốc có thể gây dị tật thai nhi.
? Phụ nữ mang thai khi lớn tuổi có nguy cơ cao sinh con mắc
= hội chứng Down
- cúm
- cận thị
- sốt xuất huyết
> Sự không phân li NST số 21 tăng theo tuổi mẹ.
? Chất độc nào từng rải xuống Việt Nam trong chiến tranh gây nhiều dị tật bẩm sinh?
= Dioxin (chất độc da cam)
- Muối ăn
- Vôi bột
- Khí nitrogen
> Dioxin tồn lưu lâu trong đất và cơ thể.
? Tính trạng nào ở người là tính trạng bình thường, không phải bệnh?
= Mắt một mí hoặc hai mí
- Máu khó đông
- Bạch tạng
- Câm điếc bẩm sinh
> Đây là biến dị bình thường trong quần thể.
? Hành vi lựa chọn giới tính thai nhi
= bị pháp luật nghiêm cấm
- được phép nếu gia đình đã có hai con gái
- được khuyến khích
- được phép nếu bác sĩ đồng ý
> Hành vi này gây mất cân bằng giới tính.
? Bệnh máu khó đông và mù màu đỏ – lục do gene lặn nằm trên
= NST X
- NST Y
- NST số 21
- NST số 5
> Vì vậy bệnh gặp ở nam nhiều hơn nữ.
?ds Xét bệnh, tật di truyền ở người.
+ Có thể do đột biến gene hoặc đột biến NST. > Ví dụ bạch tạng, Down.
- Người bình thường chắc chắn không mang gene bệnh. > Có thể mang gene lặn ở dạng dị hợp.
+ Một số có thể phát hiện sớm nhờ sàng lọc sơ sinh. > Ví dụ thiếu men G6PD, suy giáp bẩm sinh.
- Bệnh bạch tạng có thể lây qua tiếp xúc. > Bệnh di truyền không lây.
?ds Xét quy định về hôn nhân và cơ sở di truyền.
+ Cấm kết hôn trong phạm vi ba đời giúp giảm bệnh di truyền. > Giảm khả năng gene lặn có hại gặp nhau.
+ Hôn nhân một vợ một chồng phù hợp tỉ lệ nam nữ 1 : 1. > Ở tuổi trưởng thành.
- Anh em họ con chú, con bác được phép kết hôn. > Họ thuộc đời thứ ba, bị cấm.
- Kết hôn gần chắc chắn sinh con bị bệnh. > Chỉ làm tăng nguy cơ.
?ds Xét cách phòng tránh.
+ Hạn chế ô nhiễm môi trường giúp giảm đột biến. > Giảm tác nhân gây đột biến.
+ Khám sức khỏe trước khi kết hôn là cần thiết. > Giúp tư vấn di truyền.
- Chỉ người đang bị bệnh mới cần tư vấn di truyền. > Người mang gene lặn cũng có nguy cơ sinh con bệnh.
+ Xét nghiệm trước sinh giúp phát hiện sớm hội chứng Down. > Ví dụ xét nghiệm máu mẹ, siêu âm.
?tl Phân biệt bệnh di truyền và tật di truyền. Mỗi loại cho hai ví dụ.
> Bệnh di truyền: rối loạn sinh lí bẩm sinh, ví dụ bạch tạng, câm điếc bẩm sinh, máu khó đông.<br>Tật di truyền: khiếm khuyết hình thái bẩm sinh, ví dụ hở khe môi, hở hàm; dính hoặc thừa ngón tay, ngón chân.
?tl Nêu bốn biện pháp hạn chế phát sinh bệnh, tật di truyền ở người.
> Bảo vệ môi trường, chống sử dụng vũ khí hạt nhân, hóa học; dùng đúng quy cách thuốc trừ sâu, thuốc chữa bệnh; không kết hôn gần; tư vấn di truyền, sàng lọc trước sinh và sơ sinh; sinh con ở độ tuổi phù hợp.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Bố mẹ đều Aa (a gây bạch tạng). Xác suất sinh con bình thường là
= 75%
- 25%
- 50%
- 100%
> 1 AA : 2 Aa : 1 aa.
? Bố bạch tạng (aa), mẹ bình thường có kiểu gene AA. Con của họ
= đều bình thường và mang gene bệnh
- đều bị bệnh
- một nửa bị bệnh
- đều bình thường và không mang gene bệnh
> Tất cả con là Aa.
? Người có nhóm máu O ($I^OI^O$) kết hôn với người nhóm máu AB ($I^AI^B$). Con có nhóm máu
= A hoặc B
- O hoặc AB
- chỉ A
- A, B, AB hoặc O
> Con $I^AI^O$ hoặc $I^BI^O$.
? Bố nhóm máu A, mẹ nhóm máu B sinh con nhóm máu O. Kiểu gene bố mẹ là
= $I^AI^O$ và $I^BI^O$
- $I^AI^A$ và $I^BI^B$
- $I^AI^O$ và $I^BI^B$
- $I^AI^B$ và $I^OI^O$
> Con $I^OI^O$ nhận $I^O$ từ cả bố và mẹ.
? Hai người đều bị câm điếc bẩm sinh do cùng một gene lặn (bb) kết hôn. Con của họ
= đều bị câm điếc bẩm sinh
- đều bình thường
- 50% bị bệnh
- 25% bị bệnh
> bb × bb chỉ cho bb.
? Người nam có bộ NST 47, cặp NST giới tính là XXY, mắc hội chứng
= Klinefelter
- Turner
- Down
- siêu nữ
> Turner: nữ chỉ có một X; siêu nữ: XXX; Down: ba NST số 21.
? Phả hệ cho thấy bố mẹ đều bị bệnh nhưng sinh con bình thường. Gene gây bệnh là
= gene trội
- gene lặn
- gene trên NST Y
- không xác định được gì
> Con bình thường là đồng hợp lặn, bố mẹ dị hợp mang gene trội gây bệnh.
? Hai chị em song sinh cùng trứng có đặc điểm nào chắc chắn giống nhau?
= Nhóm máu
- Cân nặng
- Sở thích
- Điểm học tập
> Cùng kiểu gene; nhóm máu do gene quyết định, ít chịu ảnh hưởng của môi trường.
? Một phòng khám muốn xác định bộ NST của thai nhi. Họ cần quan sát NST ở
= kì giữa của nguyên phân
- kì trung gian
- kì cuối của nguyên phân
- lúc tế bào không phân chia
> NST co xoắn cực đại, hình dạng rõ nhất.
? Theo Luật Hôn nhân và gia đình Việt Nam, tuổi được kết hôn là
= nam từ đủ 20 tuổi, nữ từ đủ 18 tuổi
- nam từ đủ 18 tuổi, nữ từ đủ 16 tuổi
- nam và nữ đều từ đủ 18 tuổi
- nam từ đủ 22 tuổi, nữ từ đủ 20 tuổi
> Quy định này nhằm bảo đảm sức khỏe, sự trưởng thành của vợ chồng và con cái.
? Ở nước ta, trẻ sơ sinh được lấy máu gót chân nhằm
= sàng lọc sớm một số bệnh bẩm sinh, di truyền
- xác định chiều cao khi trưởng thành
- tiêm vaccine qua gót chân cho trẻ
- thay đổi kiểu gene của trẻ
> Ví dụ suy giáp bẩm sinh, thiếu men G6PD để điều trị sớm.
? Người bị bạch tạng nên
= che chắn, hạn chế tiếp xúc ánh nắng mạnh
- cách li với mọi người
- tắm nắng nhiều giờ để da đen lại
- kiêng ăn rau xanh
> Thiếu melanin nên da dễ bị tia UV làm tổn thương.
?ds Xét phả hệ về một bệnh do một gene quy định.{{pha_he("1:80,0,m 2:180,0,f 3:60,1,f* 4:130,1,m 5:200,1,f","1+2=3,4,5")}}
+ Gene gây bệnh là gene lặn. > Bố mẹ bình thường sinh con bị bệnh.
+ Gene gây bệnh nằm trên NST thường. > Nếu nằm trên X thì bố bình thường không thể có con gái bị bệnh.
- Người số 4 chắc chắn không mang gene bệnh. > Có thể là AA hoặc Aa.
+ Cặp vợ chồng 1 và 2 đều dị hợp. > Cùng truyền gene lặn cho người số 3.
?ds Xét các tác nhân gây bệnh, tật di truyền ở người.
+ Tia phóng xạ, tia tử ngoại là tác nhân vật lí. > Chúng có thể gây tổn thương DNA.
+ Dioxin và một số thuốc trừ sâu là tác nhân hóa học. > Có thể gây đột biến gene, đột biến NST.
- Virus không thể gây ra đột biến. > Một số virus là tác nhân sinh học gây đột biến.
+ Phụ nữ sinh con sau 35 tuổi có nguy cơ sinh con mắc hội chứng Down cao hơn. > Khả năng NST phân li bất thường tăng theo tuổi mẹ.
?so Một cặp vợ chồng đều Aa. Tính xác suất (%) sinh con gái bị bạch tạng. | 12.5 | %
> 1/4 · 1/2 = 1/8 = 12,5%.
?so Trong 20 000 trẻ sơ sinh có 1 trẻ bị bạch tạng. Ở tỉnh có 60 000 trẻ sinh mỗi năm, theo tỉ lệ đó có khoảng bao nhiêu trẻ bị bệnh? | 3 | trẻ
> 60 000 : 20 000 = 3.
?so Tỉ lệ sinh con mắc Down ở mẹ trên 40 tuổi là 1%. Trong 1 500 ca mang thai ở nhóm tuổi này, dự kiến có bao nhiêu ca mắc? | 15 | ca
> 1 500 · 1% = 15.
?so Người mắc hội chứng Down có bao nhiêu NST trong mỗi tế bào sinh dưỡng? | 47 | NST
> 46 + 1 = 47.
?tl Một cặp vợ chồng bình thường sinh con đầu lòng bị câm điếc bẩm sinh (gene lặn b trên NST thường). a) Viết kiểu gene bố mẹ. b) Tính xác suất con thứ hai bình thường. c) Nêu lời khuyên.
> a) Con bb nên bố mẹ đều Bb.<br>b) Bb × Bb cho 3/4 bình thường, xác suất 75%.<br>c) Cần tư vấn di truyền, xét nghiệm trước sinh, sàng lọc thính lực sơ sinh để can thiệp sớm.
?tl Vì sao bệnh do gene lặn vẫn tồn tại lâu dài trong quần thể dù người bệnh ít sinh con?
> Gene lặn tồn tại ở người dị hợp (Aa). Những người này khỏe mạnh, sinh con bình thường và truyền gene lặn cho thế hệ sau. Chỉ khi hai gene lặn gặp nhau mới biểu hiện bệnh nên gene không bị loại bỏ hoàn toàn. Ngoài ra đột biến mới vẫn phát sinh.
# nc | Bài tập vận dụng | Nâng cao | 35
? Trường hợp nào sau đây là <b>tật</b> di truyền?
= Khoèo chân
- Máu khó đông
- Câm điếc bẩm sinh
- Bạch tạng
> Tật di truyền là những bất thường về hình thái của cơ thể, như khoèo chân, hở khe môi, thừa ngón, dính ngón.
? Một người phụ nữ nhóm máu O sinh con nhóm máu O. Người đàn ông nào sau đây chắc chắn <b>không</b> thể là bố đứa trẻ?
= Người có nhóm máu AB
- Người có nhóm máu A
- Người có nhóm máu B
- Người có nhóm máu O
> Người AB không có allele i.
? Hội chứng di truyền là
= tập hợp nhiều triệu chứng cùng xuất hiện ở người bệnh do bất thường trong bộ máy di truyền
- một triệu chứng duy nhất xuất hiện sau khi bị thương
- bệnh truyền từ người này sang người khác qua không khí
- bất thường chỉ về chiều cao của cơ thể
> Ví dụ hội chứng Down, Turner, Klinefelter.
? Nhận định nào đúng về người mang gene bệnh dị hợp (gene lặn)?
= Khỏe mạnh bình thường nhưng có thể truyền gene bệnh cho con
- Chắc chắn phát bệnh khi về già và lây bệnh cho con cháu
- Không thể có con khỏe mạnh dù kết hôn với bất kì ai
- Cần được cách li để tránh truyền bệnh cho cộng đồng
> Gene lặn bị gene trội lấn át.
?ds Nghiên cứu ở một cộng đồng: tỉ lệ trẻ mắc bệnh do gene lặn là 1/10 000 ở nhóm kết hôn không cùng họ hàng và 7/10 000 ở nhóm con của anh em họ.
+ Nguy cơ ở nhóm kết hôn gần cao gấp 7 lần. > 7/10 000 chia 1/10 000.
- Kết hôn gần tạo ra gene bệnh mới. > Chỉ làm gene lặn có sẵn dễ gặp nhau.
+ Số liệu ủng hộ quy định cấm kết hôn trong phạm vi ba đời. > Nguy cơ bệnh tăng rõ rệt.
- Nhóm không kết hôn gần hoàn toàn không có nguy cơ. > Vẫn có 1/10 000.
?so Bố nhóm máu AB, mẹ nhóm máu O dự định sinh 1 con. Tính xác suất (%) con có nhóm máu A. | 50 | %
> Con: 1 $I^AI^O$ : 1 $I^BI^O$ nên nhóm A chiếm 50%.
?tl Cho phả hệ về bệnh bạch tạng (gene lặn a trên NST thường).{{pha_he("1:60,0,m 2:150,0,f 3:250,0,m* 4:340,0,f 5:60,1,f* 6:150,1,m 7:250,1,f 8:200,2,f*","1+2=5,6 3+4=7 6+7=8")}}a) Xác định kiểu gene của người 1, 2, 3, 5, 6, 7, 8. b) Cặp 6 và 7 sinh thêm con, xác suất con bị bệnh là bao nhiêu?
> a) 3, 5, 8 bị bệnh: aa. 5 là aa nên 1 và 2 đều Aa. 8 là aa nên 6 và 7 đều mang a, hai người bình thường nên là Aa (7 cũng nhận a từ bố số 3).<br>b) Aa × Aa: xác suất con bị bệnh là 25%.
?tl Một phụ nữ 40 tuổi dự định sinh con và nhờ em tư vấn. Dựa vào kiến thức di truyền học người, hãy nêu nguy cơ và những việc người đó nên làm.
> Nguy cơ: tuổi mẹ càng cao, khả năng rối loạn phân li NST khi tạo trứng càng lớn, nguy cơ sinh con mắc hội chứng Down và các hội chứng khác tăng.<br>Nên làm: đến cơ sở y tế để tư vấn di truyền trước khi mang thai, sàng lọc và chẩn đoán trước sinh theo chỉ định của bác sĩ, sàng lọc sơ sinh cho bé, tránh tiếp xúc với hóa chất, phóng xạ, không hút thuốc, uống rượu, bia.
""")
