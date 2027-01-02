from thpt import bai
B = bai("hoa12", 12, "Đại cương về polymer", "⛓️", """
🏷️ | Khái niệm, danh pháp | Monomer, mắt xích, hệ số trùng hợp
🧱 | Tính chất vật lí | Nhiệt dẻo, nhiệt rắn, kí hiệu tái chế
🧪 | Tính chất hóa học | Cắt mạch, tăng mạch, giữ nguyên mạch
⚗️ | Tổng hợp polymer | Trùng hợp và trùng ngưng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm và danh pháp
: a) Polymer là hợp chất có phân tử khối [[lớn|nhỏ]], tạo thành từ nhiều đơn vị nhỏ gọi là [[mắt xích|monomer|nguyên tử]] liên kết với nhau.
: b) Các phân tử nhỏ phản ứng với nhau tạo nên polymer gọi là [[monomer|mắt xích|xúc tác]].
: c) Trong (–CH₂–CH₂–)ₙ, n gọi là [[hệ số trùng hợp|hệ số cân bằng|phân tử khối]], tên polymer là [[polyethylene|polypropylene|polystyrene]].
{{bang('Monomer|Polymer|Kí hiệu;;CH₂=CH₂|polyethylene|PE;;CH₂=CH–CH₃|polypropylene|PP;;CH₂=CHCl|poly(vinyl chloride)|PVC;;CH₂=CH–C₆H₅|polystyrene|PS;;CH₂=C(CH₃)COOCH₃|poly(methyl methacrylate)|PMMA')}}
! tên monomer gồm hai từ trở lên thì đặt trong ngoặc đơn sau "poly".
@ Hoạt động 2. Tính chất vật lí
: a) Hầu hết polymer là chất [[rắn|lỏng|khí]], [[không bay hơi|dễ bay hơi]], không tan trong nước.
: b) Polymer khi đun nóng thì nóng chảy, để nguội đóng rắn lại gọi là polymer [[nhiệt dẻo|nhiệt rắn]]. Polymer không nóng chảy mà bị phân hủy khi đun nóng gọi là polymer [[nhiệt rắn|nhiệt dẻo]].
% Tính dẻo | Tính đàn hồi | Kéo được thành sợi
* PE, PP :: Tính dẻo
* Polyisoprene, polybuta-1,3-diene :: Tính đàn hồi
* Capron, nylon-6,6 :: Kéo được thành sợi
@ Hoạt động 3. Tính chất hóa học
% Cắt mạch | Tăng mạch | Giữ nguyên mạch
* Nhiệt phân polystyrene thành styrene :: Cắt mạch
* Thủy phân capron trong môi trường acid :: Cắt mạch
* Lưu hóa cao su bằng sulfur :: Tăng mạch
* Poly(vinyl acetate) tác dụng với NaOH tạo poly(vinyl alcohol) :: Giữ nguyên mạch
@ Hoạt động 4. Phương pháp tổng hợp
: a) Trùng hợp là quá trình kết hợp nhiều phân tử nhỏ giống nhau hoặc tương tự nhau thành phân tử lớn. Monomer thường có [[liên kết đôi|nhóm –OH|liên kết ion]] hoặc vòng [[kém bền|rất bền]].
: b) Trùng ngưng là quá trình kết hợp nhiều phân tử nhỏ thành phân tử lớn, đồng thời [[giải phóng|hấp thụ]] phân tử nhỏ khác, thường là [[nước|hydrogen|oxygen]]. Monomer phải có ít nhất [[hai|một]] nhóm chức có khả năng phản ứng.
@@ II. Luyện tập
@w Bài 1. Viết phương trình
Viết phương trình tổng hợp: a) PVC từ vinyl chloride; b) PS từ styrene; c) capron từ 6-aminohexanoic acid. Cho biết loại phản ứng.
> a) n`CH2=CHCl` → (–CH₂–CHCl–)ₙ, trùng hợp.<br>b) n`C6H5CH=CH2` → (–CH(C₆H₅)–CH₂–)ₙ, trùng hợp.<br>c) n`H2N[CH2]5COOH` → (–NH–[CH₂]₅–CO–)ₙ + n`H2O`, trùng ngưng.
@w Bài 2. Tính hệ số trùng hợp
Một loại PE có phân tử khối trung bình 420 000. Tính số mắt xích trung bình.
> n = 420 000/28 = 15 000.
@@ III. Vận dụng
@w Bài 3. Hộp xốp
Có nên dùng hộp xốp (polystyrene) để đựng thức ăn nóng hoặc hâm trong lò vi sóng không? Vì sao?
> Không nên. Ở nhiệt độ cao polystyrene có thể bị phân hủy một phần, giải phóng styrene là chất độc thôi nhiễm vào thức ăn. Nên dùng hộp thủy tinh, sứ hoặc PP (kí hiệu số 5) có ghi dùng được trong lò vi sóng.
@w Bài 4. Đọc kí hiệu tái chế
Em hãy tìm ở nhà ba đồ nhựa có kí hiệu tam giác đánh số và cho biết chúng làm từ polymer nào.
> Số 1: PET (chai nước); số 2: HDPE (can, chai sữa); số 3: PVC (ống nước); số 4: LDPE (túi, màng bọc); số 5: PP (hộp thực phẩm); số 6: PS (cốc, hộp xốp).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Các phân tử nhỏ phản ứng với nhau để tạo nên polymer được gọi là
= monomer
- mắt xích
- polypeptide
- oligomer
> Mắt xích là đơn vị lặp lại trong mạch polymer.
? Trùng hợp ethylene thu được
= polyethylene
- polypropylene
- poly(vinyl chloride)
- polystyrene
> n`CH2=CH2` → (–CH₂–CH₂–)ₙ.
? Polymer có chứa nguyên tố chlorine là
= PVC
- PE
- PP
- PS
> Điều chế từ `CH2=CHCl`.
? Monomer dùng để điều chế polystyrene là
= `C6H5CH=CH2`
- `CH2=CHCl`
- `CH2=CHCH3`
- `CH2=CHCN`
> Styrene.
? Chất nào có thể tham gia phản ứng trùng hợp?
= Propylene
- Ethane
- Ethanol
- Acetic acid
> Có liên kết đôi C=C.
? Chất nào tham gia phản ứng trùng ngưng tạo polymer?
= 6-aminohexanoic acid
- Ethylene
- Propane
- Styrene
> Có hai nhóm chức –`NH2` và –COOH.
? Phản ứng trùng ngưng khác trùng hợp ở chỗ có
= giải phóng phân tử nhỏ như nước
- tạo thành polymer
- nhiều phân tử monomer tham gia
- cần đun nóng
> Dấu hiệu nhận ra phản ứng trùng ngưng.
? Tính chất vật lí chung của hầu hết polymer là
= chất rắn, không bay hơi, không tan trong nước
- chất lỏng, dễ bay hơi
- chất khí, không màu
- chất rắn, tan tốt trong nước
> Do phân tử khối rất lớn.
? Polymer có tính đàn hồi là
= polyisoprene
- polyethylene
- polystyrene
- nylon-6,6
> Là thành phần của cao su.
? Polymer nhiệt dẻo là polymer
= nóng chảy khi đun nóng, đóng rắn khi để nguội
- bị phân hủy khi đun nóng, không nóng chảy
- không bị biến đổi ở mọi nhiệt độ
- tan trong nước nóng
> Nhờ vậy tái chế được.
? Đun nóng cao su với sulfur là phản ứng
= tăng mạch polymer
- cắt mạch polymer
- giữ nguyên mạch polymer
- trùng ngưng
> Tạo cầu nối disulfide giữa các mạch.
? Nhiệt phân polystyrene thu được styrene là phản ứng
= cắt mạch polymer
- tăng mạch polymer
- giữ nguyên mạch polymer
- trùng hợp
> Còn gọi là phản ứng depolymer hóa.
? Tên của polymer (–CH₂–CH(CH₃)–)ₙ là
= polypropylene
- polyethylene
- polyisoprene
- polystyrene
> Từ monomer `CH2=CHCH3`.
? Chất nào <b>không</b> phải là polymer?
= Saccharose
- Cellulose
- Protein
- Tinh bột
> Saccharose là disaccharide, phân tử khối 342.
?ds Xét khái niệm polymer.
+ Polymer có phân tử khối lớn. > Gồm nhiều mắt xích.
+ Tinh bột, cellulose, protein là polymer thiên nhiên. > Có sẵn trong tự nhiên.
- Mọi phân tử trong một mẫu PE đều có số mắt xích bằng nhau. > Mạch dài ngắn khác nhau, n là giá trị trung bình.
- Polymer có nhiệt độ sôi xác định. > Không bay hơi, thường không có nhiệt độ nóng chảy xác định.
?ds Xét phương pháp tổng hợp polymer.
+ PE, PP, PVC được điều chế bằng phản ứng trùng hợp. > Từ monomer có C=C.
+ Nylon-6,6 được điều chế bằng phản ứng trùng ngưng. > Từ hexamethylenediamine và adipic acid.
- Trùng ngưng chỉ tạo ra polymer, không có sản phẩm khác. > Giải phóng phân tử nhỏ.
- Mọi chất hữu cơ đều tham gia trùng hợp được. > Cần liên kết đôi hoặc vòng kém bền.
?tl Viết công thức monomer và gọi tên monomer của: PE, PP, PVC, PS, PMMA.
> `CH2=CH2` ethylene; `CH2=CHCH3` propylene; `CH2=CHCl` vinyl chloride; `CH2=CHC6H5` styrene; `CH2=C(CH3)COOCH3` methyl methacrylate.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Một mẫu PVC có phân tử khối trung bình 125 000. Hệ số trùng hợp là
= 2 000
- 1 250
- 4 464
- 2 500
> 125 000/62,5 = 2 000.
? Trùng hợp 28 tấn ethylene, hiệu suất 90%, khối lượng PE thu được là
= 25,2 tấn
- 28,0 tấn
- 31,1 tấn
- 2,8 tấn
> Khối lượng polymer bằng khối lượng monomer phản ứng.
? Một polymer có phân tử khối 84 000, mỗi mắt xích nặng 42. Polymer đó có thể là
= polypropylene, n = 2 000
- polyethylene, n = 3 000
- polypropylene, n = 1 000
- poly(vinyl chloride), n = 2 000
> M(`C3H6`) = 42.
? Trùng ngưng 262 g 6-aminohexanoic acid (M = 131), hiệu suất 100%, khối lượng polymer thu được là
= 226 g
- 262 g
- 244 g
- 280 g
> n = 2 mol, tách 2 mol nước: 262 − 36 = 226 g.
? Thủy phân poly(methyl methacrylate) trong dung dịch NaOH, đun nóng thu được methanol và
= muối của poly(methacrylic acid)
- methyl methacrylate
- sodium acetate
- ethylene
> Nhóm ester ở mạch nhánh bị thủy phân, mạch carbon chính giữ nguyên.
? Nylon-6,6 bị thủy phân hoàn toàn trong dung dịch acid thu được adipic acid và
= muối của hexamethylenediamine
- 6-aminohexanoic acid
- ammonia
- ethylene glycol
> Liên kết amide –CO–NH– bị cắt.
? Chất nào <b>không</b> tham gia phản ứng trùng hợp?
= Toluene
- Styrene
- Vinyl acetate
- Buta-1,3-diene
> Toluene không có liên kết đôi C=C ngoài vòng benzene.
? Trong các polymer PE, PVC, cellulose, capron, polymer bị thủy phân trong môi trường acid là
= cellulose và capron
- PE và PVC
- PE và cellulose
- PVC và capron
> Có liên kết glycoside hoặc liên kết amide trong mạch.
?ds Thực hiện phản ứng (–CH₂–CH(OCOCH₃)–)ₙ + nNaOH → (–CH₂–CH(OH)–)ₙ + n`CH3COONa`.
+ Đây là phản ứng giữ nguyên mạch polymer. > Chỉ nhóm thế thay đổi.
+ Sản phẩm polymer là poly(vinyl alcohol). > Chứa nhiều nhóm –OH.
- Hệ số n giảm sau phản ứng. > Giữ nguyên.
+ Nếu phản ứng hoàn toàn, 86 g polymer ban đầu cần 40 g NaOH. > Mỗi mắt xích M = 86 ứng với 1 mol NaOH.
?ds Trên đáy một hộp nhựa có kí hiệu tam giác số 5, chữ PP.
+ Hộp làm từ polypropylene. > Kí hiệu số 5.
+ PP là polymer nhiệt dẻo nên có thể tái chế. > Nóng chảy khi đun nóng.
- PP được tạo ra từ phản ứng trùng ngưng. > Trùng hợp propylene.
+ Công thức mắt xích là –CH₂–CH(CH₃)–. > Từ `CH2=CHCH3`.
?so Một loại tinh bột có phân tử khối 972 000. Số mắt xích `C6H10O5` trong phân tử là bao nhiêu? | 6000 | mắt xích
> 972 000/162 = 6000.
?so Để sản xuất 1 tấn PP cần bao nhiêu tấn propylene, biết hiệu suất trùng hợp 80%? | 1.25 | tấn
> 1/0,8 = 1,25 tấn.
?so Trùng hợp 10,4 g styrene, hỗn hợp sau phản ứng tác dụng vừa đủ với 3,2 g bromine. Hiệu suất trùng hợp là bao nhiêu phần trăm? | 80 | %
> n(styrene) ban đầu 0,1; còn 3,2/160 = 0,02 mol; H = 80%.
?tl Phân biệt phản ứng trùng hợp và trùng ngưng về: điều kiện của monomer, sản phẩm. Cho mỗi loại một ví dụ.
> Trùng hợp: monomer có liên kết đôi hoặc vòng kém bền, sản phẩm chỉ có polymer, ví dụ `CH2=CH2` tạo PE. Trùng ngưng: monomer có từ hai nhóm chức phản ứng được, sản phẩm gồm polymer và phân tử nhỏ, ví dụ 6-aminohexanoic acid tạo capron và nước.
# nc | Vận dụng, nâng cao | Nâng cao | 20
? Cứ k mắt xích PVC tác dụng với một phân tử `Cl2` tạo ra một sản phẩm chứa 63,96% Cl về khối lượng (phản ứng thế H). Giá trị của k là
= 3
- 2
- 4
- 5
> %Cl = 35,5(k + 1)/(62,5k + 34,5) = 0,6396 ⇒ k ≈ 3.
? Cao su lưu hóa chứa 2% S về khối lượng. Coi mỗi cầu –S–S– thay cho hai nguyên tử H, số mắt xích isoprene ứng với một cầu –S–S– khoảng
= 46
- 23
- 92
- 30
> 64/(68k + 62) = 0,02 ⇒ 68k = 3 138 ⇒ k ≈ 46.
?ds Một nhà máy nhiệt phân polystyrene phế thải để thu lại styrene, hiệu suất 75%.
+ Từ 2 tấn polystyrene thu được 1,5 tấn styrene. > 2·0,75.
+ Phản ứng thuộc loại cắt mạch polymer. > Tạo lại monomer.
+ Cách làm này giúp giảm rác thải nhựa. > Tái chế hóa học.
- Có thể thực hiện tại nhà bằng cách đốt hộp xốp. > Sinh khí độc.
?so Polymer X có 200 mắt xích, phân tử khối là 22 600, được tạo thành từ trùng ngưng một amino acid dạng `H2N[CH2]xCOOH`. Giá trị của x là bao nhiêu? | 5 |
> M mắt xích = 113 = 15 + 14x + 28 ⇒ x = 5.
?tl Vì sao nhựa nhiệt dẻo tái chế dễ hơn nhựa nhiệt rắn? Nêu một ví dụ mỗi loại.
> Nhựa nhiệt dẻo (PE, PP) nóng chảy khi đun nên có thể nấu chảy, đúc lại. Nhựa nhiệt rắn có các mạch nối với nhau thành mạng không gian, khi đun nóng bị phân hủy chứ không nóng chảy (ví dụ nhựa phenol-formaldehyde đã đóng rắn) nên không đúc lại được.
""")
