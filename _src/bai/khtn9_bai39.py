from k9 import bai
B = bai(39, "Tái bản DNA và phiên mã tạo RNA", "🖨️", """
🖨️ | Tái bản DNA | Một DNA mẹ tạo hai DNA con giống hệt
⚖️ | Nguyên tắc | Bổ sung; mỗi DNA con có một mạch cũ, một mạch mới
📝 | Phiên mã | Tổng hợp RNA từ mạch khuôn của gene
🔢 | Tính toán | Số DNA con, trình tự mRNA
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Quá trình tái bản DNA
: a) Bước 1: hai mạch của DNA mẹ [[tách nhau ra|xoắn chặt lại|bị cắt thành từng nucleotide]].
: b) Bước 2: các nucleotide tự do trong môi trường liên kết với nucleotide trên [[cả hai mạch khuôn|một mạch khuôn|không mạch nào]] theo nguyên tắc bổ sung: A với [[T|G]], G với [[C|A]].
: c) Bước 3: tạo thành [[hai|một|bốn]] phân tử DNA con, rồi đóng xoắn.
: d) Trong mỗi DNA con có [[một mạch của DNA mẹ và một mạch mới|hai mạch hoàn toàn mới|hai mạch của DNA mẹ]].
! DNA tái bản trước khi tế bào phân chia, nhờ đó thông tin di truyền được truyền nguyên vẹn cho tế bào con.
@ Hoạt động 2. Thực hành tái bản
DNA mẹ có trình tự như hình. Hãy xác định hai DNA con.{{dna("ATCGGA")}}
: a) Mạch mới được tổng hợp trên mạch khuôn 1 có trình tự [[TAGCCT|ATCGGA|UAGCCU]].
: b) Mạch mới được tổng hợp trên mạch khuôn 2 có trình tự [[ATCGGA|TAGCCT|AUCGGA]].
: c) Hai DNA con [[giống nhau và giống DNA mẹ|khác nhau|chỉ giống nhau một nửa]].
! nhờ tái bản, thông tin di truyền được truyền nguyên vẹn từ tế bào mẹ sang hai tế bào con.
@ Hoạt động 3. Quá trình phiên mã
: a) Phiên mã là quá trình tổng hợp [[RNA|DNA|protein]] dựa trên trình tự của gene.
: b) Khi phiên mã, chỉ [[một mạch|hai mạch]] của gene được dùng làm khuôn.
: c) Nguyên tắc bổ sung khi phiên mã: A khuôn với [[U|T]], T khuôn với [[A|U]], G với C, C với G.
: d) Ở sinh vật nhân thực, phiên mã diễn ra chủ yếu trong [[nhân tế bào|tế bào chất|màng tế bào]].
! kết quả của phiên mã là một phân tử RNA: mRNA, tRNA hoặc rRNA.
@ Hoạt động 4. Viết trình tự mRNA
Mạch khuôn của gene: 3’ – TACGGATTC – 5’
: a) Ba nucleotide đầu của mRNA là [[AUG|TAC|ATG|UAC]].
: b) Ba nucleotide tiếp theo là [[CCU|GGA|CCT|GGU]].
: c) Ba nucleotide cuối là [[AAG|TTC|UUC|AAC]].
! trình tự mRNA giống mạch không làm khuôn của gene, chỉ thay T bằng U.
@@ II. Luyện tập
@ Bài 1. Tái bản hay phiên mã?
% Tái bản DNA | Phiên mã
* Tạo ra hai phân tử DNA con :: Tái bản DNA
* Chỉ dùng một mạch của gene làm khuôn :: Phiên mã
* Dùng nucleotide loại U từ môi trường :: Phiên mã
* Cả hai mạch DNA đều làm khuôn :: Tái bản DNA
* Diễn ra trước khi tế bào phân chia :: Tái bản DNA
* Sản phẩm là phân tử một mạch :: Phiên mã
@ Bài 2. Tính toán đơn giản
Một gene có 1 200 cặp nucleotide.
: a) Gene tái bản một lần tạo ra 2 gene con, mỗi gene con có [[1 200|600|2 400]] cặp nucleotide.
: b) Môi trường cung cấp cho lần tái bản đó [[2 400|1 200|4 800]] nucleotide tự do.
: c) Gene phiên mã một lần tạo phân tử RNA có [[1 200|600|2 400]] nucleotide.
@w Bài 3. Ý nghĩa
Nêu ý nghĩa di truyền của quá trình tái bản DNA và quá trình phiên mã.
> Tái bản DNA: tạo ra các DNA giống nhau để chia đều cho tế bào con, giúp thông tin di truyền được truyền nguyên vẹn qua các thế hệ tế bào và cơ thể.<br>Phiên mã: chuyển thông tin di truyền từ gene sang RNA, là bước đầu để gene biểu hiện thành protein và tính trạng.
@@ III. Vận dụng
@w Bài 4. Nếu không có tái bản DNA
Khi vết thương ở da liền lại, các tế bào da phân chia liên tục. Điều gì xảy ra nếu tế bào phân chia mà DNA không tái bản?
> Mỗi lần phân chia, lượng DNA trong tế bào con giảm đi một nửa, tế bào con thiếu gene nên không tạo đủ protein và không hoạt động bình thường được. Nhờ DNA tái bản trước khi phân chia, hai tế bào con đều nhận đủ thông tin di truyền giống tế bào mẹ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Tái bản DNA là quá trình
= tạo ra hai phân tử DNA con giống DNA mẹ
- tạo ra phân tử RNA từ mạch khuôn của gene
- tạo ra chuỗi polypeptide từ mRNA
- phân giải DNA thành các nucleotide
> Hai ý tiếp theo mô tả phiên mã và dịch mã.
? Khi DNA tái bản, các nucleotide tự do liên kết với nucleotide trên mạch khuôn theo nguyên tắc
= bổ sung: A với T, G với C
- bổ sung: A với G, T với C
- ngẫu nhiên, không theo quy luật
- các nucleotide cùng loại liên kết với nhau
> Nhờ nguyên tắc bổ sung, hai DNA con giống nhau và giống DNA mẹ.
? Sau khi DNA tái bản, mỗi DNA con có
= một mạch của DNA mẹ và một mạch mới tổng hợp
- hai mạch mới tổng hợp hoàn toàn
- hai mạch đều của DNA mẹ
- một nửa chiều dài so với DNA mẹ
> Giữ lại một nửa của DNA mẹ trong mỗi DNA con.
? Một phân tử DNA tái bản một lần tạo ra
= 2 phân tử DNA con
- 1 phân tử DNA con
- 4 phân tử DNA con
- 3 phân tử DNA con
> Mỗi mạch của DNA mẹ làm khuôn tạo ra một DNA con.
? Phiên mã là quá trình tổng hợp
= RNA
- DNA
- protein
- lipid
> Thông tin từ gene được chuyển sang RNA.
? Khi phiên mã, nucleotide loại A trên mạch khuôn liên kết với nucleotide tự do loại
= U
- T
- G
- C
> RNA không có T, A khuôn bắt cặp với U.
? Trong quá trình phiên mã, số mạch của gene được dùng làm khuôn là
= 1
- 2
- 3
- 4
> Chỉ một mạch (mạch khuôn) được dùng.
? Ở tế bào nhân thực, tái bản DNA diễn ra chủ yếu ở
= nhân tế bào
- ribosome
- màng tế bào
- không bào
> DNA nằm chủ yếu trong nhân. Ti thể, lục lạp cũng có DNA riêng.
? Mạch khuôn của gene có trình tự 3’…TAC…5’. Đoạn mRNA tương ứng là
= 5’…AUG…3’
- 5’…ATG…3’
- 5’…UAC…3’
- 5’…TAC…3’
> T–A, A–U, C–G.
? Mạch khuôn của DNA có đoạn …A T G C A… Đoạn tương ứng trên mạch mới được tổng hợp là
= …T A C G T…
- …A T G C A…
- …U A C G U…
- …T A G C T…
> A liên kết với T, G liên kết với C.
? Enzyme tham gia tổng hợp RNA trong phiên mã là
= RNA polymerase
- amylase
- lipase
- pepsin
> Enzyme này tách mạch gene và nối các nucleotide thành RNA.
? Ý nghĩa của tái bản DNA là
= truyền thông tin di truyền nguyên vẹn qua các thế hệ tế bào
- cung cấp năng lượng cho mọi hoạt động của tế bào
- tạo ra các tính trạng hoàn toàn mới ở mỗi tế bào
- giảm số lượng nhiễm sắc thể trong tế bào con
> Mỗi tế bào con nhận được bộ DNA như tế bào mẹ.
? Nguyên liệu để tái bản DNA là các nucleotide tự do loại
= A, T, G, C
- A, U, G, C
- chỉ A và T
- chỉ G và C
> Môi trường nội bào cung cấp đủ 4 loại nucleotide.
? Sản phẩm của phiên mã <b>không</b> thể là
= DNA
- mRNA
- tRNA
- rRNA
> Cả ba loại RNA đều là sản phẩm của phiên mã.
? Giai đoạn đầu tiên của cả tái bản DNA và phiên mã là
= hai mạch của DNA tách nhau ra
- các amino acid liên kết với nhau
- phân tử DNA bị cắt đôi theo chiều ngang
- RNA rời khỏi nhân tế bào
> Hai mạch phải tách ra để nucleotide tự do bắt cặp với mạch khuôn.
?ds Xét quá trình tái bản DNA.
+ Hai DNA con giống nhau và giống DNA mẹ. > Nhờ nguyên tắc bổ sung.
- Chỉ một mạch của DNA mẹ được dùng làm khuôn. > Cả hai mạch đều làm khuôn.
+ Tái bản DNA diễn ra trước khi tế bào phân chia. > Ở kì trung gian của chu kì tế bào.
- Mạch mới được tạo từ các amino acid. > Mạch mới được tạo từ các nucleotide.
?ds Xét quá trình phiên mã.
+ mRNA tạo ra có trình tự bổ sung với mạch khuôn của gene. > A–U, T–A, G–C, C–G.
- Sau phiên mã, gene bị phân hủy. > Hai mạch gene đóng xoắn trở lại, gene có thể phiên mã nhiều lần.
+ Một gene có thể tạo ra nhiều phân tử RNA. > Gene phiên mã nhiều lần.
- Phiên mã tạo ra RNA có hai mạch. > RNA tạo ra là một mạch.
?ds Đoạn gene có mạch khuôn 3’ – TACAAG – 5’.
+ Mạch còn lại của gene là 5’ – ATGTTC – 3’. > Theo nguyên tắc bổ sung A–T, G–C.
+ mRNA là 5’ – AUGUUC – 3’. > Bổ sung với mạch khuôn, dùng U thay T.
- mRNA có 3 nucleotide loại T. > RNA không có T.
- Số nucleotide của mRNA gấp đôi mạch khuôn. > Bằng nhau, cùng có 6 nucleotide.
?tl So sánh tái bản DNA và phiên mã về mạch khuôn, nguyên liệu và kết quả.
> {{bang(" | Tái bản DNA | Phiên mã;;Mạch khuôn | Cả hai mạch của DNA | Một mạch của gene;;Nguyên liệu | Nucleotide A, T, G, C | Nucleotide A, U, G, C;;Kết quả | Hai DNA con giống DNA mẹ | Một phân tử RNA")}}
?tl Một mạch của gene (mạch khuôn) có trình tự 3’ – TACCGTTAAGCA – 5’. Viết trình tự mạch còn lại và trình tự mRNA.
> Mạch còn lại: 5’ – ATGGCAATTCGT – 3’<br>mRNA: 5’ – AUGGCAAUUCGU – 3’
# lt | Luyện tập tổng hợp | Trung bình | 40
? Một mạch cũ trong DNA con có trình tự …G G A T C A…. Mạch mới liên kết với nó có trình tự
= …C C T A G T…
- …G G A T C A…
- …C C U A G U…
- …A A G C T G…
> G liên kết với C, A liên kết với T.
? Một gene có 2 400 nucleotide tái bản 1 lần. Số nucleotide tự do môi trường cung cấp là
= 2 400
- 1 200
- 4 800
- 7 200
> Tạo ra 2 mạch mới, tổng số nucleotide mới bằng số nucleotide của gene.
? Một gene có 3 000 nucleotide phiên mã 1 lần. Số nucleotide của RNA (chưa qua xử lí) là
= 1 500
- 3 000
- 6 000
- 500
> RNA được tổng hợp từ một mạch của gene nên có 3 000 : 2 = 1 500 nucleotide.
? Phát biểu nào đúng về hai DNA con được tạo ra sau một lần tái bản?
= Giống nhau và giống DNA mẹ
- Một DNA gồm hai mạch cũ, một DNA gồm hai mạch mới
- Mỗi DNA con chỉ có một mạch
- Mỗi DNA con dài bằng nửa DNA mẹ
> Mỗi DNA con gồm một mạch cũ và một mạch mới, trình tự giống DNA mẹ.
? Đoạn mRNA có trình tự 5’ – AUGCCA – 3’ được phiên mã từ mạch khuôn
= 3’ – TACGGT – 5’
- 3’ – ATGCCA – 5’
- 3’ – UACGGU – 5’
- 3’ – TACCCA – 5’
> Mạch khuôn là DNA, bổ sung với mRNA: A–T, U–A, G–C, C–G.
? Một gene có A = T = 600, G = C = 900. Khi gene tái bản một lần, số nucleotide loại A môi trường cung cấp là
= 600
- 1 200
- 900
- 300
> Hai mạch mới có tổng số nucleotide mỗi loại bằng gene ban đầu.
? Tế bào gan và tế bào cơ của cùng một người có DNA giống nhau nhưng chức năng khác nhau vì
= các gene khác nhau được phiên mã ở mỗi loại tế bào
- tế bào gan có số lượng DNA nhiều gấp đôi tế bào cơ
- tế bào cơ không có nhân nên không có gene
- mỗi loại tế bào nhận DNA từ một người khác nhau
> Sự biểu hiện của gene ở mỗi loại tế bào khác nhau.
? mRNA có 150 A, 250 U, 300 G, 200 C. Số nucleotide loại A của gene tương ứng là
= 400
- 150
- 250
- 500
> A(gene) = A(mRNA) + U(mRNA) = 150 + 250 = 400.
? Nếu hai mạch DNA không tách nhau ra thì
= cả tái bản và phiên mã đều không thực hiện được
- chỉ tái bản không thực hiện được
- chỉ phiên mã không thực hiện được
- hai quá trình vẫn diễn ra bình thường
> Cả hai quá trình đều cần mạch khuôn lộ ra.
? Kháng sinh rifampicin ức chế RNA polymerase của vi khuẩn lao. Thuốc tiêu diệt vi khuẩn vì
= vi khuẩn không tạo được RNA nên không tổng hợp được protein
- vi khuẩn không còn DNA nên bị biến đổi thành tế bào người
- vi khuẩn bị mất nước nhanh nên tế bào co lại rồi chết
- vi khuẩn không hấp thụ được ánh sáng nên không quang hợp
> Thiếu RNA thì không có protein, vi khuẩn không sống được.
? Trong thí nghiệm, DNA mẹ có cả hai mạch đánh dấu màu đỏ, tái bản trong môi trường chỉ có nucleotide màu xanh. Sau 1 lần tái bản, mỗi DNA con có
= một mạch đỏ, một mạch xanh
- hai mạch đỏ
- hai mạch xanh
- mỗi mạch đều nửa đỏ nửa xanh
> Mỗi DNA con giữ lại một mạch của DNA mẹ.
? Kết quả thí nghiệm trên chứng tỏ
= mỗi DNA con giữ lại một mạch của DNA mẹ
- DNA mẹ bị phân hủy hoàn toàn sau tái bản
- chỉ một mạch của DNA mẹ làm khuôn
- hai mạch mới liên kết với nhau thành một DNA con
> Mạch đỏ là mạch cũ, mạch xanh là mạch mới tổng hợp.
?ds Một gene dài 306 nm, có A = 20%, tái bản một lần. Mỗi cặp nucleotide dài 0,34 nm.
+ Gene có 1 800 nucleotide. > 306 : 0,34 = 900 cặp.
+ Số nucleotide loại G của gene là 540. > G = 30% · 1 800.
- Môi trường cung cấp 3 600 nucleotide tự do. > Cung cấp 1 800 nucleotide, bằng số nucleotide của hai mạch mới.
+ Mỗi gene con cũng dài 306 nm. > Gene con giống gene mẹ.
?ds Một mRNA dài 1 200 nucleotide có A = 20%, U = 30%, G = 35%.
+ C chiếm 15%. > 100% − 20% − 30% − 35% = 15%.
+ mRNA có 180 nucleotide loại C. > 1 200 · 15% = 180.
- Gene tương ứng có 1 200 nucleotide. > Gene có hai mạch nên có 2 400 nucleotide.
- Tỉ lệ A của gene là 50%. > (20% + 30%) : 2 = 25%.
?so Có 3 phân tử DNA, mỗi phân tử tái bản một lần. Tính tổng số DNA con tạo thành. | 6 | phân tử
> 3 · 2 = 6.
?so Một gene phiên mã 6 lần. Có bao nhiêu phân tử RNA được tạo ra? | 6 | phân tử
> Mỗi lần phiên mã tạo một phân tử RNA nên có 6 phân tử.
?so Gene có 1 500 cặp nucleotide phiên mã 4 lần. Môi trường cung cấp bao nhiêu nucleotide? | 6000 | nucleotide
> Mỗi lần cần 1 500 nucleotide; 4 lần cần 1 500 · 4 = 6000.
?so Gene có 450 nucleotide loại G, tái bản một lần. Môi trường cung cấp bao nhiêu nucleotide loại G? | 450 | nucleotide
> Hai mạch mới có tổng số G bằng số G của gene là 450.
?tl Vì sao DNA con giống hệt DNA mẹ?
> Nhờ nguyên tắc bổ sung (A chỉ liên kết với T, G chỉ liên kết với C) nên mạch mới có trình tự được quy định chính xác bởi mạch khuôn. Mỗi DNA con giữ lại một mạch của DNA mẹ, mạch còn lại được tổng hợp đúng theo mạch khuôn đó.
?tl Gene X có 2 400 nucleotide, A = 2G. Tính số nucleotide mỗi loại của gene và số nucleotide mỗi loại môi trường cung cấp khi gene tái bản một lần.
> A + G = 1 200 và A = 2G nên G = C = 400, A = T = 800.<br>Tái bản một lần cần cung cấp A = T = 800, G = C = 400.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một đoạn mRNA có trình tự 5’ – AUGGCU – 3’. Mạch không làm khuôn của gene có trình tự
= 5’ – ATGGCT – 3’
- 5’ – TACCGA – 3’
- 5’ – AUGGCU – 3’
- 5’ – TCGGTA – 3’
> Mạch không làm khuôn và mRNA cùng bổ sung với mạch khuôn nên giống nhau, chỉ khác T thay cho U.
? Mạch khuôn của gene có A = 200, T = 300, G = 400, C = 100. Gene phiên mã một lần, số nucleotide loại U môi trường cung cấp là
= 200
- 300
- 400
- 100
> U của RNA bổ sung với A trên mạch khuôn.
? Một gene có 1 500 cặp nucleotide tái bản một lần. Tổng số nucleotide tự do môi trường cung cấp là
= 3 000
- 1 500
- 6 000
- 750
> Cần đủ để tạo hai mạch mới: 1 500 · 2.
? Ở giai đoạn mở đầu của phiên mã, enzyme RNA polymerase
= bám vào vùng điều hòa của gene và làm hai mạch DNA tách nhau
- nối hai phân tử DNA con lại với nhau
- mang amino acid tới ribosome
- cắt RNA thành từng nucleotide
> Sau đó enzyme di chuyển dọc mạch khuôn để tổng hợp RNA, tới tín hiệu kết thúc thì dừng.
?ds Một học sinh dùng mô hình giấy biểu diễn một lần tái bản DNA: mạch cũ màu vàng, nucleotide mới màu trắng.
+ Mỗi DNA con có một mạch vàng và một mạch trắng. > Mỗi mạch cũ làm khuôn cho một mạch mới.
- Có một DNA con gồm hai mạch vàng. > Hai mạch cũ đã tách nhau ra.
+ Hai DNA con có trình tự nucleotide giống nhau. > Do nguyên tắc bổ sung.
- Trên mô hình, nucleotide A màu vàng được ghép với G màu trắng. > A ghép với T.
?so Gene có 2 000 nucleotide phiên mã một lần. Phân tử RNA tạo ra có bao nhiêu nucleotide? | 1000 | nucleotide
> Chỉ một mạch làm khuôn: 2 000 : 2 = 1 000.
?tl Nếu trong tái bản DNA, một nucleotide bị lắp sai (ví dụ G bắt cặp với T) và không được sửa, hậu quả có thể là gì ở lần tái bản tiếp theo?
> Ở lần tái bản sau, mạch chứa nucleotide lắp sai làm khuôn và tạo ra một DNA con có cặp nucleotide khác ban đầu. Ví dụ vị trí vốn là G–C, nếu lắp thành G–T thì lần sau từ mạch T tạo cặp T–A. Cặp G–C đã thay bằng A–T, đó là đột biến gene, có thể làm thay đổi protein và tính trạng.
?tl Một gene có mạch khuôn A = 300, T = 200, G = 150, C = 350. a) Tính số nucleotide mỗi loại của mRNA. b) Tính số nucleotide mỗi loại của gene.
> a) mRNA: U = A khuôn = 300; A = T khuôn = 200; C = G khuôn = 150; G = C khuôn = 350.<br>b) Gene: A = T = 300 + 200 = 500; G = C = 150 + 350 = 500.
?tl Trình bày ba giai đoạn của quá trình phiên mã và nêu vai trò của enzyme RNA polymerase.
> Mở đầu: RNA polymerase bám vào vùng điều hòa của gene, hai mạch DNA tách nhau.<br>Kéo dài: enzyme trượt dọc mạch khuôn theo chiều 3’ – 5’, các nucleotide tự do liên kết bổ sung (A–U, T–A, G–C, C–G) tạo thành mạch RNA.<br>Kết thúc: gặp tín hiệu kết thúc, RNA được giải phóng, hai mạch DNA đóng lại.
""")
