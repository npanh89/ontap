from k9 import bai
B = bai(18, "Tính chất chung của kim loại", "⚙️", """
✨ | Tính chất vật lí | Dẻo, dẫn điện, dẫn nhiệt, ánh kim
🔥 | Tác dụng với phi kim | Tạo oxide hoặc muối
💧 | Tác dụng với nước, acid | Giải phóng hydrogen
🔄 | Tác dụng với muối | Kim loại mạnh đẩy kim loại yếu
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Tính chất vật lí và ứng dụng
% Tính dẻo | Tính dẫn điện | Tính dẫn nhiệt | Ánh kim
* Dát mỏng nhôm làm giấy gói thực phẩm :: Tính dẻo
* Dây điện bằng đồng :: Tính dẫn điện
* Nồi, chảo bằng nhôm, inox :: Tính dẫn nhiệt
* Vàng, bạc làm đồ trang sức lấp lánh :: Ánh kim
! kim loại dẫn điện tốt nhất là bạc, sau đó đến đồng, vàng, nhôm. Kim loại dẻo nhất là vàng. Ở nhiệt độ thường thủy ngân ở thể lỏng.
@ Hoạt động 2. Tác dụng với phi kim
: a) Sắt cháy trong oxygen: `3Fe + 2O2 ->[t°] Fe3O4`, sản phẩm là [[oxide|muối|acid]].
: b) Sodium cháy trong chlorine: `2Na + Cl2 ->[t°] 2NaCl`, sản phẩm là [[muối|oxide|base]].
: c) Nhôm tác dụng với sulfur tạo ra [[Al₂S₃|AlS|Al₃S₂]].
: d) Kim loại hầu như không phản ứng với oxygen kể cả khi đun nóng: [[Au (vàng)|Mg|Al]].
@ Hoạt động 3. Tác dụng với nước và hơi nước
% Phản ứng ở nhiệt độ thường tạo base và H₂ | Phản ứng với hơi nước ở nhiệt độ cao tạo oxide và H₂ | Không phản ứng
* Na, K, Ca :: Phản ứng ở nhiệt độ thường tạo base và H₂
* Zn, Fe :: Phản ứng với hơi nước ở nhiệt độ cao tạo oxide và H₂
* Cu, Ag, Au :: Không phản ứng
@ Hoạt động 4. Tác dụng với dung dịch acid và dung dịch muối
: a) `Zn + 2HCl -> ZnCl2 +` [[H₂|O₂|Cl₂]]. Hiện tượng: viên kẽm tan dần, [[có bọt khí không màu|có kết tủa trắng|có khí màu vàng]].
: b) Cho `Cu` vào dung dịch `HCl` loãng thì [[không có phản ứng|có khí H₂|tạo kết tủa]].
: c) Nhúng đinh sắt vào dung dịch `CuSO4`: có lớp kim loại màu [[đỏ|trắng bạc|đen]] bám vào đinh, màu xanh của dung dịch [[nhạt dần|đậm dần|không đổi]].
: d) `Fe + CuSO4 -> FeSO4 +` [[Cu|CuO|H₂]].
@@ II. Luyện tập
@ Bài 1. Có phản ứng hay không?
% Có phản ứng | Không phản ứng
* `Mg` và dung dịch `H2SO4` loãng :: Có phản ứng
* `Ag` và dung dịch `HCl` :: Không phản ứng
* `Zn` và dung dịch `CuSO4` :: Có phản ứng
* `Cu` và dung dịch `FeSO4` :: Không phản ứng
* `K` và nước :: Có phản ứng
@ Bài 2. Tính theo phương trình hóa học
Hòa tan hết 6,5 g `Zn` trong dung dịch `HCl` dư.
: a) Số mol Zn là [[0,1 mol|0,2 mol|0,65 mol]], số mol H₂ là [[0,1 mol|0,2 mol|0,05 mol]].
: b) Thể tích H₂ ở đkc là [[2,479 L|2,24 L|24,79 L]].
@w Bài 3. Viết phương trình
Viết phương trình hóa học của `Al` với `O2`, `Cl2`, dung dịch `H2SO4` loãng, dung dịch `CuSO4`.
> `4Al + 3O2 ->[t°] 2Al2O3`<br>`2Al + 3Cl2 ->[t°] 2AlCl3`<br>`2Al + 3H2SO4 -> Al2(SO4)3 + 3H2`<br>`2Al + 3CuSO4 -> Al2(SO4)3 + 3Cu`
@@ III. Vận dụng
@w Bài 4. Nhiệt kế vỡ
Khi nhiệt kế thủy ngân vỡ, người ta rắc bột sulfur lên chỗ thủy ngân rơi. Giải thích và nêu cách xử lí an toàn.
> Thủy ngân bay hơi rất độc, phản ứng với sulfur ngay ở nhiệt độ thường: `Hg + S -> HgS`, tạo chất rắn không bay hơi, dễ thu gom. Cần mở cửa thông gió, đeo găng, khẩu trang, rắc sulfur, gom vào lọ kín, không dùng máy hút bụi, không đổ xuống cống.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Kim loại nào dẫn điện tốt nhất?
= Ag
- Cu
- Al
- Fe
> Thứ tự: Ag, Cu, Au, Al, Fe.
? Kim loại nào ở thể lỏng ở điều kiện thường?
= Thủy ngân (Hg)
- Chì (Pb)
- Sắt (Fe)
- Nhôm (Al)
> Dùng trong nhiệt kế, rất độc.
? Kim loại dẻo nhất là
= vàng
- sắt
- kẽm
- chromium
> 1 g vàng có thể kéo thành sợi dài hơn 2 km.
? Tính chất nào của nhôm được dùng khi làm giấy bạc gói thực phẩm?
= Tính dẻo
- Tính dẫn điện
- Khối lượng lớn
- Tính giòn
> Dát được thành lá rất mỏng.
? Sản phẩm khi đốt sắt trong khí oxygen là
= `Fe3O4`
- `FeCl2`
- `Fe(OH)3`
- `FeS`
> 3Fe + 2O₂ → Fe₃O₄.
? Kim loại tác dụng với nước ở nhiệt độ thường là
= Na
- Cu
- Fe
- Ag
> 2Na + 2H₂O → 2NaOH + H₂.
? Khí sinh ra khi cho kẽm vào dung dịch hydrochloric acid là
= hydrogen
- oxygen
- chlorine
- carbon dioxide
> Zn + 2HCl → ZnCl₂ + H₂.
? Kim loại nào <b>không</b> tác dụng với dung dịch `HCl`?
= Cu
- Mg
- Zn
- Fe
> Cu đứng sau H trong dãy hoạt động.
? Nhúng thanh kẽm vào dung dịch `CuSO4`, hiện tượng là
= có chất rắn màu đỏ bám trên kẽm, dung dịch nhạt màu xanh
- có khí màu vàng thoát ra, dung dịch chuyển đỏ
- thanh kẽm không thay đổi, dung dịch đậm màu hơn
- có kết tủa trắng xuất hiện ở đáy cốc
> Zn + CuSO₄ → ZnSO₄ + Cu.
? Kim loại tác dụng với chlorine tạo thành
= muối chloride
- oxide
- base
- acid
> Ví dụ 2Fe + 3Cl₂ → 2FeCl₃.
? Dây tóc bóng đèn sợi đốt làm bằng tungsten (W) vì kim loại này
= có nhiệt độ nóng chảy rất cao
- nhẹ nhất trong các kim loại
- dẫn điện tốt nhất
- có màu vàng đẹp
> Khoảng 3 400 °C.
? Phương trình hóa học nào đúng?
= `2Al + 6HCl -> 2AlCl3 + 3H2`
- `Al + HCl -> AlCl + H2`
- `Cu + 2HCl -> CuCl2 + H2`
- `2Ag + H2SO4 -> Ag2SO4 + H2`
> Cu, Ag không tác dụng với acid loãng này.
? Trang sức bằng vàng giữ được vẻ sáng lâu vì vàng
= không phản ứng với oxygen trong không khí
- phản ứng nhanh với oxygen tạo lớp bảo vệ
- rất cứng
- dẫn nhiệt kém
> Vàng hoạt động hóa học rất yếu.
? Cho kim loại Mg cháy trong không khí, chất rắn màu trắng thu được là
= `MgO`
- `Mg(OH)2`
- `MgCO3`
- `MgCl2`
> 2Mg + O₂ → 2MgO.
? Sắt tác dụng với hơi nước ở nhiệt độ cao tạo ra oxide và
= hydrogen
- oxygen
- nước
- carbon dioxide
> 3Fe + 4H₂O → Fe₃O₄ + 4H₂.
?ds Xét tính chất vật lí của kim loại.
+ Kim loại dẫn điện tốt thường dẫn nhiệt tốt. > Ví dụ Ag, Cu, Al.
- Mọi kim loại đều cứng như nhau. > Cr rất cứng, Na mềm cắt được bằng dao.
+ Kim loại có ánh kim. > Bề mặt sáng phản xạ ánh sáng.
- Mọi kim loại đều chìm trong nước. > Na, K, Li nhẹ hơn nước.
?ds Cho đinh sắt sạch vào dung dịch `CuSO4`.
+ Có phản ứng `Fe + CuSO4 -> FeSO4 + Cu`. > Fe hoạt động mạnh hơn Cu.
+ Đinh sắt có lớp màu đỏ bám vào. > Đó là đồng.
- Dung dịch đậm màu xanh hơn. > Nhạt dần vì CuSO₄ giảm.
- Có khí hydrogen thoát ra. > Không có khí.
?ds Thả mẩu sodium vào cốc nước có phenolphthalein.
+ Sodium nổi và chạy trên mặt nước. > Nhẹ hơn nước, khí đẩy.
+ Dung dịch chuyển màu hồng. > Tạo NaOH.
- Khí thoát ra là oxygen. > Là hydrogen.
+ Chỉ được dùng mẩu sodium rất nhỏ. > Phản ứng tỏa nhiệt mạnh, có thể nổ.
?tl Nêu tính chất hóa học chung của kim loại, mỗi tính chất viết một phương trình hóa học.
> Tác dụng với phi kim: `2Mg + O2 ->[t°] 2MgO`; `2Fe + 3Cl2 ->[t°] 2FeCl3`.<br>Với nước: `2K + 2H2O -> 2KOH + H2`.<br>Với dung dịch acid: `Fe + 2HCl -> FeCl2 + H2`.<br>Với dung dịch muối: `Cu + 2AgNO3 -> Cu(NO3)2 + 2Ag`.
?tl Kể tên bốn tính chất vật lí của kim loại và ứng dụng tương ứng.
> Tính dẻo: rèn, kéo sợi, dát mỏng. Dẫn điện: dây điện (Cu, Al). Dẫn nhiệt: nồi, chảo, bộ tản nhiệt. Ánh kim: trang sức, trang trí.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Hòa tan 5,6 g Fe vào dung dịch HCl dư. Thể tích H₂ (đkc) là
= 2,479 L
- 2,24 L
- 4,958 L
- 1,2395 L
> n = 0,1 mol; 0,1 · 24,79.
? Hòa tan 2,7 g Al vào dung dịch `H2SO4` loãng dư. Thể tích H₂ (đkc) là
= 3,7185 L
- 2,479 L
- 3,36 L
- 4,958 L
> n(Al) = 0,1; n(H₂) = 0,15.
? Đốt 4,8 g Mg trong oxygen dư. Khối lượng MgO là
= 8 g
- 4 g
- 6,4 g
- 16 g
> 0,2 mol · 40.
? Nhúng thanh sắt vào dung dịch `CuSO4`, sau phản ứng có 0,1 mol Fe phản ứng. Khối lượng thanh sắt
= tăng 0,8 g
- giảm 0,8 g
- tăng 6,4 g
- giảm 5,6 g
> Bám 6,4 g Cu, tan 5,6 g Fe.
? Nhúng thanh kẽm vào dung dịch `CuSO4`, có 0,1 mol Zn phản ứng. Khối lượng thanh kẽm
= giảm 0,1 g
- tăng 0,1 g
- giảm 6,5 g
- tăng 6,4 g
> Tan 6,5 g, bám 6,4 g.
? Cho 4,6 g Na vào nước dư. Khối lượng NaOH tạo thành là
= 8 g
- 4 g
- 16 g
- 4,6 g
> 0,2 mol · 40.
? Thả lần lượt ba mẩu Cu, Ag, Fe vào ba ống nghiệm đựng dung dịch HCl loãng. Ống nghiệm có bọt khí thoát ra là ống chứa
= Fe
- Cu
- Ag
- cả ba kim loại
> Chỉ Fe phản ứng: `Fe + 2HCl -> FeCl2 + H2^`.
? Kim loại M hóa trị II, 2,4 g M tác dụng hết với HCl được 2,479 L H₂ (đkc). M là
= Mg
- Ca
- Fe
- Zn
> n = 0,1; M = 24.
? Đốt 5,4 g Al trong khí chlorine dư thu được khối lượng muối là
= 26,7 g
- 13,35 g
- 12,5 g
- 53,4 g
> 0,2 mol · 133,5.
? Dãy kim loại đều tác dụng với dung dịch `H2SO4` loãng là
= Mg, Al, Zn, Fe
- Cu, Zn, Fe, Al
- Ag, Mg, Al, Zn
- Au, Fe, Mg, Cu
> Đứng trước H.
? Đồ dùng bằng nhôm bền trong không khí vì
= bề mặt nhôm có lớp oxide mỏng, bền bảo vệ
- nhôm không phản ứng với oxygen ở mọi nhiệt độ
- nhôm là kim loại nhẹ
- nhôm có ánh kim
> Lớp `Al2O3` rất mỏng ngăn nhôm bên trong tiếp xúc với không khí và nước.
? Để làm sạch bột bạc có lẫn bột kẽm, dùng
= dung dịch HCl dư, rồi lọc, rửa
- nước nóng
- nam châm
- đốt trong oxygen
> Zn tan, Ag không tan.
?ds Cho 7,2 g Mg phản ứng hết với dung dịch HCl dư.
+ Số mol Mg là 0,3 mol. > 7,2 : 24.
+ Thể tích khí H₂ (đkc) là 7,437 L. > 0,3 · 24,79.
- Khối lượng muối `MgCl2` là 19 g. > 0,3 · 95 = 28,5 g.
+ Số mol HCl đã phản ứng là 0,6 mol. > `Mg + 2HCl -> MgCl2 + H2^`.
?ds Có bốn kim loại X, Y, Z, T: X phản ứng với nước ở nhiệt độ thường; Y tan trong HCl nhưng không phản ứng với nước lạnh; Z không tan trong HCl nhưng đẩy được Ag khỏi `AgNO3`; T không đẩy được Ag.
+ X hoạt động mạnh nhất. > Phản ứng với nước.
+ Z có thể là Cu. > Cu đẩy được Ag, không tan trong HCl.
- Y có thể là K. > K phản ứng với nước lạnh. Y có thể là Zn, Fe.
+ T có thể là Au. > Yếu hơn Ag.
?so Cho 13 g Zn vào dung dịch HCl dư. Khối lượng muối tạo thành là bao nhiêu gam? (Zn = 65, Cl = 35,5) | 27.2 | g
> 0,2 mol ZnCl₂: 0,2 · 136 = 27,2.
?so Cần bao nhiêu gam Cu để phản ứng vừa đủ với dung dịch chứa 0,2 mol `AgNO3`? | 6.4 | g
> Cu + 2AgNO₃: n(Cu) = 0,1; 0,1 · 64 = 6,4.
?so Hòa tan m gam Mg vào HCl dư được 4,958 L H₂ (đkc). Tính m. | 4.8 | g
> n = 0,2; 0,2 · 24 = 4,8.
?so Nung 6,4 g Cu trong oxygen dư. Khối lượng CuO là bao nhiêu gam? | 8 | g
> 0,1 · 80 = 8.
?tl Cho 2,7 g nhôm phản ứng hết với dung dịch `H2SO4` loãng dư. a) Viết phương trình hóa học. b) Tính thể tích khí H₂ (đkc). c) Tính khối lượng muối tạo thành.
> a) `2Al + 3H2SO4 -> Al2(SO4)3 + 3H2^`.<br>b) n(Al) = 0,1 mol nên n(H₂) = 0,15 mol; V = 0,15 · 24,79 = 3,7185 L.<br>c) n(muối) = 0,05 mol; m = 0,05 · 342 = 17,1 g.
?tl Có ba lọ bột kim loại mất nhãn: Al, Fe, Ag. Dùng nam châm và dung dịch HCl, nêu cách nhận biết.
> Đưa nam châm lại gần từng mẫu: mẫu bị hút là Fe. Cho hai mẫu còn lại vào dung dịch HCl: mẫu tan, có khí thoát ra là Al; mẫu không có hiện tượng là Ag.<br>`2Al + 6HCl -> 2AlCl3 + 3H2^`.
# nc | Bài tập vận dụng | Nâng cao | 35
? Hòa tan 3,9 g kim loại kiềm M (hóa trị I) vào nước được 1,2395 L H₂ (đkc). M là
= K
- Na
- Li
- Cu
> n(H₂) = 0,05; n(M) = 0,1; M = 39.
? Cho 5,6 g Fe phản ứng hết với dung dịch `CuSO4` dư. Khối lượng Cu thu được là
= 6,4 g
- 5,6 g
- 3,2 g
- 12,8 g
> 0,1 mol Fe tạo 0,1 mol Cu: 0,1 · 64.
? Cho 7,8 g K phản ứng hết với nước. Thể tích khí H₂ (đkc) là
= 2,479 L
- 4,958 L
- 1,2395 L
- 24,79 L
> 0,2 mol K tạo 0,1 mol H₂: `2K + 2H2O -> 2KOH + H2^`.
? Bình chứa dung dịch HCl trong phòng thí nghiệm nên làm bằng
= thủy tinh
- sắt
- kẽm
- nhôm
> Sắt, kẽm, nhôm đều phản ứng với dung dịch HCl.
?ds Ngâm một lá đồng 10 g trong dung dịch `AgNO3`, sau thời gian lấy ra thấy khối lượng 11,52 g.
+ Khối lượng lá đồng tăng 1,52 g. > 11,52 − 10.
+ Số mol Cu phản ứng là 0,01 mol. > Mỗi mol Cu làm tăng 2 · 108 − 64 = 152 g.
+ Khối lượng Ag bám vào là 2,16 g. > 0,02 · 108.
- Khối lượng Cu đã tan là 1,28 g. > 0,64 g.
?so Đốt m gam bột Fe trong oxygen thu được 23,2 g `Fe3O4`. Tính m. (Fe = 56, O = 16) | 16.8 | g
> n(Fe₃O₄) = 23,2 : 232 = 0,1; 0,3 · 56 = 16,8.
?tl Một nhóm học sinh cần điều chế 250 mL khí H₂ (đkc) từ kẽm và dung dịch HCl 1 M. a) Viết phương trình hóa học. b) Tính khối lượng kẽm và thể tích dung dịch HCl tối thiểu cần dùng. c) Vì sao thực tế nên lấy dư một chút?
> a) `Zn + 2HCl -> ZnCl2 + H2^`.<br>b) n(H₂) = 0,25 : 24,79 ≈ 0,0101 mol. m(Zn) ≈ 0,0101 · 65 ≈ 0,66 g. n(HCl) ≈ 0,0202 mol nên V ≈ 20,2 mL.<br>c) Vì có khí bị mất khi thu, kẽm có thể lẫn tạp chất và phản ứng chậm dần khi acid loãng đi.
?tl Giải thích vì sao thùng chứa dung dịch `CuSO4` (thuốc trừ nấm) không nên làm bằng sắt hoặc kẽm, nên dùng vật liệu gì?
> Sắt, kẽm hoạt động mạnh hơn đồng nên phản ứng với CuSO₄, làm thủng thùng và làm giảm nồng độ thuốc: `Fe + CuSO4 -> FeSO4 + Cu`. Nên dùng thùng nhựa, gỗ hoặc thủy tinh.
""")
