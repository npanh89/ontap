from t8 import doc
KEY, PHIEU, BAI_TAP = doc(31, r"""
== I. Hình thành kiến thức
# c ts Hoạt động 1. Tính xác suất bằng tỉ số
Túi có 3 viên bi đỏ và 5 viên bi xanh cùng kích thước. Lấy ngẫu nhiên một viên.
| a) Có [[8|2|15]] kết quả có thể. Các viên bi cùng kích thước, lấy ngẫu nhiên nên các kết quả này [[đồng khả năng|không đồng khả năng]].
| b) Có [[3|5|8]] kết quả thuận lợi cho biến cố “Lấy được bi đỏ”.
| c) Xác suất của biến cố “Lấy được bi đỏ” là [[3/8|3/5|5/8]].
| d) Xác suất của biến cố “Lấy được bi xanh” là [[5/8|5/3|3/8]].
! Ghi nhớ: nếu các kết quả có thể là đồng khả năng thì xác suất của biến cố $E$ là $P(E)=\f{k}{n}$, trong đó $n$ là số kết quả có thể, $k$ là số kết quả thuận lợi cho $E$.
# c bu Hoạt động 2. Các bước tính xác suất
Rút ngẫu nhiên một thẻ từ hộp có 20 thẻ cùng loại ghi số từ 1 đến 20. Tính xác suất của biến cố E “Rút được thẻ ghi số chia hết cho 6”.
| Bước 1. Các kết quả có thể: có [[20|6|19]] kết quả, đồng khả năng.
| Bước 2. Các kết quả thuận lợi cho E là [[6; 12; 18|6; 12|1; 2; 3; 6]], có [[3|2|4]] kết quả.
| Bước 3. $P(E)=$ [[3/20|1/10|3/17]].
# c db Hoạt động 3. Biến cố chắc chắn, biến cố không thể
Gieo một con xúc xắc cân đối.
- a) Xác suất của “Số chấm nhỏ hơn 10” :: [[1|0|1/6]]
- b) Xác suất của “Số chấm bằng 0” :: [[0|1|1/6]]
- c) Xác suất của “Số chấm là số lẻ” :: [[1/2|1/3|1/6]]
- d) Xác suất của “Số chấm ít nhất là 5” :: [[1/3|1/6|1/2]]
! Xác suất của một biến cố luôn nằm trong khoảng từ 0 đến 1. Biến cố chắc chắn có xác suất bằng 1, biến cố không thể có xác suất bằng 0.
# c dk Hoạt động 4. Khi nào dùng được công thức?
Công thức chỉ dùng khi các kết quả có thể là đồng khả năng.
- a) Gieo xúc xắc cân đối, xem số chấm :: [[Dùng được|Không dùng được]]
- b) Tung một cái đinh ghim, xem đầu nhọn hướng lên hay chạm bàn :: [[Không dùng được|Dùng được]]
- c) Rút thẻ từ hộp các thẻ cùng loại, đã xáo trộn :: [[Dùng được|Không dùng được]]
- d) Quay đĩa tròn chia thành 4 phần không bằng nhau, xem số ở mũi tên :: [[Không dùng được|Dùng được]]
== II. Luyện tập
# c b1 Bài 1. Chọn học sinh
Một nhóm có 6 bạn lớp 8A, 4 bạn lớp 8B và 2 bạn lớp 8C. Chọn ngẫu nhiên một bạn.
- a) Xác suất chọn được bạn lớp 8A :: [[1/2|6/10|1/3]]
- b) Xác suất chọn được bạn lớp 8B :: [[1/3|1/4|4/8]]
- c) Xác suất chọn được bạn không phải lớp 8C :: [[5/6|1/6|2/3]]
# v b2 Bài 2. Tìm chỗ sai
Hộp có 1 quả bóng đỏ và 9 quả bóng trắng cùng kích thước. Bạn Tú nói: “Lấy một quả thì chỉ có hai khả năng: đỏ hoặc trắng, nên xác suất lấy được bóng đỏ là $\f{1}{2}$.”<br>Tú nói đúng hay sai? Vì sao?
> Tú nói sai. Hai khả năng “đỏ” và “trắng” không đồng khả năng vì số bóng trắng nhiều hơn.<br>Phải coi mỗi quả bóng là một kết quả: có 10 kết quả đồng khả năng, 1 kết quả thuận lợi. Xác suất lấy được bóng đỏ là $\f{1}{10}$.
# v b3 Bài 3. Chọn số
Chọn ngẫu nhiên một số tự nhiên có hai chữ số. Tính xác suất của biến cố:<br>a) “Số được chọn là số tròn chục”; &nbsp; b) “Số được chọn có hai chữ số giống nhau”.
> Có $99-10+1=90$ kết quả đồng khả năng.<br>a) Các số 10; 20; ...; 90: 9 kết quả. Xác suất $\f{9}{90}=\f{1}{10}$.<br>b) Các số 11; 22; ...; 99: 9 kết quả. Xác suất $\f{9}{90}=\f{1}{10}$.
== III. Vận dụng
# v vd Bài 4. Gian hàng trò chơi
Ở hội chợ trường có trò quay đĩa chia thành 10 phần bằng nhau ghi số từ 1 đến 10. Người chơi thắng nếu mũi tên chỉ vào số chia hết cho 3.<br>a) Tính xác suất thắng.<br>b) Ban tổ chức muốn xác suất thắng bằng $\f{1}{2}$. Hãy nêu một luật chơi mới với chiếc đĩa này.
> a) Kết quả thuận lợi: 3; 6; 9. Xác suất thắng là $\f{3}{10}$.<br>b) Cần 5 kết quả thuận lợi, chẳng hạn “thắng nếu mũi tên chỉ vào số chẵn” (2; 4; 6; 8; 10), xác suất $\f{5}{10}=\f{1}{2}$.
""", r"""
== cb 40
? Gieo một con xúc xắc cân đối. Xác suất xuất hiện mặt 2 chấm là
> $\f{1}{6}$ | $\f{1}{2}$ | $\f{2}{6}$ | $\f{1}{3}$
= Có 6 kết quả đồng khả năng, 1 kết quả thuận lợi: $\f{1}{6}$.
? Tung một đồng xu cân đối. Xác suất xuất hiện mặt sấp là
> $\f{1}{2}$ | $1$ | $\f{1}{4}$ | $2$
= Có 2 kết quả đồng khả năng, 1 kết quả thuận lợi: $\f{1}{2}$.
? Một hộp có 4 bi đỏ và 6 bi xanh cùng kích thước. Lấy ngẫu nhiên một viên. Xác suất lấy được bi đỏ là
> $\f{2}{5}$ | $\f{2}{3}$ | $\f{3}{5}$ | $\f{1}{4}$
= $\f{4}{4+6}=\f{4}{10}=\f{2}{5}$.
? Xác suất của biến cố chắc chắn bằng
> $1$ | $0$ | $\f{1}{2}$ | $100$
= Biến cố chắc chắn luôn xảy ra nên có xác suất bằng $1$.
? Gieo một con xúc xắc cân đối. Xác suất của biến cố “Số chấm lớn hơn 2” là
> $\f{2}{3}$ | $\f{1}{3}$ | $\f{1}{2}$ | $\f{5}{6}$
= Kết quả thuận lợi: 3; 4; 5; 6. Xác suất $\f{4}{6}=\f{2}{3}$.
? Số nào sau đây <b>không</b> thể là xác suất của một biến cố?
> $\f{5}{4}$ | $0,3$ | $0$ | $\f{9}{10}$
= Xác suất không lớn hơn 1, mà $\f{5}{4}>1$.
? Rút ngẫu nhiên một thẻ từ hộp có 10 thẻ ghi số từ 1 đến 10. Xác suất rút được số chẵn là
> $\f{1}{2}$ | $\f{2}{5}$ | $\f{1}{10}$ | $\f{3}{5}$
= Có 5 số chẵn: $\f{5}{10}=\f{1}{2}$.
? Lớp 8A có 40 học sinh, trong đó 24 bạn nữ. Chọn ngẫu nhiên một bạn. Xác suất chọn được bạn nam là
> $\f{2}{5}$ | $\f{3}{5}$ | $\f{2}{3}$ | $\f{1}{2}$
= Có 16 bạn nam: $\f{16}{40}=\f{2}{5}$.
? Một đĩa tròn chia thành 8 phần bằng nhau, 3 phần tô đỏ. Quay mũi tên, xác suất mũi tên chỉ vào phần đỏ là
> $\f{3}{8}$ | $\f{3}{5}$ | $\f{5}{8}$ | $\f{1}{3}$
= 3 kết quả thuận lợi trong 8 kết quả đồng khả năng: $\f{3}{8}$.
? Chọn ngẫu nhiên một chữ cái trong từ “VIET NAM” (coi mỗi vị trí là một kết quả). Xác suất chọn được chữ A là
> $\f{1}{7}$ | $\f{1}{8}$ | $\f{2}{7}$ | $\f{1}{26}$
= Từ có 7 chữ cái, chữ A xuất hiện 1 lần: $\f{1}{7}$.
? Chọn ngẫu nhiên một ngày trong tháng 4 (30 ngày). Xác suất ngày đó có số thứ tự nhỏ hơn 7 là
> $\f{1}{5}$ | $\f{7}{30}$ | $\f{1}{6}$ | $\f{1}{7}$
= Các ngày 1 đến 6, có 6 kết quả: $\f{6}{30}=\f{1}{5}$.
? Điều kiện để dùng công thức $P(E)=\f{k}{n}$ là
> các kết quả có thể là đồng khả năng | số kết quả có thể là số chẵn | biến cố $E$ là biến cố chắc chắn | số kết quả thuận lợi khác 0
= Công thức tỉ số chỉ đúng khi các kết quả có thể là đồng khả năng.
? Hộp có 5 bút xanh, 3 bút đen, 2 bút đỏ cùng loại. Lấy ngẫu nhiên một bút. Xác suất lấy được bút đen hoặc đỏ là
> $\f{1}{2}$ | $\f{3}{10}$ | $\f{1}{5}$ | $\f{2}{3}$
= Có $3+2=5$ kết quả thuận lợi: $\f{5}{10}=\f{1}{2}$.
? Gieo một con xúc xắc cân đối. Biến cố nào có xác suất bằng $\f{1}{3}$?
> Số chấm chia hết cho 3 | Số chấm là số lẻ | Số chấm bằng 3 | Số chấm nhỏ hơn 4
= “Số chấm chia hết cho 3” có 2 kết quả thuận lợi (3; 6): $\f{2}{6}=\f{1}{3}$.
?? Hộp có 12 thẻ cùng loại ghi số từ 1 đến 12. Rút ngẫu nhiên một thẻ.
+ Xác suất rút được thẻ số 7 là $\f{1}{12}$. :: 1 kết quả thuận lợi trong 12 kết quả.
- Xác suất rút được số chia hết cho 5 là $\f{1}{5}$. :: Có 2 kết quả (5; 10): $\f{2}{12}=\f{1}{6}$.
+ Xác suất rút được số nhỏ hơn 4 là $\f{1}{4}$. :: 3 kết quả (1; 2; 3): $\f{3}{12}=\f{1}{4}$.
- Xác suất rút được số nguyên tố là $\f{1}{2}$. :: 2; 3; 5; 7; 11 có 5 kết quả: $\f{5}{12}$.
?? Túi có 2 bi vàng, 3 bi đỏ, 5 bi xanh cùng kích thước. Lấy ngẫu nhiên một viên.
+ Khả năng lấy được bi xanh là lớn nhất. :: Số bi xanh nhiều nhất.
- Xác suất lấy được bi vàng là $\f{1}{3}$. :: $\f{2}{10}=\f{1}{5}$.
+ Xác suất lấy được bi không phải màu đỏ là $0,7$. :: $\f{7}{10}=0,7$.
- Xác suất lấy được bi trắng là $0,1$. :: Không có bi trắng nên xác suất bằng 0.
?= Rút ngẫu nhiên một thẻ từ hộp thẻ ghi số 1 đến 25. Tính xác suất rút được số chia hết cho 5 (viết dưới dạng số thập phân). :: 0,2
= Có 5 kết quả thuận lợi: $\f{5}{25}=0,2$.
?= Gieo một con xúc xắc cân đối. Tính xác suất của biến cố “Số chấm không lớn hơn 3” (số thập phân). :: 0,5
= Kết quả thuận lợi: 1; 2; 3. Xác suất $\f{3}{6}=0,5$.
?= Túi có 20 viên kẹo, xác suất lấy ngẫu nhiên được kẹo dâu là $0,35$. Trong túi có bao nhiêu kẹo dâu? :: 7
= $0,35*20=7$ (viên).
?= Có 50 vé số lưu niệm, trong đó 4 vé trúng thưởng. Mua ngẫu nhiên một vé. Xác suất trúng thưởng là bao nhiêu phần trăm? :: 8 :: %
= $\f{4}{50}=\f{8}{100}$, tức là 8%.
?! Gieo một con xúc xắc cân đối. Tính xác suất của mỗi biến cố:<br>A “Số chấm là 1 hoặc 6”; B “Số chấm là ước của 4”; C “Số chấm khác 5”.
= A: 2 kết quả, $P(A)=\f{2}{6}=\f{1}{3}$.<br>B: 1; 2; 4, $P(B)=\f{3}{6}=\f{1}{2}$.<br>C: 5 kết quả, $P(C)=\f{5}{6}$.
?! Một tủ sách có 18 truyện tranh, 12 truyện ngắn và 10 sách khoa học. Lấy ngẫu nhiên một quyển. Tính xác suất lấy được:<br>a) truyện tranh; b) sách khoa học; c) quyển không phải truyện ngắn.
= Có $18+12+10=40$ kết quả đồng khả năng.<br>a) $\f{18}{40}=\f{9}{20}$; b) $\f{10}{40}=\f{1}{4}$; c) $\f{28}{40}=\f{7}{10}$.
?! Một đĩa tròn chia thành 9 hình quạt bằng nhau, ghi các số từ 1 đến 9. Quay mũi tên một lần.<br>a) Tính xác suất mũi tên chỉ vào số lẻ.<br>b) Tính xác suất mũi tên chỉ vào số lớn hơn 6.<br>c) Biến cố nào dễ xảy ra hơn?
= a) Các số 1; 3; 5; 7; 9: $\f{5}{9}$.<br>b) Các số 7; 8; 9: $\f{3}{9}=\f{1}{3}$.<br>c) $\f{5}{9}>\f{3}{9}$ nên biến cố ở câu a dễ xảy ra hơn.
== lt 45
? Chọn ngẫu nhiên một số từ 1 đến 30. Xác suất số đó là số nguyên tố là
> $\f{1}{3}$ | $\f{3}{10}$ | $\f{11}{30}$ | $\f{2}{5}$
= 2; 3; 5; 7; 11; 13; 17; 19; 23; 29: 10 kết quả. $\f{10}{30}=\f{1}{3}$.
? Tung một đồng xu cân đối hai lần. Xác suất cả hai lần đều sấp là
> $\f{1}{4}$ | $\f{1}{2}$ | $\f{1}{3}$ | $\f{3}{4}$
= Bốn kết quả đồng khả năng SS, SN, NS, NN; một kết quả thuận lợi: $\f{1}{4}$.
? Túi có 6 bi đỏ và một số bi xanh cùng kích thước. Xác suất lấy được bi đỏ là $\f{3}{7}$. Số bi xanh là
> $8$ | $14$ | $7$ | $10$
= Tổng số bi là $6:\f{3}{7}=14$. Số bi xanh là $14-6=8$.
? Bảng kết quả xếp loại học lực của 200 học sinh khối 8:@bang("Xếp loại|Tốt|Khá|Đạt|Chưa đạt","Số học sinh|60|90|44|6")@Chọn ngẫu nhiên một bạn. Xác suất bạn đó xếp loại Khá trở lên là
> $\f{3}{4}$ | $\f{9}{20}$ | $\f{3}{10}$ | $\f{97}{100}$
= $\f{60+90}{200}=\f{150}{200}=\f{3}{4}$.
? Gieo hai con xúc xắc cân đối khác màu. Xác suất tổng số chấm bằng 7 là
> $\f{1}{6}$ | $\f{7}{36}$ | $\f{1}{12}$ | $\f{5}{36}$
= 6 kết quả thuận lợi trong 36 kết quả: $\f{6}{36}=\f{1}{6}$.
? Chọn ngẫu nhiên một số có hai chữ số. Xác suất số đó chia hết cho 5 là
> $\f{1}{5}$ | $\f{1}{10}$ | $\f{2}{9}$ | $\f{19}{90}$
= Từ 10 đến 95 có $(95-10):5+1=18$ số. $\f{18}{90}=\f{1}{5}$.
? Trong 3 bạn Hoa, Lan, Mai chọn ngẫu nhiên 2 bạn. Xác suất Lan được chọn là
> $\f{2}{3}$ | $\f{1}{3}$ | $\f{1}{2}$ | $\f{3}{4}$
= Ba kết quả: Hoa–Lan, Hoa–Mai, Lan–Mai. Hai kết quả có Lan: $\f{2}{3}$.
? Biểu đồ cho biết phương tiện đến trường của 50 học sinh:@cot(["Xe đạp","Đi bộ","Xe buýt","Xe máy"],[20,12,10,8],20,5,"Số học sinh")@Chọn ngẫu nhiên một bạn. Xác suất bạn đó đi bộ hoặc đi xe đạp là
> $0,64$ | $0,4$ | $0,24$ | $0,36$
= $\f{20+12}{50}=\f{32}{50}=0,64$.
? Một hộp có thẻ ghi số từ 1 đến 100. Xác suất rút được số chia hết cho 7 là
> $0,14$ | $0,07$ | $\f{1}{7}$ | $0,15$
= Từ 7 đến 98 có 14 số: $\f{14}{100}=0,14$.
? Xác suất của biến cố $E$ là $0,38$. Xác suất biến cố $E$ không xảy ra là
> $0,62$ | $0,38$ | $0,52$ | $1,38$
= Số kết quả không thuận lợi bằng tổng trừ số kết quả thuận lợi nên xác suất là $1-0,38=0,62$.
?? Gieo đồng thời hai con xúc xắc cân đối khác màu.
+ Có 36 kết quả đồng khả năng. :: $6*6=36$.
- Xác suất tổng số chấm bằng 12 là $\f{1}{12}$. :: Chỉ có (6;6): $\f{1}{36}$.
+ Xác suất hai mặt có số chấm bằng nhau là $\f{1}{6}$. :: $\f{6}{36}=\f{1}{6}$.
- Tổng bằng 6 và tổng bằng 7 có xác suất như nhau. :: Tổng bằng 6 có 5 kết quả, tổng bằng 7 có 6 kết quả.
?? Một khối lớp có 120 học sinh, trong đó 48 bạn biết bơi; trong số biết bơi có 30 bạn nam. Khối có 64 bạn nam.
+ Xác suất chọn ngẫu nhiên được bạn biết bơi là $0,4$. :: $\f{48}{120}=0,4$.
+ Xác suất chọn được bạn nữ biết bơi là $0,15$. :: $\f{48-30}{120}=\f{18}{120}=0,15$.
- Xác suất chọn được bạn nam không biết bơi là $0,25$. :: $\f{64-30}{120}=\f{34}{120}=\f{17}{60}$.
- Xác suất chọn được bạn nữ lớn hơn $0,5$. :: $\f{56}{120}<0,5$.
?= Túi có 9 bi đỏ và $x$ bi xanh cùng kích thước. Xác suất lấy được bi xanh là $0,4$. Tìm $x$. :: 6
= $\f{x}{x+9}=0,4$, $x=0,4x+3,6$, $0,6x=3,6$, $x=6$.
?= Chọn ngẫu nhiên một số từ 1 đến 40. Xác suất số đó chia hết cho 3 và là số chẵn bằng bao nhiêu? (viết dưới dạng số thập phân) :: 0,15
= Chia hết cho 6: 6; 12; 18; 24; 30; 36, có 6 số. $\f{6}{40}=0,15$.
?= Tung đồng xu cân đối ba lần. Xác suất có đúng một lần ngửa là bao nhiêu (số thập phân)? :: 0,375
= Có 8 kết quả; thuận lợi: NSS, SNS, SSN. $\f{3}{8}=0,375$.
?= Hộp có 3 loại bóng: trắng, vàng, cam. Xác suất lấy được bóng trắng là $0,45$, bóng vàng là $0,3$. Xác suất lấy được bóng cam là bao nhiêu? :: 0,25
= $1-0,45-0,3=0,25$.
?! Từ các chữ số 1; 2; 3; 4 lập ngẫu nhiên một số có hai chữ số khác nhau.<br>a) Có bao nhiêu kết quả có thể?<br>b) Tính xác suất số lập được là số chẵn.<br>c) Tính xác suất số lập được chia hết cho 3.
= a) $4*3=12$ kết quả.<br>b) Hàng đơn vị là 2 hoặc 4, mỗi trường hợp có 3 số: 6 số. Xác suất $\f{6}{12}=\f{1}{2}$.<br>c) Tổng hai chữ số chia hết cho 3: 12; 21; 24; 42, có 4 số. Xác suất $\f{4}{12}=\f{1}{3}$.
?! Số áo bán được theo cỡ trong một ngày:@bang("Cỡ|S|M|L|XL","Số áo|12|20|13|5")@Chọn ngẫu nhiên một áo trong số áo đã bán. Tính xác suất áo đó:<br>a) cỡ M; b) cỡ S hoặc L; c) không phải cỡ XL.
= Tổng số áo: $12+20+13+5=50$.<br>a) $\f{20}{50}=0,4$; b) $\f{25}{50}=0,5$; c) $\f{45}{50}=0,9$.
?! Hai bạn An và Bình chơi trò gieo một con xúc xắc cân đối: An thắng nếu số chấm là 1; 2, Bình thắng nếu số chấm là 3; 4; 5; 6.<br>a) Tính xác suất thắng của mỗi bạn. Trò chơi có công bằng không?<br>b) Sửa luật để trò chơi công bằng.
= a) An: $\f{2}{6}=\f{1}{3}$; Bình: $\f{4}{6}=\f{2}{3}$. Trò chơi không công bằng.<br>b) Chẳng hạn An thắng khi số chấm lẻ, Bình thắng khi số chấm chẵn, mỗi bạn có xác suất $\f{1}{2}$.
== nc 45
? Gieo hai con xúc xắc cân đối khác màu. Xác suất có ít nhất một mặt 6 chấm là
> $\f{11}{36}$ | $\f{1}{3}$ | $\f{1}{6}$ | $\f{1}{36}$
= Không có mặt 6: $5*5=25$ kết quả. Có ít nhất một mặt 6: $36-25=11$. Xác suất $\f{11}{36}$.
? Chọn ngẫu nhiên hai số khác nhau từ $\{1;2;3;4\}$. Xác suất tổng của chúng lớn hơn 5 là
> $\f{1}{3}$ | $\f{1}{2}$ | $\f{1}{6}$ | $\f{2}{3}$
= Sáu cặp: {1;2}, {1;3}, {1;4}, {2;3}, {2;4}, {3;4}. Tổng lớn hơn 5: {2;4}, {3;4}. $\f{2}{6}=\f{1}{3}$.
? Đội có 3 nam và 2 nữ. Chọn ngẫu nhiên hai bạn. Xác suất chọn được hai bạn cùng giới là
> $\f{2}{5}$ | $\f{3}{5}$ | $\f{1}{2}$ | $\f{3}{10}$
= Có 10 cặp. Hai nam: 3 cặp, hai nữ: 1 cặp. $\f{4}{10}=\f{2}{5}$.
? Túi có 4 bi đỏ và 8 bi xanh. Cần thêm vào bao nhiêu bi đỏ để xác suất lấy được bi đỏ bằng $\f{1}{2}$?
> $4$ | $8$ | $2$ | $6$
= Số bi đỏ phải bằng số bi xanh là 8, nên thêm $4$ viên.
? Chọn ngẫu nhiên số $a$ từ $\{1;2;3\}$ và số $b$ từ $\{4;5\}$. Xác suất $a*b$ là số chẵn là
> $\f{2}{3}$ | $\f{1}{2}$ | $\f{1}{3}$ | $\f{5}{6}$
= 6 kết quả. Tích lẻ khi $a$ lẻ và $b=5$: 2 kết quả. Tích chẵn: 4 kết quả, $\f{4}{6}=\f{2}{3}$.
? Một mảnh bìa hình vuông cạnh 4 chia thành 16 ô vuông bằng nhau, tô đen các ô trên hai đường chéo. Chọn ngẫu nhiên một ô. Xác suất chọn được ô đen là
> $\f{1}{2}$ | $\f{1}{4}$ | $\f{7}{16}$ | $\f{9}{16}$
= Mỗi đường chéo có 4 ô, hai đường chéo không có ô chung nên có 8 ô đen: $\f{8}{16}=\f{1}{2}$.
? Trong hộp có 15 quả cầu ghi số từ 1 đến 15. Lấy một quả ghi số 7 ra ngoài, rồi lấy ngẫu nhiên một quả trong số còn lại. Xác suất quả đó ghi số lẻ là
> $\f{1}{2}$ | $\f{8}{15}$ | $\f{7}{15}$ | $\f{4}{7}$
= Còn 14 quả, trong đó có $8-1=7$ số lẻ: $\f{7}{14}=\f{1}{2}$.
? Một mã khóa gồm một chữ số từ 0 đến 9. Người quên mã thử ngẫu nhiên từng số, không thử lại số đã sai. Xác suất mở được trong nhiều nhất 3 lần thử là
> $\f{3}{10}$ | $\f{1}{3}$ | $\f{1}{10}$ | $\f{1}{8}$
= Ba lần thử ứng với 3 số khác nhau trong 10 số, mã đúng rơi vào 3 số đó với xác suất $\f{3}{10}$.
?? Hộp I có 3 bi đỏ, 2 bi xanh. Hộp II có 6 bi đỏ, 5 bi xanh. Các viên bi cùng kích thước.
+ Xác suất lấy được bi đỏ từ hộp I là $0,6$. :: $\f{3}{5}=0,6$.
- Hộp II có nhiều bi đỏ hơn nên lấy từ hộp II dễ được bi đỏ hơn. :: $\f{6}{11}<\f{3}{5}$ vì $30<33$. Lấy từ hộp I dễ được bi đỏ hơn.
+ Nếu thêm 1 bi đỏ vào hộp II thì xác suất lấy được bi đỏ là $\f{7}{12}$. :: $\f{6+1}{11+1}=\f{7}{12}$.
- Đổ hai hộp vào nhau, xác suất lấy được bi xanh là $0,5$. :: Có 7 bi xanh trong 16 viên: $\f{7}{16}$.
?? Ba tấm thẻ ghi số 1; 2; 3. Xếp ngẫu nhiên ba thẻ thành một hàng để được số có ba chữ số.
+ Có 6 kết quả có thể. :: 123; 132; 213; 231; 312; 321.
+ Xác suất số tạo thành là số lẻ bằng $\f{2}{3}$. :: 123; 213; 231; 321: $\f{4}{6}=\f{2}{3}$.
- Xác suất số tạo thành lớn hơn 300 bằng $\f{1}{2}$. :: 312; 321: $\f{2}{6}=\f{1}{3}$.
- Xác suất số tạo thành chia hết cho 3 bằng $\f{1}{3}$. :: Tổng các chữ số là 6 nên mọi số đều chia hết cho 3, xác suất bằng 1.
?= Chọn ngẫu nhiên một số có ba chữ số. Xác suất số đó có ba chữ số giống nhau là bao nhiêu (số thập phân)? :: 0,01
= Các số 111; 222; ...; 999 có 9 số: $\f{9}{900}=0,01$.
?= Túi có $n$ viên bi, trong đó 5 viên đỏ. Thêm vào 3 viên đỏ thì xác suất lấy được bi đỏ là $0,4$. Tìm $n$. :: 17
= $\f{8}{n+3}=0,4$, $n+3=20$, $n=17$.
?= Gieo hai con xúc xắc cân đối khác màu. Tính xác suất để hiệu số chấm (lấy số lớn trừ số bé) bằng 3, viết kết quả làm tròn đến hàng phần trăm. :: 0,17
= (1;4), (2;5), (3;6) và ngược lại, có 6 kết quả: $\f{6}{36}≈0,17$.
?! Một hộp có 50 thẻ ghi số từ 1 đến 50. Rút ngẫu nhiên một thẻ. Tính xác suất của biến cố:<br>a) “Số trên thẻ chia hết cho 2 hoặc 5”;<br>b) “Số trên thẻ có tổng các chữ số bằng 5”.
= a) Chia hết cho 2: 25 số; chia hết cho 5: 10 số; chia hết cho 10: 5 số. Số kết quả thuận lợi $25+10-5=30$. Xác suất $\f{30}{50}=0,6$.<br>b) 5; 14; 23; 32; 41; 50: 6 số. Xác suất $\f{6}{50}=0,12$.
?! Lớp 8E có 45 học sinh. Có 28 bạn thích Toán, 22 bạn thích Văn, 5 bạn không thích môn nào trong hai môn.<br>a) Có bao nhiêu bạn thích cả hai môn?<br>b) Chọn ngẫu nhiên một bạn. Tính xác suất bạn đó chỉ thích Toán.
= a) Số bạn thích ít nhất một môn: $45-5=40$. Số bạn thích cả hai: $28+22-40=10$.<br>b) Chỉ thích Toán: $28-10=18$ bạn. Xác suất $\f{18}{45}=\f{2}{5}$.
?! Hai người chơi oẳn tù tì (búa, kéo, bao), mỗi người ra ngẫu nhiên.<br>a) Có bao nhiêu kết quả có thể?<br>b) Tính xác suất hai người hòa.<br>c) Tính xác suất người thứ nhất thắng.
= a) $3*3=9$ kết quả đồng khả năng.<br>b) Hòa khi ra giống nhau: 3 kết quả, $\f{3}{9}=\f{1}{3}$.<br>c) Búa thắng kéo, kéo thắng bao, bao thắng búa: 3 kết quả, $\f{3}{9}=\f{1}{3}$.
?! Một túi có bi đỏ, bi xanh và bi vàng cùng kích thước, tất cả 30 viên. Xác suất lấy được bi đỏ là $\f{2}{5}$, số bi xanh gấp đôi số bi vàng.<br>a) Tính số bi mỗi màu.<br>b) Bỏ bớt bao nhiêu bi đỏ thì xác suất lấy được bi đỏ còn $\f{1}{4}$?
= a) Số bi đỏ: $30*\f{2}{5}=12$. Còn 18 viên, gọi số bi vàng là $x$: $3x=18$, $x=6$. Có 6 bi vàng và 12 bi xanh.<br>b) Gọi số bi đỏ bỏ bớt là $y$: $\f{12-y}{30-y}=\f{1}{4}$, $48-4y=30-y$, $3y=18$, $y=6$. Bỏ bớt 6 viên bi đỏ.
""")
