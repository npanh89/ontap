from t8 import doc
KEY, PHIEU, BAI_TAP = doc(30, r"""
== I. Hình thành kiến thức
# c kq Hoạt động 1. Kết quả có thể của hành động, thực nghiệm
Khi làm một hành động hay thực nghiệm, mỗi khả năng có thể xảy ra gọi là một kết quả có thể.
- a) Gieo một con xúc xắc. Số kết quả có thể :: [[6|1|12]]
- b) Tung một đồng xu. Số kết quả có thể :: [[2|1|4]]
- c) Lấy một thẻ từ hộp có 10 thẻ ghi số từ 1 đến 10 :: [[10|1|9]]
- d) Chọn một bạn từ nhóm có 4 bạn nam và 3 bạn nữ :: [[7|2|12]]
! Lưu ý: ở câu d, mỗi bạn là một kết quả có thể, nên có $4+3=7$ kết quả chứ không phải 2 kết quả “nam” và “nữ”.
# c tl Hoạt động 2. Kết quả thuận lợi cho biến cố
Gieo một con xúc xắc. Kết quả thuận lợi cho biến cố là kết quả có thể làm cho biến cố đó xảy ra.
- a) Biến cố “Số chấm là số chẵn” :: [[2; 4; 6|1; 3; 5|2; 4]]
- b) Biến cố “Số chấm lớn hơn 4” :: [[5; 6|4; 5; 6|5]]
- c) Biến cố “Số chấm là số nguyên tố” :: [[2; 3; 5|1; 3; 5|1; 2; 3; 5]]
- d) Biến cố “Số chấm là số chia hết cho 3” :: [[3; 6|3|1; 3]]
# c bt Hoạt động 3. Rút thẻ
Hộp có 12 thẻ cùng loại đánh số từ 1 đến 12. Rút ngẫu nhiên một thẻ.
| a) Có [[12|1|11]] kết quả có thể.
| b) Biến cố “Rút được thẻ ghi số chia hết cho 4” có [[3|4|2]] kết quả thuận lợi, đó là [[4; 8; 12|4; 8|1; 2; 4]].
| c) Biến cố “Rút được thẻ ghi số nhỏ hơn 6” có [[5|6|7]] kết quả thuận lợi.
| d) Biến cố “Rút được thẻ ghi số có hai chữ số” có [[3|2|4]] kết quả thuận lợi.
! Các bước: liệt kê các kết quả có thể, rồi chọn ra những kết quả làm cho biến cố xảy ra.
== II. Luyện tập
# c b1 Bài 1. Túi bi
Túi có 5 viên bi đỏ, 4 viên bi xanh, 2 viên bi vàng, các viên bi khác nhau và cùng kích thước. Lấy ngẫu nhiên một viên.
- a) Số kết quả có thể :: [[11|3|9]]
- b) Số kết quả thuận lợi cho “Lấy được bi đỏ” :: [[5|1|6]]
- c) Số kết quả thuận lợi cho “Lấy được bi không phải màu xanh” :: [[7|4|2]]
- d) Số kết quả thuận lợi cho “Lấy được bi xanh hoặc vàng” :: [[6|8|2]]
# v b2 Bài 2. Chọn ngày trong tuần
Chọn ngẫu nhiên một ngày trong tuần.<br>a) Liệt kê các kết quả có thể.<br>b) Liệt kê các kết quả thuận lợi cho biến cố “Ngày được chọn có tên chứa chữ T”, biết ta viết tên ngày là: Thứ Hai, Thứ Ba, Thứ Tư, Thứ Năm, Thứ Sáu, Thứ Bảy, Chủ nhật (không phân biệt chữ hoa, chữ thường).
> a) Có 7 kết quả: Thứ Hai, Thứ Ba, Thứ Tư, Thứ Năm, Thứ Sáu, Thứ Bảy, Chủ nhật.<br>b) Sáu ngày từ Thứ Hai đến Thứ Bảy đều có chữ T; “Chủ nhật” có chữ t ở cuối nên cũng thuận lợi. Cả 7 kết quả đều thuận lợi, đây là biến cố chắc chắn.
# v b3 Bài 3. Chọn số
Chọn ngẫu nhiên một số trong tập hợp $\{10;11;12;...;20\}$.<br>a) Có bao nhiêu kết quả có thể?<br>b) Liệt kê các kết quả thuận lợi cho biến cố “Số được chọn là số nguyên tố” và “Số được chọn chia hết cho cả 2 và 3”.
> a) $20-10+1=11$ kết quả.<br>b) Số nguyên tố: $11;13;17;19$ (4 kết quả). Chia hết cho cả 2 và 3: $12;18$ (2 kết quả).
== III. Vận dụng
# v vd Bài 4. Chọn bạn dẫn chương trình
Câu lạc bộ có 15 bạn lớp 8A (trong đó 8 nữ) và 13 bạn lớp 8B (trong đó 6 nữ). Cô giáo chọn ngẫu nhiên một bạn dẫn chương trình.<br>a) Có bao nhiêu kết quả có thể?<br>b) Có bao nhiêu kết quả thuận lợi cho mỗi biến cố: E “Chọn được bạn nữ”; F “Chọn được bạn nam lớp 8B”; G “Chọn được bạn lớp 8A hoặc bạn nữ”?
> a) $15+13=28$ kết quả.<br>b) E: $8+6=14$ kết quả. F: $13-6=7$ kết quả.<br>G: 15 bạn lớp 8A và thêm 6 bạn nữ lớp 8B, có $15+6=21$ kết quả.
""", r"""
== cb 40
? Gieo một con xúc xắc. Số kết quả có thể là
> $6$ | $1$ | $3$ | $12$
= Xúc xắc có 6 mặt nên có $6$ kết quả có thể.
? Gieo một con xúc xắc. Các kết quả thuận lợi cho biến cố “Số chấm là số lẻ” là
> $1;3;5$ | $2;4;6$ | $3;5$ | $1;2;3$
= Các số lẻ từ 1 đến 6 là $1;3;5$.
? Một hộp có 20 quả cầu đánh số từ 1 đến 20. Lấy ngẫu nhiên một quả. Số kết quả có thể là
> $20$ | $1$ | $10$ | $19$
= Mỗi quả cầu là một kết quả có thể, có $20$ kết quả.
? Hộp có 20 quả cầu đánh số từ 1 đến 20. Số kết quả thuận lợi cho biến cố “Lấy được quả ghi số chia hết cho 5” là
> $4$ | $5$ | $3$ | $20$
= Các số chia hết cho 5 là 5; 10; 15; 20, có $4$ kết quả.
? Chọn ngẫu nhiên một chữ cái trong từ “TOAN HOC” (coi mỗi vị trí chữ cái là một kết quả). Số kết quả có thể là
> $7$ | $6$ | $8$ | $2$
= Có 7 vị trí chữ cái: T, O, A, N, H, O, C, nên có $7$ kết quả.
? Tổ 1 có 5 bạn nam và 6 bạn nữ. Chọn ngẫu nhiên một bạn. Số kết quả thuận lợi cho biến cố “Chọn được bạn nữ” là
> $6$ | $5$ | $11$ | $1$
= Mỗi bạn nữ là một kết quả thuận lợi, có $6$ kết quả.
? Kết quả thuận lợi cho một biến cố là
> kết quả có thể làm cho biến cố xảy ra | mọi kết quả có thể của hành động | kết quả làm cho biến cố không xảy ra | kết quả xảy ra nhiều nhất
= Theo định nghĩa, đó là kết quả có thể làm cho biến cố xảy ra.
? Gieo một con xúc xắc. Biến cố nào sau đây có đúng 2 kết quả thuận lợi?
> Số chấm lớn hơn 4 | Số chấm nhỏ hơn 4 | Số chấm là số chẵn | Số chấm là 6
= “Số chấm lớn hơn 4” có 2 kết quả là 5 và 6.
? Gieo một con xúc xắc. Biến cố “Số chấm bằng 7” có số kết quả thuận lợi là
> $0$ | $1$ | $7$ | $6$
= Không có mặt 7 chấm nên số kết quả thuận lợi là $0$. Đây là biến cố không thể.
? Quay đĩa tròn chia thành 8 phần bằng nhau ghi số từ 1 đến 8. Các kết quả thuận lợi cho “Mũi tên chỉ vào số chia hết cho 4” là
> $4;8$ | $4$ | $1;2;4$ | $4;6;8$
= Các số chia hết cho 4 từ 1 đến 8 là $4;8$.
? Chọn ngẫu nhiên một tháng trong năm. Số kết quả thuận lợi cho biến cố “Tháng đó có 30 ngày” là
> $4$ | $7$ | $5$ | $12$
= Các tháng có 30 ngày là tháng 4; 6; 9; 11, có $4$ kết quả.
? Túi có 3 viên bi trắng, 7 viên bi đen. Lấy ngẫu nhiên một viên. Số kết quả có thể là
> $10$ | $2$ | $21$ | $4$
= Có $3+7=10$ viên bi nên có $10$ kết quả có thể.
? Chọn ngẫu nhiên một số có một chữ số. Số kết quả có thể là
> $10$ | $9$ | $1$ | $11$
= Các số có một chữ số là từ 0 đến 9, có $10$ số.
? Giá sách có 6 sách Toán, 4 sách Văn và 5 sách Anh. Lấy ngẫu nhiên một quyển. Số kết quả thuận lợi cho “Không lấy được sách Văn” là
> $11$ | $4$ | $10$ | $15$
= Gồm sách Toán và sách Anh: $6+5=11$.
?? Gieo một con xúc xắc một lần.
+ Có 6 kết quả có thể. :: Số chấm từ 1 đến 6.
- Biến cố “Số chấm là hợp số” có 3 kết quả thuận lợi. :: Hợp số chỉ có 4 và 6, có 2 kết quả.
+ Biến cố “Số chấm nhỏ hơn 7” có 6 kết quả thuận lợi. :: Mọi kết quả đều nhỏ hơn 7.
- Mặt 1 chấm là kết quả thuận lợi cho “Số chấm là số nguyên tố”. :: 1 không phải là số nguyên tố.
?? Hộp có 15 thẻ ghi số từ 1 đến 15. Rút ngẫu nhiên một thẻ.
+ Biến cố “Số ghi trên thẻ là số chính phương” có 3 kết quả thuận lợi. :: Các số 1; 4; 9.
- Biến cố “Số ghi trên thẻ là số chẵn” có 8 kết quả thuận lợi. :: Các số 2; 4; 6; 8; 10; 12; 14, có 7 kết quả.
+ Thẻ số 15 là kết quả thuận lợi cho “Số ghi trên thẻ chia hết cho 3”. :: $15:3=5$.
- Biến cố “Số ghi trên thẻ lớn hơn 10” có 6 kết quả thuận lợi. :: Các số từ 11 đến 15, có 5 kết quả.
?= Rút ngẫu nhiên một thẻ từ hộp có các thẻ ghi số từ 1 đến 30. Có bao nhiêu kết quả thuận lợi cho biến cố “Số ghi trên thẻ chia hết cho 7”? :: 4
= Các số 7; 14; 21; 28, có $4$ kết quả.
?= Lớp 8A có 42 học sinh, trong đó 19 bạn nam. Chọn ngẫu nhiên một bạn. Có bao nhiêu kết quả thuận lợi cho biến cố “Chọn được bạn nữ”? :: 23
= Số bạn nữ là $42-19=23$.
?= Chọn ngẫu nhiên một số tự nhiên có hai chữ số. Có bao nhiêu kết quả có thể? :: 90
= Các số từ 10 đến 99: $99-10+1=90$.
?= Hộp bút có 8 bút xanh, 5 bút đen và một số bút đỏ, tất cả 16 bút. Lấy ngẫu nhiên một bút. Có bao nhiêu kết quả thuận lợi cho biến cố “Lấy được bút đỏ”? :: 3
= Số bút đỏ là $16-8-5=3$.
?! Gieo một con xúc xắc. Liệt kê các kết quả thuận lợi cho mỗi biến cố:<br>A “Số chấm không nhỏ hơn 3”;<br>B “Số chấm là ước của 6”;<br>C “Số chấm là số chẵn và lớn hơn 2”.
= A: $3;4;5;6$.<br>B: $1;2;3;6$.<br>C: $4;6$.
?! Túi có 24 chiếc kẹo gồm 9 kẹo dâu, 8 kẹo cam, còn lại là kẹo bạc hà. Lấy ngẫu nhiên một chiếc.<br>a) Có bao nhiêu kết quả có thể?<br>b) Có bao nhiêu kết quả thuận lợi cho các biến cố “Lấy được kẹo bạc hà” và “Lấy được kẹo không phải vị dâu”?
= a) Có 24 kết quả.<br>b) Kẹo bạc hà: $24-9-8=7$ kết quả. Không phải vị dâu: $24-9=15$ kết quả.
?! Một tấm bìa tròn được chia thành 12 hình quạt bằng nhau, ghi các số từ 1 đến 12. Quay mũi tên và xem nó dừng ở số nào.<br>a) Liệt kê các kết quả thuận lợi cho biến cố “Mũi tên chỉ vào số nguyên tố”.<br>b) Viết một biến cố có đúng 4 kết quả thuận lợi.
= a) $2;3;5;7;11$.<br>b) Chẳng hạn “Mũi tên chỉ vào số chia hết cho 3”: các kết quả $3;6;9;12$.
== lt 45
? Chọn ngẫu nhiên một số từ 1 đến 50. Số kết quả thuận lợi cho “Số đó chia hết cho cả 4 và 6” là
> $4$ | $8$ | $2$ | $12$
= Chia hết cho cả 4 và 6 tức là chia hết cho 12: 12; 24; 36; 48. Có $4$ kết quả.
? Gieo một con xúc xắc và tung một đồng xu cùng lúc. Số kết quả có thể là
> $12$ | $8$ | $6$ | $2$
= Mỗi mặt xúc xắc đi với 2 mặt đồng xu: $6*2=12$.
? Tung một đồng xu hai lần. Ghi lại kết quả theo thứ tự, S là sấp, N là ngửa. Các kết quả thuận lợi cho “Có đúng một lần sấp” là
> SN; NS | SS; SN | SN | SS; NN
= Các kết quả có thể là SS, SN, NS, NN. Có đúng một lần sấp gồm SN; NS.
? Một hộp có 40 thẻ đánh số từ 1 đến 40. Số kết quả thuận lợi cho “Số trên thẻ có chữ số tận cùng là 3” là
> $4$ | $3$ | $13$ | $10$
= Các số 3; 13; 23; 33, có $4$ kết quả.
? Từ các chữ số 1; 2; 3, lập ngẫu nhiên một số có hai chữ số khác nhau. Số kết quả có thể là
> $6$ | $9$ | $3$ | $5$
= Các số 12; 13; 21; 23; 31; 32, có $6$ kết quả.
? Từ các chữ số 1; 2; 3, lập ngẫu nhiên một số có hai chữ số khác nhau. Số kết quả thuận lợi cho “Số lập được là số chẵn” là
> $2$ | $3$ | $1$ | $4$
= Các số chẵn là 12; 32, có $2$ kết quả.
? Bốn bạn An, Bình, Chi, Dũng. Chọn ngẫu nhiên hai bạn trực nhật. Số kết quả có thể là
> $6$ | $8$ | $12$ | $4$
= Các cặp: An–Bình, An–Chi, An–Dũng, Bình–Chi, Bình–Dũng, Chi–Dũng. Có $6$ kết quả.
? Trong 4 bạn An, Bình, Chi, Dũng chọn ngẫu nhiên hai bạn trực nhật. Số kết quả thuận lợi cho “Có bạn An” là
> $3$ | $6$ | $2$ | $4$
= An đi cùng Bình, Chi hoặc Dũng, có $3$ kết quả.
? Bảng cho biết số học sinh theo khối đăng kí bơi lội:@bang("Khối|6|7|8|9","Số học sinh|24|18|30|12")@Chọn ngẫu nhiên một bạn. Số kết quả thuận lợi cho “Bạn đó học khối 8 hoặc 9” là
> $42$ | $30$ | $84$ | $12$
= $30+12=42$.
? Biến cố nào có số kết quả thuận lợi nhiều nhất khi rút một thẻ từ hộp thẻ ghi số 1 đến 20?
> Số nhỏ hơn 12 | Số chẵn | Số nguyên tố | Số chia hết cho 3
= “Số nhỏ hơn 12” có 11 kết quả; số chẵn có 10; số nguyên tố có 8 (2; 3; 5; 7; 11; 13; 17; 19); số chia hết cho 3 có 6.
?? Hộp có 25 thẻ ghi số từ 1 đến 25. Rút ngẫu nhiên một thẻ.
+ Biến cố “Số chia cho 4 dư 1” có 7 kết quả thuận lợi. :: 1; 5; 9; 13; 17; 21; 25.
- Biến cố “Số là bội của 6” có 5 kết quả thuận lợi. :: 6; 12; 18; 24, có 4 kết quả.
+ Biến cố “Số là ước của 24” có 8 kết quả thuận lợi. :: 1; 2; 3; 4; 6; 8; 12; 24.
- Biến cố “Số có hai chữ số giống nhau” có 1 kết quả thuận lợi. :: 11 và 22, có 2 kết quả.
?? Lớp 8D có 40 học sinh: 22 nam, 18 nữ. Có 10 bạn nam và 5 bạn nữ bị cận thị. Chọn ngẫu nhiên một bạn.
+ Có 15 kết quả thuận lợi cho “Bạn đó bị cận thị”. :: $10+5=15$.
+ Có 13 kết quả thuận lợi cho “Bạn đó là nữ không cận thị”. :: $18-5=13$.
- Có 22 kết quả thuận lợi cho “Bạn đó không bị cận thị”. :: $40-15=25$.
- Có 37 kết quả thuận lợi cho “Bạn đó là nam hoặc bị cận thị”. :: 22 bạn nam và 5 bạn nữ cận thị: $22+5=27$.
?= Chọn ngẫu nhiên một số tự nhiên có hai chữ số. Có bao nhiêu kết quả thuận lợi cho biến cố “Số đó chia hết cho 9”? :: 10
= Các số 18; 27; ...; 99: $(99-18):9+1=10$.
?= Gieo đồng thời hai con xúc xắc khác màu. Có bao nhiêu kết quả thuận lợi cho biến cố “Tổng số chấm bằng 5”? :: 4
= Các kết quả $(1;4)$, $(2;3)$, $(3;2)$, $(4;1)$, có $4$ kết quả.
?= Lấy ngẫu nhiên một viên từ túi có bi đỏ và bi xanh. Có 14 kết quả thuận lợi cho “Lấy được bi đỏ”, số bi xanh ít hơn bi đỏ 5 viên. Có bao nhiêu kết quả có thể? :: 23
= Số bi xanh là $14-5=9$. Có $14+9=23$ kết quả có thể.
?= Chọn ngẫu nhiên một số nguyên $x$ thỏa mãn $-6<=x<=6$. Có bao nhiêu kết quả thuận lợi cho biến cố “$x^2>10$”? :: 6
= Các số $4;5;6;-4;-5;-6$, có $6$ kết quả.
?! Chọn ngẫu nhiên một số trong các số từ 1 đến 36.<br>a) Liệt kê kết quả thuận lợi cho biến cố “Số được chọn là số chính phương”.<br>b) Đếm số kết quả thuận lợi cho biến cố “Số được chọn không chia hết cho 3”.
= a) $1;4;9;16;25;36$.<br>b) Có $36:3=12$ số chia hết cho 3, nên có $36-12=24$ số không chia hết cho 3.
?! Tung một đồng xu ba lần, ghi kết quả theo thứ tự (S: sấp, N: ngửa).<br>a) Liệt kê tất cả các kết quả có thể.<br>b) Liệt kê kết quả thuận lợi cho biến cố “Có ít nhất hai lần sấp”.
= a) SSS, SSN, SNS, NSS, SNN, NSN, NNS, NNN: 8 kết quả.<br>b) SSS, SSN, SNS, NSS: 4 kết quả.
?! Trong một khối lớp, số học sinh tham gia các câu lạc bộ (mỗi bạn chọn một) là: Bóng đá 26, Cầu lông 20, Cờ vua 14, Mĩ thuật 18. Gặp ngẫu nhiên một bạn tham gia câu lạc bộ.<br>a) Có bao nhiêu kết quả có thể?<br>b) Có bao nhiêu kết quả thuận lợi cho biến cố “Bạn đó tham gia một môn thể thao có dùng bóng hoặc quả cầu”?<br>c) Có bao nhiêu kết quả thuận lợi cho biến cố “Bạn đó không tham gia Bóng đá”?
= a) $26+20+14+18=78$.<br>b) Bóng đá và Cầu lông: $26+20=46$.<br>c) $78-26=52$.
== nc 45
? Gieo hai con xúc xắc khác màu. Số kết quả có thể là
> $36$ | $12$ | $21$ | $6$
= Mỗi con có 6 kết quả, ghép lại có $6*6=36$ kết quả.
? Gieo hai con xúc xắc khác màu. Số kết quả thuận lợi cho “Tích số chấm là số lẻ” là
> $9$ | $18$ | $27$ | $6$
= Tích lẻ khi cả hai số đều lẻ: $3*3=9$ kết quả.
? Chọn ngẫu nhiên một số tự nhiên có ba chữ số. Số kết quả có thể là
> $900$ | $999$ | $899$ | $1000$
= Từ 100 đến 999: $999-100+1=900$.
? Từ các chữ số 0; 1; 2; 3, lập ngẫu nhiên một số có hai chữ số khác nhau. Số kết quả có thể là
> $9$ | $12$ | $6$ | $16$
= Chữ số hàng chục có 3 cách chọn (khác 0), hàng đơn vị có 3 cách chọn: $3*3=9$.
? Chọn ngẫu nhiên một số có hai chữ số. Số kết quả thuận lợi cho “Tổng hai chữ số bằng 8” là
> $8$ | $9$ | $7$ | $10$
= 17; 26; 35; 44; 53; 62; 71; 80, có $8$ kết quả.
? Đội có 3 bạn nam và 2 bạn nữ. Chọn ngẫu nhiên hai bạn. Số kết quả thuận lợi cho “Chọn được một nam và một nữ” là
> $6$ | $5$ | $10$ | $3$
= Mỗi bạn nam ghép với một trong 2 bạn nữ: $3*2=6$.
? Hộp có thẻ ghi số từ 1 đến $n$. Biết biến cố “Số trên thẻ chia hết cho 5” có đúng 6 kết quả thuận lợi. Giá trị lớn nhất của $n$ là
> $34$ | $30$ | $35$ | $29$
= Có đúng 6 bội của 5 (từ 5 đến 30) nên $30<=n<=34$. Lớn nhất là $34$.
? Chọn ngẫu nhiên hai số khác nhau từ tập hợp $\{1;2;3;4;5\}$ (không kể thứ tự). Số kết quả thuận lợi cho “Tổng hai số là số chẵn” là
> $4$ | $6$ | $10$ | $3$
= Cùng lẻ: (1;3), (1;5), (3;5); cùng chẵn: (2;4). Có $4$ kết quả.
?? Gieo đồng thời hai con xúc xắc khác màu.
+ Biến cố “Hai mặt có số chấm bằng nhau” có 6 kết quả thuận lợi. :: (1;1), (2;2), ..., (6;6).
+ Biến cố “Tổng số chấm bằng 7” có 6 kết quả thuận lợi. :: (1;6), (2;5), (3;4), (4;3), (5;2), (6;1).
- Biến cố “Tổng số chấm lớn hơn 10” có 2 kết quả thuận lợi. :: (5;6), (6;5), (6;6), có 3 kết quả.
- Biến cố “Tổng số chấm bằng 1” có 1 kết quả thuận lợi. :: Tổng nhỏ nhất là 2 nên không có kết quả thuận lợi nào.
?? Một hộp có 30 tấm thẻ ghi số từ 1 đến 30. Rút ngẫu nhiên một thẻ.
- Biến cố “Số chia hết cho 2 hoặc 3” có 25 kết quả thuận lợi. :: Có 15 số chia hết cho 2, 10 số chia hết cho 3, 5 số chia hết cho cả hai: $15+10-5=20$.
+ Biến cố “Số chia hết cho 2 và 3” có 5 kết quả thuận lợi. :: 6; 12; 18; 24; 30.
+ Biến cố “Số không chia hết cho 2 và cũng không chia hết cho 3” có 10 kết quả thuận lợi. :: $30-20=10$.
- Biến cố “Số có chứa chữ số 2” có 11 kết quả thuận lợi. :: 2; 12; 20 đến 29: $2+10=12$ kết quả.
?= Chọn ngẫu nhiên một số có hai chữ số. Có bao nhiêu kết quả thuận lợi cho biến cố “Chữ số hàng chục lớn hơn chữ số hàng đơn vị”? :: 45
= Chữ số hàng chục là 1 thì có 1 số, là 2 thì có 2 số, ..., là 9 thì có 9 số: $1+2+3+4+5+6+7+8+9=45$.
?= Gieo hai con xúc xắc khác màu. Có bao nhiêu kết quả thuận lợi cho biến cố “Tích số chấm bằng 12”? :: 4
= (2;6), (6;2), (3;4), (4;3), có $4$ kết quả.
?= Lớp có 36 học sinh: 20 bạn thích bóng đá, 15 bạn thích bơi, 7 bạn thích cả hai. Chọn ngẫu nhiên một bạn. Có bao nhiêu kết quả thuận lợi cho biến cố “Bạn đó không thích cả bóng đá lẫn bơi”? :: 8
= Số bạn thích ít nhất một môn: $20+15-7=28$. Còn lại $36-28=8$ bạn.
?! Gieo đồng thời hai con xúc xắc, một đỏ một xanh.<br>a) Lập bảng tổng số chấm của hai con xúc xắc.<br>b) Đếm số kết quả thuận lợi cho mỗi biến cố “Tổng bằng 8” và “Tổng chia hết cho 5”.
= a) @bang("+|1|2|3|4|5|6","1|2|3|4|5|6|7","2|3|4|5|6|7|8","3|4|5|6|7|8|9","4|5|6|7|8|9|10","5|6|7|8|9|10|11","6|7|8|9|10|11|12")@b) Tổng bằng 8 có 5 kết quả. Tổng chia hết cho 5 gồm tổng bằng 5 (4 kết quả) và bằng 10 (3 kết quả), có 7 kết quả.
?! Trong hộp có 5 thẻ ghi các số 2; 3; 4; 5; 6. Rút ngẫu nhiên cùng lúc hai thẻ.<br>a) Liệt kê các kết quả có thể.<br>b) Tìm số kết quả thuận lợi cho biến cố “Tích hai số trên thẻ là số chẵn”.
= a) {2;3}, {2;4}, {2;5}, {2;6}, {3;4}, {3;5}, {3;6}, {4;5}, {4;6}, {5;6}: 10 kết quả.<br>b) Tích lẻ chỉ khi cả hai số lẻ: {3;5}. Vậy có $10-1=9$ kết quả thuận lợi.
?! Từ nhà An đến trường có 3 con đường, từ trường đến thư viện có 2 con đường. An chọn ngẫu nhiên một cách đi từ nhà qua trường đến thư viện.<br>a) Có bao nhiêu kết quả có thể?<br>b) Trong 3 con đường từ nhà đến trường có 1 đường đang sửa; trong 2 đường đến thư viện có 1 đường đang sửa. Có bao nhiêu kết quả thuận lợi cho biến cố “An không đi qua đường đang sửa nào”?
= a) $3*2=6$ kết quả.<br>b) Từ nhà đến trường còn 2 đường tốt, từ trường đến thư viện còn 1 đường tốt: $2*1=2$ kết quả.
?! Chọn ngẫu nhiên một số từ 1 đến 100.<br>a) Có bao nhiêu kết quả thuận lợi cho biến cố “Số được chọn chia hết cho 4 hoặc 10”?<br>b) Có bao nhiêu kết quả thuận lợi cho biến cố “Số được chọn có tổng các chữ số bằng 10”?
= a) Có 25 số chia hết cho 4, 10 số chia hết cho 10, 5 số chia hết cho cả hai (chia hết cho 20). Số kết quả: $25+10-5=30$.<br>b) 19; 28; 37; 46; 55; 64; 73; 82; 91: 9 kết quả.
""")
