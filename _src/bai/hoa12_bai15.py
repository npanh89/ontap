from thpt import bai
B = bai("hoa12", 15, "Thế điện cực và nguồn điện hóa học", "🔋", """
🔁 | Cặp oxi hóa – khử | Dạng oxi hóa và dạng khử của cùng một nguyên tố
📊 | Thế điện cực chuẩn | So sánh tính khử, tính oxi hóa, đoán chiều phản ứng
🔋 | Pin Galvani | Cực âm, cực dương, cầu muối, sức điện động
🚗 | Các loại pin | Acquy, pin nhiên liệu, pin Mặt Trời, pin lithium-ion
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cặp oxi hóa – khử
: a) Ion `Cu^2+` và kim loại Cu tạo thành cặp oxi hóa – khử, viết là [[`Cu^2+`/Cu|Cu/`Cu^2+`|`Cu^2+`.Cu]].
: b) Trong cặp `Zn^2+`/Zn, dạng oxi hóa là [[`Zn^2+`|Zn]], dạng khử là [[Zn|`Zn^2+`]].
: c) Quá trình biến đổi: `Zn^2+ + 2e` ⇌ Zn. Chiều thuận là quá trình [[khử `Zn^2+`|oxi hóa `Zn^2+`|trung hòa `Zn^2+`]].
: d) Ion cũng tạo cặp với ion, ví dụ [[`Fe^3+`/`Fe^2+`|`Fe^2+`/`Cu^2+`|Fe/`Zn^2+`]].
! viết dạng oxi hóa trước, dạng khử sau, cách nhau bằng dấu gạch chéo.
@ Hoạt động 2. Thế điện cực chuẩn
{{bang('Cặp oxi hóa – khử|`Mg^2+`/Mg|`Zn^2+`/Zn|`Fe^2+`/Fe|`2H^+`/`H2`|`Cu^2+`/Cu|`Ag^+`/Ag;;E° (V)|–2,356|–0,762|–0,440|0|+0,340|+0,799')}}
: a) Điều kiện chuẩn: nồng độ ion kim loại [[1 M|0,1 M|10 M]], nhiệt độ [[25 °C|0 °C|100 °C]].
: b) Thế điện cực chuẩn của cặp `2H^+`/`H2` được quy ước bằng [[0 V|1 V|–1 V]].
: c) E° càng nhỏ thì dạng khử có tính khử càng [[mạnh|yếu]], dạng oxi hóa có tính oxi hóa càng [[yếu|mạnh]].
: d) Trong bảng, kim loại khử mạnh nhất là [[Mg|Ag|Cu]], ion oxi hóa mạnh nhất là [[`Ag^+`|`Mg^2+`|`Zn^2+`]].
: e) Kim loại tác dụng được với dung dịch HCl 1 M là [[Mg, Zn, Fe|Cu, Ag|cả năm kim loại]].
@ Hoạt động 3. Pin Galvani Zn–Cu
{{pin('Zn','Cu','ZnSO₄ 1 M','CuSO₄ 1 M')}}
: a) Cực âm (anode) là thanh [[Zn|Cu]], tại đó xảy ra [[sự oxi hóa|sự khử]]: `Zn -> Zn^2+ + 2e`.
: b) Cực dương (cathode) là thanh [[Cu|Zn]], tại đó xảy ra [[sự khử|sự oxi hóa]]: `Cu^2+ + 2e -> Cu`.
: c) Trên dây dẫn, electron đi từ [[Zn sang Cu|Cu sang Zn]].
: d) Cầu muối giúp [[đóng kín mạch và trung hòa điện tích hai dung dịch|tăng nồng độ ion Zn²⁺|dẫn electron]].
: e) Sức điện động chuẩn: E°pin = E°(cathode) – E°(anode) = 0,340 – (–0,762) = [[1,102 V|–0,422 V|0,422 V]].
! trong pin, anode là cực âm và cathode là cực dương. Anode luôn xảy ra sự oxi hóa.
@ Hoạt động 4. Một số loại pin khác
% Pin sạc lại được | Pin dùng một lần | Cần nạp nhiên liệu liên tục | Dùng ánh sáng
* Acquy chì trong xe máy :: Pin sạc lại được
* Pin khô (pin con thỏ) trong điều khiển tivi :: Pin dùng một lần
* Pin hydrogen – oxygen :: Cần nạp nhiên liệu liên tục
* Pin lithium-ion trong điện thoại :: Pin sạc lại được
* Tấm pin trên mái nhà :: Dùng ánh sáng
@@ II. Luyện tập
@ Bài 1. Phản ứng có xảy ra không? (điều kiện chuẩn, dùng bảng E° ở trên)
% Có | Không
* `Fe + Cu^2+ -> Fe^2+ + Cu` :: Có
* `Cu + Zn^2+ -> Cu^2+ + Zn` :: Không
* `Cu + 2Ag^+ -> Cu^2+ + 2Ag` :: Có
* `2Ag + 2H^+ -> 2Ag^+ + H2` :: Không
@w Bài 2. Pin Fe–Ag
Pin ghép từ hai điện cực chuẩn `Fe^2+`/Fe và `Ag^+`/Ag. Xác định anode, cathode, viết quá trình ở mỗi điện cực, phản ứng chung và tính E°pin.
> Anode (–): `Fe -> Fe^2+ + 2e`. Cathode (+): `Ag^+ + 1e -> Ag`.<br>Phản ứng chung: `Fe + 2Ag^+ -> Fe^2+ + 2Ag`.<br>E°pin = 0,799 – (–0,440) = 1,239 V.
@@ III. Vận dụng
@w Bài 3. Pin từ quả chanh
Cắm một đinh kẽm và một lá đồng vào quả chanh rồi nối với đồng hồ đo điện, kim đồng hồ lệch. Giải thích. Vì sao không vứt pin cũ vào thùng rác sinh hoạt?
> Nước chanh chứa citric acid là dung dịch chất điện li. Kẽm có E° nhỏ hơn đồng nên kẽm là cực âm, nhường electron; electron chạy qua dây dẫn sang lá đồng tạo ra dòng điện, ở lá đồng ion `H^+` nhận electron tạo `H2`.<br>Pin cũ có thể chứa kim loại nặng và hóa chất độc, khi vỏ hỏng sẽ ngấm vào đất, nước. Cần gom riêng để tái chế.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Cặp oxi hóa – khử của kim loại M được viết dạng
= Mⁿ⁺/M
- M/Mⁿ⁺
- Mⁿ⁺.M
- M – Mⁿ⁺
> Dạng oxi hóa viết trước, dạng khử viết sau.
? Trong cặp `Ag^+`/Ag, dạng khử là
= Ag
- `Ag^+`
- cả Ag và `Ag^+`
- electron
> Ag nhường electron nên là dạng khử.
? Thế điện cực chuẩn của cặp nào được quy ước bằng 0 V?
= `2H^+`/`H2`
- `Cu^2+`/Cu
- `Fe^2+`/Fe
- `Zn^2+`/Zn
> Điện cực hydrogen chuẩn được chọn làm mốc so sánh.
? Kí hiệu thế điện cực chuẩn của cặp `Fe^2+`/Fe là
= E°(`Fe^2+`/Fe)
- E°(Fe/`Fe^2+`)
- E°(`Fe^3+`/Fe)
- E°(`Fe^3+`/`Fe^2+`)
> Chỉ số ghi đúng cặp oxi hóa – khử, dạng oxi hóa viết trước.
? Cho E°(`Zn^2+`/Zn) = –0,762 V; E°(`Fe^2+`/Fe) = –0,440 V; E°(`Cu^2+`/Cu) = +0,340 V; E°(`Ag^+`/Ag) = +0,799 V. Kim loại có tính khử mạnh nhất là
= Zn
- Fe
- Cu
- Ag
> E° nhỏ nhất thì dạng khử có tính khử mạnh nhất.
? Với các giá trị E°: `Zn^2+`/Zn –0,762 V; `Fe^2+`/Fe –0,440 V; `Cu^2+`/Cu +0,340 V; `Ag^+`/Ag +0,799 V. Ion có tính oxi hóa mạnh nhất là
= `Ag^+`
- `Cu^2+`
- `Fe^2+`
- `Zn^2+`
> E° lớn nhất thì dạng oxi hóa có tính oxi hóa mạnh nhất.
? Trong pin Galvani Zn–Cu, phát biểu nào đúng?
= Zn là anode, là cực âm
- Zn là cathode, là cực âm
- Cu là anode, là cực dương
- Cu là cathode, là cực âm
> Zn bị oxi hóa nên là anode; trong pin, anode là cực âm.
? Quá trình xảy ra ở cathode của pin Zn–Cu là
= `Cu^2+ + 2e -> Cu`
- `Zn -> Zn^2+ + 2e`
- `Cu -> Cu^2+ + 2e`
- `Zn^2+ + 2e -> Zn`
> Cathode xảy ra sự khử ion `Cu^2+`.
? Sức điện động chuẩn của pin được tính bằng
= E°(cathode) – E°(anode)
- E°(anode) – E°(cathode)
- E°(cathode) + E°(anode)
- E°(cathode) · E°(anode)
> Lấy thế điện cực của cực dương trừ thế điện cực của cực âm.
? Trong pin điện hóa, dạng năng lượng được chuyển hóa là
= hóa năng thành điện năng
- điện năng thành hóa năng
- quang năng thành điện năng
- nhiệt năng thành hóa năng
> Phản ứng oxi hóa – khử tự xảy ra và sinh ra dòng điện.
? Vai trò của cầu muối trong pin Zn–Cu là
= đóng kín mạch và giữ cho hai dung dịch trung hòa điện
- cung cấp electron cho cực dương
- làm tăng khối lượng cực âm
- ngăn không cho ion di chuyển
> Các ion trong cầu muối di chuyển vào hai dung dịch để bù điện tích.
? Loại pin nào sau đây <b>không</b> sạc lại được?
= Pin khô
- Acquy chì
- Pin lithium-ion
- Acquy xe máy
> Pin khô là pin sơ cấp, dùng hết thì phải thay.
? Trong pin nhiên liệu hydrogen – oxygen, sản phẩm của phản ứng là
= nước
- hydrogen chloride
- carbon dioxide
- sulfur dioxide
> `2H2 + O2 -> 2H2O`, nên pin này rất ít gây ô nhiễm.
? Thiết bị nào sau đây biến đổi trực tiếp quang năng thành điện năng?
= Pin Mặt Trời
- Acquy chì
- Pin khô
- Pin nhiên liệu
> Pin Mặt Trời làm từ vật liệu bán dẫn.
? Khi pin Zn–Cu hoạt động, khối lượng hai điện cực thay đổi thế nào?
= Zn giảm, Cu tăng
- Zn tăng, Cu giảm
- cả hai cùng giảm
- cả hai cùng tăng
> Zn tan thành `Zn^2+`, còn Cu sinh ra bám lên thanh đồng.
? Dãy điện hóa của kim loại được sắp xếp theo chiều
= tăng dần thế điện cực chuẩn của cặp Mⁿ⁺/M
- giảm dần thế điện cực chuẩn của cặp Mⁿ⁺/M
- tăng dần khối lượng mol của kim loại
- tăng dần tính khử của kim loại
> Từ đầu đến cuối dãy, E° tăng, tính khử của kim loại giảm, tính oxi hóa của ion tăng.
?ds Xét thế điện cực chuẩn.
+ Kim loại có E° càng nhỏ thì tính khử càng mạnh. > Đầu dãy điện hóa là các kim loại mạnh.
- Ion có E° càng nhỏ thì tính oxi hóa càng mạnh. > E° càng nhỏ thì dạng oxi hóa càng yếu.
+ Điều kiện chuẩn có nồng độ ion 1 M, 25 °C. > Nếu có chất khí thì áp suất khí là 1 bar.
- Đo được giá trị tuyệt đối của thế điện cực. > Chỉ đo được hiệu giữa hai điện cực, nên phải chọn điện cực hydrogen làm mốc.
?ds Xét pin Galvani Zn–Cu đang hoạt động.
+ Electron đi từ Zn sang Cu qua dây dẫn. > Zn nhường electron.
- Nồng độ ion `Zn^2+` giảm dần. > Zn tan ra nên nồng độ `Zn^2+` tăng.
+ Nồng độ ion `Cu^2+` giảm dần. > `Cu^2+` nhận electron thành Cu.
- Electron đi qua cầu muối. > Qua cầu muối chỉ có ion di chuyển.
?ds Xét các loại pin.
+ Acquy chì nặng và chứa chì gây ô nhiễm. > Vì vậy phải thu gom, tái chế đúng cách.
+ Pin lithium-ion nhẹ, tích trữ nhiều năng lượng. > Dùng trong điện thoại, laptop, xe điện.
- Pin nhiên liệu hoạt động mà không cần cấp thêm chất nào. > Phải cấp liên tục nhiên liệu và chất oxi hóa.
- Pin Mặt Trời hoạt động tốt cả vào ban đêm. > Pin phụ thuộc ánh sáng, ban đêm phải dùng điện đã lưu trữ.
?tl Viết cặp oxi hóa – khử ứng với mỗi quá trình: a) `Al^3+ + 3e` ⇌ Al; b) `Fe^3+ + 1e` ⇌ `Fe^2+`; c) `Cl2 + 2e` ⇌ `2Cl^-`.
> a) `Al^3+`/Al; b) `Fe^3+`/`Fe^2+`; c) `Cl2`/`2Cl^-`. Chất nhận electron là dạng oxi hóa, viết trước.
?tl Nêu cấu tạo và hoạt động của pin Galvani Zn–Cu, viết phản ứng chung.
> Pin gồm thanh Zn nhúng trong dung dịch `ZnSO4` và thanh Cu nhúng trong dung dịch `CuSO4`, nối nhau bằng cầu muối và dây dẫn. Cực âm (anode): `Zn -> Zn^2+ + 2e`; cực dương (cathode): `Cu^2+ + 2e -> Cu`. Electron đi qua dây dẫn từ Zn sang Cu. Phản ứng chung: `Zn + Cu^2+ -> Zn^2+ + Cu`.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho E°(`Ni^2+`/Ni) = –0,257 V; E°(`Ag^+`/Ag) = +0,799 V. Sức điện động chuẩn của pin Ni–Ag là
= 1,056 V
- 0,542 V
- –1,056 V
- 1,855 V
> 0,799 – (–0,257) = 1,056 V.
? Cho E°(`Mg^2+`/Mg) = –2,356 V; E°(`Zn^2+`/Zn) = –0,762 V. Pin Mg–Zn có E°pin bằng
= 1,594 V
- 3,118 V
- –1,594 V
- 0,762 V
> Cathode là Zn (E° lớn hơn): –0,762 – (–2,356) = 1,594 V.
? Kim loại nào khử được ion `Cu^2+` trong dung dịch nhưng không khử được ion `Zn^2+`?
= Fe
- Ag
- Mg
- Al
> E° của `Fe^2+`/Fe nằm giữa E° của `Zn^2+`/Zn và `Cu^2+`/Cu. Mg, Al khử được cả `Zn^2+`, còn Ag không khử được ion nào.
? Cho E°(`Fe^3+`/`Fe^2+`) = +0,771 V; E°(`Cu^2+`/Cu) = +0,340 V. Ở điều kiện chuẩn, phản ứng xảy ra là
= `Cu + 2Fe^3+ -> Cu^2+ + 2Fe^2+`
- `Cu^2+ + 2Fe^2+ -> Cu + 2Fe^3+`
- `3Cu + 2Fe^3+ -> 3Cu^2+ + 2Fe`
- `Cu + Fe^2+ -> Cu^2+ + Fe`
> Chất khử của cặp có E° nhỏ (Cu) tác dụng với chất oxi hóa của cặp có E° lớn (`Fe^3+`).
? Dãy ion nào sau đây xếp theo chiều tính oxi hóa tăng dần?
= `Mg^2+`, `Zn^2+`, `Fe^2+`, `Cu^2+`
- `Cu^2+`, `Fe^2+`, `Zn^2+`, `Mg^2+`
- `Zn^2+`, `Mg^2+`, `Cu^2+`, `Fe^2+`
- `Fe^2+`, `Zn^2+`, `Mg^2+`, `Cu^2+`
> E° tăng dần thì tính oxi hóa của ion tăng dần.
? Pin X–Cu có E° = 0,780 V, biết X là cực âm và E°(`Cu^2+`/Cu) = +0,340 V. Thế điện cực chuẩn của cặp `X^2+`/X là
= –0,440 V
- +0,440 V
- +1,120 V
- –1,120 V
> E°(anode) = 0,340 – 0,780 = –0,440 V (X là Fe).
? Để đo thế điện cực chuẩn của cặp `Zn^2+`/Zn, người ta ghép điện cực kẽm chuẩn với
= điện cực hydrogen chuẩn
- điện cực đồng trong dung dịch HCl
- một thanh kẽm khác
- điện cực than chì trong nước cất
> Hiệu điện thế đo được so với mốc 0 V của điện cực hydrogen cho biết E°.
? Trong pin Fe–Cu (điều kiện chuẩn), phát biểu nào <b>sai</b>?
= Ion `Fe^2+` bị khử ở cực âm
- Cu là cực dương
- Phản ứng chung là `Fe + Cu^2+ -> Fe^2+ + Cu`
- Khối lượng thanh Fe giảm dần
> Ở cực âm, Fe bị oxi hóa: `Fe -> Fe^2+ + 2e`.
? Cho E°(`Al^3+`/Al) = –1,676 V; E°(`Cu^2+`/Cu) = +0,340 V. Phản ứng chung của pin Al–Cu là
= `2Al + 3Cu^2+ -> 2Al^3+ + 3Cu`
- `Al + Cu^2+ -> Al^3+ + Cu`
- `3Al + 2Cu^2+ -> 3Al^3+ + 2Cu`
- `2Al^3+ + 3Cu -> 2Al + 3Cu^2+`
> Số electron Al nhường (2·3) bằng số electron `Cu^2+` nhận (3·2).
? Một pin điện thoại lithium-ion bị phồng. Cách xử lí đúng là
= ngừng dùng, không chọc thủng, đem đến nơi thu gom pin cũ
- chọc thủng để xả hơi rồi dùng tiếp
- ngâm vào nước rồi sạc lại
- đốt bỏ cùng rác sinh hoạt
> Pin phồng dễ cháy nổ khi bị chọc thủng, đun nóng hoặc gặp nước.
?ds Cho E°(`Zn^2+`/Zn) = –0,762 V; E°(`Pb^2+`/Pb) = –0,126 V. Ghép pin từ hai điện cực chuẩn này.
+ Zn là cực âm. > E° của Zn nhỏ hơn.
- E°pin = 0,888 V. > E°pin = –0,126 – (–0,762) = 0,636 V.
+ Phản ứng chung là `Zn + Pb^2+ -> Zn^2+ + Pb`. > Zn khử ion `Pb^2+`.
+ Khối lượng thanh chì tăng dần. > Pb sinh ra bám lên điện cực chì.
?ds Cho E°: `Fe^2+`/Fe –0,440 V; `Cu^2+`/Cu +0,340 V; `Fe^3+`/`Fe^2+` +0,771 V; `Ag^+`/Ag +0,799 V.
+ `Ag^+` oxi hóa được `Fe^2+` ở điều kiện chuẩn. > 0,799 > 0,771 nên `Ag^+ + Fe^2+ -> Ag + Fe^3+`.
- Cu đẩy được Fe ra khỏi dung dịch `FeSO4`. > E° của `Cu^2+`/Cu lớn hơn.
+ Fe tác dụng được với dung dịch `Fe2(SO4)3`. > `Fe + 2Fe^3+ -> 3Fe^2+`.
- Tính oxi hóa của `Fe^3+` yếu hơn `Cu^2+`. > E° của `Fe^3+`/`Fe^2+` lớn hơn nên `Fe^3+` mạnh hơn.
?so Cho E°(`Sn^2+`/Sn) = –0,14 V; E°(`Cu^2+`/Cu) = +0,34 V. Sức điện động chuẩn của pin Sn–Cu là bao nhiêu volt? | 0.48 | V
> 0,34 – (–0,14) = 0,48 V.
?so Cho các kim loại Mg, Al, Zn, Fe, Cu, Ag. Có bao nhiêu kim loại khử được ion `H^+` trong dung dịch HCl 1 M ở điều kiện chuẩn? | 4 |
> Các kim loại có E° âm: Mg, Al, Zn, Fe, tức là 4 kim loại.
?so Trong một pin Zn–Cu, thanh kẽm bị hòa tan 1,3 g (Zn = 65). Khối lượng đồng bám lên cathode là bao nhiêu gam? (Cu = 64) | 1.28 | g
> n(Zn) = 1,3/65 = 0,02 mol = n(Cu). m(Cu) = 0,02·64 = 1,28 g.
?so Từ bốn điện cực chuẩn `Mg^2+`/Mg, `Zn^2+`/Zn, `Cu^2+`/Cu, `Ag^+`/Ag ghép được tối đa bao nhiêu pin gồm hai điện cực khác nhau? | 6 |
> Chọn 2 trong 4 điện cực: 4·3/2 = 6 pin.
?tl Cho E°: `Mg^2+`/Mg –2,356 V; `Fe^2+`/Fe –0,440 V; `Ag^+`/Ag +0,799 V. Ghép từng đôi điện cực thành pin. Pin nào có sức điện động chuẩn lớn nhất, nhỏ nhất? Tính các giá trị đó.
> Mg–Fe: –0,440 + 2,356 = 1,916 V. Mg–Ag: 0,799 + 2,356 = 3,155 V. Fe–Ag: 0,799 + 0,440 = 1,239 V. Lớn nhất là Mg–Ag (3,155 V), nhỏ nhất là Fe–Ag (1,239 V).
# nc | Vận dụng, nâng cao | Nâng cao | 35
? Pin X–Y có X là cực âm; pin Y–Z có Y là cực âm. Thứ tự tính khử giảm dần của ba kim loại là
= X, Y, Z
- Z, Y, X
- Y, X, Z
- X, Z, Y
> Cực âm là kim loại khử mạnh hơn: X mạnh hơn Y, Y mạnh hơn Z.
? Biết E°(pin X–Y) = 0,46 V và E°(pin Y–Z) = 1,10 V, trong mỗi pin kim loại viết trước là cực âm. E°(pin X–Z) bằng
= 1,56 V
- 0,64 V
- 0,55 V
- 1,10 V
> E°(Z) – E°(X) = [E°(Z) – E°(Y)] + [E°(Y) – E°(X)] = 1,10 + 0,46 = 1,56 V.
? Phản ứng khi acquy chì phóng điện là `Pb + PbO2 + 2H2SO4 -> 2PbSO4 + 2H2O`. Chất bị khử là
= `PbO2`
- Pb
- `H2SO4`
- `PbSO4`
> Pb trong `PbO2` giảm số oxi hóa từ +4 xuống +2, nên `PbO2` là chất bị khử (ở cực dương).
? Khi acquy chì phóng điện, khối lượng riêng của dung dịch `H2SO4` giảm vì
= `H2SO4` bị tiêu thụ và nước được sinh ra
- nước bay hơi hết
- chì tan nhiều vào dung dịch
- `H2SO4` bị phân hủy thành `SO2`
> Nhờ vậy, thợ sửa xe đo tỉ trọng dung dịch để biết acquy còn điện hay không.
?ds Pin nhiên liệu hydrogen – oxygen có phản ứng `2H2 + O2 -> 2H2O`.
+ `H2` bị oxi hóa ở anode. > `H2` là chất khử.
- `O2` được nạp vào anode. > `O2` là chất oxi hóa, nạp vào cathode.
+ Không thải khí `CO2` khi hoạt động. > Sản phẩm chỉ là nước.
- Pin hết điện thì phải cắm sạc như acquy. > Chỉ cần tiếp tục nạp `H2` và `O2`.
?ds Nhúng thanh Fe vào dung dịch chứa `Cu^2+` 1 M và `Ag^+` 1 M.
+ `Ag^+` phản ứng trước `Cu^2+`. > `Ag^+` có tính oxi hóa mạnh hơn.
- Cu sinh ra trước, Ag sinh ra sau. > Ag sinh ra trước.
+ Khi Fe còn dư, dung dịch chỉ còn cation kim loại `Fe^2+`. > `Cu^2+` và `Ag^+` đã bị khử hết.
- Khối lượng thanh kim loại giảm. > 56 g Fe tan thay bằng 64 g Cu hoặc 216 g Ag nên khối lượng tăng.
?so Trong pin Zn–Cu, lúc đầu dung dịch `CuSO4` có thể tích 200 mL, nồng độ 1 M. Khi khối lượng cathode tăng 3,2 g thì nồng độ `CuSO4` còn bao nhiêu mol/L? (Cu = 64, thể tích không đổi) | 0.75 | M
> n(Cu) = 0,05 mol. Còn 0,2 – 0,05 = 0,15 mol trong 0,2 L: 0,15/0,2 = 0,75 M.
?so Một pin Zn–Cu cung cấp dòng điện 0,1 A trong 9 650 giây. Biết số mol electron đi qua dây dẫn n(e) = I·t/F. Khối lượng kẽm bị hòa tan là bao nhiêu gam? (Zn = 65, F = 96 500 C/mol, kết quả làm tròn đến hàng phần trăm) | 0.33 | g
> n(e) = 0,1·9 650/96 500 = 0,01 mol, n(Zn) = 0,005 mol, m = 0,325 g ≈ 0,33 g.
?tl Cho bốn kim loại A, B, C, D. Biết: A đẩy được B khỏi dung dịch muối; C tác dụng với HCl còn A thì không; khi ghép pin D–C thì D là cực âm. Xếp bốn kim loại theo chiều tính khử giảm dần.
> A đẩy được B nên A mạnh hơn B. C tác dụng với HCl còn A thì không nên C mạnh hơn A. D là cực âm trong pin D–C nên D mạnh hơn C. Vậy tính khử giảm dần: D, C, A, B.
?tl Một bạn muốn làm đèn LED cần 3 V sáng bằng các pin Zn–Cu chuẩn (E° = 1,102 V). Cần ghép ít nhất mấy pin, ghép thế nào? Vì sao dùng lâu đèn mờ dần?
> Ghép nối tiếp, số pin n thỏa 1,102·n ≥ 3, suy ra n ≥ 2,72, cần ít nhất 3 pin (3,306 V). Khi dùng lâu, nồng độ `Cu^2+` giảm, `Zn^2+` tăng nên sức điện động giảm, kẽm cũng mòn dần, đèn mờ đi.
""")
