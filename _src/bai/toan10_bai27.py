# Toan 10 (KNTT, tap 2) - Bai 27. Thuc hanh tinh xac suat theo dinh nghia co dien: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai27"
CAY = ve((0, 11), (0, 7), 34, truc=False, doan=[((.5, 3.5), (3, 5.6)), ((.5, 3.5), (3, 1.4))] + [((3.5, y), (6, y + d)) for y in (5.6, 1.4) for d in (1, -1)] + [((6.5, y + d), (9, y + d + e)) for y in (5.6, 1.4) for d in (1, -1) for e in (.45, -.45)],
         chu=[(3, y, t, "r") for y, t in ((5.6, "S"), (1.4, "N"))] + [(6, y + d, t, "r") for y in (5.6, 1.4) for d, t in ((1, "S"), (-1, "N"))] + [(9, y + d + e, t, "r") for y in (5.6, 1.4) for d in (1, -1) for e, t in ((.45, "S"), (-.45, "N"))], diem=[(.5, 3.5, "", "l")])
PHIEU = [
 chon("th", "Hoạt động 1. Dùng tổ hợp để tính xác suất", "Một hộp có 6 bi trắng và 4 bi đen cùng kích thước. Lấy ngẫu nhiên đồng thời 3 bi. Gọi $E$ là biến cố “Lấy được 2 bi trắng và 1 bi đen”.",
      r"<p>a) $n(\Omega)=\mathrm C_{10}^3=$ [[120|720|30]].</p><p>b) Chọn 2 bi trắng: $\mathrm C_6^2=$ [[15|12|30]] cách; chọn 1 bi đen: [[4|6|1]] cách. Vậy $n(E)=$ [[60|19|120]].</p><p>c) $P(E)=$ [[1/2|1/4|3/5]].</p>",
      "Các bước: đếm $n(\\Omega)$; đếm $n(E)$ bằng quy tắc đếm, hoán vị, chỉnh hợp, tổ hợp; lập tỉ số.", "I. Hình thành kiến thức"),
 chon("cay", "Hoạt động 2. Dùng sơ đồ hình cây", "Tung một đồng xu cân đối ba lần liên tiếp." + CAY,
      "<p>a) Sơ đồ có [[8|6|3]] nhánh cuối, nên $n(\\Omega)=8$.</p><p>b) Số kết quả có đúng hai lần sấp là [[3|2|4]], nên xác suất là [[3/8|1/4|1/2]].</p><p>c) Số kết quả mà lần đầu sấp là [[4|2|3]], nên xác suất là [[1/2|1/8|3/8]].</p>",
      "Sơ đồ hình cây hữu ích khi phép thử gồm nhiều bước liên tiếp, số kết quả không quá lớn."),
 chon("doi", "Hoạt động 3. Xác suất của biến cố đối", "Vẫn hộp 6 bi trắng, 4 bi đen, lấy đồng thời 3 bi. Gọi $F$ là biến cố “Có ít nhất một bi đen”.",
      r"<p>a) Biến cố đối $\overline F$: [[“Cả ba bi đều trắng”|“Cả ba bi đều đen”|“Có đúng một bi đen”]].</p><p>b) $n(\overline F)=\mathrm C_6^3=$ [[20|4|120]], $P(\overline F)=$ [[1/6|1/5|1/30]].</p><p>c) $P(F)=1-P(\overline F)=$ [[5/6|4/5|29/30]].</p>",
      r"Ghi nhớ: $P(\overline E)=1-P(E)$. Gặp cụm từ “ít nhất một”, em thử tính qua biến cố đối."),
 chon("l1", "Bài 1. Chọn kết quả", "Làm ra nháp rồi chọn.", hang(("a) Chọn 2 trong 5 nam, 4 nữ. Xác suất được hai nữ", "[[1/6|2/9|4/9]]"), ("b) Xếp 4 bạn vào hàng. Xác suất An đứng đầu", "[[1/4|1/24|1/2]]"), ("c) Biết $P(E)=0{,}35$. Giá trị $P(\\overline E)$", "[[0,65|0,35|1,35]]"), ("d) Tung đồng xu 4 lần. Xác suất có ít nhất một lần ngửa", "[[15/16|1/16|1/2]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Chọn đội trực", "Tổ có 7 nam và 5 nữ. Chọn ngẫu nhiên 4 bạn trực cổng. Tính xác suất để:<br>a) có đúng 2 nam, 2 nữ;<br>b) có ít nhất một nữ.",
      r"$n(\Omega)=\mathrm C_{12}^4=495$.<br>a) $\mathrm C_7^2\cdot\mathrm C_5^2=21\cdot10=210$; $P=\dfrac{210}{495}=\dfrac{14}{33}$.<br>b) Biến cố đối “Cả 4 bạn là nam”: $\mathrm C_7^4=35$. $P=1-\dfrac{35}{495}=1-\dfrac7{99}=\dfrac{92}{99}$."),
 viet("l3", "Bài 3. Sơ đồ hình cây", "Ba hộp: hộp A có thẻ 1, 2; hộp B có thẻ 1, 2, 3; hộp C có thẻ 1, 2. Rút ngẫu nhiên từ mỗi hộp một thẻ.<br>a) Vẽ sơ đồ hình cây vào vở, suy ra $n(\\Omega)$.<br>b) Tính xác suất để tổng ba số bằng 5.",
      r"a) $n(\Omega)=2\cdot3\cdot2=12$.<br>b) $(a;b;c)$: $(1;2;2)$, $(2;1;2)$, $(2;2;1)$, $(1;3;1)$: 4 kết quả. $P=\dfrac4{12}=\dfrac13$."),
 viet("vd", "Bài 4. Cùng ngày sinh nhật", "Một nhóm có 5 bạn. Giả sử mỗi bạn sinh vào một tháng bất kì trong 12 tháng với khả năng như nhau.<br>a) Tính xác suất để 5 bạn sinh vào 5 tháng khác nhau (làm tròn đến hàng phần trăm).<br>b) Suy ra xác suất có ít nhất hai bạn sinh cùng tháng. Em thấy kết quả có bất ngờ không?",
      r"a) $n(\Omega)=12^5=248\,832$; số kết quả thuận lợi $\mathrm A_{12}^5=95\,040$. $P\approx0{,}38$.<br>b) $1-0{,}38=0{,}62$. Chỉ với 5 bạn, khả năng có hai bạn sinh cùng tháng đã hơn 60%.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai27-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Chọn ngẫu nhiên 2 học sinh từ 10 học sinh. Số phần tử của không gian mẫu là", "$45$", "$90$", "$20$", "$100$", r"$\mathrm C_{10}^2=45$."),
   C("Hộp có 5 bi đỏ và 3 bi xanh. Lấy đồng thời 2 bi. Xác suất được 2 bi đỏ là", r"$\dfrac5{14}$", r"$\dfrac58$", r"$\dfrac{10}{56}$", r"$\dfrac{15}{28}$", r"$\dfrac{\mathrm C_5^2}{\mathrm C_8^2}=\dfrac{10}{28}$."),
   C("Hộp có 5 bi đỏ và 3 bi xanh. Lấy đồng thời 2 bi. Xác suất được 2 bi khác màu là", r"$\dfrac{15}{28}$", r"$\dfrac5{14}$", r"$\dfrac{13}{28}$", r"$\dfrac12$", r"$\dfrac{5\cdot3}{28}$."),
   C("Biết $P(E)=\\dfrac27$. Giá trị $P(\\overline E)$ là", r"$\dfrac57$", r"$\dfrac27$", r"$-\dfrac27$", r"$\dfrac72$", r"$1-\dfrac27$."),
   C("Xác suất có mưa ngày mai là 0,3. Xác suất không mưa là", "$0{,}7$", "$0{,}3$", "$1{,}3$", "$0{,}5$", "$1-0{,}3$."),
   C("Xếp ngẫu nhiên 5 bạn thành hàng dọc. Xác suất để bạn Lan đứng đầu là", r"$\dfrac15$", r"$\dfrac1{120}$", r"$\dfrac1{24}$", r"$\dfrac12$", r"$\dfrac{4!}{5!}$."),
   C("Tung đồng xu cân đối 4 lần. Xác suất cả 4 lần đều sấp là", r"$\dfrac1{16}$", r"$\dfrac14$", r"$\dfrac18$", r"$\dfrac1{32}$", "1 kết quả trên $2^4=16$."),
   C("Biến cố đối của “Có ít nhất một bạn nữ” khi chọn 3 bạn là", "“Cả ba bạn đều là nam”", "“Cả ba bạn đều là nữ”", "“Có đúng một bạn nam”", "“Có nhiều nhất một bạn nữ”", "Không có bạn nữ nào nghĩa là cả ba đều là nam."),
   C("Chọn ngẫu nhiên 3 lá từ bộ bài 52 lá. Số phần tử của không gian mẫu là", r"$\mathrm C_{52}^3$", r"$\mathrm A_{52}^3$", "$52^3$", "$3\\cdot52$", "Chọn đồng thời, không kể thứ tự."),
   C("Gieo ba xúc xắc cân đối. Xác suất cả ba con cùng ra mặt 6 chấm là", r"$\dfrac1{216}$", r"$\dfrac1{18}$", r"$\dfrac1{36}$", r"$\dfrac16$", "$n(\\Omega)=6^3=216$."),
   C("Chọn 2 trong 4 nam và 2 nữ. Xác suất chọn được cả hai bạn nữ là", r"$\dfrac1{15}$", r"$\dfrac13$", r"$\dfrac2{15}$", r"$\dfrac16$", r"$\dfrac{\mathrm C_2^2}{\mathrm C_6^2}$."),
   C("Một sơ đồ hình cây có 3 nhánh ở bước đầu, mỗi nhánh tách thành 4 nhánh. Số kết quả là", "$12$", "$7$", "$81$", "$64$", "$3\\cdot4$."),
   C("Rút ngẫu nhiên đồng thời 2 thẻ từ 5 thẻ ghi 1, 2, 3, 4, 5. Xác suất tổng hai số bằng 6 là", r"$\dfrac15$", r"$\dfrac1{10}$", r"$\dfrac3{10}$", r"$\dfrac25$", r"$\{1;5\}$, $\{2;4\}$: $\dfrac2{10}$."),
   C("Lô hàng có 12 sản phẩm, trong đó 2 phế phẩm. Lấy ngẫu nhiên 2 sản phẩm. Xác suất cả hai đều tốt là", r"$\dfrac{15}{22}$", r"$\dfrac56$", r"$\dfrac{25}{36}$", r"$\dfrac1{66}$", r"$\dfrac{\mathrm C_{10}^2}{\mathrm C_{12}^2}=\dfrac{45}{66}$."),
  ], tf=[
   D("Hộp có 4 bi xanh, 5 bi đỏ. Lấy ngẫu nhiên đồng thời 3 bi.", ("$n(\\Omega)=84$.", True, r"$\mathrm C_9^3$."), (r"Xác suất được 3 bi đỏ là $\dfrac5{42}$.", True, r"$\dfrac{10}{84}$."), ("Biến cố đối của “Có ít nhất một bi xanh” là “Có ba bi xanh”.", False, "Là “Cả ba bi đều đỏ”."), (r"Xác suất có ít nhất một bi xanh là $\dfrac{37}{42}$.", True, r"$1-\dfrac5{42}$.")),
   D("Xếp ngẫu nhiên 2 nam và 2 nữ vào 4 ghế thành hàng.", ("Có 24 cách xếp.", True, "$4!$."), (r"Xác suất hai nữ ngồi cạnh nhau là $\dfrac12$.", True, r"$\dfrac{3!\cdot2!}{24}$."), (r"Xác suất nam nữ xen kẽ là $\dfrac13$.", True, r"$\dfrac8{24}$."), (r"Xác suất ghế đầu là nam là $\dfrac14$.", False, r"$\dfrac{2\cdot3!}{24}=\dfrac12$.")),
  ], sa=[
   S("Biến cố $E$ có $P(E)=0{,}28$. Tính $P(\\overline E)$.", 0.72, "$1-0{,}28$."),
   S("Chọn ngẫu nhiên 3 trong 6 nam, 4 nữ. Tính xác suất có đúng 2 nữ.", 0.3, r"$\dfrac{\mathrm C_4^2\cdot6}{\mathrm C_{10}^3}=\dfrac{36}{120}=0{,}3$."),
   S("Tung đồng xu cân đối 3 lần. Tính xác suất có ít nhất một lần sấp (viết kết quả dưới dạng phần trăm).", 87.5, r"$1-\dfrac18=87{,}5\%$.", "%"),
  ]),
 bo("toan10-bai27-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Từ 15 học sinh gồm 6 giỏi, 5 khá, 4 trung bình, chọn ngẫu nhiên 3 bạn. Xác suất có đủ ba loại là", r"$\dfrac{24}{91}$", r"$\dfrac{67}{91}$", r"$\dfrac{12}{91}$", r"$\dfrac{24}{455}$", r"$\dfrac{6\cdot5\cdot4}{455}=\dfrac{120}{455}$."),
   C("Lớp có 25 nam, 15 nữ. Chọn ngẫu nhiên 2 bạn. Xác suất có ít nhất một nữ là", r"$\dfrac8{13}$", r"$\dfrac5{13}$", r"$\dfrac{25}{52}$", r"$\dfrac7{52}$", r"$1-\dfrac{\mathrm C_{25}^2}{\mathrm C_{40}^2}=1-\dfrac{300}{780}$."),
   C("Chọn ngẫu nhiên 2 số khác nhau từ 1 đến 9. Xác suất tích hai số là số lẻ là", r"$\dfrac5{18}$", r"$\dfrac{13}{18}$", r"$\dfrac16$", r"$\dfrac12$", r"Cả hai số đều lẻ: $\dfrac{\mathrm C_5^2}{\mathrm C_9^2}=\dfrac{10}{36}$."),
   C("Chọn ngẫu nhiên 2 số khác nhau từ 1 đến 9. Xác suất tổng hai số là số chẵn là", r"$\dfrac49$", r"$\dfrac59$", r"$\dfrac12$", r"$\dfrac5{18}$", r"Cùng lẻ hoặc cùng chẵn: $\dfrac{10+6}{36}$."),
   C("Xếp ngẫu nhiên 6 bạn thành hàng ngang. Xác suất An và Bình đứng cạnh nhau là", r"$\dfrac13$", r"$\dfrac16$", r"$\dfrac1{15}$", r"$\dfrac23$", r"$\dfrac{5!\cdot2}{6!}$."),
   C("Gieo hai xúc xắc cân đối. Xác suất tổng số chấm lớn hơn 3 là", r"$\dfrac{11}{12}$", r"$\dfrac1{12}$", r"$\dfrac56$", r"$\dfrac{35}{36}$", r"Biến cố đối: tổng bằng 2 hoặc 3, 3 kết quả: $1-\dfrac3{36}$."),
   C("Trong 20 vé có 4 vé trúng thưởng. Mua ngẫu nhiên 2 vé. Xác suất có đúng một vé trúng là", r"$\dfrac{32}{95}$", r"$\dfrac{16}{95}$", r"$\dfrac{3}{95}$", r"$\dfrac15$", r"$\dfrac{4\cdot16}{190}$."),
   C("Rút đồng thời 2 lá từ bộ bài 52 lá. Xác suất được hai lá cùng chất là", r"$\dfrac4{17}$", r"$\dfrac14$", r"$\dfrac1{17}$", r"$\dfrac{13}{51}$", r"$\dfrac{4\cdot\mathrm C_{13}^2}{\mathrm C_{52}^2}=\dfrac{312}{1326}$."),
   C("Một bài trắc nghiệm có 3 câu, mỗi câu 4 phương án, một phương án đúng. Bạn Tí chọn ngẫu nhiên cả 3 câu. Xác suất sai cả 3 câu là", r"$\dfrac{27}{64}$", r"$\dfrac1{64}$", r"$\dfrac34$", r"$\dfrac{37}{64}$", r"$\dfrac{3^3}{4^3}$."),
   C("Chọn ngẫu nhiên 3 đỉnh của một lục giác đều. Xác suất ba đỉnh đó tạo thành tam giác đều là", r"$\dfrac1{10}$", r"$\dfrac1{20}$", r"$\dfrac15$", r"$\dfrac16$", r"Có 2 tam giác đều trên $\mathrm C_6^3=20$."),
  ], tf=[
   D("Lớp 10A có 20 nam và 20 nữ. Chọn ngẫu nhiên 3 bạn dự trại hè.", ("$n(\\Omega)=9880$.", True, r"$\mathrm C_{40}^3=9880$."), ("Số cách chọn cả ba nam là 1140.", True, r"$\mathrm C_{20}^3$."), ("Xác suất ba bạn cùng giới là $\\dfrac3{13}$.", True, r"$\dfrac{2\cdot1140}{9880}=\dfrac{2280}{9880}=\dfrac3{13}$."), ("Xác suất có cả nam và nữ là $\\dfrac12$.", False, r"$1-\dfrac3{13}=\dfrac{10}{13}$.")),
   D("Gieo một đồng xu, nếu sấp thì gieo tiếp một xúc xắc, nếu ngửa thì gieo tiếp một đồng xu nữa. Quan sát sơ đồ hình cây.", ("Sơ đồ có 8 nhánh cuối.", True, "$6+2=8$."), ("Cả 8 kết quả đồng khả năng.", False, "Nhánh S có 6 kết quả, nhánh N chỉ có 2 kết quả nên khả năng của các kết quả không như nhau."), ("Không thể lấy $1/8$ làm xác suất của kết quả NN.", True, "Định nghĩa cổ điển chỉ dùng khi các kết quả đồng khả năng."), ("Khả năng lần đầu ra mặt sấp là $\\dfrac12$.", True, "Đồng xu cân đối.")),
  ], sa=[
   S("Hộp có 4 bi đỏ, 3 bi vàng, 3 bi xanh. Lấy đồng thời 3 bi. Tính xác suất được 3 bi khác màu.", 0.3, r"$\dfrac{4\cdot3\cdot3}{120}=0{,}3$."),
   S("Mật khẩu gồm 2 chữ số. Một người đoán ngẫu nhiên một lần. Tính xác suất đoán sai.", 0.99, r"$1-\dfrac1{100}$."),
   S("Chọn ngẫu nhiên 2 trong 5 đoạn thẳng dài 1, 2, 3, 4, 5 (cm). Tính xác suất tổng độ dài hai đoạn lớn hơn 7.", 0.2, r"$\{3;5\}$, $\{4;5\}$: $\dfrac2{10}$."),
   S("Có 3 cặp vợ chồng. Chọn ngẫu nhiên 2 người. Tính xác suất hai người đó là một cặp vợ chồng.", 0.2, r"$\dfrac3{\mathrm C_6^2}=\dfrac3{15}$."),
  ], es=[
   E("Một hộp có 5 bi đỏ, 4 bi xanh và 3 bi vàng. Lấy ngẫu nhiên đồng thời 4 bi. Tính xác suất để:<br>a) có đúng 2 bi đỏ;<br>b) có ít nhất một bi vàng;<br>c) có đủ ba màu.", r"$n(\Omega)=\mathrm C_{12}^4=495$.<br>a) $\mathrm C_5^2\cdot\mathrm C_7^2=10\cdot21=210$; $P=\dfrac{14}{33}$.<br>b) Không có bi vàng: $\mathrm C_9^4=126$; $P=1-\dfrac{126}{495}=\dfrac{41}{55}$.<br>c) $\mathrm C_5^2\cdot4\cdot3+5\cdot\mathrm C_4^2\cdot3+5\cdot4\cdot\mathrm C_3^2=120+90+60=270$; $P=\dfrac{270}{495}=\dfrac6{11}$."),
   E("Lập ngẫu nhiên một số có ba chữ số đôi một khác nhau từ các chữ số 0, 1, 2, 3, 4, 5. Tính xác suất để được:<br>a) số chẵn;<br>b) số chia hết cho 5.", r"$n(\Omega)=5\cdot5\cdot4=100$.<br>a) Tận cùng 0: $5\cdot4=20$; tận cùng 2, 4: $2\cdot4\cdot4=32$. $P=0{,}52$.<br>b) Tận cùng 0: 20; tận cùng 5: $4\cdot4=16$. $P=0{,}36$."),
  ]),
 bo("toan10-bai27-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Xếp ngẫu nhiên 3 nam và 3 nữ vào một hàng 6 ghế. Xác suất nam nữ ngồi xen kẽ là", r"$\dfrac1{10}$", r"$\dfrac1{20}$", r"$\dfrac15$", r"$\dfrac12$", r"$\dfrac{2\cdot3!\cdot3!}{6!}=\dfrac{72}{720}$."),
   C("Chọn ngẫu nhiên 3 số khác nhau từ 1 đến 20. Xác suất tổng ba số chia hết cho 2 là", r"$\dfrac12$", r"$\dfrac14$", r"$\dfrac{2}{19}$", r"$\dfrac{9}{19}$", r"Ba số chẵn: 120; một chẵn hai lẻ: $10\cdot45=450$. $\dfrac{570}{1140}$."),
   C("Cho đa giác đều 10 đỉnh. Chọn ngẫu nhiên 3 đỉnh. Xác suất được tam giác vuông là", r"$\dfrac13$", r"$\dfrac16$", r"$\dfrac14$", r"$\dfrac1{12}$", r"Cạnh huyền là một trong 5 đường kính, đỉnh góc vuông có 8 cách: $\dfrac{40}{120}$."),
   C("Ba bạn mỗi bạn viết ngẫu nhiên một số từ 1 đến 5. Xác suất ba số đôi một khác nhau là", r"$\dfrac{12}{25}$", r"$\dfrac{13}{25}$", r"$\dfrac35$", r"$\dfrac1{25}$", r"$\dfrac{5\cdot4\cdot3}{125}$."),
   C("Chia ngẫu nhiên 8 đội bóng thành hai bảng, mỗi bảng 4 đội. Xác suất hai đội mạnh nhất ở cùng một bảng là", r"$\dfrac37$", r"$\dfrac12$", r"$\dfrac47$", r"$\dfrac3{14}$", r"Đội thứ nhất ở một bảng, 7 chỗ còn lại đồng khả năng cho đội thứ hai, trong đó 3 chỗ cùng bảng: $\dfrac37$."),
   C("Lấy ngẫu nhiên đồng thời 2 bi từ hộp có $n$ bi, trong đó có 2 bi đỏ. Xác suất được 2 bi đỏ là $\\dfrac1{21}$. Khi đó $n$ bằng", "$7$", "$6$", "$21$", "$42$", r"$\mathrm C_n^2=21\Leftrightarrow n=7$."),
  ], tf=[
   D("Một đề kiểm tra có 5 câu Đúng/Sai. Một bạn chọn ngẫu nhiên tất cả các câu. Đạt yêu cầu nếu đúng ít nhất 4 câu.", ("$n(\\Omega)=32$.", True, "$2^5$."), (r"Xác suất đúng cả 5 câu là $\dfrac1{32}$.", True, "Một kết quả."), (r"Xác suất đạt yêu cầu là $\dfrac5{32}$.", False, r"$\dfrac{5+1}{32}=\dfrac3{16}$."), (r"Xác suất không đạt yêu cầu là $\dfrac{13}{16}$.", True, r"$1-\dfrac3{16}$.")),
  ], sa=[
   S("Xếp ngẫu nhiên 3 quyển Toán khác nhau và 2 quyển Văn khác nhau lên kệ. Tính xác suất hai quyển Văn <b>không</b> cạnh nhau.", 0.6, r"$1-\dfrac{4!\cdot2!}{5!}=1-0{,}4$."),
   S("Bốn bạn bỏ bốn chiếc mũ giống nhau về hình dáng vào một chỗ rồi mỗi bạn lấy ngẫu nhiên một chiếc. Tính xác suất không bạn nào lấy đúng mũ của mình (viết kết quả dưới dạng phần trăm).", 37.5, r"Trong $4!=24$ cách lấy có 9 cách mà không ai lấy đúng mũ: $\dfrac9{24}=37{,}5\%$.", "%"),
   S("Một hộp có 10 thẻ đánh số 1 đến 10. Lấy đồng thời 2 thẻ. Tính xác suất (làm tròn đến hàng phần trăm) để số lớn hơn trong hai số bằng 7.", 0.13, r"Số còn lại từ 1 đến 6: 6 cách. $\dfrac6{45}\approx0{,}13$."),
   S("Hộp có 3 bi trắng và $n$ bi đen. Lấy đồng thời 2 bi, xác suất được hai bi khác màu là 0,6. Biết $n\\gt2$, tìm $n$.", 3, r"$\dfrac{3n}{\mathrm C_{n+3}^2}=0{,}6\Leftrightarrow10n=(n+3)(n+2)\Leftrightarrow n^2-5n+6=0$: $n=2$ hoặc $n=3$. Vì $n\gt2$ nên $n=3$."),
  ], es=[
   E("Một nhóm 9 học sinh có An và Bình được chia ngẫu nhiên thành ba nhóm Văn, Sử, Địa, mỗi nhóm 3 bạn. Tính xác suất An và Bình ở cùng nhóm.", r"$n(\Omega)=\mathrm C_9^3\cdot\mathrm C_6^3\cdot\mathrm C_3^3=1680$.<br>Cùng nhóm: chọn nhóm (3 cách), chọn thêm một bạn từ 7 bạn (7 cách), chia 6 bạn còn lại vào hai nhóm: $\mathrm C_6^3=20$. Có $3\cdot7\cdot20=420$ cách.<br>$P=\dfrac{420}{1680}=\dfrac14$."),
   E("Hai bạn hẹn nhau chơi trò chơi: gieo hai xúc xắc cân đối, người chơi thắng nếu có ít nhất một mặt 6 chấm hoặc hai mặt giống nhau. Tính xác suất thắng.", r"Ít nhất một mặt 6: 11 kết quả. Hai mặt giống nhau: 6 kết quả, trong đó $(6;6)$ đã tính. Tổng $11+5=16$. $P=\dfrac{16}{36}=\dfrac49$.<br>Cách khác, biến cố đối: không có mặt 6 và hai mặt khác nhau: $5\cdot4=20$, $P=1-\dfrac{20}{36}=\dfrac49$."),
   E("Trong 100 bóng đèn có 5 bóng hỏng. Người ta kiểm tra ngẫu nhiên 3 bóng, nếu không thấy bóng hỏng nào thì nhận cả lô.<br>a) Tính xác suất lô hàng được nhận (làm tròn đến hàng phần trăm).<br>b) Cách kiểm tra này có chặt chẽ không?", r"a) $\dfrac{\mathrm C_{95}^3}{\mathrm C_{100}^3}=\dfrac{138\,415}{161\,700}\approx0{,}86$.<br>b) Lô có 5% bóng hỏng vẫn được nhận với xác suất khoảng 86%, nên kiểm tra 3 bóng là quá ít. Muốn chặt hơn thì phải tăng số bóng kiểm tra."),
  ]),
]
