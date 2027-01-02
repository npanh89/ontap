# KHTN 8 (KNTT) - Bai 18
from khtn8_lib import *
def _cua(w=420):
    g = hcn(20, 70, 30, 40, "#a8a29e", dw=2) + hcn(50, 82, 300, 16, "#fcd34d", "#92400e", 2, 2) + tron(54, 90, 7, "#fff") + chu(36, 62, "O (bản lề)", s=13, a="start")
    for x, n in ((54, ""), (150, "F₁"), (335, "F₂")):
        if n: g += ten(x, 150, x, 102, "#dc2626", 3) + chu(x + 10, 146, n, "#dc2626", 14, "start")
    g += ten(405, 90, 356, 90, "#2563eb", 3) + chu(380, 80, "F₃", "#2563eb", 14)
    return svg(420, 205, g + duong("M54 105V190M150 155V175M335 155V190", "#64748b", 1, "4 3") + ten(54, 172, 149, 172, "#64748b", 1.5) + chu(100, 167, "d₁", "#475569", 12) + ten(54, 187, 334, 187, "#64748b", 1.5) + chu(230, 183, "d₂", "#475569", 12), w)
def bap(a, b, na, nb, w=440):
    """Thanh can bang: trai cach O a o, phai cach O b o, nhan vat na, nb."""
    X = lambda k: 220 + 32 * k
    g = hcn(20, 60, 400, 10, "#fcd34d", "#92400e", 3, 1.5) + '<path d="M220 71L196 150H244Z" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>' + "".join(duong(f"M{X(k)} 60V70", w=1.5) for k in range(-6, 7)) + chu(220, 52, "O", s=14)
    for k, n in ((-a, na), (b, nb)): g += duong(f"M{X(k)} 70V92") + hcn(X(k) - 24, 92, 48, 30, "#fecaca", "#7f1d1d", 4, 1.5) + chu(X(k), 112, n, "#7f1d1d", 14)
    return svg(440, 160, g, w)
META, KEY, PHIEU, BAI_TAP = doc(18, r"""
TEN Tác dụng làm quay của lực. Moment lực | 🚪
IC 🚪 | Lực làm quay vật | Khi giá của lực không đi qua, không song song với trục
IC 🔧 | Moment lực | Đặc trưng cho tác dụng làm quay
IC ⚖️ | Cân bằng | Hai tác dụng làm quay ngược chiều bằng nhau
PHAN I. Hình thành kiến thức
@ tq | Hoạt động 1. Lực có thể làm quay vật
de: Hình vẽ cánh cửa nhìn từ trên xuống, trục quay O đi qua bản lề.{{cua}}
a) Lực F₁ và F₂ có tác dụng làm cửa [[quay quanh O|đứng yên]].
b) Lực F₃ có giá đi qua trục quay nên [[không làm quay cửa|làm cửa quay nhanh nhất]].
c) Với F₁ = F₂, lực làm cửa quay dễ hơn là [[F₂|F₁]] vì khoảng cách từ trục quay đến giá của lực [[lớn hơn|nhỏ hơn]].
d) Vì vậy tay nắm cửa được lắp [[xa|gần]] bản lề.
ghi: Ghi nhớ: lực tác dụng lên vật có trục quay cố định, có giá không song song và không cắt trục quay thì làm quay vật.
@ mm | Hoạt động 2. Moment lực
de: Tác dụng làm quay của lực lên vật quanh một trục được đặc trưng bằng moment lực.
a) Lực càng lớn, moment lực càng [[lớn|nhỏ]].
b) Giá của lực càng cách xa trục quay, moment lực càng [[lớn|nhỏ]].
c) Có thể tính moment lực: M = F · d, với d là [[khoảng cách từ trục quay đến giá của lực|chiều dài của vật|thời gian tác dụng]]. Đơn vị của M là [[N·m|N/m|N]].
d) Lực 20 N có giá cách trục quay 0,3 m có moment [[6|20,3|66,7]] N·m.
@ vd1 | Hoạt động 3. Nhận biết trong đời sống
de: Lực có làm quay vật quanh trục không?
= Tay vặn vòi nước => Có làm quay
= Chân đạp bàn đạp xe đạp => Có làm quay
= Đẩy thẳng vào bản lề cửa => Không làm quay
= Kéo ngăn kéo tủ ra => Không làm quay
= Dùng cờ lê vặn đai ốc => Có làm quay
= Gió thổi vào cánh chong chóng => Có làm quay
@ cb | Hoạt động 4. Thanh cân bằng
de: Thanh nhẹ cân bằng trên trục O, mỗi vạch cách nhau 10 cm.{{b1}}
a) Khoảng cách từ O đến vật bên trái là [[20|2|40]] cm, đến vật bên phải là [[40|4|20]] cm.
b) Moment lực bên trái: 6 · 0,2 = [[1,2|12|3]] N·m.
c) Moment lực bên phải: 3 · 0,4 = [[1,2|12|0,75]] N·m.
d) Thanh cân bằng vì hai moment làm quay [[ngược chiều|cùng chiều]] và có độ lớn [[bằng nhau|khác nhau]].
PHAN II. Luyện tập
@ b1 | Bài 1. Cờ lê
de: Cần moment 12 N·m để vặn một đai ốc.
a) Dùng cờ lê, đặt tay cách trục 0,2 m thì cần lực 12 : 0,2 = [[60|2,4|12,2]] N.
b) Đặt tay cách trục 0,3 m thì cần lực [[40|3,6|60]] N.
c) Muốn vặn đỡ tốn lực, nên đặt tay [[xa|gần]] đai ốc.
d) Người thợ lồng thêm ống sắt vào cán cờ lê để [[tăng khoảng cách từ trục đến giá của lực|tăng khối lượng cờ lê]].
@ b2 | Bài 2. Giải thích
de: Vì sao vô lăng ô tô tải thường to hơn vô lăng ô tô con? Vì sao khó đẩy cửa khi đẩy vào chỗ gần bản lề?
mau: Vô lăng to có khoảng cách từ trục đến giá của lực lớn, với cùng lực tay thì moment lực lớn hơn nên dễ xoay bánh xe nặng.
mau: Gần bản lề, khoảng cách từ trục quay đến giá của lực nhỏ nên moment lực nhỏ. Muốn mở cửa phải dùng lực lớn hơn nhiều.
PHAN III. Vận dụng
@ vd | Bài 3. Bập bênh
de: Bố nặng 60 kg, con nặng 20 kg cùng chơi bập bênh dài 4 m, trục ở giữa. Con ngồi sát đầu. Bố phải ngồi ở đâu để bập bênh thăng bằng?
mau: Con ngồi cách trục 2 m, moment: 200 · 2 = 400 (N·m).
mau: Bố: 600 · d = 400, d ≈ 0,67 (m). Bố ngồi cách trục khoảng 0,67 m ở phía bên kia.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Lực tác dụng lên vật có trục quay cố định sẽ làm vật quay khi giá của lực
+ không song song và không cắt trục quay
- đi qua trục quay
- song song với trục quay
- có phương bất kì
> Khi giá đi qua trục, khoảng cách bằng 0 nên không có tác dụng làm quay.
? Moment lực đặc trưng cho
+ tác dụng làm quay của lực
- tác dụng nén của lực
- khối lượng của vật
- tốc độ của vật
> Moment càng lớn vật càng dễ quay.
? Moment lực phụ thuộc vào
+ độ lớn của lực và khoảng cách từ trục quay đến giá của lực
- độ lớn của lực và khối lượng của vật
- khối lượng và thể tích của vật
- thời gian lực tác dụng và màu của vật
> M = F · d.
? Đơn vị của moment lực là
+ N·m
- N/m
- N/m²
- kg·m
> Newton nhân mét.
? Tay nắm cửa lắp xa bản lề để
+ mở cửa với lực nhỏ hơn
- cửa đẹp hơn
- cửa nặng hơn
- cửa khó bị gió thổi
> Khoảng cách lớn thì cần lực nhỏ.
? Lực 50 N có giá cách trục quay 0,4 m. Moment lực là
+ 20 N·m
- 125 N·m
- 50,4 N·m
- 200 N·m
> 50 · 0,4 = 20 (N·m).
? Trường hợp nào lực làm vật quay?
+ Dùng tay vặn nắp chai
- Nâng thùng hàng lên cao
- Kéo chiếc hộp trên sàn
- Ném quả bóng đi xa
> Nắp chai quay quanh trục của nó.
? Lực không có tác dụng làm quay khi
+ giá của lực cắt trục quay
- lực đặt xa trục quay
- lực vuông góc với cánh cửa
- lực có độ lớn lớn
> d = 0 nên M = 0.
? Giữ nguyên lực, tăng khoảng cách từ trục đến giá của lực lên gấp đôi thì moment
+ tăng gấp đôi
- giảm một nửa
- không đổi
- tăng gấp bốn
> M tỉ lệ thuận với d.
? Cần moment 30 N·m, khoảng cách 0,5 m. Lực cần là
+ 60 N
- 15 N
- 30 N
- 30,5 N
> 30 : 0,5 = 60 (N).
? Khi tháo ốc bánh xe bị chặt, người thợ thường
+ dùng cần dài hơn
- dùng cần ngắn hơn
- đặt tay sát con ốc
- bôi nước lên tay
> Tăng khoảng cách để tăng moment.
? Bộ phận nào của xe đạp hoạt động dựa trên tác dụng làm quay của lực?
+ Bàn đạp và ghi đông
- Yên xe
- Khung xe
- Chắn bùn
> Lực chân, tay tạo moment.
? Bập bênh thăng bằng khi
+ hai moment làm quay ngược chiều bằng nhau
- hai bên có cùng khối lượng dù ngồi ở đâu
- hai bên ngồi cách đều trục dù khác khối lượng
- bên nặng ngồi xa trục hơn
> F₁ · d₁ = F₂ · d₂.
? Khi vặn vòi nước loại tay gạt, nên đặt tay ở
+ đầu tay gạt
- giữa tay gạt
- sát trục
- thân vòi
> Xa trục nhất nên nhẹ nhất.
? Hai lực bằng nhau cùng làm quay cửa, lực 1 cách bản lề 80 cm, lực 2 cách 20 cm. Moment lực 1 gấp moment lực 2
+ 4 lần
- 60 lần
- 2 lần
- 16 lần
> 80 : 20 = 4.
? Đơn vị N·m còn dùng cho đại lượng khác, nhưng khi nói về moment lực thì d là
+ khoảng cách từ trục quay đến giá của lực
- quãng đường vật đi được
- độ dày của vật
- chiều cao của người
> Khoảng cách này vuông góc với giá của lực.
T Xét cánh cửa trong hình, F₁ = F₂ = F₃.{{cua}}
+ F₂ có moment lớn nhất. | d₂ lớn nhất.
- F₃ làm cửa quay. | Giá của F₃ đi qua trục quay.
+ Muốn F₁ làm quay như F₂ thì F₁ phải lớn hơn F₂. | Vì d₁ nhỏ hơn d₂.
- Nếu đổi chiều F₁ thì cửa vẫn quay theo chiều cũ. | Cửa quay theo chiều ngược lại.
T Xét thanh cân bằng, mỗi vạch cách nhau 10 cm.{{b1}}
+ Hai moment có độ lớn bằng nhau 1,2 N·m. | 6 · 0,2 = 3 · 0,4.
- Dịch vật bên phải ra xa thêm 1 vạch thì thanh vẫn cân bằng. | Moment bên phải lớn hơn, thanh quay sang phải.
+ Bỏ vật bên phải thì thanh quay về phía trái. | Chỉ còn moment bên trái.
- Hai vật phải nặng như nhau thì thanh mới cân bằng. | Chỉ cần moment bằng nhau.
T Xét việc dùng cờ lê.
+ Cờ lê dài giúp vặn nhẹ hơn cờ lê ngắn. | Khoảng cách lớn hơn.
+ Lực nên vuông góc với cán cờ lê. | Khi đó khoảng cách từ trục đến giá của lực lớn nhất.
- Kéo dọc theo cán cờ lê sẽ vặn chặt nhất. | Giá của lực đi qua trục nên không làm quay.
- Với cùng moment, khoảng cách tăng thì lực cần dùng tăng. | Lực giảm.
E Khi nào lực làm quay vật có trục cố định? Cho ba ví dụ.
> Khi giá của lực không song song và không cắt trục quay.
> Ví dụ: mở cửa, vặn vòi nước, đạp bàn đạp xe.
E Moment lực phụ thuộc yếu tố nào? Nêu hai cách làm tăng moment lực.
> Phụ thuộc độ lớn của lực và khoảng cách từ trục quay đến giá của lực.
> Tăng lực tác dụng; tăng khoảng cách (dùng cán dài hơn).
E Một lực 80 N vuông góc với cán cờ lê, cách trục ốc 25 cm. Tính moment lực. Nếu lồng ống để khoảng cách là 50 cm thì cần lực bao nhiêu để có moment như vậy?
> M = 80 · 0,25 = 20 (N·m).
> F = 20 : 0,5 = 40 (N).
=== vd | Bài tập vận dụng | Nâng cao | 35
? An nặng 40 kg ngồi cách trục bập bênh 1,5 m. Bình nặng 50 kg phải ngồi cách trục bao nhiêu để cân bằng?
+ 1,2 m
- 1,5 m
- 1,875 m
- 1,0 m
> 400 · 1,5 = 600; 600 : 500 = 1,2 (m).
? Thanh nhẹ có trục O, bên trái treo 8 N cách O 30 cm. Bên phải treo vật 6 N cách O bao nhiêu để cân bằng?
+ 40 cm
- 30 cm
- 22,5 cm
- 24 cm
> 8 · 30 = 240; 240 : 6 = 40 (cm).
? Cửa rộng 0,9 m, lực đẩy 10 N ở mép cửa vừa đủ mở. Nếu đẩy ở điểm cách bản lề 0,3 m thì cần lực
+ 30 N
- 10 N
- 3,3 N
- 9 N
> 10 · 0,9 = 9 (N·m); 9 : 0,3 = 30 (N).
? Cần cẩu tháp có khối đối trọng phía sau để
+ tạo moment cân bằng với moment của hàng
- làm cần cẩu nhẹ hơn
- tăng tốc độ nâng hàng
- giữ hàng không rơi
> Nếu không, cần cẩu bị lật về phía hàng.
? Thước dài 1 m nhẹ, trục ở vạch 50 cm. Treo 2 N ở vạch 10 cm và 1 N ở vạch 30 cm. Cần treo lực bao nhiêu ở vạch 90 cm để cân bằng?
+ 2,5 N
- 3 N
- 1 N
- 2 N
> Trái: 2 · 40 + 1 · 20 = 100; phải: F · 40 nên F = 2,5 (N).
? Ốc lắp máy ghi “siết 100 N·m”. Cờ lê dài 40 cm, lực cần đặt ở đầu cán là
+ 250 N
- 40 N
- 400 N
- 25 N
> 100 : 0,4 = 250 (N).
? Khi bê cùng một vật nặng, gập khuỷu tay sát người đỡ mỏi hơn duỗi thẳng tay vì
+ khoảng cách từ khớp đến giá của trọng lực nhỏ hơn
- trọng lượng vật giảm
- cơ tay dài ra
- vật gần Trái Đất hơn
> Moment của trọng lượng vật quanh khớp nhỏ hơn.
? Đẩy tủ cao, tủ dễ đổ khi
+ đẩy mạnh ở phần trên cao của tủ
- đẩy ở sát chân tủ
- xếp đồ nặng ở ngăn dưới
- kê tủ sát tường
> Lực ở cao tạo moment lớn quanh mép chân tủ.
? Tuốc nơ vít có cán to giúp vặn ốc dễ vì
+ khoảng cách từ trục đến điểm tay tác dụng lớn hơn
- cán to nặng hơn
- cán to làm tăng ma sát ở ốc
- cán to dẫn nhiệt tốt
> Cùng lực tay, moment lớn hơn.
T Thanh nhẹ dài 1,2 m, trục ở chính giữa. Bên trái treo 5 N ở đầu thanh. Bên phải treo vật 10 N.
+ Moment của vật bên trái là 3 N·m. | 5 · 0,6 = 3.
+ Để cân bằng, vật 10 N đặt cách trục 0,3 m. | 3 : 10 = 0,3.
- Nếu vật 10 N đặt ở đầu thanh bên phải thì thanh cân bằng. | 10 · 0,6 = 6, lớn hơn 3.
- Nếu hai vật cùng nhúng chìm trong nước thì thanh chắc chắn vẫn cân bằng. | Lực đẩy lên hai vật phụ thuộc thể tích nên có thể mất cân bằng.
T Xe đẩy một bánh chở cát nặng 400 N cách trục bánh 0,5 m, tay cầm cách trục 1,25 m.
+ Moment của cát là 200 N·m. | 400 · 0,5 = 200.
+ Lực nâng ở tay cầm cần 160 N. | 200 : 1,25 = 160.
- Xếp cát gần tay cầm hơn thì nhẹ hơn. | Khoảng cách của cát đến trục tăng nên nặng tay hơn.
+ Kéo dài tay cầm thì lực nâng giảm. | Khoảng cách lớn hơn.
S Một người tác dụng lực 120 N vào đầu cờ lê dài 0,35 m, vuông góc với cán. Moment lực là bao nhiêu?
= 42 | N·m | 120*0.35
> 120 · 0,35 = 42 (N·m).
S Bập bênh cân bằng khi bạn A (36 kg) ngồi cách trục 1,4 m, bạn B (42 kg) ngồi cách trục bao nhiêu mét?
= 1,2 | m | 36*1.4/42
> 36 · 1,4 : 42 = 1,2 (m).
E Một tấm bảng hiệu nặng 60 N treo ở đầu thanh ngang dài 1 m gắn vào tường tại O. Một sợi dây thẳng đứng nâng thanh tại điểm cách O 0,8 m. Bỏ qua trọng lượng thanh, tính lực kéo của dây.
> Moment của bảng hiệu: 60 · 1 = 60 (N·m).
> Lực dây F: F · 0,8 = 60, F = 75 (N), hướng lên.
E Làm một cái cân đòn từ thước gỗ 50 cm, dây, kẹp giấy và vài đồng xu 5 g. Nêu cách cân một cục tẩy.
> Buộc dây treo thước ở chính giữa, chỉnh cho thăng bằng. Treo cục tẩy cách trục 10 cm một bên.
> Bên kia treo một số đồng xu, di chuyển đến khi thăng bằng, đo khoảng cách d. Khối lượng tẩy = khối lượng xu · d : 10.
> Ví dụ 4 xu (20 g) ở cách 9 cm: m = 20 · 9 : 10 = 18 (g).
E Giải thích vì sao khi đóng mở nắp hố ga nặng, công nhân dùng thanh sắt dài có móc. Nêu lưu ý an toàn.
> Nắp quay quanh mép hố. Móc vào mép xa trục quay, dùng thanh dài nên khoảng cách đến giá của lực lớn, lực cần nhỏ.
> Đứng vững, đi giày bảo hộ, không để tay chân dưới nắp, đặt biển cảnh báo, đậy kín sau khi làm xong.
""", hinh=dict(cua=_cua(), b1=bap(2, 4, "6 N", "3 N")))
