# KHTN 8 (KNTT) - Bai 17
from khtn8_lib import *
def _lk(w=400):
    def k(x, y, v): return hcn(x - 13, y, 26, 62, "#fff", "#0f172a", 4) + chu(x, y + 26, v, "#dc2626", 13) + chu(x, y + 42, "N", "#dc2626", 12) + duong(f"M{x} {y-12}V{y}M{x} {y+62}v20") + hcn(x - 15, y + 82, 30, 34, "#a8a29e", dw=2)
    g = k(80, 20, "5,0") + '<path d="M215 120H325V205H215Z" fill="#bae6fd"/>' + duong("M215 95V205H325V95", w=3) + k(270, 50, "3,0")
    return svg(370, 232, g + chu(80, 222, "(a) trong không khí", s=13) + chu(270, 224, "(b) trong nước", s=13), w)
def _lucs(w=430):
    g = '<path d="M10 50H420V190H10Z" fill="#bae6fd"/>' + duong("M10 20V190H420V20", w=3)
    for x, y, a, b, t in ((75, 110, 24, 44, "chìm"), (215, 115, 34, 34, "lơ lửng"), (355, 120, 44, 24, "nổi lên")):
        g += tron(x, y, 15, "#fde68a") + ten(x, y - 2, x, y - 15 - a, "#2563eb", 3) + ten(x, y + 2, x, y + 15 + b if y + 15 + b <= 212 else 212, "#dc2626", 3) + chu(x + 8, y - 15 - a + 8, 'F<tspan dy="4" font-size="9">A</tspan>', "#2563eb", 12, "start") + chu(x + 8, y + 24 + b * .5, "P", "#dc2626", 12, "start")
    return svg(430, 240, g + chu(75, 232, "vật 1", s=13) + chu(215, 232, "vật 2", s=13) + chu(355, 232, "vật 3", s=13), w)
META, KEY, PHIEU, BAI_TAP = doc(17, r"""
TEN Lực đẩy Archimedes | 🚢
IC 🛁 | Lực đẩy Archimedes | Hướng thẳng đứng lên trên
IC 🧮 | Độ lớn | Bằng trọng lượng phần chất lỏng bị chiếm chỗ
IC 🚢 | Vật nổi, vật chìm | So sánh F_A với P
PHAN I. Hình thành kiến thức
@ tn | Hoạt động 1. Phát hiện lực đẩy
de: Treo vật vào lực kế trong không khí rồi nhúng chìm vật trong nước.{{lk}}
a) Số chỉ của lực kế trong không khí là [[5|3|2]] N, trong nước là [[3|5|2]] N.
b) Số chỉ giảm chứng tỏ nước tác dụng lên vật một lực hướng [[lên trên|xuống dưới|sang ngang]].
c) Độ lớn lực đẩy: F_A = 5 − 3 = [[2|8|15]] N.
d) Lực này gọi là lực đẩy [[Archimedes|ma sát|đàn hồi]], có phương [[thẳng đứng|nằm ngang]].
@ dl | Hoạt động 2. Độ lớn của lực đẩy
de: Lực đẩy Archimedes bằng trọng lượng phần chất lỏng bị vật chiếm chỗ: F_A = d · V, với d là trọng lượng riêng chất lỏng, V là thể tích phần chất lỏng bị chiếm chỗ.
a) Vật thể tích 0,0002 m³ nhúng chìm trong nước (d = 10 000 N/m³): F_A = [[2|0,2|20]] N.
b) Nhúng vật đó vào dầu (d = 8 000 N/m³): F_A = [[1,6|2|16]] N, [[nhỏ hơn|lớn hơn]] trong nước.
c) Nhúng một nửa vật vào nước: F_A = [[1|2|4]] N.
d) F_A phụ thuộc [[chất lỏng và thể tích phần chìm|khối lượng của vật|độ sâu của vật]].
@ nc | Hoạt động 3. Khi nào vật nổi, vật chìm?
de: So sánh trọng lực P (mũi tên xuống) và lực đẩy F_A (mũi tên lên) khi vật ở trong chất lỏng.{{lu}}
= Vật 1: P lớn hơn F_A => Vật chìm xuống
= Vật 2: P bằng F_A => Vật lơ lửng
= Vật 3: P nhỏ hơn F_A => Vật nổi lên
ghi: Với vật đặc, đồng chất: vật chìm khi trọng lượng riêng (hay khối lượng riêng) của vật lớn hơn của chất lỏng, nổi khi nhỏ hơn, lơ lửng khi bằng nhau.
@ du | Hoạt động 4. Dự đoán
de: Cho khối lượng riêng (kg/m³): nước 1 000; gỗ 700; sắt 7 800; thủy ngân 13 600; nhựa 950; đá 2 600. Vật đặc sẽ nổi hay chìm?
= Gỗ trong nước => Nổi
= Sắt trong nước => Chìm
= Sắt trong thủy ngân => Nổi
= Nhựa trong nước => Nổi
= Đá trong nước => Chìm
PHAN II. Luyện tập
@ b1 | Bài 1. Tính toán
de: Một vật có trọng lượng 27 N, thể tích 1 dm³ = 0,001 m³ nhúng chìm trong nước.
a) Lực đẩy Archimedes: 10 000 · 0,001 = [[10|100|1]] N.
b) Số chỉ lực kế khi vật chìm trong nước: 27 − 10 = [[17|37|10]] N.
c) Buông vật ra thì vật [[chìm|nổi|lơ lửng]].
d) Khối lượng riêng của vật là 2,7 : 0,001 = [[2 700|270|27 000]] kg/m³.
@ b2 | Bài 2. Tàu thép nổi
de: Vì sao viên bi thép thả xuống nước thì chìm, còn con tàu bằng thép rất nặng lại nổi?
mau: Viên bi đặc có khối lượng riêng lớn hơn nước nên trọng lượng lớn hơn lực đẩy, bi chìm.
mau: Tàu có nhiều khoang rỗng nên thể tích chiếm chỗ rất lớn. Lực đẩy của nước đủ cân bằng trọng lượng tàu. Khối lượng riêng trung bình của cả con tàu nhỏ hơn của nước.
PHAN III. Vận dụng
@ vd | Bài 3. Trứng nổi trong nước muối
de: Trứng gà tươi chìm trong nước thường. Làm thế nào để trứng nổi lên mà không chạm vào trứng? Giải thích.
mau: Cho muối vào nước, khuấy nhẹ đến khi trứng nổi.
mau: Nước muối có trọng lượng riêng lớn hơn nước nên với cùng thể tích trứng, lực đẩy tăng. Khi lực đẩy lớn hơn trọng lượng, trứng nổi lên. Tương tự, người dễ nổi ở Biển Chết.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Lực đẩy Archimedes có hướng
+ thẳng đứng từ dưới lên trên
- thẳng đứng từ trên xuống dưới
- nằm ngang từ trái sang phải
- theo hướng chuyển động của vật
> Ngược hướng với trọng lực.
? Công thức tính lực đẩy Archimedes là
+ F_A = d · V
- F_A = d : V
- F_A = D · V
- F_A = p · S
> d là trọng lượng riêng của chất lỏng, V là thể tích phần chất lỏng bị chiếm chỗ.
? Trong công thức F_A = d · V, d là trọng lượng riêng của
+ chất lỏng
- vật
- không khí
- bình chứa
> Dễ nhầm với trọng lượng riêng của vật.
? Một vật thể tích 0,003 m³ chìm hẳn trong nước. Lực đẩy là
+ 30 N
- 3 N
- 300 N
- 0,3 N
> 10 000 · 0,003 = 30 (N).
? Vật nặng 8 N trong không khí, khi chìm trong nước lực kế chỉ 5 N. Lực đẩy là
+ 3 N
- 13 N
- 5 N
- 8 N
> 8 − 5 = 3 (N).
? Khi P lớn hơn F_A, vật trong chất lỏng sẽ
+ chìm xuống
- nổi lên
- lơ lửng
- chuyển động ngang
> Hợp lực hướng xuống.
? Kéo gàu nước dưới giếng, khi gàu còn ngập trong nước thấy nhẹ hơn vì
+ có lực đẩy của nước
- trọng lượng gàu giảm
- nước trong giếng lạnh
- dây bị co lại
> Trọng lượng không đổi, lực đẩy đỡ bớt một phần.
? Vật đặc có trọng lượng riêng nhỏ hơn trọng lượng riêng của nước, thả vào nước sẽ
+ nổi
- chìm
- lơ lửng ở đáy
- tan trong nước
> Khi chìm hẳn, F_A = d nước · V lớn hơn P = d vật · V nên vật nổi lên.
? Hai vật có cùng thể tích, một bằng đồng, một bằng nhôm, nhúng chìm trong nước. Lực đẩy lên hai vật
+ bằng nhau
- của đồng lớn hơn
- của nhôm lớn hơn
- đều bằng 0
> Cùng V, cùng chất lỏng.
? Nhúng một vật lần lượt vào nước và vào cồn (d = 7 900 N/m³). Lực đẩy
+ trong nước lớn hơn
- trong cồn lớn hơn
- bằng nhau
- trong cồn bằng 0
> Trọng lượng riêng của nước lớn hơn.
? Khi vật nổi cân bằng trên mặt nước thì
+ F_A bằng trọng lượng của vật
- F_A lớn hơn trọng lượng của vật
- F_A nhỏ hơn trọng lượng của vật
- F_A bằng 0
> Vật đứng yên nên hai lực cân bằng.
? Nhúng vật đã chìm hẳn xuống sâu hơn, lực đẩy Archimedes
+ không đổi
- tăng
- giảm
- bằng 0
> V không đổi, d không đổi.
? Phao cứu sinh giúp người nổi vì
+ tăng thể tích chiếm chỗ mà thêm rất ít trọng lượng
- làm người nặng thêm nhiều
- làm nước đặc hơn
- giảm áp suất khí quyển
> Lực đẩy tăng lớn hơn trọng lượng.
? Quả bóng bay chứa helium bay lên vì
+ lực đẩy của không khí lớn hơn trọng lượng
- helium nặng hơn không khí
- gió thổi từ dưới lên
- bóng không có trọng lượng
> Lực đẩy Archimedes cũng xuất hiện trong chất khí.
? Một khúc gỗ nổi trên nước, thể tích phần chìm 0,02 m³. Trọng lượng khúc gỗ là
+ 200 N
- 20 N
- 2 000 N
- 2 N
> P = F_A = 10 000 · 0,02 = 200 (N).
? Cá thay đổi độ nổi chìm nhờ
+ thay đổi thể tích bóng hơi
- thay đổi khối lượng riêng của nước
- đổi màu vảy
- uống nhiều nước muối
> Bóng hơi phồng làm lực đẩy tăng.
T Xét thí nghiệm dùng lực kế.{{lk}}
+ Trọng lượng của vật là 5 N. | Số chỉ trong không khí.
+ Lực đẩy của nước là 2 N. | 5 − 3 = 2.
- Khi nhúng vào nước, khối lượng vật giảm. | Khối lượng không đổi, chỉ số chỉ lực kế giảm.
- Thể tích của vật là 0,002 m³. | 2 : 10 000 = 0,0002 m³.
T Xét ba vật trong hình.{{lu}}
+ Vật 1 có khối lượng riêng lớn hơn chất lỏng. | P lớn hơn F_A nên vật chìm.
- Vật 2 sẽ nổi lên mặt nước. | P = F_A nên lơ lửng.
+ Vật 3 chuyển động lên trên. | F_A lớn hơn P.
- Khi vật 3 đã nổi cân bằng trên mặt thoáng, F_A vẫn lớn hơn P. | Lúc đó một phần vật nhô lên, F_A giảm đến bằng P.
T Một miếng xốp nổi trên mặt nước, một hòn sỏi nằm dưới đáy.
+ Cả hai đều chịu lực đẩy Archimedes. | Mọi vật nhúng trong chất lỏng đều chịu lực đẩy.
- Lực đẩy lên miếng xốp luôn lớn hơn lực đẩy lên hòn sỏi. | Phụ thuộc thể tích phần chìm.
+ Lực đẩy lên hòn sỏi nhỏ hơn trọng lượng sỏi. | Nên sỏi chìm.
- Nhấn chìm miếng xốp thì lực đẩy lên xốp giảm. | Thể tích chìm tăng nên lực đẩy tăng.
E Nêu phương, chiều, độ lớn của lực đẩy Archimedes.
> Phương thẳng đứng, chiều từ dưới lên, độ lớn bằng trọng lượng của phần chất lỏng bị vật chiếm chỗ: F_A = d · V.
E Một khối nhôm 500 cm³ nhúng chìm trong nước, rồi trong dầu (d = 8 000 N/m³). Tính lực đẩy trong mỗi trường hợp.
> V = 0,0005 m³. Trong nước: 10 000 · 0,0005 = 5 (N). Trong dầu: 8 000 · 0,0005 = 4 (N).
E Nêu điều kiện để vật nổi, chìm, lơ lửng theo lực và theo khối lượng riêng (vật đặc).
> Nổi lên: F_A lớn hơn P, khối lượng riêng của vật nhỏ hơn của chất lỏng. Chìm: F_A nhỏ hơn P, khối lượng riêng của vật lớn hơn. Lơ lửng: F_A = P, hai khối lượng riêng bằng nhau.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Khối gỗ lập phương cạnh 10 cm, D = 600 kg/m³ thả nổi trên nước. Phần chìm cao
+ 6 cm
- 4 cm
- 10 cm
- 0,6 cm
> Tỉ lệ thể tích chìm bằng 600 : 1 000 = 0,6.
? Một tảng băng nổi có D = 920 kg/m³, nước biển D = 1 030 kg/m³. Phần nổi chiếm khoảng
+ 10,7% thể tích
- 89,3% thể tích
- 50% thể tích
- 1,1% thể tích
> Phần chìm: 920 : 1 030 ≈ 0,893; phần nổi khoảng 10,7%.
? Một vật nặng 10,5 N trong không khí, 9,5 N trong nước. Khối lượng riêng của vật là
+ 10 500 kg/m³
- 9 500 kg/m³
- 1 105 kg/m³
- 1 000 kg/m³
> F_A = 1 N, V = 0,0001 m³; m = 1,05 kg; D = 10 500 (kg/m³), là bạc.
? Sà lan hình hộp dài 10 m, rộng 4 m, ngập sâu 0,5 m trong nước. Trọng lượng sà lan là
+ 200 000 N
- 20 000 N
- 2 000 N
- 400 000 N
> V chìm = 20 m³; F_A = 200 000 (N).
? Sà lan nói trên chở thêm 20 tấn hàng thì ngập sâu thêm
+ 0,5 m
- 0,05 m
- 1 m
- 0,2 m
> Thêm 200 000 N cần thêm 20 m³ nước, chia 40 m² được 0,5 (m).
? Tàu đi từ sông ra biển thì
+ nổi cao hơn một chút
- chìm sâu hơn một chút
- mức chìm không đổi
- trọng lượng tàu giảm
> Nước biển có d lớn hơn nên thể tích chìm nhỏ hơn.
? Một cốc nước đầy có viên đá đang nổi. Khi đá tan hết, mực nước
+ không đổi
- tràn ra ngoài
- hạ xuống
- lúc tăng lúc giảm
> Nước do đá tan ra có thể tích đúng bằng phần chìm của viên đá.
? Một người 50 kg nổi trên hồ nhờ phao nhẹ. Cơ thể ngập 0,045 m³. Lực nâng của phao cần khoảng
+ 50 N
- 450 N
- 500 N
- 5 N
> 500 − 450 = 50 (N).
? Treo hai vật bằng sắt và nhôm cùng khối lượng vào hai đầu đòn cân thăng bằng rồi nhúng cả hai vào nước. Đòn cân
+ nghiêng về phía vật sắt
- nghiêng về phía vật nhôm
- vẫn thăng bằng
- quay tròn
> Nhôm có thể tích lớn hơn nên chịu lực đẩy lớn hơn, bị nâng lên.
T Một quả cầu rỗng nặng 0,4 kg, thể tích ngoài 500 cm³ thả vào nước.
+ Trọng lượng là 4 N. | 10 · 0,4 = 4.
+ Lực đẩy khi nhấn chìm hẳn là 5 N. | 10 000 · 0,0005 = 5.
- Quả cầu chìm xuống đáy. | F_A tối đa 5 N lớn hơn P nên nổi.
+ Khi nổi cân bằng, phần chìm có thể tích 400 cm³. | 4 : 10 000 = 0,0004 m³.
T Cho một tàu ngầm có thể tích 2 000 m³ đang lơ lửng trong nước biển (d = 10 300 N/m³).
+ Lực đẩy là 20 600 000 N. | 10 300 · 2 000.
+ Trọng lượng tàu bằng lực đẩy. | Tàu đang lơ lửng.
- Muốn lặn xuống, tàu bơm nước ra khỏi khoang. | Phải lấy thêm nước vào để tăng trọng lượng.
- Lặn sâu hơn thì lực đẩy tăng rất nhiều. | Thể tích và d gần như không đổi nên lực đẩy gần như không đổi.
S Một vật treo trong không khí lực kế chỉ 13,5 N, nhúng chìm trong nước chỉ 8,5 N. Thể tích của vật là bao nhiêu cm³?
= 500 | cm³ | (13.5-8.5)/10000*1e6
> F_A = 5 (N); V = 5 : 10 000 = 0,0005 (m³) = 500 (cm³).
S Chiếc bè có thể tích 1,5 m³, nặng 400 kg. Bè chở thêm tối đa bao nhiêu kilôgam trên nước mà chưa chìm hẳn?
= 1100 | kg | 1.5*1000-400
> F_A tối đa: 15 000 N, ứng với 1 500 kg. 1 500 − 400 = 1 100 (kg).
E Nhà vua nghi ngờ vương miện 3 kg bị pha bạc. Vương miện trong nước nặng 28 N (ngoài không khí 30 N). Vàng có D = 19 300 kg/m³. Hãy kết luận.
> F_A = 30 − 28 = 2 (N), V = 2 : 10 000 = 0,0002 (m³).
> D = 3 : 0,0002 = 15 000 (kg/m³), nhỏ hơn 19 300 nên vương miện không phải vàng nguyên chất.
E Thiết kế thí nghiệm kiểm tra độ lớn lực đẩy Archimedes bằng trọng lượng phần nước bị chiếm chỗ.
> Dụng cụ: lực kế, quả nặng, bình tràn, cốc nhỏ.
> Đo P của quả nặng trong không khí. Nhúng chìm quả nặng trong bình tràn đầy nước, đọc P₁, hứng nước tràn vào cốc. F_A = P − P₁.
> Đo trọng lượng nước tràn P_n (trọng lượng cốc có nước trừ cốc rỗng). So sánh: F_A ≈ P_n. Làm lại với vật khác, chất lỏng khác.
E Em hãy thiết kế một chiếc bè từ chai nhựa 1,5 L rỗng (mỗi chai nặng 40 g) chở được một em nhỏ 30 kg. Cần ít nhất bao nhiêu chai? Nêu lưu ý an toàn.
> Mỗi chai chìm hẳn chịu lực đẩy 15 N, trừ trọng lượng 0,4 N còn nâng được 14,6 N.
> Cần nâng 300 N: 300 : 14,6 ≈ 20,5 nên ít nhất 21 chai, chưa kể ván và dây. Thực tế nên dùng khoảng 40 chai để bè nổi cao và ổn định.
> Vặn chặt nắp, buộc chắc, mặc áo phao, chỉ thử ở chỗ nước nông và có người lớn.
""", hinh=dict(lk=_lk(), lu=_lucs()))
