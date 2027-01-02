from thpt import bai
B = bai("hoa12", 20, "Kim loại trong tự nhiên và phương pháp tách kim loại", "⛏️", """
⛰️ | Kim loại trong tự nhiên | Quặng bauxite, hematite, chalcopyrite, zinc blende
⚡ | Điện phân nóng chảy | Tách kim loại mạnh: Na, Mg, Al
🔥 | Nhiệt luyện, thủy luyện | Tách kim loại trung bình, yếu
♻️ | Tái chế kim loại | Tiết kiệm năng lượng, bảo vệ môi trường
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Kim loại trong tự nhiên
: a) Hầu hết kim loại tồn tại trong tự nhiên ở dạng [[hợp chất|đơn chất|hợp kim]].
: b) Kim loại có thể gặp ở dạng đơn chất là [[vàng, platinum|sắt, nhôm|sodium, magnesium]] vì chúng hoạt động hóa học [[yếu|mạnh]].
: c) Quặng là đất, đá chứa khoáng vật kim loại có trữ lượng [[đủ lớn để khai thác|rất nhỏ]].
@ Hoạt động 2. Ghép quặng với thành phần chính
% `Al2O3·2H2O` | `Fe2O3` | `CuFeS2` | ZnS | `FeS2`
* Bauxite :: `Al2O3·2H2O`
* Hematite :: `Fe2O3`
* Chalcopyrite :: `CuFeS2`
* Zinc blende :: ZnS
* Pyrite :: `FeS2`
@ Hoạt động 3. Nguyên tắc và phương pháp tách kim loại
: a) Nguyên tắc chung: [[khử|oxi hóa]] ion kim loại thành nguyên tử, Mⁿ⁺ + ne → M.
: b) Kim loại mạnh như K, Na, Ca, Mg, Al được tách bằng [[điện phân nóng chảy|nhiệt luyện|thủy luyện]].
: c) Nhiệt luyện: khử [[oxide|muối nitrate]] kim loại ở nhiệt độ cao bằng chất khử như [[C, CO|`O2`, `Cl2`]].
: d) Thủy luyện: hòa tan kim loại hoặc hợp chất bằng dung dịch thích hợp, rồi khử ion kim loại bằng [[kim loại mạnh hơn|kim loại yếu hơn]].
@ Hoạt động 4. Sản xuất nhôm
{{dien_phan('Al₂O₃ và cryolite nóng chảy',k1='Al lỏng',k2='O₂',mau='#fde68a')}}
: a) Cryolite `Na3AlF6` giúp [[hạ nhiệt độ nóng chảy|tăng nhiệt độ nóng chảy|khử `Al2O3`]] của `Al2O3` từ hơn 2 000 °C xuống khoảng 1 000 °C.
: b) Cathode: `Al^3+ + 3e ->` [[Al|`Al2O3`]]. Anode tạo khí [[`O2`|`H2`|`Cl2`]].
: c) Phương trình: `2Al2O3 ->` [[`4Al + 3O2`|`2Al + 3O2`|`4Al + 3O`]].
! kim loại càng mạnh thì ion của nó càng khó bị khử, phải dùng phương pháp tốn nhiều năng lượng hơn.
@@ II. Luyện tập
@ Bài 1. Chọn phương pháp tách kim loại
% Điện phân nóng chảy | Nhiệt luyện | Thủy luyện
* `MgCl2 -> Mg + Cl2` :: Điện phân nóng chảy
* `Fe2O3 + 3CO -> 2Fe + 3CO2` :: Nhiệt luyện
* `Fe + CuSO4 -> FeSO4 + Cu` :: Thủy luyện
* `ZnO + C -> Zn + CO` :: Nhiệt luyện
* `2NaCl -> 2Na + Cl2` :: Điện phân nóng chảy
@w Bài 2. Tách kẽm từ zinc blende
Viết các phương trình tách Zn từ quặng ZnS bằng phương pháp nhiệt luyện. Khí `SO2` sinh ra được xử lí thế nào?
> `2ZnS + 3O2 ->[t°] 2ZnO + 2SO2`; `ZnO + C ->[t°] Zn + CO`.<br>`SO2` được thu lại để sản xuất sulfuric acid, không thải ra không khí vì gây mưa acid.
@@ III. Vận dụng
@w Bài 3. Tái chế lon nhôm
Vì sao nên gom lon nhôm để tái chế? Kể các bước chính của quy trình tái chế kim loại.
> Tái chế nhôm chỉ tốn khoảng 5% năng lượng so với sản xuất từ quặng, giảm khai thác bauxite, giảm khí thải và rác thải, nhôm tái chế nhiều lần vẫn giữ tính chất.<br>Quy trình: thu gom, phân loại; xử lí sơ bộ; phối trộn phế liệu; nấu chảy; tinh chế; đúc, gia công.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong tự nhiên, kim loại nào thường gặp ở dạng đơn chất?
= Au
- Na
- Al
- Mg
> Vàng rất kém hoạt động hóa học.
? Nguyên tắc tách kim loại là
= khử ion kim loại thành nguyên tử
- oxi hóa ion kim loại thành nguyên tử
- oxi hóa kim loại thành ion
- hòa tan kim loại vào nước
> Mⁿ⁺ + ne → M.
? Thành phần chính của quặng bauxite là
= `Al2O3·2H2O`
- `Fe2O3`
- `CuFeS2`
- `CaCO3`
> Bauxite là nguyên liệu sản xuất nhôm.
? Thành phần chính của quặng hematite là
= `Fe2O3`
- `Fe3O4`
- `FeS2`
- `FeCO3`
> `Fe3O4` là magnetite, `FeS2` là pyrite.
? Kim loại nào được tách bằng phương pháp điện phân nóng chảy?
= Na
- Cu
- Fe
- Ag
> Na là kim loại mạnh.
? Phương pháp nhiệt luyện <b>không</b> dùng để tách kim loại nào?
= Ca
- Fe
- Zn
- Pb
> C, CO không khử được CaO thành Ca.
? Chất khử thường dùng trong phương pháp nhiệt luyện là
= C, CO
- `O2`, `Cl2`
- NaOH, HCl
- `CO2`, `H2O`
> Than cốc rẻ, sẵn có.
? Phản ứng nào thuộc phương pháp thủy luyện?
= `Zn + CuSO4 -> ZnSO4 + Cu`
- `CuO + CO ->[t°] Cu + CO2`
- `2NaCl -> 2Na + Cl2`
- `HgS + O2 ->[t°] Hg + SO2`
> Dùng kim loại mạnh hơn khử ion kim loại trong dung dịch.
? Khi điện phân `Al2O3` nóng chảy, cryolite được thêm vào để
= hạ nhiệt độ nóng chảy
- làm chất khử
- tăng khối lượng riêng của nhôm
- ngăn nhôm bị điện phân
> Nhờ vậy tiết kiệm nhiều năng lượng.
? Ở cathode của thùng điện phân nhôm xảy ra quá trình
= `Al^3+ + 3e -> Al`
- `Al -> Al^3+ + 3e`
- `2O^2- -> O2 + 4e`
- `2H2O + 2e -> H2 + 2OH^-`
> Ion `Al^3+` bị khử.
? Quặng chứa `CuFeS2` có tên là
= chalcopyrite
- hematite
- zinc blende
- dolomite
> Đây là quặng đồng phổ biến.
? Khử `Fe2O3` bằng CO ở nhiệt độ cao thu được
= Fe và `CO2`
- Fe và `O2`
- FeO và C
- `FeCO3`
> `Fe2O3 + 3CO ->[t°] 2Fe + 3CO2`.
? Kim loại được tái chế nhiều nhất trên thế giới là
= sắt (thép)
- vàng
- đồng
- kẽm
> Phế liệu sắt thép được nấu lại để luyện thép.
? Lợi ích <b>không</b> đúng của việc tái chế kim loại là
= làm tăng nhu cầu khai thác quặng
- tiết kiệm năng lượng
- giảm rác thải
- giảm phát thải khí nhà kính
> Tái chế làm giảm nhu cầu khai thác quặng.
? Tách Mg từ `MgCl2` bằng cách
= điện phân nóng chảy
- điện phân dung dịch
- dùng Na đẩy trong dung dịch
- dùng CO khử
> Trong dung dịch, nước bị khử trước `Mg^2+`.
? Trong phương pháp thủy luyện tách vàng, quặng vàng được hòa tan bằng dung dịch
= NaCN (có `O2`)
- NaCl
- HCl loãng
- `Na2SO4`
> Vàng tạo phức chất tan, sau đó dùng Zn để tách vàng ra. NaCN rất độc nên nước thải phải được xử lí kĩ.
?ds Xét các phương pháp tách kim loại.
+ Điện phân nóng chảy dùng cho kim loại mạnh. > Na, K, Ca, Mg, Al.
- Nhiệt luyện dùng C khử được `Na2O` để sản xuất Na trong công nghiệp. > Na được sản xuất bằng điện phân NaCl nóng chảy.
+ Cu có thể tách bằng cả ba cách: nhiệt luyện, thủy luyện, điện phân dung dịch. > Cu là kim loại yếu.
- Thủy luyện dùng kim loại yếu hơn để khử ion. > Dùng kim loại mạnh hơn.
?ds Xét sản xuất nhôm.
+ Nguyên liệu là quặng bauxite. > Phải tinh chế để lấy `Al2O3`.
+ Nhôm lỏng thu được ở cathode. > `Al^3+` bị khử.
- Anode bằng than chì không bị hao hụt. > Bị `O2` đốt cháy dần.
- Có thể thay bằng điện phân dung dịch `Al2(SO4)3`. > `Al^3+` không bị khử trong dung dịch.
?ds Xét việc tái chế kim loại.
+ Nhôm tái chế nhiều lần vẫn giữ tính chất. > Vì vậy nhôm rất đáng tái chế.
- Tái chế nhôm tốn nhiều năng lượng hơn sản xuất từ quặng. > Ít hơn nhiều.
+ Bước đầu tiên là thu gom, phân loại. > Để giảm tạp chất.
- Đốt dây điện ngoài trời để lấy đồng là cách làm an toàn. > Sinh khí độc như dioxin, HCl.
?tl Nêu nguyên tắc và ba phương pháp tách kim loại, mỗi phương pháp viết một phương trình.
> Nguyên tắc: khử ion kim loại thành nguyên tử. Điện phân nóng chảy: `MgCl2 -> Mg + Cl2`. Nhiệt luyện: `Fe2O3 + 3CO ->[t°] 2Fe + 3CO2`. Thủy luyện: `Fe + CuSO4 -> FeSO4 + Cu`. (Có thể nêu thêm điện phân dung dịch: `CuCl2 -> Cu + Cl2`.)
?tl Vì sao trong tự nhiên kim loại mạnh chỉ tồn tại ở dạng hợp chất?
> Kim loại mạnh có tính khử mạnh, dễ tác dụng với oxygen, nước và các chất khác trong môi trường nên chuyển thành hợp chất (muối, oxide).
# lt | Luyện tập tổng hợp | Trung bình | 40
? Dẫn khí CO dư qua hỗn hợp `Al2O3`, MgO, CuO, `Fe2O3` nung nóng. Chất rắn thu được gồm
= `Al2O3`, MgO, Cu, Fe
- Al, Mg, Cu, Fe
- `Al2O3`, Mg, Cu, Fe
- Al, MgO, Cu, Fe
> CO không khử được oxide của kim loại mạnh như Al, Mg.
? Khử hoàn toàn 16 g `Fe2O3` bằng CO dư thu được khối lượng Fe là
= 11,2 g
- 5,6 g
- 22,4 g
- 8,4 g
> n(`Fe2O3`) = 0,1 mol, n(Fe) = 0,2 mol, m = 11,2 g.
? Để tách Cu từ dung dịch `CuSO4` theo phương pháp thủy luyện, kim loại phù hợp nhất là
= Fe
- Na
- Ag
- Ca
> Fe rẻ, khử được `Cu^2+`. Na, Ca tác dụng với nước; Ag yếu hơn Cu.
? Dãy kim loại đều có thể tách bằng cách dùng CO khử oxide là
= Fe, Cu, Pb
- Al, Fe, Cu
- Mg, Zn, Fe
- Ca, Cu, Ni
> Al, Mg, Ca là kim loại mạnh.
? Điện phân nóng chảy 5,85 g NaCl hoàn toàn, thể tích `Cl2` (đkc) thu được là
= 1,2395 L
- 2,479 L
- 0,620 L
- 1,12 L
> n(NaCl) = 0,1 mol, n(`Cl2`) = 0,05 mol.
? Một loại quặng hematite chứa 80% `Fe2O3`. Khối lượng Fe có trong 1 tấn quặng này là
= 0,56 tấn
- 0,80 tấn
- 0,70 tấn
- 0,28 tấn
> 0,8·112/160 = 0,56 tấn.
? Từ dung dịch `MgCl2`, cách nào thu được Mg?
= Cô cạn rồi điện phân nóng chảy `MgCl2` khan
- Điện phân trực tiếp dung dịch
- Cho Na vào dung dịch
- Dẫn CO qua dung dịch
> Cô cạn cần có mặt khí HCl để muối không bị thủy phân.
? Phản ứng nào <b>không</b> dùng để tách kim loại theo nguyên tắc khử ion kim loại?
= `Cu + 2FeCl3 -> CuCl2 + 2FeCl2`
- `H2 + CuO ->[t°] Cu + H2O`
- `Fe + CuSO4 -> FeSO4 + Cu`
- `2Al2O3 -> 4Al + 3O2`
> Phản ứng này không tạo ra kim loại.
? Trong thực tế, để thu được đồng tinh khiết 99,99% từ đồng thô, người ta dùng
= điện phân dung dịch với anode là đồng thô
- nhiệt luyện bằng CO
- cho đồng thô tác dụng với HCl
- điện phân nóng chảy CuO
> Tạp chất ở lại dung dịch hoặc lắng thành bùn.
? 1 tấn nhôm sản xuất từ quặng cần khoảng 15 000 kWh, tái chế chỉ cần khoảng 5% năng lượng đó (số liệu gần đúng). Năng lượng cần để tái chế 1 tấn nhôm là
= 750 kWh
- 14 250 kWh
- 7 500 kWh
- 75 kWh
> 15 000·0,05 = 750 kWh.
?ds Tách kim loại từ hỗn hợp CuO, `Fe2O3` bằng khí `H2` dư, nung nóng.
+ Thu được hỗn hợp Cu và Fe. > Cả hai oxide đều bị khử.
+ Cho hỗn hợp kim loại vào HCl dư thì tách được Cu. > Fe tan, Cu không tan.
- 0,1 mol CuO và 0,1 mol `Fe2O3` cần 0,3 mol `H2`. > Cần 0,1 + 0,3 = 0,4 mol.
- Thay `H2` bằng `CO2` vẫn được. > `CO2` không có tính khử.
?ds Một thùng điện phân nhôm.
+ Sản xuất 2,7 tấn Al theo lí thuyết cần 5,1 tấn `Al2O3`. > 2,7·102/54 = 5,1.
- Ở anode thu được `O2` tinh khiết trong thực tế. > Lẫn CO, `CO2` do anode than chì cháy.
+ Nên đặt nhà máy gần nguồn điện lớn. > Điện phân tốn rất nhiều điện.
- Bùn đỏ từ quá trình tinh chế bauxite không gây hại. > Bùn đỏ có tính kiềm, phải chứa trong hồ chống thấm.
?so Khử hoàn toàn 8 g CuO bằng `H2` dư thu được bao nhiêu gam Cu? (Cu = 64, O = 16) | 6.4 | g
> n(CuO) = 0,1 mol, m(Cu) = 6,4 g.
?so Nung một tấn quặng chứa 77,6% ZnS rồi khử bằng than cốc, hiệu suất cả quá trình 100%. Khối lượng Zn thu được là bao nhiêu kg? (Zn = 65, S = 32) | 520 | kg
> m(ZnS) = 776 kg. m(Zn) = 776·65/97 = 520 kg.
?so Cho 5,6 g Fe vào dung dịch `CuSO4` dư, phản ứng hoàn toàn. Khối lượng Cu thu được là bao nhiêu gam? (Fe = 56, Cu = 64) | 6.4 | g
> n(Cu) = n(Fe) = 0,1 mol, m = 6,4 g.
?so Có bao nhiêu kim loại trong dãy K, Mg, Al, Zn, Fe, Cu, Ag có thể tách bằng cách điện phân dung dịch muối? | 4 |
> Zn, Fe, Cu, Ag: 4 kim loại. K, Mg, Al phải điện phân nóng chảy.
?tl Dẫn V lít khí CO (đkc) qua ống đựng 23,2 g `Fe3O4` nung nóng, phản ứng vừa đủ tạo Fe và `CO2`. Tính V và khối lượng Fe.
> `Fe3O4 + 4CO ->[t°] 3Fe + 4CO2`. n(`Fe3O4`) = 0,1 mol, n(CO) = 0,4 mol, V = 9,916 L. n(Fe) = 0,3 mol, m = 16,8 g.
# nc | Vận dụng, nâng cao | Nâng cao | 35
? Dẫn CO dư qua m gam hỗn hợp CuO và `Fe2O3` nung nóng, khí thoát ra cho vào nước vôi trong dư được 40 g kết tủa. Khối lượng chất rắn giảm
= 6,4 g
- 4,0 g
- 17,6 g
- 11,2 g
> n(`CO2`) = 0,4 mol = n(O trong oxide), giảm 0,4·16 = 6,4 g.
? Khử 4,64 g một oxide sắt bằng CO dư thu được 3,36 g Fe. Công thức oxide là
= `Fe3O4`
- FeO
- `Fe2O3`
- `FeO2`
> n(Fe) = 0,06; n(O) = (4,64 – 3,36)/16 = 0,08. Tỉ lệ 3 : 4.
? Từ 1,84 tấn quặng chalcopyrite nguyên chất (`CuFeS2`, M = 184), khối lượng Cu tối đa thu được là
= 0,64 tấn
- 0,32 tấn
- 1,28 tấn
- 0,46 tấn
> 1,84·64/184 = 0,64 tấn.
? Trong quặng vàng, vàng được tách bằng phương pháp thủy luyện theo `Zn + 2[Au(CN)2]^- -> [Zn(CN)4]^2- + 2Au`. Vai trò của Zn là
= chất khử
- chất oxi hóa
- chất tạo môi trường
- chất xúc tác
> Zn nhường electron cho vàng có số oxi hóa +1.
?ds Hỗn hợp X gồm 0,1 mol `Fe2O3` và 0,1 mol CuO tác dụng với CO dư, nung nóng.
+ Khối lượng kim loại thu được là 17,6 g. > 11,2 + 6,4 = 17,6 g.
+ Thể tích CO phản ứng là 9,916 L (đkc). > n(CO) = 0,3 + 0,1 = 0,4 mol.
- Khối lượng `CO2` thu được là 13,2 g. > 0,4·44 = 17,6 g.
- Cho kim loại thu được vào HCl dư có 0,3 mol `H2`. > Chỉ Fe phản ứng: 0,2 mol `H2`.
?so Một nhà máy điện phân `Al2O3` nóng chảy thu được 54 tấn Al mỗi ngày. Nếu toàn bộ oxygen đốt cháy anode than chì thành `CO2`, khối lượng than chì tiêu hao mỗi ngày là bao nhiêu tấn? (Al = 27, C = 12) | 18 | tấn
> `2Al2O3 + 3C -> 4Al + 3CO2`: 108 tấn Al ứng với 36 tấn C. Với 54 tấn Al: 18 tấn.
?so Khai thác 1 tấn quặng vàng thu được 5 g vàng, còn 1 tấn điện thoại cũ chứa khoảng 300 g vàng (số liệu gần đúng), hiệu suất thu hồi từ điện thoại là 95%. Lượng vàng thu được từ 1 tấn điện thoại gấp bao nhiêu lần từ 1 tấn quặng? | 57 | lần
> 300·0,95/5 = 285/5 = 57 lần.
?tl Nêu sơ đồ và viết phương trình tách riêng Cu, Fe, Al ra khỏi hỗn hợp bột CuO, `Fe2O3`, `Al2O3` (các chất khác tự chọn).
> Cho hỗn hợp vào dung dịch NaOH dư: `Al2O3 + 2NaOH + 3H2O -> 2Na[Al(OH)4]`, lọc. Dung dịch thu được sục `CO2` dư được `Al(OH)3`, nung thành `Al2O3`, điện phân nóng chảy được Al. Phần không tan (CuO, `Fe2O3`) khử bằng `H2` dư, nung nóng được Cu và Fe. Cho hỗn hợp vào HCl dư: Cu không tan, lọc lấy Cu. Dung dịch `FeCl2` tác dụng với NaOH, nung kết tủa trong không khí được `Fe2O3`, khử bằng `H2` được Fe.
?tl Rác thải điện tử được ví như "mỏ quặng đô thị". Giải thích và nêu hai rủi ro khi tháo dỡ thủ công.
> Rác điện tử chứa Cu, Au, Ag, Pd với hàm lượng cao hơn nhiều quặng tự nhiên, thu hồi được sẽ tiết kiệm tài nguyên và năng lượng. Rủi ro: đốt nhựa, dây điện sinh khí độc; chì, thủy ngân, cadmium và acid ngấm vào đất, nước, gây hại cho người làm và môi trường. Cần giao cho cơ sở có công nghệ xử lí.
""")
