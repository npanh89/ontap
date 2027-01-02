from k9 import bai
B = bai(43, "Nguyên phân và giảm phân", "🔬", """
➗ | Nguyên phân | Một tế bào mẹ tạo hai tế bào con 2n
✂️ | Giảm phân | Một tế bào mẹ tạo bốn tế bào con n
❤️ | Thụ tinh | Khôi phục bộ NST 2n, tạo biến dị tổ hợp
🔢 | Tính toán | Số tế bào con, số NST, số giao tử
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Các kì của nguyên phân
Hình vẽ tế bào có 2n = 4 ở bốn kì.{{cac_ki(("giua","Hình 1"),("cuoi","Hình 2"),("dau","Hình 3"),("sau","Hình 4"))}}
% Kì đầu | Kì giữa | Kì sau | Kì cuối
* Hình 1: NST kép xếp một hàng ở giữa thoi phân bào :: Kì giữa
* Hình 2: hình thành hai nhân mới, tế bào chất phân chia :: Kì cuối
* Hình 3: NST kép co xoắn, màng nhân dần biến mất :: Kì đầu
* Hình 4: hai chromatid tách nhau, đi về hai cực :: Kì sau
! trước nguyên phân, ở kì trung gian, mỗi NST nhân đôi thành NST kép.
@ Hoạt động 2. Kết quả và ý nghĩa của nguyên phân
: a) Từ một tế bào mẹ (2n) tạo ra [[hai tế bào con (2n)|bốn tế bào con (n)|hai tế bào con (n)]] có bộ NST giống tế bào mẹ.
: b) Nguyên phân xảy ra ở tế bào [[sinh dưỡng và tế bào sinh dục sơ khai|sinh dục chín|giao tử]].
: c) Nguyên phân giúp cơ thể [[lớn lên, thay thế tế bào già, chết|tạo giao tử|giảm số NST]] và là cơ sở của sinh sản [[vô tính|hữu tính]].
! giâm cành, nuôi cấy mô dựa trên cơ sở nguyên phân nên cây con giống cây mẹ.
@ Hoạt động 3. Giảm phân
Bốn hình thuộc giảm phân của tế bào có 2n = 4.{{cac_ki(("giua1","Hình A"),("sau1","Hình B"),("giua2","Hình C"),("sau2","Hình D"))}}
: a) Giảm phân gồm [[hai|một|ba]] lần phân bào, NST nhân đôi [[một|hai|ba]] lần.
: b) Ở hình A (kì giữa I), các NST kép xếp thành [[hai hàng|một hàng]]. Ở hình B (kì sau I), [[các NST kép trong cặp tương đồng|các chromatid]] phân li về hai cực.
: c) Ở hình D (kì sau II), [[các chromatid|các cặp NST kép tương đồng]] tách nhau đi về hai cực.
: d) Kết quả: từ một tế bào mẹ (2n) tạo [[bốn tế bào con (n)|hai tế bào con (2n)|bốn tế bào con (2n)]].
! ở kì đầu I có thể xảy ra tiếp hợp và trao đổi chéo giữa hai NST kép trong cặp tương đồng, tạo ra nhiều tổ hợp gene mới.
@ Hoạt động 4. Ý nghĩa của giảm phân và thụ tinh
: a) Giảm phân tạo [[giao tử|hợp tử|tế bào sinh dưỡng]] mang bộ NST [[n|2n]].
: b) Thụ tinh là sự kết hợp giao tử đực và giao tử cái tạo thành hợp tử mang bộ NST [[2n|n|4n]].
: c) Sự phối hợp nguyên phân, giảm phân, thụ tinh giúp [[duy trì ổn định bộ NST của loài|tăng dần số NST qua các thế hệ]].
! giảm phân và thụ tinh tạo nhiều biến dị tổ hợp, là nguyên liệu cho tiến hóa và chọn giống.
@@ II. Luyện tập
@ Bài 1. Nguyên phân hay giảm phân?
% Nguyên phân | Giảm phân | Cả hai
* NST nhân đôi một lần ở kì trung gian :: Cả hai
* Gồm hai lần phân bào liên tiếp :: Giảm phân
* Tế bào con có bộ NST giống tế bào mẹ :: Nguyên phân
* Có sự tiếp hợp của các NST kép tương đồng :: Giảm phân
* Giúp vết thương liền lại :: Nguyên phân
* Có hình thành thoi phân bào :: Cả hai
@ Bài 2. Tính toán
: a) Một tế bào nguyên phân 4 lần tạo [[16|8|4]] tế bào con.
: b) Một tế bào sinh tinh giảm phân tạo [[4|1|2]] tinh trùng; một tế bào sinh trứng giảm phân tạo [[1|4|2]] trứng.
: c) Loài có 2n = 8: ở kì sau nguyên phân tế bào có [[16|8|4]] NST đơn.
@w Bài 3. So sánh nguyên phân và giảm phân
Nêu hai điểm giống và ba điểm khác nhau.
> Giống: đều có thoi phân bào, NST nhân đôi một lần ở kì trung gian, trải qua các kì đầu, giữa, sau, cuối.<br>Khác: nguyên phân có 1 lần phân bào, giảm phân có 2 lần; nguyên phân tạo 2 tế bào con 2n, giảm phân tạo 4 tế bào con n; nguyên phân xảy ra ở tế bào sinh dưỡng, giảm phân xảy ra ở tế bào sinh dục chín; giảm phân có tiếp hợp, có thể có trao đổi chéo.
@@ III. Vận dụng
@w Bài 4. Nhân giống
Một nhà vườn có cây cam rất ngon. Nên nhân giống bằng hạt hay bằng chiết, ghép cành để giữ nguyên đặc tính? Giải thích.
> Nên chiết, ghép cành. Cây con phát triển nhờ nguyên phân nên có bộ NST và gene giống cây mẹ, giữ được đặc tính ngon. Hạt được tạo ra nhờ giảm phân và thụ tinh, có sự tổ hợp lại gene nên cây con có thể khác cây mẹ, lại lâu ra quả.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Từ một tế bào mẹ (2n) qua một lần nguyên phân tạo ra
= 2 tế bào con (2n)
- 4 tế bào con (n)
- 2 tế bào con (n)
- 4 tế bào con (2n)
> Hai tế bào con có bộ NST giống tế bào mẹ.
? Từ một tế bào mẹ (2n) qua giảm phân tạo ra
= 4 tế bào con (n)
- 2 tế bào con (2n)
- 4 tế bào con (2n)
- 2 tế bào con (n)
> Giảm phân gồm 1 lần nhân đôi NST và 2 lần phân bào.
? Trong nguyên phân, NST kép xếp thành một hàng ở mặt phẳng giữa thoi phân bào ở
= kì giữa
- kì đầu
- kì sau
- kì cuối
> Khi đó NST co xoắn cực đại.
? Trong nguyên phân, hai chromatid của NST kép tách nhau ở
= kì sau
- kì đầu
- kì giữa
- kì cuối
> Mỗi chromatid trở thành một NST đơn, đi về một cực.
? NST nhân đôi ở
= kì trung gian
- kì đầu
- kì giữa
- kì sau
> DNA tái bản trong kì trung gian, trước khi phân bào.
? Giảm phân xảy ra ở
= tế bào sinh dục chín
- tế bào da
- hợp tử
- tế bào chóp rễ
> Giảm phân tạo giao tử (ở thực vật có hoa, tạo ra hạt phấn, túi phôi).
? Nguyên phân <b>không</b> có vai trò nào sau đây?
= Tạo giao tử đơn bội từ tế bào lưỡng bội
- Giúp cơ thể đa bào lớn lên
- Thay thế các tế bào già, tế bào bị tổn thương
- Là cơ sở của sinh sản vô tính
> Tạo giao tử đơn bội là vai trò của giảm phân.
? Sự tiếp hợp và trao đổi chéo giữa các NST kép tương đồng xảy ra ở
= kì đầu của giảm phân I
- kì đầu của nguyên phân
- kì giữa của giảm phân II
- kì sau của nguyên phân
> Hiện tượng này tạo ra các tổ hợp gene mới trên NST.
? Ở kì giữa của giảm phân I, các NST kép xếp thành
= hai hàng
- một hàng
- ba hàng
- không thành hàng
> Các cặp NST kép tương đồng đối diện nhau.
? Ở kì sau của giảm phân I xảy ra sự phân li của
= các NST kép trong cặp tương đồng
- các chromatid của mỗi NST kép
- các nhân tế bào
- các phân tử nước
> Các chromatid chỉ tách nhau ở kì sau II.
? Thụ tinh là
= sự kết hợp giao tử đực và giao tử cái tạo thành hợp tử
- sự phân chia của hợp tử thành nhiều tế bào con
- sự kết hợp của hai tế bào sinh dưỡng với nhau
- sự tạo thành tinh trùng từ tế bào sinh tinh
> Bản chất là sự kết hợp hai bộ NST đơn bội thành bộ lưỡng bội.
? Một tế bào sinh tinh giảm phân tạo ra
= 4 tinh trùng
- 1 tinh trùng
- 2 tinh trùng
- 8 tinh trùng
> Bốn tế bào con đều phát triển thành tinh trùng.
? Một tế bào sinh trứng giảm phân tạo ra
= 1 trứng và 3 thể cực
- 4 trứng
- 2 trứng và 2 thể cực
- 3 trứng và 1 thể cực
> Các thể cực thường tiêu biến, không tham gia thụ tinh.
? Cơ sở tế bào học của giâm cành, chiết cành là
= nguyên phân
- giảm phân
- thụ tinh
- đột biến gene
> Cây con có bộ NST giống cây mẹ.
? Hình sau mô tả tế bào 2n = 4 ở kì nào của nguyên phân?{{cac_ki(("sau",""))}}
= Kì sau
- Kì đầu
- Kì giữa
- Kì cuối
> Các NST đơn đang đi về hai cực của tế bào.
?ds Xét nguyên phân.
+ Hai tế bào con có bộ NST giống nhau và giống tế bào mẹ. > Nhờ NST nhân đôi chính xác và phân li đều.
- Trong nguyên phân có hai lần phân bào. > Chỉ có một lần phân bào.
+ Ở kì cuối, màng nhân xuất hiện trở lại. > NST cũng dần duỗi xoắn.
- Ở kì giữa, NST ở trạng thái đơn. > NST ở trạng thái kép.
?ds Xét giảm phân.
+ Giảm phân I làm số NST giảm đi một nửa. > Mỗi tế bào con nhận n NST kép.
+ Giảm phân II có diễn biến tương tự nguyên phân. > Các chromatid tách nhau đi về hai cực.
- Giữa giảm phân I và giảm phân II, NST nhân đôi thêm một lần. > NST chỉ nhân đôi một lần trước giảm phân I.
- Giảm phân xảy ra ở tế bào gan. > Giảm phân xảy ra ở tế bào sinh dục chín.
?ds Xét mối quan hệ nguyên phân, giảm phân, thụ tinh.
+ Thụ tinh khôi phục bộ NST 2n. > n + n = 2n.
+ Hợp tử phát triển thành cơ thể nhờ nguyên phân. > Cùng với sự biệt hóa tế bào.
- Nếu không có giảm phân, bộ NST vẫn ổn định qua các thế hệ hữu tính. > Số NST sẽ tăng gấp đôi sau mỗi thế hệ.
+ Ba quá trình phối hợp giúp duy trì bộ NST đặc trưng của loài. > Đây là ý nghĩa quan trọng nhất.
?tl Trình bày diễn biến của NST qua các kì của nguyên phân.
> Kì đầu: NST kép co xoắn, gắn với thoi phân bào ở tâm động.<br>Kì giữa: NST kép co xoắn cực đại, xếp một hàng ở mặt phẳng giữa thoi.<br>Kì sau: hai chromatid tách nhau thành hai NST đơn, đi về hai cực.<br>Kì cuối: NST đơn nằm gọn trong nhân mới, duỗi xoắn.
?tl Nêu ý nghĩa của giảm phân và thụ tinh.
> Giảm phân tạo giao tử mang bộ NST n; thụ tinh kết hợp hai giao tử tạo hợp tử 2n. Nhờ vậy bộ NST của loài được duy trì ổn định qua các thế hệ. Giảm phân tạo nhiều loại giao tử, thụ tinh kết hợp ngẫu nhiên các giao tử nên tạo nhiều biến dị tổ hợp, cung cấp nguyên liệu cho tiến hóa và chọn giống.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Một tế bào của người (2n = 46) ở kì sau nguyên phân có
= 92 NST đơn
- 46 NST kép
- 46 NST đơn
- 92 NST kép
> Các chromatid tách nhau nên số NST đơn là 2 · 46 = 92.
? Ruồi giấm 2n = 8. Một tế bào ở kì sau của giảm phân II có
= 8 NST đơn
- 4 NST kép
- 16 NST đơn
- 8 NST kép
> Ở kì giữa II có 4 NST kép; khi tách ra có 8 NST đơn.
? 5 tế bào cùng nguyên phân 3 lần tạo tổng số tế bào con là
= 40
- 15
- 30
- 45
> 5 · 2³ = 40.
? Một tế bào có 2n = 14 nguyên phân liên tiếp 3 lần. Số NST đơn môi trường cung cấp là
= 98
- 112
- 42
- 84
> 14 · (2³ − 1) = 98.
? 20 tế bào sinh tinh giảm phân bình thường tạo số tinh trùng là
= 80
- 20
- 40
- 160
> 20 · 4 = 80.
? Có 100 tế bào sinh trứng giảm phân, tỉ lệ trứng được thụ tinh là 30%. Số hợp tử tạo thành là
= 30
- 120
- 100
- 70
> 100 tế bào tạo 100 trứng; 100 · 30% = 30.
? Cơ thể AaBb (hai cặp gene trên hai cặp NST). Một tế bào sinh tinh giảm phân không có trao đổi chéo tạo ra tối đa bao nhiêu loại tinh trùng?
= 2
- 4
- 1
- 8
> Một tế bào chỉ có một kiểu sắp xếp ở kì giữa I nên tạo 2 loại: AB và ab, hoặc Ab và aB.
? Khi quan sát một tế bào, thấy các NST kép xếp hai hàng ở mặt phẳng giữa thoi. Tế bào đang ở
= kì giữa I của giảm phân
- kì giữa của nguyên phân
- kì giữa II của giảm phân
- kì đầu của nguyên phân
> Ở nguyên phân và giảm phân II, NST kép xếp một hàng.
? Nếu thoi phân bào không hình thành trong nguyên phân thì
= tế bào có bộ NST 4n
- tế bào có bộ NST n
- tế bào con không có NST
- tế bào chia thành 4 tế bào con
> NST đã nhân đôi nhưng không phân li nên số NST tăng gấp đôi.
? Bản chất của hiện tượng khối u ác tính (ung thư) là
= tế bào nguyên phân không kiểm soát
- tế bào giảm phân quá nhanh
- tế bào ngừng phân chia hoàn toàn
- tế bào sinh dục thụ tinh nhiều lần
> Tế bào ung thư phân chia liên tục và có thể di căn.
? Trong chăn nuôi, hai con bò cùng bố mẹ thường khác nhau ở nhiều đặc điểm do
= giảm phân và thụ tinh tạo ra các tổ hợp gene khác nhau
- nguyên phân của hợp tử tạo ra các gene khác nhau
- số lượng NST của hai con bò khác nhau
- chúng nhận toàn bộ gene từ các cơ thể khác nhau
> Đó là biến dị tổ hợp.
? Hạt phấn của một loài cây có 10 NST. Tế bào lá của cây đó có
= 20 NST
- 10 NST
- 5 NST
- 40 NST
> Hạt phấn mang bộ n = 10, tế bào lá có 2n = 20.
?ds Một hợp tử của loài có 2n = 20 nguyên phân liên tiếp 5 lần.
+ Số tế bào con tạo ra là 32. > 2⁵ = 32.
+ Tổng số NST trong các tế bào con là 640. > 32 · 20 = 640.
- Số NST đơn môi trường cung cấp là 640. > 20 · (32 − 1) = 620.
- Mỗi tế bào con có 10 NST. > Mỗi tế bào con có 20 NST.
?ds Hình vẽ hai tế bào của cùng một cơ thể có 2n = 4.{{cac_ki(("giua1","Tế bào M"),("giua2","Tế bào N"))}}
+ Tế bào M ở kì giữa của giảm phân I. > NST kép xếp thành hai hàng.
- Tế bào N ở kì giữa của nguyên phân. > N chỉ có 2 NST kép, bằng n, nên là kì giữa II.
+ Tế bào M có 8 chromatid. > 4 NST kép · 2 = 8.
+ Kết thúc quá trình, mỗi tế bào con từ N có 2 NST đơn. > n = 2.
?so Một tế bào nguyên phân liên tiếp tạo 128 tế bào con. Tính số lần nguyên phân. | 7 | lần
> 2⁷ = 128 nên tế bào nguyên phân 7 lần.
?so 8 tế bào sinh tinh của gà (2n = 78) giảm phân. Tính tổng số NST trong các tinh trùng tạo thành. | 1248 | NST
> 8 · 4 = 32 tinh trùng; 32 · 39 = 1248.
?so Một tế bào lúa (2n = 24) ở kì giữa giảm phân II có bao nhiêu chromatid? | 24 | chromatid
> Có 12 NST kép, mỗi NST kép 2 chromatid nên có 24.
?so Chu kì tế bào của một loại tế bào là 20 giờ. Sau 100 giờ, từ 1 tế bào tạo ra bao nhiêu tế bào? | 32 | tế bào
> Số lần phân chia: 100 : 20 = 5; 2⁵ = 32.
?tl Lập bảng so sánh nguyên phân và giảm phân.
> {{bang(" | Nguyên phân | Giảm phân;;Loại tế bào | Sinh dưỡng, sinh dục sơ khai | Sinh dục chín;;Số lần phân bào | 1 | 2;;Tiếp hợp, trao đổi chéo | Không | Có ở kì đầu I;;Kì giữa | NST kép xếp 1 hàng | Kì giữa I: 2 hàng; kì giữa II: 1 hàng;;Kết quả | 2 tế bào con 2n | 4 tế bào con n")}}
?tl Một tế bào sinh dục sơ khai của ruồi giấm đực (2n = 8) nguyên phân 4 lần, tất cả tế bào con đều trở thành tế bào sinh tinh và giảm phân. a) Tính số tinh trùng. b) Tính tổng số NST trong số tinh trùng đó.
> a) Số tế bào con: 2⁴ = 16; số tinh trùng: 16 · 4 = 64.<br>b) Mỗi tinh trùng có 4 NST; tổng 64 · 4 = 256 NST.
# nc | Bài tập vận dụng | Nâng cao | 35
? Trong kĩ thuật thụ tinh trong ống nghiệm, trứng và tinh trùng kết hợp ở ngoài cơ thể tạo thành
= hợp tử có bộ NST 2n
- giao tử có bộ NST n
- hợp tử có bộ NST n
- tế bào có bộ NST 4n
> Hợp tử phát triển thành phôi rồi được chuyển vào tử cung người mẹ.
? Từ 1 tế bào sinh dục sơ khai cái nguyên phân 6 lần, tất cả trở thành tế bào sinh trứng, hiệu suất thụ tinh của trứng 25%. Số hợp tử là
= 16
- 64
- 24
- 4
> 2⁶ = 64 trứng; 64 · 25% = 16.
? Nuôi cấy mô cho phép tạo ra rất nhiều cây con giống cây mẹ trong thời gian ngắn vì các tế bào
= nguyên phân nhiều lần, giữ nguyên bộ NST
- giảm phân nhiều lần, tạo nhiều giao tử
- thụ tinh với nhau tạo nhiều hợp tử
- đột biến liên tục tạo nhiều kiểu gene
> Nguyên phân là cơ sở của sinh sản vô tính.
? Hóa chất trị ung thư thường gây rụng tóc vì
= thuốc ức chế phân bào nên ảnh hưởng cả tế bào chân tóc đang phân chia nhanh
- thuốc làm tóc bị hòa tan trực tiếp khi tiếp xúc với máu của người bệnh
- thuốc làm tế bào chân tóc chuyển sang giảm phân tạo ra giao tử
- thuốc làm tóc mọc nhanh hơn bình thường nên dễ bị đứt gãy
> Thuốc tác động lên mọi tế bào phân chia nhanh: tế bào ung thư, chân tóc, niêm mạc ruột.
?ds Một nhóm tế bào sinh tinh của loài 2n = 12 giảm phân tạo 160 tinh trùng; hiệu suất thụ tinh của tinh trùng là 5%.
+ Số tế bào sinh tinh là 40. > 160 : 4 = 40.
+ Số hợp tử tạo thành là 8. > 160 · 5% = 8.
- Số NST trong tất cả tinh trùng là 1 920. > 160 · 6 = 960.
- Nếu hiệu suất thụ tinh của trứng là 50% thì cần 8 tế bào sinh trứng. > Cần 8 : 50% = 16 trứng, tức 16 tế bào sinh trứng.
?so Một tế bào nguyên phân một số lần, môi trường cung cấp 210 NST đơn, tạo các tế bào con có tổng cộng 224 NST. Tính bộ NST 2n. | 14 | NST
> 2n = 224 − 210 = 14 (số lần nguyên phân là 4 vì 224 : 14 = 16).
?tl Tế bào của một mô có chu kì 24 giờ, trong đó nguyên phân chiếm 1 giờ. Quan sát 600 tế bào của mô dưới kính hiển vi thì dự đoán có khoảng bao nhiêu tế bào đang nguyên phân? Vì sao làm tiêu bản quan sát nguyên phân phải chọn chóp rễ?
> Tỉ lệ thời gian nguyên phân là 1/24 nên số tế bào đang nguyên phân khoảng 600 : 24 = 25.<br>Chóp rễ là mô phân sinh, tế bào phân chia liên tục nên tỉ lệ tế bào đang ở các kì nguyên phân cao, dễ quan sát. Ở mô đã trưởng thành hầu như không có tế bào phân chia.
?tl Giải thích vì sao sinh sản hữu tính tạo ra con cháu đa dạng hơn sinh sản vô tính. Điều này có lợi gì khi môi trường thay đổi?
> Sinh sản vô tính dựa trên nguyên phân nên con giống mẹ. Sinh sản hữu tính có giảm phân (phân li độc lập, trao đổi chéo) và thụ tinh ngẫu nhiên nên tạo vô số tổ hợp gene. Khi môi trường thay đổi (dịch bệnh, khí hậu), trong quần thể đa dạng có thể có cá thể chống chịu được, sống sót và sinh sản, giúp loài không bị tuyệt diệt.
?tl Một bạn nhầm rằng tế bào ở kì giữa II của loài 2n = 4 và tế bào ở kì giữa nguyên phân của loài 2n = 2 là khác nhau rất dễ nhận ra. Em hãy chỉ ra điểm giống và cách phân biệt.
> Giống: cả hai đều có 2 NST kép xếp một hàng.<br>Phân biệt: ở loài 2n = 2, hai NST kép là một cặp tương đồng (cùng hình dạng, kích thước). Ở kì giữa II của loài 2n = 4, hai NST kép thuộc hai cặp khác nhau nên có hình dạng, kích thước khác nhau. Như vậy cần nhìn hình dạng NST chứ không chỉ đếm số lượng.
""")
