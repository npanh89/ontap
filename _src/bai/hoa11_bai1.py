from hoa11 import bai
B = bai(1, "Khái niệm về cân bằng hóa học", "⚖️", """
🔁 | Phản ứng một chiều, thuận nghịch | Chiều thuận, chiều nghịch
⚖️ | Trạng thái cân bằng | Cân bằng động, tốc độ hai chiều bằng nhau
🧮 | Hằng số cân bằng | Biểu thức và ý nghĩa của K_C
🎛️ | Chuyển dịch cân bằng | Nhiệt độ, nồng độ, áp suất; nguyên lí Le Chatelier
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Phản ứng một chiều và phản ứng thuận nghịch
: a) Phản ứng chỉ xảy ra theo chiều từ chất đầu tạo thành sản phẩm gọi là phản ứng [[một chiều|thuận nghịch]], dùng mũi tên [[→|⇌]].
: b) Phản ứng xảy ra theo hai chiều trái ngược nhau trong cùng điều kiện gọi là phản ứng [[thuận nghịch|một chiều]], dùng kí hiệu [[⇌|→]].
: c) Phản ứng `N2 + 3H2 <=> 2NH3` là phản ứng [[thuận nghịch|một chiều]].
: d) Trong phản ứng thuận nghịch, chất đầu [[không thể|luôn]] chuyển hóa hoàn toàn thành sản phẩm.
! chiều từ trái sang phải là chiều thuận, từ phải sang trái là chiều nghịch.
@ Hoạt động 2. Trạng thái cân bằng
Xét phản ứng `H2(g) + I2(g) <=> 2HI(g)` bắt đầu từ `H2` và `I2` trong bình kín. {{duong("[H₂],#b91c1c,0.6,0.2,5;[HI],#1d4ed8,0,0.8,5",ty="Nồng độ",vach="0.8")}}
: a) Theo thời gian, tốc độ phản ứng thuận [[giảm dần|tăng dần]], tốc độ phản ứng nghịch [[tăng dần|giảm dần]].
: b) Từ thời điểm `t1`, nồng độ các chất [[không đổi|tiếp tục thay đổi|bằng không]].
: c) Trạng thái cân bằng là trạng thái tại đó tốc độ phản ứng thuận [[bằng|lớn hơn|nhỏ hơn]] tốc độ phản ứng nghịch.
: d) Cân bằng hóa học là cân bằng động vì tại cân bằng, hai phản ứng thuận và nghịch [[vẫn tiếp tục xảy ra|đều dừng lại]].
@ Hoạt động 3. Hằng số cân bằng
Xét phản ứng thuận nghịch tổng quát: aA + bB ⇌ cC + dD.
: a) Hằng số cân bằng $K_C = \dfrac{[C]^c[D]^d}{[A]^a[B]^b}$, trong đó [A], [B], [C], [D] là nồng độ mol ở trạng thái [[cân bằng|ban đầu|bất kì]].
: b) Hằng số cân bằng chỉ phụ thuộc vào [[nhiệt độ|nồng độ|áp suất|chất xúc tác]] và bản chất phản ứng.
: c) Hằng số cân bằng càng lớn, ở trạng thái cân bằng nồng độ sản phẩm càng [[chiếm ưu thế|nhỏ]].
: d) Trong biểu thức hằng số cân bằng, [[không biểu diễn|phải biểu diễn]] nồng độ của chất rắn.
! ví dụ `C(s) + CO2(g) <=> 2CO(g)` có $K_C = \dfrac{[CO]^2}{[CO_2]}$.
@ Hoạt động 4. Các yếu tố ảnh hưởng đến cân bằng
: a) Nguyên lí chuyển dịch cân bằng Le Chatelier: khi chịu tác động từ bên ngoài như biến đổi nồng độ, nhiệt độ, áp suất, cân bằng chuyển dịch theo chiều làm [[giảm|tăng]] tác động đó.
: b) Khi tăng nhiệt độ, cân bằng chuyển dịch theo chiều phản ứng [[thu nhiệt|tỏa nhiệt]].
: c) Khi tăng nồng độ một chất, cân bằng chuyển dịch theo chiều [[làm giảm nồng độ chất đó|làm tăng nồng độ chất đó]].
: d) Khi tăng áp suất chung, cân bằng chuyển dịch theo chiều [[làm giảm số mol khí|làm tăng số mol khí]].
: e) Chất xúc tác [[không làm chuyển dịch cân bằng|làm chuyển dịch cân bằng theo chiều thuận]], chỉ giúp phản ứng nhanh đạt cân bằng hơn.
@@ II. Luyện tập
@ Bài 1. Dự đoán chiều chuyển dịch
Xét `N2(g) + 3H2(g) <=> 2NH3(g)`, $\Delta_rH^o_{298} = -91{,}8$ kJ.
% Chiều thuận | Chiều nghịch | Không chuyển dịch
* Tăng nhiệt độ :: Chiều nghịch
* Tăng áp suất :: Chiều thuận
* Thêm `N2` :: Chiều thuận
* Lấy bớt `NH3` ra :: Chiều thuận
* Thêm bột Fe làm xúc tác :: Không chuyển dịch
@ Bài 2. Tính hằng số cân bằng
Phản ứng `N2O4(g) <=> 2NO2(g)` ở nhiệt độ T có nồng độ cân bằng: `[N2O4]` = 0,04 M; `[NO2]` = 0,02 M.
: a) Biểu thức hằng số cân bằng là [[bình phương nồng độ NO₂ chia cho nồng độ N₂O₄|nồng độ N₂O₄ chia cho bình phương nồng độ NO₂|nồng độ NO₂ chia cho nồng độ N₂O₄]].
: b) Giá trị của hằng số cân bằng là [[0,01|0,5|100]].
@w Bài 3. Giải thích thí nghiệm
Ống nghiệm kín chứa khí `NO2` (nâu đỏ) và `N2O4` (không màu). `2NO2(g) <=> N2O4(g)` có phản ứng thuận tỏa nhiệt. Ngâm ống trong nước đá và trong nước nóng thì màu thay đổi thế nào? Giải thích.
> Trong nước đá, màu nâu nhạt đi: hạ nhiệt độ, cân bằng chuyển dịch theo chiều tỏa nhiệt (chiều thuận), tạo thêm `N2O4` không màu.<br>Trong nước nóng, màu nâu đậm lên: tăng nhiệt độ, cân bằng chuyển dịch theo chiều thu nhiệt (chiều nghịch), tạo thêm `NO2`.
@@ III. Vận dụng
@w Bài 4. Cân bằng trong lon nước ngọt
Trong lon nước ngọt có cân bằng: `CO2(g) <=> CO2(aq)`, chiều thuận tỏa nhiệt. Vì sao khi bật nắp, khí thoát ra? Vì sao nước ngọt để ấm nhanh hết ga hơn để lạnh?
> Khi bật nắp, áp suất `CO2` phía trên giảm, cân bằng chuyển dịch theo chiều tạo thêm khí (chiều nghịch) nên khí thoát ra.<br>Khi ấm lên, cân bằng chuyển dịch theo chiều thu nhiệt (chiều nghịch), `CO2` tan kém hơn nên thoát ra nhanh, nước ngọt mau nhạt.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Phản ứng thuận nghịch là phản ứng
= xảy ra theo hai chiều trái ngược nhau trong cùng điều kiện
- chỉ xảy ra theo một chiều nhất định
- luôn xảy ra hoàn toàn
- chỉ xảy ra khi có chất xúc tác
> Trong cùng điều kiện, chất đầu tạo sản phẩm và sản phẩm cũng phản ứng tạo lại chất đầu.
? Phản ứng hóa học đạt trạng thái cân bằng khi
= tốc độ phản ứng thuận bằng tốc độ phản ứng nghịch
- phản ứng thuận dừng lại
- phản ứng nghịch dừng lại
- nồng độ các chất bằng nhau
> Khi đó nồng độ mỗi chất không đổi theo thời gian, nhưng không nhất thiết bằng nhau.
? Cân bằng hóa học là cân bằng động vì ở trạng thái cân bằng
= phản ứng thuận và phản ứng nghịch vẫn xảy ra với tốc độ bằng nhau
- các chất luôn chuyển động
- nồng độ các chất luôn thay đổi
- phản ứng đã kết thúc hoàn toàn
> Lượng chất mất đi bằng lượng chất tạo thêm trong cùng thời gian.
? Hằng số cân bằng $K_C$ của một phản ứng phụ thuộc vào yếu tố nào?
= Nhiệt độ
- Nồng độ ban đầu của các chất
- Áp suất
- Chất xúc tác
> Với một phản ứng xác định, $K_C$ chỉ thay đổi khi nhiệt độ thay đổi.
? Biểu thức hằng số cân bằng của phản ứng `H2(g) + I2(g) <=> 2HI(g)` là
= $K_C=\dfrac{[HI]^2}{[H_2][I_2]}$
- $K_C=\dfrac{[H_2][I_2]}{[HI]^2}$
- $K_C=\dfrac{2[HI]}{[H_2][I_2]}$
- $K_C=\dfrac{[HI]}{[H_2][I_2]}$
> Tích nồng độ sản phẩm chia tích nồng độ chất đầu, số mũ là hệ số trong phương trình.
? Biểu thức $K_C$ của phản ứng `CaCO3(s) <=> CaO(s) + CO2(g)` là
= $K_C=[CO_2]$
- $K_C=\dfrac{[CaO][CO_2]}{[CaCO_3]}$
- $K_C=\dfrac{1}{[CO_2]}$
- $K_C=[CaO][CO_2]$
> Không biểu diễn nồng độ chất rắn.
? Yếu tố nào sau đây <b>không</b> làm chuyển dịch cân bằng hóa học?
= Chất xúc tác
- Nhiệt độ
- Nồng độ
- Áp suất (khi số mol khí hai vế khác nhau)
> Xúc tác làm tăng tốc độ thuận và nghịch như nhau.
? Khi tăng nhiệt độ của hệ đang ở trạng thái cân bằng, cân bằng chuyển dịch theo chiều
= phản ứng thu nhiệt
- phản ứng tỏa nhiệt
- phản ứng thuận
- phản ứng nghịch
> Chiều thu nhiệt làm giảm tác động tăng nhiệt độ.
? Cho cân bằng `2SO2(g) + O2(g) <=> 2SO3(g)`. Khi tăng áp suất chung, cân bằng chuyển dịch theo chiều
= thuận
- nghịch
- không chuyển dịch
- cả hai chiều như nhau
> Chiều thuận làm số mol khí giảm từ 3 xuống 2.
? Cân bằng nào sau đây <b>không</b> bị chuyển dịch khi thay đổi áp suất chung?
= `H2(g) + I2(g) <=> 2HI(g)`
- `N2(g) + 3H2(g) <=> 2NH3(g)`
- `2SO2(g) + O2(g) <=> 2SO3(g)`
- `N2O4(g) <=> 2NO2(g)`
> Số mol khí ở hai vế bằng nhau.
? Cho cân bằng `N2(g) + 3H2(g) <=> 2NH3(g)`. Khi thêm `H2` vào hệ, cân bằng chuyển dịch theo chiều
= thuận
- nghịch
- không đổi
- làm tăng nồng độ `N2`
> Cân bằng chuyển dịch theo chiều tiêu thụ bớt `H2`.
? Nguyên lí Le Chatelier dùng để
= dự đoán chiều chuyển dịch cân bằng khi có tác động bên ngoài
- tính nhiệt của phản ứng
- tính tốc độ phản ứng
- xác định chất xúc tác
> Cân bằng chuyển dịch theo chiều làm giảm tác động đó.
? Phản ứng nào sau đây là phản ứng một chiều?
= `2KClO3 ->[MnO2, t°] 2KCl + 3O2`
- `N2 + 3H2` và `2NH3` ở 450 °C
- `H2 + I2` và 2HI ở 445 °C
- `Cl2 + H2O` và HCl + HClO
> KCl không phản ứng với `O2` để tạo lại `KClO3`.
? Phản ứng thuận có $\Delta_rH^o_{298} \lt 0$. Để cân bằng chuyển dịch theo chiều thuận cần
= giảm nhiệt độ
- tăng nhiệt độ
- thêm chất xúc tác
- lấy bớt chất đầu
> Chiều thuận tỏa nhiệt nên giảm nhiệt độ làm cân bằng chuyển theo chiều thuận.
? Giá trị $K_C$ rất lớn (ví dụ 10²⁰) cho biết ở trạng thái cân bằng
= chủ yếu là sản phẩm
- chủ yếu là chất đầu
- phản ứng xảy ra rất nhanh
- nồng độ các chất bằng nhau
> $K_C$ cho biết mức độ phản ứng, không cho biết tốc độ.
? Trong biểu thức $K_C$, kí hiệu `[NH3]` là
= nồng độ mol của `NH3` ở trạng thái cân bằng
- số mol `NH3` ban đầu
- nồng độ phần trăm của `NH3`
- áp suất của `NH3`
> Đơn vị mol/L.
?ds Xét phản ứng `N2(g) + 3H2(g) <=> 2NH3(g)` trong bình kín, bắt đầu từ `N2` và `H2`.
+ Ban đầu tốc độ phản ứng nghịch bằng 0. > Chưa có `NH3`.
- Khi đạt cân bằng, toàn bộ `N2` đã phản ứng hết. > Phản ứng thuận nghịch nên luôn còn chất đầu.
+ Ở trạng thái cân bằng, nồng độ `NH3` không đổi theo thời gian. > Tốc độ tạo ra bằng tốc độ phân hủy `NH3`.
- Ở trạng thái cân bằng, phản ứng tổng hợp `NH3` dừng hẳn. > Cân bằng động.
?ds Cho cân bằng `CO(g) + H2O(g) <=> CO2(g) + H2(g)`, $\Delta_rH^o_{298} \lt 0$.
+ Giảm nhiệt độ thì cân bằng chuyển dịch theo chiều thuận. > Chiều thuận tỏa nhiệt.
- Tăng áp suất thì cân bằng chuyển dịch theo chiều thuận. > Số mol khí hai vế bằng nhau nên không chuyển dịch.
+ Thêm hơi nước thì lượng `H2` tăng. > Cân bằng chuyển dịch theo chiều thuận.
- Thêm xúc tác thì hiệu suất phản ứng tăng. > Xúc tác chỉ rút ngắn thời gian đạt cân bằng.
?ds Xét cân bằng `CaCO3(s) <=> CaO(s) + CO2(g)`, $\Delta_rH^o_{298} = 178$ kJ.
+ Nung ở nhiệt độ cao giúp tăng hiệu suất nung vôi. > Chiều thuận thu nhiệt.
+ Thổi không khí để đuổi `CO2` ra khỏi lò giúp tăng hiệu suất. > Giảm nồng độ `CO2`, cân bằng chuyển dịch theo chiều thuận.
- Thêm `CaCO3` vào lò làm tăng nồng độ `CO2` ở trạng thái cân bằng. > $K_C = [CO_2]$, lượng chất rắn không ảnh hưởng.
- Đập nhỏ `CaCO3` làm tăng hằng số cân bằng. > Chỉ làm tăng tốc độ phản ứng.
?tl Viết biểu thức hằng số cân bằng $K_C$ của các phản ứng: (a) `2NO2(g) <=> N2O4(g)`; (b) `Fe2O3(s) + 3CO(g) <=> 2Fe(s) + 3CO2(g)`.
> a) $K_C=\dfrac{[N_2O_4]}{[NO_2]^2}$.<br>b) $K_C=\dfrac{[CO_2]^3}{[CO]^3}$ (không biểu diễn chất rắn).
?tl Nêu các biện pháp (về nhiệt độ, áp suất, nồng độ) để cân bằng `2SO2(g) + O2(g) <=> 2SO3(g)`, $\Delta_rH^o_{298} = -198$ kJ chuyển dịch theo chiều thuận.
> Giảm nhiệt độ (chiều thuận tỏa nhiệt); tăng áp suất (chiều thuận giảm số mol khí); tăng nồng độ `O2` hoặc `SO2`; lấy bớt `SO3` ra khỏi hệ.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Phản ứng `N2(g) + 3H2(g) <=> 2NH3(g)` có nồng độ cân bằng `[N2]` = 0,1 M; `[H2]` = 0,2 M; `[NH3]` = 0,04 M. Giá trị $K_C$ là
= 2
- 0,5
- 20
- 0,2
> $K_C=\dfrac{0{,}04^2}{0{,}1\cdot 0{,}2^3}=\dfrac{0{,}0016}{0{,}0008}=2$.
? Phản ứng `H2(g) + I2(g) <=> 2HI(g)` có $K_C = 50$ ở nhiệt độ T. Hằng số cân bằng của phản ứng `2HI(g) <=> H2(g) + I2(g)` ở cùng nhiệt độ là
= 0,02
- 50
- 25
- −50
> Phản ứng ngược có hằng số bằng nghịch đảo: 1 : 50 = 0,02.
? Cho 1 mol `H2` và 1 mol `I2` vào bình kín 1 L, khi cân bằng có 1,6 mol HI. Giá trị $K_C$ là
= 64
- 16
- 8
- 40
> `H2` còn 0,2; `I2` còn 0,2. $K_C = 1{,}6^2 : (0{,}2 \cdot 0{,}2) = 64$.
? Cho cân bằng `2NO2(g) <=> N2O4(g)`. Khi ngâm bình khí vào nước đá thấy màu nâu nhạt dần. Phản ứng thuận
= tỏa nhiệt
- thu nhiệt
- không kèm theo sự thay đổi nhiệt
- làm tăng số mol khí
> Giảm nhiệt độ, cân bằng chuyển dịch theo chiều thuận (tạo `N2O4` không màu), đó là chiều tỏa nhiệt.
? Trong công nghiệp, tổng hợp `NH3` được thực hiện ở 400 – 450 °C (xúc tác Fe), dù phản ứng thuận tỏa nhiệt, vì
= ở nhiệt độ thấp tốc độ phản ứng quá chậm
- ở nhiệt độ cao hiệu suất phản ứng lớn hơn
- xúc tác Fe làm đổi chiều cân bằng
- `NH3` chỉ tồn tại ở nhiệt độ cao
> Nhiệt độ được chọn để dung hòa giữa tốc độ và hiệu suất.
? Yếu tố nào sau đây vừa làm tăng tốc độ phản ứng, vừa làm cân bằng `N2 + 3H2 <=> 2NH3` (các chất khí) chuyển dịch theo chiều thuận?
= Tăng áp suất
- Tăng nhiệt độ
- Thêm xúc tác
- Giảm áp suất
> Tăng áp suất làm tăng nồng độ các khí và cân bằng chuyển về phía ít mol khí.
? Trong nước chlorine có cân bằng `Cl2 + H2O <=> HCl + HClO`. Khi nhỏ thêm dung dịch NaOH vào nước chlorine thì cân bằng chuyển dịch theo chiều
= thuận
- nghịch
- không chuyển dịch
- làm tăng nồng độ `Cl2`
> NaOH phản ứng với HCl và HClO, làm giảm nồng độ sản phẩm nên cân bằng chuyển dịch theo chiều thuận.
? Cân bằng `CO2(g) + H2(g) <=> CO(g) + H2O(g)`, $\Delta_rH^o_{298} \gt 0$. Biện pháp làm tăng lượng CO là
= tăng nhiệt độ
- tăng áp suất
- thêm hơi nước
- giảm nồng độ `H2`
> Chiều thuận thu nhiệt. Áp suất không ảnh hưởng vì số mol khí hai vế bằng nhau.
? Cân bằng `C(s) + H2O(g) <=> CO(g) + H2(g)` có $\Delta_rH^o_{298} \gt 0$. Biện pháp làm cân bằng chuyển dịch theo chiều thuận là
= tăng nhiệt độ
- tăng áp suất chung
- thêm khí CO
- thêm chất xúc tác
> Chiều thuận thu nhiệt. Chiều thuận làm tăng số mol khí (1 lên 2) nên tăng áp suất làm cân bằng chuyển dịch theo chiều nghịch.
? Khi cân bằng `PCl5(g) <=> PCl3(g) + Cl2(g)` đã thiết lập, thêm `Cl2` vào bình (giữ nguyên nhiệt độ, thể tích) thì
= nồng độ `PCl5` tăng
- nồng độ `PCl3` tăng
- giá trị $K_C$ tăng
- giá trị $K_C$ giảm
> Cân bằng chuyển dịch theo chiều nghịch, `PCl3` giảm, `PCl5` tăng, $K_C$ không đổi.
? Ở `t1` °C phản ứng có $K_C = 0{,}5$; ở `t2` °C ($t_2 \gt t_1$) có $K_C = 4$. Phản ứng thuận là phản ứng
= thu nhiệt
- tỏa nhiệt
- không thuận nghịch
- có số mol khí không đổi
> Tăng nhiệt độ, $K_C$ tăng, nghĩa là cân bằng chuyển theo chiều thuận.
? Cho các cân bằng khí: (1) `2HI <=> H2 + I2`; (2) `2NO2 <=> N2O4`; (3) `CO + H2O <=> CO2 + H2`; (4) `2SO2 + O2 <=> 2SO3`. Số cân bằng chuyển dịch theo chiều thuận khi tăng áp suất là
= 2
- 1
- 3
- 4
> (2) và (4) có số mol khí giảm theo chiều thuận.
?ds Nạp 2 mol `SO2` và 1 mol `O2` vào bình kín 2 L ở nhiệt độ T: `2SO2(g) + O2(g) <=> 2SO3(g)`. Khi cân bằng có 1,6 mol `SO3`.
+ Nồng độ `SO3` khi cân bằng là 0,8 M. > 1,6 : 2 = 0,8 (M).
+ Nồng độ `O2` khi cân bằng là 0,1 M. > n(`O2`) còn 1 − 0,8 = 0,2 (mol).
- Giá trị $K_C$ là 80. > `[SO2]` = 0,4 : 2 = 0,2 (M). $K_C = 0{,}8^2 : (0{,}2^2\cdot 0{,}1) = 160$.
- Hiệu suất phản ứng là 60%. > 1,6 : 2 = 80%.
?ds Cho thí nghiệm: đun nóng dung dịch `CH3COONa` có vài giọt phenolphthalein trong ống (1), ống (2) giữ ở nhiệt độ phòng. `CH3COO^- + H2O <=> CH3COOH + OH^-`, chiều thuận thu nhiệt.
+ Màu hồng ở ống (1) đậm hơn. > Tăng nhiệt độ, cân bằng chuyển dịch theo chiều thuận, `[OH^-]` tăng.
+ Khi để nguội, màu ống (1) nhạt dần trở lại. > Cân bằng chuyển dịch theo chiều nghịch.
- Hằng số cân bằng của phản ứng không thay đổi khi đun nóng. > $K_C$ thay đổi theo nhiệt độ.
- Nếu thêm vài giọt `CH3COOH` vào ống (2) thì màu hồng đậm lên. > Cân bằng chuyển dịch theo chiều nghịch, `[OH^-]` giảm, màu nhạt đi.
?so Ở nhiệt độ T, phản ứng `N2O4(g) <=> 2NO2(g)` có `[N2O4]` = 0,05 M; `[NO2]` = 0,1 M khi cân bằng. Tính $K_C$. | 0.2 |
> $K_C = 0{,}1^2 : 0{,}05 = 0{,}2$.
?so Nung 0,1 mol `PCl5` trong bình kín 1 L: `PCl5(g) <=> PCl3(g) + Cl2(g)`. Khi cân bằng có 0,06 mol `Cl2`. Tính $K_C$. | 0.09 |
> `[PCl5]` = 0,04; `[PCl3]` = `[Cl2]` = 0,06. $K_C = 0{,}06\cdot 0{,}06 : 0{,}04 = 0{,}09$.
?so Cho 1 mol CO và 1 mol `H2O` vào bình kín 1 L ở 830 °C, $K_C = 1$: `CO(g) + H2O(g) <=> CO2(g) + H2(g)`. Số mol `H2` khi cân bằng là bao nhiêu? | 0.5 | mol
> x² : (1 − x)² = 1 nên x = 1 − x, x = 0,5.
?so Trộn 1 mol `N2` và 3 mol `H2` trong bình kín, đến cân bằng có 0,8 mol `NH3`. Hiệu suất phản ứng là bao nhiêu phần trăm? | 40 | %
> n(`N2`) phản ứng = 0,4 mol; H = 0,4 : 1 = 40%.
?tl Cho 1 mol `H2` và 1 mol `I2` vào bình 10 L ở 430 °C, $K_C = 53{,}3$: `H2(g) + I2(g) <=> 2HI(g)`. Tính nồng độ các chất ở trạng thái cân bằng.
> Nồng độ đầu: 0,1 M mỗi chất. Gọi nồng độ `H2` phản ứng là x.<br>$\dfrac{(2x)^2}{(0{,}1-x)^2}=53{,}3$ nên $\dfrac{2x}{0{,}1-x}\approx 7{,}3$, x ≈ 0,0785.<br>`[H2]` = `[I2]` ≈ 0,0215 M; `[HI]` ≈ 0,157 M.
?tl Nêu hiện tượng khi nén hỗn hợp khí `NO2` và `N2O4` trong xilanh kín ở nhiệt độ không đổi, biết `2NO2(g) <=> N2O4(g)`. Giải thích.
> Ngay khi nén, màu nâu đậm lên do thể tích giảm, nồng độ `NO2` tăng. Sau đó màu nhạt dần vì tăng áp suất làm cân bằng chuyển dịch theo chiều thuận (giảm số mol khí), `NO2` chuyển bớt thành `N2O4` không màu.
# nc | Bài tập vận dụng | Nâng cao | 35
? Ở nhiệt độ T, `N2O4(g) <=> 2NO2(g)` có $K_C = 0{,}36$. Nếu `[N2O4]` = 0,25 M khi cân bằng thì `[NO2]` là
= 0,30 M
- 0,09 M
- 0,60 M
- 0,15 M
> `[NO2]`² = 0,36 · 0,25 = 0,09 nên `[NO2]` = 0,3 (M).
? Thực hiện phản ứng `H2(g) + I2(g) <=> 2HI(g)` ở 445 °C nhiều lần với nồng độ ban đầu khác nhau. Khi đạt cân bằng, đại lượng nào gần như giống nhau ở các lần thí nghiệm?
= $\dfrac{[HI]^2}{[H_2][I_2]}$
- `[HI]`
- `[H2]`
- $\dfrac{[HI]}{[H_2][I_2]}$
> Ở nhiệt độ xác định, tỉ số này là hằng số cân bằng $K_C$, không phụ thuộc nồng độ ban đầu.
? Trong máu có cân bằng: `Hb + O2 <=> HbO2`. Khi lên vùng núi cao, nồng độ `O2` trong không khí thấp thì
= cân bằng chuyển dịch theo chiều nghịch, lượng `HbO2` giảm
- cân bằng chuyển dịch theo chiều thuận, lượng `HbO2` tăng
- cân bằng không thay đổi
- hằng số cân bằng giảm về 0
> Vì vậy người mới lên cao thường mệt, khó thở; cơ thể thích nghi dần bằng cách tạo thêm hồng cầu.
? Hỗn hợp X gồm `N2` và `H2` có tỉ lệ mol 1 : 4. Nung X với bột Fe thu được hỗn hợp Y, số mol khí giảm 8% so với ban đầu. Hiệu suất tổng hợp `NH3` là
= 20%
- 8%
- 25%
- 40%
> Chọn 1 mol `N2`, 4 mol `H2`. Số mol giảm 0,4 = 2 · n(`N2` phản ứng) nên n(`N2` phản ứng) = 0,2; `H2` dư so với tỉ lệ 1 : 3 nên tính hiệu suất theo `N2`: H = 0,2 : 1 = 20%.
?ds Bảng cho phần trăm thể tích `NH3` ở trạng thái cân bằng (tỉ lệ `N2` : `H2` = 1 : 3): {{bang("Nhiệt độ|100 bar|300 bar|600 bar;;400 °C|25%|47%|65%;;500 °C|11%|26%|42%;;600 °C|5%|14%|23%")}}
+ Ở cùng nhiệt độ, áp suất càng cao thì phần trăm `NH3` càng lớn. > Phù hợp với chiều thuận làm giảm số mol khí.
+ Số liệu cho thấy phản ứng tổng hợp `NH3` tỏa nhiệt. > Ở cùng áp suất, nhiệt độ tăng thì phần trăm `NH3` giảm.
- Điều kiện 600 °C, 600 bar cho hiệu suất cao nhất trong bảng. > Cao nhất là 400 °C, 600 bar (65%).
- Nhà máy nên chọn áp suất càng cao càng tốt, không cần cân nhắc gì. > Áp suất quá cao đòi hỏi thiết bị đắt tiền, khó đảm bảo an toàn.
?so Cho 1 mol A vào bình kín 1 L ở nhiệt độ T: `A(g) <=> 2B(g)`. Khi cân bằng có 0,6 mol B. Tính $K_C$ (làm tròn đến hàng phần trăm). | 0.51 |
> n(A) phản ứng = 0,6 : 2 = 0,3 (mol), còn 0,7 mol. $K_C = 0{,}6^2 : 0{,}7 \approx 0{,}51$.
?so Nung 1 mol `CaCO3` trong bình kín 10 L ở nhiệt độ có $K_C = [CO_2] = 0{,}02$. Số mol `CaCO3` còn lại khi cân bằng là bao nhiêu? | 0.8 | mol
> n(`CO2`) = 0,02 · 10 = 0,2 (mol); `CaCO3` còn 1 − 0,2 = 0,8 (mol).
?tl Nhũ đá hình thành trong hang động nhờ cân bằng: `CaCO3(s) + CO2(aq) + H2O(l) <=> Ca(HCO3)2(aq)`. Giải thích quá trình hòa tan đá vôi và tạo nhũ đá.
> Nước mưa hòa tan `CO2` trong không khí và trong đất, thấm qua đá vôi. Nồng độ `CO2` lớn làm cân bằng chuyển dịch theo chiều thuận, đá vôi tan thành `Ca(HCO3)2`.<br>Khi nước nhỏ giọt từ trần hang, `CO2` thoát ra và nước bay hơi, cân bằng chuyển dịch theo chiều nghịch, `CaCO3` kết tinh lại tạo nhũ đá, măng đá.
?tl Ở một nhiệt độ, $K_C$ của phản ứng `CO(g) + H2O(g) <=> CO2(g) + H2(g)` bằng 4. Cho 1 mol CO và 1 mol `H2O` vào bình 1 L. Tính phần trăm CO đã chuyển hóa.
> Gọi số mol CO phản ứng là x. Khi cân bằng: `[CO2]` = `[H2]` = x; `[CO]` = `[H2O]` = 1 − x.<br>$\dfrac{x^2}{(1-x)^2}=4$ nên $\dfrac{x}{1-x}=2$, x = 2 : 3 ≈ 0,667.<br>CO chuyển hóa khoảng 66,7%.
""")
