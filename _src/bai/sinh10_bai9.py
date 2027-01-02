from thpt import bai
B = bai("sinh10", 9, "Thực hành: Quan sát tế bào", "🔬", """
🥬 | Tế bào nhân sơ | Vi khuẩn trong nước dưa muối
🧅 | Tế bào nhân thực | Biểu bì vảy hành, lá thài lài tía
🔬 | Kính hiển vi | Vật kính 10×, 40×
✏️ | Báo cáo | Vẽ hình, so sánh, tính kích thước
""", r"""
@@ I. Chuẩn bị và quy trình
@ Hoạt động 1. Mẫu vật và vai trò
% Mẫu tế bào nhân sơ | Mẫu tế bào nhân thực | Thuốc nhuộm | Dụng cụ
* Nước dưa muối :: Mẫu tế bào nhân sơ
* Vảy hành tây, lá thài lài tía :: Mẫu tế bào nhân thực
* Dung dịch xanh methylene :: Thuốc nhuộm
* Lam kính, lamen, kim mũi mác, kính hiển vi :: Dụng cụ
@ Hoạt động 2. Làm tiêu bản vi khuẩn
: Bước 1: Nhỏ một giọt nước cất lên lam kính, thêm một giọt nước dưa muối rồi [[dàn mỏng|đun sôi|cô đặc thành khối]].
: Bước 2: [[Hong khô hoặc hơ nhanh trên ngọn lửa đèn cồn|Ngâm vào nước đá|Đậy lamen ngay]] để cố định mẫu.
: Bước 3: Nhỏ [[xanh methylene|iodine|Benedict]], để khoảng [[1 – 2 phút|1 – 2 giờ]].
: Bước 4: Rửa nhẹ bằng nước, [[thấm khô|đun nóng]] rồi quan sát ở vật kính [[10× trước, 40× sau|40× trước, 10× sau]].
@ Hoạt động 3. Làm tiêu bản biểu bì vảy hành
: a) Dùng kim mũi mác rạch ô vuông khoảng [[1 × 1 cm|5 × 5 cm]] ở mặt trong vảy hành, tách lấy lớp [[mỏng nhất có thể|dày nhất có thể]].
: b) Đặt mẫu lên giọt nước cất, nhỏ xanh methylene, đậy lamen nghiêng góc [[45°|90°]] để tránh [[bọt khí|ánh sáng|vi khuẩn]].
: c) Quan sát ở vùng [[chỉ có một lớp tế bào|có nhiều lớp tế bào chồng lên nhau]].
@@ II. Kết quả
@ Bài 1. So sánh hai tiêu bản
% Vi khuẩn trong nước dưa | Tế bào biểu bì vảy hành
* Kích thước rất nhỏ, hình que hoặc hình cầu :: Vi khuẩn trong nước dưa
* Hình đa giác, xếp sát nhau :: Tế bào biểu bì vảy hành
* Không nhìn thấy nhân :: Vi khuẩn trong nước dưa
* Nhìn rõ thành tế bào và nhân bắt màu đậm :: Tế bào biểu bì vảy hành
@ Bài 2. Xử lí tình huống
% Nâng tụ quang, mở rộng màn chắn sáng | Dùng ốc vi cấp chỉnh nét | Làm lại tiêu bản với lớp mỏng hơn | Đậy lại lamen nghiêng 45°
* Thị trường quá tối :: Nâng tụ quang, mở rộng màn chắn sáng
* Ảnh bị mờ ở vật kính 40× :: Dùng ốc vi cấp chỉnh nét
* Các tế bào chồng lên nhau nhiều lớp :: Làm lại tiêu bản với lớp mỏng hơn
* Có nhiều bóng tròn viền đen đậm :: Đậy lại lamen nghiêng 45°
@w Bài 3. Vì sao phải nhuộm mẫu?
Trả lời ngắn gọn.
> Phần lớn tế bào gần như trong suốt nên khó thấy. Thuốc nhuộm gắn vào các thành phần của tế bào (xanh methylene gắn mạnh vào nucleic acid), tạo độ tương phản giúp thấy rõ hình dạng, nhân.
@@ III. Báo cáo
@w Bài 4. Vẽ và mô tả
Vẽ một tế bào vi khuẩn và một tế bào vảy hành quan sát được, chú thích và nêu ba điểm khác nhau.
> Vảy hành: vẽ hình đa giác, chú thích thành tế bào, tế bào chất, nhân, không bào. Vi khuẩn: hình que hoặc cầu, không thấy bào quan. Khác nhau: kích thước (vi khuẩn nhỏ hơn hàng chục lần), nhân (không thấy và thấy rõ), cách sắp xếp (rời rạc, chuỗi và xếp thành lớp mô).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 20
? Mẫu nào dùng để quan sát tế bào nhân sơ?
= Nước dưa muối
- Vảy hành tây
- Lá thài lài tía
- Niêm mạc miệng
> Nước dưa có nhiều vi khuẩn lactic.
? Thuốc nhuộm dùng trong bài là
= xanh methylene
- Benedict
- Biuret
- phenolphthalein
> Nhuộm màu xanh các tế bào.
? Khi quan sát bằng kính hiển vi cần bắt đầu với vật kính
= nhỏ (10×)
- lớn nhất (100×)
- 40×
- bất kì
> Dễ tìm mẫu, tránh làm vỡ lamen.
? Đậy lamen nghiêng góc 45° nhằm
= tránh tạo bọt khí
- làm mẫu bắt màu nhanh hơn
- làm tăng độ phóng đại
- giết chết tế bào
> Nước dồn khí ra ngoài khi hạ lamen từ từ.
? Khi quan sát tế bào biểu bì vảy hành đã nhuộm, cấu trúc bắt màu đậm nhất là
= nhân
- không bào
- thành tế bào
- khoảng gian bào
> Nhân chứa nhiều nucleic acid.
? Khi quan sát tế bào vi khuẩn bằng kính hiển vi quang học, ta thường chỉ thấy được
= hình dạng, kích thước và cách sắp xếp tế bào
- ribosome và plasmid
- DNA vùng nhân dạng vòng
- màng sinh chất hai lớp phospholipid
> Các cấu trúc bên trong quá nhỏ.
? Mẫu biểu bì tách quá dày sẽ dẫn đến
= khó quan sát vì nhiều lớp tế bào chồng lên nhau
- tế bào bắt màu đậm và rõ nhân hơn
- tế bào tự phân chia nhanh
- tế bào to hơn thực tế
> Ánh sáng khó xuyên qua.
? Trong tiêu bản vảy hành KHÔNG thấy
= lục lạp
- nhân
- thành tế bào
- tế bào chất
> Vảy hành là lá biến đổi để dự trữ chất, nằm dưới đất nên không có lục lạp.
? Sau khi dùng xong kính hiển vi cần
= tắt đèn, hạ bàn kính, lau sạch, che kính
- để nguyên tiêu bản trên bàn kính
- rửa toàn bộ kính dưới vòi nước
- để vật kính 40× ở vị trí làm việc
> Bảo quản thiết bị.
?ds Xét việc quan sát vi khuẩn trong nước dưa muối.
+ Cần dàn mỏng giọt nước dưa. > Để vi khuẩn tách rời, dễ thấy.
- Có thể thấy rõ nhân của vi khuẩn. > Vi khuẩn không có nhân hoàn chỉnh.
+ Hơ nhanh trên đèn cồn để cố định mẫu. > Vi khuẩn bám vào lam kính, không trôi khi rửa.
- Nên đun sôi lam kính trên đèn cồn. > Quá nóng làm biến dạng tế bào, vỡ lam.
?ds Xét việc quan sát tế bào thực vật.
+ Có thể thay vảy hành bằng lá thài lài tía. > Biểu bì dễ tách, tế bào lớn.
- Tế bào vảy hành có hình cầu, xếp rời rạc. > Hình đa giác, xếp sát nhau.
+ Dùng giấy thấm hút nước thừa quanh lamen. > Tránh làm bẩn vật kính, lamen bị trôi.
- Không cần ghi lại độ phóng đại khi vẽ hình. > Cần ghi để biết kích thước thật.
?tl Trình bày các bước làm tiêu bản tế bào biểu bì vảy hành.
> Tách một mảnh biểu bì mỏng khoảng 1 × 1 cm ở mặt trong vảy hành; đặt lên giọt nước cất trên lam kính, trải phẳng; nhỏ một giọt xanh methylene; đậy lamen nghiêng 45°; để 2–3 phút, thấm dung dịch thừa; quan sát ở 10× chọn vùng một lớp tế bào rồi chuyển 40×.
?tl Giải thích vì sao trong nước dưa muối có nhiều vi khuẩn lactic mà ít vi khuẩn gây thối.
> Muối và acid lactic do vi khuẩn lactic tạo ra làm pH thấp, môi trường ưu trương, thiếu oxygen; vi khuẩn lactic chịu được, còn đa số vi khuẩn gây thối bị ức chế.
# lt | Luyện tập tổng hợp | Trung bình | 25
? Bạn Hùng thấy trên thị trường các vòng tròn viền đen đậm, trong suốt, kích thước khác nhau. Đó là
= bọt khí
- nhân tế bào
- lục lạp
- vi khuẩn hình cầu
> Do đậy lamen không đúng cách.
? Khi chuyển từ 10× sang 40×, thị trường tối hơn. Cần
= tăng cường độ sáng, mở rộng màn chắn
- nhỏ thêm xanh methylene
- đổi sang thị kính nhỏ hơn rồi dừng
- bỏ lamen ra
> Vật kính lớn cho ít ánh sáng đi qua.
? Di chuyển tiêu bản sang phải thì ảnh trong kính hiển vi quang học thông thường di chuyển
= sang trái
- sang phải
- lên trên
- đứng yên
> Ảnh bị đảo ngược so với vật.
? Nhuộm quá lâu (30 phút) bằng xanh methylene đậm đặc dẫn đến
= cả tế bào xanh đậm, khó phân biệt nhân
- nhân mất màu hoàn toàn
- tế bào trở nên trong suốt
- lục lạp xuất hiện
> Nên nhuộm 2–3 phút rồi thấm bớt thuốc.
? Trên tiêu bản niêm mạc miệng có những tế bào lớn có nhân và nhiều chấm nhỏ không nhân. Các chấm nhỏ có thể là
= vi khuẩn sống trong khoang miệng
- ribosome của tế bào niêm mạc
- hồng cầu
- lục lạp từ thức ăn
> Khoang miệng có rất nhiều vi khuẩn.
?ds Ở vật kính 10×, trên đường kính thị trường 1 800 µm đếm được 9 tế bào vảy hành xếp nối tiếp.
+ Chiều dài trung bình mỗi tế bào là 200 µm. > 1 800 : 9 = 200.
+ Khi chuyển sang 40×, đường kính thị trường còn 450 µm. > Giảm 4 lần.
- Khi chuyển sang 40×, số tế bào nhìn thấy trên đường kính tăng lên. > Giảm còn khoảng 2 tế bào.
- Kích thước thật của tế bào tăng khi dùng vật kính lớn hơn. > Chỉ ảnh to hơn.
?so Kính có thị kính 10×, vật kính 40×. Ảnh một tế bào dài 40 mm thì chiều dài thật là bao nhiêu µm? | 100 | µm
> Phóng đại 400 lần; 40 mm = 40 000 µm; 40 000 : 400 = 100 µm.
?so Vi khuẩn hình que dài 2 µm, tế bào vảy hành dài 200 µm. Tế bào vảy hành dài gấp bao nhiêu lần? | 100 | lần
> 200 : 2 = 100.
? Nhuộm vi khuẩn trong khoang miệng bằng thuốc nhuộm fuchsin (màu đỏ). Nếu tiêu bản thành công, ta thấy
= các tế bào hình cầu, que, xoắn bắt màu đỏ
- các tế bào đa giác có nhân màu xanh
- các sợi dài phân nhánh màu tím
- không thấy tế bào nào
> Khoang miệng có nhiều dạng vi khuẩn; màu phụ thuộc thuốc nhuộm.
?tl Trong bài thực hành, tế bào nhân sơ hay nhân thực dễ quan sát hơn? Giải thích.
> Tế bào nhân thực dễ quan sát hơn vì có kích thước lớn (10–100 µm), thấy được thành, nhân, tế bào chất ở vật kính 10× và 40×. Vi khuẩn chỉ 1–5 µm nên phải dùng vật kính lớn, chủ yếu chỉ thấy hình dạng.
?tl Nêu ba nguyên nhân khiến em không nhìn thấy tế bào khi quan sát và cách khắc phục.
> (1) Chưa lấy nét: dùng vật kính nhỏ, chỉnh ốc thô rồi ốc vi cấp. (2) Mẫu không nằm giữa vùng sáng: di chuyển tiêu bản. (3) Ánh sáng quá mạnh hoặc yếu, mẫu chưa nhuộm: chỉnh màn chắn, nhuộm lại. Ngoài ra vật kính bẩn: lau bằng giấy chuyên dụng.
?tl So sánh tế bào niêm mạc miệng và tế bào vảy hành khi quan sát.
> Niêm mạc miệng: hình dạng không đều, dẹt, không có thành tế bào, nhân nằm gần giữa, xếp rời rạc. Vảy hành: hình đa giác đều đặn, có thành tế bào rõ, không bào lớn đẩy nhân ra sát thành, xếp khít.
# nc | Bài tập vận dụng | Nâng cao | 15
? Không có kính hiển vi 100×, muốn thấy rõ vi khuẩn hơn ở 40×, cách hợp lí là
= nhuộm màu để tăng độ tương phản
- đun sôi mẫu trong thời gian dài
- tăng độ dày của giọt dịch
- dùng nhiều lamen chồng lên nhau
> Tăng tương phản giúp phân biệt vi khuẩn với nền.
? Một mẫu nước ao có các tế bào màu xanh lục, di chuyển bằng roi, có nhân. Đây là
= trùng roi xanh hoặc tảo đơn bào
- vi khuẩn lam
- nấm men
- virus
> Có nhân nên là nhân thực; có màu lục nên có lục lạp.
?ds Bốn mẫu được mô tả: (1) tế bào có nhân, có thành, không có lục lạp, nảy chồi; (2) hình que 2 µm, không nhân; (3) có nhân, không thành; (4) có nhân, có thành, có lục lạp.
+ Mẫu (1) có thể là nấm men. > Nấm men có thành, nảy chồi.
+ Mẫu (2) là vi khuẩn. > Nhân sơ.
- Mẫu (3) là tế bào lá cây. > Không có thành tế bào, là tế bào động vật.
+ Mẫu (4) có thể lấy từ lá rong. > Có lục lạp.
?so Dùng thước trắc vi: 50 vạch của thước thị kính trùng với 0,2 mm của thước vật kính. Một tế bào dài 30 vạch. Chiều dài tế bào là bao nhiêu µm? | 120 | µm
> Mỗi vạch 200 : 50 = 4 µm; 30 · 4 = 120 µm.
?tl Thiết kế cách so sánh số vi khuẩn trong nước dưa muối sau 1, 3 và 5 ngày.
> Lấy 1 mL nước dưa mỗi thời điểm, pha loãng cùng tỉ lệ; nhỏ cùng thể tích lên lam kính, dàn trên diện tích bằng nhau, cố định, nhuộm như nhau; đếm số vi khuẩn ở 10 thị trường ngẫu nhiên với cùng vật kính, tính trung bình; lặp lại 3 lần. Đo thêm pH để liên hệ với hoạt động của vi khuẩn lactic.
""")
