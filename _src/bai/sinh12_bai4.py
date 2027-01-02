from sinh12 import bai
B = bai(4, "Đột biến gene", "⚡", """
⚡ | Khái niệm | Đột biến điểm, tần số, tính chất
🧩 | Các dạng | Thay thế, mất, thêm cặp nucleotide
☢️ | Nguyên nhân, cơ chế | Vật lí, hoá học, sinh học
🌱 | Vai trò | Tiến hoá, chọn giống, nghiên cứu
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm
: a) Đột biến gene là những thay đổi trong [[cấu trúc của gene|số lượng NST|kiểu hình do môi trường]], liên quan tới một hoặc một số cặp nucleotide.
: b) Đột biến chỉ liên quan tới một cặp nucleotide gọi là đột biến [[điểm|lệch bội|đảo đoạn]].
: c) Cá thể mang đột biến đã biểu hiện ra kiểu hình gọi là [[thể đột biến|thể lưỡng bội|con lai]].
: d) Trong tự nhiên, tần số đột biến của từng gene thường [[rất thấp|rất cao|bằng 50%]].
@ Hoạt động 2. Các dạng đột biến điểm
Gene ban đầu có mạch trên: 5’-ATG GAA CCT-3’.
% Thay thế một cặp | Mất một cặp | Thêm một cặp
* 5’-ATG GTA CCT-3’ :: Thay thế một cặp
* 5’-ATG GAC CT-3’ :: Mất một cặp
* 5’-ATG GAT ACC T-3’ :: Thêm một cặp
* 5’-ATG GAG CCT-3’ :: Thay thế một cặp
@ Hoạt động 3. Hậu quả với chuỗi polypeptide
: a) Thay thế làm codon mới vẫn mã hoá amino acid cũ là đột biến [[đồng nghĩa|sai nghĩa|vô nghĩa]].
: b) Thay thế làm đổi amino acid này thành amino acid khác là đột biến [[sai nghĩa|đồng nghĩa|vô nghĩa]].
: c) Thay thế tạo thành mã kết thúc sớm là đột biến [[vô nghĩa|sai nghĩa|đồng nghĩa]].
: d) Mất hoặc thêm một cặp nucleotide làm thay đổi các codon từ vị trí đột biến trở về sau, gọi là đột biến [[dịch khung đọc|đồng nghĩa|đảo đoạn]].
@ Hoạt động 4. Nguyên nhân và cơ chế
% Tác nhân vật lí | Tác nhân hoá học | Tác nhân sinh học | Nguyên nhân bên trong
* Tia UV, tia phóng xạ :: Tác nhân vật lí
* 5-bromouracil, EMS :: Tác nhân hoá học
* Virus viêm gan B cài DNA vào hệ gene :: Tác nhân sinh học
* Sai sót ngẫu nhiên khi tái bản DNA :: Nguyên nhân bên trong
: a) 5-bromouracil (5-BU) là chất giống T nhưng có thể bắt cặp với G, gây thay thế cặp [[A–T thành G–C|G–C thành mất cặp|A–T thành T–A]] sau các lần tái bản.
: b) Dạng hiếm của base bắt cặp sai khi tái bản thường gây đột biến [[thay thế|mất nhiều đoạn|đa bội]].
! đột biến gene xảy ra khi có sai sót trong tái bản DNA hoặc khi DNA hư hại mà không được sửa chữa.
@ Hoạt động 5. Vai trò
: a) Trong tiến hoá, đột biến gene tạo ra các [[allele mới|loài mới ngay lập tức|nhiễm sắc thể mới]], là nguồn nguyên liệu sơ cấp.
: b) Trong chọn giống, gây đột biến nhân tạo để tạo [[nguồn vật liệu cho chọn giống|giống luôn có lợi|cây không cần nước]].
: c) Trong nghiên cứu, so sánh thể đột biến với dạng bình thường giúp biết [[chức năng của gene|tuổi của tế bào|màu của DNA]].
@@ II. Luyện tập
@ Bài 1. Thay đổi về liên kết hydrogen
Gene ban đầu có chiều dài và số liên kết hydrogen xác định. Chọn dạng đột biến điểm phù hợp.
% Thay A–T bằng G–C | Thay G–C bằng A–T | Mất một cặp A–T | Thêm một cặp G–C
* Chiều dài không đổi, tăng 1 liên kết hydrogen :: Thay A–T bằng G–C
* Chiều dài không đổi, giảm 1 liên kết hydrogen :: Thay G–C bằng A–T
* Ngắn đi 3,4 Å, giảm 2 liên kết hydrogen :: Mất một cặp A–T
* Dài thêm 3,4 Å, tăng 3 liên kết hydrogen :: Thêm một cặp G–C
@ Bài 2. Đồng nghĩa, sai nghĩa hay vô nghĩa?
Cho: GAA, GAG: Glu; GUA: Val; UAA: kết thúc. Codon ban đầu là GAA.
% Đồng nghĩa | Sai nghĩa | Vô nghĩa
* GAA thành GAG :: Đồng nghĩa
* GAA thành GUA :: Sai nghĩa
* GAA thành UAA :: Vô nghĩa
@w Bài 3. Mô nào dễ tích luỹ đột biến?
Tế bào biểu mô ruột phân chia liên tục, tế bào thần kinh trưởng thành hầu như không phân chia. Loại nào dễ phát sinh đột biến do tái bản DNA hơn? Vì sao?
> Tế bào biểu mô ruột, vì đột biến gene thường phát sinh do sai sót trong tái bản DNA. Tế bào phân chia càng nhiều, số lần tái bản càng nhiều thì khả năng phát sinh và tích luỹ đột biến càng cao. Vì vậy ung thư hay gặp ở các mô phân chia nhiều.
@@ III. Vận dụng
@w Bài 4. Phòng tránh tác nhân đột biến
Kể một số tác nhân gây đột biến có thể gặp trong đời sống và cách phòng tránh.
> Tia UV: dùng kem chống nắng, áo dài tay, tránh nắng gắt. Khói thuốc lá: không hút thuốc, tránh khói thuốc. Thực phẩm mốc chứa aflatoxin: không ăn lạc, ngô mốc. Thịt cháy đen, nướng quá lửa: hạn chế. Chất bảo quản ngoài danh mục: chọn thực phẩm rõ nguồn gốc. Thuốc bảo vệ thực vật: dùng đúng liều, có bảo hộ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Đột biến gene là những thay đổi
= trong cấu trúc của gene
- về số lượng nhiễm sắc thể
- về kiểu hình do môi trường
- trong thành phần của màng tế bào
> Liên quan tới một hoặc một số cặp nucleotide.
? Đột biến điểm là đột biến liên quan tới
= một cặp nucleotide
- một nhiễm sắc thể
- một đoạn nhiễm sắc thể
- một bộ nhiễm sắc thể
> Gồm thay thế, mất hoặc thêm một cặp.
? Dạng nào sau đây không phải đột biến gene?
= Mất một đoạn nhiễm sắc thể chứa 20 gene
- Mất một cặp nucleotide
- Thêm một cặp nucleotide
- Thay thế một cặp nucleotide
> Đó là đột biến cấu trúc nhiễm sắc thể.
? Đột biến thay một cặp A–T bằng một cặp T–A thì số liên kết hydrogen của gene
= không đổi
- tăng 1
- giảm 1
- tăng 2
> Cả hai cặp đều có 2 liên kết hydrogen.
? Đột biến thay thế một cặp G–C bằng một cặp A–T làm số liên kết hydrogen của gene
= giảm 1
- tăng 1
- giảm 2
- không đổi
> Từ 3 xuống 2.
? Tác nhân nào sau đây là tác nhân vật lí gây đột biến?
= Tia tử ngoại
- 5-bromouracil
- Virus viêm gan B
- EMS
> Tia UV, tia phóng xạ, sốc nhiệt là tác nhân vật lí.
? Chất 5-bromouracil thường gây dạng đột biến
= thay thế cặp A–T bằng cặp G–C
- mất một cặp A–T
- thêm một cặp G–C
- thay thế cặp A–T bằng cặp T–A
> 5-BU thay cho T bắt cặp với A, sau đó bắt cặp với G.
? Đột biến làm codon mã hoá amino acid thành mã kết thúc là đột biến
= vô nghĩa
- sai nghĩa
- đồng nghĩa
- thêm đoạn
> Chuỗi polypeptide bị ngắn lại.
? Đột biến đồng nghĩa không làm thay đổi trình tự amino acid nhờ mã di truyền có tính
= thoái hoá
- đặc hiệu
- phổ biến
- liên tục
> Nhiều codon cùng mã hoá một amino acid.
? Dạng đột biến điểm nào thường gây hậu quả lớn nhất cho chuỗi polypeptide?
= Mất một cặp nucleotide ở ngay sau mã mở đầu
- Thay thế một cặp nucleotide ở codon cuối
- Mất một cặp nucleotide ở ngay trước mã kết thúc
- Thay thế một cặp ở vị trí thứ ba của một codon
> Gần như toàn bộ các codon phía sau bị thay đổi.
? Cá thể mang đột biến đã biểu hiện ra kiểu hình gọi là
= thể đột biến
- thể đồng hợp
- thể dị hợp
- thể lưỡng bội
> Ví dụ người bị bạch tạng (aa) là thể đột biến.
? Đột biến gene có vai trò với tiến hoá vì
= tạo ra các allele mới
- làm tất cả sinh vật giống nhau
- luôn tạo kiểu hình thích nghi hơn
- làm giảm đa dạng di truyền
> Là nguồn nguyên liệu sơ cấp của tiến hoá.
? Phần lớn đột biến gene ở trạng thái
= lặn và có hại hoặc trung tính
- trội và có lợi
- trội và có hại
- lặn và luôn có lợi
> Vì phá vỡ sự hài hoà đã hình thành lâu đời, hoặc không ảnh hưởng.
? Bệnh nào ở người do đột biến gene gây ra?
= Hồng cầu hình liềm
- Hội chứng Down
- Hội chứng Turner
- Hội chứng mèo kêu
> Ba hội chứng còn lại do đột biến nhiễm sắc thể.
? Trong thực phẩm mốc (lạc, ngô) có thể chứa chất gây đột biến, ung thư gan là
= aflatoxin
- vitamin C
- cellulose
- lactose
> Không ăn thực phẩm đã mốc.
?ds Xét đặc điểm của đột biến gene.
+ Có thể xảy ra ở cả tế bào sinh dưỡng và tế bào sinh dục. > Chỉ đột biến ở giao tử mới truyền qua sinh sản hữu tính.
- Mọi đột biến gene đều có hại. > Có đột biến trung tính, có lợi.
+ Xảy ra ngẫu nhiên, không định hướng. > Không theo nhu cầu của cơ thể.
- Xảy ra với tần số rất cao ở mỗi gene. > Khoảng 10⁻⁶ đến 10⁻⁴.
?ds Xét đột biến điểm.
+ Thay thế một cặp nucleotide không làm thay đổi chiều dài gene. > Số cặp nucleotide không đổi.
+ Mất một cặp nucleotide làm gene ngắn đi 3,4 Å. > Mỗi cặp dài 3,4 Å.
- Thay thế một cặp luôn làm thay đổi amino acid. > Có thể đồng nghĩa.
- Thêm một cặp nucleotide không ảnh hưởng đến khung đọc. > Gây dịch khung đọc.
?ds Xét nguyên nhân gây đột biến gene.
+ Base dạng hiếm có thể gây bắt cặp sai khi tái bản. > Ví dụ G dạng hiếm bắt cặp với T.
- Nếu không có tác nhân bên ngoài thì không có đột biến. > Sai sót vẫn xảy ra tự phát.
+ Một số virus có thể gây đột biến ở tế bào chủ. > Ví dụ virus viêm gan B, HPV.
- Tia UV làm tăng số lượng nhiễm sắc thể. > Tia UV làm hai T kề nhau trên một mạch liên kết với nhau.
?tl Nêu khái niệm đột biến gene, các dạng đột biến điểm và hậu quả từng dạng.
> Đột biến gene là thay đổi cấu trúc gene liên quan một hoặc một số cặp nucleotide.<br>Thay thế một cặp: đồng nghĩa (không đổi amino acid), sai nghĩa (đổi một amino acid), vô nghĩa (kết thúc sớm).<br>Mất hoặc thêm một cặp: dịch khung đọc từ vị trí đột biến, thường làm protein mất chức năng.
?tl Giải thích cơ chế phát sinh đột biến thay thế cặp A–T bằng G–C do 5-bromouracil.
> 5-BU giống T nên khi tái bản gắn vào đối diện A (A–5-BU). Lần tái bản sau, 5-BU chuyển dạng, bắt cặp với G (5-BU–G). Lần tái bản tiếp, G bắt cặp với C tạo cặp G–C. Kết quả cặp A–T ban đầu được thay bằng G–C.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Gene D đột biến thành gene d. Hai gene cùng chiều dài nhưng gene d hơn gene D một liên kết hydrogen. Đây là đột biến
= thay một cặp A–T bằng một cặp G–C
- thay một cặp G–C bằng một cặp A–T
- thêm một cặp G–C
- mất một cặp A–T
> Chiều dài không đổi nên là thay thế; tăng 1 liên kết.
? Một gene bị mất một cặp G–C. So với gene ban đầu, gene đột biến
= ngắn hơn 3,4 Å và ít hơn 3 liên kết hydrogen
- ngắn hơn 3,4 Å và ít hơn 2 liên kết hydrogen
- ngắn hơn 6,8 Å và ít hơn 3 liên kết hydrogen
- cùng chiều dài và ít hơn 1 liên kết hydrogen
> Mất một cặp G–C mất 3 liên kết hydrogen.
? Codon UAU (Tyr) thành UAA (kết thúc) ở codon thứ 30 của mRNA. Chuỗi polypeptide được tổng hợp (tính cả Met mở đầu) có
= 29 amino acid
- 30 amino acid
- 31 amino acid
- 60 amino acid
> Codon 30 trở thành mã kết thúc.
? Vì sao đột biến mất 3 cặp nucleotide liền nhau thuộc trọn một codon có thể ít nghiêm trọng hơn mất 1 cặp?
= Chỉ mất một amino acid, khung đọc phía sau giữ nguyên
- Gene không bị thay đổi về chiều dài
- Số liên kết hydrogen của gene không đổi
- Mã di truyền có tính phổ biến ở các loài
> Mất 1 cặp làm đổi toàn bộ codon phía sau.
? Một gene ở vi khuẩn bị đột biến nhưng hoạt tính của protein không đổi. Nguyên nhân nào sau đây không phù hợp?
= Đột biến tạo mã kết thúc ở codon thứ hai
- Đột biến đồng nghĩa ở giữa gene
- Amino acid bị thay có tính chất tương tự
- Amino acid bị thay không thuộc vùng hoạt động
> Kết thúc sớm ngay codon thứ hai thì không tạo được protein.
? Vì sao đột biến gene xảy ra ở mô da cánh tay của một người không truyền cho con?
= Con chỉ nhận vật chất di truyền qua giao tử
- Đột biến ở da luôn được sửa chữa hết
- Gene ở da khác với gene ở tế bào sinh dục
- Đột biến ở da luôn là đột biến lặn
> Đột biến tế bào sinh dưỡng chỉ tồn tại trong cơ thể đó.
? Ung thư da liên quan tới tiếp xúc nhiều với tia UV. Tia UV gây hại chủ yếu do
= làm hai T kề nhau trên một mạch DNA liên kết với nhau
- cắt DNA tách khỏi protein histone
- thay U trong DNA bằng T
- làm tăng số nhiễm sắc thể trong tế bào da
> Gây sai hỏng khi tái bản; nếu không sửa được sẽ thành đột biến.
? Vi khuẩn kháng kháng sinh xuất hiện ngày càng nhiều chủ yếu vì
= đột biến kháng thuốc có sẵn được chọn lọc khi dùng kháng sinh
- kháng sinh trực tiếp tạo ra gene kháng thuốc theo nhu cầu
- vi khuẩn học được cách phân giải thuốc rồi truyền lại
- con người quen thuốc nên thuốc mất tác dụng
> Đột biến cung cấp nguyên liệu, chọn lọc tự nhiên làm tăng tỉ lệ.
? Giống lúa được tạo ra nhờ chiếu xạ hạt giống ban đầu rồi chọn lọc. Bước chọn lọc là cần thiết vì
= đột biến vô hướng, chỉ một số ít mang đặc tính mong muốn
- chiếu xạ luôn tạo ra đặc tính tốt ở mọi hạt
- chiếu xạ không làm thay đổi vật chất di truyền
- cây đột biến đều bất thụ nên phải loại bỏ
> Phải sàng lọc nhiều cá thể.
? Trình tự amino acid của gene bình thường: Met – Lys – Phe – Gly – Ser. Của gene đột biến: Met – Lys – Leu – Ala – Val. Dạng đột biến phù hợp nhất là
= mất một cặp nucleotide ở codon thứ ba
- thay thế một cặp nucleotide ở codon thứ ba
- thay thế một cặp nucleotide ở codon thứ nhất
- đột biến đồng nghĩa ở codon thứ tư
> Từ amino acid thứ ba trở đi đều khác nên là dịch khung đọc.
?ds Gene B có 1 200 cặp nucleotide, A = 480. Gene B đột biến điểm thành b có 3 121 liên kết hydrogen, cùng chiều dài.
+ Gene B có 3 120 liên kết hydrogen. > G = 720; 2 · 480 + 3 · 720 = 3 120.
+ Đột biến là thay một cặp A–T bằng một cặp G–C. > Tăng 1 liên kết.
- Gene b có A = 480. > A = 479.
- Gene b có G = 720. > G = 721.
?ds Bảng mã: UUU, UUC: Phe; CUU: Leu; UAU, UAC: Tyr; UAA: kết thúc. Một gene có codon tương ứng UUU và UAU.
+ UUU thành UUC là đột biến đồng nghĩa. > Cùng mã hoá Phe.
+ UUU thành CUU là đột biến sai nghĩa. > Phe thành Leu.
- UAU thành UAC làm chuỗi polypeptide ngắn lại. > UAC vẫn là Tyr.
- Mọi đột biến ở nucleotide thứ ba của codon UAU đều vô hại. > UAU thành UAA là mã kết thúc.
?so Gene có 2 400 nucleotide và 3 000 liên kết hydrogen. Sau đột biến mất một cặp A–T, gene còn bao nhiêu liên kết hydrogen? | 2998 | liên kết
> 3 000 − 2 = 2998.
?so Gene A dài 5 100 Å bị đột biến thêm một cặp nucleotide. Gene đột biến có bao nhiêu nucleotide? | 3002 | nucleotide
> 5 100 : 3,4 · 2 = 3 000; thêm một cặp: 3002.
?so Gene đột biến có 499 nucleotide loại A và 1 001 nucleotide loại G, do thay một cặp A–T bằng G–C. Gene ban đầu có bao nhiêu liên kết hydrogen? | 4000 | liên kết
> Ban đầu A = 500, G = 1 000; 2 · 500 + 3 · 1 000 = 4000.
?so Tần số đột biến của một gene là 10⁻⁶ cho mỗi lần sinh giao tử. Trong 50 triệu giao tử, trung bình có bao nhiêu giao tử mang đột biến ở gene đó? | 50 | giao tử
> 50 000 000 · 10⁻⁶ = 50.
?tl Tại sao đột biến gene thường có hại nhưng vẫn được xem là nguồn nguyên liệu của tiến hoá?
> Phần lớn đột biến gene là lặn, tồn tại ở thể dị hợp nên chưa biểu hiện. Giá trị của đột biến tuỳ môi trường và tổ hợp gene: có hại ở môi trường này nhưng có lợi ở môi trường khác. Quần thể có rất nhiều cá thể và rất nhiều gene nên tổng số đột biến mỗi thế hệ không nhỏ. Đột biến tạo allele mới, qua giao phối tạo nhiều tổ hợp cho chọn lọc tự nhiên.
?tl Nêu ví dụ minh hoạ vai trò của đột biến gene trong tiến hoá và trong chọn giống.
> Tiến hoá: đột biến HbS ở vùng sốt rét châu Phi, người HbAHbS ít bị sốt rét nặng; sâu bọ, vi khuẩn có allele kháng thuốc.<br>Chọn giống: chiếu xạ tạo giống lúa DT10, giống đậu tương DT84 ngắn ngày, năng suất cao; gây đột biến nấm Penicillium tăng lượng penicillin.
# nc | Bài tập vận dụng | Nâng cao | 30
? Gene ban đầu có một cặp A–T, khi tái bản có một phân tử 5-BU thay T. Cần ít nhất bao nhiêu lần tái bản (kể từ lúc 5-BU gắn vào) để xuất hiện gene đột biến có cặp G–C?
= 3 lần
- 1 lần
- 2 lần
- 4 lần
> Lần 1: A–5-BU; lần 2: 5-BU–G; lần 3: G–C.
? Một đột biến xảy ra trong intron của gene không làm đổi protein. Nhưng có đột biến ở ranh giới exon – intron lại gây bệnh nặng vì
= làm việc cắt bỏ intron, nối exon bị sai
- làm gene chuyển sang nhiễm sắc thể khác
- intron mã hoá nhiều amino acid quan trọng
- làm RNA polymerase tổng hợp DNA
> mRNA trưởng thành có thể giữ lại intron hoặc mất exon.
? Chuỗi polypeptide đột biến dài hơn chuỗi bình thường vài chục amino acid. Nguyên nhân hợp lí là
= đột biến thay thế biến mã kết thúc thành mã của amino acid
- đột biến đồng nghĩa ở giữa vùng mã hoá
- đột biến vô nghĩa ở đầu vùng mã hoá
- đột biến làm mất mã mở đầu duy nhất
> Ribosome đọc tiếp tới mã kết thúc sau.
?ds mRNA bình thường: 5’-AUG AAG CGU UGG UAA-3’. Thể đột biến có mRNA: 5’-AUG AAG GUU GGU AA…-3’.
+ Đột biến là mất một cặp nucleotide. > Mất C ở codon thứ ba.
+ Các amino acid từ vị trí thứ ba trở đi có thể thay đổi. > Dịch khung đọc.
- Mã kết thúc UAA vẫn ở vị trí codon thứ năm. > Khung mới: AUG AAG GUU GGU AA…, không còn UAA đúng khung.
- Đây là đột biến thay thế cặp G–C bằng A–T. > Số nucleotide giảm 1.
?so Gene M có 3 000 nucleotide, A = 20%. Đột biến mất 3 cặp nucleotide gồm 2 cặp A–T và 1 cặp G–C. Gene đột biến có bao nhiêu liên kết hydrogen? | 3893 | liên kết
> A = 600, G = 900: 1 200 + 2 700 = 3 900; giảm 2 · 2 + 3 = 7 còn 3893.
?tl Ở người, hai loại mô A (phân chia nhiều) và B (ít phân chia) cùng tiếp xúc với một hoá chất gây bắt cặp sai khi tái bản. Dự đoán tỉ lệ ung thư và giải thích.
> Mô A có tỉ lệ ung thư cao hơn. Hoá chất gây bắt cặp sai chỉ tạo đột biến cố định khi DNA tái bản; mô A tái bản nhiều lần nên phát sinh nhiều đột biến, ít thời gian sửa chữa; các tế bào đột biến lại nhân lên nhanh, tích luỹ thêm đột biến ở gene kiểm soát phân bào.
?tl Người dị hợp về allele gây bệnh hồng cầu hình liềm (HbAHbS) ít mắc sốt rét nặng. Giải thích vì sao allele HbS có tần số cao ở vùng sốt rét nhưng hiếm ở vùng khác.
> Ở vùng sốt rét: HbAHbA dễ chết vì sốt rét, HbSHbS chết do thiếu máu, HbAHbS sống tốt hơn cả nên HbS được duy trì. Ở vùng không có sốt rét, HbAHbS không có ưu thế, còn HbSHbS bị đào thải nên HbS giảm dần. Giá trị của đột biến phụ thuộc môi trường.
""")
