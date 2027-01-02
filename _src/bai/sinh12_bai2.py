from sinh12 import bai
B = bai(2, "Gene, quá trình truyền đạt thông tin di truyền và hệ gene", "📜", """
🧩 | Gene | Khái niệm, cấu trúc, phân loại
🌐 | Hệ gene | Giải trình tự hệ gene người và ứng dụng
✍️ | Phiên mã | Các loại RNA, phiên mã ngược
🏭 | Dịch mã | Mã di truyền, tổng hợp protein
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Gene
: a) Gene là một đoạn phân tử DNA mang thông tin quy định sản phẩm là [[chuỗi polypeptide hoặc RNA|lipid hoặc đường|chỉ riêng protein]].
: b) Gene gồm 3 vùng: vùng điều hoà, vùng [[mã hoá|nhân|tâm động]] và vùng kết thúc.
: c) Ở sinh vật nhân thực, vùng mã hoá thường không liên tục, gồm các đoạn mã hoá [[exon|intron|operon]] xen kẽ các đoạn không mã hoá [[intron|exon|codon]].
: d) Gene quy định sản phẩm tham gia cấu trúc, chức năng của tế bào là gene cấu trúc; gene có sản phẩm kiểm soát hoạt động của gene khác là gene [[điều hoà|phân mảnh|lặn]].
@ Hoạt động 2. Hệ gene
: a) Hệ gene là toàn bộ [[vật chất di truyền (DNA)|protein|RNA]] trong tế bào của một sinh vật.
: b) Hệ gene người có khoảng [[3,2 tỉ|3,2 triệu|46]] cặp nucleotide, chứa khoảng [[21 nghìn|21 triệu|210]] gene mã hoá protein.
% Y học | Pháp y | Nghiên cứu tiến hoá
* Tìm gene gây bệnh, tạo thuốc hướng đích :: Y học
* Xác định huyết thống, danh tính nạn nhân :: Pháp y
* So sánh trình tự DNA để biết quan hệ họ hàng giữa các loài :: Nghiên cứu tiến hoá
@ Hoạt động 3. Phiên mã
: a) Phiên mã là quá trình tổng hợp [[RNA|DNA|protein]] dựa trên mạch khuôn có chiều [[3’ → 5’|5’ → 3’]] của gene, nhờ enzyme [[RNA polymerase|DNA polymerase|ligase]].
: b) Nguyên tắc bổ sung: A khuôn – [[U|T|G]], T khuôn – A, G khuôn – C, C khuôn – G.
: c) Ở nhân thực, tiền mRNA được cắt bỏ [[intron|exon|mã mở đầu]], nối các [[exon|intron|promoter]] thành mRNA trưởng thành.
% mRNA | tRNA | rRNA
* Làm khuôn cho dịch mã :: mRNA
* Vận chuyển amino acid, mang bộ ba đối mã :: tRNA
* Cùng protein cấu tạo nên ribosome :: rRNA
! phiên mã ngược là tổng hợp DNA dựa trên khuôn RNA nhờ enzyme phiên mã ngược. Có ở một số virus (HIV) và ở enzyme telomerase của tế bào nhân thực.
@ Hoạt động 4. Mã di truyền và dịch mã
: a) Mã di truyền là mã [[bộ ba|bộ đôi|bộ bốn]], đọc liên tục từ một điểm xác định, không gối lên nhau.
: b) Nhiều bộ ba cùng mã hoá một amino acid là tính [[thoái hoá|phổ biến|đặc hiệu]]; một bộ ba chỉ mã hoá một amino acid là tính [[đặc hiệu|thoái hoá|phổ biến]].
: c) Bộ ba mở đầu là [[AUG|UAA|UUU]]; các bộ ba kết thúc là UAA, UAG, [[UGA|UGG|GUA]].
: d) Ribosome dịch chuyển trên mRNA theo chiều [[5’ → 3’|3’ → 5’]], mỗi bước một bộ ba.
! gene (DNA) → phiên mã → mRNA → dịch mã → polypeptide (protein) → tính trạng.
@@ II. Luyện tập
@ Bài 1. Từ gene đến polypeptide
Mạch khuôn: 3’-TAC AAA CCG ATT-5’. Cho biết AUG: Met; UUU: Phe; GGC: Gly; UAA: kết thúc.
: a) mRNA là 5’-AUG [[UUU|AAA|TTT]] GGC [[UAA|AUU|TAA]]-3’.
: b) Trình tự amino acid là [[Met – Phe – Gly|Met – Gly – Phe|Phe – Gly]].
: c) Đối mã khớp với codon UUU là [[3’-AAA-5’|3’-UUU-5’|3’-TTT-5’]].
@ Bài 2. Phiên mã hay dịch mã?
% Phiên mã | Dịch mã | Tái bản DNA
* Khuôn là một mạch của gene, tạo RNA :: Phiên mã
* Xảy ra ở ribosome trong tế bào chất :: Dịch mã
* Cả hai mạch DNA đều làm khuôn :: Tái bản DNA
* Codon khớp bổ sung với đối mã :: Dịch mã
@w Bài 3. Nhận xét định nghĩa gene
Một bạn viết: "Gene là một đoạn DNA mang thông tin quy định một loại protein". Định nghĩa này đã đầy đủ chưa? Vì sao?
> Chưa đầy đủ. Sản phẩm của gene có thể là chuỗi polypeptide hoặc là RNA (tRNA, rRNA…). Một protein có thể gồm nhiều chuỗi polypeptide do nhiều gene quy định. Nên viết: gene là một đoạn phân tử DNA mang thông tin quy định một chuỗi polypeptide hoặc một phân tử RNA.
@@ III. Vận dụng
@w Bài 4. Lợi ích của gene phân mảnh
Gene phân mảnh đem lại lợi ích gì cho sinh vật nhân thực?
> Từ một tiền mRNA có thể nối các exon theo nhiều cách khác nhau, tạo nhiều loại mRNA và nhiều loại polypeptide, nên số gene ít mà số loại protein nhiều. Intron còn có thể chứa trình tự điều hoà, làm giảm tác hại của đột biến xảy ra ở intron và tạo điều kiện trao đổi exon hình thành gene mới trong tiến hoá.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Gene là một đoạn phân tử DNA mang thông tin quy định
= một chuỗi polypeptide hoặc một phân tử RNA
- toàn bộ đặc điểm của một cơ thể sinh vật
- một phân tử lipid hoặc một phân tử đường
- cấu trúc của mọi loại protein trong tế bào
> Sản phẩm của gene là RNA hoặc chuỗi polypeptide.
? Vùng nào của gene là nơi RNA polymerase nhận biết và liên kết để khởi đầu phiên mã?
= Vùng điều hoà
- Vùng mã hoá
- Vùng kết thúc
- Các đoạn intron
> Vùng điều hoà chứa promoter.
? Đoạn không mã hoá amino acid nằm xen trong vùng mã hoá của gene nhân thực gọi là
= intron
- exon
- promoter
- codon
> Gene chứa intron là gene phân mảnh.
? Toàn bộ vật chất di truyền trong tế bào của một sinh vật gọi là
= hệ gene
- kiểu hình
- vốn gene
- operon
> Ở người, hệ gene có khoảng 3,2 tỉ cặp nucleotide.
? Enzyme chính tham gia phiên mã là
= RNA polymerase
- DNA polymerase
- ligase
- enzyme giới hạn
> RNA polymerase tách mạch và tổng hợp RNA theo chiều 5’ → 3’.
? Loại RNA nào vận chuyển amino acid tới ribosome?
= tRNA
- mRNA
- rRNA
- tiền mRNA
> tRNA mang amino acid ở đầu 3’ và có bộ ba đối mã.
? Loại RNA làm khuôn cho dịch mã là
= mRNA
- tRNA
- rRNA
- RNA mồi
> mRNA có dạng mạch thẳng, mang các codon.
? Mạch khuôn của gene có đoạn 3’-TACGGA-5’. Đoạn mRNA tương ứng là
= 5’-AUGCCU-3’
- 5’-ATGCCT-3’
- 3’-AUGCCU-5’
- 5’-UACGGA-3’
> A–U, T–A, G–C; ngược chiều với mạch khuôn.
? Bộ ba mở đầu trên mRNA là
= 5’-AUG-3’
- 5’-UAA-3’
- 5’-UAG-3’
- 5’-UGA-3’
> AUG mã hoá Met (nhân thực) hoặc fMet (vi khuẩn).
? Bộ ba nào sau đây là bộ ba kết thúc?
= 5’-UAG-3’
- 5’-UGG-3’
- 5’-AUG-3’
- 5’-GAU-3’
> Ba bộ ba kết thúc: UAA, UAG, UGA.
? Hầu hết các loài sinh vật đều dùng chung một bộ mã di truyền. Đây là tính
= phổ biến
- thoái hoá
- đặc hiệu
- liên tục
> Là bằng chứng về nguồn gốc chung của sinh giới.
? Dịch mã diễn ra ở
= ribosome
- nhân tế bào
- màng sinh chất
- bộ máy Golgi
> Ribosome trượt trên mRNA, nối các amino acid.
? Quá trình tổng hợp DNA từ khuôn RNA gọi là
= phiên mã ngược
- phiên mã
- dịch mã
- tái bản
> Xảy ra nhờ enzyme phiên mã ngược, ví dụ ở HIV.
? Trong dịch mã, liên kết hình thành giữa các amino acid là
= liên kết peptide
- liên kết hydrogen
- liên kết phosphodiester
- liên kết glycosidic
> Ribosome xúc tác tạo liên kết peptide.
? Nhiều ribosome cùng dịch mã trên một mRNA gọi là
= polyribosome
- polypeptide
- polymerase
- chromosome
> Nhờ đó tổng hợp được nhiều chuỗi polypeptide giống nhau trong thời gian ngắn.
?ds Xét cấu trúc gene.
+ Gene nhân sơ thường có vùng mã hoá liên tục. > Không có intron.
- Mọi đoạn trong vùng mã hoá của gene phân mảnh đều được dịch mã. > Các intron bị cắt bỏ.
+ Vùng kết thúc mang tín hiệu kết thúc phiên mã. > Nằm ở cuối gene.
- Gene điều hoà là gene không tạo ra sản phẩm. > Sản phẩm của nó kiểm soát gene khác.
?ds Xét phiên mã.
+ Chỉ một mạch của gene được dùng làm khuôn. > Mạch có chiều 3’ → 5’.
- RNA được tổng hợp theo chiều 3’ → 5’. > Chiều 5’ → 3’.
+ Ở nhân thực, mRNA trưởng thành đi ra tế bào chất để dịch mã. > Qua lỗ màng nhân.
- Sản phẩm của phiên mã luôn là mRNA. > Có cả tRNA, rRNA.
?ds Xét mã di truyền.
+ Có 64 bộ ba, trong đó 61 bộ ba mã hoá amino acid. > 3 bộ ba kết thúc.
- Một bộ ba có thể mã hoá nhiều loại amino acid khác nhau. > Mã có tính đặc hiệu.
+ Mã được đọc theo từng bộ ba, không gối lên nhau. > Từ một điểm xác định.
- Bộ ba kết thúc mã hoá amino acid cuối cùng. > Không mã hoá amino acid nào.
?tl Phân biệt cấu trúc và chức năng của mRNA, tRNA và rRNA.
> mRNA: mạch đơn thẳng, mang các codon, làm khuôn cho dịch mã.<br>tRNA: mạch đơn tự gấp, có đoạn bắt cặp bổ sung, một đầu gắn amino acid, có bộ ba đối mã; vận chuyển amino acid và khớp với codon.<br>rRNA: mạch đơn có nhiều vùng xoắn kép cục bộ; cùng protein cấu tạo nên ribosome, tham gia xúc tác tạo liên kết peptide.
?tl Mã di truyền là gì? Trình bày các đặc điểm của mã di truyền.
> Mã di truyền là trình tự nucleotide trên gene (và mRNA) quy định trình tự amino acid trong chuỗi polypeptide.<br>Đặc điểm: mã bộ ba; đọc liên tục từ điểm xác định, không gối nhau; tính đặc hiệu (một bộ ba mã hoá một amino acid); tính thoái hoá (nhiều bộ ba cùng mã hoá một amino acid); tính phổ biến (hầu hết các loài dùng chung).
# lt | Luyện tập tổng hợp | Trung bình | 40
? Vùng mã hoá của mRNA trưởng thành có 1 200 nucleotide, kể cả mã mở đầu và mã kết thúc. Chuỗi polypeptide vừa tổng hợp có
= 399 amino acid
- 400 amino acid
- 398 amino acid
- 1 200 amino acid
> 1 200 : 3 = 400 codon, trừ mã kết thúc còn 399 (tính cả Met mở đầu).
? Ở vi khuẩn, dịch mã có thể bắt đầu khi phiên mã chưa kết thúc vì
= không có màng nhân ngăn cách hai quá trình
- mRNA của vi khuẩn được cắt intron rất nhanh
- ribosome của vi khuẩn nằm trong nhân tế bào
- vi khuẩn không cần tRNA để dịch mã
> Cả hai diễn ra trong tế bào chất.
? Một tiền mRNA có 4 exon và 3 intron. Để tạo các mRNA khác nhau từ tiền mRNA này, tế bào
= nối các exon theo những cách khác nhau
- dịch mã cả exon lẫn intron
- thay đổi trình tự gene gốc
- phiên mã từ cả hai mạch của gene
> Cắt nối thay thế giúp một gene tạo nhiều sản phẩm.
? tRNA có đối mã 3’-UAC-5’ sẽ khớp với codon
= 5’-AUG-3’
- 5’-UAC-3’
- 5’-GUA-3’
- 5’-CAU-3’
> A–U, U–A, C–G; đối mã và codon ngược chiều nhau.
? So sánh trình tự hệ gene người với tinh tinh và khỉ Rhesus cho thấy người giống tinh tinh hơn. Điều này cho phép kết luận
= người và tinh tinh có quan hệ họ hàng gần hơn
- người được hình thành trực tiếp từ tinh tinh ngày nay
- người và khỉ Rhesus không có tổ tiên chung
- hệ gene của người lớn hơn của tinh tinh
> Hệ gene càng giống nhau, quan hệ càng gần.
? HIV dùng enzyme phiên mã ngược để
= tạo DNA từ RNA của virus rồi cài vào DNA tế bào chủ
- tạo RNA từ DNA của tế bào chủ rồi đem đi dịch mã
- dịch mã trực tiếp RNA của virus thành DNA
- phân huỷ toàn bộ DNA của tế bào chủ
> Thuốc ức chế enzyme này được dùng trong điều trị HIV.
? Telomerase có vai trò ở tế bào nhân thực là
= kéo dài đầu mút của nhiễm sắc thể
- cắt bỏ intron khỏi tiền mRNA
- nối các đoạn Okazaki với nhau
- gắn amino acid vào tRNA
> Dùng khuôn RNA có sẵn trong enzyme để tổng hợp DNA đầu mút.
? Đặc điểm nào là chung cho tái bản DNA và phiên mã?
= Mạch mới kéo dài theo chiều 5’ → 3’
- Cả hai mạch DNA đều làm khuôn
- Đều cần đoạn mồi để khởi đầu
- Nguyên liệu đều là A, T, G, C
> Phiên mã dùng một mạch khuôn, không cần mồi, nguyên liệu A, U, G, C.
? Từ ba loại nucleotide A, U, G có thể tạo ra bao nhiêu loại codon mã hoá amino acid?
= 24
- 27
- 26
- 9
> 3³ = 27, trừ UAA, UAG, UGA còn 24.
? Dữ liệu giải trình tự hệ gene người không được dùng trực tiếp để
= thay đổi số lượng NST trong tế bào trưởng thành
- xác định danh tính nạn nhân trong thảm hoạ
- chọn thuốc phù hợp với đột biến của khối u
- tìm hiểu nguồn gốc các quần thể người
> Ba ứng dụng còn lại thuộc pháp y, y học, tiến hoá.
?ds Mạch khuôn của một đoạn gene: 3’-TAC GTA CGC TTT ATC-5’.
+ mRNA là 5’-AUG CAU GCG AAA UAG-3’. > Phiên mã theo nguyên tắc bổ sung.
+ Đoạn này mã hoá 4 amino acid. > Codon thứ năm UAG là mã kết thúc.
- mRNA có 5 nucleotide loại G. > A U G, C A U, G C G, A A A, U A G: G = 1 + 0 + 2 + 0 + 1 = 4.
- Mạch còn lại của gene là 5’-AUG CAU GCG AAA UAG-3’. > Mạch DNA có T thay U.
?ds Quan sát kết quả so sánh gene và mRNA trưởng thành: gene có vùng mã hoá dài 5 000 cặp nucleotide, mRNA trưởng thành chỉ dài 1 500 nucleotide.
+ Đây là gene của sinh vật nhân thực. > Có intron lớn bị cắt bỏ.
+ Các intron dài tổng cộng khoảng 3 500 cặp nucleotide. > 5 000 − 1 500.
- Gene bị mất 3 500 cặp nucleotide sau phiên mã. > Chỉ tiền mRNA bị cắt, gene không đổi.
- Chuỗi polypeptide có nhiều hơn 500 amino acid. > 1 500 : 3 = 500 codon, gồm cả mã kết thúc.
?so Một gene không phân mảnh có vùng mã hoá dài 900 cặp nucleotide, tính cả mã mở đầu và mã kết thúc. Khi dịch mã một chuỗi polypeptide, cần bao nhiêu lượt tRNA mang amino acid? | 299 | lượt
> 900 : 3 = 300 codon; trừ mã kết thúc còn 299.
?so Gene phiên mã 4 lần, mỗi mRNA có 5 ribosome trượt qua một lần. Có bao nhiêu chuỗi polypeptide được tạo ra? | 20 | chuỗi
> 4 · 5 = 20.
?so Một mRNA có 1 500 nucleotide với tỉ lệ A : U : G : C = 2 : 1 : 1 : 1. Số nucleotide loại A là bao nhiêu? | 600 | nucleotide
> 1 500 · 2 : 5 = 600.
?so Mạch khuôn của gene có A = 200, T = 300, G = 250, C = 150. mRNA tổng hợp từ gene không phân mảnh này có bao nhiêu U? | 200 | nucleotide
> U của mRNA bổ sung với A của mạch khuôn: 200.
?tl Trình bày diễn biến của quá trình dịch mã.
> Hoạt hoá amino acid: nhờ enzyme và ATP, amino acid gắn với tRNA tương ứng.<br>Khởi đầu: tiểu đơn vị bé của ribosome gắn với mRNA, tRNA mang Met khớp với AUG, tiểu đơn vị lớn gắn vào.<br>Kéo dài: tRNA mang amino acid tiếp theo khớp codon; liên kết peptide hình thành; ribosome dịch một codon theo chiều 5’ → 3’; lặp lại.<br>Kết thúc: gặp mã kết thúc, chuỗi polypeptide được giải phóng, hai tiểu đơn vị tách ra; chuỗi được cắt Met mở đầu và gấp xoắn.
?tl Vẽ và giải thích sơ đồ quan hệ DNA – RNA – protein.
> DNA –(tái bản)→ DNA; DNA –(phiên mã)→ mRNA –(dịch mã)→ protein → tính trạng; RNA –(phiên mã ngược)→ DNA.<br>Trình tự nucleotide mạch khuôn của gene quy định trình tự nucleotide mRNA, từ đó quy định trình tự amino acid; protein thực hiện chức năng, biểu hiện thành tính trạng. Phiên mã ngược xảy ra ở một số virus và ở telomerase.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một mRNA nhân tạo chỉ gồm U và G, được tổng hợp ngẫu nhiên với tỉ lệ U : G = 3 : 1. Tỉ lệ codon UUG là
= 9/64
- 27/64
- 3/64
- 1/64
> (3/4)·(3/4)·(1/4) = 9/64.
? Người ta chèn gene insulin của người lấy trực tiếp từ nhân tế bào vào vi khuẩn. Vi khuẩn tạo ra protein sai vì
= vi khuẩn không cắt bỏ được intron
- vi khuẩn dùng bộ mã di truyền khác hẳn
- vi khuẩn không có RNA polymerase
- vi khuẩn không có ribosome
> Cần dùng DNA tổng hợp bằng phiên mã ngược từ mRNA trưởng thành.
? Thuốc X gắn vào ribosome vi khuẩn, ngăn tRNA vào ribosome. Thuốc X ức chế trực tiếp
= dịch mã
- phiên mã
- tái bản DNA
- phiên mã ngược
> Nhiều kháng sinh như tetracycline tác động theo cách này.
?ds Gene M có một mạch trình tự 5’-ATG GCC TTT TGA-3’ là mạch mã hoá (không làm khuôn).
+ mRNA là 5’-AUG GCC UUU UGA-3’. > mRNA giống mạch mã hoá, thay T bằng U.
+ Chuỗi polypeptide có 3 amino acid. > UGA là mã kết thúc.
- Mạch khuôn là 5’-TAC CGG AAA ACT-3’. > Phải viết 3’-TAC CGG AAA ACT-5’.
- Nếu nucleotide thứ 9 (T) đổi thành C thì chuỗi mất một amino acid. > UUU và UUC đều mã hoá Phe.
?so Một chuỗi polypeptide hoàn chỉnh (đã cắt Met mở đầu) có 198 amino acid. Vùng mã hoá của gene không phân mảnh tương ứng dài bao nhiêu cặp nucleotide (tính cả mã mở đầu, mã kết thúc)? | 600 | cặp nucleotide
> 198 + 1 (Met) + 1 (kết thúc) = 200 codon; 200 · 3 = 600.
?tl Bệnh hồng cầu hình liềm do một thay đổi ở gene β-globin: mạch khuôn CTC thành CAC. Giải thích chuỗi sự kiện từ gene đến triệu chứng.
> Mạch khuôn 3’-CTC-5’ thành 3’-CAC-5’ nên codon GAG (Glu) thành GUG (Val). Chuỗi β-globin thay một amino acid, hemoglobin bất thường dễ kết dính khi thiếu oxygen, hồng cầu biến dạng hình liềm, dễ vỡ, gây thiếu máu, tắc mạch, đau và tổn thương cơ quan.
?tl Xét nghiệm SARS-CoV-2 bằng RT-PCR cần dùng enzyme phiên mã ngược. Giải thích vì sao và nêu các bước chính.
> Vật chất di truyền của SARS-CoV-2 là RNA, còn PCR chỉ nhân bản DNA. Các bước: tách RNA từ mẫu dịch hầu họng; dùng enzyme phiên mã ngược tổng hợp DNA bổ sung; nhân bản đoạn đặc trưng của virus bằng PCR với mồi đặc hiệu; phát hiện tín hiệu huỳnh quang. Có tín hiệu nghĩa là mẫu có RNA của virus.
""")
