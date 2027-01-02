# KHTN 8 (KNTT) - Bai 26
from khtn8_lib import *
import random
def coc(ds, w=150):
    """Cac coc nuoc: [(nhan, do dai mui ten chuyen dong, so phan tu, mau nuoc)]."""
    r = random.Random(5); g = ""
    import math
    for i, (t, L, n, m) in enumerate(ds):
        x0 = 20 + 170 * i; h = 22 * (n // 4) + 12
        g += f'<rect x="{x0}" y="{150-h}" width="130" height="{h}" fill="{m}"/>' + duong(f"M{x0} 30V150H{x0+130}V30", w=3)
        for k in range(n):
            x, y = x0 + 18 + 31 * (k % 4), 150 - 14 - 22 * (k // 4); a = r.random() * 6.28
            g += tron(x, y, 4, "#1d4ed8", "#1d4ed8") + ten(x, y, round(x + L * math.cos(a), 1), round(y + L * math.sin(a), 1), "#dc2626", 1.5, 5)
        g += chu(x0 + 65, 172, t, s=13)
    return svg(170 * len(ds) + 10, 182, g)
META, KEY, PHIEU, BAI_TAP = doc(26, r"""
TEN Năng lượng nhiệt và nội năng | 🌡️
IC 🔵 | Chuyển động của phân tử, nguyên tử | Nhiệt độ càng cao, chuyển động càng nhanh
IC 🔥 | Năng lượng nhiệt | Năng lượng vật có nhờ chuyển động của phân tử
IC 📦 | Nội năng | Tổng động năng và thế năng của các phân tử
PHAN I. Hình thành kiến thức
@ pt | Hoạt động 1. Phân tử, nguyên tử
de: Nhỏ một giọt mực vào cốc nước và để yên. Sau một thời gian, cả cốc nước có màu mực dù không ai khuấy.
a) Mực lan ra được vì các phân tử nước và mực [[chuyển động không ngừng|đứng yên|nở to ra]].
b) Nếu dùng nước nóng, mực lan ra [[nhanh hơn|chậm hơn|như cũ]].
c) Vậy nhiệt độ của vật càng cao thì các phân tử, nguyên tử chuyển động càng [[nhanh|chậm]].
d) Giữa các phân tử, nguyên tử có [[khoảng cách|lớp vỏ cứng]] và có lực [[hút và đẩy|chỉ hút|chỉ đẩy]].
@ nl | Hoạt động 2. Năng lượng nhiệt
de: Xoa hai bàn tay vào nhau khoảng một phút, em thấy tay nóng lên.
a) Khi xoa tay, [[cơ năng|hóa năng của thức ăn|quang năng]] đã chuyển hóa thành năng lượng nhiệt.
b) Năng lượng nhiệt của một vật là năng lượng vật có được nhờ [[chuyển động nhiệt của các phân tử, nguyên tử|độ cao của vật so với mặt đất|màu sắc của vật]].
c) Mọi vật đều có năng lượng nhiệt vì phân tử, nguyên tử của mọi vật [[luôn chuyển động|có lúc đứng yên]].
d) Đơn vị đo năng lượng nhiệt là [[jun (J)|vôn (V)|độ (°C)]].
@ nn | Hoạt động 3. Nội năng
de: Hai cốc đựng lượng nước như nhau ở nhiệt độ khác nhau. Mũi tên đỏ càng dài thì phân tử chuyển động càng nhanh.{{c2}}
a) Nước ở cốc [[B|A]] nóng hơn vì phân tử chuyển động [[nhanh hơn|chậm hơn]].
b) Phân tử chuyển động nên có [[động năng|thế năng trọng trường|hóa năng]].
c) Các phân tử tương tác (hút, đẩy) với nhau nên có [[thế năng|quang năng|điện năng]].
d) Tổng động năng và thế năng của các phân tử tạo nên vật gọi là [[nội năng|cơ năng|nhiệt độ]] của vật.
e) Nội năng của nước ở cốc B [[lớn hơn|nhỏ hơn|bằng]] cốc A.
ghi: Ghi nhớ: khi vật được làm nóng, các phân tử chuyển động nhanh hơn và nội năng của vật tăng.
@ dn | Hoạt động 4. Đun nước
de: Đun hai cốc nước giống nhau, cùng nhiệt độ ban đầu, bằng hai đèn cồn giống nhau. Cốc 1 đun 2 phút, cốc 2 đun 5 phút (chưa sôi).
a) Nhiệt độ của nước ở cốc 2 [[cao hơn|thấp hơn]] cốc 1.
b) Cốc [[2|1]] nhận được nhiều năng lượng nhiệt hơn.
c) Nội năng của nước ở cốc 2 tăng [[nhiều hơn|ít hơn]] cốc 1.
PHAN II. Luyện tập
@ b1 | Bài 1. Nội năng tăng hay giảm?
de: Trong mỗi trường hợp, nội năng của vật được nhắc tới tăng hay giảm?
= Nước trong ấm đang đun => Tăng
= Chai nước vừa bỏ vào tủ lạnh => Giảm
= Lưỡi cưa khi đang cưa gỗ => Tăng
= Thanh sắt nung đỏ nhúng vào nước lạnh (xét thanh sắt) => Giảm
= Chậu nước lạnh được nhúng thanh sắt nóng (xét nước) => Tăng
= Ly chè nóng để nguội trên bàn => Giảm
@ b2 | Bài 2. Năng lượng chuyển hóa thế nào?
de: Ghép mỗi hoạt động với sự chuyển hóa năng lượng.
= Đốt gas để nấu ăn => Hóa năng thành năng lượng nhiệt
= Bàn là đang cắm điện => Điện năng thành năng lượng nhiệt
= Má phanh xe cọ vào vành xe => Cơ năng thành năng lượng nhiệt
= Hơi nước làm quay tuabin => Năng lượng nhiệt thành cơ năng
= Phơi nước dưới nắng => Quang năng thành năng lượng nhiệt
@ b3 | Bài 3. Nhiệt độ và nội năng
de: Một ấm nước 2 lít ở 60 °C được rót đầy vào một cốc 200 ml.
a) Nhiệt độ của nước trong cốc [[bằng|lớn hơn|nhỏ hơn]] nhiệt độ của nước trong ấm ngay sau khi rót (bỏ qua sự nguội đi).
b) Số phân tử nước trong cốc [[ít hơn|nhiều hơn|bằng]] số phân tử nước còn trong ấm.
c) Vì vậy nội năng của nước trong cốc [[nhỏ hơn|lớn hơn|bằng]] nội năng của nước trong ấm.
ghi: Lưu ý: nhiệt độ bằng nhau chưa chắc nội năng bằng nhau. Nội năng còn phụ thuộc lượng chất của vật.
@ b4 | Bài 4. Vì sao đường tan nhanh?
de: Vì sao đường tan trong nước nóng nhanh hơn trong nước lạnh? Giải thích bằng chuyển động của phân tử.
mau: Ở nhiệt độ cao, các phân tử nước và phân tử đường chuyển động nhanh hơn. Phân tử nước va chạm vào hạt đường nhiều hơn, phân tử đường tách ra và xen vào khoảng cách giữa các phân tử nước nhanh hơn. Vì vậy đường tan nhanh hơn.
PHAN III. Vận dụng
@ vd | Bài 5. Hai cách làm nóng
de: Em có một miếng kim loại nhỏ. Hãy nêu hai cách khác nhau làm tăng nội năng của miếng kim loại và cho biết năng lượng chuyển sang miếng kim loại từ đâu.
mau: Cách 1: thả miếng kim loại vào nước nóng. Năng lượng nhiệt truyền từ nước nóng sang miếng kim loại.
mau: Cách 2: cọ xát miếng kim loại lên mặt bàn (hoặc dùng búa đập nhiều lần). Cơ năng chuyển hóa thành năng lượng nhiệt của miếng kim loại.
mau: Ở cả hai cách, nhiệt độ tăng, các nguyên tử chuyển động nhanh hơn nên nội năng tăng.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Các phân tử, nguyên tử cấu tạo nên vật
+ chuyển động không ngừng
- luôn đứng yên
- chỉ chuyển động khi vật bị nung nóng
- chỉ chuyển động khi vật chuyển động
> Phân tử, nguyên tử chuyển động không ngừng dù vật đang đứng yên.
? Khi nhiệt độ của vật tăng thì các phân tử cấu tạo nên vật
+ chuyển động nhanh hơn
- chuyển động chậm hơn
- có khối lượng lớn hơn
- tăng về số lượng
> Nhiệt độ càng cao, phân tử chuyển động càng nhanh. Khối lượng và số phân tử không đổi.
? Nội năng của một vật là
+ tổng động năng và thế năng của các phân tử tạo nên vật
- động năng của vật khi vật chuyển động
- thế năng của vật khi ở trên cao
- nhiệt độ của vật
> Nội năng là tổng động năng và thế năng của các phân tử, nguyên tử tạo nên vật.
? Năng lượng nhiệt của một vật có được là nhờ
+ chuyển động nhiệt của các phân tử, nguyên tử
- vật chuyển động trên đường
- vật được đặt ở trên cao
- vật có màu sẫm
> Phân tử, nguyên tử của mọi vật đều chuyển động nên mọi vật đều có năng lượng nhiệt.
? Đơn vị của nội năng và năng lượng nhiệt là
+ jun (J)
- độ C (°C)
- niutơn (N)
- kilôgam (kg)
> Nội năng, năng lượng nhiệt là các dạng năng lượng nên có đơn vị jun.
? Khi một vật được làm nóng, nội năng của vật
+ tăng
- giảm
- không đổi
- bằng 0
> Các phân tử chuyển động nhanh hơn, động năng của chúng tăng nên nội năng tăng.
? Hiện tượng nào chứng tỏ các phân tử chuyển động không ngừng?
+ Mùi nước hoa lan khắp phòng
- Lá cây rơi xuống đất
- Viên bi lăn trên sàn
- Nước chảy từ cao xuống thấp
> Các phân tử nước hoa chuyển động, xen lẫn vào không khí nên lan khắp phòng. Ba hiện tượng còn lại là chuyển động của cả vật.
? Nhỏ mực vào nước nóng và nước lạnh thì mực lan
+ nhanh hơn trong nước nóng
- nhanh hơn trong nước lạnh
- như nhau ở hai cốc
- chỉ lan trong nước lạnh
> Nước nóng có phân tử chuyển động nhanh hơn.
? Xoa hai tay vào nhau thấy tay nóng lên. Năng lượng đã chuyển hóa từ
+ cơ năng sang năng lượng nhiệt
- năng lượng nhiệt sang cơ năng
- điện năng sang năng lượng nhiệt
- quang năng sang cơ năng
> Tay chuyển động cọ xát vào nhau, cơ năng chuyển thành năng lượng nhiệt.
? Trường hợp nào nội năng của vật giảm?
+ Cốc trà nóng để nguội dần
- Đun nóng nồi canh
- Dùng búa đập miếng chì
- Cọ xát đồng xu lên mặt bàn
> Cốc trà truyền năng lượng ra xung quanh nên nhiệt độ và nội năng giảm.
? Giữa các phân tử, nguyên tử tạo nên vật
+ có khoảng cách
- không có khoảng cách
- có một lớp keo dính
- chỉ có lực đẩy
> Nhờ có khoảng cách mà phân tử chất này xen vào được giữa các phân tử chất kia. Giữa chúng có cả lực hút và lực đẩy.
? Động năng của phân tử phụ thuộc vào
+ tốc độ chuyển động của phân tử
- độ cao của vật so với mặt đất
- màu sắc của vật
- hình dạng của vật
> Phân tử chuyển động càng nhanh, động năng của nó càng lớn.
? Thế năng của các phân tử có được là do
+ các phân tử tương tác với nhau
- các phân tử chuyển động
- vật được nâng lên cao
- vật bị nung nóng chảy
> Lực hút và lực đẩy giữa các phân tử tạo ra thế năng tương tác, phụ thuộc khoảng cách giữa chúng.
? Vật nào sau đây có năng lượng nhiệt?
+ Cả cục nước đá, cốc nước và hơi nước
- Chỉ hơi nước
- Chỉ cốc nước nóng
- Không vật nào
> Mọi vật đều có năng lượng nhiệt, kể cả vật lạnh, vì phân tử của chúng luôn chuyển động.
? Hai cốc đựng cùng một lượng nước, cốc X ở 30 °C, cốc Y ở 70 °C. So sánh nội năng của nước.
+ Cốc Y lớn hơn
- Cốc X lớn hơn
- Bằng nhau
- Không so sánh được
> Cùng lượng nước, nhiệt độ cao hơn thì phân tử chuyển động nhanh hơn, nội năng lớn hơn.
? Trong động cơ hơi nước, hơi nước nóng đẩy pít-tông chuyển động. Đó là sự chuyển hóa từ
+ năng lượng nhiệt sang cơ năng
- cơ năng sang năng lượng nhiệt
- hóa năng sang quang năng
- điện năng sang cơ năng
> Hơi nước nóng giảm năng lượng nhiệt, pít-tông nhận được cơ năng.
T Xét các cốc nước trong hình. Hai cốc chứa lượng nước bằng nhau, mũi tên càng dài thì phân tử chuyển động càng nhanh.{{c2}}
+ Nhiệt độ của nước ở cốc B cao hơn cốc A. | Phân tử ở cốc B chuyển động nhanh hơn.
+ Nội năng của nước ở cốc B lớn hơn cốc A. | Cùng lượng nước, động năng phân tử ở cốc B lớn hơn.
- Phân tử nước ở cốc A đứng yên. | Phân tử nước ở cốc A vẫn chuyển động, chỉ chậm hơn.
- Đun nóng cốc A thì số phân tử nước tăng lên. | Đun nóng làm phân tử chuyển động nhanh hơn, không tạo thêm phân tử nước.
T Xét năng lượng nhiệt và nội năng.
+ Nước đá ở 0 °C vẫn có năng lượng nhiệt. | Phân tử trong nước đá vẫn dao động không ngừng.
- Vật đứng yên thì nội năng bằng 0. | Nội năng do chuyển động và tương tác của các phân tử, không phụ thuộc việc cả vật có chuyển động hay không.
+ Có thể làm tăng nội năng của vật bằng cách cọ xát. | Cơ năng chuyển hóa thành năng lượng nhiệt.
- Vật lạnh đi thì phân tử chuyển động nhanh hơn. | Vật lạnh đi thì phân tử chuyển động chậm lại.
T Xét hiện tượng mở lọ dầu gió ở góc lớp.
+ Sau một lúc, bạn ngồi cuối lớp ngửi thấy mùi dầu. | Phân tử dầu chuyển động lan trong không khí.
+ Trời nóng thì mùi lan nhanh hơn. | Nhiệt độ cao, phân tử chuyển động nhanh hơn.
- Phân tử dầu đi thẳng một mạch tới cuối lớp. | Phân tử dầu va chạm với phân tử không khí, đường đi gấp khúc nên cần thời gian.
- Hiện tượng chỉ xảy ra khi có gió. | Không có gió thì mùi vẫn lan, chỉ chậm hơn.
E Nêu hai tính chất của phân tử, nguyên tử và một hiện tượng chứng tỏ mỗi tính chất.
> Phân tử, nguyên tử chuyển động không ngừng: mực tự lan ra trong cốc nước để yên.
> Giữa các phân tử, nguyên tử có khoảng cách: trộn rượu với nước, thể tích hỗn hợp nhỏ hơn tổng hai thể tích ban đầu.
> Có thể nêu: nhiệt độ càng cao, chuyển động càng nhanh (đường tan nhanh trong nước nóng).
E Nội năng của vật là gì? Khi vật nguội đi thì nội năng thay đổi thế nào? Vì sao?
> Nội năng của vật là tổng động năng và thế năng của các phân tử, nguyên tử tạo nên vật.
> Khi vật nguội đi, phân tử chuyển động chậm lại, động năng của chúng giảm nên nội năng giảm.
E Lấy hai ví dụ trong nhà em: một ví dụ năng lượng khác chuyển thành năng lượng nhiệt, một ví dụ năng lượng nhiệt chuyển thành năng lượng khác.
> Ví dụ 1: ấm điện đun nước, điện năng chuyển thành năng lượng nhiệt.
> Ví dụ 2: nước sôi làm nắp ấm bật lên, năng lượng nhiệt của hơi nước chuyển thành cơ năng của nắp ấm.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Nung nóng một quả cầu kim loại đặt trong bình kín chứa không khí rồi chờ một lúc. Nội năng của không khí trong bình
+ tăng vì không khí nhận năng lượng từ quả cầu
- giảm vì quả cầu lấy năng lượng của không khí
- không đổi vì bình kín
- bằng 0 vì không khí không có phân tử
> Quả cầu nóng truyền năng lượng cho không khí, phân tử không khí chuyển động nhanh hơn.
? Rót 50 g nước ở 80 °C từ một phích nước 2 kg cũng ở 80 °C. So với nước còn trong phích, nước vừa rót có
+ nhiệt độ bằng nhau, nội năng nhỏ hơn
- nhiệt độ nhỏ hơn, nội năng bằng nhau
- nhiệt độ và nội năng đều bằng nhau
- nhiệt độ bằng nhau, nội năng lớn hơn
> Cùng nhiệt độ nhưng nước vừa rót có ít phân tử hơn nên nội năng nhỏ hơn.
? Trộn 50 ml rượu với 50 ml nước, thu được khoảng 96 ml hỗn hợp. Nguyên nhân là
+ phân tử nước và rượu xen vào khoảng cách giữa nhau
- một phần rượu đã bị phân hủy
- phân tử nước và rượu co nhỏ lại
- khối lượng của hỗn hợp giảm đi
> Giữa các phân tử có khoảng cách nên chúng xen kẽ vào nhau, thể tích giảm. Khối lượng vẫn bằng tổng khối lượng ban đầu.
? Trong không khí ở nhiệt độ phòng, phân tử chuyển động với tốc độ hàng trăm mét mỗi giây, nhưng mùi nước hoa cần vài phút mới lan tới cuối phòng. Vì sao?
+ Phân tử nước hoa va chạm liên tục với phân tử không khí
- Phân tử nước hoa nặng nên rơi xuống đất
- Phân tử nước hoa chỉ chuyển động khi có gió
- Mũi người phản ứng rất chậm với mùi
> Do va chạm, đường đi của phân tử là đường gấp khúc rất phức tạp nên lan ra chậm.
? Ruột bánh xe đạp bơm căng, vặn chặt van, để vài ngày vẫn bị xẹp dần. Giải thích hợp lí là
+ phân tử khí thoát qua khoảng cách giữa các phân tử cao su
- phân tử khí tự biến mất
- cao su hút hết không khí
- không khí trong ruột hóa lỏng
> Giữa các phân tử cao su có khoảng cách, phân tử khí chuyển động không ngừng nên thoát ra ngoài.
? Khoan một lỗ vào tấm thép, mũi khoan và tấm thép nóng lên. Nhận xét nào đúng?
+ Cơ năng của mũi khoan chuyển một phần thành năng lượng nhiệt
- Nội năng của tấm thép giảm
- Năng lượng nhiệt tự sinh ra từ không khí
- Tấm thép nóng lên nhưng nội năng không đổi
> Mũi khoan cọ xát với thép, cơ năng chuyển thành năng lượng nhiệt làm nội năng của cả hai tăng.
? Đun hai cốc nước cùng nhiệt độ ban đầu trên hai đèn cồn giống nhau trong 3 phút. Cốc I chứa 100 g, cốc II chứa 200 g nước. Kết quả là
+ nước ở cốc I nóng hơn
- nước ở cốc II nóng hơn
- hai cốc nóng như nhau
- nước ở cốc I không nóng lên
> Hai cốc nhận năng lượng gần như nhau. Cốc I có ít nước hơn nên nhiệt độ tăng nhiều hơn.
? Khi nước đá ở 0 °C tan thành nước ở 0 °C, nước đá nhận thêm năng lượng. Năng lượng đó chủ yếu làm thay đổi
+ thế năng tương tác giữa các phân tử
- tốc độ trung bình của các phân tử
- khối lượng của phân tử
- số phân tử nước
> Nhiệt độ không đổi nên tốc độ trung bình của phân tử không đổi. Sự sắp xếp, khoảng cách giữa các phân tử thay đổi làm thế năng thay đổi, nội năng tăng.
? Vì sao quần áo được phơi khô nhanh hơn khi trời nắng?
+ Nhiệt độ cao, phân tử nước chuyển động nhanh và thoát ra nhiều hơn
- Ánh nắng làm phân tử nước nhỏ lại
- Nhiệt độ cao làm phân tử nước đứng yên
- Ánh nắng biến nước thành khí khác
> Phân tử nước chuyển động nhanh dễ thoát khỏi vải, bay hơi vào không khí.
? Khi bơm xe, ống bơm nóng lên. Nguyên nhân chính là
+ công của tay làm tăng nội năng của không khí và ống bơm
- không khí bên ngoài truyền nhiệt vào
- không khí trong ống bị đốt cháy
- ống bơm bị mặt trời chiếu vào
> Tay thực hiện công nén khí và làm pít-tông cọ xát vào ống, cơ năng chuyển thành nội năng.
T Thả một thỏi đồng ở 100 °C vào cốc nước ở 25 °C.
+ Nội năng của thỏi đồng giảm. | Đồng nguội đi, nguyên tử chuyển động chậm lại.
+ Nội năng của nước tăng. | Nước nhận năng lượng nhiệt từ thỏi đồng.
- Sau một lúc, thỏi đồng lạnh hơn nước. | Năng lượng truyền từ đồng sang nước cho tới khi nhiệt độ của chúng bằng nhau.
- Nguyên tử đồng chuyển sang làm nước nóng lên. | Năng lượng được truyền đi, nguyên tử đồng vẫn ở trong thỏi đồng.
T Xét ba lượng nước: (1) 1 kg ở 20 °C; (2) 1 kg ở 90 °C; (3) 0,5 kg ở 20 °C.
+ Nội năng của (2) lớn hơn (1). | Cùng khối lượng, nhiệt độ của (2) cao hơn.
+ Nội năng của (1) lớn hơn (3). | Cùng nhiệt độ, (1) có nhiều phân tử hơn.
- Phân tử nước ở (1) chuyển động nhanh hơn ở (3). | Cùng nhiệt độ thì tốc độ trung bình của phân tử như nhau.
- Phân tử nước ở (2) có khối lượng lớn hơn ở (1). | Đều là phân tử nước, khối lượng như nhau.
T Một bạn làm thí nghiệm nhỏ mực vào ba cốc nước 10 °C, 30 °C, 60 °C và đo thời gian để nước có màu đều: 50 phút, 28 phút, 12 phút.
+ Ở 60 °C mực lan nhanh nhất. | Thời gian ngắn nhất, 12 phút.
+ Nhiệt độ tăng thì thời gian lan đều giảm. | 50 phút xuống 28 phút rồi 12 phút.
- Kết quả chứng tỏ ở 10 °C phân tử đứng yên. | Mực vẫn lan đều sau 50 phút nên phân tử vẫn chuyển động.
+ Cần dùng lượng nước và lượng mực như nhau ở ba cốc. | Chỉ để nhiệt độ khác nhau thì so sánh mới công bằng.
E Bỏ một quả trứng vừa luộc chín vào bát nước lạnh. Nội năng của trứng và của nước thay đổi thế nào? Vì sao thấy nước ấm lên?
> Trứng nóng truyền năng lượng nhiệt cho nước lạnh. Nội năng của trứng giảm, nội năng của nước tăng.
> Nước nhận năng lượng, phân tử nước chuyển động nhanh hơn nên nhiệt độ tăng, ta thấy nước ấm lên.
E Một bạn nói: "Cốc nước nóng 80 °C chắc chắn có nội năng lớn hơn cả hồ nước 25 °C." Em có đồng ý không? Giải thích.
> Không đồng ý. Nội năng phụ thuộc cả nhiệt độ và lượng chất.
> Cốc nước có nhiệt độ cao hơn nên động năng trung bình của mỗi phân tử lớn hơn, nhưng hồ nước có số phân tử nhiều hơn rất nhiều. Vì vậy tổng động năng và thế năng của các phân tử trong hồ lớn hơn nhiều.
E Người xưa lấy lửa bằng cách xoay nhanh một que gỗ khô trên tấm gỗ khô. Hãy giải thích bằng sự chuyển hóa năng lượng và nội năng.
> Khi que gỗ cọ xát với tấm gỗ, cơ năng chuyển hóa thành năng lượng nhiệt. Chỗ tiếp xúc nóng dần, nội năng tăng. Khi nhiệt độ đủ cao, bột gỗ khô bắt cháy, hóa năng của gỗ tiếp tục chuyển thành năng lượng nhiệt và quang năng.
E Thiết kế một thí nghiệm đơn giản ở nhà chứng tỏ nhiệt độ càng cao thì phân tử chuyển động càng nhanh. Nêu dụng cụ, cách làm và kết quả dự đoán.
> Dụng cụ: hai cốc trong suốt giống nhau, nước lạnh, nước ấm, hai túi trà (hoặc vài giọt siro), đồng hồ.
> Cách làm: rót lượng nước như nhau, một cốc nước lạnh, một cốc nước ấm. Cùng lúc thả hai túi trà vào, không khuấy, quan sát màu nước sau 1, 3, 5 phút.
> Kết quả: cốc nước ấm có màu lan nhanh và đều hơn, chứng tỏ phân tử ở nhiệt độ cao chuyển động nhanh hơn. Nhờ người lớn giúp khi rót nước nóng.
""", hinh=dict(c2=coc([("Cốc A", 10, 16, "#dbeafe"), ("Cốc B", 22, 16, "#fee2e2")])))
