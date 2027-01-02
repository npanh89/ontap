from t8 import doc
KEY, PHIEU, BAI_TAP = doc(32, r"""
== I. Hình thành kiến thức
# c tn Hoạt động 1. Xác suất thực nghiệm
Bạn Nam gieo một con xúc xắc 50 lần và ghi lại kết quả:@bang("Số chấm|1|2|3|4|5|6","Số lần|8|9|7|10|6|10")@
| a) Mặt 4 chấm xuất hiện [[10|4|50]] lần trong [[50|6|10]] lần gieo.
| b) Xác suất thực nghiệm của biến cố “Xuất hiện mặt 4 chấm” là [[10/50 = 0,2|4/50 = 0,08|1/6]].
| c) Biến cố “Số chấm là số chẵn” xảy ra [[29|21|25]] lần, xác suất thực nghiệm là [[0,58|0,5|0,42]].
! Ghi nhớ: làm thực nghiệm $n$ lần, biến cố $E$ xảy ra $k$ lần thì xác suất thực nghiệm của $E$ là tỉ số $\f{k}{n}$.
# c lh Hoạt động 2. Xác suất thực nghiệm và xác suất
Một nhóm tung một đồng xu cân đối nhiều lần, ghi số lần xuất hiện mặt sấp:@bang("Số lần tung|20|100|500|2000","Số lần sấp|13|54|256|1002")@
- Xác suất thực nghiệm với 20 lần :: [[0,65|0,13|0,5]]
- Xác suất thực nghiệm với 100 lần :: [[0,54|0,46|5,4]]
- Xác suất thực nghiệm với 500 lần :: [[0,512|0,256|0,488]]
- Xác suất thực nghiệm với 2000 lần :: [[0,501|0,5|1,002]]
| Xác suất của biến cố “Xuất hiện mặt sấp” là [[0,5|0,6|1]]. Số lần tung càng lớn thì xác suất thực nghiệm càng [[gần|xa]] xác suất này.
! Ghi nhớ: khi số lần thực nghiệm $n$ lớn, xác suất thực nghiệm $\f{k}{n}$ gần bằng xác suất $P(E)$. Ta viết $P(E)≈\f{k}{n}$.
# c ud Hoạt động 3. Ứng dụng
Chọn câu trả lời thích hợp.
| a) Một nhà máy kiểm tra 500 bóng đèn thấy 10 bóng hỏng. Xác suất để một bóng đèn của nhà máy bị hỏng được ước lượng là [[0,02|0,2|0,05]].
| b) Theo ước lượng đó, trong 8 000 bóng đèn có khoảng [[160|80|800]] bóng hỏng.
| c) Gieo một con xúc xắc cân đối 600 lần, số lần xuất hiện mặt 1 chấm dự đoán khoảng [[100|60|600]] lần.
! Ước lượng xác suất: $P(E)≈\f{k}{n}$. Dự đoán số lần xảy ra: $k≈n*P(E)$.
== II. Luyện tập
# c b1 Bài 1. Khảo sát loại kem
Một cửa hàng ghi lại số kem bán được trong một tuần:@bang("Vị|Dâu|Sô-cô-la|Dừa|Vani","Số cây|120|200|50|30")@
- a) Tổng số cây kem đã bán :: [[400|380|300]]
- b) Xác suất thực nghiệm khách mua kem sô-cô-la :: [[0,5|0,2|0,4]]
- c) Xác suất thực nghiệm khách mua kem dâu :: [[0,3|0,12|0,6]]
- d) Dự đoán số kem dừa trong 1 000 cây bán ra :: [[khoảng 125|khoảng 50|khoảng 500]]
# v b2 Bài 2. Thời tiết
Trạm khí tượng ghi lại trong 90 ngày mùa mưa có 63 ngày mưa.<br>a) Tính xác suất thực nghiệm của biến cố “Ngày có mưa”.<br>b) Dự đoán số ngày mưa trong 30 ngày tiếp theo của mùa mưa.
> a) $\f{63}{90}=0,7$.<br>b) Xác suất ngày có mưa ước lượng là 0,7 nên số ngày mưa khoảng $30*0,7=21$ (ngày).
# v b3 Bài 3. Xúc xắc có cân đối không?
Gieo một con xúc xắc 1 200 lần, mặt 6 chấm xuất hiện 395 lần. Theo em con xúc xắc này có cân đối không? Vì sao?
> Nếu cân đối thì xác suất xuất hiện mặt 6 chấm là $\f{1}{6}≈0,17$, số lần xuất hiện khoảng 200 lần.<br>Xác suất thực nghiệm là $\f{395}{1200}≈0,33$, khác xa $0,17$ trong khi số lần gieo khá lớn. Vì vậy nhiều khả năng con xúc xắc không cân đối.
== III. Vận dụng
# v vd Bài 4. Ước lượng số cá trong hồ
Người ta bắt 200 con cá trong hồ, đánh dấu rồi thả lại. Vài ngày sau bắt ngẫu nhiên 250 con thì thấy 10 con có dấu. Hỏi trong hồ có khoảng bao nhiêu con cá?
> Xác suất thực nghiệm bắt được cá có dấu là $\f{10}{250}=0,04$.<br>Gọi số cá trong hồ là $N$, xác suất bắt được cá có dấu là $\f{200}{N}$. Ta có $\f{200}{N}≈0,04$ nên $N≈200:0,04=5000$.<br>Trong hồ có khoảng 5 000 con cá.
""", r"""
== cb 40
? Một biến cố xảy ra 12 lần trong 40 lần thực nghiệm. Xác suất thực nghiệm của biến cố là
> $0,3$ | $0,12$ | $0,4$ | $0,28$
= $\f{12}{40}=0,3$.
? Tung đồng xu 50 lần, có 27 lần xuất hiện mặt ngửa. Xác suất thực nghiệm của biến cố “Xuất hiện mặt ngửa” là
> $0,54$ | $0,5$ | $0,27$ | $0,46$
= $\f{27}{50}=0,54$.
? Tung đồng xu 50 lần, có 27 lần xuất hiện mặt ngửa. Xác suất thực nghiệm của biến cố “Xuất hiện mặt sấp” là
> $0,46$ | $0,54$ | $0,5$ | $0,23$
= Số lần sấp là $50-27=23$: $\f{23}{50}=0,46$.
? Khi số lần thực nghiệm rất lớn thì xác suất thực nghiệm của một biến cố
> gần bằng xác suất của biến cố đó | luôn bằng 1 | luôn lớn hơn xác suất của biến cố | gần bằng 0
= Số lần thực nghiệm càng lớn, xác suất thực nghiệm càng gần xác suất của biến cố.
? Bắn 200 phát đạn vào bia, trúng 168 phát. Xác suất bắn trúng được ước lượng là
> $0,84$ | $0,16$ | $0,68$ | $0,8$
= $\f{168}{200}=0,84$.
? Xác suất của biến cố $E$ là $0,25$. Thực nghiệm 400 lần thì số lần xảy ra $E$ khoảng
> $100$ | $25$ | $250$ | $160$
= $400*0,25=100$.
? Gieo một con xúc xắc cân đối 300 lần. Số lần xuất hiện mặt 5 chấm khoảng
> $50$ | $60$ | $30$ | $150$
= $300*\f{1}{6}=50$.
? Kiểm tra 1 000 sản phẩm thấy 15 sản phẩm bị lỗi. Xác suất một sản phẩm bị lỗi được ước lượng là
> $1,5%$ | $15%$ | $0,15%$ | $98,5%$
= $\f{15}{1000}=0,015=1,5%$.
? Xác suất thực nghiệm phụ thuộc vào
> kết quả của các lần thực nghiệm | riêng số kết quả có thể | tên của người làm thực nghiệm | không phụ thuộc vào gì
= Xác suất thực nghiệm là $\f{k}{n}$, với $k$ là số lần xảy ra biến cố nên phụ thuộc vào kết quả của các lần thực nghiệm.
? Bạn Hoa gieo xúc xắc 40 lần: mặt 1 chấm 6 lần, 2 chấm 8 lần, 3 chấm 5 lần, 4 chấm 7 lần, 5 chấm 9 lần, 6 chấm 5 lần. Xác suất thực nghiệm của “Số chấm lớn hơn 4” là
> $0,35$ | $0,225$ | $0,525$ | $0,125$
= Mặt 5 và 6 chấm xuất hiện $9+5=14$ lần: $\f{14}{40}=0,35$.
? Trong 80 chuyến xe buýt có 68 chuyến đúng giờ. Xác suất thực nghiệm của “Xe đến đúng giờ” là
> $0,85$ | $0,15$ | $0,68$ | $0,8$
= $\f{68}{80}=0,85$.
? Một cầu thủ sút phạt 11 m thành công với xác suất khoảng $0,9$. Trong 50 quả, số quả thành công khoảng
> $45$ | $40$ | $5$ | $49$
= $50*0,9=45$.
? Xác suất thực nghiệm của một biến cố là $0,6$ sau 150 lần thực nghiệm. Số lần xảy ra biến cố là
> $90$ | $60$ | $100$ | $250$
= $150*0,6=90$.
? Cách nào giúp ước lượng xác suất của một biến cố chính xác hơn?
> Tăng số lần thực nghiệm | Giảm số lần thực nghiệm | Chỉ làm một lần | Chọn kết quả mình thích
= Số lần thực nghiệm càng nhiều thì xác suất thực nghiệm càng gần xác suất.
?? Một hộp có các viên bi đỏ, xanh, vàng. Lấy ngẫu nhiên một viên, ghi màu rồi trả lại, làm 200 lần: đỏ 90 lần, xanh 70 lần, vàng 40 lần.
+ Xác suất thực nghiệm lấy được bi đỏ là $0,45$. :: $\f{90}{200}=0,45$.
- Xác suất thực nghiệm lấy được bi vàng là $0,4$. :: $\f{40}{200}=0,2$.
+ Xác suất thực nghiệm lấy được bi không phải màu xanh là $0,65$. :: $\f{200-70}{200}=\f{130}{200}=0,65$.
- Chắc chắn trong hộp có đúng 90 viên bi đỏ. :: Số lần lấy được bi đỏ không phải là số viên bi đỏ trong hộp.
?? Tung một đồng xu cân đối.
+ Xác suất của biến cố “Xuất hiện mặt sấp” là $0,5$. :: 1 kết quả thuận lợi trong 2 kết quả đồng khả năng.
- Tung 10 lần thì chắc chắn có đúng 5 lần sấp. :: Xác suất thực nghiệm có thể khác 0,5, nhất là khi số lần tung ít.
+ Tung 10 000 lần thì số lần sấp khoảng 5 000. :: $10000*0,5=5000$.
- Nếu 4 lần đầu đều sấp thì lần thứ năm chắc chắn ngửa. :: Mỗi lần tung, khả năng sấp và ngửa vẫn như nhau.
?= Quan sát 250 xe qua ngã tư thấy 175 xe máy. Tính xác suất thực nghiệm của biến cố “Xe qua ngã tư là xe máy”. :: 0,7
= $\f{175}{250}=0,7$.
?= Xác suất một hạt giống nảy mầm là $0,92$. Gieo 500 hạt thì có khoảng bao nhiêu hạt nảy mầm? :: 460 :: hạt
= $500*0,92=460$.
?= Một người ném bóng vào rổ 60 lần, không trúng 21 lần. Tính xác suất thực nghiệm của biến cố “Ném trúng rổ”. :: 0,65
= Trúng $60-21=39$ lần: $\f{39}{60}=0,65$.
?= Gieo một con xúc xắc cân đối 900 lần. Dự đoán số lần xuất hiện mặt có số chấm chia hết cho 3. :: 300 :: lần
= Xác suất là $\f{2}{6}=\f{1}{3}$. Số lần khoảng $900*\f{1}{3}=300$.
?! Thống kê số lỗi chính tả trong 100 bài văn:@bang("Số lỗi|0|1|2|3|Từ 4 trở lên","Số bài|25|30|22|14|9")@Chọn ngẫu nhiên một bài. Tính xác suất thực nghiệm của biến cố:<br>a) “Bài không có lỗi”; b) “Bài có không quá 2 lỗi”; c) “Bài có ít nhất 3 lỗi”.
= a) $\f{25}{100}=0,25$.<br>b) $\f{25+30+22}{100}=0,77$.<br>c) $\f{14+9}{100}=0,23$.
?! Một cửa hàng điện thoại bán 400 chiếc trong quý I, có 6 chiếc phải bảo hành.<br>a) Ước lượng xác suất một chiếc điện thoại của cửa hàng phải bảo hành.<br>b) Quý II cửa hàng dự định bán 1 200 chiếc. Dự đoán số chiếc phải bảo hành.
= a) $\f{6}{400}=0,015$.<br>b) $1200*0,015=18$ (chiếc).
?! An và Bình mỗi người tung một đồng xu cân đối. An tung 10 lần được 7 lần sấp, Bình tung 1 000 lần được 509 lần sấp.<br>a) Tính xác suất thực nghiệm của biến cố “Xuất hiện mặt sấp” của mỗi bạn.<br>b) Kết quả của bạn nào gần với xác suất hơn? Giải thích.
= a) An: $\f{7}{10}=0,7$. Bình: $\f{509}{1000}=0,509$.<br>b) Xác suất là $0,5$. Kết quả của Bình gần hơn vì số lần tung lớn hơn nhiều.
== lt 45
? Ở một thành phố, khảo sát 2 000 người thấy 640 người thuộc nhóm máu O. Trong 50 000 người, số người nhóm máu O khoảng
> $16 000$ | $32 000$ | $6 400$ | $12 800$
= Xác suất ước lượng là $\f{640}{2000}=0,32$. Số người khoảng $50000*0,32=16000$. Vậy khoảng $16 000$ người.
? Một túi có 20 viên bi đỏ và xanh. Lấy ngẫu nhiên một viên rồi trả lại, làm 500 lần thì có 152 lần được bi đỏ. Số bi đỏ trong túi có khả năng nhất là
> $6$ | $3$ | $10$ | $14$
= Xác suất thực nghiệm $\f{152}{500}=0,304$. Số bi đỏ khoảng $20*0,304≈6$.
? Gieo đồng thời hai đồng xu cân đối 800 lần. Số lần cả hai cùng ngửa khoảng
> $200$ | $400$ | $100$ | $267$
= Xác suất hai đồng cùng ngửa là $\f{1}{4}$. Số lần khoảng $800*\f{1}{4}=200$.
? Một bệnh viện ghi nhận trong 1 200 trẻ sơ sinh có 618 bé trai. Xác suất thực nghiệm sinh bé gái là
> $0,485$ | $0,515$ | $0,5$ | $0,618$
= Số bé gái $1200-618=582$: $\f{582}{1200}=0,485$.
? Xác suất thực nghiệm của biến cố $E$ sau 80 lần là $0,35$. Làm thêm 20 lần nữa thì $E$ xảy ra thêm 12 lần. Xác suất thực nghiệm sau 100 lần là
> $0,4$ | $0,475$ | $0,47$ | $0,28$
= Sau 80 lần $E$ xảy ra $80*0,35=28$ lần. Sau 100 lần: $28+12=40$ lần, $\f{40}{100}=0,4$.
? Số liệu về tuổi thọ của 400 bóng đèn:@bang("Giờ|dưới 1000|1000 đến dưới 2000|từ 2000","Số bóng|32|148|220")@Xác suất một bóng đèn dùng được từ 1 000 giờ trở lên được ước lượng là
> $0,92$ | $0,55$ | $0,08$ | $0,37$
= $\f{148+220}{400}=\f{368}{400}=0,92$.
? Người ta bắt 60 con chim, đeo vòng rồi thả. Sau đó quan sát ngẫu nhiên 90 con thấy 12 con đeo vòng. Số chim trong khu vực khoảng
> $450$ | $540$ | $720$ | $180$
= $\f{60}{N}≈\f{12}{90}$ nên $N≈60:\f{12}{90}=60*7,5=450$.
? Một người chơi ném phi tiêu trúng đích với xác suất thực nghiệm $0,4$. Để trúng khoảng 30 lần thì cần ném khoảng
> $75$ lần | $12$ lần | $50$ lần | $120$ lần
= $n*0,4=30$ nên $n=75$. Cần khoảng $75$ lần.
? Biểu đồ cho biết kết quả gieo một con xúc xắc 60 lần:@cot(["1","2","3","4","5","6"],[9,11,10,8,12,10],12,2,"Số lần")@Xác suất thực nghiệm của “Số chấm là số lẻ” là
> $\f{31}{60}$ | $\f{1}{2}$ | $\f{29}{60}$ | $\f{21}{60}$
= $\f{9+10+12}{60}=\f{31}{60}$.
? Một công ty bảo hiểm thấy trong 20 000 xe có 150 xe gặp sự cố mỗi năm. Nếu bảo hiểm cho 64 000 xe, số xe gặp sự cố trong năm khoảng
> $480$ | $150$ | $640$ | $960$
= $64000*\f{150}{20000}=480$.
?? Gieo một con xúc xắc 1 000 lần, số lần xuất hiện các mặt 1; 2; 3; 4; 5; 6 chấm lần lượt là 165; 170; 168; 160; 172; 165.
+ Xác suất thực nghiệm của “Xuất hiện mặt 2 chấm” là $0,17$. :: $\f{170}{1000}=0,17$.
- Xác suất thực nghiệm của “Số chấm chẵn” là $0,505$. :: $\f{170+160+165}{1000}=0,495$.
+ Số liệu phù hợp với nhận định con xúc xắc cân đối. :: Các xác suất thực nghiệm đều gần $\f{1}{6}≈0,167$.
- Xác suất của “Xuất hiện mặt 5 chấm” với xúc xắc cân đối là $0,172$. :: Đó là xác suất thực nghiệm. Xác suất là $\f{1}{6}$.
?? Một trang trại theo dõi 600 quả trứng ấp, có 528 quả nở.
+ Xác suất trứng nở được ước lượng là $0,88$. :: $\f{528}{600}=0,88$.
+ Ấp 1 500 quả thì có khoảng 1 320 quả nở. :: $1500*0,88=1320$.
- Muốn có khoảng 440 quả nở thì cần ấp 440 quả. :: $440:0,88=500$ quả.
- Xác suất trứng không nở được ước lượng là $0,22$. :: $1-0,88=0,12$.
?= Một kho hàng kiểm tra ngẫu nhiên 400 hộp sữa thấy 6 hộp móp. Lô hàng có 12 000 hộp thì có khoảng bao nhiêu hộp móp? :: 180 :: hộp
= $12000*\f{6}{400}=180$.
?= Quay một tấm bìa có mũi tên 300 lần, mũi tên chỉ vào ô đỏ 120 lần. Ước lượng ô đỏ chiếm bao nhiêu phần trăm tấm bìa? :: 40 :: %
= $\f{120}{300}=0,4=40%$.
?= Sau 50 lần thực nghiệm, biến cố $E$ xảy ra 20 lần. Cần thêm bao nhiêu lần xảy ra liên tiếp để xác suất thực nghiệm đạt đúng $0,5$? :: 10 :: lần
= $\f{20+x}{50+x}=0,5$, $20+x=25+0,5x$, $0,5x=5$, $x=10$.
?= Một chiếc hộp kín có 30 quả bóng trắng và cam. Sau 600 lần lấy ngẫu nhiên có trả lại, bóng cam xuất hiện 396 lần. Số bóng cam khoảng bao nhiêu quả (làm tròn đến hàng đơn vị)? :: 20 :: quả
= $30*\f{396}{600}=30*0,66=19,8≈20$.
?! Kết quả khảo sát ý kiến 500 khách hàng về một ứng dụng:@bang("Mức độ|Rất hài lòng|Hài lòng|Bình thường|Không hài lòng","Số người|180|210|85|25")@a) Ước lượng xác suất một khách hàng hài lòng hoặc rất hài lòng.<br>b) Ứng dụng có 40 000 người dùng. Dự đoán số người không hài lòng.
= a) $\f{180+210}{500}=\f{390}{500}=0,78$.<br>b) $\f{25}{500}=0,05$. Số người khoảng $40000*0,05=2000$.
?! Một túi có 50 viên bi đỏ, xanh, vàng. Lấy ngẫu nhiên một viên, ghi màu rồi trả lại, làm 800 lần thì được 320 lần đỏ, 304 lần xanh, 176 lần vàng.<br>a) Tính xác suất thực nghiệm của mỗi màu.<br>b) Ước lượng số bi mỗi màu trong túi.
= a) Đỏ: $\f{320}{800}=0,4$; xanh: $\f{304}{800}=0,38$; vàng: $\f{176}{800}=0,22$.<br>b) Đỏ khoảng $50*0,4=20$; xanh khoảng $50*0,38=19$; vàng khoảng $50*0,22=11$ viên.
?! Hai cầu thủ bóng rổ: Long ném 80 quả trúng 52 quả, Huy ném 120 quả trúng 81 quả.<br>a) Ước lượng xác suất ném trúng của mỗi người.<br>b) Trận tới huấn luyện viên cần chọn một người ném phạt. Nên chọn ai?<br>c) Nếu Huy ném 40 quả thì trúng khoảng bao nhiêu quả?
= a) Long: $\f{52}{80}=0,65$. Huy: $\f{81}{120}=0,675$.<br>b) Nên chọn Huy vì xác suất ném trúng cao hơn.<br>c) Khoảng $40*0,675=27$ quả.
== nc 45
? Gieo đồng thời hai con xúc xắc cân đối 720 lần. Số lần tổng số chấm bằng 9 khoảng
> $80$ | $60$ | $100$ | $120$
= Tổng bằng 9 có 4 kết quả: (3;6), (6;3), (4;5), (5;4). Xác suất $\f{4}{36}=\f{1}{9}$. Số lần khoảng $720*\f{1}{9}=80$.
? Rải ngẫu nhiên 1 000 hạt gạo lên tấm bìa hình vuông cạnh 10 cm có vẽ một hình bên trong, có 620 hạt rơi vào hình đó. Diện tích hình đó khoảng (cm²)
> $62$ | $6,2$ | $38$ | $620$
= Tỉ số diện tích gần bằng $\f{620}{1000}=0,62$. Diện tích khoảng $100*0,62=62$.
? Hộp có $x$ bi đỏ và 15 bi xanh. Sau 1 000 lần lấy ngẫu nhiên có trả lại, bi đỏ xuất hiện 250 lần. Giá trị $x$ khoảng
> $5$ | $4$ | $20$ | $10$
= $\f{x}{x+15}≈0,25$, $x=0,25x+3,75$, $0,75x=3,75$, $x=5$.
? Một bạn đoán ngẫu nhiên đáp án 40 câu trắc nghiệm, mỗi câu có 4 phương án và một phương án đúng. Số câu đúng khoảng
> $10$ | $20$ | $4$ | $13$
= Xác suất đoán đúng mỗi câu là $\f{1}{4}$. Số câu đúng khoảng $40*\f{1}{4}=10$.
? Sau $n$ lần thực nghiệm, xác suất thực nghiệm của $E$ là $\f{7}{15}$. Giá trị nào sau đây có thể là $n$?
> $45$ | $40$ | $50$ | $28$
= Số lần xảy ra $\f{7n}{15}$ phải là số tự nhiên nên $n$ chia hết cho 15: $n=45$.
? Trò chơi: trả 5 nghìn đồng để quay, xác suất trúng 20 nghìn đồng là $0,2$. Sau 100 lượt chơi, người chơi dự kiến
> lỗ khoảng 100 nghìn đồng | lãi khoảng 100 nghìn đồng | hòa vốn | lỗ khoảng 400 nghìn đồng
= Trả $100*5=500$ nghìn đồng, trúng khoảng $100*0,2=20$ lần được 400 nghìn đồng, nên lỗ khoảng 100 nghìn đồng.
? Xác suất thực nghiệm của $E$ sau 200 lần là $0,45$, của 300 lần tiếp theo là $0,6$. Xác suất thực nghiệm của cả 500 lần là
> $0,54$ | $0,525$ | $0,5$ | $0,55$
= Số lần xảy ra: $200*0,45+300*0,6=90+180=270$. $\f{270}{500}=0,54$.
? Người ta ước lượng một khu rừng có khoảng 800 con nai. Trước đó đã đánh dấu 100 con. Khi quan sát ngẫu nhiên 120 con, số con có dấu khoảng
> $15$ | $12$ | $20$ | $10$
= $120*\f{100}{800}=15$.
?? Bảng số giờ tự học mỗi ngày của 200 học sinh khối 8:@bang("Số giờ|dưới 1|1 đến dưới 2|2 đến dưới 3|từ 3","Số học sinh|30|84|62|24")@
+ Xác suất thực nghiệm của “Tự học từ 2 giờ trở lên” là $0,43$. :: $\f{62+24}{200}=\f{86}{200}=0,43$.
- Xác suất thực nghiệm của “Tự học dưới 2 giờ” là $0,42$. :: $\f{30+84}{200}=0,57$.
+ Trong 1 500 học sinh tương tự, số bạn tự học dưới 1 giờ khoảng 225. :: $1500*\f{30}{200}=225$.
- Khảo sát 20 học sinh sẽ cho ước lượng chính xác hơn khảo sát 200 học sinh. :: Số liệu càng nhiều thì ước lượng càng gần xác suất.
?? Hai hộp kín A và B, mỗi hộp có 10 viên bi đen, trắng. Lấy ngẫu nhiên có trả lại: hộp A lấy 400 lần được 281 lần đen; hộp B lấy 10 lần được 7 lần đen.
+ Xác suất thực nghiệm lấy được bi đen ở hộp A là $0,7025$. :: $\f{281}{400}=0,7025$.
+ Ước lượng ở hộp A đáng tin hơn hộp B. :: Số lần thực nghiệm ở hộp A lớn hơn nhiều.
- Chắc chắn hộp B có đúng 7 viên bi đen. :: 10 lần lấy là quá ít để khẳng định.
- Hộp A có khoảng 3 viên bi đen. :: $10*0,7025≈7$ viên.
?= Một đĩa tròn bán kính 10 cm có vòng trong bán kính $r$ cm. Ném ngẫu nhiên 2 000 mũi tên trúng đĩa, có 720 mũi vào vòng trong. Ước lượng $r$ (cm). :: 6 :: cm
= Tỉ số diện tích $\f{r^2}{100}≈\f{720}{2000}=0,36$ nên $r^2≈36$, $r≈6$.
?= Để được thưởng, xạ thủ cần tỉ lệ trúng ít nhất 80% sau 50 phát. Sau 30 phát đã trúng 22. Trong 20 phát còn lại cần trúng ít nhất bao nhiêu phát? :: 18 :: phát
= Cần $50*0,8=40$ phát trúng, còn thiếu $40-22=18$.
?= Một máy đóng gói có xác suất lỗi $0,4%$. Để số gói lỗi dự kiến không quá 20 gói thì số gói tối đa mỗi ca là bao nhiêu? :: 5000 :: gói
= $20:0,004=5000$.
?! Một trường có 1 200 học sinh. Khảo sát ngẫu nhiên 150 em về cách đến trường: 66 em đi xe đạp, 45 em đi bộ, 30 em được đưa đón, còn lại đi xe buýt.<br>a) Ước lượng xác suất của từng cách đến trường.<br>b) Nhà xe hiện có 500 chỗ để xe đạp. Theo em có đủ không?
= a) Xe đạp $\f{66}{150}=0,44$; đi bộ $\f{45}{150}=0,3$; đưa đón $\f{30}{150}=0,2$; xe buýt $\f{9}{150}=0,06$.<br>b) Số học sinh đi xe đạp khoảng $1200*0,44=528$, lớn hơn 500 nên nhiều khả năng thiếu chỗ.
?! Trong một trò chơi, người chơi gieo hai con xúc xắc cân đối và thắng nếu tổng số chấm lớn hơn 9.<br>a) Tính xác suất thắng.<br>b) Nếu có 360 lượt chơi thì dự đoán có bao nhiêu lượt thắng?<br>c) Người quản trò ghi lại 360 lượt chỉ có 21 lượt thắng. Em có nhận xét gì?
= a) Tổng bằng 10: 3 kết quả, bằng 11: 2 kết quả, bằng 12: 1 kết quả. Xác suất $\f{6}{36}=\f{1}{6}$.<br>b) Khoảng $360*\f{1}{6}=60$ lượt.<br>c) 21 lượt ít hơn nhiều so với 60 lượt dự đoán, có thể xúc xắc không cân đối hoặc việc ghi chép chưa đúng, cần kiểm tra lại.
?! Kiểm tra độ nảy mầm của hai loại hạt giống: loại I gieo 300 hạt nảy mầm 273 hạt; loại II gieo 250 hạt nảy mầm 235 hạt.<br>a) Ước lượng xác suất nảy mầm của mỗi loại.<br>b) Cần khoảng 4 700 cây con thì phải gieo bao nhiêu hạt loại II?<br>c) Loại I giá 1 nghìn đồng/hạt, loại II giá 1,1 nghìn đồng/hạt. Loại nào có chi phí cho một cây con thấp hơn?
= a) Loại I: $\f{273}{300}=0,91$. Loại II: $\f{235}{250}=0,94$.<br>b) $4700:0,94=5000$ (hạt).<br>c) Loại I: $1:0,91≈1,1$ nghìn đồng/cây. Loại II: $1,1:0,94≈1,17$ nghìn đồng/cây. Loại I có chi phí thấp hơn.
?! Để ước lượng số cá trong hồ, lần thứ nhất người ta bắt 150 con, đánh dấu rồi thả. Lần thứ hai bắt 180 con thấy 9 con có dấu; lần thứ ba (sau khi thả lại) bắt 220 con thấy 11 con có dấu.<br>a) Gộp hai lần bắt sau, tính xác suất thực nghiệm bắt được cá có dấu.<br>b) Ước lượng số cá trong hồ.
= a) $\f{9+11}{180+220}=\f{20}{400}=0,05$.<br>b) $\f{150}{N}≈0,05$ nên $N≈150:0,05=3000$. Trong hồ có khoảng 3 000 con cá.
""")
