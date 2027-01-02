from hoa11 import bai
B = bai(22, "Ôn tập chương 5: Dẫn xuất halogen, alcohol, phenol", "🧩", """
🗂️ | Hệ thống kiến thức | So sánh dẫn xuất halogen, alcohol, phenol
🧪 | Nhận biết và tách chất | Bromine, `Cu(OH)2`, Na, NaOH
🔗 | Chuỗi phản ứng | Từ hydrocarbon đến alcohol, ether, carbonyl
🧮 | Bài toán tổng hợp | Tác dụng với Na, tách nước, oxi hóa
""".replace("`Cu(OH)2`", "Cu(OH)₂"), r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Nhận diện loại chất
% Dẫn xuất halogen | Alcohol | Phenol
* `CH3CHBrCH3` :: Dẫn xuất halogen
* `C6H5CH2OH` :: Alcohol
* `CH3C6H4OH` :: Phenol
* `C6H5Cl` :: Dẫn xuất halogen
* `C2H4(OH)2` :: Alcohol
! alcohol: OH gắn vào C no. Phenol: OH gắn trực tiếp vào vòng benzene.
@ Hoạt động 2. Tính chất hóa học
: a) Dẫn xuất halogen đun với dung dịch NaOH trong nước cho [[alcohol|alkene|ether]], đun với KOH trong ethanol cho [[alkene|alcohol|aldehyde]].
: b) Cả alcohol và phenol đều tác dụng với [[Na|dung dịch NaOH|nước bromine]].
: c) Chỉ phenol tác dụng với [[dung dịch NaOH và nước bromine|CuO đun nóng|Na]].
: d) Alcohol bậc [[I|II|III]] bị CuO oxi hóa thành aldehyde, bậc [[II|I|III]] thành ketone.
: e) Alcohol đa chức có các nhóm OH liền kề hòa tan [[`Cu(OH)2`|`Fe(OH)3`|`Mg(OH)2`]] tạo dung dịch xanh lam đậm.
! quy tắc Zaitsev áp dụng cho cả phản ứng tách HX và tách nước: H bị tách ở carbon bậc cao hơn.
@ Hoạt động 3. So sánh nhiệt độ sôi
: a) Ethanol có nhiệt độ sôi [[cao hơn|thấp hơn]] chloroethane vì có liên kết hydrogen giữa các phân tử.
: b) Với các dẫn xuất halogen cùng gốc hydrocarbon, nhiệt độ sôi của dẫn xuất iodo là [[cao nhất|thấp nhất]].
: c) Trong dãy methanol, ethanol, propan-1-ol, nhiệt độ sôi [[tăng dần|giảm dần]].
@@ II. Luyện tập
@ Bài 1. Hoàn thành sơ đồ
Ethylene → X → ethanol → Y → ethylene glycol. Biết X là dẫn xuất bromine, Y là một alkene.
: a) X là [[`C2H5Br`|`C2H4Br2`|`CH3Br`]], tạo thành khi ethylene cộng [[HBr|`Br2`|NaBr]].
: b) Chuyển X thành ethanol bằng cách đun với [[dung dịch NaOH trong nước|KOH trong ethanol|`H2SO4` đặc]].
: c) Y là [[`C2H4`|`C2H6`|`C2H2`]], tạo ethylene glycol khi tác dụng với dung dịch [[`KMnO4`|`AgNO3`|NaOH]].
@ Bài 2. Chọn thuốc thử
% Nước bromine | `Cu(OH)2` | Na | Dung dịch `AgNO3`
* Nhận ra phenol trong nhóm phenol, ethanol, benzene :: Nước bromine
* Nhận ra glycerol trong nhóm glycerol, ethanol :: `Cu(OH)2`
* Nhận ra ethanol trong nhóm ethanol, benzene (khan) :: Na
* Nhận ra ion `Br^-` sau khi thủy phân bromoethane và acid hóa bằng `HNO3` :: Dung dịch `AgNO3`
@w Bài 3. Nhận biết bốn chất
Phân biệt bốn chất lỏng: ethanol, glycerol, phenol (lỏng, nóng chảy), toluene.
> Cho tác dụng với nước bromine: phenol cho kết tủa trắng.<br>Cho ba chất còn lại vào `Cu(OH)2` trong nước: glycerol tạo dung dịch xanh lam đậm; toluene không tan, tách thành lớp trên; ethanol tan, không hòa tan `Cu(OH)2`.
@@ III. Vận dụng
@w Bài 4. Cồn sát khuẩn
Vì sao cồn 70° sát khuẩn tốt hơn cồn 96°? Vì sao không pha nước rửa tay bằng cồn công nghiệp?
> Cồn 96° làm protein trên bề mặt vi khuẩn đông tụ quá nhanh, tạo lớp vỏ cứng ngăn cồn thấm vào trong; cồn 70° có đủ nước nên thấm sâu, làm đông tụ protein bên trong và diệt vi khuẩn.<br>Cồn công nghiệp có thể chứa methanol, độc khi hít hoặc thấm qua da, gây hại cho mắt và hệ thần kinh.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Chất nào sau đây là dẫn xuất halogen bậc II?
= 2-bromobutane
- 1-bromobutane
- 2-bromo-2-methylpropane
- bromoethane
> Br gắn vào carbon liên kết với hai carbon khác.
? Ethanol và phenol đều phản ứng với
= Na
- dung dịch NaOH
- nước bromine
- dung dịch `Na2CO3`
> Cả hai đều có H linh động trong nhóm OH.
? Công thức chung của alcohol no, đơn chức, mạch hở là
= `C_{n}H_{2n+1}OH`
- `C_{n}H_{2n-1}OH`
- `C_{n}H_{2n-7}OH`
- `C_{n}H_{2n}(OH)2`
> Thay một H của alkane `C_{n}H_{2n+2}` bằng nhóm OH.
? Chất nào sau đây có nhiệt độ sôi cao nhất?
= Ethanol
- Chloromethane
- Propane
- Dimethyl ether
> Chỉ ethanol tạo được liên kết hydrogen giữa các phân tử.
? Sản phẩm chính khi đun 2-bromobutane với KOH trong ethanol là
= but-2-ene
- but-1-ene
- butan-2-ol
- butane
> Theo quy tắc Zaitsev.
? Chất nào sau đây phản ứng với nước bromine tạo kết tủa trắng?
= Phenol
- Ethanol
- Benzene
- Glycerol
> Tạo 2,4,6-tribromophenol.
? Oxi hóa ethanol bằng CuO, t° thu được
= `CH3CHO`
- `CH3COCH3`
- `C2H4`
- `C2H5OC2H5`
> Alcohol bậc I thành aldehyde.
? Hợp chất `CH2OH-CHOH-CH2OH` có tên thay thế là
= propane-1,2,3-triol
- propan-1-ol
- ethane-1,2-diol
- propane-1,3-diol
> Tên thông thường là glycerol.
? Thủy phân 2-chloro-2-methylpropane trong dung dịch NaOH thu được
= 2-methylpropan-2-ol
- 2-methylpropan-1-ol
- butan-2-ol
- butan-1-ol
> OH thay vào đúng vị trí của Cl.
? Chất thuộc loại CFC từng được dùng trong tủ lạnh là
= `CF2Cl2`
- `C2H5Cl`
- `CHCl3`
- `C2H2F4`
> CFC chỉ chứa C, F, Cl. `C2H2F4` là HFC, không chứa Cl.
? Khi sục khí `CO2` vào dung dịch sodium phenolate, hiện tượng là
= dung dịch vẩn đục
- có khí thoát ra
- dung dịch chuyển màu xanh
- xuất hiện kết tủa vàng
> Phenol ít tan trong nước lạnh tách ra.
? Methanol rất độc. Trong cơ thể methanol bị chuyển hóa thành
= formaldehyde và formic acid
- ethanol và acetic acid
- methane và nước
- glucose
> Hai chất này gây tổn thương thần kinh thị giác, có thể gây mù và tử vong.
? Phản ứng `C2H5OH ->[H2SO4 đặc, 180 °C] C2H4 + H2O` thuộc loại phản ứng
= tách
- thế
- cộng
- trùng hợp
> Một phân tử nước tách ra khỏi phân tử ethanol.
? Cho các chất: `C2H5OH`, `C6H5OH`, `C2H5Cl`, `C6H6`. Số chất tác dụng với dung dịch NaOH (có thể đun nóng) là
= 2
- 1
- 3
- 4
> Phenol và chloroethane.
? Rượu 30° nghĩa là
= trong 100 mL rượu có 30 mL ethanol nguyên chất
- trong 100 g rượu có 30 g ethanol
- trong 100 mL nước có 30 mL ethanol
- rượu sôi ở 30 °C
> Độ cồn tính theo phần trăm thể tích của ethanol trong hỗn hợp.
?ds Xét các phản ứng của propan-2-ol.
+ Tách nước (`H2SO4` đặc, t°) chỉ cho một alkene duy nhất là propene. > Hai phía của nhóm CHOH giống nhau.
+ Oxi hóa bằng CuO cho acetone. > Alcohol bậc II thành ketone.
- Tác dụng với dung dịch NaOH. > Alcohol không phản ứng với NaOH.
- Hòa tan `Cu(OH)2` tạo dung dịch xanh lam. > Chỉ có một nhóm OH.
?ds Cho ba ống nghiệm đựng dung dịch phenol, lần lượt thêm: (1) nước bromine; (2) dung dịch NaOH; (3) quỳ tím.
+ Ống (1) có kết tủa trắng. > 2,4,6-tribromophenol.
- Ống (2) có khí thoát ra. > Phản ứng trung hòa chỉ tạo muối và nước.
- Ống (3) quỳ tím hóa đỏ. > Phenol không làm đổi màu quỳ tím.
+ Ống (1) và (2) đều xảy ra phản ứng hóa học. > Phản ứng thế ở vòng và phản ứng với base.
?ds Xét ứng dụng của các chất trong chương.
+ Ethanol dùng pha xăng sinh học, sát khuẩn. > Xăng E5; cồn 70°.
+ Glycerol dùng trong mĩ phẩm, dược phẩm. > Giữ ẩm tốt.
+ Phenol là nguyên liệu sản xuất chất dẻo. > Nhựa phenol-formaldehyde.
- Methanol dùng pha chế đồ uống. > Methanol rất độc.
?tl Viết phương trình hóa học theo sơ đồ: propene → 2-bromopropane → propan-2-ol → acetone.
> `CH2=CH-CH3 + HBr -> CH3CHBrCH3`<br>`CH3CHBrCH3 + NaOH ->[t°] CH3CH(OH)CH3 + NaBr`<br>`CH3CH(OH)CH3 + CuO ->[t°] CH3COCH3 + Cu + H2O`
?tl Gọi tên thay thế các chất: `CH3CH2CHClCH3`; `(CH3)2CHCH(OH)CH3`; `HOCH2CH2CH2OH`; `CH3C6H4OH` (nhóm methyl ở vị trí para).
> 2-chlorobutane; 3-methylbutan-2-ol; propane-1,3-diol; 4-methylphenol (p-cresol).
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho các chất: (1) `C2H5OH`, (2) `C6H5OH`, (3) `H2CO3`, (4) `H2O`. Chất có tính acid yếu nhất là
= (1)
- (2)
- (3)
- (4)
> H của nhóm OH trong ethanol kém linh động hơn cả nước.
? X có công thức `C3H8O2`, hòa tan được `Cu(OH)2`. Tên của X là
= propane-1,2-diol
- propane-1,3-diol
- 2-methoxyethanol
- propane-2,2-diol
> Hai nhóm OH phải ở hai carbon liền kề.
? Số đồng phân cấu tạo mạch hở, no của `C3H8O` là
= 3
- 2
- 4
- 1
> Propan-1-ol, propan-2-ol, ethyl methyl ether.
? Đun hỗn hợp propan-1-ol và propan-2-ol với `H2SO4` đặc ở 180 °C, số alkene thu được là
= 1
- 2
- 3
- 4
> Đều tạo propene.
? Trung hòa dung dịch chứa 9,4 g phenol và một lượng ethanol cần 100 mL dung dịch NaOH a mol/L. Giá trị của a là
= 1
- 0,5
- 2
- 0,1
> n(phenol) = 0,1 mol = n(NaOH); a = 0,1 : 0,1 = 1.
? Alcohol X đơn chức, no, mạch hở. Cho 7,4 g X tác dụng với Na dư thu được 1,2395 L `H2` (đkc). X có công thức
= `C4H9OH`
- `C3H7OH`
- `C2H5OH`
- `C5H11OH`
> n(`H2`) = 0,05 mol, n(X) = 0,1 mol; M = 74.
? Cho 0,1 mol mỗi chất sau tác dụng với Na dư, chất cho nhiều `H2` nhất là
= glycerol
- ethanol
- phenol
- ethylene glycol
> Glycerol có 3 nhóm OH, cho 0,15 mol `H2`.
? Để tinh chế ethylene có lẫn hơi ethanol và `SO2` (khi điều chế từ ethanol và `H2SO4` đặc), ta dẫn khí qua
= dung dịch NaOH
- nước bromine
- dung dịch `KMnO4`
- dung dịch `H2SO4` loãng chứa `KMnO4`
> NaOH giữ lại `SO2`, nước trong dung dịch hòa tan hơi ethanol; ethylene không phản ứng.
? Đốt cháy hoàn toàn 4,6 g chất X (C, H, O) thu được 8,8 g `CO2` và 5,4 g `H2O`. X tác dụng được với Na. X là
= ethanol
- methanol
- dimethyl ether
- propan-1-ol
> n(C) = 0,2; n(H) = 0,6; m(O) = 4,6 − 2,4 − 0,6 = 1,6 g nên n(O) = 0,1. Công thức `C2H6O`, tác dụng với Na nên là ethanol.
? Cho dãy chất: bromobenzene, 2-bromobutane, 1-chloropropane, bromoethane. Số chất khi đun với KOH/ethanol có thể tách HX tạo alkene là
= 3
- 2
- 4
- 1
> Bromobenzene không tách HBr trong điều kiện này.
? Oxi hóa hoàn toàn 6 g alcohol `C3H7OH` bằng CuO dư, khối lượng CuO giảm
= 1,6 g
- 3,2 g
- 0,8 g
- 6,4 g
> n = 0,1 mol nên mất 0,1 mol O: 1,6 g.
? Trong công nghiệp, phenol và acetone được sản xuất đồng thời từ
= cumene
- toluene
- styrene
- xylene
> Oxi hóa cumene bằng oxygen không khí rồi chế hóa với `H2SO4` loãng.
?ds Alcohol X mạch hở có công thức đơn giản nhất là `CH3O`.
+ Công thức phân tử của X là `C2H6O2`. > `(CH3O)_{n}`: số H không vượt quá 2C + 2 nên 3n ≤ 2n + 2, n ≤ 2; số H chẵn nên n = 2.
+ X hòa tan `Cu(OH)2`. > X là ethane-1,2-diol.
- 6,2 g X tác dụng với Na dư cho 2,24 L `H2` ở đkc. > n(`H2`) = 0,1 mol, V = 2,479 (L).
- X được dùng làm gia vị thực phẩm. > Ethylene glycol độc, dùng làm chất chống đông.
?ds Cho dẫn xuất X `C3H7Cl` tác dụng với NaOH thu được Y; Y bị CuO oxi hóa thành Z, Z <b>không</b> có phản ứng tráng bạc.
+ X là 2-chloropropane. > Z là ketone nên Y là alcohol bậc II.
+ Y là propan-2-ol. > Sản phẩm thủy phân của 2-chloropropane.
- Z là propanal. > Z là acetone.
- Từ Y không thể điều chế lại X. > Y tác dụng với HCl đặc, hoặc tách nước thành propene rồi cộng HCl, thu được X.
?so Cho 9,2 g hỗn hợp gồm methanol và propan-1-ol có số mol bằng nhau tác dụng với Na dư. Số mol `H2` thu được là bao nhiêu? | 0.1 | mol
> Gọi số mol mỗi chất là x: 32x + 60x = 9,2 nên x = 0,1. Tổng 0,2 mol nhóm OH nên n(`H2`) = 0,1 (mol).
?so Lên men m gam glucose (hiệu suất 75%) thu được 34,5 g ethanol. Giá trị của m là bao nhiêu? | 90 | g
> n(ethanol) = 34,5 : 46 = 0,75 (mol); n(glucose) = 0,375 : 0,75 = 0,5 (mol); m = 90 (g).
?so Đun nóng 23,55 g 2-chloropropane (M = 78,5 g/mol) với KOH trong ethanol, hiệu suất 80%. Thể tích propene (đkc) thu được là bao nhiêu lít? (làm tròn đến hàng phần trăm) | 5.95 | L
> n = 0,3 mol; n(propene) = 0,24 mol; V = 0,24 · 24,79 = 5,9496 ≈ 5,95 (L).
?so Cho hỗn hợp gồm 0,1 mol phenol và 0,1 mol glycerol tác dụng với Na dư thu được bao nhiêu mol `H2`? | 0.2 | mol
> n(`H2`) = (0,1 · 1 + 0,1 · 3) : 2 = 0,2 (mol).
?tl Một hỗn hợp gồm ethanol và phenol có khối lượng 23,3 g. Khi tác dụng với nước bromine dư thu được 49,65 g kết tủa. Tính phần trăm khối lượng của ethanol và thể tích `H2` (đkc) thu được khi cho hỗn hợp đó tác dụng với Na dư.
> n(phenol) = 49,65 : 331 = 0,15 (mol), m = 14,1 g; m(ethanol) = 23,3 − 14,1 = 9,2 (g), n(ethanol) = 0,2 mol; %m(ethanol) = 9,2 : 23,3 ≈ 39,48%.<br>n(`H2`) = (0,15 + 0,2) : 2 = 0,175 (mol); V = 0,175 · 24,79 ≈ 4,34 (L).
?tl Viết phương trình hóa học điều chế glycerol từ propene theo phương pháp tổng hợp qua 3-chloropropene.
> `CH2=CH-CH3 + Cl2 ->[450 °C] CH2=CH-CH2Cl + HCl`<br>`CH2=CH-CH2Cl + Cl2 + H2O -> CH2Cl-CHOH-CH2Cl + HCl` (sản phẩm chính)<br>`CH2Cl-CHOH-CH2Cl + 2NaOH ->[t°] CH2OH-CHOH-CH2OH + 2NaCl`
# nc | Bài tập vận dụng | Nâng cao | 35
? Hợp chất thơm X có công thức `C7H8O2`. Cho 1 mol X tác dụng với Na dư thu được 1 mol `H2`; 1 mol X tác dụng với tối đa 1 mol NaOH. X có thể là
= `HO-C6H4-CH2OH`
- `CH3-C6H3(OH)2`
- `CH3O-C6H4-OH`
- `C6H5-CH(OH)2`
> Có 2 nhóm OH nhưng chỉ 1 nhóm OH phenol.
? Tách nước hoàn toàn hỗn hợp X gồm hai alcohol no, đơn chức thu được hỗn hợp hai alkene kế tiếp. Đốt cháy Y (hai alkene) thu được 0,7 mol `CO2`. Đốt cháy X thu được số mol `CO2` là
= 0,7 mol
- 1,4 mol
- 0,35 mol
- 0,9 mol
> Bảo toàn nguyên tố C: số nguyên tử C không đổi khi tách nước.
? X là alcohol bậc II, công thức `C5H12O`, tách nước chỉ cho một alkene (không kể đồng phân hình học). X là
= pentan-3-ol
- pentan-2-ol
- 3-methylbutan-2-ol
- pentan-1-ol
> Pentan-3-ol có cấu tạo đối xứng nên chỉ cho pent-2-ene.
? Cho 0,2 mol hỗn hợp ethanol và ethylene glycol tác dụng với Na dư thu được 0,16 mol `H2`. Phần trăm số mol ethylene glycol là
= 60%
- 40%
- 50%
- 80%
> x + y = 0,2; x + 2y = 0,32 nên y = 0,12, tức 60%.
?ds Một chai dung dịch rửa tay khô 500 mL ghi: ethanol 70% thể tích, glycerol 1,45% thể tích. Cho D(ethanol) = 0,79 g/mL.
+ Thể tích ethanol trong chai là 350 mL. > 500 · 70% = 350 (mL).
+ Khối lượng ethanol khoảng 276,5 g. > 350 · 0,79 = 276,5 (g).
+ Glycerol giúp da tay không bị khô. > Glycerol giữ ẩm.
- Có thể đổ đầy chai này rồi để cạnh bếp gas. > Ethanol dễ bay hơi, dễ cháy, phải để xa nguồn lửa.
?so Xăng E5 chứa 5% ethanol về thể tích. Một người mua 4 L xăng E5. Khối lượng ethanol (D = 0,79 g/mL) trong đó là bao nhiêu gam? | 158 | g
> V = 4 000 · 5% = 200 (mL); m = 200 · 0,79 = 158 (g).
?so Hỗn hợp X gồm methanol, ethanol và propan-1-ol. Cho 15,2 g X tác dụng với Na dư thu được 0,16 mol `H2`. Khối lượng muối sodium alkoxide thu được là bao nhiêu gam? | 22.24 | g
> n(X) = 0,32 mol. Mỗi H (1) được thay bằng Na (23) nên khối lượng tăng 22 · 0,32 = 7,04 (g); m = 15,2 + 7,04 = 22,24 (g).
?tl Hợp chất X chứa C, H, O có 62,07% C; 10,34% H về khối lượng, M = 58. X tác dụng với Na, làm mất màu nước bromine. Xác định công thức cấu tạo của X, viết phương trình hóa học.
> Số C = 58 · 0,6207 : 12 = 3; số H = 58 · 0,1034 = 6; số O = (58 − 36 − 6) : 16 = 1. X là `C3H6O`.<br>X có nhóm OH và C=C: `CH2=CH-CH2OH` (prop-2-en-1-ol).<br>`2CH2=CH-CH2OH + 2Na -> 2CH2=CH-CH2ONa + H2`<br>`CH2=CH-CH2OH + Br2 -> CH2Br-CHBr-CH2OH`
?tl Một học sinh cho rằng: “Có thể dùng Na để nhận ra ethanol trong dung dịch cồn 70°”. Ý kiến này đúng hay sai? Giải thích.
> Sai. Trong cồn 70° có nhiều nước, Na phản ứng với cả nước và ethanol đều tạo `H2`, nên không thể kết luận khí sinh ra do ethanol.<br>Có thể nhận ra ethanol bằng cách đốt (cháy với ngọn lửa xanh) hoặc cho hơi đi qua CuO nung nóng: CuO đen chuyển thành Cu đỏ, sản phẩm có mùi acetaldehyde.
""")
