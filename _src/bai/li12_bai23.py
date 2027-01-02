from li12 import bai
B = bai(23, "Hiện tượng phóng xạ", "☢️", """
☢️ | Hiện tượng phóng xạ | Tự phát, ngẫu nhiên, không phụ thuộc điều kiện ngoài
🔬 | Các tia phóng xạ | α, β⁻, β⁺, γ: bản chất, khả năng đâm xuyên
⏳ | Định luật phóng xạ | N = N₀·2^(−t/T), độ phóng xạ H = λN
🛡️ | An toàn phóng xạ | Khoảng cách, thời gian, che chắn
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Hiện tượng phóng xạ
: a) Phóng xạ là quá trình phân rã [[tự phát|cưỡng bức do nung nóng|do ánh sáng chiếu vào]] của hạt nhân [[không bền vững|bền vững]], phát ra các tia phóng xạ.
: b) Quá trình này [[không phụ thuộc|phụ thuộc mạnh]] vào nhiệt độ, áp suất, trạng thái hóa học.
: c) Ta [[không thể|có thể]] biết trước chính xác lúc nào một hạt nhân cụ thể sẽ phân rã, tức là phóng xạ có tính [[ngẫu nhiên|tuần hoàn]].
@ Hoạt động 2. Các loại tia phóng xạ
{{tia_px("tu")}}
% hạt nhân ⁴He (+2e) | electron (−e) | positron (+e) | sóng điện từ bước sóng rất ngắn
* Tia α :: hạt nhân ⁴He (+2e)
* Tia β⁻ :: electron (−e)
* Tia β⁺ :: positron (+e)
* Tia γ :: sóng điện từ bước sóng rất ngắn
: Trong từ trường, tia không bị lệch là tia [[γ|α|β⁻]]. Hai tia lệch về hai phía ngược nhau vì điện tích [[trái dấu|cùng dấu]].
! khả năng đâm xuyên: α yếu nhất (một tờ giấy chặn được), β mạnh hơn (lá nhôm vài milimét), γ mạnh nhất (cần lớp chì hoặc bê tông dày).
@ Hoạt động 3. Phương trình phân rã
: a) Phóng xạ α: số khối của hạt nhân con [[giảm 4|giảm 2|không đổi]], Z [[giảm 2|giảm 4|tăng 1]].
: b) Phóng xạ β⁻: số khối [[không đổi|giảm 1|tăng 1]], Z [[tăng 1|giảm 1|không đổi]]. Trong hạt nhân, một [[neutron|proton]] biến đổi thành một [[proton|neutron]].
: c) Phóng xạ β⁺: số khối không đổi, Z [[giảm 1|tăng 1|giảm 2]].
: d) Phóng xạ γ: A và Z [[đều không đổi|đều giảm|đều tăng]], hạt nhân chuyển từ trạng thái kích thích về trạng thái năng lượng thấp hơn.
@ Hoạt động 4. Định luật phóng xạ và độ phóng xạ
{{do_thi2([(XA, "", lambda x: 100*2**(-x/2))], "t/T", "N (%)", (0, 8, 2), (0, 100, 25), xn={0: "0", 2: "1", 4: "2", 6: "3", 8: "4"})}}
: a) Sau một chu kì bán rã T, số hạt nhân chưa phân rã còn lại [[một nửa|một phần tư|bằng 0]].
: b) Sau 3T, số hạt nhân còn lại là [[1/8|1/3|1/6]] và số hạt đã phân rã là [[7/8|1/8|2/3]] số ban đầu.
: c) Hằng số phóng xạ λ = [[ln2/T|T/ln2|ln2·T]], N = N₀·2^(−t/T) = N₀·e^(−λt).
: d) Độ phóng xạ H = [[λ·N|N/λ|λ/N]], đơn vị [[becơren (Bq)|jun (J)|vêbe (Wb)]], 1 Bq = [[1 phân rã/giây|1 phân rã/phút|1 phân rã/năm]].
: e) Độ phóng xạ của một mẫu [[giảm|tăng|không đổi]] theo thời gian với cùng quy luật như N.
@@ II. Vận dụng
@w Hoạt động 5. Xác định tuổi cổ vật
Một mẫu gỗ cổ có độ phóng xạ của ¹⁴C bằng 25% độ phóng xạ của mẫu gỗ cùng loại, cùng khối lượng vừa mới chặt. Chu kì bán rã của ¹⁴C là 5730 năm. Tính tuổi mẫu gỗ.
> H/H₀ = 0,25 = 2⁻² nên t = 2T = 2 · 5730 = 11 460 năm.
@w Hoạt động 6. An toàn phóng xạ
Nêu ba nguyên tắc giảm liều chiếu khi phải làm việc gần nguồn phóng xạ và giải thích.
> (1) Giữ khoảng cách đủ xa: cường độ tia giảm nhanh khi ra xa nguồn. (2) Giảm thời gian tiếp xúc: liều nhận được tỉ lệ với thời gian. (3) Dùng tấm chắn phù hợp, ví dụ chì, bê tông với tia γ, để hấp thụ bớt tia phóng xạ. Ngoài ra không để chất phóng xạ dính vào da hoặc đi vào cơ thể qua ăn uống, hít thở.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Hiện tượng phóng xạ là
= quá trình phân rã tự phát của hạt nhân không bền vững.
- quá trình vỡ hạt nhân khi hấp thụ neutron chậm.
- quá trình kết hợp các hạt nhân nhẹ.
- quá trình electron bật ra khỏi kim loại khi bị chiếu sáng.
> Quá trình này kèm theo sự phát ra các tia phóng xạ.
? Chu kì bán rã của một chất phóng xạ
= không phụ thuộc vào nhiệt độ và áp suất.
- giảm khi tăng nhiệt độ.
- tăng khi khối lượng chất phóng xạ tăng.
- phụ thuộc vào hợp chất chứa nó.
> Chu kì bán rã chỉ phụ thuộc vào bản chất hạt nhân.
? Tia α là dòng các hạt
= nhân $_2^4\text{He}$.
- electron.
- positron.
- photon năng lượng cao.
> Hạt α mang điện tích +2e.
? Tia nào sau đây KHÔNG bị lệch trong điện trường và từ trường?
= Tia γ.
- Tia α.
- Tia β⁻.
- Tia β⁺.
> Tia γ là sóng điện từ, không mang điện.
? Trong các tia α, β, γ, tia có khả năng đâm xuyên mạnh nhất là
= tia γ.
- tia α.
- tia β.
- cả ba như nhau.
> Để chắn tia γ cần lớp chì hoặc bê tông dày.
? Tia β⁻ là dòng các hạt
= electron.
- proton.
- neutron.
- hạt nhân heli.
> Các electron này sinh ra khi neutron trong hạt nhân biến đổi thành proton.
? Sau thời gian bằng một chu kì bán rã, số hạt nhân phóng xạ còn lại bằng
= một nửa số ban đầu.
- một phần tư số ban đầu.
- hai phần ba số ban đầu.
- 0.
> Theo định nghĩa chu kì bán rã.
? Hệ thức giữa hằng số phóng xạ λ và chu kì bán rã T là
= $\lambda=\dfrac{\ln2}{T}$.
- $\lambda=T\ln2$.
- $\lambda=\dfrac{T}{\ln2}$.
- $\lambda=\dfrac{1}{T}$.
> Từ $e^{-\lambda T}=\dfrac12$.
? Biểu thức của định luật phóng xạ là
= $N=N_0\cdot2^{-\frac tT}$.
- $N=N_0\cdot2^{\frac tT}$.
- $N=N_0\left(1-2^{-\frac tT}\right)$.
- $N=N_0\cdot2^{-\frac Tt}$.
> N là số hạt nhân chưa phân rã ở thời điểm t.
? Độ phóng xạ của một mẫu có đơn vị là
= becơren (Bq).
- vôn (V).
- tesla (T).
- jun (J).
> 1 Bq = 1 phân rã/giây.
? Độ phóng xạ H liên hệ với số hạt nhân N và hằng số phóng xạ λ theo công thức
= $H=\lambda N$.
- $H=\dfrac{N}{\lambda}$.
- $H=\dfrac{\lambda}{N}$.
- $H=\lambda N^2$.
> H cho biết số phân rã trong một giây.
? Hạt nhân $_{88}^{226}\text{Ra}$ phóng xạ α tạo thành hạt nhân con là
= $_{86}^{222}\text{Rn}$.
- $_{84}^{222}\text{Po}$.
- $_{89}^{226}\text{Ac}$.
- $_{86}^{224}\text{Rn}$.
> A giảm 4, Z giảm 2.
? Hạt nhân $_{6}^{14}\text{C}$ phóng xạ β⁻ tạo thành
= $_{7}^{14}\text{N}$.
- $_{5}^{14}\text{B}$.
- $_{6}^{13}\text{C}$.
- $_{4}^{10}\text{Be}$.
> A không đổi, Z tăng 1.
? Biển cảnh báo hình ba cánh quạt màu đen (hoặc tím) trên nền vàng có ý nghĩa
= khu vực có chất phóng xạ hoặc bức xạ ion hóa.
- khu vực có điện cao thế.
- khu vực có chất dễ cháy.
- khu vực có từ trường mạnh.
> Cần tránh xa nếu không có nhiệm vụ.
?ds Xét các loại tia phóng xạ.
+ Tia α làm ion hóa không khí mạnh và mất năng lượng nhanh. > Vì thế chỉ đi được vài centimét trong không khí.
+ Tia β⁺ gồm các hạt có khối lượng bằng khối lượng electron nhưng mang điện dương. > Đó là positron.
- Tia γ thường bị chặn lại bởi một tờ giấy. > Tia γ có khả năng đâm xuyên rất mạnh, tờ giấy chỉ chặn được tia α.
- Tia β⁻ là dòng electron ở lớp vỏ nguyên tử bứt ra. > Electron sinh ra từ trong hạt nhân do neutron biến đổi.
?ds Một chất phóng xạ có chu kì bán rã 8 ngày, ban đầu có 160 mg.
+ Sau 8 ngày còn lại 80 mg. > Một chu kì bán rã.
+ Sau 24 ngày còn lại 20 mg. > 160 : 2³. ## 160/8==20
- Sau 16 ngày chất phóng xạ phân rã hết. > Còn lại 40 mg. ## 160/4==0
- Đun nóng chất này thì chu kì bán rã ngắn lại. > Chu kì bán rã không phụ thuộc nhiệt độ.
?ds Tính chất của quá trình phóng xạ.
+ Là quá trình tự phát và ngẫu nhiên. > Không cần tác động bên ngoài, không biết trước thời điểm phân rã của từng hạt nhân.
+ Là phản ứng hạt nhân tỏa năng lượng. > Tổng khối lượng nghỉ sau phân rã nhỏ hơn trước phân rã.
- Có thể dừng quá trình phóng xạ bằng cách làm lạnh. > Không phụ thuộc nhiệt độ.
- Mọi hạt nhân của mẫu đều phân rã xong đúng sau hai chu kì bán rã. > Sau 2T vẫn còn 25%.
?tl Nêu bản chất, điện tích và khả năng đâm xuyên của các tia α, β⁻, β⁺, γ.
> Tia α: hạt nhân ⁴He, điện tích +2e, đâm xuyên yếu, bị tờ giấy chặn lại. Tia β⁻: electron, −e; tia β⁺: positron, +e; đâm xuyên mạnh hơn α, bị lá nhôm vài milimét chặn lại. Tia γ: sóng điện từ bước sóng rất ngắn, không mang điện, đâm xuyên mạnh nhất, cần lớp chì hoặc bê tông dày để làm yếu đi.
?tl Phát biểu định luật phóng xạ và nêu ý nghĩa của chu kì bán rã.
> Số hạt nhân chưa phân rã giảm theo thời gian theo quy luật hàm số mũ: $N=N_0\cdot2^{-t/T}=N_0e^{-\lambda t}$. Chu kì bán rã T là khoảng thời gian để một nửa số hạt nhân hiện có phân rã, đặc trưng cho mỗi chất phóng xạ. T càng nhỏ thì chất phân rã càng nhanh.
# lt | Luyện tập: định luật phóng xạ | Trung bình | 40
? Cho tia phóng xạ đi vào từ trường như hình, từ trường hướng vào trong mặt giấy. Tia (1) là{{tia_px("tu", ("(1)", "(2)", "(3)"))}}
= tia α.
- tia β⁻.
- tia γ.
- tia β⁻ hoặc tia γ.
> Hạt bay lên, từ trường hướng vào trong, hạt mang điện dương bị lệch sang trái (dùng quy tắc bàn tay trái). Tia (2) là β⁻, tia (3) là γ.
? Iodine-131 có chu kì bán rã 8 ngày. Sau 40 ngày, lượng iodine còn lại chiếm
= 3,125%. ## 100/32
- 6,25%.
- 20%.
- 12,5%.
> 40 : 8 = 5 chu kì, còn 1/2⁵ = 1/32.
? Một chất phóng xạ sau 15 giờ còn lại 1/8 lượng ban đầu. Chu kì bán rã là
= 5 giờ. ## 15/3
- 7,5 giờ.
- 3 giờ.
- 1,875 giờ.
> 1/8 = 2⁻³ nên 15 = 3T.
? Ban đầu có N₀ hạt nhân. Số hạt nhân đã phân rã sau thời gian t = 2T là
= 0,75N₀.
- 0,25N₀.
- 0,5N₀.
- N₀.
> Còn lại 0,25N₀ nên đã phân rã 0,75N₀.
? Cobalt-60 có chu kì bán rã 5,27 năm. Hằng số phóng xạ của nó khoảng
= 0,132 năm⁻¹. ## ln(2)/5.27
- 0,190 năm⁻¹.
- 3,65 năm⁻¹.
- 0,069 năm⁻¹.
> λ = 0,693 : 5,27 ≈ 0,132 năm⁻¹.
? Một mẫu có 2·10¹⁶ hạt nhân phóng xạ, hằng số phóng xạ 5·10⁻⁶ s⁻¹. Độ phóng xạ của mẫu là
= 10¹¹ Bq. ## 2e16*5e-6
- 4·10²¹ Bq.
- 2,5·10⁻²² Bq.
- 10¹⁰ Bq.
> H = λN = 5·10⁻⁶ · 2·10¹⁶ = 10¹¹ Bq.
? Hạt nhân $_{92}^{238}\text{U}$ sau một chuỗi phóng xạ α và β⁻ biến thành $_{82}^{206}\text{Pb}$. Số lần phóng xạ α và β⁻ lần lượt là
= 8 và 6. ## (238-206)/4
- 6 và 8.
- 8 và 10.
- 10 và 8.
> 4x = 32 nên x = 8; 92 − 2·8 + y = 82 nên y = 6.
? Đồ thị số hạt nhân còn lại theo thời gian như hình. Chu kì bán rã là{{do_thi2([(XA, "", lambda x: 8*2**(-x/3))], "t (ngày)", "N (10²⁰)", (0, 12, 1), (0, 10, 2))}}
= 3 ngày.
- 6 ngày.
- 4 ngày.
- 12 ngày.
> N giảm từ 8 xuống 4 (·10²⁰) lúc t = 3 ngày.
? Hạt nhân $_{6}^{11}\text{C}$ phóng xạ β⁺ tạo thành hạt nhân con là
= $_{5}^{11}\text{B}$.
- $_{7}^{11}\text{N}$.
- $_{5}^{10}\text{B}$.
- $_{4}^{7}\text{Be}$.
> A không đổi, Z giảm 1.
? Một mẫu có độ phóng xạ ban đầu 800 Bq, sau 30 phút còn 100 Bq. Chu kì bán rã là
= 10 phút. ## 30/3
- 15 phút.
- 7,5 phút.
- 3,75 phút.
> 100/800 = 1/8 = 2⁻³ nên T = 30 : 3 = 10 phút.
? Ban đầu một mẫu nguyên chất chất X phóng xạ tạo thành Y bền. Ở thời điểm t, tỉ số số hạt nhân Y và X là 3. Khi đó t bằng
= 2T.
- 3T.
- T.
- 1,5T.
> Y/X = 3 nên X còn 1/4 số ban đầu, tức t = 2T.
? Độ phóng xạ của một mẫu phụ thuộc vào
= loại hạt nhân và số hạt nhân phóng xạ còn trong mẫu.
- nhiệt độ của mẫu.
- áp suất khí quyển.
- hình dạng của mẫu.
> H = λN.
?ds Polonium-210 phóng xạ α, chu kì bán rã 138 ngày: $_{84}^{210}\text{Po}\to{}_2^4\text{He}+\text{X}$. Ban đầu có 42 mg Po nguyên chất, N_A = 6,02·10²³ mol⁻¹.
+ X là $_{82}^{206}\text{Pb}$. > A = 206, Z = 82.
+ Ban đầu có khoảng 1,2·10²⁰ hạt nhân Po. > 0,042/210 · 6,02·10²³. ## abs(.042/210*6.02e23-1.204e20)<1e18
- Sau 276 ngày còn lại 21 mg Po. > 2 chu kì, còn 10,5 mg. ## 42/4==21
+ Sau 138 ngày khối lượng chì tạo thành khoảng 20,6 mg. > 0,1 mmol Pb · 206. ## abs(.021/210*206*1000-20.6)<1e-6
?ds Hai mẫu phóng xạ A (T = 2 giờ) và B (T = 4 giờ) ban đầu có cùng số hạt nhân.
+ Lúc đầu, độ phóng xạ của A gấp đôi của B. > H = N·ln2/T.
+ Sau 4 giờ, số hạt nhân A còn lại bằng một nửa số hạt nhân B còn lại. > A còn 1/4, B còn 1/2. ## .25/.5==.5
+ Sau 4 giờ, độ phóng xạ hai mẫu bằng nhau. > 2 · (1/4) = 1 · (1/2). ## 2*.25==.5
- Sau 8 giờ, hai mẫu có số hạt nhân bằng nhau. > A còn 1/16, B còn 1/4. ## 1/16==1/4
?ds Technetium-99m dùng trong y học có chu kì bán rã 6 giờ, phát ra tia γ. Một liều có độ phóng xạ 400 MBq lúc 8 giờ sáng.
+ Lúc 14 giờ, độ phóng xạ còn 200 MBq. > Một chu kì bán rã.
+ Lúc 8 giờ sáng hôm sau, độ phóng xạ còn 25 MBq. > 24 giờ = 4 chu kì: 400 : 16. ## 400/16==25
- Khi phát tia γ, số khối của hạt nhân giảm đi 1. > A và Z không đổi.
- Sau 12 giờ, chất phóng xạ hết hoàn toàn. > Còn 100 MBq. ## 400/4==0
?so Một mẫu phóng xạ có chu kì bán rã 20 phút, ban đầu 64 g. Sau 1 giờ 40 phút, khối lượng chất này còn lại bao nhiêu gam? | 64/2**5 | g
> 100 phút = 5T nên m = 64 : 32 = 2 g.
?so Chất phóng xạ có chu kì bán rã 30 năm. Sau bao nhiêu năm thì 93,75% số hạt nhân đã phân rã? | 120 | năm
> Còn lại 6,25% = 1/16 = 2⁻⁴ nên t = 4 · 30 = 120 năm.
?so Mẫu có 6·10¹⁵ hạt nhân phóng xạ, chu kì bán rã 1000 s. Độ phóng xạ bằng x·10¹² Bq. Tìm x (làm tròn đến hàng phần trăm), lấy ln2 = 0,693. | round(.693/1000*6e15/1e12,2) |
> H = (0,693 : 1000) · 6·10¹⁵ = 4,158·10¹² Bq nên x ≈ 4,16.
?so Hạt nhân $_{90}^{232}\text{Th}$ biến thành $_{82}^{208}\text{Pb}$ sau bao nhiêu phóng xạ β⁻? | 4 |
> Số α: (232 − 208) : 4 = 6. Số β⁻: 82 − (90 − 12) = 4.
# vd | Vận dụng, nâng cao | Nâng cao | 35
? Một mẫu xương cổ có độ phóng xạ ¹⁴C là 0,10 Bq cho mỗi gam carbon, trong khi sinh vật sống là 0,23 Bq/g. Chu kì bán rã ¹⁴C là 5730 năm. Tuổi mẫu xương khoảng
= 6 900 năm. ## 5730*ln(2.3)/ln(2)
- 2 500 năm.
- 13 200 năm.
- 5 730 năm.
> $t=T\log_2\dfrac{0,23}{0,10}=5730\cdot1,20\approx6900$ năm.
? Để đo thể tích máu, người ta tiêm vào máu một lượng dung dịch chứa chất phóng xạ có độ phóng xạ 7200 Bq. Sau khi chất này hòa đều (thời gian rất ngắn so với chu kì bán rã), 10 cm³ máu lấy ra có độ phóng xạ 14,4 Bq. Thể tích máu là
= 5 lít. ## 7200/14.4*10/1000
- 4 lít.
- 6 lít.
- 0,5 lít.
> V = 7200 : 14,4 · 10 = 5000 cm³ = 5 lít.
? Một loại đá khi hình thành chứa ²³⁸U nhưng không chứa chì. Hiện nay tỉ số số nguyên tử ²⁰⁶Pb và ²³⁸U là 0,5. Chu kì bán rã ²³⁸U là 4,47·10⁹ năm. Tuổi của đá khoảng
= 2,6·10⁹ năm. ## 4.47e9*ln(1.5)/ln(2)
- 4,5·10⁹ năm.
- 2,2·10⁹ năm.
- 8,9·10⁹ năm.
> N₀/N = 1,5 nên t = 4,47·10⁹ · log₂1,5 ≈ 4,47·10⁹ · 0,585 ≈ 2,6·10⁹ năm.
? Máy báo khói dùng nguồn α (americium-241) mà vẫn an toàn khi đặt trong nhà là vì
= tia α bị chặn bởi vài centimét không khí và vỏ máy.
- tia α không gây ion hóa.
- americium không phóng xạ ở nhiệt độ phòng.
- tia α không mang điện.
> Không được tháo máy vì nếu americium vào cơ thể thì rất nguy hiểm, tia α gây ion hóa mạnh.
?ds Một bệnh nhân uống iodine-131 (T = 8 ngày) có độ phóng xạ 1,6 GBq để điều trị tuyến giáp. Bỏ qua sự đào thải.
+ Hằng số phóng xạ của ¹³¹I khoảng 10⁻⁶ s⁻¹. > 0,693 : (8 · 86400). ## abs(.693/(8*86400)-1e-6)<1e-8
+ Số hạt nhân ¹³¹I ban đầu khoảng 1,6·10¹⁵. > N = H/λ. ## abs(1.6e9*8*86400/.693-1.6e15)<1e13
- Khối lượng iodine ban đầu khoảng 0,35 g. > 1,6·10¹⁵ : 6,02·10²³ · 131 ≈ 3,5·10⁻⁷ g. ## 1.6e15/6.02e23*131>.1
+ Sau 32 ngày độ phóng xạ còn 0,1 GBq. > 4 chu kì: 1,6 : 16. ## 1.6/16==.1
?ds Làm việc với nguồn γ nhỏ. Cường độ tia tỉ lệ nghịch với bình phương khoảng cách. Một tấm chì dày 1,2 cm làm cường độ giảm một nửa.
+ Lùi từ 1 m ra 2 m thì cường độ giảm 4 lần. > Tỉ lệ nghịch với bình phương khoảng cách.
+ Dùng tấm chì dày 3,6 cm thì cường độ giảm 8 lần. > 3 lớp giảm một nửa. ## 2**(3.6/1.2)>7.99
- Dùng găng tay cao su mỏng là đủ để chắn tia γ. > Tia γ xuyên qua dễ dàng. Găng tay chỉ tránh chất phóng xạ dính vào da.
- Chỉ cần đứng xa là không phải quan tâm đến thời gian làm việc. > Liều nhận được vẫn tỉ lệ với thời gian.
?so Một mẫu gỗ cổ có độ phóng xạ ¹⁴C bằng 70,7% mẫu gỗ mới cùng loại, cùng khối lượng. Chu kì bán rã 5730 năm. Tuổi của mẫu gỗ bằng bao nhiêu năm (lấy 0,707 = 2^(−0,5))? | 2865 | năm
> t = 0,5T = 0,5 · 5730 = 2865 năm.
?so Hỗn hợp có cùng số hạt nhân hai chất phóng xạ A (T = 1 giờ) và B (T = 2 giờ). Sau 2 giờ, số hạt nhân còn lại của hỗn hợp chiếm bao nhiêu phần trăm tổng số ban đầu? | (25+50)/2 | %
> A còn 25%, B còn 50%, trung bình (25 + 50) : 2 = 37,5%.
?so Đếm xung một mẫu phóng xạ: lúc đầu 960 xung/phút, sau 6 giờ còn 120 xung/phút (đã trừ phông nền). Chu kì bán rã bằng bao nhiêu giờ? | 2 | giờ
> 120/960 = 1/8 nên 6 giờ = 3T, T = 2 giờ.
?so Trong phòng thí nghiệm có phông nền 20 xung/phút, một máy đếm đặt gần mẫu phóng xạ chỉ 340 xung/phút lúc đầu và 60 xung/phút sau 12 giờ. Chu kì bán rã của mẫu bằng bao nhiêu giờ? | 4 | giờ
> Trừ phông nền: 320 và 40 xung/phút. 40/320 = 1/8 nên 12 giờ = 3T, T = 4 giờ.
?tl Ban đầu có 20 g $_{11}^{24}\text{Na}$ nguyên chất, phóng xạ β⁻ với chu kì bán rã 15 giờ. Viết phương trình phân rã, tính khối lượng Na còn lại sau 45 giờ và độ phóng xạ lúc đó. N_A = 6,02·10²³ mol⁻¹.
> $_{11}^{24}\text{Na}\to{}_{-1}^{0}\text{e}+{}_{12}^{24}\text{Mg}$ (kèm theo phản neutrino). 45 giờ = 3T nên m = 20 : 8 = 2,5 g. Số hạt nhân N = 2,5/24 · 6,02·10²³ ≈ 6,27·10²². λ = 0,693 : 54 000 ≈ 1,283·10⁻⁵ s⁻¹. H = λN ≈ 8,0·10¹⁷ Bq.
?tl Vì sao phương pháp ¹⁴C chỉ xác định được tuổi của mẫu có nguồn gốc sinh vật và không quá khoảng 50 000 năm?
> Khi còn sống, sinh vật trao đổi carbon với môi trường nên tỉ lệ ¹⁴C trong cơ thể gần như không đổi. Khi chết, sự trao đổi dừng lại, ¹⁴C giảm dần theo định luật phóng xạ. Mẫu không có nguồn gốc sinh vật thì không có mốc này. Sau khoảng 50 000 năm (gần 9 chu kì bán rã), lượng ¹⁴C chỉ còn khoảng 0,2% nên rất khó đo chính xác.
""")
