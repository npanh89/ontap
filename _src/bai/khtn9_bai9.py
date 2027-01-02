from k9 import bai
B = bai(9, "Thực hành đo tiêu cự của thấu kính hội tụ", "📏", """
🎯 | Mục tiêu | Đo được tiêu cự bằng dụng cụ đơn giản
🧰 | Dụng cụ | Đèn, vật chữ F, thấu kính, màn, thước
📊 | Số liệu | Lập bảng, tính giá trị trung bình
📝 | Báo cáo | Nhận xét, nguyên nhân sai số
""", r"""
@@ I. Cơ sở lí thuyết
@ Hoạt động 1. Khi vật cách thấu kính d = 2f
{{thau_kinh(60,120)}}
: a) Ảnh là ảnh [[thật|ảo]], ngược chiều và cao [[bằng|gấp đôi|bằng một nửa]] vật.
: b) Khoảng cách từ ảnh đến thấu kính d' = [[2f|f|4f]].
: c) Vì vậy d + d' = [[4f|2f|f]] và tiêu cự được tính theo công thức [[f = (d + d') : 4|f = (d + d') : 2|f = 4(d + d')]].
@ Hoạt động 2. Dụng cụ và công dụng
% Nguồn sáng | Vật sáng | Tạo ảnh | Hứng ảnh | Đo khoảng cách
* Đèn :: Nguồn sáng
* Khe hình chữ F trên tấm chắn :: Vật sáng
* Thấu kính hội tụ :: Tạo ảnh
* Màn chắn :: Hứng ảnh
* Giá quang học có gắn thước :: Đo khoảng cách
@@ II. Tiến hành
@ Hoạt động 3. Sắp xếp các bước
% Bước 1 | Bước 2 | Bước 3 | Bước 4 | Bước 5
* Lắp đèn, khe chữ F, thấu kính, màn lên giá; thấu kính ở chính giữa vật và màn :: Bước 1
* Dịch vật và màn ra xa thấu kính những khoảng bằng nhau đến khi ảnh rõ nét, cao bằng vật :: Bước 2
* Đo khoảng cách d từ vật đến thấu kính và d' từ thấu kính đến màn :: Bước 3
* Lặp lại phép đo ít nhất 3 lần, ghi vào bảng :: Bước 4
* Tính f mỗi lần và giá trị trung bình :: Bước 5
! kiểm tra ảnh bằng vật bằng cách đo chiều cao h và h'.
@ Hoạt động 4. Xử lí bảng số liệu
Kết quả của một nhóm.{{bang("Lần đo | d (mm) | d' (mm) | h (mm) | h' (mm);;1 | 200 | 202 | 20 | 20;;2 | 199 | 201 | 20 | 20;;3 | 201 | 201 | 20 | 20")}}
: a) Lần 1: f = (200 + 202) : 4 = [[100,5 mm|201 mm|402 mm]].
: b) Lần 2: f = [[100 mm|200 mm|99 mm]]; lần 3: f = [[100,5 mm|201 mm|100 mm]].
: c) Giá trị trung bình của f khoảng [[100,3 mm|201 mm|99 mm]].
@@ III. Đánh giá
@ Bài 1. Nguyên nhân gây sai số và cách khắc phục
% Đo nhiều lần, lấy trung bình | Dịch chậm, quan sát kĩ | Đặt mắt vuông góc với thước | Chỉnh lại giá quang học
* Khó xác định vị trí ảnh rõ nét nhất :: Dịch chậm, quan sát kĩ
* Đọc thước bị lệch :: Đặt mắt vuông góc với thước
* Vật, thấu kính, màn không vuông góc trục chính :: Chỉnh lại giá quang học
* Kết quả mỗi lần đo khác nhau một chút :: Đo nhiều lần, lấy trung bình
@w Bài 2. Viết báo cáo
Viết phần nhận xét: kết quả thu được so với số ghi 100 mm trên thấu kính, nguyên nhân chênh lệch.
> Tiêu cự trung bình khoảng 100,3 mm, lệch 0,3 mm (0,3%) so với giá trị ghi trên thấu kính, kết quả tốt. Sai số do xác định vị trí ảnh rõ nét, do chia độ của thước, do bề dày thấu kính.
@w Bài 3. Cách đo khác
Không có đèn và khe chữ F, em đo gần đúng tiêu cự của thấu kính hội tụ thế nào?
> Hứng ảnh của một vật rất xa (cửa sổ, cây ngoài sân) lên tờ giấy, dịch giấy đến khi ảnh rõ nét nhất. Khoảng cách từ thấu kính đến giấy xấp xỉ tiêu cự. Không nhìn Mặt Trời qua thấu kính.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Trong bài thực hành đo tiêu cự, ta cần tìm vị trí để ảnh thật
= cao bằng vật và rõ nét
- cao gấp đôi vật
- nhỏ bằng nửa vật
- cùng chiều với vật
> Khi đó d = d' = 2f.
? Khi ảnh thật cao bằng vật thì khoảng cách từ vật đến thấu kính bằng
= 2f
- f
- 4f
- f/2
> Ảnh cũng cách thấu kính 2f.
? Công thức tính tiêu cự trong bài thực hành là
= $f = \dfrac{d + d'}{4}$
- $f = \dfrac{d + d'}{2}$
- $f = d + d'$
- $f = \dfrac{d - d'}{4}$
> d + d' = 4f.
? Vật sáng dùng trong thí nghiệm thường là khe hình chữ F vì
= dễ nhận ra ảnh ngược chiều so với vật
- chữ F phát ra nhiều ánh sáng hơn
- chữ F có đúng một trục đối xứng
- chữ F là kí hiệu của tiêu điểm
> Chữ F không có trục đối xứng nên dễ thấy ảnh bị đảo.
? Dụng cụ dùng để hứng ảnh là
= màn chắn
- gương phẳng
- thấu kính
- đèn
> Ảnh thật hứng được trên màn.
? Để đo khoảng cách trên giá quang học ta dùng
= thước có chia mm
- đồng hồ bấm giây
- cân điện tử
- nhiệt kế
> Giá quang học thường có sẵn thước.
? Khi dịch vật và màn để giữ thấu kính ở chính giữa, cần dịch
= hai khoảng bằng nhau
- chỉ dịch màn
- chỉ dịch vật
- hai khoảng tùy ý
> Để luôn có d = d'.
? Vì sao cần đo ít nhất ba lần?
= Để giảm sai số ngẫu nhiên
- Để ảnh to hơn
- Để tiêu cự thay đổi
- Để thấu kính nóng lên
> Lấy giá trị trung bình.
? Nếu d = d' = 24 cm và ảnh bằng vật thì tiêu cự là
= 12 cm
- 24 cm
- 48 cm
- 6 cm
> (24 + 24) : 4 = 12.
? Khi đo được d + d' = 60 cm (ảnh bằng vật), tiêu cự là
= 15 cm
- 30 cm
- 20 cm
- 60 cm
> 60 : 4 = 15.
? Thấu kính, khe sáng và màn phải đặt
= song song với nhau, tâm nằm trên trục chính
- vuông góc với nhau từng đôi một
- nghiêng 45° so với thước
- chồng sát vào nhau
> Giúp ảnh rõ nét, không méo.
? Đèn trong thí nghiệm có vai trò
= chiếu sáng khe chữ F
- làm nóng thấu kính
- hứng ảnh trên màn
- đo khoảng cách
> Khe trở thành vật sáng.
? Thấu kính phân kì có dùng được trong bài thực hành này không?
= Không, vì không cho ảnh thật của vật thật
- Có, vì cũng cho ảnh bằng vật
- Có, nếu để gần đèn
- Không, vì quá nặng
> Ảnh ảo không hứng được trên màn.
? Khi chưa thấy ảnh trên màn ở mọi vị trí, nguyên nhân có thể là
= vật nằm trong khoảng tiêu cự
- thước quá dài
- phòng quá tối
- đèn quá sáng
> Khi d nhỏ hơn f chỉ có ảnh ảo.
? Không được dùng thấu kính hội tụ để
= nhìn trực tiếp vào Mặt Trời
- quan sát chữ trên trang sách
- hứng ảnh ngọn nến
- quan sát côn trùng
> Ánh sáng hội tụ gây bỏng mắt.
?ds Xét vị trí cho ảnh thật bằng vật.
+ Vật và ảnh cách nhau 4f. > 2f + 2f.
+ Ảnh ngược chiều với vật. > Ảnh thật.
- Ảnh và vật cùng một phía của thấu kính. > Khác phía.
- Nếu đổi chỗ vật và màn thì không thu được ảnh. > Vẫn thu được vì d = d'.
?ds Xét cách làm thực hành.
+ Nên làm trong phòng tối vừa phải. > Dễ quan sát ảnh.
+ Khi đo cần đọc thước theo phương vuông góc. > Giảm sai số đọc.
- Chỉ cần đo d, không cần kiểm tra chiều cao ảnh. > Phải kiểm tra h' = h.
- Chạm tay vào mặt thấu kính không ảnh hưởng gì. > Vân tay làm mờ ảnh.
?ds Một nhóm đo được f = 9,8 cm; 10,1 cm; 10,1 cm.
+ Giá trị trung bình là 10,0 cm. > 30,0 : 3.
+ Nếu thấu kính ghi 10 cm thì kết quả tốt. > Sai lệch rất nhỏ.
- Nên bỏ kết quả 9,8 cm vì không giống hai lần kia. > Chênh lệch nhỏ là bình thường, không được tự ý bỏ.
+ Chênh lệch giữa các lần đo do sai số ngẫu nhiên. > Do xác định vị trí ảnh, đọc thước.
?tl Chứng minh khi vật thật cách thấu kính hội tụ 2f thì ảnh bằng vật và cách thấu kính 2f.
> Theo tam giác đồng dạng: $\dfrac{h'}{h} = \dfrac{d'}{d} = \dfrac{d' - f}{f}$. Với d = 2f: $\dfrac{d'}{2f} = \dfrac{d' - f}{f}$, suy ra d' = 2d' − 2f, d' = 2f. Khi đó h' : h = d' : d = 1 nên ảnh bằng vật.
?tl Nêu các bước tiến hành đo tiêu cự của thấu kính hội tụ.
> Lắp đèn, khe chữ F, thấu kính, màn lên giá theo thứ tự; đặt thấu kính ở giữa, vật và màn sát thấu kính; dịch vật và màn ra xa những khoảng bằng nhau đến khi thu được ảnh rõ nét, cao bằng vật; đo d, d'; tính f = (d + d') : 4; lặp lại ít nhất 3 lần rồi lấy giá trị trung bình.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Một nhóm đo d = 30,2 cm, d' = 29,8 cm với ảnh bằng vật. Tiêu cự là
= 15,0 cm
- 30,0 cm
- 60,0 cm
- 7,5 cm
> 60,0 : 4.
? Ba lần đo cho f = 14,8; 15,0; 15,2 cm. Kết quả trung bình là
= 15,0 cm
- 14,8 cm
- 15,2 cm
- 45,0 cm
> 45,0 : 3.
? Giá quang học dài 80 cm. Có thể dùng phương pháp ảnh bằng vật với thấu kính có tiêu cự lớn nhất là
= 20 cm
- 40 cm
- 80 cm
- 10 cm
> 4f không quá 80 cm.
? Khi vật cách thấu kính 25 cm, màn cách thấu kính 25 cm nhưng ảnh không rõ nét. Tiêu cự của thấu kính
= khác 12,5 cm
- bằng 12,5 cm
- bằng 25 cm
- bằng 50 cm
> Nếu f = 12,5 cm thì ảnh phải rõ ở vị trí này.
? Vật cách thấu kính 40 cm cho ảnh rõ trên màn cách thấu kính 40 cm. Dịch vật lại gần thêm 10 cm, muốn ảnh rõ phải đặt màn cách thấu kính
= 60 cm
- 50 cm
- 30 cm
- 40 cm
> f = 20; d = 30; d' = 600 : 10 = 60.
? Dùng thấu kính hứng ảnh của tòa nhà ở rất xa lên giấy, ảnh rõ nét khi giấy cách thấu kính 18 cm. Tiêu cự khoảng
= 18 cm
- 9 cm
- 36 cm
- 4,5 cm
> Vật ở rất xa cho ảnh tại tiêu điểm.
? Một học sinh đo chiều cao vật 20 mm, chiều cao ảnh 26 mm. Để ảnh bằng vật, cần
= dịch vật ra xa thấu kính hơn và dịch màn lại gần hơn
- dịch vật lại gần thấu kính và dịch màn ra xa
- thay đèn sáng hơn
- che một nửa thấu kính
> Ảnh lớn hơn vật nghĩa là d đang nhỏ hơn 2f.
? Thước có độ chia nhỏ nhất 1 mm. Cách ghi kết quả đo phù hợp là
= 24,5 cm
- 24,5127 cm
- 24 cm rưỡi khoảng
- gần 25 cm
> Ghi đến mm.
? Sai lệch giữa kết quả 9,7 cm và giá trị ghi trên thấu kính 10 cm là
= 3%
- 0,3%
- 30%
- 7%
> 0,3 : 10.
? Nếu thấu kính không ở chính giữa vật và màn mà vẫn thu được ảnh rõ nét thì
= ảnh không bằng vật, không dùng được công thức f = (d + d') : 4
- ảnh vẫn bằng vật, công thức vẫn đúng
- ảnh là ảnh ảo
- thấu kính là phân kì
> Công thức này chỉ đúng khi d = d' = 2f. Cần dịch vật và màn ra xa thấu kính những khoảng bằng nhau.
? Hai bạn dùng thấu kính f = 10 cm. Khi thu được ảnh rõ nét, cao bằng vật thì vật và màn cách nhau khoảng
= 40 cm
- 20 cm
- 10 cm
- 80 cm
> d + d' = 4f = 40 cm.
? Khi dùng đèn có kính lọc màu đỏ rồi kính lọc màu lam, tiêu cự đo được hơi khác nhau do
= chiết suất của thủy tinh khác nhau với mỗi màu
- kính lọc làm thay đổi hình dạng thấu kính
- đèn đỏ sáng hơn đèn lam
- thước bị dãn ra
> Ánh sáng lam bị khúc xạ mạnh hơn nên tiêu cự ngắn hơn một chút.
?ds Bảng số liệu của nhóm B (ảnh bằng vật).{{bang("Lần | d (cm) | d' (cm);;1 | 24,1 | 24,3;;2 | 24,0 | 24,0;;3 | 23,8 | 24,2")}}
+ Lần 1 cho f = 12,1 cm. > 48,4 : 4.
+ Lần 2 và lần 3 cho cùng giá trị f. > Cùng tổng 48,0 cm nên f = 12,0.
- Giá trị trung bình là 24 cm. > Khoảng 12,03 cm.
+ Thấu kính có thể ghi f = 12 cm. > Phù hợp kết quả.
?ds Xét các thay đổi trong thí nghiệm.
+ Dùng thấu kính f lớn hơn thì khoảng cách vật, màn phải lớn hơn. > Bằng 4f.
- Tăng độ sáng đèn làm tiêu cự tăng. > Tiêu cự không phụ thuộc độ sáng.
+ Dùng vật là ngọn nến vẫn đo được. > Ngọn nến là vật sáng.
- Che một phần thấu kính làm ảnh mất một phần. > Ảnh vẫn đủ nhưng tối hơn.
?so Đo được d = 19,8 cm, d' = 20,2 cm khi ảnh bằng vật. Tính tiêu cự. | 10 | cm
> 40 : 4 = 10.
?so Bốn lần đo f: 9,9; 10,2; 10,0; 10,3 cm. Tính giá trị trung bình. | 10.1 | cm
> 40,4 : 4 = 10,1.
?so Thấu kính f = 8 cm. Khi ảnh bằng vật, khoảng cách từ vật đến màn là bao nhiêu? | 32 | cm
> 4 · 8 = 32.
?tl Một nhóm đo: lần 1 d = d' = 20 cm; lần 2 d = d' = 20,4 cm; lần 3 d = d' = 19,6 cm. Tính tiêu cự trung bình và độ lệch lớn nhất so với giá trị trung bình.
> f₁ = 10 cm; f₂ = 10,2 cm; f₃ = 9,8 cm. Trung bình 10 cm. Độ lệch lớn nhất 0,2 cm (2%).
?tl So sánh ưu, nhược điểm của hai cách đo: ảnh bằng vật và hứng ảnh vật ở rất xa.
> Ảnh bằng vật: chính xác hơn, làm được trong phòng, nhưng cần giá quang học, mất thời gian chỉnh. Hứng ảnh vật ở xa: nhanh, dụng cụ đơn giản, nhưng chỉ gần đúng, cần vật ở xa đủ sáng.
# nc | Bài tập vận dụng | Nâng cao | 30
? Khi đang dịch vật và màn ra xa thấu kính, thấy ảnh trên màn rõ nét nhưng lớn hơn vật, ta cần
= tiếp tục dịch vật và màn ra xa thấu kính những khoảng bằng nhau
- dừng lại và ghi ngay số liệu
- đưa vật vào trong khoảng tiêu cự
- thay màn bằng tấm kính trong
> Ảnh lớn hơn vật khi f < d < 2f, tức là vật chưa ra tới vị trí 2f.
? Cho bảng số liệu: d = 15,1 cm; d' = 14,9 cm; h = h' = 2 cm. Tiêu cự của thấu kính là
= 7,5 cm
- 15 cm
- 30 cm
- 3,75 cm
> (15,1 + 14,9) : 4 = 7,5.
? Khi ảnh vừa rõ nét, đo được h = 20 mm, h' = 26 mm. Nhận xét đúng là
= chưa đạt yêu cầu vì ảnh chưa cao bằng vật
- đạt yêu cầu vì ảnh đã rõ nét
- thấu kính đang dùng là thấu kính phân kì
- tiêu cự của thấu kính bằng 26 mm
> Cần điều chỉnh tiếp đến khi h' = h.
? Hai nhóm đo cùng một thấu kính: nhóm 1 đo một lần được 10,4 cm; nhóm 2 đo ba lần được 9,9; 10,0; 10,1 cm. Kết quả nhóm 2 đáng tin hơn vì
= đo nhiều lần, các giá trị gần nhau và lấy trung bình
- giá trị nhỏ hơn luôn chính xác hơn
- nhóm 2 dùng thấu kính khác
- nhóm 1 không dùng giá quang học
> Lặp lại phép đo giúp giảm sai số ngẫu nhiên.
?ds Bốn nhóm đo cùng loại thấu kính ghi f = 100 mm.{{bang("Nhóm | A | B | C | D;;d + d' (mm) | 402 | 398 | 440 | 400;;h' so với h | bằng | bằng | lớn hơn | bằng")}}
+ Nhóm A được f = 100,5 mm. > 402 : 4.
+ Nhóm C chưa thực hiện đúng yêu cầu của thí nghiệm. > Ảnh chưa cao bằng vật.
- Kết quả nhóm B là 199 mm. > 398 : 4 = 99,5 mm.
+ Nếu bỏ nhóm C, giá trị trung bình của ba nhóm còn lại là 100 mm. > (100,5 + 99,5 + 100) : 3.
?so Khi ảnh rõ nét và cao bằng vật, vật cách màn 48 cm. Tính tiêu cự của thấu kính. | 12 | cm
> 48 : 4 = 12.
?tl Trong lúc làm thực hành, nhóm em gặp ba tình huống: a) không thu được ảnh dù đã dịch màn; b) ảnh rõ nét nhưng nhỏ hơn vật; c) ảnh bị mờ một bên. Nêu nguyên nhân và cách xử lí.
> a) Vật có thể đang nằm trong khoảng tiêu cự nên ảnh là ảnh ảo; dịch vật ra xa thấu kính. Cũng cần kiểm tra đèn đã bật, khe chữ F, thấu kính, màn cùng độ cao.<br>b) Vật đang ở xa hơn 2f; đưa vật lại gần thấu kính rồi chỉnh màn, làm đến khi ảnh rõ nét và cao bằng vật.<br>c) Màn hoặc thấu kính chưa vuông góc với trục chính; chỉnh lại trên giá quang học.
?tl Lớp em có 8 nhóm, mỗi nhóm đo cùng một loại thấu kính. Hãy đề xuất cách tổng hợp kết quả để biết giá trị đáng tin cậy nhất và phát hiện nhóm đo sai.
> Lập bảng chung 8 giá trị f, vẽ biểu đồ điểm, tính trung bình và khoảng dao động. Nhóm có giá trị lệch xa các nhóm khác cần kiểm tra lại cách làm (ảnh chưa bằng vật, đọc sai thước) và đo lại. Giá trị trung bình của các nhóm đo đúng là kết quả chung, ghi kèm độ lệch.
""")
