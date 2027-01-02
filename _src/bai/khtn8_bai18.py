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
IC 📏 | Lớn hay nhỏ | Phụ thuộc độ lớn của lực và khoảng cách từ trục quay đến giá của lực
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
c) Cùng một lực tay, đẩy cửa ở mép ngoài thì cửa quay [[dễ hơn|khó hơn]] so với đẩy ở gần bản lề.
d) Cùng đẩy vào tay nắm cửa, người đẩy lực [[lớn hơn|nhỏ hơn]] làm cửa quay nhanh hơn.
@ vd1 | Hoạt động 3. Nhận biết trong đời sống
de: Lực có làm quay vật quanh trục không?
= Tay vặn vòi nước => Có làm quay
= Chân đạp bàn đạp xe đạp => Có làm quay
= Đẩy thẳng vào bản lề cửa => Không làm quay
= Kéo ngăn kéo tủ ra => Không làm quay
= Dùng cờ lê vặn đai ốc => Có làm quay
= Gió thổi vào cánh chong chóng => Có làm quay
@ cb | Hoạt động 4. Dùng cờ lê vặn ốc
de: Dùng cờ lê để vặn một con ốc rất chặt.
a) Con ốc quay quanh [[trục của nó|tay người vặn|đầu cán cờ lê]].
b) Tay cầm càng [[xa|gần]] con ốc thì càng dễ vặn vì giá của lực càng [[xa|gần]] trục quay, moment lực càng [[lớn|nhỏ]].
c) Kéo dọc theo cán cờ lê thì ốc [[không quay|quay nhanh nhất]] vì giá của lực [[đi qua|không cắt]] trục quay.
PHAN II. Luyện tập
@ b1 | Bài 1. So sánh moment lực
de: Ba bạn lần lượt đẩy vuông góc vào cùng một cánh cửa. An đẩy 20 N ở chỗ cách bản lề 80 cm; Bình đẩy 20 N ở chỗ cách bản lề 40 cm; Chi đẩy 30 N ở chỗ cách bản lề 80 cm.
a) So An với Bình: lực bằng nhau, moment lực của [[An|Bình]] lớn hơn vì giá của lực [[xa|gần]] trục quay hơn.
b) So An với Chi: khoảng cách bằng nhau, moment lực của [[Chi|An]] lớn hơn vì lực [[lớn hơn|nhỏ hơn]].
c) Bạn làm cửa quay dễ nhất là [[Chi|An|Bình]].
@ b2 | Bài 2. Giải thích
de: Vì sao vô lăng ô tô tải thường to hơn vô lăng ô tô con? Vì sao khó đẩy cửa khi đẩy vào chỗ gần bản lề?
mau: Vô lăng to có khoảng cách từ trục đến giá của lực lớn, với cùng lực tay thì moment lực lớn hơn nên dễ xoay bánh xe nặng.
mau: Gần bản lề, khoảng cách từ trục quay đến giá của lực nhỏ nên moment lực nhỏ. Muốn mở cửa phải dùng lực lớn hơn nhiều.
PHAN III. Vận dụng
@ vd | Bài 3. Bập bênh
de: Bố nặng hơn con nhiều cùng chơi bập bênh có trục ở giữa. Nếu hai bố con cùng ngồi sát hai đầu thì chuyện gì xảy ra? Bố nên ngồi lại thế nào để chơi được? Giải thích bằng moment lực.
mau: Hai người cách trục như nhau nhưng bố nặng hơn nên lực của bố có moment lớn hơn, đầu phía bố hạ xuống, con bị nâng lên.
mau: Bố nên ngồi lại gần trục quay hơn. Khoảng cách từ trục quay đến giá của lực giảm nên moment lực của bố giảm, đến khi tác dụng làm quay của hai người gần bằng nhau thì bập bênh chơi được.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Cánh cửa quay được khi ta đẩy vì lực đẩy có giá
+ không cắt và không song song với trục bản lề
- đi qua bản lề của cửa
- song song với trục bản lề
- trùng với trục bản lề
> Lực như vậy làm vật quay quanh trục.
? Lực tác dụng lên vật có trục quay cố định sẽ làm vật quay khi giá của lực
+ không song song và không cắt trục quay
- đi qua trục quay
- song song với trục quay
- có phương bất kì
> Giá đi qua hoặc song song với trục quay thì lực không làm vật quay.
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
> Lực càng lớn, giá của lực càng xa trục quay thì moment lực càng lớn.
? Khi đạp xe, lực của chân lên pê-đan làm đùi đĩa quay mạnh nhất khi
+ đùi đĩa nằm ngang, chân ấn thẳng đứng xuống
- đùi đĩa thẳng đứng, chân ấn thẳng đứng xuống
- chân đặt ngay trục giữa
- chân kéo dọc theo đùi đĩa
> Khi đùi đĩa nằm ngang, giá của lực xa trục quay nhất.
? Tay nắm cửa lắp xa bản lề để
+ mở cửa với lực nhỏ hơn
- cửa đẹp hơn
- cửa nặng hơn
- cửa khó bị gió thổi
> Khoảng cách lớn thì cần lực nhỏ.
? Hai lực bằng nhau cùng làm quay một cái cửa, lực 1 đặt ở mép ngoài, lực 2 đặt gần bản lề. So sánh moment lực
+ của lực 1 lớn hơn
- của lực 2 lớn hơn
- của hai lực bằng nhau
- của hai lực đều bằng 0
> Giá của lực 1 xa trục quay hơn.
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
> Khi đó lực chỉ ép vào trục, không làm vật quay.
? Giữ nguyên độ lớn của lực, đưa giá của lực ra xa trục quay hơn thì moment lực
+ tăng
- giảm
- không đổi
- bằng 0
> Giá của lực càng xa trục, tác dụng làm quay càng lớn.
? Hai lực cùng đặt ở tay nắm cửa, vuông góc với cánh cửa: lực 1 là 15 N, lực 2 là 25 N. Nhận xét đúng là
+ moment của lực 2 lớn hơn
- moment của lực 1 lớn hơn
- hai moment bằng nhau vì cùng chỗ đặt
- cả hai lực không làm cửa quay
> Khoảng cách như nhau, lực lớn hơn thì moment lớn hơn.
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
? Hai bạn nặng bằng nhau ngồi hai bên bập bênh, bạn A ngồi xa trục hơn bạn B. Khi đó
+ bập bênh quay, phía bạn A hạ xuống
- bập bênh quay, phía bạn B hạ xuống
- bập bênh luôn nằm ngang
- bập bênh không thể quay
> Hai lực bằng nhau nhưng giá của lực bên A xa trục hơn nên moment lớn hơn.
? Khi vặn vòi nước loại tay gạt, nên đặt tay ở
+ đầu tay gạt
- giữa tay gạt
- sát trục
- thân vòi
> Xa trục nhất nên nhẹ nhất.
? Dùng tua vít vặn ốc, lực của các ngón tay làm tua vít
+ quay quanh trục của nó
- chuyển động thẳng ra xa ốc
- bị uốn cong ở giữa
- đứng yên trong lỗ ốc
> Giá của lực ngón tay không cắt trục của tua vít.
? Tay nắm của van vòi nước thường có dạng dài hoặc to bản nhằm
+ đưa giá của lực ra xa trục quay, vặn nhẹ hơn
- làm vòi nước nặng và chắc hơn
- làm nước chảy qua vòi nhanh hơn
- giảm áp suất của nước trong ống
> Khoảng cách từ trục quay tới giá của lực tăng nên moment lực tăng.
T Xét cánh cửa trong hình, F₁ = F₂ = F₃.{{cua}}
+ F₂ có moment lớn nhất. | d₂ lớn nhất.
- F₃ làm cửa quay. | Giá của F₃ đi qua trục quay.
+ Muốn F₁ làm quay như F₂ thì F₁ phải lớn hơn F₂. | Vì d₁ nhỏ hơn d₂.
- Nếu đổi chiều F₁ thì cửa vẫn quay theo chiều cũ. | Cửa quay theo chiều ngược lại.
T Xét một chiếc cờ lê đang vặn ốc, lực vuông góc với cán.
+ Dời tay ra đầu cán thì moment lực tăng. | Giá của lực xa trục quay hơn.
+ Giữ nguyên chỗ đặt tay, tăng lực thì moment lực tăng. | Lực càng lớn moment lực càng lớn.
- Dời tay lại gần con ốc và giảm lực thì ốc quay dễ hơn. | Cả hai việc đều làm moment lực giảm.
- Moment lực chỉ phụ thuộc độ lớn của lực. | Còn phụ thuộc khoảng cách từ trục quay đến giá của lực.
T Xét việc dùng cờ lê.
+ Cờ lê dài giúp vặn nhẹ hơn cờ lê ngắn. | Khoảng cách lớn hơn.
+ Lực nên vuông góc với cán cờ lê. | Khi đó khoảng cách từ trục đến giá của lực lớn nhất.
- Kéo dọc theo cán cờ lê sẽ vặn chặt nhất. | Giá của lực đi qua trục nên không làm quay.
- Để vặn cùng một con ốc, cờ lê càng dài thì lực cần dùng càng lớn. | Giá của lực xa trục hơn nên lực cần dùng nhỏ hơn.
E Khi nào lực làm quay vật có trục cố định? Cho ba ví dụ.
> Khi giá của lực không song song và không cắt trục quay.
> Ví dụ: mở cửa, vặn vòi nước, đạp bàn đạp xe.
E Moment lực phụ thuộc yếu tố nào? Nêu hai cách làm tăng moment lực.
> Phụ thuộc độ lớn của lực và khoảng cách từ trục quay đến giá của lực.
> Tăng lực tác dụng; tăng khoảng cách (dùng cán dài hơn).
E Nêu hai cách vặn được một con ốc quá chặt bằng cờ lê khi lực tay của em chưa đủ. Giải thích từng cách.
> Cách 1: cầm ở đầu cán, dùng cờ lê dài hơn hoặc lồng thêm ống thép vào cán. Giá của lực xa trục quay hơn nên moment lực tăng.
> Cách 2: tăng độ lớn của lực, ví dụ nhờ thêm người cùng đẩy, luôn đẩy vuông góc với cán cờ lê.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Ba lực bằng nhau tác dụng vuông góc vào cánh cửa tại các điểm cách bản lề 20 cm, 50 cm, 80 cm. Sắp xếp moment lực tăng dần theo khoảng cách
+ 20 cm, 50 cm, 80 cm
- 80 cm, 50 cm, 20 cm
- 50 cm, 20 cm, 80 cm
- ba moment bằng nhau
> Giá của lực càng xa trục quay, moment lực càng lớn.
? Chặn một cánh cửa đang bị gió đẩy, ta nên đặt cục chặn cửa ở
+ gần mép ngoài của cửa
- sát bản lề
- ở giữa cửa
- bất kì chỗ nào cũng như nhau
> Xa bản lề thì chỉ cần lực nhỏ cũng cản được cửa quay.
? Kim đồng hồ treo tường, cánh quạt trần, bánh xe ô tô khi hoạt động đều
+ quay quanh một trục cố định trên vật
- chuyển động thẳng đều
- đứng yên so với trục
- quay khi giá của lực đi qua trục
> Lực làm chúng quay có giá không đi qua trục.
? Cần cẩu tháp có khối đối trọng phía sau để
+ chống lại tác dụng làm quay của trọng lượng hàng
- làm cần cẩu nhẹ hơn
- tăng tốc độ nâng hàng
- giữ hàng không rơi
> Nếu không, cần cẩu bị lật về phía hàng.
? Một người không đẩy nổi cửa sắt nặng khi đặt tay ở giữa cửa. Muốn mở được cửa mà không cần thêm lực, người đó nên
+ đẩy ở mép cửa xa bản lề nhất
- đẩy ở sát bản lề
- đẩy dọc theo cánh cửa hướng vào bản lề
- đẩy cửa từ trên xuống dưới
> Giá của lực xa trục quay hơn nên moment lực lớn hơn.
? Dùng tay vặn nắp chai bị chặt, ta quấn thêm khăn để tăng ma sát và nắm vào vành ngoài của nắp. Nắm vành ngoài có lợi vì
+ giá của lực xa trục quay của nắp nhất
- làm nắp chai nở ra vì nhiệt
- giảm trọng lượng của nắp chai
- giá của lực đi qua trục quay
> Nhờ vậy moment lực lớn nhất với cùng lực tay.
? Khi bê cùng một vật nặng, gập khuỷu tay sát người đỡ mỏi hơn duỗi thẳng tay vì
+ khoảng cách từ khớp đến giá của trọng lực nhỏ hơn
- trọng lượng vật giảm
- cơ tay dài ra
- vật gần Trái Đất hơn
> Tác dụng làm quay của trọng lượng vật quanh khớp nhỏ hơn.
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
T Một thước gỗ quay được quanh đinh O ở chính giữa. Dùng lực kế kéo vuông góc với thước ở các vị trí khác nhau.
+ Kéo cùng lực ở vị trí càng xa O, thước càng dễ quay. | Moment lực lớn hơn.
- Móc lực kế đúng tại O thì thước quay nhanh nhất. | Giá của lực đi qua trục quay nên thước không quay.
+ Kéo ở hai bên O cùng hướng xuống thì hai lực làm thước quay theo hai chiều ngược nhau. | Hai lực ở hai phía của trục quay.
- Kéo dọc theo thước ở đầu thước cũng làm thước quay. | Giá của lực đi qua O nên thước không quay.
T Xe đẩy một bánh chở cát, người nâng hai tay cầm làm xe quay quanh trục bánh xe.
+ Trục quay của xe là trục bánh xe. | Khi nâng, xe quay quanh trục bánh.
- Xếp cát gần tay cầm hơn thì nâng nhẹ hơn. | Cát xa trục bánh hơn nên tác dụng làm quay của trọng lượng cát lớn hơn.
+ Kéo dài tay cầm thì nâng nhẹ hơn. | Giá của lực tay xa trục quay hơn.
- Trọng lượng của cát làm xe quay cùng chiều với lực nâng của tay. | Hai lực làm xe quay theo hai chiều ngược nhau.
S Vẽ trục quay O và lực F trên giấy theo tỉ lệ 1 cm ứng với 10 cm. Đo được khoảng cách từ O đến giá của lực là 3,5 cm. Khoảng cách thật là bao nhiêu xentimét?
= 35 | cm | 3.5*10
> 3,5 · 10 = 35 (cm).
S Tay nắm cửa thứ nhất cách bản lề 75 cm, tay nắm cửa thứ hai cách bản lề 60 cm. Khoảng cách của tay nắm thứ nhất lớn hơn bao nhiêu xentimét?
= 15 | cm | 75-60
> 75 − 60 = 15 (cm). Với cùng lực, đẩy ở tay nắm thứ nhất cửa dễ quay hơn.
E Hãy chỉ ra các lực làm quay vật, trục quay và cách làm tăng moment lực trong ba tình huống: mở cửa, đạp xe, vặn vòi nước.
> Mở cửa: lực tay đẩy cửa, trục quay là bản lề; đẩy ở tay nắm xa bản lề.
> Đạp xe: lực chân ấn pê-đan, trục quay là trục giữa; ấn mạnh khi đùi đĩa nằm ngang.
> Vặn vòi nước: lực các ngón tay, trục quay là trục van; cầm ở đầu tay vặn hoặc dùng tay vặn dài.
E Thiết kế thí nghiệm chứng tỏ tác dụng làm quay của lực phụ thuộc khoảng cách từ trục quay đến giá của lực. Dụng cụ: thanh gỗ có lỗ ở một đầu, đinh làm trục, lực kế, quả nặng.
> Lắp thanh vào đinh để quay được, treo một quả nặng cố định trên thanh.
> Móc lực kế vuông góc với thanh ở vị trí gần trục, kéo cho thanh nằm ngang, đọc số chỉ. Dời lực kế ra xa trục dần và làm lại.
> Kết quả: càng xa trục, số chỉ lực kế càng nhỏ, tức là cùng tác dụng làm quay thì chỉ cần lực nhỏ hơn.
E Giải thích vì sao khi đóng mở nắp hố ga nặng, công nhân dùng thanh sắt dài có móc. Nêu lưu ý an toàn.
> Nắp quay quanh mép hố. Móc vào mép xa trục quay, dùng thanh dài nên khoảng cách đến giá của lực lớn, lực cần nhỏ.
> Đứng vững, đi giày bảo hộ, không để tay chân dưới nắp, đặt biển cảnh báo, đậy kín sau khi làm xong.
""", hinh=dict(cua=_cua()))
