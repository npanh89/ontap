# Toan 10 (KNTT, tap 2) - Bai 26. Bien co va dinh nghia co dien cua xac suat: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai26"
PHIEU = [
 chon("ptnn", "Hoạt động 1. Phép thử ngẫu nhiên, không gian mẫu", "Gieo một con xúc xắc cân đối một lần và quan sát số chấm xuất hiện.",
      "<p>a) Trước khi gieo, ta [[không biết trước|biết trước]] kết quả, nhưng biết tất cả các kết quả có thể. Đây là một phép thử ngẫu nhiên.</p><p>b) Không gian mẫu là $\\Omega=$ [[{1; 2; 3; 4; 5; 6}|{1; 6}|{lẻ; chẵn}]], số phần tử $n(\\Omega)=$ [[6|2|1]].</p>",
      "Ghi nhớ: không gian mẫu, kí hiệu $\\Omega$, là tập hợp <b>tất cả</b> các kết quả có thể xảy ra của phép thử.", "I. Hình thành kiến thức"),
 chon("bc", "Hoạt động 2. Biến cố", "Vẫn phép thử gieo một con xúc xắc. Gọi $E$ là biến cố “Xuất hiện mặt có số chấm chẵn”, $F$ là biến cố “Xuất hiện mặt có số chấm lớn hơn 4”.",
      "<p>a) Các kết quả thuận lợi cho $E$: $E=$ [[{2; 4; 6}|{1; 3; 5}|{2; 4}]]; cho $F$: $F=$ [[{5; 6}|{4; 5; 6}|{6}]].</p><p>b) Nếu gieo được mặt 6 chấm thì $E$ [[xảy ra|không xảy ra]] và $F$ [[xảy ra|không xảy ra]].</p>"
      "<p>c) Biến cố đối của $E$ là [[“Xuất hiện mặt có số chấm lẻ”|“Xuất hiện mặt 2 chấm”|“Không gieo xúc xắc”]], $\\overline E=$ [[{1; 3; 5}|{2; 4; 6}|∅]].</p><p>d) Biến cố “Xuất hiện mặt 7 chấm” là [[biến cố không thể|biến cố chắc chắn]]; biến cố “Số chấm nhỏ hơn 7” là [[biến cố chắc chắn|biến cố không thể]].</p>",
      "Ghi nhớ: mỗi biến cố là một tập con của $\\Omega$. Biến cố đối $\\overline E$ là phần bù của $E$ trong $\\Omega$. Biến cố chắc chắn là $\\Omega$, biến cố không thể là $\\varnothing$."),
 chon("xs", "Hoạt động 3. Định nghĩa cổ điển của xác suất", "Một hộp có 10 thẻ cùng loại đánh số từ 1 đến 10. Rút ngẫu nhiên một thẻ. Gọi $A$ là biến cố “Số ghi trên thẻ chia hết cho 3”.",
      "<p>a) $n(\\Omega)=$ [[10|3|1]], các kết quả [[đồng khả năng|không đồng khả năng]].</p><p>b) $A=$ [[{3; 6; 9}|{3; 6}|{1; 3; 9}]], $n(A)=$ [[3|10|2]].</p><p>c) $P(A)=$ [[3/10|10/3|1/3]].</p>",
      r"Ghi nhớ: nếu các kết quả có thể là đồng khả năng thì $P(E)=\dfrac{n(E)}{n(\Omega)}$. Luôn có $0\le P(E)\le1$, $P(\Omega)=1$, $P(\varnothing)=0$."),
 chon("be", "Hoạt động 4. Nguyên lí xác suất bé", "Nếu một biến cố có xác suất rất bé thì trong một phép thử, biến cố đó coi như không xảy ra.",
      "<p>a) Một vé số có xác suất trúng giải đặc biệt là 1/1 000 000. Mua một vé, ta có thể tin rằng vé đó [[không trúng|chắc chắn trúng]] giải đặc biệt.</p><p>b) Xác suất dù bị bung sai kĩ thuật là 0,1%. Mức này [[không thể bỏ qua|bỏ qua được]], vì hậu quả liên quan đến tính mạng.</p>",
      "Mức xác suất nào gọi là “rất bé” còn tùy từng trường hợp cụ thể."),
 chon("l1", "Bài 1. Hai đồng xu", "Tung hai đồng xu cân đối, phân biệt. Kí hiệu S: sấp, N: ngửa.", "<p>a) $\\Omega=$ [[{SS; SN; NS; NN}|{SS; SN; NN}|{S; N}]].</p><p>b) Xác suất có đúng một mặt sấp là [[1/2|1/3|1/4]].</p><p>c) Xác suất có ít nhất một mặt sấp là [[3/4|1/2|2/3]].</p>", "Lưu ý: SN và NS là hai kết quả khác nhau. Nếu viết gộp thì các kết quả không còn đồng khả năng.", "II. Luyện tập"),
 viet("l2", "Bài 2. Hai con xúc xắc", "Gieo đồng thời hai con xúc xắc cân đối, khác màu. Tính xác suất các biến cố:<br>$A$: “Tổng số chấm bằng 7”;<br>$B$: “Tích số chấm là số lẻ”;<br>$C$: “Hiệu số chấm bằng 2 (số lớn trừ số bé)”.",
      r"$n(\Omega)=36$.<br>$A=\{(1;6),(2;5),(3;4),(4;3),(5;2),(6;1)\}$: $P(A)=\dfrac6{36}=\dfrac16$.<br>$B$: cả hai đều lẻ: $3\cdot3=9$, $P(B)=\dfrac14$.<br>$C$: $(1;3),(2;4),(3;5),(4;6)$ và đổi thứ tự: 8 kết quả, $P(C)=\dfrac8{36}=\dfrac29$."),
 viet("l3", "Bài 3. Chọn số", "Chọn ngẫu nhiên một số nguyên dương không lớn hơn 30.<br>a) Mô tả không gian mẫu.<br>b) Gọi $A$ là biến cố “Số được chọn là số nguyên tố”. Viết tập hợp $A$ và tính $P(A)$.", r"a) $\Omega=\{1;2;\ldots;30\}$, $n(\Omega)=30$.<br>b) $A=\{2;3;5;7;11;13;17;19;23;29\}$, $P(A)=\dfrac{10}{30}=\dfrac13$."),
 viet("vd", "Bài 4. Trò chơi có công bằng không?", "Hai bạn gieo hai con xúc xắc cân đối. Nếu tổng số chấm là 6, 7 hoặc 8 thì Minh thắng; các trường hợp còn lại Hoa thắng. Theo em, ai có lợi thế hơn? Vì sao?",
      r"Tổng 6 có 5 kết quả, tổng 7 có 6 kết quả, tổng 8 có 5 kết quả: 16 kết quả thuận lợi cho Minh.<br>Xác suất Minh thắng là $\dfrac{16}{36}=\dfrac49$, Hoa thắng là $\dfrac{20}{36}=\dfrac59$. Hoa có lợi thế hơn dù Minh có ba tổng hay gặp nhất.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai26-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Tung một đồng xu hai lần. Số phần tử của không gian mẫu là", "$4$", "$2$", "$3$", "$8$", r"$\Omega=\{SS;SN;NS;NN\}$."),
   C("Gieo một con xúc xắc. Biến cố “Số chấm là số nguyên tố” là tập hợp", r"$\{2;3;5\}$", r"$\{1;2;3;5\}$", r"$\{1;3;5\}$", r"$\{2;4;6\}$", "1 không là số nguyên tố."),
   C("Gieo một con xúc xắc cân đối. Xác suất xuất hiện mặt 5 chấm là", r"$\dfrac16$", r"$\dfrac56$", r"$\dfrac15$", r"$\dfrac12$", "Một kết quả thuận lợi trên 6 kết quả."),
   C("Biến cố đối của biến cố “Lấy được bi đỏ” khi lấy một viên bi từ hộp có bi đỏ, xanh, vàng là", "“Lấy được bi xanh hoặc bi vàng”", "“Lấy được bi xanh”", "“Lấy được bi vàng”", "“Không lấy bi nào”", "Biến cố đối xảy ra khi biến cố ban đầu không xảy ra: bi lấy ra không có màu đỏ."),
   C("Cho phép thử có không gian mẫu $\\Omega$. Khẳng định nào <b>sai</b>?", r"$P(E)$ có thể lớn hơn 1", r"$P(\varnothing)=0$", r"$P(\Omega)=1$", r"$0\le P(E)\le1$", r"$n(E)\le n(\Omega)$ nên $P(E)\le1$."),
   C("Rút ngẫu nhiên một lá bài từ bộ bài 52 lá. Xác suất rút được lá Át là", r"$\dfrac1{13}$", r"$\dfrac1{52}$", r"$\dfrac14$", r"$\dfrac1{26}$", r"$\dfrac4{52}=\dfrac1{13}$."),
   C("Chọn ngẫu nhiên một số từ 1 đến 20. Xác suất chọn được số chia hết cho 5 là", r"$\dfrac15$", r"$\dfrac14$", r"$\dfrac1{20}$", r"$\dfrac3{20}$", r"Các số 5, 10, 15, 20: $\dfrac4{20}$."),
   C("Một lớp có 18 nam và 22 nữ. Gọi ngẫu nhiên một bạn lên bảng. Xác suất gọi được bạn nữ là", r"$\dfrac{11}{20}$", r"$\dfrac9{20}$", r"$\dfrac9{11}$", r"$\dfrac12$", r"$\dfrac{22}{40}$."),
   C("Gieo hai con xúc xắc cân đối. Xác suất để tổng số chấm bằng 12 là", r"$\dfrac1{36}$", r"$\dfrac1{12}$", r"$\dfrac1{18}$", r"$\dfrac16$", "Chỉ có kết quả $(6;6)$."),
   C("Gieo hai con xúc xắc cân đối. Xác suất để hai mặt có số chấm bằng nhau là", r"$\dfrac16$", r"$\dfrac1{36}$", r"$\dfrac13$", r"$\dfrac1{12}$", r"6 kết quả trên 36."),
   C("Biến cố nào là biến cố chắc chắn khi gieo một con xúc xắc?", "“Số chấm nhỏ hơn 10”", "“Số chấm là số chẵn”", "“Số chấm bằng 0”", "“Số chấm lớn hơn 1”", "Số chấm luôn từ 1 đến 6."),
   C("Trong phép thử tung đồng xu 3 lần, kết quả nào thuận lợi cho biến cố “Có đúng hai lần sấp”?", "SNS", "SSS", "NNS", "NNN", "SNS có đúng hai chữ S."),
   C("Phép thử nào sau đây <b>không</b> là phép thử ngẫu nhiên?", "Đun nước đến 100°C ở áp suất thường xem nước có sôi không", "Gieo một con xúc xắc", "Rút một thẻ từ hộp thẻ", "Chọn một bạn trong lớp bằng cách bốc thăm", "Kết quả đã biết trước: nước sôi."),
   C("Một hộp có 3 bi đỏ, 7 bi xanh cùng kích thước. Lấy ngẫu nhiên một bi. Xác suất lấy được bi đỏ là", "$0{,}3$", "$0{,}7$", r"$\dfrac37$", r"$\dfrac13$", r"$\dfrac3{10}=0{,}3$."),
  ], tf=[
   D("Gieo một con xúc xắc cân đối. Gọi $A$: “Số chấm lớn hơn 2”, $B$: “Số chấm là ước của 6”.", ("$n(\\Omega)=6$.", True, "Sáu mặt."), ("$A=\\{3;4;5;6\\}$.", True, "Các số lớn hơn 2."), ("$B=\\{2;3;6\\}$.", False, "Thiếu số 1: $B=\\{1;2;3;6\\}$."), (r"$P(A)=P(B)=\dfrac23$.", True, r"Mỗi biến cố có 4 kết quả: $\dfrac46$.")),
   D("Tung một đồng xu cân đối 3 lần.", ("Không gian mẫu có 8 phần tử.", True, "$2^3=8$."), (r"Xác suất có cả ba lần sấp là $\dfrac18$.", True, "Chỉ có SSS."), (r"Xác suất có đúng một lần ngửa là $\dfrac13$.", False, r"SSN, SNS, NSS: $\dfrac38$."), ("Biến cố đối của “Cả ba lần sấp” là “Cả ba lần ngửa”.", False, "Biến cố đối là “Có ít nhất một lần ngửa”.")),
  ], sa=[
   S("Chọn ngẫu nhiên một số từ 1 đến 50. Tính xác suất chọn được số chính phương (viết dưới dạng số thập phân).", 0.14, r"1, 4, 9, 16, 25, 36, 49: $\dfrac7{50}=0{,}14$."),
   S("Gieo hai con xúc xắc. Có bao nhiêu kết quả thuận lợi cho biến cố “Tổng số chấm bằng 9”?", 4, "$(3;6),(4;5),(5;4),(6;3)$."),
   S("Một hộp có 20 thẻ, trong đó có $k$ thẻ xanh. Xác suất rút được thẻ xanh là 0,35. Tìm $k$.", 7, "$k=20\\cdot0{,}35=7$."),
  ]),
 bo("toan10-bai26-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Gieo hai con xúc xắc cân đối. Xác suất để tổng số chấm không nhỏ hơn 10 là", r"$\dfrac16$", r"$\dfrac1{12}$", r"$\dfrac5{36}$", r"$\dfrac14$", r"Tổng 10: 3, tổng 11: 2, tổng 12: 1. $\dfrac6{36}$."),
   C("Gieo hai con xúc xắc cân đối. Xác suất có ít nhất một mặt 6 chấm là", r"$\dfrac{11}{36}$", r"$\dfrac13$", r"$\dfrac16$", r"$\dfrac{25}{36}$", "$36-5\\cdot5=11$ kết quả thuận lợi."),
   C("Chọn ngẫu nhiên một số tự nhiên có hai chữ số. Xác suất chọn được số có hai chữ số giống nhau là", r"$\dfrac1{10}$", r"$\dfrac19$", r"$\dfrac1{11}$", r"$\dfrac1{90}$", "9 số trên 90 số."),
   C("Xếp ngẫu nhiên 3 bạn An, Bình, Cường thành hàng ngang. Xác suất để An đứng giữa là", r"$\dfrac13$", r"$\dfrac16$", r"$\dfrac12$", r"$\dfrac23$", r"Có 6 cách xếp, 2 cách An đứng giữa."),
   C("Một gia đình có hai con. Giả sử khả năng sinh con trai và con gái bằng nhau. Xác suất có một trai và một gái là", r"$\dfrac12$", r"$\dfrac13$", r"$\dfrac14$", r"$\dfrac34$", r"$\Omega=\{TT;TG;GT;GG\}$, hai kết quả thuận lợi."),
   C("Bốc ngẫu nhiên một thẻ từ 100 thẻ đánh số 1 đến 100. Xác suất số trên thẻ chia hết cho cả 2 và 3 là", r"$\dfrac4{25}$", r"$\dfrac{17}{100}$", r"$\dfrac16$", r"$\dfrac{67}{100}$", "Chia hết cho 6: 16 số."),
   C("Hai túi, mỗi túi có 3 thẻ ghi 1, 2, 3. Rút mỗi túi một thẻ. Xác suất để tổng hai số bằng 4 là", r"$\dfrac13$", r"$\dfrac29$", r"$\dfrac16$", r"$\dfrac49$", "$(1;3),(2;2),(3;1)$ trên 9 kết quả."),
   C("Quay một vòng quay chia thành 8 phần bằng nhau ghi số 1 đến 8. Xác suất mũi tên chỉ vào số lớn hơn 5 hoặc số 1 là", r"$\dfrac12$", r"$\dfrac38$", r"$\dfrac14$", r"$\dfrac58$", r"$\{1;6;7;8\}$: $\dfrac48$."),
   C("Chọn ngẫu nhiên một ngày trong tháng 1 năm 2027 (ngày 1 là thứ Sáu). Xác suất chọn được Chủ nhật là", r"$\dfrac5{31}$", r"$\dfrac4{31}$", r"$\dfrac17$", r"$\dfrac3{31}$", "Các Chủ nhật: 3, 10, 17, 24, 31."),
   C("Trong phép thử gieo hai xúc xắc, biến cố nào có xác suất lớn nhất?", "“Tổng bằng 7”", "“Tổng bằng 6”", "“Tổng bằng 8”", "“Tổng bằng 2”", "Tổng 7 có 6 kết quả, nhiều nhất trong các tổng."),
  ], tf=[
   D("Lập ngẫu nhiên một số có hai chữ số khác nhau từ các chữ số 1, 2, 3, 4, 5.", ("$n(\\Omega)=20$.", True, "$5\\cdot4=20$."), ("Xác suất được số chẵn là 0,4.", True, r"$2\cdot4=8$, $\dfrac8{20}$."), ("Xác suất được số lớn hơn 50 là 0,25.", False, r"51, 52, 53, 54: $\dfrac4{20}=0{,}2$."), ("Xác suất được số chia hết cho 3 là 0,4.", True, "12, 15, 21, 24, 42, 45, 51, 54: 8 số.")),
   D("Xúc xắc cân đối gieo hai lần, $a$ là số chấm lần đầu, $b$ là số chấm lần sau. Xét phương trình $x^2+ax+b=0$.", ("Có 36 cặp $(a;b)$.", True, "$6\\cdot6$."), ("Với $a=2$, $b=1$ phương trình có nghiệm kép.", True, r"$\Delta=4-4=0$."), (r"Với $a=3$, số giá trị $b$ để phương trình có nghiệm là 3.", False, r"$9-4b\ge0\Leftrightarrow b\le2{,}25$: 2 giá trị."), (r"Xác suất phương trình có nghiệm là $\dfrac{19}{36}$.", True, r"$a=2$: 1; $a=3$: 2; $a=4$: 4; $a=5$: 6; $a=6$: 6. Tổng 19.")),
  ], sa=[
   S("Trong 200 linh kiện có 6 linh kiện hỏng. Lấy ngẫu nhiên một linh kiện. Tính xác suất lấy được linh kiện tốt.", 0.97, r"$\dfrac{194}{200}=0{,}97$."),
   S("Gieo một đồng xu và một xúc xắc. Có bao nhiêu kết quả thuận lợi cho biến cố “Đồng xu ngửa và số chấm chẵn, hoặc đồng xu sấp và số chấm là 1”?", 4, "N2, N4, N6, S1."),
   S("Chọn ngẫu nhiên một số nguyên từ $-5$ đến 4. Tính xác suất để số đó là nghiệm của bất phương trình $x^2-x-6\\le0$.", 0.6, r"$-2\le x\le3$: 6 số trong 10 số: $0{,}6$."),
   S("Một vòng quay may mắn chia 12 phần bằng nhau, có 1 phần giải nhất, 2 phần giải nhì, 3 phần giải ba, còn lại không có giải. Tính xác suất có giải khi quay một lần.", 0.5, r"$\dfrac6{12}=0{,}5$."),
  ], es=[
   E("Gieo một con xúc xắc cân đối hai lần liên tiếp.<br>a) Viết tập hợp các kết quả thuận lợi cho biến cố $A$: “Lần sau có số chấm gấp đôi lần đầu”.<br>b) Tính xác suất của biến cố $B$: “Tích số chấm hai lần bằng 12”.", r"a) $A=\{(1;2),(2;4),(3;6)\}$.<br>b) $B=\{(2;6),(3;4),(4;3),(6;2)\}$, $P(B)=\dfrac4{36}=\dfrac19$."),
   E("Một tổ có 4 bạn An, Bình, Chi, Dung. Chọn ngẫu nhiên 2 bạn.<br>a) Liệt kê không gian mẫu.<br>b) Tính xác suất để An được chọn.<br>c) Nêu biến cố đối của biến cố “An được chọn” và tính xác suất của nó.", r"a) $\Omega=\{AB;AC;AD;BC;BD;CD\}$.<br>b) $AB,AC,AD$: $P=\dfrac36=\dfrac12$.<br>c) Biến cố đối: “An không được chọn”, gồm $BC,BD,CD$, xác suất $\dfrac12$."),
  ]),
 bo("toan10-bai26-vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
   C("Gieo ba đồng xu cân đối. Xác suất số mặt sấp nhiều hơn số mặt ngửa là", r"$\dfrac12$", r"$\dfrac38$", r"$\dfrac58$", r"$\dfrac14$", "SSS, SSN, SNS, NSS: 4 trên 8."),
   C("Chọn ngẫu nhiên một số có ba chữ số. Xác suất để ba chữ số giống nhau là", "$0{,}01$", "$0{,}1$", r"$\dfrac1{90}$", "$0{,}001$", r"$\dfrac9{900}=0{,}01$."),
   C("Gieo hai xúc xắc cân đối. Xác suất để tổng số chấm là số nguyên tố là", r"$\dfrac5{12}$", r"$\dfrac12$", r"$\dfrac7{18}$", r"$\dfrac{13}{36}$", r"Tổng 2: 1; 3: 2; 5: 4; 7: 6; 11: 2. Tổng 15: $\dfrac{15}{36}$."),
   C("Trên giá có 3 quyển sách đánh số 1, 2, 3, xếp ngẫu nhiên thành hàng. Xác suất để không quyển nào đứng đúng vị trí theo số của nó là", r"$\dfrac13$", r"$\dfrac12$", r"$\dfrac16$", r"$\dfrac23$", "Chỉ có 231 và 312: 2 trên 6."),
   C("Hộp có 5 bi xanh và $n$ bi đỏ. Xác suất lấy ngẫu nhiên một bi được bi đỏ là 0,75. Số bi đỏ là", "$15$", "$20$", "$10$", "$25$", r"$\dfrac n{n+5}=\dfrac34\Leftrightarrow n=15$."),
   C("Chọn ngẫu nhiên một ước nguyên dương của 60. Xác suất được ước là số chẵn là", r"$\dfrac23$", r"$\dfrac12$", r"$\dfrac13$", r"$\dfrac34$", "$60=2^2\\cdot3\\cdot5$ có 12 ước, 4 ước lẻ, 8 ước chẵn."),
  ], tf=[
   D("Di truyền: cây đậu hạt vàng có kiểu gen AA hoặc Aa, hạt xanh aa. Lai hai cây Aa với nhau, mỗi cây bố mẹ cho giao tử A hoặc a với khả năng như nhau.", ("Không gian mẫu gồm 4 kết quả đồng khả năng: AA, Aa, aA, aa.", True, "Mỗi cây cho 2 loại giao tử: $2\\cdot2=4$."), (r"Xác suất cây con hạt xanh là $\dfrac14$.", True, "Chỉ có aa."), (r"Xác suất cây con có kiểu gen Aa là $\dfrac13$.", False, r"Aa và aA cùng kiểu gen: $\dfrac24=\dfrac12$."), (r"Xác suất cây con hạt vàng là $\dfrac34$.", True, "AA, Aa, aA.")),
  ], sa=[
   S("Gieo hai xúc xắc cân đối, $a$ và $b$ là số chấm. Có bao nhiêu kết quả thuận lợi để đường thẳng $y=ax+b$ đi qua điểm $(1;8)$?", 5, "$a+b=8$: $(2;6),(3;5),(4;4),(5;3),(6;2)$."),
   S("Chọn ngẫu nhiên một số từ 1 đến 1000. Tính xác suất để số đó chia hết cho 8 (viết kết quả dưới dạng phần trăm).", 12.5, r"$\dfrac{125}{1000}=12{,}5\%$.", "%"),
   S("Mạng lưới ô vuông có các điểm $(x;y)$ nguyên với $0\\le x\\le4$, $0\\le y\\le4$. Chọn ngẫu nhiên một điểm. Tính xác suất để điểm đó thỏa mãn $x+y\\le2$.", 0.24, r"Có $3+2+1=6$ điểm trên 25 điểm: $0{,}24$."),
   S("Một công ty bảo hiểm ghi nhận cứ 10 000 xe máy thì có 15 xe bị tai nạn trong năm. Nếu bảo hiểm 40 000 xe thì ước tính có bao nhiêu xe bị tai nạn?", 60, r"$40000\cdot\dfrac{15}{10000}=60$."),
  ], es=[
   E("Hai bạn Nam và Việt chơi trò gieo một xúc xắc cân đối hai lần: Nam thắng nếu tổng số chấm là số chẵn, Việt thắng nếu tổng là số lẻ. Trò chơi có công bằng không? Nếu đổi luật: Nam thắng khi tích là số chẵn, Việt thắng khi tích là số lẻ thì sao?", r"Tổng chẵn: cùng chẵn (9) hoặc cùng lẻ (9): 18 kết quả, xác suất $\dfrac12$: công bằng.<br>Tích lẻ khi cả hai lẻ: $\dfrac9{36}=\dfrac14$; tích chẵn: $\dfrac34$. Luật mới có lợi cho Nam."),
   E("Một bảng có 4 công tắc, mỗi công tắc ở trạng thái bật (1) hoặc tắt (0) một cách ngẫu nhiên, đồng khả năng. Đèn sáng khi có ít nhất 3 công tắc bật.<br>a) Không gian mẫu có bao nhiêu phần tử?<br>b) Tính xác suất đèn sáng.", r"a) $2^4=16$.<br>b) Bật đúng 3: 4 kết quả (1110, 1101, 1011, 0111); bật cả 4: 1 kết quả. $P=\dfrac5{16}$."),
   E("Gieo hai xúc xắc cân đối, $a$ và $b$ là số chấm trên mỗi con. Tính xác suất để parabol $y=x^2-2ax+b$ không cắt trục hoành.", r"$\Delta'=a^2-b\lt0\Leftrightarrow b\gt a^2$.<br>$a=1$: $b\in\{2;3;4;5;6\}$, 5 kết quả; $a=2$: $b\in\{5;6\}$, 2 kết quả; $a\ge3$: không có.<br>$P=\dfrac7{36}$."),
  ]),
]
