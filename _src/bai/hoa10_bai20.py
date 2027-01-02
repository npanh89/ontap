from h10 import bai
B = bai(20, "Ôn tập chương 6", "🚀", """
🗂️ | Hệ thống kiến thức | Tốc độ trung bình, tốc độ tức thời, các yếu tố
🧮 | Dạng bài tính toán | Định luật tác dụng khối lượng, hệ số Van’t Hoff
🔬 | Đọc thí nghiệm | Bảng số liệu, đồ thị nồng độ theo thời gian
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Công thức cần nhớ
: a) Tốc độ trung bình tính theo chất phản ứng có dấu [[trừ|cộng]] vì nồng độ của nó [[giảm|tăng]] theo thời gian.
: b) Biểu thức tốc độ của phản ứng đơn giản A + 2B → C là v = [[k·C(A)·C²(B)|k·C(A)·C(B)|k·C²(A)·C(B)|2k·C(A)·C(B)]].
: c) Hằng số tốc độ k thay đổi khi thay đổi [[nhiệt độ|nồng độ|thể tích bình]].
: d) Tăng nhiệt độ từ T₁ lên T₂ thì tốc độ tăng γ lũy thừa [[(T₂ − T₁) : 10|(T₂ − T₁) · 10|T₂ : T₁]] lần.
@ Hoạt động 2. Yếu tố và cách giải thích
% Tăng số hạt trong một đơn vị thể tích | Các hạt chuyển động nhanh hơn | Tăng diện tích tiếp xúc | Giảm năng lượng hoạt hóa
* Tăng nồng độ :: Tăng số hạt trong một đơn vị thể tích
* Tăng áp suất chất khí :: Tăng số hạt trong một đơn vị thể tích
* Tăng nhiệt độ :: Các hạt chuyển động nhanh hơn
* Nghiền nhỏ chất rắn :: Tăng diện tích tiếp xúc
* Thêm chất xúc tác :: Giảm năng lượng hoạt hóa
! bốn cách giải thích trên đều dẫn đến tăng số va chạm hiệu quả giữa các hạt.
@ Hoạt động 3. Đọc đồ thị
{{nong_do([(DO, "X", 1, .1, 4), (XA, "Y", 0, .7, 4)])}}
: a) X là [[chất phản ứng|sản phẩm|chất xúc tác]], Y là [[sản phẩm|chất phản ứng|chất xúc tác]].
: b) Đường cong càng dốc thì phản ứng càng [[nhanh|chậm]].
: c) Phản ứng nhanh nhất ở thời điểm [[ban đầu|giữa|cuối]], vì khi đó nồng độ chất phản ứng [[lớn nhất|nhỏ nhất]].
@@ II. Luyện tập
@ Bài 1. Tính toán từng bước
Phản ứng đơn giản `2NO + Cl2 -> 2NOCl` ở nhiệt độ không đổi.
: a) Giữ nguyên C(`Cl2`), tăng C(NO) 2 lần: tốc độ tăng [[4|2|8]] lần.
: b) Giữ nguyên C(NO), tăng C(`Cl2`) 2 lần: tốc độ tăng [[2|4|8]] lần.
: c) Tăng cả hai nồng độ lên 2 lần: tốc độ tăng [[8|4|6]] lần.
: d) Giảm áp suất của hệ 2 lần: tốc độ giảm [[8|4|2]] lần.
@w Bài 2. Xử lí số liệu
Phản ứng phân hủy `H2O2`: nồng độ `H2O2` tại 0 h; 3 h; 6 h; 9 h lần lượt là 1,000; 0,707; 0,500; 0,354 M. Tính tốc độ trung bình (M/h) trong từng khoảng 3 h và nhận xét.
> Với `2H2O2 -> 2H2O + O2`, v = −1/2 · ΔC : Δt.<br>0 – 3 h: 0,293 : 6 ≈ 0,0488; 3 – 6 h: 0,207 : 6 = 0,0345; 6 – 9 h: 0,146 : 6 ≈ 0,0243 (M/h).<br>Tốc độ giảm dần theo thời gian vì nồng độ `H2O2` giảm dần.
@@ III. Vận dụng
@w Bài 3. Trong nhà bếp
Nêu ba biện pháp trong nấu ăn hoặc bảo quản thức ăn có vận dụng kiến thức tốc độ phản ứng và cho biết yếu tố được vận dụng trong mỗi biện pháp.
> Ví dụ: (1) để thức ăn trong tủ lạnh: giảm nhiệt độ để làm chậm phản ứng gây ôi thiu; (2) thái nhỏ thịt trước khi ninh: tăng diện tích bề mặt; (3) ướp thịt với nước dứa: dùng enzyme làm xúc tác giúp thịt mềm nhanh; (4) hút chân không túi thực phẩm: giảm nồng độ oxygen.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Để so sánh mức độ nhanh, chậm của các phản ứng, người ta dùng đại lượng
= tốc độ phản ứng
- nhiệt tạo thành
- hiệu suất phản ứng
- số oxi hóa
> Tốc độ phản ứng đặc trưng cho sự nhanh, chậm của phản ứng.
? Trong quá trình phản ứng, tốc độ tính theo nồng độ của các chất phản ứng thường
= giảm dần theo thời gian
- tăng dần theo thời gian
- không thay đổi
- lúc tăng lúc giảm
> Nồng độ chất phản ứng giảm dần nên tốc độ giảm dần.
? Nghiền nguyên liệu trước khi đưa vào lò nung xi măng nhằm
= tăng diện tích bề mặt tiếp xúc
- tăng nồng độ nguyên liệu
- tăng nhiệt độ lò
- giảm lượng chất xúc tác
> Hạt nhỏ hơn thì tổng diện tích tiếp xúc lớn hơn, phản ứng nhanh hơn.
? Hằng số tốc độ k của phản ứng có giá trị bằng tốc độ phản ứng khi
= nồng độ mỗi chất phản ứng bằng 1 M
- nhiệt độ bằng 0 °C
- phản ứng kết thúc
- thời gian bằng 1 s
> Thay C = 1 M vào biểu thức định luật tác dụng khối lượng được v = k.
? Cho phản ứng `Zn(s) + H2SO4(aq) -> ZnSO4(aq) + H2(g)`. Yếu tố nào sau đây <b>không</b> làm thay đổi đáng kể tốc độ phản ứng?
= Tăng áp suất khí bên ngoài
- Tăng nồng độ `H2SO4`
- Tăng nhiệt độ
- Dùng bột Zn thay cho viên Zn
> Các chất phản ứng là chất rắn và dung dịch nên áp suất hầu như không ảnh hưởng.
? Người ta cho một ít men vào sữa để làm sữa chua. Men đóng vai trò
= chất xúc tác
- chất phản ứng chính
- dung môi
- chất bảo quản
> Enzyme do vi khuẩn trong men tạo ra xúc tác quá trình lên men.
? Ở nhiệt độ cao, tốc độ phản ứng lớn hơn chủ yếu do
= nhiều phân tử có đủ năng lượng để va chạm hiệu quả hơn
- nồng độ các chất tăng lên
- diện tích bề mặt tăng lên
- năng lượng liên kết tăng lên
> Các hạt chuyển động nhanh hơn, va chạm mạnh và nhiều hơn.
? Công thức nào sau đây tính đúng tốc độ trung bình của phản ứng `2HI -> H2 + I2`?
= $\overline{v}=-\dfrac{1}{2}\cdot\dfrac{\Delta C_{\text{HI}}}{\Delta t}$
- $\overline{v}=\dfrac{1}{2}\cdot\dfrac{\Delta C_{\text{HI}}}{\Delta t}$
- $\overline{v}=-\dfrac{\Delta C_{\text{H}_2}}{\Delta t}$
- $\overline{v}=-2\cdot\dfrac{\Delta C_{\text{HI}}}{\Delta t}$
> HI là chất phản ứng nên có dấu trừ, chia cho hệ số 2.
? Viên than tổ ong được đục nhiều lỗ để
= tăng diện tích tiếp xúc với không khí
- giảm khối lượng than
- giảm nhiệt độ cháy
- làm than cháy chậm lại
> Oxygen vào được nhiều hơn, than cháy nhanh và đều.
? Cho phản ứng A → 2B. Sau 10 s nồng độ B tăng 0,2 M. Tốc độ trung bình của phản ứng là
= 0,01 M/s
- 0,02 M/s
- 0,04 M/s
- 0,005 M/s
> v = 1/2 · 0,2 : 10 = 0,01 (M/s).
? Khi cho cùng lượng đá vôi vào các cốc đựng cùng thể tích HCl 1 M, cốc nào phản ứng chậm nhất?
= Cốc ngâm trong nước đá
- Cốc để ở nhiệt độ phòng
- Cốc ngâm trong nước 40 °C
- Cốc ngâm trong nước 60 °C
> Nhiệt độ càng thấp phản ứng càng chậm.
? Phát biểu nào sau đây <b>sai</b>?
= Chất xúc tác bị tiêu hao dần trong phản ứng
- Dùng chất xúc tác thích hợp làm tăng tốc độ phản ứng
- Enzyme là chất xúc tác sinh học
- Chất xúc tác làm giảm năng lượng hoạt hóa
> Chất xúc tác vẫn giữ nguyên khối lượng và bản chất hóa học sau phản ứng.
?ds Xét các biện pháp kĩ thuật sau.
+ Dùng bình chứa oxygen tinh khiết để đốt acetylene làm ngọn lửa nóng hơn vì phản ứng cháy nhanh hơn. > Nồng độ oxygen cao làm tăng tốc độ cháy.
+ Ướp lạnh cá tươi trên tàu đánh bắt bằng nước đá làm chậm quá trình ươn. > Nhiệt độ thấp làm giảm tốc độ phản ứng.
- Chẻ nhỏ củi làm tăng nồng độ của củi. > Chẻ nhỏ làm tăng diện tích bề mặt.
- Bơm khí `N2` vào gói bim bim làm tăng tốc độ oxi hóa dầu mỡ. > `N2` thay thế `O2` nên làm chậm quá trình oxi hóa.
?ds Cho phản ứng đơn giản A + B → C có v = k·C(A)·C(B).
+ Nếu tăng C(A) 3 lần, C(B) 2 lần thì v tăng 6 lần. > 3 · 2 = 6.
- Nếu giảm C(A) 2 lần thì k giảm 2 lần. > k không phụ thuộc nồng độ.
+ Khi C(A) = C(B) = 1 M thì v = k. > v = k · 1 · 1.
- Khi A phản ứng hết, tốc độ phản ứng đạt giá trị lớn nhất. > Khi C(A) = 0 thì v = 0.
?tl Hai bạn đốt hai que diêm giống nhau, một que trong không khí, một que trong bình khí oxygen. Dự đoán và giải thích.
> Que diêm trong bình oxygen cháy sáng, mãnh liệt hơn vì nồng độ oxygen trong bình (gần 100%) lớn hơn nhiều so với trong không khí (khoảng 21%), số va chạm hiệu quả tăng nên tốc độ cháy lớn hơn.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho phản ứng `CHCl3(g) + Cl2(g) -> CCl4(g) + HCl(g)`. Thực nghiệm cho thấy $v=k\cdot C_{\text{CHCl}_3}\cdot C_{\text{Cl}_2}^{0{,}5}$. Nếu nồng độ `Cl2` tăng 4 lần, nồng độ `CHCl3` không đổi thì tốc độ
= tăng 2 lần
- tăng 4 lần
- tăng 16 lần
- không đổi
> $4^{0{,}5}=\sqrt4=2$.
? Một phản ứng có γ = 3,1. Khi giảm nhiệt độ từ 40 °C xuống 30 °C thì tốc độ phản ứng
= giảm 3,1 lần
- tăng 3,1 lần
- giảm 31 lần
- giảm 9,61 lần
> Giảm 10 °C thì tốc độ giảm γ lần.
? Phản ứng `2NO2 -> 2NO + O2` ở 300 °C, nồng độ `NO2` giảm từ 0,01 M xuống 0,0065 M sau 100 s. Tốc độ trung bình của phản ứng là
= 1,75 · 10⁻⁵ M/s
- 3,5 · 10⁻⁵ M/s
- 7,0 · 10⁻⁵ M/s
- 1,75 · 10⁻³ M/s
> 1/2 · 0,0035 : 100 = 1,75 · 10⁻⁵ (M/s).
? Cho 10 g Zn viên vào cốc chứa 100 mL dung dịch `H2SO4` 4 M ở 25 °C. Thay đổi nào sau đây làm tốc độ phản ứng ban đầu giảm?
= Thay dung dịch `H2SO4` 4 M bằng dung dịch `H2SO4` 2 M
- Thay 10 g Zn viên bằng 10 g bột Zn
- Thực hiện phản ứng ở 50 °C
- Khuấy đều và thêm vài giọt `CuSO4`
> Nồng độ acid giảm nên tốc độ giảm.
? Với cùng khối lượng đá vôi, thời gian phản ứng hết với HCl dư ở ba thí nghiệm: (1) dạng khối, 25 °C; (2) dạng bột, 25 °C; (3) dạng bột, 45 °C lần lượt là t₁, t₂, t₃. Thứ tự đúng là
= t₁ dài nhất, t₃ ngắn nhất
- t₃ dài nhất, t₁ ngắn nhất
- t₂ dài nhất, t₃ ngắn nhất
- ba thời gian bằng nhau
> Dạng bột và nhiệt độ cao hơn đều làm phản ứng nhanh hơn.
? Trong 1 phút, tốc độ trung bình của phản ứng `2A -> B` là 0,01 M/phút. Nồng độ A đã giảm
= 0,02 M
- 0,01 M
- 0,005 M
- 0,04 M
> ΔC(A) = 2 · 0,01 · 1 = 0,02 (M).
? Phản ứng đơn giản A + 2B → C có k = 0,2. Khi C(A) = 0,5 M và C(B) = 1 M thì tốc độ tức thời bằng
= 0,1 M/s
- 0,2 M/s
- 0,05 M/s
- 0,25 M/s
> v = 0,2 · 0,5 · 1² = 0,1 (M/s).
? Cho cùng lượng `KMnO4` tác dụng với HCl đặc trong 3 ống nghiệm: ống (1) ở 20 °C, ống (2) ở 40 °C, ống (3) ở 30 °C. Thứ tự tốc độ thoát khí `Cl2` tăng dần là
= (1), (3), (2)
- (1), (2), (3)
- (2), (3), (1)
- (3), (1), (2)
> Nhiệt độ càng cao, khí thoát ra càng nhanh.
? Nếu một phản ứng có tốc độ tăng 2 lần khi tăng 10 °C thì khi tăng 50 °C, tốc độ tăng
= 32 lần
- 10 lần
- 25 lần
- 50 lần
> 2⁵ = 32.
? Trong bình kín có phản ứng đơn giản `2CO(g) + O2(g) -> 2CO2(g)`. Để tốc độ tăng 8 lần ở nhiệt độ không đổi thì có thể
= tăng áp suất của hệ lên 2 lần
- tăng áp suất của hệ lên 8 lần
- tăng nồng độ CO lên 8 lần
- tăng nồng độ `O2` lên 4 lần
> Tăng áp suất 2 lần: 2² · 2 = 8 lần.
?ds Nghiên cứu phản ứng giữa Mg và HCl dư, thu được bảng: {{bang("Thí nghiệm|Dạng Mg|Nồng độ HCl|Nhiệt độ|Thời gian tan hết;;1|Lá|1 M|25 °C|120 s;;2|Bột|1 M|25 °C|40 s;;3|Lá|1 M|45 °C|30 s;;4|Lá|2 M|25 °C|60 s")}} Khối lượng Mg như nhau.
+ So sánh thí nghiệm 1 và 2 cho thấy ảnh hưởng của diện tích bề mặt. > Chỉ khác nhau ở dạng Mg.
+ Hệ số nhiệt độ γ tính từ thí nghiệm 1 và 3 bằng 2. > 120 : 30 = 4 = γ² nên γ = 2.
- So sánh thí nghiệm 2 và 4 cho biết ảnh hưởng của nồng độ. > Hai thí nghiệm này khác nhau cả dạng Mg lẫn nồng độ nên không kết luận được.
- Thể tích `H2` thu được ở thí nghiệm 2 gấp 3 lần thí nghiệm 1. > Cùng khối lượng Mg nên thể tích `H2` như nhau.
?ds Trong phản ứng `4NH3(g) + 5O2(g) -> 4NO(g) + 6H2O(g)`, tốc độ trung bình của phản ứng là 0,02 M/s.
+ Tốc độ tiêu hao của `NH3` là 0,08 M/s. > 4 · 0,02 = 0,08.
+ Tốc độ tạo thành `H2O` là 0,12 M/s. > 6 · 0,02 = 0,12.
- Tốc độ tiêu hao của `O2` nhỏ hơn của `NH3`. > 5 · 0,02 = 0,10 M/s, lớn hơn 0,08 M/s.
- Tốc độ tạo thành NO bằng 0,02 M/s. > 4 · 0,02 = 0,08 (M/s).
?so Ở 30 °C một phản ứng kết thúc trong 32 phút. Biết γ = 2. Ở nhiệt độ bao nhiêu (°C) phản ứng kết thúc trong 2 phút? | 70 | °C
> Tốc độ tăng 32 : 2 = 16 = 2⁴ lần nên nhiệt độ tăng 40 °C: 30 + 40 = 70 (°C).
?so Cho 6,5 g Zn vào 500 mL dung dịch HCl 1 M. Sau 50 s, Zn vừa tan hết. Tính tốc độ trung bình của phản ứng theo HCl (đơn vị 10⁻³ M/s, coi thể tích không đổi, có chia cho hệ số). | 4 | ·10⁻³ M/s
> n(HCl) phản ứng = 0,2 mol; ΔC = −0,4 M; v = 1/2 · 0,4 : 50 = 0,004 = 4 · 10⁻³ (M/s).
?so Phản ứng đơn giản X + Y → Z. Khi C(X) = 0,2 M, C(Y) = 0,3 M thì v = 0,012 M/s. Tính hằng số tốc độ k (M⁻¹·s⁻¹). | 0.2 | M⁻¹·s⁻¹
> k = 0,012 : (0,2 · 0,3) = 0,2.
?so Phản ứng phân hủy `H2O2` sinh ra 99,16 mL khí `O2` (đkc) trong 40 s. Dung dịch có thể tích 100 mL. Tính tốc độ trung bình của phản ứng `2H2O2 -> 2H2O + O2` theo `O2` với đơn vị 10⁻³ M/s. | 1 | ·10⁻³ M/s
> n(`O2`) = 0,09916 : 24,79 = 0,004 mol; quy ra nồng độ 0,004 : 0,1 = 0,04 M; v = 0,04 : 40 = 0,001 = 1 · 10⁻³ (M/s).
?tl Cho phản ứng đơn giản `H2 + I2 -> 2HI` có nồng độ ban đầu của `H2` và `I2` đều là 0,02 M, k = 0,05 M⁻¹·s⁻¹. Tính tốc độ ban đầu và tốc độ khi 50% lượng `H2` đã phản ứng.
> Ban đầu: v = 0,05 · 0,02 · 0,02 = 2 · 10⁻⁵ (M/s).<br>Khi 50% `H2` phản ứng: cả hai nồng độ còn 0,01 M; v = 0,05 · 0,01 · 0,01 = 5 · 10⁻⁶ (M/s), giảm 4 lần.
# nc | Bài tập vận dụng | Nâng cao | 40
? Một phản ứng ở 20 °C cần 3 giờ để hoàn thành; ở 30 °C cần 1 giờ. Ở 0 °C phản ứng hoàn thành sau
= 27 giờ
- 9 giờ
- 18 giờ
- 12 giờ
> γ = 3. Từ 20 °C xuống 0 °C tốc độ giảm 9 lần: 3 · 9 = 27 (giờ).
? Thực nghiệm của phản ứng A + B → C: khi tăng C(A) 2 lần (giữ C(B)), tốc độ tăng 4 lần; khi tăng C(B) 2 lần (giữ C(A)), tốc độ không đổi. Biểu thức tốc độ là
= v = k·C²(A)
- v = k·C(A)·C(B)
- v = k·C²(A)·C(B)
- v = k·C(B)
> Tốc độ tỉ lệ với bình phương C(A) và không phụ thuộc C(B).
? Cho 1 mol A và 1 mol B vào bình 2 L, phản ứng đơn giản A + B → C. Khi còn 0,2 mol A, tốc độ phản ứng bằng bao nhiêu phần trăm tốc độ ban đầu?
= 4%
- 20%
- 10%
- 40%
> Nồng độ A và B đều còn 20%: 0,2 · 0,2 = 0,04.
?ds Người ta đo nồng độ chất X theo thời gian của phản ứng X → Y: {{bang("t (phút)|0|10|20|30;;C(X) (M)|0,80|0,40|0,20|0,10")}}
+ Cứ sau 10 phút nồng độ X giảm một nửa. > 0,80; 0,40; 0,20; 0,10.
- Tốc độ trung bình trong 10 phút đầu bằng trong 10 phút cuối. > 0,04 M/phút so với 0,01 M/phút.
+ Ở phút thứ 40, nồng độ X khoảng 0,05 M. > Tiếp tục giảm một nửa.
- Nồng độ Y ở phút thứ 20 là 0,20 M. > C(Y) = 0,80 − 0,20 = 0,60 M.
?so Phản ứng đơn giản `2NO + O2 -> 2NO2`. Ban đầu C(NO) = 0,4 M, C(`O2`) = 0,3 M, tốc độ là v₀. Khi nồng độ NO còn 0,2 M thì tốc độ bằng bao nhiêu phần trăm của v₀? (làm tròn đến hàng phần mười) | 16.7 | %
> NO giảm 0,2 M thì `O2` giảm 0,1 M, còn 0,2 M. Tỉ số: (0,2² · 0,2) : (0,4² · 0,3) = 0,008 : 0,048 ≈ 16,7%.
?tl Để điều chế `O2` trong phòng thí nghiệm từ `KClO3`, người ta đun nóng `KClO3` có trộn `MnO2`. Nêu hai yếu tố làm tăng tốc độ phản ứng ở đây. Nếu quên cho `MnO2` thì lượng `O2` tối đa thu được có thay đổi không?
> Hai yếu tố: nhiệt độ (đun nóng) và chất xúc tác (`MnO2`). Có thể thêm yếu tố nghiền nhỏ để tăng diện tích bề mặt.<br>Nếu quên `MnO2` thì phản ứng chậm hơn và cần nhiệt độ cao hơn, nhưng lượng `O2` tối đa không đổi vì chỉ phụ thuộc lượng `KClO3`.
?tl Theo dõi thể tích khí `O2` thoát ra khi phân hủy `H2O2` có xúc tác: {{bang("Thời gian (phút)|0|15|30|45|60|75;;V(O₂) (mL)|0|18|30|36|39|39")}} a) Tính tốc độ sinh khí trung bình (mL/phút) trong mỗi khoảng 15 phút và nhận xét. b) Phản ứng dừng trong khoảng thời gian nào? Nếu dùng lượng xúc tác nhiều hơn thì thể tích khí cuối cùng có thay đổi không?
> a) 0 – 15: 18 : 15 = 1,2; 15 – 30: 12 : 15 = 0,8; 30 – 45: 6 : 15 = 0,4; 45 – 60: 3 : 15 = 0,2; 60 – 75: 0 (mL/phút). Tốc độ giảm dần vì nồng độ `H2O2` giảm dần.<br>b) Từ phút 60 thể tích khí không tăng nữa nên phản ứng đã dừng muộn nhất ở phút 60 (trong khoảng 45 – 60 phút). Thêm xúc tác chỉ làm phản ứng nhanh hơn, thể tích khí cuối cùng vẫn là 39 mL vì lượng `H2O2` không đổi.
""")
