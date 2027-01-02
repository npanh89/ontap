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
IC ⚖️ | Đòn bẩy | Thanh cứng quay quanh trục đi qua điểm tựa O
IC 🗂️ | Ba loại đòn bẩy | Theo vị trí điểm tựa và các lực
IC 💪 | Ứng dụng | Dụng cụ lao động, cơ thể người
PHAN I. Hình thành kiến thức
@ cd | Hoạt động 1. Cấu tạo và tác dụng của đòn bẩy
de: Dùng thanh sắt bẩy một tảng đá: thanh tựa trên hòn đá nhỏ tại O, tay ấn xuống ở đầu kia.
a) Điểm O gọi là [[điểm tựa|điểm đặt lực|trọng tâm]].
b) Tay ấn xuống, đầu kia nâng đá [[lên|xuống]]. Đòn bẩy có thể [[đổi hướng của lực|làm mất trọng lượng của vật]].
c) Khoảng cách từ giá của lực đến điểm tựa gọi là [[cánh tay đòn|trọng lực|đường đi]].
d) Cánh tay đòn của lực tay càng [[dài|ngắn]] thì càng cần ít lực để bẩy đá, khi đó đòn bẩy cho lợi về [[lực|đường đi]].
@ loai | Hoạt động 2. Các loại đòn bẩy
de: F₁ là lực do vật tác dụng, F₂ là lực tay tác dụng, O là điểm tựa.{{db}}
a) Loại 1: điểm tựa O nằm [[trong khoảng giữa|ở ngoài khoảng]] hai điểm đặt lực.
b) Loại 2: O ở một đầu, lực tác dụng F₂ nằm [[xa|gần]] điểm tựa hơn F₁. Loại này cho lợi về [[lực|đường đi]].
c) Loại 3: O ở một đầu, lực tác dụng F₂ nằm [[gần|xa]] điểm tựa hơn F₁. Loại này không cho lợi về lực nhưng cho lợi về [[đường đi, tốc độ|trọng lượng]].
@ ph | Hoạt động 3. Phân loại dụng cụ
de: Xếp mỗi dụng cụ vào loại đòn bẩy.
= Kéo cắt giấy => Loại 1
= Cần bơm nước bằng tay, trục quay ở giữa => Loại 1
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
ghi: Ngồi học cúi đầu lâu, cánh tay đòn của trọng lượng đầu tăng, cơ cổ phải kéo mạnh hơn nên mỏi cổ. Cầm vật nặng nên gập khuỷu tay, để vật gần người.
PHAN II. Luyện tập
@ b1 | Bài 1. Bẩy tảng đá
de: Dùng xà beng bẩy một tảng đá, có thể dời điểm tựa O.
a) Đặt O gần tảng đá thì cánh tay đòn của lực tay [[dài hơn|ngắn hơn]], bẩy [[nhẹ hơn|nặng hơn]].
b) Đặt O gần tay thì bẩy [[nặng hơn|nhẹ hơn]].
c) Giữ nguyên O, tay cầm ở đầu xà beng sẽ [[đỡ tốn lực hơn|tốn lực hơn]] so với cầm ở giữa.
d) Tay ấn xuống mà đá được nâng lên, đòn bẩy đã làm [[đổi hướng tác dụng của lực|giảm khối lượng của đá]].
@ b2 | Bài 2. Đòn bẩy trên xe đạp
de: Chỉ ra điểm tựa và lực tác dụng khi chân đạp pê-đan, khi bánh sau quay. Vì sao khi đạp, nên ấn mạnh lúc đùi đĩa nằm ngang?
mau: Khi đạp pê-đan, trục giữa là điểm tựa, lực của chân đặt ở pê-đan. Ở bánh sau, trục bánh sau là điểm tựa, lực kéo của xích đặt ở líp làm bánh xe quay.
mau: Lúc đùi đĩa nằm ngang, giá của lực chân xa trục giữa nhất, cánh tay đòn dài nhất nên tác dụng làm quay lớn nhất.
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
> Cánh tay đòn của lực tay dài hơn thì lực tay nhỏ hơn.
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
? Cánh tay đòn của lực là
+ khoảng cách từ điểm tựa đến giá của lực
- chiều dài của cả thanh đòn bẩy
- khoảng cách giữa hai lực tác dụng
- chiều dài cánh tay người dùng
> Cánh tay đòn càng dài, tác dụng làm quay của lực càng lớn.
? Cần bơm nước bằng tay: tay ấn một đầu cần xuống, đầu kia kéo pit tông lên, trục quay ở giữa. Đòn bẩy này
+ làm đổi hướng tác dụng của lực
- thuộc loại 3
- không có điểm tựa
- luôn làm lực tay lớn hơn
> Đây là đòn bẩy loại 1.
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
> Khi đó cánh tay đòn của lực tay dài.
T Xét ba loại đòn bẩy.{{db}}
+ Loại 2 luôn cho lợi về lực. | F₂ xa điểm tựa hơn F₁.
+ Loại 1 có thể đổi hướng của lực. | Ấn xuống thì vật được nâng lên.
- Loại 3 cho lợi về lực. | F₂ gần điểm tựa hơn nên phải lớn hơn F₁.
- Loại 1 luôn cho lợi về lực. | Chỉ khi cánh tay đòn của lực tay dài hơn.
T Dùng xà beng dài 1,5 m, điểm tựa cách đầu bẩy 0,3 m để nâng tảng đá.
+ Khoảng cách từ tay (ở đầu kia) đến điểm tựa là 1,2 m. | 1,5 − 0,3 = 1,2.
+ Lực tay nhỏ hơn trọng lượng tảng đá. | Cánh tay đòn của lực tay dài hơn.
- Dời điểm tựa ra xa vật thì nhẹ hơn. | Cánh tay đòn của lực tay ngắn lại nên nặng hơn.
- Tay cầm gần điểm tựa hơn thì nhẹ hơn. | Cánh tay đòn ngắn lại nên nặng hơn.
T Xét cánh tay nâng vật, khuỷu tay là điểm tựa, cơ bám cách khuỷu 4 cm, vật ở bàn tay cách khuỷu 32 cm.
+ Đây là đòn bẩy loại 3. | Lực cơ nằm giữa điểm tựa và vật.
+ Lực của cơ lớn hơn trọng lượng của vật. | Cánh tay đòn của lực cơ ngắn hơn nhiều.
- Cơ thể được lợi về lực. | Lực cơ phải lớn hơn trọng lượng của vật.
+ Bàn tay di chuyển nhanh và xa hơn chỗ cơ bám. | Lợi về đường đi.
E Nêu cấu tạo của đòn bẩy và cách phân loại.
> Đòn bẩy gồm thanh cứng, điểm tựa O, điểm đặt lực của vật F₁, điểm đặt lực tác dụng F₂.
> Loại 1: O ở giữa. Loại 2: O ở đầu, F₂ xa O hơn F₁. Loại 3: O ở đầu, F₂ gần O hơn F₁.
E Kể hai dụng cụ cho mỗi loại đòn bẩy, chỉ ra điểm tựa.
> Loại 1: kìm (chốt), bập bênh (trục giữa). Loại 2: xe cút kít (trục bánh), kẹp quả hạch (chốt ở đầu). Loại 3: nhíp (đầu nối hai thanh), cần câu (tay giữ cuối cần).
E Vì sao khi ngồi học hoặc dùng điện thoại mà cúi đầu lâu lại mỏi cổ? Dựa vào đòn bẩy để giải thích và nêu tư thế đúng.
> Đầu là đòn bẩy loại 1, điểm tựa là đốt sống trên cùng, trọng lượng của đầu ở phía trước, cơ sau gáy kéo ở phía sau.
> Cúi càng nhiều, cánh tay đòn của trọng lượng đầu càng dài, cơ gáy phải kéo càng mạnh nên mỏi.
> Nên ngồi thẳng lưng, giữ đầu thẳng, nâng sách hoặc màn hình lên ngang tầm mắt, nghỉ giải lao thường xuyên.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Dùng cùng một thanh để bẩy đá. Trường hợp nào đỡ tốn lực nhất?
+ Điểm tựa cách đá 20 cm, tay cách điểm tựa 130 cm
- Điểm tựa cách đá 50 cm, tay cách điểm tựa 100 cm
- Điểm tựa cách đá 75 cm, tay cách điểm tựa 75 cm
- Điểm tựa cách đá 100 cm, tay cách điểm tựa 50 cm
> Cánh tay đòn của lực tay dài nhất so với cánh tay đòn của đá.
? Chở hàng bằng xe cút kít, để nâng tay cầm nhẹ nhất nên xếp hàng nặng
+ sát phía bánh xe
- sát phía tay cầm
- ở chính giữa thùng xe
- treo ở tay cầm
> Hàng gần điểm tựa thì cánh tay đòn của trọng lượng hàng ngắn.
? Gánh hai thúng hàng không nặng bằng nhau, muốn đòn gánh thăng bằng thì vai phải đặt
+ gần thúng nặng hơn
- gần thúng nhẹ hơn
- đúng chính giữa đòn gánh
- ở một đầu đòn gánh
> Thúng nặng cần cánh tay đòn ngắn hơn.
? Cùng dùng kìm cắt dây thép, để cắt dễ nhất nên đặt dây
+ sát chốt của kìm và cầm ở cuối cán
- ở mũi kìm và cầm ở cuối cán
- sát chốt của kìm và cầm sát chốt
- ở mũi kìm và cầm sát chốt
> Cánh tay đòn của lực cản ngắn nhất, của lực tay dài nhất.
? Hai người khiêng một vật treo trên đòn, vật treo gần người đi trước hơn. Người chịu lực lớn hơn là
+ người đi trước
- người đi sau
- hai người như nhau
- người cao hơn
> Vật càng gần vai ai, người đó càng chịu lực lớn hơn.
? Vì sao khi nâng vật nặng phải gập gối, giữ lưng thẳng, vật sát người?
+ Giảm cánh tay đòn của trọng lượng vật, tránh hại cột sống
- Làm vật nhẹ đi
- Tăng khoảng cách từ vật đến cột sống
- Để nhìn vật rõ hơn
> Cột sống như đòn bẩy, vật càng xa cơ lưng càng phải dùng lực lớn.
? Cân đòn có hai cánh tay không dài bằng nhau. Dùng cân này để cân thì
+ kết quả sai vì cần cân bằng khi hai bên không nặng bằng nhau
- kết quả vẫn đúng vì cân đã thăng bằng
- cân không bao giờ thăng bằng được
- kết quả đúng nếu cân vật thật nặng
> Bên có cánh tay đòn ngắn phải đặt vật nặng hơn mới thăng bằng.
? Khi giật cần câu, một tay giữ cuối cần làm điểm tựa, tay kia nâng ở gần đó. Cách dùng này cho lợi về
+ đường đi, đầu cần di chuyển nhanh và xa
- lực, tay chỉ cần nâng rất nhẹ
- cả lực và đường đi
- trọng lượng của con cá
> Cần câu là đòn bẩy loại 3.
? Nhận định “Hãy cho tôi một điểm tựa, tôi sẽ nâng cả Trái Đất” của Archimedes dựa trên ý tưởng
+ cánh tay đòn đủ dài thì lực nhỏ nâng được vật rất nặng
- Trái Đất rất nhẹ
- lực đẩy của nước rất lớn
- áp suất khí quyển nâng được vật
> Về lí thuyết đúng, nhưng quãng đường phải đi lớn đến mức không thể thực hiện.
T Xét cái bập bênh có trục quay ở chính giữa.
+ Đây là đòn bẩy loại 1. | Điểm tựa ở giữa hai lực.
+ Hai bạn nặng bằng nhau ngồi cách đều trục thì bập bênh có thể thăng bằng. | Lực và cánh tay đòn hai bên bằng nhau.
- Bạn nhẹ hơn muốn nâng được bạn nặng phải ngồi gần trục hơn. | Bạn nhẹ phải ngồi xa trục hơn.
- Bập bênh là đòn bẩy không có điểm tựa. | Điểm tựa là trục ở giữa.
T Xét cái kẹp quả hạch: chốt ở đầu, quả cách chốt 3 cm, tay bóp cách chốt 15 cm.
+ Đây là đòn bẩy loại 2. | Quả nằm giữa chốt và tay.
+ Lực ép lên quả lớn hơn lực tay. | Cánh tay đòn của lực tay dài hơn.
- Đặt quả xa chốt hơn thì dễ vỡ hơn. | Lực ép giảm.
- Kẹp này cho lợi về đường đi. | Lợi về lực, thiệt về đường đi.
S Thanh đòn bẩy loại 1 dài 1,8 m, điểm tựa cách vật 0,3 m, tay đặt ở đầu kia. Cánh tay đòn của lực tay (tác dụng vuông góc với thanh) là bao nhiêu mét?
= 1,5 | m | 1.8-0.3
> 1,8 − 0,3 = 1,5 (m).
S Kẹp quả hạch có chốt ở đầu, quả cách chốt 4 cm, tay cách chốt 18 cm. Khoảng cách từ tay đến chốt gấp mấy lần khoảng cách từ quả đến chốt?
= 4,5 | lần | 18/4
> 18 : 4 = 4,5 (lần). Nhờ vậy kẹp cho lợi về lực.
E Cần kéo nước ở giếng quê: một cần tre dài quay quanh trụ, một đầu buộc gàu, đầu kia buộc hòn đá nặng. Giải thích vì sao kéo gàu nước lên đỡ mệt. Cần này là đòn bẩy loại mấy?
> Trụ là điểm tựa ở giữa gàu và hòn đá nên đây là đòn bẩy loại 1.
> Trọng lượng hòn đá làm cần quay theo chiều nâng gàu lên, hỗ trợ cho lực tay, nên kéo gàu đầy nhẹ hơn.
> Khi thả gàu rỗng, ta kéo xuống, hướng kéo xuống thuận lợi vì tận dụng được sức nặng của người.
E Quan sát chiếc xe đạp, chỉ ra hai đòn bẩy và phân tích mỗi đòn bẩy.
> Tay phanh: điểm tựa là chốt gắn với ghi đông, tay bóp ở xa chốt, dây phanh gần chốt nên lợi về lực.
> Bàn đạp và đùi đĩa: điểm tựa là trục giữa, lực chân đặt xa trục, xích ở vành đĩa gần trục hơn nên lực kéo xích lớn hơn lực chân.
E Nam nói “Dùng đòn bẩy lúc nào cũng đỡ tốn lực”. Em nhận xét thế nào? Cho ví dụ.
> Chưa đúng. Chỉ đỡ tốn lực khi khoảng cách từ điểm tựa đến điểm đặt lực tác dụng lớn hơn khoảng cách từ điểm tựa đến vật.
> Với đòn bẩy loại 3 như nhíp, cần câu, chổi, lực tác dụng lớn hơn lực cản, nhưng được lợi về đường đi, khéo léo, nhanh.
""", hinh=dict(db=_db()))
