from h10 import bai
B = bai(13, "Liên kết hydrogen và tương tác van der Waals", "💧", r"""
💧 | Liên kết hydrogen | Lực hút giữa H và F, O, N của phân tử khác
🦎 | Tương tác van der Waals | Lưỡng cực tạm thời và lưỡng cực vĩnh viễn
🌡️ | Ảnh hưởng đến tính chất | Nhiệt độ sôi, nhiệt độ nóng chảy, độ tan
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Liên kết hydrogen là gì?
{{lk_hydro()}}
: a) Trong phân tử nước, độ âm điện của O lớn hơn H nên nguyên tử H mang một phần điện tích [[dương|âm]], nguyên tử O mang một phần điện tích [[âm|dương]].
: b) Nguyên tử H của phân tử này bị hút bởi nguyên tử O còn [[cặp electron riêng|electron độc thân|neutron]] của phân tử khác, tạo thành liên kết [[hydrogen|ion|cộng hóa trị]].
: c) Liên kết hydrogen được biểu diễn bằng dấu [[ba chấm …|gạch nối –|mũi tên →]].
! liên kết hydrogen hình thành giữa nguyên tử H (đã liên kết với nguyên tử có độ âm điện lớn như F, O, N) với nguyên tử F, O, N khác còn cặp electron hóa trị chưa liên kết.
@ Hoạt động 2. Vai trò của liên kết hydrogen với nước
{{bang("Chất | H₂O | H₂S | CH₄;;Nhiệt độ sôi (°C) | 100 | −60,3 | −161,6")}}
: a) Khối lượng phân tử của `H2O` [[nhỏ hơn|lớn hơn]] `H2S`, nhưng nhiệt độ sôi của nước lại [[cao hơn|thấp hơn]] nhiều.
: b) Nguyên nhân: giữa các phân tử nước có [[liên kết hydrogen|liên kết ion|liên kết cho – nhận]] nên cần [[nhiều|ít]] năng lượng để tách chúng ra.
: c) Liên kết hydrogen làm [[tăng|giảm]] nhiệt độ nóng chảy và nhiệt độ sôi của nước, đồng thời giúp các chất như ethanol [[tan tốt|không tan]] trong nước.
@ Hoạt động 3. Tương tác van der Waals
: a) Phân tử có liên kết cộng hóa trị phân cực như HCl tồn tại lưỡng cực [[vĩnh viễn|tạm thời]].
: b) Ở khí hiếm và phân tử không phân cực, electron chuyển động không ngừng nên có lúc phân bố không đều, tạo lưỡng cực [[tạm thời|vĩnh viễn]].
: c) Tương tác van der Waals là lực hút [[tĩnh điện|hấp dẫn]] giữa các lưỡng cực của các phân tử hay nguyên tử.
: d) Tương tác này [[yếu hơn|mạnh hơn]] liên kết hydrogen, và yếu hơn nhiều so với liên kết ion, cộng hóa trị.
@ Hoạt động 4. Ảnh hưởng đến nhiệt độ sôi, nhiệt độ nóng chảy
{{bang("Chất | F₂ | Cl₂ | Br₂ | I₂;;Nhiệt độ sôi (°C) | −188 | −34 | 59 | 184")}}
: a) Từ `F2` đến `I2`, số electron và khối lượng phân tử [[tăng|giảm]] nên tương tác van der Waals [[tăng|giảm]], nhiệt độ sôi [[tăng|giảm]].
: b) Pentane (mạch thẳng) sôi ở 36 °C, neopentane (phân nhánh, cùng công thức `C5H12`) sôi ở 9,5 °C. Nguyên nhân: diện tích tiếp xúc giữa các phân tử pentane [[lớn hơn|nhỏ hơn]].
@@ II. Luyện tập
@ Bài 1. Giữa các phân tử cùng chất có liên kết hydrogen không?
% Có liên kết hydrogen | Không có liên kết hydrogen
* HF :: Có liên kết hydrogen
* `CH4` :: Không có liên kết hydrogen
* `NH3` :: Có liên kết hydrogen
* `CH3OH` :: Có liên kết hydrogen
* HCl :: Không có liên kết hydrogen
* `C2H6` :: Không có liên kết hydrogen
@w Bài 2. Vẽ liên kết hydrogen
Biểu diễn liên kết hydrogen giữa: a) hai phân tử HF; b) một phân tử HF và một phân tử `NH3`.
> a) H–F … H–F: nguyên tử H của phân tử này hút về phía F (còn 3 cặp electron riêng) của phân tử kia.<br>b) F–H … `NH3`: nguyên tử H của HF hút về phía N (còn 1 cặp electron riêng). Ngoài ra còn có thể có kiểu N–H … F–H.
@@ III. Vận dụng
@w Bài 3. Thằn lằn bám tường
Chân tắc kè có hàng triệu sợi lông rất nhỏ áp sát mặt tường. Vì sao nhờ đó nó bám được trên tường mà không cần keo?
> Các sợi lông cực nhỏ tạo diện tích tiếp xúc rất lớn với mặt tường. Ở khoảng cách rất gần, giữa các phân tử của lông và của tường có tương tác van der Waals. Mỗi tương tác rất yếu, nhưng tổng của rất nhiều tương tác đủ giữ con vật.
@w Bài 4. Đá nổi trên mặt nước
Trong nước đá, các phân tử nước liên kết hydrogen thành mạng có nhiều khoảng rỗng. Điều này giải thích hiện tượng nào trong đời sống?
> Do có nhiều khoảng rỗng, nước đá có khối lượng riêng nhỏ hơn nước lỏng nên đá nổi trên mặt nước, và chai nước đầy để trong ngăn đá có thể bị nứt vì nước nở ra khi đông đặc.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Liên kết hydrogen được hình thành giữa nguyên tử H đã liên kết với nguyên tử có độ âm điện lớn và
= nguyên tử F, O hoặc N còn cặp electron riêng
- nguyên tử C của phân tử khác
- ion kim loại
- nguyên tử H của phân tử khác
> Đây là điều kiện tạo liên kết hydrogen.
? Chất nào sau đây tạo được liên kết hydrogen giữa các phân tử của nó?
= `H2O`
- `CH4`
- `H2`
- `CO2`
> Có H liên kết với O, và O còn cặp electron riêng.
? Liên kết hydrogen thường được biểu diễn bằng
= dấu ba chấm
- một gạch nối
- hai gạch nối
- mũi tên
> Ví dụ: O–H … O.
? So với liên kết cộng hóa trị, liên kết hydrogen
= yếu hơn nhiều
- mạnh hơn nhiều
- có độ bền như nhau
- luôn mạnh gấp đôi
> Là lực hút giữa các phân tử.
? Nước có nhiệt độ sôi cao hơn `H2S` chủ yếu vì
= giữa các phân tử nước có liên kết hydrogen
- khối lượng phân tử của nước lớn hơn
- nước là hợp chất ion
- phân tử nước có liên kết đôi
> Khối lượng phân tử của nước còn nhỏ hơn `H2S`.
? Tương tác van der Waals là
= lực hút tĩnh điện giữa các lưỡng cực của các phân tử, nguyên tử
- liên kết bằng cặp electron dùng chung
- lực hút giữa các ion trái dấu
- lực hút giữa proton và neutron
> Lưỡng cực có thể tạm thời hoặc vĩnh viễn.
? Khi số electron và khối lượng phân tử tăng thì tương tác van der Waals nói chung
= tăng
- giảm
- không đổi
- biến mất
> Vì vậy nhiệt độ sôi của các halogen tăng từ `F2` đến `I2`.
? Trong các halogen `F2`, `Cl2`, `Br2`, `I2`, chất có nhiệt độ sôi cao nhất là
= `I2`
- `F2`
- `Cl2`
- `Br2`
> Tương tác van der Waals mạnh nhất.
? Ở điều kiện thường, nguyên tử khí hiếm hút nhau bằng
= tương tác van der Waals
- liên kết cộng hóa trị
- liên kết hydrogen
- liên kết ion
> Lưỡng cực tạm thời.
? Phân tử nào sau đây có lưỡng cực vĩnh viễn?
= HCl
- `H2`
- `N2`
- `Cl2`
> Liên kết H–Cl phân cực.
? Ethanol `C2H5OH` tan vô hạn trong nước, một nguyên nhân quan trọng là
= tạo được liên kết hydrogen với nước
- ethanol là hợp chất ion
- ethanol nhẹ hơn nước
- ethanol dễ bay hơi
> Nhóm O–H của ethanol tạo liên kết hydrogen với phân tử nước.
? Trong dãy He, Ne, Ar, Kr, nhiệt độ sôi
= tăng dần
- giảm dần
- không đổi
- tăng rồi giảm
> Số electron tăng, tương tác van der Waals tăng.
? Chất nào không tạo được liên kết hydrogen với nước?
= `CH4`
- `NH3`
- HF
- `CH3OH`
> C không có cặp electron riêng, độ âm điện của C không đủ lớn để H trong C–H tham gia.
?ds Xét nước đá và nước lỏng.
+ Trong nước lỏng có liên kết hydrogen giữa các phân tử. > Các liên kết này hình thành và đứt liên tục.
- Khi nước sôi, liên kết O–H trong phân tử bị phá vỡ. > Chỉ phá vỡ liên kết hydrogen giữa các phân tử.
+ Nước đá nổi trên nước lỏng. > Khối lượng riêng của nước đá nhỏ hơn.
- Nước đá là tinh thể ion. > Gồm các phân tử nước liên kết hydrogen với nhau.
?ds Xét tương tác van der Waals.
+ Có giữa các phân tử không phân cực như `N2`. > Do lưỡng cực tạm thời.
+ Càng mạnh khi diện tích tiếp xúc giữa các phân tử càng lớn. > Ví dụ pentane so với neopentane.
- Mạnh hơn liên kết cộng hóa trị. > Yếu hơn nhiều.
- Chỉ có ở chất rắn. > Có ở cả chất lỏng, chất khí.
?tl Nêu điều kiện cần và đủ để hai phân tử tạo được liên kết hydrogen với nhau.
> Nguyên tử H của phân tử này liên kết trực tiếp với nguyên tử có độ âm điện lớn như F, O, N; và phân tử kia có nguyên tử F, O, N còn ít nhất một cặp electron hóa trị chưa liên kết.
?tl Vì sao bromine ở thể lỏng còn chlorine ở thể khí ở điều kiện thường?
> Phân tử `Br2` có nhiều electron và khối lượng phân tử lớn hơn `Cl2`, tương tác van der Waals giữa các phân tử mạnh hơn nên nhiệt độ sôi cao hơn (59 °C so với −34 °C). Vì vậy ở 25 °C bromine là chất lỏng còn chlorine là chất khí.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Trong phân tử ethanol `CH3CH2OH`, số nguyên tử H có thể tham gia liên kết hydrogen là
= 1
- 6
- 5
- 3
> Chỉ nguyên tử H liên kết với O.
? Sắp xếp nhiệt độ sôi tăng dần của `CH4`, `H2S`, `H2O` là
= `CH4`, `H2S`, `H2O`
- `H2O`, `H2S`, `CH4`
- `H2S`, `CH4`, `H2O`
- `CH4`, `H2O`, `H2S`
> −161,6 °C; −60,3 °C; 100 °C.
? Hai chất butane (mạch thẳng) và isobutane (mạch nhánh) có cùng công thức `C4H10`. Nhận xét đúng là
= butane có nhiệt độ sôi cao hơn
- isobutane có nhiệt độ sôi cao hơn
- hai chất có nhiệt độ sôi bằng nhau
- cả hai tạo được liên kết hydrogen
> Mạch thẳng có diện tích tiếp xúc giữa các phân tử lớn hơn.
? Trong dãy HF, HCl, HBr, HI, chất có nhiệt độ sôi cao nhất là
= HF
- HCl
- HBr
- HI
> HF có liên kết hydrogen giữa các phân tử (19,5 °C).
? Từ HCl đến HI, nhiệt độ sôi tăng dần vì
= tương tác van der Waals tăng
- liên kết hydrogen mạnh dần
- độ phân cực tăng dần
- năng lượng liên kết H–X tăng dần
> Số electron, khối lượng phân tử tăng.
? Giữa các phân tử `NH3` và `H2O` trong dung dịch ammonia có thể có bao nhiêu kiểu liên kết hydrogen (kể cả giữa các phân tử cùng loại)?
= 4
- 2
- 3
- 1
> N…H–O; O…H–N; N…H–N; O…H–O.
? Chất nào có nhiệt độ sôi cao nhất trong các chất: `C2H6`, `CH3OH`, `C3H8`, `CH4`?
= `CH3OH`
- `C2H6`
- `C3H8`
- `CH4`
> Chỉ `CH3OH` có liên kết hydrogen.
? Dimethyl ether `CH3OCH3` và ethanol `C2H5OH` có cùng công thức phân tử. Ethanol sôi ở 78 °C, dimethyl ether sôi ở −24 °C vì
= ethanol có liên kết hydrogen giữa các phân tử
- khối lượng phân tử ethanol lớn hơn
- dimethyl ether là hợp chất ion
- dimethyl ether không có nguyên tử O
> Trong dimethyl ether, mọi H đều liên kết với C.
? Nguyên nhân nào làm ammonia `NH3` tan rất nhiều trong nước?
= `NH3` tạo liên kết hydrogen với nước
- `NH3` là chất khí
- `NH3` có khối lượng phân tử nhỏ
- `NH3` không phân cực
> Cả hai phân tử đều có H liên kết với nguyên tử độ âm điện lớn và có cặp electron riêng.
? Nhiệt độ sôi của các khí hiếm He, Ne, Ar lần lượt là −269 °C, −246 °C, −186 °C. Dự đoán hợp lí cho Kr là
= −153 °C
- −200 °C
- −250 °C
- −272 °C
> Cao hơn Ar do tương tác van der Waals mạnh hơn.
? Khi đun nước sôi, quá trình cần cung cấp năng lượng chủ yếu để
= thắng lực hút giữa các phân tử nước
- phá vỡ liên kết cộng hóa trị O–H
- tách nước thành hydrogen và oxygen
- biến nước thành các ion
> Hơi nước vẫn gồm các phân tử `H2O`.
?ds Cho bảng nhiệt độ sôi: `CH4` −161,6 °C; `NH3` −33,3 °C; `H2O` 100 °C; HF 19,5 °C.
+ `CH4` có nhiệt độ sôi thấp nhất vì giữa các phân tử không có liên kết hydrogen. > Chỉ có tương tác van der Waals yếu.
+ Ở 25 °C, trong bốn chất chỉ có nước ở thể lỏng. > Ba chất kia có nhiệt độ sôi dưới 25 °C.
- HF sôi thấp hơn nước nên HF không có liên kết hydrogen. > HF vẫn có liên kết hydrogen; mỗi phân tử nước tạo được nhiều liên kết hydrogen hơn.
- Khối lượng phân tử của bốn chất rất khác nhau. > Gần bằng nhau: 16; 17; 18; 20.
?ds Xét `I2` rắn.
+ Các phân tử `I2` hút nhau bằng tương tác van der Waals. > `I2` là phân tử không phân cực.
+ Iodine dễ thăng hoa. > Lực hút giữa các phân tử yếu.
- Khi iodine thăng hoa, liên kết I–I bị đứt. > Hơi iodine vẫn gồm phân tử `I2`.
- Iodine tan trong nước tốt hơn trong benzene. > Iodine không phân cực, tan tốt hơn trong benzene.
?so Một phân tử nước có tối đa bao nhiêu nguyên tử H có thể tham gia liên kết hydrogen với các phân tử nước khác? | 2 |
> Cả 2 nguyên tử H đều liên kết với O.
?so Pentane sôi ở 36 °C, neopentane sôi ở 9,5 °C. Nhiệt độ sôi của pentane cao hơn bao nhiêu độ? | 26.5 | °C
> 36 − 9,5 = 26,5 (°C).
?so Trong các chất `H2O`, HF, `NH3`, `CH4`, `H2S`, `C2H5OH`, có bao nhiêu chất tạo được liên kết hydrogen giữa các phân tử của nó? | 4 |
> Có 4 chất: `H2O`, HF, `NH3`, `C2H5OH`.
?so Khối lượng riêng của nước đá là 0,92 g/mL. Thể tích của khối nước đá có khối lượng 46 g là bao nhiêu? | 50 | mL
> 46 : 0,92 = 50 (mL).
?tl Giải thích vì sao butane có nhiệt độ sôi cao hơn isobutane.
> Hai chất có cùng khối lượng phân tử, đều không có liên kết hydrogen. Phân tử butane mạch thẳng có diện tích tiếp xúc giữa các phân tử lớn hơn phân tử isobutane mạch nhánh, nên tương tác van der Waals mạnh hơn, nhiệt độ sôi cao hơn.
?tl Trong ethanol, những nguyên tử H nào không tham gia liên kết hydrogen? Vì sao?
> Năm nguyên tử H liên kết với C (của nhóm `CH3` và `CH2`) không tham gia, vì độ âm điện của C không đủ lớn để H mang phần điện tích dương đáng kể. Chỉ nguyên tử H của nhóm OH tham gia.
# nc | Bài tập vận dụng | Nâng cao | 30
? Hòa tan HF vào nước. Kiểu liên kết hydrogen nào được dự đoán là mạnh nhất?
= F–H … O
- O–H … F
- O–H … O
- F–H … C
> H trong HF mang phần điện tích dương lớn nhất, O của nước dễ cho cặp electron hơn F.
? Nhiệt độ sôi của nước ở 1 bar khoảng 100 °C. Nếu không có liên kết hydrogen, từ dãy `H2Te` (−2 °C), `H2Se` (−41 °C), `H2S` (−60 °C) có thể dự đoán nhiệt độ sôi của nước khoảng
= −80 °C
- 100 °C
- 0 °C
- 50 °C
> Theo xu hướng giảm dần khi khối lượng phân tử giảm, giá trị phải thấp hơn −60 °C.
? Chất X có công thức `C2H6O`, sôi ở −24 °C; chất Y cùng công thức, sôi ở 78 °C. Kết luận đúng là
= Y có nhóm O–H
- X có nhóm O–H
- cả hai có nhóm O–H
- X có liên kết ion
> Y có liên kết hydrogen giữa các phân tử nên nhiệt độ sôi cao hơn hẳn.
?ds Trong phân tử DNA, hai mạch giữ với nhau nhờ liên kết hydrogen giữa các cặp base.
+ Liên kết hydrogen hình thành giữa H của N–H và O hoặc N còn cặp electron riêng. > Đúng điều kiện tạo liên kết hydrogen.
+ Hai mạch có thể tách nhau mà không phá vỡ liên kết cộng hóa trị trong mỗi mạch. > Liên kết hydrogen yếu hơn nhiều.
- Liên kết giữa hai mạch là liên kết ion. > Là liên kết hydrogen.
- Nhiều liên kết hydrogen hơn thì hai mạch dễ tách hơn. > Khó tách hơn.
?so Biết để phá vỡ 1 mol liên kết hydrogen trong nước cần khoảng 20 kJ, còn để phá vỡ 1 mol liên kết O–H cần 463 kJ. Năng lượng phá vỡ liên kết O–H gấp bao nhiêu lần (làm tròn đến hàng đơn vị)? | 23 | lần
> 463 : 20 = 23,15 ≈ 23 (lần).
?tl Vì sao mùa đông ở xứ lạnh, mặt hồ đóng băng nhưng cá vẫn sống được bên dưới?
> Nước đá có khối lượng riêng nhỏ hơn nước lỏng do mạng liên kết hydrogen tạo nhiều khoảng rỗng, nên băng nổi trên mặt hồ. Lớp băng cách nhiệt, giữ cho nước bên dưới không đông đặc, nhờ đó cá và sinh vật vẫn sống được.
?tl Vì sao dùng nước rửa tay bằng xà phòng sạch dầu mỡ hơn nước không? Biết phân tử xà phòng có một đầu phân cực và một đuôi hydrocarbon dài.
> Đầu phân cực của xà phòng tương tác tốt với nước (có liên kết hydrogen), còn đuôi hydrocarbon không phân cực tương tác van der Waals với dầu mỡ. Nhờ đó xà phòng kéo các giọt dầu mỡ phân tán vào nước và bị rửa trôi.
""")
