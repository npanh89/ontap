from thpt import bai
B = bai("hoa12", 14, "Ôn tập chương 4", "📚", """
🗂️ | Hệ thống kiến thức | Polymer, phân loại, phương pháp tổng hợp
🧪 | Tính chất | Cắt mạch, tăng mạch, giữ nguyên mạch
🏭 | Vật liệu polymer | Chất dẻo, composite, tơ, cao su, keo dán
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Trùng hợp hay trùng ngưng?
% Trùng hợp | Trùng ngưng
* PE từ ethylene :: Trùng hợp
* PVC từ vinyl chloride :: Trùng hợp
* Nylon-6,6 từ adipic acid và hexamethylenediamine :: Trùng ngưng
* PPF từ phenol và formaldehyde :: Trùng ngưng
* Cao su buna-S từ buta-1,3-diene và styrene :: Trùng hợp
@ Hoạt động 2. Xếp loại vật liệu
% Chất dẻo | Tơ | Cao su | Keo dán
* PP, PS :: Chất dẻo
* Visco, capron :: Tơ
* Polyisoprene đã lưu hóa :: Cao su
* Epoxy với chất đóng rắn amine :: Keo dán
@ Hoạt động 3. Điền khuyết
: a) Polymer có tính dẻo được dùng làm [[chất dẻo|cao su|tơ]]; polymer có tính đàn hồi dùng làm [[cao su|keo dán|tơ]].
: b) Lưu hóa cao su là phản ứng [[tăng mạch|cắt mạch|giữ nguyên mạch]]; thủy phân cellulose là phản ứng [[cắt mạch|tăng mạch|giữ nguyên mạch]].
: c) Keo 502 chứa methyl cyanoacrylate, khi dán thì chất này [[trùng hợp|thủy phân|cháy]] tạo polymer bám dính hai bề mặt.
@@ II. Luyện tập
@w Bài 1. Viết phương trình
Viết phương trình điều chế polymer từ: a) propylene; b) `H2N[CH2]5COOH`; c) adipic acid và hexamethylenediamine.
> a) n`CH2=CHCH3` → (–CH₂–CH(CH₃)–)ₙ<br>b) n`H2N[CH2]5COOH` → (–NH–[CH₂]₅–CO–)ₙ + n`H2O`<br>c) n`HOOC[CH2]4COOH` + n`H2N[CH2]6NH2` → (–CO–[CH₂]₄–CO–NH–[CH₂]₆–NH–)ₙ + 2n`H2O`
@w Bài 2. Keo 502
Viết phương trình trùng hợp methyl cyanoacrylate `CH2=C(CN)COOCH3`.
> n`CH2=C(CN)COOCH3` → (–CH₂–C(CN)(COOCH₃)–)ₙ (hơi nước trong không khí giúp phản ứng bắt đầu).
@@ III. Vận dụng
@w Bài 3. Phân loại rác
Vì sao cần tách riêng chai PET, hộp PP và túi PE trước khi tái chế?
> Mỗi loại polymer có nhiệt độ nóng chảy và tính chất khác nhau. Trộn lẫn khi nấu chảy tạo vật liệu kém chất lượng. Kí hiệu số trên sản phẩm giúp phân loại.
""", r"""
# cb | Ôn lý thuyết | Cơ bản | 25
? Trùng hợp styrene thu được polymer có kí hiệu là
= PS
- PE
- PP
- PVC
> Polystyrene.
? PE được điều chế từ monomer nào?
= Ethylene
- Propylene
- Styrene
- Vinyl chloride
> `CH2=CH2`.
? Polymer nào thuộc loại polyamide?
= Nylon-6,6
- Polystyrene
- Poly(methyl methacrylate)
- Polyisoprene
> Có nhóm –CO–NH– trong mạch.
? Chất dẻo có chứa nguyên tử chlorine trong phân tử là
= PVC
- PE
- PS
- PP
> Mắt xích –CH₂–CHCl–.
? Polymer nào là polymer thiên nhiên?
= Cellulose
- Polystyrene
- Nylon-6,6
- PVC
> Có trong gỗ, bông.
? Loại phản ứng khi đun poly(vinyl acetate) với NaOH là
= giữ nguyên mạch
- cắt mạch
- tăng mạch
- trùng ngưng
> Chỉ nhóm –`OCOCH3` bị thay bằng –OH.
? Tơ nào có nguồn gốc từ cellulose?
= Tơ visco
- Tơ tằm
- Tơ capron
- Tơ nitron
> Là tơ bán tổng hợp.
? Vật liệu làm khung xe đạp đua nhẹ, rất bền, gồm sợi carbon và nhựa là
= vật liệu composite
- cao su
- chất dẻo PE
- tơ tổng hợp
> Cốt sợi carbon, nền nhựa.
? Chất dùng để lưu hóa cao su là
= sulfur
- chlorine
- sodium
- carbon dioxide
> Tạo cầu –S–S–.
? Monomer của poly(methyl methacrylate) là
= `CH2=C(CH3)COOCH3`
- `CH2=CHCOOCH3`
- `CH3COOCH=CH2`
- `CH2=CHCH3`
> Methyl methacrylate.
? Cặp monomer tổng hợp cao su buna-N là
= buta-1,3-diene và acrylonitrile
- buta-1,3-diene và styrene
- isoprene và styrene
- ethylene và acrylonitrile
> N là từ nitrile.
? Điều kiện để một chất tham gia phản ứng trùng ngưng là phân tử có
= ít nhất hai nhóm chức có khả năng phản ứng
- liên kết ba
- vòng benzene
- nguyên tử kim loại
> Để mạch có thể dài ra ở cả hai đầu.
? Trong các vật liệu sau, vật liệu có tính đàn hồi là
= cao su
- PS
- nylon-6,6
- PVC
> Trở lại hình dạng ban đầu khi thôi tác dụng lực.
?ds Cho các phát biểu về polymer.
+ Tinh bột và cellulose bị thủy phân tạo glucose. > Phản ứng cắt mạch.
- Tất cả polymer đều được điều chế bằng phản ứng trùng hợp. > Còn có trùng ngưng, polymer thiên nhiên.
+ Polymer nhiệt dẻo có thể tái chế bằng cách nấu chảy. > Ví dụ PE, PP.
- Polymer tan tốt trong nước. > Đa số không tan.
?ds Cho các phát biểu về vật liệu polymer.
+ Keo epoxy cần chất đóng rắn. > Thường là amine.
+ Poly(urea-formaldehyde) dùng làm keo dán gỗ. > Ván ép.
- Tơ nitron được điều chế bằng phản ứng trùng ngưng. > Trùng hợp acrylonitrile.
+ Cao su buna không có sẵn trong tự nhiên. > Cao su tổng hợp.
# lt | Bài tập tổng hợp | Trung bình | 35
? Polymer có phân tử khối 280 000 và hệ số trùng hợp 10 000 là
= PE
- PP
- PVC
- PS
> M mắt xích = 28.
? Trùng hợp m tấn ethylene với hiệu suất 80% thu được 1 tấn PE. Giá trị của m là
= 1,25
- 0,80
- 1,80
- 2,00
> 1/0,8.
? Cho các polymer: PE, PVC, capron, cellulose, polystyrene, protein. Số polymer có liên kết –CO–NH– là
= 2
- 1
- 3
- 4
> Capron và protein.
? Dãy gồm các tơ đều có nguồn gốc từ cellulose là
= sợi bông, tơ visco, tơ cellulose acetate
- tơ tằm, len, sợi bông
- tơ capron, tơ visco, tơ nitron
- sợi bông, nylon-6,6, len
> Cellulose tự nhiên hoặc đã chế biến.
? Khi đun nóng polystyrene ở nhiệt độ cao thu được styrene. Khối lượng styrene thu được từ 52 kg polystyrene (hiệu suất 90%) là
= 46,8 kg
- 52,0 kg
- 57,8 kg
- 41,6 kg
> 52·0,9.
? Để tổng hợp 1,695 tấn capron bằng cách trùng ngưng 6-aminohexanoic acid, hiệu suất 75%, cần bao nhiêu tấn acid?
= 2,62 tấn
- 1,965 tấn
- 2,26 tấn
- 1,47 tấn
> 1,695/113·131/0,75 = 2,62 tấn.
? Cặp polymer nào đều bị thủy phân trong dung dịch NaOH đun nóng?
= Nylon-6,6 và tơ tằm
- PE và PVC
- Cao su buna và PS
- PP và cellulose
> Đều có liên kết amide trong mạch.
? Vật liệu thích hợp làm mặt kính bể cá nhẹ, trong suốt, khó vỡ là
= poly(methyl methacrylate)
- cao su buna
- polyethylene
- poly(phenol formaldehyde)
> Thủy tinh hữu cơ.
?ds Cho sơ đồ: ethylene → vinyl chloride → PVC.
+ Phản ứng cuối là trùng hợp. > n`CH2=CHCl` → (–CH₂–CHCl–)ₙ.
- PVC là polymer thiên nhiên. > Là polymer tổng hợp.
+ %Cl trong PVC khoảng 56,8%. > 35,5/62,5.
- PVC có tính đàn hồi như cao su. > Là chất dẻo.
?ds Xét quá trình lưu hóa cao su.
+ Các mạch polymer được nối với nhau. > Tạo mạng không gian.
+ Cao su sau lưu hóa bền hơn khi nóng. > Ít bị chảy nhão.
- Phản ứng làm ngắn mạch polymer. > Là phản ứng tăng mạch.
- Phản ứng chỉ xảy ra với PE. > Cần có liên kết đôi trong mạch.
?so Trùng hợp vinyl chloride thu được PVC có phân tử khối trung bình 500 000. Hệ số trùng hợp trung bình là bao nhiêu? | 8000 |
> 500 000/62,5 = 8000.
?so Từ 1 000 kg tinh bột sản xuất poly(lactic acid) qua lactic acid: mỗi mắt xích tinh bột (162) tạo 2 mắt xích `C3H4O2` (72). Hiệu suất cả quá trình 81%. Khối lượng polymer thu được là bao nhiêu kg? | 720 | kg
> 1 000·144/162·0,81 = 720 kg.
?so Số mắt xích của đoạn mạch nylon-6,6 có phân tử khối 45 200 là bao nhiêu? | 200 | mắt xích
> 45 200/226 = 200.
?tl Lập bảng so sánh chất dẻo, tơ, cao su về tính chất đặc trưng, cấu trúc mạch và một ví dụ.
> Chất dẻo: tính dẻo; mạch không nhánh, nhánh hoặc mạng không gian; ví dụ PE. Tơ: dạng sợi mảnh, bền; mạch không phân nhánh, xếp song song; ví dụ nylon-6,6. Cao su: tính đàn hồi; mạch dài, cuộn lại, sau lưu hóa có cầu nối; ví dụ polyisoprene.
# nc | Vận dụng, nâng cao | Nâng cao | 20
? Đốt cháy hoàn toàn một lượng PE thu được 8,8 g `CO2`. Khối lượng `H2O` thu được là
= 3,6 g
- 1,8 g
- 7,2 g
- 8,8 g
> Mắt xích `C2H4` cho số mol `CO2` bằng số mol `H2O` = 0,2 mol.
? Một mẫu cao su buna-N chứa 10,45% N về khối lượng. Tỉ lệ mắt xích butadiene : acrylonitrile gần nhất với
= 3 : 2
- 1 : 1
- 2 : 1
- 1 : 2
> 14/(53 + 54x) = 0,1045 ⇒ 54x = 81 ⇒ x = 1,5.
?ds Một cơ sở tái chế nhận 1 tấn rác gồm 40% PET, 35% PE, 25% PP về khối lượng; hao hụt 10% mỗi loại khi tái chế.
+ Khối lượng hạt PE tái chế là 315 kg. > 350·0,9.
+ Tổng khối lượng hạt nhựa thu được là 900 kg. > 1 000·0,9.
- Có thể trộn cả ba loại mà chất lượng không đổi. > Nhiệt độ nóng chảy và tính chất khác nhau.
+ Cả ba đều là polymer nhiệt dẻo. > Nấu chảy được.
?so Một lốp xe chứa 2,5 kg cao su isoprene lưu hóa có 3,2% S về khối lượng. Khối lượng S trong lốp là bao nhiêu gam? | 80 | g
> 2 500·0,032 = 80 g.
?tl Nhựa phân hủy sinh học như poly(lactic acid) có ưu điểm gì so với PE? Dựa vào liên kết trong mạch để giải thích.
> Poly(lactic acid) có liên kết ester –COO– trong mạch nên bị thủy phân nhờ nước, enzyme vi sinh vật thành lactic acid. PE chỉ có liên kết C–C và C–H rất bền, không bị thủy phân nên tồn tại lâu. Lưu ý: poly(lactic acid) vẫn cần điều kiện ủ phù hợp để phân hủy nhanh.
""")
