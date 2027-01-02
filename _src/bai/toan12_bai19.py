# Toan 12 (KNTT, tap 2) - Bai 19. Cong thuc xac suat toan phan va cong thuc Bayes
from soan12 import *
from hinh import _svg, _ln
KEY = "toan12-bai19"
def cay(pB, pA, pA0, n=("B", "B̅", "A", "A̅")):
    """So do hinh cay: goc -> B, khong B -> A, khong A"""
    t = lambda x, y, s, a="middle": f'<text x="{x}" y="{y}" text-anchor="{a}">{s}</text>'
    b = _ln((24, 120), (150, 60)) + _ln((24, 120), (150, 180)) + _ln((180, 55), (310, 25)) + _ln((180, 60), (310, 90)) + _ln((180, 178), (310, 150)) + _ln((180, 183), (310, 213))
    b += t(80, 76, pB[0], "end") + t(80, 172, pB[1], "end") + t(245, 30, pA[0], "end") + t(245, 96, pA[1], "end") + t(245, 154, pA0[0], "end") + t(245, 218, pA0[1], "end")
    return _svg(360, 240, b + t(165, 64, n[0]) + t(165, 187, n[1]) + t(326, 30, n[2]) + t(326, 96, n[3]) + t(326, 154, n[2]) + t(326, 218, n[3]))
CAY1 = cay(("0,6", "0,4"), ("0,02", "0,98"), ("0,05", "0,95"))
CAY2 = cay(("0,3", "0,7"), ("0,9", "0,1"), ("0,2", "0,8"))
PHIEU = [
 chon("tp", "Hoạt động 1. Công thức xác suất toàn phần", r"Một kho hàng có $60\%$ sản phẩm của nhà máy I và $40\%$ sản phẩm của nhà máy II. Tỉ lệ phế phẩm của hai nhà máy lần lượt là $2\%$ và $5\%$. Lấy ngẫu nhiên một sản phẩm. Gọi $B$: “Sản phẩm của nhà máy I”, $A$: “Sản phẩm là phế phẩm”." + CAY1,
  r"""a) $P(B)=$ [[0,6|0,4|0,02]], $P(\overline B)=$ [[0,4|0,6|0,05]]
b) $P(A\mid B)=$ [[0,02|0,05|0,6]], $P(A\mid\overline B)=$ [[0,05|0,02|0,4]]
c) Nhân dọc theo nhánh: $P(AB)=$ [[0,012|0,62|0,02]], $P(A\overline B)=$ [[0,02|0,012|0,45]]
d) Cộng hai nhánh: $P(A)=$ [[0,032|0,07|0,035]]""",
  r"Ghi nhớ: $P(A)=P(B)\cdot P(A\mid B)+P(\overline B)\cdot P(A\mid\overline B)$. Trên sơ đồ hình cây: nhân dọc nhánh, cộng các nhánh dẫn đến $A$.", P1),
 chon("by", "Hoạt động 2. Công thức Bayes", r"Vẫn kho hàng trên. Lấy được một phế phẩm, hỏi khả năng nó là của nhà máy I là bao nhiêu?",
  r"""a) Xác suất cần tìm là [[P(B∣A)|P(A∣B)|P(AB)]]
b) Tử số là $P(B)\cdot P(A\mid B)=$ [[0,012|0,02|0,032]]
c) Mẫu số là $P(A)=$ [[0,032|0,012|0,6]]
d) Kết quả là [[0,375|0,625|0,6]]
e) Khả năng phế phẩm đó của nhà máy II [[lớn hơn|nhỏ hơn|bằng]] của nhà máy I, dù nhà máy II có ít sản phẩm hơn.""",
  r"Ghi nhớ: $P(B\mid A)=\dfrac{P(B)\cdot P(A\mid B)}{P(B)\cdot P(A\mid B)+P(\overline B)\cdot P(A\mid\overline B)}$."),
 chon("cn", "Hoạt động 3. Chọn công thức nào?", r"Chọn công thức phù hợp cho mỗi câu hỏi.",
  r"""a) Biết xác suất mưa và xác suất kẹt xe khi mưa, khi không mưa. Tính xác suất kẹt xe: [[xác suất toàn phần|Bayes|nhân xác suất]]
b) Hôm nay kẹt xe, tính xác suất trời mưa: [[Bayes|xác suất toàn phần|nhân xác suất]]
c) Tính xác suất trời mưa và kẹt xe: [[nhân xác suất|Bayes|xác suất toàn phần]]""",
  r"Mẹo: hỏi về <b>kết quả</b> thì dùng xác suất toàn phần; biết kết quả, hỏi ngược lại <b>nguyên nhân</b> thì dùng Bayes."),
 viet("b1", "Bài 1. Đi học muộn", r"Xác suất trời mưa vào buổi sáng là $0{,}3$. Nếu mưa, xác suất bạn Nam đi học muộn là $0{,}2$; nếu không mưa, xác suất đó là $0{,}05$.<br>a) Tính xác suất Nam đi học muộn.<br>b) Hôm nay Nam đi học muộn. Tính xác suất trời mưa (làm tròn đến hàng phần trăm).",
  r"Gọi $B$: “Trời mưa”, $A$: “Nam đi học muộn”.<br>a) $P(A)=0{,}3\cdot0{,}2+0{,}7\cdot0{,}05=0{,}095$.<br>b) $P(B\mid A)=\dfrac{0{,}06}{0{,}095}\approx0{,}63$.", P2),
 viet("b2", "Bài 2. Hai hộp bi", r"Hộp I có $3$ bi đỏ, $2$ bi xanh. Hộp II có $2$ bi đỏ, $6$ bi xanh. Gieo một con xúc xắc: nếu ra $1$ hoặc $2$ chấm thì lấy một viên từ hộp I, ngược lại lấy từ hộp II.<br>a) Tính xác suất lấy được bi đỏ.<br>b) Biết đã lấy được bi đỏ, tính xác suất viên bi đó từ hộp I.",
  r"a) $P(I)=\dfrac13$, $P(II)=\dfrac23$: $P(\text{đỏ})=\dfrac13\cdot\dfrac35+\dfrac23\cdot\dfrac14=\dfrac15+\dfrac16=\dfrac{11}{30}$.<br>b) $\dfrac{1/5}{11/30}=\dfrac{6}{11}$."),
 viet("vd", "Bài 3. Xét nghiệm dương tính có chắc là bệnh?", r"Một bệnh có tỉ lệ mắc là $0{,}5\%$ dân số. Xét nghiệm cho kết quả dương tính với $98\%$ người bệnh và với $3\%$ người không bệnh. Một người có kết quả dương tính.<br>a) Tính xác suất người đó thực sự mắc bệnh (làm tròn đến hàng phần trăm).<br>b) Em giải thích vì sao kết quả nhỏ dù xét nghiệm khá tốt. Bác sĩ nên làm gì tiếp theo?",
  r"a) $P(+)=0{,}005\cdot0{,}98+0{,}995\cdot0{,}03=0{,}0049+0{,}02985=0{,}03475$.<br>$P(\text{bệnh}\mid+)=\dfrac{0{,}0049}{0{,}03475}\approx0{,}14$.<br>b) Bệnh rất hiếm nên số người không bệnh rất đông, $3\%$ của nhóm này nhiều hơn hẳn số người bệnh. Bác sĩ nên cho làm thêm xét nghiệm khác để khẳng định.", P3),
]
BAI_TAP = [
 bo("toan12-bai19-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Với hai biến cố $A$, $B$ thỏa mãn $0 < P(B) < 1$, công thức xác suất toàn phần là", [r"$P(A)=P(B)P(A\mid B)+P(\overline B)P(A\mid\overline B)$", r"$P(A)=P(A\mid B)+P(A\mid\overline B)$", r"$P(A)=P(B)P(A\mid\overline B)+P(\overline B)P(A\mid B)$", r"$P(A)=P(A)P(B\mid A)+P(\overline A)P(B\mid\overline A)$"], r"$P(A)=P(AB)+P(A\overline B)$ rồi dùng công thức nhân. Phương án cuối là công thức của $P(B)$."),
   C(r"Công thức Bayes với $P(A) > 0$, $P(B) > 0$ là", [r"$P(B\mid A)=\dfrac{P(B)P(A\mid B)}{P(A)}$", r"$P(B\mid A)=\dfrac{P(A)P(A\mid B)}{P(B)}$", r"$P(B\mid A)=P(B)P(A\mid B)$", r"$P(B\mid A)=\dfrac{P(A\mid B)}{P(A)}$"], r"Từ $P(AB)=P(B)P(A\mid B)=P(A)P(B\mid A)$."),
   C(r"Cho $P(B)=0{,}4$; $P(A\mid B)=0{,}5$; $P(A\mid\overline B)=0{,}2$. Giá trị $P(A)$ bằng", ["$0{,}32$", "$0{,}7$", "$0{,}2$", "$0{,}38$"], r"$0{,}4\cdot0{,}5+0{,}6\cdot0{,}2=0{,}32$.", "R(20,100)+R(12,100)"),
   C(r"Với số liệu $P(B)=0{,}4$; $P(A\mid B)=0{,}5$; $P(A\mid\overline B)=0{,}2$, giá trị $P(B\mid A)$ bằng", ["$0{,}625$", "$0{,}5$", "$0{,}375$", "$0{,}2$"], r"$\dfrac{0{,}2}{0{,}32}=0{,}625$.", "R(20,32)"),
   C(r"Cho sơ đồ hình cây như hình vẽ." + CAY2 + r"Giá trị $P(A)$ bằng", ["$0{,}41$", "$0{,}27$", "$1{,}1$", "$0{,}14$"], r"$0{,}3\cdot0{,}9+0{,}7\cdot0{,}2=0{,}41$.", "R(27,100)+R(14,100)"),
   C(r"Cũng sơ đồ hình cây đó:" + CAY2 + r"Giá trị $P(\overline A\,\overline B)$ bằng", ["$0{,}56$", "$0{,}8$", "$0{,}03$", "$0{,}59$"], r"$0{,}7\cdot0{,}8=0{,}56$.", "R(56,100)"),
   C(r"Lớp 12B có $60\%$ học sinh nữ. Có $30\%$ học sinh nữ và $40\%$ học sinh nam biết bơi. Chọn ngẫu nhiên một học sinh, xác suất bạn đó biết bơi là", ["$0{,}34$", "$0{,}35$", "$0{,}7$", "$0{,}36$"], r"$0{,}6\cdot0{,}3+0{,}4\cdot0{,}4=0{,}34$.", "R(18+16,100)"),
   C(r"Ở lớp 12B trên ($60\%$ nữ; $30\%$ nữ và $40\%$ nam biết bơi), biết bạn được chọn biết bơi, xác suất bạn đó là nữ bằng", [r"$\dfrac{9}{17}$", r"$\dfrac{8}{17}$", "$0{,}6$", "$0{,}3$"], r"$\dfrac{0{,}18}{0{,}34}=\dfrac{9}{17}$.", "R(18,34)"),
   C(r"Có hai hộp giống nhau. Hộp I có $4$ bi trắng, $1$ bi đen; hộp II có $2$ bi trắng, $3$ bi đen. Chọn ngẫu nhiên một hộp rồi lấy một viên. Xác suất lấy được bi trắng là", ["$0{,}6$", "$0{,}8$", "$0{,}4$", "$0{,}5$"], r"$\dfrac12\cdot\dfrac45+\dfrac12\cdot\dfrac25=\dfrac35$.", "R(1,2)*R(4,5)+R(1,2)*R(2,5)"),
   C(r"Cho $P(B)=0{,}5$; $P(A\mid B)=0{,}3$ và $P(A)=0{,}4$. Giá trị $P(A\mid\overline B)$ bằng", ["$0{,}5$", "$0{,}1$", "$0{,}25$", "$0{,}7$"], r"$0{,}4=0{,}15+0{,}5x\Rightarrow x=0{,}5$.", "(R(4,10)-R(15,100))/R(1,2)"),
  ],
  tf=[
   D(r"Một cửa hàng nhập $70\%$ trứng từ trại X, $30\%$ từ trại Y. Tỉ lệ trứng hỏng của X là $1\%$, của Y là $3\%$. Lấy ngẫu nhiên một quả trứng.",
     T(r"Xác suất quả trứng đó của trại Y là $0{,}3$.", True, r"Theo đề bài."),
     T(r"Xác suất quả trứng của trại X và bị hỏng là $0{,}01$.", False, r"$0{,}7\cdot0{,}01=0{,}007$. Số $0{,}01$ là xác suất có điều kiện."),
     T(r"Xác suất quả trứng bị hỏng là $0{,}016$.", True, r"$0{,}007+0{,}009=0{,}016$.", "R(7+9,1000)==R(16,1000)"),
     T(r"Biết quả trứng bị hỏng, xác suất nó của trại Y lớn hơn $0{,}5$.", True, r"$\dfrac{0{,}009}{0{,}016}=0{,}5625$.", "R(9,16)>R(1,2)")),
   D(r"Cho $P(B)=0{,}2$; $P(A\mid B)=0{,}6$; $P(A\mid\overline B)=0{,}1$.",
     T(r"$P(\overline B)=0{,}8$.", True, r"$1-0{,}2$."),
     T(r"$P(A)=0{,}7$.", False, r"$0{,}12+0{,}08=0{,}2$. Không được cộng thẳng hai xác suất có điều kiện.", "R(12+8,100)==R(7,10)"),
     T(r"$P(B\mid A)=0{,}6$.", True, r"$\dfrac{0{,}12}{0{,}2}=0{,}6$.", "R(12,20)==R(6,10)"),
     T(r"$P(\overline B\mid\overline A)=0{,}9$.", True, r"$\dfrac{0{,}8\cdot0{,}9}{0{,}8}=0{,}9$.", "R(8*9,80)==R(9,10)")),
  ],
  sa=[
   S(r"Cho $P(B)=0{,}25$; $P(A\mid B)=0{,}8$; $P(A\mid\overline B)=0{,}4$. Tính $P(A)$.", 0.5, r"$0{,}2+0{,}3=0{,}5$.", "R(1,4)*R(8,10)+R(3,4)*R(4,10)"),
   S(r"Một xưởng có hai máy. Máy 1 làm $40\%$ số sản phẩm với tỉ lệ lỗi $3\%$, máy 2 làm phần còn lại với tỉ lệ lỗi $2\%$. Lấy ngẫu nhiên một sản phẩm lỗi, tính xác suất nó do máy 1 làm.", 0.5, r"$\dfrac{0{,}012}{0{,}012+0{,}012}=0{,}5$.", "R(12,24)"),
   S(r"Một học sinh trả lời câu trắc nghiệm $4$ phương án. Xác suất em biết đáp án là $0{,}6$; nếu không biết, em chọn ngẫu nhiên. Tính xác suất em trả lời đúng.", 0.7, r"$0{,}6\cdot1+0{,}4\cdot0{,}25=0{,}7$.", "R(6,10)+R(4,10)*R(1,4)"),
  ],
  es=[
   L(r"Một trường có $55\%$ học sinh nữ. Tỉ lệ học sinh đeo kính trong số nữ là $40\%$, trong số nam là $30\%$. Chọn ngẫu nhiên một học sinh.<br>a) Tính xác suất học sinh đó đeo kính.<br>b) Biết học sinh đó đeo kính, tính xác suất đó là nữ (làm tròn đến hàng phần trăm).", r"a) $0{,}55\cdot0{,}4+0{,}45\cdot0{,}3=0{,}22+0{,}135=0{,}355$.<br>b) $\dfrac{0{,}22}{0{,}355}\approx0{,}62$.", "gan(R(220,355),0.62,0.005)"),
   L(r"Hộp I có $5$ bi xanh, $5$ bi đỏ; hộp II có $3$ bi xanh, $6$ bi đỏ. Lấy ngẫu nhiên một viên từ hộp I bỏ sang hộp II, rồi lấy ngẫu nhiên một viên từ hộp II. Tính xác suất viên lấy từ hộp II màu xanh.", r"Gọi $B$: “Viên chuyển sang màu xanh”, $P(B)=\dfrac12$.<br>Nếu $B$ xảy ra, hộp II có $4$ xanh, $6$ đỏ: $P(A\mid B)=\dfrac{4}{10}$. Ngược lại: $P(A\mid\overline B)=\dfrac{3}{10}$.<br>$P(A)=\dfrac12\cdot\dfrac{4}{10}+\dfrac12\cdot\dfrac{3}{10}=\dfrac{7}{20}$.", "R(1,2)*R(4,10)+R(1,2)*R(3,10)==R(7,20)"),
  ]),
 bo("toan12-bai19-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Một hộp có $6$ bi xanh, $4$ bi đỏ. Lấy lần lượt hai viên không hoàn lại. Xác suất viên thứ hai màu đỏ bằng", ["$0{,}4$", r"$\dfrac49$", r"$\dfrac13$", r"$\dfrac{2}{15}$"], r"$\dfrac{6}{10}\cdot\dfrac49+\dfrac{4}{10}\cdot\dfrac39=\dfrac{36}{90}=0{,}4$.", "R(6,10)*R(4,9)+R(4,10)*R(3,9)"),
   C(r"Với hộp bi trên ($6$ xanh, $4$ đỏ, lấy hai viên không hoàn lại), biết viên thứ hai màu đỏ, xác suất viên thứ nhất màu xanh bằng", [r"$\dfrac23$", r"$\dfrac35$", r"$\dfrac49$", r"$\dfrac13$"], r"$\dfrac{24/90}{36/90}=\dfrac23$.", "R(24,36)"),
   C(r"Hệ thống lọc thư rác đánh dấu đúng $95\%$ thư rác, đánh dấu nhầm $2\%$ thư thường. Biết $20\%$ thư nhận được là thư rác. Tỉ lệ thư bị đánh dấu là rác bằng", [r"$20{,}6\%$", r"$19\%$", r"$97\%$", r"$21\%$"], r"$0{,}2\cdot0{,}95+0{,}8\cdot0{,}02=0{,}19+0{,}016=0{,}206$.", "R(206,10)"),
   C(r"Với hệ thống lọc thư trên, một thư không bị đánh dấu thì xác suất đó là thư rác xấp xỉ", ["$0{,}013$", "$0{,}05$", "$0{,}01$", "$0{,}2$"], r"$\dfrac{0{,}2\cdot0{,}05}{1-0{,}206}=\dfrac{0{,}01}{0{,}794}\approx0{,}013$.", "tron(R(10,794),3)==0.013"),
   C(r"Cho $P(A)=0{,}5$; $P(A\mid B)=0{,}8$; $P(A\mid\overline B)=0{,}3$. Giá trị $P(B)$ bằng", ["$0{,}4$", "$0{,}5$", "$0{,}25$", "$0{,}6$"], r"$0{,}5=0{,}8x+0{,}3(1-x)\Rightarrow x=0{,}4$.", "solve(R(8,10)*x+R(3,10)*(1-x)-R(1,2),x)[0]"),
   C(r"Ba máy I, II, III sản xuất lần lượt $50\%$, $30\%$, $20\%$ sản phẩm, tỉ lệ lỗi lần lượt $1\%$, $2\%$, $4\%$. Tỉ lệ lỗi chung là", [r"$1{,}9\%$", r"$7\%$", r"$2{,}3\%$", r"$1{,}5\%$"], r"$0{,}5\cdot1+0{,}3\cdot2+0{,}2\cdot4=1{,}9$ (%).", "R(5+6+8,10)"),
  ],
  tf=[
   D(r"Một bệnh có tỉ lệ mắc $1\%$. Xét nghiệm cho kết quả dương tính với $90\%$ người bệnh và $5\%$ người không bệnh. Một người được chọn ngẫu nhiên đi xét nghiệm.",
     T(r"Xác suất người đó mắc bệnh và có kết quả dương tính là $0{,}009$.", True, r"$0{,}01\cdot0{,}9$."),
     T(r"Xác suất có kết quả dương tính là $0{,}0585$.", True, r"$0{,}009+0{,}99\cdot0{,}05=0{,}009+0{,}0495$.", "R(9,1000)+R(99,100)*R(5,100)==R(585,10000)"),
     T(r"Nếu kết quả dương tính thì khả năng mắc bệnh là $90\%$.", False, r"$\dfrac{0{,}009}{0{,}0585}\approx15{,}4\%$."),
     T(r"Nếu kết quả âm tính thì xác suất mắc bệnh nhỏ hơn $0{,}2\%$.", True, r"$\dfrac{0{,}001}{0{,}9415}\approx0{,}106\%$.", "R(10,9415)<R(2,1000)")),
   D(r"Có hai đồng xu: đồng thứ nhất cân đối, đồng thứ hai có xác suất ra mặt ngửa là $0{,}8$. Chọn ngẫu nhiên một đồng và gieo hai lần.",
     T(r"Nếu chọn đồng thứ nhất, xác suất cả hai lần ngửa là $0{,}25$.", True, r"$0{,}5^2$."),
     T(r"Nếu chọn đồng thứ hai, xác suất cả hai lần ngửa là $0{,}64$.", True, r"$0{,}8^2$."),
     T(r"Xác suất cả hai lần ngửa là $0{,}89$.", False, r"$\dfrac12\cdot0{,}25+\dfrac12\cdot0{,}64=0{,}445$.", "R(25+64,200)==R(89,100)"),
     T(r"Biết cả hai lần đều ngửa, xác suất đã chọn đồng thứ hai lớn hơn $0{,}7$.", True, r"$\dfrac{0{,}32}{0{,}445}\approx0{,}72$.", "R(320,445)>R(7,10)")),
  ],
  sa=[
   S(r"Một công ty bảo hiểm chia khách thành hai nhóm: nhóm an toàn ($80\%$) có xác suất gặp tai nạn trong năm là $0{,}05$; nhóm rủi ro ($20\%$) là $0{,}3$. Một khách gặp tai nạn, tính xác suất người đó thuộc nhóm rủi ro.", 0.6, r"$\dfrac{0{,}06}{0{,}04+0{,}06}=0{,}6$.", "R(6,10)"),
   S(r"Đội bóng thắng với xác suất $0{,}7$ khi có tiền đạo chính và $0{,}4$ khi không có. Tiền đạo chính ra sân $75\%$ số trận. Tính xác suất đội thắng một trận bất kì.", 0.625, r"$0{,}75\cdot0{,}7+0{,}25\cdot0{,}4=0{,}625$.", "R(75*7+25*4,1000)"),
   S(r"Hộp I có $2$ bi đỏ và $n$ bi xanh, hộp II có $3$ bi đỏ và $3$ bi xanh. Chọn ngẫu nhiên một hộp rồi lấy một viên thì xác suất được bi đỏ là $\dfrac38$. Tìm $n$.", 6, r"$\dfrac12\cdot\dfrac{2}{n+2}+\dfrac14=\dfrac38\Rightarrow\dfrac{2}{n+2}=\dfrac14\Rightarrow n=6$.", "solve(1/(n+2)+R(1,4)-R(3,8),n)[0]"),
  ],
  es=[
   L(r"Một kênh truyền tin phát tín hiệu $0$ với xác suất $0{,}6$ và tín hiệu $1$ với xác suất $0{,}4$. Do nhiễu, tín hiệu $0$ bị thu thành $1$ với xác suất $0{,}1$; tín hiệu $1$ bị thu thành $0$ với xác suất $0{,}2$.<br>a) Tính xác suất thu được tín hiệu $1$.<br>b) Biết thu được tín hiệu $1$, tính xác suất tín hiệu phát đi đúng là $1$ (làm tròn đến hàng phần trăm).", r"a) $0{,}4\cdot0{,}8+0{,}6\cdot0{,}1=0{,}32+0{,}06=0{,}38$.<br>b) $\dfrac{0{,}32}{0{,}38}\approx0{,}84$.", "gan(R(32,38),0.84,0.005)"),
   L(r"Ở một loài đậu, gene $A$ quy định hoa tím trội hoàn toàn so với gene $a$ quy định hoa trắng. Cây bố có kiểu gene $Aa$. Cây mẹ được chọn ngẫu nhiên từ một vườn có $60\%$ cây kiểu gene $Aa$ và $40\%$ cây kiểu gene $aa$. Cây con nhận ngẫu nhiên một gene từ bố và một gene từ mẹ.<br>a) Tính xác suất cây con có hoa trắng (kiểu gene $aa$).<br>b) Biết cây con có hoa trắng, tính xác suất cây mẹ có kiểu gene $aa$.", r"Gọi $B$: “Cây mẹ có kiểu gene $aa$”, $T$: “Cây con có hoa trắng”. $P(B)=0{,}4$, $P(\overline B)=0{,}6$.<br>Mẹ $aa$: cây con chắc chắn nhận $a$ từ mẹ, nhận $a$ từ bố với xác suất $\dfrac12$ nên $P(T\mid B)=0{,}5$. Mẹ $Aa$: $P(T\mid\overline B)=\dfrac12\cdot\dfrac12=0{,}25$.<br>a) $P(T)=0{,}4\cdot0{,}5+0{,}6\cdot0{,}25=0{,}35$.<br>b) $P(B\mid T)=\dfrac{0{,}2}{0{,}35}=\dfrac47$."),
   L(r"Trong một nhóm học sinh, $70\%$ có ôn bài. Xác suất đạt điểm giỏi của học sinh có ôn bài gấp $4$ lần học sinh không ôn bài. Biết tỉ lệ đạt điểm giỏi của cả nhóm là $62\%$.<br>a) Tính xác suất đạt điểm giỏi của học sinh có ôn bài.<br>b) Biết một học sinh đạt điểm giỏi, tính xác suất bạn đó có ôn bài (làm tròn đến hàng phần trăm).", r"a) Gọi $x$ là xác suất đạt giỏi khi không ôn bài: $0{,}7\cdot4x+0{,}3x=0{,}62\Leftrightarrow3{,}1x=0{,}62\Leftrightarrow x=0{,}2$. Học sinh có ôn bài: $0{,}8$.<br>b) $\dfrac{0{,}7\cdot0{,}8}{0{,}62}=\dfrac{0{,}56}{0{,}62}\approx0{,}90$.", "[R(62,310)==R(2,10), gan(R(56,62),0.9,0.005)]"),
  ]),
 bo("toan12-bai19-vd", "Bài tập vận dụng", "Nâng cao", 40,
  mc=[
   C(r"Một trò chơi truyền hình có ba cửa, sau một cửa có ô tô, hai cửa còn lại là dê. Người chơi chọn một cửa; người dẫn (biết vị trí ô tô) mở một cửa có dê trong hai cửa còn lại và cho đổi cửa. Nếu đổi cửa, xác suất trúng ô tô là", [r"$\dfrac23$", r"$\dfrac12$", r"$\dfrac13$", r"$\dfrac34$"], r"Ban đầu chọn đúng ($\dfrac13$) thì đổi sẽ trượt; ban đầu chọn sai ($\dfrac23$) thì đổi chắc chắn trúng. Xác suất: $\dfrac13\cdot0+\dfrac23\cdot1=\dfrac23$.", "R(2,3)"),
   C(r"Hộp có $10$ quả bóng bàn, trong đó $7$ quả mới. Lần đầu lấy $1$ quả để thi đấu rồi trả lại (quả mới sẽ thành quả cũ). Lần sau lấy $1$ quả. Xác suất lần sau lấy được quả mới là", ["$0{,}63$", "$0{,}7$", "$0{,}6$", "$0{,}42$"], r"$0{,}7\cdot0{,}6+0{,}3\cdot0{,}7=0{,}63$.", "R(42+21,100)"),
   C(r"Một học sinh làm câu trắc nghiệm $4$ phương án: biết đáp án với xác suất $p$, không biết thì chọn ngẫu nhiên. Nếu em trả lời đúng, xác suất em thực sự biết đáp án là $\dfrac45$. Giá trị của $p$ là", [r"$\dfrac12$", r"$\dfrac45$", r"$\dfrac35$", r"$\dfrac23$"], r"$\dfrac{p}{p+\frac{1-p}{4}}=\dfrac{4p}{3p+1}=\dfrac45\Leftrightarrow20p=12p+4\Leftrightarrow p=\dfrac12$.", "solve(4*x/(3*x+1)-R(4,5),x)[0]"),
  ],
  tf=[
   D(r"Tại một nhà máy, chuông báo cháy kêu với xác suất $0{,}99$ khi có cháy và $0{,}005$ khi không có cháy. Xác suất có cháy trong một ngày là $0{,}001$.",
     T(r"Xác suất chuông kêu trong một ngày xấp xỉ $0{,}006$.", True, r"$0{,}00099+0{,}999\cdot0{,}005=0{,}005985$.", "tron(R(99,100000)+R(999,1000)*R(5,1000),3)==0.006"),
     T(r"Khi chuông kêu, xác suất có cháy xấp xỉ $0{,}99$.", False, r"$\dfrac{0{,}00099}{0{,}005985}\approx0{,}165$."),
     T(r"Khi chuông không kêu, gần như chắc chắn không có cháy.", True, r"Xác suất có cháy khi chuông không kêu là $\dfrac{0{,}00001}{0{,}994015}\approx0{,}00001$."),
     T(r"Nếu giảm xác suất báo nhầm xuống $0{,}001$ thì khi chuông kêu, xác suất có cháy gần bằng $0{,}5$.", True, r"$\dfrac{0{,}00099}{0{,}00099+0{,}000999}\approx0{,}498$.", "gan(R(990,990+999),0.5,0.01)")),
  ],
  sa=[
   S(r"Ở một giải đấu, đội A gặp đội B với xác suất $0{,}3$, gặp đội C với xác suất $0{,}7$. Xác suất A thắng B là $0{,}5$, thắng C là $0{,}8$. Biết A đã thắng, tính xác suất đối thủ là B (làm tròn đến hàng phần trăm).", 0.21, r"$\dfrac{0{,}15}{0{,}15+0{,}56}=\dfrac{15}{71}\approx0{,}21$.", "tron(R(15,71),2)"),
   S(r"Một lô hàng có $95\%$ sản phẩm đạt chuẩn. Máy kiểm tra công nhận đạt với xác suất $0{,}98$ nếu sản phẩm đạt chuẩn và $0{,}04$ nếu không đạt. Trong số sản phẩm được máy công nhận, tỉ lệ không đạt chuẩn là bao nhiêu phần trăm (làm tròn đến hàng phần trăm)?", 0.21, r"$\dfrac{0{,}05\cdot0{,}04}{0{,}95\cdot0{,}98+0{,}002}=\dfrac{0{,}002}{0{,}933}\approx0{,}21\%$.", "tron(R(200,933),2)", "%"),
  ],
  es=[
   L(r"Một bệnh có tỉ lệ mắc $2\%$. Xét nghiệm đúng với $95\%$ người bệnh (dương tính) và $95\%$ người không bệnh (âm tính).<br>a) Một người xét nghiệm lần đầu dương tính, tính xác suất mắc bệnh.<br>b) Người đó xét nghiệm lần hai (độc lập với lần đầu) cũng dương tính. Tính xác suất mắc bệnh lúc này.<br>Làm tròn đến hàng phần trăm và nêu nhận xét.", r"a) $\dfrac{0{,}02\cdot0{,}95}{0{,}02\cdot0{,}95+0{,}98\cdot0{,}05}=\dfrac{0{,}019}{0{,}068}\approx0{,}28$.<br>b) $\dfrac{0{,}02\cdot0{,}95^2}{0{,}02\cdot0{,}95^2+0{,}98\cdot0{,}05^2}=\dfrac{0{,}01805}{0{,}0205}\approx0{,}88$.<br>Nhận xét: làm thêm một xét nghiệm độc lập giúp kết luận chắc chắn hơn nhiều.", "[gan(R(19,68),0.28,0.005), gan(0.01805/0.0205,0.88,0.005)]"),
   L(r"Có $3$ hộp: hộp I có $2$ thẻ đỏ, hộp II có $1$ thẻ đỏ và $1$ thẻ xanh, hộp III có $2$ thẻ xanh. Chọn ngẫu nhiên một hộp rồi rút một thẻ, được thẻ đỏ. Tính xác suất thẻ còn lại trong hộp đó cũng màu đỏ.", r"$P(\text{đỏ})=\dfrac13\cdot1+\dfrac13\cdot\dfrac12+\dfrac13\cdot0=\dfrac12$.<br>Thẻ còn lại đỏ khi hộp được chọn là hộp I: $P(I\mid\text{đỏ})=\dfrac{1/3}{1/2}=\dfrac23$.<br>Nhiều người đoán là $\dfrac12$, nhưng hộp I có hai thẻ đỏ nên khả năng rút được thẻ đỏ từ hộp I cao gấp đôi hộp II.", "R(1,3)/R(1,2)==R(2,3)"),
  ]),
]
