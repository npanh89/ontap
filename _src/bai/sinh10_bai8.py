from thpt import bai
B = bai("sinh10", 8, "Tế bào nhân thực", "🏭", """
🧠 | Nhân tế bào | Trung tâm điều khiển
🏭 | Bào quan | Ti thể, lục lạp, lưới nội chất, Golgi…
🧱 | Màng, thành, khung xương | Cấu trúc và chức năng
🔀 | So sánh | Thực vật, động vật, nhân sơ
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Đặc điểm chung
: a) Tế bào nhân thực có kích thước khoảng [[10 – 100 µm|1 – 5 µm|1 – 5 mm]].
: b) Có [[nhân hoàn chỉnh với màng nhân|vùng nhân không có màng]] và [[nhiều bào quan có màng|không có bào quan có màng]].
: c) Hệ thống [[nội màng|plasmid|vỏ nhầy]] chia tế bào chất thành các khoang riêng biệt.
@ Hoạt động 2. Chú thích hình tế bào động vật
{{nhan_thuc()}}
% Nhân | Ti thể | Lưới nội chất hạt | Bộ máy Golgi | Lysosome | Màng sinh chất | Trung thể
* Số 1 :: Nhân
* Số 2 :: Ti thể
* Số 3 :: Lưới nội chất hạt
* Số 4 :: Bộ máy Golgi
* Số 5 :: Lysosome
* Số 6 :: Màng sinh chất
* Số 7 :: Trung thể
@ Hoạt động 3. Ghép bào quan với chức năng
% Nhân | Ti thể | Lục lạp | Ribosome | Lưới nội chất hạt | Lưới nội chất trơn | Peroxisome | Bộ máy Golgi | Lysosome
* Chứa DNA, điều khiển mọi hoạt động của tế bào :: Nhân
* Hô hấp tế bào, tạo phần lớn ATP :: Ti thể
* Quang hợp :: Lục lạp
* Nơi tổng hợp protein, không có màng bao bọc :: Ribosome
* Tổng hợp protein tiết ra ngoài và protein của màng :: Lưới nội chất hạt
* Tổng hợp lipid, chuyển hóa đường, khử độc :: Lưới nội chất trơn
* Phân giải `H2O2`, chất độc, chuyển hóa lipid :: Peroxisome
* Biến đổi, đóng gói, phân phối sản phẩm :: Bộ máy Golgi
* Phân hủy chất, bào quan già nhờ enzyme thủy phân :: Lysosome
@ Hoạt động 4. Màng sinh chất theo mô hình khảm động
{{mang()}}
% Phospholipid | Protein xuyên màng | Glycoprotein | Cholesterol | Protein bám màng
* Số 1, tạo lớp kép :: Phospholipid
* Số 2, vận chuyển các chất qua màng :: Protein xuyên màng
* Số 3, giúp tế bào nhận biết nhau :: Glycoprotein
* Số 4, ổn định độ linh hoạt của màng động vật :: Cholesterol
* Số 5, chỉ bám ở một mặt của màng :: Protein bám màng
! "khảm" vì protein nằm xen trong lớp phospholipid; "động" vì các phân tử có thể di chuyển.
@ Hoạt động 5. Các cấu trúc khác
% Khung xương tế bào | Thành tế bào | Chất nền ngoại bào | Không bào trung tâm
* Vi ống, vi sợi, sợi trung gian: nâng đỡ, giữ hình dạng, vận chuyển :: Khung xương tế bào
* Cellulose ở thực vật, chitin ở nấm :: Thành tế bào
* Collagen, proteoglycan: liên kết các tế bào động vật thành mô :: Chất nền ngoại bào
* Chứa nước, ion, sắc tố ở tế bào thực vật :: Không bào trung tâm
@ Hoạt động 6. Các tế bào kết nối với nhau
% Mối nối kín | Mối nối hở | Cầu sinh chất
* Các tế bào động vật ép sát nhau, chất không lọt qua khe giữa chúng :: Mối nối kín
* Kênh nhỏ cho ion, phân tử nhỏ đi qua giữa hai tế bào động vật :: Mối nối hở
* Kênh xuyên qua thành, nối tế bào chất của hai tế bào thực vật :: Cầu sinh chất
@@ II. Luyện tập
@ Bài 1. Tế bào thực vật hay tế bào động vật?
% Chỉ có ở tế bào thực vật | Chỉ có ở tế bào động vật | Có ở cả hai
* Lục lạp :: Chỉ có ở tế bào thực vật
* Thành cellulose :: Chỉ có ở tế bào thực vật
* Trung thể :: Chỉ có ở tế bào động vật
* Ti thể :: Có ở cả hai
* Bộ máy Golgi :: Có ở cả hai
! so sánh tế bào động vật với tế bào thực vật có hoa.
@ Bài 2. Số lớp màng
% Không có màng | Màng đơn | Màng kép
* Ribosome :: Không có màng
* Lysosome :: Màng đơn
* Ti thể :: Màng kép
* Lục lạp :: Màng kép
* Nhân :: Màng kép
* Bộ máy Golgi :: Màng đơn
@ Bài 3. Đường đi của protein tiết
: Protein được tổng hợp ở [[lưới nội chất hạt|ti thể|lysosome]], chuyển bằng túi tiết đến [[bộ máy Golgi|nhân|trung thể]] để hoàn thiện, rồi theo túi tiết đến [[màng sinh chất|lục lạp|hạch nhân]] và ra ngoài.
@w Bài 4. So sánh ti thể và lục lạp
Nêu hai điểm giống và hai điểm khác.
> Giống: có màng kép; có DNA vòng, ribosome 70S; tạo ATP. Khác: ti thể có màng trong gấp nếp, hô hấp tế bào, có ở hầu hết tế bào nhân thực; lục lạp có hai màng trơn nhẵn, bên trong có thylakoid, quang hợp, chỉ có ở tế bào quang hợp của thực vật, tảo.
@@ III. Vận dụng
@w Bài 5. Tế bào và nhà máy
Ví tế bào như một nhà máy. Hãy tìm bộ phận tương ứng với: ban giám đốc, nhà máy điện, dây chuyền sản xuất, phòng đóng gói, khu xử lí rác, cổng bảo vệ.
> Ban giám đốc: nhân. Nhà máy điện: ti thể. Dây chuyền sản xuất: ribosome, lưới nội chất. Phòng đóng gói, chuyển phát: bộ máy Golgi. Khu xử lí rác: lysosome. Cổng bảo vệ: màng sinh chất.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Đặc điểm chỉ có ở tế bào nhân thực là
= có màng nhân và bào quan có màng
- có ribosome
- có màng sinh chất
- có vật chất di truyền là DNA
> Các đặc điểm còn lại có ở cả tế bào nhân sơ.
? Bào quan nào là nơi tạo ra phần lớn ATP cho tế bào?
= Ti thể
- Bộ máy Golgi
- Lysosome
- Ribosome
> Thông qua hô hấp tế bào.
? Bào quan thực hiện quang hợp là
= lục lạp
- ti thể
- peroxisome
- không bào
> Chứa diệp lục trên màng thylakoid.
? Thành phần của nhân là nơi tổng hợp rRNA là
= hạch nhân
- màng nhân
- lỗ màng nhân
- dịch nhân
> rRNA kết hợp với protein tạo tiểu đơn vị ribosome.
? Lưới nội chất hạt khác lưới nội chất trơn ở chỗ
= có đính ribosome
- có DNA
- có màng kép
- không có màng
> Nên tham gia tổng hợp protein.
? Chức năng của bộ máy Golgi là
= biến đổi, đóng gói, phân phối sản phẩm
- tổng hợp DNA
- phân giải glucose
- quang hợp
> Gồm các túi dẹt xếp cạnh nhau.
? Bào quan chứa nhiều enzyme thủy phân, phân hủy bào quan già là
= lysosome
- ribosome
- lục lạp
- trung thể
> Lysosome có màng đơn.
? Peroxisome có vai trò
= phân giải acid béo, khử độc, phân hủy `H2O2`
- tổng hợp protein
- tạo thoi phân bào
- lưu trữ thông tin di truyền
> Có enzyme catalase phân giải `H2O2`.
? Không bào trung tâm lớn thường gặp ở
= tế bào thực vật trưởng thành
- tế bào hồng cầu
- tế bào vi khuẩn
- tế bào cơ
> Chứa dịch gồm nước, ion, sắc tố.
? Bào quan có ở tế bào động vật mà KHÔNG có ở tế bào thực vật bậc cao là
= trung thể
- ti thể
- ribosome
- bộ máy Golgi
> Trung thể tham gia hình thành thoi phân bào.
? Thành tế bào thực vật được cấu tạo chủ yếu từ
= cellulose
- chitin
- peptidoglycan
- collagen
> Chitin ở nấm, peptidoglycan ở vi khuẩn.
? Mô hình cấu trúc màng sinh chất được gọi là
= khảm động
- xoắn kép
- chìa khóa – ổ khóa
- bán bảo toàn
> Do Singer và Nicolson đề xuất năm 1972.
? Khung xương tế bào gồm
= vi ống, vi sợi, sợi trung gian
- DNA, RNA, ribosome
- cellulose, pectin, lignin
- phospholipid, cholesterol, glycoprotein
> Là mạng lưới sợi protein.
? Ba bào quan có màng kép là
= nhân, ti thể, lục lạp
- nhân, ribosome, Golgi
- ti thể, lysosome, không bào
- lục lạp, peroxisome, lưới nội chất
> Các bào quan có màng khác có màng đơn.
? Cấu trúc giúp các chất trao đổi giữa nhân và tế bào chất là
= lỗ màng nhân
- hạch nhân
- chất nhiễm sắc
- trung tử
> mRNA, ribosome đi ra; protein, nucleotide đi vào.
?ds Xét các bào quan.
+ Ti thể có DNA và ribosome riêng. > Nên tự tổng hợp được một số protein.
- Ribosome có màng đơn bao bọc. > Ribosome không có màng.
+ Lưới nội chất trơn tổng hợp lipid. > Ngoài ra khử độc, dự trữ `Ca^2+`.
- Lysosome có nhiều ở tế bào thực vật trưởng thành. > Ở thực vật, không bào thực hiện vai trò tương tự.
?ds Xét màng sinh chất.
+ Màng có tính thấm chọn lọc. > Chỉ cho một số chất đi qua.
- Các phân tử phospholipid đứng yên một chỗ. > Chúng di chuyển liên tục trong lớp của mình.
+ Glycoprotein giúp tế bào nhận ra nhau. > Đóng vai trò "dấu chuẩn".
- Đầu ưa nước của phospholipid quay vào giữa màng. > Đuôi kị nước quay vào giữa, đầu ưa nước quay ra ngoài.
?ds So sánh tế bào thực vật và tế bào động vật.
+ Tế bào thực vật có thành tế bào còn tế bào động vật thì không. > Nên tế bào thực vật có hình dạng ổn định.
- Tế bào thực vật có lục lạp nên không cần ti thể. > Vẫn cần ti thể để hô hấp.
+ Tế bào thực vật dự trữ tinh bột, tế bào động vật dự trữ glycogen. > Đều là đường đa từ glucose.
- Tế bào rễ cây có nhiều lục lạp. > Tế bào rễ không tiếp xúc ánh sáng nên thường không có.
?tl Trình bày cấu trúc và chức năng của nhân tế bào.
> Cấu trúc: màng kép có nhiều lỗ nhân; bên trong là dịch nhân chứa chất nhiễm sắc (DNA và protein histone) và hạch nhân (tổng hợp rRNA). Chức năng: mang thông tin di truyền, là trung tâm điều khiển các hoạt động của tế bào thông qua tổng hợp protein.
?tl Lập bảng so sánh tế bào nhân sơ và tế bào nhân thực (ít nhất bốn tiêu chí).
> Kích thước: 1–5 µm; 10–100 µm. Nhân: chưa có màng nhân; có màng nhân kép. DNA: một phân tử vòng; nhiều phân tử thẳng kết hợp histone. Bào quan có màng: không; có. Ribosome: 70S; 80S (70S trong ti thể, lục lạp). Khung xương tế bào, nội màng: không; có.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Tế bào nào sau đây của người có nhiều ti thể nhất?
= Tế bào cơ tim
- Tế bào hồng cầu
- Tế bào biểu bì da
- Tế bào xương
> Tim co bóp liên tục nên cần nhiều ATP; hồng cầu trưởng thành không có ti thể.
? Tế bào bạch cầu tiêu diệt vi khuẩn bằng thực bào có nhiều
= lysosome
- lục lạp
- lưới nội chất trơn
- không bào trung tâm
> Enzyme trong lysosome tiêu hóa vi khuẩn.
? Tế bào gan ở người uống nhiều rượu có lưới nội chất trơn phát triển vì
= bào quan này tham gia khử độc
- bào quan này tổng hợp protein tiết
- bào quan này phân giải glycogen thành rượu
- bào quan này tạo ra nhiều ATP
> Gan phải tăng khả năng khử độc.
? Tế bào tuyến tụy tiết nhiều enzyme (protein) nên có
= lưới nội chất hạt và bộ máy Golgi phát triển
- lưới nội chất trơn và peroxisome phát triển
- lục lạp và không bào phát triển
- trung thể và lysosome phát triển
> Để tổng hợp, đóng gói protein tiết.
? Nòng nọc đứt đuôi khi biến thành ếch nhờ hoạt động mạnh của
= lysosome
- ribosome
- ti thể
- Golgi
> Enzyme trong lysosome phân hủy tế bào đuôi.
? Lấy nhân tế bào sinh dưỡng của ếch thuộc nòi A cấy vào trứng đã bỏ nhân của nòi B. Ếch con mang đặc điểm của
= nòi A, chứng tỏ nhân quy định đặc điểm của cơ thể
- nòi B, chứng tỏ tế bào chất quy định mọi đặc điểm
- cả nòi A và nòi B như con lai
- không giống nòi nào
> Hầu hết vật chất di truyền nằm trong nhân.
? Một loại thuốc phá hủy vi ống. Hoạt động bị ảnh hưởng trực tiếp là
= phân li nhiễm sắc thể, chuyển động của lông, roi
- tổng hợp tinh bột trong lục lạp
- phân li nước trong quang hợp
- tổng hợp rRNA ở hạch nhân
> Thoi phân bào, lông, roi đều cấu tạo từ vi ống.
? Màng trong ti thể gấp nếp có ý nghĩa
= tăng diện tích chứa enzyme và chuỗi truyền electron
- tăng diện tích hấp thụ ánh sáng
- giảm lượng DNA trong ti thể
- ngăn không cho oxygen đi vào
> Diện tích lớn hơn nên tạo nhiều ATP hơn.
? Người hút thuốc lá có lông ở tế bào niêm mạc đường hô hấp bị liệt nên dễ
= viêm đường hô hấp do bụi, vi khuẩn không bị đẩy ra
- thiếu máu do hồng cầu bị vỡ
- tiêu chảy do ruột co bóp mạnh
- loãng xương do mất calcium
> Lông chuyển động đẩy chất nhầy ra ngoài.
? Khi ghép tạng, cơ thể nhận có thể thải loại mô ghép vì
= glycoprotein trên màng tế bào ghép bị nhận ra là lạ
- tế bào ghép không có ti thể
- tế bào ghép có thành cellulose
- tế bào ghép không có nhân
> Glycoprotein là dấu chuẩn đặc trưng cho từng cá thể.
?ds Phân tích thành phần ba loại tế bào (+ là có, − là không).{{bang("Cấu trúc | Tế bào X | Tế bào Y | Tế bào Z;;Màng nhân | − | + | +;;Thành tế bào | + | + | −;;Lục lạp | − | + | −;;Ribosome | + | + | +")}}
+ X là tế bào nhân sơ. > Không có màng nhân.
+ Y là tế bào thực vật (hoặc tảo). > Có màng nhân, thành, lục lạp.
- Z là tế bào nấm. > Nấm có thành tế bào chitin.
- Chỉ Y và Z có DNA. > Mọi tế bào đều có DNA.
?ds Đánh dấu phóng xạ amino acid cho vào tế bào tiết rồi theo dõi: sau 3 phút ở lưới nội chất hạt, 20 phút ở Golgi, 90 phút ở ngoài tế bào.
+ Protein được tổng hợp ở ribosome trên lưới nội chất hạt. > Amino acid đánh dấu xuất hiện đầu tiên ở đó.
+ Protein đi qua bộ máy Golgi trước khi ra ngoài. > Theo thứ tự thời gian.
- Protein được tổng hợp ở bộ máy Golgi. > Golgi chỉ hoàn thiện, đóng gói.
+ Protein ra ngoài bằng xuất bào. > Túi tiết hòa với màng sinh chất.
?so Tế bào gan có 1 600 ti thể, chiếm khoảng 20% thể tích tế bào. Thể tích tế bào là 5 000 µm³. Thể tích trung bình một ti thể là bao nhiêu µm³ (làm tròn đến hàng phần mười)? | 0.6 | µm³
> 5 000 · 20% = 1 000; 1 000 : 1 600 = 0,625 ≈ 0,6.
?so Ảnh chụp một lục lạp dài 30 mm ở độ phóng đại 6 000 lần. Chiều dài thật của lục lạp là bao nhiêu µm? | 5 | µm
> 30 mm = 30 000 µm; 30 000 : 6 000 = 5 µm.
? Ti thể và lục lạp mới trong tế bào được tạo ra bằng cách
= phân đôi từ ti thể, lục lạp có trước
- bộ máy Golgi đóng gói tạo thành
- lưới nội chất trơn tách ra
- tổng hợp trực tiếp từ amino acid trong nhân
> Chúng có DNA và ribosome riêng nên tự nhân đôi được.
? Các tế bào lót mặt trong ruột liên kết bằng mối nối kín. Ý nghĩa là
= các chất phải đi qua tế bào, không lọt qua khe giữa các tế bào
- các tế bào trao đổi ion nhanh với nhau
- các tế bào dễ tách rời để di chuyển
- các tế bào có chung một nhân
> Nhờ đó ruột kiểm soát được chất đi vào máu.
?tl Nếu bộ khung xương tế bào bị hỏng, tế bào động vật sẽ bị ảnh hưởng như thế nào?
> Tế bào không giữ được hình dạng, bào quan không được neo giữ đúng vị trí; túi vận chuyển, bào quan không di chuyển được; tế bào khó vận động, không hình thành thoi phân bào nên không phân chia bình thường.
?tl Trình bày sự phối hợp giữa nhân, ribosome, lưới nội chất hạt, Golgi, màng sinh chất khi tế bào tiết kháng thể.
> Gene kháng thể trong nhân phiên mã tạo mRNA; mRNA qua lỗ nhân ra tế bào chất, đến ribosome trên lưới nội chất hạt để tổng hợp chuỗi polypeptide; protein vào lòng lưới, cuộn gập; túi vận chuyển đưa sang Golgi để gắn thêm đường, đóng gói; túi tiết di chuyển trên khung xương tế bào đến màng, hòa nhập và giải phóng kháng thể ra ngoài. Ti thể cung cấp ATP.
?tl Vì sao hồng cầu người trưởng thành không có nhân và ti thể? Điều này có lợi và bất lợi gì?
> Lợi: có thêm chỗ chứa hemoglobin, hình đĩa lõm hai mặt tăng diện tích trao đổi khí; không có ti thể nên không tiêu thụ oxygen đang vận chuyển. Bất lợi: không tổng hợp protein mới, không tự sửa chữa, không phân chia, nên chỉ sống khoảng 120 ngày, cơ thể phải tạo mới liên tục.
# nc | Bài tập vận dụng | Nâng cao | 25
? Bệnh Tay-Sachs do thiếu một enzyme phân giải lipid trong lysosome. Hậu quả với tế bào thần kinh là
= lipid tích tụ trong lysosome, tế bào bị tổn thương
- tế bào thiếu lipid để tạo màng
- tế bào không tổng hợp được protein
- lysosome biến mất khỏi tế bào
> Enzyme thiếu nên chất không được phân hủy.
? Cho màng tế bào chuột (đánh dấu xanh) dung hợp với màng tế bào người (đánh dấu đỏ). Sau 40 phút, hai màu trộn đều. Thí nghiệm chứng minh
= protein màng có khả năng di chuyển trong màng
- màng có tính thấm chọn lọc
- protein màng được tổng hợp mới hoàn toàn
- màng không có phospholipid
> Tính "động" của mô hình khảm động.
? Loài cá sống ở vùng nước lạnh có màng tế bào chứa nhiều acid béo không no hơn nhằm
= giữ cho màng không bị đông cứng
- làm màng cứng chắc hơn
- ngăn nước ra khỏi tế bào
- tăng khối lượng cơ thể
> Đuôi acid béo không no gấp khúc làm các phân tử xếp lỏng lẻo, màng linh hoạt hơn.
? Chất ức chế ribosome 70S có thể gây tác dụng phụ ở người vì
= ribosome trong ti thể của người gần giống loại 70S
- ribosome trong tế bào chất của người gần giống loại 70S
- màng nhân của người có ribosome 70S
- lysosome của người chứa ribosome 70S
> Tổng hợp protein ở ti thể bị ảnh hưởng.
?ds Tách các bào quan của tế bào lá và đặt trong ống nghiệm riêng, có ánh sáng, `CO2`, pyruvate, ADP.
+ Ống chứa lục lạp có thể thải `O2`. > Quang hợp vẫn xảy ra ở lục lạp nguyên vẹn.
+ Ống chứa ti thể tiêu thụ `O2`. > Ti thể oxi hóa pyruvate.
- Ống chỉ chứa ribosome tạo ra nhiều ATP. > Ribosome tổng hợp protein, không tạo ATP.
- Nếu che tối, ống chứa ti thể sẽ ngừng hoạt động. > Hô hấp không cần ánh sáng.
?so Một tế bào tiết có 200 túi tiết, mỗi túi đóng góp 0,5 µm² màng khi xuất bào. Nếu tất cả hòa vào màng sinh chất có diện tích ban đầu 400 µm² và không có nhập bào, diện tích màng tăng bao nhiêu phần trăm? | 25 | %
> 200 · 0,5 = 100 µm²; 100 : 400 = 25%.
?tl Bạn em nói: "Tế bào thực vật tiến hóa hơn tế bào động vật vì có thêm lục lạp và thành tế bào." Em có đồng ý không?
> Không. Mỗi loại tế bào thích nghi với lối sống riêng. Thực vật sống cố định, tự dưỡng nên có lục lạp, thành tế bào, không bào lớn. Động vật di chuyển, dị dưỡng nên không có thành, màng linh hoạt, có trung thể, lysosome, chất nền ngoại bào giúp tạo mô chuyên hóa. Không thể nói loại nào "tiến hóa hơn" chỉ dựa vào số bào quan.
""")
