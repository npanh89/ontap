from thpt import bai
B = bai("hoa12", 23, "Ôn tập chương 6", "🔩", """
🗺️ | Hệ thống kiến thức | Cấu tạo, tính chất, tách kim loại, hợp kim, ăn mòn
🧪 | Luyện tập | Kim loại với phi kim, acid, muối
🏭 | Vận dụng | Sản xuất, tái chế, bảo vệ kim loại
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Cấu tạo và tính chất vật lí
: a) Trong tinh thể kim loại, lực hút giữa electron tự do và ion dương tạo nên [[liên kết kim loại|liên kết ion|liên kết cộng hóa trị]].
: b) Tính dẻo, dẫn điện, dẫn nhiệt, ánh kim đều do [[electron tự do|ion dương|proton]] gây ra.
: c) So với kim loại cơ bản, hợp kim thường [[cứng hơn|mềm hơn]] và dẫn điện [[kém hơn|tốt hơn]].
@ Hoạt động 2. Kim loại tác dụng với các chất
% Mg | Cu | Ag | Na
* Tan nhanh trong nước ở nhiệt độ thường :: Na
* Tác dụng với HCl, hầu như không tác dụng với nước lạnh :: Mg
* Không tác dụng với HCl nhưng khử được `Ag^+` :: Cu
* Không tác dụng với HCl và `CuSO4` :: Ag
@ Hoạt động 3. Tách kim loại
% Điện phân nóng chảy | Nhiệt luyện | Thủy luyện
* Al từ `Al2O3` :: Điện phân nóng chảy
* Fe từ `Fe2O3` :: Nhiệt luyện
* Cu từ dung dịch `CuSO4` (dùng Fe) :: Thủy luyện
* Na từ NaCl :: Điện phân nóng chảy
! tách kim loại là khử ion kim loại; ăn mòn kim loại là oxi hóa kim loại. Hai quá trình này ngược nhau.
@ Hoạt động 4. Ăn mòn và chống ăn mòn
: a) Thép gỉ trong không khí ẩm là ăn mòn [[điện hóa|hóa học]], Fe là [[anode|cathode]].
: b) Để bảo vệ vỏ tàu thép, gắn tấm [[Zn|Cu|Sn]] vì kim loại này có tính khử [[mạnh hơn|yếu hơn]] Fe.
@@ II. Luyện tập
@w Bài 1. Hỗn hợp Mg, Cu
Cho 8,8 g hỗn hợp Mg và Cu vào dung dịch HCl dư thu được 2,479 L `H2` (đkc). Tính khối lượng mỗi kim loại.
> n(`H2`) = 0,1 mol = n(Mg), m(Mg) = 2,4 g, m(Cu) = 6,4 g.
@w Bài 2. Sơ đồ chuyển hóa
Viết phương trình: `FeS2 -> Fe2O3 -> Fe -> FeCl2 -> Fe(NO3)3`.
> `4FeS2 + 11O2 ->[t°] 2Fe2O3 + 8SO2`<br>`Fe2O3 + 3CO ->[t°] 2Fe + 3CO2`<br>`Fe + 2HCl -> FeCl2 + H2`<br>`FeCl2 + 3AgNO3 -> Fe(NO3)3 + 2AgCl + Ag`
@@ III. Vận dụng
@w Bài 3. Chọn vật liệu làm lan can ven biển
Hãy so sánh thép thường sơn, thép mạ kẽm, thép không gỉ và đề xuất một phương án, nêu lí do.
> Thép thường sơn rẻ nhưng chỗ tróc sơn gỉ rất nhanh trong hơi muối. Thép mạ kẽm bền hơn, khi xước Zn vẫn bảo vệ Fe, giá vừa phải. Thép không gỉ bền, đẹp nhất nhưng đắt. Có thể chọn thép mạ kẽm rồi sơn phủ để cân đối giữa giá và độ bền.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Kim loại dẫn điện tốt nhất và kim loại cứng nhất lần lượt là
= Ag và Cr
- Cu và W
- Au và Fe
- Ag và W
> Ag dẫn điện tốt nhất, Cr cứng nhất.
? Ion kim loại nào có tính oxi hóa mạnh nhất trong dãy `Ag^+`, `Fe^2+`, `Al^3+`, `Cu^2+`?
= `Ag^+`
- `Cu^2+`
- `Fe^2+`
- `Al^3+`
> Cặp `Ag^+`/Ag có E° lớn nhất.
? Kim loại nào phản ứng với nước ở nhiệt độ thường?
= Ba
- Al có lớp oxide
- Fe
- Cu
> `Ba + 2H2O -> Ba(OH)2 + H2`.
? Phương trình nào viết <b>sai</b>?
= `Fe + 3HCl -> FeCl3 + H2`
- `Zn + 2HCl -> ZnCl2 + H2`
- `Mg + CuSO4 -> MgSO4 + Cu`
- `2Fe + 3Cl2 ->[t°] 2FeCl3`
> Fe tác dụng với HCl chỉ tạo `FeCl2`.
? Kim loại được tách bằng cả phương pháp nhiệt luyện, thủy luyện và điện phân dung dịch là
= Cu
- Na
- Al
- Ca
> Kim loại yếu có thể tách bằng nhiều cách.
? Hợp kim nào có kim loại cơ bản là nhôm?
= Duralumin
- Đồng thau
- Gang
- Thép không gỉ
> Duralumin gồm Al, Cu, Mn, Mg, Si.
? Trong ăn mòn điện hóa, kim loại bị ăn mòn đóng vai trò
= anode
- cathode
- chất điện li
- chất oxi hóa
> Xảy ra sự oxi hóa kim loại.
? Dãy gồm các kim loại đều thụ động trong `HNO3` đặc, nguội là
= Al, Fe, Cr
- Al, Cu, Cr
- Fe, Zn, Mg
- Ag, Cu, Fe
> Các kim loại này có lớp oxide bền trên bề mặt.
? Cho lá Cu vào dung dịch `AgNO3`, dung dịch dần có màu xanh vì tạo ra
= `Cu(NO3)2`
- `AgNO3` đặc
- CuO
- `Cu(OH)2`
> `Cu + 2AgNO3 -> Cu(NO3)2 + 2Ag`.
? Chất nào khử được `Fe2O3` ở nhiệt độ cao tạo ra Fe?
= CO
- `CO2`
- `N2`
- `O2`
> Đây là phản ứng chính trong lò luyện gang.
? Khi xử lí thủy ngân rơi vãi, dùng
= bột sulfur
- muối ăn
- bột sắt
- nước vôi
> Tạo HgS không bay hơi.
? Lon nhôm đã qua sử dụng nên được
= thu gom để tái chế
- đốt ngoài trời
- chôn lấp
- vứt xuống sông
> Tiết kiệm năng lượng và tài nguyên.
?ds Xét các nhận định về kim loại.
+ Ở điều kiện thường, chỉ có Hg ở thể lỏng. > Các kim loại khác ở thể rắn.
- Kim loại có khối lượng riêng càng lớn thì dẫn điện càng tốt. > Không có quy luật này; Os rất nặng nhưng dẫn điện kém Ag.
+ Kim loại đóng vai trò chất khử trong các phản ứng với phi kim. > Kim loại nhường electron.
- Tất cả kim loại đều tác dụng với oxygen. > Au, Pt không tác dụng.
?ds Xét hợp kim của sắt.
+ Gang chứa nhiều carbon hơn thép. > 2–4% so với dưới 2%.
+ Gang giòn hơn thép. > Khó rèn, dễ vỡ.
- Thép không gỉ không chứa sắt. > Sắt là kim loại cơ bản.
- Thép để trong không khí ẩm không bị gỉ. > Thép thường bị gỉ.
?tl Nêu ý nghĩa của dãy điện hóa kim loại và lấy ba ví dụ.
> Dãy điện hóa cho biết tính khử của kim loại giảm dần, tính oxi hóa của ion tăng dần, giúp dự đoán phản ứng: kim loại đứng trước khử được ion kim loại đứng sau trong dung dịch. Ví dụ Fe khử `Cu^2+`; Cu khử `Ag^+`; Zn khử `H^+` còn Cu không khử được `H^+`.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho 10 g hỗn hợp Fe và Cu vào dung dịch HCl dư, còn lại 4,4 g chất rắn. Thể tích `H2` (đkc) là
= 2,479 L
- 4,958 L
- 1,2395 L
- 1,704 L
> m(Fe) = 5,6 g, n = 0,1 mol, V = 2,479 L.
? Cho hỗn hợp bột Mg và Fe vào dung dịch `AgNO3` và `Cu(NO3)2`. Sau phản ứng thu được ba kim loại. Ba kim loại đó là
= Fe, Cu, Ag
- Mg, Cu, Ag
- Mg, Fe, Ag
- Mg, Fe, Cu
> Mg phản ứng trước nên hết trước; Ag, Cu sinh ra, Fe còn dư.
? Khử 32 g hỗn hợp CuO và `Fe2O3` bằng `H2` dư thu được 24 g kim loại. Số mol nước tạo ra là
= 0,5 mol
- 0,25 mol
- 1 mol
- 0,8 mol
> m(O) = 8 g, n = 0,5 mol = n(`H2O`).
? Cặp kim loại tiếp xúc nhau trong nước biển mà Fe được bảo vệ là
= Fe–Zn
- Fe–Cu
- Fe–Sn
- Fe–Ni
> Zn có tính khử mạnh hơn Fe.
? Cho 1 mol Fe tác dụng với lượng dư từng chất: `Cl2`, HCl, `AgNO3`, S. Số trường hợp tạo muối sắt(III) là
= 2
- 1
- 3
- 4
> `Cl2` và `AgNO3` dư tạo muối sắt(III).
? Hợp kim Al–Cu nặng 15 g tác dụng với dung dịch NaOH dư thu được 0,3 mol `H2`. Phần trăm khối lượng Al là
= 36%
- 54%
- 72%
- 18%
> n(Al) = 0,2 mol (`2Al + 2NaOH + 6H2O -> 2Na[Al(OH)4] + 3H2`), m = 5,4 g, chiếm 36%.
? Điện phân dung dịch `CuSO4` với I = 9,65 A, sau 400 giây khối lượng Cu thu được là (F = 96 500 C/mol)
= 1,28 g
- 2,56 g
- 0,64 g
- 3,20 g
> n(e) = 0,04 mol, n(Cu) = 0,02 mol, m = 1,28 g.
? Dung dịch `FeSO4` có lẫn `CuSO4`. Để loại `CuSO4`, dùng
= bột Fe dư, rồi lọc
- bột Cu dư, rồi lọc
- bột Mg dư, rồi lọc
- bột Ag dư, rồi lọc
> `Fe + CuSO4 -> FeSO4 + Cu`, không đưa thêm ion lạ vào dung dịch.
?ds Cho m gam Fe vào 100 mL dung dịch `CuSO4` 1 M, sau phản ứng hoàn toàn thu được 9,6 g chất rắn.
+ Nếu Fe dư thì m = 8,8. > 6,4 g Cu và 3,2 g Fe dư; m = 3,2 + 5,6 = 8,8.
- Chất rắn chỉ gồm Cu. > Tối đa chỉ có 6,4 g Cu nên còn Fe dư.
+ Dung dịch sau phản ứng không còn `Cu^2+`. > Fe dư.
- Chất rắn không tan trong HCl. > Fe dư tan được.
?ds Một quả chuông cổ bằng hợp kim Cu–Sn có lớp gỉ xanh.
+ Hợp kim này gọi là đồng thiếc. > Hay bronze.
+ Lớp gỉ xanh chứa hợp chất của đồng(II). > Ví dụ `Cu(OH)2·CuCO3`.
- Nên ngâm chuông vào HCl đặc lâu ngày để làm sạch. > Acid hòa tan cả lớp gỉ cổ và thiếc, làm hỏng cổ vật.
- Trong cặp Cu–Sn, Cu bị ăn mòn trước. > Sn có E° nhỏ hơn nên bị ăn mòn trước.
?so Cho 0,1 mol Mg và 0,2 mol Al tác dụng hết với dung dịch HCl. Thể tích `H2` (đkc) là bao nhiêu lít? (làm tròn đến hàng phần trăm) | 9.92 | L
> n(`H2`) = 0,1 + 0,3 = 0,4 mol, V = 9,916 ≈ 9,92 L.
?so Khử hoàn toàn 23,2 g `Fe3O4` bằng CO dư. Khối lượng Fe thu được là bao nhiêu gam? (Fe = 56, O = 16) | 16.8 | g
> n(`Fe3O4`) = 0,1 mol, n(Fe) = 0,3 mol, m = 16,8 g.
?so Nhúng thanh Zn vào dung dịch chứa 0,02 mol `Cu(NO3)2` đến khi phản ứng hết. Khối lượng thanh kim loại giảm bao nhiêu gam? (Zn = 65, Cu = 64) | 0.02 | g
> Giảm 0,02·(65 – 64) = 0,02 g.
?so Trong số các kim loại Na, Mg, Al, Fe, Cu, Ag, Au, có bao nhiêu kim loại khử được `Ag^+` thành Ag khi cho vào dung dịch `AgNO3`? | 4 |
> Mg, Al, Fe, Cu: 4 kim loại. Na tác dụng với nước trước.
?tl Cho 4,15 g hỗn hợp bột Fe và Al tác dụng với 200 mL dung dịch `CuSO4` 0,525 M, phản ứng hoàn toàn thu được 7,84 g chất rắn gồm hai kim loại. Tính khối lượng Fe, Al ban đầu.
> Hai kim loại là Cu và Fe dư; `CuSO4` hết: n(Cu) = 0,105 mol, m = 6,72 g; Fe dư 1,12 g (0,02 mol). Gọi x, y là số mol Al, Fe phản ứng: 1,5x + y = 0,105; 27x + 56y = 4,15 – 1,12 = 3,03. Giải ra x = 0,05; y = 0,03. m(Al) = 1,35 g; m(Fe) = 56·0,05 = 2,8 g.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Hòa tan hết m gam Fe trong `H2SO4` đặc, nóng thu được 0,15 mol `SO2` và dung dịch chỉ chứa `Fe2(SO4)3`. Giá trị của m là
= 5,6
- 8,4
- 2,8
- 16,8
> 3n(Fe) = 2·0,15, n(Fe) = 0,1 mol, m = 5,6 g.
? Cho hỗn hợp 0,1 mol Mg và 0,1 mol Fe vào dung dịch chứa 0,1 mol `AgNO3` và 0,1 mol `Cu(NO3)2`. Khối lượng chất rắn thu được là (Mg = 24, Fe = 56, Cu = 64, Ag = 108)
= 20,0 g
- 17,2 g
- 22,8 g
- 10,8 g
> Mg nhường 0,2 mol e: 0,1 cho `Ag^+`, 0,1 cho 0,05 mol `Cu^2+`. Còn 0,05 mol `Cu^2+` tác dụng 0,05 mol Fe. Chất rắn: 10,8 + 6,4 + 0,05·56 = 20,0 g.
? Để luyện 1 tấn gang chứa 95% Fe từ quặng chứa 80% `Fe3O4` (hiệu suất 100%), khối lượng quặng cần dùng gần nhất với
= 1,64 tấn
- 1,31 tấn
- 1,19 tấn
- 2,05 tấn
> 0,95·232/168 = 1,312 tấn `Fe3O4`; chia 0,8 được 1,64 tấn.
?ds Thả một đinh sắt sạch vào dung dịch `H2SO4` loãng, sau đó nhỏ thêm vài giọt dung dịch `CuSO4`.
+ Ban đầu khí thoát ra chậm trên bề mặt đinh. > Bọt `H2` bám cản trở phản ứng.
+ Khi thêm `CuSO4`, khí thoát ra nhanh hơn. > Tạo cặp Fe–Cu, xảy ra ăn mòn điện hóa.
- `CuSO4` là chất xúc tác, không tham gia phản ứng. > `CuSO4` phản ứng với Fe tạo Cu.
- Ở Cu, kim loại đồng bị oxi hóa. > Trên Cu xảy ra sự khử `H^+`.
?so Hòa tan hết 2,8 g hỗn hợp Fe, Mg vào dung dịch `H2SO4` loãng dư, thu được 0,07 mol `H2`. Số gam Mg trong hỗn hợp là bao nhiêu? (Fe = 56, Mg = 24, làm tròn đến hàng phần trăm) | 0.84 | g
> 56x + 24y = 2,8; x + y = 0,07. Suy ra 32x = 1,12, x = 0,035; y = 0,035. m(Mg) = 0,84 g.
?tl Cho E°: `Mn^2+`/Mn –1,18 V; `Fe^2+`/Fe –0,440 V; `Pb^2+`/Pb –0,126 V. Nên chọn Mn hay Pb làm anode hi sinh để bảo vệ thép? Giải thích. Nêu một nhược điểm của phương pháp này.
> Chọn Mn vì E° nhỏ hơn Fe nên bị oxi hóa trước; Pb có E° lớn hơn nên làm Fe bị ăn mòn nhanh hơn, lại độc. Nhược điểm: kim loại hi sinh bị hao mòn, phải kiểm tra và thay định kì, tốn chi phí.
""")
