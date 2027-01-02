from k9 import bai
B = bai(29, "Carbohydrate. Glucose và saccharose", "🍬", """
🍇 | Carbohydrate | Thành phần và công thức chung
🩸 | Glucose | Phản ứng tráng bạc, phản ứng lên men rượu
🍚 | Saccharose | Đường mía, phản ứng thủy phân
🥤 | Vai trò và cách dùng | Ăn bao nhiêu đường là đủ?
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm carbohydrate
: a) Carbohydrate là hợp chất hữu cơ chứa các nguyên tố [[C, H, O|C, H|C, H, N]] và thường có công thức chung là [[`C`ₙ`(H2O)`ₘ|`C`ₙ`H`₂ₙ|`(RCOO)3C3H5`]].
: b) Glucose có công thức phân tử [[`C6H12O6`|`C12H22O11`|`C2H6O`]], saccharose có công thức phân tử [[`C12H22O11`|`C6H12O6`|`C6H10O5`]].
: c) Các carbohydrate quan trọng khác là tinh bột và [[cellulose|chất béo|protein]].
! glucose, saccharose, tinh bột, cellulose đều là carbohydrate.
@ Hoạt động 2. Trạng thái tự nhiên và tính chất vật lí
: a) Glucose có nhiều trong [[quả chín, nhất là nho chín|dầu ăn|thịt cá]]. Trong máu người khỏe mạnh luôn có một lượng nhỏ glucose, khoảng [[0,1%|10%|1%]].
: b) Saccharose có nhiều trong [[mía, củ cải đường, thốt nốt|hạt gạo|sữa bò]].
: c) Cả hai đều là chất rắn, [[không màu|màu vàng|màu đen]], vị [[ngọt|chua|đắng]], [[tan tốt|không tan]] trong nước.
! saccharose ngọt hơn glucose.
@ Hoạt động 3. Tính chất hóa học của glucose
Cho dung dịch glucose vào ống nghiệm đựng dung dịch `AgNO3` trong ammonia (`NH3`), đặt ống nghiệm vào cốc nước nóng.
: a) Trên thành ống nghiệm xuất hiện lớp [[bạc sáng như gương|đồng đỏ gạch|muối trắng]].
: b) Phản ứng này gọi là phản ứng [[tráng bạc|trung hòa|xà phòng hóa]], dùng để nhận biết [[glucose|saccharose|cellulose]].
: c) Dưới tác dụng của men rượu ở 30 – 35 °C, glucose chuyển thành [[ethylic alcohol|acetic acid|chất béo]] và khí `CO2`.
! `C6H12O6 + Ag2O ->[NH3, t°] C6H12O7 + 2Ag`<br>`C6H12O6 ->[men rượu] 2C2H5OH + 2CO2`
@ Hoạt động 4. Tính chất hóa học của saccharose
: a) Cho saccharose vào dung dịch `AgNO3` trong `NH3`, đun nhẹ: [[không có hiện tượng gì|có lớp bạc bám vào ống|có khí thoát ra]].
: b) Đun nóng dung dịch saccharose với vài giọt `H2SO4` loãng, saccharose bị [[thủy phân|lên men|oxi hóa]] thành glucose và [[fructose|ethylic alcohol|tinh bột]].
: c) Dung dịch sau khi thủy phân (đã trung hòa acid) [[có|không có]] phản ứng tráng bạc.
! `C12H22O11 + H2O ->[acid, t°] C6H12O6` (glucose) `+ C6H12O6` (fructose). Phản ứng này còn xảy ra nhờ enzyme.
@@ II. Luyện tập
@ Bài 1. Glucose hay saccharose?
% Chỉ glucose | Chỉ saccharose | Cả hai
* Tan tốt trong nước :: Cả hai
* Tham gia phản ứng tráng bạc :: Chỉ glucose
* Bị thủy phân trong môi trường acid :: Chỉ saccharose
* Là thành phần chính của đường mía :: Chỉ saccharose
* Dùng pha dịch truyền cho người bệnh :: Chỉ glucose
* Cháy tạo `CO2` và `H2O` :: Cả hai
@ Bài 2. Tính toán nhanh
: a) Khối lượng phân tử của glucose là [[180 amu|342 amu|162 amu]].
: b) Khối lượng phân tử của saccharose là [[342 amu|180 amu|360 amu]].
: c) 18 g glucose tráng bạc hoàn toàn thu được [[21,6 g|10,8 g|43,2 g]] Ag.
@w Bài 3. Nhận biết ba chất lỏng
Có ba ống nghiệm mất nhãn đựng dung dịch: glucose, saccharose, acetic acid. Nêu cách nhận biết.
> Nhúng quỳ tím: dung dịch làm quỳ tím hóa đỏ là acetic acid.<br>Hai dung dịch còn lại cho tác dụng với dung dịch `AgNO3` trong `NH3`, đun nhẹ: có lớp bạc sáng bám trên thành ống là glucose, không có hiện tượng là saccharose.
@@ III. Vận dụng
@w Bài 4. Nước ngọt có ga
Một lon nước ngọt 330 mL chứa khoảng 35 g đường. Tổ chức Y tế Thế giới khuyên mỗi người dùng không quá 25 g đường bổ sung mỗi ngày để có sức khỏe tốt. Em có nhận xét gì? Uống nhiều nước ngọt có tác hại gì?
> Chỉ một lon đã vượt mức khuyên dùng 25 g (gấp 1,4 lần).<br>Uống nhiều nước ngọt dễ gây thừa cân, béo phì, sâu răng, tăng nguy cơ bệnh tiểu đường và tim mạch.<br>Nên uống nước lọc, ăn trái cây tươi thay cho nước ngọt.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Công thức phân tử của glucose là
= `C6H12O6`
- `C12H22O11`
- `C6H10O5`
- `C2H6O`
> Glucose là `C6H12O6`, khối lượng phân tử 180 amu.
? Công thức phân tử của saccharose là
= `C12H22O11`
- `C6H12O6`
- `C12H24O12`
- `C6H12O7`
> Saccharose là `C12H22O11`, khối lượng phân tử 342 amu.
? Carbohydrate là hợp chất hữu cơ có thành phần nguyên tố gồm
= C, H, O
- C, H
- C, H, O, N
- C, O
> Carbohydrate thường có công thức chung `C`ₙ`(H2O)`ₘ.
? Chất nào sau đây <b>không</b> phải carbohydrate?
= Glycerol
- Glucose
- Tinh bột
- Saccharose
> Glycerol `C3H5(OH)3` là alcohol, không phải carbohydrate.
? Loại quả nào khi chín chứa nhiều glucose nên glucose còn được gọi là “đường nho”?
= Quả nho
- Quả chanh
- Quả bơ
- Quả dừa
> Glucose có nhiều trong quả nho chín.
? Saccharose được sản xuất chủ yếu từ
= mía và củ cải đường
- gạo và ngô
- đậu nành và lạc
- bông và gỗ
> Ở nước ta đường saccharose được sản xuất chủ yếu từ mía.
? Phản ứng đặc trưng dùng để nhận biết glucose là
= phản ứng tráng bạc
- phản ứng cháy
- phản ứng xà phòng hóa
- phản ứng ester hóa
> Glucose phản ứng với dung dịch `AgNO3` trong `NH3` tạo lớp bạc sáng.
? Trong phản ứng tráng bạc của glucose, chất bám lên thành ống nghiệm là
= Ag
- `Ag2O`
- `AgNO3`
- AgCl
> `C6H12O6 + Ag2O ->[NH3, t°] C6H12O7 + 2Ag`.
? Lên men glucose bằng men rượu thu được
= ethylic alcohol và khí `CO2`
- acetic acid và khí `CO2`
- ethylic alcohol và khí `O2`
- saccharose và nước
> `C6H12O6 ->[men rượu, 30–35°C] 2C2H5OH + 2CO2`.
? Thủy phân saccharose trong môi trường acid, đun nóng thu được
= glucose và fructose
- glucose và ethylic alcohol
- chỉ có glucose
- tinh bột và nước
> `C12H22O11 + H2O ->[acid, t°] C6H12O6 + C6H12O6` (glucose và fructose).
? Chất được dùng để pha dịch truyền tĩnh mạch cho người bệnh yếu sức là
= glucose
- saccharose
- tinh bột
- cellulose
> Glucose được cơ thể hấp thu trực tiếp, cung cấp năng lượng nhanh.
? Tính chất vật lí chung của glucose và saccharose là
= chất rắn không màu, vị ngọt, tan tốt trong nước
- chất rắn màu vàng, vị ngọt, không tan trong nước
- chất lỏng không màu, vị ngọt, tan tốt trong nước
- chất rắn không màu, không vị, ít tan trong nước
> Cả hai đều là chất kết tinh, không màu, vị ngọt và dễ tan trong nước.
? Saccharose <b>không</b> có phản ứng nào sau đây?
= Phản ứng tráng bạc
- Phản ứng cháy
- Phản ứng thủy phân
- Phản ứng với nước khi có enzyme
> Saccharose không tráng bạc; chỉ sản phẩm thủy phân của nó mới tráng bạc.
? Bệnh nào liên quan trực tiếp tới lượng glucose trong máu cao kéo dài?
= Bệnh tiểu đường
- Bệnh còi xương
- Bệnh bướu cổ
- Bệnh quáng gà
> Người mắc bệnh tiểu đường có lượng glucose trong máu cao hơn bình thường trong thời gian dài.
? Cây xanh tạo ra glucose nhờ quá trình
= quang hợp
- hô hấp
- thoát hơi nước
- lên men
> `6CO2 + 6H2O ->[ánh sáng, diệp lục] C6H12O6 + 6O2`.
?ds Xét glucose.
+ Glucose cung cấp năng lượng trực tiếp cho tế bào. > Trong tế bào glucose bị oxi hóa thành `CO2`, `H2O` và tỏa năng lượng.
- Glucose ngọt hơn saccharose. > Ngược lại, saccharose ngọt hơn glucose.
+ Phản ứng tráng bạc của glucose được dùng để tráng gương, ruột phích. > Glucose không độc và cho lớp bạc đẹp.
- Glucose bị thủy phân tạo thành fructose. > Glucose là đường đơn, không bị thủy phân.
?ds Xét saccharose.
+ Đường phèn, đường cát, đường kính đều có thành phần chính là saccharose. > Chúng chỉ khác nhau ở cách kết tinh và độ tinh khiết.
- Saccharose làm đổi màu quỳ tím thành đỏ. > Dung dịch saccharose trung tính, không làm đổi màu quỳ tím.
+ Trong cơ thể, saccharose được thủy phân nhờ enzyme. > Nhờ vậy cơ thể hấp thu được glucose và fructose.
- Đun nóng saccharose khô ở nhiệt độ cao, saccharose không biến đổi. > Saccharose nóng chảy rồi chuyển thành chất màu nâu (caramel), cuối cùng bị cháy thành than.
?ds Bạn Nam làm thí nghiệm tráng bạc với glucose.
+ Ống nghiệm cần được rửa thật sạch trước khi làm. > Ống bẩn thì bạc không bám đều thành lớp sáng bóng.
- Cần đun sôi mạnh ống nghiệm trên ngọn lửa đèn cồn. > Chỉ cần ngâm trong nước nóng khoảng 60 – 70 °C.
+ Dung dịch `AgNO3` được pha trong ammonia. > Đó là thuốc thử dùng cho phản ứng tráng bạc.
- Thay glucose bằng saccharose thì kết quả không đổi. > Saccharose không tham gia phản ứng tráng bạc.
?tl Viết phương trình hóa học: a) phản ứng tráng bạc của glucose; b) lên men glucose thành ethylic alcohol; c) thủy phân saccharose.
> a) `C6H12O6 + Ag2O ->[NH3, t°] C6H12O7 + 2Ag`<br>b) `C6H12O6 ->[men rượu] 2C2H5OH + 2CO2`<br>c) `C12H22O11 + H2O ->[acid, t°] C6H12O6` (glucose) `+ C6H12O6` (fructose)
?tl Vì sao vận động viên khi thi đấu thường uống nước có pha glucose?
> Khi vận động, cơ bắp tiêu thụ nhiều năng lượng lấy từ glucose trong máu. Glucose hấp thu trực tiếp vào máu, không cần tiêu hóa nên bổ sung năng lượng nhanh. Nước uống còn bù lượng nước mất qua mồ hôi.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho 36 g glucose phản ứng hoàn toàn với lượng dư dung dịch `AgNO3` trong `NH3`. Khối lượng Ag thu được là
= 43,2 g
- 21,6 g
- 86,4 g
- 10,8 g
> n(glucose) = 0,2 mol; n(Ag) = 0,4 mol; m = 0,4 · 108 = 43,2 (g).
? Lên men 27 g glucose với hiệu suất 100%. Thể tích khí `CO2` thu được ở đkc là
= 7,437 L
- 3,7185 L
- 6,72 L
- 14,874 L
> n(glucose) = 0,15 mol; n(`CO2`) = 0,3 mol; V = 0,3 · 24,79 = 7,437 (L).
? Thuốc thử nào dùng để phân biệt dung dịch glucose và dung dịch saccharose?
= Dung dịch `AgNO3` trong `NH3`
- Quỳ tím
- Dung dịch NaCl
- Dung dịch iodine
> Chỉ glucose tạo lớp bạc sáng khi đun nhẹ.
? Khối lượng đường saccharose thu được từ 1 tấn mía chứa 13% saccharose với hiệu suất thu hồi 80% là
= 104 kg
- 130 kg
- 162,5 kg
- 80 kg
> 1 000 · 13% · 80% = 104 (kg).
? Phản ứng thủy phân saccharose là phản ứng của saccharose với
= nước
- oxygen
- acid
- base
> Acid chỉ là chất xúc tác. Chất tham gia phản ứng với saccharose là nước.
? Thủy phân hoàn toàn 34,2 g saccharose thu được khối lượng glucose là
= 18 g
- 36 g
- 34,2 g
- 9 g
> n(saccharose) = 34,2 : 342 = 0,1 (mol); thu được 0,1 mol glucose: 0,1 · 180 = 18 (g) và 18 g fructose.
? Nước ép mía để ngoài không khí một thời gian có mùi rượu, rồi có vị chua. Thứ tự các chất được tạo ra là
= glucose → ethylic alcohol → acetic acid
- acetic acid → ethylic alcohol → glucose
- ethylic alcohol → glucose → acetic acid
- glucose → acetic acid → ethylic alcohol
> Saccharose bị thủy phân thành glucose và fructose, lên men thành ethylic alcohol, sau đó lên men giấm thành acetic acid.
? Nồng độ glucose trong dịch truyền thường dùng là 5%. Khối lượng glucose có trong 500 g dịch truyền là
= 25 g
- 5 g
- 100 g
- 50 g
> 500 · 5% = 25 (g).
? Chất nào sau đây tham gia cả phản ứng tráng bạc và phản ứng lên men rượu?
= Glucose
- Saccharose
- Ethylic alcohol
- Acetic acid
> Hai phản ứng này đều là tính chất hóa học của glucose.
? Khi sản xuất đường từ mía, người ta cho vôi sữa `Ca(OH)2` vào nước mía nhằm
= loại bỏ acid hữu cơ và tạp chất, tránh saccharose bị thủy phân
- làm tăng vị ngọt và tạo màu vàng đẹp cho hạt đường thành phẩm
- chuyển saccharose thành glucose để dễ kết tinh hơn
- giúp nước mía lên men nhanh thành ethylic alcohol
> Nước mía có các acid hữu cơ. Trung hòa chúng giúp saccharose không bị thủy phân.
? Cách ăn uống nào sau đây hợp lí với người bình thường?
= Ăn trái cây tươi, hạn chế bánh kẹo và nước ngọt
- Uống nước ngọt thay cho nước lọc hằng ngày
- Bỏ hoàn toàn các thức ăn có chất đường bột
- Ăn nhiều bánh kẹo ngay trước khi đi ngủ
> Cơ thể vẫn cần đường bột nhưng nên hạn chế đường bổ sung trong bánh kẹo, nước ngọt.
? Đốt cháy hoàn toàn 0,1 mol glucose cần bao nhiêu mol `O2`?
= 0,6 mol
- 0,1 mol
- 1,2 mol
- 0,9 mol
> `C6H12O6 + 6O2 ->[t°] 6CO2 + 6H2O` nên n(`O2`) = 0,6 mol.
?ds Thủy phân 68,4 g saccharose, sau một thời gian thấy 75% saccharose đã phản ứng.
+ Số mol saccharose ban đầu là 0,2 mol. > 68,4 : 342 = 0,2 (mol).
- Số mol glucose tạo thành là 0,3 mol. > Có 0,2 · 75% = 0,15 (mol) saccharose phản ứng, tạo 0,15 mol glucose.
+ Khối lượng fructose tạo thành là 27 g. > 0,15 · 180 = 27 (g).
+ Khối lượng saccharose còn lại là 17,1 g. > 68,4 · 25% = 17,1 (g).
?ds Một nhà máy tráng ruột phích bằng dung dịch glucose, mỗi ruột phích cần 1,08 g Ag.
+ Số mol Ag cần cho một ruột phích là 0,01 mol. > 1,08 : 108 = 0,01 (mol).
- Mỗi ruột phích cần 1,8 g glucose nguyên chất theo lí thuyết. > n(glucose) = 0,005 mol; m = 0,9 g.
+ Để tráng 1 000 ruột phích cần 0,9 kg glucose theo lí thuyết. > 0,9 · 1 000 = 900 (g) = 0,9 kg.
- Có thể thay glucose bằng ethylic alcohol để tráng bạc. > Ethylic alcohol không tham gia phản ứng tráng bạc.
?so Cho dung dịch chứa m gam glucose tráng bạc hoàn toàn thu được 32,4 g Ag. Tính m. | 27 | g
> n(Ag) = 32,4 : 108 = 0,3 (mol); n(glucose) = 0,15 mol; m = 0,15 · 180 = 27 (g).
?so Lên men 360 g glucose thu được 147,2 g ethylic alcohol. Tính hiệu suất phản ứng. | 80 | %
> Theo lí thuyết: 2 mol glucose tạo 4 mol ethylic alcohol, m = 184 g. Hiệu suất = 147,2 : 184 · 100% = 80%.
?so Hòa tan 40 g đường vào 160 g nước. Tính nồng độ phần trăm của dung dịch. | 20 | %
> 40 : (40 + 160) · 100% = 20%.
?so Đốt cháy hoàn toàn 17,1 g saccharose thu được bao nhiêu mol `CO2`? | 0.6 | mol
> n(saccharose) = 0,05 mol, mỗi phân tử có 12 C nên n(`CO2`) = 0,05 · 12 = 0,6 (mol).
?tl Viết phương trình hóa học theo sơ đồ: saccharose → glucose → ethylic alcohol → acetic acid → calcium acetate.
> `C12H22O11 + H2O ->[acid, t°] C6H12O6 + C6H12O6`<br>`C6H12O6 ->[men rượu] 2C2H5OH + 2CO2`<br>`C2H5OH + O2 ->[men giấm] CH3COOH + H2O`<br>`2CH3COOH + CaCO3 -> (CH3COO)2Ca + CO2 + H2O`
?tl Khi làm siro dâu, người ta ngâm dâu với nhiều đường. Vì sao đường giúp bảo quản dâu lâu hỏng?
> Dung dịch đường đặc có nồng độ cao hơn trong tế bào vi sinh vật, làm nước từ tế bào vi sinh vật đi ra ngoài. Vi sinh vật bị mất nước nên không phát triển được, vì thế dâu lâu hỏng.
# nc | Bài tập vận dụng | Nâng cao | 35
? Thủy phân hoàn toàn 17,1 g saccharose, trung hòa acid rồi cho toàn bộ sản phẩm tráng bạc. Biết fructose trong điều kiện này cũng tráng bạc như glucose. Khối lượng Ag thu được là
= 21,6 g
- 10,8 g
- 43,2 g
- 5,4 g
> n(saccharose) = 0,05 mol tạo 0,05 mol glucose và 0,05 mol fructose, tổng 0,1 mol; n(Ag) = 0,2 mol; m = 21,6 g.
? Lượng glucose trong máu của một người lúc đói là 7,8 mmol/L. Biết mức bình thường lúc đói khoảng 3,9 – 5,6 mmol/L. Nhận định đúng là
= chỉ số này cao hơn bình thường, người đó cần đi khám
- chỉ số này thấp hơn bình thường, nên uống nước đường
- chỉ số này bình thường, không cần lưu ý
- chỉ số này cho thấy người đó thiếu máu
> 7,8 > 5,6 nên đường huyết cao, có nguy cơ mắc bệnh tiểu đường. Cần đi khám để được xác định.
? Dẫn toàn bộ `CO2` sinh ra khi lên men m gam glucose (hiệu suất 90%) vào nước vôi trong dư thu được 36 g kết tủa. Giá trị của m là
= 36
- 32,4
- 40
- 18
> n(`CO2`) = 36 : 100 = 0,36 (mol); n(glucose) phản ứng = 0,18 mol, m = 32,4 g; thực tế 32,4 : 90% = 36 (g).
? Hỗn hợp X gồm glucose và saccharose. Cho 52,2 g X tráng bạc thu được 21,6 g Ag. Phần trăm khối lượng saccharose trong X là
= 65,5%
- 34,5%
- 50,0%
- 31,0%
> n(Ag) = 0,2 mol; n(glucose) = 0,1 mol, m = 18 g; m(saccharose) = 34,2 g; 34,2 : 52,2 · 100% ≈ 65,5%.
?ds Cây xanh quang hợp theo phương trình `6CO2 + 6H2O -> C6H12O6 + 6O2`. Một cây trong một ngày tạo ra 90 g glucose.
+ Số mol glucose tạo ra là 0,5 mol. > 90 : 180 = 0,5 (mol).
+ Khối lượng `CO2` cây hấp thụ là 132 g. > n = 3 mol; m = 3 · 44 = 132 (g).
- Thể tích `O2` tạo ra ở đkc là 67,2 L. > V = 3 · 24,79 = 74,37 (L).
- Toàn bộ glucose tạo ra được cây giữ nguyên ở dạng glucose. > Phần lớn được chuyển thành tinh bột, cellulose, saccharose hoặc dùng cho hô hấp.
?so Từ 1 tấn nước mía chứa 15% saccharose có thể thu được bao nhiêu kg saccharose, biết hiệu suất 92%? | 138 | kg
> 1 000 · 15% = 150 (kg); 150 · 92% = 138 (kg).
?tl Lên men m kg glucose chứa 10% tạp chất với hiệu suất 80%, thu được 46 lít rượu 40°. Biết D(`C2H5OH`) = 0,8 g/mL. Tính m.
> V(`C2H5OH`) = 46 · 40% = 18,4 (lít); m(`C2H5OH`) = 18,4 · 0,8 = 14,72 (kg).<br>m(glucose) lí thuyết = 14,72 · 180 : 92 = 28,8 (kg).<br>m(glucose) thực tế = 28,8 : 80% = 36 (kg).<br>m = 36 : 90% = 40 (kg).
?tl Em hãy điều tra lượng đường ghi trên nhãn của ba loại đồ uống đóng chai, so sánh với mức khuyên dùng 25 g/ngày và rút ra nhận xét.
> Cách làm: đọc mục “Thông tin dinh dưỡng”, lấy lượng đường trong 100 mL nhân với thể tích chai rồi chia cho 100.<br>Ví dụ: trà xanh có đường 8 g/100 mL, chai 450 mL có 36 g; nước ngọt có ga 10,6 g/100 mL, lon 330 mL có khoảng 35 g; sữa đậu nành 6 g/100 mL, hộp 200 mL có 12 g.<br>Nhận xét: hai loại đầu đã vượt mức 25 g chỉ với một chai. Nên chọn loại ít đường hoặc uống nước lọc.
?tl Hai mẫu mật ong, một mẫu nguyên chất, một mẫu pha nhiều nước đường mía. Bạn An cho rằng chỉ cần phản ứng tráng bạc là phân biệt được. Em có đồng ý không? Vì sao?
> Chưa chính xác. Mật ong chứa nhiều glucose và fructose nên mẫu nguyên chất cho phản ứng tráng bạc. Mẫu pha đường mía vẫn còn mật ong nên vẫn tráng bạc, chỉ tạo ít bạc hơn với cùng khối lượng mẫu.<br>Vì vậy phải làm định lượng: lấy cùng khối lượng mỗi mẫu, cho phản ứng hoàn toàn rồi so sánh khối lượng bạc; hoặc gửi mẫu đi phân tích.
""")
