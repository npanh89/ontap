# Toan 10 (KNTT, tap 2) - Bai 23. Quy tac dem: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai23"
CAY = ve((0, 9), (0, 6), 36, truc=False, doan=[((0.5, 3), (3.5, 4.8)), ((0.5, 3), (3.5, 1.2))] + [((4, y), (7, y + d)) for y in (4.8, 1.2) for d in (1, 0, -1)],
         chu=[(3.55, 4.8, "S", "r"), (3.55, 1.2, "N", "r")] + [(7, y + d, t, "r") for y in (4.8, 1.2) for d, t in ((1, "1"), (0, "2"), (-1, "3"))] + [(1.6, 5.5, "đồng xu", "t"), (5.6, 5.8, "thẻ", "t")], diem=[(0.5, 3, "", "l")])
PHIEU = [
 chon("cong", "Hoạt động 1. Quy tắc cộng", "Từ TP. Hồ Chí Minh đi Cần Thơ trong một ngày có 12 chuyến xe khách và 5 chuyến tàu cao tốc (giả định).",
      "<p>a) Đi bằng xe khách có [[12|5|17]] cách chọn chuyến, đi bằng tàu có [[5|12|60]] cách.</p><p>b) Hai phương án này [[không trùng nhau|có thể trùng nhau]], nên số cách chọn một chuyến đi là [[12 + 5 = 17|12 · 5 = 60|12 − 5 = 7]].</p>",
      "Quy tắc cộng: một công việc được thực hiện theo <b>một trong hai phương án</b> khác nhau, phương án 1 có $n_1$ cách, phương án 2 có $n_2$ cách (không trùng với cách nào của phương án 1). Khi đó số cách thực hiện công việc là $n_1+n_2$.", "I. Hình thành kiến thức"),
 chon("nhan", "Hoạt động 2. Quy tắc nhân", "Bạn Hà có 4 áo và 3 quần đồng phục. Hà chọn một bộ gồm một áo và một quần.",
      "<p>a) Việc chọn một bộ gồm [[hai công đoạn liên tiếp|hai phương án khác nhau]].</p><p>b) Có [[4|3|7]] cách chọn áo; với mỗi áo có [[3|4|1]] cách chọn quần.</p><p>c) Số bộ là [[4 · 3 = 12|4 + 3 = 7|4³ = 64]].</p>",
      "Quy tắc nhân: một công việc được hoàn thành bởi <b>hai công đoạn liên tiếp</b>, công đoạn 1 có $m_1$ cách, ứng với mỗi cách đó công đoạn 2 có $m_2$ cách. Khi đó số cách hoàn thành công việc là $m_1\\cdot m_2$. Mở rộng được cho nhiều công đoạn."),
 chon("cay", "Hoạt động 3. Sơ đồ hình cây", "Gieo một đồng xu (S: sấp, N: ngửa) rồi rút một thẻ trong ba thẻ đánh số 1, 2, 3." + CAY,
      "<p>a) Từ gốc có [[2|3|6]] nhánh, mỗi nhánh lại chia thành [[3|2|6]] nhánh.</p><p>b) Số kết quả là [[6|5|8]].</p><p>c) Số kết quả có mặt sấp là [[3|2|6]], số kết quả rút được thẻ số lẻ là [[4|2|3]].</p>"),
 chon("so", "Hoạt động 4. Đếm số tự nhiên", "Từ các chữ số 1, 2, 3, 4, 5 lập số tự nhiên có ba chữ số.",
      "<p>a) Các chữ số không cần khác nhau: $5\\cdot5\\cdot5=$ [[125|15|60]] số.</p><p>b) Các chữ số đôi một khác nhau: hàng trăm có 5 cách, hàng chục có [[4|5|3]] cách, hàng đơn vị có [[3|4|5]] cách, được [[60|125|12]] số.</p>"
      "<p>c) Số chẵn có ba chữ số đôi một khác nhau: chọn hàng đơn vị trước, có [[2|3|5]] cách; sau đó hai chữ số còn lại có $4\\cdot3$ cách. Được [[24|60|36]] số.</p>", "Mẹo: chữ số nào có điều kiện (chẵn, chia hết cho 5, khác 0) thì chọn trước."),
 chon("l1", "Bài 1. Cộng hay nhân?", "Chọn quy tắc phù hợp cho mỗi việc.", hang(("a) Chọn một bạn nam hoặc một bạn nữ làm lớp trưởng", "[[Quy tắc cộng|Quy tắc nhân]]"), ("b) Chọn một bạn nam và một bạn nữ đi dự thi", "[[Quy tắc nhân|Quy tắc cộng]]"), ("c) Chọn một món chính, một món tráng miệng", "[[Quy tắc nhân|Quy tắc cộng]]"), ("d) Mượn một quyển sách Toán hoặc một quyển sách Văn", "[[Quy tắc cộng|Quy tắc nhân]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Chọn học sinh", "Một lớp có 18 học sinh nữ và 22 học sinh nam.<br>a) Có bao nhiêu cách chọn một học sinh trực nhật?<br>b) Có bao nhiêu cách chọn một nam và một nữ dẫn chương trình?<br>c) Có bao nhiêu cách chọn một lớp trưởng, một lớp phó là hai bạn khác nhau?",
      "a) Quy tắc cộng: $18+22=40$ (cách).<br>b) Quy tắc nhân: $18\\cdot22=396$ (cách).<br>c) Lớp trưởng có 40 cách, lớp phó có 39 cách: $40\\cdot39=1560$ (cách)."),
 viet("l3", "Bài 3. Lập số", "Từ các chữ số 0, 1, 2, 3, 4, 5, lập được bao nhiêu số tự nhiên:<br>a) có bốn chữ số?<br>b) có bốn chữ số đôi một khác nhau?<br>c) có ba chữ số đôi một khác nhau và chia hết cho 5?",
      "a) Hàng nghìn khác 0: 5 cách, ba hàng còn lại mỗi hàng 6 cách: $5\\cdot6^3=1080$ số.<br>b) $5\\cdot5\\cdot4\\cdot3=300$ số.<br>c) Tận cùng 0: $5\\cdot4=20$ số. Tận cùng 5: hàng trăm khác 0 và 5 có 4 cách, hàng chục có 4 cách: 16 số. Tổng $20+16=36$ số."),
 viet("vd", "Bài 4. Mật khẩu", "Mật khẩu mở khóa điện thoại gồm 6 chữ số.<br>a) Có bao nhiêu mật khẩu?<br>b) Nếu không dùng lại chữ số nào thì có bao nhiêu mật khẩu?<br>c) Mật khẩu gồm 6 kí tự, mỗi kí tự là chữ số hoặc chữ cái thường tiếng Anh (26 chữ) thì có bao nhiêu? Gấp khoảng bao nhiêu lần số mật khẩu ở câu a?",
      "a) $10^6=1\\,000\\,000$.<br>b) $10\\cdot9\\cdot8\\cdot7\\cdot6\\cdot5=151\\,200$.<br>c) $36^6=2\\,176\\,782\\,336$, gấp khoảng 2177 lần. Mật khẩu có cả chữ và số an toàn hơn nhiều.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai23-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Một quán có 6 loại trà và 4 loại cà phê. Số cách chọn một loại đồ uống là", "$10$", "$24$", "$6$", "$2$", "Hai phương án tách biệt: $6+4=10$."),
   C("Một quán có 6 món chính và 4 món tráng miệng. Số cách chọn một suất gồm một món chính và một món tráng miệng là", "$24$", "$10$", "$12$", "$64$", "Hai công đoạn liên tiếp: $6\\cdot4=24$."),
   C("Đi từ $A$ đến $B$ có 3 con đường, từ $B$ đến $C$ có 5 con đường. Số cách đi từ $A$ đến $C$ qua $B$ là", "$15$", "$8$", "$2$", "$30$", "$3\\cdot5=15$."),
   C("Số các số tự nhiên có hai chữ số lập từ các chữ số 1, 2, 3, 4 là", "$16$", "$12$", "$8$", "$24$", "$4\\cdot4=16$."),
   C("Số các số tự nhiên có hai chữ số khác nhau lập từ các chữ số 1, 2, 3, 4 là", "$12$", "$16$", "$8$", "$6$", "$4\\cdot3=12$."),
   C("Gieo một con xúc xắc hai lần. Số kết quả có thể xảy ra là", "$36$", "$12$", "$6$", "$18$", "$6\\cdot6=36$."),
   C("Tung một đồng xu 3 lần. Số kết quả có thể xảy ra là", "$8$", "$6$", "$9$", "$2$", "$2\\cdot2\\cdot2=8$."),
   C("Một giá sách có 5 quyển Toán, 7 quyển Văn, 3 quyển Anh, các quyển khác nhau. Số cách chọn một quyển là", "$15$", "$105$", "$35$", "$12$", "$5+7+3=15$."),
   C("Số cách chọn ba quyển gồm một quyển Toán, một quyển Văn, một quyển Anh từ 5 quyển Toán, 7 quyển Văn, 3 quyển Anh là", "$105$", "$15$", "$455$", "$38$", "$5\\cdot7\\cdot3=105$."),
   C("Một bài trắc nghiệm có 4 câu, mỗi câu có 4 phương án, chọn một. Số cách trả lời cả bài là", "$256$", "$16$", "$8$", "$24$", "$4^4=256$."),
   C("Số các số tự nhiên chẵn có hai chữ số là", "$45$", "$50$", "$90$", "$40$", "Hàng đơn vị 5 cách, hàng chục 9 cách: 45."),
   C("Một lớp có 20 nam, 15 nữ. Số cách chọn một bạn nam và một bạn nữ là", "$300$", "$35$", "$595$", "$150$", "$20\\cdot15=300$."),
   C("Có bao nhiêu cách xếp 3 bạn vào 3 ghế kê thành hàng, mỗi bạn một ghế?", "$6$", "$9$", "$3$", "$27$", "$3\\cdot2\\cdot1=6$."),
   C("Biển số xe gồm 1 chữ cái (chọn từ 20 chữ) và 4 chữ số (từ 0 đến 9). Số biển số có thể là", "$200\\,000$", "$60$", "$80\\,000$", "$100\\,800$", "$20\\cdot10^4=200\\,000$."),
  ], tf=[
   D("Từ các chữ số 1, 2, 3, 4, 5, 6 lập số có ba chữ số.", ("Lập được 216 số.", True, "$6^3=216$."), ("Lập được 120 số có ba chữ số đôi một khác nhau.", True, "$6\\cdot5\\cdot4=120$."), ("Lập được 120 số chẵn (chữ số có thể lặp lại).", False, "$3\\cdot6\\cdot6=108$."), ("Lập được 20 số chia hết cho 5 có các chữ số đôi một khác nhau.", True, "Tận cùng là 5: $5\\cdot4=20$.")),
   D("An có 5 áo sơ mi, 3 áo thun và 4 quần.", ("Có 8 cách chọn một cái áo.", True, "$5+3=8$."), ("Có 12 cách chọn một bộ gồm một áo và một quần.", False, "$8\\cdot4=32$."), ("Có 20 cách chọn một bộ gồm một áo sơ mi và một quần.", True, "$5\\cdot4=20$."), ("Số bộ có áo sơ mi nhiều hơn số bộ có áo thun là 8.", True, "$20-12=8$.")),
  ], sa=[
   S("Một khóa số có 3 vòng, mỗi vòng có các chữ số từ 0 đến 9. Có bao nhiêu mã khóa?", 1000, "$10^3=1000$."),
   S("Giải bóng đá có 8 đội, hai đội bất kì gặp nhau hai trận (lượt đi, lượt về). Có bao nhiêu trận đấu?", 56, "Chọn đội chủ nhà 8 cách, đội khách 7 cách: 56 trận."),
   S("Có bao nhiêu số tự nhiên lẻ có ba chữ số?", 450, "Hàng đơn vị 5 cách, hàng trăm 9 cách, hàng chục 10 cách: 450."),
  ]),
 bo("toan10-bai23-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Từ các chữ số 0, 1, 2, 3, 4 lập được bao nhiêu số có ba chữ số đôi một khác nhau?", "$48$", "$60$", "$100$", "$64$", "$4\\cdot4\\cdot3=48$ (hàng trăm khác 0)."),
   C("Từ các chữ số 0, 1, 2, 3, 4 lập được bao nhiêu số <b>chẵn</b> có ba chữ số đôi một khác nhau?", "$30$", "$36$", "$24$", "$48$", "Tận cùng 0: $4\\cdot3=12$. Tận cùng 2 hoặc 4: $2\\cdot3\\cdot3=18$. Tổng 30."),
   C("Số 72 có bao nhiêu ước nguyên dương?", "$12$", "$6$", "$5$", "$10$", "$72=2^3\\cdot3^2$: $(3+1)(2+1)=12$."),
   C("Có bao nhiêu số có bốn chữ số đối xứng (dạng $\\overline{abba}$)?", "$90$", "$81$", "$100$", "$900$", "$a$ có 9 cách, $b$ có 10 cách."),
   C("Xếp 2 nam và 2 nữ vào một hàng 4 ghế sao cho nam nữ ngồi xen kẽ. Số cách xếp là", "$8$", "$4$", "$24$", "$16$", "Ghế đầu 4 cách, ghế hai 2 cách (khác giới), ghế ba 1 cách, ghế bốn 1 cách: 8."),
   C("Từ $A$ đến $B$ có 4 đường. Số cách đi từ $A$ đến $B$ rồi trở về mà đường về khác đường đi là", "$12$", "$16$", "$8$", "$7$", "$4\\cdot3=12$."),
   C("Mật khẩu gồm 4 chữ số, chữ số đầu khác 0 và chữ số cuối là số lẻ. Số mật khẩu là", "$4500$", "$5000$", "$9000$", "$2250$", "$9\\cdot10\\cdot10\\cdot5=4500$."),
   C("Một đội có 5 nam, 4 nữ. Số cách chọn đội trưởng là nữ và đội phó là bất kì ai khác là", "$32$", "$36$", "$20$", "$72$", "Đội trưởng 4 cách, đội phó 8 cách."),
   C("Số cách tô màu 3 ô vuông liên tiếp bằng 4 màu sao cho hai ô cạnh nhau khác màu là", "$36$", "$64$", "$24$", "$48$", "$4\\cdot3\\cdot3=36$ (ô thứ ba chỉ cần khác ô thứ hai)."),
   C("Trong một trường, mã học sinh gồm 1 chữ cái (26 chữ) và 3 chữ số. Trường có 30 000 học sinh thì", "không đủ mã vì chỉ có 26 000 mã", "đủ mã vì có 78 000 mã", "đủ mã vì có 260 000 mã", "không đủ mã vì chỉ có 2 600 mã", "$26\\cdot10^3=26\\,000\\lt30\\,000$."),
  ], tf=[
   D("Trong 100 số tự nhiên từ 1 đến 100:", ("Có 50 số chia hết cho 2.", True, "$2,4,\\ldots,100$."), ("Có 33 số chia hết cho 3.", True, "$3,6,\\ldots,99$."), ("Có 83 số chia hết cho 2 hoặc 3.", False, "Phải trừ 16 số chia hết cho 6: $50+33-16=67$."), ("Có 33 số không chia hết cho cả 2 và 3.", True, "$100-67=33$.")),
   D("Một đề có 5 câu Đúng/Sai (mỗi câu chọn Đúng hoặc Sai).", ("Có 10 cách làm bài.", False, "$2^5=32$."), ("Có đúng 1 cách làm đúng hết 5 câu.", True, "Mỗi câu chỉ có một đáp án đúng."), ("Có 5 cách làm sai đúng một câu.", True, "Chọn câu sai: 5 cách."), ("Có 31 cách làm sai ít nhất một câu.", True, "$32-1=31$.")),
  ], sa=[
   S("Từ các chữ số 1, 2, 3, 5, 7, 8 lập được bao nhiêu số có ba chữ số đôi một khác nhau và lớn hơn 500?", 60, "Hàng trăm là 5, 7 hoặc 8: 3 cách; hai hàng còn lại $5\\cdot4$: 60 số."),
   S("Có bao nhiêu số có ba chữ số mà có ít nhất một chữ số 0?", 171, "$900-9^3=900-729=171$."),
   S("Thực đơn của quán gồm 5 món khai vị, 6 món chính, 4 món tráng miệng, nhưng hết 1 món chính. Có bao nhiêu cách chọn một bữa đủ ba món?", 100, "$5\\cdot5\\cdot4=100$."),
   S("Có bao nhiêu số chẵn có bốn chữ số đôi một khác nhau lập từ 1, 2, 3, 4, 5, 6?", 180, "Hàng đơn vị 3 cách, ba hàng còn lại $5\\cdot4\\cdot3$: 180."),
  ], es=[
   E("Một trường cấp thẻ cho mỗi học sinh một mã gồm 2 chữ cái (chọn từ 24 chữ) và 3 chữ số.<br>a) Có bao nhiêu mã?<br>b) Có bao nhiêu mã mà hai chữ cái khác nhau và ba chữ số đôi một khác nhau?", "a) $24^2\\cdot10^3=576\\,000$.<br>b) $24\\cdot23\\cdot10\\cdot9\\cdot8=397\\,440$."),
   E("Có bao nhiêu số tự nhiên có ba chữ số đôi một khác nhau, là số chẵn và nhỏ hơn 600?", "Gọi số là $\\overline{abc}$, $a\\in\\{1;2;3;4;5\\}$, $c$ chẵn.<br>$a$ lẻ (1, 3, 5): 3 cách; $c$ có 5 cách; $b$ có 8 cách: $3\\cdot5\\cdot8=120$.<br>$a$ chẵn (2, 4): 2 cách; $c$ có 4 cách; $b$ có 8 cách: $2\\cdot4\\cdot8=64$.<br>Tổng: 184 số."),
  ]),
 bo("toan10-bai23-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Có bao nhiêu số tự nhiên có năm chữ số chia hết cho 5?", "$18\\,000$", "$20\\,000$", "$9\\,000$", "$16\\,200$", "$9\\cdot10^3\\cdot2=18\\,000$."),
   C("Số ước nguyên dương chẵn của 360 là", "$18$", "$24$", "$12$", "$6$", "$360=2^3\\cdot3^2\\cdot5$. Số mũ của 2 từ 1 đến 3: $3\\cdot3\\cdot2=18$."),
   C("Xếp 3 bạn nam và 3 bạn nữ vào 6 ghế thành hàng sao cho nam nữ xen kẽ. Số cách là", "$72$", "$36$", "$720$", "$144$", "Chọn giới ngồi đầu 2 cách; xếp nam $3\\cdot2\\cdot1$, xếp nữ $3\\cdot2\\cdot1$: $2\\cdot6\\cdot6=72$."),
   C("Có 4 hành khách lên một đoàn tàu 3 toa, mỗi người chọn một toa bất kì. Số cách là", "$81$", "$64$", "$12$", "$24$", "Mỗi người có 3 cách: $3^4=81$."),
   C("Tô màu 4 đỉnh của hình vuông $ABCD$ bằng 3 màu sao cho hai đỉnh kề nhau khác màu. Số cách tô là", "$18$", "$24$", "$12$", "$81$", "$A$: 3 cách. Nếu $C$ cùng màu $A$: $B$, $D$ mỗi đỉnh 2 cách: $3\\cdot4=12$. Nếu $C$ khác màu $A$: 2 cách, $B$, $D$ mỗi đỉnh 1 cách: $3\\cdot2=6$. Tổng 18."),
   C("Từ các chữ số 1, 2, 3, 4, 5 lập số có ba chữ số đôi một khác nhau. Tổng tất cả các số đó là", "$19\\,980$", "$9\\,990$", "$20\\,000$", "$16\\,650$", "Mỗi chữ số xuất hiện ở mỗi hàng $4\\cdot3=12$ lần: $12\\cdot15\\cdot111=19\\,980$."),
  ], tf=[
   D("Mạng lưới đường ô bàn cờ: từ $A$ đến $B$ phải đi qua 3 đoạn sang phải và 2 đoạn lên trên, chỉ đi sang phải hoặc lên trên.", ("Mỗi đường đi gồm 5 đoạn.", True, "$3+2=5$."), ("Có đúng 10 đường đi.", True, "Đếm theo từng nút: số đường đến một nút bằng tổng số đường đến nút bên trái và nút bên dưới, được 10."), ("Có 32 đường đi.", False, "$2^5=32$ đếm cả những đường không dừng ở $B$."), ("Nếu bắt buộc đoạn đầu đi lên trên thì có 4 đường đi.", True, "Còn 3 đoạn phải và 1 đoạn lên: 4 cách chọn vị trí đoạn lên.")),
  ], sa=[
   S("Có bao nhiêu số có bốn chữ số chia hết cho 5, các chữ số đôi một khác nhau?", 952, "Tận cùng 0: $9\\cdot8\\cdot7=504$. Tận cùng 5: $8\\cdot8\\cdot7=448$. Tổng 952."),
   S("Số có ba chữ số mà tổng các chữ số bằng 4 có bao nhiêu số?", 10, "Hàng trăm 1: $b+c=3$ có 4 số; 2: 3 số; 3: 2 số; 4: 1 số. Tổng 10."),
   S("Từ 1 đến 500 có bao nhiêu số không chia hết cho 4 và không chia hết cho 6?", 333, "Chia hết cho 4: 125; cho 6: 83; cho 12: 41. $500-(125+83-41)=333$."),
   S("Một lớp học có 3 dãy bàn. Cô xếp 2 bạn An và Bình vào 2 dãy khác nhau, mỗi dãy có 10 chỗ. Có bao nhiêu cách xếp chỗ cho hai bạn?", 600, "An: 30 cách; Bình: 20 chỗ ở hai dãy còn lại. $30\\cdot20=600$."),
  ], es=[
   E("Hỏi có bao nhiêu số tự nhiên có bốn chữ số mà chữ số đứng sau lớn hơn chữ số đứng trước và các chữ số thuộc $\\{1;2;3;4;5\\}$? Hãy liệt kê.", "Chọn 4 trong 5 chữ số, chỉ có một cách xếp tăng dần, tức là bỏ đi một chữ số: 5 số.<br>$2345,\\ 1345,\\ 1245,\\ 1235,\\ 1234$."),
   E("Biển số xe máy gồm một chữ cái (chọn trong 20 chữ), một chữ số từ 1 đến 9 và 5 chữ số từ 0 đến 9.<br>a) Có bao nhiêu biển số?<br>b) Có bao nhiêu biển số mà 5 chữ số cuối giống nhau?<br>c) Có bao nhiêu biển số mà 5 chữ số cuối đôi một khác nhau?", "a) $20\\cdot9\\cdot10^5=18\\,000\\,000$.<br>b) $20\\cdot9\\cdot10=1\\,800$.<br>c) $20\\cdot9\\cdot(10\\cdot9\\cdot8\\cdot7\\cdot6)=180\\cdot30\\,240=5\\,443\\,200$."),
   E("Từ các chữ số 0, 1, 2, 3, 4, 5, 6 lập được bao nhiêu số có ba chữ số đôi một khác nhau và chia hết cho 3?", "Chia các chữ số theo số dư khi chia cho 3: $\\{0;3;6\\}$, $\\{1;4\\}$, $\\{2;5\\}$.<br>Tổng chia hết cho 3 khi ba chữ số đều thuộc nhóm đầu, hoặc mỗi nhóm một chữ số (hai nhóm sau không đủ 3 chữ số).<br>Nhóm đầu $\\{0;3;6\\}$: $2\\cdot2\\cdot1=4$ số.<br>Mỗi nhóm một chữ số: chứa 0: $2\\cdot2=4$ bộ, mỗi bộ $2\\cdot2=4$ số, được 16 số; chứa 3 hoặc 6: $2\\cdot2\\cdot2=8$ bộ, mỗi bộ 6 số, được 48 số.<br>Tổng $4+16+48=68$ số."),
  ]),
]
