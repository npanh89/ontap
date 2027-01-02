# KHTN 8 (KNTT) - Bai 4
from khtn8_lib import *
META, KEY, PHIEU, BAI_TAP = doc(4, r"""
TEN Dung dịch và nồng độ | 🧂
IC 🥤 | Dung dịch | Chất tan, dung môi, dung dịch bão hòa
IC 📈 | Độ tan | Số gam chất tan trong 100 g nước
IC 🧮 | Nồng độ | Nồng độ phần trăm, nồng độ mol
PHAN I. Hình thành kiến thức
@ dd | Hoạt động 1. Dung dịch, chất tan, dung môi
de: Hòa tan một thìa muối ăn vào cốc nước, khuấy đều.
a) Muối ăn là [[chất tan|dung môi|dung dịch]], nước là [[dung môi|chất tan|dung dịch]].
b) Hỗn hợp đồng nhất của chất tan và dung môi gọi là [[dung dịch|huyền phù|kết tủa]].
c) Khối lượng dung dịch = khối lượng chất tan [[+|−]] khối lượng [[dung môi|cốc]].
d) Ở một nhiệt độ xác định, dung dịch không thể hòa tan thêm chất tan gọi là dung dịch [[bão hòa|chưa bão hòa]].
@ dt | Hoạt động 2. Độ tan
de: Độ tan (S) của một chất trong nước là số gam chất đó hòa tan trong 100 g nước để tạo thành dung dịch bão hòa ở nhiệt độ, áp suất xác định. Công thức: S = m chất tan · 100 : m nước.
a) Ở 25 °C, 50 g nước hòa tan tối đa 18 g muối ăn. Độ tan của muối ăn là 18 · 100 : 50 = [[36|18|9]] g/100 g nước.
b) Ở 25 °C, 200 g nước hòa tan tối đa [[72|36|18]] g muối ăn.
c) Khi nhiệt độ tăng, độ tan của đa số chất rắn [[tăng|giảm]]. Vì vậy muốn hòa tan nhiều đường hơn, ta dùng nước [[nóng|lạnh]].
@ do | Hoạt động 3. Đọc đồ thị độ tan
de: Đồ thị độ tan của KNO₃ và NaCl theo nhiệt độ (số liệu làm tròn). Đường liền: KNO₃; đường đứt: NaCl.{{dt}}
a) Ở 40 °C, độ tan của KNO₃ khoảng [[64|36|110]] g/100 g nước.
b) Chất có độ tan phụ thuộc nhiều vào nhiệt độ là [[KNO₃|NaCl]].
c) Làm lạnh dung dịch KNO₃ bão hòa từ 60 °C xuống 20 °C sẽ thấy [[có tinh thể KNO₃ tách ra|KNO₃ tan thêm]].
@ np | Hoạt động 4. Nồng độ phần trăm
de: C% = m chất tan · 100% : m dung dịch.
a) Dung dịch đường 15% nghĩa là trong 100 g dung dịch có [[15|85|100]] g đường và [[85|15|100]] g nước.
b) Hòa tan 20 g muối vào 180 g nước: khối lượng dung dịch là [[200|180|160]] g, nồng độ là [[10|11,1|20]] %.
c) Trong 150 g dung dịch glucose 5% có [[7,5|30|5]] g glucose.
@ nm | Hoạt động 5. Nồng độ mol
de: C_M = n : V, với n là số mol chất tan, V là thể tích dung dịch tính bằng lít.
a) Hòa tan 0,5 mol NaCl thành 2 L dung dịch, nồng độ mol là [[0,25|1|4]] mol/L.
b) Trong 200 mL dung dịch HCl 1 mol/L có [[0,2|200|5]] mol HCl.
c) Muốn có 0,3 mol H₂SO₄ từ dung dịch 2 mol/L cần lấy [[150|600|67]] mL.
PHAN II. Luyện tập
@ b1 | Bài 1. Pha dung dịch
de: Pha 200 g dung dịch muối ăn 0,9% (nước muối sinh lí).
a) Khối lượng muối cần: 200 · 0,9 : 100 = [[1,8|18|0,9]] g.
b) Khối lượng nước cần: 200 − 1,8 = [[198,2|182|201,8]] g.
c) Dụng cụ dùng để lấy đúng khối lượng muối là [[cân|ống đong|nhiệt kế]].
d) Sau khi cho muối vào nước phải [[khuấy đều cho tan hết|đun đến cạn]].
@ b2 | Bài 2. Pha loãng
de: Có 100 mL dung dịch CuSO₄ 2 mol/L. Thêm nước để được dung dịch 0,5 mol/L. Tính thể tích nước cần thêm.
mau: Số mol CuSO₄: 0,1 · 2 = 0,2 (mol), không đổi khi thêm nước.
mau: Thể tích dung dịch sau khi pha: 0,2 : 0,5 = 0,4 (L) = 400 (mL). Cần thêm khoảng 400 − 100 = 300 (mL) nước.
PHAN III. Vận dụng
@ vd | Bài 3. Pha oresol
de: Trên gói oresol ghi: hòa tan cả gói 4,1 g vào đúng 200 mL nước. Vì sao không được pha đặc hơn, không chia nhỏ gói để pha nhiều lần?
mau: Nồng độ oresol được tính để cơ thể hấp thụ nước và muối tốt nhất. Pha đặc hơn làm lượng muối trong máu tăng cao, nước bị hút ra khỏi tế bào, có thể gây co giật, nhất là ở trẻ nhỏ.
mau: Chia nhỏ gói khó đảm bảo đúng tỉ lệ các chất, dung dịch thu được sai nồng độ. Nên pha cả gói với đúng lượng nước và dùng trong 24 giờ.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Dung dịch là
+ hỗn hợp đồng nhất của chất tan và dung môi
- chất lỏng nguyên chất, không lẫn chất khác
- hỗn hợp có chất rắn lơ lửng trong nước
- chất rắn đã nóng chảy thành lỏng
> Ví dụ nước đường, nước muối.
? Trong nước đường, chất tan là
+ đường
- nước
- cả đường và nước
- không khí
> Đường tan trong nước, nước là dung môi.
? Dung dịch bão hòa là dung dịch
+ không thể hòa tan thêm chất tan ở nhiệt độ đó
- có thể hòa tan thêm chất tan ở nhiệt độ đó
- có khối lượng chất tan bằng dung môi
- có nồng độ 100%
> Cho thêm chất tan thì chất tan lắng xuống đáy.
? Độ tan của một chất trong nước là số gam chất tan tối đa trong
+ 100 g nước
- 100 g dung dịch
- 1 L dung dịch
- 1 mol nước
> Ở nhiệt độ xác định, tạo dung dịch bão hòa.
? Cách nào làm đường tan nhanh hơn?
+ Khuấy, dùng nước nóng, nghiền nhỏ đường
- Dùng nước lạnh và để yên
- Dùng viên đường to hơn
- Giảm lượng nước
> Ba cách đều tăng tiếp xúc hoặc chuyển động của các hạt.
? Công thức tính nồng độ phần trăm là
+ C% = m chất tan · 100% : m dung dịch
- C% = m chất tan · 100% : m dung môi
- C% = m dung dịch · 100% : m chất tan
- C% = n : V
> Mẫu số là khối lượng dung dịch.
? Hòa tan 10 g đường vào 90 g nước, nồng độ phần trăm là
+ 10%
- 11,1%
- 9%
- 90%
> 10 : (10 + 90) = 0,1, tức là 10%.
? Nồng độ mol cho biết
+ số mol chất tan trong 1 lít dung dịch
- số gam chất tan trong 100 g dung dịch
- số mol chất tan trong 1 lít nước
- số gam chất tan trong 1 lít dung dịch
> C_M = n : V.
? Trong 2 L dung dịch có 1 mol NaOH. Nồng độ mol là
+ 0,5 mol/L
- 2 mol/L
- 1 mol/L
- 3 mol/L
> 1 : 2 = 0,5 (mol/L).
? 300 g dung dịch NaCl 5% chứa
+ 15 g NaCl
- 5 g NaCl
- 60 g NaCl
- 1,5 g NaCl
> 300 · 5 : 100 = 15 (g).
? Số mol HCl trong 0,5 L dung dịch HCl 2 mol/L là
+ 1 mol
- 4 mol
- 0,25 mol
- 2,5 mol
> 0,5 · 2 = 1 (mol).
? Khi nhiệt độ tăng, độ tan trong nước của đa số chất rắn
+ tăng
- giảm
- không đổi
- bằng 0
> Ví dụ độ tan của đường, KNO₃ tăng rõ rệt khi đun nóng.
? Chất nào hầu như không tan trong nước?
+ Cát
- Đường
- Muối ăn
- Cồn
> Cát lắng xuống đáy.
? Muốn pha loãng một dung dịch, ta
+ thêm nước
- thêm chất tan
- đun cho bay hơi nước
- làm lạnh dung dịch
> Khối lượng chất tan không đổi, khối lượng dung dịch tăng nên nồng độ giảm.
? Ở 25 °C, độ tan của muối ăn là 36 g. Cho 40 g muối vào 100 g nước, khuấy kĩ thì
+ còn 4 g muối không tan
- muối tan hết
- còn 36 g muối không tan
- còn 40 g muối không tan
> 40 − 36 = 4 (g).
? Trên chai dung dịch sát khuẩn ghi “Povidone iodine 10%”. Con số này là
+ nồng độ phần trăm
- nồng độ mol
- độ tan
- khối lượng riêng
> Cho biết tỉ lệ chất tan trong dung dịch.
T Xét đồ thị độ tan (đường liền KNO₃, đường đứt NaCl).{{dt}}
+ Ở 0 °C, NaCl tan nhiều hơn KNO₃. | Đường NaCl nằm trên đường KNO₃ ở 0 °C.
+ Ở 60 °C, KNO₃ tan nhiều hơn NaCl. | Khoảng 110 g so với 37 g.
- Độ tan của NaCl tăng rất mạnh theo nhiệt độ. | Đường NaCl gần như nằm ngang.
- Ở 20 °C, 100 g nước hòa tan được 64 g KNO₃. | Ở 20 °C chỉ khoảng 32 g, 64 g là ở 40 °C.
T Hòa tan 25 g muối vào 100 g nước được dung dịch X.
+ Khối lượng dung dịch X là 125 g. | 25 + 100 = 125.
+ Nồng độ phần trăm của X là 20%. | 25 : 125 = 0,2.
- Nồng độ phần trăm của X là 25%. | Phải chia cho khối lượng dung dịch.
- Thêm nước vào X thì nồng độ tăng. | Thêm nước làm nồng độ giảm.
T Xét 500 mL dung dịch NaOH 0,2 mol/L (M = 40).
+ Dung dịch chứa 0,1 mol NaOH. | 0,5 · 0,2 = 0,1.
+ Khối lượng NaOH là 4 g. | 0,1 · 40 = 4.
- Lấy ra 100 mL thì nồng độ phần lấy ra là 0,04 mol/L. | Nồng độ vẫn là 0,2 mol/L vì dung dịch đồng nhất.
- Đổ thêm nước đến 1 L thì nồng độ là 0,4 mol/L. | 0,1 : 1 = 0,1 (mol/L).
E Độ tan là gì? Ở 20 °C, 40 g nước hòa tan tối đa 12,8 g KNO₃. Tính độ tan.
> Độ tan là số gam chất tan hòa tan trong 100 g nước tạo thành dung dịch bão hòa ở nhiệt độ, áp suất xác định.
> S = 12,8 · 100 : 40 = 32 (g/100 g nước).
E Tính nồng độ phần trăm khi hòa tan 30 g đường vào 120 g nước.
> Khối lượng dung dịch: 30 + 120 = 150 (g).
> C% = 30 · 100% : 150 = 20%.
E Tính nồng độ mol của 250 mL dung dịch chứa 5,85 g NaCl (M = 58,5).
> n = 5,85 : 58,5 = 0,1 (mol); V = 0,25 (L).
> C_M = 0,1 : 0,25 = 0,4 (mol/L).
=== vd | Bài tập vận dụng | Nâng cao | 40
? Trộn 100 g dung dịch muối 10% với 300 g dung dịch muối 20%. Nồng độ dung dịch thu được là
+ 17,5%
- 15%
- 30%
- 12,5%
> Muối: 10 + 60 = 70 (g); dung dịch: 400 g; 70 : 400 = 0,175.
? Thêm 50 g nước vào 150 g dung dịch đường 20%. Nồng độ mới là
+ 15%
- 20%
- 10%
- 13,3%
> Đường: 150 · 0,2 = 30 (g); 30 : 200 = 0,15.
? Cô cạn 400 g dung dịch muối 5% đến khi còn 100 g dung dịch. Nồng độ lúc này là
+ 20%
- 5%
- 10%
- 1,25%
> Muối: 400 · 0,05 = 20 (g); 20 : 100 = 0,2.
? Trộn 1 L dung dịch HCl 1 mol/L với 1 L dung dịch HCl 3 mol/L. Nồng độ thu được là (coi thể tích 2 L)
+ 2 mol/L
- 4 mol/L
- 1,5 mol/L
- 3 mol/L
> n = 1 + 3 = 4 (mol); 4 : 2 = 2 (mol/L).
? Ở 20 °C, 100 g nước hòa tan tối đa 204 g đường. Độ tan của đường ở 80 °C là 362 g. Cùng 100 g nước, ở 80 °C hòa tan được nhiều hơn ở 20 °C
+ 158 g đường
- 566 g đường
- 362 g đường
- 60 g đường
> 362 − 204 = 158 (g).
? Ở 25 °C, độ tan của muối ăn là 36 g. Khối lượng dung dịch muối ăn bão hòa tạo từ 50 g nước là
+ 68 g
- 86 g
- 136 g
- 50 g
> 50 g nước hòa tan tối đa 18 g muối; 50 + 18 = 68 (g).
? Để có 100 mL dung dịch NaCl 1 mol/L (M = 58,5), cách làm đúng là
+ hòa 5,85 g NaCl, thêm nước đến đủ 100 mL dung dịch
- hòa 5,85 g NaCl vào đúng 1 L nước
- hòa 58,5 g NaCl vào 100 mL nước
- hòa 1 g NaCl vào 100 mL nước
> n = 0,1 · 1 = 0,1 (mol); m = 5,85 (g). Thể tích tính cho dung dịch.
? Dung dịch H₂SO₄ 98% có D = 1,84 g/mL. Khối lượng H₂SO₄ trong 50 mL dung dịch là
+ 90,16 g
- 92 g
- 49 g
- 98 g
> m dung dịch = 50 · 1,84 = 92 (g); 92 · 0,98 = 90,16 (g).
? Độ tan của muối X ở 80 °C là 50 g, ở 20 °C là 20 g. Làm lạnh dung dịch bão hòa chứa 100 g nước từ 80 °C xuống 20 °C, khối lượng X kết tinh là
+ 30 g
- 20 g
- 50 g
- 70 g
> 50 − 20 = 30 (g).
T Pha 500 g dung dịch nước muối 0,9% để súc miệng.
+ Cần 4,5 g muối. | 500 · 0,9 : 100 = 4,5.
+ Cần 495,5 g nước. | 500 − 4,5 = 495,5.
- Pha càng mặn thì sát khuẩn tốt và không có hại. | Nước quá mặn làm tổn thương niêm mạc.
- Dùng 9 g muối trong 500 g dung dịch vẫn đúng 0,9%. | 9 : 500 = 1,8%.
T Cốc A chứa 200 mL dung dịch đường 1 mol/L, cốc B chứa 400 mL dung dịch đường 0,5 mol/L.
+ Số mol đường trong hai cốc bằng nhau. | 0,2 · 1 = 0,2 và 0,4 · 0,5 = 0,2.
+ Cốc A ngọt hơn cốc B. | Nồng độ cốc A lớn hơn.
- Thêm 200 mL nước vào cốc A thì cốc A vẫn ngọt hơn. | Nồng độ trở thành 0,2 : 0,4 = 0,5 mol/L, ngọt như cốc B.
- Uống bớt nửa cốc B thì nồng độ phần còn lại giảm một nửa. | Nồng độ không đổi.
S Cần bao nhiêu gam đường để pha 250 g dung dịch đường 12%?
= 30 | g | 250*12/100
> 250 · 12 : 100 = 30 (g).
S Hòa tan 8 g NaOH (M = 40) thành 500 mL dung dịch. Nồng độ mol là bao nhiêu?
= 0,4 | mol/L | 8/40/0.5
> n = 8 : 40 = 0,2 (mol); 0,2 : 0,5 = 0,4 (mol/L).
E Từ dung dịch đường 40% và nước cất, trình bày cách pha 200 g dung dịch đường 10%.
> Khối lượng đường cần: 200 · 0,1 = 20 (g).
> Khối lượng dung dịch 40% cần: 20 : 0,4 = 50 (g). Khối lượng nước: 200 − 50 = 150 (g).
> Cân 50 g dung dịch 40% vào cốc, thêm 150 g nước cất (150 mL), khuấy đều.
E Ở 60 °C, độ tan của KNO₃ là 110 g, ở 20 °C là 32 g. Làm lạnh 420 g dung dịch KNO₃ bão hòa từ 60 °C xuống 20 °C, tính khối lượng KNO₃ tách ra.
> Ở 60 °C: 210 g dung dịch bão hòa chứa 110 g KNO₃ và 100 g nước. 420 g dung dịch chứa 220 g KNO₃ và 200 g nước.
> Ở 20 °C: 200 g nước hòa tan tối đa 64 g KNO₃.
> Khối lượng tách ra: 220 − 64 = 156 (g).
E Làm thế nào để biết một cốc nước muối trong suốt đã bão hòa hay chưa? Nêu hai cách.
> Cách 1: cho thêm ít muối tinh, khuấy kĩ. Nếu muối không tan thì dung dịch đã bão hòa.
> Cách 2: cân một lượng dung dịch, cô cạn lấy khối lượng muối, tính số gam muối trong 100 g nước rồi so với độ tan ở nhiệt độ đó.
""", hinh=dict(dt=do_thi([[(0, 13), (20, 32), (40, 64), (60, 110)], [(0, 35.7), (20, 36), (40, 36.6), (60, 37.3)]], "nhiệt độ (°C)", "độ tan (g/100 g nước)", 70, 120, [0, 20, 40, 60], [0, 20, 40, 64, 80, 110], 400, 260)))
