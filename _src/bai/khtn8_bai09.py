# KHTN 8 (KNTT) - Bai 9
from khtn8_lib import *
def _ph(w=520):
    ms = ["#dc2626", "#ea580c", "#f97316", "#fb923c", "#fbbf24", "#facc15", "#a3e635", "#22c55e", "#14b8a6", "#06b6d4", "#0ea5e9", "#2563eb", "#4f46e5", "#6d28d9", "#581c87"]
    g = "".join(hcn(10 + 34 * i, 34, 34, 30, m, "#ffffff", dw=1) + chu(27 + 34 * i, 54, str(i), "#ffffff" if i not in (4, 5, 6) else M, 14) for i, m in enumerate(ms))
    return svg(530, 92, g + ten(240, 80, 20, 80, "#dc2626") + ten(290, 80, 512, 80, "#581c87") + chu(265, 85, "7", s=14) + chu(20, 24, "pH nhỏ", s=13, a="start") + chu(510, 24, "pH lớn", s=13, a="end"), w)
META, KEY, PHIEU, BAI_TAP = doc(9, r"""
TEN Base. Thang pH | 🧼
IC 🧼 | Base | Kim loại liên kết với nhóm OH, tạo ion OH⁻
IC 🔄 | Phản ứng trung hòa | Acid + base tạo muối và nước
IC 📏 | Thang pH | Từ 0 đến 14, cho biết tính acid, base
PHAN I. Hình thành kiến thức
@ kn | Hoạt động 1. Khái niệm base
de: Xét các chất NaOH, KOH, Ca(OH)₂, Ba(OH)₂, Cu(OH)₂.
a) Phân tử các chất này gồm nguyên tử [[kim loại|phi kim]] liên kết với nhóm [[hydroxide (OH)|sulfate (SO₄)|chloride (Cl)]].
b) Khi tan trong nước, base tạo ra ion [[OH⁻|H⁺|O²⁻]].
c) Base tan trong nước gọi là [[kiềm|muối|acid]], ví dụ NaOH, KOH, Ba(OH)₂.
d) Base không tan là [[Cu(OH)₂|KOH|NaOH]].
@ ten | Hoạt động 2. Gọi tên base
de: Tên base = tên kim loại (kèm hóa trị nếu kim loại có nhiều hóa trị) + hydroxide.
= NaOH => Sodium hydroxide
= Ca(OH)₂ => Calcium hydroxide
= Fe(OH)₃ => Iron(III) hydroxide
= Fe(OH)₂ => Iron(II) hydroxide
= Al(OH)₃ => Aluminium hydroxide
@ tc | Hoạt động 3. Tính chất hóa học
de: Thí nghiệm: nhỏ vài giọt phenolphthalein vào dung dịch NaOH rồi nhỏ từ từ dung dịch HCl.
a) Dung dịch kiềm làm quỳ tím chuyển sang màu [[xanh|đỏ|vàng]], làm phenolphthalein không màu chuyển sang [[hồng|xanh|nâu]].
b) Khi nhỏ HCl đến đủ, màu hồng [[mất đi|đậm hơn]] vì NaOH đã [[phản ứng hết|bay hơi hết]].
c) Phương trình: NaOH + HCl → [[NaCl|NaClO|Na]] + H₂O.
d) Phản ứng giữa acid và base tạo thành muối và nước gọi là phản ứng [[trung hòa|phân hủy|cháy]].
e) Base không tan cũng tác dụng với acid: Cu(OH)₂ + 2HCl → CuCl₂ + [[2|1|3]] H₂O.
@ ph | Hoạt động 4. Thang pH
de: Quan sát thang pH.{{ph}}
a) pH [[nhỏ hơn 7|bằng 7|lớn hơn 7]]: môi trường acid. pH càng nhỏ, độ acid càng [[cao|thấp]].
b) pH bằng 7: môi trường [[trung tính|acid|base]], ví dụ [[nước cất|nước chanh|nước xà phòng]].
c) pH [[lớn hơn 7|nhỏ hơn 7|bằng 7]]: môi trường base.
d) Để xác định gần đúng pH, ta dùng giấy [[chỉ thị màu|lọc|than]]; đo chính xác hơn bằng [[máy đo pH|nhiệt kế|cân]].
PHAN II. Luyện tập
@ b1 | Bài 1. Phân loại theo pH
de: Cho pH gần đúng của một số dung dịch.
= Dịch vị dạ dày, pH 2 => Acid
= Nước xà phòng, pH 9,5 => Base
= Nước mưa bình thường, pH 5,6 => Acid
= Nước tinh khiết, pH 7 => Trung tính
= Nước vôi trong, pH 12 => Base
= Giấm ăn, pH 3 => Acid
@ b2 | Bài 2. Tính toán trung hòa
de: Trung hòa 200 mL dung dịch NaOH 1 mol/L bằng dung dịch H₂SO₄ 0,5 mol/L.
a) Phương trình: [[2|1|3]] NaOH + H₂SO₄ → Na₂SO₄ + 2H₂O.
b) n(NaOH) = [[0,2|0,1|200]] mol.
c) n(H₂SO₄) = [[0,1|0,2|0,4]] mol.
d) Thể tích dung dịch H₂SO₄ là 0,1 : 0,5 = [[0,2|0,05|0,5]] L.
@ b3 | Bài 3. Nhận biết
de: Có ba lọ mất nhãn đựng dung dịch HCl, NaOH, NaCl. Trình bày cách nhận biết bằng quỳ tím.
mau: Lấy mỗi lọ một ít ra ống nghiệm làm mẫu thử, đánh số. Nhúng giấy quỳ tím vào từng mẫu.
mau: Quỳ tím hóa đỏ: HCl. Quỳ tím hóa xanh: NaOH. Quỳ tím không đổi màu: NaCl.
PHAN III. Vận dụng
@ vd | Bài 4. Đất chua
de: Cây lúa phát triển tốt ở pH khoảng 5,5–6,5. Ruộng nhà bác Ba có pH = 4,2. Bác nên làm gì? Giải thích và nêu lưu ý an toàn.
mau: Đất có pH 4,2 là đất chua (acid). Bác nên bón vôi bột (CaO, Ca(OH)₂) để trung hòa bớt acid, làm pH tăng lên. Đo lại pH sau khi bón.
mau: Lưu ý: đeo găng, khẩu trang, kính, đứng xuôi chiều gió; không bón vôi cùng lúc với phân đạm ammonium vì mất đạm; không bón quá nhiều.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Base là hợp chất trong phân tử có
+ nguyên tử kim loại liên kết với nhóm hydroxide
- nguyên tử hydrogen liên kết với gốc acid
- hai nguyên tố trong đó có oxygen
- kim loại liên kết với gốc acid
> Ví dụ NaOH, Ca(OH)₂.
? Khi tan trong nước, base tạo ra ion
+ OH⁻
- H⁺
- Cl⁻
- SO₄²⁻
> Ion OH⁻ gây ra tính chất chung của kiềm.
? Chất nào là kiềm?
+ KOH
- Cu(OH)₂
- Fe(OH)₃
- Mg(OH)₂
> KOH tan tốt trong nước.
? Dung dịch NaOH làm quỳ tím
+ hóa xanh
- hóa đỏ
- mất màu
- không đổi màu
> Dung dịch kiềm làm quỳ tím hóa xanh.
? Phenolphthalein trong dung dịch kiềm có màu
+ hồng
- xanh
- vàng
- không màu
> Trong môi trường acid và trung tính, phenolphthalein không màu.
? Công thức của calcium hydroxide là
+ Ca(OH)₂
- CaOH
- CaO
- CaCO₃
> Ca hóa trị II liên kết với 2 nhóm OH.
? Phản ứng trung hòa là phản ứng giữa
+ acid và base
- acid và kim loại
- base và muối
- oxide và nước
> Sản phẩm là muối và nước.
? Sản phẩm của phản ứng KOH + HCl là
+ KCl và H₂O
- K và H₂O
- KCl và H₂
- KClO và H₂
> KOH + HCl → KCl + H₂O.
? Dung dịch có pH = 3 là dung dịch
+ acid
- base
- trung tính
- muối ăn
> pH nhỏ hơn 7.
? Dung dịch nào có tính base mạnh nhất?
+ pH = 13
- pH = 9
- pH = 7
- pH = 2
> pH càng lớn, tính base càng mạnh.
? Nước cất có pH bằng
+ 7
- 0
- 14
- 5
> Nước tinh khiết trung tính.
? Tên của Fe(OH)₂ là
+ iron(II) hydroxide
- iron(III) hydroxide
- iron oxide
- iron hydroxide(III)
> Fe có hóa trị II.
? Ứng dụng của NaOH là
+ sản xuất xà phòng, chất tẩy rửa, giấy
- làm gia vị cho thức ăn
- làm dịch truyền cho bệnh nhân
- làm nhiên liệu
> NaOH còn gọi là xút ăn da, ăn mòn mạnh.
? Chất thường dùng để khử chua đất trồng là
+ vôi (CaO, Ca(OH)₂)
- giấm ăn
- muối ăn
- phân đạm ammonium
> Vôi là chất có tính base, trung hòa acid trong đất.
? Khi bị kiến đốt (có formic acid), bôi chất nào giúp giảm đau?
+ Nước xà phòng hoặc kem đánh răng
- Giấm
- Nước chanh
- HCl
> Chất có tính base nhẹ trung hòa acid.
? pH của máu người bình thường khoảng
+ 7,35–7,45
- 1,5–2,0
- 5,0–5,5
- 9,0–9,5
> Máu hơi có tính base.
T Nhỏ từ từ dung dịch HCl vào dung dịch NaOH có sẵn phenolphthalein.
+ Ban đầu dung dịch có màu hồng. | NaOH làm phenolphthalein hóa hồng.
- Màu hồng đậm dần khi thêm HCl. | Màu nhạt dần rồi mất.
+ Dung dịch thu được có chứa NaCl. | NaOH + HCl → NaCl + H₂O.
+ pH của dung dịch giảm dần. | NaOH bị trung hòa dần.
T Xét bảng pH: nước chanh 2,4; sữa 6,6; nước biển 8,1; thuốc tẩy 12,5.
+ Nước chanh có tính acid mạnh nhất. | pH nhỏ nhất.
- Sữa có tính base. | pH 6,6 nhỏ hơn 7 nên hơi acid.
+ Nước biển có tính base yếu. | pH lớn hơn 7 một chút.
- Thuốc tẩy làm quỳ tím hóa đỏ. | pH 12,5 làm quỳ hóa xanh.
T Xét tính chất của base.
+ Mọi base trong chương trình lớp 8 đều tác dụng với acid. | Tạo muối và nước.
- Mọi base đều tan trong nước. | Cu(OH)₂, Fe(OH)₃… không tan.
+ Dung dịch kiềm đặc gây bỏng da. | Cần đeo găng, kính.
- Cu(OH)₂ làm quỳ tím hóa xanh. | Cu(OH)₂ không tan nên không làm đổi màu quỳ.
E Base là gì? Phân loại và cho ví dụ.
> Base là hợp chất trong phân tử có nguyên tử kim loại liên kết với nhóm hydroxide. Khi tan trong nước, base tạo ra ion OH⁻.
> Base tan (kiềm): NaOH, KOH, Ba(OH)₂, Ca(OH)₂ (ít tan). Base không tan: Cu(OH)₂, Mg(OH)₂, Fe(OH)₃.
E Viết phương trình: a) Ca(OH)₂ + HCl; b) Fe(OH)₃ + H₂SO₄; c) Mg(OH)₂ + HNO₃.
> a) Ca(OH)₂ + 2HCl → CaCl₂ + 2H₂O.
> b) 2Fe(OH)₃ + 3H₂SO₄ → Fe₂(SO₄)₃ + 6H₂O.
> c) Mg(OH)₂ + 2HNO₃ → Mg(NO₃)₂ + 2H₂O.
E Thang pH dùng để làm gì? Nêu ý nghĩa của pH đối với cơ thể và cây trồng.
> Thang pH (thường từ 0 đến 14) cho biết độ acid hay base của dung dịch.
> Cơ thể: máu có pH 7,35–7,45, lệch nhiều gây nguy hiểm; dịch vị pH 1,5–3 để tiêu hóa. Cây trồng: mỗi loại cây thích hợp một khoảng pH của đất.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Trung hòa 100 mL dung dịch HCl 2 mol/L cần thể tích dung dịch NaOH 0,5 mol/L là
+ 400 mL
- 100 mL
- 200 mL
- 50 mL
> n = 0,2 (mol); V = 0,2 : 0,5 = 0,4 (L).
? Dung dịch HCl 0,1 mol/L có pH = 1, dung dịch CH₃COOH 0,1 mol/L có pH khoảng 3. Kết luận đúng là
+ dung dịch HCl có độ acid cao hơn
- dung dịch CH₃COOH có độ acid cao hơn
- hai dung dịch có độ acid bằng nhau
- cả hai dung dịch là môi trường base
> pH càng nhỏ thì độ acid càng cao.
? Để pH của dung dịch NaOH giảm, ta có thể
+ thêm nước cất
- thêm NaOH rắn
- cô cạn bớt nước
- thêm KOH
> Pha loãng làm nồng độ OH⁻ giảm, pH giảm dần về gần 7.
? Cho 9,8 g Cu(OH)₂ (M = 98) tác dụng hết với HCl. Khối lượng CuCl₂ (M = 135) là
+ 13,5 g
- 27 g
- 9,8 g
- 6,75 g
> n = 0,1 (mol); m = 13,5 (g).
? Nước thải nhà máy có pH = 3,5, phải xử lí về pH khoảng 7 trước khi xả. Hóa chất rẻ, phù hợp là
+ vôi tôi Ca(OH)₂
- giấm
- muối ăn
- H₂SO₄
> Ca(OH)₂ có tính base, trung hòa acid.
? Hoa cẩm tú cầu có màu thay đổi theo pH của đất. Ở đất chua hoa màu xanh, đất kiềm hoa màu hồng. Muốn hoa hồng, nên bón thêm
+ vôi
- giấm
- phèn chua
- bã chanh
> Vôi làm tăng pH của đất.
? Nhỏ dung dịch HCl vào ống nghiệm chứa Mg(OH)₂ màu trắng, không tan trong nước. Hiện tượng quan sát được là
+ chất rắn tan dần, thu được dung dịch không màu
- chất rắn chuyển sang màu đen
- có khí thoát ra rất mạnh
- không có hiện tượng gì
> Mg(OH)₂ + 2HCl → MgCl₂ + 2H₂O.
? Một mẫu nước có pH = 5 và một mẫu có pH = 9. Trộn hai mẫu, pH của hỗn hợp
+ nằm trong khoảng từ 5 đến 9
- chắc chắn bằng 14
- nhỏ hơn 5
- lớn hơn 9
> Acid và base trung hòa bớt nhau.
? Vì sao sau khi ăn nên chờ khoảng 30 phút mới đánh răng nếu vừa uống nước chanh?
+ Acid làm men răng mềm tạm thời, chải ngay dễ mòn
- Kem đánh răng không tác dụng với acid
- Nước chanh làm răng trắng hơn
- Nước chanh có tính base
> Nên súc miệng bằng nước lọc trước.
T Có ba cốc: A chứa 50 mL HCl 1 mol/L; B chứa 50 mL NaOH 1 mol/L; C chứa nước cất.
+ Đổ A vào B thu được dung dịch trung tính. | Số mol bằng nhau 0,05 mol, tỉ lệ 1 : 1.
- Đổ C vào A thì pH giảm. | Pha loãng acid làm pH tăng.
+ B làm phenolphthalein hóa hồng. | NaOH là kiềm.
- Khối lượng NaCl khi đổ A vào B là 5,85 g (M = 58,5). | 0,05 · 58,5 = 2,925 g.
T Một học sinh dùng nước bắp cải tím làm chất chỉ thị: trong giấm màu đỏ hồng, trong nước cất màu tím, trong nước xà phòng màu xanh.
+ Dung dịch làm nước bắp cải hóa đỏ hồng có pH nhỏ hơn 7. | Giống giấm.
+ Nước vôi trong sẽ làm nước bắp cải có màu xanh hoặc xanh vàng. | Nước vôi có tính base.
- Nước chanh làm nước bắp cải hóa xanh. | Nước chanh có tính acid, cho màu đỏ hồng.
- Dùng nước bắp cải đo được pH chính xác đến 0,01. | Chỉ ước lượng, muốn chính xác dùng máy đo.
S Cần bao nhiêu gam NaOH (M = 40) để trung hòa hết 300 mL dung dịch HCl 0,5 mol/L?
= 6 | g | 0.3*0.5*40
> n = 0,15 (mol); m = 0,15 · 40 = 6 (g).
S Trung hòa 50 mL dung dịch Ca(OH)₂ 0,02 mol/L cần bao nhiêu mililít dung dịch HCl 0,04 mol/L?
= 50 | mL | 0.05*0.02*2/0.04*1000
> n(Ca(OH)₂) = 0,001 (mol); n(HCl) = 0,002 (mol); V = 0,002 : 0,04 = 0,05 (L) = 50 (mL).
E Trung hòa hết 200 g dung dịch NaOH 8% (M = 40) bằng dung dịch H₂SO₄ 1 mol/L. Tính thể tích dung dịch H₂SO₄ cần dùng và khối lượng Na₂SO₄ (M = 142) thu được.
> m(NaOH) = 200 · 8 : 100 = 16 (g); n(NaOH) = 16 : 40 = 0,4 (mol).
> 2NaOH + H₂SO₄ → Na₂SO₄ + 2H₂O. n(H₂SO₄) = 0,2 (mol); V = 0,2 : 1 = 0,2 (L).
> n(Na₂SO₄) = 0,2 (mol); m = 0,2 · 142 = 28,4 (g).
E Hướng dẫn cách tự làm giấy chỉ thị từ bắp cải tím tại nhà.
> Cắt nhỏ bắp cải tím, đun với ít nước 5–10 phút, lọc lấy nước tím.
> Ngâm giấy lọc hoặc giấy thấm vào nước này, phơi khô trong bóng râm, cắt thành dải, cất trong lọ kín.
> Nhúng vào giấm, nước cất, nước xà phòng để lập bảng màu mẫu rồi so sánh với dung dịch cần thử.
E Nước hồ bơi cần giữ pH từ 7,2 đến 7,8. Điều gì xảy ra nếu pH quá thấp hoặc quá cao? Nêu cách điều chỉnh.
> pH quá thấp: cay mắt, hại da, ăn mòn kim loại, gạch. pH quá cao: khô da, chất khử trùng kém tác dụng, nước đục.
> pH thấp: thêm chất có tính base như Na₂CO₃. pH cao: thêm lượng nhỏ acid như HCl loãng. Thêm từng ít một, cho nước tuần hoàn rồi đo lại.
""", hinh=dict(ph=_ph()))
