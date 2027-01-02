# Toan 12 (KNTT, tap 2) - Bai 18. Xac suat co dieu kien
from soan12 import *
KEY = "toan12-bai18"
B1 = bang(["", "Thích bóng đá", "Không thích", "Tổng"], ["Nam", 15, 5, 20], ["Nữ", 6, 14, 20], ["Tổng", 21, 19, 40])
B2 = bang(["", "Khỏi bệnh", "Chưa khỏi", "Tổng"], ["Dùng thuốc X", 1600, 400, 2000], ["Dùng giả dược", 1200, 800, 2000], ["Tổng", 2800, 1200, 4000])
PHIEU = [
 chon("dn", "Hoạt động 1. Xác suất có điều kiện", r"Lớp 12A có 40 học sinh, thống kê như bảng sau. Chọn ngẫu nhiên một học sinh. Gọi $A$: “Học sinh đó thích bóng đá”, $B$: “Học sinh đó là nam”." + B1,
  r"""a) $P(A)=$ [[21/40|15/40|15/21]], $P(B)=$ [[1/2|21/40|3/4]], $P(AB)=$ [[3/8|21/40|3/4]]
b) Nếu đã biết học sinh được chọn là nam thì chỉ còn [[20|40|21]] khả năng, trong đó có [[15|21|6]] bạn thích bóng đá.
c) Vậy xác suất của $A$ khi biết $B$ đã xảy ra là [[3/4|3/8|5/7]]
d) So với công thức $\dfrac{P(AB)}{P(B)}$, hai kết quả [[bằng nhau|khác nhau]]""",
  r"Ghi nhớ: $P(A\mid B)=\dfrac{P(AB)}{P(B)}$ với $P(B) > 0$. Cách làm nhanh: thu hẹp không gian mẫu về $B$ rồi đếm, $P(A\mid B)=\dfrac{n(AB)}{n(B)}$.", P1),
 chon("pb", "Hoạt động 2. Đừng nhầm P(A∣B) với P(B∣A)", r"Vẫn dùng bảng số liệu ở Hoạt động 1.",
  r"""a) “Biết bạn đó thích bóng đá, tính xác suất bạn đó là nam” là [[P(B∣A)|P(A∣B)|P(AB)]]
b) Giá trị của xác suất này là $\dfrac{15}{21}=$ [[5/7|3/4|3/8]]
c) “Tính xác suất bạn đó là nam và thích bóng đá” là [[P(AB)|P(A∣B)|P(B∣A)]]""",
  r"Mẹo: phần đứng sau chữ “biết”, “nếu”, “trong số” là điều kiện, viết bên phải dấu gạch."),
 chon("nh", "Hoạt động 3. Công thức nhân xác suất", r"Một hộp có $6$ viên bi xanh và $4$ viên bi đỏ. Lấy lần lượt hai viên, không hoàn lại. Gọi $A$: “Viên thứ nhất màu xanh”, $B$: “Viên thứ hai màu xanh”.",
  r"""a) $P(A)=$ [[3/5|2/5|5/9]]
b) Khi viên thứ nhất đã là xanh, hộp còn [[5|6|4]] viên xanh trong [[9|10|8]] viên nên $P(B\mid A)=$ [[5/9|3/5|1/2]]
c) Xác suất cả hai viên đều xanh: $P(AB)=P(A)\cdot P(B\mid A)=$ [[1/3|9/25|5/9]]
d) Nếu viên thứ nhất màu đỏ thì $P(B\mid\overline A)=$ [[2/3|5/9|3/5]]""",
  r"Ghi nhớ: $P(AB)=P(A)\cdot P(B\mid A)=P(B)\cdot P(A\mid B)$."),
 chon("dl", "Hoạt động 4. Biến cố độc lập", r"$A$ và $B$ độc lập khi việc xảy ra biến cố này không ảnh hưởng đến xác suất của biến cố kia.",
  r"""a) Nếu $A$, $B$ độc lập thì $P(A\mid B)=$ [[P(A)|P(B)|P(AB)]]
b) Nếu $A$, $B$ độc lập thì $P(AB)=$ [[P(A)·P(B)|P(A) + P(B)|P(A∣B)]]
c) Ở Hoạt động 3, $P(B\mid A)\ne P(B\mid\overline A)$ nên $A$ và $B$ [[không độc lập|độc lập]]
d) Nếu lấy bi có hoàn lại thì $A$ và $B$ [[độc lập|không độc lập]]"""),
 viet("b1", "Bài 1. Tính theo công thức", r"Cho $P(A)=0{,}5$; $P(B)=0{,}4$; $P(AB)=0{,}1$.<br>a) Tính $P(A\mid B)$ và $P(B\mid A)$.<br>b) $A$ và $B$ có độc lập không? Vì sao?<br>c) Tính $P(\overline A\mid B)$.",
  r"a) $P(A\mid B)=\dfrac{0{,}1}{0{,}4}=0{,}25$; $P(B\mid A)=\dfrac{0{,}1}{0{,}5}=0{,}2$.<br>b) $P(A)\cdot P(B)=0{,}2\ne0{,}1$ nên không độc lập.<br>c) $P(\overline A\mid B)=1-P(A\mid B)=0{,}75$.", P2),
 viet("b2", "Bài 2. Gieo hai con xúc xắc", r"Gieo hai con xúc xắc cân đối. Biết tổng số chấm bằng $8$, tính xác suất có ít nhất một con xuất hiện mặt $5$ chấm.",
  r"Tổng bằng $8$: $(2;6),(3;5),(4;4),(5;3),(6;2)$, có $5$ kết quả. Trong đó có mặt $5$ chấm: $(3;5),(5;3)$.<br>Xác suất cần tìm là $\dfrac25$."),
 viet("vd", "Bài 3. Thử thuốc", r"Kết quả thử một loại thuốc X trên $4000$ người bệnh được cho trong bảng." + B2 + r"Chọn ngẫu nhiên một người.<br>a) Tính xác suất người đó khỏi bệnh, biết người đó dùng thuốc X.<br>b) Tính xác suất người đó khỏi bệnh, biết người đó dùng giả dược.<br>c) Em nhận xét gì về tác dụng của thuốc X?",
  r"a) $\dfrac{1600}{2000}=0{,}8$.<br>b) $\dfrac{1200}{2000}=0{,}6$.<br>c) Tỉ lệ khỏi bệnh của nhóm dùng thuốc X cao hơn ($80\%$ so với $60\%$), nên số liệu này cho thấy thuốc X có tác dụng.", P3),
]
B3 = bang(["", "Cận thị", "Không cận", "Tổng"], ["Lớp 10", 120, 180, 300], ["Lớp 12", 150, 50, 200], ["Tổng", 270, 230, 500])
BAI_TAP = [
 bo("toan12-bai18-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Cho hai biến cố $A$, $B$ với $P(B) > 0$. Xác suất của $A$ với điều kiện $B$ được tính bởi công thức", [r"$P(A\mid B)=\dfrac{P(AB)}{P(B)}$", r"$P(A\mid B)=\dfrac{P(AB)}{P(A)}$", r"$P(A\mid B)=\dfrac{P(A)}{P(B)}$", r"$P(A\mid B)=P(A)\cdot P(B)$"], "Định nghĩa xác suất có điều kiện: chia cho xác suất của điều kiện."),
   C(r"Cho $P(B)=0{,}6$ và $P(AB)=0{,}3$. Giá trị $P(A\mid B)$ bằng", ["$0{,}5$", "$0{,}18$", "$2$", "$0{,}9$"], r"$\dfrac{0{,}3}{0{,}6}=0{,}5$.", "R(3,6)"),
   C(r"Cho $P(A)=0{,}8$ và $P(B\mid A)=0{,}25$. Giá trị $P(AB)$ bằng", ["$0{,}2$", "$0{,}3125$", "$1{,}05$", "$0{,}55$"], r"$P(AB)=P(A)\cdot P(B\mid A)=0{,}2$.", "R(8,10)*R(1,4)"),
   C(r"Cho $A$, $B$ độc lập, $P(A)=0{,}7$, $P(B)=0{,}2$. Giá trị $P(A\mid B)$ bằng", ["$0{,}7$", "$0{,}14$", "$0{,}2$", "$0{,}9$"], r"Độc lập nên $P(A\mid B)=P(A)$.", "R(7,10)"),
   C(r"Cho $P(A\mid B)=0{,}35$. Giá trị $P(\overline A\mid B)$ bằng", ["$0{,}65$", "$0{,}35$", "$0{,}135$", "không tính được"], r"$P(\overline A\mid B)=1-P(A\mid B)$.", "1-R(35,100)"),
   C(r"Gieo một con xúc xắc cân đối. Biết số chấm xuất hiện là số chẵn, xác suất để số chấm đó lớn hơn $3$ là", [r"$\dfrac23$", r"$\dfrac12$", r"$\dfrac13$", r"$\dfrac16$"], r"Điều kiện $\{2;4;6\}$, thuận lợi $\{4;6\}$.", "R(2,3)"),
   C(r"Một hộp có $5$ thẻ ghi số $1$ đến $5$. Rút lần lượt hai thẻ không hoàn lại. Biết thẻ thứ nhất ghi số lẻ, xác suất thẻ thứ hai ghi số lẻ là", [r"$\dfrac12$", r"$\dfrac35$", r"$\dfrac25$", r"$\dfrac{3}{10}$"], r"Còn $4$ thẻ, trong đó $2$ thẻ lẻ.", "R(2,4)"),
   C(r"Bảng sau thống kê tật cận thị ở một trường." + B3 + "Chọn ngẫu nhiên một học sinh. Biết học sinh đó học lớp 12, xác suất bạn đó bị cận thị là", ["$0{,}75$", "$0{,}3$", r"$\dfrac59$", "$0{,}54$"], r"$\dfrac{150}{200}=0{,}75$.", "R(150,200)"),
   C(r"Vẫn bảng số liệu đó:" + B3 + "Biết học sinh được chọn bị cận thị, xác suất bạn đó học lớp 12 là", [r"$\dfrac59$", r"$\dfrac34$", r"$\dfrac{3}{10}$", r"$\dfrac49$"], r"$\dfrac{150}{270}=\dfrac59$.", "R(150,270)"),
   C(r"Khẳng định nào sau đây đúng với hai biến cố $A$, $B$ có xác suất dương?", [r"$P(A)\cdot P(B\mid A)=P(B)\cdot P(A\mid B)$", r"$P(A\mid B)=P(B\mid A)$", r"$P(A\mid B)+P(B\mid A)=1$", r"$P(A\mid B)+P(A\mid\overline B)=1$"], r"Cả hai vế đều bằng $P(AB)$."),
   C(r"Một túi có $7$ viên kẹo cam và $3$ viên kẹo bạc hà. Lấy lần lượt hai viên không hoàn lại. Xác suất cả hai viên đều là kẹo bạc hà bằng", [r"$\dfrac{1}{15}$", r"$\dfrac{9}{100}$", r"$\dfrac{2}{9}$", r"$\dfrac{3}{50}$"], r"$\dfrac{3}{10}\cdot\dfrac29=\dfrac{1}{15}$.", "R(3,10)*R(2,9)"),
   C(r"Cho $P(A)=0{,}4$; $P(B)=0{,}5$; $P(A\cup B)=0{,}7$. Giá trị $P(A\mid B)$ bằng", ["$0{,}4$", "$0{,}2$", "$0{,}5$", "$0{,}8$"], r"$P(AB)=0{,}4+0{,}5-0{,}7=0{,}2$; $P(A\mid B)=\dfrac{0{,}2}{0{,}5}=0{,}4$.", "R(2,5)"),
  ],
  tf=[
   D(r"Cho hai biến cố $A$, $B$ có $P(A)=0{,}3$; $P(B)=0{,}6$; $P(A\mid B)=0{,}2$.",
     T(r"$P(AB)=0{,}12$.", True, r"$0{,}6\cdot0{,}2=0{,}12$.", "R(6,10)*R(2,10)==R(12,100)"),
     T(r"$P(B\mid A)=0{,}4$.", True, r"$\dfrac{0{,}12}{0{,}3}=0{,}4$.", "R(12,30)==R(4,10)"),
     T(r"$A$ và $B$ độc lập.", False, r"$P(A\mid B)=0{,}2\ne P(A)$."),
     T(r"$P(A\cup B)=0{,}9$.", False, r"$0{,}3+0{,}6-0{,}12=0{,}78$.", "0.3+0.6-0.12==0.9")),
   D(r"Gieo hai con xúc xắc cân đối, đồng chất. Gọi $A$: “Tổng số chấm bằng $7$”, $B$: “Con thứ nhất xuất hiện mặt $4$ chấm”.",
     T(r"$P(A)=\dfrac16$.", True, r"Có $6$ kết quả trong $36$.", "R(6,36)==R(1,6)"),
     T(r"$P(AB)=\dfrac{1}{36}$.", True, r"Chỉ có kết quả $(4;3)$."),
     T(r"$P(A\mid B)=\dfrac13$.", False, r"$\dfrac{1}{36}:\dfrac16=\dfrac16$.", "R(1,36)/R(1,6)==R(1,3)"),
     T(r"$A$ và $B$ là hai biến cố độc lập.", True, r"$P(A\mid B)=P(A)=\dfrac16$.")),
  ],
  sa=[
   S(r"Cho $P(A)=0{,}5$; $P(B\mid A)=0{,}6$. Tính $P(AB)$.", 0.3, r"$0{,}5\cdot0{,}6=0{,}3$.", "R(1,2)*R(6,10)"),
   S(r"Một lớp có $30$ học sinh, trong đó $12$ bạn học khá Toán, $10$ bạn học khá Văn và $3$ bạn khá cả hai môn. Chọn ngẫu nhiên một bạn. Biết bạn đó khá Toán, tính xác suất bạn đó khá Văn.", 0.25, r"$\dfrac{3}{12}=0{,}25$.", "R(3,12)"),
   S(r"Một hộp có $4$ bút còn mực và $6$ bút hết mực. Lấy lần lượt từng bút, không hoàn lại. Xác suất để lần thứ hai lấy được bút còn mực, biết lần thứ nhất lấy phải bút hết mực là phân số tối giản $\dfrac ab$. Tính $a+b$.", 13, r"Còn $9$ bút, trong đó $4$ bút còn mực: $\dfrac49$, $a+b=13$.", "4+9"),
  ],
  es=[
   L(r"Trong một hộp có $8$ sản phẩm tốt và $2$ phế phẩm. Lấy lần lượt hai sản phẩm không hoàn lại. Tính xác suất:<br>a) cả hai sản phẩm đều tốt;<br>b) sản phẩm thứ nhất tốt, sản phẩm thứ hai là phế phẩm.", r"a) $\dfrac{8}{10}\cdot\dfrac79=\dfrac{28}{45}$.<br>b) $\dfrac{8}{10}\cdot\dfrac29=\dfrac{8}{45}$.", "[R(8,10)*R(7,9)==R(28,45), R(8,10)*R(2,9)==R(8,45)]"),
   L(r"Gieo một con xúc xắc cân đối hai lần. Biết lần thứ nhất xuất hiện mặt có số chấm lẻ, tính xác suất tổng số chấm hai lần gieo lớn hơn $8$.", r"Điều kiện: lần thứ nhất là $1$, $3$, $5$, có $18$ kết quả.<br>Tổng lớn hơn $8$: lần đầu $3$ thì lần sau $6$; lần đầu $5$ thì lần sau $4$, $5$, $6$. Có $4$ kết quả.<br>Xác suất $\dfrac{4}{18}=\dfrac29$.", "R(sum(1 for i in (1,3,5) for j in range(1,7) if i+j>8),18)==R(2,9)"),
   L(r"Cho $P(A)=0{,}2$; $P(B)=0{,}5$; $P(B\mid A)=0{,}8$. Tính $P(AB)$, $P(A\mid B)$ và $P(\overline A\,\overline B)$.", r"$P(AB)=0{,}2\cdot0{,}8=0{,}16$. $P(A\mid B)=\dfrac{0{,}16}{0{,}5}=0{,}32$.<br>$P(A\cup B)=0{,}2+0{,}5-0{,}16=0{,}54$ nên $P(\overline A\,\overline B)=1-0{,}54=0{,}46$.", "[R(16,50)==R(32,100), 1-(R(2,10)+R(5,10)-R(16,100))==R(46,100)]"),
  ]),
 bo("toan12-bai18-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Chọn ngẫu nhiên một gia đình có hai con (sinh con trai, con gái đồng khả năng, độc lập). Biết gia đình có ít nhất một con gái, xác suất cả hai đều là con gái bằng", [r"$\dfrac13$", r"$\dfrac12$", r"$\dfrac14$", r"$\dfrac23$"], r"Điều kiện gồm $\{GG;GT;TG\}$, thuận lợi $\{GG\}$.", "R(1,3)"),
   C(r"Cho $P(A\mid B)=0{,}5$; $P(B)=0{,}4$; $P(A)=0{,}25$. Giá trị $P(B\mid A)$ bằng", ["$0{,}8$", "$0{,}5$", "$0{,}2$", "$0{,}05$"], r"$P(AB)=0{,}2$, $\dfrac{0{,}2}{0{,}25}=0{,}8$.", "R(1,2)*R(4,10)/R(1,4)"),
   C(r"Cho $P(A)=0{,}6$; $P(AB)=0{,}24$. Biết $A$, $B$ độc lập, $P(B)$ bằng", ["$0{,}4$", "$0{,}36$", "$0{,}144$", "$0{,}84$"], r"$\dfrac{0{,}24}{0{,}6}=0{,}4$.", "R(24,60)"),
   C(r"Một bộ bài có $52$ lá. Rút lần lượt hai lá không hoàn lại. Xác suất cả hai lá đều là Át bằng", [r"$\dfrac{1}{221}$", r"$\dfrac{1}{169}$", r"$\dfrac{1}{17}$", r"$\dfrac{3}{676}$"], r"$\dfrac{4}{52}\cdot\dfrac{3}{51}=\dfrac{1}{221}$.", "R(4,52)*R(3,51)"),
   C(r"Xác suất một người bắn trúng bia lần thứ nhất là $0{,}7$. Nếu lần thứ nhất trúng thì xác suất trúng lần thứ hai là $0{,}8$. Xác suất cả hai lần đều trúng là", ["$0{,}56$", "$0{,}49$", "$0{,}64$", "$0{,}875$"], r"$0{,}7\cdot0{,}8=0{,}56$.", "R(56,100)"),
   C(r"Gieo hai con xúc xắc cân đối. Biết số chấm trên hai con khác nhau, xác suất có ít nhất một con xuất hiện mặt $6$ chấm là", [r"$\dfrac13$", r"$\dfrac{11}{36}$", r"$\dfrac{5}{18}$", r"$\dfrac16$"], r"Có $30$ kết quả khác nhau, trong đó $10$ kết quả có mặt $6$.", "R(sum(1 for i in range(1,7) for j in range(1,7) if i!=j and 6 in (i,j)),30)"),
   C(r"Một khảo sát cho biết $45\%$ khách mua bánh mì, $30\%$ khách mua cà phê và $18\%$ khách mua cả hai. Trong số khách mua cà phê, tỉ lệ khách mua bánh mì là", [r"$60\%$", r"$40\%$", r"$18\%$", r"$48\%$"], r"$\dfrac{18}{30}=60\%$.", "60"),
   C(r"Cho $P(B)=0{,}4$; $P(A\overline B)=0{,}15$. Giá trị $P(A\mid\overline B)$ bằng", ["$0{,}25$", "$0{,}375$", "$0{,}09$", "$0{,}15$"], r"$P(\overline B)=0{,}6$, $\dfrac{0{,}15}{0{,}6}=0{,}25$.", "R(15,60)"),
  ],
  tf=[
   D(r"Một câu lạc bộ có $50$ thành viên, trong đó $30$ người biết chơi cờ vua, $25$ người biết chơi cờ tướng, $15$ người biết chơi cả hai. Chọn ngẫu nhiên một thành viên. Gọi $V$: “Người đó biết chơi cờ vua”, $T$: “Người đó biết chơi cờ tướng”.",
     T(r"$P(V\mid T)=0{,}6$.", True, r"$\dfrac{15}{25}$.", "R(15,25)==R(6,10)"),
     T(r"$P(T\mid V)=0{,}5$.", True, r"$\dfrac{15}{30}$."),
     T(r"$V$ và $T$ không độc lập.", False, r"$P(V)=0{,}6=P(V\mid T)$ nên $V$, $T$ độc lập.", "R(30,50)*R(25,50)!=R(15,50)"),
     T(r"Xác suất người đó không biết chơi loại cờ nào trong hai loại trên bằng $0{,}2$.", True, r"$50-(30+25-15)=10$ người, $\dfrac{10}{50}=0{,}2$.", "R(50-40,50)==R(2,10)")),
   D(r"Hộp có $3$ bóng đèn tốt và $2$ bóng hỏng. Lấy lần lượt từng bóng, không hoàn lại, để thử.",
     T(r"Xác suất bóng thứ nhất hỏng bằng $0{,}4$.", True, r"$\dfrac25$."),
     T(r"Biết bóng thứ nhất hỏng, xác suất bóng thứ hai hỏng bằng $0{,}25$.", True, r"$\dfrac14$."),
     T(r"Xác suất sau đúng hai lần thử tìm được cả hai bóng hỏng bằng $0{,}16$.", False, r"$\dfrac25\cdot\dfrac14=0{,}1$.", "R(2,5)*R(1,4)==R(16,100)"),
     T(r"Xác suất hai bóng đầu tiên đều tốt bằng $0{,}3$.", True, r"$\dfrac35\cdot\dfrac24=0{,}3$.", "R(3,5)*R(2,4)==R(3,10)")),
  ],
  sa=[
   S(r"Một người quên chữ số cuối của một số điện thoại, chỉ nhớ đó là số lẻ, nên bấm thử ngẫu nhiên các số lẻ khác nhau. Biết lần thứ nhất bấm sai, tính xác suất lần thứ hai bấm đúng.", 0.25, r"Còn $4$ số lẻ chưa thử, xác suất bấm đúng là $\dfrac14=0{,}25$.", "R(1,4)"),
   S(r"Trong kì thi, $85\%$ thí sinh đỗ vòng 1. Trong số thí sinh đỗ vòng 1, $60\%$ đỗ vòng 2. Chọn ngẫu nhiên một thí sinh dự thi, tính xác suất thí sinh đó đỗ cả hai vòng.", 0.51, r"$0{,}85\cdot0{,}6=0{,}51$.", "R(85,100)*R(6,10)"),
   S(r"Một hộp có $n$ viên bi, trong đó $4$ viên đỏ. Lấy lần lượt hai viên không hoàn lại. Biết xác suất viên thứ hai đỏ khi viên thứ nhất đỏ là $\dfrac13$. Tìm $n$.", 10, r"$\dfrac{3}{n-1}=\dfrac13\Leftrightarrow n=10$.", "solve(R(3)/(n-1)-R(1,3),n)[0]"),
  ],
  es=[
   L(r"Một hộp có $5$ bi xanh, $4$ bi đỏ, $3$ bi vàng. Lấy lần lượt ba viên không hoàn lại. Tính xác suất:<br>a) viên thứ nhất xanh, viên thứ hai đỏ, viên thứ ba vàng;<br>b) cả ba viên đều xanh.", r"a) $\dfrac{5}{12}\cdot\dfrac{4}{11}\cdot\dfrac{3}{10}=\dfrac{1}{22}$.<br>b) $\dfrac{5}{12}\cdot\dfrac{4}{11}\cdot\dfrac{3}{10}=\dfrac{1}{22}$ (còn $4$ rồi $3$ viên xanh).<br>Hai xác suất bằng nhau một cách tình cờ, do $4$ và $3$ xuất hiện ở cả hai tích.", "R(60,1320)==R(1,22)"),
   L(r"Chứng minh rằng nếu $A$, $B$ độc lập, $P(B) > 0$ và $P(\overline B) > 0$ thì $P(A\mid B)=P(A\mid\overline B)$.", r"Vì $A$, $B$ độc lập nên $P(AB)=P(A)P(B)$, suy ra $P(A\mid B)=P(A)$.<br>$P(A\overline B)=P(A)-P(AB)=P(A)[1-P(B)]=P(A)P(\overline B)$, suy ra $P(A\mid\overline B)=P(A)$.<br>Vậy $P(A\mid B)=P(A\mid\overline B)$."),
  ]),
 bo("toan12-bai18-vd", "Bài tập vận dụng", "Nâng cao", 40,
  mc=[
   C(r"Hai xạ thủ cùng bắn một bia, xác suất trúng lần lượt là $0{,}6$ và $0{,}5$, độc lập với nhau. Biết bia trúng đúng một phát, xác suất phát đó của người thứ nhất là", ["$0{,}6$", "$0{,}5$", "$0{,}3$", "$0{,}4$"], r"$P(\text{đúng một phát})=0{,}6\cdot0{,}5+0{,}4\cdot0{,}5=0{,}5$. Người thứ nhất trúng, người thứ hai trượt: $0{,}3$. $\dfrac{0{,}3}{0{,}5}=0{,}6$.", "R(30,50)"),
   C(r"Gieo ba đồng xu cân đối. Biết có ít nhất một đồng ngửa, xác suất có đúng hai đồng ngửa là", [r"$\dfrac37$", r"$\dfrac38$", r"$\dfrac13$", r"$\dfrac27$"], r"Điều kiện có $7$ kết quả, thuận lợi $3$ kết quả.", "R(3,7)"),
   C(r"Chọn ngẫu nhiên một số có hai chữ số. Biết số đó chia hết cho $3$, xác suất số đó chia hết cho $5$ là", ["$0{,}2$", r"$\dfrac{1}{15}$", r"$\dfrac16$", r"$\dfrac13$"], r"Có $30$ số chia hết cho $3$, trong đó $6$ số chia hết cho $15$ ($15;30;45;60;75;90$).", "R(len([i for i in range(10,100) if i%15==0]),len([i for i in range(10,100) if i%3==0]))"),
   C(r"Một trò chơi có ba cánh cửa, sau đúng một cửa có quà. Bạn chọn cửa $1$. Người dẫn chương trình biết chỗ để quà, luôn mở một trong hai cửa còn lại mà không có quà (nếu cả hai đều không có quà thì mở ngẫu nhiên một cửa). Biết người dẫn đã mở cửa $3$, xác suất quà ở sau cửa $2$ bằng", [r"$\dfrac23$", r"$\dfrac13$", r"$\dfrac12$", r"$\dfrac34$"], r"Gọi $E$: “Người dẫn mở cửa $3$”. Quà ở cửa $1$ và mở cửa $3$: $\dfrac13\cdot\dfrac12=\dfrac16$. Quà ở cửa $2$ và mở cửa $3$: $\dfrac13\cdot1=\dfrac13$. Quà ở cửa $3$ thì không mở cửa $3$. Do đó $P(E)=\dfrac16+\dfrac13=\dfrac12$, xác suất cần tìm là $\dfrac13:\dfrac12=\dfrac23$. Đổi cửa có lợi hơn.", "R(1,3)/(R(1,6)+R(1,3))"),
  ],
  tf=[
   D(r"Một hãng bay thống kê: xác suất chuyến bay khởi hành đúng giờ là $0{,}8$; xác suất khởi hành đúng giờ và đến đúng giờ là $0{,}72$; xác suất đến đúng giờ là $0{,}78$.",
     T(r"Biết chuyến bay khởi hành đúng giờ, xác suất đến đúng giờ là $0{,}9$.", True, r"$\dfrac{0{,}72}{0{,}8}$.", "R(72,80)==R(9,10)"),
     T(r"Biết chuyến bay đến đúng giờ, xác suất khởi hành đúng giờ là $0{,}8$.", False, r"$\dfrac{0{,}72}{0{,}78}\approx0{,}923$."),
     T(r"Xác suất chuyến bay khởi hành trễ nhưng vẫn đến đúng giờ là $0{,}06$.", True, r"$0{,}78-0{,}72$."),
     T(r"Biết chuyến bay khởi hành trễ, xác suất đến đúng giờ là $0{,}3$.", True, r"$\dfrac{0{,}06}{0{,}2}=0{,}3$.", "R(6,20)==R(3,10)")),
  ],
  sa=[
   S(r"Một máy bay có hai động cơ hoạt động độc lập, xác suất mỗi động cơ hỏng trong chuyến bay là $0{,}01$. Biết có ít nhất một động cơ hỏng, tính xác suất cả hai cùng hỏng (làm tròn đến hàng phần nghìn).", 0.005, r"$P(\text{cả hai hỏng})=0{,}0001$; $P(\text{ít nhất một})=1-0{,}99^2=0{,}0199$. Tỉ số $\approx0{,}005$.", "tron(R(1,10000)/(1-R(99,100)**2),3)"),
   S(r"Trong một đợt khảo sát, $40\%$ học sinh tham gia câu lạc bộ thể thao; trong số này $70\%$ tập thể dục hằng ngày. Trong số học sinh không tham gia, tỉ lệ tập thể dục hằng ngày là $20\%$. Tính tỉ lệ (%) học sinh vừa không tham gia câu lạc bộ vừa không tập thể dục hằng ngày.", 48, r"$0{,}6\cdot0{,}8=0{,}48=48\%$.", "60*R(8,10)", "%"),
  ],
  es=[
   L(r"Một phòng có $6$ nam và $4$ nữ. Chọn ngẫu nhiên đồng thời $3$ người. Biết trong $3$ người có ít nhất một nữ, tính xác suất chọn được đúng $2$ nữ.", r"Số cách chọn $3$ người: $C_{10}^3=120$. Không có nữ: $C_6^3=20$. Có ít nhất một nữ: $100$.<br>Đúng $2$ nữ: $C_4^2\cdot6=36$. Xác suất $\dfrac{36}{100}=0{,}36$.", "R(binomial(4,2)*6,binomial(10,3)-binomial(6,3))==R(36,100)"),
   L(r"Một người có chùm $5$ chìa khóa, chỉ một chìa mở được cửa. Người đó thử lần lượt từng chìa, chìa nào sai thì bỏ ra. Tính xác suất mở được cửa ở đúng lần thử thứ ba. Em có nhận xét gì về xác suất mở được cửa ở lần thứ $k$ $(1\le k\le5)$?", r"Lần 1 sai: $\dfrac45$; lần 2 sai: $\dfrac34$; lần 3 đúng: $\dfrac13$. Xác suất $\dfrac45\cdot\dfrac34\cdot\dfrac13=\dfrac15$.<br>Với mọi $k$, xác suất đều bằng $\dfrac15$: chìa đúng có thể nằm ở mỗi vị trí với khả năng như nhau.", "R(4,5)*R(3,4)*R(1,3)==R(1,5)"),
  ]),
]
