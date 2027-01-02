# Toan 10 (KNTT, tap 2) - Bai 24. Hoan vi, chinh hop va to hop: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai24"
def Cm(n, k): return r"\mathrm C_{%s}^{%s}" % (n, k)
def Am(n, k): return r"\mathrm A_{%s}^{%s}" % (n, k)
PHIEU = [
 chon("hv", "Hoạt động 1. Hoán vị", "Xếp 4 bạn An, Bình, Châu, Dũng thành một hàng dọc.",
      "<p>a) Vị trí đầu có [[4|3|1]] cách chọn, vị trí thứ hai có [[3|4|2]] cách, vị trí thứ ba có [[2|3|1]] cách, vị trí cuối có [[1|2|4]] cách.</p><p>b) Số cách xếp là $4\\cdot3\\cdot2\\cdot1=$ [[24|10|12]].</p>",
      "Ghi nhớ: một hoán vị của tập có $n$ phần tử là một cách <b>sắp xếp có thứ tự</b> cả $n$ phần tử đó. Số các hoán vị là $P_n=n!=n(n-1)\\cdots2\\cdot1$. Quy ước $0!=1$.", "I. Hình thành kiến thức"),
 chon("ch", "Hoạt động 2. Chỉnh hợp", "Lớp có 4 bạn An, Bình, Châu, Dũng. Chọn 2 bạn, một bạn làm nhóm trưởng, một bạn làm thư kí.",
      r"<p>a) Cách chọn (An nhóm trưởng, Bình thư kí) và (Bình nhóm trưởng, An thư kí) là [[hai cách khác nhau|cùng một cách]], nên thứ tự [[có|không]] quan trọng.</p><p>b) Số cách chọn là $4\cdot3=$ [[12|6|24]].</p><p>c) Theo công thức: $\mathrm A_4^2=\dfrac{4!}{(4-2)!}=$ [[12|6|8]].</p>",
      r"Ghi nhớ: số các chỉnh hợp chập $k$ của $n$ là $\mathrm A_n^k=n(n-1)\cdots(n-k+1)=\dfrac{n!}{(n-k)!}$ ($1\le k\le n$)."),
 chon("th", "Hoạt động 3. Tổ hợp", "Từ 4 bạn An, Bình, Châu, Dũng, chọn 2 bạn đi trực nhật (hai bạn làm việc như nhau).",
      r"<p>a) Chọn An, Bình và chọn Bình, An là [[cùng một cách|hai cách khác nhau]], nên thứ tự [[không|có]] quan trọng.</p><p>b) Mỗi cách chọn 2 bạn được đếm [[2|1|4]] lần trong 12 cách của Hoạt động 2, nên số cách chọn là [[6|12|24]].</p><p>c) Theo công thức: $\mathrm C_4^2=\dfrac{4!}{2!\,2!}=$ [[6|12|4]].</p>",
      r"Ghi nhớ: số các tổ hợp chập $k$ của $n$ là $\mathrm C_n^k=\dfrac{n!}{k!(n-k)!}$ ($0\le k\le n$). Ta có $\mathrm C_n^k=\mathrm C_n^{n-k}$ và $\mathrm A_n^k=k!\,\mathrm C_n^k$."),
 chon("phan", "Hoạt động 4. Phân biệt ba khái niệm", "Chọn công thức đếm phù hợp.", hang(("a) Xếp 6 quyển sách khác nhau lên kệ", "[[P₆ = 720|C₆² = 15|A₆² = 30]]"), ("b) Chọn 3 trong 10 học sinh đi dự hội nghị", "[[C₁₀³ = 120|A₁₀³ = 720|P₃ = 6]]"), ("c) Trao giải nhất, nhì, ba cho 3 trong 10 thí sinh", "[[A₁₀³ = 720|C₁₀³ = 120|P₁₀]]"), ("d) Số đoạn thẳng có hai đầu là 2 trong 7 điểm", "[[C₇² = 21|A₇² = 42|P₇]]"), ("e) Số vectơ khác vectơ-không có điểm đầu, điểm cuối trong 7 điểm", "[[A₇² = 42|C₇² = 21|P₂ = 2]]")),
      "Câu hỏi để chọn: có lấy hết các phần tử không? Đổi thứ tự có ra kết quả mới không?"),
 chon("l1", "Bài 1. Tính giá trị", "Dùng công thức hoặc máy tính cầm tay.", hang((r"a) $5!$", "[[120|25|60]]"), (r"b) $\mathrm A_6^3$", "[[120|20|216]]"), (r"c) $\mathrm C_8^3$", "[[56|336|24]]"), (r"d) $\mathrm C_{20}^{18}$", "[[190|380|360]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Chọn nhóm học sinh", "Tổ 1 có 6 nam và 5 nữ. Có bao nhiêu cách chọn 4 bạn:<br>a) tùy ý?<br>b) gồm 2 nam và 2 nữ?<br>c) có ít nhất một bạn nữ?",
      r"a) $\mathrm C_{11}^4=330$.<br>b) $\mathrm C_6^2\cdot\mathrm C_5^2=15\cdot10=150$.<br>c) Lấy tất cả trừ đi số cách chọn toàn nam: $330-\mathrm C_6^4=330-15=315$."),
 viet("l3", "Bài 3. Xếp chỗ", "Xếp 3 nam và 4 nữ thành một hàng ngang. Có bao nhiêu cách xếp nếu:<br>a) xếp tùy ý?<br>b) 3 bạn nam đứng cạnh nhau?",
      "a) $7!=5040$.<br>b) Coi 3 bạn nam là một khối, cùng 4 nữ thành 5 đối tượng: $5!$ cách; đổi chỗ trong khối: $3!$ cách. Kết quả $5!\\cdot3!=120\\cdot6=720$."),
 viet("vd", "Bài 4. Xổ số chọn số", "Người chơi chọn 6 số khác nhau từ 45 số (từ 1 đến 45), không kể thứ tự. Trúng giải đặc biệt nếu cả 6 số đều trùng với kết quả quay.<br>a) Có bao nhiêu cách chọn 6 số?<br>b) Mỗi vé (một cách chọn) giá 10 000 đồng. Muốn chắc chắn trúng thì phải bỏ ra bao nhiêu tiền? Em rút ra điều gì?",
      r"a) $\mathrm C_{45}^6=8\,145\,060$.<br>b) $8\,145\,060\cdot10\,000=81\,450\,600\,000$ đồng, hơn 81 tỉ đồng. Cơ hội trúng của một vé là 1 trên hơn 8 triệu, rất nhỏ, nên không nên coi đây là cách kiếm tiền.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai24-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Số cách xếp 5 học sinh thành một hàng dọc là", "$120$", "$25$", "$5$", "$60$", "$5!=120$."),
   C("Giá trị của $" + Am(5, 2) + "$ là", "$20$", "$10$", "$25$", "$120$", "$5\\cdot4=20$."),
   C("Giá trị của $" + Cm(7, 2) + "$ là", "$21$", "$42$", "$14$", "$49$", r"$\dfrac{7\cdot6}2=21$."),
   C(r"Công thức nào đúng?", r"$\mathrm C_n^k=\dfrac{n!}{k!(n-k)!}$", r"$\mathrm C_n^k=\dfrac{n!}{(n-k)!}$", r"$\mathrm A_n^k=\dfrac{n!}{k!}$", r"$\mathrm A_n^k=\dfrac{n!}{k!(n-k)!}$", "Chia cho $k!$ vì tổ hợp không kể thứ tự."),
   C("Số cách chọn 3 học sinh từ 9 học sinh đi trực nhật là", "$84$", "$504$", "$27$", "$729$", r"$\mathrm C_9^3=84$."),
   C("Số cách chọn lớp trưởng, lớp phó và thủ quỹ (ba bạn khác nhau) từ 9 học sinh là", "$504$", "$84$", "$27$", "$729$", r"Ba chức vụ khác nhau: $\mathrm A_9^3=9\cdot8\cdot7=504$."),
   C("Số tập con gồm 2 phần tử của tập hợp có 10 phần tử là", "$45$", "$90$", "$20$", "$100$", r"$\mathrm C_{10}^2=45$."),
   C("Từ các chữ số 1, 2, 3, 4, 5, 6, 7 lập được bao nhiêu số có ba chữ số đôi một khác nhau?", "$210$", "$35$", "$343$", "$21$", r"$\mathrm A_7^3=210$."),
   C("Trong một buổi gặp mặt có 12 người, mỗi người bắt tay mỗi người khác đúng một lần. Số cái bắt tay là", "$66$", "$132$", "$144$", "$24$", r"$\mathrm C_{12}^2=66$."),
   C("Cho 8 điểm, không có ba điểm nào thẳng hàng. Số tam giác có đỉnh là ba trong 8 điểm đó là", "$56$", "$336$", "$24$", "$28$", r"$\mathrm C_8^3=56$."),
   C("Số cách xếp 6 bạn vào một dãy 6 ghế là", "$720$", "$36$", "$120$", "$6$", "$6!=720$."),
   C("Đẳng thức nào đúng?", "$" + Cm(10, 3) + "=" + Cm(10, 7) + "$", "$" + Cm(10, 3) + "=" + Cm(10, 8) + "$", "$" + Am(10, 3) + "=" + Am(10, 7) + "$", "$" + Cm(10, 3) + "=" + Am(10, 3) + "$", r"$\mathrm C_n^k=\mathrm C_n^{n-k}$."),
   C("Một hộp có 6 bi đỏ, 4 bi xanh khác nhau. Số cách lấy 2 bi đỏ và 1 bi xanh là", "$60$", "$19$", "$120$", "$15$", r"$\mathrm C_6^2\cdot4=60$."),
   C("Việc nào sau đây đếm bằng tổ hợp?", "Chọn 4 cầu thủ vào đội tuyển", "Xếp 4 cầu thủ theo thứ tự đá luân lưu", "Trao 3 giải nhất, nhì, ba", "Lập số có 3 chữ số khác nhau", "Chỉ chọn người, không phân biệt thứ tự hay vai trò."),
  ], tf=[
   D("Một câu lạc bộ có 15 thành viên.", ("Có 455 cách chọn 3 người dự họp.", True, r"$\mathrm C_{15}^3=455$."), ("Có 210 cách chọn một chủ nhiệm và một phó chủ nhiệm.", True, r"$\mathrm A_{15}^2=210$."), ("Có 105 cách chọn 2 người đi công tác.", True, r"$\mathrm C_{15}^2=105$."), ("Chọn 12 người thì có nhiều cách hơn chọn 3 người.", False, r"$\mathrm C_{15}^{12}=\mathrm C_{15}^3=455$.")),
   D("Xếp 5 quyển sách khác nhau (2 Toán, 3 Văn) lên một kệ.", ("Có 120 cách xếp tùy ý.", True, "$5!=120$."), ("Có 48 cách xếp để hai quyển Toán cạnh nhau.", True, "$4!\\cdot2!=48$."), ("Có 12 cách xếp để các quyển cùng môn cạnh nhau.", False, "$2!\\cdot2!\\cdot3!=24$."), ("Có 72 cách xếp để hai quyển Toán không cạnh nhau.", True, "$120-48=72$.")),
  ], sa=[
   S("Một đa giác lồi có 9 cạnh có bao nhiêu đường chéo?", 27, r"$\mathrm C_9^2-9=27$."),
   S("Tính $" + Cm(6, 2) + "+" + Am(4, 2) + "$.", 27, "$15+12=27$."),
   S("Giải cờ vua có 10 kì thủ, hai người bất kì đấu với nhau một ván. Có bao nhiêu ván đấu?", 45, r"$\mathrm C_{10}^2=45$."),
  ]),
 bo("toan10-bai24-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Từ 7 nam và 5 nữ chọn 4 người có đúng 1 nữ. Số cách chọn là", "$175$", "$495$", "$35$", "$210$", r"$\mathrm C_5^1\cdot\mathrm C_7^3=5\cdot35=175$."),
   C("Từ 7 nam và 5 nữ chọn 3 người có ít nhất 1 nữ. Số cách chọn là", "$185$", "$220$", "$35$", "$105$", r"$\mathrm C_{12}^3-\mathrm C_7^3=220-35=185$."),
   C("Nếu $" + Cm("n", 2) + "=36$ thì $n$ bằng", "$9$", "$8$", "$12$", "$18$", r"$\dfrac{n(n-1)}2=36\Leftrightarrow n(n-1)=72\Leftrightarrow n=9$."),
   C("Xếp 4 nam và 3 nữ thành hàng ngang sao cho nam nữ xen kẽ. Số cách là", "$144$", "$5040$", "$288$", "$24$", "Nam phải đứng ở vị trí 1, 3, 5, 7: $4!\\cdot3!=144$."),
   C("Có hai đường thẳng song song, trên đường thứ nhất có 5 điểm, trên đường thứ hai có 4 điểm. Số tam giác có đỉnh lấy từ 9 điểm đó là", "$70$", "$84$", "$40$", "$30$", r"$\mathrm C_5^2\cdot4+5\cdot\mathrm C_4^2=40+30=70$."),
   C("Chia 6 bạn thành hai nhóm, nhóm Toán 4 bạn và nhóm Văn 2 bạn. Số cách chia là", "$15$", "$30$", "$720$", "$24$", r"$\mathrm C_6^4\cdot\mathrm C_2^2=15$."),
   C("Từ các chữ số 0, 1, 2, 3, 4, 5 lập được bao nhiêu số có 6 chữ số đôi một khác nhau?", "$600$", "$720$", "$120$", "$360$", "$6!-5!=720-120=600$."),
   C("Đề thi gồm 3 câu lấy từ 5 câu dễ và 4 câu khó, trong đó có ít nhất một câu khó và ít nhất một câu dễ. Số đề là", "$70$", "$84$", "$40$", "$30$", r"$\mathrm C_9^3-\mathrm C_5^3-\mathrm C_4^3=84-10-4=70$."),
   C("Số giao điểm nhiều nhất của 10 đường thẳng phân biệt là", "$45$", "$90$", "$20$", "$100$", r"Cứ hai đường cho nhiều nhất một giao điểm: $\mathrm C_{10}^2=45$."),
   C("Một tổ 10 người cử 2 người trực ngày thứ Hai và 2 người khác trực ngày thứ Ba. Số cách cử là", "$1260$", "$210$", "$2520$", "$90$", r"$\mathrm C_{10}^2\cdot\mathrm C_8^2=45\cdot28=1260$."),
  ], tf=[
   D("Một hộp có 5 bi đỏ, 4 bi xanh, 3 bi vàng (các bi khác nhau). Lấy cùng lúc 3 bi.", ("Có 220 cách lấy.", True, r"$\mathrm C_{12}^3=220$."), ("Có 60 cách lấy ba bi khác màu.", True, "$5\\cdot4\\cdot3=60$."), ("Có 15 cách lấy ba bi cùng màu.", True, r"$\mathrm C_5^3+\mathrm C_4^3+\mathrm C_3^3=10+4+1=15$."), ("Có 160 cách lấy ba bi có đúng hai màu.", False, "$220-60-15=145$.")),
   D("Xếp 6 bạn trong đó có An và Bình thành một hàng ngang.", ("Có 720 cách xếp.", True, "$6!$."), ("Có 240 cách xếp để An, Bình đứng cạnh nhau.", True, "$5!\\cdot2=240$."), ("Có 48 cách xếp để An, Bình đứng ở hai đầu hàng.", True, "$2\\cdot4!=48$."), ("Có 600 cách xếp để An, Bình không đứng cạnh nhau.", False, "$720-240=480$.")),
  ], sa=[
   S("Cô giáo có 8 quyển sách khác nhau, tặng 3 bạn mỗi bạn một quyển. Có bao nhiêu cách tặng?", 336, r"$\mathrm A_8^3=336$."),
   S("Tìm số tự nhiên $n$ biết $" + Am("n", 2) + "=110$.", 11, "$n(n-1)=110\\Leftrightarrow n=11$."),
   S("Một nhóm 9 người gồm 3 cặp vợ chồng và 3 người độc thân. Chọn 2 người không phải là một cặp vợ chồng. Có bao nhiêu cách?", 33, r"$\mathrm C_9^2-3=33$."),
   S("Số có 4 chữ số lập được bằng cách sắp xếp các chữ số 1, 1, 2, 3 là bao nhiêu số?", 12, "Chọn vị trí cho 2 và 3: $4\\cdot3=12$; hai vị trí còn lại là chữ số 1."),
  ], es=[
   E("Đội văn nghệ có 10 bạn nữ và 8 bạn nam. Cần chọn 5 bạn. Có bao nhiêu cách chọn nếu:<br>a) có đúng 3 nữ?<br>b) có cả nam và nữ?<br>c) phải có bạn Lan (nữ) và không có bạn Nam (nam)?", r"a) $\mathrm C_{10}^3\cdot\mathrm C_8^2=120\cdot28=3360$.<br>b) $\mathrm C_{18}^5-\mathrm C_{10}^5-\mathrm C_8^5=8568-252-56=8260$.<br>c) Chọn Lan, còn 4 bạn từ 16 bạn: $\mathrm C_{16}^4=1820$."),
   E("Có bao nhiêu số tự nhiên có năm chữ số đôi một khác nhau, trong đó có mặt chữ số 1 và chữ số 2 đứng cạnh nhau, lập từ $\\{1;2;3;4;5;6;7\\}$?", r"Coi 1 và 2 là một khối: có 2 cách xếp trong khối. Chọn 3 chữ số từ 5 chữ số còn lại: $\mathrm C_5^3=10$. Xếp khối cùng 3 chữ số: $4!=24$. Kết quả $2\cdot10\cdot24=480$ số."),
  ]),
 bo("toan10-bai24-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Từ $A$ đến $B$ trên lưới ô vuông phải đi 5 đoạn sang phải và 3 đoạn lên trên. Số đường đi ngắn nhất là", "$56$", "$15$", "$336$", "$256$", r"Chọn vị trí 3 đoạn lên trong 8 đoạn: $\mathrm C_8^3=56$."),
   C("Chia 9 quyển sách khác nhau cho 3 bạn, mỗi bạn 3 quyển. Số cách là", "$1680$", "$280$", "$84$", "$504$", r"$\mathrm C_9^3\cdot\mathrm C_6^3\cdot\mathrm C_3^3=84\cdot20\cdot1=1680$."),
   C("Xếp 5 nam và 3 nữ thành hàng ngang sao cho không có hai nữ nào đứng cạnh nhau. Số cách là", "$14\\,400$", "$4\\,320$", "$40\\,320$", "$2\\,400$", r"Xếp nam $5!=120$, có 6 khoảng trống, xếp nữ: $\mathrm A_6^3=120$. Kết quả $14\,400$."),
   C("Cho đa giác đều 12 đỉnh. Số hình chữ nhật có bốn đỉnh là đỉnh của đa giác là", "$15$", "$66$", "$495$", "$30$", r"Có 6 đường chéo qua tâm, mỗi cặp cho một hình chữ nhật: $\mathrm C_6^2=15$."),
   C("Từ các chữ số 1; 2; 3; 4; 5; 6; 7 lập được bao nhiêu số có ba chữ số mà các chữ số tăng dần từ trái sang phải?", "$35$", "$210$", "$42$", "$343$", r"Mỗi cách chọn 3 chữ số khác nhau chỉ cho đúng một cách xếp tăng dần: $\mathrm C_7^3=35$."),
   C("Có bao nhiêu số có 3 chữ số $\\overline{abc}$ thỏa mãn $a\\gt b\\gt c$?", "$120$", "$84$", "$720$", "$504$", r"Chọn 3 trong 10 chữ số, có đúng một cách xếp giảm dần (chữ số đầu luôn khác 0): $\mathrm C_{10}^3=120$."),
  ], tf=[
   D("Một lớp có 3 tổ, mỗi tổ có 10 học sinh. Chọn 3 học sinh vào đội cờ đỏ.", ("Có 4060 cách chọn tùy ý.", True, r"$\mathrm C_{30}^3=4060$."), ("Có 1000 cách chọn mỗi tổ một người.", True, "$10^3$."), ("Có 120 cách chọn cả ba người cùng tổ.", False, r"$3\cdot\mathrm C_{10}^3=360$."), ("Có 2700 cách chọn ba người thuộc đúng hai tổ.", True, "$4060-1000-360=2700$.")),
  ], sa=[
   S("Một đội xây dựng có 3 kĩ sư và 7 công nhân. Lập tổ 5 người gồm 1 kĩ sư làm tổ trưởng, 1 công nhân làm tổ phó và 3 công nhân làm tổ viên. Có bao nhiêu cách?", 420, r"$3\cdot7\cdot\mathrm C_6^3=3\cdot7\cdot20=420$."),
   S("Một đa giác lồi có 54 đường chéo. Đa giác có bao nhiêu cạnh?", 12, r"$\dfrac{n(n-3)}2=54\Leftrightarrow n^2-3n-108=0\Leftrightarrow n=12$."),
   S("Có 4 cặp vợ chồng. Chọn 3 người sao cho không có cặp vợ chồng nào. Có bao nhiêu cách?", 32, r"Chọn 3 trong 4 cặp, mỗi cặp một người: $\mathrm C_4^3\cdot2^3=32$."),
   S("Xếp 6 bạn vào một bàn dài có hai dãy ghế đối diện, mỗi dãy 3 ghế, trong đó An và Bình ngồi đối diện nhau. Có bao nhiêu cách?", 144, "An có 6 cách, Bình 1 cách, 4 bạn còn lại $4!$: $6\\cdot24=144$."),
  ], es=[
   E("Từ 20 câu hỏi gồm 9 câu dễ, 7 câu trung bình, 4 câu khó, người ta chọn 10 câu làm đề kiểm tra, trong đó phải có đủ ba loại câu. Hỏi có bao nhiêu đề?", r"Tất cả: $\mathrm C_{20}^{10}=184\,756$.<br>Không có câu dễ (chọn từ 11 câu): $\mathrm C_{11}^{10}=11$. Không có câu trung bình (từ 13 câu): $\mathrm C_{13}^{10}=286$. Không có câu khó (từ 16 câu): $\mathrm C_{16}^{10}=8008$. Không loại nào tự đủ 10 câu nên các trường hợp này không trùng nhau.<br>Số đề: $184\,756-11-286-8008=176\,451$."),
   E(r"Chứng minh $k\,\mathrm C_n^k=n\,\mathrm C_{n-1}^{k-1}$ với $1\le k\le n$, rồi nêu một cách hiểu bằng bài toán chọn người.", r"$k\,\mathrm C_n^k=k\cdot\dfrac{n!}{k!(n-k)!}=\dfrac{n!}{(k-1)!(n-k)!}=n\cdot\dfrac{(n-1)!}{(k-1)!(n-k)!}=n\,\mathrm C_{n-1}^{k-1}$.<br>Cách hiểu: chọn một đội $k$ người từ $n$ người và chỉ định một đội trưởng. Chọn đội trước rồi chọn đội trưởng: $\mathrm C_n^k\cdot k$ cách. Chọn đội trưởng trước rồi chọn $k-1$ người còn lại: $n\,\mathrm C_{n-1}^{k-1}$ cách."),
   E("Có 5 bông hồng, 4 bông cúc, 3 bông lan (các bông đôi một khác nhau). Chọn 5 bông để cắm sao cho có đủ cả ba loại. Hỏi có bao nhiêu cách?", r"Tất cả: $\mathrm C_{12}^5=792$.<br>Chỉ hồng và cúc hoặc ít hơn: $\mathrm C_9^5=126$; hồng và lan: $\mathrm C_8^5=56$; cúc và lan: $\mathrm C_7^5=21$. Cách chọn 5 bông toàn hồng (1 cách) bị trừ hai lần nên cộng lại 1.<br>Kết quả: $792-126-56-21+1=590$."),
  ]),
]
