from k9 import bai
B = bai(19, "Dãy hoạt động hóa học", "📊", """
🧪 | Thí nghiệm | So sánh mức độ hoạt động của các kim loại
📊 | Dãy hoạt động | K, Na, Ca, Mg, Al, Zn, Fe, Pb, H, Cu, Ag, Au
🎯 | Ý nghĩa | Dự đoán phản ứng có xảy ra không
🧮 | Bài tập | Viết phương trình, tính toán
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. So sánh mức độ hoạt động qua thí nghiệm
: a) Đinh sắt trong dung dịch `CuSO4` có đồng bám vào, dây đồng trong dung dịch `FeSO4` không có hiện tượng. Kết luận: [[Fe hoạt động mạnh hơn Cu|Cu hoạt động mạnh hơn Fe|hai kim loại như nhau]].
: b) Dây đồng trong dung dịch `AgNO3` có bạc bám vào. Kết luận: [[Cu hoạt động mạnh hơn Ag|Ag hoạt động mạnh hơn Cu]].
: c) Sắt tan trong `HCl` tạo khí, đồng không tan. Kết luận: Fe đứng [[trước|sau]] H, Cu đứng [[sau|trước]] H.
: d) Sodium phản ứng với nước ở nhiệt độ thường, sắt thì không. Kết luận: [[Na hoạt động mạnh hơn Fe|Fe hoạt động mạnh hơn Na]].
! xếp theo mức độ hoạt động giảm dần: K, Na, Ca, Mg, Al, Zn, Fe, Pb, (H), Cu, Ag, Au.
@ Hoạt động 2. Ý nghĩa của dãy hoạt động hóa học
: a) Từ trái sang phải, mức độ hoạt động hóa học của kim loại [[giảm dần|tăng dần|không đổi]].
: b) Các kim loại đứng trước Mg (K, Na, Ca) phản ứng với [[nước ở điều kiện thường|chỉ hơi nước ở nhiệt độ rất cao|không chất nào]] tạo base và H₂.
: c) Kim loại đứng trước [[H|Cu|Ag]] phản ứng với dung dịch acid (HCl, H₂SO₄ loãng) tạo muối và H₂.
: d) Từ Mg trở đi, kim loại đứng [[trước|sau]] đẩy được kim loại đứng [[sau|trước]] ra khỏi dung dịch muối.
@ Hoạt động 3. Sắp xếp theo chiều hoạt động giảm dần
% Thứ 1 | Thứ 2 | Thứ 3 | Thứ 4 | Thứ 5
* Zn :: Thứ 3
* K :: Thứ 1
* Cu :: Thứ 4
* Mg :: Thứ 2
* Au :: Thứ 5
@@ II. Luyện tập
@ Bài 1. Dự đoán phản ứng
% Xảy ra | Không xảy ra
* `Mg + FeSO4` :: Xảy ra
* `Ag + CuSO4` :: Không xảy ra
* `Al + HCl` :: Xảy ra
* `Cu + H2SO4` loãng :: Không xảy ra
* `Zn + AgNO3` :: Xảy ra
@ Bài 2. Tìm kim loại
% Na | Fe | Ag
* Phản ứng mạnh với nước lạnh :: Na
* Phản ứng với HCl, không phản ứng với nước lạnh :: Fe
* Không phản ứng với cả nước và HCl :: Ag
@w Bài 3. Na và dung dịch muối
Cho mẩu Na vào dung dịch `CuSO4`. Nêu hiện tượng, viết phương trình. Na có đẩy được Cu không?
> Na phản ứng với nước trước: `2Na + 2H2O -> 2NaOH + H2`, có khí thoát ra. Sau đó `2NaOH + CuSO4 -> Cu(OH)2 + Na2SO4`, có kết tủa xanh lam. Na không đẩy được Cu ra khỏi dung dịch muối.
@@ III. Vận dụng
@w Bài 4. Thu hồi bạc
Nước thải phòng tráng phim chứa muối bạc `AgNO3`. Đề xuất cách thu hồi bạc bằng kim loại rẻ tiền.
> Cho bột hoặc phoi đồng (hoặc sắt) dư vào: `Cu + 2AgNO3 -> Cu(NO3)2 + 2Ag`. Lọc chất rắn, loại kim loại dư (với sắt dư có thể hòa tan bằng HCl), rửa sạch thu được Ag.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dãy kim loại xếp theo chiều hoạt động hóa học giảm dần là
= K, Mg, Zn, Cu
- Cu, Zn, Mg, K
- Mg, K, Zn, Cu
- Zn, K, Cu, Mg
> Theo dãy hoạt động hóa học.
? Kim loại hoạt động mạnh nhất trong các kim loại sau là
= K
- Al
- Fe
- Ag
> K đứng đầu dãy.
? Kim loại hoạt động yếu nhất trong các kim loại sau là
= Au
- Cu
- Pb
- Zn
> Au đứng cuối dãy.
? Kim loại nào phản ứng với nước ở nhiệt độ thường?
= Ca
- Zn
- Cu
- Fe
> Ca + 2H₂O → Ca(OH)₂ + H₂.
? Kim loại nào đẩy được Cu ra khỏi dung dịch `CuSO4`?
= Fe
- Ag
- Au
- Hg
> Fe đứng trước Cu.
? Phản ứng nào xảy ra?
= `Cu + 2AgNO3 -> Cu(NO3)2 + 2Ag`
- `Cu + FeSO4 -> CuSO4 + Fe`
- `2Ag + CuSO4 -> Ag2SO4 + Cu`
- `Cu + 2HCl -> CuCl2 + H2`
> Cu đứng trước Ag.
? Kim loại đứng trước H trong dãy hoạt động hóa học có thể
= tác dụng với dung dịch HCl giải phóng H₂
- không tác dụng với bất kì acid nào
- chỉ tác dụng với dung dịch NaCl
- đẩy được mọi kim loại khác ra khỏi muối
> Ví dụ Mg, Al, Zn, Fe.
? Dãy gồm các kim loại đều tác dụng với nước ở điều kiện thường là
= K, Na, Ca
- Na, Mg, Zn
- K, Cu, Ca
- Al, Na, Fe
> Các kim loại đứng trước Mg.
? Dãy gồm các kim loại đều không tác dụng với dung dịch HCl là
= Cu, Ag, Au
- Fe, Cu, Ag
- Zn, Ag, Au
- Mg, Cu, Ag
> Đứng sau H.
? Trong dãy hoạt động hóa học, Al đứng
= giữa Mg và Zn
- trước Mg
- sau Fe
- sau H
> …Mg, Al, Zn, Fe…
? Để biết kim loại Fe hoạt động mạnh hơn Cu, ta có thể làm thí nghiệm
= cho đinh sắt vào dung dịch CuSO₄
- cho sắt vào nước cất
- cho dây đồng vào nước cất
- cân khối lượng sắt và đồng
> Có đồng bám vào đinh.
? Kim loại X không tan trong HCl nhưng tan trong dung dịch `AgNO3`. X là
= Cu
- Fe
- Zn
- Au
> Cu đứng sau H, trước Ag.
? Cho Zn vào dung dịch `FeCl2`, sản phẩm là
= `ZnCl2` và Fe
- `ZnCl2` và `H2`
- không có phản ứng
- `FeCl3` và Zn
> Zn đứng trước Fe.
? Cho mẩu Na vào dung dịch `CuSO4` thấy
= có khí và kết tủa xanh lam
- có lớp đồng đỏ bám vào Na
- không có hiện tượng
- có kết tủa trắng, không có khí
> Na phản ứng với nước trước.
? Kim loại Mg đẩy được tất cả các kim loại nào ra khỏi dung dịch muối?
= Zn, Fe, Cu, Ag
- K, Na, Ca
- Ca, Zn, Cu
- Na, Fe, Ag
> Các kim loại đứng sau Mg.
?ds Xét dãy hoạt động hóa học.
+ Mức độ hoạt động giảm dần từ trái sang phải. > K mạnh nhất, Au yếu nhất.
- Mọi kim loại đều tác dụng được với acid HCl. > Cu, Ag, Au thì không.
+ Zn đẩy được Pb khỏi dung dịch muối. > Zn đứng trước Pb.
- K đẩy được Cu ra khỏi dung dịch `CuSO4` tạo đồng. > K phản ứng với nước.
?ds Cho các cặp: (1) `Fe + CuCl2`, (2) `Cu + FeCl2`, (3) `Mg + ZnSO4`, (4) `Ag + HCl`.
+ Cặp (1) có phản ứng. > Fe mạnh hơn Cu.
- Cặp (2) có phản ứng. > Cu yếu hơn Fe.
+ Cặp (3) có phản ứng. > Mg mạnh hơn Zn.
- Cặp (4) tạo khí hydrogen. > Không phản ứng.
?ds Nhúng lá nhôm đã làm sạch vào dung dịch `CuSO4`.
+ Có lớp màu đỏ bám trên lá nhôm. > Đồng sinh ra.
+ `2Al + 3CuSO4 -> Al2(SO4)3 + 3Cu`. > Phương trình cân bằng đúng.
- Dung dịch xanh đậm hơn. > Nhạt dần.
- Nhôm không phản ứng vì đứng sau đồng. > Nhôm đứng trước đồng.
?tl Viết dãy hoạt động hóa học và nêu bốn ý nghĩa của dãy.
> K, Na, Ca, Mg, Al, Zn, Fe, Pb, (H), Cu, Ag, Au.<br>1) Mức độ hoạt động giảm dần từ trái sang phải. 2) Kim loại đứng trước Mg phản ứng với nước ở điều kiện thường tạo base và H₂. 3) Kim loại đứng trước H phản ứng với dung dịch acid (HCl, H₂SO₄ loãng) tạo H₂. 4) Từ Mg trở đi, kim loại đứng trước đẩy kim loại đứng sau ra khỏi dung dịch muối.
?tl Hoàn thành các phương trình (nếu có): `Zn + AgNO3`, `Cu + MgCl2`, `Fe + H2SO4` loãng, `Ca + H2O`.
> `Zn + 2AgNO3 -> Zn(NO3)2 + 2Ag`<br>`Cu + MgCl2`: không phản ứng<br>`Fe + H2SO4 -> FeSO4 + H2`<br>`Ca + 2H2O -> Ca(OH)2 + H2`
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho kim loại X vào dung dịch `Y(NO3)2` có Y bám vào X; Z không phản ứng với muối của Y. Thứ tự hoạt động giảm dần là
= X, Y, Z
- Z, Y, X
- Y, X, Z
- X, Z, Y
> X mạnh hơn Y, Z yếu hơn Y.
? Muốn loại bỏ tạp chất `CuSO4` trong dung dịch `ZnSO4`, dùng
= Zn dư
- Fe dư
- Cu dư
- Mg dư
> Zn đẩy Cu, không đưa thêm ion kim loại khác.
? Muốn làm sạch dung dịch `FeSO4` lẫn `CuSO4`, dùng
= Fe dư
- Zn dư
- Cu dư
- Ag dư
> Fe + CuSO₄ → FeSO₄ + Cu.
? Để hòa tan hết 0,1 mol Fe (chỉ tạo muối `Fe(NO3)2`) cần ít nhất bao nhiêu mol `AgNO3`?
= 0,2 mol
- 0,1 mol
- 0,3 mol
- 0,05 mol
> Fe + 2AgNO₃ → Fe(NO₃)₂ + 2Ag.
? Cho hỗn hợp Mg, Zn, Fe (Mg, Zn hết; Fe dư) vào dung dịch `CuSO4`. Chất rắn sau phản ứng gồm
= Cu và Fe
- chỉ Cu
- Cu và Mg
- Zn và Fe
> Kim loại mạnh phản ứng trước, Fe còn dư.
? Cho Zn vào dung dịch chứa `CuSO4` và `FeSO4`, muối phản ứng trước là
= `CuSO4`
- `FeSO4`
- cả hai cùng lúc
- không muối nào
> Kim loại yếu hơn bị đẩy ra trước.
? Hòa tan 6,5 g Zn vào dung dịch `CuSO4` dư, khối lượng Cu sinh ra là
= 6,4 g
- 6,5 g
- 3,2 g
- 12,8 g
> 0,1 mol.
? Cho 2,8 g Fe vào dung dịch `AgNO3` vừa đủ tạo `Fe(NO3)2`. Khối lượng Ag là
= 10,8 g
- 5,4 g
- 21,6 g
- 2,8 g
> 0,05 mol Fe tạo 0,1 mol Ag.
? Ngâm 21,6 g hỗn hợp Zn, Fe, Cu vào `H2SO4` loãng dư được 0,3 mol H₂ và còn 3 g chất rắn. Khối lượng Cu là
= 3 g
- 18,6 g
- 21,6 g
- 6,4 g
> Cu không phản ứng.
? Hòa tan hết 18,6 g hỗn hợp Zn và Fe trong `H2SO4` loãng được 0,3 mol H₂. Số mol Zn là
= 0,2
- 0,1
- 0,15
- 0,25
> 65x + 56y = 18,6; x + y = 0,3.
? Người ta gắn tấm kẽm vào vỏ tàu biển bằng thép vì
= kẽm hoạt động mạnh hơn sắt nên bị ăn mòn trước
- kẽm làm tàu nhẹ hơn và chạy nhanh hơn
- kẽm hoạt động yếu hơn sắt nên không bị gỉ
- kẽm hút nước biển ra khỏi vỏ tàu
> Bảo vệ kim loại bằng kim loại hoạt động hơn.
? Kim loại R phản ứng với dung dịch `Pb(NO3)2` nhưng không phản ứng với dung dịch `FeSO4`. R có thể là
= Fe
- Cu
- Zn
- Mg
> Đẩy được Pb, không mạnh hơn Fe.
?ds Cho bột Mg dư vào dung dịch chứa `CuSO4` và `FeSO4`.
+ Sau phản ứng, dung dịch chỉ còn `MgSO4`. > Mg dư đẩy hết Cu, Fe.
+ Chất rắn gồm Cu, Fe và Mg dư. > Theo phản ứng.
- Fe được đẩy ra trước Cu. > Cu được đẩy ra trước.
+ Cho chất rắn vào HCl dư thì còn lại Cu. > Mg, Fe tan.
?ds Cho 1,12 g Fe vào 200 mL dung dịch `CuSO4` 0,2 M.
+ Số mol Fe là 0,02. > 1,12 : 56.
+ `CuSO4` dư 0,02 mol. > 0,04 − 0,02.
- Khối lượng Cu thu được là 2,56 g. > 0,02 · 64 = 1,28 g.
+ Dung dịch sau phản ứng chứa `FeSO4` và `CuSO4`. > CuSO₄ còn dư.
?so Nhúng lá Zn vào dung dịch `AgNO3`, có 0,02 mol Zn phản ứng. Khối lượng Ag bám vào là bao nhiêu gam? | 4.32 | g
> 0,04 · 108 = 4,32.
?so Cho 11,2 g Fe vào dung dịch `CuSO4` dư. Khối lượng chất rắn sau phản ứng là bao nhiêu gam? | 12.8 | g
> 0,2 · 64 = 12,8.
?so Cho 8 g Ca vào nước dư. Thể tích H₂ (đkc) là bao nhiêu lít? (làm tròn 2 chữ số thập phân) | 4.96 | L
> 0,2 mol · 24,79 = 4,958 ≈ 4,96.
?so Cần bao nhiêu mL dung dịch `CuSO4` 0,5 M để phản ứng hết với 5,6 g Fe? | 200 | mL
> 0,1 : 0,5 = 0,2 L = 200 mL.
?tl Cho 10 g hỗn hợp Cu và Fe vào dung dịch `CuSO4` dư, sau phản ứng được 10,8 g chất rắn. Tính phần trăm khối lượng mỗi kim loại ban đầu.
> Khối lượng tăng 0,8 g ứng với 0,1 mol Fe (1 mol tăng 8 g). m(Fe) = 5,6 g (56%); m(Cu) = 4,4 g (44%).
?tl Có ba kim loại X, Y, Z. Chỉ dùng dung dịch HCl và dung dịch muối của chúng, thiết kế thí nghiệm để xếp thứ tự hoạt động.
> Bước 1: cho từng kim loại vào dung dịch HCl cùng nồng độ, quan sát có khí không, nhanh hay chậm. Bước 2: cho X vào dung dịch muối của Y, Z; Y vào muối của X, Z; Z vào muối của X, Y. Kim loại nào đẩy được kim loại khác thì mạnh hơn. Lập bảng có (+), không (−) phản ứng rồi xếp thứ tự.
# nc | Bài tập vận dụng | Nâng cao | 35
? Cho 2,4 g Mg vào 200 mL dung dịch chứa `CuSO4` 0,2 M và `FeSO4` 0,5 M. Khối lượng chất rắn thu được là
= 5,92 g
- 6,4 g
- 8,16 g
- 5,6 g
> Mg 0,1: 0,04 Cu (2,56 g) và 0,06 Fe (3,36 g).
? Cho 10 g hỗn hợp Al và Cu vào dung dịch `CuSO4` dư, sau phản ứng được 23,8 g chất rắn. Khối lượng Al ban đầu là
= 5,4 g
- 2,7 g
- 4,6 g
- 13,8 g
> 2 mol Al (54 g) tạo 3 mol Cu (192 g), tăng 138 g. Tăng 13,8 g ứng với 0,2 mol Al.
? Kim loại M (hóa trị II) 10 g ngâm trong `CuSO4`, sau phản ứng thanh M giảm 0,1 g khi có 0,1 mol M phản ứng. M là
= Zn
- Fe
- Mg
- Ni
> 0,1M − 6,4 = 0,1 nên M = 65.
? Trộn bột Fe với dung dịch chứa `AgNO3` và `Cu(NO3)2`. Sau phản ứng chất rắn gồm 3 kim loại, đó là
= Ag, Cu, Fe
- Ag, Cu và muối sắt
- Fe, Ag và muối đồng
- Cu, Fe và muối bạc
> Fe dư, cả hai muối phản ứng hết.
?ds Nhúng hai thanh Zn và Fe cùng khối lượng vào hai cốc dung dịch `CuSO4`, số mol phản ứng bằng nhau.
+ Thanh Fe tăng khối lượng. > 64 lớn hơn 56.
+ Thanh Zn giảm khối lượng. > 64 nhỏ hơn 65.
- Sau phản ứng, hai thanh có khối lượng bằng nhau. > Thanh Fe nặng hơn.
+ Lượng đồng bám vào hai thanh bằng nhau. > Cùng số mol.
?so Cho hỗn hợp 0,1 mol Mg và 0,1 mol Fe vào dung dịch chứa 0,15 mol `CuSO4`. Khối lượng chất rắn sau phản ứng là bao nhiêu gam? | 12.4 | g
> Mg hết 0,1; Fe phản ứng 0,05, dư 0,05 (2,8 g); Cu 0,15 (9,6 g); tổng 12,4.
?tl Một mẫu đất ở khu công nghiệp nhiễm ion `Cu^2+`. Đề xuất phương pháp dùng phoi sắt để xử lí nước rửa đất, giải thích bằng dãy hoạt động hóa học và nêu việc cần làm tiếp theo.
> Cho nước rửa chảy qua cột chứa phoi sắt: `Fe + CuSO4 -> FeSO4 + Cu`, đồng bám lên sắt và được thu hồi, vì Fe đứng trước Cu. Nước ra chứa ion sắt, cần sục không khí và thêm vôi để kết tủa hydroxide sắt, lọc, kiểm tra nồng độ trước khi thải.
?tl Cho 5,6 g Fe và 2,7 g Al vào dung dịch chứa 0,25 mol `CuSO4`. Tính khối lượng chất rắn sau phản ứng.
> Al phản ứng trước: 0,1 mol Al cần 0,15 mol CuSO₄, tạo 0,15 mol Cu. Còn 0,1 mol CuSO₄ phản ứng vừa đủ 0,1 mol Fe, tạo 0,1 mol Cu. Chất rắn chỉ có 0,25 mol Cu = 16 g.
""")
