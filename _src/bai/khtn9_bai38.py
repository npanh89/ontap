from k9 import bai
B = bai(38, "Nucleic acid và gene", "🧬", """
🧬 | DNA | Cấu trúc xoắn kép, nguyên tắc bổ sung
🔢 | Tính đa dạng, đặc trưng | Số lượng, thành phần, trình tự nucleotide
🧵 | RNA | mRNA, tRNA, rRNA
📦 | Gene | Đoạn DNA mang thông tin di truyền
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cấu trúc của DNA
Quan sát một đoạn DNA đã duỗi phẳng.{{dna("ATGCCAT")}}
: a) Nucleic acid gồm hai loại là DNA và [[RNA|protein|lipid]], được cấu tạo từ C, H, O, N và [[P|S|Na]].
: b) DNA là polymer, đơn phân là [[nucleotide|amino acid|glucose]]. Có 4 loại: A, T, G, [[C|U|D]].
: c) Phân tử DNA gồm [[hai mạch|một mạch|ba mạch]] xoắn song song quanh một trục, gọi là chuỗi xoắn kép.
: d) Các nucleotide trên hai mạch liên kết theo nguyên tắc bổ sung: A với [[T|G|C]], G với [[C|T|A]].
! A liên kết với T bằng 2 liên kết hydrogen, G liên kết với C bằng 3 liên kết hydrogen. Mô hình cấu trúc DNA do Watson và Crick công bố năm 1953.
@ Hoạt động 2. Tính đa dạng và đặc trưng của DNA
: a) DNA đa dạng vì 4 loại nucleotide sắp xếp theo [[vô số trình tự|một trình tự duy nhất|hai trình tự]].
: b) DNA của mỗi người đặc trưng bởi số lượng, thành phần và [[trình tự sắp xếp|màu sắc|nhiệt độ]] của các nucleotide.
: c) Nhờ tính đặc trưng này, phân tích DNA được dùng để [[xác định huyết thống, truy tìm tội phạm|đo chiều cao|dự báo thời tiết]].
: d) Chức năng của DNA là [[lưu giữ, bảo quản và truyền đạt thông tin di truyền|cung cấp năng lượng|vận chuyển oxygen]].
! anh em sinh đôi cùng trứng có DNA gần như giống hệt nhau.
@ Hoạt động 3. RNA
: a) RNA thường gồm [[một mạch|hai mạch]], đơn phân là 4 loại nucleotide A, G, C và [[U|T]].
: b) RNA [[ngắn hơn nhiều|dài hơn nhiều]] so với DNA.
: c) mRNA có chức năng [[truyền thông tin di truyền, làm khuôn dịch mã|vận chuyển amino acid|cấu tạo ribosome]].
: d) tRNA có chức năng [[vận chuyển amino acid|cấu tạo ribosome|lưu giữ thông tin di truyền]], rRNA [[cấu tạo nên ribosome|vận chuyển amino acid|cấu tạo nhiễm sắc thể]].
! DNA dùng T, RNA dùng U.
@ Hoạt động 4. Gene
: a) Gene là một đoạn của phân tử [[DNA|protein|lipid]] mang thông tin quy định một sản phẩm nhất định là RNA hoặc [[chuỗi polypeptide|tinh bột|chất béo]].
: b) Mỗi phân tử DNA chứa [[nhiều gene|đúng một gene]].
! gene của sinh vật nhân thực chủ yếu nằm trong nhân tế bào.
@@ II. Luyện tập
@ Bài 1. DNA hay RNA?
% DNA | RNA | Cả hai
* Có nucleotide loại T :: DNA
* Có nucleotide loại U :: RNA
* Có nguyên tố P :: Cả hai
* Thường có cấu trúc hai mạch xoắn kép :: DNA
* Là polymer của nucleotide :: Cả hai
* Gồm ba loại chính: m, t, r :: RNA
@ Bài 2. Viết mạch bổ sung
Một mạch của đoạn DNA có trình tự: …ATTGCCGA…
: a) Bốn nucleotide đầu của mạch bổ sung là [[TAAC|ATTG|TAAG|UAAC]].
: b) Bốn nucleotide cuối của mạch bổ sung là [[GGCT|CCGA|GGCU|CCGT]].
: c) Đoạn DNA này có [[8|16|4]] cặp nucleotide.
@w Bài 3. Tính số nucleotide
Một gene có 3 000 nucleotide, trong đó số nucleotide loại A là 900. Tính số nucleotide mỗi loại.
> Theo nguyên tắc bổ sung: A = T = 900, G = C.<br>A + G = 3 000 : 2 = 1 500 nên G = C = 1 500 − 900 = 600.
@@ III. Vận dụng
@w Bài 4. Xét nghiệm DNA
Vì sao phân tích DNA có thể tìm được thân nhân của liệt sĩ từ hài cốt đã nhiều năm?
> DNA bền, có thể còn lại trong xương, răng qua nhiều năm. Trình tự DNA đặc trưng cho mỗi người và được truyền từ bố mẹ sang con. So sánh DNA lấy từ hài cốt với DNA của người thân, nếu có mức giống nhau phù hợp thì xác định được quan hệ huyết thống. Thường dùng DNA ti thể vì có nhiều bản sao và di truyền theo dòng mẹ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Nucleic acid gồm hai loại là
= DNA và RNA
- DNA và protein
- RNA và lipid
- protein và lipid
> DNA là deoxyribonucleic acid, RNA là ribonucleic acid.
? Đơn phân cấu tạo nên DNA là
= nucleotide
- amino acid
- glucose
- acid béo
> DNA là polymer của các nucleotide.
? Bốn loại nucleotide cấu tạo DNA là
= A, T, G, C
- A, U, G, C
- A, T, U, C
- A, T, G, U
> U chỉ có ở RNA.
? Loại nucleotide có ở RNA mà không có ở DNA là
= U
- A
- G
- C
> RNA có U thay cho T.
? Theo nguyên tắc bổ sung trong DNA
= A liên kết với T, G liên kết với C
- A liên kết với G, T liên kết với C
- A liên kết với C, G liên kết với T
- A liên kết với U, G liên kết với C
> Nhờ đó biết trình tự một mạch thì suy ra được mạch kia.
? Cấu trúc không gian của DNA là
= chuỗi xoắn kép gồm hai mạch song song
- một mạch đơn xoắn cuộn lại
- ba mạch xoắn vào nhau
- mạng không gian nhiều nhánh
> Mô hình do Watson và Crick công bố năm 1953.
? Các nguyên tố cấu tạo nên DNA là
= C, H, O, N, P
- C, H, O, N, S
- C, H, O
- C, H, N, P, Fe
> DNA luôn có nguyên tố P trong thành phần.
? Số liên kết hydrogen giữa G và C là
= 3
- 2
- 1
- 4
> A – T có 2 liên kết, G – C có 3 liên kết.
? Chức năng của DNA là
= lưu giữ, bảo quản và truyền đạt thông tin di truyền
- xúc tác cho các phản ứng hóa học trong tế bào
- cung cấp năng lượng chủ yếu cho mọi hoạt động sống
- vận chuyển các chất dinh dưỡng đi qua màng tế bào
> Xúc tác là chức năng của enzyme, cung cấp năng lượng chủ yếu là carbohydrate, lipid.
? Loại RNA làm khuôn để tổng hợp protein là
= mRNA
- tRNA
- rRNA
- cả ba loại
> mRNA mang thông tin từ gene tới ribosome.
? Loại RNA vận chuyển amino acid tới ribosome là
= tRNA
- mRNA
- rRNA
- DNA
> t là viết tắt của transfer (vận chuyển).
? rRNA có chức năng
= tham gia cấu tạo ribosome
- vận chuyển amino acid
- lưu giữ thông tin di truyền
- làm khuôn tổng hợp protein
> Ribosome gồm rRNA và protein.
? Gene là
= một đoạn của phân tử DNA mang thông tin quy định một sản phẩm nhất định
- một phân tử protein có chức năng xúc tác cho phản ứng trong tế bào
- toàn bộ các phân tử DNA có trong nhân của một tế bào sinh vật
- một đoạn RNA có chức năng vận chuyển amino acid tới ribosome
> Sản phẩm của gene là RNA hoặc chuỗi polypeptide.
? Tính đặc trưng của DNA được quy định bởi
= số lượng, thành phần và trình tự sắp xếp các nucleotide
- màu sắc và hình dạng bên ngoài của tế bào
- lượng nước và muối khoáng có trong nhân tế bào
- nhiệt độ và độ pH của môi trường sống xung quanh
> Trình tự nucleotide là yếu tố quan trọng nhất.
? Một mạch DNA có trình tự …AGCTTA… Mạch bổ sung là
= …TCGAAT…
- …AGCTTA…
- …UCGAAU…
- …TCGTTA…
> Thay A ↔ T, G ↔ C.
?ds Xét phân tử DNA.
+ Trong DNA, số nucleotide loại A luôn bằng số nucleotide loại T. > Do A liên kết với T theo nguyên tắc bổ sung.
- Trong DNA, số nucleotide loại A luôn bằng số nucleotide loại G. > A không liên kết với G nên hai số này thường khác nhau.
+ DNA của hai loài khác nhau có trình tự nucleotide khác nhau. > Đó là tính đặc trưng của DNA.
- Hai mạch của DNA có trình tự giống hệt nhau. > Hai mạch bổ sung nhau.
?ds Xét phân tử RNA.
+ RNA thường có cấu trúc một mạch. > Khác với DNA thường có hai mạch.
- RNA có nucleotide loại T. > RNA có U thay cho T.
+ tRNA có đoạn tự bắt cặp bổ sung với chính nó. > Vì vậy tRNA có những đoạn xoắn kép cục bộ.
- RNA có kích thước lớn hơn DNA. > RNA ngắn hơn DNA rất nhiều.
?ds Cho đoạn DNA sau, có một vị trí chưa biết (?).{{dna("AGT?CA","TCACGT")}}
- Vị trí ? là nucleotide loại C. > Đối diện là C nên ? phải là G.
+ Đoạn này có 6 cặp nucleotide. > Đếm theo hình.
+ Đoạn này có 3 cặp G – C. > Cặp thứ 2, thứ 4 và thứ 5.
- Đoạn này có 12 liên kết hydrogen. > 3 cặp A–T và 3 cặp G–C: 3 · 2 + 3 · 3 = 15.
?tl So sánh DNA và RNA về số mạch, loại đơn phân và chức năng.
> {{bang(" | DNA | RNA;;Số mạch | Hai mạch xoắn kép | Thường một mạch;;Đơn phân | A, T, G, C | A, U, G, C;;Chức năng | Lưu giữ, bảo quản, truyền đạt thông tin di truyền | mRNA làm khuôn dịch mã, tRNA vận chuyển amino acid, rRNA cấu tạo ribosome")}}
?tl Vì sao chỉ với 4 loại nucleotide mà DNA của sinh vật lại vô cùng đa dạng?
> DNA gồm rất nhiều nucleotide (từ hàng nghìn tới hàng tỉ). Bốn loại nucleotide sắp xếp theo trình tự khác nhau với số lượng, thành phần khác nhau tạo ra vô số phân tử DNA. Ví dụ chỉ với một mạch dài 10 nucleotide đã có 4¹⁰ = 1 048 576 trình tự.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Một gene có 2 400 nucleotide, A chiếm 20%. Số nucleotide loại G là
= 720
- 480
- 960
- 1 200
> %G = 50% − 20% = 30%; G = 2 400 · 30% = 720.
? Một đoạn DNA có A = 300, G = 200. Tổng số nucleotide của đoạn đó là
= 1 000
- 500
- 800
- 2 000
> N = 2(A + G) = 2 · 500 = 1 000.
? Một đoạn DNA có 1 500 cặp nucleotide. Chiều dài của đoạn này là (mỗi cặp nucleotide dài 0,34 nm)
= 510 nm
- 1 020 nm
- 255 nm
- 5 100 nm
> 1 500 · 0,34 = 510 (nm).
? Một gene có A = T = 400, G = C = 350. Số liên kết hydrogen của gene là
= 1 850
- 1 500
- 1 900
- 750
> 2 · 400 + 3 · 350 = 800 + 1 050 = 1 850.
? Khi phân tích một mẫu nucleic acid thấy có A = 28%, U = 22%, G = 30%, C = 20%. Mẫu này là
= RNA một mạch
- DNA hai mạch
- DNA một mạch
- protein
> Có U nên là RNA. A khác U, G khác C nên là RNA một mạch.
? Đoạn DNA nào sau đây bền với nhiệt nhất (khó tách hai mạch nhất), nếu có cùng chiều dài?
= Đoạn có nhiều cặp G – C nhất
- Đoạn có nhiều cặp A – T nhất
- Đoạn có số cặp A – T bằng G – C
- Mọi đoạn đều bền như nhau
> Cặp G – C có 3 liên kết hydrogen nên bền hơn cặp A – T.
? Trong một phân tử DNA, tỉ lệ nào sau đây luôn đúng?
= (A + G) : (T + C) = 1
- (A + T) : (G + C) = 1
- A : G = 1
- T : C = 1
> A = T và G = C nên A + G = T + C.
? Mạch 1 của một đoạn DNA có A = 15%, T = 25%, G = 40%, C = 20%. Tỉ lệ A trên mạch 2 là
= 25%
- 15%
- 40%
- 20%
> A của mạch 2 liên kết với T của mạch 1 nên bằng 25%.
? Phân tích DNA của một vụ án cho thấy mẫu tóc tại hiện trường trùng khớp với DNA của nghi phạm. Cơ sở khoa học của kết luận là
= trình tự DNA đặc trưng cho mỗi cá thể
- mọi người có DNA giống hệt nhau
- DNA chỉ có ở tóc của con người
- DNA thay đổi mỗi ngày trong cơ thể
> Hai người không phải sinh đôi cùng trứng hầu như không thể trùng khớp toàn bộ các vị trí phân tích.
? Loại nucleic acid nào chiếm tỉ lệ lớn nhất trong tổng số RNA của tế bào?
= rRNA
- mRNA
- tRNA
- DNA
> rRNA chiếm khoảng 80% RNA của tế bào vì tế bào có rất nhiều ribosome.
? Một mạch của gene có số lượng A = 120, T = 180, G = 200, C = 100. Số nucleotide loại G của cả gene là
= 300
- 200
- 400
- 600
> G của gene = G1 + G2 = G1 + C1 = 200 + 100 = 300.
? Thứ tự kích thước từ lớn đến nhỏ là
= DNA, gene, nucleotide
- gene, DNA, nucleotide
- nucleotide, gene, DNA
- DNA, nucleotide, gene
> Gene là một đoạn của DNA, gene gồm nhiều nucleotide.
?ds Một gene dài 408 nm, có A = 720. Mỗi cặp nucleotide dài 0,34 nm.
+ Gene có 1 200 cặp nucleotide. > 408 : 0,34 = 1 200.
+ Gene có 480 nucleotide loại G. > G = 1 200 − 720 = 480.
- Gene có 2 400 liên kết hydrogen. > 2 · 720 + 3 · 480 = 1 440 + 1 440 = 2 880.
- Tỉ lệ A của gene là 60%. > 720 : 2 400 · 100% = 30%.
?ds Ba mẫu nucleic acid: mẫu X có A 30%, T 30%, G 20%, C 20%; mẫu Y có A 25%, U 25%, G 30%, C 20%; mẫu Z có A 35%, T 15%, G 30%, C 20%.
+ X có thể là DNA hai mạch. > A = T và G = C.
+ Y là RNA. > Có nucleotide loại U.
- Z là DNA hai mạch. > A khác T nên Z là DNA một mạch (gặp ở một số virus).
- Cả ba mẫu đều là RNA. > X và Z có T nên là DNA.
?so Một gene có 1 800 nucleotide, trong đó G = 540. Tính số nucleotide loại A. | 360 | nucleotide
> A = 900 − 540 = 360.
?so Một đoạn DNA có 20 vòng xoắn, mỗi vòng có 10 cặp nucleotide. Tính tổng số nucleotide. | 400 | nucleotide
> 20 · 10 = 200 (cặp), tổng 200 · 2 = 400 (nucleotide).
?so Một gene có 3 000 nucleotide, hiệu số giữa A và G là 300. Tính số nucleotide loại A. | 900 | nucleotide
> A + G = 1 500; A − G = 300 nên A = 900, G = 600.
?so Một phân tử DNA dài 1,02 mm. Tính số triệu cặp nucleotide (1 mm = 1 000 000 nm, mỗi cặp dài 0,34 nm). | 3 | triệu cặp
> 1 020 000 : 0,34 = 3 000 000 (cặp) = 3 triệu cặp.
?tl Một mạch của đoạn gene có trình tự: …TACGGATTCAAG… a) Viết trình tự mạch bổ sung. b) Tính số nucleotide mỗi loại và số liên kết hydrogen của đoạn.
> a) …ATGCCTAAGTTC…<br>b) Mạch đã cho: A = 4, T = 3, G = 3, C = 2. Cả đoạn: A = T = 4 + 3 = 7; G = C = 3 + 2 = 5.<br>Số liên kết hydrogen: 2 · 7 + 3 · 5 = 29.
?tl Vì sao nói DNA là cơ sở vật chất của tính di truyền và biến dị?
> DNA chứa các gene quy định tính trạng; DNA được sao chép chính xác và truyền từ tế bào mẹ sang tế bào con, từ bố mẹ sang con nên con giống bố mẹ (di truyền). Đôi khi trình tự nucleotide thay đổi hoặc các gene tổ hợp lại theo cách mới làm xuất hiện tính trạng mới (biến dị).
# nc | Bài tập vận dụng | Nâng cao | 35
? Gene M có 2 700 liên kết hydrogen và A = 30%. Tổng số nucleotide của gene M là
= 2 250
- 2 400
- 3 000
- 1 800
> A = 0,3N; G = 0,2N; 2 · 0,3N + 3 · 0,2N = 1,2N = 2 700 nên N = 2 250.
? Hai gene có cùng chiều dài, gene 1 có 3 600 liên kết hydrogen, gene 2 có 3 900 liên kết hydrogen. Nhận xét nào đúng?
= Gene 2 có nhiều cặp G – C hơn gene 1 là 300 cặp
- Gene 1 có nhiều cặp G – C hơn gene 2 là 300 cặp
- Hai gene có số cặp A – T bằng nhau
- Gene 2 có tổng số nucleotide nhiều hơn gene 1
> H = 2(A + G) + G = N + G. Cùng N nên hiệu H bằng hiệu số cặp G – C: 300.
? Trên mạch 1 của gene có tỉ lệ (A + G) : (T + C) = 0,5. Tỉ lệ này trên mạch 2 là
= 2
- 0,5
- 1
- 0,2
> A2 + G2 = T1 + C1 và T2 + C2 = A1 + G1 nên tỉ lệ nghịch đảo: 1 : 0,5 = 2.
? Bộ DNA trong một tế bào người dài tổng cộng khoảng 2 m nhưng nằm gọn trong nhân có đường kính khoảng 6 μm là nhờ
= DNA quấn quanh protein và xoắn cuộn nhiều bậc
- DNA bị cắt thành từng nucleotide riêng lẻ
- phần lớn DNA nằm bên ngoài tế bào
- DNA co lại khi nhiệt độ cơ thể giảm
> DNA quấn quanh protein histone tạo thành nhiễm sắc thể.
?ds Một đoạn DNA có tổng số 2 000 nucleotide. Mạch 1 có A1 = 200, T1 = 300, G1 = 350.
+ Mạch 1 có C1 = 150. > 1 000 − 200 − 300 − 350 = 150.
+ Số nucleotide loại A của cả đoạn là 500. > A = A1 + T1 = 500.
- Số nucleotide loại G của mạch 2 là 350. > G2 = C1 = 150.
+ Đoạn DNA có 2 500 liên kết hydrogen. > 2 · 500 + 3 · 500 = 2 500.
?so Một gene có tỉ lệ A : G = 2 : 3 và có 3 900 liên kết hydrogen. Tính số nucleotide loại A. | 600 | nucleotide
> A = 2k, G = 3k; 2 · 2k + 3 · 3k = 13k = 3 900 nên k = 300, A = 600.
?tl Người ta tách chiết DNA từ dâu tây bằng nước rửa bát, muối và cồn lạnh. Giải thích vai trò của từng chất.
> Nghiền dâu để phá vỡ thành tế bào. Nước rửa bát hòa tan lipid của màng tế bào và màng nhân, giải phóng DNA. Muối giúp DNA tách khỏi protein và dễ kết tụ lại. Cồn lạnh làm DNA kết tủa vì DNA không tan trong cồn; ta thấy các sợi trắng đục nổi lên giữa lớp cồn và dịch lọc.
?tl Một gene dài 510 nm, có số nucleotide loại G bằng 2/3 số nucleotide loại A. Mạch 1 có A1 = 400, G1 = 250. Tính số nucleotide mỗi loại của gene và của từng mạch.
> Số cặp: 510 : 0,34 = 1 500, tổng 3 000 nucleotide.<br>A + G = 1 500, G = 2A : 3 nên A = T = 900, G = C = 600.<br>Mạch 1: A1 = 400; T1 = A − A1 = 500; G1 = 250; C1 = G − G1 = 350.<br>Mạch 2: T2 = 400; A2 = 500; C2 = 250; G2 = 350.
?tl Sinh đôi cùng trứng có DNA gần như giống nhau. Nếu chỉ dựa vào DNA, cảnh sát có dễ phân biệt hai anh em sinh đôi cùng trứng không? Còn cách nào khác?
> Rất khó phân biệt bằng xét nghiệm DNA thông thường vì trình tự gần như giống hệt. Có thể dùng dấu vân tay (hình thành chịu ảnh hưởng của môi trường trong bụng mẹ nên khác nhau), vết sẹo, lời khai, camera hoặc giải trình tự toàn bộ hệ gene để tìm vài khác biệt rất nhỏ.
""")
