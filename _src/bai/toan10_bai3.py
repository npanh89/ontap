# Toan 10 (KNTT, tap 1) - Bai 3. Bat phuong trinh bac nhat hai an: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai3"
H1 = ve((-1, 5), (-1, 4), do=[(lambda x: 3 - x, -1, 4)], diem=[(3, 0, "", "b"), (0, 3, "", "l")], to=[[(-1, -1), (4, -1), (-1, 4)]])
H2 = ve((-2, 4), (-3, 3), dut=[((-1, -3), (2, 3))], diem=[(0, -1, "", "l")], rong=[(.5, 0)], to=[[(-1, -3), (2, 3), (-2, 3), (-2, -3)]])
PHIEU = [
 chon("kn", "Hoạt động 1. Bất phương trình bậc nhất hai ẩn", "Vé xem phim: trẻ em 50 nghìn đồng, người lớn 100 nghìn đồng. Rạp có lãi khi doanh thu ít nhất 20 triệu đồng. Gọi $x$ là số vé trẻ em, $y$ là số vé người lớn bán được.",
      "<p>a) Doanh thu (nghìn đồng) là [[50x + 100y|100x + 50y|150xy]].</p><p>b) Điều kiện để rạp có lãi: [[50x + 100y ≥ 20 000|50x + 100y ≤ 20 000|50x + 100y > 20]].</p><p>c) Nếu bán 200 vé trẻ em và 150 vé người lớn thì doanh thu là [[25 000|20 000|35 000]] nghìn đồng, rạp [[có lãi|không có lãi]]. Ta nói cặp số $(200;150)$ là một [[nghiệm|ẩn]] của bất phương trình.</p>",
      r"Ghi nhớ: bất phương trình bậc nhất hai ẩn $x$, $y$ có dạng $ax+by\le c$ (hoặc $\ge$, $\lt$, $\gt$), với $a$, $b$ không đồng thời bằng 0. Cặp $(x_0;y_0)$ làm cho bất đẳng thức đúng là một nghiệm. Bất phương trình bậc nhất hai ẩn có vô số nghiệm.", "I. Hình thành kiến thức"),
 chon("bd", "Hoạt động 2. Biểu diễn miền nghiệm", "Biểu diễn miền nghiệm của bất phương trình $x+y\\le3$." + H1,
      "<p>Bước 1. Vẽ đường thẳng $d:x+y=3$ qua $(3;0)$ và [[(0; 3)|(0; −3)|(3; 3)]].</p><p>Bước 2. Lấy điểm $O(0;0)$ không thuộc $d$, tính $0+0=0$. Vì $0\\le3$ là [[đúng|sai]] nên $O$ [[thuộc|không thuộc]] miền nghiệm.</p><p>Bước 3. Miền nghiệm là nửa mặt phẳng bờ $d$ [[chứa|không chứa]] điểm $O$, [[kể cả|không kể]] đường thẳng $d$ (phần tô màu).</p>",
      r"Với dấu $\lt$ hoặc $\gt$ thì bỏ đi bờ $d$, thường vẽ bằng nét đứt. Nếu $c=0$ thì $d$ đi qua $O$, ta chọn điểm khác, chẳng hạn $(1;0)$ hoặc $(0;1)$."),
 chon("l1", "Bài 1. Nhận biết", "Chọn câu trả lời đúng.", hang(("a) $2x-3y\\lt5$", "[[Là bất phương trình bậc nhất hai ẩn|Không phải]]"), ("b) $x^2+y\\ge1$", "[[Không phải|Là bất phương trình bậc nhất hai ẩn]]"), ("c) $3x\\le7+y$", "[[Là bất phương trình bậc nhất hai ẩn|Không phải]]"), ("d) $(1;-1)$ với $2x-3y\\lt5$", "[[không là nghiệm|là nghiệm]]"), ("e) $(0;2)$ với $2x-3y\\lt5$", "[[là nghiệm|không là nghiệm]]")), "Câu d: $2+3=5$, mà $5\\lt5$ sai.", "II. Luyện tập"),
 viet("l2", "Bài 2. Biểu diễn miền nghiệm", "Biểu diễn miền nghiệm của bất phương trình $2x-y\\lt1$ trên mặt phẳng tọa độ.", "Vẽ $d:2x-y=1$ (nét đứt) qua $(0;-1)$ và $\\left(\\dfrac12;0\\right)$. Thay $O$: $0\\lt1$ đúng, nên miền nghiệm là nửa mặt phẳng bờ $d$ chứa $O$, không kể $d$ (phần tô màu)." + H2),
 viet("vd", "Bài 3. Gói cước điện thoại", "Phí gọi nội mạng là 1 nghìn đồng/phút, ngoại mạng là 2 nghìn đồng/phút. Bạn Nam muốn số tiền gọi trong tháng không quá 200 nghìn đồng. Gọi $x$, $y$ là số phút gọi nội mạng, ngoại mạng.<br>a) Viết bất phương trình biểu thị điều kiện trên.<br>b) Nam gọi 80 phút nội mạng và 70 phút ngoại mạng thì có vượt mức không?<br>c) Nếu đã gọi 50 phút ngoại mạng thì gọi nội mạng được nhiều nhất bao nhiêu phút?",
      "a) $x+2y\\le200$ (với $x\\ge0$, $y\\ge0$).<br>b) $80+2\\cdot70=220\\gt200$: vượt mức.<br>c) $x+100\\le200\\Leftrightarrow x\\le100$: nhiều nhất 100 phút.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai3-cb", "Bài tập cơ bản", "Cơ bản", 35, mc=[
   C("Bất phương trình nào là bất phương trình bậc nhất hai ẩn?", "$3x-2y\\gt1$", "$x^2+y\\lt2$", "$xy\\ge4$", "$x+\\dfrac1y\\le0$", "Chỉ $3x-2y\\gt1$ có dạng $ax+by\\gt c$."),
   C("Cặp số nào là nghiệm của bất phương trình $x+2y\\lt4$?", "$(1;1)$", "$(4;0)$", "$(0;3)$", "$(2;1)$", "$1+2=3\\lt4$. Các cặp kia cho 4, 6, 4."),
   C("Cặp số nào <b>không</b> là nghiệm của $2x-y\\ge3$?", "$(1;0)$", "$(2;1)$", "$(3;-1)$", "$(0;-3)$", "$2\\cdot1-0=2\\lt3$."),
   C("Điểm $O(0;0)$ thuộc miền nghiệm của bất phương trình nào?", "$x-3y+2\\gt0$", "$x+y\\gt1$", "$2x-y\\le-1$", "$x+5y\\lt0$", "Thay $(0;0)$: $2\\gt0$ đúng."),
   C("Miền nghiệm của $x-y\\gt2$ là nửa mặt phẳng bờ $x-y=2$", "không chứa $O$, không kể bờ", "chứa $O$, không kể bờ", "không chứa $O$, kể cả bờ", "chứa $O$, kể cả bờ", "$0\\gt2$ sai và dấu là $\\gt$."),
   C("Số nghiệm của một bất phương trình bậc nhất hai ẩn là", "vô số", "$0$", "$1$", "$2$", "Miền nghiệm là cả một nửa mặt phẳng."),
   C("Bất phương trình $3x\\gt y-5$ viết lại dạng $ax+by\\gt c$ là", "$3x-y\\gt-5$", "$3x+y\\gt-5$", "$3x-y\\gt5$", "$3x+y\\gt5$", "Chuyển $y$ sang vế trái."),
   C("Phần tô màu (kể cả bờ) là miền nghiệm của bất phương trình nào?" + H1, "$x+y\\le3$", "$x+y\\ge3$", "$x-y\\le3$", "$x+y\\lt3$", "Đường thẳng qua $(3;0)$, $(0;3)$; phần chứa $O$; kể cả bờ."),
   C("Điểm nào thuộc đường thẳng bờ của miền nghiệm $2x+3y\\le6$?", "$(3;0)$", "$(2;1)$", "$(0;3)$", "$(1;1)$", "$2\\cdot3+0=6$."),
   C("Mỗi quyển vở 8 nghìn đồng, mỗi cây bút 5 nghìn đồng. Lan có 100 nghìn đồng, mua $x$ vở, $y$ bút. Điều kiện là", "$8x+5y\\le100$", "$8x+5y\\ge100$", "$5x+8y\\le100$", "$x+y\\le100$", "Tổng tiền không vượt quá 100 nghìn đồng."),
   C("Cho $3x+y\\ge6$. Với $x=1$, giá trị $y$ nhỏ nhất thỏa mãn là", "$3$", "$6$", "$2$", "$9$", "$y\\ge6-3=3$."),
   C("Miền nghiệm của bất phương trình $x\\ge2$ trên mặt phẳng tọa độ là", "nửa mặt phẳng bên phải đường thẳng $x=2$, kể cả bờ", "nửa mặt phẳng bên trái đường thẳng $x=2$", "nửa mặt phẳng phía trên đường thẳng $y=2$", "đường thẳng $x=2$", "$x\\ge2$ là $x+0y\\ge2$."),
  ], tf=[
   D("Cho bất phương trình $2x-3y\\le6$.", ("$(0;0)$ là một nghiệm.", True, "$0\\le6$."), ("$(3;0)$ là một nghiệm.", True, "$6\\le6$ đúng."), ("$(4;-1)$ là một nghiệm.", False, "$8+3=11\\gt6$."), ("Miền nghiệm không kể bờ.", False, "Dấu $\\le$ nên kể cả bờ.")),
   D("Phần tô màu, không kể bờ nét đứt, là miền nghiệm của một bất phương trình." + H2, ("Đường thẳng bờ đi qua $(0;-1)$.", True, "Nhìn hình."), ("Điểm $O$ thuộc miền nghiệm.", True, "$O$ nằm trong phần tô màu."), ("Đường thẳng bờ có phương trình $2x-y=1$.", True, "Qua $(0;-1)$ và $\\left(\\dfrac12;0\\right)$."), ("Bất phương trình đó là $2x-y\\gt1$.", False, "Tại $O$: $0\\lt1$ nên là $2x-y\\lt1$.")),
  ], sa=[
   S("Có bao nhiêu số nguyên dương $y$ để $(2;y)$ là nghiệm của $3x+2y\\lt15$?", 4, "$6+2y\\lt15\\Leftrightarrow y\\lt4{,}5$: $y\\in\\{1;2;3;4\\}$."),
   S("Tìm số nguyên $m$ nhỏ nhất để $(1;-2)$ là nghiệm của $x-3y\\le m$.", 7, "$1+6=7\\le m$."),
   S("Một thang máy chở tối đa 600 kg. Trung bình mỗi người lớn 60 kg, mỗi trẻ em 30 kg. Đã có 7 người lớn thì chở thêm được nhiều nhất bao nhiêu trẻ em?", 6, "$420+30y\\le600\\Leftrightarrow y\\le6$."),
  ]),
 bo("toan10-bai3-lt", "Bài tập luyện thêm", "Vừa", 40, mc=[
   C("Miền nghiệm của $-x+2y\\gt0$ chứa điểm nào?", "$(1;1)$", "$(2;1)$", "$(3;1)$", "$(0;0)$", "$-1+2=1\\gt0$."),
   C("Hai điểm $A(1;2)$ và $B(3;-1)$ có vị trí thế nào đối với đường thẳng $x-y=1$?", "nằm về hai phía", "nằm cùng một phía", "đều thuộc đường thẳng", "$A$ thuộc đường thẳng", "$1-2=-1\\lt1$ còn $3+1=4\\gt1$."),
   C("Bất phương trình $2(x-y)+1\\ge x+3$ tương đương với", "$x-2y\\ge2$", "$x-2y\\ge4$", "$3x-2y\\ge2$", "$x+2y\\ge2$", "$2x-2y+1-x-3\\ge0\\Leftrightarrow x-2y\\ge2$."),
   C("Đường thẳng đi qua $(4;0)$ và $(0;2)$ chia mặt phẳng. Nửa mặt phẳng chứa $O$, kể cả bờ, là miền nghiệm của", "$x+2y\\le4$", "$x+2y\\ge4$", "$2x+y\\le4$", "$x+2y\\lt4$", "Đường thẳng $\\dfrac x4+\\dfrac y2=1\\Leftrightarrow x+2y=4$; $O$: $0\\le4$."),
   C("Tìm $m$ để $(m;1)$ là nghiệm của $2x+3y\\lt9$.", "$m\\lt3$", "$m\\gt3$", "$m\\le3$", "$m\\lt6$", "$2m+3\\lt9$."),
   C("Miền nghiệm của bất phương trình $x+y\\gt0$ và $x+y\\lt0$", "không có điểm chung", "có chung đường thẳng $x+y=0$", "trùng nhau", "có chung điểm $O$", "Hai nửa mặt phẳng đối nhau, đều không kể bờ."),
   C("Cửa hàng bán $x$ kg cam lãi 10 nghìn đồng/kg và $y$ kg táo lãi 15 nghìn đồng/kg. Muốn lãi ít nhất 600 nghìn đồng thì", "$2x+3y\\ge120$", "$2x+3y\\le120$", "$3x+2y\\ge120$", "$2x+3y\\ge600$", "$10x+15y\\ge600$, chia hai vế cho 5."),
   C("Số cặp số tự nhiên $(x;y)$ thỏa mãn $x+y\\le2$ là", "$6$", "$3$", "$4$", "$5$", "$(0;0),(0;1),(0;2),(1;0),(1;1),(2;0)$."),
   C("Bất phương trình nào có miền nghiệm chứa cả hai điểm $(0;0)$ và $(2;3)$?", "$x-y\\gt-2$", "$x+y\\lt5$", "$2x-y\\gt0$", "$x\\gt y$", "$0\\gt-2$ và $-1\\gt-2$ đều đúng."),
   C("Để $(x;y)=(5;k)$ <b>không</b> là nghiệm của $x-2y\\ge1$ thì", "$k\\gt2$", "$k\\ge2$", "$k\\lt2$", "$k\\le2$", "$5-2k\\lt1\\Leftrightarrow k\\gt2$."),
  ], tf=[
   D("Một xe tải chở được tối đa 2 tấn. Mỗi bao gạo nặng 50 kg, mỗi bao ngô nặng 40 kg. Gọi $x$, $y$ là số bao gạo, bao ngô.", ("Điều kiện tải trọng là $5x+4y\\le200$.", True, "$50x+40y\\le2000$, chia 10."), ("Xe chở được 20 bao gạo và 25 bao ngô.", True, "$1000+1000=2000$."), ("Xe chở được 30 bao gạo và 15 bao ngô.", False, "$1500+600=2100\\gt2000$."), ("Nếu không chở gạo, xe chở được nhiều nhất 50 bao ngô.", True, "$40y\\le2000\\Leftrightarrow y\\le50$.")),
   D("Cho đường thẳng $d:3x-4y=12$.", ("$d$ cắt trục hoành tại $(4;0)$.", True, "$y=0\\Rightarrow x=4$."), ("$d$ cắt trục tung tại $(0;3)$.", False, "$x=0\\Rightarrow y=-3$."), ("$O$ thuộc miền nghiệm của $3x-4y\\lt12$.", True, "$0\\lt12$."), ("$(1;-1)$ và $O$ nằm cùng phía đối với $d$.", True, "$3+4=7\\lt12$ và $0\\lt12$.")),
  ], sa=[
   S("Có bao nhiêu cặp số nguyên dương $(x;y)$ thỏa mãn $2x+y\\le6$?", 6, "$x=1$: $y\\le4$ (4 cặp); $x=2$: $y\\le2$ (2 cặp). Tổng 6."),
   S("Diện tích phần miền nghiệm của $x+2y\\le8$ nằm trong góc phần tư thứ nhất bằng bao nhiêu?", 16, "Tam giác có đỉnh $O$, $(8;0)$, $(0;4)$: $\\dfrac12\\cdot8\\cdot4=16$."),
   S("Mỗi giờ làm thêm ở quán A được 25 nghìn đồng, ở quán B được 30 nghìn đồng. Mai đã làm 10 giờ ở quán A. Cần làm ở quán B ít nhất bao nhiêu giờ để được ít nhất 700 nghìn đồng?", 15, "$250+30y\\ge700\\Leftrightarrow y\\ge15$."),
   S("Tìm số nguyên $m$ lớn nhất để điểm $(m;2m)$ thuộc miền nghiệm của $x+3y\\lt30$.", 4, "$7m\\lt30\\Leftrightarrow m\\lt4{,}28\\ldots$"),
  ], es=[
   E("Biểu diễn miền nghiệm của bất phương trình $x-2y\\ge-2$.", "Vẽ $d:x-2y=-2$ qua $(-2;0)$ và $(0;1)$. Thay $O$: $0\\ge-2$ đúng. Miền nghiệm là nửa mặt phẳng bờ $d$ chứa $O$, kể cả $d$ (phần tô màu)." + ve((-3, 4), (-2, 3), do=[(lambda x: (x + 2) / 2, -3, 4)], diem=[(-2, 0, "", "b"), (0, 1, "", "l")], to=[[(-3, -.5), (4, 3), (4, -2), (-3, -2)]])),
   E("Trong 1 kg thịt bò có khoảng 200 g protein, 1 kg cá có khoảng 180 g protein. Một người cần ít nhất 60 g protein mỗi ngày từ hai loại này. Gọi $x$, $y$ (kg) là lượng thịt bò và cá mỗi ngày.<br>a) Viết bất phương trình.<br>b) Ăn 0,1 kg thịt bò và 0,2 kg cá có đủ không? Nếu chưa đủ, cần ăn thêm ít nhất bao nhiêu kg thịt bò?", "a) $200x+180y\\ge60\\Leftrightarrow10x+9y\\ge3$.<br>b) $200\\cdot0{,}1+180\\cdot0{,}2=20+36=56\\lt60$: chưa đủ. Thiếu 4 g, cần thêm $4:200=0{,}02$ kg thịt bò."),
  ]),
 bo("toan10-bai3-vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
   C("Tìm $m$ để hai điểm $A(1;1)$, $B(2;-3)$ nằm về hai phía của đường thẳng $x+y=m$.", "$-1\\lt m\\lt2$", "$m\\gt2$", "$m\\lt-1$", "$-1\\le m\\le2$", "Giá trị của $x+y$ tại $A$ là 2, tại $B$ là $-1$; $m$ nằm giữa hai giá trị."),
   C("Mọi nghiệm của $x+y\\le1$ đều là nghiệm của bất phương trình nào?", "$x+y\\le3$", "$x+y\\le0$", "$x-y\\le1$", "$2x+2y\\le1$", "$x+y\\le1\\le3$."),
   C("Miền nghiệm của bất phương trình $|x+y|\\le2$ là", "dải nằm giữa hai đường thẳng song song, kể cả hai bờ", "một nửa mặt phẳng", "một hình vuông", "một đường thẳng", "$-2\\le x+y\\le2$: nằm giữa $x+y=-2$ và $x+y=2$."),
   C("Cho $3x+2y\\le12$, $x\\ge0$, $y\\ge0$. Số điểm có tọa độ nguyên trên đoạn bờ nối $(4;0)$ và $(0;6)$ là", "$3$", "$2$", "$4$", "$5$", "$(4;0)$, $(2;3)$, $(0;6)$."),
   C("Taxi tính 12 nghìn đồng mỗi km và 2 nghìn đồng mỗi phút chờ. Khách có 150 nghìn đồng, đi 10 km. Thời gian chờ tối đa là", "15 phút", "12 phút", "30 phút", "10 phút", "$120+2y\\le150\\Leftrightarrow y\\le15$."),
   C("Tìm $m$ để mọi điểm $(t;2t)$ ($t$ là số thực) đều thuộc miền nghiệm của $2x-y\\lt m$.", "$m\\gt0$", "$m\\ge0$", "$m\\lt0$", "$m\\gt2$", "$2t-2t=0\\lt m$."),
  ], tf=[
   D("Một bạn có 60 phút để làm bài, mỗi câu trắc nghiệm mất 2 phút, mỗi câu tự luận mất 10 phút. Gọi $x$, $y$ là số câu trắc nghiệm, tự luận làm được.", ("$x+5y\\le30$.", True, "$2x+10y\\le60$."), ("Làm được 10 câu trắc nghiệm và 4 câu tự luận.", True, "$20+40=60$."), ("Làm được 3 câu tự luận thì làm được nhiều nhất 15 câu trắc nghiệm.", True, "$x\\le15$."), ("Làm được 12 câu trắc nghiệm thì làm được nhiều nhất 4 câu tự luận.", False, "$5y\\le18\\Rightarrow y\\le3$.")),
  ], sa=[
   S("Có bao nhiêu cặp số tự nhiên $(x;y)$ thỏa mãn $2x+3y\\le12$?", 19, "$y=0$: 7; $y=1$: 5; $y=2$: 4; $y=3$: 2; $y=4$: 1. Tổng 19."),
   S("Tìm số nguyên $m$ nhỏ nhất để miền nghiệm của $x+y\\le m$ chứa hình chữ nhật có các đỉnh $(1;1)$, $(5;1)$, $(5;4)$, $(1;4)$.", 9, "Giá trị lớn nhất của $x+y$ trên hình chữ nhật là $5+4=9$."),
   S("Cho đường thẳng $d:x+2y=m$. Có bao nhiêu số nguyên $m$ để $d$ cắt đoạn thẳng $AB$ với $A(0;1)$, $B(4;3)$ (kể cả tại đầu mút)?", 9, "Tại $A$: 2; tại $B$: 10. $2\\le m\\le10$: 9 số."),
  ], es=[
   E("Nhóm bạn có 500 nghìn đồng để mua nước và bánh: mỗi chai nước 10 nghìn đồng, mỗi cái bánh 15 nghìn đồng. Nhóm có 18 người, mỗi người cần một chai nước.<br>a) Viết bất phương trình theo số chai nước $x$ và số bánh $y$.<br>b) Mua đúng 18 chai nước thì mỗi người có được ít nhất một cái bánh không? Mua được nhiều nhất bao nhiêu cái bánh?", "a) $10x+15y\\le500\\Leftrightarrow2x+3y\\le100$.<br>b) $x=18$: $36+3y\\le100\\Leftrightarrow y\\le21{,}3$. Mua được nhiều nhất 21 cái bánh, đủ mỗi người một cái."),
   E("Chứng minh rằng nếu $A(x_1;y_1)$ và $B(x_2;y_2)$ đều là nghiệm của $ax+by\\le c$ thì trung điểm $M$ của $AB$ cũng là nghiệm.", "Ta có $ax_1+by_1\\le c$ và $ax_2+by_2\\le c$. Cộng lại rồi chia 2: $a\\cdot\\dfrac{x_1+x_2}2+b\\cdot\\dfrac{y_1+y_2}2\\le c$. Vậy tọa độ $M$ thỏa mãn bất phương trình."),
   E("Hai cửa hàng cho thuê xe đạp. Cửa hàng A: 20 nghìn đồng/giờ. Cửa hàng B: 50 nghìn đồng cố định và 10 nghìn đồng/giờ. Gọi $x$ là số giờ, $y$ (nghìn đồng) là số tiền có. Viết điều kiện để số tiền $y$ đủ thuê $x$ giờ ở mỗi cửa hàng. Với $y=130$, nên thuê ở đâu để đi được lâu hơn?", "Cửa hàng A: $20x\\le y$. Cửa hàng B: $50+10x\\le y$.<br>$y=130$: ở A được $x\\le6{,}5$ giờ; ở B được $x\\le8$ giờ. Nên thuê ở cửa hàng B."),
  ]),
]
