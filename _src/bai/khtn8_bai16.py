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
IC 🔧 | Truyền áp suất | Chất lỏng truyền áp suất nguyên vẹn theo mọi hướng
IC 🌬️ | Áp suất khí quyển | Lớp không khí bao quanh Trái Đất
PHAN I. Hình thành kiến thức
@ cl | Hoạt động 1. Áp suất trong lòng chất lỏng
de: Chai nước có ba lỗ A, B, C ở ba độ cao khác nhau.{{lo}}
a) Nước phun ra ngang từ các lỗ ở thành chai chứng tỏ chất lỏng gây áp suất lên [[cả thành bình và đáy|chỉ đáy bình]].
b) Tia nước phun mạnh nhất ở lỗ [[C|A|B]] vì ở đó độ sâu [[lớn nhất|nhỏ nhất]].
c) Chất lỏng gây áp suất theo [[mọi phương|một phương thẳng đứng]] lên đáy bình, thành bình và các vật trong lòng nó.
d) Càng xuống sâu, áp suất chất lỏng càng [[lớn|nhỏ]].
@ ct | Hoạt động 2. Chất lỏng truyền áp suất
de: Hai xilanh nối với nhau, chứa đầy nước, có pit tông 1 và pit tông 2. Diện tích pit tông 2 gấp đôi pit tông 1. Lúc đầu hai pit tông cân bằng.
a) Đặt thêm quả nặng lên pit tông 1 thì pit tông 2 [[bị đẩy lên|bị hút xuống|đứng yên]], chứng tỏ áp suất đã được chất lỏng [[truyền đi|giữ lại tại chỗ]].
b) Đặt 2 quả nặng lên pit tông 1, muốn hai pit tông trở lại vị trí cân bằng phải đặt lên pit tông 2 [[4|2|1]] quả nặng như vậy.
c) Diện tích gấp đôi thì lực gấp [[2|4|1]] lần, vì vậy áp suất tác dụng lên chất lỏng ở hai bên [[bằng nhau|khác nhau]].
ghi: Ghi nhớ: áp suất tác dụng vào chất lỏng sẽ được chất lỏng truyền đi nguyên vẹn theo mọi hướng.
@ tt | Hoạt động 3. Ứng dụng: máy thủy lực
de: Máy thủy lực dùng sự truyền áp suất của chất lỏng để nâng, ép vật nặng:{{ep}}
a) Áp suất ở pit tông nhỏ và pit tông lớn [[bằng nhau|khác nhau]] nên F₁ : S₁ = F₂ : S₂.
b) S₂ gấp 20 lần S₁ thì F₂ gấp [[20|400|10]] lần F₁.
c) Với F₁ = 100 N thì F₂ = [[2 000|5|120]] N.
d) Ứng dụng: [[phanh dầu, kích thủy lực|đòn bẩy, ròng rọc|nhiệt kế, ẩm kế]].
@ kq | Hoạt động 4. Áp suất khí quyển
de: Úp tờ bìa lên miệng cốc đầy nước, giữ bìa rồi lật ngược cốc, buông tay.
a) Nước không chảy ra vì [[áp suất khí quyển đẩy tờ bìa lên|tờ bìa dính keo|nước không có trọng lượng]].
b) Áp suất khí quyển tác dụng theo [[mọi phương|chỉ phương thẳng đứng]].
c) Nhúng ống thủy tinh ngập trong nước, bịt kín đầu trên rồi nhấc lên, nước [[không chảy ra|chảy hết ra]] khỏi ống. Bỏ tay bịt đầu trên thì nước [[chảy ra|vẫn đứng yên]].
d) Trái Đất được bao bọc bởi lớp không khí dày, mọi vật trên Trái Đất đều chịu tác dụng của [[áp suất khí quyển|lực ma sát|lực đẩy của nước]].
@ ud | Hoạt động 5. Ứng dụng
de: Ghép hiện tượng với nguyên nhân chính.
= Giác mút bám chặt vào kính => Áp suất khí quyển
= Bình xịt phun tia khi bóp cò nén khí => Áp suất không khí bị nén
= Tàu đệm khí nâng lên khỏi mặt nước, mặt đường => Áp suất không khí bị nén
= Thợ lặn phải mặc áo lặn chịu áp => Áp suất chất lỏng lớn
= Hút sữa bằng ống hút => Áp suất khí quyển
= Tai nghe tiếng động khi máy bay lên xuống => Áp suất thay đổi đột ngột
PHAN II. Luyện tập
@ b1 | Bài 1. Kích thủy lực
de: Một kích thủy lực có diện tích pit tông nhỏ 10 cm², pit tông lớn 300 cm².
a) S₂ gấp S₁ số lần là 300 : 10 = [[30|290|3]] lần.
b) Muốn nâng vật nặng 9 000 N đặt trên pit tông lớn, cần ấn pit tông nhỏ một lực 9 000 : 30 = [[300|30|270 000]] N.
c) Nếu chỉ ấn lực 200 N thì nâng được vật nặng tối đa [[6 000|230|600]] N.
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
? Một bình có các lỗ A, B, C ở thành và đáy được bịt bằng màng cao su mỏng. Đổ nước vào bình, các màng cao su
+ đều bị phồng ra ngoài
- chỉ màng ở đáy bị phồng ra
- đều bị lõm vào trong
- không thay đổi hình dạng
> Chất lỏng gây áp suất lên cả đáy và thành bình.
? Nhúng một vật sâu dần trong nước, áp suất của nước tác dụng lên vật
+ tăng dần
- giảm dần
- không đổi
- bằng 0
> Càng xuống sâu, áp suất chất lỏng càng lớn.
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
? Đục một lỗ nhỏ trên nắp bình nước khoáng lớn để
+ không khí vào bình, nước chảy ra dễ hơn
- nước bay hơi nhanh hơn
- bình nhẹ hơn khi khiêng
- nước trong bình sạch hơn
> Áp suất khí quyển tác dụng lên mặt nước trong bình giúp nước chảy ra.
? Hiện tượng nào do áp suất khí quyển gây ra?
+ Hút nước bằng ống hút
- Nước chảy từ cao xuống thấp
- Đinh đóng ngập vào gỗ
- Quả bóng nảy lên
> Khi hút, áp suất trong ống giảm, áp suất khí quyển đẩy nước lên.
? Phanh dầu của ô tô hoạt động dựa vào
+ sự truyền áp suất nguyên vẹn của chất lỏng
- áp suất khí quyển đẩy dầu đi
- lực đẩy của dầu lên bánh xe
- sự bay hơi của dầu khi nóng
> Áp suất từ bàn đạp truyền qua dầu tới các bánh xe.
? Vì sao vỏ tàu ngầm phải làm bằng thép dày?
+ Chịu áp suất rất lớn của nước ở độ sâu
- Để tàu nhẹ hơn
- Để tránh bị gỉ
- Để tàu chạy nhanh hơn
> Càng xuống sâu, áp suất của nước càng lớn.
? Giác mút cao su bám vào tường kính vì
+ áp suất khí quyển lớn hơn áp suất bên trong giác
- có lớp keo dính
- kính hút cao su
- áp suất bên trong lớn hơn bên ngoài
> Ấn giác làm không khí bị đẩy ra.
? Khi máy bay cất cánh hoặc hạ cánh, ta thường nghe tiếng động trong tai vì
+ áp suất không khí thay đổi đột ngột, vòi tai chưa kịp cân bằng
- tiếng động cơ máy bay làm rách màng nhĩ
- không khí trong tai bị đông đặc lại
- nước trong tai bị sôi lên
> Vòi tai giúp cân bằng áp suất hai bên màng nhĩ. Nuốt nước bọt, ngáp giúp vòi tai mở ra.
? Nhúng quả bóng cao su nhỏ bơm hơi vào nước, xuống càng sâu quả bóng càng bị ép nhỏ lại đều từ mọi phía. Điều này chứng tỏ
+ nước gây áp suất theo mọi phương và tăng theo độ sâu
- nước chỉ gây áp suất từ trên xuống dưới
- áp suất của nước giảm theo độ sâu
- nước không gây áp suất lên bóng
> Bóng bị ép từ mọi phía và bị ép mạnh hơn khi xuống sâu.
? Tàu đệm khí di chuyển được trên mặt nước, bùn lầy nhờ
+ quạt thổi khí nén xuống dưới tạo lớp đệm khí nâng tàu
- bánh xe rất lớn lăn trên mặt nước
- áp suất khí quyển hút tàu lên cao
- thân tàu chứa đầy nước
> Áp suất của lớp khí dưới tàu lớn hơn áp suất khí quyển nên nâng được tàu.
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
- Nước chỉ gây áp suất lên đáy chai. | Nước phun ra ở thành chai nên nước gây áp suất cả lên thành.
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
E Máy thủy lực có diện tích pit tông lớn gấp 25 lần pit tông nhỏ. Tác dụng lên pit tông nhỏ lực 120 N. a) So sánh áp suất ở hai pit tông. b) Tính lực ở pit tông lớn.
> a) Áp suất được chất lỏng truyền đi nguyên vẹn nên ở hai pit tông bằng nhau.
> b) Diện tích lớn gấp 25 lần nên lực lớn gấp 25 lần: F₂ = 120 · 25 = 3 000 (N).
E Nêu ba hiện tượng chứng tỏ sự tồn tại của áp suất khí quyển.
> Úp cốc nước có bìa không rơi; giác mút bám tường; bẻ một đầu ống thuốc nước không chảy, bẻ hai đầu thì chảy.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Kích thủy lực nâng ô tô 1,5 tấn. Pit tông nhỏ có diện tích 5 cm², pit tông lớn 250 cm². Lực cần tác dụng là
+ 300 N
- 750 N
- 15 000 N
- 30 N
> 15 000 · 5 : 250 = 300 (N).
? Máy ép dùng nước có pit tông nhỏ 20 cm², pit tông lớn 500 cm². Tác dụng lực 80 N lên pit tông nhỏ thì pit tông lớn ép với lực
+ 2 000 N
- 3,2 N
- 1 600 N
- 40 000 N
> 80 · 500 : 20 = 2 000 (N).
? Hai pit tông có S₂ = 2 · S₁ đang cân bằng. Đặt lên pit tông 2 sáu quả nặng giống nhau. Cần đặt lên pit tông 1 bao nhiêu quả như vậy để cân bằng?
+ 3 quả
- 6 quả
- 12 quả
- 2 quả
> Áp suất hai bên bằng nhau nên lực ở pit tông 1 bằng một nửa: 6 : 2 = 3.
? Trải tấm nylon mỏng kín miệng cốc thủy tinh rỗng rồi dùng bơm hút bớt không khí trong cốc ra. Tấm nylon sẽ
+ bị lõm vào trong cốc
- bị phồng lên trên
- vẫn phẳng như cũ
- bay ra khỏi cốc
> Áp suất trong cốc giảm, áp suất khí quyển ở ngoài lớn hơn, đẩy tấm nylon vào.
? Giác mút diện tích 20 cm² = 0,002 m² dán trên kính, áp suất không khí bên ngoài lớn hơn bên trong 60 000 Pa. Lực ép giác vào kính là
+ 120 N
- 1 200 N
- 30 N
- 60 000 N
> F = p · S = 60 000 · 0,002 = 120 (N).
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
> Nước ở vòi dưới sâu hơn so với mặt nước trong bình nên áp suất lớn hơn.
? Hai lỗ thủng giống nhau ở vỏ một con thuyền, lỗ 1 cách mặt nước 20 cm, lỗ 2 cách mặt nước 60 cm. Nước phun vào
+ mạnh hơn ở lỗ 2
- mạnh hơn ở lỗ 1
- mạnh như nhau ở hai lỗ
- chỉ ở lỗ 1, không có ở lỗ 2
> Lỗ 2 sâu hơn nên áp suất của nước lớn hơn.
? Truyền dịch cho bệnh nhân, chai dịch phải treo cao hơn tay để
+ áp suất dịch lớn hơn áp suất máu trong tĩnh mạch
- dịch lạnh hơn
- không khí vào máu dễ hơn
- áp suất khí quyển tăng lên
> Nếu để thấp, máu có thể chảy ngược vào ống.
T Một kích thủy lực có S₁ = 8 cm², S₂ = 160 cm².
+ Lực ở pit tông lớn gấp 20 lần lực ở pit tông nhỏ. | 160 : 8 = 20.
- Áp suất ở pit tông lớn gấp 20 lần ở pit tông nhỏ. | Áp suất ở hai pit tông bằng nhau.
+ Muốn nâng vật nặng 5 000 N cần lực ít nhất 250 N. | 5 000 : 20 = 250.
- Thay pit tông nhỏ bằng pit tông 16 cm² thì nâng vật nhẹ nhàng hơn. | Tỉ số diện tích chỉ còn 10 nên cần lực lớn hơn.
T Một người đau tai khi đi xe lên đèo cao.
+ Áp suất khí quyển bên ngoài giảm khi lên cao. | Không khí loãng dần.
+ Màng nhĩ bị đẩy ra phía ngoài. | Áp suất trong tai giữa lớn hơn bên ngoài.
+ Nuốt nước bọt hoặc ngáp giúp đỡ đau. | Vòi nhĩ mở, cân bằng áp suất hai bên màng nhĩ.
- Chỉ tai bị tác dụng, các bộ phận khác không chịu áp suất khí quyển. | Áp suất khí quyển tác dụng lên toàn bộ cơ thể theo mọi phương.
S Máy ép thủy lực có S₁ = 4 cm², S₂ = 200 cm². Muốn có lực nâng 10 000 N cần tác dụng lực bao nhiêu niutơn?
= 200 | N | 10000*4/200
> 10 000 · 4 : 200 = 200 (N).
S Máy thủy lực có S₂ = 30 · S₁. Muốn pit tông lớn nâng được ô tô nặng 12 000 N thì lực tác dụng lên pit tông nhỏ là bao nhiêu niutơn?
= 400 | N | 12000/30
> 12 000 : 30 = 400 (N).
E Dùng chai nhựa, đinh và nước, hãy thiết kế thí nghiệm chứng tỏ: a) chất lỏng gây áp suất lên thành bình; b) áp suất chất lỏng tăng theo độ sâu.
> a) Đục một lỗ nhỏ ở thành chai, đổ đầy nước, mở nắp: nước phun ra ngang qua lỗ, chứng tỏ nước ép lên thành chai.
> b) Đục ba lỗ giống nhau ở ba độ cao khác nhau, đổ đầy nước, mở nắp và quan sát cùng lúc: lỗ càng thấp (càng sâu) nước phun ra càng mạnh, chứng tỏ áp suất càng lớn.
> Lưu ý: các lỗ phải to bằng nhau, đặt chai trong khay hứng nước, cẩn thận khi dùng đinh.
E Giải thích hoạt động của phanh dầu ô tô và vì sao có bọt khí trong ống dầu thì phanh kém hiệu quả.
> Đạp phanh tác dụng lực lên pit tông nhỏ, tạo áp suất trong dầu. Áp suất truyền nguyên vẹn đến các pit tông lớn hơn ở bánh xe, ép má phanh vào đĩa phanh với lực lớn.
> Bọt khí bị nén lại nên áp suất truyền đi chậm và yếu, phanh không ăn. Cần xả hết khí khi bảo dưỡng.
E Cho quả trứng luộc bóc vỏ, một chai thủy tinh miệng nhỏ hơn trứng một chút và nước nóng. Làm thế nào để trứng tự chui vào chai? Giải thích.
> Tráng chai bằng nước nóng rồi đổ đi, đặt ngay trứng lên miệng chai, để nguội.
> Không khí và hơi nước trong chai nguội đi, áp suất giảm thấp hơn áp suất khí quyển. Không khí bên ngoài đẩy trứng chui vào. Cẩn thận tránh bỏng và dùng chai chịu nhiệt.
""", hinh=dict(lo=_lo(), ep=_ep()))
