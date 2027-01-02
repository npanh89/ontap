from thpt import bai
B = bai("hoa12", 6, "Tinh bột và cellulose", "🌾", """
🌀 | Cấu tạo | Amylose, amylopectin; α-glycoside và β-glycoside
🧪 | Tính chất hóa học | Thủy phân, màu với iodine, cellulose nitrate
🌿 | Trạng thái tự nhiên | Hạt, củ; gỗ, sợi bông
🏭 | Ứng dụng | Lương thực, ethanol, giấy, tơ sợi
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cấu tạo phân tử
% Amylose | Amylopectin | Cellulose
* Mạch không nhánh, xoắn, liên kết α-1,4-glycoside :: Amylose
* Mạch phân nhánh, có thêm liên kết α-1,6-glycoside :: Amylopectin
* Mạch không nhánh, kéo dài, liên kết β-1,4-glycoside :: Cellulose
! tinh bột và cellulose đều có công thức (C₆H₁₀O₅)ₙ nhưng giá trị n và cấu trúc khác nhau nên không phải là đồng phân của nhau.
@ Hoạt động 2. Tính chất hóa học của tinh bột
: a) Thủy phân hoàn toàn tinh bột tạo ra [[glucose|fructose|saccharose]].
: b) Thủy phân không hoàn toàn tạo ra dextrin, [[maltose|cellulose|fructose]], glucose.
: c) Hồ tinh bột tác dụng với dung dịch iodine cho màu [[xanh tím|đỏ gạch|vàng]]; khi đun nóng màu [[biến mất|đậm hơn]], để nguội lại hiện ra.
@ Hoạt động 3. Tính chất hóa học của cellulose
: a) Thủy phân hoàn toàn cellulose cũng tạo ra [[glucose|fructose|maltose và fructose]].
: b) Mỗi đơn vị glucose của cellulose có [[3|5|2]] nhóm –OH nên viết gọn `[C6H7O2(OH)3]`ₙ.
: c) Với `HNO3` đặc (`H2SO4` đặc, đun nóng), cellulose tạo cellulose [[nitrate|acetate|sulfite]], dùng làm thuốc súng không khói.
: d) Cellulose tan trong [[nước Schweizer|nước nóng|benzene]].
@ Hoạt động 4. Trạng thái tự nhiên và ứng dụng
% Tinh bột | Cellulose
* Gạo, ngô, khoai, sắn :: Tinh bột
* Sợi bông, gỗ, tre :: Cellulose
* Làm giấy, tơ visco :: Cellulose
* Hồ dán, sản xuất bún, mì :: Tinh bột
@@ II. Luyện tập
@ Bài 1. Chọn sản phẩm của từng biến đổi
% Ethanol và `CO2` | Glucose | Tinh bột và `O2`
* Tinh bột thủy phân hoàn toàn :: Glucose
* Lên men glucose bằng nấm men :: Ethanol và `CO2`
* Quang hợp của cây xanh từ `CO2`, `H2O` :: Tinh bột và `O2`
@w Bài 2. Viết phương trình
Viết phương trình: a) thủy phân tinh bột; b) lên men glucose; c) tạo cellulose trinitrate.
> a) `(C6H10O5)`ₙ + n`H2O` → n`C6H12O6`<br>b) `C6H12O6 ->[enzyme] 2C2H5OH + 2CO2`<br>c) `[C6H7O2(OH)3]`ₙ + 3n`HNO3` → `[C6H7O2(ONO2)3]`ₙ + 3n`H2O` (`H2SO4` đặc, t°)
@@ III. Vận dụng
@w Bài 3. Nhai cơm
Vì sao nhai kĩ cơm thấy có vị ngọt? Vì sao cơm nếp dẻo hơn cơm tẻ?
> Enzyme amylase trong nước bọt thủy phân một phần tinh bột thành maltose, dextrin nên có vị ngọt. Gạo nếp chứa gần như toàn bộ là amylopectin phân nhánh, hút nước và dính nên dẻo hơn gạo tẻ (chứa nhiều amylose hơn).
@w Bài 4. Chất xơ
Vì sao người không tiêu hóa được cellulose mà trâu, bò thì được? Chất xơ có ích gì cho người?
> Người không có enzyme cellulase để cắt liên kết β-1,4-glycoside, chỉ có amylase cắt liên kết α. Trâu, bò nhờ vi sinh vật trong dạ cỏ có cellulase. Chất xơ vẫn có ích cho người vì giúp ruột hoạt động tốt.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Tinh bột và cellulose thuộc loại
= polysaccharide
- monosaccharide
- disaccharide
- lipid
> Thủy phân hoàn toàn cho nhiều phân tử glucose.
? Công thức chung của tinh bột và cellulose là
= (C₆H₁₀O₅)ₙ
- (C₆H₁₂O₆)ₙ
- (C₁₂H₂₂O₁₁)ₙ
- (C₅H₈)ₙ
> Hai chất có n khác nhau.
? Hai thành phần của tinh bột là
= amylose và amylopectin
- amylose và cellulose
- amylopectin và fructose
- glucose và maltose
> Amylose không nhánh, amylopectin phân nhánh.
? Thuốc thử nhận biết hồ tinh bột là
= dung dịch iodine
- thuốc thử Tollens
- nước bromine
- dung dịch NaCl
> Xuất hiện màu xanh tím.
? Liên kết giữa các đơn vị glucose trong cellulose là
= β-1,4-glycoside
- α-1,4-glycoside
- α-1,6-glycoside
- peptide
> Nhờ vậy mạch thẳng, xếp song song, bền chắc.
? Thủy phân hoàn toàn cellulose (xúc tác acid) thu được
= glucose
- fructose
- maltose
- saccharose
> Glucose dạng β khi nằm trong mạch, trong dung dịch chuyển hóa giữa các dạng.
? Loại nguyên liệu nào chứa nhiều cellulose nhất?
= Sợi bông
- Gạo
- Khoai tây
- Mật ong
> Sợi bông chứa khoảng 90% cellulose.
? Trong cơ thể người, enzyme amylase có tác dụng
= thủy phân tinh bột
- thủy phân cellulose
- tổng hợp protein
- oxi hóa glucose
> Có trong nước bọt và dịch tụy.
? Để phân biệt tinh bột và cellulose dùng
= dung dịch iodine
- nước lạnh
- dung dịch HCl loãng, lạnh
- dung dịch NaCl
> Cellulose không tạo màu xanh tím với iodine.
? Tinh bột tan trong nước nóng tạo thành
= hồ tinh bột (dung dịch keo)
- dung dịch trong suốt không nhớt
- kết tủa đỏ gạch
- khí `CO2`
> Hạt tinh bột trương nở, tạo keo nhớt.
? Cellulose trinitrate dùng để sản xuất
= thuốc súng không khói
- giấy
- đường ăn
- xà phòng
> Dễ cháy, cháy nhanh, không khói.
? Dung môi hòa tan được cellulose là
= nước Schweizer
- nước nóng
- benzene
- ether
> Dung dịch `Cu(OH)2` trong ammonia.
? Tinh bột trong cây xanh được tạo ra nhờ quá trình
= quang hợp
- hô hấp
- lên men
- thoát hơi nước
> `CO2` và `H2O` chuyển thành glucose rồi tinh bột.
? Ở người, lượng glucose dư được dự trữ ở gan và cơ dưới dạng
= glycogen
- tinh bột
- cellulose
- saccharose
> Glycogen có cấu trúc phân nhánh giống amylopectin.
? Cellulose là nguyên liệu chính để sản xuất
= giấy
- bánh mì
- xà phòng
- đường kính
> Giấy làm từ bột gỗ, tre, nứa.
? Gạo nếp dẻo hơn gạo tẻ vì chứa nhiều
= amylopectin
- amylose
- cellulose
- protein
> Amylopectin phân nhánh tạo độ dẻo dính.
?ds Xét tinh bột.
+ Có trong gạo, ngô, khoai, sắn. > Nguồn lương thực chính.
- Tan tốt trong nước lạnh. > Hầu như không tan trong nước lạnh.
+ Cho màu xanh tím với iodine. > Dùng để nhận biết.
- Tham gia phản ứng tráng bạc trực tiếp. > Phải thủy phân thành glucose trước.
?ds Xét cellulose.
+ Là chất rắn dạng sợi, màu trắng. > Không tan trong nước.
+ Có 3 nhóm –OH trong mỗi đơn vị glucose. > Nên tạo ester nitrate.
- Người tiêu hóa được hoàn toàn cellulose. > Người không có enzyme cellulase.
- Cellulose và tinh bột là đồng phân của nhau. > Có n khác nhau.
?ds So sánh amylose và amylopectin.
+ Amylose có mạch không phân nhánh, xoắn lại. > Nhờ vậy tạo màu xanh tím với iodine.
+ Amylopectin có liên kết α-1,6-glycoside ở chỗ phân nhánh. > Ngoài liên kết α-1,4.
- Cả hai đều cấu tạo từ đơn vị β-glucose. > Từ α-glucose.
- Amylose chiếm hơn 70% trong mọi loại tinh bột. > Amylopectin thường chiếm 70–80%.
?tl So sánh tinh bột và cellulose về đơn vị cấu tạo, liên kết, cấu trúc mạch, tính tan.
> Tinh bột: α-glucose; liên kết α-1,4 (và α-1,6); amylose xoắn, amylopectin phân nhánh; không tan trong nước lạnh, tạo hồ trong nước nóng. Cellulose: β-glucose; liên kết β-1,4; mạch thẳng, xếp song song; không tan trong nước kể cả nước nóng, tan trong nước Schweizer.
?tl Nêu cách nhận biết ba chất bột màu trắng: tinh bột, glucose, saccharose.
> Hòa vào nước lạnh: glucose, saccharose tan, tinh bột không tan (thử thêm iodine cho màu xanh tím). Hai dung dịch còn lại đun nhẹ với thuốc thử Tollens: có lớp bạc là glucose, không có là saccharose.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Thủy phân hoàn toàn 81 g tinh bột, khối lượng glucose thu được là
= 90 g
- 81 g
- 72 g
- 180 g
> n(C₆H₁₀O₅) = 0,5 mol, m(glucose) = 90 g.
? Từ 1 tấn bột gạo chứa 80% tinh bột, hiệu suất 90%, khối lượng glucose thu được là
= 800 kg
- 720 kg
- 889 kg
- 648 kg
> 800·180/162·0,9 = 800 kg.
? Một phân tử cellulose có M = 324 000. Số đơn vị glucose trong mạch là
= 2 000
- 1 800
- 3 240
- 1 000
> 324 000/162 = 2 000.
? Chuỗi chuyển hóa: tinh bột → X → Y → acetic acid. X, Y lần lượt là
= glucose, ethanol
- fructose, lactic acid
- maltose, glucose
- saccharose, ethanol
> Thủy phân, lên men rượu, lên men giấm.
? Nhỏ vài giọt dung dịch iodine vào lát chuối xanh và lát chuối chín thì
= chuối xanh chuyển xanh tím đậm hơn
- chuối chín chuyển xanh tím đậm hơn
- cả hai không đổi màu
- cả hai chuyển đỏ gạch
> Khi chín, tinh bột chuyển dần thành glucose, fructose.
? Lên men 1 tấn tinh bột thành ethanol với hiệu suất chung 75%, khối lượng ethanol thu được gần nhất với
= 426 kg
- 568 kg
- 511 kg
- 750 kg
> 1 000·92/162·0,75 = 425,9 kg.
? Cho m gam cellulose tác dụng với `HNO3` đặc dư thu được 29,7 g cellulose trinitrate (M = 297), hiệu suất 90%. Giá trị của m là
= 18,0
- 16,2
- 14,58
- 29,7
> n = 0,1 mol, cần 0,1/0,9·162 = 18,0 g.
? Cho các chất: tinh bột, saccharose, cellulose, maltose, glucose. Số chất bị thủy phân trong môi trường acid là
= 4
- 3
- 5
- 2
> Trừ glucose.
? Trong nấu rượu gạo, chất bị biến đổi thành glucose đầu tiên là
= tinh bột
- cellulose
- lipid
- protein
> Men rượu có enzyme amylase thủy phân tinh bột.
? Đun nóng ống nghiệm chứa hồ tinh bột và iodine đang có màu xanh tím rồi để nguội, hiện tượng là
= mất màu khi nóng, hiện lại màu khi nguội
- màu đậm lên khi nóng, mất màu khi nguội
- chuyển sang đỏ gạch
- không thay đổi
> Khi nóng, amylose duỗi xoắn nên iodine thoát ra; khi nguội xoắn lại.
?ds Thủy phân 16,2 g tinh bột, hiệu suất 80%.
+ Số mol mắt xích là 0,1 mol. > 16,2/162.
+ Khối lượng glucose thu được là 14,4 g. > 0,1·180·0,8.
- Cho toàn bộ sản phẩm vào thuốc thử Tollens thu được 21,6 g Ag. > 0,08 mol glucose cho 17,28 g.
+ Dung dịch sau phản ứng vẫn có thể cho màu xanh tím với iodine. > Còn tinh bột chưa thủy phân.
?ds Sản xuất ethanol từ 1 tấn mùn cưa chứa 50% cellulose, hiệu suất chung 60%.
+ Khối lượng cellulose là 500 kg. > 1 000·0,5.
+ Khối lượng ethanol thu được khoảng 170 kg. > 500·92/162·0,6 = 170,4.
- Dùng mùn cưa luôn rẻ và dễ thủy phân hơn tinh bột. > Cellulose khó thủy phân hơn.
+ Cách này giúp giảm cạnh tranh với nguồn lương thực. > Dùng phế phẩm.
?so Từ 10 kg gạo chứa 75% tinh bột lên men tạo ethanol với hiệu suất 80%. Khối lượng ethanol là bao nhiêu kg? (làm tròn đến hàng phần trăm) | 3.41 | kg
> 7,5·92/162·0,8 = 3,407 ≈ 3,41 kg.
?so Một mạch amylose có khoảng 250 đơn vị glucose. Khối lượng phân tử gần đúng của mạch là bao nhiêu nghìn amu? (coi mỗi mắt xích 162 amu) | 40.5 | nghìn amu
> 250·162 = 40 500 amu = 40,5 nghìn amu.
?so Thủy phân cellulose có M = 1 620 000. Số phân tử glucose thu được từ một phân tử cellulose là bao nhiêu? | 10000 | phân tử
> 1 620 000/162 = 10000.
?so Để sản xuất 5,94 tấn cellulose trinitrate (M = 297) cần bao nhiêu tấn cellulose, hiệu suất 60%? | 5.4 | tấn
> 5,94·162/297/0,6 = 5,4 tấn.
?tl Trình bày quy trình nấu rượu gạo truyền thống gắn với các phản ứng hóa học và nêu một lưu ý an toàn khi chưng cất.
> Nấu gạo thành cơm, rắc men; enzyme amylase thủy phân tinh bột thành glucose: `(C6H10O5)`ₙ + n`H2O` → n`C6H12O6`; nấm men lên men: `C6H12O6 -> 2C2H5OH + 2CO2`; chưng cất thu rượu. Lưu ý: bỏ phần rượu đầu vì chứa nhiều methanol, aldehyde; không uống rượu, không dùng cồn công nghiệp để pha.
# nc | Vận dụng, nâng cao | Nâng cao | 25
? Khí `CO2` sinh ra khi lên men m gam tinh bột (hiệu suất mỗi giai đoạn: thủy phân 90%, lên men 80%) hấp thụ hết vào nước vôi trong dư tạo 100 g kết tủa. Giá trị của m là
= 112,5
- 81,0
- 90,0
- 101,3
> n(`CO2`) = 1 mol, cần 0,5 mol mắt xích: 81 g; m = 81/(0,9·0,8) = 112,5 g.
? Trong 1 m² lá lúa, mỗi giờ nắng có 0,02 mol `CO2` được hấp thụ để tạo tinh bột. Trong 10 giờ nắng, 100 m² lá tạo ra khối lượng tinh bột là
= 540 g
- 3 240 g
- 90 g
- 600 g
> n(`CO2`) = 0,02·10·100 = 20 mol; 6 mol `CO2` tạo 1 mol mắt xích C₆H₁₀O₅ (162 g): 20/6·162 = 540 g.
?ds Một học sinh thử nghiệm enzyme amylase với hồ tinh bột ở các nhiệt độ 0 °C, 37 °C, 100 °C, rồi nhỏ iodine sau 10 phút.
+ Ống 37 °C ít hoặc không có màu xanh tím. > Tinh bột đã bị thủy phân.
+ Ống 100 °C vẫn xanh tím khi để nguội. > Enzyme bị biến tính nên tinh bột còn nguyên.
- Ống 0 °C chắc chắn thủy phân nhanh nhất. > Enzyme hoạt động rất chậm ở 0 °C.
+ Thí nghiệm cho thấy enzyme chỉ hoạt động tốt ở khoảng nhiệt độ nhất định. > Đặc tính của enzyme.
?so Một loại khoai lang có 20% tinh bột. Cần bao nhiêu kg khoai để sản xuất 23 kg ethanol, hiệu suất cả quá trình 90%? | 225 | kg
> m(tinh bột) = 23·162/92/0,9 = 45 kg; khoai: 45/0,2 = 225 kg.
?tl Giải thích vì sao sợi bông bền chắc, còn tinh bột thì không dùng kéo sợi được.
> Mạch cellulose thẳng, dài, có nhiều nhóm –OH, xếp song song và liên kết với nhau bằng nhiều liên kết hydrogen giữa các mạch tạo thành sợi bền, khó tan. Amylose xoắn, amylopectin phân nhánh nên các mạch không xếp khít được, liên kết giữa các mạch yếu nên không tạo sợi bền.
""")
