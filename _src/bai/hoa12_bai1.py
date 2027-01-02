from thpt import bai
B = bai("hoa12", 1, "Ester – Lipid", "🍋", """
🍋 | Khái niệm và tên ester | RCOOR', tên gốc R' và gốc acid
💧 | Phản ứng thủy phân | Trong acid thuận nghịch, trong kiềm một chiều
⚗️ | Điều chế, ứng dụng | Phản ứng ester hóa, hương liệu, dung môi
🧈 | Lipid, chất béo | Triglyceride, hydrogen hóa, omega-3 và omega-6
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm và danh pháp ester
: a) Thay nhóm [[–OH|–H|–CHO]] ở nhóm carboxyl của carboxylic acid bằng nhóm –OR' thì được ester.
: b) Ester đơn chức có công thức chung [[RCOOR'|RCHO|ROR']]. Ester no, đơn chức, mạch hở có công thức phân tử [[CₙH₂ₙO₂|CₙH₂ₙ₊₂O₂|CₙH₂ₙO]] (n ≥ 2).
: c) Tên ester gồm tên gốc [[R'|R|H]] rồi đến tên gốc acid (đuôi –ic acid đổi thành [[–ate|–ol|–ene]]).
: d) `CH3COOC2H5` có tên là [[ethyl acetate|methyl acetate|ethyl formate]]; `HCOOCH3` là [[methyl formate|methyl acetate|ethyl formate]].
@ Hoạt động 2. Tính chất vật lí
: a) Ester có nhiệt độ sôi [[thấp hơn|cao hơn]] alcohol và carboxylic acid có khối lượng phân tử tương đương vì giữa các phân tử ester không có [[liên kết hydrogen|liên kết cộng hóa trị|electron]].
: b) Ester thường [[nhẹ hơn|nặng hơn]] nước, [[ít tan|tan vô hạn]] trong nước, nhiều ester có mùi thơm của hoa, quả.
@ Hoạt động 3. Phản ứng thủy phân
: a) Trong môi trường acid: `CH3COOC2H5 + H2O` ⇌ [[`CH3COOH + C2H5OH`|`CH3COONa + C2H5OH`|`CH3CHO + C2H5OH`]], phản ứng [[thuận nghịch|một chiều]].
: b) Trong môi trường kiềm: `CH3COOC2H5 + NaOH ->[t°]` [[`CH3COONa + C2H5OH`|`CH3COOH + C2H5ONa`|`CH3COOH + C2H5OH`]], phản ứng [[một chiều|thuận nghịch]], gọi là phản ứng [[xà phòng hóa|ester hóa|trùng hợp]].
@ Hoạt động 4. Lipid và chất béo
: a) Chất béo là [[triester|ether|muối]] của glycerol với acid béo, gọi chung là [[triglyceride|polysaccharide|protein]].
: b) Chất béo chứa nhiều gốc acid béo no thường ở thể [[rắn|lỏng]] (mỡ bò, mỡ lợn); chứa nhiều gốc acid béo không no thường ở thể [[lỏng|rắn]] (dầu lạc, dầu vừng).
: c) Muốn chuyển dầu lỏng thành mỡ rắn, người ta dùng phản ứng [[hydrogen hóa|xà phòng hóa|thủy phân]].
: d) Dầu mỡ để lâu bị ôi do liên kết C=C bị [[oxi hóa chậm|khử|trùng hợp]] bởi oxygen không khí.
! chất béo không tan trong nước, tan trong dung môi hữu cơ không phân cực, nhẹ hơn nước.
@@ II. Luyện tập
@ Bài 1. Ghép công thức với tên gọi
% Methyl acetate | Ethyl propionate | Vinyl acetate | Methyl benzoate
* `CH3COOCH3` :: Methyl acetate
* `C2H5COOC2H5` :: Ethyl propionate
* `CH3COOCH=CH2` :: Vinyl acetate
* `C6H5COOCH3` :: Methyl benzoate
@w Bài 2. Đồng phân ester
Viết công thức và gọi tên các ester có công thức phân tử `C4H8O2`.
> `HCOOCH2CH2CH3` propyl formate; `HCOOCH(CH3)2` isopropyl formate; `CH3COOC2H5` ethyl acetate; `C2H5COOCH3` methyl propionate. Có 4 đồng phân ester.
@w Bài 3. Xà phòng hóa chất béo
Viết phương trình thủy phân tristearin `(C17H35COO)3C3H5` trong dung dịch NaOH.
> `(C17H35COO)3C3H5 + 3NaOH ->[t°] 3C17H35COONa + C3H5(OH)3`. Sản phẩm là sodium stearate (xà phòng) và glycerol.
@@ III. Vận dụng
@w Bài 4. Dầu ăn đã chiên nhiều lần
Vì sao không nên dùng lại dầu mỡ đã chiên rán nhiều lần? Nêu cách bảo quản dầu ăn.
> Khi đun ở nhiệt độ cao nhiều lần, chất béo bị oxi hóa, phân hủy thành aldehyde và các chất có hại, có mùi khét. Bảo quản: đậy kín, để nơi mát, tránh ánh sáng, không đổ dầu đã dùng lẫn vào chai dầu mới.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Công thức chung của ester no, đơn chức, mạch hở là
= CₙH₂ₙO₂ (n ≥ 2)
- CₙH₂ₙ₊₂O₂ (n ≥ 2)
- CₙH₂ₙ₋₂O₂ (n ≥ 3)
- CₙH₂ₙO (n ≥ 2)
> Ester đơn giản nhất là `HCOOCH3` (`C2H4O2`).
? Chất nào sau đây là ester?
= `CH3COOC2H5`
- `CH3COOH`
- `C2H5OH`
- `CH3CHO`
> Có nhóm –COO– nối hai gốc.
? Tên của ester `HCOOCH3` là
= methyl formate
- methyl acetate
- ethyl formate
- formic methyl
> Gốc methyl, gốc acid formate.
? Ester `CH3COOCH2CH2CH3` có tên là
= propyl acetate
- isopropyl acetate
- ethyl propionate
- methyl butyrate
> Gốc propyl mạch thẳng.
? Sản phẩm thủy phân `CH3COOCH3` trong môi trường acid là
= `CH3COOH` và `CH3OH`
- `CH3COONa` và `CH3OH`
- `HCOOH` và `C2H5OH`
- `CH3COOH` và `C2H5OH`
> Tạo carboxylic acid và alcohol.
? Phản ứng thủy phân ester trong dung dịch NaOH gọi là phản ứng
= xà phòng hóa
- ester hóa
- trùng ngưng
- hydrogen hóa
> Phản ứng một chiều, tạo muối.
? Phản ứng giữa carboxylic acid và alcohol (xúc tác `H2SO4` đặc) là phản ứng
= ester hóa
- xà phòng hóa
- trung hòa
- trùng hợp
> `CH3COOH + C2H5OH` ⇌ `CH3COOC2H5 + H2O`.
? So với `C2H5COOH` (cùng công thức phân tử), ester `CH3COOCH3` có nhiệt độ sôi
= thấp hơn
- cao hơn
- bằng nhau
- cao gấp đôi
> Ester không tạo liên kết hydrogen giữa các phân tử.
? Chất béo là
= triester của glycerol với acid béo
- ester của ethanol với acid béo
- muối sodium của acid béo
- ether của glycerol
> Còn gọi là triglyceride.
? Acid béo nào là acid béo no?
= Stearic acid `C17H35COOH`
- Oleic acid `C17H33COOH`
- Linoleic acid `C17H31COOH`
- Linolenic acid `C17H29COOH`
> Gốc `C17H35` là gốc no.
? Chất béo nào ở thể lỏng ở nhiệt độ thường?
= Triolein
- Tristearin
- Tripalmitin
- Mỡ bò
> Triolein chứa gốc acid béo không no.
? Để chuyển dầu thực vật thành chất béo rắn, dùng phản ứng với
= `H2` (Ni, t°)
- `O2`
- NaOH
- `H2O`
> Cộng `H2` vào liên kết C=C.
? Chất nào thuộc loại lipid?
= Chất béo
- Tinh bột
- Glucose
- Protein
> Lipid gồm chất béo, sáp, steroid, phospholipid…
? Ester nào có mùi chuối chín, dùng làm hương liệu?
= Isoamyl acetate
- Ethyl formate
- Methyl salicylate
- Vinyl acetate
> Methyl salicylate có trong dầu gió, cao dán.
? Thủy phân hoàn toàn một chất béo trong môi trường acid luôn thu được
= glycerol
- ethanol
- xà phòng
- glucose
> Cùng với các acid béo.
? Acid béo omega-3 có nhiều trong
= dầu cá biển
- mỡ bò
- bơ
- mỡ lợn
> Omega-3 tốt cho tim mạch.
?ds Xét ester.
+ Nhiều ester có mùi thơm, dùng làm hương liệu. > Ví dụ ethyl butyrate, benzyl acetate.
- Ester tan nhiều trong nước. > Ít tan trong nước.
+ Thủy phân ester trong acid là phản ứng thuận nghịch. > Ngược với phản ứng ester hóa.
- Thủy phân ester trong kiềm tạo ra acid tự do. > Tạo muối của acid.
?ds Xét chất béo.
+ Nhẹ hơn nước. > Nên váng mỡ nổi trên nước.
- Tan tốt trong nước nóng. > Không tan trong nước.
+ Là nguồn dự trữ năng lượng của cơ thể. > Cung cấp nhiều năng lượng hơn carbohydrate cùng khối lượng.
+ Giúp vận chuyển vitamin A, D, E, K. > Các vitamin này tan trong chất béo.
?ds Lấy hai ống nghiệm đều chứa ethyl acetate. Ống (1) thêm dung dịch `H2SO4` loãng, ống (2) thêm dung dịch NaOH đặc dư, lắc đều rồi đun cách thủy một thời gian.
+ Ban đầu chất lỏng ở cả hai ống đều tách thành hai lớp. > Ethyl acetate ít tan trong nước và nhẹ hơn nước.
+ Sau khi đun, ống (2) tạo thành dung dịch đồng nhất. > Ester phản ứng hết, tạo muối và alcohol tan trong nước.
- Sau khi đun, ester ở ống (1) cũng phản ứng hết. > Phản ứng trong acid thuận nghịch nên ester còn lại, chất lỏng vẫn tách lớp.
+ Cả hai ống đều tạo ra ethanol. > Đều thủy phân ester thành `C2H5OH`; ống (1) tạo thêm `CH3COOH`, ống (2) tạo thêm `CH3COONa`.
?tl Viết công thức cấu tạo và gọi tên các ester có công thức phân tử `C3H6O2`.
> `HCOOC2H5` ethyl formate; `CH3COOCH3` methyl acetate.
?tl So sánh phản ứng thủy phân ester trong môi trường acid và môi trường kiềm.
> Giống: đều tạo alcohol và hợp chất của carboxylic acid. Khác: trong acid, phản ứng thuận nghịch, tạo carboxylic acid; trong kiềm, phản ứng một chiều, tạo muối carboxylate.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đốt cháy hoàn toàn 0,1 mol ester no, đơn chức, mạch hở thu được 0,3 mol `CO2`. Công thức phân tử của ester là
= `C3H6O2`
- `C2H4O2`
- `C4H8O2`
- `C3H4O2`
> Số C = 0,3/0,1 = 3.
? Cho 8,8 g ethyl acetate tác dụng với dung dịch NaOH dư, khối lượng muối thu được là
= 8,2 g
- 6,8 g
- 9,6 g
- 4,1 g
> n = 0,1 mol, m(`CH3COONa`) = 8,2 g.
? Thủy phân ester X `C4H8O2` trong NaOH thu được muối sodium propionate. X là
= `C2H5COOCH3`
- `CH3COOC2H5`
- `HCOOC3H7`
- `C3H7COOH`
> Gốc acid propionate `C2H5COO-`.
? Cho 6 g `CH3COOH` tác dụng với 9,2 g `C2H5OH` (xúc tác `H2SO4` đặc), hiệu suất 60%. Khối lượng ester thu được là
= 5,28 g
- 8,80 g
- 10,56 g
- 6,16 g
> n(acid) = 0,1 mol (hết trước), m = 0,1·88·0,6 = 5,28 g.
? Dãy chất xếp theo nhiệt độ sôi tăng dần là
= `HCOOCH3`, `C2H5OH`, `CH3COOH`
- `CH3COOH`, `C2H5OH`, `HCOOCH3`
- `C2H5OH`, `HCOOCH3`, `CH3COOH`
- `HCOOCH3`, `CH3COOH`, `C2H5OH`
> Ester không có liên kết hydrogen; acid có liên kết hydrogen mạnh hơn alcohol.
? Thủy phân hoàn toàn 1 mol triolein cần số mol NaOH là
= 3
- 1
- 2
- 6
> Mỗi phân tử có 3 nhóm ester.
? Hydrogen hóa hoàn toàn 1 mol triolein cần số mol `H2` là
= 3
- 1
- 6
- 9
> Mỗi gốc oleate có 1 liên kết C=C.
? Xà phòng hóa hoàn toàn 89 g tristearin (M = 890) bằng NaOH, khối lượng glycerol thu được là
= 9,2 g
- 27,6 g
- 91,8 g
- 4,6 g
> n = 0,1 mol, m = 0,1·92 = 9,2 g.
? Cách nào làm tăng hiệu suất phản ứng ester hóa giữa `CH3COOH` và `C2H5OH`?
= Dùng dư một chất phản ứng, chưng cất tách ester ra
- Thêm nhiều nước vào hỗn hợp
- Dùng dung dịch NaOH làm xúc tác
- Giảm nồng độ acid
> Theo nguyên lí chuyển dịch cân bằng Le Chatelier.
? Ester nào khi thủy phân tạo ra sản phẩm có phản ứng tráng bạc?
= `HCOOC2H5`
- `CH3COOCH3`
- `C2H5COOCH3`
- `CH3COOC2H5`
> Formic acid (hoặc formate) có nhóm –CHO.
?ds Đun 0,2 mol ethyl acetate với 300 mL dung dịch NaOH 1 M đến khi phản ứng hoàn toàn.
+ NaOH dư 0,1 mol. > 0,3 – 0,2.
+ Thu được 16,4 g `CH3COONa`. > 0,2·82.
- Cô cạn dung dịch được 16,4 g chất rắn. > Còn 4 g NaOH dư, tổng 20,4 g.
+ Khối lượng alcohol thu được là 9,2 g. > 0,2·46.
?ds Phổ hồng ngoại của ester X `C2H4O2`.
+ Có tín hiệu đặc trưng của C=O khoảng 1 750–1 715 cm⁻¹. > Vùng của nhóm C=O ester.
- Có tín hiệu rộng của O–H vùng 3 300–2 500 cm⁻¹. > Ester không có nhóm O–H, tín hiệu này có ở acid.
+ X là `HCOOCH3`. > Ester duy nhất có công thức này.
- X có nhiệt độ sôi cao hơn `CH3COOH`. > Thấp hơn.
?so Xà phòng hóa hoàn toàn 7,4 g ester `C3H6O2` cần bao nhiêu mL dung dịch NaOH 0,5 M? | 200 | mL
> n = 7,4/74 = 0,1 mol, V = 0,1/0,5 = 0,2 L = 200 mL.
?so Số đồng phân ester có công thức `C4H8O2` là bao nhiêu? | 4 |
> Propyl formate, isopropyl formate, ethyl acetate, methyl propionate: 4.
?so Hydrogen hóa hoàn toàn 88,4 g triolein (M = 884) cần bao nhiêu lít `H2` (đkc)? (làm tròn đến hàng phần trăm) | 7.44 | L
> n = 0,1 mol cần 0,3 mol `H2`, V = 7,437 ≈ 7,44 L.
?so Tỉ khối hơi của một ester no, đơn chức, mạch hở so với `H2` là 44. Số nguyên tử carbon trong phân tử ester là bao nhiêu? | 4 |
> M = 88 = 14n + 32, n = 4.
?tl Cho 13,2 g hỗn hợp methyl propionate và ethyl acetate tác dụng vừa đủ với V mL dung dịch NaOH 1 M. Tính V. Nếu thu được 5,5 g hỗn hợp alcohol thì mỗi ester có bao nhiêu mol?
> Hai ester cùng M = 88, n = 0,15 mol, V = 150 mL. Gọi x là số mol `CH3OH`, y là số mol `C2H5OH`: x + y = 0,15; 32x + 46y = 5,5. Giải ra x = 0,1; y = 0,05. Vậy có 0,1 mol methyl propionate và 0,05 mol ethyl acetate.
# nc | Vận dụng, nâng cao | Nâng cao | 35
? Ba chất methyl acetate, butan-1-ol, propanoic acid có phân tử khối đều bằng 74; nhiệt độ sôi của chúng (không theo thứ tự) là 57 °C, 118 °C, 141 °C. Nhiệt độ sôi của methyl acetate, butan-1-ol, propanoic acid lần lượt là
= 57 °C, 118 °C, 141 °C
- 118 °C, 57 °C, 141 °C
- 141 °C, 118 °C, 57 °C
- 57 °C, 141 °C, 118 °C
> Ester không có liên kết hydrogen giữa các phân tử nên sôi thấp nhất. Liên kết hydrogen giữa các phân tử carboxylic acid bền hơn giữa các phân tử alcohol nên acid sôi cao nhất.
? Đun 0,1 mol phenyl acetate `CH3COOC6H5` với dung dịch NaOH dư, số mol NaOH phản ứng là
= 0,2
- 0,1
- 0,3
- 0,4
> Phenol sinh ra tiếp tục tác dụng với NaOH: `CH3COOC6H5 + 2NaOH -> CH3COONa + C6H5ONa + H2O`.
? Xà phòng hóa 100 kg một loại mỡ chứa 80% tristearin (M = 890, còn lại là tạp chất trơ) bằng NaOH vừa đủ. Khối lượng sodium stearate (M = 306) thu được gần nhất với
= 82,5 kg
- 103,1 kg
- 27,5 kg
- 91,8 kg
> 80·3·306/890 = 82,5 kg.
?ds Một chất béo X khi thủy phân hoàn toàn cho glycerol, 1 mol palmitic acid và 2 mol oleic acid.
+ X có 2 đồng phân cấu tạo về vị trí gốc acid. > Gốc palmitate ở giữa hoặc ở đầu.
+ 1 mol X cộng tối đa 2 mol `H2` ở gốc hydrocarbon. > Hai gốc oleate.
- X là chất rắn có nhiệt độ nóng chảy cao hơn tristearin. > Có nhiều gốc không no nên dễ nóng chảy hơn.
- Phân tử X có 3 liên kết π. > Có 3 C=O và 2 C=C, tổng 5 liên kết π.
?so Chỉ số acid là số mg KOH cần để trung hòa acid béo tự do trong 1 g chất béo. Trung hòa 10 g một loại dầu cần 5 mL dung dịch KOH 0,1 M. Chỉ số acid của dầu là bao nhiêu? (KOH = 56) | 2.8 |
> m(KOH) = 0,0005·56 = 0,028 g = 28 mg; 28/10 = 2,8.
?so Aspirin (acetylsalicylic acid, M = 180) được điều chế từ salicylic acid (M = 138) và acetic anhydride, hiệu suất 90%. Cần bao nhiêu kg salicylic acid để sản xuất 1,8 triệu viên thuốc, mỗi viên chứa 81 mg aspirin? (làm tròn đến hàng phần mười) | 124.2 | kg
> m(aspirin) = 1,8·10⁶·81 mg = 145,8 kg. m = 145,8·138/180/0,9 = 124,2 kg.
?tl Nêu cách điều chế ethyl acetate trong phòng thí nghiệm, vai trò của `H2SO4` đặc và của dung dịch NaCl bão hòa.
> Cho 1 mL `C2H5OH`, 1 mL `CH3COOH`, vài giọt `H2SO4` đặc vào ống nghiệm, lắc, đun cách thủy 5–6 phút ở 65–70 °C, làm lạnh rồi thêm dung dịch NaCl bão hòa. `H2SO4` đặc là xúc tác và hút nước, làm cân bằng chuyển sang phía tạo ester. NaCl bão hòa làm ester ít tan hơn, tách thành lớp nổi lên trên.
?tl Một quán ăn thu gom được 50 kg dầu chiên đã dùng. Đề xuất hai cách xử lí có ích và hai việc không nên làm.
> Có ích: giao cho cơ sở sản xuất biodiesel (`(RCOO)3C3H5 + 3CH3OH ->[xúc tác] 3RCOOCH3 + C3H5(OH)3`); làm xà phòng giặt, rửa. Không nên: đổ xuống cống (gây tắc, ô nhiễm nước); dùng lại để chế biến thực phẩm hoặc bán cho người khác nấu ăn.
""")
