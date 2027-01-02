from thpt import bai
B = bai("sinh11", 7, "Thực hành: Hô hấp ở thực vật", "🫘", """
🫘 | Chuẩn bị hạt nảy mầm | Chọn, ngâm, ủ hạt
🔔 | Bố trí thí nghiệm | Hai chuông thủy tinh A và B
🥛 | Nước vôi trong | Nhận biết CO₂
📝 | Mở rộng | Hấp thụ O₂, tỏa nhiệt
""", r"""
@@ I. Chuẩn bị
@ Hoạt động 1. Chuẩn bị hạt nảy mầm
{{chuoi("Chọn 5 g hạt chắc, không mọt > Ngâm nước ấm khoảng 40 °C trong 2 giờ > Rải hạt lên đĩa Petri lót bông ẩm > Phủ bông ẩm, đậy nắp > Để 30–35 °C trong 1–2 ngày")}}
: a) Ngâm nước ấm giúp hạt [[hút nước nhanh, hoạt hóa enzyme|mất nước|ngừng hô hấp]].
: b) Không dùng nước sôi vì [[enzyme bị biến tính, phôi chết|hạt nảy mầm quá nhanh]].
: c) Phủ bông ẩm để [[giữ ẩm cho hạt|ngăn hạt nảy mầm|cung cấp CO₂]].
! chọn hạt chắc, đồng đều, còn khả năng nảy mầm thì kết quả mới rõ.
@@ II. Tiến hành và giải thích
@ Hoạt động 2. Bố trí hai chuông
{{bang("Chuông | Bên trong | Kết quả sau khoảng 1 giờ;;A | Đĩa hạt nảy mầm và cốc nước vôi trong | Mặt nước vôi có váng trắng đục rõ;;B | Chỉ có cốc nước vôi trong | Nước vôi hầu như vẫn trong")}}
: a) Chuông B là [[đối chứng|thí nghiệm chính]], giúp loại trừ ảnh hưởng của [[CO₂ có sẵn trong không khí|ánh sáng|nước trong hạt]].
: b) Váng đục là [[CaCO₃|Ca(OH)₂|tinh bột]], tạo thành khi nước vôi trong gặp [[CO₂|O₂|N₂]].
: c) Kết luận: hạt nảy mầm hô hấp thải ra [[CO₂|O₂|H₂]].
Phương trình: `CO2` + `Ca(OH)2` → `CaCO3` + `H2O`.
@ Hoạt động 3. Các dấu hiệu khác của hô hấp
% Thải `CO2` | Hấp thụ `O2` | Tỏa nhiệt
* Nước vôi trong bị vẩn đục :: Thải `CO2`
* Nến đang cháy đưa vào bình chứa hạt nảy mầm thì tắt nhanh :: Hấp thụ `O2`
* Nhiệt kế cắm trong bình hạt nảy mầm tăng vài độ :: Tỏa nhiệt
! dùng cùng khối lượng hạt đã luộc chín làm đối chứng cho thí nghiệm hấp thụ `O2` và tỏa nhiệt.
@ Hoạt động 4. Vì sao chọn hạt nảy mầm?
: a) Hạt nảy mầm hô hấp [[mạnh|yếu]] nên kết quả rõ trong thời gian ngắn.
: b) Hạt nảy mầm [[chưa quang hợp|quang hợp mạnh]] nên `CO2` thải ra không bị sử dụng lại.
: c) Nếu dùng cây xanh, phải đặt chuông trong [[tối|nơi sáng]].
@@ III. Báo cáo
@w Bài 1. Viết báo cáo ngắn
Viết phần "Kết quả và giải thích" cho thí nghiệm hai chuông.
> Kết quả: sau 1 giờ, cốc nước vôi trong ở chuông A có váng trắng đục, cốc ở chuông B hầu như trong. Giải thích: hạt nảy mầm hô hấp thải `CO2`, `CO2` tác dụng với `Ca(OH)2` tạo `CaCO3` không tan. Chuông B chỉ có lượng `CO2` rất ít của không khí. Kết luận: hô hấp ở thực vật thải `CO2`.
@w Bài 2. Làm giá đỗ
Từ thí nghiệm, nêu ba điều cần chú ý khi làm giá đỗ tại nhà.
> Ngâm đậu trong nước ấm vài giờ để hạt hút nước. Tưới hoặc nhúng nước nhiều lần mỗi ngày để giữ ẩm, hạ nhiệt do hô hấp tỏa ra. Dụng cụ có lỗ thoát nước, thoáng khí để hạt đủ `O2`, không bị thối.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Mục đích chính của thí nghiệm hai chuông thủy tinh là
= chứng minh hô hấp ở hạt nảy mầm thải `CO2`
- chứng minh quang hợp thải `O2`
- chứng minh hạt chứa tinh bột
- chứng minh lá thoát hơi nước
> Dấu hiệu là nước vôi trong bị vẩn đục.
? Hóa chất dùng để nhận biết `CO2` là
= nước vôi trong
- dung dịch iodine
- acetone
- cobalt chloride
> Tạo kết tủa trắng `CaCO3`.
? Ngâm hạt trong nước ấm khoảng 40 °C có tác dụng
= làm hạt hút nước nhanh, kích thích enzyme hoạt động
- làm chín hạt
- làm hạt mất nước
- tẩy màu vỏ hạt
> Giúp hạt nhanh nảy mầm, hô hấp mạnh.
? Nếu ngâm hạt bằng nước 100 °C thì
= phôi chết, hạt không nảy mầm
- hạt nảy mầm nhanh gấp đôi
- hạt hô hấp mạnh hơn
- hạt quang hợp được
> Protein, enzyme bị biến tính.
? Chuông B chỉ có cốc nước vôi trong nhằm
= làm đối chứng
- cung cấp `CO2` cho chuông A
- giữ ẩm cho phòng
- chứa `O2` dự trữ
> Để biết ảnh hưởng của `CO2` trong không khí.
? Kết tủa trắng trong cốc nước vôi trong ở chuông A là
= `CaCO3`
- `Ca(OH)2`
- `NaCl`
- `C6H12O6`
> `CO2` + `Ca(OH)2` → `CaCO3` + `H2O`.
? Điều kiện nào KHÔNG cần cho hạt đậu nảy mầm?
= Ánh sáng mạnh
- Nước
- Nhiệt độ thích hợp
- Oxygen
> Hạt đậu nảy mầm được trong tối, như khi làm giá.
? Dùng hạt nảy mầm mà không dùng hạt khô vì
= hạt nảy mầm hô hấp mạnh hơn nhiều
- hạt khô không có chất hữu cơ
- hạt khô quang hợp mạnh
- hạt khô hút hết `CO2`
> Hạt khô hô hấp rất yếu, khó quan sát.
? Khi cắm nhiệt kế vào bình giữ nhiệt chứa hạt nảy mầm, nhiệt độ tăng chứng tỏ
= hô hấp tỏa nhiệt
- hạt hấp thụ nhiệt
- quang hợp tỏa nhiệt
- hạt bị khô
> Một phần năng lượng của chất hữu cơ thành nhiệt.
? Đưa que diêm đang cháy vào bình kín đã ủ hạt nảy mầm vài giờ, que diêm tắt nhanh vì
= `O2` trong bình đã giảm, `CO2` tăng
- bình có nhiều `O2`
- hạt thải ra `H2`
- bình quá lạnh
> Hạt dùng `O2` để hô hấp.
? Dấu hiệu chọn hạt làm thí nghiệm là
= hạt chắc, không vỡ, không mọt
- hạt lép, nhẹ
- hạt đã rang
- hạt bị mốc
> Hạt chắc có phôi khỏe và nhiều chất dự trữ.
? Nhiệt độ ủ hạt thích hợp trong bài thực hành khoảng
= 30–35 °C
- 5–10 °C
- 60–70 °C
- 90–100 °C
> Ở nhiệt độ này enzyme hoạt động tốt.
? Vì sao phải làm thí nghiệm trong chuông kín?
= Để `CO2` hạt thải ra không khuếch tán ra ngoài
- Để hạt không hô hấp
- Để ánh sáng không vào
- Để nước vôi bay hơi nhanh
> Nhờ đó `CO2` tích lũy và phản ứng với nước vôi.
?ds Xét thí nghiệm hai chuông.
+ Hai chuông cần có thể tích bằng nhau. > Lượng `CO2` có sẵn như nhau.
- Chuông A không cần cốc nước vôi trong. > Không có thì không nhận biết được `CO2`.
+ Hai cốc nước vôi trong phải có cùng thể tích, nồng độ. > Đảm bảo so sánh công bằng.
- Để 1 phút là đủ kết luận. > Cần khoảng 1 giờ.
?ds Xét kết quả các thí nghiệm hô hấp ở hạt.
+ Nước vôi trong vẩn đục chứng tỏ hạt thải `CO2`. > `CaCO3` tạo thành.
- Nến tắt chứng tỏ hạt thải `O2`. > Nến tắt vì `O2` đã bị hạt sử dụng.
+ Nhiệt độ tăng chứng tỏ hô hấp giải phóng nhiệt. > Nhiệt tỏa ra từ phân giải chất hữu cơ.
- Hạt đã luộc chín cũng cho kết quả như vậy. > Hạt chết không hô hấp.
?tl Trình bày cách chuẩn bị hạt nảy mầm cho thí nghiệm.
> Chọn khoảng 5 g hạt chắc, không vỡ, không mọt. Ngâm trong nước ấm khoảng 40 °C trong 2 giờ. Vớt ra, rải đều trên đĩa Petri có lót giấy thấm hoặc bông ẩm, phủ lớp bông ẩm lên trên, đậy nắp. Để ở nhiệt độ phòng hoặc tủ ấm 30–35 °C trong 1–2 ngày đến khi nứt nanh, nảy mầm.
?tl Vì sao không nên dùng cây xanh để sáng làm thí nghiệm chứng minh hô hấp thải `CO2`?
> Khi có ánh sáng, cây vừa hô hấp vừa quang hợp; `CO2` thải ra được quang hợp dùng lại nên nước vôi trong ít hoặc không vẩn đục. Hơn nữa cây hô hấp yếu hơn hạt nảy mầm. Nếu dùng cây thì phải để trong tối.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Cả hai cốc nước vôi trong ở chuông A và B đều đục như nhau. Nguyên nhân có thể là
= chuông không kín hoặc nước vôi đã hấp thụ `CO2` từ trước
- hạt hô hấp quá mạnh
- hạt đang quang hợp
- nhiệt độ phòng quá thấp
> Cần pha nước vôi mới, bôi vaseline quanh miệng chuông.
? Để kết quả xuất hiện nhanh hơn, có thể
= tăng lượng hạt nảy mầm và dùng chuông nhỏ hơn
- giảm lượng hạt
- đặt chuông trong tủ lạnh
- thay hạt nảy mầm bằng hạt khô
> Nồng độ `CO2` trong chuông tăng nhanh hơn.
? Đối chứng tốt nhất cho bình đo nhiệt độ của hạt nảy mầm là bình chứa
= cùng lượng hạt đã luộc chín để nguội
- hạt nảy mầm nhiều gấp đôi
- nước đá
- cây xanh để sáng
> Hai bình chỉ khác ở chỗ hạt còn sống hay đã chết.
? Hạt luộc chín để lâu vài ngày lại làm nhiệt độ bình tăng. Nguyên nhân là
= vi khuẩn, nấm phát triển trên hạt và hô hấp
- hạt sống lại
- hạt quang hợp
- nước bay hơi tỏa nhiệt
> Cần khử trùng hạt và làm thí nghiệm trong thời gian ngắn.
? Giá đỗ ủ dày, không tưới nước thường bị nóng và thối vì
= hô hấp tỏa nhiệt, tích `CO2`, thiếu `O2`
- hạt thiếu ánh sáng
- hạt thiếu đạm
- hạt quang hợp quá mạnh
> Tưới nước giúp hạ nhiệt và rửa chất thải.
? So với hạt ban đầu, giá đỗ có khối lượng khô
= nhỏ hơn
- lớn hơn
- bằng nhau
- gấp đôi
> Chất hữu cơ bị phân giải để hô hấp; khối lượng tươi tăng vì hút nước.
? Thay nước vôi trong bằng dung dịch KOH trong một ống kín chứa hạt nảy mầm có nối ống mao dẫn chứa giọt màu. Giọt màu dịch chuyển về phía ống chứa hạt vì
= hạt dùng `O2`, còn `CO2` thải ra bị KOH hấp thụ nên thể tích khí giảm
- hạt thải `O2` làm tăng thể tích khí
- KOH tạo ra `O2`
- hạt hút giọt màu
> Cách này dùng để đo lượng `O2` tiêu thụ.
? Hai đĩa hạt cùng loại để ở 10 °C và 30 °C, mỗi đĩa úp cùng chuông với nước vôi trong. Dự đoán đúng là
= cốc ở 30 °C đục nhanh hơn
- cốc ở 10 °C đục nhanh hơn
- hai cốc đục như nhau
- cả hai cốc không đục
> Nhiệt độ thích hợp làm tăng hoạt tính enzyme hô hấp.
?ds Đo nhiệt độ sau 24 giờ (số liệu giả định): bình 1 chứa hạt nảy mầm 31 °C; bình 2 chứa hạt khô 25 °C; bình 3 chứa hạt luộc 25 °C; phòng 25 °C.
+ Hạt nảy mầm hô hấp mạnh và tỏa nhiệt. > Nhiệt độ tăng 6 °C.
- Hạt khô đã chết vì không tỏa nhiệt. > Hạt khô hô hấp rất yếu nên không đo được sự tăng nhiệt.
+ Cần dùng bình giữ nhiệt để hạn chế mất nhiệt. > Nếu không nhiệt tỏa ra môi trường.
- Bình 3 là thí nghiệm thừa. > Bình 3 chứng tỏ phải có tế bào sống mới tỏa nhiệt.
?ds Ba chuông đều có cốc nước vôi trong: chuông 1 có hạt nảy mầm; chuông 2 có cây xanh để sáng; chuông 3 có cây xanh để tối.
+ Chuông 1 và chuông 3 có nước vôi vẩn đục. > Chỉ có hô hấp hoặc hô hấp mạnh.
- Chuông 2 đục nhiều nhất. > Cây quang hợp, dùng `CO2`.
+ So sánh chuông 2 và 3 cho thấy quang hợp dùng `CO2`. > Hai chuông khác nhau về ánh sáng.
- Kết quả chứng tỏ cây chỉ hô hấp trong tối. > Cây hô hấp cả ngày lẫn đêm.
?so Trong 2 giờ, hạt nảy mầm thải `CO2` tạo ra 0,5 g `CaCO3`. Khối lượng `CO2` đã thải là bao nhiêu gam? (C = 12, O = 16, Ca = 40) | 0.22 | g
> n(`CaCO3`) = 0,5 : 100 = 0,005 (mol) = n(`CO2`); m = 0,005 · 44 = 0,22 (g).
?so Ủ 50 hạt đậu, sau 2 ngày có 46 hạt nảy mầm. Tỉ lệ nảy mầm là bao nhiêu phần trăm? | 92 | %
> 46 : 50 · 100% = 92%.
?so 10 g hạt nảy mầm tiêu thụ 6 mL `O2` trong 30 phút. Cường độ hô hấp là bao nhiêu mL `O2` cho 1 g hạt trong 1 giờ? | 1.2 | mL
> 6 : 10 : 0,5 = 1,2 (mL).
?tl Thiết kế thí nghiệm chứng minh hô hấp ở hạt hấp thụ oxygen.
> Chuẩn bị hai bình thủy tinh cùng thể tích. Bình 1 chứa 50 g hạt nảy mầm, bình 2 chứa 50 g hạt đã luộc chín để nguội. Đậy kín 2–3 giờ. Mở nắp, nhanh chóng đưa nến đang cháy vào mỗi bình. Nến ở bình 1 tắt ngay vì `O2` đã bị hạt dùng, nến ở bình 2 cháy tiếp một thời gian. Kết luận: hạt nảy mầm hô hấp lấy `O2`.
?tl Thiết kế thí nghiệm kiểm tra ảnh hưởng của độ ẩm đến hô hấp của hạt.
> Lấy 3 nhóm, mỗi nhóm 20 g hạt cùng loại: hạt khô, hạt làm ẩm nhẹ, hạt ngâm 2 giờ. Đặt mỗi nhóm trong một chuông cùng thể tích với cốc nước vôi trong như nhau, cùng nhiệt độ. So sánh thời gian bắt đầu đục và lượng kết tủa sau 1 giờ. Dự đoán hạt càng ẩm (vẫn đủ `O2`) nước vôi càng nhanh đục.
# nc | Bài tập vận dụng | Nâng cao | 20
? Trong thí nghiệm dùng KOH đo lượng khí, nếu bỏ KOH ra và hạt hô hấp bằng glucose thì giọt màu gần như đứng yên vì
= thể tích `CO2` thải ra bằng thể tích `O2` lấy vào
- hạt ngừng hô hấp
- `CO2` tan hết trong không khí
- `O2` không có thể tích
> Theo phương trình, 6 `O2` lấy vào thì 6 `CO2` thải ra.
? Nhóm A thấy nước vôi đục sau 15 phút, nhóm B sau 60 phút dù cùng làm một quy trình. Cách xử lí hợp lí là
= đối chiếu khối lượng hạt, độ kín của chuông, nồng độ nước vôi rồi làm lại
- bỏ kết quả nhóm B
- sửa số liệu nhóm B thành 15 phút
- kết luận hô hấp là ngẫu nhiên
> Phải ghi trung thực và tìm nguyên nhân sai khác.
?ds Hai bình kín cùng chứa 100 g hạt nảy mầm: bình X chứa không khí, bình Y chứa khí nitrogen.
+ Cả hai bình đều có `CO2` thải ra. > Bình Y hạt lên men tạo ethanol cũng thải `CO2`.
- Hạt ở bình Y tạo được nhiều ATP hơn. > Lên men chỉ tạo 2 ATP/glucose.
+ Để lâu, hạt ở bình Y sẽ chết. > Thiếu năng lượng, ngộ độc ethanol.
- Nước vôi trong đục chứng tỏ chắc chắn có hô hấp hiếu khí. > Lên men rượu cũng tạo `CO2`.
?so 100 g đậu xanh (chứa 88 g chất khô) ủ thành 500 g giá có 15% chất khô. Khối lượng chất khô đã tiêu hao là bao nhiêu gam? | 13 | g
> Chất khô của giá: 500 · 15% = 75 (g); tiêu hao 88 − 75 = 13 (g).
?tl Một kho chứa ngô hạt bị nóng, ngô mốc và có mùi rượu. Dựa vào kết quả thực hành, giải thích chuỗi sự việc và đề xuất cách xử lí.
> Ngô chưa đủ khô nên hô hấp mạnh, thải `CO2`, hơi nước, nhiệt; ẩm và nóng làm hô hấp, nấm mốc tăng thêm. `O2` trong khối hạt cạn, hạt và vi sinh vật lên men tạo ethanol nên có mùi rượu. Xử lí: đưa ngô ra, loại phần mốc (không dùng cho người và vật nuôi vì độc tố), phơi sấy về khoảng 12% nước, vệ sinh kho, thông gió, theo dõi nhiệt độ, độ ẩm.
?tl So sánh thí nghiệm chứng minh quang hợp thải `O2` và thí nghiệm chứng minh hô hấp thải `CO2` về mẫu vật, điều kiện sáng, chất nhận biết và đối chứng.
> Quang hợp: cành rong đuôi chó; cần ánh sáng; nhận biết `O2` bằng que đóm tàn đỏ bùng cháy; đối chứng là cành rong để tối. Hô hấp: hạt nảy mầm; không cần ánh sáng; nhận biết `CO2` bằng nước vôi trong vẩn đục; đối chứng là chuông không có hạt (hoặc hạt đã luộc). Cả hai đều chỉ thay đổi một yếu tố và thu khí trong hệ kín.
""")
