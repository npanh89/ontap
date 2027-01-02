# Toan 10 (KNTT, tap 1) - Bai 12. So gan dung va sai so: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai12"
PHIEU = [
 chon("gd", "Hoạt động 1. Số gần đúng, sai số tuyệt đối", r"Lan đo chiều dài bàn được $a=120$ cm. Chiều dài đúng là $\bar a=120{,}3$ cm.",
      r"<p>a) $a=120$ là số [[gần đúng|đúng]], $\bar a=120{,}3$ là số [[đúng|gần đúng]].</p><p>b) Sai số tuyệt đối $\Delta_a=|a-\bar a|=$ [[0,3|−0,3|3]] cm.</p>",
      r"Ghi nhớ: trên thực tế thường không biết $\bar a$ nên chỉ đánh giá được $\Delta_a\le d$. Khi đó $a-d\le\bar a\le a+d$, viết $\bar a=a\pm d$, $d$ gọi là độ chính xác của số gần đúng.", "I. Hình thành kiến thức"),
 chon("cx", "Hoạt động 2. Độ chính xác", r"Nhãn một túi đường ghi khối lượng $500\pm5$ g. Gọi $\bar a$ là khối lượng thực.", r"<p>a) Số gần đúng là [[500|5|505]], độ chính xác là [[5|500|10]] g.</p><p>b) $\bar a$ nằm trong đoạn [[[495; 505]|[500; 505]|[490; 510]]].</p>"),
 chon("td", "Hoạt động 3. Sai số tương đối", r"Sai số tương đối $\delta_a=\dfrac{\Delta_a}{|a|}$. Nếu $\bar a=a\pm d$ thì $\delta_a\le\dfrac d{|a|}$.", r"<p>Đo chiều dài cây cầu: $200\pm0{,}5$ m; đo chiều dài bút chì: $18\pm0{,}1$ cm.</p><p>a) Phép đo cầu: $\delta\le\dfrac{0{,}5}{200}=$ [[0,25%|2,5%|0,5%]].</p><p>b) Phép đo bút chì: $\delta\le\dfrac{0{,}1}{18}\approx$ [[0,56%|5,6%|0,056%]].</p><p>c) Phép đo chính xác hơn là phép đo [[cầu|bút chì]].</p>", "Sai số tương đối càng nhỏ thì chất lượng phép đo càng cao."),
 chon("qt", "Hoạt động 4. Quy tròn số gần đúng", "Quy tròn đến một hàng thì sai số tuyệt đối không vượt quá nửa đơn vị của hàng đó.", hang(("a) 2841 quy tròn đến hàng trăm", "[[2800|2900|2840]]"), ("b) 3,1463 quy tròn đến hàng phần trăm", "[[3,15|3,14|3,146]]"), (r"c) $a=5219\pm30$, quy tròn $a$ đến hàng", "[[trăm|chục|đơn vị]]"), ("d) Kết quả câu c là", "[[5200|5220|5219]]")),
      r"Cách viết số quy tròn của $a$ biết độ chính xác $d$: tìm hàng của chữ số khác 0 đầu tiên bên trái của $d$, rồi quy tròn $a$ ở hàng gấp 10 lần hàng đó."),
 viet("l1", "Bài 1. Viết số quy tròn", r"Hãy viết số quy tròn của số gần đúng trong các trường hợp sau:<br>a) $\bar a=37\,213\,824\pm100$;<br>b) $\bar b=5{,}63241\pm0{,}005$.", r"a) $d=100$, hàng của chữ số khác 0 đầu tiên là hàng trăm nên quy tròn đến hàng nghìn: $37\,214\,000$.<br>b) $d=0{,}005$ ở hàng phần nghìn nên quy tròn đến hàng phần trăm: $5{,}63$.", "II. Luyện tập"),
 viet("l2", "Bài 2. Sai số khi lấy giá trị gần đúng", r"Lấy $\dfrac{22}7$ làm giá trị gần đúng của $\pi$, biết $3{,}1415\lt\pi\lt3{,}1416$. Đánh giá sai số tuyệt đối.", r"$\dfrac{22}7\approx3{,}142857\lt3{,}1429$. Do đó $\Delta=\dfrac{22}7-\pi\lt3{,}1429-3{,}1415=0{,}0014$."),
 viet("vd", "Bài 3. Diện tích mảnh vườn", r"Một mảnh vườn hình chữ nhật có chiều dài $x=20\pm0{,}1$ m, chiều rộng $y=15\pm0{,}1$ m.<br>a) Chu vi thực nằm trong đoạn nào?<br>b) Diện tích thực nằm trong đoạn nào?", r"a) $19{,}9\le x\le20{,}1$; $14{,}9\le y\le15{,}1$ nên chu vi $2(x+y)$ thuộc $[69{,}6;70{,}4]$.<br>b) Diện tích thuộc $[19{,}9\cdot14{,}9;20{,}1\cdot15{,}1]=[296{,}51;303{,}51]$ (m²).", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai12-cb", "Bài tập cơ bản", "Cơ bản", 35, mc=[
   C("Số nào là số đúng?", "Một tuần có 7 ngày", "Dân số Việt Nam năm 2020 khoảng 97,6 triệu người", "Khoảng cách từ Trái Đất đến Mặt Trời là 150 triệu km", r"$\pi=3{,}14$", "Các số còn lại đều là số gần đúng."),
   C(r"Sai số tuyệt đối của số gần đúng $a$ so với số đúng $\bar a$ là", r"$|a-\bar a|$", r"$a-\bar a$", r"$\dfrac{|a-\bar a|}{|a|}$", r"$a+\bar a$", "Theo định nghĩa."),
   C(r"Số đúng $\bar a=8{,}25$, số gần đúng $a=8{,}3$. Sai số tuyệt đối là", "$0{,}05$", "$-0{,}05$", "$0{,}5$", "$0{,}005$", "$|8{,}3-8{,}25|$."),
   C(r"Cách viết $\bar a=150\pm2$ cho biết", r"$148\le\bar a\le152$", r"$\bar a=150$", r"$\bar a=152$", r"$150\le\bar a\le152$", r"$a-d\le\bar a\le a+d$."),
   C("Quy tròn 7,468 đến hàng phần trăm được", "$7{,}47$", "$7{,}46$", "$7{,}5$", "$7{,}4$", "Chữ số bỏ đi là 8 nên tăng chữ số hàng phần trăm thêm 1."),
   C("Quy tròn 45 372 đến hàng nghìn được", "45 000", "45 400", "46 000", "45 300", "Chữ số hàng trăm là 3."),
   C(r"Sai số tương đối của phép đo $50\pm1$ (cm) không vượt quá", "2%", "1%", "5%", "0,2%", r"$\dfrac1{50}=0{,}02$."),
   C(r"Cho số gần đúng $a=23\,748\,023$ với độ chính xác $d=101$. Số quy tròn của $a$ là", r"$23\,748\,000$", r"$23\,750\,000$", r"$23\,748\,020$", r"$23\,747\,000$", "$d$ ở hàng trăm nên quy tròn đến hàng nghìn."),
   C(r"Giá trị gần đúng của $\sqrt5$ quy tròn đến hàng phần trăm là", "$2{,}24$", "$2{,}23$", "$2{,}2$", "$2{,}236$", r"$\sqrt5=2{,}236\ldots$"),
   C("Khi quy tròn số đến hàng phần mười, sai số tuyệt đối không vượt quá", "$0{,}05$", "$0{,}1$", "$0{,}5$", "$0{,}005$", "Nửa đơn vị của hàng quy tròn."),
   C("Kết quả đo chiều cao của một bạn là $165\\pm0{,}5$ cm. Độ chính xác là", "$0{,}5$ cm", "$165$ cm", "$1$ cm", "$165{,}5$ cm", "Số đứng sau dấu $\\pm$."),
   C("Để so sánh chất lượng của hai phép đo các đại lượng khác nhau, ta dùng", "sai số tương đối", "sai số tuyệt đối", "số đúng", "số quy tròn", "Sai số tương đối càng nhỏ, phép đo càng chính xác."),
  ], tf=[
   D(r"Chiều dài một cây cầu đo được $152\pm0{,}2$ (m).", (r"Số gần đúng là 152.", True, r"Dạng $a\pm d$."), (r"Sai số tuyệt đối không vượt quá 0,2 m.", True, r"$\Delta_a\le d$."), ("Chiều dài thực có thể là 152,3 m.", False, "Chiều dài thực thuộc $[151{,}8;152{,}2]$."), (r"Sai số tương đối không vượt quá 0,14%.", True, r"$\dfrac{0{,}2}{152}\approx0{,}13\%$.")),
   D("Xét số $x=12{,}3456$.", ("Quy tròn đến hàng phần mười được 12,3.", True, "Chữ số hàng phần trăm là 4."), ("Quy tròn đến hàng phần trăm được 12,35.", True, "Chữ số hàng phần nghìn là 5."), ("Quy tròn đến hàng đơn vị được 13.", False, "Được 12 vì chữ số hàng phần mười là 3."), ("Sai số tuyệt đối khi quy tròn đến hàng phần trăm là 0,0044.", True, "$|12{,}35-12{,}3456|$.")),
  ], sa=[
   S("Tính sai số tuyệt đối khi lấy 0,33 làm giá trị gần đúng của 0,325.", 0.005, "$|0{,}33-0{,}325|$."),
   S("Quy tròn 98 653 đến hàng trăm.", 98700, "Chữ số hàng chục là 5 nên tăng hàng trăm."),
   S(r"Phép đo $250\pm5$ (g) có sai số tương đối không vượt quá bao nhiêu phần trăm?", 2, r"$\dfrac5{250}=2\%$.", "%"),
  ]),
 bo("toan10-bai12-lt", "Bài tập luyện thêm", "Vừa", 40, mc=[
   C(r"Ba phép đo: $120\pm1$ m; $15\pm0{,}5$ m; $2\pm0{,}01$ m. Phép đo chính xác nhất là", r"$2\pm0{,}01$ m", r"$120\pm1$ m", r"$15\pm0{,}5$ m", "ba phép đo như nhau", "Sai số tương đối: 0,83%; 3,3%; 0,5%."),
   C(r"Cho $\bar a=17\,658\pm16$. Số quy tròn của 17 658 là", "17 700", "17 660", "17 600", "18 000", "$d=16$ ở hàng chục nên quy tròn đến hàng trăm."),
   C(r"Cho $\bar a=15{,}318\pm0{,}056$. Số quy tròn của 15,318 là", "$15{,}3$", "$15{,}32$", "$15$", "$15{,}4$", "$0{,}056$: chữ số khác 0 đầu tiên ở hàng phần trăm, quy tròn đến hàng phần mười."),
   C("Cạnh hình vuông đo được $10\\pm0{,}1$ cm. Chu vi thực thuộc đoạn", "$[39{,}6;40{,}4]$", "$[39{,}9;40{,}1]$", "$[39{,}8;40{,}2]$", "$[36;44]$", "$4\\cdot9{,}9$ đến $4\\cdot10{,}1$."),
   C(r"Dùng $3{,}14$ thay cho $\pi$ ($\pi=3{,}14159\ldots$), sai số tuyệt đối nhỏ hơn", "$0{,}002$", "$0{,}001$", "$0{,}0015$", "$0{,}0001$", r"$\pi-3{,}14=0{,}00159\ldots$"),
   C(r"Biết $\bar a=a\pm d$ với $\delta_a\le1\%$ và $a=400$. Độ chính xác $d$ nhiều nhất là", "$4$", "$1$", "$40$", "$0{,}4$", "$400\\cdot1\\%$."),
   C("Một máy đóng gói yêu cầu mỗi gói nặng $200\\pm3$ g. Gói nào <b>không</b> đạt yêu cầu?", "203,5 g", "197 g", "200,9 g", "202,8 g", "Phải thuộc $[197;203]$."),
   C("Số quy tròn của 0,0996 đến hàng phần nghìn là", "$0{,}100$", "$0{,}099$", "$0{,}1996$", "$0{,}09$", "Tăng 0,099 thêm 0,001."),
   C("Bốn bạn tính chu vi đường tròn đường kính 10 cm. Kết quả gần đúng nhất là", "31,42 cm", "31,4 cm", "31 cm", "31,5 cm", r"$10\pi=31{,}4159\ldots$"),
   C(r"Cho $\bar x=3\pm0{,}1$, $\bar y=5\pm0{,}2$. Tổng $\bar x+\bar y$ thuộc đoạn", "$[7{,}7;8{,}3]$", "$[7{,}9;8{,}1]$", "$[7{,}8;8{,}2]$", "$[7;9]$", "$2{,}9+4{,}8$ đến $3{,}1+5{,}2$."),
  ], tf=[
   D(r"Hai nhóm đo: nhóm 1 đo chiều dài sân trường $80\pm0{,}4$ m; nhóm 2 đo chiều dài quyển sách $24\pm0{,}2$ cm.", ("Sai số tuyệt đối của nhóm 1 không vượt quá 0,4 m.", True, "Theo cách viết."), ("Sai số tương đối của nhóm 1 không vượt quá 0,5%.", True, r"$\dfrac{0{,}4}{80}$."), ("Sai số tương đối của nhóm 2 không vượt quá 0,5%.", False, r"$\dfrac{0{,}2}{24}\approx0{,}83\%$."), ("Phép đo của nhóm 2 chính xác hơn vì 0,2 nhỏ hơn 0,4.", False, "Phải so sánh sai số tương đối.")),
   D(r"Biết $\sqrt2=1{,}41421356\ldots$", ("Quy tròn đến hàng phần trăm được 1,41.", True, "Chữ số tiếp theo là 4."), ("Quy tròn đến hàng phần nghìn được 1,414.", True, "Chữ số tiếp theo là 2."), ("Sai số khi lấy 1,41 nhỏ hơn 0,005.", True, "Khoảng 0,0042."), ("Lấy 1,42 cho sai số nhỏ hơn lấy 1,41.", False, "$|1{,}42-\\sqrt2|\\approx0{,}0058$.")),
  ], sa=[
   S(r"Một hình chữ nhật có các cạnh $2\pm0{,}1$ và $5\pm0{,}1$ (m). Diện tích thực lớn nhất có thể là bao nhiêu mét vuông?", 10.71, "$2{,}1\\cdot5{,}1$.", "m²"),
   S(r"Cho số gần đúng $a=12\,345$ với độ chính xác $d=30$. Viết số quy tròn của $a$.", 12300, "$d=30$ ở hàng chục nên quy tròn đến hàng trăm."),
   S("Kết quả đếm 1 giây của một đồng hồ sai lệch tối đa 0,001 giây. Sau 1 giờ, sai lệch tối đa là bao nhiêu giây?", 3.6, "$3600\\cdot0{,}001$.", "giây"),
  ], es=[
   E(r"Một tam giác có độ dài ba cạnh đo được $a=12\pm0{,}2$; $b=10{,}2\pm0{,}2$; $c=8\pm0{,}1$ (cm). Tính chu vi và đánh giá sai số tuyệt đối của kết quả.", r"$P=12+10{,}2+8=30{,}2$ cm. Sai số tuyệt đối không vượt quá $0{,}2+0{,}2+0{,}1=0{,}5$. Vậy chu vi là $30{,}2\pm0{,}5$ cm."),
   E(r"Cho $\bar a=\dfrac{17}{13}$. Tìm số gần đúng của $\bar a$ quy tròn đến hàng phần trăm và sai số tương đối tương ứng (làm tròn đến hàng phần trăm của phần trăm).", r"$\dfrac{17}{13}=1{,}30769\ldots\approx1{,}31$. $\Delta=|1{,}31-1{,}30769\ldots|\approx0{,}00231$.<br>$\delta\approx\dfrac{0{,}00231}{1{,}31}\approx0{,}18\%$."),
  ]),
 bo("toan10-bai12-vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
   C("Bán kính hình tròn đo được $10\\pm0{,}1$ cm. Diện tích thực thuộc đoạn", r"$[98{,}01\pi;102{,}01\pi]$", r"$[99\pi;101\pi]$", r"$[99{,}9\pi;100{,}1\pi]$", r"$[98\pi;102\pi]$", r"$\pi\cdot9{,}9^2$ đến $\pi\cdot10{,}1^2$."),
   C("Mỗi chai nước có thể tích $500\\pm2$ ml. Thùng 24 chai có tổng thể tích", "$12\\,000\\pm48$ ml", "$12\\,000\\pm2$ ml", "$12\\,000\\pm24$ ml", "$12\\,000\\pm50$ ml", "Sai số cộng dồn $24\\cdot2$."),
   C("Cân được một vật bằng ba cân khác nhau: $2{,}00\\pm0{,}02$; $2{,}03\\pm0{,}02$; $1{,}99\\pm0{,}03$ (kg). Khối lượng thực thuộc đoạn", "$[2{,}01;2{,}02]$", "$[1{,}96;2{,}05]$", "$[1{,}98;2{,}02]$", "$[2{,}01;2{,}05]$", "Giao của $[1{,}98;2{,}02]$, $[2{,}01;2{,}05]$, $[1{,}96;2{,}02]$."),
   C("Để sai số tuyệt đối khi thay $\\sqrt3$ bằng số quy tròn không quá 0,0005, chắc chắn đạt được khi quy tròn đến hàng", "phần nghìn", "phần mười", "phần trăm", "đơn vị", "Nửa đơn vị hàng phần nghìn là 0,0005."),
   C("Vận tốc tính từ quãng đường $100\\pm1$ m và thời gian $10\\pm0{,}1$ s có giá trị lớn nhất (m/s), làm tròn đến hàng phần trăm, là", "$10{,}20$", "$10{,}10$", "$10{,}00$", "$9{,}80$", r"$\dfrac{101}{9{,}9}\approx10{,}20$."),
   C("Một số sau khi quy tròn đến hàng chục được 350. Số nguyên ban đầu nhỏ nhất có thể là", "$345$", "$346$", "$340$", "$349$", "345 quy tròn đến hàng chục thành 350."),
  ], tf=[
   D("Một mảnh đất hình chữ nhật có chiều dài $50\\pm0{,}5$ m, chiều rộng $20\\pm0{,}5$ m, giá đất 10 triệu đồng/m².", ("Diện tích tính theo số gần đúng là 1000 m².", True, "$50\\cdot20$."), ("Diện tích thực nhỏ nhất có thể là 965,25 m².", True, "$49{,}5\\cdot19{,}5$."), ("Diện tích thực lớn nhất có thể là 1035,25 m².", True, "$50{,}5\\cdot20{,}5$."), ("Chênh lệch giá trị mảnh đất giữa hai trường hợp trên là 70 triệu đồng.", False, "$70$ m² $\\cdot10=700$ triệu đồng.")),
  ], sa=[
   S("Một hãng ghi dung tích bình là $20\\pm0{,}3$ lít. Mua 5 bình thì dung tích thực ít nhất là bao nhiêu lít?", 98.5, "$5\\cdot19{,}7$.", "lít"),
   S("Có bao nhiêu số nguyên khi quy tròn đến hàng trăm được 1200?", 100, "Từ 1150 đến 1249."),
   S(r"Cạnh hình lập phương đo được $5\pm0{,}1$ cm. Thể tích thực lớn nhất có thể là bao nhiêu xăng-ti-mét khối (làm tròn đến hàng phần mười)?", 132.7, "$5{,}1^3=132{,}651$.", "cm³"),
  ], es=[
   E("Đo chiều cao cột cờ bằng cách đứng cách chân cột đúng 20 m, góc nâng đo được $30^\\circ\\pm1^\\circ$ (mắt ngang chân cột). Chiều cao thực thuộc khoảng nào? Biết $\\tan29^\\circ\\approx0{,}554$, $\\tan31^\\circ\\approx0{,}601$.", "$h=20\\tan\\alpha$, với $29^\\circ\\le\\alpha\\le31^\\circ$ thì $h$ tăng theo $\\alpha$: từ $20\\cdot0{,}554=11{,}08$ m đến $20\\cdot0{,}601=12{,}02$ m. Vậy chiều cao khoảng từ 11,1 m đến 12,0 m."),
   E(r"Chứng minh: nếu $\bar x=x\pm d_1$ và $\bar y=y\pm d_2$ thì sai số tuyệt đối của $x-y$ (so với $\bar x-\bar y$) không vượt quá $d_1+d_2$.", r"$|(x-y)-(\bar x-\bar y)|=|(x-\bar x)+(\bar y-y)|\le|x-\bar x|+|y-\bar y|\le d_1+d_2$."),
   E("Một bạn đo bề dày của tờ giấy bằng cách đo chồng 200 tờ được $20\\pm0{,}5$ mm. Tính bề dày một tờ kèm độ chính xác, và so sánh với việc đo trực tiếp một tờ bằng thước có độ chính xác 0,5 mm.", "Bề dày một tờ: $\\dfrac{20\\pm0{,}5}{200}=0{,}1\\pm0{,}0025$ mm, sai số tương đối không quá 2,5%.<br>Đo trực tiếp có độ chính xác 0,5 mm, lớn gấp 5 lần bề dày tờ giấy nên kết quả không dùng được."),
  ]),
]
