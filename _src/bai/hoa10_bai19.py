from h10 import bai
B = bai(19, "Tốc độ phản ứng", "⏱️", """
📈 | Tốc độ phản ứng | Khái niệm, tốc độ trung bình
✖️ | Định luật tác dụng khối lượng | Biểu thức tốc độ tức thời, hằng số tốc độ
🌡️ | Các yếu tố ảnh hưởng | Nồng độ, áp suất, nhiệt độ, diện tích bề mặt, xúc tác
🍲 | Ứng dụng | Bảo quản thực phẩm, nấu ăn, sản xuất
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm tốc độ phản ứng
: a) Tốc độ phản ứng là đại lượng đặc trưng cho sự [[nhanh, chậm|nóng, lạnh|nhiều, ít]] của phản ứng hóa học.
: b) Tốc độ phản ứng được tính bằng sự thay đổi [[nồng độ|màu sắc|nhiệt độ]] của chất phản ứng hoặc sản phẩm trong một đơn vị [[thời gian|thể tích|khối lượng]].
: c) Đơn vị thường dùng là [[mol/(L·s)|mol/L|L/mol]].
: d) Sắt gỉ trong không khí là phản ứng [[chậm|nhanh]], khí gas cháy là phản ứng [[nhanh|chậm]].
@ Hoạt động 2. Tốc độ trung bình
Với phản ứng aA + bB → cC + dD: $$\overline{v}=-\frac{1}{a}\cdot\frac{\Delta C_A}{\Delta t}=-\frac{1}{b}\cdot\frac{\Delta C_B}{\Delta t}=\frac{1}{c}\cdot\frac{\Delta C_C}{\Delta t}=\frac{1}{d}\cdot\frac{\Delta C_D}{\Delta t}$$
: a) Với chất phản ứng, biến thiên nồng độ ΔC có giá trị [[âm|dương]] nên phải thêm dấu trừ.
: b) Phản ứng `2H2O2 -> 2H2O + O2`: sau 100 s nồng độ `H2O2` giảm từ 1,0 M xuống 0,8 M. Biến thiên nồng độ của `H2O2` là [[−0,2|+0,2|−0,8]] M.
: c) Tốc độ trung bình là [[0,001|0,002|0,01]] M/s.
: d) Khi phản ứng diễn ra, nồng độ chất phản ứng giảm dần nên tốc độ thường [[giảm dần|tăng dần|không đổi]].
! nhớ chia cho hệ số của chất trong phương trình để giá trị tốc độ không phụ thuộc vào chất được chọn.
@ Hoạt động 3. Định luật tác dụng khối lượng
Xét phản ứng đơn giản: aA + bB → sản phẩm, biểu thức tốc độ $v=k\cdot C_A^a\cdot C_B^b$.
: a) k gọi là [[hằng số tốc độ phản ứng|nồng độ|hệ số nhiệt độ]], chỉ phụ thuộc vào [[nhiệt độ|nồng độ|thời gian]] và bản chất các chất phản ứng.
: b) Khi nồng độ các chất đều bằng 1 M thì v bằng [[k|1|0]].
: c) Với `H2 + I2 -> 2HI`, v = k·C(`H2`)·C(`I2`). Nếu tăng nồng độ `H2` gấp 2 lần thì v tăng [[2 lần|4 lần|3 lần]].
: d) Với `2NO + O2 -> 2NO2`, v = k·C²(NO)·C(`O2`). Nếu tăng nồng độ NO gấp 3 lần thì v tăng [[9 lần|3 lần|6 lần]].
! giá trị k càng lớn, phản ứng càng nhanh.
@ Hoạt động 4. Các yếu tố ảnh hưởng
: a) Tăng nồng độ chất phản ứng thì số va chạm hiệu quả [[tăng|giảm]], tốc độ phản ứng [[tăng|giảm]].
: b) Tăng áp suất làm tăng tốc độ của phản ứng có chất [[khí|rắn|lỏng]] tham gia, vì nồng độ khí [[tăng|giảm]].
: c) Tăng nhiệt độ làm các hạt chuyển động [[nhanh hơn|chậm hơn]], tốc độ phản ứng [[tăng|giảm]].
: d) Đập nhỏ chất rắn làm [[tăng diện tích bề mặt tiếp xúc|tăng nồng độ dung dịch|giảm nhiệt độ]] nên phản ứng nhanh hơn.
: e) Chất xúc tác làm [[tăng|giảm]] tốc độ phản ứng, sau phản ứng khối lượng và bản chất hóa học của nó [[không đổi|giảm một nửa|mất hết]].
! chất xúc tác giúp phản ứng đi theo con đường có năng lượng hoạt hóa thấp hơn.
@ Hoạt động 5. Hệ số nhiệt độ Van’t Hoff
Công thức: $\dfrac{v_{T_2}}{v_{T_1}}=\gamma^{\frac{T_2-T_1}{10}}$
: a) Khi nhiệt độ tăng thêm 10 °C, tốc độ phản ứng thường tăng [[2 – 4 lần|10 lần|0,5 lần]].
: b) Số γ gọi là [[hệ số nhiệt độ Van’t Hoff|hằng số tốc độ|hằng số khí]].
: c) Với γ = 2, tăng nhiệt độ từ 20 °C lên 50 °C thì tốc độ tăng [[8|6|3]] lần.
@@ II. Luyện tập
@ Bài 1. Yếu tố nào đã được vận dụng?
% Nồng độ | Nhiệt độ | Diện tích bề mặt | Chất xúc tác | Áp suất
* Cho thực phẩm vào tủ lạnh để giữ lâu :: Nhiệt độ
* Chẻ nhỏ củi trước khi nhóm bếp :: Diện tích bề mặt
* Dùng bình oxygen thay cho không khí để đốt acetylene :: Nồng độ
* Thêm men vào cơm nếp để làm rượu :: Chất xúc tác
* Nén hỗn hợp khí `N2`, `H2` khi tổng hợp ammonia :: Áp suất
@w Bài 2. Tính tốc độ trung bình
Phản ứng `N2O5 -> 2NO2 + 1/2 O2` có nồng độ `N2O5` ban đầu 2,33 M, sau 184 s còn 2,08 M. Tính tốc độ trung bình của phản ứng trong khoảng thời gian này.
> $\overline{v}=-\dfrac{2{,}08-2{,}33}{184}=\dfrac{0{,}25}{184}\approx1{,}36\cdot10^{-3}$ (M/s).
@w Bài 3. Thí nghiệm của bạn Minh
Minh cho cùng khối lượng `CaCO3` dạng viên vào cốc 1 và dạng bột vào cốc 2, mỗi cốc có 50 mL dung dịch HCl 1 M. Dự đoán hiện tượng, giải thích. Yếu tố nào cần giữ giống nhau ở hai cốc?
> Cả hai cốc đều sủi bọt khí `CO2`: `CaCO3 + 2HCl -> CaCl2 + CO2 + H2O`. Cốc 2 sủi bọt mạnh hơn, chất rắn tan hết trước vì dạng bột có diện tích tiếp xúc với acid lớn hơn.<br>Cần giữ giống nhau: khối lượng `CaCO3`, thể tích và nồng độ HCl, nhiệt độ.
@@ III. Vận dụng
@w Bài 4. Nồi áp suất
Vì sao nấu thịt bằng nồi áp suất nhanh mềm hơn nồi thường?
> Trong nồi kín, áp suất hơi cao hơn áp suất khí quyển nên nước sôi ở nhiệt độ cao hơn 100 °C (khoảng 120 °C). Nhiệt độ cao hơn làm tăng tốc độ các phản ứng làm chín, mềm thức ăn nên thời gian nấu ngắn lại.
@w Bài 5. Bảo quản thức ăn
Ở 30 °C, một hộp sữa tươi để được 6 giờ thì chua. Coi tốc độ phản ứng làm sữa chua tuân theo quy tắc Van’t Hoff với γ = 2. Nếu để ở 10 °C thì sữa giữ được bao lâu?
> Nhiệt độ giảm 20 °C nên tốc độ giảm 2² = 4 lần.<br>Thời gian giữ được tăng 4 lần: 6 · 4 = 24 (giờ).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Tốc độ phản ứng cho biết
= sự nhanh hay chậm của phản ứng
- lượng nhiệt tỏa ra của phản ứng
- lượng sản phẩm tối đa thu được
- thứ tự các chất tham gia phản ứng
> Tốc độ phản ứng đặc trưng cho sự nhanh, chậm của phản ứng.
? Đơn vị nào sau đây là đơn vị của tốc độ phản ứng?
= M/s
- M
- s/M
- M·s
> Tốc độ = biến thiên nồng độ : thời gian.
? Phản ứng nào sau đây xảy ra chậm nhất ở điều kiện thường?
= Sắt bị gỉ trong không khí ẩm
- Kết tủa AgCl tạo thành khi trộn `AgNO3` với NaCl
- Trung hòa HCl bằng NaOH
- Kim loại Na tác dụng với nước
> Sắt gỉ diễn ra trong nhiều ngày; các phản ứng còn lại xảy ra rất nhanh.
? Yếu tố nào sau đây <b>không</b> ảnh hưởng đến tốc độ phản ứng?
= Thời gian xảy ra phản ứng
- Nồng độ chất phản ứng
- Nhiệt độ
- Chất xúc tác
> Các yếu tố ảnh hưởng: nồng độ, áp suất (chất khí), nhiệt độ, diện tích bề mặt, chất xúc tác.
? Khi tăng nồng độ chất phản ứng, tốc độ phản ứng thường tăng vì
= số va chạm hiệu quả giữa các hạt tăng
- năng lượng hoạt hóa giảm
- hằng số tốc độ k tăng
- khối lượng sản phẩm tăng
> Nồng độ lớn hơn thì các hạt va chạm nhiều hơn. Hằng số k không phụ thuộc nồng độ.
? Chất xúc tác có vai trò
= làm tăng tốc độ phản ứng mà không bị biến đổi sau phản ứng
- làm tăng tốc độ phản ứng và bị tiêu hao hết
- làm tăng lượng sản phẩm tối đa
- làm phản ứng tỏa nhiều nhiệt hơn
> Chất xúc tác được bảo toàn về khối lượng và bản chất hóa học sau phản ứng.
? Áp suất ảnh hưởng đến tốc độ của phản ứng nào sau đây?
= `N2(g) + 3H2(g) -> 2NH3(g)`
- `Zn(s) + 2HCl(aq) -> ZnCl2(aq) + H2(g)`
- `NaOH(aq) + HCl(aq) -> NaCl(aq) + H2O(l)`
- `Fe(s) + CuSO4(aq) -> FeSO4(aq) + Cu(s)`
> Áp suất chỉ ảnh hưởng rõ rệt khi có chất khí tham gia phản ứng (là chất phản ứng).
? Trong biểu thức $v=k\cdot C_A\cdot C_B$, hằng số k phụ thuộc vào
= nhiệt độ và bản chất các chất phản ứng
- nồng độ chất phản ứng
- thời gian phản ứng
- thể tích bình phản ứng
> k chỉ phụ thuộc bản chất phản ứng và nhiệt độ.
? Biểu thức tốc độ tức thời của phản ứng đơn giản `2CO + O2 -> 2CO2` là
= $v=k\cdot C_{\text{CO}}^2\cdot C_{\text{O}_2}$
- $v=k\cdot C_{\text{CO}}\cdot C_{\text{O}_2}$
- $v=k\cdot C_{\text{CO}_2}^2$
- $v=k\cdot C_{\text{CO}}\cdot C_{\text{O}_2}^2$
> Số mũ là hệ số của chất phản ứng: CO có hệ số 2, `O2` có hệ số 1.
? Để hạn chế tốc độ ôi thiu của thực phẩm, người ta thường
= bảo quản trong tủ lạnh
- phơi dưới ánh nắng
- cắt nhỏ rồi để ngoài không khí
- đặt gần bếp lửa
> Nhiệt độ thấp làm giảm tốc độ các phản ứng phân hủy thực phẩm.
? Cho cùng một khối lượng Zn vào dung dịch HCl 1 M dư. Zn ở dạng nào phản ứng nhanh nhất?
= Bột mịn
- Viên
- Lá mỏng
- Thỏi
> Dạng bột có diện tích bề mặt tiếp xúc lớn nhất.
? Khi nhiệt độ tăng thêm 10 °C, tốc độ của đa số phản ứng tăng khoảng
= 2 – 4 lần
- 10 – 20 lần
- 0,5 – 1 lần
- 100 lần
> Đó là quy tắc Van’t Hoff.
? Thổi không khí giàu oxygen vào lò luyện gang giúp than cháy nhanh hơn. Yếu tố được vận dụng là
= nồng độ
- diện tích bề mặt
- chất xúc tác
- kích thước lò
> Tăng nồng độ `O2` làm tăng tốc độ phản ứng cháy.
? Cho phản ứng A → B. Nồng độ của A ban đầu 0,5 M, sau 20 s còn 0,3 M. Tốc độ trung bình của phản ứng là
= 0,010 M/s
- 0,015 M/s
- 0,025 M/s
- 0,200 M/s
> (0,5 − 0,3) : 20 = 0,01 (M/s).
? Đồ thị nào phù hợp với nồng độ sản phẩm theo thời gian? {{nong_do([(DO, "(1)", 1, .15, 3), (XA, "(2)", 0, .8, 3)])}}
= Đường (2), vì nồng độ sản phẩm tăng dần
- Đường (1), vì nồng độ sản phẩm giảm dần
- Cả hai đường
- Không đường nào
> Sản phẩm ban đầu chưa có, sau đó tăng dần; đường (1) là của chất phản ứng.
?ds Cho Zn viên tác dụng với dung dịch HCl trong các điều kiện khác nhau.
+ Dùng HCl 2 M thay cho HCl 1 M thì khí thoát ra nhanh hơn. > Nồng độ acid tăng làm tốc độ tăng.
+ Đun nóng nhẹ thì khí thoát ra nhanh hơn. > Nhiệt độ tăng làm tốc độ tăng.
- Thay Zn viên bằng bột Zn cùng khối lượng thì phản ứng chậm hơn. > Bột có diện tích tiếp xúc lớn hơn nên phản ứng nhanh hơn.
- Pha thêm nước vào dung dịch HCl thì phản ứng nhanh hơn. > Pha loãng làm giảm nồng độ acid, phản ứng chậm lại.
?ds Cho vài hạt `MnO2` vào ống nghiệm đựng dung dịch `H2O2`, khí thoát ra rất mạnh: `2H2O2 -> 2H2O + O2`.
+ `MnO2` là chất xúc tác. > Nó làm phản ứng phân hủy `H2O2` nhanh hơn.
- Sau phản ứng, khối lượng `MnO2` giảm đi. > Khối lượng chất xúc tác không đổi.
+ Có thể lọc lấy `MnO2` để dùng lại. > `MnO2` không tan và không bị biến đổi.
- Lượng `O2` thu được nhiều hơn so với khi không có `MnO2`. > Xúc tác chỉ làm phản ứng nhanh hơn, không làm tăng tổng lượng sản phẩm.
?tl Nêu các yếu tố ảnh hưởng đến tốc độ phản ứng và cho biết khi tăng từng yếu tố thì tốc độ thay đổi thế nào.
> Nồng độ chất phản ứng, áp suất (với phản ứng có chất khí tham gia), nhiệt độ, diện tích bề mặt tiếp xúc của chất rắn: khi tăng thì tốc độ phản ứng tăng. Chất xúc tác: làm tăng tốc độ phản ứng, còn lại nguyên vẹn sau phản ứng.
?tl Viết biểu thức tính tốc độ trung bình của phản ứng `N2 + 3H2 -> 2NH3` theo từng chất.
> $\overline{v}=-\dfrac{\Delta C_{\text{N}_2}}{\Delta t}=-\dfrac{1}{3}\cdot\dfrac{\Delta C_{\text{H}_2}}{\Delta t}=\dfrac{1}{2}\cdot\dfrac{\Delta C_{\text{NH}_3}}{\Delta t}$
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho phản ứng đơn giản `2NO + O2 -> 2NO2`. Khi tăng nồng độ NO gấp 2 lần, giữ nguyên nồng độ `O2` và nhiệt độ thì tốc độ phản ứng tăng
= 4 lần
- 2 lần
- 8 lần
- 6 lần
> v tỉ lệ với bình phương nồng độ NO: 2² = 4.
? Cho phản ứng đơn giản `2NO + O2 -> 2NO2`. Nếu tăng áp suất của hệ lên 3 lần (nhiệt độ không đổi) thì tốc độ tăng
= 27 lần
- 9 lần
- 3 lần
- 6 lần
> Áp suất tăng 3 lần làm nồng độ mỗi khí tăng 3 lần: 3² · 3 = 27.
? Một phản ứng có γ = 3. Khi tăng nhiệt độ từ 25 °C lên 45 °C, tốc độ phản ứng tăng
= 9 lần
- 6 lần
- 3 lần
- 27 lần
> Nhiệt độ tăng 20 °C nên tốc độ tăng 3² = 9 lần.
? Khi tăng nhiệt độ thêm 30 °C thì tốc độ một phản ứng tăng 8 lần. Hệ số nhiệt độ γ bằng
= 2
- 3
- 4
- 2,67
> γ³ = 8 nên γ = 2.
? Cho phản ứng `2SO2 + O2 -> 2SO3`. Trong 10 s, nồng độ `SO2` giảm 0,04 M. Tốc độ trung bình của phản ứng là
= 0,002 M/s
- 0,004 M/s
- 0,008 M/s
- 0,001 M/s
> v = 1/2 · 0,04 : 10 = 0,002 (M/s).
? Trong phản ứng `N2 + 3H2 -> 2NH3`, tốc độ tiêu hao của `H2` là 0,06 M/s. Tốc độ tạo thành `NH3` là
= 0,04 M/s
- 0,06 M/s
- 0,09 M/s
- 0,02 M/s
> Tốc độ tạo `NH3` bằng 2/3 tốc độ tiêu hao `H2`: 0,06 · 2 : 3 = 0,04 (M/s).
? Cho a gam bột Mg vào 100 mL dung dịch HCl 1 M (thí nghiệm 1) và a gam bột Mg vào 200 mL dung dịch HCl 1 M (thí nghiệm 2), cùng nhiệt độ, HCl đều dư. Tốc độ ban đầu của hai thí nghiệm
= như nhau vì nồng độ HCl bằng nhau
- thí nghiệm 2 nhanh gấp đôi vì thể tích gấp đôi
- thí nghiệm 1 nhanh hơn vì ít dung dịch hơn
- không so sánh được
> Tốc độ phụ thuộc nồng độ chứ không phụ thuộc thể tích dung dịch.
? Khi ninh xương, biện pháp nào sau đây <b>không</b> làm xương nhanh mềm hơn?
= Dùng cả khúc xương to, không chặt nhỏ
- Dùng nồi áp suất
- Chặt nhỏ xương trước khi ninh
- Cho thêm một ít chất chua (giấm, sấu)
> Để cả khúc thì diện tích tiếp xúc nhỏ, phản ứng chậm hơn.
? Trong phản ứng giữa đá vôi và dung dịch HCl, khí thoát ra nhanh nhất ở trường hợp nào?
= Bột đá vôi, HCl 2 M, 50 °C
- Bột đá vôi, HCl 1 M, 50 °C
- Viên đá vôi, HCl 2 M, 50 °C
- Bột đá vôi, HCl 2 M, 25 °C
> Kết hợp diện tích bề mặt lớn, nồng độ cao và nhiệt độ cao.
? Hai đường biểu diễn thể tích khí `O2` thu được khi phân hủy cùng một lượng `H2O2`, có và không có xúc tác. {{nong_do([(DO, "(1)", 0, .85, 9), (XA, "(2)", 0, .85, 3)], "Thể tích O₂")}} Nhận xét đúng là
= (1) có xúc tác; thể tích khí cuối cùng của hai trường hợp bằng nhau
- (2) có xúc tác; thể tích khí cuối cùng của hai trường hợp bằng nhau
- (1) có xúc tác và thu được nhiều khí hơn khi phản ứng kết thúc
- (2) có xúc tác và thu được ít khí hơn khi phản ứng kết thúc
> Đường (1) dốc hơn lúc đầu nên phản ứng nhanh hơn. Cùng lượng `H2O2` nên lượng `O2` cuối cùng như nhau.
? Ở 20 °C một phản ứng kết thúc sau 72 phút, ở 40 °C kết thúc sau 8 phút. Hệ số nhiệt độ của phản ứng là
= 3
- 9
- 2
- 4,5
> Tốc độ tăng 72 : 8 = 9 lần khi tăng 20 °C: γ² = 9, γ = 3.
? Chất xúc tác sinh học có trong cơ thể người được gọi là
= enzyme
- hormone
- vitamin
- glucose
> Ví dụ amylase trong nước bọt xúc tác phân giải tinh bột.
?ds Cho phản ứng đơn giản `H2(g) + Cl2(g) -> 2HCl(g)` trong bình kín ở nhiệt độ không đổi.
+ Biểu thức tốc độ là v = k·C(`H2`)·C(`Cl2`). > Hệ số của hai chất đều là 1.
- Khi nồng độ `H2` giảm 2 lần, nồng độ `Cl2` tăng 2 lần thì tốc độ tăng 4 lần. > 1/2 · 2 = 1, tốc độ không đổi.
+ Khi nén thể tích bình còn một nửa thì tốc độ tăng 4 lần. > Nồng độ mỗi khí tăng 2 lần: 2 · 2 = 4.
- Khi nồng độ các chất giảm dần thì hằng số k cũng giảm dần. > k không phụ thuộc nồng độ.
?ds Theo dõi phản ứng `CaCO3 + 2HCl -> CaCl2 + CO2 + H2O`, người ta ghi được thể tích `CO2`: {{bang("Thời gian (s)|0|20|40|60|80|100;;V(CO₂) (mL)|0|40|64|76|80|80")}}
+ Tốc độ sinh khí trung bình trong 20 s đầu là 2 mL/s. > 40 : 20 = 2 (mL/s).
- Tốc độ sinh khí từ 20 s đến 40 s lớn hơn 20 s đầu. > (64 − 40) : 20 = 1,2 mL/s, nhỏ hơn 2 mL/s.
+ Từ giây 80 trở đi phản ứng đã dừng. > Thể tích khí không tăng nữa.
- Phản ứng chậm dần vì nhiệt độ dung dịch giảm mạnh. > Nguyên nhân chính là nồng độ HCl và lượng `CaCO3` giảm dần.
?so Cho phản ứng `2N2O5 -> 4NO2 + O2`. Ban đầu nồng độ `N2O5` là 0,92 M, sau 50 s còn 0,80 M. Tính tốc độ trung bình của phản ứng theo đơn vị 10⁻³ M/s. | 1.2 | ·10⁻³ M/s
> v = −1/2 · (0,80 − 0,92) : 50 = 0,0012 M/s = 1,2 · 10⁻³ M/s.
?so Một phản ứng có γ = 2. Ở 20 °C phản ứng kết thúc sau 160 giây. Ở 60 °C phản ứng kết thúc sau bao nhiêu giây? | 10 | giây
> Tăng 40 °C nên tốc độ tăng 2⁴ = 16 lần; t = 160 : 16 = 10 (giây).
?so Phản ứng đơn giản A + 2B → C có k = 0,5 (M⁻²·s⁻¹), nồng độ A là 0,4 M, nồng độ B là 0,5 M. Tính tốc độ tức thời (M/s). | 0.05 | M/s
> v = 0,5 · 0,4 · 0,5² = 0,05 (M/s).
?so Cho 1,2 g Mg vào dung dịch HCl dư, sau 40 giây Mg tan hết. Tính tốc độ sinh khí `H2` trung bình theo mL/s (đkc, làm tròn đến hàng phần mười). | 31.0 | mL/s
> n(`H2`) = 0,05 mol, V = 1 239,5 mL; 1 239,5 : 40 ≈ 30,99 ≈ 31 (mL/s).
?tl Cho phản ứng đơn giản `2A(g) + B(g) -> 2C(g)`. Nồng độ ban đầu của A là 0,6 M, của B là 0,4 M, k = 0,3 M⁻²·s⁻¹. Tính tốc độ ban đầu và tốc độ khi nồng độ A giảm đi 0,2 M.
> Ban đầu: v = 0,3 · 0,6² · 0,4 = 0,0432 (M/s).<br>Khi A giảm 0,2 M thì B giảm 0,1 M: C(A) = 0,4 M; C(B) = 0,3 M.<br>v = 0,3 · 0,4² · 0,3 = 0,0144 (M/s).
?tl Giải thích: a) vì sao than tổ ong có nhiều lỗ; b) vì sao khi bị bệnh sốt cao, tim đập và thở nhanh hơn.
> a) Các lỗ làm tăng diện tích tiếp xúc giữa than với oxygen nên than cháy nhanh và đều hơn.<br>b) Nhiệt độ cơ thể tăng làm các phản ứng chuyển hóa nhanh hơn, tiêu thụ nhiều oxygen hơn, nên cơ thể phải thở và bơm máu nhanh hơn để đáp ứng.
# nc | Bài tập vận dụng | Nâng cao | 40
? Phản ứng đơn giản A + B → C. Nồng độ ban đầu A 0,10 M; B 0,10 M. Khi nồng độ A còn 0,05 M thì tốc độ so với ban đầu bằng
= 1/4
- 1/2
- 1/8
- 3/4
> B cũng còn 0,05 M: (0,05 · 0,05) : (0,1 · 0,1) = 1/4.
? Ở 25 °C, một phản ứng có tốc độ v₁; γ = 3. Để tốc độ tăng 81 lần cần tăng nhiệt độ lên
= 65 °C
- 55 °C
- 75 °C
- 45 °C
> 3⁴ = 81 nên tăng 40 °C: 25 + 40 = 65 (°C).
? Cho 2,4 g Mg tác dụng với 200 mL dung dịch HCl 1,5 M. Sau 30 s, thu được 0,03 mol `H2`. Tốc độ trung bình tính theo HCl, `Mg + 2HCl -> MgCl2 + H2` (coi thể tích dung dịch không đổi) là
= 0,005 M/s
- 0,010 M/s
- 0,0025 M/s
- 0,001 M/s
> n(HCl) phản ứng = 0,06 mol, ΔC = −0,06 : 0,2 = −0,3 M; v = 1/2 · 0,3 : 30 = 0,005 (M/s).
? Khi tăng nhiệt độ từ 20 °C lên 50 °C tốc độ phản ứng X tăng 27 lần, tốc độ phản ứng Y tăng 8 lần. Khi tăng từ 20 °C lên 40 °C, tỉ số giữa số lần tăng của X và Y là
= 2,25
- 3,375
- 1,5
- 1,125
> γ(X) = 3, γ(Y) = 2. Tăng 20 °C: X tăng 9 lần, Y tăng 4 lần; 9 : 4 = 2,25.
?ds Trộn dung dịch `Na2S2O3` với dung dịch `H2SO4`, dung dịch đục dần do tạo sulfur: `Na2S2O3 + H2SO4 -> Na2SO4 + S + SO2 + H2O`. Đặt cốc lên tờ giấy có dấu X, ghi thời gian đến khi không nhìn thấy dấu X: {{bang("Thí nghiệm|C(Na₂S₂O₃)|Nhiệt độ|Thời gian;;1|0,05 M|25 °C|96 s;;2|0,10 M|25 °C|48 s;;3|0,05 M|35 °C|40 s")}} Thể tích các dung dịch và nồng độ `H2SO4` như nhau.
+ Thí nghiệm 1 và 2 cho thấy nồng độ tăng thì phản ứng nhanh hơn. > Chỉ khác nồng độ `Na2S2O3`, thời gian giảm từ 96 s còn 48 s.
- Thí nghiệm 2 và 3 cho thấy ảnh hưởng của riêng nhiệt độ. > Hai thí nghiệm này khác nhau cả nồng độ lẫn nhiệt độ.
+ Hệ số nhiệt độ γ của phản ứng khoảng 2,4. > So thí nghiệm 1 và 3: nhiệt độ tăng 10 °C, γ = 96 : 40 = 2,4.
- Ở 45 °C với `Na2S2O3` 0,05 M, thời gian khoảng 20 s. > 40 : 2,4 ≈ 16,7 (s).
?so Ở 30 °C, thịt bắt đầu ôi sau 4 giờ. Coi γ = 2,5. Ở 10 °C, thịt giữ được bao nhiêu giờ? | 25 | giờ
> Tốc độ giảm 2,5² = 6,25 lần; t = 4 · 6,25 = 25 (giờ).
?so Trên đỉnh núi, nước sôi ở 90 °C. Luộc một quả trứng ở 100 °C cần 6 phút. Coi tốc độ làm chín trứng có γ = 3. Trên đỉnh núi cần bao nhiêu phút để luộc trứng chín như vậy? | 18 | phút
> Giảm 10 °C nên tốc độ giảm 3 lần; t = 6 · 3 = 18 (phút).
?tl Hòa tan một mẫu Zn trong dung dịch HCl ở 20 °C hết 27 phút, ở 40 °C hết 3 phút. Hỏi ở 55 °C cần bao nhiêu giây để hòa tan hết mẫu Zn đó?
> Từ 20 °C lên 40 °C tốc độ tăng 9 lần: γ² = 9, γ = 3.<br>Từ 40 °C lên 55 °C tốc độ tăng $3^{1{,}5}$ ≈ 5,196 lần.<br>t = 180 : 5,196 ≈ 34,64 (giây).
?tl Trong công nghiệp, tổng hợp `NH3` từ `N2` và `H2` được thực hiện ở khoảng 400 – 500 °C, áp suất cao, có xúc tác Fe. Giải thích vai trò của từng điều kiện đối với tốc độ phản ứng.
> Nhiệt độ cao làm phân tử chuyển động nhanh, tăng số va chạm hiệu quả nên phản ứng nhanh hơn.<br>Áp suất cao làm tăng nồng độ các khí, tăng số va chạm nên tốc độ tăng.<br>Xúc tác Fe làm giảm năng lượng hoạt hóa (liên kết N≡N rất bền), phản ứng đạt tốc độ đủ lớn ở nhiệt độ không quá cao.
?tl Thiết kế thí nghiệm so sánh ảnh hưởng của nhiệt độ đến tốc độ phản ứng giữa viên vitamin C sủi và nước. Nêu dụng cụ, cách làm, cách so sánh.
> Dụng cụ: 2 cốc giống nhau, nhiệt kế, đồng hồ bấm giây, 2 viên sủi cùng loại, nước lạnh và nước ấm.<br>Cách làm: rót cùng thể tích nước lạnh (khoảng 10 °C) và nước ấm (khoảng 50 °C) vào hai cốc; thả đồng thời mỗi cốc một viên, bấm giờ đến khi viên tan hết.<br>So sánh: cốc nước ấm sủi bọt mạnh và tan hết nhanh hơn, chứng tỏ nhiệt độ tăng làm tăng tốc độ phản ứng. Chỉ thay đổi nhiệt độ, giữ nguyên các yếu tố khác.
""")
