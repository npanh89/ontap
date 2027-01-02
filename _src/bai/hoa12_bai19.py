from thpt import bai
B = bai("hoa12", 19, "Tính chất vật lí và tính chất hóa học của kim loại", "🔩", """
✨ | Tính chất vật lí | Dẻo, dẫn điện, dẫn nhiệt, ánh kim
🔥 | Tác dụng với phi kim | Oxygen, chlorine, sulfur
💧 | Tác dụng với nước và acid | Dựa vào thế điện cực chuẩn
🧂 | Tác dụng với dung dịch muối | Kim loại mạnh đẩy kim loại yếu
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Tính chất vật lí chung
: a) Kim loại có tính dẻo vì các lớp ion dương [[trượt lên nhau mà vẫn được electron tự do liên kết|đẩy nhau ra xa|vỡ thành phân tử]].
: b) Kim loại dẫn điện vì khi có hiệu điện thế, [[electron tự do|ion dương|proton]] chuyển động có hướng. Dẫn điện tốt nhất là [[Ag|Cu|Al]], rồi đến Cu, Au, Al.
: c) Kim loại dẫn điện tốt thường dẫn nhiệt [[tốt|kém]].
: d) Ánh kim có được do electron tự do [[phản xạ|hấp thụ hoàn toàn]] hầu hết ánh sáng nhìn thấy.
@ Hoạt động 2. Các kỉ lục của kim loại
% Li | Os | W | Hg | Cr
* Nhẹ nhất (0,534 g/cm³) :: Li
* Nặng nhất (22,6 g/cm³) :: Os
* Nhiệt độ nóng chảy cao nhất (3 410 °C) :: W
* Nhiệt độ nóng chảy thấp nhất (–39 °C) :: Hg
* Cứng nhất, rạch được thủy tinh :: Cr
@ Hoạt động 3. Tính chất hóa học chung
: a) Kim loại dễ nhường electron: M → Mⁿ⁺ + ne, nên có tính [[khử|oxi hóa|acid]].
: b) Với phi kim: `2Fe + 3Cl2 ->[t°]` [[`2FeCl3`|`2FeCl2`|`FeCl2`]]; `Fe + S ->[t°]` [[FeS|`Fe2S3`|`FeS2`]].
: c) Hg tác dụng với S ngay ở nhiệt độ thường tạo HgS, nên dùng [[bột sulfur|nước|muối ăn]] để xử lí thủy ngân rơi vãi.
: d) Với nước: kim loại nhóm IA và Ca, Sr, Ba phản ứng ở nhiệt độ thường tạo hydroxide và khí [[`H2`|`O2`|`CO2`]].
: e) Kim loại có E° [[nhỏ hơn 0|lớn hơn 0]] tác dụng với HCl, `H2SO4` loãng giải phóng `H2`.
: g) Trong `H2SO4` đặc, nguội, các kim loại bị thụ động hóa là [[Al, Fe, Cr|Cu, Ag, Zn|Na, K, Ca]].
! Kim loại có tính khử mạnh hơn khử được ion của kim loại yếu hơn trong dung dịch muối. Kim loại kiềm, Ca, Sr, Ba thì tác dụng với nước trước.
@@ II. Luyện tập
@ Bài 1. Có phản ứng ở nhiệt độ thường không?
% Có | Không
* Zn + dung dịch HCl :: Có
* Cu + dung dịch HCl :: Không
* Fe + dung dịch `CuSO4` :: Có
* Ag + dung dịch `Cu(NO3)2` :: Không
* Na + `H2O` :: Có
@w Bài 2. Viết phương trình
Viết phương trình: a) Al + `O2`; b) Cu + `H2SO4` đặc, nóng; c) Cu + dung dịch `AgNO3`; d) Ba + `H2O`.
> a) `4Al + 3O2 ->[t°] 2Al2O3`<br>b) `Cu + 2H2SO4 ->[t°] CuSO4 + SO2 + 2H2O`<br>c) `Cu + 2AgNO3 -> Cu(NO3)2 + 2Ag`<br>d) `Ba + 2H2O -> Ba(OH)2 + H2`
@w Bài 3. Cho Na vào dung dịch `CuSO4`
Nêu hiện tượng và viết phương trình.
> Na tan, chạy trên mặt dung dịch, có khí thoát ra và kết tủa xanh.<br>`2Na + 2H2O -> 2NaOH + H2`; `2NaOH + CuSO4 -> Cu(OH)2 + Na2SO4`. Không thu được Cu vì Na tác dụng với nước trước.
@@ III. Vận dụng
@w Bài 4. Vỡ nhiệt kế thủy ngân
Khi nhiệt kế thủy ngân bị vỡ trong phòng, cần làm gì? Giải thích.
> Mở cửa sổ, đưa mọi người ra khỏi chỗ đó, đeo găng tay và khẩu trang; rắc bột sulfur lên chỗ có thủy ngân: `Hg + S -> HgS`, chất rắn không bay hơi, rồi gom vào lọ kín. Không dùng máy hút bụi, không quét bằng chổi vì làm thủy ngân vỡ nhỏ, bay hơi nhanh hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Tính chất vật lí chung của kim loại là
= dẻo, dẫn điện, dẫn nhiệt, có ánh kim
- cứng, giòn, dẫn điện
- dẻo, cách điện, có ánh kim
- nhẹ, mềm, dễ nóng chảy
> Các tính chất này do electron tự do gây ra.
? Kim loại dẫn điện tốt nhất là
= Ag
- Cu
- Au
- Al
> Thứ tự: Ag, Cu, Au, Al.
? Kim loại có nhiệt độ nóng chảy cao nhất là
= W
- Fe
- Cr
- Cu
> W nóng chảy ở 3 410 °C, dùng làm dây tóc bóng đèn.
? Kim loại cứng nhất là
= Cr
- W
- Fe
- Ti
> Chromium rạch được thủy tinh.
? Kim loại nhẹ nhất là
= Li
- Na
- Al
- Mg
> Li có khối lượng riêng 0,534 g/cm³.
? Tính chất hóa học chung của kim loại là
= tính khử
- tính oxi hóa
- tính acid
- tính base
> Kim loại dễ nhường electron.
? Kim loại tác dụng với sulfur ngay ở nhiệt độ thường là
= Hg
- Fe
- Cu
- Al
> `Hg + S -> HgS`.
? Sản phẩm khi đốt Fe trong khí `Cl2` là
= `FeCl3`
- `FeCl2`
- `Fe2Cl3`
- `FeCl2` và `FeCl3` tỉ lệ 1 : 1
> `2Fe + 3Cl2 -> 2FeCl3`.
? Kim loại nào tác dụng với nước ở nhiệt độ thường?
= K
- Fe
- Cu
- Ag
> `2K + 2H2O -> 2KOH + H2`.
? Kim loại nào <b>không</b> tác dụng với dung dịch HCl?
= Ag
- Mg
- Zn
- Fe
> E°(`Ag^+`/Ag) = +0,799 V lớn hơn 0.
? Kim loại bị thụ động hóa trong `H2SO4` đặc, nguội là
= Al
- Cu
- Zn
- Mg
> Al, Fe, Cr bị thụ động do có lớp oxide bền bảo vệ.
? Nhúng đinh sắt vào dung dịch `CuSO4`, hiện tượng là
= có lớp đỏ bám lên đinh, màu xanh nhạt dần
- có khí không màu thoát ra mạnh
- có kết tủa xanh
- không có hiện tượng
> `Fe + CuSO4 -> FeSO4 + Cu`.
? Kim loại nào đẩy được Cu ra khỏi dung dịch `Cu(NO3)2`?
= Zn
- Ag
- Au
- Hg
> Zn có E° nhỏ hơn Cu.
? Kim loại nặng là kim loại có khối lượng riêng
= từ 5 g/cm³ trở lên
- dưới 5 g/cm³
- từ 1 g/cm³ trở lên
- từ 20 g/cm³ trở lên
> Ví dụ Fe 7,87 g/cm³; kim loại nhẹ như Al 2,70 g/cm³.
? Nhôm bền trong không khí vì
= có lớp oxide mỏng, bền bảo vệ
- nhôm không tác dụng với oxygen
- nhôm có tính khử yếu
- nhôm là kim loại nhẹ
> Lớp `Al2O3` ngăn nhôm tiếp xúc với không khí và nước.
? Đồng được dùng làm dây dẫn điện chủ yếu vì
= dẫn điện tốt và dẻo
- nhẹ hơn nhôm
- cứng hơn sắt
- không tác dụng với mọi acid
> Đồng dẫn điện chỉ kém bạc, giá rẻ hơn bạc.
?ds Xét tính chất vật lí của kim loại.
+ Dây dẫn điện ngoài trời thường làm bằng nhôm vì nhẹ. > Giảm tải trọng cho cột điện.
- Mọi kim loại đều cứng. > Na, K cắt được bằng dao.
+ Vàng có thể dát thành lá rất mỏng. > Vàng dẻo.
- Kim loại dẫn điện tốt thì dẫn nhiệt kém. > Thường dẫn nhiệt cũng tốt.
?ds Xét phản ứng của kim loại.
+ Mg cháy trong oxygen tạo MgO. > `2Mg + O2 -> 2MgO`.
- Cu tác dụng với `H2SO4` loãng tạo `H2`. > Cu không khử được `H^+`.
+ Na tác dụng với nước tạo NaOH. > Và khí `H2`.
- Au cháy trong oxygen khi đun nóng. > Au không tác dụng với oxygen.
?ds Cho lá Zn vào dung dịch `CuSO4`.
+ Zn là chất khử. > `Zn -> Zn^2+ + 2e`.
+ Có lớp Cu màu đỏ bám trên lá Zn. > `Cu^2+ + 2e -> Cu`.
- Khối lượng lá kim loại tăng. > 65 g Zn tan, 64 g Cu bám nên khối lượng giảm nhẹ.
- Màu xanh của dung dịch đậm dần. > Nhạt dần vì `Cu^2+` giảm.
?tl Giải thích vì sao kim loại có tính dẫn điện và vì sao khi nhiệt độ tăng thì độ dẫn điện của kim loại giảm.
> Electron tự do chuyển động có hướng khi có hiệu điện thế. Nhiệt độ tăng, các ion dương dao động mạnh hơn, cản trở chuyển động của electron nên độ dẫn điện giảm.
?tl Viết phương trình hóa học (nếu có) khi cho Fe lần lượt tác dụng với `Cl2`, S, dung dịch HCl, dung dịch `AgNO3` (Fe dư), `H2SO4` đặc nguội.
> `2Fe + 3Cl2 ->[t°] 2FeCl3`; `Fe + S ->[t°] FeS`; `Fe + 2HCl -> FeCl2 + H2`; `Fe + 2AgNO3 -> Fe(NO3)2 + 2Ag`; với `H2SO4` đặc nguội Fe bị thụ động, không phản ứng.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Hòa tan hết 5,6 g Fe trong dung dịch HCl dư, thể tích `H2` thu được (đkc) là
= 2,479 L
- 2,24 L
- 3,7185 L
- 4,958 L
> n(Fe) = 0,1 mol = n(`H2`), V = 2,479 L.
? Cho 6,5 g Zn vào dung dịch `H2SO4` loãng dư. Khối lượng muối thu được là (Zn = 65)
= 16,1 g
- 9,7 g
- 13,6 g
- 8,05 g
> n(`ZnSO4`) = 0,1 mol, m = 0,1·161 = 16,1 g.
? Đốt cháy 2,4 g Mg trong oxygen dư, khối lượng oxide thu được là
= 4,0 g
- 3,2 g
- 4,8 g
- 2,8 g
> n(MgO) = 0,1 mol, m = 4,0 g.
? Cho K vào dung dịch `FeCl3`, kết tủa thu được là
= `Fe(OH)3`
- Fe
- `Fe(OH)2`
- KCl
> K tác dụng với nước tạo KOH, rồi KOH tác dụng với `FeCl3`.
? Dãy kim loại đều tác dụng được với nước ở nhiệt độ thường là
= Na, Ca, Ba
- Na, Fe, K
- Mg, Cu, K
- Ba, Ag, Ca
> Kim loại nhóm IA và Ca, Sr, Ba.
? Để tách Ag ra khỏi hỗn hợp bột Ag, Cu, Fe mà lượng Ag không đổi, dùng lượng dư dung dịch
= `Fe(NO3)3`
- `AgNO3`
- HCl
- `HNO3` đặc
> `Fe^3+` hòa tan Fe và Cu, không hòa tan Ag. `AgNO3` làm khối lượng Ag tăng; HCl không hòa tan Cu; `HNO3` hòa tan cả Ag.
? Kim loại M tác dụng với `Cl2` và với dung dịch HCl tạo cùng một loại muối chloride. M là
= Mg
- Fe
- Cu
- Ag
> Fe cho hai muối khác nhau; Cu, Ag không tác dụng với HCl.
? Cho Cu vào dung dịch `H2SO4` đặc, nóng. Khí thoát ra là
= `SO2`
- `H2`
- `H2S`
- `SO3`
> `Cu + 2H2SO4 -> CuSO4 + SO2 + 2H2O`.
? Để làm sạch thủy ngân có lẫn Zn, Sn, Pb, người ta khuấy với lượng dư dung dịch
= `Hg(NO3)2`
- `Zn(NO3)2`
- `Sn(NO3)2`
- `Pb(NO3)2`
> Zn, Sn, Pb khử `Hg^2+` thành Hg và tan vào dung dịch.
? Nhúng thanh Fe vào 200 mL dung dịch `CuSO4` 0,1 M đến khi phản ứng hết. Khối lượng thanh sắt tăng (Fe = 56, Cu = 64)
= 0,16 g
- 1,28 g
- 1,12 g
- 0,08 g
> n = 0,02 mol, tăng 0,02·(64 – 56) = 0,16 g.
?ds Cho hỗn hợp Al và Cu vào dung dịch HCl dư.
+ Chỉ Al tan. > Cu không tác dụng với HCl.
+ Chất rắn còn lại là Cu. > Có màu đỏ.
- 0,1 mol Al tạo ra 0,1 mol `H2`. > Tạo 0,15 mol `H2`: `2Al + 6HCl -> 2AlCl3 + 3H2`.
- Thay HCl bằng `H2SO4` đặc, nguội thì Al tan nhanh hơn. > Al bị thụ động.
?ds Cho bột Fe vào dung dịch `AgNO3` dư.
+ Chất rắn thu được là Ag. > Fe tan hết.
+ Dung dịch thu được có `Fe(NO3)3`. > `Ag^+` dư oxi hóa `Fe^2+` thành `Fe^3+`.
- Mỗi mol Fe chỉ tạo 2 mol Ag. > Tạo 3 mol Ag vì Fe lên `Fe^3+`.
- Dung dịch thu được không còn ion `Ag^+`. > `AgNO3` dư nên còn `Ag^+`.
?so Cho 0,2 mol Al tác dụng hết với dung dịch `H2SO4` loãng. Số mol `H2` thu được là bao nhiêu? | 0.3 | mol
> `2Al + 3H2SO4 -> Al2(SO4)3 + 3H2`: n(`H2`) = 0,3 mol.
?so Đốt 5,4 g Al trong khí `Cl2` dư, khối lượng muối thu được là bao nhiêu gam? (Al = 27, Cl = 35,5) | 26.7 | g
> n(`AlCl3`) = 0,2 mol, m = 0,2·133,5 = 26,7 g.
?so Hòa tan 6,4 g Cu bằng `H2SO4` đặc, nóng, dư. Thể tích `SO2` (đkc) thu được là bao nhiêu lít? (làm tròn đến hàng phần trăm; Cu = 64) | 2.48 | L
> n(`SO2`) = n(Cu) = 0,1 mol, V = 2,479 ≈ 2,48 L.
?so Trong các kim loại Mg, Al, Fe, Cu, Ag, Zn, có bao nhiêu kim loại khử được ion `Cu^2+` trong dung dịch? | 4 |
> Mg, Al, Fe, Zn: 4 kim loại.
?tl Cho 11 g hỗn hợp Al và Fe tác dụng với dung dịch HCl dư thu được 9,916 L `H2` (đkc). Tính phần trăm khối lượng mỗi kim loại.
> n(`H2`) = 0,4 mol. Gọi x, y là số mol Al, Fe: 27x + 56y = 11; 1,5x + y = 0,4. Giải ra x = 0,2; y = 0,1. %Al = 5,4/11 = 49,1%; %Fe = 50,9%.
# nc | Vận dụng, nâng cao | Nâng cao | 35
? Cho hỗn hợp gồm 0,1 mol Zn và 0,1 mol Fe vào dung dịch chứa 0,15 mol `CuSO4`. Sau phản ứng, chất rắn gồm
= 0,15 mol Cu và 0,05 mol Fe
- 0,15 mol Cu và 0,05 mol Zn
- 0,1 mol Cu và 0,1 mol Fe
- 0,15 mol Cu
> Zn phản ứng trước hết 0,1 mol, sau đó Fe phản ứng 0,05 mol.
? Hòa tan 1,15 g kim loại kiềm M vào nước dư thu được 0,619 75 L `H2` (đkc). M là
= Na
- K
- Li
- Rb
> n(`H2`) = 0,025 mol, n(M) = 0,05 mol, M = 23.
? Cho E°(`Ni^2+`/Ni) = –0,257 V; nước ở pH = 7 có E(`2H2O`/`H2` + `2OH^-`) = –0,414 V. Vì vậy
= Ni không đẩy được `H2` từ nước nhưng đẩy được `H2` từ dung dịch HCl 1 M
- Ni đẩy được `H2` từ nước và từ dung dịch HCl
- Ni không tác dụng với cả hai
- Ni chỉ tác dụng với nước
> –0,257 lớn hơn –0,414 nhưng nhỏ hơn 0.
? Thanh kim loại M hóa trị II nhúng vào dung dịch `CuSO4`, sau một thời gian khối lượng thanh giảm; nhúng vào dung dịch `Pb(NO3)2` thì khối lượng thanh tăng. M có thể là (Cu = 64, Pb = 207)
= Zn (65)
- Fe (56)
- Mg (24)
- Ni (59)
> Giảm trong `CuSO4` nên M lớn hơn 64, tăng trong `Pb(NO3)2` nên M nhỏ hơn 207.
?ds Cho m gam Na vào 100 mL dung dịch `CuSO4` 0,5 M, thu được 0,05 mol `H2`.
+ m = 2,3. > n(Na) = 2·0,05 = 0,1 mol.
+ Có 4,9 g kết tủa. > 0,1 mol NaOH tác dụng vừa đủ 0,05 mol `CuSO4` tạo 0,05 mol `Cu(OH)2`.
- Thu được Cu kim loại. > Na tác dụng với nước trước.
+ Dung dịch sau phản ứng không còn màu xanh. > `Cu^2+` kết tủa hết.
?so Cho 2,8 g Fe vào 200 mL dung dịch `AgNO3` 0,6 M, phản ứng hoàn toàn. Khối lượng Ag thu được là bao nhiêu gam? (Fe = 56, Ag = 108) | 12.96 | g
> n(Fe) = 0,05; n(`Ag^+`) = 0,12. Fe lên `Fe^2+` dùng 0,1 mol `Ag^+`, còn 0,02 mol `Ag^+` oxi hóa 0,02 mol `Fe^2+`. Cả 0,12 mol Ag sinh ra: 12,96 g.
?so Hòa tan hết 12 g hỗn hợp Fe và Cu bằng dung dịch `H2SO4` đặc, nóng, dư thu được 0,25 mol `SO2` (sản phẩm khử duy nhất). Khối lượng Cu trong hỗn hợp là bao nhiêu gam? (Fe = 56, Cu = 64) | 6.4 | g
> 56x + 64y = 12; 3x + 2y = 0,5. Giải ra x = 0,1; y = 0,1. m(Cu) = 6,4 g.
?tl Vì sao có thể dùng thùng thép để chở `H2SO4` đặc, nguội nhưng không được dùng để chở `H2SO4` loãng? Nêu một lưu ý khi dùng thùng này.
> `H2SO4` đặc, nguội làm Fe thụ động (tạo lớp oxide bền trên bề mặt) nên không phản ứng tiếp. `H2SO4` loãng hòa tan thép: `Fe + H2SO4 -> FeSO4 + H2`, làm thủng thùng và sinh khí `H2` dễ cháy nổ. Lưu ý thùng phải khô, kín, vì nước lọt vào sẽ làm loãng acid.
?tl Có ba gói bột kim loại Fe, Cu, Ag mất nhãn. Trình bày cách nhận biết bằng hai dung dịch thuốc thử.
> Dùng dung dịch HCl: mẫu có khí thoát ra là Fe (`Fe + 2HCl -> FeCl2 + H2`). Hai mẫu còn lại dùng dung dịch `AgNO3`: mẫu làm dung dịch chuyển dần sang màu xanh là Cu (`Cu + 2AgNO3 -> Cu(NO3)2 + 2Ag`), mẫu không phản ứng là Ag.
""")
