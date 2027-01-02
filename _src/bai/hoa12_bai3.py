from thpt import bai
B = bai("hoa12", 3, "Ôn tập chương 1", "🧈", """
🗺️ | Hệ thống kiến thức | Ester, chất béo, xà phòng
🧮 | Dạng bài tập | Xà phòng hóa, hiệu suất, xác định công thức
🏭 | Vận dụng | Hương liệu, biodiesel, xà phòng
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Ba loại chất quan trọng
% Ester | Chất béo | Xà phòng
* `CH3COOC2H5` :: Ester
* `(C17H33COO)3C3H5` :: Chất béo
* `C17H35COONa` :: Xà phòng
* `HCOOCH3` :: Ester
@ Hoạt động 2. Phản ứng thủy phân
: a) Trong môi trường acid, ester bị thủy phân [[thuận nghịch|một chiều]] tạo [[carboxylic acid và alcohol|muối và alcohol|aldehyde và nước]].
: b) Trong môi trường kiềm, ester bị thủy phân [[một chiều|thuận nghịch]] tạo [[muối và alcohol|acid và alcohol|aldehyde và nước]].
: c) Chất béo + 3NaOH → 3 muối + [[glycerol|ethanol|methanol]].
@ Hoạt động 3. Chất béo và chất giặt rửa
: a) Gốc acid béo không no làm chất béo ở thể [[lỏng|rắn]]; muốn làm no hóa cần cộng [[`H2`|`O2`|NaOH]].
: b) Trong phân tử xà phòng, gốc hydrocarbon là phần [[kị nước|ưa nước]], nhóm –COONa là phần [[ưa nước|kị nước]].
: c) Chất giặt rửa dùng tốt trong nước cứng là [[chất giặt rửa tổng hợp|xà phòng]].
! số mol NaOH gấp 3 lần số mol chất béo; số mol NaOH bằng số nhóm ester đơn (trừ ester của phenol cần gấp đôi).
@@ II. Luyện tập
@w Bài 1. Chuỗi phản ứng
Viết phương trình: `C2H5OH -> CH3COOH -> CH3COOC2H5 -> CH3COONa`.
> `C2H5OH + O2 ->[men giấm] CH3COOH + H2O`<br>`CH3COOH + C2H5OH` ⇌ `CH3COOC2H5 + H2O` (`H2SO4` đặc, t°)<br>`CH3COOC2H5 + NaOH ->[t°] CH3COONa + C2H5OH`
@w Bài 2. Xác định ester
Xà phòng hóa 7,4 g ester đơn chức X cần vừa đủ 0,1 mol NaOH, thu được 8,2 g muối. Tìm công thức cấu tạo của X.
> M(X) = 74, M(muối) = 82 nên muối là `CH3COONa`. X là `CH3COOCH3`.
@@ III. Vận dụng
@w Bài 3. Biodiesel
Viết phản ứng tổng quát điều chế biodiesel từ dầu ăn đã qua sử dụng và methanol. Nêu lợi ích môi trường.
> `(RCOO)3C3H5 + 3CH3OH ->[xúc tác] 3RCOOCH3 + C3H5(OH)3`. Lợi ích: tận dụng dầu thải, giảm đổ dầu ra cống, nhiên liệu tái tạo, cháy sạch hơn diesel dầu mỏ, lượng `CO2` thải ra một phần đã được cây hấp thụ trước đó.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Ester `C2H5COOCH3` có tên là
= methyl propionate
- ethyl acetate
- propyl formate
- methyl acetate
> Gốc methyl, gốc propionate.
? Chất nào tham gia phản ứng xà phòng hóa?
= `CH3COOCH3`
- `C2H5OH`
- `CH3COOH`
- `C2H6`
> Ester bị thủy phân trong kiềm.
? Chất nào là acid béo không no?
= Linoleic acid
- Stearic acid
- Palmitic acid
- Acetic acid
> Linoleic acid `C17H31COOH` có 2 liên kết C=C.
? Thủy phân tripalmitin trong NaOH thu được
= `C15H31COONa` và glycerol
- `C17H35COONa` và glycerol
- `C15H31COOH` và glycerol
- `C15H31COONa` và ethanol
> Palmitic acid là `C15H31COOH`.
? Chất nào thuộc loại chất giặt rửa tổng hợp?
= `C12H25OSO3Na`
- `C15H31COONa`
- `C17H33COOK`
- `(C17H35COO)3C3H5`
> Sodium lauryl sulfate.
? Phát biểu nào đúng về chất béo?
= Là triester của glycerol với acid béo
- Là polymer thiên nhiên
- Là muối của acid béo
- Tan vô hạn trong nước
> Còn gọi là triglyceride.
? Chất có thể làm mất màu nước bromine là
= triolein
- tristearin
- methyl acetate
- ethyl acetate
> Có liên kết C=C.
? Mùi thơm của dứa là do chứa chất thuộc loại
= ester
- acid béo
- carbohydrate
- amine
> Ethyl butyrate có mùi dứa.
? Dầu thực vật bị ôi khi để lâu chủ yếu do
= liên kết C=C bị oxygen không khí oxi hóa chậm
- bay hơi nước
- cộng hydrogen từ không khí
- bị NaOH xà phòng hóa
> Tạo aldehyde và các chất có mùi khó chịu.
? Ester `HCOOCH2CH3` thủy phân trong môi trường acid tạo ra
= formic acid và ethanol
- acetic acid và methanol
- propionic acid và nước
- formic acid và methanol
> `HCOOH` và `C2H5OH`.
? Trong phản ứng ester hóa, `H2SO4` đặc có vai trò
= xúc tác và hút nước
- cung cấp nhóm –OH
- tạo muối sulfate của alcohol làm sản phẩm chính
- chỉ làm nguội hỗn hợp
> Hút nước giúp cân bằng dịch về phía ester.
? Hợp chất nào <b>không</b> phải là lipid?
= Cellulose
- Sáp ong
- Steroid
- Phospholipid
> Cellulose là carbohydrate.
?ds Cho các chất: ethyl acetate, triolein, sodium palmitate.
+ Cả ethyl acetate và triolein đều bị thủy phân trong NaOH. > Đều chứa nhóm ester.
- Cả ba đều tan tốt trong nước. > Chỉ sodium palmitate tan được.
+ Triolein cộng được `H2`. > Có 3 liên kết C=C.
+ Sodium palmitate có tác dụng giặt rửa. > Là xà phòng.
?ds Nhận xét về điều chế ester từ acid và alcohol.
+ Phản ứng không xảy ra hoàn toàn. > Là phản ứng thuận nghịch.
+ Có thể tăng hiệu suất bằng cách dùng dư alcohol. > Cân bằng dịch theo chiều thuận.
- Cho thêm nước giúp tăng hiệu suất. > Nước làm cân bằng dịch theo chiều nghịch.
- Ester thu được nằm ở lớp dưới dung dịch muối. > Ester nhẹ hơn nên nổi lên trên.
?tl Viết công thức các chất béo có thể tạo ra khi cho glycerol tác dụng với hỗn hợp stearic acid và palmitic acid (chỉ xét triester).
> `(C17H35COO)3C3H5`; `(C15H31COO)3C3H5`; hai đồng phân chứa 2 gốc stearate và 1 gốc palmitate; hai đồng phân chứa 1 gốc stearate và 2 gốc palmitate. Tổng cộng 6 chất.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đốt cháy hoàn toàn 7,4 g ester no, đơn chức, mạch hở X thu được 13,2 g `CO2`. X là
= `C3H6O2`
- `C2H4O2`
- `C4H8O2`
- `C5H10O2`
> n(`CO2`) = 0,3 mol. Gọi số C là n: 7,4·n/(14n + 32) = 0,3, giải ra n = 3.
? Cho 0,1 mol mỗi chất: methyl formate, acetic acid, ethanol tác dụng với NaOH dư. Tổng số mol NaOH phản ứng là
= 0,2
- 0,3
- 0,1
- 0,4
> Ethanol không tác dụng với NaOH.
? Ester X có tỉ khối hơi so với `CH4` là 5,5. Cho 17,6 g X tác dụng với NaOH dư thu được 16,4 g muối. X là
= `CH3COOC2H5`
- `C2H5COOCH3`
- `HCOOC3H7`
- `CH3COOCH3`
> M = 88, n = 0,2 mol, M(muối) = 82: `CH3COONa`.
? Khối lượng ethyl acetate thu được khi cho 30 g `CH3COOH` tác dụng với 27,6 g `C2H5OH`, hiệu suất 65% là
= 28,6 g
- 44,0 g
- 34,3 g
- 17,2 g
> n(acid) = 0,5 (hết trước, alcohol 0,6), m = 0,5·88·0,65 = 28,6 g.
? Hydrogen hóa hoàn toàn 17,68 g triolein (M = 884) thu được khối lượng tristearin là
= 17,80 g
- 17,68 g
- 17,92 g
- 18,04 g
> n = 0,02 mol, m = 0,02·890 = 17,8 g.
? Trong các chất: `HCOOCH3`, `CH3COOH`, `CH3COOCH3`, `C17H35COONa`, tripalmitin, số chất bị thủy phân trong dung dịch NaOH đun nóng là
= 3
- 2
- 4
- 5
> `HCOOCH3`, `CH3COOCH3`, tripalmitin.
? Xà phòng hóa chất béo X thu được sodium oleate và sodium stearate theo tỉ lệ mol 2 : 1. Số liên kết C=C trong phân tử X là
= 2
- 1
- 3
- 5
> Hai gốc oleate, mỗi gốc 1 liên kết C=C.
? Khi so sánh năng lượng, 1 g chất béo cung cấp khoảng 9 kcal, 1 g carbohydrate khoảng 4 kcal. Ăn 20 g chất béo cung cấp
= 180 kcal
- 80 kcal
- 29 kcal
- 160 kcal
> 20·9 = 180 kcal.
?ds Ester X no, đơn chức, mạch hở có công thức `C4H8O2`, khi đun với dung dịch NaOH thu được sodium acetate và chất Y.
+ X là `CH3COOC2H5`. > Muối `CH3COONa` nên gốc acid là `CH3COO-`, gốc còn lại là `C2H5-`.
+ Y là ethanol. > `CH3COOC2H5 + NaOH -> CH3COONa + C2H5OH`.
- X có nhiệt độ sôi cao hơn butanoic acid. > Ester không có liên kết hydrogen giữa các phân tử nên sôi thấp hơn acid cùng công thức phân tử.
+ 0,1 mol X phản ứng với 0,1 mol NaOH. > Ester đơn chức.
?ds Nấu xà phòng từ 88,4 kg triolein (M = 884) và NaOH vừa đủ, hiệu suất 100%.
+ Cần 12 kg NaOH. > 0,1 kmol·3·40.
+ Thu được 91,2 kg sodium oleate (M = 304). > 0,3·304.
- Thu được 27,6 kg glycerol. > 0,1·92 = 9,2 kg.
- Xà phòng thu được dùng rất tốt trong nước cứng. > Bị kết tủa bởi `Ca^2+`, `Mg^2+`.
?so Thủy phân hoàn toàn 13,2 g ethyl acetate cần bao nhiêu gam NaOH? | 6 | g
> n = 0,15 mol, m = 6 g.
?so Chất béo X có M = 858, chứa 2 gốc oleate và 1 gốc palmitate. Xà phòng hóa 8,58 g X cần bao nhiêu mL dung dịch NaOH 0,1 M? | 300 | mL
> n = 0,01 mol, n(NaOH) = 0,03 mol, V = 0,3 L = 300 mL.
?so Ester X đơn chức có 48,65% C; 8,11% H về khối lượng. Khối lượng mol của X là 74 g/mol. Số nguyên tử H trong phân tử X là bao nhiêu? | 6 |
> 74·0,0811 = 6.
?so Cho 4,6 g ethanol tác dụng với acetic acid dư, hiệu suất 60%. Khối lượng ethyl acetate thu được là bao nhiêu gam? | 5.28 | g
> n(ethanol) = 0,1 mol, m = 0,1·88·0,6 = 5,28 g.
?tl Cho 21,8 g chất hữu cơ X chỉ chứa một loại nhóm chức tác dụng với 1 L dung dịch NaOH 0,5 M thu được 24,6 g muối và 0,1 mol alcohol. Lượng NaOH dư trung hòa vừa hết 0,2 mol HCl. Xác định X.
> n(NaOH phản ứng) = 0,5 – 0,2 = 0,3 mol, gấp 3 lần alcohol nên alcohol có 3 nhóm –OH. M(muối) = 24,6/0,3 = 82: `CH3COONa`. Bảo toàn khối lượng: m(alcohol) = 21,8 + 12 – 24,6 = 9,2 g, M = 92: glycerol. X là `(CH3COO)3C3H5`.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Xà phòng hóa m gam hỗn hợp chất béo cần 0,6 mol NaOH thu được 18,4 g glycerol và 183 g muối. Giá trị của m là
= 177,4
- 159,0
- 201,4
- 164,6
> m = 183 + 18,4 – 24 = 177,4 g; n(glycerol) = 0,2 = 0,6/3 phù hợp.
? Đốt cháy hoàn toàn 1 mol chất béo X thu được số mol `CO2` nhiều hơn số mol `H2O` là 6 mol. 1 mol X cộng tối đa với số mol `Br2` là
= 4
- 7
- 6
- 3
> Độ bất bão hòa k: n(`CO2`) – n(`H2O`) = k – 1 = 6, k = 7; trừ 3 nhóm C=O còn 4 liên kết C=C.
?ds Một hộ gia đình tạo biodiesel từ 88,4 kg dầu (coi là triolein, M = 884), methanol dư, hiệu suất 80%.
+ Methanol cần theo lí thuyết là 9,6 kg. > 0,3 kmol·32.
- Khối lượng methyl oleate (M = 296) thu được 88,8 kg. > 88,8·0,8 = 71,04 kg.
+ Glycerol sinh ra 7,36 kg. > 0,1·92·0,8.
- Methanol là chất an toàn, có thể uống. > Methanol rất độc, gây mù, tử vong.
?so Một bánh xà phòng 90 g chứa 70% sodium stearate (M = 306). Số mol sodium stearate là bao nhiêu? (làm tròn đến hàng phần trăm) | 0.21 | mol
> 63/306 = 0,2059 ≈ 0,21 mol.
?tl Trong công nghiệp thực phẩm, khi hydrogen hóa dầu không hoàn toàn có thể sinh ra chất béo chuyển hóa (trans). Chất béo trans ảnh hưởng thế nào đến sức khỏe và em cần làm gì khi chọn thực phẩm?
> Chất béo trans làm tăng cholesterol xấu (LDL), giảm cholesterol tốt (HDL), tăng nguy cơ bệnh tim mạch. Khi chọn thực phẩm cần đọc nhãn (trans fat, dầu hydrogen hóa một phần), hạn chế bánh ngọt, đồ chiên rán công nghiệp, bơ thực vật chất lượng thấp, ưu tiên dầu lạc, dầu cá, dầu ô liu.
""")
