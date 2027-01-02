from li12 import bai
B = bai(12, "Áp suất khí theo mô hình động học phân tử. Quan hệ giữa động năng phân tử và nhiệt độ", "🎯", """
🎯 | Áp suất khí | p = (1/3)μm·v² trung bình
⚡ | Động năng phân tử | p = (2/3)μ·Eđ
🌡️ | Nhiệt độ | Eđ = (3/2)kT
🏃 | Tốc độ phân tử | So sánh các khí ở cùng nhiệt độ
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Một phân tử va chạm với thành bình
Xét phân tử khối lượng m chuyển động với tốc độ v theo phương vuông góc với thành của bình lập phương cạnh l, va chạm đàn hồi.
: a) Giữa hai lần va chạm, phân tử chuyển động [[thẳng đều|nhanh dần đều|tròn đều]].
: b) Mỗi lần va chạm với một thành bình, động lượng của phân tử biến thiên một lượng có độ lớn [[2mv|mv|0]].
: c) Thời gian giữa hai lần va chạm liên tiếp vào cùng một thành bình là [[2l/v|l/v|v/l]].
: d) Lực trung bình phân tử tác dụng lên thành bình: F = 2mv : (2l/v) = [[mv²/l|2mv²/l|mv/l]].
: e) Áp suất do phân tử này gây ra: F/l² = [[mv²/V|mv²/l|mv²V]], với V = l³.
@ Hoạt động 2. Áp suất của cả khối khí
: a) Vì phân tử chuyển động hỗn loạn nên số phân tử chuyển động theo mỗi phương trong ba phương của không gian là [[1/3|1/2|1/6]] tổng số phân tử.
: b) Do đó áp suất của khối khí: p = [[(1/3)μm·v̅²|(2/3)μm·v̅²|μm·v̅²]], với μ = N/V là [[mật độ phân tử khí|khối lượng riêng|số mol]], v̅² là trung bình của bình phương tốc độ.
: c) Vì động năng trung bình Eđ = ½m·v̅² nên p = [[(2/3)μEđ|(1/3)μEđ|(3/2)μEđ]].
: d) Áp suất khí càng lớn khi mật độ phân tử càng [[lớn|nhỏ]] và động năng trung bình của phân tử càng [[lớn|nhỏ]].
@ Hoạt động 3. Động năng trung bình của phân tử và nhiệt độ
: a) Từ pV = nRT và p = (2/3)μEđ suy ra Eđ = [[(3/2)kT|(2/3)kT|3kT]], với k = R/N_A ≈ [[1,38·10⁻²³ J/K|8,31 J/K|6,02·10²³ J/K]] là hằng số [[Boltzmann|Avogadro|Planck]].
: b) Động năng trung bình của phân tử khí [[tỉ lệ thuận với nhiệt độ tuyệt đối|tỉ lệ nghịch với nhiệt độ tuyệt đối|không phụ thuộc nhiệt độ]].
: c) Ở 300 K, Eđ = [[6,21·10⁻²¹ J|4,14·10⁻²¹ J|6,21·10⁻²³ J]]. ## 1.5*k*300
@ Hoạt động 4. So sánh các khí ở cùng nhiệt độ
Ba bình kín cùng nhiệt độ chứa N₂ (M = 28), O₂ (M = 32), CO₂ (M = 44 g/mol).
% N₂ | O₂ | CO₂ | bằng nhau
* Khí có động năng trung bình phân tử lớn nhất? :: bằng nhau
* Khí có khối lượng phân tử lớn nhất? :: CO₂
* Khí có phân tử chuyển động nhanh nhất (trung bình)? :: N₂
! nhiệt độ tuyệt đối là thước đo động năng trung bình của chuyển động nhiệt phân tử. Nhiệt độ tăng gấp đôi (theo K) thì động năng trung bình tăng gấp đôi.
@@ II. Vận dụng
@w Hoạt động 5. Giải thích các định luật chất khí
Dùng công thức p = (2/3)μEđ giải thích định luật Boyle và mối liên hệ giữa p và T khi thể tích không đổi.
> Nhiệt độ không đổi: Eđ không đổi, μ = N/V tỉ lệ nghịch với V nên p tỉ lệ nghịch với V (định luật Boyle). Thể tích không đổi: μ không đổi, Eđ tỉ lệ thuận với T nên p tỉ lệ thuận với T.
@w Hoạt động 6. Vì sao khí quyển Trái Đất hầu như không có hydrogen?
Biết phân tử hydrogen nhẹ hơn phân tử oxygen 16 lần. Ở cùng nhiệt độ, tốc độ phân tử hydrogen lớn hơn của oxygen mấy lần? Điều này liên quan gì tới câu hỏi trên?
> Động năng trung bình bằng nhau nên v̅² tỉ lệ nghịch với m. Căn bậc hai của v̅² của hydrogen gấp √16 = 4 lần của oxygen. Phân tử hydrogen chuyển động nhanh hơn nhiều, nên nhiều phân tử có tốc độ đủ lớn để thoát khỏi lực hấp dẫn của Trái Đất; qua thời gian dài, hydrogen thoát dần ra ngoài không gian.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Công thức tính áp suất khí theo mô hình động học phân tử là (μ là mật độ phân tử)
= $p=\dfrac{1}{3}\mu m\overline{v^2}$.
- $p=\dfrac{2}{3}\mu m\overline{v^2}$.
- $p=\dfrac{1}{2}\mu m\overline{v^2}$.
- $p=\mu m\overline{v^2}$.
> m là khối lượng một phân tử, $\overline{v^2}$ là trung bình của bình phương tốc độ.
? Liên hệ giữa áp suất khí và động năng trung bình của phân tử là
= $p=\dfrac{2}{3}\mu\overline{E_đ}$.
- $p=\dfrac{1}{3}\mu\overline{E_đ}$.
- $p=\dfrac{3}{2}\mu\overline{E_đ}$.
- $p=\dfrac{2}{3}\dfrac{\overline{E_đ}}{\mu}$.
> Thay m·v̅² = 2Eđ vào công thức áp suất.
? Động năng trung bình của phân tử khí lí tưởng ở nhiệt độ T là
= $\overline{E_đ}=\dfrac{3}{2}kT$.
- $\overline{E_đ}=\dfrac{2}{3}kT$.
- $\overline{E_đ}=\dfrac{1}{2}kT$.
- $\overline{E_đ}=3kT$.
> k là hằng số Boltzmann, T tính bằng kenvin.
? Hằng số Boltzmann có giá trị
= 1,38·10⁻²³ J/K. ## R/NA
- 8,31 J/(mol·K).
- 6,02·10²³ mol⁻¹.
- 1,6·10⁻¹⁹ J/K.
> k = R/N_A.
? Động năng trung bình của phân tử khí chỉ phụ thuộc vào
= nhiệt độ tuyệt đối của khí.
- thể tích của khí.
- áp suất của khí.
- khối lượng của bình chứa.
> Eđ = (3/2)kT.
? Mật độ phân tử khí μ được tính bằng
= số phân tử chia cho thể tích khí.
- khối lượng khí chia cho thể tích khí.
- số mol nhân với thể tích.
- thể tích khí chia cho số phân tử.
> μ = N/V, đơn vị m⁻³.
? Nhiệt độ tuyệt đối của khí tăng gấp 3 lần thì động năng trung bình của phân tử khí
= tăng gấp 3 lần. ## 3
- tăng gấp 9 lần.
- tăng gấp √3 lần.
- không đổi.
> Eđ tỉ lệ thuận với T.
? Ở cùng nhiệt độ, so sánh động năng trung bình của phân tử oxygen và nguyên tử helium
= bằng nhau.
- của oxygen lớn hơn vì nặng hơn.
- của helium lớn hơn vì nhẹ hơn.
- không so sánh được.
> Động năng trung bình của chuyển động tịnh tiến chỉ phụ thuộc nhiệt độ.
? Ở nhiệt độ không đổi, nếu mật độ phân tử khí tăng gấp đôi thì áp suất khí
= tăng gấp đôi.
- giảm một nửa.
- không đổi.
- tăng gấp bốn.
> p = (2/3)μEđ với Eđ không đổi.
? Phân tử khí va chạm đàn hồi vuông góc với thành bình với tốc độ v. Độ lớn độ biến thiên động lượng là
= 2mv.
- mv.
- 0.
- ½mv².
> Động lượng đổi chiều, độ lớn giữ nguyên.
? Trung bình của bình phương tốc độ phân tử khí tăng gấp đôi khi mật độ không đổi thì áp suất
= tăng gấp đôi.
- tăng gấp bốn.
- tăng √2 lần.
- không đổi.
> p tỉ lệ thuận với v̅².
? Nguyên nhân để đưa hệ số 1/3 vào công thức áp suất là
= phân tử chuyển động hỗn loạn, không có phương nào ưu tiên trong ba phương của không gian.
- mỗi phân tử có ba nguyên tử.
- chỉ có 1/3 số phân tử chuyển động.
- bình có ba mặt.
> Trung bình mỗi phương nhận 1/3 của v̅².
? Động năng trung bình của phân tử khí ở 27 °C là
= 6,21·10⁻²¹ J. ## 1.5*k*300
- 5,59·10⁻²² J.
- 4,14·10⁻²¹ J.
- 1,24·10⁻²⁰ J.
> 1,5 · 1,38·10⁻²³ · 300 = 6,21·10⁻²¹ J.
? Khi nhiệt độ của khí giảm, các phân tử khí
= chuyển động chậm hơn (trung bình).
- chuyển động nhanh hơn.
- nhẹ đi.
- nhỏ đi.
> Động năng trung bình giảm.
?ds Xét khí lí tưởng trong bình kín có thể tích không đổi, được đun nóng từ 300 K lên 600 K.
+ Động năng trung bình của phân tử tăng gấp đôi. > Eđ tỉ lệ thuận với T.
+ Áp suất khí tăng gấp đôi. > p = (2/3)μEđ, μ không đổi.
- Mật độ phân tử tăng gấp đôi. > N và V không đổi.
- Tốc độ của mọi phân tử đều tăng đúng gấp đôi. > v̅² tăng gấp đôi, căn bậc hai của nó chỉ tăng √2 lần; từng phân tử có tốc độ khác nhau.
?ds Hai bình khác thể tích chứa hai khí khác nhau ở cùng nhiệt độ và cùng áp suất.
+ Động năng trung bình của phân tử hai khí bằng nhau. > Cùng nhiệt độ.
+ Mật độ phân tử của hai khí bằng nhau. > μ = p/(kT).
- Số phân tử trong hai bình bằng nhau. > Thể tích khác nhau nên số phân tử khác nhau.
- Khối lượng riêng của hai khí bằng nhau. > Khối lượng phân tử khác nhau.
?ds Về mô hình dùng để tính áp suất khí.
+ Coi va chạm của phân tử với thành bình là đàn hồi. > Tốc độ trước và sau va chạm bằng nhau.
- Phải tính cả lực hút giữa các phân tử khi ở xa nhau. > Khí lí tưởng bỏ qua lực này.
+ Áp suất là kết quả trung bình của rất nhiều va chạm. > Vì vậy áp suất ổn định.
- Phân tử nặng hơn luôn gây áp suất lớn hơn ở cùng nhiệt độ và mật độ. > p = μkT không phụ thuộc khối lượng phân tử.
?tl Từ công thức áp suất p = (2/3)μEđ và phương trình Clapeyron, hãy suy ra công thức động năng trung bình của phân tử theo nhiệt độ.
> pV = nRT và p = (2/3)(N/V)Eđ nên nRT = (2/3)NEđ. Vì N = nN_A nên Eđ = (3/2)(R/N_A)T = (3/2)kT với k = R/N_A ≈ 1,38·10⁻²³ J/K.
?tl Dùng mô hình động học phân tử giải thích vì sao áp suất khí trong bình kín tăng khi nhiệt độ tăng.
> Nhiệt độ tăng thì các phân tử chuyển động nhanh hơn. Mỗi va chạm vào thành bình gây lực lớn hơn (độ biến thiên động lượng 2mv lớn hơn) và số va chạm trong một giây cũng nhiều hơn. Mật độ phân tử không đổi nên áp suất, tỉ lệ với v̅², tăng tỉ lệ thuận với nhiệt độ tuyệt đối.
# lt | Luyện tập: tính toán | Trung bình | 45
? Một bình chứa khí có mật độ phân tử 2,0·10²⁵ m⁻³, động năng trung bình của phân tử 6,0·10⁻²¹ J. Áp suất khí là
= 8,0·10⁴ Pa. ## 2/3*2e25*6e-21
- 1,2·10⁵ Pa.
- 4,0·10⁴ Pa.
- 1,8·10⁵ Pa.
> p = (2/3) · 2,0·10²⁵ · 6,0·10⁻²¹ = 8,0·10⁴ Pa.
? Ở nhiệt độ 27 °C và áp suất 10⁵ Pa, mật độ phân tử khí là
= 2,42·10²⁵ m⁻³. ## 1e5/(k*300)
- 2,42·10²² m⁻³.
- 2,68·10²⁶ m⁻³.
- 1,61·10²⁵ m⁻³.
> μ = p/(kT) = 10⁵ : (1,38·10⁻²³ · 300) ≈ 2,42·10²⁵ m⁻³.
? Khối lượng phân tử oxygen là 5,31·10⁻²⁶ kg. Ở 300 K, căn bậc hai của trung bình bình phương tốc độ là
= 484 m/s. ## sqrt(3*k*300/5.31e-26)
- 395 m/s.
- 279 m/s.
- 1935 m/s.
> √(3kT/m) = √(3 · 1,38·10⁻²³ · 300 : 5,31·10⁻²⁶) ≈ 484 m/s.
? Ở nhiệt độ nào thì động năng trung bình của phân tử khí gấp đôi động năng ở 27 °C?
= 327 °C. ## 600-273
- 54 °C.
- 600 °C.
- 300 °C.
> T = 2 · 300 = 600 K, tức 327 °C.
? Một khối khí có khối lượng riêng 1,2 kg/m³ ở áp suất 10⁵ Pa. Trung bình của bình phương tốc độ phân tử là
= 2,5·10⁵ m²/s². ## 3e5/1.2
- 8,3·10⁴ m²/s².
- 500 m²/s².
- 3,6·10⁵ m²/s².
> p = (1/3)ρv̅² nên v̅² = 3 · 10⁵ : 1,2 = 2,5·10⁵ m²/s² (tốc độ cỡ 500 m/s).
? Ở cùng nhiệt độ, tỉ số căn bậc hai của v̅² của khí hydrogen (M = 2) và khí oxygen (M = 32) là
= 4. ## sqrt(16)
- 16.
- 1/4.
- 1.
> Tỉ lệ nghịch với căn bậc hai của khối lượng phân tử: √16 = 4.
? Nhiệt độ của khí tăng từ 300 K lên 1200 K thì căn bậc hai của trung bình bình phương tốc độ phân tử
= tăng 2 lần. ## 2
- tăng 4 lần.
- tăng 16 lần.
- không đổi.
> Tỉ lệ với √T: √4 = 2.
? Tổng động năng chuyển động tịnh tiến của các phân tử trong 1 mol khí lí tưởng ở 300 K là
= 3,74 kJ. ## 1.5*R*300/1000
- 2,49 kJ.
- 6,21 kJ.
- 1,25 kJ.
> N_A · (3/2)kT = (3/2)RT = 1,5 · 8,31 · 300 ≈ 3740 J.
? Một bình thể tích 10 lít chứa khí ở áp suất 1,5·10⁵ Pa. Tổng động năng tịnh tiến của các phân tử khí trong bình là
= 2250 J. ## 1.5*1.5e5*.01
- 1500 J.
- 1000 J.
- 4500 J.
> Tổng động năng = NEđ = (3/2)pV = 1,5 · 1,5·10⁵ · 0,01 = 2250 J.
? Một phân tử khối lượng 4,65·10⁻²⁶ kg bay vuông góc vào thành bình với tốc độ 500 m/s và bật lại đàn hồi. Độ lớn độ biến thiên động lượng là
= 4,65·10⁻²³ kg·m/s. ## 2*4.65e-26*500
- 2,33·10⁻²³ kg·m/s.
- 0.
- 9,30·10⁻²³ kg·m/s.
> 2mv = 2 · 4,65·10⁻²⁶ · 500 = 4,65·10⁻²³ kg·m/s.
? Nén đẳng nhiệt khí từ thể tích V xuống V/3. Động năng trung bình của phân tử và áp suất khí lần lượt
= không đổi; tăng 3 lần.
- tăng 3 lần; tăng 3 lần.
- tăng 3 lần; không đổi.
- không đổi; giảm 3 lần.
> T không đổi nên Eđ không đổi; μ tăng 3 lần.
? Trong một bình có hai khí trộn đều ở cùng nhiệt độ: helium và argon. Phát biểu đúng là
= nguyên tử helium chuyển động nhanh hơn nguyên tử argon (trung bình).
- hai loại nguyên tử có tốc độ trung bình như nhau.
- nguyên tử argon có động năng trung bình lớn hơn.
- nguyên tử helium có động năng trung bình lớn hơn.
> Động năng trung bình như nhau, helium nhẹ hơn nên nhanh hơn.
?ds Khí nitrogen (M = 28 g/mol) ở 27 °C trong bình 2 lít có áp suất 2·10⁵ Pa.
+ Khối lượng một phân tử khoảng 4,65·10⁻²⁶ kg. > 0,028 : 6,02·10²³. ## abs(.028/NA-4.65e-26)<1e-28
+ Số phân tử khí trong bình khoảng 9,7·10²². > pV/(kT) = 400 : (4,14·10⁻²¹) ≈ 9,66·10²². ## abs(400/(k*300)-9.66e22)<1e20
- Động năng trung bình của phân tử là 1,24·10⁻²⁰ J. > 1,5kT = 6,21·10⁻²¹ J. ## abs(1.5*k*300-1.24e-20)<1e-22
- Nếu thay bằng khí oxygen cùng số phân tử, cùng nhiệt độ thì áp suất lớn hơn. > Áp suất như nhau vì p = μkT.
?ds Đồ thị biểu diễn động năng trung bình của phân tử khí theo nhiệt độ tuyệt đối.{{do_thi2([(DO, "", [(0, 0), (500, 10.35)])], "T (K)", "Eđ (10⁻²¹ J)", (0, 600, 100), (0, 12, 2))}}
+ Đồ thị là đường thẳng qua gốc tọa độ. > Eđ = (3/2)kT.
+ Ở 400 K, Eđ ≈ 8,3·10⁻²¹ J. > 1,5 · 1,38·10⁻²³ · 400 = 8,28·10⁻²¹ J. ## abs(1.5*k*400-8.28e-21)<1e-23
- Với khí có phân tử nặng hơn, đường thẳng dốc hơn. > Đường này chung cho mọi khí lí tưởng.
- Khi nhiệt độ Celsius tăng gấp đôi thì Eđ tăng gấp đôi. > Phải là nhiệt độ tuyệt đối.
?ds Hai bình có cùng thể tích: bình 1 chứa 1 mol khí ở 300 K, bình 2 chứa 2 mol khí ở 600 K.
+ Áp suất ở bình 2 gấp 4 lần bình 1. > p tỉ lệ với nT: 2 · 2 = 4. ## 2*600/300==4
+ Động năng trung bình phân tử ở bình 2 gấp 2 lần bình 1. > Tỉ lệ với T.
- Mật độ phân tử ở bình 2 gấp 4 lần bình 1. > Gấp 2 lần.
- Tổng động năng tịnh tiến của phân tử ở hai bình bằng nhau. > Bình 2 gấp 4 lần.
?so Động năng trung bình của phân tử khí ở 127 °C bằng x·10⁻²¹ J. Tìm x, lấy k = 1,38·10⁻²³ J/K. | 8.28 |
> T = 400 K; 1,5 · 1,38·10⁻²³ · 400 = 8,28·10⁻²¹ J.
?so Khí có động năng trung bình phân tử 4,14·10⁻²¹ J. Nhiệt độ của khí bằng bao nhiêu kenvin? Lấy k = 1,38·10⁻²³ J/K. | 200 | K
> T = 2 · 4,14·10⁻²¹ : (3 · 1,38·10⁻²³) = 200 K.
?so Khí trong bình có áp suất 3·10⁵ Pa và động năng trung bình phân tử 9·10⁻²¹ J. Mật độ phân tử bằng x·10²⁵ m⁻³. Tìm x. | 5 |
> μ = 3p/(2Eđ) = 9·10⁵ : 1,8·10⁻²⁰ = 5·10²⁵ m⁻³.
?so Khối lượng riêng của một khí là 0,75 kg/m³, áp suất 10⁵ Pa. Căn bậc hai của trung bình bình phương tốc độ phân tử bằng bao nhiêu m/s (làm tròn đến hàng đơn vị)? | round((3e5/.75)**.5) | m/s
> v̅² = 3p/ρ = 400 000 m²/s², căn bậc hai ≈ 632 m/s.
# vd | Vận dụng, nâng cao | Nâng cao | 40
? Ở bề mặt Mặt Trời (khoảng 5800 K), động năng trung bình của nguyên tử hydrogen là
= 1,2·10⁻¹⁹ J. ## 1.5*k*5800
- 8,0·10⁻²⁰ J.
- 1,2·10⁻²¹ J.
- 2,4·10⁻¹⁹ J.
> 1,5 · 1,38·10⁻²³ · 5800 ≈ 1,2·10⁻¹⁹ J.
? Để tốc độ (căn bậc hai của v̅²) của phân tử oxygen (M = 32) bằng của phân tử nitrogen (M = 28) ở 280 K thì nhiệt độ của oxygen là
= 320 K. ## 280*32/28
- 245 K.
- 280 K.
- 366 K.
> T/M không đổi: 280 · 32 : 28 = 320 K.
? Khi nén nhanh khí trong xilanh bằng pit-tông, phân tử khí bật ra khỏi pit-tông đang tiến lại với tốc độ
= lớn hơn trước va chạm nên nhiệt độ khí tăng.
- nhỏ hơn trước va chạm nên nhiệt độ khí giảm.
- bằng trước va chạm nên nhiệt độ không đổi.
- bằng 0.
> Giống quả bóng đập vào vợt đang chuyển động tới. Khí nhận công nên nội năng tăng.
? Trong ống chân không, áp suất khí là 1,38·10⁻⁵ Pa ở 300 K. Số phân tử trong 1 cm³ là
= 3,3·10⁹. ## 1.38e-5/(k*300)*1e-6
- 3,3·10¹⁵.
- 3,3·10³.
- 2,4·10¹⁹.
> μ = 1,38·10⁻⁵ : (1,38·10⁻²³ · 300) ≈ 3,3·10¹⁵ m⁻³ = 3,3·10⁹ cm⁻³.
?ds Một bóng thám không bơm khí helium (M = 4 g/mol) ở mặt đất: 300 K, 10⁵ Pa. Khi lên cao nhiệt độ còn 225 K, áp suất 5·10³ Pa.
+ Động năng trung bình của nguyên tử helium giảm 25%. > 225 : 300 = 0,75. ## 225/300==.75
+ Mật độ nguyên tử trong bóng giảm 15 lần. > μ tỉ lệ với p/T: 20 · 0,75 = 15. ## abs(1e5/300/(5e3/225)-15)<1e-9
- Thể tích bóng tăng 20 lần. > Lượng khí không đổi nên thể tích tăng 15 lần.
- Áp suất giảm chủ yếu do động năng trung bình giảm. > Chủ yếu do mật độ giảm 15 lần, động năng chỉ giảm còn 0,75.
?ds So sánh khí neon (M = 20) và argon (M = 40), cùng khối lượng, cùng nhiệt độ, cùng thể tích.
+ Số nguyên tử neon gấp 2 lần số nguyên tử argon. > Số mol tỉ lệ nghịch với M.
+ Áp suất khí neon gấp 2 lần khí argon. > Cùng T, mật độ gấp đôi.
- Trung bình bình phương tốc độ của hai loại nguyên tử bằng nhau. > Của neon gấp 2 lần vì nhẹ hơn.
- Tổng động năng tịnh tiến của các nguyên tử hai khí bằng nhau. > Của neon gấp 2 lần.
?so Một phòng thể tích 40 m³ chứa không khí ở áp suất 10⁵ Pa. Tổng động năng tịnh tiến của các phân tử khí trong phòng bằng bao nhiêu megajun? | 6 | MJ
> (3/2)pV = 1,5 · 10⁵ · 40 = 6·10⁶ J = 6 MJ.
?so Cho 2 mol khí đơn nguyên tử lí tưởng (nội năng bằng tổng động năng tịnh tiến) tăng nhiệt độ từ 300 K lên 400 K. Nội năng tăng bao nhiêu jun? Lấy R = 8,31 J/(mol·K). | 2493 | J
> ΔU = (3/2)nRΔT = 1,5 · 2 · 8,31 · 100 = 2493 J.
?so Mỗi giây có 10²³ phân tử (khối lượng 5·10⁻²⁶ kg) bay vuông góc vào 1 cm² thành bình với tốc độ 400 m/s rồi bật lại đàn hồi. Áp suất gây ra bằng bao nhiêu kilôpaxcan? | 40 | kPa
> F = 10²³ · 2 · 5·10⁻²⁶ · 400 = 4 N; p = 4 : 10⁻⁴ = 4·10⁴ Pa = 40 kPa.
?tl Một bình lập phương cạnh 20 cm chứa 3·10²² phân tử khí, mỗi phân tử khối lượng 5,3·10⁻²⁶ kg, căn bậc hai của trung bình bình phương tốc độ 480 m/s. Tính áp suất và nhiệt độ khí.
> V = 0,008 m³; μ = 3·10²² : 0,008 = 3,75·10²⁴ m⁻³. p = (1/3) · 3,75·10²⁴ · 5,3·10⁻²⁶ · 480² ≈ 1,53·10⁴ Pa. Eđ = ½ · 5,3·10⁻²⁶ · 480² ≈ 6,11·10⁻²¹ J nên T = 2Eđ/(3k) ≈ 295 K.
?tl Giải thích vì sao ở cùng nhiệt độ và áp suất, 1 mol của mọi khí lí tưởng có cùng thể tích. Dùng các công thức của mô hình động học phân tử.
> Cùng nhiệt độ nên động năng trung bình Eđ = (3/2)kT của mọi khí như nhau. Cùng áp suất, từ p = (2/3)μEđ suy ra mật độ phân tử μ như nhau. 1 mol khí nào cũng có N_A phân tử nên thể tích V = N_A/μ như nhau.
""")
