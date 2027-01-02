from h10 import bai
B = bai(16, "Ôn tập chương 4", "📒", """
🗂️ | Hệ thống kiến thức | Số oxi hóa, chất khử, chất oxi hóa
⚖️ | Cân bằng phản ứng | Luyện phương pháp thăng bằng electron
🧮 | Bảo toàn electron | Tính toán với kim loại, acid, chuẩn độ
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Điền vào bảng tổng kết
: a) Chất khử: [[nhường electron|nhận electron]], số oxi hóa [[tăng|giảm]], tham gia quá trình [[oxi hóa|khử]].
: b) Chất oxi hóa: [[nhận electron|nhường electron]], số oxi hóa [[giảm|tăng]], tham gia quá trình [[khử|oxi hóa]].
: c) Trong một phản ứng, quá trình oxi hóa và quá trình khử luôn xảy ra [[đồng thời|lần lượt|riêng rẽ]].
! “khử cho – o nhận”: chất khử cho electron, chất oxi hóa nhận electron.
@ Hoạt động 2. Nhớ lại quy tắc số oxi hóa
: a) Số oxi hóa của Fe trong kim loại Fe là [[0|+2|+3]]; của Cl trong `Cl2` là [[0|−1|+1]].
: b) Trong `KClO3`, số oxi hóa của Cl là [[+5|+3|−1]]; trong `HClO4` là [[+7|+5|+8]].
: c) Trong ion `Cr2O7^2-`, số oxi hóa của Cr là [[+6|+7|+3]].
: d) Trong `CaH2`, số oxi hóa của H là [[−1|+1|0]].
@ Hoạt động 3. Loại phản ứng và sự thay đổi số oxi hóa
% Luôn là oxi hóa – khử | Có thể là oxi hóa – khử hoặc không | Không phải oxi hóa – khử
* Phản ứng thế (kim loại đẩy kim loại trong muối) :: Luôn là oxi hóa – khử
* Phản ứng phân hủy :: Có thể là oxi hóa – khử hoặc không
* Phản ứng hóa hợp :: Có thể là oxi hóa – khử hoặc không
* Phản ứng trao đổi, trung hòa :: Không phải oxi hóa – khử
! phản ứng có đơn chất tham gia hoặc tạo thành thường là phản ứng oxi hóa – khử.
@ Hoạt động 4. Cân bằng có môi trường
Xét phản ứng: `KMnO4 + FeSO4 + H2SO4 -> Fe2(SO4)3 + MnSO4 + K2SO4 + H2O`
: a) Mn giảm từ [[+7|+6|+5]] xuống [[+2|+4|0]], mỗi nguyên tử Mn nhận [[5|3|7]] electron.
: b) Fe tăng từ +2 lên [[+3|+4|+6]], hai nguyên tử Fe nhường [[2|1|3]] electron.
: c) Hệ số của `KMnO4` là [[2|1|5]], của `FeSO4` là [[10|5|2]], của `H2SO4` là [[8|4|10]].
: d) `H2SO4` đóng vai trò [[môi trường|chất khử|chất oxi hóa]].
! `2KMnO4 + 10FeSO4 + 8H2SO4 -> 5Fe2(SO4)3 + 2MnSO4 + K2SO4 + 8H2O`
@@ II. Luyện tập
@w Bài 1. Cân bằng ba phương trình
Lập phương trình hóa học bằng phương pháp thăng bằng electron:<br>a) `P + O2 ->[t°] P2O5`<br>b) `H2S + O2 ->[t°] SO2 + H2O`<br>c) `KClO3 + HCl -> KCl + Cl2 + H2O`
> a) P (0) → P (+5) + 5e (nhân 4); `O2` + 4e → 2O (−2) (nhân 5): `4P + 5O2 ->[t°] 2P2O5`.<br>b) S (−2) → S (+4) + 6e (nhân 2); `O2` + 4e → 2O (−2) (nhân 3): `2H2S + 3O2 ->[t°] 2SO2 + 2H2O`.<br>c) Cl (+5) + 5e → Cl (0) (nhân 1); Cl (−1) → Cl (0) + 1e (nhân 5): `KClO3 + 6HCl -> KCl + 3Cl2 + 3H2O` (5 HCl bị oxi hóa, 1 HCl tạo muối KCl).
@ Bài 2. Bảo toàn electron
Cho 6,5 g Zn phản ứng hết với dung dịch HCl.
: a) Số mol Zn là [[0,1|0,2|0,65]] mol, số mol electron nhường là [[0,2|0,1|0,4]] mol.
: b) Số mol `H2` tạo thành là [[0,1|0,2|0,05]] mol, thể tích ở đkc là [[2,479|2,24|4,958]] L.
! bảo toàn electron: tổng số mol electron nhường = tổng số mol electron nhận.
@@ III. Vận dụng
@w Bài 3. Muối iodine
Để bổ sung iodine cho cơ thể, người ta trộn một lượng nhỏ `KIO3` vào muối ăn. Để kiểm tra hàm lượng, người ta cho mẫu muối tác dụng với KI trong môi trường acid: `KIO3 + KI + H2SO4 -> I2 + K2SO4 + H2O`. Hãy lập phương trình hóa học và chỉ rõ chất oxi hóa, chất khử.
> I trong `KIO3` giảm từ +5 xuống 0 (nhận 5e): `KIO3` là chất oxi hóa.<br>I trong KI tăng từ −1 lên 0 (nhường 1e): KI là chất khử.<br>`KIO3 + 5KI + 3H2SO4 -> 3I2 + 3K2SO4 + 3H2O`
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Chất oxi hóa là chất
= nhận electron, có số oxi hóa giảm
- nhường electron, có số oxi hóa tăng
- nhận electron, có số oxi hóa tăng
- nhường electron, có số oxi hóa giảm
> Nhận thêm electron (mang điện âm) nên số oxi hóa giảm.
? Trong phản ứng `Zn + 2AgNO3 -> Zn(NO3)2 + 2Ag`, ion `Ag^+`
= bị khử
- bị oxi hóa
- nhường electron
- đóng vai trò môi trường
> `Ag^+ + 1e -> Ag`: nhận electron, là chất oxi hóa, bị khử.
? Số oxi hóa của carbon trong `CH4`, CO, `CO2` lần lượt là
= −4, +2, +4
- +4, +2, −4
- −4, −2, +4
- +4, −2, −4
> `CH4`: x + 4 = 0; CO: x − 2 = 0; `CO2`: x − 4 = 0.
? Số oxi hóa của P trong ion `PO4^3-` là
= +5
- +3
- −3
- +8
> x + 4 · (−2) = −3 nên x = +5.
? Hợp chất nào sau đây có nguyên tố oxygen mang số oxi hóa +2?
= `OF2`
- `H2O`
- `Na2O2`
- `CO2`
> F có số oxi hóa −1 nên O trong `OF2` là +2.
? Phản ứng nào sau đây là phản ứng oxi hóa – khử?
= `2Al + 6HCl -> 2AlCl3 + 3H2`
- `Al2O3 + 6HCl -> 2AlCl3 + 3H2O`
- `Al(OH)3 + 3HCl -> AlCl3 + 3H2O`
- `AlCl3 + 3NaOH -> Al(OH)3 + 3NaCl`
> Al tăng từ 0 lên +3, H giảm từ +1 xuống 0. Ba phản ứng còn lại không có sự thay đổi số oxi hóa.
? Phản ứng phân hủy nào sau đây <b>không</b> phải là phản ứng oxi hóa – khử?
= `2Fe(OH)3 ->[t°] Fe2O3 + 3H2O`
- `2KClO3 ->[t°] 2KCl + 3O2`
- `2H2O ->[điện phân] 2H2 + O2`
- `2HgO ->[t°] 2Hg + O2`
> Fe giữ số oxi hóa +3, O là −2, H là +1.
? Cho quá trình: N (+5) + 3e → N (+2). Đây là quá trình
= khử
- oxi hóa
- nhường electron
- trao đổi ion
> Nhận electron là quá trình khử.
? Chất nào sau đây vừa có thể là chất oxi hóa, vừa có thể là chất khử (xét nguyên tố S)?
= `SO2`
- `H2S`
- `H2SO4`
- `SO3`
> S trong `SO2` có số oxi hóa +4, là mức trung gian giữa −2 và +6.
? Trong phản ứng `2Na + 2H2O -> 2NaOH + H2`, chất oxi hóa là
= `H2O`
- Na
- NaOH
- `H2`
> H trong nước giảm từ +1 xuống 0.
? Khi `Cl2` chuyển thành 2 ion `Cl^-`, mỗi phân tử `Cl2` đã
= nhận 2 electron
- nhường 2 electron
- nhận 1 electron
- nhường 1 electron
> `Cl2 + 2e -> 2Cl^-`.
? Nguyên tử kim loại khi tham gia phản ứng hóa học thường đóng vai trò
= chất khử
- chất oxi hóa
- chất môi trường
- chất xúc tác
> Kim loại dễ nhường electron.
? Tổng số oxi hóa của tất cả các nguyên tử trong phân tử `K2Cr2O7` bằng
= 0
- +6
- +12
- −14
> Trong phân tử trung hòa, tổng số oxi hóa luôn bằng 0.
? Sự cháy của cồn: `C2H5OH + 3O2 ->[t°] 2CO2 + 3H2O`. Chất khử là
= `C2H5OH`
- `O2`
- `CO2`
- `H2O`
> C tăng số oxi hóa (trung bình từ −2 lên +4), `O2` là chất oxi hóa.
?ds Cho các chất: `H2S`, S, `SO2`, `H2SO4`.
+ Số oxi hóa cao nhất của S trong dãy là +6. > Đó là S trong `H2SO4`.
- `H2S` có thể là chất oxi hóa nhờ nguyên tố S. > S trong `H2S` ở mức thấp nhất (−2) nên chỉ thể hiện tính khử.
+ Đơn chất S vừa có tính oxi hóa vừa có tính khử. > Số oxi hóa 0 là mức trung gian.
- Từ `SO2` thành `H2SO4` là quá trình khử. > S tăng từ +4 lên +6: quá trình oxi hóa.
?ds Cho phản ứng `3Mg + 2FeCl3 -> 3MgCl2 + 2Fe` (Mg dư).
+ Mg là chất khử. > Mg tăng từ 0 lên +2.
+ Ion `Fe^3+` bị khử. > Fe giảm từ +3 xuống 0.
- Ion `Cl^-` là chất oxi hóa. > Cl không thay đổi số oxi hóa.
- 1 mol Mg nhường 3 mol electron. > 1 mol Mg nhường 2 mol electron.
?tl Nêu các bước lập phương trình hóa học của phản ứng oxi hóa – khử theo phương pháp thăng bằng electron.
> Bước 1: xác định số oxi hóa của các nguyên tố có sự thay đổi, tìm chất khử, chất oxi hóa.<br>Bước 2: viết quá trình oxi hóa, quá trình khử.<br>Bước 3: tìm hệ số thích hợp sao cho tổng electron nhường bằng tổng electron nhận.<br>Bước 4: đặt hệ số vào sơ đồ phản ứng, cân bằng các nguyên tố còn lại và kiểm tra.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho các phản ứng: (1) `CaO + H2O -> Ca(OH)2`; (2) `2NO2 + 2NaOH -> NaNO3 + NaNO2 + H2O`; (3) `Fe3O4 + 8HCl -> FeCl2 + 2FeCl3 + 4H2O`; (4) `4Fe(OH)2 + O2 + 2H2O -> 4Fe(OH)3`. Số phản ứng oxi hóa – khử là
= 2
- 1
- 3
- 4
> Phản ứng (2): N từ +4 thành +5 và +3. Phản ứng (4): Fe từ +2 lên +3, O từ 0 xuống −2. Ở (3), `Fe3O4` chứa sẵn Fe (+2) và Fe (+3).
? Hệ số của `O2` khi cân bằng phương trình `FeS2 + O2 ->[t°] Fe2O3 + SO2` (nguyên, tối giản) là
= 11
- 4
- 8
- 13
> `4FeS2 + 11O2 ->[t°] 2Fe2O3 + 8SO2`.
? Trong phương trình `3Cl2 + 6KOH ->[t°] 5KCl + KClO3 + 3H2O`, tỉ lệ số nguyên tử Cl bị khử và số nguyên tử Cl bị oxi hóa là
= 5 : 1
- 1 : 5
- 3 : 1
- 1 : 1
> 5 nguyên tử Cl giảm xuống −1 (bị khử), 1 nguyên tử Cl tăng lên +5 (bị oxi hóa).
? Cho phản ứng `K2Cr2O7 + HCl -> KCl + CrCl3 + Cl2 + H2O`. Khi 1 phân tử `K2Cr2O7` phản ứng, số phân tử HCl bị oxi hóa là
= 6
- 14
- 8
- 3
> `K2Cr2O7 + 14HCl -> 2KCl + 2CrCl3 + 3Cl2 + 7H2O`: 14 HCl, trong đó 6 HCl bị oxi hóa thành 3 `Cl2`.
? Cho 0,1 mol mỗi kim loại Na, Mg, Al tác dụng với HCl dư. Kim loại nhường nhiều electron nhất là
= Al
- Na
- Mg
- ba kim loại như nhau
> Số mol electron: Na 0,1; Mg 0,2; Al 0,3.
? Cho 4,8 g Mg phản ứng hoàn toàn với `O2` dư. Số mol electron mà `O2` nhận là
= 0,4 mol
- 0,2 mol
- 0,1 mol
- 0,8 mol
> n(Mg) = 0,2 mol, nhường 0,4 mol e, bằng số mol e mà `O2` nhận.
? Phản ứng nào sau đây HCl thể hiện tính oxi hóa?
= `Fe + 2HCl -> FeCl2 + H2`
- `NaOH + HCl -> NaCl + H2O`
- `MnO2 + 4HCl ->[t°] MnCl2 + Cl2 + 2H2O`
- `AgNO3 + HCl -> AgCl + HNO3`
> H trong HCl giảm từ +1 xuống 0. Ở phản ứng với `MnO2`, HCl thể hiện tính khử.
? Cho sơ đồ: `S ->[(1)] SO2 ->[(2)] SO3 ->[(3)] H2SO4`. Các giai đoạn là phản ứng oxi hóa – khử gồm
= (1) và (2)
- (2) và (3)
- (1) và (3)
- cả ba giai đoạn
> (1) S từ 0 lên +4; (2) từ +4 lên +6; (3) `SO3 + H2O -> H2SO4`, S giữ +6.
? Cho 2,8 g Fe phản ứng vừa đủ với V lít `Cl2` (đkc). Giá trị gần nhất của V là
= 1,86
- 1,24
- 3,72
- 2,48
> n(Fe) = 0,05 mol; `2Fe + 3Cl2 ->[t°] 2FeCl3` nên n(`Cl2`) = 0,075 mol; V = 0,075 · 24,79 ≈ 1,86 (L).
? Hệ số nguyên tối giản của `H2O` trong phương trình `Zn + HNO3 -> Zn(NO3)2 + N2O + H2O` là
= 5
- 4
- 10
- 3
> Zn nhường 2e (nhân 4), 2N (+5) + 8e → 2N (+1) (nhân 1): `4Zn + 10HNO3 -> 4Zn(NO3)2 + N2O + 5H2O`.
?ds Cho phản ứng: `2KMnO4 + 5H2O2 + 3H2SO4 -> 2MnSO4 + K2SO4 + 5O2 + 8H2O`.
+ `H2O2` là chất khử. > O trong `H2O2` tăng từ −1 lên 0.
+ Mỗi phân tử `H2O2` nhường 2 electron. > Hai nguyên tử O, mỗi nguyên tử nhường 1e.
- `H2SO4` là chất oxi hóa. > S giữ số oxi hóa +6, `H2SO4` là môi trường.
- Khi 0,02 mol `KMnO4` phản ứng thì sinh ra 0,02 mol `O2`. > n(`O2`) = 0,02 · 5 : 2 = 0,05 (mol).
?ds Trong acquy chì khi phóng điện: `Pb + PbO2 + 2H2SO4 -> 2PbSO4 + 2H2O`.
+ Pb là chất khử. > Pb tăng từ 0 lên +2.
+ `PbO2` là chất oxi hóa. > Pb trong `PbO2` giảm từ +4 xuống +2.
- Nguyên tố S bị khử. > S giữ số oxi hóa +6.
- Nồng độ `H2SO4` trong acquy tăng lên khi phóng điện. > `H2SO4` bị tiêu thụ và nước sinh ra nên nồng độ giảm.
?so Cho 0,4 mol Al phản ứng hết với dung dịch `HNO3` loãng tạo sản phẩm khử duy nhất là `N2O`. Tính số mol `N2O`. | 0.15 | mol
> n(e) = 1,2 mol; 2N (+5) + 8e → 2N (+1) nên n(`N2O`) = 1,2 : 8 = 0,15 (mol).
?so Tổng hệ số (nguyên, tối giản) của các chất trong phương trình `H2S + KMnO4 + H2SO4 -> S + MnSO4 + K2SO4 + H2O` là bao nhiêu? | 26 |
> `5H2S + 2KMnO4 + 3H2SO4 -> 5S + 2MnSO4 + K2SO4 + 8H2O`; 5 + 2 + 3 + 5 + 2 + 1 + 8 = 26.
?so Khử hoàn toàn 16 g `Fe2O3` bằng CO dư ở nhiệt độ cao. Tính số mol CO đã phản ứng. | 0.3 | mol
> n(`Fe2O3`) = 0,1 mol; `Fe2O3 + 3CO ->[t°] 2Fe + 3CO2` nên n(CO) = 0,3 (mol).
?so Hòa tan hết m gam Cu trong dung dịch `H2SO4` đặc, nóng thu được 3,7185 L khí `SO2` (đkc, sản phẩm khử duy nhất). Tính m. | 9.6 | g
> n(`SO2`) = 3,7185 : 24,79 = 0,15 mol; nhận 0,3 mol e nên n(Cu) = 0,15 mol; m = 0,15 · 64 = 9,6 (g).
?tl Cho phản ứng: `Fe3O4 + HNO3 -> Fe(NO3)3 + NO + H2O`. Lập phương trình hóa học bằng phương pháp thăng bằng electron.
> Trong `Fe3O4`, tổng số oxi hóa của 3 Fe là +8, sau phản ứng là +9 nên mỗi `Fe3O4` nhường 1e (nhân 3); N (+5) + 3e → N (+2) (nhân 1).<br>`3Fe3O4 + 28HNO3 -> 9Fe(NO3)3 + NO + 14H2O`
?tl Cho 8,3 g hỗn hợp Al và Fe tác dụng hết với dung dịch HCl dư thu được 6,1975 L khí `H2` (đkc). Tính khối lượng mỗi kim loại.
> n(`H2`) = 6,1975 : 24,79 = 0,25 mol, n(e) = 0,5 mol.<br>27x + 56y = 8,3 và 3x + 2y = 0,5, suy ra x = 0,1; y = 0,1.<br>m(Al) = 2,7 g; m(Fe) = 5,6 g.
# nc | Bài tập vận dụng | Nâng cao | 40
? Hòa tan hết 0,1 mol Fe và 0,1 mol Cu bằng dung dịch `HNO3` đặc, nóng, dư. Số mol `NO2` (sản phẩm khử duy nhất) là
= 0,5 mol
- 0,4 mol
- 0,2 mol
- 0,25 mol
> n(e) = 3 · 0,1 + 2 · 0,1 = 0,5 mol; N (+5) + 1e → N (+4) nên n(`NO2`) = 0,5 mol.
? Cho 13 g kim loại M (hóa trị II) tan hết trong dung dịch `HNO3` loãng, thu được 0,05 mol `N2O` là sản phẩm khử duy nhất. Kim loại M là
= Zn
- Mg
- Cu
- Fe
> n(e) = 8 · 0,05 = 0,4 mol, n(M) = 0,2 mol, M = 13 : 0,2 = 65: Zn.
? Giai đoạn đầu của quá trình sản xuất nitric acid là `4NH3 + 5O2 ->[t°, xt] 4NO + 6H2O`. Coi không khí chứa 21% `O2` về thể tích. Để phản ứng vừa đủ với 1 thể tích `NH3` cần số thể tích không khí (cùng điều kiện) khoảng
= 5,95
- 1,25
- 4,76
- 6,25
> 1 thể tích `NH3` cần 1,25 thể tích `O2`; không khí: 1,25 : 0,21 ≈ 5,95.
?ds Cho m gam hỗn hợp X gồm 0,1 mol Mg và 0,2 mol Zn phản ứng hoàn toàn với hỗn hợp khí `O2` và `Cl2` (vừa đủ) thu được 31,2 g hỗn hợp muối và oxide.
+ Giá trị của m là 15,4. > 0,1 · 24 + 0,2 · 65 = 15,4 (g).
+ Tổng số mol electron kim loại nhường là 0,6 mol. > 2 · 0,1 + 2 · 0,2 = 0,6 (mol).
- Khối lượng hỗn hợp khí đã phản ứng là 15,4 g. > 31,2 − 15,4 = 15,8 (g).
+ Số mol `Cl2` là 0,2 mol và số mol `O2` là 0,05 mol. > 2x + 4y = 0,6 và 71x + 32y = 15,8 cho x = 0,2; y = 0,05.
?so Chuẩn độ 10 mL dung dịch `H2O2` cần vừa đủ 20 mL dung dịch `KMnO4` 0,1 M (trong `H2SO4`): `2KMnO4 + 5H2O2 + 3H2SO4 -> K2SO4 + 2MnSO4 + 5O2 + 8H2O`. Tính nồng độ mol của `H2O2`. | 0.5 | M
> n(`KMnO4`) = 0,002 mol; n(`H2O2`) = 0,002 · 5 : 2 = 0,005 mol; C = 0,005 : 0,01 = 0,5 (M).
?so Dẫn khí CO dư qua 24 g hỗn hợp CuO và `Fe2O3` có số mol bằng nhau, nung nóng đến phản ứng hoàn toàn. Tính khối lượng chất rắn thu được (gam). | 17.6 | g
> 80x + 160x = 24 nên x = 0,1 mol. n(O bị lấy) = 0,1 + 0,3 = 0,4 mol; m = 24 − 0,4 · 16 = 17,6 (g).
?tl Để xác định nồng độ cồn trong máu, người ta dùng phản ứng `C2H5OH + 2K2Cr2O7 + 8H2SO4 -> 2CO2 + 2Cr2(SO4)3 + 2K2SO4 + 11H2O`. Chuẩn độ 25 g huyết tương của một lái xe cần 20 mL dung dịch `K2Cr2O7` 0,01 M. Tính phần trăm khối lượng `C2H5OH` trong huyết tương.
> n(`K2Cr2O7`) = 0,02 · 0,01 = 0,0002 mol.<br>n(`C2H5OH`) = 0,0002 : 2 = 0,0001 mol; m = 0,0001 · 46 = 0,0046 g.<br>C% = 0,0046 : 25 · 100% = 0,0184%.
?tl Có hai cách điều chế `CuSO4` từ Cu: (1) `Cu + O2 + H2SO4 loãng -> CuSO4 + H2O`; (2) `Cu + H2SO4 đặc ->[t°] CuSO4 + SO2 + H2O`. Lập phương trình hóa học, chỉ rõ chất oxi hóa, chất khử. Cách nào tiết kiệm acid và ít gây ô nhiễm hơn?
> (1) `2Cu + O2 + 2H2SO4 -> 2CuSO4 + 2H2O`: Cu là chất khử, `O2` là chất oxi hóa.<br>(2) `Cu + 2H2SO4 ->[t°] CuSO4 + SO2 + 2H2O`: Cu là chất khử, `H2SO4` đặc là chất oxi hóa.<br>Để tạo 1 mol `CuSO4`, cách (1) cần 1 mol `H2SO4`, cách (2) cần 2 mol và sinh ra khí `SO2` độc. Cách (1) tiết kiệm acid và ít ô nhiễm hơn.
?tl Sắt để ngoài không khí ẩm bị gỉ, có thể viết gọn: `4Fe + 3O2 + 2nH2O -> 2Fe2O3·nH2O`. Mỗi năm một cây cầu thép mất 84 kg Fe do bị gỉ. Tính thể tích khí `O2` (m³, đkc) đã phản ứng.
> n(Fe) = 84 : 56 = 1,5 (kmol).<br>n(`O2`) = 1,5 · 3 : 4 = 1,125 (kmol).<br>V = 1,125 · 24,79 ≈ 27,89 (m³).
""")
