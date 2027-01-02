from k9 import bai
B = bai(39, "Tái bản DNA và phiên mã tạo RNA", "🖨️", """
🖨️ | Tái bản DNA | Một DNA mẹ tạo hai DNA con giống hệt
⚖️ | Hai nguyên tắc | Bổ sung và bán bảo toàn
📝 | Phiên mã | Tổng hợp RNA từ mạch khuôn của gene
🔢 | Tính toán | Số DNA con, trình tự mRNA
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Quá trình tái bản DNA
: a) Bước 1: hai mạch của DNA mẹ [[tách nhau ra|xoắn chặt lại|bị cắt thành từng nucleotide]].
: b) Bước 2: các nucleotide tự do trong môi trường liên kết với nucleotide trên [[cả hai mạch khuôn|một mạch khuôn|không mạch nào]] theo nguyên tắc bổ sung: A với [[T|G]], G với [[C|A]].
: c) Bước 3: tạo thành [[hai|một|bốn]] phân tử DNA con, rồi đóng xoắn.
: d) Trong mỗi DNA con có [[một mạch của DNA mẹ và một mạch mới|hai mạch hoàn toàn mới|hai mạch của DNA mẹ]]. Đó là nguyên tắc [[bán bảo toàn|phân li độc lập|bổ sung]].
! DNA tái bản trước khi tế bào phân chia, nhờ đó thông tin di truyền được truyền nguyên vẹn cho tế bào con.
@ Hoạt động 2. Thực hành tái bản
DNA mẹ có trình tự như hình. Hãy xác định hai DNA con.{{dna("ATCGGA")}}
: a) Mạch mới được tổng hợp trên mạch khuôn 1 có trình tự [[TAGCCT|ATCGGA|UAGCCU]].
: b) Mạch mới được tổng hợp trên mạch khuôn 2 có trình tự [[ATCGGA|TAGCCT|AUCGGA]].
: c) Hai DNA con [[giống nhau và giống DNA mẹ|khác nhau|chỉ giống nhau một nửa]].
! sau 1 lần tái bản được 2 DNA con; sau n lần tái bản liên tiếp, từ 1 DNA ban đầu được 2ⁿ DNA con.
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
@ Bài 2. Tính số DNA con
: a) Từ 1 DNA tái bản 3 lần tạo [[8|6|3]] DNA con.
: b) Từ 5 DNA tái bản 2 lần tạo [[20|10|25]] DNA con.
: c) Sau 3 lần tái bản từ 1 DNA mẹ, số DNA con còn chứa mạch của DNA mẹ ban đầu là [[2|8|1]].
@w Bài 3. Ý nghĩa
Nêu ý nghĩa di truyền của quá trình tái bản DNA và quá trình phiên mã.
> Tái bản DNA: tạo ra các DNA giống nhau để chia đều cho tế bào con, giúp thông tin di truyền được truyền nguyên vẹn qua các thế hệ tế bào và cơ thể.<br>Phiên mã: chuyển thông tin di truyền từ gene sang RNA, là bước đầu để gene biểu hiện thành protein và tính trạng.
@@ III. Vận dụng
@w Bài 4. Xét nghiệm PCR
Xét nghiệm PCR phát hiện virus bằng cách nhân một đoạn DNA lên rất nhiều lần. Nếu mẫu có 10 đoạn DNA của virus thì sau 30 chu kì nhân đôi có khoảng bao nhiêu đoạn? Vì sao cần nhân lên nhiều như vậy?
> Số đoạn: 10 · 2³⁰ ≈ 10 · 1 073 741 824 ≈ 1,07 · 10¹⁰ (hơn 10 tỉ).<br>Lượng vật chất di truyền của virus trong mẫu ban đầu rất ít, máy không phát hiện được. Sau khi nhân lên, lượng DNA đủ lớn để phát tín hiệu và kết luận có virus hay không.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Tái bản DNA là quá trình
= tạo ra hai phân tử DNA con giống DNA mẹ
- tạo ra phân tử RNA từ mạch khuôn của gene
- tạo ra chuỗi polypeptide từ mRNA
- phân giải DNA thành các nucleotide
> Hai ý tiếp theo mô tả phiên mã và dịch mã.
? Quá trình tái bản DNA diễn ra theo các nguyên tắc
= bổ sung và bán bảo toàn
- bổ sung và phân li độc lập
- bán bảo toàn và phân li
- trội hoàn toàn và bổ sung
> Nhờ hai nguyên tắc này DNA con giống hệt DNA mẹ.
? Nguyên tắc bán bảo toàn nghĩa là mỗi DNA con có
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
? Enzyme chính tổng hợp mạch DNA mới trong tái bản là
= DNA polymerase
- amylase
- RNA polymerase
- lipase
> RNA polymerase tham gia phiên mã.
? Enzyme tham gia tổng hợp RNA trong phiên mã là
= RNA polymerase
- DNA polymerase
- amylase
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
? Một DNA tái bản liên tiếp 5 lần tạo ra số DNA con là
= 32
- 10
- 25
- 16
> 2⁵ = 32.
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
? Từ một DNA mẹ tái bản 4 lần, số mạch đơn mới hoàn toàn trong tất cả DNA con là
= 30
- 32
- 16
- 14
> 2⁴ = 16 DNA có 32 mạch, trừ 2 mạch của DNA mẹ ban đầu còn 30.
? Đoạn mRNA có trình tự 5’ – AUGCCA – 3’ được phiên mã từ mạch khuôn
= 3’ – TACGGT – 5’
- 3’ – ATGCCA – 5’
- 3’ – UACGGU – 5’
- 3’ – TACCCA – 5’
> Mạch khuôn là DNA, bổ sung với mRNA: A–T, U–A, G–C, C–G.
? Một gene có A = T = 600, G = C = 900. Khi gene tái bản 2 lần, số nucleotide loại A môi trường cung cấp là
= 1 800
- 1 200
- 2 400
- 600
> A môi trường = 600 · (2² − 1) = 1 800.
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
> Theo nguyên tắc bán bảo toàn.
? Tiếp tục thí nghiệm trên, sau 2 lần tái bản, tỉ lệ DNA con có hai mạch đều xanh là
= 1/2
- 1/4
- 3/4
- 0
> Có 4 DNA con, 2 DNA còn chứa một mạch đỏ, 2 DNA hoàn toàn xanh.
?ds Một gene dài 306 nm, có A = 20%, tái bản 3 lần liên tiếp. Mỗi cặp nucleotide dài 0,34 nm.
+ Gene có 1 800 nucleotide. > 306 : 0,34 = 900 (cặp).
- Số gene con tạo ra là 6. > 2³ = 8.
+ Gene có 360 nucleotide loại A. > 1 800 · 20% = 360.
+ Tổng số nucleotide môi trường cung cấp là 12 600. > 1 800 · (8 − 1) = 12 600.
?ds Một mRNA dài 1 200 nucleotide có A = 20%, U = 30%, G = 35%.
+ C chiếm 15%. > 100% − 20% − 30% − 35% = 15%.
+ mRNA có 180 nucleotide loại C. > 1 200 · 15% = 180.
- Gene tương ứng có 1 200 nucleotide. > Gene có hai mạch nên có 2 400 nucleotide.
- Tỉ lệ A của gene là 50%. > (20% + 30%) : 2 = 25%.
?so Từ 3 DNA ban đầu, mỗi DNA tái bản 4 lần. Tính tổng số DNA con. | 48 | phân tử
> 3 · 2⁴ = 48.
?so Một DNA tái bản một số lần tạo ra 64 DNA con. Tính số lần tái bản. | 6 | lần
> 2⁶ = 64 nên số lần tái bản là 6.
?so Gene có 1 500 cặp nucleotide phiên mã 4 lần. Môi trường cung cấp bao nhiêu nucleotide? | 6000 | nucleotide
> Mỗi lần cần 1 500 nucleotide; 4 lần cần 1 500 · 4 = 6000.
?so Gene có G = 450, tái bản 3 lần. Môi trường cung cấp bao nhiêu nucleotide loại G? | 3150 | nucleotide
> 450 · (2³ − 1) = 450 · 7 = 3150.
?tl Vì sao DNA con giống hệt DNA mẹ?
> Do hai nguyên tắc: nguyên tắc bổ sung (A chỉ liên kết với T, G chỉ liên kết với C) nên mạch mới có trình tự được quy định chính xác bởi mạch khuôn; nguyên tắc bán bảo toàn nên mỗi DNA con giữ lại một mạch của DNA mẹ làm khuôn. Ngoài ra enzyme còn kiểm tra và sửa các chỗ bắt cặp sai.
?tl Gene X có 2 400 nucleotide, A = 2G. Gene tái bản 2 lần. Tính số nucleotide mỗi loại của gene và số nucleotide mỗi loại môi trường cung cấp.
> A + G = 1 200, A = 2G nên G = C = 400, A = T = 800.<br>Môi trường cung cấp: A = T = 800 · (2² − 1) = 2 400; G = C = 400 · 3 = 1 200.
# nc | Bài tập vận dụng | Nâng cao | 30
? Vi khuẩn có DNA đánh dấu `N15` ở cả hai mạch được nuôi trong môi trường chỉ có `N14`. Sau 4 lần tái bản, tỉ lệ DNA con còn chứa `N15` là
= 1/8
- 1/16
- 1/4
- 1/2
> 2⁴ = 16 DNA con, trong đó 2 DNA chứa mạch cũ: 2/16 = 1/8.
? Mạch khuôn của gene có A = 200, T = 300, G = 400, C = 100. Gene phiên mã 3 lần, số U môi trường cung cấp là
= 600
- 900
- 200
- 300
> Mỗi lần cần U = A khuôn = 200; 3 lần cần 600.
? Gene tái bản cần môi trường cung cấp tổng 21 000 nucleotide, tạo ra 8 gene con từ 1 gene. Số nucleotide của gene là
= 3 000
- 2 625
- 2 400
- 6 000
> N · (8 − 1) = 21 000 nên N = 3 000.
? Một phân tử mRNA có tỉ lệ A : U : G : C = 1 : 2 : 3 : 4. Phần trăm nucleotide loại G trong gene tương ứng là
= 35%
- 30%
- 15%
- 70%
> G(mRNA) + C(mRNA) = 70% của mRNA; %G của gene = 70% : 2 = 35%.
?ds Một học sinh dùng mô hình giấy để biểu diễn tái bản DNA: mạch cũ màu vàng, nucleotide mới màu trắng, tái bản 2 lần từ 1 DNA.
+ Sau lần 1 có 2 DNA, mỗi DNA một mạch vàng, một mạch trắng. > Nguyên tắc bán bảo toàn.
+ Sau lần 2 có 2 mạch vàng trong tổng số 8 mạch. > 4 DNA có 8 mạch, chỉ 2 mạch của DNA mẹ.
- Sau lần 2, cả 4 DNA đều có mạch vàng. > Chỉ 2 DNA có mạch vàng.
- Nếu tái bản nhiều lần, hai mạch vàng sẽ biến mất. > Hai mạch ban đầu luôn được giữ lại trong 2 DNA con.
?so Gene có 2 000 nucleotide, tái bản 2 lần; mỗi gene con phiên mã 3 lần. Tính tổng số phân tử RNA tạo ra. | 12 | phân tử
> 2² = 4 gene con, mỗi gene tạo 3 RNA: 4 · 3 = 12.
?tl Nếu trong tái bản DNA, một nucleotide bị lắp sai (ví dụ G bắt cặp với T) và không được sửa, hậu quả có thể là gì ở lần tái bản tiếp theo?
> Ở lần tái bản sau, mạch chứa nucleotide lắp sai làm khuôn và tạo ra một DNA con có cặp nucleotide khác ban đầu. Ví dụ vị trí vốn là G–C, nếu lắp thành G–T thì lần sau từ mạch T tạo cặp T–A. Cặp G–C đã thay bằng A–T, đó là đột biến gene, có thể làm thay đổi protein và tính trạng.
?tl Một gene có mạch khuôn A = 300, T = 200, G = 150, C = 350. a) Tính số nucleotide mỗi loại của mRNA. b) Tính số nucleotide mỗi loại của gene.
> a) mRNA: U = A khuôn = 300; A = T khuôn = 200; C = G khuôn = 150; G = C khuôn = 350.<br>b) Gene: A = T = 300 + 200 = 500; G = C = 150 + 350 = 500.
?tl Xét nghiệm PCR cần nhiệt độ khoảng 95 °C ở bước đầu mỗi chu kì. Giải thích vai trò của bước này và vì sao phải dùng DNA polymerase của vi khuẩn sống ở suối nước nóng.
> Ở 95 °C các liên kết hydrogen giữa hai mạch bị phá vỡ, hai mạch DNA tách ra để làm khuôn. Enzyme thông thường là protein, bị biến tính ở nhiệt độ này. DNA polymerase của vi khuẩn suối nước nóng (enzyme Taq) chịu được nhiệt nên vẫn hoạt động qua nhiều chu kì.
""")
