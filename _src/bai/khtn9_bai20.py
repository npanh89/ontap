from k9 import bai
B = bai(20, "Tách kim loại và việc sử dụng hợp kim", "🏭", """
⛏️ | Quặng | Nguồn kim loại trong tự nhiên
⚡ | Phương pháp tách | Điện phân nóng chảy, nhiệt luyện
🔩 | Hợp kim | Gang, thép, duralumin, inox
♻️ | Tái chế | Tiết kiệm tài nguyên, năng lượng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Chọn phương pháp tách kim loại
% Điện phân nóng chảy | Nhiệt luyện | Tách thủ công, hóa học từ dạng đơn chất
* Kim loại hoạt động mạnh: Na, Ca, Mg, Al :: Điện phân nóng chảy
* Kim loại hoạt động trung bình: Zn, Fe, Pb :: Nhiệt luyện
* Vàng có sẵn trong cát sông :: Tách thủ công, hóa học từ dạng đơn chất
! nguyên tắc: kim loại càng hoạt động mạnh càng khó tách khỏi hợp chất.
@ Hoạt động 2. Tách nhôm, sắt, kẽm
: a) Nhôm: điện phân nóng chảy `Al2O3` (từ quặng [[bauxite|hematite|sphalerite]]) với cryolite: `2Al2O3 ->[đpnc] 4Al + 3O2`.
: b) Cryolite giúp [[hạ nhiệt độ nóng chảy của hỗn hợp|tăng khối lượng nhôm|làm nhôm có màu đẹp]], tiết kiệm điện.
: c) Sắt: dùng [[carbon monoxide (CO)|oxygen|chlorine]] khử `Fe2O3` (từ quặng [[hematite|bauxite|sphalerite]]) trong lò cao: `Fe2O3 + 3CO ->[t°] 2Fe + 3CO2`.
: d) Kẽm: nung quặng [[sphalerite (ZnS)|bauxite|hematite]] trong oxygen tạo `ZnO`, rồi dùng [[carbon (C)|nước|HCl]] khử: `ZnO + C ->[t°] Zn + CO`.
@ Hoạt động 3. Hợp kim
: a) Hợp kim là vật liệu kim loại chứa một kim loại cơ bản và [[một số kim loại hoặc phi kim khác|chỉ phi kim|chỉ nước]].
: b) Thành phần chính của thép là sắt, hàm lượng carbon [[dưới 2%|từ 2% đến 5%|trên 50%]]; gang có [[từ 2% đến 5%|dưới 2%|0%]] carbon.
: c) So với kim loại nguyên chất, hợp kim thường [[cứng hơn|mềm hơn]] và có thể [[khó bị ăn mòn hơn|luôn dễ bị ăn mòn hơn]].
@ Hoạt động 4. Ứng dụng của hợp kim
% Duralumin | Thép không gỉ (inox) | Gang | Thép thường
* Vỏ máy bay (nhẹ, cứng) :: Duralumin
* Dao, thìa, dụng cụ y tế :: Thép không gỉ (inox)
* Nắp cống, bệ máy :: Gang
* Khung nhà, cầu, ốc vít :: Thép thường
! inox: Fe, Cr, Ni và ít C. Duralumin: Al, Cu, Mg, Mn.
@@ II. Luyện tập
@ Bài 1. Sản xuất gang và thép
% Luyện gang | Luyện thép
* Nguyên liệu là quặng sắt, than cốc, chất tạo xỉ :: Luyện gang
* Thổi khí oxygen để oxi hóa bớt C, Si, Mn :: Luyện thép
* Thực hiện trong lò cao :: Luyện gang
@w Bài 2. Tính toán
Tính khối lượng nhôm tách được từ 1 tấn quặng bauxite chứa 51% `Al2O3`, hiệu suất 100%.
> m(Al₂O₃) = 510 kg. Trong 102 kg Al₂O₃ có 54 kg Al. m(Al) = 510 · 54 : 102 = 270 kg.
@@ III. Vận dụng
@w Bài 3. Tái chế nhôm
Tái chế lon nhôm chỉ tốn khoảng 5% năng lượng so với sản xuất nhôm từ quặng. Nêu ý nghĩa và việc em có thể làm.
> Tiết kiệm điện, giảm khai thác quặng, giảm bùn đỏ và khí thải. Có thể thu gom lon riêng, rửa sạch, ép dẹp, đưa đến nơi thu gom tái chế.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Kim loại nào được tách bằng phương pháp điện phân nóng chảy?
= Al
- Fe
- Cu
- Zn
> Kim loại hoạt động mạnh.
? Quặng bauxite là nguyên liệu để sản xuất
= nhôm
- sắt
- kẽm
- đồng
> Thành phần chính Al₂O₃.
? Quặng hematite có thành phần chính là
= `Fe2O3`
- `Fe3O4`
- `Al2O3`
- `ZnS`
> Magnetite là Fe₃O₄.
? Khi luyện gang trong lò cao, chất khử chính là
= CO
- `CO2`
- `O2`
- `N2`
> Fe₂O₃ + 3CO → 2Fe + 3CO₂.
? Thêm cryolite khi điện phân nóng chảy `Al2O3` để
= hạ nhiệt độ nóng chảy của hỗn hợp
- làm tăng lượng nhôm oxide
- tạo ra khí chlorine
- làm nhôm cứng hơn
> Từ hơn 2 000 °C xuống khoảng 950 °C.
? Hợp kim là vật liệu kim loại
= chứa một kim loại cơ bản và một số nguyên tố khác
- chỉ chứa một kim loại nguyên chất
- không chứa kim loại
- luôn lỏng ở nhiệt độ thường
> Ví dụ thép, đồng thau.
? Gang là hợp kim của sắt với carbon, hàm lượng carbon
= từ 2% đến 5%
- dưới 2%
- từ 10% đến 20%
- trên 50%
> Thép dưới 2%.
? Thép không gỉ (inox) chứa thêm nguyên tố chủ yếu nào?
= Cr và Ni
- Au và Ag
- Na và K
- Ca và Mg
> Tạo lớp oxide bảo vệ bền.
? Duralumin là hợp kim có kim loại cơ bản là
= nhôm
- sắt
- đồng
- kẽm
> Nhẹ và cứng, dùng trong máy bay.
? Tính chất nào của gang khiến nó không dùng làm dây thép?
= Giòn
- Dẻo
- Dẫn điện
- Nặng
> Gang dễ gãy khi uốn.
? Kẽm được tách ra từ quặng sphalerite có công thức
= `ZnS`
- `ZnO`
- `ZnCO3`
- `ZnCl2`
> Nung trong oxygen tạo ZnO.
? Ưu điểm của thép so với sắt nguyên chất là
= cứng hơn, bền hơn
- mềm hơn
- dẫn điện tốt hơn
- có màu vàng
> Nguyên tử khác chen vào làm các lớp khó trượt.
? Đồng thau là hợp kim của
= đồng và kẽm
- đồng và thiếc
- sắt và carbon
- nhôm và đồng
> Đồng với thiếc là đồng thanh.
? Khi nung quặng sphalerite, khí thải gây ô nhiễm là
= `SO2`
- `H2`
- `O2`
- `N2`
> 2ZnS + 3O₂ → 2ZnO + 2SO₂.
? Vàng trong tự nhiên thường tồn tại ở dạng
= đơn chất
- oxide
- muối sulfide
- hydroxide
> Vì hoạt động rất yếu.
?ds Xét phương pháp tách kim loại.
+ Na được tách bằng điện phân nóng chảy `NaCl`. > Kim loại hoạt động mạnh.
- Al được tách bằng cách dùng CO khử `Al2O3`. > CO không khử được Al₂O₃.
+ Fe có thể tách bằng CO hoặc C ở nhiệt độ cao. > Nhiệt luyện.
+ Kim loại càng mạnh càng khó tách. > Hợp chất bền.
?ds Xét gang và thép.
+ Đều là hợp kim của sắt với carbon. > Khác nhau ở hàm lượng C.
- Gang dẻo hơn thép. > Gang giòn.
+ Thép được luyện từ gang hoặc thép phế liệu. > Giảm hàm lượng C, tạp chất.
- Thép chứa nhiều carbon hơn gang. > Ít hơn.
?ds Xét việc tái chế kim loại.
+ Giúp tiết kiệm năng lượng. > Nhất là với nhôm.
+ Giúp giảm khai thác quặng. > Bảo vệ môi trường.
- Nhôm tái chế không dùng lại được. > Có thể tái chế nhiều lần.
+ Cần phân loại rác để dễ tái chế. > Giảm chi phí.
?tl Trình bày quá trình luyện gang: nguyên liệu, các phản ứng chính.
> Nguyên liệu: quặng sắt (hematite), than cốc, chất tạo xỉ (đá vôi), không khí nóng.<br>`C + O2 ->[t°] CO2`; `CO2 + C ->[t°] 2CO`; `Fe2O3 + 3CO ->[t°] 2Fe + 3CO2`; `CaCO3 ->[t°] CaO + CO2`; `CaO + SiO2 ->[t°] CaSiO3` (xỉ).<br>Sắt nóng chảy hòa tan carbon và tạp chất thành gang.
?tl Vì sao trong thực tế người ta thường dùng hợp kim hơn kim loại nguyên chất? Cho ba ví dụ.
> Hợp kim thường cứng, bền, khó bị ăn mòn hơn và có thể điều chỉnh tính chất bằng thành phần. Ví dụ: thép làm cầu, nhà; inox làm đồ bếp; duralumin làm máy bay.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Khối lượng Fe tối đa từ 1 tấn `Fe2O3` là
= 700 kg
- 350 kg
- 560 kg
- 800 kg
> 112 : 160 = 70%.
? Khử hoàn toàn 16 g `Fe2O3` bằng CO dư. Khối lượng sắt thu được là
= 11,2 g
- 5,6 g
- 16,8 g
- 8 g
> 0,1 mol tạo 0,2 mol Fe.
? Điện phân nóng chảy 10,2 g `Al2O3` thu được tối đa khối lượng nhôm là
= 5,4 g
- 2,7 g
- 10,8 g
- 4,8 g
> 0,1 mol tạo 0,2 mol Al.
? Dùng C khử 8,1 g ZnO thu được khối lượng kẽm là
= 6,5 g
- 8,1 g
- 13 g
- 3,25 g
> 0,1 mol · 65.
? Từ 1 tấn quặng hematite chứa 80% `Fe2O3`, khối lượng sắt tối đa là
= 560 kg
- 800 kg
- 700 kg
- 448 kg
> 800 · 70%.
? Một loại gang chứa 95% Fe. Để sản xuất 1 tấn gang cần khối lượng `Fe2O3` (hiệu suất 100%) khoảng
= 1,357 tấn
- 0,95 tấn
- 0,665 tấn
- 2,71 tấn
> 0,95 : 0,7.
? Điện phân nóng chảy NaCl tạo ra
= Na và `Cl2`
- NaOH và `H2`
- Na và `O2`
- NaOH và `Cl2`
> 2NaCl → 2Na + Cl₂.
? Để luyện thép, người ta oxi hóa các nguyên tố nào trong gang?
= C, Si, Mn, S, P
- Fe, Al
- Au, Ag
- Na, K
> Tạo oxide dạng khí hoặc xỉ.
? Vàng trang sức 18K (75% vàng) được dùng thay vàng 24K vì
= cứng hơn, khó biến dạng hơn
- dẻo hơn
- nhẹ như nhôm
- chứa nhiều vàng hơn
> Vàng nguyên chất rất mềm.
? Nhẫn vàng 18K nặng 4 g chứa khối lượng vàng là
= 3 g
- 4 g
- 1 g
- 0,75 g
> 4 · 75%.
? Phản ứng nào là phương pháp nhiệt luyện?
= `CuO + H2 ->[t°] Cu + H2O`
- `Fe + CuSO4 -> FeSO4 + Cu`
- `2NaCl ->[đpnc] 2Na + Cl2`
- `2H2O ->[đp] 2H2 + O2`
> Dùng chất khử ở nhiệt độ cao.
? Bùn đỏ là chất thải của quá trình sản xuất
= nhôm oxide từ quặng bauxite
- thép từ gang
- kẽm từ sphalerite
- vàng từ cát
> Có tính kiềm mạnh, cần hồ chứa an toàn.
?ds Khử 32 g `Fe2O3` bằng CO, hiệu suất 90%.
+ Nếu hiệu suất 100% thu được 22,4 g sắt. > 0,2 mol · 2 · 56.
+ Thực tế thu được 20,16 g sắt. > 22,4 · 0,9.
- Khí thoát ra không gây hại. > CO dư rất độc.
+ Sục khí sản phẩm vào nước vôi trong dư thấy kết tủa trắng. > Do CO₂.
?ds Một mẫu thép nặng 10 g đem đốt trong oxygen dư được 0,22 g `CO2`.
+ Số mol `CO2` là 0,005. > 0,22 : 44.
+ Khối lượng carbon là 0,06 g. > 0,005 · 12.
+ Hàm lượng carbon là 0,6%. > 0,06 : 10.
- Mẫu đó là gang. > Dưới 2% nên là thép.
?so Cần bao nhiêu tấn quặng bauxite chứa 50% `Al2O3` để sản xuất 2,7 tấn nhôm, hiệu suất 100%? | 10.2 | tấn
> Cần 5,1 tấn Al₂O₃; 5,1 : 0,5 = 10,2.
?so Khử 23,2 g `Fe3O4` bằng `H2` dư thu được bao nhiêu gam sắt? | 16.8 | g
> 0,1 · 3 · 56 = 16,8.
?so Duralumin chứa 94% nhôm. Một chi tiết máy bay nặng 50 kg có bao nhiêu kg nhôm? | 47 | kg
> 50 · 94% = 47.
?so Tái chế 1 kg nhôm tiết kiệm 14 kWh. Thu gom 500 lon, mỗi lon 15 g thì tiết kiệm bao nhiêu kWh? | 105 | kWh
> 500 · 15 = 7 500 g = 7,5 kg; 7,5 · 14 = 105.
?tl Từ 500 kg quặng sphalerite chứa 77,6% ZnS, viết các phương trình và tính khối lượng kẽm thu được, biết hiệu suất cả quá trình 90%. (Zn = 65, S = 32)
> `2ZnS + 3O2 ->[t°] 2ZnO + 2SO2`; `ZnO + C ->[t°] Zn + CO`.<br>m(ZnS) = 388 kg; 97 kg ZnS cho 65 kg Zn; 388 kg cho 260 kg. Thực tế 260 · 0,9 = 234 kg.
?tl So sánh phương pháp tách nhôm và tách sắt về nguyên liệu, tác nhân, lí do lựa chọn.
> Nhôm: từ bauxite (Al₂O₃), dùng dòng điện (điện phân nóng chảy) vì nhôm hoạt động mạnh, CO hay C không khử được thuận lợi. Sắt: từ hematite (Fe₂O₃), dùng CO ở nhiệt độ cao (nhiệt luyện) vì sắt hoạt động trung bình, cách này rẻ, sản lượng lớn.
# nc | Bài tập vận dụng | Nâng cao | 35
? Dẫn CO dư qua ống đựng hỗn hợp nung nóng gồm CuO, `Al2O3`, `Fe2O3`. Chất rắn sau phản ứng là
= Cu, `Al2O3`, Fe
- Cu, Al, Fe
- CuO, `Al2O3`, Fe
- Cu, Al, `Fe2O3`
> CO không khử được Al₂O₃.
? Khử hoàn toàn 24 g hỗn hợp CuO và `Fe2O3` bằng CO thu được 17,6 g kim loại. Khối lượng CO đã dùng là
= 11,2 g
- 6,4 g
- 22,4 g
- 5,6 g
> O mất 6,4 g = 0,4 mol bằng số mol CO; 0,4 · 28.
? Để sản xuất 1 tấn nhôm cần khoảng 14 000 kWh điện. Nếu giá điện 2 000 đồng/kWh thì tiền điện là
= 28 triệu đồng
- 2,8 triệu đồng
- 280 triệu đồng
- 14 triệu đồng
> Lí do nhà máy nhôm cần điện giá rẻ.
? Nếu điện cực dương trong bể điện phân nhôm làm bằng than chì, phải thay định kì vì
= oxygen sinh ra đốt cháy than chì thành CO, CO₂
- nhôm lỏng hòa tan hết than chì trong vài phút
- than chì bị hút về phía cực âm
- cryolite ăn mòn mọi vật liệu
> Ở nhiệt độ cao C phản ứng với O₂.
?ds Một lò cao dùng 1 000 tấn quặng chứa 64% `Fe2O3`, hiệu suất 95%, gang chứa 95% Fe.
+ Khối lượng `Fe2O3` là 640 tấn. > 1 000 · 64%.
+ Khối lượng sắt thu được là 425,6 tấn. > 640 · 0,7 · 0,95.
+ Khối lượng gang là 448 tấn. > 425,6 : 0,95.
- Lò không thải khí `CO2`. > Thải rất nhiều CO₂.
?so Hỗn hợp 20 g gồm `Fe2O3` và CuO có tỉ lệ khối lượng 4 : 1, khử hoàn toàn bằng `H2`. Tính khối lượng kim loại thu được. (Cu = 64) | 14.4 | g
> Fe₂O₃ 16 g cho 11,2 g Fe; CuO 4 g cho 3,2 g Cu; tổng 14,4.
?tl Nhà máy muốn giảm phát thải `CO2` khi luyện sắt bằng cách dùng khí `H2` thay CO. Viết phương trình, nêu ưu điểm và khó khăn.
> `Fe2O3 + 3H2 ->[t°] 2Fe + 3H2O`. Ưu điểm: sản phẩm là nước, không thải CO₂. Khó khăn: cần lượng lớn hydrogen sản xuất bằng điện tái tạo (hydrogen xanh) giá còn cao, lưu trữ khó, dễ cháy nổ, phải thay đổi công nghệ lò.
?tl Có 100 g hợp kim Cu – Zn (đồng thau). Nêu cách xác định phần trăm khối lượng kẽm bằng dung dịch HCl và tính nếu thu được 12,395 L `H2` (đkc).
> Cho hợp kim ở dạng bột mịn vào HCl dư, chỉ Zn phản ứng: `Zn + 2HCl -> ZnCl2 + H2`. n(H₂) = 0,5 mol, m(Zn) = 32,5 g nên kẽm chiếm 32,5%, đồng 67,5%.
""")
