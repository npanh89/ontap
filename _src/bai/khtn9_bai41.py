from k9 import bai
B = bai(41, "Đột biến gene", "⚡", """
⚡ | Khái niệm đột biến gene | Thay đổi trong trình tự nucleotide
🔀 | Các dạng | Mất, thêm, thay thế một cặp nucleotide
☢️ | Nguyên nhân | Sai sót khi tái bản, tác nhân vật lí, hóa học
⚖️ | Ý nghĩa và tác hại | Có lợi, có hại hoặc trung tính
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm và các dạng đột biến gene
Gene ban đầu (1) và ba gene đột biến (2), (3), (4):<br>(1){{dna("ATGCCA")}}(2){{dna("ATCCA")}}(3){{dna("ATGACCA")}}(4){{dna("ATACCA")}}
: a) Đột biến gene là những biến đổi trong [[trình tự nucleotide của gene|số lượng nhiễm sắc thể|hình dạng tế bào]].
: b) So với (1), gene (2) bị [[mất một cặp G – C|thêm một cặp A – T|thay thế một cặp nucleotide]].
: c) So với (1), gene (3) bị [[thêm một cặp A – T|mất một cặp G – C|thay thế một cặp nucleotide]].
: d) So với (1), gene (4) bị [[thay cặp G – C bằng cặp A – T|thay cặp A – T bằng cặp G – C|mất một cặp A – T]].
! đột biến liên quan tới một cặp nucleotide gọi là đột biến điểm, gồm mất, thêm, thay thế một cặp nucleotide.
@ Hoạt động 2. Nguyên nhân
% Tác nhân vật lí | Tác nhân hóa học | Tác nhân sinh học
* Tia phóng xạ, tia tử ngoại (UV) :: Tác nhân vật lí
* Dioxin, chất độc trong khói thuốc lá :: Tác nhân hóa học
* Một số virus, ví dụ virus HPV, virus viêm gan B :: Tác nhân sinh học
* Hóa chất bảo vệ thực vật độc hại :: Tác nhân hóa học
! đột biến gene còn phát sinh tự nhiên do sai sót ngẫu nhiên khi tái bản DNA.
@ Hoạt động 3. Ý nghĩa và tác hại
: a) Đột biến gene làm xuất hiện [[allele mới|loài mới ngay lập tức|nhiễm sắc thể mới]], tạo nên sự đa dạng về allele.
: b) Đột biến gene là nguồn [[nguyên liệu cho tiến hóa và chọn giống|năng lượng cho tế bào|dinh dưỡng cho cơ thể]].
: c) Phần lớn đột biến gene biểu hiện ra ngoài là [[có hại|có lợi]] vì phá vỡ sự hài hòa của kiểu gene.
: d) Nhiều đột biến không ảnh hưởng đến chức năng protein, gọi là đột biến [[trung tính|gây chết|nhân tạo]].
! mức độ lợi hay hại của đột biến phụ thuộc vào môi trường và tổ hợp gene.
@ Hoạt động 4. Hậu quả với chuỗi polypeptide
Gene ban đầu tạo mRNA: AUG – GCU – UUC – GGA – UAA.
: a) Thay một nucleotide ở codon thứ 2 làm ảnh hưởng nhiều nhất tới [[một|tất cả|hai]] amino acid (trừ trường hợp tạo codon kết thúc).
: b) Mất một nucleotide ở codon thứ 2 làm thay đổi [[toàn bộ các codon từ vị trí đó về sau|chỉ codon đó|codon mở đầu]].
! vì vậy đột biến mất hoặc thêm một cặp nucleotide thường gây hậu quả lớn hơn đột biến thay thế.
@@ II. Luyện tập
@ Bài 1. Đột biến có lợi, có hại hay trung tính?
Xét đối với sinh vật mang đột biến hoặc đối với con người khi có ghi rõ.
% Có lợi | Có hại | Trung tính
* Hồng cầu hình liềm ở người, gây thiếu máu nặng :: Có hại
* Giống lúa đột biến CM5 chịu mặn, năng suất cao (với con người) :: Có lợi
* Nấm <i>Penicillium</i> đột biến tạo nhiều penicillin hơn (với con người) :: Có lợi
* Thay một nucleotide nhưng amino acid không đổi :: Trung tính
* Vi khuẩn kháng kháng sinh (với vi khuẩn) :: Có lợi
* Cây bạch tạng không có diệp lục, chết sớm :: Có hại
@ Bài 2. Xác định dạng đột biến
Gene ban đầu có 1 200 cặp nucleotide, 2 800 liên kết hydrogen. Mỗi trường hợp là đột biến điểm.
% Mất một cặp A – T | Thêm một cặp G – C | Thay một cặp A – T bằng G – C | Thay một cặp G – C bằng A – T
* 1 200 cặp, 2 801 liên kết :: Thay một cặp A – T bằng G – C
* 1 200 cặp, 2 799 liên kết :: Thay một cặp G – C bằng A – T
* 1 199 cặp, 2 798 liên kết :: Mất một cặp A – T
* 1 201 cặp, 2 803 liên kết :: Thêm một cặp G – C
@w Bài 3. Vì sao đột biến gene thường có hại nhưng vẫn là nguyên liệu quan trọng của tiến hóa?
Trả lời ngắn gọn.
> Đột biến ở từng gene rất hiếm, nhưng số gene trong quần thể rất lớn nên luôn có nhiều đột biến. Phần lớn allele đột biến là lặn, tồn tại ở thể dị hợp nên chưa gây hại ngay. Khi môi trường thay đổi hoặc gặp tổ hợp gene thích hợp, allele đột biến có thể trở nên có lợi và được chọn lọc giữ lại.
@@ III. Vận dụng
@w Bài 4. Phòng tránh đột biến gene có hại
Nêu bốn việc em có thể làm để giảm nguy cơ đột biến gene gây bệnh.
> Ví dụ: không hút thuốc và tránh khói thuốc; che chắn, bôi kem chống nắng khi trời nắng gắt; ăn thực phẩm sạch, rửa kĩ rau quả; đeo khẩu trang, găng tay khi tiếp xúc hóa chất; tiêm vaccine HPV, viêm gan B; chỉ chụp X-quang khi bác sĩ chỉ định.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Đột biến gene là
= những biến đổi trong trình tự nucleotide của gene
- những biến đổi về số lượng nhiễm sắc thể
- những biến đổi kiểu hình do môi trường gây ra
- sự tổ hợp lại các tính trạng của bố mẹ
> Đột biến gene xảy ra ở cấp độ phân tử.
? Các dạng đột biến điểm gồm
= mất, thêm, thay thế một cặp nucleotide
- mất, lặp, đảo, chuyển một đoạn nhiễm sắc thể
- thể một, thể ba, thể đa bội
- mất, thêm, thay thế một amino acid
> Đột biến điểm liên quan tới một cặp nucleotide.
? Tác nhân nào sau đây có thể gây đột biến gene?
= Tia tử ngoại (UV)
- Ánh sáng đèn LED trong phòng
- Nước cất
- Vitamin C
> UV làm hỏng DNA của tế bào da, tăng nguy cơ ung thư da.
? Chất độc hóa học có trong thuốc diệt cỏ Mỹ rải ở Việt Nam, gây đột biến và dị tật là
= dioxin
- saccharose
- acetic acid
- glycerol
> Dioxin tồn tại lâu trong đất, gây bệnh tật qua nhiều thế hệ.
? Gene ban đầu có trình tự một mạch là ATGCA, sau đột biến là ATGTCA. Đây là dạng đột biến
= thêm một cặp nucleotide
- mất một cặp nucleotide
- thay thế một cặp nucleotide
- đảo vị trí hai cặp nucleotide
> Chiều dài tăng thêm 1 nucleotide trên mạch (thêm T).
? Một mạch của gene ban đầu là GGATCC, sau đột biến là GGACCC. Đây là dạng đột biến
= thay thế cặp T – A bằng cặp C – G
- thay thế cặp C – G bằng cặp T – A
- mất một cặp T – A
- thêm một cặp C – G
> Nucleotide thứ tư T được thay bằng C.
? Ý nghĩa của đột biến gene đối với tiến hóa là
= tạo ra allele mới, cung cấp nguyên liệu cho tiến hóa
- làm cho mọi cá thể trong loài giống hệt nhau
- làm tăng kích thước cơ thể của mọi loài sinh vật
- ngăn không cho loài thay đổi qua các thế hệ
> Đột biến gene là nguồn tạo biến dị di truyền sơ cấp.
? Bệnh nào sau đây ở người do đột biến gene?
= Bạch tạng
- Cảm cúm
- Còi xương do thiếu vitamin D
- Sốt xuất huyết
> Bạch tạng do đột biến gene liên quan tới tổng hợp melanin.
? Nguyên nhân bên trong gây đột biến gene là
= sai sót ngẫu nhiên trong tái bản DNA
- cơ thể thiếu nước trong thời gian dài
- tế bào hấp thu quá nhiều glucose
- cơ thể vận động quá sức
> Dù có cơ chế sửa sai, đôi khi vẫn còn sai sót.
? Đột biến thay thế một cặp nucleotide làm số nucleotide của gene
= không đổi
- tăng 1
- giảm 1
- tăng 2
> Một cặp được thay bằng cặp khác nên tổng số không đổi.
? Đột biến mất một cặp nucleotide làm tổng số nucleotide của gene
= giảm 2
- giảm 1
- tăng 2
- không đổi
> Một cặp gồm 2 nucleotide.
? Nhận xét nào về đột biến gene là đúng?
= Có thể có lợi, có hại hoặc trung tính
- Luôn luôn có hại cho sinh vật
- Luôn luôn có lợi cho sinh vật
- Không bao giờ ảnh hưởng tới sinh vật
> Phụ thuộc vào loại đột biến, môi trường và tổ hợp gene.
? Việc nào sau đây giúp hạn chế đột biến gene có hại?
= Không hút thuốc lá
- Tắm nắng nhiều giờ vào buổi trưa
- Chụp X-quang hằng tuần
- Dùng thuốc trừ sâu quá liều
> Khói thuốc chứa hơn 70 chất gây ung thư.
? Bệnh hồng cầu hình liềm do dạng đột biến nào ở gene quy định chuỗi beta hemoglobin?
= Thay thế một cặp nucleotide
- Mất một cặp nucleotide
- Thêm một cặp nucleotide
- Mất toàn bộ gene
> Codon GAG thành GUG, Glu được thay bằng Val.
? Con người chủ động gây đột biến ở cây trồng nhằm
= tạo giống mới có đặc tính tốt
- làm cây không sinh sản được nữa
- làm cho đất trồng màu mỡ hơn
- diệt toàn bộ cây trồng cũ
> Ví dụ nhiều giống lúa, đậu tương được tạo ra nhờ chiếu xạ.
?ds Xét đột biến gene.
+ Đột biến gene làm thay đổi trình tự nucleotide. > Theo khái niệm.
- Mọi đột biến gene đều làm thay đổi protein. > Nếu codon mới mã hóa cùng amino acid thì protein không đổi.
+ Đột biến gene có thể di truyền nếu xảy ra ở tế bào sinh dục. > Khi đó allele đột biến được truyền qua giao tử.
- Đột biến gene xảy ra đồng loạt ở mọi tế bào của cơ thể trưởng thành. > Đột biến xảy ra ngẫu nhiên ở từng tế bào.
?ds Xét các tác nhân gây đột biến.
+ Tia X có thể gây đột biến gene. > Vì thế hạn chế chụp X-quang không cần thiết, nhất là với phụ nữ mang thai.
- Nếu không tiếp xúc với tác nhân gây đột biến thì không bao giờ có đột biến. > Đột biến vẫn có thể phát sinh tự nhiên khi tái bản DNA.
+ Thực phẩm mốc chứa aflatoxin có thể gây đột biến. > Aflatoxin liên quan tới ung thư gan.
+ Virus HPV có thể làm tăng nguy cơ ung thư cổ tử cung. > Vì vậy nên tiêm vaccine HPV.
?ds Gene ban đầu có A = T = 500, G = C = 700. Gene đột biến có A = T = 501, G = C = 699.
+ Số nucleotide của gene không đổi. > Tổng vẫn là 2 400.
+ Dạng đột biến là thay một cặp G – C bằng một cặp A – T. > G giảm 1, A tăng 1.
- Gene đột biến có nhiều hơn 1 liên kết hydrogen. > Ít hơn 1 liên kết: thay 3 bằng 2.
- Gene đột biến dài hơn gene ban đầu. > Số cặp nucleotide không đổi nên chiều dài không đổi.
?tl Nêu khái niệm đột biến gene, kể tên và vẽ ví dụ ba dạng đột biến điểm.
> Đột biến gene là những biến đổi trong trình tự nucleotide của gene.<br>Ví dụ từ mạch ban đầu ATGCCA (chỉ viết một mạch): mất một cặp: ATCCA; thêm một cặp: ATGACCA; thay thế một cặp: ATACCA.
?tl Cho ví dụ một đột biến gene có lợi và một đột biến gene có hại ở người hoặc sinh vật khác.
> Có lợi: đột biến làm lúa thấp cây, cứng thân, không đổ, cho năng suất cao (có lợi cho con người); đột biến giúp người lớn vẫn tiêu hóa được đường lactose trong sữa.<br>Có hại: đột biến gây bệnh bạch tạng, hồng cầu hình liềm, máu khó đông ở người.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Gene ban đầu có 3 000 nucleotide, sau đột biến điểm có 3 002 nucleotide. Dạng đột biến là
= thêm một cặp nucleotide
- mất một cặp nucleotide
- thay thế một cặp nucleotide
- thêm hai cặp nucleotide
> Tăng 2 nucleotide tức là tăng 1 cặp.
? Đột biến điểm làm số liên kết hydrogen giảm 3. Đó là dạng
= mất một cặp G – C
- mất một cặp A – T
- thay cặp G – C bằng A – T
- thay cặp A – T bằng G – C
> Mỗi cặp G – C có 3 liên kết hydrogen.
? Đột biến thay thế cặp A – T bằng cặp T – A làm số liên kết hydrogen
= không đổi
- tăng 1
- giảm 1
- giảm 2
> Cả hai cặp đều có 2 liên kết hydrogen.
? Đột biến nào sau đây thường gây hậu quả lớn nhất cho chuỗi polypeptide?
= Mất một cặp nucleotide ở gần đầu vùng mã hóa
- Thay thế một cặp nucleotide ở gần cuối vùng mã hóa
- Thay thế một cặp nucleotide ở giữa vùng mã hóa
- Mất một cặp nucleotide ở ngay trước codon kết thúc
> Các codon từ vị trí đột biến về sau đều bị đọc lệch.
? mRNA bình thường: AUG UUU GGA… Sau đột biến: AUG UUC GGA… Biết UUU và UUC đều mã hóa Phe. Hậu quả là
= chuỗi polypeptide không đổi
- mất amino acid Phe
- chuỗi kết thúc sớm
- tất cả amino acid bị thay đổi
> Đây là đột biến trung tính đối với trình tự amino acid.
? Một người bị đột biến gene ở tế bào da do tia UV. Khả năng truyền đột biến này cho con là
= không truyền, vì đột biến không ở tế bào sinh dục
- chắc chắn truyền cho tất cả các con
- chỉ truyền cho các con gái
- chỉ truyền cho các con trai
> Chỉ đột biến ở tế bào sinh dục (giao tử) mới truyền cho đời sau qua sinh sản hữu tính.
? Vì sao lạm dụng kháng sinh làm xuất hiện nhiều vi khuẩn kháng thuốc?
= Kháng sinh diệt vi khuẩn nhạy cảm, vi khuẩn đột biến kháng thuốc sống sót và sinh sôi
- Kháng sinh làm mọi vi khuẩn đều mạnh lên và sinh sản nhanh hơn trước khi dùng thuốc
- Kháng sinh biến đổi hệ gene của người bệnh thành hệ gene của vi khuẩn kháng thuốc
- Kháng sinh cung cấp chất dinh dưỡng giúp vi khuẩn lớn nhanh hơn trong cơ thể
> Vì vậy chỉ dùng kháng sinh theo chỉ định, đủ liều, đủ ngày.
? Phần lớn allele đột biến là lặn. Chúng biểu hiện ra kiểu hình khi
= cơ thể có kiểu gene đồng hợp lặn
- cơ thể có kiểu gene dị hợp
- cơ thể có kiểu gene đồng hợp trội
- cơ thể có nhiệt độ cao
> Ở cơ thể Aa, allele trội lấn át biểu hiện của allele lặn.
? Bố mẹ đều bình thường, sinh con bị bạch tạng (gene lặn). Giải thích phù hợp nhất là
= bố mẹ đều mang allele lặn ở trạng thái dị hợp
- bố mẹ đều có kiểu gene đồng hợp trội
- mẹ ăn nhiều thức ăn màu trắng khi mang thai
- con bị lây bệnh bạch tạng từ người khác
> Aa × Aa có thể sinh con aa. Bạch tạng không phải bệnh truyền nhiễm.
? Cây lúa được chiếu tia gamma để gây đột biến. Sau khi chiếu, bước tiếp theo cần làm là
= gieo trồng, chọn lọc cây có đặc tính mong muốn
- bán ngay toàn bộ hạt giống cho nông dân
- đem tất cả hạt giống đi chiếu xạ thêm nhiều lần
- trộn hạt đã chiếu xạ với hạt giống cũ
> Đột biến là ngẫu nhiên, phần lớn không có lợi nên phải chọn lọc kĩ.
? Một gene đột biến mất đi 3 cặp nucleotide liền nhau tương ứng với đúng một codon. Chuỗi polypeptide sẽ
= mất một amino acid
- mất ba amino acid
- thay đổi toàn bộ amino acid
- dài thêm một amino acid
> Các codon khác vẫn được đọc đúng.
? So sánh gene trước và sau đột biến: trước A = 400, G = 600; sau A = 401, G = 600. Dạng đột biến là
= thêm một cặp A – T
- mất một cặp A – T
- thay G – C bằng A – T
- thêm một cặp G – C
> Chỉ có A (và T) tăng 1.
?ds mRNA ban đầu: AUG GAA UCU GGC UAA. Biết GAA – Glu, UCU – Ser, GGC – Gly, UUU – Phe. Gene bị đột biến làm codon UCU thành UUU.
+ Đây là đột biến thay thế một cặp nucleotide. > Chỉ một nucleotide trên mRNA thay đổi.
+ Amino acid Ser bị thay bằng Phe. > UUU mã hóa Phe.
- Chuỗi polypeptide mất một amino acid. > Số amino acid không đổi (4).
- Trên mạch khuôn, C bị thay bằng T. > mRNA C → U nên mạch khuôn G → A.
?ds Xét các nhận định về giống cây trồng và đột biến.
+ Đột biến nhân tạo giúp rút ngắn thời gian tạo giống. > Tần số đột biến khi dùng tác nhân cao hơn tự nhiên nhiều.
- Tác nhân đột biến luôn tạo ra đúng tính trạng con người mong muốn. > Đột biến xảy ra ngẫu nhiên, không định hướng.
+ Cần kiểm tra an toàn và chất lượng trước khi đưa giống đột biến vào sản xuất. > Đảm bảo giống ổn định và an toàn.
- Mọi đột biến ở cây trồng đều làm giảm năng suất. > Có đột biến làm tăng năng suất, chống chịu tốt hơn.
?so Gene có A = 480, G = 720. Đột biến thay một cặp A – T bằng một cặp G – C. Tính số liên kết hydrogen của gene đột biến. | 3121 | liên kết
> Ban đầu: 2 · 480 + 3 · 720 = 3 120; sau đột biến tăng 1 thành 3121.
?so Gene có 2 400 nucleotide bị mất một cặp nucleotide. Mỗi cặp dài 0,34 nm. Chiều dài gene đột biến là bao nhiêu nm? | 407.66 | nm
> Còn 1 199 cặp: 1 199 · 0,34 = 407,66 (nm).
?so Gene ban đầu có 1 800 liên kết hydrogen, A = 300. Sau đột biến mất một cặp G – C, số nucleotide loại G là bao nhiêu? | 399 | nucleotide
> G = (1 800 − 2 · 300) : 3 = 400; sau đột biến còn 399.
?so Tần số đột biến của một gene là 1 trên 100 000 giao tử. Trong 5 triệu giao tử có trung bình bao nhiêu giao tử mang đột biến ở gene này? | 50 | giao tử
> 5 000 000 : 100 000 = 50.
?tl Giải thích vì sao đột biến mất hoặc thêm một cặp nucleotide thường nghiêm trọng hơn thay thế một cặp nucleotide.
> Mã di truyền được đọc liên tục từng bộ ba. Khi mất hoặc thêm một cặp nucleotide, tất cả codon từ vị trí đột biến về sau bị đọc lệch, trình tự amino acid thay đổi hoàn toàn, có thể xuất hiện codon kết thúc sớm; protein thường mất chức năng. Thay thế một cặp chỉ ảnh hưởng một codon, nên nhiều nhất thay một amino acid (trừ khi tạo codon kết thúc).
?tl Gene B có 3 000 nucleotide, A = 900, đột biến thành b. Gene b có 3 601 liên kết hydrogen và chiều dài không đổi. Xác định dạng đột biến và số nucleotide từng loại của gene b.
> Gene B: A = T = 900; G = C = 600; H = 2 · 900 + 3 · 600 = 3 600.<br>Gene b dài bằng B nhưng có thêm 1 liên kết hydrogen nên là đột biến thay một cặp A – T bằng một cặp G – C.<br>Gene b: A = T = 899; G = C = 601.
# nc | Bài tập vận dụng | Nâng cao | 30
? Gene bình thường mã hóa 298 amino acid trong chuỗi polypeptide hoàn chỉnh. Gene đột biến thay một cặp nucleotide tạo chuỗi chỉ còn 120 amino acid. Nguyên nhân là
= codon mã hóa amino acid bị đổi thành codon kết thúc
- codon mở đầu bị đổi thành codon kết thúc
- gene bị mất đi hơn một nửa số nucleotide
- mRNA bị cắt đôi trong tế bào chất
> Codon kết thúc sớm làm dịch mã dừng trước thời hạn.
? Ở vùng có bệnh sốt rét, người dị hợp về gene hồng cầu hình liềm ít bị sốt rét nặng. Ví dụ này cho thấy
= lợi hay hại của đột biến phụ thuộc vào môi trường
- đột biến gene luôn có lợi trong mọi môi trường
- bệnh sốt rét do đột biến gene gây ra
- người đồng hợp về gene này không bị bệnh
> Ở vùng có sốt rét, allele đột biến trở nên có lợi cho người dị hợp.
? Người ta chiếu xạ bào tử nấm <i>Penicillium</i> rồi chọn được chủng tạo nhiều penicillin hơn hẳn chủng ban đầu. Đây là ứng dụng của
= đột biến gene nhân tạo và chọn lọc
- lai hai dòng thuần chủng
- nhân bản vô tính
- phiên mã và dịch mã
> Tác nhân vật lí gây đột biến tạo nhiều biến dị, con người chọn chủng có lợi.
? Một chủng vi khuẩn kháng kháng sinh được nuôi lâu trong môi trường không có kháng sinh, tỉ lệ vi khuẩn kháng thuốc giảm dần. Giải thích hợp lí là
= khi không có kháng sinh, đột biến này không còn lợi thế, thậm chí bất lợi
- vi khuẩn tự nhớ lại trạng thái ban đầu nên chủ động sửa lại gene của mình
- môi trường không có kháng sinh làm mọi vi khuẩn đột biến bị chết ngay
- vi khuẩn kháng thuốc đã biến đổi thành một loài virus hoàn toàn mới
> Chi phí duy trì cơ chế kháng thuốc làm chúng sinh sản chậm hơn.
?ds Một gene có 150 codon (kể cả codon kết thúc). Đột biến mất một cặp nucleotide ở codon thứ 100.
+ 99 codon đầu không bị ảnh hưởng. > Đọc mã theo chiều từ codon mở đầu.
+ Trình tự amino acid từ vị trí thứ 100 trở đi có thể thay đổi. > Các codon bị đọc lệch.
- Gene đột biến có 448 nucleotide. > Ban đầu 150 · 3 · 2 = 900, sau đột biến còn 898.
- Hậu quả nặng hơn so với mất một cặp nucleotide ở codon thứ 5. > Đột biến ở codon thứ 5 làm lệch nhiều codon hơn.
?so Gene D có 2 600 liên kết hydrogen, số nucleotide loại G gấp 1,5 lần loại A. Đột biến thành d có 2 601 liên kết, chiều dài không đổi. Tính số nucleotide loại A của gene d. | 399 | nucleotide
> D: 2A + 3 · 1,5A = 6,5A = 2 600 nên A = 400; d thay một cặp A – T bằng G – C nên A = 399.
?tl Tìm hiểu và viết đoạn ngắn về hậu quả của chất độc da cam (dioxin) ở Việt Nam, liên hệ với kiến thức về đột biến gene.
> Ý chính: từ 1961 đến 1971, quân đội Mỹ rải khoảng 80 triệu lít chất diệt cỏ, trong đó có chất độc da cam chứa dioxin. Dioxin rất bền, tích lũy trong đất, nước, mô mỡ; gây tổn thương vật chất di truyền, ung thư, dị tật bẩm sinh ở nhiều thế hệ. Hàng triệu người bị phơi nhiễm. Việc cần làm: tẩy độc đất (sân bay Đà Nẵng, Biên Hòa), chăm sóc, hỗ trợ nạn nhân, lên án chiến tranh hóa học.
?tl mRNA bình thường: 5’ – AUG CCU AAG GAU UGA – 3’ (CCU – Pro, AAG – Lys, GAU – Asp). Gene đột biến mất cặp nucleotide ứng với nucleotide thứ 4 (C) của mRNA. Viết mRNA mới và nhận xét. Biết CUA – Leu, AGG – Arg, AUU – Ile.
> mRNA mới: 5’ – AUG CUA AGG AUU GA – 3’.<br>Chuỗi mới: Met – Leu – Arg – Ile … Các amino acid từ vị trí thứ hai đều thay đổi, codon kết thúc UGA bị mất nên dịch mã có thể kéo dài tiếp. Protein tạo ra khác hẳn ban đầu.
""")
