# KHTN 8 (KNTT) - Bai 16
from khtn8_lib import *
def _lo(w=360):
    """Binh ke cao: tam xa x = 2 can(do sau * do cao) nen tia C xa nhat."""
    g = '<path d="M30 40H130V200H30Z" fill="#bae6fd"/>' + duong("M30 15V200H130V15", w=3) + hcn(18, 201, 118, 99, "#e7e5e4", "#78716c", dw=1.5)
    for y in (80, 125, 170): x = 2 * ((y - 40) * (300 - y)) ** .5; g += f'<path d="M130 {y}Q{130+x/2:.0f} {y} {130+x:.0f} 300" fill="none" stroke="#0284c7" stroke-width="4"/>' + tron(130, y, 3, "#fff")
    return svg(430, 312, g + chu(120, 84, "A", a="end") + chu(120, 129, "B", a="end") + chu(120, 174, "C", a="end") + chu(77, 256, "giá đỡ", s=12) + duong("M5 301H425"), w)
def _ep(w=420):
    g = '<path d="M60 90H100V150H250V90H370V185H60Z" fill="#bae6fd"/>' + duong("M60 45V185H370V45M100 45V150H250V45", w=3) + hcn(61, 80, 38, 12, "#64748b", dw=1.5) + hcn(251, 80, 118, 12, "#64748b", dw=1.5)
    g += ten(80, 30, 80, 78, "#dc2626", 3) + ten(310, 78, 310, 25, "#15803d", 3)
    return svg(420, 200, g + chu(92, 34, "F₁", "#dc2626", 16, "start") + chu(322, 38, "F₂", "#15803d", 16, "start") + chu(80, 112, "S₁", s=14) + chu(310, 112, "S₂", s=14) + chu(175, 173, "dầu", s=13), w)
META, KEY, PHIEU, BAI_TAP = doc(16, r"""
TEN Áp suất chất lỏng. Áp suất khí quyển | 🌊
IC 🌊 | Áp suất chất lỏng | Theo mọi phương, tăng theo độ sâu
IC 🔧 | Truyền áp suất | Máy ép thủy lực
IC 🌬️ | Áp suất khí quyển | Lớp không khí bao quanh Trái Đất
PHAN I. Hình thành kiến thức
@ cl | Hoạt động 1. Áp suất trong lòng chất lỏng
de: Chai nước có ba lỗ A, B, C ở ba độ cao khác nhau.{{lo}}
a) Nước phun ra ngang từ các lỗ ở thành chai chứng tỏ chất lỏng gây áp suất lên [[cả thành bình và đáy|chỉ đáy bình]].
b) Tia nước phun mạnh nhất ở lỗ [[C|A|B]] vì ở đó độ sâu [[lớn nhất|nhỏ nhất]].
c) Chất lỏng gây áp suất theo [[mọi phương|một phương thẳng đứng]] lên đáy bình, thành bình và các vật trong lòng nó.
d) Càng xuống sâu, áp suất chất lỏng càng [[lớn|nhỏ]].
@ ct | Hoạt động 2. Tính áp suất chất lỏng
de: Áp suất do cột chất lỏng gây ra: p = d · h, với d là trọng lượng riêng (N/m³), h là độ sâu tính từ mặt thoáng (m). Nước có d = 10 000 N/m³.
a) Ở độ sâu 2 m trong nước, p = 10 000 · 2 = [[20 000|5 000|2 000]] Pa.
b) Ở độ sâu 0,5 m, p = [[5 000|20 000|500]] Pa.
c) Hai điểm cùng độ sâu trong cùng một chất lỏng đứng yên có áp suất [[bằng nhau|khác nhau]].
@ tt | Hoạt động 3. Sự truyền áp suất
de: Áp suất tác dụng vào chất lỏng đựng trong bình kín được truyền nguyên vẹn theo mọi hướng. Máy ép thủy lực:{{ep}}
a) Áp suất ở pit tông nhỏ và pit tông lớn [[bằng nhau|khác nhau]] nên F₁ : S₁ = F₂ : S₂.
b) S₂ gấp 20 lần S₁ thì F₂ gấp [[20|400|10]] lần F₁.
c) Với F₁ = 100 N thì F₂ = [[2 000|5|120]] N.
d) Ứng dụng: [[phanh dầu, kích thủy lực|đòn bẩy, ròng rọc|nhiệt kế, ẩm kế]].
@ kq | Hoạt động 4. Áp suất khí quyển
de: Úp tờ bìa lên miệng cốc đầy nước, giữ bìa rồi lật ngược cốc, buông tay.
a) Nước không chảy ra vì [[áp suất khí quyển đẩy tờ bìa lên|tờ bìa dính keo|nước không có trọng lượng]].
b) Áp suất khí quyển tác dụng theo [[mọi phương|chỉ phương thẳng đứng]].
c) Ở mực nước biển, áp suất khí quyển khoảng [[101 300|1 000|10 130 000]] Pa, tương đương cột thủy ngân cao [[760|76|1 000]] mm.
d) Càng lên cao, áp suất khí quyển càng [[giảm|tăng]].
@ ud | Hoạt động 5. Ứng dụng
de: Ghép hiện tượng với nguyên nhân chính.
= Giác mút bám chặt vào kính => Áp suất khí quyển
= Bình xịt phun tia khi bóp cò nén khí => Áp suất không khí bị nén
= Thợ lặn phải mặc áo lặn chịu áp => Áp suất chất lỏng lớn
= Hút sữa bằng ống hút => Áp suất khí quyển
= Đau tai khi máy bay lên xuống => Áp suất thay đổi đột ngột
PHAN II. Luyện tập
@ b1 | Bài 1. Hồ bơi
de: Hồ bơi sâu 1,8 m, d nước 10 000 N/m³.
a) Áp suất của nước lên đáy hồ là [[18 000|1 800|5 556]] Pa.
b) Một điểm cách đáy 0,6 m có độ sâu [[1,2|0,6|2,4]] m, áp suất [[12 000|6 000|24 000]] Pa.
c) Kể cả áp suất khí quyển 101 300 Pa, áp suất ở đáy hồ là [[119 300|83 300|18 000]] Pa.
@ b2 | Bài 2. Giải thích
de: Vì sao đập nước được xây chân dày hơn đỉnh? Vì sao nắp bình nước 20 L thường có một lỗ nhỏ hoặc van khí?
mau: Áp suất nước tăng theo độ sâu, ở chân đập lớn nhất nên phải xây dày để chịu lực.
mau: Lỗ nhỏ cho không khí vào, áp suất trong bình bằng áp suất khí quyển nên nước chảy ra dễ dàng. Nếu kín, khi nước chảy ra áp suất trong bình giảm, nước ngừng chảy.
PHAN III. Vận dụng
@ vd | Bài 3. Chế tạo bình tưới cây tự động
de: Dùng chai nhựa úp ngược vào khay nước, mực nước trong khay luôn được giữ ổn định. Giải thích nguyên lí.
mau: Áp suất khí quyển tác dụng lên mặt nước trong khay giữ cột nước trong chai.
mau: Khi cây hút nước, mực nước khay hạ thấp hơn miệng chai, không khí lọt vào chai, nước chảy ra đến khi miệng chai lại bị ngập. Vì vậy mực nước trong khay gần như không đổi.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Chất lỏng gây áp suất
+ theo mọi phương
- chỉ theo phương thẳng đứng xuống dưới
- chỉ theo phương ngang
- chỉ lên đáy bình
> Lên đáy, thành bình và vật trong lòng nó.
? Áp suất chất lỏng tại một điểm càng lớn khi
+ điểm đó càng sâu
- điểm đó càng gần mặt thoáng
- bình chứa càng rộng
- chất lỏng càng nhẹ
> p = d · h.
? Áp suất nước ở độ sâu 3 m (d = 10 000 N/m³) là
+ 30 000 Pa
- 3 333 Pa
- 3 000 Pa
- 10 003 Pa
> 10 000 · 3 = 30 000 (Pa).
? Máy ép thủy lực hoạt động dựa trên
+ sự truyền nguyên vẹn áp suất của chất lỏng
- sự bay hơi của chất lỏng
- lực đẩy Archimedes
- sự nở vì nhiệt
> Nhờ đó lực nhỏ tạo ra lực lớn.
? Trong máy ép thủy lực, S₂ = 10 · S₁. Tác dụng F₁ = 50 N thì F₂ bằng
+ 500 N
- 5 N
- 60 N
- 50 N
> F₂ = 50 · 10 = 500 (N).
? Áp suất khí quyển do đâu mà có?
+ Không khí có trọng lượng, ép lên mọi vật
- Mặt Trời chiếu sáng Trái Đất
- Gió thổi mạnh từ biển vào
- Nước biển bốc hơi
> Lớp không khí dày bao quanh Trái Đất.
? Càng lên cao, áp suất khí quyển
+ càng giảm
- càng tăng
- không đổi
- tăng rồi giảm
> Lớp không khí phía trên mỏng và loãng hơn.
? Áp suất khí quyển ở mực nước biển khoảng
+ 760 mmHg
- 76 mmHg
- 7 600 mmHg
- 100 mmHg
> Tương đương khoảng 101 300 Pa.
? Hiện tượng nào do áp suất khí quyển gây ra?
+ Hút nước bằng ống hút
- Nước chảy từ cao xuống thấp
- Đinh đóng ngập vào gỗ
- Quả bóng nảy lên
> Khi hút, áp suất trong ống giảm, áp suất khí quyển đẩy nước lên.
? Trong bình thông nhau chứa cùng một chất lỏng đứng yên, mực chất lỏng ở các nhánh
+ ngang nhau
- cao hơn ở nhánh to
- cao hơn ở nhánh nhỏ
- cao thấp tùy ý
> Ứng dụng: ống đo mực nước, vòi ấm trà.
? Vì sao vỏ tàu ngầm phải làm bằng thép dày?
+ Chịu áp suất rất lớn của nước ở độ sâu
- Để tàu nhẹ hơn
- Để tránh bị gỉ
- Để tàu chạy nhanh hơn
> Ở 300 m, áp suất nước khoảng 3 000 000 Pa.
? Giác mút cao su bám vào tường kính vì
+ áp suất khí quyển lớn hơn áp suất bên trong giác
- có lớp keo dính
- kính hút cao su
- áp suất bên trong lớn hơn bên ngoài
> Ấn giác làm không khí bị đẩy ra.
? Dụng cụ đo áp suất khí quyển là
+ áp kế (khí áp kế)
- lực kế
- nhiệt kế
- ẩm kế
> Thường có vạch chia mmHg hoặc hPa.
? Hai bình A, B cùng chứa nước, mực nước cao bằng nhau, đáy bình A rộng hơn. Áp suất nước lên đáy
+ bằng nhau
- ở A lớn hơn
- ở B lớn hơn
- không so sánh được
> Áp suất chỉ phụ thuộc d và h.
? Hai bình có cùng độ cao chất lỏng, bình 1 chứa nước, bình 2 chứa dầu (d = 8 000 N/m³). Áp suất lên đáy
+ bình 1 lớn hơn
- bình 2 lớn hơn
- bằng nhau
- đều bằng 0
> Trọng lượng riêng của nước lớn hơn.
? Khi uống sữa hộp bằng ống hút, hộp bị móp vào vì
+ áp suất trong hộp nhỏ hơn áp suất khí quyển
- áp suất trong hộp lớn hơn áp suất khí quyển
- sữa bị bay hơi
- hộp bị nóng lên
> Không khí bên ngoài ép vỏ hộp.
T Xét chai nước có ba lỗ.{{lo}}
+ Áp suất nước ở C lớn hơn ở A. | C sâu hơn.
+ Khi nước chảy bớt, các tia nước yếu dần. | Độ sâu giảm nên áp suất giảm.
- Vặn chặt nắp chai thì nước phun mạnh hơn. | Không khí không vào được, nước ngừng chảy.
- Thay nước bằng dầu thì áp suất ở các lỗ không đổi. | Dầu có trọng lượng riêng nhỏ hơn nên áp suất nhỏ hơn.
T Xét máy ép thủy lực.{{ep}}
+ Áp suất truyền nguyên vẹn từ pit tông nhỏ sang pit tông lớn. | Tính chất của chất lỏng trong bình kín.
+ F₂ lớn hơn F₁ vì S₂ lớn hơn S₁. | F₂ = F₁ · S₂ : S₁.
- Quãng đường đi của hai pit tông bằng nhau. | Pit tông lớn đi được quãng ngắn hơn.
- Có thể thay dầu bằng không khí mà hiệu quả như nhau. | Chất khí bị nén nên truyền lực kém.
T Xét áp suất khí quyển.
+ Lên đỉnh núi, gói bánh kín thường phồng lên. | Áp suất bên ngoài giảm.
- Áp suất khí quyển chỉ tác dụng từ trên xuống. | Tác dụng theo mọi phương.
+ Cơ thể không bị ép bẹp vì bên trong có áp suất cân bằng. | Áp suất máu, khí trong cơ thể cân bằng với bên ngoài.
- Trên Mặt Trăng áp suất khí quyển bằng ở Trái Đất. | Mặt Trăng hầu như không có khí quyển.
E Nêu đặc điểm áp suất chất lỏng và một ví dụ chứng tỏ.
> Chất lỏng gây áp suất theo mọi phương; càng sâu áp suất càng lớn; áp suất tác dụng vào chất lỏng được truyền đi theo mọi hướng.
> Ví dụ: lặn sâu thấy tức ngực, đau tai.
E Tính áp suất nước biển (d = 10 300 N/m³) ở độ sâu 20 m.
> p = 10 300 · 20 = 206 000 (Pa).
E Nêu ba hiện tượng chứng tỏ sự tồn tại của áp suất khí quyển.
> Úp cốc nước có bìa không rơi; giác mút bám tường; bẻ một đầu ống thuốc nước không chảy, bẻ hai đầu thì chảy.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Kích thủy lực nâng ô tô 1,5 tấn. Pit tông nhỏ có diện tích 5 cm², pit tông lớn 250 cm². Lực cần tác dụng là
+ 300 N
- 750 N
- 15 000 N
- 30 N
> 15 000 · 5 : 250 = 300 (N).
? Một thợ lặn ở độ sâu 15 m (d nước biển 10 300 N/m³). Áp lực của nước lên kính mặt nạ 0,015 m² là
+ 2 317,5 N
- 154 500 N
- 231,75 N
- 10 300 N
> p = 154 500 (Pa); F = 154 500 · 0,015 = 2 317,5 (N).
? Một bình cao 1 m đổ đầy nước, phía dưới là lớp thủy ngân dày 0,1 m, nước dày 0,9 m (d: 10 000 và 136 000 N/m³). Áp suất lên đáy là
+ 22 600 Pa
- 13 600 Pa
- 146 000 Pa
- 9 000 Pa
> 0,9 · 10 000 + 0,1 · 136 000 = 22 600 (Pa).
? Dùng nước thay thủy ngân làm khí áp kế thì cột nước ứng với 101 300 Pa cao khoảng
+ 10,13 m
- 0,76 m
- 1,013 m
- 101,3 m
> 101 300 : 10 000 = 10,13 (m).
? Lên cao mỗi 12 m, áp suất khí quyển giảm khoảng 1 mmHg (ở độ cao thấp). Chân tháp 760 mmHg, đỉnh tháp 750 mmHg. Tháp cao khoảng
+ 120 m
- 10 m
- 750 m
- 12 m
> Giảm 10 mmHg ứng với 10 · 12 = 120 (m).
? Áp lực của khí quyển (100 000 Pa) lên mặt bàn 1,2 m² là
+ 120 000 N
- 83 333 N
- 12 000 N
- 100 000 N
> Mặt bàn không bị sập vì áp suất tác dụng cả phía dưới mặt bàn.
? Bình nóng lạnh đặt trên cao, vòi tầng dưới chảy mạnh hơn vòi tầng trên vì
+ chênh lệch độ cao với mặt nước lớn hơn
- đường ống dưới ngắn hơn
- nước tầng dưới lạnh hơn
- áp suất khí quyển bằng 0
> p = d · h.
? Một ống chữ U chứa nước. Đổ thêm dầu (d = 8 000 N/m³) vào một nhánh, cột dầu cao 10 cm. Mực nước nhánh kia cao hơn mặt phân cách
+ 8 cm
- 10 cm
- 12,5 cm
- 2 cm
> 8 000 · 0,1 = 10 000 · h, h = 0,08 (m).
? Truyền dịch cho bệnh nhân, chai dịch phải treo cao hơn tay để
+ áp suất dịch lớn hơn áp suất máu trong tĩnh mạch
- dịch lạnh hơn
- không khí vào máu dễ hơn
- áp suất khí quyển tăng lên
> Nếu để thấp, máu có thể chảy ngược vào ống.
T Một thùng hình trụ cao 1,2 m chứa nước cao 0,8 m.
+ Áp suất nước lên đáy thùng là 8 000 Pa. | 10 000 · 0,8 = 8 000.
- Áp suất tại điểm cách đáy 0,3 m là 3 000 Pa. | Độ sâu 0,5 m nên là 5 000 Pa.
+ Đổ thêm nước cho đầy thì áp suất ở đáy tăng thêm 4 000 Pa. | Thêm 0,4 m nước.
- Thay thùng rộng gấp đôi, vẫn cao 0,8 m nước thì áp suất gấp đôi. | Áp suất không phụ thuộc diện tích đáy.
T Một người đau tai khi đi xe lên đèo cao.
+ Áp suất khí quyển bên ngoài giảm khi lên cao. | Không khí loãng dần.
+ Màng nhĩ bị đẩy ra phía ngoài. | Áp suất trong tai giữa lớn hơn bên ngoài.
+ Nuốt nước bọt hoặc ngáp giúp đỡ đau. | Vòi nhĩ mở, cân bằng áp suất hai bên màng nhĩ.
- Càng lên cao, nước sôi ở nhiệt độ càng cao. | Áp suất giảm nên nhiệt độ sôi giảm.
S Máy ép thủy lực có S₁ = 4 cm², S₂ = 200 cm². Muốn có lực nâng 10 000 N cần tác dụng lực bao nhiêu niutơn?
= 200 | N | 10000*4/200
> 10 000 · 4 : 200 = 200 (N).
S Áp suất nước ở đáy giếng là 65 000 Pa (d = 10 000 N/m³, không kể khí quyển). Độ sâu của nước là bao nhiêu mét?
= 6,5 | m | 65000/10000
> h = 65 000 : 10 000 = 6,5 (m).
E Một tàu ngầm ở độ sâu 180 m trong nước biển (d = 10 300 N/m³). a) Tính áp suất nước lên vỏ tàu. b) Tàu nổi lên đến khi áp suất còn 1 030 000 Pa, tính độ sâu lúc này và quãng đường tàu đã nổi lên.
> a) p = 10 300 · 180 = 1 854 000 (Pa).
> b) h = 1 030 000 : 10 300 = 100 (m). Tàu đã nổi lên 180 − 100 = 80 (m).
E Giải thích hoạt động của phanh dầu ô tô và vì sao có bọt khí trong ống dầu thì phanh kém hiệu quả.
> Đạp phanh tác dụng lực lên pit tông nhỏ, tạo áp suất trong dầu. Áp suất truyền nguyên vẹn đến các pit tông lớn hơn ở bánh xe, ép má phanh vào đĩa phanh với lực lớn.
> Bọt khí bị nén lại nên áp suất truyền đi chậm và yếu, phanh không ăn. Cần xả hết khí khi bảo dưỡng.
E Cho quả trứng luộc bóc vỏ, một chai thủy tinh miệng nhỏ hơn trứng một chút và nước nóng. Làm thế nào để trứng tự chui vào chai? Giải thích.
> Tráng chai bằng nước nóng rồi đổ đi, đặt ngay trứng lên miệng chai, để nguội.
> Không khí và hơi nước trong chai nguội đi, áp suất giảm thấp hơn áp suất khí quyển. Không khí bên ngoài đẩy trứng chui vào. Cẩn thận tránh bỏng và dùng chai chịu nhiệt.
""", hinh=dict(lo=_lo(), ep=_ep()))
