# Toan 11 (KNTT, tap 2) - Bai 30. Cong thuc nhan xac suat cho hai bien co doc lap: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai30"
PHIEU = [
 chon("ct", "Hoạt động 1. Công thức nhân xác suất", r"Gieo một đồng xu và một con xúc xắc cân đối. $A$: “Đồng xu sấp”, $B$: “Xúc xắc ra mặt 6 chấm”.", r"""
  a) Không gian mẫu có [[12|8|6]] kết quả. $P(A)=$ [[1/2|1/6|1/12]], $P(B)=$ [[1/6|1/2|1/12]].
  b) $AB$ có [[1|2|6]] kết quả thuận lợi nên $P(AB)=$ [[1/12|2/3|1/6]].
  c) So sánh: $P(AB)$ [[bằng|lớn hơn|nhỏ hơn]] $P(A)\cdot P(B)$. Công thức này đúng khi $A$ và $B$ [[độc lập|xung khắc|đối nhau]].""", phan=I),
 chon("ap", "Hoạt động 2. Áp dụng công thức", r"Hai xạ thủ bắn độc lập vào một mục tiêu. Xác suất bắn trúng của người thứ nhất là 0,8, của người thứ hai là 0,7.", r"""
  a) Xác suất cả hai bắn trúng là $0,8\cdot0,7=$ [[0,56|1,5|0,06]].
  b) Xác suất cả hai bắn trượt là [[0,2 · 0,3 = 0,06|1 − 0,56 = 0,44|0,2 + 0,3 = 0,5]].
  c) Xác suất có ít nhất một người bắn trúng là [[1 − 0,06 = 0,94|1 − 0,56 = 0,44|0,8 + 0,7 = 1,5]].
  d) Xác suất có đúng một người bắn trúng là $0,8\cdot0,3+0,2\cdot0,7=$ [[0,38|0,62|0,94]].""", ghi="Với câu hỏi “ít nhất một”, thường tính biến cố đối sẽ nhanh hơn."),
 chon("kt", "Hoạt động 3. Kiểm tra hai biến cố có độc lập không", r"Nếu $P(AB)\ne P(A)\cdot P(B)$ thì $A$ và $B$ không độc lập. Rút một thẻ từ 12 thẻ đánh số 1 đến 12. $A$: “Số chẵn”, $B$: “Số chia hết cho 3”, $C$: “Số lớn hơn 8”.", r"""
  a) $P(A)=$ [[1/2|1/3|1/6]], $P(B)=$ [[1/3|1/2|1/4]], $P(AB)=$ [[1/6|1/3|1/12]]. Ta thấy $P(AB)$ [[=|≠]] $P(A)P(B)$.
  b) $P(C)=$ [[1/3|1/4|1/2]], $BC=\{9;12\}$ nên $P(BC)=$ [[1/6|1/9|1/3]], còn $P(B)P(C)=$ [[1/9|1/6|1/3]]. Vậy $B$ và $C$ [[không độc lập|độc lập]]."""),
 viet("b1", "Bài 1. Hai hộp bi", r"Hộp I có 3 bi đỏ, 5 bi xanh. Hộp II có 4 bi đỏ, 6 bi xanh. Lấy ngẫu nhiên mỗi hộp một bi. Tính xác suất để:<br>a) cả hai bi màu đỏ; &nbsp; b) hai bi cùng màu; &nbsp; c) có ít nhất một bi xanh.",
      r"a) $\dfrac38\cdot\dfrac4{10}=\dfrac3{20}$.<br>b) $\dfrac3{20}+\dfrac58\cdot\dfrac6{10}=\dfrac3{20}+\dfrac38=\dfrac{21}{40}$.<br>c) $1-\dfrac3{20}=\dfrac{17}{20}$.", phan=II),
 viet("b2", "Bài 2. Sơ đồ hình cây", r"Xác suất để bạn Mai làm đúng câu 1 là 0,9, làm đúng câu 2 là 0,6, hai câu độc lập. Em vẽ sơ đồ hình cây ra giấy rồi tính xác suất Mai làm đúng đúng một câu.",
      r"Sơ đồ có 4 nhánh: đúng, đúng: $0,54$; đúng, sai: $0,36$; sai, đúng: $0,06$; sai, sai: $0,04$.<br>Xác suất đúng một câu: $0,36+0,06=0,42$."),
 viet("vd", "Bài 3. Hai máy bơm", r"Một khu vườn có hai máy bơm hoạt động độc lập. Xác suất hỏng trong mùa khô của mỗi máy lần lượt là 0,1 và 0,15.<br>a) Tính xác suất cả hai máy cùng hỏng.<br>b) Vườn vẫn đủ nước nếu có ít nhất một máy chạy tốt. Tính xác suất vườn đủ nước.",
      r"a) $0,1\cdot0,15=0,015$.<br>b) $1-0,015=0,985$.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Nếu $A$ và $B$ độc lập thì $P(AB)$ bằng", r"$P(A)\cdot P(B)$", [r"$P(A)+P(B)$", r"$P(A)+P(B)-P(A\cup B)+1$", "$0$"], r"Công thức nhân xác suất."),
  C(r"Cho $A$, $B$ độc lập, $P(A)=0,4$, $P(B)=0,5$. $P(AB)$ bằng", "$0,2$", ["$0,9$", "$0,1$", "$0,7$"], r"$0,4\cdot0,5$."),
  C(r"Cho $A$, $B$ độc lập, $P(A)=0,4$, $P(B)=0,5$. $P(A\cup B)$ bằng", "$0,7$", ["$0,9$", "$0,2$", "$0,3$"], r"$0,4+0,5-0,2$."),
  C(r"Cho $A$, $B$ độc lập, $P(A)=0,3$, $P(B)=0,6$. $P(\overline AB)$ bằng", "$0,42$", ["$0,18$", "$0,28$", "$0,12$"], r"$0,7\cdot0,6$."),
  C(r"Cho $A$, $B$ độc lập, $P(A)=0,5$, $P(AB)=0,2$. $P(B)$ bằng", "$0,4$", ["$0,1$", "$0,7$", "$0,3$"], r"$0,2:0,5$."),
  C(r"Gieo một đồng xu cân đối hai lần. Xác suất cả hai lần sấp là", r"$\dfrac14$", [r"$\dfrac12$", r"$\dfrac13$", "$1$"], r"$\dfrac12\cdot\dfrac12$."),
  C(r"Gieo hai con xúc xắc cân đối. Xác suất cả hai con ra mặt 6 chấm là", r"$\dfrac1{36}$", [r"$\dfrac16$", r"$\dfrac13$", r"$\dfrac1{12}$"], r"$\dfrac16\cdot\dfrac16$."),
  C(r"Cho $P(A)=0,3$, $P(B)=0,4$, $P(AB)=0,1$. Khẳng định nào đúng?", "$A$ và $B$ không độc lập", ["$A$ và $B$ độc lập", "$A$ và $B$ xung khắc", r"$P(A\cup B)=0,7$"], r"$0,3\cdot0,4=0,12\ne0,1$."),
  C(r"Hai người ném bóng vào rổ độc lập, xác suất trúng lần lượt là 0,6 và 0,5. Xác suất cả hai ném trượt là", "$0,2$", ["$0,3$", "$0,8$", "$0,7$"], r"$0,4\cdot0,5$."),
  C(r"Hai người ném bóng vào rổ độc lập, xác suất trúng lần lượt là 0,6 và 0,5. Xác suất có ít nhất một người ném trúng là", "$0,8$", ["$0,3$", "$1,1$", "$0,5$"], r"$1-0,2$."),
  C(r"Một bài kiểm tra có 2 câu, mỗi câu 4 phương án, chỉ một phương án đúng. Chọn ngẫu nhiên cả hai câu, xác suất đúng cả hai là", r"$\dfrac1{16}$", [r"$\dfrac12$", r"$\dfrac14$", r"$\dfrac18$"], r"$\dfrac14\cdot\dfrac14$."),
  C(r"Nếu $A$ và $B$ độc lập, $P(A)>0$, $P(B)>0$ thì", "$A$ và $B$ không xung khắc", ["$A$ và $B$ xung khắc", r"$P(A\cup B)=P(A)+P(B)$", "$A$ và $B$ đối nhau"], r"$P(AB)=P(A)P(B)>0$."),
 ], tf=[
  F(r"Cho $A$, $B$ độc lập với $P(A)=0,7$; $P(B)=0,2$.", (r"$P(AB)=0,14$.", 1, r"$0,7\cdot0,2$."), (r"$P(A\overline B)=0,56$.", 1, r"$0,7\cdot0,8$."), (r"$P(\overline A\,\overline B)=0,24$.", 1, r"$0,3\cdot0,8$."), (r"$P(A\cup B)=0,9$.", 0, r"$0,7+0,2-0,14=0,76$.")),
  F(r"Một hộp có 4 bi đỏ và 6 bi xanh. Lấy lần lượt hai bi, <b>có trả lại</b>.", (r"Xác suất lần đầu lấy bi đỏ là 0,4.", 1, r"$\dfrac4{10}$."), (r"Xác suất cả hai lần lấy bi đỏ là 0,16.", 1, r"$0,4^2$."), (r"Xác suất lấy được hai bi khác màu là 0,24.", 0, r"$2\cdot0,4\cdot0,6=0,48$."), (r"Xác suất có ít nhất một lần lấy bi đỏ là 0,64.", 1, r"$1-0,6^2$.")),
 ], sa=[
  S(r"Hai bạn giải bài độc lập, xác suất giải được lần lượt là 0,8 và 0,9. Tính xác suất cả hai giải được.", 0.72, r"$0,8\cdot0,9$."),
  S(r"Cho $A$, $B$ độc lập, $P(A)=0,25$, $P(B)=0,4$. Tính $P(A\cup B)$.", 0.55, r"$0,25+0,4-0,1$."),
  S(r"Cho $A$, $B$ độc lập, $P(A)=0,6$, $P(A\cup B)=0,8$. Tính $P(B)$.", 0.5, r"$0,6+x-0,6x=0,8\iff x=0,5$."),
 ], es=[
  E(r"Xác suất có mưa ở thành phố A vào ngày mai là 0,3, ở thành phố B là 0,6, hai biến cố độc lập. Tính xác suất ngày mai: a) cả hai nơi có mưa; b) không nơi nào mưa; c) đúng một nơi có mưa.", r"a) $0,3\cdot0,6=0,18$.<br>b) $0,7\cdot0,4=0,28$.<br>c) $1-0,18-0,28=0,54$."),
  E(r"Gieo hai con xúc xắc cân đối. $A$: “Con thứ nhất ra số chẵn”, $B$: “Con thứ hai ra số lớn hơn 4”. Tính $P(AB)$ và $P(A\cup B)$.", r"$P(A)=\dfrac12$, $P(B)=\dfrac13$, hai biến cố độc lập.<br>$P(AB)=\dfrac16$; $P(A\cup B)=\dfrac12+\dfrac13-\dfrac16=\dfrac23$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Ba người bắn độc lập, xác suất trúng đều là 0,5. Xác suất có ít nhất một người trúng là", "$0,875$", ["$0,125$", "$0,5$", "$0,75$"], r"$1-0,5^3$."),
  C(r"Một người bắn 3 phát độc lập, xác suất trúng mỗi phát là 0,8. Xác suất trúng đúng 2 phát là", "$0,384$", ["$0,128$", "$0,64$", "$0,512$"], r"$3\cdot0,8^2\cdot0,2$."),
  C(r"Hộp I có 2 bi đỏ, 3 bi xanh; hộp II có 3 bi đỏ, 2 bi xanh. Lấy mỗi hộp một bi. Xác suất hai bi khác màu là", r"$\dfrac{13}{25}$", [r"$\dfrac{12}{25}$", r"$\dfrac6{25}$", r"$\dfrac9{25}$"], r"$\dfrac25\cdot\dfrac25+\dfrac35\cdot\dfrac35=\dfrac{13}{25}$."),
  C(r"Cho $A$, $B$ độc lập, $P(\overline A\,\overline B)=0,12$, $P(A)=0,7$. $P(B)$ bằng", "$0,6$", ["$0,4$", "$0,88$", "$0,5$"], r"$0,3\cdot P(\overline B)=0,12$ nên $P(\overline B)=0,4$."),
  C(r"Cho $A$, $B$ độc lập, $P(A\cup B)=\dfrac23$, $P(A)=\dfrac13$. $P(B)$ bằng", r"$\dfrac12$", [r"$\dfrac13$", r"$\dfrac29$", r"$\dfrac14$"], r"$\dfrac13+x-\dfrac x3=\dfrac23\iff x=\dfrac12$."),
  C(r"Tỉ lệ nảy mầm của hạt giống là 90%. Gieo 2 hạt độc lập. Xác suất có đúng một hạt nảy mầm là", "$0,18$", ["$0,09$", "$0,81$", "$0,99$"], r"$2\cdot0,9\cdot0,1$."),
  C(r"Gieo một con xúc xắc cân đối 3 lần. Xác suất không lần nào ra mặt 6 là", r"$\dfrac{125}{216}$", [r"$\dfrac{91}{216}$", r"$\dfrac1{216}$", r"$\dfrac52$"], r"$\left(\dfrac56\right)^3$."),
  C(r"Một mạch có hai linh kiện mắc nối tiếp, mạch chạy khi cả hai tốt. Xác suất hỏng lần lượt là 0,1 và 0,2, độc lập. Xác suất mạch chạy là", "$0,72$", ["$0,98$", "$0,02$", "$0,7$"], r"$0,9\cdot0,8$."),
 ], tf=[
  F(r"Hai đội A, B đá loạt penalty. Xác suất sút vào của cầu thủ đội A là 0,8, đội B là 0,75, các lượt độc lập. Mỗi đội sút 1 lượt.", (r"Xác suất cả hai cùng sút vào là 0,6.", 1, r"$0,8\cdot0,75$."), (r"Xác suất cả hai cùng sút trượt là 0,05.", 1, r"$0,2\cdot0,25$."), (r"Xác suất đội A dẫn sau lượt này là 0,2.", 1, r"A vào, B trượt: $0,8\cdot0,25$."), (r"Xác suất hai đội hòa sau lượt này là 0,6.", 0, r"$0,6+0,05=0,65$.")),
  F(r"Chọn ngẫu nhiên một học sinh từ lớp có 20 nam, 20 nữ. Trong đó 8 nam và 8 nữ bị cận. $A$: “Là nam”, $B$: “Bị cận”.", (r"$P(A)=0,5$.", 1, r"$\dfrac{20}{40}$."), (r"$P(B)=0,4$.", 1, r"$\dfrac{16}{40}$."), (r"$P(AB)=P(A)P(B)$.", 1, r"$\dfrac8{40}=0,2=0,5\cdot0,4$."), (r"$A$ và $B$ xung khắc.", 0, r"Có 8 nam bị cận.")),
 ], sa=[
  S(r"Xác suất hỏng của động cơ 1 và động cơ 2 trên một máy bay lần lượt là 0,002 và 0,003, độc lập. Xác suất cả hai hỏng là $a\cdot10^{-6}$. Tìm $a$.", 6, r"$0,002\cdot0,003=6\cdot10^{-6}$."),
  S(r"Một học sinh chọn ngẫu nhiên đáp án 3 câu trắc nghiệm, mỗi câu 4 phương án. Xác suất đúng ít nhất một câu là bao nhiêu (làm tròn đến hàng phần trăm)?", 0.58, r"$1-0,75^3=0,578125$."),
  S(r"Hai xạ thủ bắn độc lập, người thứ nhất trúng với xác suất 0,7. Xác suất có ít nhất một người trúng là 0,94. Xác suất trúng của người thứ hai là bao nhiêu?", 0.8, r"$0,3(1-x)=0,06\iff x=0,8$."),
 ], es=[
  E(r"Một bạn bắt hai chuyến xe buýt. Xác suất chuyến thứ nhất đúng giờ là 0,9, chuyến thứ hai đúng giờ là 0,8, độc lập. Tính xác suất: a) cả hai chuyến đúng giờ; b) có ít nhất một chuyến trễ; c) chỉ chuyến thứ hai trễ.", r"a) $0,72$.<br>b) $1-0,72=0,28$.<br>c) $0,9\cdot0,2=0,18$."),
  E(r"Cho $A$, $B$ độc lập. Chứng minh $P(A\cup B)=1-P(\overline A)\cdot P(\overline B)$.", r"Biến cố đối của $A\cup B$ là $\overline A\,\overline B$. Vì $A$, $B$ độc lập nên $\overline A$, $\overline B$ độc lập, $P(\overline A\,\overline B)=P(\overline A)P(\overline B)$.<br>Vậy $P(A\cup B)=1-P(\overline A)P(\overline B)$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Một người bắn liên tiếp đến khi trúng thì dừng, xác suất trúng mỗi phát là 0,6, độc lập. Xác suất người đó dừng ở phát thứ ba là", "$0,096$", ["$0,216$", "$0,144$", "$0,064$"], r"Trượt, trượt, trúng: $0,4\cdot0,4\cdot0,6$."),
  C(r"Một hệ thống có 3 máy chủ dự phòng hoạt động độc lập, mỗi máy hỏng với xác suất 0,05. Hệ thống ngừng khi cả ba hỏng. Xác suất hệ thống hoạt động là", "$0,999875$", ["$0,857375$", "$0,95$", "$0,000125$"], r"$1-0,05^3$."),
  C(r"An và Bình thi đấu, mỗi ván An thắng với xác suất 0,6, không hòa, các ván độc lập. Ai thắng 2 ván trước thì thắng chung cuộc. Xác suất An thắng chung cuộc là", "$0,648$", ["$0,36$", "$0,6$", "$0,216$"], r"$0,6^2+2\cdot0,6^2\cdot0,4=0,36+0,288$."),
 ], tf=[
  F(r"Bệnh mù màu do gen lặn trên nhiễm sắc thể X. Trong một cộng đồng, 8% nam và 0,64% nữ bị mù màu. Chọn ngẫu nhiên độc lập một nam và một nữ.", (r"Xác suất cả hai bị mù màu là 0,000512.", 1, r"$0,08\cdot0,0064$."), (r"Xác suất người nam không bị mù màu là 0,92.", 1, r"$1-0,08$."), (r"Xác suất không ai bị mù màu khoảng 0,914.", 1, r"$0,92\cdot0,9936=0,914112$."), (r"Xác suất có đúng một người bị mù màu là 0,0864.", 0, r"$0,08\cdot0,9936+0,92\cdot0,0064=0,085376$.")),
 ], sa=[
  S(r"Xác suất một cầu thủ sút phạt đền thành công là 0,8. Sút 4 quả độc lập, xác suất thành công ít nhất 3 quả là bao nhiêu (làm tròn đến hàng phần trăm)?", 0.82, r"$4\cdot0,8^3\cdot0,2+0,8^4=0,4096+0,4096=0,8192$."),
  S(r"Gieo 3 hạt giống độc lập, xác suất nảy mầm của mỗi hạt là 0,9. Vẽ sơ đồ hình cây ra giấy rồi tính xác suất có ít nhất 2 hạt nảy mầm (làm tròn đến hàng phần trăm).", 0.97, r"Sơ đồ có 8 nhánh: một nhánh cả 3 hạt nảy mầm ($0,9^3=0,729$), ba nhánh có đúng 2 hạt nảy mầm (mỗi nhánh $0,9^2\cdot0,1=0,081$). Tổng: $0,729+3\cdot0,081=0,972$."),
 ], es=[
  E(r"Trong một trò chơi, người chơi vượt qua ba cửa độc lập với xác suất lần lượt 0,9; 0,7; 0,5. Muốn nhận quà phải qua cả ba cửa; qua đúng hai cửa được một phiếu khuyến khích.<br>a) Tính xác suất nhận quà.<br>b) Tính xác suất nhận phiếu khuyến khích.", r"a) $0,9\cdot0,7\cdot0,5=0,315$.<br>b) $0,1\cdot0,7\cdot0,5+0,9\cdot0,3\cdot0,5+0,9\cdot0,7\cdot0,5=0,035+0,135+0,315=0,485$."),
  E(r"Một nhà máy dùng hai hệ thống kiểm tra độc lập để phát hiện sản phẩm lỗi. Hệ thống 1 phát hiện được 95% sản phẩm lỗi, hệ thống 2 phát hiện được 90%.<br>a) Tính xác suất một sản phẩm lỗi lọt qua cả hai hệ thống.<br>b) Trong 2000 sản phẩm lỗi, trung bình có bao nhiêu sản phẩm lọt ra ngoài?", r"a) $0,05\cdot0,1=0,005$.<br>b) $2000\cdot0,005=10$ (sản phẩm)."),
  E(r"Hai bạn hẹn nhau thi đấu bóng bàn, người thắng trước 3 ván là thắng chung cuộc. Mỗi ván Hùng thắng với xác suất 0,5, các ván độc lập. Hiện Hùng đang dẫn 2 ván thắng, 1 ván thua. Tính xác suất Hùng thắng chung cuộc.", r"Hùng thua chung cuộc khi thua cả hai ván tiếp theo: $0,5^2=0,25$.<br>Xác suất Hùng thắng là $1-0,25=0,75$."),
 ]),
]
