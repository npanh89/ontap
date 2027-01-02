from thpt import bai
B = bai("hoa12", 7, "Ôn tập chương 2", "📚", """
🗂️ | Hệ thống kiến thức | Mono-, di-, polysaccharide
🔍 | Nhận biết | Tollens, Cu(OH)₂, nước bromine, iodine
🧮 | Bài tập tổng hợp | Thủy phân, lên men, tráng bạc
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Phân loại carbohydrate
% Monosaccharide | Disaccharide | Polysaccharide
* Glucose :: Monosaccharide
* Fructose :: Monosaccharide
* Saccharose :: Disaccharide
* Maltose :: Disaccharide
* Tinh bột :: Polysaccharide
* Cellulose :: Polysaccharide
@ Hoạt động 2. Thuốc thử và hiện tượng
: a) Hồ tinh bột gặp iodine cho màu [[xanh tím|đỏ gạch|vàng]].
: b) Glucose, fructose, maltose đun với thuốc thử Tollens cho [[lớp bạc|kết tủa trắng|khí không màu]].
: c) Để phân biệt glucose với fructose dùng [[nước bromine|thuốc thử Tollens|`Cu(OH)2`]] vì chỉ glucose làm mất màu.
: d) Đun nóng glucose với `Cu(OH)2`/NaOH thu được kết tủa `Cu2O` màu [[đỏ gạch|trắng|xanh lam]].
@ Hoạt động 3. Liên kết glycoside
% α-1,2 | α-1,4 | β-1,4
* Saccharose :: α-1,2
* Maltose :: α-1,4
* Amylose :: α-1,4
* Cellulose :: β-1,4
@@ II. Luyện tập
@w Bài 1. Sơ đồ chuyển hóa
Viết phương trình: tinh bột → glucose → ethanol → acetic acid → ethyl acetate.
> (1) (C₆H₁₀O₅)ₙ + n`H2O` → n`C6H12O6` (`H^+`, t° hoặc enzyme)<br>(2) `C6H12O6 ->[enzyme] 2C2H5OH + 2CO2`<br>(3) `C2H5OH + O2 ->[men giấm] CH3COOH + H2O`<br>(4) `CH3COOH + C2H5OH <=> CH3COOC2H5 + H2O` (`H2SO4` đặc, t°)
@w Bài 2. Nhận biết bốn dung dịch
Phân biệt: glucose, fructose, saccharose, hồ tinh bột.
> Iodine: hồ tinh bột chuyển xanh tím. Nước bromine: glucose làm mất màu. Thuốc thử Tollens đun nóng với hai dung dịch còn lại: fructose cho lớp bạc, saccharose không.
@@ III. Vận dụng
@w Bài 3. Xăng E5
Từ 1 tấn sắn khô chứa 70% tinh bột sản xuất được bao nhiêu lít ethanol (D = 0,79 g/mL), hiệu suất chung 80%? Lượng ethanol đó pha được bao nhiêu lít xăng E5 (5% thể tích ethanol)?
> m(tinh bột) = 700 kg; m(ethanol) = 700·92/162·0,8 = 318 kg; V = 318/0,79 ≈ 403 L. Pha được 403/0,05 ≈ 8 050 L xăng E5.
""", r"""
# cb | Ôn lý thuyết | Cơ bản | 25
? Chất nào là monosaccharide?
= Fructose
- Maltose
- Saccharose
- Cellulose
> Không bị thủy phân.
? Cặp chất là đồng phân của nhau là
= saccharose và maltose
- tinh bột và cellulose
- glucose và saccharose
- fructose và maltose
> Đều có công thức `C12H22O11`.
? Chất <b>không</b> bị thủy phân trong môi trường acid là
= glucose
- saccharose
- tinh bột
- cellulose
> Glucose là monosaccharide.
? Chất nào không tan trong nước nóng?
= Cellulose
- Glucose
- Saccharose
- Fructose
> Cellulose chỉ tan trong nước Schweizer.
? Dãy chất đều hòa tan `Cu(OH)2` ở nhiệt độ thường là
= glucose, saccharose, fructose
- glucose, tinh bột, cellulose
- ethanol, glucose, tinh bột
- saccharose, cellulose, ethanol
> Các chất có nhiều –OH liền kề và tan trong nước.
? Dãy chất đều phản ứng với thuốc thử Tollens là
= glucose, fructose, maltose
- glucose, saccharose, fructose
- tinh bột, glucose, maltose
- saccharose, maltose, cellulose
> Các chất có nhóm –CHO hoặc chuyển hóa tạo –CHO.
? Chất làm mất màu nước bromine là
= glucose
- fructose
- saccharose
- cellulose
> Nhóm –CHO bị oxi hóa thành –COOH.
? Khi thủy phân hoàn toàn tinh bột và cellulose đều thu được
= glucose
- fructose
- maltose
- saccharose
> Cùng cấu tạo từ đơn vị glucose.
? Đường có trong máu người với nồng độ khoảng 0,1% là
= glucose
- saccharose
- maltose
- fructose
> Gọi là đường huyết.
? Chất có vị ngọt nhất là
= fructose
- glucose
- saccharose
- tinh bột
> Fructose có nhiều trong mật ong.
? Liên kết glycoside trong phân tử maltose là
= α-1,4
- β-1,4
- α-1,2
- α-1,6
> Nối hai đơn vị glucose.
? Polysaccharide có mạch phân nhánh là
= amylopectin
- amylose
- cellulose
- maltose
> Nhờ liên kết α-1,6-glycoside.
? Đun nóng dung dịch glucose với `Cu(OH)2` trong NaOH, hiện tượng là
= xuất hiện kết tủa đỏ gạch
- xuất hiện kết tủa trắng
- dung dịch hóa tím
- có khí thoát ra
> Tạo `Cu2O`.
?ds Cho các phát biểu về carbohydrate.
+ Đều chứa các nguyên tố C, H, O. > Theo định nghĩa.
- Đều có vị ngọt. > Tinh bột, cellulose không ngọt.
+ Glucose và fructose đều có 6 nguyên tử C. > `C6H12O6`.
- Đều tham gia phản ứng thủy phân. > Monosaccharide không bị thủy phân.
?ds Cho các phát biểu về ứng dụng.
+ Glucose dùng pha dịch truyền. > Cơ thể hấp thụ trực tiếp.
+ Cellulose dùng sản xuất giấy. > Bột giấy.
+ Saccharose là nguyên liệu làm bánh kẹo. > Chất tạo ngọt.
- Tinh bột dùng làm thuốc súng không khói. > Là cellulose trinitrate.
# lt | Bài tập tính toán | Trung bình | 40
? Lên men 90 g glucose với hiệu suất 80%, thể tích khí `CO2` (đkc) thu được là
= 19,83 L
- 24,79 L
- 9,92 L
- 12,40 L
> n(glucose) = 0,5 mol; n(`CO2`) = 1·0,8 = 0,8 mol; V = 19,83 L.
? Cho 36 g glucose phản ứng hoàn toàn với thuốc thử Tollens dư, khối lượng Ag là
= 43,2 g
- 21,6 g
- 32,4 g
- 86,4 g
> 0,2 mol glucose cho 0,4 mol Ag.
? Cho 27 g glucose tác dụng với nước bromine, thu được 23,52 g gluconic acid (M = 196). Hiệu suất phản ứng là
= 80%
- 75%
- 90%
- 60%
> n(glucose) = 27/180 = 0,15; n(gluconic acid) = 23,52/196 = 0,12; H = 80%.
? Hỗn hợp X gồm 0,1 mol glucose và 0,1 mol saccharose. Thủy phân hoàn toàn X, trung hòa acid rồi tráng bạc, khối lượng Ag tối đa là
= 64,8 g
- 43,2 g
- 21,6 g
- 86,4 g
> Tổng monosaccharide 0,1 + 0,2 = 0,3 mol cho 0,6 mol Ag.
? Từ 3,24 tấn cellulose (phản ứng với `HNO3` dư, hiệu suất 75%) thu được khối lượng cellulose trinitrate là
= 4,455 tấn
- 5,94 tấn
- 7,92 tấn
- 2,43 tấn
> 3,24·297/162·0,75 = 4,455 tấn.
? Đốt cháy hoàn toàn 0,1 mol hỗn hợp glucose và fructose cần bao nhiêu mol `O2`?
= 0,6
- 0,3
- 0,9
- 1,2
> `C6H12O6 + 6O2 -> 6CO2 + 6H2O`.
? Cho sơ đồ: cellulose → X → Y + `CO2`; Y + `CH3COOH` ⇌ Z + `H2O`. Z là
= ethyl acetate
- methyl acetate
- acetic acid
- ethyl formate
> X glucose, Y ethanol.
? Khi đốt cháy hoàn toàn một carbohydrate X thu được số mol `CO2` bằng số mol `H2O`. X có thể là
= glucose
- saccharose
- tinh bột
- maltose
> `C6H12O6` cho 6 `CO2` và 6 `H2O`.
?ds Lên men 1 kg gạo nếp chứa 80% tinh bột, hiệu suất chung 70%, D(ethanol) = 0,79 g/mL.
+ Khối lượng tinh bột là 800 g. > 1 000·0,8.
+ Khối lượng ethanol thu được khoảng 318 g. > 800·92/162·0,7 = 318,0.
+ Pha thành rượu 40° được khoảng 1 lít. > V = 402,6 mL ethanol; 402,6/0,4 = 1 006 mL.
- Khối lượng `CO2` sinh ra bằng khối lượng ethanol. > 88 so với 92 phần khối lượng.
?ds Bốn dung dịch X, Y, Z, T là glucose, fructose, saccharose, hồ tinh bột. X tạo màu xanh tím với iodine; Y và Z cho lớp bạc với Tollens; Y làm mất màu nước bromine.
+ X là hồ tinh bột. > Màu xanh tím.
+ Y là glucose. > Tráng bạc và làm mất màu bromine.
- Z là saccharose. > Z là fructose.
- T tráng bạc được. > T là saccharose, không tráng bạc.
?so Cho 500 mL dung dịch glucose phản ứng với thuốc thử Tollens dư thu được 10,8 g Ag. Nồng độ mol của glucose là bao nhiêu? | 0.1 | M
> n(Ag) = 0,1; n(glucose) = 0,05; C = 0,05/0,5 = 0,1 M.
?so Cần bao nhiêu gam glucose để điều chế 200 mL cồn 70° (D ethanol 0,8 g/mL), hiệu suất lên men 80%? (làm tròn đến hàng phần mười) | 273.9 | g
> m(ethanol) = 200·0,7·0,8 = 112 g; m(glucose) = 112·180/92/0,8 = 273,9 g.
?so Khối lượng phân tử trung bình của một loại cellulose là 2 430 000. Số mắt xích trung bình là bao nhiêu? | 15000 | mắt xích
> 2 430 000/162 = 15000.
?tl Hỗn hợp A gồm glucose và tinh bột nặng 52,2 g. Khuấy A trong nước lạnh, lọc lấy dung dịch rồi tráng bạc thu được 21,6 g Ag. Tính khối lượng từng chất. Thủy phân hoàn toàn A rồi lên men hết (H = 100%) thu được bao nhiêu lít `CO2` (đkc)?
> n(Ag) = 0,2; n(glucose) = 0,1 mol = 18 g; tinh bột 34,2 g. Mắt xích: 34,2/162 = 0,2111 mol. Tổng glucose 0,3111 mol; n(`CO2`) = 0,6222 mol; V = 15,42 L.
# nc | Vận dụng, nâng cao | Nâng cao | 25
? Cho m gam glucose lên men, khí sinh ra hấp thụ hết vào dung dịch `Ca(OH)2` thu được 20 g kết tủa và khối lượng dung dịch giảm 6,8 g. Hiệu suất lên men 90%. Giá trị của m là
= 30
- 27
- 24,3
- 33,3
> m(`CO2`) = 20 − 6,8 = 13,2 g, n = 0,3 mol; n(glucose) = 0,15/0,9 = 1/6 mol; m = 30 g.
? Đốt cháy hoàn toàn 8,64 g hỗn hợp glucose, saccharose, tinh bột cần 0,3 mol `O2`. Khối lượng `H2O` thu được là
= 5,04 g
- 5,40 g
- 3,60 g
- 6,48 g
> Coi hỗn hợp là C và `H2O`; n(C) = n(`O2`) = 0,3 mol = 3,6 g; m(`H2O`) = 8,64 − 3,6 = 5,04 g.
?ds Một nhà máy dùng 100 tấn sắn khô (70% tinh bột) mỗi ngày sản xuất ethanol, hiệu suất chung 80%.
+ Khối lượng ethanol mỗi ngày khoảng 31,8 tấn. > 70·92/162·0,8 = 31,8.
+ Khối lượng `CO2` từ lên men khoảng 30,4 tấn. > 70·88/162·0,8 = 30,4.
- Toàn bộ quá trình không phát thải gì cần xử lí. > Nước thải chứa nhiều chất hữu cơ cần xử lí.
+ Dùng ethanol sinh học thay một phần xăng giúp giảm phụ thuộc nhiên liệu hóa thạch. > Nguồn tái tạo.
?so Hỗn hợp glucose và saccharose nặng 70,2 g, thủy phân hoàn toàn rồi tráng bạc thu được 86,4 g Ag. Khối lượng saccharose trong hỗn hợp là bao nhiêu gam? | 34.2 | g
> x + 2y = 0,4; 180x + 342y = 70,2. Giải: 180(0,4 − 2y) + 342y = 70,2 ⇒ 18y = 1,8 ⇒ y = 0,1 mol; m = 34,2 g.
?tl Vì sao nên ăn gạo lứt và rau xanh thay một phần gạo trắng đối với người có nguy cơ tiểu đường? Giải thích dựa vào cấu tạo carbohydrate.
> Gạo lứt còn lớp cám giàu chất xơ (cellulose), rau xanh nhiều cellulose. Người không tiêu hóa cellulose nên không làm tăng đường huyết; chất xơ còn làm chậm quá trình thủy phân tinh bột và hấp thụ glucose, giúp đường huyết tăng chậm, tạo cảm giác no lâu.
""")
