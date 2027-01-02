from thpt import bai
B = bai("hoa12", 4, "Giới thiệu về carbohydrate. Glucose và fructose", "🍇", """
🍬 | Carbohydrate | Monosaccharide, disaccharide, polysaccharide
🔗 | Cấu tạo glucose, fructose | Mạch hở và mạch vòng
🧪 | Tính chất hóa học | Polyalcohol, aldehyde, lên men
🍇 | Ứng dụng | Năng lượng, y tế, tráng gương
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm, phân loại
: a) Carbohydrate là hợp chất hữu cơ [[tạp chức|đơn chức|chỉ chứa C và H]], thường có công thức chung [[Cₙ(H₂O)ₘ|CₙH₂ₙ₊₂|CₙH₂ₙO₂]].
: b) Chất không bị thủy phân là [[monosaccharide|disaccharide|polysaccharide]], ví dụ glucose, fructose.
: c) Chất thủy phân hoàn toàn cho hai phân tử monosaccharide là [[disaccharide|monosaccharide|polysaccharide]], ví dụ saccharose, maltose.
: d) Tinh bột, cellulose là [[polysaccharide|disaccharide|monosaccharide]].
@ Hoạt động 2. Cấu tạo của glucose và fructose
: a) Glucose và fructose có cùng công thức phân tử [[`C6H12O6`|`C12H22O11`|`C6H10O5`]], là đồng phân của nhau.
: b) Ở dạng mạch hở, glucose có 5 nhóm –OH và 1 nhóm [[aldehyde|ketone|carboxyl]], fructose có 5 nhóm –OH và 1 nhóm [[ketone|aldehyde|carboxyl]].
: c) Trong dung dịch, glucose tồn tại chủ yếu ở dạng mạch [[vòng|hở]] (α và β), chuyển hóa lẫn nhau qua dạng mạch [[hở|vòng]].
: d) Nhóm –OH ở carbon số [[1|2|6]] của glucose dạng vòng gọi là –OH hemiacetal.
@ Hoạt động 3. Tính chất hóa học của glucose
% Nhóm –OH liền kề | Nhóm –CHO | Nhóm –OH hemiacetal
* Hòa tan `Cu(OH)2` tạo dung dịch xanh lam :: Nhóm –OH liền kề
* Tạo kết tủa Ag với thuốc thử Tollens :: Nhóm –CHO
* Làm mất màu nước bromine :: Nhóm –CHO
* Tác dụng với methanol (HCl khan) tạo methyl glucoside :: Nhóm –OH hemiacetal
@ Hoạt động 4. Phản ứng lên men và ứng dụng
: a) Lên men rượu: `C6H12O6 ->[enzyme] 2C2H5OH +` [[`2CO2`|`2H2O`|`2CO`]].
: b) Lên men lactic: `C6H12O6 ->[enzyme]` [[`2CH3CH(OH)COOH`|`3CH3COOH`|`2C2H5OH`]].
: c) Dung dịch glucose [[5%|50%|0,9%]] dùng để truyền tĩnh mạch.
! fructose cũng phản ứng với thuốc thử Tollens vì trong môi trường kiềm fructose chuyển thành glucose, nhưng không làm mất màu nước bromine.
@@ II. Luyện tập
@ Bài 1. Phân biệt glucose và fructose
% Cả hai | Chỉ glucose | Chỉ fructose
* Hòa tan `Cu(OH)2` ở nhiệt độ thường :: Cả hai
* Phản ứng với thuốc thử Tollens :: Cả hai
* Làm mất màu nước bromine :: Chỉ glucose
* Có nhiều nhất trong mật ong :: Chỉ fructose
@w Bài 2. Viết phương trình
Viết phương trình glucose tác dụng với: a) nước bromine; b) thuốc thử Tollens `[Ag(NH3)2]OH`; c) `Cu(OH)2` ở nhiệt độ thường.
> a) `CH2OH[CHOH]4CHO + Br2 + H2O -> CH2OH[CHOH]4COOH + 2HBr`<br>b) `CH2OH[CHOH]4CHO + 2[Ag(NH3)2]OH ->[t°] CH2OH[CHOH]4COONH4 + 2Ag + 3NH3 + H2O`<br>c) `2C6H12O6 + Cu(OH)2 -> (C6H11O6)2Cu + 2H2O`
@@ III. Vận dụng
@w Bài 3. Truyền glucose và đường huyết
Vì sao người mệt lả, kiệt sức được truyền dung dịch glucose mà không truyền saccharose? Vì sao người bệnh tiểu đường phải kiểm soát glucose trong máu?
> Glucose là monosaccharide, được tế bào hấp thu trực tiếp và cung cấp năng lượng ngay; saccharose phải thủy phân ở ruột. Nồng độ glucose trong máu quá cao kéo dài gây tổn thương mạch máu, thận, mắt, thần kinh; quá thấp gây choáng, hôn mê.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Chất nào thuộc loại monosaccharide?
= Glucose
- Saccharose
- Tinh bột
- Cellulose
> Glucose không bị thủy phân.
? Công thức phân tử của fructose là
= `C6H12O6`
- `C12H22O11`
- `C6H10O5`
- `C5H10O5`
> Đồng phân của glucose.
? Carbohydrate nhất thiết phải chứa nhóm chức
= alcohol (–OH)
- carboxyl
- amine
- ester
> Là hợp chất tạp chức, có nhiều nhóm –OH.
? Ở dạng mạch hở, glucose có
= 5 nhóm –OH và 1 nhóm –CHO
- 6 nhóm –OH và 1 nhóm –CHO
- 5 nhóm –OH và 1 nhóm ketone
- 4 nhóm –OH và 1 nhóm –COOH
> `CH2OH[CHOH]4CHO`.
? Chất có nhiều trong quả nho chín và còn gọi là đường nho là
= glucose
- saccharose
- maltose
- tinh bột
> Glucose có nhiều trong nho chín.
? Đường nào có vị ngọt nhất và có nhiều trong mật ong?
= Fructose
- Glucose
- Maltose
- Saccharose
> Mật ong chứa khoảng 40% fructose.
? Glucose hòa tan `Cu(OH)2` ở nhiệt độ thường tạo dung dịch màu
= xanh lam
- tím
- đỏ gạch
- vàng
> Do có nhiều nhóm –OH liền kề.
? Đun nóng glucose với thuốc thử Tollens, hiện tượng là
= có lớp bạc sáng bám vào ống nghiệm
- có kết tủa đỏ gạch
- dung dịch chuyển tím
- có khí thoát ra
> Glucose khử `Ag^+` thành Ag.
? Phản ứng nào dùng để phân biệt glucose và fructose?
= Với nước bromine
- Với `Cu(OH)2` ở nhiệt độ thường
- Với thuốc thử Tollens
- Với Na
> Chỉ glucose làm mất màu nước bromine.
? Lên men glucose bằng nấm men tạo ra
= ethanol và `CO2`
- methanol và `CO2`
- acetic acid và `H2`
- lactic acid và `CO2`
> `C6H12O6 -> 2C2H5OH + 2CO2`.
? Dung dịch dùng truyền tĩnh mạch cho người bệnh là dung dịch
= glucose 5%
- fructose 50%
- glucose 50%
- saccharose 5%
> Là dung dịch đẳng trương với máu.
? Sản phẩm khi glucose bị oxi hóa bởi nước bromine là
= gluconic acid
- sorbitol
- ethanol
- lactic acid
> `CH2OH[CHOH]4COOH`.
? Trong dung dịch, glucose tồn tại chủ yếu ở dạng
= mạch vòng
- mạch hở
- polymer
- ion
> Hai dạng vòng α và β.
? Khi đun glucose với `Cu(OH)2` trong môi trường kiềm, kết tủa màu đỏ gạch là
= `Cu2O`
- CuO
- Cu
- `Cu(OH)2`
> Nhóm –CHO khử `Cu^2+` thành `Cu^+`.
? Chất nào <b>không</b> phải carbohydrate?
= Glycerol
- Fructose
- Tinh bột
- Maltose
> Glycerol là alcohol đa chức.
? Nồng độ glucose trong máu người khỏe mạnh (lúc đói) được giữ ổn định ở mức
= khoảng 4,4–7,2 mmol/L
- khoảng 0,1–0,2 mmol/L
- khoảng 50–70 mmol/L
- khoảng 1–2 mol/L
> Theo giá trị SGK nêu ra.
?ds Xét glucose.
+ Có tính chất của polyalcohol. > Hòa tan `Cu(OH)2`.
+ Có tính chất của aldehyde. > Phản ứng với Tollens, nước bromine.
- Bị thủy phân trong môi trường acid. > Monosaccharide không bị thủy phân.
- Là chất khí, không màu. > Chất rắn, tan nhiều trong nước.
?ds So sánh glucose và fructose.
+ Là đồng phân cấu tạo của nhau. > Cùng `C6H12O6`.
+ Chuyển hóa lẫn nhau trong môi trường kiềm. > Nên fructose phản ứng với Tollens.
- Đều có nhóm –CHO ở dạng mạch hở. > Fructose có nhóm ketone.
- Đều làm mất màu nước bromine. > Chỉ glucose.
?ds Xét phản ứng tráng bạc của glucose.
+ Glucose là chất khử. > Nhóm –CHO bị oxi hóa.
- 1 mol glucose tạo 1 mol Ag. > Tạo 2 mol Ag.
+ Ứng dụng trong tráng gương, ruột phích. > Lớp bạc bám đều.
- Phản ứng cần đun sôi ở nhiệt độ rất cao. > Chỉ cần đun nhẹ, ngâm nước nóng khoảng 60–70 °C.
?tl Nêu cách nhận biết ba dung dịch glucose, glycerol, ethanol.
> Dùng `Cu(OH)2` ở nhiệt độ thường: glucose và glycerol tạo dung dịch xanh lam, ethanol không phản ứng. Đun nóng hai dung dịch xanh lam còn lại với `Cu(OH)2` trong NaOH: glucose tạo kết tủa đỏ gạch `Cu2O`, glycerol thì không.
?tl Viết công thức cấu tạo dạng mạch hở của glucose, fructose và nêu điểm khác nhau.
> Glucose: `CH2OH-[CHOH]4-CHO`; fructose: `CH2OH-[CHOH]3-CO-CH2OH`. Glucose có nhóm aldehyde, fructose có nhóm ketone.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho 18 g glucose tác dụng hoàn toàn với thuốc thử Tollens dư. Khối lượng Ag thu được là
= 21,6 g
- 10,8 g
- 32,4 g
- 43,2 g
> n = 0,1 mol, n(Ag) = 0,2 mol, m = 21,6 g.
? Lên men hoàn toàn 90 g glucose, thể tích `CO2` (đkc) thu được là
= 24,79 L
- 12,395 L
- 49,58 L
- 22,4 L
> n(glucose) = 0,5, n(`CO2`) = 1 mol.
? Lên men 360 g glucose với hiệu suất 80%, khối lượng ethanol thu được là
= 147,2 g
- 184,0 g
- 230,0 g
- 73,6 g
> n = 2 mol cho 4 mol ethanol = 184 g; nhân 0,8.
? Dung dịch chứa 0,1 mol glucose và 0,1 mol fructose làm mất màu tối đa số mol `Br2` là
= 0,1
- 0,2
- 0,3
- 0,05
> Chỉ glucose phản ứng.
? Dung dịch chứa 0,1 mol glucose và 0,1 mol fructose tác dụng hết với thuốc thử Tollens dư thu được số mol Ag là
= 0,4
- 0,2
- 0,3
- 0,1
> Cả hai đều phản ứng, mỗi chất cho 2 Ag.
? Cho dãy chất glucose, fructose, glycerol, ethanol, acetic acid. Số chất hòa tan được `Cu(OH)2` ở nhiệt độ thường là
= 4
- 2
- 3
- 5
> Trừ ethanol. Acetic acid hòa tan `Cu(OH)2` theo phản ứng acid – base.
? Sau khi lên men nho làm rượu vang, nồng độ đường giảm do
= glucose, fructose biến thành ethanol và `CO2`
- đường bay hơi
- đường kết tủa xuống đáy
- đường biến thành tinh bột
> Lên men cần ít oxygen.
? Khi cho glucose tác dụng với nước bromine, nhóm chức của glucose bị biến đổi là
= nhóm aldehyde, bị oxi hóa thành nhóm carboxyl
- nhóm aldehyde, bị khử thành nhóm alcohol
- các nhóm hydroxy, bị oxi hóa thành nhóm ketone
- nhóm –OH hemiacetal, tạo ether
> `CH2OH[CHOH]4CHO + Br2 + H2O -> CH2OH[CHOH]4COOH + 2HBr`.
? Khi muối dưa cải, glucose trong rau chuyển thành
= lactic acid
- acetone
- methanol
- formaldehyde
> Lên men lactic làm dưa có vị chua.
? Methyl glucoside được tạo ra khi glucose tác dụng với
= `CH3OH` (có HCl khan)
- `CH3COOH`
- `CH3CHO`
- `CH4`
> Nhóm –OH hemiacetal bị thay bằng –`OCH3`.
?ds Một dây chuyền tráng gương dùng 9 g glucose, hiệu suất 80% (Ag = 108).
+ Số mol glucose là 0,05 mol. > 9/180.
+ Theo lí thuyết thu được 10,8 g Ag. > 0,1 mol Ag.
- Thực tế thu được 10,8 g Ag. > 10,8·0,8 = 8,64 g.
+ Lượng Ag thu được phủ đều lên kính tạo lớp phản chiếu ánh sáng. > Ứng dụng của phản ứng tráng bạc.
?ds Xét quá trình lên men 5 kg nho khô chứa 65% đường `C6H12O6`.
+ Khối lượng đường là 3,25 kg. > 5·0,65.
- Hiệu suất 100% thu được 3,25 kg ethanol. > 3,25·92/180 ≈ 1,66 kg.
+ Khí thoát ra là `CO2`. > Nên đậy bình sao cho khí thoát được.
- Nên đậy kín bình hoàn toàn để áp suất tăng. > Dễ nổ bình.
?so Cho 27 g glucose tác dụng với thuốc thử Tollens dư, hiệu suất 100%. Khối lượng Ag là bao nhiêu gam? | 32.4 | g
> n = 0,15 mol; 0,3·108 = 32,4 g.
?so Lên men m gam glucose với hiệu suất 90% thu được 82,8 g ethanol. Giá trị của m là bao nhiêu? | 180 | g
> n(ethanol) = 1,8 mol; n(glucose) lí thuyết = 0,9; thực tế 0,9/0,9 = 1 mol = 180 g.
?so Cần pha 500 mL dung dịch glucose 5% (D = 1,02 g/mL). Khối lượng glucose là bao nhiêu gam? | 25.5 | g
> 500·1,02·0,05 = 25,5 g.
?so Nồng độ glucose trong máu một người lúc đói là 90 mg/dL. Đổi ra mmol/L được bao nhiêu? (glucose M = 180) | 5 | mmol/L
> 90 mg/dL = 900 mg/L = 900/180 = 5 mmol/L.
?tl Từ 1 tấn nho có 15% glucose và fructose, lên men tạo rượu vang 12° (D ethanol = 0,8 g/mL), hiệu suất 90%. Tính thể tích rượu vang thu được.
> m(đường) = 150 kg; m(ethanol) = 150·92/180·0,9 = 69 kg; V(ethanol) = 86,25 L; V(rượu vang) = 86,25/0,12 ≈ 718,75 L.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Lên men m gam glucose, toàn bộ `CO2` hấp thụ vào nước vôi trong dư thu được 40 g kết tủa. Nếu hiệu suất lên men 80% thì m bằng
= 45
- 36
- 28,8
- 72
> n(`CO2`) = 0,4, n(glucose) phản ứng 0,2, thực tế 0,2/0,8 = 0,25 mol = 45 g.
? Hỗn hợp X gồm glucose và fructose có khối lượng 27 g. X làm mất màu vừa đủ 8 g `Br2` trong nước. Phần trăm khối lượng fructose trong X là
= 66,7%
- 33,3%
- 50%
- 25%
> n(`Br2`) = 0,05 = n(glucose) = 9 g; fructose 18 g = 66,7%.
?ds Khảo sát mức tiêu thụ năng lượng: oxi hóa hoàn toàn 1 mol glucose tỏa khoảng 2 800 kJ. Một vận động viên cần 1 400 kJ cho một giờ tập.
+ Cần 0,5 mol glucose nếu toàn bộ năng lượng từ glucose và hiệu suất 100%. > 1 400/2 800.
+ Khối lượng glucose tương ứng là 90 g. > 0,5·180.
- Thực tế cơ thể cần ít glucose hơn vì hiệu suất thấp. > Hiệu suất thấp nên cần nhiều hơn.
+ Lượng `CO2` sinh ra là 3 mol. > `C6H12O6 + 6O2 -> 6CO2 + 6H2O`.
?so Hòa tan hoàn toàn glucose thu được 200 mL dung dịch. Cho dung dịch này tác dụng với thuốc thử Tollens dư thu được 4,32 g Ag. Nồng độ mol của glucose là bao nhiêu? | 0.1 | M
> n(Ag) = 0,04, n(glucose) = 0,02 mol, C = 0,02/0,2 = 0,1 M.
?tl Giải thích vì sao trong dung dịch, hai dạng vòng α-glucose, β-glucose và dạng mạch hở cùng tồn tại ở trạng thái cân bằng.
> Nhóm –OH ở C5 của dạng mạch hở cộng vào nhóm C=O của –CHO tạo vòng 6 cạnh với nhóm –OH hemiacetal ở C1. Nhóm –OH này có thể nằm về hai phía của mặt phẳng vòng nên có hai dạng α, β. Vòng có thể mở ra thành mạch hở rồi khép lại theo hướng khác, do đó ba dạng chuyển hóa lẫn nhau, dạng vòng chiếm phần lớn (trên 99%).
""")
