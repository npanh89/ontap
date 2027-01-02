from k9 import bai
B = bai(46, "Đột biến nhiễm sắc thể", "🧩", """
✂️ | Đột biến cấu trúc | Mất, lặp, đảo, chuyển đoạn
➕ | Đột biến số lượng | Lệch bội và đa bội
⚠️ | Tác hại | Hội chứng Down, Turner, tiếng mèo kêu
🍉 | Ứng dụng | Dưa hấu không hạt, giống cây đa bội
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Đột biến cấu trúc NST
NST ban đầu mang các đoạn ABCDE, tâm động, FGH. Hình 1 đến hình 3 là NST sau đột biến.{{doan(("Ban đầu","ABCDE*FGH"),("Hình 1","ABDE*FGH"),("Hình 2","ABCBCDE*FGH"),("Hình 3","ADCBE*FGH"))}}
% Mất đoạn | Lặp đoạn | Đảo đoạn | Chuyển đoạn
* Hình 1: thiếu đoạn C :: Mất đoạn
* Hình 2: đoạn BC có hai lần :: Lặp đoạn
* Hình 3: đoạn BCD quay ngược thành DCB :: Đảo đoạn
* Một đoạn của NST này gắn sang NST khác :: Chuyển đoạn
! đột biến cấu trúc NST là những biến đổi trong cấu trúc của NST, gồm mất đoạn, lặp đoạn, đảo đoạn, chuyển đoạn.
@ Hoạt động 2. Đột biến số lượng NST
: a) Đột biến số lượng NST gồm [[lệch bội và đa bội|mất đoạn và lặp đoạn|đảo đoạn và chuyển đoạn]].
: b) Lệch bội là sự thay đổi số lượng NST ở [[một hoặc một số cặp|tất cả các cặp]]. Ví dụ 2n + 1, 2n − 1.
: c) Đa bội là tế bào có bộ NST là bội số của n và [[lớn hơn 2n|nhỏ hơn 2n|bằng 2n]]. Ví dụ 3n, 4n.
: d) Thể lệch bội sinh ra do [[một hoặc vài cặp NST không phân li|tất cả NST nhân đôi bình thường]] khi giảm phân.
! đột biến NST có thể phát sinh do tác nhân vật lí (tia phóng xạ, tia UV), hóa học, sinh học (virus) hoặc rối loạn trong tế bào.
@ Hoạt động 3. Ý nghĩa và tác hại
% Có lợi | Có hại
* Mất đoạn NST số 5 gây hội chứng tiếng mèo kêu :: Có hại
* Ba NST số 21 gây hội chứng Down :: Có hại
* Chuyển đoạn giữa NST số 9 và số 22 gây một dạng ung thư máu :: Có hại
* Dưa hấu tam bội không hạt, quả to :: Có lợi
* Lặp đoạn làm tăng hoạt tính enzyme amylase ở lúa mạch :: Có lợi
! phần lớn đột biến NST có hại vì phá vỡ sự cân bằng của hệ gene; một số có lợi, là nguyên liệu cho tiến hóa và chọn giống.
@@ II. Luyện tập
@ Bài 1. Tính số NST trong tế bào
Ngô có 2n = 20.
% 19 | 21 | 30 | 40
* Thể 2n + 1 :: 21
* Thể 2n − 1 :: 19
* Thể tam bội 3n :: 30
* Thể tứ bội 4n :: 40
@ Bài 2. Gọi tên
: a) Người có 47 NST, trong đó có ba NST số 21 mắc hội chứng [[Down|Turner|tiếng mèo kêu]].
: b) Nữ chỉ có một NST X (45 NST) mắc hội chứng [[Turner|Down|Klinefelter]].
: c) Thể có 3n thường [[bất thụ, quả không hạt|sinh sản rất mạnh]] vì giảm phân bị rối loạn.
@w Bài 3. Giải thích
Vì sao thể đa bội ở thực vật thường có lá to, quả to, chống chịu tốt?
> Tế bào đa bội có lượng DNA tăng gấp nhiều lần nên tổng hợp chất hữu cơ mạnh hơn, tế bào to, cơ quan sinh dưỡng to, phát triển khỏe, chống chịu tốt.
@@ III. Vận dụng
@w Bài 4. Phòng tránh
Nêu ba việc làm giúp hạn chế phát sinh đột biến NST ở người.
> Tránh tiếp xúc tia phóng xạ, tia UV mạnh, hóa chất độc hại, thuốc trừ sâu; không hút thuốc, không lạm dụng thuốc; giữ môi trường sạch; phụ nữ nên sinh con ở độ tuổi thích hợp (trước 35) và khám sàng lọc trước sinh.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Đột biến cấu trúc NST <b>không</b> gồm dạng nào?
= Đa bội
- Mất đoạn
- Lặp đoạn
- Đảo đoạn
> Đa bội là đột biến số lượng NST.
? NST ABCDE•FGH bị đột biến thành ABCDE•FG. Đây là dạng
= mất đoạn
- lặp đoạn
- đảo đoạn
- chuyển đoạn
> Thiếu đoạn H.
? NST ABCDE•FGH thành ABCBCDE•FGH là dạng
= lặp đoạn
- mất đoạn
- đảo đoạn
- thay thế
> Đoạn BC lặp lại.
? NST ABCDE•FGH thành ADCBE•FGH là dạng
= đảo đoạn
- mất đoạn
- lặp đoạn
- chuyển đoạn
> Đoạn BCD quay 180° thành DCB.
? Một đoạn NST số 9 gắn sang NST số 22 là đột biến
= chuyển đoạn
- lệch bội
- đảo đoạn
- đa bội
> Trao đổi đoạn giữa hai NST không tương đồng.
? Hình vẽ cho thấy dạng đột biến nào?{{doan(("Ban đầu","MNO*PQR"),("Sau","MNOO*PQR"))}}
= Lặp đoạn
- Mất đoạn
- Đảo đoạn
- Lệch bội
> Đoạn O xuất hiện hai lần liền nhau.
? Thể lệch bội có bộ NST nào sau đây?
= 2n + 1
- 3n
- 4n
- 2n
> Chỉ thay đổi số lượng ở một cặp NST.
? Thể tam bội có bộ NST
= 3n
- 2n + 1
- 2n − 1
- 4n
> Mỗi nhóm NST tương đồng có 3 chiếc.
? Người mắc hội chứng Down có
= 3 NST số 21
- 1 NST số 21
- 3 NST số 5
- 1 NST X
> Tổng số NST là 47.
? Hội chứng tiếng mèo kêu do
= mất một đoạn ở NST số 5
- thừa một NST số 5
- lặp một đoạn NST số 21
- thiếu một NST X
> Trẻ có tiếng khóc như mèo kêu, trí tuệ kém phát triển.
? Hội chứng Turner ở nữ do
= chỉ có một NST X
- có ba NST X
- có ba NST số 21
- mất đoạn NST số 5
> Bộ NST 2n − 1 = 45.
? Tác nhân nào có thể gây đột biến NST?
= Tia phóng xạ
- Nước sạch
- Khí oxygen trong không khí
- Ánh sáng đèn đọc sách
> Tia phóng xạ làm đứt gãy NST hoặc rối loạn phân li.
? Dưa hấu không hạt thường là thể
= tam bội
- lưỡng bội
- đơn bội
- lệch bội 2n − 1
> Thể 3n giảm phân rối loạn nên không tạo hạt.
? Thể đa bội thường gặp ở
= thực vật
- động vật có vú
- người
- chim
> Ở động vật bậc cao, đa bội thường gây chết hoặc rất hiếm.
? Chất thường dùng để gây đa bội ở cây trồng bằng cách ức chế hình thành thoi phân bào là
= colchicine
- muối ăn
- đường glucose
- vitamin C
> NST nhân đôi nhưng không phân li nên số NST tăng gấp đôi.
?ds Xét đột biến cấu trúc NST.
+ Có thể làm thay đổi số lượng gene trên NST. > Mất đoạn, lặp đoạn.
- Làm thay đổi số lượng NST trong tế bào. > Đó là đột biến số lượng.
+ Mất đoạn lớn thường gây hại nặng hoặc gây chết. > Do mất nhiều gene.
+ Đảo đoạn làm thay đổi trật tự gene. > Số gene có thể không đổi.
?ds Xét đột biến số lượng NST.
+ Thể một có 2n − 1 NST. > Thiếu một chiếc ở một cặp.
- Thể ba là 3n. > Thể ba là 2n + 1; 3n là thể tam bội.
+ Thể tứ bội có 4n NST. > Là thể đa bội chẵn.
- Mọi đột biến số lượng NST đều có lợi. > Phần lớn gây hại.
?ds Xét hội chứng Down.
+ Người bệnh có 47 NST. > 2n + 1.
- Là đột biến cấu trúc NST số 21. > Là đột biến số lượng (thừa một NST số 21).
+ Nguy cơ tăng khi mẹ sinh con ở tuổi cao. > Đặc biệt sau 35 tuổi.
+ Có thể phát hiện qua sàng lọc trước sinh. > Giúp gia đình được tư vấn sớm.
?tl Nêu khái niệm và các dạng đột biến cấu trúc NST, mỗi dạng cho biết điều gì xảy ra với đoạn NST.
> Là những biến đổi trong cấu trúc NST. Mất đoạn: một đoạn bị mất đi. Lặp đoạn: một đoạn lặp lại một hay nhiều lần. Đảo đoạn: một đoạn đứt ra, quay 180° rồi gắn lại. Chuyển đoạn: một đoạn chuyển sang vị trí khác trên cùng NST hoặc sang NST khác.
?tl Phân biệt thể lệch bội và thể đa bội.
> Lệch bội: thay đổi số lượng NST ở một hoặc một số cặp (2n + 1, 2n − 1), thường gây hại, gặp ở cả động vật và thực vật.<br>Đa bội: số NST là bội của n và lớn hơn 2n (3n, 4n), phổ biến ở thực vật, cơ quan sinh dưỡng to, chống chịu tốt.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cà chua 2n = 24. Thể ba có số NST là
= 25
- 36
- 23
- 27
> 2n + 1 = 25.
? Cà chua 2n = 24. Thể tam bội có số NST là
= 36
- 25
- 48
- 27
> 3n = 3 · 12 = 36.
? Một loài có thể tứ bội 4n = 56. Bộ NST lưỡng bội của loài là
= 28
- 14
- 56
- 112
> n = 14, 2n = 28.
? Cây lưỡng bội có 2n = 14. Một cây có 42 NST là thể
= lục bội 6n
- tam bội 3n
- tứ bội 4n
- lệch bội 2n + 1
> 42 : 7 = 6.
? Lai cây 4n với cây 2n, con sinh ra thường là
= 3n
- 2n
- 4n
- 6n
> Giao tử 2n kết hợp giao tử n.
? Giao tử n + 1 kết hợp với giao tử n tạo hợp tử
= 2n + 1
- 2n − 1
- 3n
- 2n
> Phát triển thành thể ba.
? Mẹ tạo trứng mang hai NST số 21 thụ tinh với tinh trùng bình thường. Con sẽ
= mắc hội chứng Down
- bình thường
- mắc hội chứng Turner
- mắc hội chứng tiếng mèo kêu
> Hợp tử có 3 NST số 21.
? Trứng không mang NST giới tính thụ tinh với tinh trùng mang X tạo hợp tử
= XO
- XX
- XXX
- XY
> Phát triển thành nữ mắc hội chứng Turner.
? Để lai tạo dưa hấu tam bội, người ta
= tạo cây 4n rồi lai với cây 2n
- lai cây 2n với cây 2n
- nhân đôi bộ NST của cây 3n
- chiếu tia phóng xạ lên quả chín
> Hạt 3n gieo lên cho quả không hạt.
? Đột biến nào làm NST ngắn đi?
= Mất đoạn
- Lặp đoạn
- Đảo đoạn
- Lệch bội
> Một phần NST bị mất.
? Vì sao đảo đoạn thường ít ảnh hưởng đến sức sống hơn mất đoạn?
= Vật chất di truyền không bị mất đi
- NST dài thêm nhiều gene mới
- Số lượng NST tăng lên gấp đôi
- Các gene đều trở thành gene trội
> Đảo đoạn chỉ thay đổi trật tự gene, số gene gần như giữ nguyên.
? Một tế bào cà độc dược (2n = 24) nguyên phân bị mất thoi phân bào tạo tế bào có số NST là
= 48
- 24
- 12
- 36
> NST nhân đôi nhưng không phân li nên thành 4n = 48.
?ds Xét tế bào của một loài có 2n = 8, quan sát thấy các tế bào bất thường: tế bào (1) có 9 NST, tế bào (2) có 12 NST, tế bào (3) có 8 NST nhưng một chiếc ngắn hơn bình thường.
+ Tế bào (1) là lệch bội 2n + 1. > 8 + 1 = 9.
+ Tế bào (2) là tam bội. > 3 · 4 = 12.
- Tế bào (3) là lệch bội. > Số NST vẫn là 8.
+ Tế bào (3) có thể do mất đoạn. > NST ngắn đi.
?ds Người ta xử lí colchicine lên chồi cây 2n = 18 và thu được cành có lá to bất thường.
+ Cành đó có thể có 36 NST trong mỗi tế bào. > 4n = 36.
- Colchicine làm tăng tốc độ phân li NST. > Colchicine ức chế hình thành thoi phân bào.
+ Có thể giâm cành để nhân giống dạng đa bội này. > Nhân giống vô tính giữ nguyên bộ NST.
- Cành đó chắc chắn không có khả năng quang hợp. > Cành vẫn quang hợp bình thường.
?so Lúa có 2n = 24. Tính số NST trong tế bào của thể một (2n − 1). | 23 | NST
> 24 − 1 = 23.
?so Một loài có 2n = 16. Có tối đa bao nhiêu loại thể ba khác nhau (mỗi thể chỉ thừa ở một cặp)? | 8 | loại
> Có 8 cặp NST nên có 8 loại thể ba.
?so Chuối nhà là thể tam bội có 33 NST. Tính số NST của bộ lưỡng bội ở tổ tiên. | 22 | NST
> 3n = 33 nên n = 11, 2n = 22.
?so Một NST có 1 200 gene bị mất một đoạn chứa 15% số gene. Còn lại bao nhiêu gene? | 1020 | gene
> 1 200 · 85% = 1020.
?tl Trình bày cơ chế hình thành hội chứng Down bằng sơ đồ.
> Trong giảm phân của mẹ (hoặc bố), cặp NST số 21 không phân li, tạo giao tử mang hai NST số 21 (n + 1) và giao tử không có NST số 21 (n − 1).<br>Giao tử (n + 1) × giao tử bình thường (n) tạo hợp tử 2n + 1 có ba NST số 21, phát triển thành người mắc hội chứng Down.
?tl Vì sao cây tam bội thường không có hạt? Làm thế nào nhân giống cây tam bội?
> Mỗi nhóm có 3 NST tương đồng nên khi giảm phân chúng không phân li đều, giao tử hầu hết bất thường, không thụ tinh được nên không tạo hạt. Nhân giống bằng giâm, chiết, ghép, nuôi cấy mô (sinh sản vô tính), hoặc mỗi vụ lai lại cây 4n với cây 2n để có hạt 3n.
# nc | Bài tập vận dụng | Nâng cao | 35
? Tôm tam bội (3n) được nuôi vì
= lớn nhanh và hầu như không sinh sản
- có bộ NST nhỏ hơn tôm thường
- sinh sản rất nhanh
- luôn mang gene của loài khác
> Năng lượng dùng cho sinh trưởng thay vì sinh sản nên tôm lớn nhanh hơn.
? Lúa mì trồng phổ biến hiện nay có bộ NST 6n = 42. Nhận xét nào đúng?
= Đây là thể đa bội, n = 7
- Đây là thể lệch bội, n = 21
- Đây là thể lưỡng bội, n = 21
- Đây là thể tam bội, n = 14
> 42 : 6 = 7. Thể đa bội thường có cơ quan sinh dưỡng to, năng suất cao.
? Dòng ruồi (1) có trật tự gene trên NST là ABCDEF, dòng (2) có trật tự ABEDCF. Dòng (2) được tạo ra từ dòng (1) do đảo đoạn
= CDE
- BCD
- DEF
- AB
> CDE quay ngược thành EDC, cho ABEDCF.
? Trong tiến hóa, NST số 2 của người giống với hai NST nhỏ của tinh tinh nối lại. Người 2n = 46, tinh tinh 2n = 48. Dạng đột biến có thể đã xảy ra là
= dung hợp (chuyển đoạn) hai NST thành một
- đa bội hóa toàn bộ bộ NST
- lặp đoạn ở mọi NST
- mất hoàn toàn một cặp NST
> Hai NST dính thành một làm số cặp NST giảm từ 24 còn 23 nhưng gene gần như còn đủ.
?ds Một cặp vợ chồng bình thường sinh con trai có bộ NST 44A + XXY (47 NST).
+ Đây là thể lệch bội 2n + 1. > Thừa một NST X.
+ Có thể do trứng mang XX kết hợp tinh trùng mang Y. > Mẹ rối loạn giảm phân.
+ Cũng có thể do tinh trùng mang XY kết hợp trứng X. > Bố rối loạn giảm phân I.
- Đột biến này chắc chắn được truyền từ bà nội. > Thường phát sinh mới trong giảm phân của bố hoặc mẹ.
?so Cho cây 4n = 48 lai với cây 2n = 24. Tính số NST trong mỗi tế bào của con lai. | 36 | NST
> Giao tử 24 NST kết hợp giao tử 12 NST: 24 + 12 = 36.
?tl Biểu đồ số liệu cho thấy tỉ lệ sinh con mắc hội chứng Down: mẹ 25 tuổi khoảng 1/1 250, mẹ 35 tuổi khoảng 1/350, mẹ 45 tuổi khoảng 1/30. a) Nhận xét. b) Mẹ 45 tuổi có nguy cơ gấp khoảng bao nhiêu lần mẹ 25 tuổi? c) Rút ra lời khuyên.
> a) Tỉ lệ tăng theo tuổi mẹ, tăng rất nhanh sau 35 tuổi.<br>b) 1 250 : 30 ≈ 42 lần.<br>c) Nên sinh con ở độ tuổi phù hợp; nếu mang thai khi lớn tuổi cần khám sàng lọc, tư vấn di truyền trước sinh.
?tl Một nông dân muốn trồng cây lấy lá (dâu tằm) và một người khác muốn trồng lúa lấy hạt. Ai nên dùng giống tam bội? Vì sao?
> Người trồng dâu tằm nên dùng giống tam bội: lá to, dày, năng suất cao và không cần hạt vì nhân giống bằng giâm cành. Người trồng lúa không nên dùng vì thể tam bội bất thụ, không cho hạt.
""")
