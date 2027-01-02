from sinh12 import bai
B = bai(1, "DNA và cơ chế tái bản DNA", "🧬", """
🧬 | Cấu trúc và chức năng DNA | Mang, bảo quản, truyền đạt thông tin di truyền
🔗 | Ý nghĩa của cặp A–T, G–C | Nguyên tắc bổ sung
🍴 | Tái bản DNA | Chạc tái bản, mạch liên tục, mạch gián đoạn
🧮 | Bài tập | Nucleotide, liên kết hydrogen, số lần tái bản
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cấu trúc phù hợp với chức năng
: a) DNA là đại phân tử cấu tạo theo nguyên tắc đa phân, đơn phân là [[nucleotide|amino acid|glucose]], gồm 4 loại A, T, G, [[C|U|E]].
: b) Trên mỗi mạch, các nucleotide nối với nhau bằng liên kết [[phosphodiester|hydrogen|peptide]] bền vững.
: c) Hai mạch nối với nhau bằng nhiều liên kết [[hydrogen|phosphodiester|peptide]]: từng liên kết yếu, dễ tách, nhưng số lượng lớn nên phân tử vẫn ổn định.
: d) A liên kết với T bằng [[2|3|1]] liên kết hydrogen, G liên kết với C bằng [[3|2|1]] liên kết hydrogen.
@ Hoạt động 2. Ghép đặc điểm với chức năng
% Mang thông tin | Bảo quản thông tin | Truyền đạt thông tin
* Trình tự sắp xếp của 4 loại nucleotide vô cùng đa dạng :: Mang thông tin
* Liên kết phosphodiester bền, hai mạch xoắn kép ổn định :: Bảo quản thông tin
* Khi một mạch hỏng, mạch kia làm khuôn để sửa chữa :: Bảo quản thông tin
* Hai mạch tách nhau dễ dàng để làm khuôn tổng hợp mạch mới :: Truyền đạt thông tin
! DNA có ba chức năng: mang, bảo quản và truyền đạt thông tin di truyền. Nguyên tắc bổ sung A–T, G–C là cơ sở cho cả sửa chữa, tái bản và phiên mã.
@ Hoạt động 3. Thành phần tham gia tái bản
% Tháo xoắn, tách hai mạch | Tổng hợp đoạn mồi | Kéo dài mạch mới | Nối các đoạn Okazaki
* Enzyme tháo xoắn, tách mạch :: Tháo xoắn, tách hai mạch
* RNA polymerase (primase) :: Tổng hợp đoạn mồi
* DNA polymerase :: Kéo dài mạch mới
* Ligase :: Nối các đoạn Okazaki
@ Hoạt động 4. Chạc tái bản
Quan sát hình.{{H.chac()}}
: a) DNA polymerase chỉ tổng hợp mạch mới theo chiều [[5’ → 3’|3’ → 5’|cả hai chiều]].
: b) Mạch (1) được tổng hợp [[liên tục|gián đoạn|ngược chiều 3’ → 5’]] vì cùng chiều tháo xoắn.
: c) Mạch (2) được tổng hợp [[gián đoạn|liên tục|không cần mồi]] thành các đoạn ngắn gọi là đoạn [[Okazaki|Ori|exon]].
: d) Đoạn mồi cần thiết vì DNA polymerase chỉ gắn được nucleotide vào đầu [[3’-OH|5’-phosphate|bất kì]] có sẵn.
! tái bản DNA theo nguyên tắc bổ sung và bán bảo toàn: mỗi DNA con có một mạch cũ và một mạch mới. Kết quả: từ 1 DNA mẹ tạo 2 DNA con giống nhau và giống mẹ.
@@ II. Luyện tập
@ Bài 1. Viết mạch bổ sung
Một mạch của DNA: 3’…T A C G G A…5’.{{dna("TACGGA","ATGCCT",("3’→5’","5’→3’"))}}
: a) Nucleotide đầu tiên bên trái của mạch còn lại là [[A|T|G]] và ở phía đầu [[5’|3’]].
: b) Đoạn này có [[15|12|18]] liên kết hydrogen.
@ Bài 2. Nhân sơ và nhân thực
% Nhân sơ | Nhân thực | Cả hai
* Mỗi phân tử DNA có một điểm khởi đầu tái bản :: Nhân sơ
* Mỗi phân tử DNA có nhiều điểm khởi đầu tái bản :: Nhân thực
* Tái bản theo nguyên tắc bán bảo toàn :: Cả hai
* Tái bản trong nhân ở pha S của chu kì tế bào :: Nhân thực
@ Bài 3. Tính toán
Một phân tử DNA có 3 000 cặp nucleotide, trong đó A chiếm 20% tổng số nucleotide.
: a) Tổng số nucleotide là [[6000|3000|1500]].
: b) Số nucleotide loại A là [[1200|600|1800]], loại G là [[1800|1200|2400]].
: c) Số liên kết hydrogen là [[7800|6000|7200]].
: d) Sau 2 lần tái bản liên tiếp tạo ra [[4|2|8]] phân tử DNA.
@@ III. Vận dụng
@w Bài 4. Thuốc kháng khuẩn
Một số thuốc kháng khuẩn ức chế enzyme tái bản DNA của vi khuẩn mà ít gây hại cho người. Giải thích cơ sở khoa học.
> Enzyme tái bản DNA của vi khuẩn có cấu trúc khác với enzyme cùng chức năng ở tế bào người. Thuốc gắn đặc hiệu vào enzyme của vi khuẩn sẽ làm vi khuẩn không tái bản DNA, không phân chia được, trong khi enzyme của người ít bị ảnh hưởng nên ít tác dụng phụ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Đơn phân cấu tạo nên DNA là
= nucleotide
- amino acid
- acid béo
- glucose
> DNA là đại phân tử đa phân, đơn phân là nucleotide loại A, T, G, C.
? Loại base nào không có trong DNA?
= U
- A
- T
- G
> U (uracil) có trong RNA, thay cho T.
? Trong phân tử DNA, G liên kết với C bằng
= 3 liên kết hydrogen
- 2 liên kết hydrogen
- 1 liên kết hydrogen
- 4 liên kết hydrogen
> Cặp G–C có 3, cặp A–T có 2 liên kết hydrogen.
? Liên kết nối các nucleotide trên cùng một mạch DNA là
= liên kết phosphodiester
- liên kết hydrogen
- liên kết peptide
- liên kết ion
> Liên kết cộng hoá trị bền vững, giữ nguyên trình tự nucleotide.
? Thông tin di truyền trong DNA được lưu giữ dưới dạng
= trình tự sắp xếp các nucleotide
- số lượng liên kết hydrogen
- chiều dài phân tử DNA
- số vòng xoắn của phân tử
> Trình tự nucleotide quy định trình tự của RNA và protein.
? Quá trình tái bản DNA diễn ra theo nguyên tắc
= bổ sung và bán bảo toàn
- bổ sung và bảo toàn
- phân tán và gián đoạn
- bảo toàn và liên tục
> Mỗi DNA con giữ lại một mạch của DNA mẹ.
? Trong tái bản DNA, enzyme nối các đoạn Okazaki là
= ligase
- DNA polymerase
- RNA polymerase
- enzyme tháo xoắn
> Ligase tạo liên kết phosphodiester giữa các đoạn.
? DNA polymerase tổng hợp mạch mới theo chiều
= 5’ → 3’
- 3’ → 5’
- 5’ → 5’
- 3’ → 3’
> Enzyme chỉ gắn nucleotide vào đầu 3’-OH.
? Ở sinh vật nhân thực, DNA trong nhân tái bản vào
= pha S của kì trung gian
- kì đầu của nguyên phân
- kì giữa của nguyên phân
- kì cuối của nguyên phân
> Tái bản xảy ra trước khi tế bào phân chia.
? Đoạn mồi dùng trong tái bản DNA của tế bào có bản chất là
= RNA
- protein
- lipid
- carbohydrate
> Đoạn mồi RNA cung cấp đầu 3’-OH, sau đó được thay bằng DNA.
? Đoạn Okazaki là
= đoạn DNA ngắn được tổng hợp trên mạch gián đoạn
- đoạn RNA ngắn dùng để tổng hợp protein
- đoạn DNA nằm ở vị trí khởi đầu tái bản
- đoạn DNA làm khuôn cho mạch liên tục
> Các đoạn này sau đó được ligase nối lại.
? Từ 1 phân tử DNA, sau một lần tái bản tạo ra
= 2 phân tử DNA giống nhau
- 4 phân tử DNA giống nhau
- 2 phân tử DNA khác nhau
- 1 phân tử DNA mới hoàn toàn
> Cả hai giống DNA mẹ nếu không có sai sót.
? Theo nguyên tắc bổ sung, một mạch DNA có trình tự 5’-ATGC-3’ thì mạch còn lại là
= 3’-TACG-5’
- 5’-TACG-3’
- 3’-ATGC-5’
- 3’-UACG-5’
> Hai mạch ngược chiều, A–T, G–C.
? Điểm khác nhau cơ bản giữa tái bản DNA ở nhân thực so với nhân sơ là
= có nhiều điểm khởi đầu tái bản trên một phân tử
- không cần enzyme DNA polymerase
- không theo nguyên tắc bổ sung
- không tạo các đoạn Okazaki
> DNA nhân thực dài nên cần nhiều điểm khởi đầu để tái bản kịp trong pha S.
? Kĩ thuật nhân bản DNA trong ống nghiệm dựa trên nguyên lí tái bản DNA là
= PCR
- điện di
- nhuộm băng NST
- li tâm
> PCR tạo ra nhiều bản sao của một đoạn DNA trong thời gian ngắn.
?ds Xét đặc điểm cấu trúc của DNA.
+ Hai mạch của DNA chạy song song và ngược chiều nhau. > Một mạch 5’ → 3’, mạch kia 3’ → 5’.
- Liên kết hydrogen bền hơn liên kết phosphodiester. > Từng liên kết hydrogen yếu hơn nhiều.
+ Mỗi cặp bổ sung gồm một base lớn và một base bé nên chiều rộng phân tử ổn định. > A, G lớn; T, C bé.
- Trong DNA mạch kép, số A luôn bằng số G. > A = T, G = C.
?ds Xét quá trình tái bản DNA.
+ Cả hai mạch của DNA mẹ đều làm khuôn. > Mỗi mạch tạo một DNA con.
+ Trên một chạc tái bản, một mạch mới tổng hợp liên tục, một mạch gián đoạn. > Do hai mạch khuôn ngược chiều nhau.
- Một phân tử DNA con gồm hai mạch hoàn toàn mới. > Gồm một mạch cũ, một mạch mới.
- Ligase tổng hợp đoạn mồi. > Đoạn mồi do RNA polymerase (primase) tổng hợp.
?ds Xét ý nghĩa của tái bản DNA.
+ Giúp thông tin di truyền được truyền gần như nguyên vẹn cho tế bào con. > Nhờ nguyên tắc bổ sung và bán bảo toàn.
- Tạo ra DNA con luôn khác DNA mẹ. > Giống nhau nếu không có sai sót.
+ Là cơ sở cho sự nhân đôi của nhiễm sắc thể. > DNA là thành phần chính của NST.
- Chỉ xảy ra ở sinh vật nhân thực. > Có ở mọi tế bào sinh vật.
?tl Nêu đặc điểm cấu trúc giúp DNA thực hiện chức năng mang, bảo quản và truyền đạt thông tin di truyền.
> Mang thông tin: đa phân, 4 loại nucleotide sắp xếp tạo vô số trình tự.<br>Bảo quản: liên kết phosphodiester bền, hai mạch liên kết bổ sung bằng nhiều liên kết hydrogen, mạch này làm khuôn để sửa mạch kia.<br>Truyền đạt: liên kết hydrogen yếu nên hai mạch dễ tách, mỗi mạch làm khuôn tổng hợp mạch mới hoặc RNA theo nguyên tắc bổ sung.
?tl Trình bày các giai đoạn của quá trình tái bản DNA.
> Khởi đầu: enzyme nhận biết điểm khởi đầu, tháo xoắn, tách hai mạch tạo chạc tái bản hình chữ Y; tổng hợp đoạn mồi RNA.<br>Tổng hợp mạch mới: DNA polymerase gắn nucleotide theo nguyên tắc bổ sung, chiều 5’ → 3’; một mạch liên tục, một mạch gián đoạn thành các đoạn Okazaki; mồi được thay bằng DNA, ligase nối các đoạn.<br>Kết thúc: tạo hai DNA con giống nhau, mỗi DNA có một mạch cũ, một mạch mới.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Một phân tử DNA mạch kép có 30% nucleotide loại A. Tỉ lệ nucleotide loại G là
= 20%
- 30%
- 40%
- 70%
> A + G = 50% nên G = 20%.
? Protein quy định tính trạng nhưng không được dùng làm vật chất di truyền vì
= không có cơ chế tự nhân đôi theo nguyên tắc bổ sung
- được cấu tạo từ quá ít loại đơn phân
- có kích thước quá lớn so với DNA
- không có mặt trong mọi tế bào sống
> Vật chất di truyền phải truyền đạt được thông tin qua các thế hệ.
? Hai phân tử DNA cùng chiều dài, phân tử X có 60% G + C, phân tử Y có 40% G + C. Khi đun nóng dần,
= Y tách thành hai mạch đơn trước X
- X tách thành hai mạch đơn trước Y
- hai phân tử tách mạch cùng lúc
- cả hai bị đứt thành từng nucleotide
> G–C có 3 liên kết hydrogen nên DNA giàu G–C bền nhiệt hơn.
? Nếu thiếu enzyme ligase thì trong tái bản DNA
= các đoạn Okazaki không được nối với nhau
- hai mạch DNA mẹ không tách ra được
- không tổng hợp được đoạn mồi RNA
- mạch liên tục không được kéo dài
> Mạch gián đoạn sẽ tồn tại dưới dạng nhiều đoạn rời.
? Một gene có 2 400 nucleotide. Chiều dài của gene là
= 4 080 Å
- 8 160 Å
- 2 400 Å
- 3 400 Å
> (2 400 : 2) · 3,4 = 4 080 Å.
? Vì sao mạch gián đoạn cần nhiều đoạn mồi?
= Mỗi đoạn Okazaki cần một đầu 3’-OH riêng để bắt đầu
- Vì mạch này dài gấp nhiều lần mạch liên tục
- Vì đoạn mồi bị ligase phá huỷ liên tục
- Vì mạch này được tổng hợp theo chiều 3’ → 5’
> DNA polymerase không tự khởi đầu mạch mới.
? Một mạch của gene có A = 100, T = 200, G = 300, C = 400. Số nucleotide từng loại của gene là
= A = T = 300; G = C = 700
- A = T = 200; G = C = 800
- A = T = 700; G = C = 300
- A = T = 600; G = C = 1 400
> A = A1 + T1 = 300; G = G1 + C1 = 700.
? Phân tích vật chất di truyền một chủng virus thấy A = 23%, U = 27%, G = 20%, C = 30%. Vật chất di truyền này là
= RNA mạch đơn
- RNA mạch kép
- DNA mạch đơn
- DNA mạch kép
> Có U nên là RNA; A khác U, G khác C nên là mạch đơn.
? Cho các sự kiện: (1) tổng hợp đoạn mồi; (2) tháo xoắn, tách mạch; (3) nối các đoạn Okazaki; (4) kéo dài mạch mới. Thứ tự đúng là
= (2) → (1) → (4) → (3)
- (1) → (2) → (4) → (3)
- (2) → (4) → (1) → (3)
- (4) → (2) → (1) → (3)
> Phải có mạch khuôn đơn rồi mới tạo mồi, kéo dài và nối.
? Trong một đơn vị tái bản có
= hai chạc tái bản di chuyển ngược hướng nhau
- một chạc tái bản di chuyển theo một hướng
- bốn chạc tái bản di chuyển cùng một hướng
- hai chạc tái bản di chuyển lại gần nhau
> Từ điểm khởi đầu, DNA được tháo xoắn theo hai hướng.
?ds Một gene có 3 000 nucleotide, trong đó A = 900.
+ Gene có G = 600. > 1 500 − 900 = 600.
+ Gene có 3 600 liên kết hydrogen. > 2 · 900 + 3 · 600 = 3 600.
- Gene dài 10 200 Å. > 1 500 · 3,4 = 5 100 Å.
- Một lần tái bản, môi trường cung cấp 1 800 nucleotide loại A. > Một lần cần đúng 900 A.
?ds Một phân tử DNA ở vi khuẩn chứa N-15 ở cả hai mạch được nuôi trong môi trường chỉ có N-14, tái bản 3 lần.
+ Tạo ra 8 phân tử DNA. > 2³ = 8.
+ Có 2 phân tử còn chứa N-15. > Hai mạch cũ nằm ở hai phân tử khác nhau.
- Có 7 phân tử chỉ chứa N-14. > 8 − 2 = 6 phân tử.
- Có phân tử chứa N-15 ở cả hai mạch. > Bán bảo toàn nên không thể có.
?so Một gene dài 3 060 Å. Gene có bao nhiêu nucleotide? | 1800 | nucleotide
> N = 3 060 : 3,4 · 2 = 1800.
?so Một gene có 1 500 cặp nucleotide và 3 900 liên kết hydrogen. Số nucleotide loại G là bao nhiêu? | 900 | nucleotide
> A + G = 1 500; 2A + 3G = 3 900 nên G = 900.
?so Một phân tử DNA tái bản liên tiếp 5 lần tạo ra bao nhiêu phân tử DNA? | 32 | phân tử
> 2⁵ = 32.
?so Một gene có 2 000 nucleotide tái bản 3 lần liên tiếp. Môi trường cung cấp bao nhiêu nucleotide? | 14000 | nucleotide
> 2 000 · (2³ − 1) = 14000.
?tl So sánh sự tổng hợp mạch liên tục và mạch gián đoạn.
> Giống: cùng cần khuôn, mồi, DNA polymerase, chiều 5’ → 3’, nguyên tắc bổ sung.<br>Khác: mạch liên tục cùng chiều tháo xoắn của chạc, cần một đoạn mồi, kéo dài liên tục; mạch gián đoạn ngược chiều tháo xoắn, cần nhiều mồi, tạo các đoạn Okazaki rồi thay mồi và nối bằng ligase.
?tl Lập bảng tóm tắt tái bản DNA: nơi diễn ra, nguyên tắc, diễn biến, kết quả, ý nghĩa.
> Nơi: nhân sơ ở vùng nhân (và plasmid); nhân thực ở nhân (pha S), ti thể, lục lạp.<br>Nguyên tắc: bổ sung, bán bảo toàn.<br>Diễn biến: tháo xoắn, tách mạch, tạo mồi; tổng hợp hai mạch mới; thay mồi, nối đoạn.<br>Kết quả: 2 DNA giống nhau, giống mẹ.<br>Ý nghĩa: truyền thông tin di truyền nguyên vẹn qua các thế hệ tế bào; cơ sở nhân đôi NST; ứng dụng PCR.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một gene tái bản 4 lần. Số phân tử DNA con có cả hai mạch được tạo hoàn toàn từ nguyên liệu môi trường là
= 14
- 16
- 15
- 30
> 2⁴ = 16, trừ 2 phân tử còn giữ mạch của DNA mẹ ban đầu.
? Người ta muốn tạo một thuốc chặn virus dựa trên tái bản DNA. Chất thích hợp nhất là chất
= giống nucleotide nhưng thiếu nhóm 3’-OH
- cung cấp thêm nhiều nucleotide bình thường
- làm tăng hoạt tính của enzyme ligase
- làm bền thêm màng của tế bào chủ
> Khi gắn vào mạch đang kéo dài, chất này không cho nucleotide tiếp theo gắn vào.
? Chạc tái bản di chuyển từ trái sang phải. Mạch khuôn có đầu 3’ ở bên trái sẽ cho mạch mới được tổng hợp
= liên tục, theo chiều từ trái sang phải
- gián đoạn, theo chiều từ trái sang phải
- liên tục, theo chiều từ phải sang trái
- gián đoạn, theo chiều từ phải sang trái
> Mạch mới bắt đầu bằng 5’ ở bên trái, kéo dài về bên phải, cùng chiều tháo xoắn.
?ds Một gene có 2A = 3G và có 2 400 liên kết hydrogen.
+ Gene có A = 600. > 2A + 3G = 3G + 3G = 6G = 2 400 → G = 400, A = 600.
- Gene có 2 400 nucleotide. > 2(600 + 400) = 2 000.
+ Gene dài 3 400 Å. > 1 000 · 3,4.
- Tỉ lệ G bằng 30%. > 400 : 2 000 = 20%.
?so Một số phân tử DNA chứa N-15 cùng tái bản 4 lần trong môi trường N-14, tạo ra 70 phân tử DNA chỉ chứa N-14. Ban đầu có bao nhiêu phân tử DNA? | 5 | phân tử
> Mỗi phân tử cho 2⁴ − 2 = 14 phân tử chỉ chứa N-14; 70 : 14 = 5.
?tl Meselson và Stahl nuôi E. coli nhiều thế hệ trong N-15, chuyển sang N-14. Sau thế hệ 1, li tâm DNA chỉ có một băng ở vị trí trung gian; sau thế hệ 2 có hai băng bằng nhau: trung gian và nhẹ. Kết quả này chứng minh điều gì?
> Thế hệ 1 chỉ có băng trung gian nên loại bỏ giả thuyết bảo toàn (sẽ có băng nặng và băng nhẹ). Thế hệ 2 có băng trung gian và băng nhẹ nên loại bỏ giả thuyết phân tán (sẽ chỉ có một băng). Vậy DNA tái bản theo kiểu bán bảo toàn: mỗi DNA con có một mạch cũ, một mạch mới.
?tl Một tế bào người có khoảng 6,4 tỉ cặp nucleotide. Vì sao tế bào vẫn tái bản xong DNA chỉ trong khoảng vài giờ?
> Trên mỗi phân tử DNA có rất nhiều điểm khởi đầu, mỗi điểm tạo hai chạc tái bản tiến về hai phía, nhiều phân tử DNA polymerase làm việc cùng lúc trên tất cả 46 NST. Nhờ tái bản đồng thời ở hàng nghìn đơn vị nên tổng thời gian rút ngắn.
""")
