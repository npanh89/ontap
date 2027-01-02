# KHTN 8 (KNTT) - Bai 19
from khtn8_lib import *
def _db(w=560):
    """Ba loai don bay: O diem tua, F1 luc can, F2 luc tac dung."""
    def l(x0, o, f1, f2, up2, t):
        X = lambda v: x0 + v; y = 80
        g = hcn(X(0), y, 150, 8, "#fcd34d", "#92400e", 3, 1.5) + f'<path d="M{X(o)} {y+9}l-11 24h22Z" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.8"/>' + chu(X(o), y + 48, "O", s=14)
        g += ten(X(f1), y, X(f1), y + 42, "#dc2626", 3) + chu(X(f1) + 8, y + 44, "F₁", "#dc2626", 13, "start")
        g += (ten(X(f2), y, X(f2), y - 42, "#2563eb", 3) + chu(X(f2) + 8, y - 30, "F₂", "#2563eb", 13, "start")) if up2 else (ten(X(f2), y - 42, X(f2), y - 2, "#2563eb", 3) + chu(X(f2) - 8, y - 30, "F₂", "#2563eb", 13, "end"))
        return g + chu(X(75), 158, t, s=14)
    return svg(530, 168, l(10, 55, 12, 138, 0, "Loại 1") + l(190, 10, 55, 138, 1, "Loại 2") + l(370, 10, 135, 55, 1, "Loại 3"), w)
META, KEY, PHIEU, BAI_TAP = doc(19, r"""
TEN Đòn bẩy và ứng dụng | ⚖️
IC ⚖️ | Đòn bẩy | Thanh cứng quay quanh điểm tựa
IC 🗂️ | Ba loại đòn bẩy | Theo vị trí điểm tựa và các lực
IC 💪 | Ứng dụng | Dụng cụ lao động, cơ thể người
PHAN I. Hình thành kiến thức
@ cd | Hoạt động 1. Cấu tạo và tác dụng của đòn bẩy
de: Dùng thanh sắt bẩy một tảng đá: thanh tựa trên hòn đá nhỏ tại O, tay ấn xuống ở đầu kia.
a) Điểm O gọi là [[điểm tựa|điểm đặt lực|trọng tâm]].
b) Tay ấn xuống, đầu kia nâng đá [[lên|xuống]]. Đòn bẩy có thể [[đổi hướng của lực|làm mất trọng lượng của vật]].
c) Khoảng cách từ O đến tay càng [[lớn|nhỏ]] so với khoảng cách từ O đến đá thì lực bẩy càng nhỏ.
d) Khi được lợi bao nhiêu lần về lực thì [[thiệt|lợi]] bấy nhiêu lần về đường đi.
@ loai | Hoạt động 2. Các loại đòn bẩy
de: F₁ là lực do vật tác dụng, F₂ là lực tay tác dụng, O là điểm tựa.{{db}}
a) Loại 1: điểm tựa O nằm [[trong khoảng giữa|ở ngoài khoảng]] hai điểm đặt lực.
b) Loại 2: O ở một đầu, lực tác dụng F₂ nằm [[xa|gần]] điểm tựa hơn F₁. Loại này cho lợi về [[lực|đường đi]].
c) Loại 3: O ở một đầu, lực tác dụng F₂ nằm [[gần|xa]] điểm tựa hơn F₁. Loại này không cho lợi về lực nhưng cho lợi về [[đường đi, tốc độ|trọng lượng]].
@ ph | Hoạt động 3. Phân loại dụng cụ
de: Xếp mỗi dụng cụ vào loại đòn bẩy.
= Kéo cắt giấy => Loại 1
= Xe cút kít (xe đẩy một bánh) => Loại 2
= Cái nhíp, đũa gắp => Loại 3
= Búa nhổ đinh => Loại 1
= Cái mở nắp chai => Loại 2
= Cần câu cá => Loại 3
@ ct | Hoạt động 4. Đòn bẩy trong cơ thể người
de: Ghép bộ phận với loại đòn bẩy.
= Đầu cúi, ngẩng quanh đốt sống cổ => Loại 1
= Kiễng chân, trọng lượng cơ thể ở giữa mũi chân và gót => Loại 2
= Cẳng tay nâng vật, cơ bám gần khuỷu tay => Loại 3
PHAN II. Luyện tập
@ b1 | Bài 1. Tính lực
de: Đòn bẩy cân bằng khi F₁ · d₁ = F₂ · d₂ (bỏ qua trọng lượng đòn bẩy).
a) Bẩy tảng đá 900 N, d₁ = 0,2 m, d₂ = 1,2 m. Lực cần: 900 · 0,2 : 1,2 = [[150|5 400|180]] N.
b) Đòn bẩy này cho lợi về lực [[6|5|1,4]] lần.
c) Muốn nâng đá lên 5 cm, tay phải ấn xuống [[30|5|0,83]] cm.
d) Nếu d₂ = 1,8 m thì lực chỉ còn [[100|225|150]] N.
@ b2 | Bài 2. Gánh hàng
de: Một người gánh hai thúng bằng đòn gánh dài 1,2 m. Thúng trước 200 N, thúng sau 300 N. Vai phải đặt ở đâu để đòn gánh thăng bằng (bỏ qua khối lượng đòn gánh)?
mau: Gọi khoảng cách từ vai đến thúng trước là d₁, đến thúng sau là 1,2 − d₁.
mau: 200 · d₁ = 300 · (1,2 − d₁), 500 · d₁ = 360, d₁ = 0,72 (m). Vai đặt cách thúng trước 0,72 m, cách thúng sau 0,48 m, tức gần thúng nặng hơn.
PHAN III. Vận dụng
@ vd | Bài 3. Cái kéo nào dùng vào việc gì?
de: Vì sao kéo cắt tôn có tay cầm dài, lưỡi ngắn còn kéo cắt giấy, cắt vải có lưỡi dài hơn tay cầm?
mau: Cắt tôn cần lực rất lớn. Tay cầm dài, lưỡi ngắn cho lợi nhiều lần về lực.
mau: Cắt giấy, vải cần lực nhỏ, lưỡi dài cho đường cắt dài, nhanh, tức là lợi về đường đi.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Đòn bẩy là
+ thanh cứng có thể quay quanh một điểm tựa
- thanh mềm có thể uốn cong dễ dàng
- mặt phẳng nghiêng dùng để đẩy vật lên
- bánh xe có rãnh để vắt dây qua
> Ba yếu tố: điểm tựa, lực của vật, lực tác dụng.
? Yếu tố bắt buộc phải có ở mọi đòn bẩy là
+ điểm tựa
- dây kéo
- bánh xe
- lò xo
> Thanh quay quanh điểm tựa.
? Dùng đòn bẩy để được lợi về lực thì khoảng cách từ điểm tựa đến điểm đặt lực tác dụng phải
+ lớn hơn khoảng cách từ điểm tựa đến vật
- nhỏ hơn khoảng cách từ điểm tựa đến vật
- bằng khoảng cách từ điểm tựa đến vật
- bằng 0
> d₂ lớn hơn d₁ thì F₂ nhỏ hơn F₁.
? Kéo cắt giấy là đòn bẩy
+ loại 1
- loại 2
- loại 3
- không phải đòn bẩy
> Điểm tựa (chốt) ở giữa tay cầm và vật cắt.
? Xe cút kít là đòn bẩy loại 2 vì
+ hàng nằm giữa trục bánh xe và tay cầm
- trục bánh xe nằm giữa hàng và tay cầm
- tay cầm nằm giữa hàng và trục bánh xe
- xe chỉ có một bánh
> Điểm tựa ở đầu, lực tay ở xa hơn hàng.
? Dụng cụ nào là đòn bẩy loại 3?
+ Cái nhíp
- Kìm cắt dây
- Búa nhổ đinh
- Xe cút kít
> Lực ngón tay đặt giữa điểm tựa và đầu gắp.
? Cái bập bênh là đòn bẩy
+ loại 1
- loại 2
- loại 3
- không có điểm tựa
> Trục ở giữa hai người.
? Đòn bẩy loại 3 cho lợi về
+ đường đi
- lực
- cả lực và đường đi
- khối lượng
> Lực tay lớn hơn lực gắp vật nhưng di chuyển ít hơn.
? Dùng búa nhổ đinh dễ hơn dùng tay vì
+ búa là đòn bẩy cho lợi về lực
- búa nặng hơn đinh
- búa làm đinh nóng lên
- búa làm gỗ mềm ra
> Cán búa dài hơn nhiều so với khoảng cách từ điểm tựa đến đinh.
? Đòn bẩy cho lợi về lực 5 lần thì
+ thiệt 5 lần về đường đi
- lợi 5 lần về đường đi
- không thay đổi đường đi
- thiệt 10 lần về đường đi
> Không máy cơ đơn giản nào cho lợi cả hai.
? Vật 400 N cách điểm tựa 0,3 m, tay cách điểm tựa 1,2 m. Lực tay là
+ 100 N
- 1 600 N
- 120 N
- 40 N
> 400 · 0,3 : 1,2 = 100 (N).
? Mái chèo thuyền: điểm tựa là cọc chèo ở mạn thuyền, tay chèo ở một đầu, nước đẩy ở đầu kia. Đây là đòn bẩy
+ loại 1
- loại 2
- loại 3
- không phải đòn bẩy
> Điểm tựa nằm giữa hai lực.
? Khi cầm chổi quét nhà (một tay giữ đầu cán, tay kia ở giữa cán), chổi là đòn bẩy
+ loại 3
- loại 1
- loại 2
- không phải đòn bẩy
> Lực tay ở giữa, điểm tựa ở đầu cán, lực cản ở đầu chổi.
? Khi ăn vật cứng, ta nhai bằng răng hàm vì răng hàm
+ gần khớp hàm nên lực nhai lớn
- xa khớp hàm nên lực nhai lớn
- nhọn hơn răng cửa
- mọc trước răng cửa
> Hàm dưới là đòn bẩy, điểm tựa là khớp hàm.
? Cái mở nắp chai cho lợi về lực vì
+ tay đặt xa điểm tựa hơn mép nắp chai
- tay đặt gần điểm tựa hơn mép nắp chai
- nắp chai rất nhẹ
- chai bằng thủy tinh
> Đòn bẩy loại 2.
? Để bẩy hòn đá dễ hơn, nên đặt điểm tựa
+ gần hòn đá
- gần tay
- chính giữa thanh
- ngoài thanh
> d₁ nhỏ, d₂ lớn.
T Xét ba loại đòn bẩy.{{db}}
+ Loại 2 luôn cho lợi về lực. | F₂ xa điểm tựa hơn F₁.
+ Loại 1 có thể đổi hướng của lực. | Ấn xuống thì vật được nâng lên.
- Loại 3 cho lợi về lực. | F₂ gần điểm tựa hơn nên phải lớn hơn F₁.
- Loại 1 luôn cho lợi về lực. | Chỉ khi d₂ lớn hơn d₁.
T Dùng xà beng dài 1,5 m, điểm tựa cách đầu bẩy 0,3 m để nâng vật 800 N.
+ Khoảng cách từ tay đến điểm tựa là 1,2 m. | 1,5 − 0,3 = 1,2.
+ Lực cần tác dụng là 200 N. | 800 · 0,3 : 1,2 = 200.
- Dời điểm tựa ra xa vật thì nhẹ hơn. | d₁ tăng, d₂ giảm nên nặng hơn.
- Vật lên 10 cm thì tay xuống 10 cm. | Tay phải xuống 40 cm.
T Xét cánh tay nâng vật, khuỷu tay là điểm tựa, cơ bám cách khuỷu 4 cm, vật ở bàn tay cách khuỷu 32 cm.
+ Đây là đòn bẩy loại 3. | Lực cơ nằm giữa điểm tựa và vật.
+ Nâng vật 20 N, cơ phải tạo lực khoảng 160 N. | 20 · 32 : 4 = 160.
- Cơ thể được lợi về lực. | Thiệt về lực 8 lần.
+ Bàn tay di chuyển nhanh và xa hơn chỗ cơ bám. | Lợi về đường đi.
E Nêu cấu tạo của đòn bẩy và cách phân loại.
> Đòn bẩy gồm thanh cứng, điểm tựa O, điểm đặt lực của vật F₁, điểm đặt lực tác dụng F₂.
> Loại 1: O ở giữa. Loại 2: O ở đầu, F₂ xa O hơn F₁. Loại 3: O ở đầu, F₂ gần O hơn F₁.
E Kể hai dụng cụ cho mỗi loại đòn bẩy, chỉ ra điểm tựa.
> Loại 1: kìm (chốt), bập bênh (trục giữa). Loại 2: xe cút kít (trục bánh), kẹp quả hạch (chốt ở đầu). Loại 3: nhíp (đầu nối hai thanh), cần câu (tay giữ cuối cần).
E Dùng đòn bẩy dài 2 m để nâng vật 1 000 N, điểm tựa cách vật 0,4 m. Tính lực tác dụng ở đầu kia.
> d₂ = 2 − 0,4 = 1,6 (m). F₂ = 1 000 · 0,4 : 1,6 = 250 (N).
=== vd | Bài tập vận dụng | Nâng cao | 35
? Một người chỉ ấn được tối đa 300 N cần nâng vật 1 800 N bằng thanh dài 2,1 m (loại 1). Điểm tựa cách vật xa nhất là
+ 0,3 m
- 0,35 m
- 1,8 m
- 0,6 m
> 1 800 · x = 300 · (2,1 − x); 2 100 · x = 630; x = 0,3 (m).
? Xe cút kít chở 600 N, trọng tâm hàng cách trục bánh 0,4 m, tay cầm cách trục 1,2 m, mỗi tay chịu lực
+ 100 N
- 200 N
- 300 N
- 50 N
> Tổng lực: 600 · 0,4 : 1,2 = 200 (N), chia hai tay.
? Đòn gánh dài 1,5 m treo hai vật 100 N và 200 N ở hai đầu. Vai đặt cách vật 200 N
+ 0,5 m
- 1,0 m
- 0,75 m
- 0,3 m
> 200 · x = 100 · (1,5 − x); 300 · x = 150; x = 0,5 (m).
? Lực của người lên kìm là 40 N, cán dài 15 cm, lưỡi cắt cách chốt 2 cm. Lực cắt lên dây là
+ 300 N
- 5,3 N
- 80 N
- 600 N
> 40 · 15 : 2 = 300 (N).
? Hai người khiêng vật nặng 500 N treo trên đòn dài 2 m, vật cách người trước 0,8 m. Lực lên vai người trước là
+ 300 N
- 200 N
- 250 N
- 400 N
> Lấy vai người sau làm điểm tựa: F · 2 = 500 · 1,2 nên F = 300 (N).
? Vì sao khi nâng vật nặng phải gập gối, giữ lưng thẳng, vật sát người?
+ Giảm moment của vật quanh cột sống, tránh chấn thương
- Làm vật nhẹ đi
- Tăng khoảng cách từ vật đến cột sống
- Để nhìn vật rõ hơn
> Cột sống như đòn bẩy, vật càng xa cơ lưng càng phải dùng lực lớn.
? Cân đòn có hai cánh tay không bằng nhau (20 cm và 21 cm). Đặt vật ở cánh 21 cm, quả cân ở cánh 20 cm, khi thăng bằng thì khối lượng quả cân so với vật
+ lớn hơn 5%
- nhỏ hơn 5%
- bằng nhau
- lớn hơn 21%
> m vật · 21 = m cân · 20; m cân : m vật = 1,05.
? Chiếc cần câu dài 3 m, một tay giữ ở đầu (điểm tựa), tay kia cách đó 0,5 m. Cá 10 N ở đầu cần. Lực tay kia khoảng
+ 60 N
- 1,7 N
- 10 N
- 30 N
> 10 · 3 : 0,5 = 60 (N). Đổi lại đầu cần di chuyển nhanh.
? Nhận định “Hãy cho tôi một điểm tựa, tôi sẽ nâng cả Trái Đất” của Archimedes dựa trên ý tưởng
+ cánh tay đòn đủ dài thì lực nhỏ nâng được vật rất nặng
- Trái Đất rất nhẹ
- lực đẩy của nước rất lớn
- áp suất khí quyển nâng được vật
> Về lí thuyết đúng, nhưng quãng đường phải đi lớn đến mức không thể thực hiện.
T Dùng đòn bẩy loại 1 với d₁ = 0,25 m, d₂ = 1 m nâng thùng hàng 70 kg.
+ Lực cần tác dụng là 175 N. | 700 · 0,25 : 1 = 175.
+ Người 40 kg đủ sức đứng lên đầu đòn để nâng thùng. | Trọng lượng người 400 N lớn hơn 175 N.
- Nâng thùng lên 12 cm thì đầu kia đi xuống 3 cm. | Đầu kia xuống 48 cm.
- Đổi chỗ thùng và tay thì lực cần giảm. | Lực cần là 2 800 N.
T Xét cái kẹp quả hạch: chốt ở đầu, quả cách chốt 3 cm, tay bóp cách chốt 15 cm với lực 60 N.
+ Đây là đòn bẩy loại 2. | Quả nằm giữa chốt và tay.
+ Lực ép lên quả là 300 N. | 60 · 15 : 3 = 300.
- Đặt quả xa chốt hơn thì dễ vỡ hơn. | Lực ép giảm.
- Kẹp này cho lợi về đường đi. | Lợi về lực, thiệt về đường đi.
S Dùng đòn bẩy nâng vật 1 200 N bằng lực 150 N. Khoảng cách từ điểm tựa đến vật là 0,15 m. Khoảng cách từ điểm tựa đến tay là bao nhiêu mét?
= 1,2 | m | 1200*0.15/150
> 1 200 · 0,15 : 150 = 1,2 (m).
S Nâng vật lên 8 cm bằng đòn bẩy cho lợi về lực 4 lần. Tay phải di chuyển bao nhiêu xentimét?
= 32 | cm | 8*4
> 8 · 4 = 32 (cm).
E Thiết kế cần múc nước từ giếng bằng đòn bẩy có vật nặng đối trọng ở đầu kia. Gàu đầy nước nặng 150 N, cách trụ 3 m; đối trọng cách trụ 1 m. Tính trọng lượng đối trọng để nâng gàu đầy gần như không tốn sức, nêu ưu điểm.
> Đối trọng: 150 · 3 : 1 = 450 (N), khoảng 45 kg.
> Khi gàu rỗng phải kéo xuống (nhẹ nhàng vì có thể dùng trọng lượng người), khi gàu đầy thì đối trọng nâng lên. Ưu điểm: đổi hướng lực thuận lợi, đỡ mỏi, dễ làm từ tre, gỗ. Có thể chọn đối trọng nhỏ hơn để chia đều sức cho hai lượt.
E Quan sát chiếc xe đạp, chỉ ra hai đòn bẩy và phân tích mỗi đòn bẩy.
> Tay phanh: điểm tựa là chốt gắn với ghi đông, tay bóp ở xa chốt, dây phanh gần chốt nên lợi về lực.
> Bàn đạp và đùi đĩa: điểm tựa là trục giữa, lực chân đặt xa trục, xích ở vành đĩa gần trục hơn nên lực kéo xích lớn hơn lực chân.
E Nam nói “Dùng đòn bẩy lúc nào cũng đỡ tốn lực”. Em nhận xét thế nào? Cho ví dụ.
> Chưa đúng. Chỉ đỡ tốn lực khi khoảng cách từ điểm tựa đến điểm đặt lực tác dụng lớn hơn khoảng cách từ điểm tựa đến vật.
> Với đòn bẩy loại 3 như nhíp, cần câu, chổi, lực tác dụng lớn hơn lực cản, nhưng được lợi về đường đi, khéo léo, nhanh.
""", hinh=dict(db=_db()))
