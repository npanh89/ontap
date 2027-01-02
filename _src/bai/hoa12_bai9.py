from thpt import bai
B = bai("hoa12", 9, "Amino acid và peptide", "🧬", """
🏷️ | Amino acid | Khái niệm, danh pháp, ion lưỡng cực
🧪 | Tính chất của amino acid | Lưỡng tính, ester hóa, điện di, trùng ngưng
🔗 | Peptide | Liên kết peptide, đầu N, đầu C
🟣 | Tính chất của peptide | Thủy phân và phản ứng màu biuret
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm và danh pháp amino acid
: a) Amino acid là hợp chất hữu cơ [[tạp chức|đơn chức|đa chức]], phân tử chứa đồng thời nhóm [[amino|hydroxy|aldehyde]] và nhóm [[carboxyl|ester|carbonyl]].
: b) Trong α-amino acid, nhóm –`NH2` gắn vào carbon số [[2|1|3]].
{{bang('Công thức|Tên thông thường|Kí hiệu|M;;H₂N–CH₂–COOH|glycine|Gly|75;;CH₃–CH(NH₂)–COOH|alanine|Ala|89;;(CH₃)₂CH–CH(NH₂)–COOH|valine|Val|117;;H₂N–[CH₂]₄–CH(NH₂)–COOH|lysine|Lys|146;;HOOC–[CH₂]₂–CH(NH₂)–COOH|glutamic acid|Glu|147')}}
: c) Tên thay thế của alanine là [[2-aminopropanoic acid|3-aminopropanoic acid|2-aminoethanoic acid]]. Tên bán hệ thống là α-aminopropionic acid.
@ Hoạt động 2. Cấu tạo và tính chất vật lí
: a) Amino acid tồn tại chủ yếu ở dạng [[ion lưỡng cực|phân tử trung hòa|cation]].
: b) Vì vậy ở điều kiện thường chúng là chất [[rắn|lỏng|khí]], nhiệt độ nóng chảy [[cao|thấp]], thường tan [[tốt|rất ít]] trong nước.
@ Hoạt động 3. Tính chất hóa học của amino acid
% Lưỡng tính | Ester hóa | Trùng ngưng
* Glycine tác dụng với HCl và với NaOH :: Lưỡng tính
* Glycine tác dụng với ethanol (xúc tác `H2SO4` đặc) :: Ester hóa
* 6-aminohexanoic acid đun nóng tạo capron và nước :: Trùng ngưng
@ Hoạt động 4. Tính chất điện di của glycine
: a) Ở pH khoảng 6, glycine ở dạng ion lưỡng cực, [[hầu như không dịch chuyển|đi về cực âm|đi về cực dương]].
: b) Ở pH nhỏ hơn 6, glycine ở dạng [[cation|anion]], dịch chuyển về cực [[âm|dương]].
: c) Ở pH lớn hơn 6, glycine ở dạng [[anion|cation]], dịch chuyển về cực [[dương|âm]].
@ Hoạt động 5. Peptide
: a) Liên kết peptide là liên kết [[–CO–NH–|–COO–|–CO–O–CO–]] giữa hai đơn vị α-amino acid.
: b) Trong peptide mạch hở Val–Gly–Ala, amino acid đầu N là [[Val|Ala|Gly]], amino acid đầu C là [[Ala|Val|Gly]].
: c) Peptide này có [[2|3|1]] liên kết peptide, gọi là [[tripeptide|dipeptide|tetrapeptide]].
@ Hoạt động 6. Thí nghiệm phản ứng màu biuret
: a) Cho dung dịch lòng trắng trứng vào `Cu(OH)2` trong môi trường kiềm thu được dung dịch màu [[tím|xanh lam|vàng]].
: b) [[Dipeptide|Tripeptide|Tetrapeptide]] không có phản ứng màu biuret vì chỉ có một liên kết peptide.
@@ II. Luyện tập
@w Bài 1. Viết phương trình
Viết phương trình của alanine với: a) dung dịch HCl; b) dung dịch NaOH; c) methanol (xúc tác acid).
> a) `CH3CH(NH2)COOH + HCl -> CH3CH(NH3Cl)COOH`<br>b) `CH3CH(NH2)COOH + NaOH -> CH3CH(NH2)COONa + H2O`<br>c) `CH3CH(NH2)COOH + CH3OH <=> CH3CH(NH2)COOCH3 + H2O`
@w Bài 2. Thủy phân peptide
Cho tetrapeptide Gly–Ala–Val–Lys. Viết các dipeptide, tripeptide thu được khi thủy phân không hoàn toàn.
> Dipeptide: Gly–Ala, Ala–Val, Val–Lys. Tripeptide: Gly–Ala–Val, Ala–Val–Lys.
@@ III. Vận dụng
@w Bài 3. Amino acid thiết yếu
Amino acid thiết yếu là gì? Vì sao nên phối hợp nhiều loại thực phẩm trong bữa ăn?
> Là các amino acid cơ thể không tự tổng hợp được, phải lấy từ thức ăn (thịt, cá, trứng, sữa, đậu). Mỗi loại thực phẩm có tỉ lệ amino acid khác nhau nên phối hợp để bổ sung cho nhau.
@w Bài 4. Mì chính
Muối monosodium glutamate (mì chính) được tạo từ glutamic acid. Viết phương trình tạo muối này với NaOH theo tỉ lệ mol 1 : 1.
> `HOOC[CH2]2CH(NH2)COOH + NaOH -> HOOC[CH2]2CH(NH2)COONa + H2O`
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Amino acid là hợp chất hữu cơ chứa đồng thời
= nhóm –`NH2` và nhóm –COOH
- nhóm –OH và nhóm –COOH
- nhóm –`NH2` và nhóm –CHO
- nhóm –OH và nhóm –CHO
> Là hợp chất tạp chức.
? Công thức của glycine là
= `H2NCH2COOH`
- `CH3CH(NH2)COOH`
- `CH3COOH`
- `H2NCH2CH2COOH`
> Là amino acid đơn giản nhất.
? Kí hiệu Ala là của amino acid nào?
= Alanine
- Valine
- Aniline
- Lysine
> `CH3CH(NH2)COOH`.
? Ở điều kiện thường, amino acid là
= chất rắn
- chất lỏng
- chất khí
- chất lỏng dễ bay hơi
> Do tồn tại dạng ion lưỡng cực.
? Amino acid nào có hai nhóm –COOH trong phân tử?
= Glutamic acid
- Glycine
- Lysine
- Alanine
> Lysine thì có hai nhóm –`NH2`.
? Glycine tác dụng được với cả HCl và NaOH, chứng tỏ glycine có tính
= lưỡng tính
- oxi hóa
- khử
- trung tính
> Có cả nhóm base và nhóm acid.
? Sản phẩm hữu cơ của phản ứng glycine với NaOH là
= `H2NCH2COONa`
- `ClH3NCH2COOH`
- `CH3COONa`
- `H2NCH2ONa`
> Nhóm –COOH phản ứng.
? Liên kết peptide có dạng
= –CO–NH–
- –COO–
- –NH–NH–
- –CO–CO–
> Nối hai đơn vị α-amino acid.
? Tripeptide có bao nhiêu liên kết peptide (mạch hở)?
= 2
- 3
- 1
- 4
> Số liên kết ít hơn số đơn vị 1.
? Peptide nào <b>không</b> có phản ứng màu biuret?
= Gly–Ala
- Gly–Ala–Val
- Ala–Ala–Gly
- Gly–Gly–Gly–Ala
> Dipeptide chỉ có một liên kết peptide.
? Phản ứng màu biuret của peptide tạo màu
= tím
- xanh lam
- đỏ gạch
- vàng
> Với `Cu(OH)2` trong môi trường kiềm.
? Thủy phân hoàn toàn peptide nhờ enzyme thu được
= các α-amino acid
- các monosaccharide
- glycerol và acid béo
- các amine
> Cắt tất cả liên kết peptide.
? Trong peptide Ala–Gly–Val, amino acid đầu C là
= Val
- Ala
- Gly
- cả ba
> Đầu C còn nhóm –COOH tự do, viết bên phải.
? Ở pH khoảng 6, khi đặt glycine trong điện trường thì nó
= hầu như không dịch chuyển
- đi về cực âm
- đi về cực dương
- bị điện phân thành khí
> Ở dạng ion lưỡng cực, tổng điện tích bằng 0.
? Trùng ngưng 6-aminohexanoic acid thu được
= capron và nước
- nylon-6,6 và nước
- peptide và ammonia
- protein
> `nH2N[CH2]5COOH` tạo polyamide và n`H2O`.
? Ester hóa glycine bằng ethanol thu được
= `H2NCH2COOC2H5`
- `H2NCH2OC2H5`
- `CH3COOC2H5`
- `H2NCH2COONa`
> Nhóm –COOH tạo ester với ethanol.
?ds Xét alanine.
+ Tên thay thế là 2-aminopropanoic acid. > Nhóm amino ở carbon số 2.
+ Tác dụng với HCl và NaOH. > Tính lưỡng tính.
- Là chất lỏng ở điều kiện thường. > Là chất rắn.
- Không tan trong nước. > Tan tốt.
?ds Xét peptide Gly–Ala–Gly (mạch hở).
+ Có hai liên kết peptide. > Ba đơn vị.
+ Có phản ứng màu biuret. > Từ hai liên kết peptide trở lên.
- Thủy phân hoàn toàn thu được 3 loại amino acid. > Chỉ có Gly và Ala.
+ Amino acid đầu N là glycine. > Viết bên trái.
?ds Đặt glycine trong điện trường ở các pH khác nhau.
+ Ở pH = 2, glycine đi về cực âm. > Dạng cation.
+ Ở pH = 11, glycine đi về cực dương. > Dạng anion.
- Ở mọi pH glycine đều đứng yên. > Chỉ ở pH khoảng 6.
+ Tính chất này gọi là tính điện di. > Dùng để tách amino acid.
?tl Viết công thức cấu tạo của peptide Gly–Ala–Val và chỉ ra các liên kết peptide.
> `H2NCH2CO–NHCH(CH3)CO–NHCH(CH(CH3)2)COOH`. Có hai liên kết –CO–NH–: giữa Gly với Ala và giữa Ala với Val.
?tl Giải thích vì sao amino acid có nhiệt độ nóng chảy cao hơn nhiều so với amine hoặc carboxylic acid có phân tử khối tương đương.
> Amino acid tồn tại ở dạng ion lưỡng cực do –COOH nhường `H^+` cho –`NH2`. Giữa các ion có lực hút tĩnh điện mạnh, giống trong tinh thể muối, nên cần nhiều năng lượng để phá vỡ.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho 15 g glycine tác dụng vừa đủ với dung dịch NaOH, khối lượng muối thu được là
= 19,4 g
- 22,3 g
- 23,0 g
- 18,8 g
> n = 0,2 mol, M(`H2NCH2COONa`) = 97, m = 19,4 g.
? Cho 8,9 g alanine tác dụng với HCl dư, khối lượng muối thu được là
= 12,55 g
- 11,1 g
- 12,45 g
- 8,9 g
> 8,9 + 0,1·36,5 = 12,55 g.
? Phân tử khối của dipeptide Gly–Ala là
= 146
- 164
- 128
- 155
> 75 + 89 − 18.
? Phân tử khối của tripeptide Gly–Ala–Val là
= 245
- 281
- 263
- 227
> 75 + 89 + 117 − 2·18.
? Thủy phân không hoàn toàn Ala–Gly–Glu–Val <b>không</b> thu được
= Ala–Glu
- Ala–Gly
- Gly–Glu
- Glu–Val
> Ala và Glu không liền kề.
? Số tripeptide mạch hở tạo được từ cả ba amino acid Gly, Ala, Val (mỗi loại một đơn vị) là
= 6
- 3
- 9
- 27
> 3! cách sắp xếp.
? Dung dịch amino acid nào làm quỳ tím chuyển đỏ?
= Glutamic acid
- Glycine
- Lysine
- Alanine
> Số nhóm –COOH nhiều hơn số nhóm –`NH2`.
? Để phân biệt dung dịch Gly–Ala và dung dịch Gly–Ala–Gly có thể dùng
= `Cu(OH)2` trong môi trường kiềm
- dung dịch HCl
- dung dịch NaCl
- quỳ tím
> Chỉ tripeptide cho màu tím.
? Trùng ngưng 7-aminoheptanoic acid thu được polymer có mắt xích
= –NH–[CH₂]₆–CO–
- –NH–[CH₂]₅–CO–
- –NH–[CH₂]₇–CO–
- –NH–[CH₂]₆–NH–
> Tên polymer là polyenanthamide.
? Trong dung dịch pH = 1, alanine tồn tại chủ yếu ở dạng
= `CH3CH(NH3^+)COOH`
- `CH3CH(NH2)COO^-`
- `CH3CH(NH2)COOH`
- `CH3CH(NH3^+)COO^-`
> Cả nhóm –COOH và –`NH2` đều ở dạng proton hóa.
?ds Thủy phân hoàn toàn 0,1 mol Gly–Ala bằng dung dịch NaOH dư, đun nóng.
+ Số mol NaOH phản ứng là 0,2 mol. > Hai đơn vị amino acid, mỗi đơn vị cần một NaOH.
+ Thu được hai muối. > `H2NCH2COONa` và `CH3CH(NH2)COONa`.
- Khối lượng muối bằng 14,6 g. > 9,7 + 11,1 = 20,8 g.
+ Có 0,1 mol nước tạo thành. > Gly–Ala + 2NaOH → 2 muối + `H2O`.
?ds Ba dung dịch cùng nồng độ: glycine, lysine, glutamic acid.
+ Lysine làm quỳ tím chuyển xanh. > Hai nhóm –`NH2`, một nhóm –COOH.
+ Glycine không làm đổi màu quỳ tím. > Số nhóm bằng nhau.
- Glutamic acid làm phenolphthalein chuyển hồng. > Môi trường acid.
+ Cả ba đều tác dụng với NaOH. > Đều có nhóm –COOH.
?so Cho 0,1 mol glutamic acid tác dụng với dung dịch NaOH dư. Số mol NaOH đã phản ứng là bao nhiêu? | 0.2 | mol
> Hai nhóm –COOH: 0,1·2 = 0,2 mol.
?so Thủy phân hoàn toàn 21,7 g tripeptide Ala–Gly–Ala (M = 217) bằng enzyme. Khối lượng alanine thu được là bao nhiêu gam? | 17.8 | g
> n = 0,1 mol; alanine 0,2 mol; m = 17,8 g.
?so Một peptide chỉ tạo từ glycine có phân tử khối 303. Số đơn vị glycine trong peptide là bao nhiêu? | 5 | đơn vị
> 75n − 18(n − 1) = 303 ⇒ 57n = 285 ⇒ n = 5.
?tl Viết phương trình thủy phân hoàn toàn Val–Gly–Ala trong: a) dung dịch HCl dư; b) dung dịch NaOH dư.
> a) Val–Gly–Ala + 3HCl + 2`H2O` → `(CH3)2CHCH(NH3Cl)COOH` + `ClH3NCH2COOH` + `CH3CH(NH3Cl)COOH`<br>b) Val–Gly–Ala + 3NaOH → `(CH3)2CHCH(NH2)COONa` + `H2NCH2COONa` + `CH3CH(NH2)COONa` + `H2O`
# nc | Vận dụng, nâng cao | Nâng cao | 25
? Thủy phân hoàn toàn 1 mol peptide X thu được 2 mol Gly, 1 mol Ala, 1 mol Val. Thủy phân không hoàn toàn thu được Gly–Ala, Ala–Gly và Gly–Val. Trật tự của X là
= Gly–Ala–Gly–Val
- Gly–Gly–Ala–Val
- Ala–Gly–Gly–Val
- Gly–Val–Ala–Gly
> Ghép: Gly–Ala, Ala–Gly, Gly–Val.
? Cho 0,1 mol α-amino acid X (một nhóm –`NH2`, một nhóm –COOH) tác dụng vừa đủ với NaOH thu được 13,9 g muối. X là
= valine
- glycine
- alanine
- lysine
> M muối = 139, M(X) = 139 − 22 = 117.
?ds Hỗn hợp glycine, lysine, glutamic acid đặt trên giấy điện di ở pH = 6.
+ Glycine hầu như không dịch chuyển. > Dạng ion lưỡng cực.
+ Lysine dịch chuyển về cực âm. > Mang điện dương ở pH = 6.
- Glutamic acid dịch chuyển về cực âm. > Mang điện âm, đi về cực dương.
+ Có thể tách ba amino acid bằng phương pháp này. > Dịch chuyển khác nhau.
?so Cho 0,15 mol alanine tác dụng với 200 mL dung dịch NaOH 1 M, cô cạn dung dịch thu được bao nhiêu gam chất rắn? | 18.65 | g
> Muối 0,15·111 = 16,65 g; NaOH dư 0,05·40 = 2 g; tổng 18,65 g.
?tl Aspartame là chất tạo ngọt, là methyl ester của dipeptide Asp–Phe. Dựa vào cấu tạo, giải thích vì sao không nên đun nóng lâu đồ uống chứa aspartame có tính acid.
> Phân tử có liên kết ester và liên kết peptide, đều bị thủy phân trong môi trường acid khi đun nóng. Sản phẩm là amino acid và methanol, làm mất vị ngọt và thay đổi chất lượng đồ uống. Người mắc bệnh phenylketone niệu cần tránh vì có Phe.
""")
