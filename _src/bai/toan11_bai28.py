# Toan 11 (KNTT, tap 2) - Bai 28. Bien co hop, bien co giao, bien co doc lap: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai28"
PHIEU = [
 chon("hop", "Hoạt động 1. Biến cố hợp", r"Gieo một con xúc xắc cân đối. Gọi $A$: “Số chấm xuất hiện là số chẵn”, $B$: “Số chấm xuất hiện là số chia hết cho 3”.", r"""
  a) $A=$ [[{2; 4; 6}|{1; 3; 5}|{2; 4}]], $B=$ [[{3; 6}|{3}|{1; 3; 6}]].
  b) Biến cố “$A$ hoặc $B$ xảy ra” gọi là biến cố hợp của $A$ và $B$, kí hiệu $A\cup B$. Ta có $A\cup B=$ [[{2; 3; 4; 6}|{6}|{1; 2; 3; 4; 6}]].
  c) Biến cố $A\cup B$ xảy ra khi [[ít nhất một trong hai biến cố A, B xảy ra|cả A và B đều xảy ra|không biến cố nào xảy ra]].""", phan=I),
 chon("giao", "Hoạt động 2. Biến cố giao", r"Tiếp tục với hai biến cố $A$, $B$ ở Hoạt động 1.", r"""
  a) Biến cố “Cả $A$ và $B$ đều xảy ra” gọi là biến cố giao của $A$ và $B$, kí hiệu $AB$ (hay $A\cap B$). Ta có $AB=$ [[{6}|{2; 3; 4; 6}|∅]].
  b) Phát biểu bằng lời: $AB$ là biến cố “Số chấm xuất hiện [[chia hết cho 6|chia hết cho 5|là số nguyên tố]]”.
  c) Gieo được mặt 4 chấm thì biến cố $A\cup B$ [[xảy ra|không xảy ra]] và biến cố $AB$ [[không xảy ra|xảy ra]]."""),
 chon("dl", "Hoạt động 3. Biến cố độc lập", r"Hai biến cố $A$ và $B$ gọi là độc lập nếu việc xảy ra hay không xảy ra của biến cố này không ảnh hưởng tới xác suất xảy ra của biến cố kia. Một hộp có 3 bi đỏ và 2 bi xanh.", r"""
  a) An lấy một bi, xem màu rồi <b>trả lại</b> hộp, sau đó Bình lấy một bi. Khi đó xác suất Bình lấy được bi đỏ luôn bằng [[3/5|2/4|3/4]]. Hai biến cố “An lấy được bi đỏ” và “Bình lấy được bi đỏ” [[độc lập|không độc lập]].
  b) An lấy một bi và <b>không trả lại</b>, sau đó Bình lấy một bi. Nếu An lấy bi đỏ thì xác suất Bình lấy được bi đỏ là [[2/4|3/5|3/4]]; nếu An lấy bi xanh thì xác suất đó là [[3/4|3/5|2/4]]. Hai biến cố trên [[không độc lập|độc lập]].
  c) Nếu $A$ và $B$ độc lập thì $A$ và $\overline B$ [[cũng độc lập|không độc lập]]."""),
 viet("b1", "Bài 1. Rút thẻ", r"Một hộp có 20 thẻ đánh số từ 1 đến 20. Rút ngẫu nhiên một thẻ. Gọi $E$: “Số trên thẻ chia hết cho 4”, $F$: “Số trên thẻ chia hết cho 6”.<br>a) Viết tập hợp mô tả $E$, $F$.<br>b) Viết tập hợp mô tả $E\cup F$, $EF$ và phát biểu $EF$ bằng lời.",
      r"a) $E=\{4;8;12;16;20\}$, $F=\{6;12;18\}$.<br>b) $E\cup F=\{4;6;8;12;16;18;20\}$, $EF=\{12\}$: “Số trên thẻ chia hết cho 12”.", phan=II),
 viet("b2", "Bài 2. Diễn đạt bằng kí hiệu", r"Hai bạn Nam và Lan cùng giải một bài toán độc lập với nhau. Gọi $A$: “Nam giải được”, $B$: “Lan giải được”. Dùng $A$, $B$, $\overline A$, $\overline B$ viết các biến cố:<br>a) Cả hai bạn giải được; &nbsp; b) Có ít nhất một bạn giải được; &nbsp; c) Không bạn nào giải được; &nbsp; d) Có đúng một bạn giải được.",
      r"a) $AB$.<br>b) $A\cup B$.<br>c) $\overline A\,\overline B$.<br>d) $A\overline B\cup\overline AB$."),
 viet("vd", "Bài 3. Câu lạc bộ", r"Một lớp có 40 học sinh, trong đó 15 bạn tham gia câu lạc bộ Toán, 12 bạn tham gia câu lạc bộ Tiếng Anh, 5 bạn tham gia cả hai. Chọn ngẫu nhiên một bạn. Gọi $T$: “Bạn đó tham gia câu lạc bộ Toán”, $N$: “Bạn đó tham gia câu lạc bộ Tiếng Anh”.<br>a) Phát biểu bằng lời các biến cố $T\cup N$, $TN$.<br>b) Mỗi biến cố đó có bao nhiêu kết quả thuận lợi?",
      r"a) $T\cup N$: “Bạn đó tham gia ít nhất một trong hai câu lạc bộ”. $TN$: “Bạn đó tham gia cả hai câu lạc bộ”.<br>b) $n(TN)=5$; $n(T\cup N)=15+12-5=22$.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Biến cố hợp của $A$ và $B$ là biến cố", "“$A$ hoặc $B$ xảy ra”", ["“Cả $A$ và $B$ đều xảy ra”", "“$A$ không xảy ra”", "“Cả $A$ và $B$ đều không xảy ra”"], r"Theo định nghĩa."),
  C(r"Biến cố giao của $A$ và $B$ được kí hiệu là", "$AB$", [r"$A\cup B$", r"$\overline A$", r"$A\setminus B$"], r"Kí hiệu $AB$ hoặc $A\cap B$."),
  C(r"Gieo một con xúc xắc. $A=\{1;2;3\}$, $B=\{3;4\}$. Biến cố $A\cup B$ là", r"$\{1;2;3;4\}$", [r"$\{3\}$", r"$\{1;2\}$", r"$\{1;2;4\}$"], r"Lấy tất cả kết quả thuộc $A$ hoặc $B$."),
  C(r"Gieo một con xúc xắc. $A=\{1;2;3\}$, $B=\{3;4\}$. Biến cố $AB$ là", r"$\{3\}$", [r"$\{1;2;3;4\}$", r"$\varnothing$", r"$\{1;2\}$"], r"Lấy các kết quả chung."),
  C(r"Hai biến cố $A$, $B$ độc lập khi", "việc xảy ra của biến cố này không ảnh hưởng tới xác suất của biến cố kia", ["chúng không thể cùng xảy ra", "chúng luôn cùng xảy ra", "$A$ là biến cố đối của $B$"], r"Theo định nghĩa."),
  C(r"Gieo đồng xu và xúc xắc cùng lúc. $A$: “Đồng xu sấp”, $B$: “Xúc xắc ra mặt 6”. Hai biến cố $A$ và $B$", "độc lập", ["không độc lập", "là hai biến cố đối", "không thể cùng xảy ra"], r"Kết quả đồng xu không ảnh hưởng xúc xắc."),
  C(r"Rút ngẫu nhiên một thẻ từ các thẻ đánh số 1 đến 10. $A$: “Số chẵn”, $B$: “Số lớn hơn 7”. Số phần tử của $A\cup B$ là", "$6$", ["$8$", "$2$", "$5$"], r"$A\cup B=\{2;4;6;8;9;10\}$."),
  C(r"Rút ngẫu nhiên một thẻ từ các thẻ đánh số 1 đến 10. Cho $A=\{2;4;6;8;10\}$, $B=\{8;9;10\}$. Số phần tử của $AB$ là", "$2$", ["$6$", "$3$", "$1$"], r"$AB=\{8;10\}$."),
  C(r"Hai xạ thủ cùng bắn. $A$: “Người thứ nhất bắn trúng”, $B$: “Người thứ hai bắn trúng”. Biến cố “Cả hai bắn trượt” là", r"$\overline A\,\overline B$", [r"$\overline{AB}$", r"$A\cup B$", r"$\overline A\cup\overline B$"], r"Cả hai biến cố $\overline A$, $\overline B$ cùng xảy ra."),
  C(r"Hai xạ thủ cùng bắn. $A$: “Người thứ nhất bắn trúng”, $B$: “Người thứ hai bắn trúng”. Biến cố “Có ít nhất một người bắn trúng” là", r"$A\cup B$", ["$AB$", r"$\overline A\,\overline B$", r"$A\overline B$"], r"$A$ hoặc $B$ xảy ra."),
  C(r"Biến cố đối của biến cố $A\cup B$ là", r"$\overline A\,\overline B$", [r"$\overline A\cup\overline B$", r"$AB$", r"$A\overline B$"], r"Không có biến cố nào xảy ra."),
  C(r"Lấy lần lượt hai viên bi không trả lại từ hộp có 4 bi đỏ, 3 bi vàng. $A$: “Lần đầu lấy bi đỏ”, $B$: “Lần hai lấy bi đỏ”. Khẳng định nào đúng?", "$A$ và $B$ không độc lập", ["$A$ và $B$ độc lập", "$A$ và $B$ là hai biến cố đối", r"$AB=\varnothing$"], r"Xác suất của $B$ phụ thuộc vào màu bi ở lần đầu: $\dfrac36$ hoặc $\dfrac46$."),
 ], tf=[
  F(r"Gieo hai con xúc xắc cân đối. $A$: “Tổng số chấm bằng 7”, $B$: “Có ít nhất một con ra mặt 6 chấm”.", (r"$n(A)=6$.", 1, r"$(1;6),(2;5),(3;4),(4;3),(5;2),(6;1)$."), (r"$n(B)=12$.", 0, r"$36-25=11$."), (r"$AB=\{(1;6);(6;1)\}$.", 1, r"Tổng bằng 7 và có mặt 6."), (r"$n(A\cup B)=15$.", 1, r"$6+11-2=15$.")),
  F(r"Chọn ngẫu nhiên một học sinh trong lớp. $A$: “Bạn đó thích bóng đá”, $B$: “Bạn đó thích bơi”.", (r"$A\cup B$: “Bạn đó thích ít nhất một trong hai môn”.", 1, r"Nghĩa của biến cố hợp."), (r"$AB$: “Bạn đó chỉ thích một môn”.", 0, r"$AB$: thích cả hai môn."), (r"$\overline AB$: “Bạn đó thích bơi nhưng không thích bóng đá”.", 1, r"$\overline A$ và $B$ cùng xảy ra."), (r"$\overline A\cup\overline B$: “Bạn đó không thích môn nào”.", 0, r"Đó là $\overline A\,\overline B$; còn $\overline A\cup\overline B$ là “không thích ít nhất một môn”.")),
 ], sa=[
  S(r"Rút một thẻ từ các thẻ đánh số 1 đến 30. $A$: “Số chia hết cho 2”, $B$: “Số chia hết cho 5”. Biến cố $AB$ có bao nhiêu kết quả thuận lợi?", 3, r"Chia hết cho 10: $10;20;30$."),
  S(r"Rút một thẻ từ các thẻ đánh số 1 đến 30. $A$: “Số chia hết cho 2”, $B$: “Số chia hết cho 5”. Biến cố $A\cup B$ có bao nhiêu kết quả thuận lợi?", 18, r"$15+6-3=18$."),
  S(r"Gieo một đồng xu ba lần. $A$: “Lần đầu ra mặt sấp”, $B$: “Lần cuối ra mặt sấp”. Biến cố $A\cup B$ có bao nhiêu kết quả thuận lợi?", 6, r"$n(A)=4$, $n(B)=4$, $n(AB)=2$: $4+4-2=6$."),
 ], es=[
  E(r"Gieo một con xúc xắc hai lần. $A$: “Lần đầu ra số chấm nhỏ hơn 3”, $B$: “Tổng số chấm hai lần bằng 6”.<br>a) Viết $B$ và $AB$ dưới dạng tập hợp.<br>b) Tính $n(A\cup B)$.", r"a) $B=\{(1;5);(2;4);(3;3);(4;2);(5;1)\}$; $AB=\{(1;5);(2;4)\}$.<br>b) $n(A)=2\cdot6=12$, $n(A\cup B)=12+5-2=15$."),
  E(r"Cho hai ví dụ trong đời sống: một cặp biến cố độc lập và một cặp biến cố không độc lập. Giải thích ngắn gọn.", r"Độc lập: “Hôm nay ở Hà Nội mưa” và “Lan gieo đồng xu được mặt sấp”, vì mưa không ảnh hưởng đồng xu.<br>Không độc lập: “Trời mưa to lúc 6 giờ 30” và “Đường tới trường bị kẹt xe lúc 7 giờ”, vì mưa to làm khả năng kẹt xe tăng lên."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Ba người cùng bắn vào bia, $A_i$: “Người thứ $i$ bắn trúng”. Biến cố “Có đúng một người bắn trúng” là", r"$A_1\overline{A_2}\,\overline{A_3}\cup\overline{A_1}A_2\overline{A_3}\cup\overline{A_1}\,\overline{A_2}A_3$", [r"$A_1\cup A_2\cup A_3$", r"$A_1A_2A_3$", r"$\overline{A_1}\cup\overline{A_2}\cup\overline{A_3}$"], r"Một người trúng, hai người còn lại trượt."),
  C(r"Ba người cùng bắn vào bia, $A_i$: “Người thứ $i$ bắn trúng”. Biến cố đối của “Cả ba bắn trúng” là", r"$\overline{A_1}\cup\overline{A_2}\cup\overline{A_3}$", [r"$\overline{A_1}\,\overline{A_2}\,\overline{A_3}$", r"$A_1\cup A_2\cup A_3$", r"$A_1A_2\overline{A_3}$"], r"Có ít nhất một người bắn trượt."),
  C(r"Một lớp có 35 học sinh, 20 bạn thích Toán, 15 bạn thích Văn, 8 bạn thích cả hai. Số bạn không thích môn nào là", "$8$", ["$0$", "$27$", "$7$"], r"$35-(20+15-8)=8$."),
  C(r"Chọn ngẫu nhiên hai số từ tập $\{1;2;3;4;5\}$. $A$: “Tổng hai số là số chẵn”, $B$: “Tích hai số là số chẵn”. $n(AB)$ bằng", "$1$", ["$4$", "$7$", "$0$"], r"Tổng chẵn và tích chẵn nên cả hai số chẵn: $\{2;4\}$."),
  C(r"Gieo hai đồng xu. $A$: “Có ít nhất một mặt sấp”, $B$: “Hai mặt giống nhau”. Biến cố $AB$ là", r"$\{SS\}$", [r"$\{SS;NN\}$", r"$\{SN;NS\}$", r"$\{SS;SN;NS\}$"], r"$A=\{SS;SN;NS\}$, $B=\{SS;NN\}$."),
  C(r"Nếu $A$ và $B$ độc lập thì cặp biến cố nào <b>chưa chắc</b> độc lập?", r"$A$ và $AB$", [r"$A$ và $\overline B$", r"$\overline A$ và $B$", r"$\overline A$ và $\overline B$"], r"$AB$ chỉ xảy ra khi $A$ xảy ra nên phụ thuộc $A$."),
  C(r"Hộp I có 3 bi đỏ 2 bi xanh, hộp II có 4 bi đỏ 1 bi xanh. Lấy mỗi hộp một bi. $A$: “Bi từ hộp I màu đỏ”, $B$: “Bi từ hộp II màu đỏ”. Biến cố “Hai bi khác màu” là", r"$A\overline B\cup\overline AB$", [r"$AB\cup\overline A\,\overline B$", r"$A\cup B$", r"$\overline{AB}$"], r"Một bi đỏ và một bi xanh."),
  C(r"Hộp I có 3 bi đỏ 2 bi xanh, hộp II có 4 bi đỏ 1 bi xanh. Lấy mỗi hộp một bi. $A$: “Bi từ hộp I màu đỏ”, $B$: “Bi từ hộp II màu đỏ”. Khi đó $n(A\cup B)$ bằng", "$23$", ["$7$", "$12$", "$25$"], r"$25-2\cdot1=23$."),
 ], tf=[
  F(r"Khảo sát 100 hộ dân: 60 hộ dùng internet của nhà mạng X, 45 hộ dùng truyền hình cáp, 25 hộ dùng cả hai. Chọn ngẫu nhiên một hộ. $A$: “Hộ dùng internet mạng X”, $B$: “Hộ dùng truyền hình cáp”.", (r"$n(A\cup B)=80$.", 1, r"$60+45-25$."), (r"Có 20 hộ không dùng dịch vụ nào.", 1, r"$100-80$."), (r"$n(A\overline B)=60$.", 0, r"$60-25=35$."), (r"Có 55 hộ dùng đúng một dịch vụ.", 1, r"$35+20=55$.")),
  F(r"Một hộp có 5 quả bóng trắng và 3 quả bóng đen. Xét các cách lấy bóng.", (r"Lấy lần lượt hai quả có trả lại: “Lần 1 trắng” và “Lần 2 trắng” độc lập.", 1, r"Hộp trở về như cũ."), (r"Lấy lần lượt hai quả không trả lại: hai biến cố trên độc lập.", 0, r"Xác suất lần 2 là $\dfrac47$ hoặc $\dfrac57$."), (r"Lấy không trả lại, lần 1 trắng thì xác suất lần 2 đen là $\dfrac37$.", 1, r"Còn 7 quả, trong đó 3 đen."), (r"Lấy có trả lại, lần 1 trắng thì xác suất lần 2 đen là $\dfrac37$.", 0, r"Bằng $\dfrac38$.")),
 ], sa=[
  S(r"Trong 50 học sinh, 28 bạn biết bơi, 30 bạn biết đi xe đạp, 4 bạn không biết cả hai. Có bao nhiêu bạn biết cả hai?", 12, r"$28+30-(50-4)=12$."),
  S(r"Rút một thẻ từ các thẻ đánh số 1 đến 100. Có bao nhiêu kết quả thuận lợi cho biến cố “Số chia hết cho 3 hoặc cho 4”?", 50, r"$33+25-8=50$."),
  S(r"Gieo hai con xúc xắc. $A$: “Tích số chấm là số lẻ”, $B$: “Tổng số chấm lớn hơn 8”. Tính $n(AB)$.", 1, r"Cả hai mặt lẻ và tổng lớn hơn 8: chỉ có $(5;5)$."),
 ], es=[
  E(r"Hai bạn An và Bình chơi cờ với nhau ba ván, không có ván hòa. Gọi $A_i$: “An thắng ván thứ $i$”.<br>a) Viết biến cố “An thắng cả ba ván”.<br>b) Viết biến cố “Bình thắng ít nhất một ván”.<br>c) Viết biến cố “An thắng đúng hai ván”.", r"a) $A_1A_2A_3$.<br>b) $\overline{A_1}\cup\overline{A_2}\cup\overline{A_3}$.<br>c) $A_1A_2\overline{A_3}\cup A_1\overline{A_2}A_3\cup\overline{A_1}A_2A_3$."),
  E(r"Gieo một con xúc xắc cân đối hai lần. $A$: “Lần đầu ra số chẵn”, $B$: “Tổng hai lần là số chẵn”. Hai biến cố có độc lập không? Giải thích.", r"Nếu $A$ xảy ra (lần đầu chẵn) thì $B$ xảy ra khi lần hai chẵn, xác suất $\dfrac12$. Nếu $A$ không xảy ra (lần đầu lẻ) thì $B$ xảy ra khi lần hai lẻ, xác suất cũng là $\dfrac12$.<br>Xác suất của $B$ không phụ thuộc $A$ nên hai biến cố độc lập."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
  C(r"Một mạch điện có hai bóng đèn mắc song song, mỗi bóng hỏng thì bóng kia vẫn sáng. $A$: “Bóng 1 sáng”, $B$: “Bóng 2 sáng”. Biến cố “Mạch có ánh sáng” là", r"$A\cup B$", ["$AB$", r"$\overline A\cup\overline B$", r"$A\overline B$"], r"Chỉ cần ít nhất một bóng sáng."),
  C(r"Hai công tắc mắc nối tiếp trong mạch có một bóng đèn. $A$: “Công tắc 1 đóng”, $B$: “Công tắc 2 đóng”. Biến cố “Đèn không sáng” là (bỏ qua hỏng hóc)", r"$\overline A\cup\overline B$", [r"$\overline A\,\overline B$", "$AB$", r"$A\cup B$"], r"Đèn sáng khi cả hai cùng đóng, tức là $AB$. Biến cố đối là $\overline A\cup\overline B$."),
  C(r"Trong 120 khách du lịch, 80 người nói được tiếng Anh, 50 người nói được tiếng Pháp, 15 người không nói được tiếng nào trong hai tiếng. Số người nói được đúng một trong hai tiếng là", "$80$", ["$25$", "$105$", "$55$"], r"Cả hai: $80+50-105=25$. Đúng một: $105-25=80$."),
 ], tf=[
  F(r"Một xe máy qua hai ngã tư có đèn giao thông hoạt động riêng biệt. $A$: “Gặp đèn đỏ ở ngã tư 1”, $B$: “Gặp đèn đỏ ở ngã tư 2”.", (r"$A$ và $B$ là hai biến cố độc lập.", 1, r"Hai đèn hoạt động riêng biệt."), (r"$A\cup B$: “Gặp đèn đỏ ở cả hai ngã tư”.", 0, r"Gặp đèn đỏ ở ít nhất một ngã tư."), (r"$\overline A\,\overline B$: “Không gặp đèn đỏ nào”.", 1, r"Cả hai lần không gặp đèn đỏ."), (r"$\overline A$ và $B$ độc lập.", 1, r"Vì $A$ và $B$ độc lập.")),
 ], sa=[
  S(r"Chọn ngẫu nhiên một số tự nhiên có hai chữ số. Có bao nhiêu kết quả thuận lợi cho biến cố “Số đó chia hết cho 5 hoặc có chữ số hàng chục bằng 5”?", 26, r"Chia hết cho 5: 18 số; hàng chục bằng 5: 10 số; chung: $50;55$. $18+10-2=26$."),
  S(r"Lớp 11A có 42 học sinh: 25 bạn thích phở, 20 bạn thích bún, số bạn thích cả hai bằng 2 lần số bạn không thích món nào. Có bao nhiêu bạn thích cả hai món?", 6, r"Gọi $x$ là số không thích món nào: $25+20-2x=42-x\iff x=3$. Thích cả hai: 6."),
 ], es=[
  E(r"Một hệ thống báo cháy gồm hai cảm biến đặt ở hai phòng hoạt động độc lập. Chuông kêu khi ít nhất một cảm biến phát hiện khói. Gọi $A$, $B$ là biến cố cảm biến 1, cảm biến 2 phát hiện khói.<br>a) Viết biến cố “Chuông kêu” và “Chuông không kêu”.<br>b) Nếu chỉnh để chuông chỉ kêu khi cả hai cảm biến phát hiện khói thì hai biến cố trên thay đổi thế nào? Cách nào an toàn hơn?", r"a) Chuông kêu: $A\cup B$. Chuông không kêu: $\overline A\,\overline B$.<br>b) Chuông kêu: $AB$. Chuông không kêu: $\overline A\cup\overline B$.<br>Cách a) an toàn hơn vì $AB$ xảy ra thì $A\cup B$ chắc chắn xảy ra, chuông kêu trong nhiều trường hợp hơn."),
  E(r"Chọn ngẫu nhiên một gia đình có hai con. Giả sử mỗi con là trai hay gái với khả năng như nhau. $A$: “Con đầu là con trai”, $B$: “Hai con cùng giới tính”.<br>a) Viết không gian mẫu, $A$, $B$, $AB$.<br>b) $A$ và $B$ có độc lập không?", r"a) $\Omega=\{TT;TG;GT;GG\}$, $A=\{TT;TG\}$, $B=\{TT;GG\}$, $AB=\{TT\}$.<br>b) Con đầu là trai thì $B$ xảy ra khi con thứ hai là trai, xác suất $\dfrac12$. Con đầu là gái thì $B$ xảy ra khi con thứ hai là gái, xác suất $\dfrac12$. Vậy $A$ và $B$ độc lập."),
 ]),
]
