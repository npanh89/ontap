from sinh12 import bai
B = bai(5, "Công nghệ di truyền", "✂️", """
✂️ | DNA tái tổ hợp | Cắt, nối, chuyển gene
🧫 | Thành tựu | Insulin, vaccine, hormone
🌽 | Sinh vật biến đổi gene | Lúa vàng, ngô Bt, cá hồi
⚖️ | Lợi ích và rủi ro | An toàn sinh học, đạo đức sinh học
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm DNA tái tổ hợp
: a) DNA tái tổ hợp là phân tử DNA được tạo thành từ [[hai hay nhiều nguồn DNA khác nhau|một loài duy nhất không đổi|RNA và protein]].
: b) Phân tử DNA nhỏ dùng để đưa gene vào tế bào nhận gọi là [[vector (thể truyền)|ribosome|đoạn mồi]], ví dụ [[plasmid|tRNA|histone]], virus.
: c) Vector phải có khả năng [[tự tái bản|tự phân huỷ|dịch mã]] và mang trình tự giúp gene chuyển được [[biểu hiện|loại bỏ|cắt nhỏ]] trong tế bào nhận.
@ Hoạt động 2. Các bước
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Tách chiết DNA chứa gene cần chuyển và vector :: Bước 1
* Dùng enzyme giới hạn cắt, ligase nối tạo DNA tái tổ hợp :: Bước 2
* Chuyển DNA tái tổ hợp vào tế bào nhận :: Bước 3
* Chọn lọc dòng tế bào mang DNA tái tổ hợp, nuôi cấy thu sản phẩm :: Bước 4
@ Hoạt động 3. Enzyme
: a) Enzyme giới hạn [[cắt|nối|tổng hợp]] DNA tại trình tự nhận biết đặc hiệu, tạo các đầu [[dính|tròn không khớp|protein]] có thể bắt cặp bổ sung.
: b) Để hai đoạn DNA khớp được với nhau, cần cắt gene và vector bằng [[cùng một loại enzyme giới hạn|hai loại enzyme bất kì|DNA polymerase]].
: c) Enzyme [[ligase|RNA polymerase|amylase]] tạo liên kết phosphodiester để nối hai đoạn DNA.
@ Hoạt động 4. Sinh vật biến đổi gene
: a) Sinh vật biến đổi gene là sinh vật có hệ gene được [[con người làm biến đổi, thường thêm gene từ loài khác|thay đổi do khí hậu|nhân đôi số NST]].
: b) Tạo động vật biến đổi gene: thường tiêm gene vào [[hợp tử (trứng vừa thụ tinh)|tế bào da|tế bào hồng cầu]], nuôi thành phôi rồi cấy vào con cái mang thai hộ.
: c) Tạo thực vật biến đổi gene: thường dùng [[Ti plasmid của vi khuẩn Agrobacterium|virus cúm|kim châm vào lá khô]] hoặc súng bắn gene, sau đó nuôi cấy mô tái sinh cây.
% Lúa vàng | Ngô Bt | Cá hồi biến đổi gene | Vi khuẩn E. coli tái tổ hợp
* Tổng hợp tiền chất vitamin A trong hạt :: Lúa vàng
* Tạo protein độc với sâu đục thân :: Ngô Bt
* Lớn nhanh nhờ gene hormone sinh trưởng :: Cá hồi biến đổi gene
* Sản xuất insulin người :: Vi khuẩn E. coli tái tổ hợp
! công nghệ gene mang lại lợi ích lớn nhưng cần đánh giá rủi ro với sức khoẻ, môi trường và tuân thủ đạo đức sinh học.
@@ II. Luyện tập
@ Bài 1. Lợi ích hay rủi ro?
% Lợi ích | Rủi ro cần kiểm soát
* Giảm lượng thuốc trừ sâu phun trên ruộng :: Lợi ích
* Gene kháng thuốc diệt cỏ phát tán sang cỏ dại :: Rủi ro cần kiểm soát
* Tạo thuốc chữa bệnh với giá rẻ hơn :: Lợi ích
* Gây dị ứng ở một số người dùng :: Rủi ro cần kiểm soát
@ Bài 2. Chọn dòng vi khuẩn
Plasmid mang gene kháng ampicillin. Sau khi chuyển plasmid vào E. coli, cấy lên môi trường có ampicillin.
: a) Vi khuẩn [[nhận được plasmid|không nhận plasmid|đã chết]] sẽ mọc thành khuẩn lạc.
: b) Gene kháng ampicillin đóng vai trò gene [[đánh dấu|gây bệnh|ức chế]].
@w Bài 3. Gene người trong vi khuẩn
Nếu tách một gene của người khỏi hệ gene rồi gắn vào plasmid, chuyển vào E. coli thì vi khuẩn có tạo được protein đúng như ở người không? Giải thích.
> Thường là không. Gene người có intron mà vi khuẩn không có bộ máy cắt intron nên mRNA bị dịch mã sai. Promoter của gene người cũng không được RNA polymerase của vi khuẩn nhận biết. Cách khắc phục: dùng DNA phiên mã ngược từ mRNA trưởng thành (không có intron) và gắn với promoter của vi khuẩn.
@@ III. Vận dụng
@w Bài 4. Tranh luận
Có nên trồng rộng rãi cây biến đổi gene ở nước ta không? Nêu ý kiến với ít nhất hai lí lẽ.
> Gợi ý: Đồng ý có điều kiện. Lợi ích: tăng năng suất, giảm thuốc trừ sâu, chịu hạn mặn. Rủi ro: gene phát tán, sâu kháng Bt, phụ thuộc nguồn giống, lo ngại dị ứng. Điều kiện: khảo nghiệm, cấp phép, dán nhãn để người dùng lựa chọn, trồng xen vùng không Bt, theo dõi lâu dài.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Phân tử DNA được tạo ra bằng cách nối các đoạn DNA từ các nguồn khác nhau gọi là
= DNA tái tổ hợp
- DNA ti thể
- DNA vòng kép
- DNA lặp lại
> Ví dụ plasmid mang gene insulin người.
? Enzyme dùng để cắt DNA tại các trình tự nhận biết đặc hiệu là
= enzyme giới hạn
- ligase
- DNA polymerase
- RNA polymerase
> Còn gọi là restrictase.
? Enzyme dùng để nối gene cần chuyển với plasmid là
= ligase
- enzyme giới hạn
- amylase
- protease
> Ligase tạo liên kết phosphodiester.
? Vector thường dùng để chuyển gene vào vi khuẩn là
= plasmid
- ribosome
- mRNA
- nhiễm sắc thể người
> Plasmid nhỏ, dạng vòng, tự tái bản.
? Vì sao E. coli thường được dùng làm tế bào nhận?
= Sinh sản nhanh, dễ nuôi cấy
- Có hệ gene lớn hơn tế bào người
- Có khả năng cắt bỏ intron
- Là sinh vật nhân thực đơn bào
> Nhờ đó thu được nhiều sản phẩm trong thời gian ngắn.
? Sản phẩm nào của công nghệ DNA tái tổ hợp dùng để điều trị bệnh tiểu đường?
= Insulin
- Interferon
- Penicillin
- Vitamin A
> Insulin người được sản xuất nhờ E. coli hoặc nấm men.
? Sinh vật có hệ gene được con người làm biến đổi bằng công nghệ gene gọi là
= sinh vật biến đổi gene
- thể đa bội
- con lai khác dòng
- thể song nhị bội
> Thường nhận thêm gene từ loài khác.
? Giống lúa vàng được chuyển gene để
= tổng hợp tiền chất vitamin A trong hạt
- chịu được nước mặn
- tạo protein độc diệt sâu
- chín sớm hơn bình thường
> β-carotene làm hạt có màu vàng.
? Ngô Bt mang gene của vi khuẩn Bacillus thuringiensis nên có khả năng
= kháng một số loài sâu hại
- cố định nitrogen từ không khí
- chịu ngập úng lâu ngày
- tạo ra vitamin A
> Gene quy định protein độc với ấu trùng sâu.
? Khi tạo động vật biến đổi gene, gene thường được tiêm vào
= hợp tử
- tế bào cơ
- tế bào thần kinh
- hồng cầu
> Để mọi tế bào của cơ thể đều mang gene chuyển.
? Vi khuẩn được dùng phổ biến để chuyển gene vào tế bào thực vật là
= Agrobacterium tumefaciens
- Streptococcus pneumoniae
- Lactobacillus
- Nitrosomonas
> Nhờ Ti plasmid của nó.
? Kĩ thuật dùng để kiểm tra nhanh tế bào có mang gene chuyển không là
= PCR
- quang phổ màu lá
- li tâm phân đoạn
- nhuộm Gram
> Khuếch đại đoạn gene chuyển bằng mồi đặc hiệu.
? Cừu biến đổi gene có thể được dùng để
= sản xuất protein chữa bệnh cho người trong sữa
- tạo ra loài mới trong tự nhiên
- cung cấp nhiễm sắc thể người
- thay thế cừu hoang dã
> Ví dụ cừu tiết protein α-1-antitrypsin trong sữa.
? Một rủi ro của cây trồng biến đổi gene với môi trường là
= gene chuyển có thể phát tán sang cây hoang dại
- làm cây mất khả năng quang hợp
- làm đất mất hết khoáng chất ngay lập tức
- làm thay đổi mã di truyền của mọi sinh vật
> Qua hạt phấn.
? Tế bào nhận vẫn có thể dịch mã đúng gene của loài khác vì mã di truyền có tính
= phổ biến
- thoái hoá
- đặc hiệu
- liên tục
> Hầu hết các loài dùng chung bộ mã.
?ds Xét quy trình tạo DNA tái tổ hợp.
+ Gene cần chuyển và vector nên được cắt bằng cùng loại enzyme giới hạn. > Tạo đầu dính bổ sung.
- Ligase dùng để cắt mở vòng plasmid. > Đó là enzyme giới hạn.
+ Vector thường mang gene đánh dấu để dễ chọn lọc. > Ví dụ gene kháng kháng sinh.
- Mọi tế bào nhận đều tiếp nhận được DNA tái tổ hợp. > Chỉ một tỉ lệ nhỏ, nên phải chọn lọc.
?ds Xét sinh vật biến đổi gene.
+ Gene chuyển có thể được di truyền cho đời sau. > Nếu có trong tế bào sinh dục.
- Mọi sinh vật có allele đột biến tự nhiên đều là sinh vật biến đổi gene. > Phải do con người dùng công nghệ gene.
+ Trước khi đưa ra thị trường cần đánh giá an toàn. > Với sức khoẻ và môi trường.
- Chỉ tạo được thực vật, không tạo được động vật biến đổi gene. > Có cá hồi, chuột, bò, cừu…
?ds Xét ứng dụng của công nghệ DNA tái tổ hợp.
+ Sản xuất vaccine viêm gan B từ nấm men. > Nấm men tạo kháng nguyên bề mặt của virus.
+ Sản xuất hormone sinh trưởng người từ E. coli. > Điều trị trẻ chậm lớn do thiếu hormone.
- Tạo quả dưa hấu không hạt tam bội. > Là ứng dụng đột biến đa bội.
- Nuôi cấy mô để nhân nhanh giống lan. > Là công nghệ tế bào, không tạo DNA tái tổ hợp.
?tl Công nghệ DNA tái tổ hợp là gì? Tóm tắt nguyên lí.
> Là công nghệ tạo ra phân tử DNA từ hai nguồn khác nhau rồi chuyển vào tế bào nhận để biểu hiện gene, tạo sản phẩm.<br>Nguyên lí: tách gene và vector; cắt bằng cùng enzyme giới hạn; nối bằng ligase; chuyển vào tế bào nhận (biến nạp, tải nạp); chọn lọc dòng tế bào có DNA tái tổ hợp; nuôi cấy, tách chiết, tinh sạch sản phẩm.
?tl Trình bày nguyên lí tạo thực vật và động vật biến đổi gene.
> Động vật: tạo vector mang gene, tiêm vào hợp tử (hoặc chuyển vào tế bào gốc phôi), nuôi thành phôi, cấy vào con cái mang thai hộ, kiểm tra con sinh ra bằng PCR.<br>Thực vật: gắn gene vào Ti plasmid, cho Agrobacterium xâm nhiễm mô thực vật hoặc dùng súng bắn gene, chọn lọc tế bào, nuôi cấy tái sinh cây, kiểm tra và khảo nghiệm.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cắt plasmid bằng enzyme giới hạn X và cắt gene bằng enzyme giới hạn Y tạo đầu dính khác nhau thì
= hai đoạn không bắt cặp bổ sung được với nhau
- ligase vẫn nối được với hiệu suất cao nhất
- plasmid sẽ tự tổng hợp thêm gene mới
- gene sẽ tự cài vào nhiễm sắc thể vi khuẩn
> Cần cùng loại enzyme hoặc enzyme tạo đầu dính giống nhau.
? Plasmid vòng có 2 vị trí cắt của enzyme giới hạn E. Sau khi cắt hoàn toàn, số đoạn DNA thu được là
= 2
- 1
- 3
- 4
> DNA vòng có n vị trí cắt cho n đoạn.
? Để sản xuất insulin người trong E. coli, người ta tạo gene từ mRNA trưởng thành bằng phiên mã ngược nhằm
= loại bỏ intron khỏi gene
- tăng số intron trong gene
- thay đổi bộ mã di truyền
- rút ngắn chuỗi insulin
> Vi khuẩn không có cơ chế cắt intron.
? Thứ tự đúng khi tạo vi khuẩn sản xuất insulin: (1) chọn lọc dòng; (2) cắt, nối DNA; (3) tách gene và plasmid; (4) chuyển vào E. coli; (5) nuôi cấy, tinh sạch.
= 3 – 2 – 4 – 1 – 5
- 2 – 3 – 4 – 1 – 5
- 3 – 4 – 2 – 1 – 5
- 1 – 3 – 2 – 4 – 5
> Tách → cắt nối → chuyển → chọn → nuôi.
? Trồng xen một phần diện tích ngô thường cạnh ngô Bt nhằm
= làm chậm sự tiến hoá tính kháng của sâu
- tăng lượng độc tố Bt trong ngô thường
- làm ngô Bt biến đổi thành ngô thường
- tăng số lần phun thuốc trừ sâu
> Duy trì các cá thể sâu mẫn cảm giao phối với sâu kháng.
? Chuột biến đổi gene mang gene gây bệnh của người được dùng chủ yếu để
= nghiên cứu cơ chế bệnh và thử thuốc
- làm thực phẩm giàu dinh dưỡng
- thay thế chuột hoang dã
- sản xuất vitamin cho cây trồng
> Là mô hình động vật của bệnh ở người.
? Chỉnh sửa gene ở phôi người gây nhiều tranh cãi về đạo đức nhất vì
= thay đổi được truyền cho các thế hệ sau mà họ không thể đồng ý
- kĩ thuật này không thể thực hiện ở bất kì tế bào nào
- làm mọi người có cùng nhóm máu
- phôi người không có gene để chỉnh sửa
> Ngoài ra còn nguy cơ sai đích, bất bình đẳng.
? Người ta chuyển gene phát sáng vào E. coli bằng plasmid có gene kháng ampicillin. Khuẩn lạc mọc trên môi trường có ampicillin nhưng không phát sáng có thể do
= nhận plasmid không mang gene phát sáng
- không nhận được plasmid nào
- ampicillin làm mất màu khuẩn lạc
- vi khuẩn đã mất hết ribosome
> Plasmid tự đóng vòng lại mà chưa gắn gene.
? Dùng vi khuẩn biến đổi gene phân giải dầu để xử lí tràn dầu cần thận trọng vì
= chúng có thể phát tán, ảnh hưởng hệ sinh thái tự nhiên
- chúng không sống được trong nước biển
- chúng tạo ra nhiều dầu hơn lượng ban đầu
- chúng làm nước biển mất hết muối
> Cần đánh giá rủi ro sinh học.
?ds Thí nghiệm: 4 đĩa nuôi E. coli. Plasmid P mang gene kháng ampicillin.{{bang("Đĩa|Vi khuẩn|Môi trường|Kết quả;;1|Không nhận P|Không có ampicillin|Mọc dày;;2|Không nhận P|Có ampicillin|Không mọc;;3|Đã xử lí với P|Không có ampicillin|Mọc dày;;4|Đã xử lí với P|Có ampicillin|18 khuẩn lạc")}}
+ Các khuẩn lạc ở đĩa 4 là những vi khuẩn đã nhận plasmid. > Chỉ chúng mới kháng ampicillin.
+ Đĩa 2 chứng tỏ vi khuẩn ban đầu mẫn cảm với ampicillin. > Đây là đối chứng.
- Mọi vi khuẩn ở đĩa 3 đều mang plasmid. > Môi trường không chọn lọc nên có cả vi khuẩn không nhận.
- Ampicillin đã tạo ra gene kháng thuốc ở đĩa 4. > Gene có sẵn trên plasmid, ampicillin chỉ chọn lọc.
?ds So sánh ruộng bông thường và bông Bt trong một vụ.{{bang("Chỉ số|Bông thường|Bông Bt;;Năng suất (tạ/ha)|18|22;;Số lần phun thuốc|10|3;;Giá giống (triệu đồng/ha)|0,8|2")}}
+ Bông Bt giảm 70% số lần phun thuốc. > (10 − 3) : 10.
+ Năng suất bông Bt cao hơn khoảng 22%. > 4 : 18 = 22,2%.
- Bông Bt không có bất kì nhược điểm nào. > Giá giống cao, nguy cơ sâu kháng.
- Bông Bt chứa thuốc trừ sâu hoá học. > Chứa protein do gene của vi khuẩn quy định.
?so Một plasmid vòng dài 5 000 cặp nucleotide được mở vòng và gắn thêm một gene dài 1 200 cặp nucleotide. Plasmid tái tổ hợp dài bao nhiêu cặp nucleotide? | 6200 | cặp nucleotide
> 5 000 + 1 200 = 6200.
?so Một đoạn DNA thẳng có 3 vị trí cắt của một enzyme giới hạn. Cắt hoàn toàn thu được bao nhiêu đoạn? | 4 | đoạn
> DNA thẳng có n vị trí cắt cho n + 1 đoạn: 4 đoạn.
?so Từ 1 phân tử DNA, sau 10 chu kì PCR (hiệu suất 100%) thu được bao nhiêu phân tử DNA mạch kép? | 1024 | phân tử
> 2¹⁰ = 1024.
?tl So sánh lai hữu tính và công nghệ gene trong việc tạo giống mới.
> Lai hữu tính: thực hiện giữa các cá thể cùng loài hoặc gần loài, tổ hợp lại nhiều gene một cách ngẫu nhiên, mất nhiều thế hệ chọn lọc.<br>Công nghệ gene: chuyển được gene giữa các loài xa nhau, chỉ chuyển gene mong muốn, nhanh hơn; nhưng cần kĩ thuật cao, chi phí lớn và phải đánh giá an toàn.
?tl Nêu các lợi ích và rủi ro của sinh vật biến đổi gene, kèm biện pháp kiểm soát.
> Lợi ích: năng suất, chất lượng cao, giảm thuốc trừ sâu, tạo thuốc, mô hình nghiên cứu bệnh.<br>Rủi ro: dị ứng, phát tán gene, sâu kháng, giảm đa dạng giống, vấn đề đạo đức.<br>Biện pháp: khảo nghiệm, cấp phép, dán nhãn, vùng cách li, giám sát sau khi lưu hành, tuyên truyền thông tin chính xác.
# nc | Bài tập vận dụng | Nâng cao | 30
? Enzyme giới hạn EcoRI nhận biết trình tự 5’-GAATTC-3’ và cắt giữa G và A. Đầu dính tạo thành có trình tự mạch đơn là
= 5’-AATT
- 5’-GAAT
- 5’-TTAA
- 5’-CTTA
> Cắt G↓AATTC trên cả hai mạch, mỗi đầu thừa 5’-AATT.
? Liệu pháp gene chữa bệnh SCID do thiếu enzyme ADA thường đưa gene lành vào
= tế bào gốc tuỷ xương của người bệnh
- tế bào hồng cầu trưởng thành
- tế bào da chết ở bề mặt
- tế bào niêm mạc miệng
> Tế bào gốc tạo ra các bạch cầu mang gene lành lâu dài.
? Muốn cà chua vừa chịu mặn vừa giữ hệ gene gần như nguyên vẹn, cách phù hợp nhất là
= chuyển gene chịu mặn vào tế bào rồi tái sinh cây
- lai cà chua với cây ngập mặn bằng thụ phấn
- gây đa bội hoá bằng colchicine
- nuôi cấy hạt phấn rồi lưỡng bội hoá
> Chỉ thêm một gene xác định.
?ds Một gene 1 000 cặp nucleotide có một vị trí cắt của enzyme E ở giữa gene. Plasmid 4 000 cặp nucleotide có một vị trí cắt của E.
- Dùng E để tách nguyên vẹn gene này là phù hợp. > E cắt đôi gene làm hỏng gene.
+ Cắt plasmid bằng E thu được một đoạn thẳng 4 000 cặp nucleotide. > Vòng có một vị trí cắt thì thành thẳng.
+ Nên chọn enzyme khác cắt ở hai bên gene. > Giữ nguyên vẹn gene.
- Cắt gene bằng E thu được 3 đoạn. > DNA thẳng một vị trí cắt cho 2 đoạn.
?so Một mẻ nuôi 200 lít vi khuẩn tái tổ hợp cho 15 mg insulin mỗi lít, hao hụt 20% khi tinh sạch. Thu được bao nhiêu gam insulin? | 2.4 | gam
> 200 · 15 · 0,8 = 2 400 mg = 2,4 g.
?tl Đề xuất quy trình tạo cây đu đủ kháng virus đốm vòng bằng công nghệ gene.
> Tách gene quy định vỏ protein của virus (qua phiên mã ngược từ RNA virus); gắn vào Ti plasmid cùng promoter hoạt động ở thực vật và gene đánh dấu; đưa vào Agrobacterium, lây nhiễm mô phôi đu đủ; chọn lọc tế bào mang gene trên môi trường chọn lọc; tái sinh cây; kiểm tra bằng PCR; thử kháng bệnh trong nhà lưới; khảo nghiệm an toàn rồi mới trồng đại trà.
?tl Nhà nước ta ưu tiên đầu tư cho công nghệ gene. Nêu ba lĩnh vực nên ưu tiên và lí do.
> Ví dụ: 1) Giống cây chịu hạn, mặn vì nước ta chịu ảnh hưởng mạnh của biến đổi khí hậu. 2) Vaccine, thuốc sinh học, xét nghiệm để chủ động phòng chống dịch, giảm phụ thuộc nhập khẩu. 3) Vi sinh vật xử lí ô nhiễm, phân bón sinh học cho nông nghiệp bền vững. Đi kèm là đào tạo nhân lực, phòng thí nghiệm và luật an toàn sinh học.
""")
