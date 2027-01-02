from k9 import bai
B = bai(40, "Dịch mã và mối quan hệ từ gene đến tính trạng", "⚙️", """
🔤 | Mã di truyền | Ba nucleotide mã hóa một amino acid
⚙️ | Dịch mã | Tổng hợp chuỗi polypeptide ở ribosome
🔗 | Từ gene đến tính trạng | Gene → mRNA → protein → tính trạng
🧮 | Tính toán | Số codon, số amino acid
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Mã di truyền
: a) Mã di truyền là thông tin về trình tự amino acid được mã hóa dưới dạng trình tự [[nucleotide trên mRNA|glucose trong tinh bột|các tế bào trong mô]].
: b) Cứ [[ba|hai|bốn]] nucleotide liền nhau trên mRNA mã hóa một amino acid, gọi là một bộ ba (codon).
: c) Với 4 loại nucleotide có [[64|12|20]] codon khác nhau, trong đó 61 codon mã hóa cho khoảng 20 loại amino acid.
: d) Codon mở đầu là [[AUG|UAA|GGG]]. Ba codon kết thúc là UAA, UAG, [[UGA|AUG|UUU]].
! nhiều codon khác nhau có thể cùng mã hóa một amino acid. Hầu hết sinh vật dùng chung một bộ mã di truyền.
@ Hoạt động 2. Quá trình dịch mã
Quan sát sơ đồ một ribosome đang trượt trên mRNA.{{svg(430,190,'<ellipse cx="200" cy="112" rx="105" ry="62" fill="#e0e7ff" stroke="#6366f1" stroke-width="2"/>'+"".join(f'<rect x="{30+i*30}" y="130" width="28" height="24" fill="{MAUN[c]}" stroke="#0f172a"/>'+t(44+i*30,147,c,f=14) for i,c in enumerate("AUGGCUUUCGGA"))+t(75,174,"codon 1",f=12)+t(165,186,"codon 2",f=12)+t(255,186,"codon 3",f=12)+t(345,174,"codon 4",f=12)+o(125,84,80,40,"tRNA 2","#fef3c7",fs=12)+o(215,84,80,40,"tRNA 3","#fef3c7",fs=12)+"".join(f'<circle cx="{x}" cy="{y}" r="19" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>'+t(x,y+5,c,f=12) for x,y,c in ((75,40,"Met"),(125,48,"Ala"),(255,52,"Phe")))+ln(94,43,106,45,"#15803d",3)+ln(140,62,155,84)+ln(255,71,255,84)+t(360,60,"ribosome","#4338ca")+ln(330,64,288,84,"#4338ca",1.5)+t(405,128,"mRNA",f=12))}}
: a) Dịch mã là quá trình tổng hợp [[chuỗi polypeptide|DNA|RNA]] dựa trên trình tự của mRNA, diễn ra ở [[ribosome|nhân tế bào|không bào]].
: b) tRNA mang [[amino acid|nucleotide|glucose]] tới ribosome. Bộ ba đối mã trên tRNA bắt cặp bổ sung với [[codon trên mRNA|gene trong nhân|amino acid]].
: c) Ribosome dịch chuyển trên mRNA mỗi bước [[một codon|một nucleotide|hai codon]].
: d) Quá trình dừng lại khi ribosome gặp [[codon kết thúc|codon mở đầu|tRNA]].
! các giai đoạn: mở đầu → kéo dài → kết thúc. Trên một mRNA có thể có nhiều ribosome cùng trượt.
@ Hoạt động 3. Dịch mã thử
Dùng bảng mã rút gọn: AUG – Met; GCU – Ala; UUC – Phe; GGA – Gly; AAA – Lys; UAA – kết thúc. Cho mRNA: 5’ – AUG GGA AAA UUC UAA – 3’.
: a) Amino acid thứ hai của chuỗi là [[Gly|Ala|Lys]].
: b) Chuỗi polypeptide là [[Met – Gly – Lys – Phe|Met – Ala – Lys – Phe|Met – Gly – Phe – Lys]].
: c) Số amino acid trong chuỗi là [[4|5|15]] vì codon UAA [[không mã hóa amino acid|mã hóa amino acid Met|bị đột biến]].
! codon kết thúc chỉ báo hiệu dừng, không ứng với amino acid nào.
@ Hoạt động 4. Từ gene đến tính trạng
: a) Gene –(phiên mã)→ [[mRNA|DNA|glucose]] –(dịch mã)→ [[chuỗi polypeptide|mRNA|tRNA]] → protein → tính trạng.
: b) Trình tự nucleotide của gene quy định trình tự [[nucleotide của mRNA|acid béo|ion khoáng]], từ đó quy định trình tự [[amino acid của chuỗi polypeptide|nucleotide của DNA con|các tế bào]].
: c) Protein tham gia cấu trúc, hoạt động sinh lí của tế bào và biểu hiện thành [[tính trạng|kiểu gene|giao tử]].
! sự đa dạng về tính trạng của các loài bắt nguồn từ sự đa dạng của gene.
@@ II. Luyện tập
@ Bài 1. Diễn ra ở đâu, tạo ra gì?
% Tái bản DNA | Phiên mã | Dịch mã
* Tạo ra chuỗi polypeptide :: Dịch mã
* Tạo ra mRNA :: Phiên mã
* Tạo ra hai DNA con :: Tái bản DNA
* Diễn ra ở ribosome :: Dịch mã
* Cần tRNA vận chuyển amino acid :: Dịch mã
@ Bài 2. Tính toán
Một mRNA có 900 nucleotide, tính từ codon mở đầu tới hết codon kết thúc.
: a) Số codon là [[300|900|450]].
: b) Số amino acid của chuỗi polypeptide vừa tổng hợp là [[299|300|298]].
@w Bài 3. Từ gene đến chuỗi polypeptide
Mạch khuôn của gene: 3’ – TAC CGA AAG ATT – 5’. Viết mRNA và chuỗi polypeptide (dùng bảng mã ở Hoạt động 3).
> mRNA: 5’ – AUG GCU UUC UAA – 3’<br>Chuỗi polypeptide: Met – Ala – Phe (UAA là codon kết thúc).
@@ III. Vận dụng
@w Bài 4. Bệnh bạch tạng
Người bạch tạng có gene quy định enzyme tổng hợp sắc tố melanin bị hỏng. Giải thích vì sao gene hỏng lại làm da, tóc trắng.
> Gene hỏng → mRNA mang thông tin sai → chuỗi polypeptide sai, enzyme không hoạt động → tế bào không tổng hợp được melanin → da, tóc, mắt thiếu sắc tố nên có màu trắng, hồng nhạt. Ví dụ này cho thấy gene quy định tính trạng thông qua protein.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dịch mã là quá trình
= tổng hợp chuỗi polypeptide dựa trên trình tự mRNA
- tổng hợp RNA dựa trên trình tự của gene
- tổng hợp hai DNA con từ DNA mẹ
- phân giải protein thành các amino acid
> Dịch mã chuyển ngôn ngữ nucleotide thành ngôn ngữ amino acid.
? Mỗi amino acid được mã hóa bởi bao nhiêu nucleotide liền nhau trên mRNA?
= 3
- 1
- 2
- 4
> Bộ ba nucleotide gọi là codon.
? Bào quan thực hiện dịch mã là
= ribosome
- nhân
- ti thể
- lục lạp
> Ribosome có trong tế bào chất, gồm rRNA và protein.
? Codon mở đầu là
= AUG
- UAA
- UAG
- UGA
> AUG mã hóa amino acid mở đầu Met. Ba codon còn lại là codon kết thúc.
? Nhóm nào sau đây gồm các codon kết thúc?
= UAA, UAG, UGA
- AUG, UAA, UAG
- UUU, UAA, UGA
- AUG, UUU, GGG
> Ba codon này không mã hóa amino acid.
? Tổng số codon được tạo từ 4 loại nucleotide là
= 64
- 12
- 20
- 81
> 4 · 4 · 4 = 64.
? Phân tử mang amino acid tới ribosome là
= tRNA
- mRNA
- rRNA
- DNA
> Mỗi tRNA mang một loại amino acid và có bộ ba đối mã phù hợp.
? Bộ ba đối mã nằm trên
= tRNA
- mRNA
- DNA
- protein
> Anticodon bắt cặp bổ sung với codon trên mRNA.
? Sơ đồ nào thể hiện đúng mối quan hệ từ gene đến tính trạng?
= Gene → mRNA → protein → tính trạng
- mRNA → gene → protein → tính trạng
- Protein → mRNA → gene → tính trạng
- Gene → protein → mRNA → tính trạng
> Gene phiên mã tạo mRNA, mRNA dịch mã tạo protein, protein biểu hiện thành tính trạng.
? Sản phẩm của quá trình dịch mã là
= chuỗi polypeptide
- phân tử mRNA
- phân tử DNA
- nucleotide
> Chuỗi polypeptide gồm nhiều amino acid, sau đó hình thành protein hoàn chỉnh.
? Số loại amino acid phổ biến cấu tạo nên protein khoảng
= 20
- 4
- 64
- 100
> 61 codon mã hóa cho 20 loại amino acid phổ biến.
? Bộ ba đối mã của tRNA khớp với codon 5’AUG3’ là
= 3’UAC5’
- 3’TAC5’
- 3’AUG5’
- 3’UAG5’
> A–U, U–A, G–C.
? Trong quá trình dịch mã, khi ribosome gặp codon UAA thì
= quá trình dịch mã dừng lại
- quá trình dịch mã bắt đầu
- thêm amino acid Met vào chuỗi
- ribosome quay lại codon đầu tiên
> UAA là codon kết thúc.
? Nguyên liệu trực tiếp để tổng hợp chuỗi polypeptide là
= các amino acid
- các nucleotide
- các phân tử glucose
- các acid béo
> Amino acid lấy từ thức ăn hoặc do tế bào tổng hợp.
? Gene quy định tính trạng thông qua
= protein
- tinh bột
- chất béo
- nước
> Protein tham gia cấu trúc và hoạt động sinh lí của tế bào.
?ds Xét mã di truyền.
+ Một amino acid có thể được mã hóa bởi nhiều codon. > Có 61 codon cho 20 loại amino acid.
- Một codon có thể mã hóa cho nhiều loại amino acid cùng lúc. > Mỗi codon chỉ ứng với một loại amino acid.
+ Hầu hết các loài sinh vật dùng chung bộ mã di truyền. > Đây là bằng chứng về nguồn gốc chung của sinh giới.
- Mọi codon đều mã hóa amino acid. > Ba codon kết thúc không mã hóa amino acid.
?ds Xét quá trình dịch mã.
+ Cần có mRNA, tRNA, ribosome, amino acid và enzyme. > Ngoài ra còn cần năng lượng.
- Dịch mã diễn ra trong nhân tế bào. > Dịch mã diễn ra ở ribosome trong tế bào chất.
+ Nhiều ribosome có thể cùng dịch mã trên một mRNA. > Nhờ đó tạo nhanh nhiều chuỗi polypeptide giống nhau.
- mRNA bị biến thành protein sau khi dịch mã. > mRNA chỉ làm khuôn.
?ds Cho mRNA: 5’ – AUG AAA GCU GCU UGA – 3’. Biết AAA – Lys, GCU – Ala, AUG – Met.
+ Chuỗi polypeptide có 4 amino acid. > Codon UGA là codon kết thúc.
+ Amino acid thứ ba và thứ tư giống nhau. > Cùng là Ala.
- Amino acid cuối cùng của chuỗi là Lys. > Amino acid cuối là Ala.
- Mạch khuôn của gene có bộ ba đầu tiên là AUG. > Bộ ba tương ứng trên mạch khuôn là TAC.
?tl Trình bày các giai đoạn của quá trình dịch mã.
> Mở đầu: ribosome gắn vào mRNA ở codon mở đầu AUG, tRNA mang Met tới khớp bộ ba đối mã với codon.<br>Kéo dài: các tRNA lần lượt mang amino acid tới, khớp với codon tiếp theo; các amino acid liên kết với nhau bằng liên kết peptide; ribosome dịch chuyển từng codon.<br>Kết thúc: ribosome gặp codon kết thúc, tách khỏi mRNA, giải phóng chuỗi polypeptide.
?tl Nêu vai trò của ba loại RNA trong dịch mã.
> mRNA làm khuôn, mang thông tin về trình tự amino acid.<br>tRNA vận chuyển amino acid và khớp bộ ba đối mã với codon.<br>rRNA cùng protein cấu tạo nên ribosome, nơi tổng hợp chuỗi polypeptide.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Mạch khuôn của gene có bộ ba 3’AAA5’. Codon tương ứng trên mRNA là
= 5’UUU3’
- 5’TTT3’
- 5’AAA3’
- 5’CCC3’
> A trên mạch khuôn bắt cặp với U của mRNA.
? Một gene có 1 500 cặp nucleotide, toàn bộ gene đều mã hóa. Số codon trên mRNA là
= 500
- 1 500
- 250
- 750
> mRNA có 1 500 nucleotide, gồm 1 500 : 3 = 500 codon.
? Chuỗi polypeptide hoàn chỉnh chưa cắt amino acid mở đầu có 149 amino acid. Số nucleotide của vùng mã hóa trên mRNA (kể cả codon kết thúc) là
= 450
- 447
- 149
- 900
> (149 + 1) · 3 = 450.
? Hai codon GCU và GCC cùng mã hóa amino acid Ala. Nếu GCU đổi thành GCC thì
= chuỗi polypeptide không thay đổi
- chuỗi polypeptide mất một amino acid
- quá trình dịch mã dừng lại sớm
- chuỗi polypeptide dài gấp đôi
> Nhiều codon cùng mã hóa một amino acid nên thay đổi này không ảnh hưởng tới protein.
? Từ hai loại nucleotide A và G có thể tạo ra bao nhiêu codon khác nhau?
= 8
- 6
- 4
- 9
> 2 · 2 · 2 = 8.
? Trâu và bò cùng ăn cỏ nhưng thịt trâu khác thịt bò vì
= gene của trâu và bò khác nhau nên trình tự amino acid của protein khác nhau
- trâu và bò sử dụng hai bộ mã di truyền hoàn toàn khác nhau
- protein trong thức ăn được giữ nguyên rồi đưa vào cơ bắp
- amino acid của trâu và của bò là các chất hoàn toàn khác nhau
> Protein thức ăn bị thủy phân thành amino acid, cơ thể dùng chúng tổng hợp protein riêng theo thông tin của gene.
? Một mRNA có 5 ribosome cùng trượt qua một lượt. Số chuỗi polypeptide tạo ra là
= 5
- 1
- 10
- 15
> Mỗi ribosome trượt qua tạo một chuỗi polypeptide.
? Trong tế bào nhân thực, mRNA được tạo ra ở nhân rồi
= đi ra tế bào chất để làm khuôn dịch mã
- ở lại nhân và trực tiếp biến thành protein
- đi vào không bào để được phân giải ngay
- quay lại gắn vào DNA để tái bản DNA
> Ribosome nằm ở tế bào chất.
? Insulin của người có thể được sản xuất nhờ vi khuẩn mang gene insulin của người là do
= mã di truyền gần như dùng chung cho mọi sinh vật
- vi khuẩn có sẵn gene insulin giống hệt của người
- insulin không phải là một loại protein
- vi khuẩn có cấu tạo tế bào giống tế bào người
> Vi khuẩn đọc gene của người và tạo đúng chuỗi amino acid.
? Số liên kết peptide trong một chuỗi polypeptide có 100 amino acid là
= 99
- 100
- 101
- 50
> Mạch thẳng n amino acid có n − 1 liên kết.
? Trình tự bộ ba đối mã của các tRNA lần lượt là 3’UAC5’, 3’CCU5’, 3’UUU5’. Đoạn mRNA là
= 5’AUG GGA AAA3’
- 5’UAC CCU UUU3’
- 5’ATG GGA AAA3’
- 5’AUG CCU AAA3’
> Codon bổ sung với bộ ba đối mã.
? Khi so sánh ba quá trình tái bản, phiên mã, dịch mã, điểm chung là
= đều thực hiện theo nguyên tắc bổ sung
- đều diễn ra ở ribosome trong tế bào chất
- đều dùng nguyên liệu là các amino acid
- đều tạo ra sản phẩm là phân tử DNA
> Tái bản: A–T, G–C; phiên mã: A–U, T–A, G–C; dịch mã: codon – bộ ba đối mã.
?ds Một gene có 1 200 nucleotide, phiên mã một lần tạo mRNA, mRNA được một ribosome dịch mã một lượt. Toàn bộ gene mã hóa, kể cả codon kết thúc.
+ mRNA có 600 nucleotide. > 1 200 : 2.
+ mRNA có 200 codon. > 600 : 3.
- Chuỗi polypeptide vừa tổng hợp có 200 amino acid. > Codon kết thúc không mã hóa nên có 199.
+ Nguyên liệu để tổng hợp chuỗi polypeptide là các amino acid. > Do tRNA vận chuyển tới ribosome.
?ds Gene A quy định enzyme tạo sắc tố tím cho hoa; allele a không tạo được enzyme hoạt động.
+ Cây AA có hoa tím vì có enzyme tạo sắc tố. > Gene → enzyme → sắc tố → màu hoa.
+ Cây aa có hoa trắng vì không có sắc tố. > Không có enzyme hoạt động.
- Cây Aa không tạo được sắc tố nên có hoa trắng. > Cây Aa có allele A tạo enzyme nên hoa vẫn tím.
- Màu hoa không liên quan gì tới protein. > Enzyme là protein quyết định việc tạo sắc tố.
?so Một mRNA có vùng mã hóa dài 1 800 nucleotide (kể cả codon kết thúc). Tính số amino acid của chuỗi polypeptide vừa tổng hợp. | 599 | amino acid
> 1 800 : 3 − 1 = 599.
?so Chuỗi polypeptide có 299 amino acid (kể cả Met mở đầu). Vùng mã hóa của gene tương ứng có bao nhiêu nucleotide (cả hai mạch, kể cả codon kết thúc)? | 1800 | nucleotide
> mRNA: 300 · 3 = 900; gene: 900 · 2 = 1800.
?so Có bao nhiêu codon chứa ít nhất một nucleotide loại U? | 37 | codon
> Số codon không chứa U: 3³ = 27; 64 − 27 = 37.
?so Một ribosome dịch mã với tốc độ 15 amino acid mỗi giây. Tổng hợp chuỗi có 450 amino acid mất bao nhiêu giây? | 30 | s
> 450 : 15 = 30 (s).
?tl Cho mạch khuôn của gene: 3’ – TAC AAA CCT GTG ACT – 5’. Biết UUU – Phe, GGA – Gly, CAC – His, AUG – Met, UGA – kết thúc. Viết mRNA và chuỗi polypeptide.
> mRNA: 5’ – AUG UUU GGA CAC UGA – 3’<br>Chuỗi polypeptide: Met – Phe – Gly – His.
?tl Vẽ sơ đồ và giải thích mối quan hệ giữa gene và tính trạng.
> Gene (DNA) –(phiên mã)→ mRNA –(dịch mã)→ chuỗi polypeptide → protein → tính trạng.<br>Trình tự nucleotide trên gene quy định trình tự nucleotide trên mRNA; trình tự nucleotide trên mRNA quy định trình tự amino acid trên chuỗi polypeptide; chuỗi polypeptide tạo thành protein tham gia cấu trúc, xúc tác, điều hòa hoạt động của tế bào và biểu hiện thành tính trạng.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một gene có A = 600, G = 900, toàn bộ mã hóa, tạo chuỗi polypeptide hoàn chỉnh (đã cắt Met mở đầu). Số amino acid của chuỗi hoàn chỉnh là
= 498
- 499
- 500
- 1 000
> mRNA có 1 500 nucleotide, 500 codon; trừ codon kết thúc và Met mở đầu còn 498.
? Dùng bảng mã: AUG – Met, UUU – Phe, UAU – Tyr, UAA – kết thúc. Một mRNA 5’ – AUG UUU UAU UUU UAA – 3’ bị đổi nucleotide thứ 9 (U) thành A. Kết quả là
= chuỗi chỉ còn Met – Phe
- chuỗi dài thêm một amino acid
- chuỗi không thay đổi gì
- chuỗi trở thành Met – Phe – Tyr
> Codon thứ ba UAU thành UAA, là codon kết thúc nên chuỗi dừng sau 2 amino acid.
? Người ta tổng hợp mRNA nhân tạo chỉ gồm U (poly U) cho vào dịch chiết tế bào, thu được chuỗi chỉ gồm Phe. Kết luận rút ra là
= codon UUU mã hóa amino acid Phe
- codon AAA mã hóa amino acid Phe
- amino acid Phe được tạo thành từ U
- mỗi nucleotide U mã hóa một amino acid Phe
> Thí nghiệm của Nirenberg năm 1961 mở đầu cho việc giải mã di truyền.
? Nếu mỗi amino acid chỉ do 2 nucleotide mã hóa thì
= chỉ có 16 tổ hợp, không đủ mã hóa 20 loại amino acid
- có 64 tổ hợp, thừa đủ để mã hóa 20 loại amino acid
- có 8 tổ hợp, không đủ mã hóa 20 loại amino acid
- số loại protein sẽ nhiều hơn hiện nay
> 4² = 16, nhỏ hơn 20. Vì vậy cần ít nhất bộ ba: 4³ = 64.
?ds Chuỗi beta hemoglobin của người bình thường có amino acid thứ 6 là Glu (codon GAG). Người bệnh hồng cầu hình liềm có amino acid thứ 6 là Val (codon GUG).
+ Codon GAG và GUG khác nhau ở một nucleotide. > A đổi thành U ở vị trí thứ hai.
+ Thay đổi một amino acid có thể gây bệnh nặng. > Hemoglobin bất thường làm hồng cầu cong hình liềm.
- Bộ ba tương ứng trên mạch khuôn của người bình thường là GAG. > Mạch khuôn là CTC.
- Chuỗi beta của người bệnh ngắn hơn bình thường. > Chỉ thay một amino acid, số amino acid không đổi.
?so Một gene dài 408 nm, toàn bộ mã hóa (kể cả codon kết thúc). Mỗi cặp nucleotide dài 0,34 nm. Tính số amino acid của chuỗi polypeptide vừa tổng hợp. | 399 | amino acid
> 408 : 0,34 = 1 200 cặp; 1 200 : 3 = 400 codon; trừ codon kết thúc còn 399.
?tl Nấm độc tán trắng chứa chất ức chế RNA polymerase. Giải thích vì sao người ăn phải nấm này bị suy gan.
> Khi RNA polymerase bị ức chế, tế bào gan không phiên mã được, không tạo mRNA nên không tổng hợp được protein, kể cả enzyme cần cho sự sống. Tế bào gan hoạt động mạnh, hấp thu nhiều chất độc nên chết hàng loạt, dẫn tới suy gan và có thể tử vong. Tuyệt đối không ăn nấm lạ.
?tl Trình bày vì sao các sinh vật dùng chung bộ mã di truyền được coi là bằng chứng về nguồn gốc chung.
> Từ vi khuẩn tới người, cùng một codon hầu như đều ứng với cùng một amino acid, trong khi về lí thuyết có vô số cách ghép 64 codon với 20 loại amino acid. Sự trùng khớp này khó có thể ngẫu nhiên; giải thích hợp lí nhất là mọi sinh vật thừa hưởng bộ mã từ một tổ tiên chung.
""")
