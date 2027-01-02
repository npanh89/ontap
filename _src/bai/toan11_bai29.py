# Toan 11 (KNTT, tap 2) - Bai 29. Cong thuc cong xac suat: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai29"
PHIEU = [
 chon("xk", "Hoạt động 1. Biến cố xung khắc", r"Hai biến cố $A$ và $B$ gọi là xung khắc nếu chúng không đồng thời xảy ra, tức là $AB=\varnothing$. Gieo một con xúc xắc cân đối.", r"""
  a) $A$: “Ra mặt 1 hoặc 2 chấm”, $B$: “Ra mặt 5 chấm”. Hai biến cố này [[xung khắc|không xung khắc]].
  b) $A$: “Ra số chẵn”, $C$: “Ra số lớn hơn 3”. Hai biến cố này [[không xung khắc|xung khắc]] vì cùng xảy ra khi ra mặt [[4 hoặc 6|2 hoặc 4|5 hoặc 6]].
  c) Biến cố $A$ và biến cố đối $\overline A$ luôn [[xung khắc|độc lập|cùng xảy ra]].""", phan=I),
 chon("ct1", "Hoạt động 2. Công thức cộng cho hai biến cố xung khắc", r"Nếu $A$ và $B$ xung khắc thì $P(A\cup B)=P(A)+P(B)$. Một hộp có 5 bi xanh và 4 bi đỏ cùng kích thước. Lấy ngẫu nhiên đồng thời 2 bi.", r"""
  a) Số cách lấy 2 bi là $C_9^2=$ [[36|72|18]].
  b) $A$: “Hai bi cùng xanh”, $P(A)=$ [[10/36|5/36|20/36]]. $B$: “Hai bi cùng đỏ”, $P(B)=$ [[6/36|4/36|12/36]].
  c) Biến cố “Hai bi cùng màu” là $A\cup B$, mà $A$, $B$ [[xung khắc|độc lập]] nên xác suất bằng [[4/9|5/9|1/6]]."""),
 chon("ct2", "Hoạt động 3. Công thức cộng xác suất", r"Với hai biến cố bất kì: $P(A\cup B)=P(A)+P(B)-P(AB)$. Một lớp có 40 học sinh, 18 bạn thích bóng rổ, 15 bạn thích cầu lông, 8 bạn thích cả hai. Chọn ngẫu nhiên một bạn.", r"""
  a) $A$: “Thích bóng rổ”, $P(A)=$ [[18/40|15/40|10/40]]; $B$: “Thích cầu lông”, $P(B)=$ [[15/40|18/40|7/40]]; $P(AB)=$ [[8/40|33/40|25/40]].
  b) $P(A\cup B)=$ [[5/8|33/40|1/5]].
  c) Xác suất bạn đó không thích môn nào là [[3/8|5/8|7/40]].""", ghi=r"Phải trừ $P(AB)$ vì các kết quả chung đã được tính hai lần."),
 viet("b1", "Bài 1. Rút thẻ", r"Rút ngẫu nhiên một thẻ từ 50 thẻ đánh số từ 1 đến 50. Tính xác suất để số trên thẻ chia hết cho 4 hoặc chia hết cho 6.",
      r"$n(A)=12$, $n(B)=8$, $AB$: chia hết cho 12, $n(AB)=4$.<br>$P(A\cup B)=\dfrac{12+8-4}{50}=\dfrac{16}{50}=\dfrac8{25}$.", phan=II),
 viet("b2", "Bài 2. Chọn nhóm", r"Một tổ có 6 nam và 4 nữ. Chọn ngẫu nhiên 3 bạn. Tính xác suất để 3 bạn được chọn cùng giới tính.",
      r"$n(\Omega)=C_{10}^3=120$. Hai biến cố “3 nam” và “3 nữ” xung khắc.<br>$P=\dfrac{C_6^3+C_4^3}{120}=\dfrac{20+4}{120}=\dfrac15$."),
 viet("vd", "Bài 3. Dịch vụ của một khách sạn", r"Ở một khách sạn, 60% khách dùng bữa sáng, 35% khách dùng hồ bơi, 20% khách dùng cả hai dịch vụ. Chọn ngẫu nhiên một khách. Tính xác suất để khách đó:<br>a) dùng ít nhất một trong hai dịch vụ;<br>b) không dùng dịch vụ nào;<br>c) chỉ dùng bữa sáng.",
      r"a) $0,6+0,35-0,2=0,75$.<br>b) $1-0,75=0,25$.<br>c) $0,6-0,2=0,4$.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Hai biến cố $A$, $B$ xung khắc khi và chỉ khi", r"$AB=\varnothing$", [r"$A\cup B=\Omega$", "$P(A)=P(B)$", r"$P(A)+P(B)=1$"], r"Không thể cùng xảy ra."),
  C(r"Nếu $A$ và $B$ xung khắc thì", r"$P(A\cup B)=P(A)+P(B)$", [r"$P(AB)=P(A)\cdot P(B)$", r"$P(A\cup B)=1$", r"$P(A\cup B)=P(A)\cdot P(B)$"], r"Công thức cộng cho hai biến cố xung khắc."),
  C(r"Với hai biến cố bất kì $A$, $B$ thì $P(A\cup B)$ bằng", r"$P(A)+P(B)-P(AB)$", [r"$P(A)+P(B)$", r"$P(A)+P(B)+P(AB)$", r"$P(A)\cdot P(B)$"], r"Công thức cộng xác suất."),
  C(r"Cho $A$, $B$ xung khắc, $P(A)=0,3$, $P(B)=0,45$. $P(A\cup B)$ bằng", "$0,75$", ["$0,135$", "$0,615$", "$0,25$"], r"$0,3+0,45$."),
  C(r"Cho $P(A)=0,5$, $P(B)=0,4$, $P(AB)=0,2$. $P(A\cup B)$ bằng", "$0,7$", ["$0,9$", "$1,1$", "$0,2$"], r"$0,5+0,4-0,2$."),
  C(r"Cho $P(A)=\dfrac13$, $P(B)=\dfrac14$, $P(A\cup B)=\dfrac12$. $P(AB)$ bằng", r"$\dfrac1{12}$", [r"$\dfrac7{12}$", r"$\dfrac1{24}$", "$0$"], r"$\dfrac13+\dfrac14-\dfrac12=\dfrac1{12}$."),
  C(r"Gieo một con xúc xắc. Cặp biến cố nào xung khắc?", "“Ra số chẵn” và “Ra mặt 3 chấm”", ["“Ra số chẵn” và “Ra số chia hết cho 3”", "“Ra số lẻ” và “Ra số nguyên tố”", "“Ra số lớn hơn 2” và “Ra số nhỏ hơn 4”"], r"Số 3 là số lẻ nên không thể cùng xảy ra."),
  C(r"Gieo một con xúc xắc cân đối. Xác suất ra mặt 1 chấm hoặc 6 chấm là", r"$\dfrac13$", [r"$\dfrac16$", r"$\dfrac1{36}$", r"$\dfrac12$"], r"$\dfrac16+\dfrac16$."),
  C(r"Rút một lá bài từ bộ 52 lá. Xác suất rút được lá Át hoặc lá K là", r"$\dfrac2{13}$", [r"$\dfrac1{13}$", r"$\dfrac1{26}$", r"$\dfrac4{13}$"], r"$\dfrac{4+4}{52}$."),
  C(r"Rút một lá bài từ bộ 52 lá. Xác suất rút được lá Át hoặc lá cơ là", r"$\dfrac4{13}$", [r"$\dfrac{17}{52}$", r"$\dfrac1{52}$", r"$\dfrac{15}{52}$"], r"$\dfrac{4+13-1}{52}=\dfrac{16}{52}$."),
  C(r"Nếu $P(A)=0,7$ và $P(B)=0,6$ thì hai biến cố $A$ và $B$", "không thể xung khắc", ["xung khắc", "là hai biến cố đối", "luôn độc lập"], r"Nếu xung khắc thì $P(A\cup B)=1,3>1$, vô lí."),
  C(r"Chọn ngẫu nhiên 1 học sinh từ nhóm có 5 bạn lớp 11A, 4 bạn lớp 11B, 3 bạn lớp 11C. Xác suất chọn được bạn lớp 11A hoặc 11C là", r"$\dfrac23$", [r"$\dfrac5{12}$", r"$\dfrac14$", r"$\dfrac5{48}$"], r"$\dfrac{5+3}{12}$."),
 ], tf=[
  F(r"Cho hai biến cố $A$, $B$ có $P(A)=0,6$; $P(B)=0,3$; $P(A\cup B)=0,8$.", (r"$P(AB)=0,1$.", 1, r"$0,6+0,3-0,8$."), (r"$A$ và $B$ xung khắc.", 0, r"$P(AB)\ne0$."), (r"$P(\overline A)=0,4$.", 1, r"$1-0,6$."), (r"$P(A\overline B)=0,6$.", 0, r"$0,6-0,1=0,5$.")),
  F(r"Một hộp có 3 bi đỏ, 4 bi xanh, 5 bi vàng. Lấy ngẫu nhiên đồng thời 2 bi.", (r"Số kết quả có thể là 66.", 1, r"$C_{12}^2$."), (r"Hai biến cố “2 bi đỏ” và “2 bi xanh” xung khắc.", 1, r"Không thể cùng xảy ra."), (r"Xác suất lấy được hai bi cùng màu là $\dfrac{19}{66}$.", 1, r"$3+6+10=19$."), (r"Xác suất lấy được hai bi khác màu là $\dfrac{19}{66}$.", 0, r"$1-\dfrac{19}{66}=\dfrac{47}{66}$.")),
 ], sa=[
  S(r"Cho $P(A)=0,45$, $P(B)=0,35$, $P(AB)=0,15$. Tính $P(A\cup B)$.", 0.65, r"$0,45+0,35-0,15$."),
  S(r"Rút một thẻ từ 20 thẻ đánh số 1 đến 20. Tính xác suất để số trên thẻ là số chẵn hoặc chia hết cho 5.", 0.6, r"$\dfrac{10+4-2}{20}=0,6$."),
  S(r"Trong một kì thi, 70% thí sinh đạt môn Toán, 60% đạt môn Anh, 50% đạt cả hai. Tỉ lệ thí sinh đạt ít nhất một môn là bao nhiêu phần trăm?", 80, r"$70+60-50$.", "%"),
 ], es=[
  E(r"Gieo hai con xúc xắc cân đối. Tính xác suất để tổng số chấm bằng 5 hoặc bằng 9.", r"Hai biến cố xung khắc. Tổng bằng 5: 4 kết quả; tổng bằng 9: 4 kết quả.<br>$P=\dfrac{4+4}{36}=\dfrac29$."),
  E(r"Một lớp có 36 học sinh, 20 bạn học thêm đàn, 14 bạn học vẽ, 6 bạn học cả hai. Chọn ngẫu nhiên một bạn. Tính xác suất bạn đó: a) học ít nhất một trong hai môn; b) không học môn nào; c) học đúng một môn.", r"a) $\dfrac{20+14-6}{36}=\dfrac{28}{36}=\dfrac79$.<br>b) $1-\dfrac79=\dfrac29$.<br>c) $\dfrac{14+8}{36}=\dfrac{11}{18}$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Một tổ có 5 nam và 5 nữ. Chọn ngẫu nhiên 3 bạn. Xác suất để có ít nhất 2 nữ là", r"$\dfrac12$", [r"$\dfrac5{12}$", r"$\dfrac1{12}$", r"$\dfrac7{12}$"], r"$\dfrac{C_5^2\cdot5+C_5^3}{120}=\dfrac{60}{120}$."),
  C(r"Một hộp có 6 bi trắng, 4 bi đen. Lấy ngẫu nhiên 3 bi. Xác suất để có cả hai màu là", r"$\dfrac45$", [r"$\dfrac15$", r"$\dfrac12$", r"$\dfrac3{10}$"], r"$1-\dfrac{C_6^3+C_4^3}{C_{10}^3}=1-\dfrac{24}{120}$."),
  C(r"Cho $P(A)=0,4$, $P(\overline B)=0,7$, $P(A\cup B)=0,6$. $P(AB)$ bằng", "$0,1$", ["$0,5$", "$0,3$", "$0,12$"], r"$P(B)=0,3$; $0,4+0,3-0,6=0,1$."),
  C(r"Chọn ngẫu nhiên một số nguyên dương không lớn hơn 200. Xác suất để số đó chia hết cho 3 hoặc cho 5 là", r"$\dfrac{93}{200}$", [r"$\dfrac{106}{200}$", r"$\dfrac{13}{200}$", r"$\dfrac{80}{200}$"], r"$66+40-13=93$."),
  C(r"Cho $A$, $B$ xung khắc, $P(A)=2P(B)$, $P(A\cup B)=0,9$. $P(A)$ bằng", "$0,6$", ["$0,3$", "$0,45$", "$0,5$"], r"$3P(B)=0,9$."),
  C(r"Chọn ngẫu nhiên 2 người từ 4 cặp vợ chồng. Xác suất để 2 người cùng giới tính hoặc là một cặp vợ chồng là", r"$\dfrac47$", [r"$\dfrac37$", r"$\dfrac17$", r"$\dfrac{12}{49}$"], r"$\dfrac{6+6+4}{28}=\dfrac{16}{28}$, các biến cố xung khắc."),
  C(r"Lấy ngẫu nhiên 2 thẻ từ 9 thẻ đánh số 1 đến 9. Xác suất để tích hai số là số chẵn là", r"$\dfrac{13}{18}$", [r"$\dfrac5{18}$", r"$\dfrac16$", r"$\dfrac59$"], r"$1-\dfrac{C_5^2}{C_9^2}=1-\dfrac{10}{36}$."),
  C(r"Lấy ngẫu nhiên 2 thẻ từ 9 thẻ đánh số 1 đến 9. Xác suất để tổng hai số là số chẵn là", r"$\dfrac49$", [r"$\dfrac59$", r"$\dfrac5{18}$", r"$\dfrac12$"], r"$\dfrac{C_5^2+C_4^2}{36}=\dfrac{16}{36}$."),
 ], tf=[
  F(r"Khảo sát 200 người: 120 người uống cà phê, 90 người uống trà, 50 người uống cả hai. Chọn ngẫu nhiên một người.", (r"Xác suất người đó uống cà phê là 0,6.", 1, r"$\dfrac{120}{200}$."), (r"Xác suất người đó uống ít nhất một loại là 0,8.", 1, r"$\dfrac{120+90-50}{200}$."), (r"Xác suất người đó chỉ uống trà là 0,45.", 0, r"$\dfrac{90-50}{200}=0,2$."), (r"Xác suất người đó không uống loại nào là 0,2.", 1, r"$1-0,8$.")),
  F(r"Một đội văn nghệ có 3 bạn lớp 10, 4 bạn lớp 11, 5 bạn lớp 12. Chọn ngẫu nhiên 3 bạn.", (r"Số cách chọn là 220.", 1, r"$C_{12}^3$."), (r"Xác suất ba bạn cùng khối là $\dfrac3{44}$.", 1, r"$\dfrac{1+4+10}{220}=\dfrac{15}{220}$."), (r"Xác suất ba bạn thuộc ba khối là $\dfrac3{11}$.", 1, r"$\dfrac{3\cdot4\cdot5}{220}$."), (r"Xác suất ba bạn thuộc đúng hai khối là $\dfrac{15}{22}$.", 0, r"$1-\dfrac{15}{220}-\dfrac{60}{220}=\dfrac{145}{220}=\dfrac{29}{44}$.")),
 ], sa=[
  S(r"Một hộp có 5 bi đỏ, 3 bi xanh, 2 bi vàng. Lấy ngẫu nhiên 2 bi. Xác suất để hai bi cùng màu là $\dfrac ab$ (phân số tối giản). Tính $a+b$.", 59, r"$\dfrac{10+3+1}{45}=\dfrac{14}{45}$, $14+45=59$."),
  S(r"Trong một khu phố, 40% hộ nuôi chó, 30% hộ nuôi mèo, 45% hộ không nuôi con nào trong hai loại. Tỉ lệ hộ nuôi cả chó và mèo là bao nhiêu phần trăm?", 15, r"$40+30-(100-45)=15$.", "%"),
  S(r"Cho $A$, $B$ là hai biến cố có $P(A)=0,5$, $P(AB)=0,2$, $P(A\cup B)=0,65$. Tính $P(\overline B)$.", 0.65, r"$P(B)=0,65+0,2-0,5=0,35$."),
 ], es=[
  E(r"Một lô hàng có 12 sản phẩm, trong đó 3 sản phẩm lỗi. Lấy ngẫu nhiên 4 sản phẩm. Tính xác suất để có không quá 1 sản phẩm lỗi.", r"$n(\Omega)=C_{12}^4=495$.<br>Không lỗi: $C_9^4=126$. Đúng 1 lỗi: $3\cdot C_9^3=252$. Hai biến cố xung khắc.<br>$P=\dfrac{126+252}{495}=\dfrac{378}{495}=\dfrac{42}{55}$."),
  E(r"Ở một trường, 15% học sinh đeo kính, 52% là nữ, 7% là nữ và đeo kính. Chọn ngẫu nhiên một học sinh. Tính xác suất để học sinh đó: a) là nữ hoặc đeo kính; b) là nam và không đeo kính.", r"a) $0,52+0,15-0,07=0,6$.<br>b) Là biến cố đối của câu a): $1-0,6=0,4$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Khảo sát cho thấy 50% dân mua báo giấy, 65% đọc báo mạng, 85% dùng ít nhất một loại. Xác suất một người dùng cả hai loại là", "$0,3$", ["$0,15$", "$0,35$", "$0,2$"], r"$0,5+0,65-0,85$."),
  C(r"Xếp ngẫu nhiên 5 bạn A, B, C, D, E thành hàng dọc. Xác suất để A đứng đầu hoặc B đứng cuối là", r"$\dfrac7{20}$", [r"$\dfrac25$", r"$\dfrac1{20}$", r"$\dfrac9{20}$"], r"$\dfrac{24+24-6}{120}=\dfrac{42}{120}$."),
  C(r"Chọn ngẫu nhiên số có ba chữ số khác nhau lập từ $\{1;2;3;4;5\}$. Xác suất số đó chia hết cho 5 hoặc là số chẵn là", r"$\dfrac35$", [r"$\dfrac25$", r"$\dfrac15$", r"$\dfrac45$"], r"Chữ số tận cùng là 5; 2 hoặc 4: ba trong năm khả năng như nhau."),
 ], tf=[
  F(r"Một bệnh viện thống kê trên 1000 người: 300 người hút thuốc, 120 người mắc bệnh phổi, 80 người vừa hút thuốc vừa mắc bệnh phổi.", (r"Xác suất chọn được người hút thuốc hoặc mắc bệnh phổi là 0,34.", 1, r"$\dfrac{300+120-80}{1000}$."), (r"Trong nhóm hút thuốc, tỉ lệ mắc bệnh phổi khoảng 26,7%.", 1, r"$\dfrac{80}{300}$."), (r"Trong nhóm không hút thuốc, tỉ lệ mắc bệnh phổi khoảng 5,7%.", 1, r"$\dfrac{40}{700}$."), (r"Hai biến cố “hút thuốc” và “mắc bệnh phổi” độc lập.", 0, r"Hai tỉ lệ trên khác nhau rõ rệt.")),
 ], sa=[
  S(r"Gieo ba đồng xu cân đối. Xác suất để có ít nhất hai mặt sấp là bao nhiêu?", 0.5, r"$\dfrac{3+1}8$."),
  S(r"Một hộp có 4 viên bi đỏ và $n$ viên bi xanh. Lấy ngẫu nhiên 2 viên, xác suất hai viên cùng màu là $\dfrac7{15}$. Tìm $n$, biết $n>4$.", 6, r"$\dfrac{6+\frac{n(n-1)}2}{\frac{(n+4)(n+3)}2}=\dfrac7{15}$. Với $n=6$: $\dfrac{6+15}{45}=\dfrac7{15}$. Phương trình $8n^2-64n+96=0$ có nghiệm $2$ và $6$, chọn $n=6$."),
 ], es=[
  E(r"Một công ty bảo hiểm ước tính: trong một năm, xác suất một khách hàng gặp sự cố về xe là 0,12, về nhà là 0,05, cả hai là 0,02.<br>a) Tính xác suất một khách hàng gặp ít nhất một sự cố.<br>b) Trong 5000 khách hàng, trung bình khoảng bao nhiêu người không gặp sự cố nào?", r"a) $0,12+0,05-0,02=0,15$.<br>b) $5000\cdot(1-0,15)=4250$ (người)."),
  E(r"Chọn ngẫu nhiên một số tự nhiên có ba chữ số. Tính xác suất để số đó chia hết cho 2 hoặc chia hết cho 3.", r"$n(\Omega)=900$. Chia hết cho 2: 450 số; cho 3: 300 số; cho 6: 150 số.<br>$P=\dfrac{450+300-150}{900}=\dfrac23$."),
  E(r"Cho hai biến cố $A$, $B$ với $P(A)=0,7$, $P(B)=0,5$. Chứng minh $0,2\le P(AB)\le0,5$.", r"$P(AB)=P(A)+P(B)-P(A\cup B)\ge0,7+0,5-1=0,2$.<br>$AB$ xảy ra thì $B$ xảy ra nên $P(AB)\le P(B)=0,5$."),
 ]),
]
