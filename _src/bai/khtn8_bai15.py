# KHTN 8 (KNTT) - Bai 15
from khtn8_lib import *
def _gach(w=460):
    g = hcn(8, 130, 464, 32, "#fde68a", "#b45309", 2, 1.5); n = "#ef9a7a"
    for x, a, h, l, t in ((70, 120, 30, 5, "a"), (240, 120, 50, 9, "b"), (390, 50, 95, 17, "c")):
        g += hcn(x - a / 2, 130 - h + l, a, h, n, "#7c2d12", 2) + chu(x, 130 - h / 2 + l + 5, "gạch", "#7c2d12", 12) + chu(x, 182, f"({t})", s=14)
    return svg(480, 192, g + chu(16, 152, "cát", "#78350f", 12, "start"), w)
META, KEY, PHIEU, BAI_TAP = doc(15, r"""
TEN Áp suất trên một bề mặt | 👣
IC 👣 | Áp lực | Lực ép vuông góc với mặt bị ép
IC 📐 | Áp suất | p = F : S, đơn vị Pa
IC 🛠️ | Ứng dụng | Tăng, giảm áp suất trong đời sống
PHAN I. Hình thành kiến thức
@ al | Hoạt động 1. Áp lực là gì?
de: Lực nào sau đây là áp lực?
= Lực của tủ đứng tác dụng lên sàn nhà nằm ngang => Là áp lực
= Lực của ngón tay ấn vuông góc vào đầu đinh => Là áp lực
= Lực kéo xe lên phía trước theo phương ngang mặt đường => Không phải áp lực
= Lực của mũi đinh tác dụng vuông góc lên tường => Là áp lực
= Lực ma sát giữa bánh xe và mặt đường => Không phải áp lực
ghi: Ghi nhớ: áp lực là lực ép có phương vuông góc với mặt bị ép.
@ tn | Hoạt động 2. Tác dụng của áp lực phụ thuộc yếu tố nào?
de: Cùng một viên gạch đặt trên cát theo ba cách.{{g}}
a) Áp lực của viên gạch lên cát ở ba cách đặt [[bằng nhau|khác nhau]] vì trọng lượng gạch không đổi.
b) Diện tích mặt bị ép nhỏ nhất ở hình [[c|a|b]].
c) Cát bị lún sâu nhất ở hình [[c|b|a]].
d) Với cùng áp lực, diện tích bị ép càng [[nhỏ|lớn]] thì tác dụng của áp lực càng [[lớn|nhỏ]].
e) Nếu đặt thêm một viên gạch lên trên, áp lực [[tăng|giảm]], độ lún [[tăng|giảm]].
@ ap | Hoạt động 3. Áp suất
de: Áp suất được tính bằng áp lực chia cho diện tích mặt bị ép: p = F : S.
a) Đơn vị áp suất là pascal (Pa). 1 Pa = 1 [[N/m²|N·m²|kg/m³]].
b) Áp lực 600 N tác dụng lên diện tích 0,03 m² gây áp suất 600 : 0,03 = [[20 000|18|2 000]] Pa.
c) Trong thực tế còn dùng: 1 kPa = [[1 000|100|10]] Pa; 1 bar = [[100 000|10 000|1 000]] Pa; 1 atm ≈ 101 300 Pa; 1 mmHg ≈ 133,3 Pa.
d) Muốn tính áp lực: F = [[p · S|p : S|S : p]].
@ tg | Hoạt động 4. Tăng, giảm áp suất
de: Mỗi cách làm nhằm tăng hay giảm áp suất?
= Mài sắc lưỡi dao => Tăng áp suất
= Xe tăng chạy bằng xích rộng => Giảm áp suất
= Làm móng nhà rộng hơn tường => Giảm áp suất
= Đầu đinh vót nhọn => Tăng áp suất
= Lót ván khi đi qua chỗ bùn lầy => Giảm áp suất
= Quai cặp sách bản to => Giảm áp suất
PHAN II. Luyện tập
@ b1 | Bài 1. Áp suất khi đứng
de: Bạn Minh nặng 45 kg, diện tích mỗi bàn chân tiếp xúc mặt đất là 150 cm².
a) Áp lực lên mặt đất bằng trọng lượng: 10 · 45 = [[450|45|4,5]] N.
b) Khi đứng hai chân, diện tích bị ép là 300 cm² = [[0,03|0,3|3]] m².
c) Áp suất khi đứng hai chân: [[15 000|1 500|13,5]] Pa.
d) Khi đứng một chân, áp suất [[tăng gấp đôi|giảm một nửa|không đổi]], bằng [[30 000|7 500|15 000]] Pa.
@ b2 | Bài 2. So sánh
de: Xe tăng nặng 40 tấn, diện tích hai dải xích tiếp xúc với đất là 5 m². Xe ô tô nặng 1,6 tấn, diện tích bốn bánh tiếp xúc là 0,08 m². Tính áp suất mỗi xe và nhận xét xe nào dễ lún hơn.
mau: Xe tăng: F = 400 000 N, p = 400 000 : 5 = 80 000 (Pa).
mau: Ô tô: F = 16 000 N, p = 16 000 : 0,08 = 200 000 (Pa).
mau: Áp suất của ô tô lớn hơn 2,5 lần nên ô tô dễ bị lún trên đất mềm hơn xe tăng.
PHAN III. Vận dụng
@ vd | Bài 3. Cứu người trên lớp băng mỏng hoặc bùn lún
de: Vì sao khi cứu người bị sa lầy, người cứu hộ nên nằm bò trên tấm ván thay vì chạy đến?
mau: Áp lực lên mặt bùn bằng trọng lượng người và ván, gần như không đổi. Nằm trên ván làm diện tích tiếp xúc tăng nhiều lần nên áp suất giảm mạnh, bùn không bị lún.
mau: Người bị sa lầy cũng nên ngả người ra, dang tay để tăng diện tích tiếp xúc, không giãy giụa.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Áp lực là
+ lực ép có phương vuông góc với mặt bị ép
- lực ép có phương song song với mặt bị ép
- lực kéo vật chuyển động về phía trước
- lực ma sát giữa hai bề mặt
> Đây là định nghĩa áp lực.
? Công thức tính áp suất là
+ p = F : S
- p = F · S
- p = S : F
- p = m : V
> F là áp lực, S là diện tích bị ép.
? Đơn vị của áp suất là
+ Pa
- N
- kg/m³
- m²
> 1 Pa = 1 N/m².
? Áp lực 200 N tác dụng lên mặt có diện tích 0,5 m². Áp suất là
+ 400 Pa
- 100 Pa
- 200,5 Pa
- 0,0025 Pa
> 200 : 0,5 = 400 (Pa).
? Muốn tăng áp suất ta có thể
+ tăng áp lực, giảm diện tích bị ép
- giảm áp lực, tăng diện tích bị ép
- giữ nguyên áp lực và diện tích
- giảm áp lực, giữ nguyên diện tích
> Vì p = F : S.
? Mũi kim nhọn dễ xuyên vào vải vì
+ diện tích tiếp xúc nhỏ nên áp suất lớn
- diện tích tiếp xúc lớn nên áp suất lớn
- kim rất nặng
- vải không có lực cản
> Cùng lực ấn, diện tích càng nhỏ áp suất càng lớn.
? Người ta đặt đường ray lên các thanh tà vẹt để
+ giảm áp suất lên nền đất
- tăng áp suất lên nền đất
- giảm trọng lượng của tàu
- tăng tốc độ tàu
> Tăng diện tích bị ép.
? Áp suất 3 000 Pa tác dụng lên diện tích 2 m² thì áp lực là
+ 6 000 N
- 1 500 N
- 3 002 N
- 600 N
> F = 3 000 · 2 = 6 000 (N).
? Một vật nặng 5 kg đặt trên mặt bàn nằm ngang. Áp lực lên bàn là
+ 50 N
- 5 N
- 500 N
- 0,5 N
> Bằng trọng lượng 10 · 5 = 50 (N).
? Khi đi trên tuyết, dùng ván trượt to bản để
+ giảm áp suất lên tuyết
- tăng áp lực lên tuyết
- tăng ma sát
- giảm trọng lượng người
> Diện tích lớn nên ít bị lún.
? 1 kPa bằng
+ 1 000 Pa
- 100 Pa
- 10 Pa
- 0,001 Pa
> “k” nghĩa là nghìn.
? Trường hợp nào áp suất lên mặt đất lớn nhất (cùng một người)?
+ Đứng một chân trên mũi giày cao gót
- Đứng hai chân đi dép
- Nằm trên mặt đất
- Ngồi bệt xuống đất
> Diện tích tiếp xúc nhỏ nhất.
? Một bao gạo đặt nằm rồi dựng đứng. Khi dựng đứng
+ áp lực không đổi, áp suất tăng
- áp lực tăng, áp suất không đổi
- cả hai đều tăng
- cả hai đều giảm
> Trọng lượng không đổi, diện tích giảm.
? Dao bị cùn khó cắt vì lưỡi dao có
+ diện tích tiếp xúc lớn nên áp suất nhỏ
- diện tích tiếp xúc nhỏ nên áp suất nhỏ
- trọng lượng quá nhỏ
- độ cứng giảm đi
> Mài sắc để diện tích nhỏ lại.
? Áp lực do tủ 800 N có 4 chân, mỗi chân 20 cm² gây ra áp suất
+ 100 000 Pa
- 10 000 Pa
- 400 000 Pa
- 1 000 Pa
> S = 80 cm² = 0,008 m²; 800 : 0,008 = 100 000 (Pa).
? Lạc đà đi trên cát ít bị lún vì
+ bàn chân rộng
- bàn chân nhọn
- cơ thể rất nhẹ
- có bướu
> Diện tích tiếp xúc lớn làm giảm áp suất.
T Xét viên gạch đặt trên cát theo ba cách.{{g}}
+ Áp lực ở ba hình bằng nhau. | Đều bằng trọng lượng viên gạch.
+ Áp suất ở hình c lớn nhất. | Diện tích tiếp xúc nhỏ nhất.
- Áp suất ở hình a và hình b khác nhau vì độ cao khác nhau. | Áp suất phụ thuộc áp lực và diện tích tiếp xúc, không trực tiếp phụ thuộc chiều cao.
- Đặt thêm vật nặng lên hình a thì độ lún giảm. | Áp lực tăng nên lún nhiều hơn.
T Một thùng hàng nặng 60 kg có đáy 0,5 m × 0,6 m đặt trên sàn ngang.
+ Diện tích bị ép là 0,3 m². | 0,5 · 0,6 = 0,3.
+ Áp suất lên sàn là 2 000 Pa. | 600 : 0,3 = 2 000.
- Áp lực lên sàn là 60 N. | 10 · 60 = 600 N.
- Kê thêm 4 chân nhỏ dưới đáy thùng thì áp suất giảm. | Diện tích tiếp xúc giảm nên áp suất tăng.
T Xét các cách làm trong đời sống.
+ Giày đá bóng có đinh để tăng áp suất, bám sân tốt. | Diện tích tiếp xúc nhỏ.
- Móng nhà làm hẹp hơn tường để đỡ tốn công. | Móng phải rộng để giảm áp suất, tránh lún.
+ Xe tải nặng thường có nhiều bánh. | Tăng diện tích tiếp xúc.
- Ghế ngồi có đệm êm vì làm tăng áp suất lên người. | Đệm tăng diện tích tiếp xúc nên giảm áp suất.
E Áp suất là gì? Viết công thức và giải thích các đại lượng.
> Áp suất là độ lớn của áp lực trên một đơn vị diện tích bị ép.
> p = F : S, F là áp lực (N), S là diện tích bị ép (m²), p là áp suất (Pa).
E Một chiếc bàn nặng 24 kg có 4 chân, diện tích mỗi chân 15 cm². Tính áp suất lên sàn.
> F = 10 · 24 = 240 (N). S = 4 · 15 = 60 (cm²) = 0,006 (m²).
> p = 240 : 0,006 = 40 000 (Pa).
E Nêu hai ví dụ cần tăng, hai ví dụ cần giảm áp suất trong đời sống.
> Tăng: mài sắc kéo, dao; vót nhọn cọc trước khi đóng.
> Giảm: lót ván qua bùn; dùng lốp xe bản rộng cho máy kéo.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Khối lập phương cạnh 10 cm bằng sắt (D = 7 800 kg/m³) đặt trên bàn. Áp suất lên bàn là
+ 7 800 Pa
- 780 Pa
- 78 000 Pa
- 78 Pa
> V = 0,001 m³, P = 78 (N), S = 0,01 m²; p = 7 800 (Pa).
? Áp suất mặt đất chịu được tối đa 60 000 Pa. Một bức tượng nặng 1,8 tấn cần đế có diện tích ít nhất
+ 0,3 m²
- 3 m²
- 0,03 m²
- 0,6 m²
> 18 000 : 60 000 = 0,3 (m²).
? Một người 50 kg đi giày cao gót, toàn bộ trọng lượng dồn lên một gót 1 cm². Áp suất là
+ 5 000 000 Pa
- 50 000 Pa
- 500 000 Pa
- 500 Pa
> 500 : 0,0001 = 5 000 000 (Pa), lớn hơn áp suất của chân voi rất nhiều.
? Một hộp nặng 12 N có ba mặt diện tích 0,02; 0,03; 0,06 m². Áp suất lớn nhất hộp gây ra là
+ 600 Pa
- 200 Pa
- 400 Pa
- 0,24 Pa
> Ứng với diện tích nhỏ nhất: 12 : 0,02 = 600 (Pa).
? Nghệ sĩ nằm trên bàn có hàng nghìn chiếc đinh mà không bị thương vì
+ tổng diện tích tiếp xúc của nhiều đinh đủ lớn
- đinh được làm bằng cao su
- người đó không có trọng lượng
- áp lực bằng 0
> Áp suất lên da ở mỗi đinh không đủ xuyên qua. Không được bắt chước.
? Hai vật A, B có trọng lượng P_A = 2 · P_B, diện tích đáy S_A = 4 · S_B. So sánh áp suất
+ p_A bằng một nửa p_B
- p_A gấp đôi p_B
- p_A gấp 8 lần p_B
- p_A bằng p_B
> 2 : 4 = 0,5.
? Người ta vót nhọn đầu cọc trước khi đóng xuống đất để
+ giảm diện tích bị ép, tăng áp suất lên đất
- tăng diện tích bị ép, giảm áp suất lên đất
- làm cọc nhẹ hơn nhiều
- làm cọc khó bị gãy hơn
> Cùng lực đóng, diện tích càng nhỏ áp suất càng lớn nên cọc dễ xuyên vào đất.
? Một xe tăng nặng 350 000 N, diện tích tiếp xúc của hai bản xích với mặt đường là 1,5 m². Áp suất của xe lên mặt đường khoảng
+ 233 333 Pa
- 525 000 Pa
- 350 000 Pa
- 23 333 Pa
> p = 350 000 : 1,5 ≈ 233 333 (Pa). Bản xích rộng giúp xe không bị lún.
? Một máy kéo nặng 5 tấn có áp suất lên ruộng 40 000 Pa. Diện tích tiếp xúc là
+ 1,25 m²
- 0,8 m²
- 12,5 m²
- 0,125 m²
> 50 000 : 40 000 = 1,25 (m²).
T Người A nặng 60 kg đi dép, diện tích hai chân 400 cm²; người B nặng 48 kg đi giày gót, diện tích tiếp xúc 60 cm².
+ Áp suất của A là 15 000 Pa. | 600 : 0,04 = 15 000.
+ Áp suất của B là 80 000 Pa. | 480 : 0,006 = 80 000.
- A làm lún đất nhiều hơn vì nặng hơn. | Áp suất của B lớn hơn nên lún nhiều hơn.
- Muốn áp suất của B bằng của A, diện tích tiếp xúc của B phải là 400 cm². | 480 : 15 000 = 0,032 m² = 320 cm².
T Một khối trụ có diện tích đáy 50 cm², nặng 4 kg đặt thẳng đứng trên bàn.
+ Áp suất lên bàn là 8 000 Pa. | 40 : 0,005 = 8 000.
+ Đặt chồng thêm khối giống hệt thì áp suất gấp đôi. | Áp lực gấp đôi, diện tích không đổi.
- Đặt hai khối cạnh nhau thì áp suất gấp đôi. | Cả áp lực và diện tích gấp đôi, áp suất không đổi.
- Dùng tay nâng nhẹ khối trụ thì áp suất lên bàn tăng. | Áp lực giảm nên áp suất giảm.
S Một ngôi nhà nặng 120 tấn, nền đất chịu được tối đa 100 000 Pa. Diện tích móng tối thiểu là bao nhiêu mét vuông?
= 12 | m² | 120000*10/100000
> P = 1 200 000 (N); S = 1 200 000 : 100 000 = 12 (m²).
S Ấn đinh ghim với lực 20 N, mũi đinh có diện tích 0,1 mm². Áp suất ở mũi đinh là bao nhiêu MPa (1 MPa = 1 000 000 Pa)?
= 200 | MPa | 20/(0.1e-6)/1e6
> S = 0,0000001 m²; p = 200 000 000 (Pa) = 200 (MPa).
E Một bể cá nặng 90 kg (kể cả nước) đặt trên bàn qua 4 chân đế, mỗi chân 25 cm². Mặt kính bàn chịu được tối đa 70 000 Pa. Bàn có an toàn không? Nếu không, nêu cách khắc phục.
> F = 900 (N); S = 100 cm² = 0,01 (m²); p = 90 000 (Pa), lớn hơn 70 000 Pa nên không an toàn.
> Cần S ít nhất 900 : 70 000 ≈ 0,0129 (m²) = 129 (cm²). Lót tấm gỗ phẳng dưới bốn chân hoặc thay chân đế to hơn.
E Thiết kế thí nghiệm với bột mì, chai nước, tấm bìa để chứng tỏ áp suất phụ thuộc áp lực và diện tích bị ép.
> Rải bột mì dày 3 cm trong khay. Thí nghiệm 1: đặt chai rỗng, rồi chai đầy nước thẳng đứng, so độ lún (áp lực thay đổi, diện tích như nhau): chai đầy lún sâu hơn.
> Thí nghiệm 2: đặt chai đầy trực tiếp và đặt trên tấm bìa cứng (áp lực gần như nhau, diện tích thay đổi): có bìa lún ít hơn.
E Giải thích vì sao mang cặp sách quai bản to, đeo hai vai tốt cho học sinh hơn quai nhỏ, đeo một vai.
> Quai to, đeo hai vai làm diện tích tiếp xúc lớn, áp suất lên vai nhỏ, không đau, không cản trở máu lưu thông.
> Đeo hai vai lực chia đều hai bên, tránh cong vẹo cột sống. Nên mang cặp nhẹ, không quá khoảng 10% khối lượng cơ thể.
""", hinh=dict(g=_gach()))
