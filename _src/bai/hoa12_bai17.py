from thpt import bai
B = bai("hoa12", 17, "Ôn tập chương 5", "🔋", """
🗺️ | Hệ thống kiến thức | Thế điện cực, pin điện hóa, điện phân
🔋 | Bài tập về pin | Sức điện động, chiều phản ứng, khối lượng điện cực
⚡ | Bài tập điện phân | Thứ tự điện phân, định luật Faraday
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. So sánh pin điện hóa và bình điện phân
{{bang('Đặc điểm|Pin điện hóa|Bình điện phân;;Chuyển hóa|hóa năng → điện năng|điện năng → hóa năng;;Phản ứng|tự xảy ra|nhờ dòng điện;;Anode|cực âm|cực dương;;Cathode|cực dương|cực âm')}}
: a) Ở cả hai thiết bị, anode là nơi xảy ra [[sự oxi hóa|sự khử]], cathode là nơi xảy ra [[sự khử|sự oxi hóa]].
: b) Trong pin, electron đi trong dây dẫn từ [[anode sang cathode|cathode sang anode]].
: c) Trong bình điện phân, cation đi về [[cathode|anode]].
@ Hoạt động 2. Thế điện cực chuẩn
: a) E° càng lớn thì dạng oxi hóa có tính oxi hóa càng [[mạnh|yếu]].
: b) Phản ứng xảy ra giữa chất khử của cặp có E° [[nhỏ hơn|lớn hơn]] và chất oxi hóa của cặp có E° [[lớn hơn|nhỏ hơn]].
: c) Sức điện động chuẩn của pin: E°pin = [[E°(cathode) – E°(anode)|E°(anode) – E°(cathode)|E°(cathode) + E°(anode)]], luôn có giá trị [[dương|âm]].
@ Hoạt động 3. Điện phân dung dịch với điện cực trơ
% Tạo kim loại | Chỉ tạo `H2`
* Cathode, dung dịch `CuSO4` :: Tạo kim loại
* Cathode, dung dịch NaCl :: Chỉ tạo `H2`
* Cathode, dung dịch `AgNO3` :: Tạo kim loại
* Cathode, dung dịch `K2SO4` :: Chỉ tạo `H2`
! Số mol electron trao đổi n = I·t/F, với F ≈ 96 500 C/mol.
@@ II. Luyện tập
@w Bài 1. Pin Zn–Ag
Cho E°(`Zn^2+`/Zn) = –0,762 V, E°(`Ag^+`/Ag) = +0,799 V. Viết quá trình ở mỗi điện cực, phản ứng chung, tính E°pin. Khi 0,65 g Zn tan thì khối lượng Ag bám ở cathode là bao nhiêu? (Zn = 65, Ag = 108)
> Anode (–): `Zn -> Zn^2+ + 2e`; cathode (+): `Ag^+ + 1e -> Ag`; phản ứng chung: `Zn + 2Ag^+ -> Zn^2+ + 2Ag`.<br>E°pin = 0,799 + 0,762 = 1,561 V.<br>n(Zn) = 0,01 mol, n(Ag) = 0,02 mol, m(Ag) = 2,16 g.
@w Bài 2. Điện phân dung dịch `NiSO4`
Điện phân dung dịch `NiSO4` dư với điện cực trơ, I = 2 A trong 4 825 giây, cathode chỉ tạo Ni. Tính khối lượng Ni và thể tích khí ở anode (đkc). (Ni = 58,7; F = 96 500 C/mol)
> n(e) = 2·4 825/96 500 = 0,1 mol. n(Ni) = 0,05 mol, m = 2,935 g. Anode: `2H2O -> O2 + 4H^+ + 4e`, n(`O2`) = 0,025 mol, V = 0,025·24,79 ≈ 0,62 L.
@@ III. Vận dụng
@w Bài 3. Sạc và phóng điện
Khi xe máy chạy bằng điện từ acquy, acquy phóng điện; khi cắm sạc, phản ứng xảy ra ngược lại. Hãy cho biết acquy đóng vai trò pin hay bình điện phân trong mỗi trường hợp và vì sao không nên sạc qua đêm ở chỗ ngủ.
> Phóng điện: acquy là pin điện hóa (hóa năng thành điện năng). Sạc: acquy là bình điện phân (điện năng thành hóa năng). Khi sạc, nhất là sạc quá mức, pin nóng lên, có thể thoát khí `H2` (acquy chì) hoặc cháy (pin lithium-ion), nên phải sạc nơi thoáng, có người trông, rút khi đầy.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Trong cặp oxi hóa – khử `Fe^3+`/`Fe^2+`, dạng oxi hóa là
= `Fe^3+`
- `Fe^2+`
- Fe
- electron
> `Fe^3+` nhận electron tạo thành `Fe^2+`.
? Ở điều kiện chuẩn, kim loại nào <b>không</b> tác dụng với dung dịch `H2SO4` loãng?
= Cu
- Zn
- Fe
- Al
> E°(`Cu^2+`/Cu) = +0,340 V lớn hơn 0.
? Trong pin điện hóa, anode là
= cực âm, nơi xảy ra sự oxi hóa
- cực dương, nơi xảy ra sự oxi hóa
- cực âm, nơi xảy ra sự khử
- cực dương, nơi xảy ra sự khử
> Chất khử nhường electron ở anode.
? Cho E°(`Zn^2+`/Zn) = –0,762 V, E°(`Cu^2+`/Cu) = +0,340 V, E°(`Ag^+`/Ag) = +0,799 V. Pin có sức điện động chuẩn lớn nhất là
= Zn–Ag
- Zn–Cu
- Cu–Ag
- cả ba pin bằng nhau
> Zn–Ag: 1,561 V; Zn–Cu: 1,102 V; Cu–Ag: 0,459 V.
? Quá trình nào xảy ra ở anode khi điện phân dung dịch `CuSO4` (điện cực trơ)?
= `2H2O -> O2 + 4H^+ + 4e`
- `Cu^2+ + 2e -> Cu`
- `2H2O + 2e -> H2 + 2OH^-`
- `Cu -> Cu^2+ + 2e`
> `SO4^2-` không bị oxi hóa nên nước bị oxi hóa.
? Chất nào sau đây khi điện phân nóng chảy thu được kim loại ở cathode và khí `Cl2` ở anode?
= `MgCl2`
- `Al2O3`
- NaOH
- `CuSO4`
> `MgCl2 -> Mg + Cl2`.
? Thiết bị nào hoạt động dựa trên phản ứng oxi hóa – khử tự xảy ra?
= Pin Galvani
- Bình mạ bạc
- Bình điện phân NaCl
- Bình tinh chế đồng
> Ba thiết bị còn lại đều cần nguồn điện bên ngoài.
? Dãy kim loại xếp theo chiều tính khử giảm dần là
= Mg, Zn, Fe, Cu, Ag
- Ag, Cu, Fe, Zn, Mg
- Zn, Mg, Fe, Cu, Ag
- Mg, Fe, Zn, Ag, Cu
> Theo chiều E° tăng dần.
? Khi điện phân dung dịch NaCl có màng ngăn, dung dịch ở vùng cathode có tính
= base
- acid
- trung tính
- tẩy màu mạnh
> Cathode: `2H2O + 2e -> H2 + 2OH^-`.
? Phát biểu nào đúng về pin nhiên liệu?
= Nhiên liệu và chất oxi hóa được nạp liên tục vào hai điện cực
- Chỉ dùng được một lần rồi bỏ
- Biến quang năng thành điện năng
- Luôn cần dòng điện ngoài để hoạt động
> Khi còn nhiên liệu thì pin còn hoạt động.
? Cho phản ứng của pin: `Fe + 2Ag^+ -> Fe^2+ + 2Ag`. Cathode là
= thanh Ag
- thanh Fe
- cầu muối
- dung dịch `Fe^2+`
> `Ag^+` bị khử ở điện cực Ag.
? Khi mạ vàng một chiếc nhẫn, nhẫn đóng vai trò là
= cathode
- anode
- chất điện li
- cầu muối
> Ion vàng bị khử, bám lên nhẫn.
?ds Cho E°: `Al^3+`/Al –1,676 V; `Fe^2+`/Fe –0,440 V; `Cu^2+`/Cu +0,340 V.
+ Al khử được cả `Fe^2+` và `Cu^2+`. > E° của Al nhỏ nhất.
- `Fe^2+` oxi hóa được Cu. > E° của `Fe^2+`/Fe nhỏ hơn `Cu^2+`/Cu.
+ Pin Al–Cu có E° = 2,016 V. > 0,340 + 1,676 = 2,016 V.
- Trong pin Fe–Cu, Cu là cực âm. > Fe có E° nhỏ hơn nên là cực âm.
?ds Điện phân dung dịch KCl (điện cực trơ, có màng ngăn).
+ Cathode thu được `H2`. > Nước bị khử.
+ Anode thu được `Cl2`. > `Cl^-` bị oxi hóa trước nước.
- Thu được kim loại K. > `K^+` không bị khử trong dung dịch.
+ Dung dịch sau điện phân có KOH. > `2KCl + 2H2O -> 2KOH + H2 + Cl2`.
?tl Trình bày cách dùng bảng thế điện cực chuẩn để dự đoán phản ứng giữa kim loại và dung dịch muối. Lấy hai ví dụ.
> Kim loại A khử được ion của B khi E° của cặp A nhỏ hơn E° của cặp B. Ví dụ: `Zn + Cu^2+ -> Zn^2+ + Cu` vì –0,762 nhỏ hơn 0,340; `Cu + 2Ag^+ -> Cu^2+ + 2Ag` vì 0,340 nhỏ hơn 0,799. Ngược lại Cu không khử được `Zn^2+`. Lưu ý kim loại như Na, K, Ca sẽ tác dụng với nước trước.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho E°pin (Ni–Cu) = 0,597 V và E°(`Cu^2+`/Cu) = +0,340 V, Ni là cực âm. E°(`Ni^2+`/Ni) bằng
= –0,257 V
- +0,257 V
- +0,937 V
- –0,937 V
> 0,340 – 0,597 = –0,257 V.
? Trong pin Zn–Ag, khi khối lượng cathode tăng 4,32 g thì khối lượng anode giảm (Zn = 65, Ag = 108)
= 1,30 g
- 2,60 g
- 4,32 g
- 0,65 g
> n(Ag) = 0,04 mol, n(Zn) = 0,02 mol, m = 1,30 g.
? Cho E°(`Fe^3+`/`Fe^2+`) = +0,771 V, E°(`I2`/`2I^-`) = +0,535 V. Phản ứng xảy ra ở điều kiện chuẩn là
= `2Fe^3+ + 2I^- -> 2Fe^2+ + I2`
- `2Fe^2+ + I2 -> 2Fe^3+ + 2I^-`
- `Fe^3+ + 3I^- -> Fe + I2`
- `Fe^2+ + 2I^- -> Fe + I2`
> `I^-` là chất khử của cặp có E° nhỏ hơn, khử `Fe^3+` thành `Fe^2+`.
? Điện phân dung dịch chứa NaCl và `CuSO4` có cùng số mol đến khi `Cu^2+` vừa hết. Khí thu được ở anode gồm
= `Cl2` và `O2`
- chỉ `Cl2`
- chỉ `O2`
- `H2` và `Cl2`
> `Cl^-` nhường 1 phần electron, `Cu^2+` cần 2 phần nên nước phải nhường tiếp.
? Điện phân dung dịch `M(NO3)2` với I = 1,93 A trong 1 000 giây, thu được 0,64 g kim loại (F = 96 500 C/mol). M là
= Cu (64)
- Zn (65)
- Ni (58,7)
- Pb (207)
> n(e) = 0,02 mol, n(M) = 0,01 mol, M = 64 g/mol.
? Trong sản xuất nhôm bằng điện phân nóng chảy, anode bằng than chì phải thay thường xuyên vì
= bị oxygen sinh ra đốt cháy thành CO, `CO2`
- bị nhôm lỏng hòa tan hoàn toàn
- bị cryolite khử
- bị dòng điện làm bay hơi
> `O2` ở nhiệt độ cao phản ứng với C.
? Nhúng thanh Zn vào dung dịch `CuSO4`, nối với thanh Cu nhúng cùng dung dịch bằng dây dẫn. Phát biểu đúng là
= Cu bám cả lên thanh Zn và thanh Cu, Zn tan nhanh hơn
- thanh Cu tan dần
- không có electron chạy trong dây dẫn
- Zn không phản ứng khi đã nối với Cu
> Zn vừa phản ứng trực tiếp với `Cu^2+`, vừa tạo pin Zn–Cu.
? Một pin chanh tạo ra khoảng 0,9 V. Để đèn LED 2,5 V sáng cần mắc nối tiếp ít nhất
= 3 pin
- 2 pin
- 1 pin
- 5 pin
> 2·0,9 = 1,8 V chưa đủ, 3·0,9 = 2,7 V.
?ds Ghép pin từ hai điện cực chuẩn `Ni^2+`/Ni (–0,257 V) và `Ag^+`/Ag (+0,799 V).
+ Electron đi từ Ni sang Ag trong dây dẫn. > Ni là cực âm.
+ Phản ứng chung: `Ni + 2Ag^+ -> Ni^2+ + 2Ag`. > Ni nhường 2e, mỗi `Ag^+` nhận 1e.
- E°pin = 2·0,799 + 0,257 = 1,855 V. > Không nhân E° với hệ số; E°pin = 1,056 V.
- Nồng độ `Ag^+` tăng dần. > `Ag^+` bị khử nên giảm.
?ds Điện phân 500 mL dung dịch `AgNO3` 0,1 M (điện cực trơ), I = 1,93 A trong 1 500 giây. F = 96 500 C/mol, Ag = 108.
+ n(e) = 0,03 mol. > 1,93·1 500/96 500 = 0,03.
+ m(Ag) = 3,24 g. > 0,03·108.
- `AgNO3` đã hết. > Ban đầu 0,05 mol, còn 0,02 mol.
+ Nồng độ `HNO3` sau điện phân là 0,06 M (thể tích không đổi). > n(`H^+`) = n(e) = 0,03 mol, trong 0,5 L.
?so Cho E°(`Mg^2+`/Mg) = –2,36 V, E°(`Ag^+`/Ag) = +0,80 V. Sức điện động chuẩn của pin Mg–Ag là bao nhiêu volt? | 3.16 | V
> 0,80 + 2,36 = 3,16 V.
?so Điện phân NaCl nóng chảy với I = 10 A trong 9 650 giây. Khối lượng Na thu được là bao nhiêu gam? (Na = 23, F = 96 500 C/mol) | 23 | g
> n(e) = 10·9 650/96 500 = 1 mol = n(Na), m = 23 g.
?so Điện phân dung dịch `CuCl2` thu được 1,92 g Cu ở cathode. Thể tích khí `Cl2` ở anode (đkc) là bao nhiêu lít? (Cu = 64, làm tròn đến hàng phần trăm) | 0.74 | L
> n(`Cl2`) = n(Cu) = 0,03 mol, V = 0,03·24,79 = 0,7437 ≈ 0,74 L.
?so Có bao nhiêu kim loại trong dãy Na, Mg, Al, Cu, Ag, Zn thường được sản xuất bằng điện phân nóng chảy? | 3 |
> Na, Mg, Al: 3 kim loại.
?tl Điện phân 1 L dung dịch NaCl 0,5 M (có màng ngăn) đến khi thu được 1,2395 L khí ở cathode (đkc). Tính số mol NaOH tạo ra, thời gian điện phân nếu I = 5 A, và nồng độ NaCl còn lại (thể tích không đổi).
> n(`H2`) = 0,05 mol, n(NaOH) = 0,1 mol (`2NaCl + 2H2O -> 2NaOH + H2 + Cl2`). n(e) = 0,1 mol, t = 0,1·96 500/5 = 1 930 giây. NaCl còn 0,4 mol: 0,4 M.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Cho E°(`Cu^2+`/Cu) = +0,340 V, E°(`Fe^3+`/`Fe^2+`) = +0,771 V, E°(`Fe^2+`/Fe) = –0,440 V. Cho Cu vào dung dịch `FeCl3` thì
= Cu tan, tạo `CuCl2` và `FeCl2`
- Cu tan, tạo Fe bám trên Cu
- không có phản ứng
- có khí `H2` thoát ra mạnh
> `Cu + 2FeCl3 -> CuCl2 + 2FeCl2`. Cu không khử được `Fe^2+`. Phản ứng này dùng để ăn mòn mạch in.
? Pin xe điện dung lượng 48 A·h cung cấp điện lượng tối đa bằng
= 172 800 C
- 48 000 C
- 2 880 C
- 4 800 C
> 48·3 600 = 172 800 C.
? Một acquy chì phóng điện theo phản ứng `Pb + PbO2 + 2H2SO4 -> 2PbSO4 + 2H2O`. Khi có 1 mol electron chuyển qua dây dẫn thì số mol `H2SO4` tiêu thụ là
= 1 mol
- 2 mol
- 0,5 mol
- 4 mol
> Mỗi mol Pb nhường 2 mol electron, ứng với 2 mol `H2SO4`.
?ds Nhóm học sinh điện phân dung dịch `CuSO4` bằng hai điện cực than chì rồi đổi cực nguồn điện.
+ Trước khi đổi cực, Cu bám lên cathode. > `Cu^2+` bị khử.
+ Sau khi đổi cực, lớp Cu tan ra. > Điện cực phủ Cu trở thành anode: `Cu -> Cu^2+ + 2e`.
- Sau khi đổi cực, khí `O2` thoát ra ngay ở điện cực phủ Cu. > Cu bị oxi hóa trước nước, hết Cu mới có `O2`.
+ Khi đổi cực, Cu bám lên điện cực còn lại. > Điện cực đó thành cathode.
?so Điện phân dung dịch chứa 0,02 mol `AgNO3` và 0,02 mol `Cu(NO3)2` với n(e) = 0,05 mol. Khối lượng kim loại bám ở cathode là bao nhiêu gam? (Ag = 108, Cu = 64) | 3.12 | g
> Ag dùng 0,02 mol e: 2,16 g. Còn 0,03 mol e tạo 0,015 mol Cu: 0,96 g. Tổng 3,12 g.
?so Để sản xuất 1 tấn Al bằng điện phân nóng chảy `Al2O3` theo lí thuyết cần tối thiểu bao nhiêu tấn `Al2O3`? (làm tròn đến hàng phần trăm; Al = 27, O = 16) | 1.89 | tấn
> m = 102/54 = 1,889 ≈ 1,89 tấn.
?tl Mắc nối tiếp bình 1 (dung dịch `AgNO3`) và bình 2 (dung dịch muối `XSO4`), điện cực trơ. Sau một thời gian, cathode bình 1 tăng 5,4 g, cathode bình 2 tăng 1,6 g và chưa có khí ở cathode. Xác định X.
> n(Ag) = 5,4/108 = 0,05 mol = n(e). n(X) = 0,025 mol. M(X) = 1,6/0,025 = 64 g/mol, X là Cu.
?tl Đề xuất một thí nghiệm đơn giản phân biệt cực âm, cực dương của một nguồn điện một chiều đã mất nhãn bằng nước muối và giấy tẩm phenolphthalein. Giải thích.
> Đặt hai đầu dây của nguồn lên giấy tẩm nước muối có phenolphthalein, cách nhau một khoảng. Chỗ nào giấy chuyển màu hồng là cực âm, vì ở cathode: `2H2O + 2e -> H2 + 2OH^-`, `OH^-` làm phenolphthalein hóa hồng.
""")
