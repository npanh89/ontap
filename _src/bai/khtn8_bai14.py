# KHTN 8 (KNTT) - Bai 14
from khtn8_lib import *
def _ong(w=420):
    def o(x, v, da):
        y = 190 - v * 1.6
        g = f'<path d="M{x} {y:.0f}V190H{x+56}V{y:.0f}Z" fill="#bae6fd"/>' + duong(f"M{x} 20V190H{x+56}V20M{x-12} 192H{x+68}", w=2.5)
        for k in range(0, 101, 10): g += duong(f"M{x} {190-k*1.6:.0f}h{18 if k % 20 == 0 else 10}", w=1.5) + (chu(x - 6, 194 - k * 1.6, str(k), s=11, a="end") if k % 20 == 0 and k else "")
        if da: g += '<path d="M%d 186q-6 -14 6 -18q12 -8 22 2q10 6 4 16z" fill="#a8a29e" stroke="#44403c" stroke-width="2"/>' % (x + 18) + duong(f"M{x+33} 166V8", w=1.2)
        return g
    return svg(400, 218, o(60, 50, 0) + o(255, 70, 1) + chu(88, 212, "Trước khi thả đá", s=12) + chu(283, 212, "Sau khi thả đá", s=12) + chu(128, 30, "mL", s=12, a="start") + chu(323, 30, "mL", s=12, a="start"), w)
META, KEY, PHIEU, BAI_TAP = doc(14, r"""
TEN Thực hành xác định khối lượng riêng | 🔬
IC ⚖️ | Dụng cụ | Cân điện tử, ống đong, thước, bình tràn
IC 📐 | Ba phép đo | Khối hộp, chất lỏng, vật có hình dạng bất kì
IC 📊 | Xử lí số liệu | Đo nhiều lần, lấy trung bình
PHAN I. Hình thành kiến thức
@ h | Hoạt động 1. Khối hộp chữ nhật
de: Xác định khối lượng riêng của một khối gỗ hình hộp chữ nhật. Nhóm em đo thể tích trước, đo khối lượng sau. Sắp xếp các bước.
= Dùng thước đo chiều dài a, chiều rộng b, chiều cao c => Bước 1
= Tính thể tích V = a · b · c => Bước 2
= Dùng cân đo khối lượng m => Bước 3
= Tính D = m : V => Bước 4
= Đo lại ít nhất 3 lần, lấy giá trị trung bình => Bước 5
@ h2 | Hoạt động 2. Xử lí số liệu
de: Số liệu đo khối gỗ:<div class="tkwrap"><table class="tk"><tr><th>Lần đo</th><th>a (cm)</th><th>b (cm)</th><th>c (cm)</th><th>m (g)</th></tr><tr><td>1</td><td>10,0</td><td>5,0</td><td>4,0</td><td>140</td></tr><tr><td>2</td><td>10,0</td><td>5,0</td><td>4,0</td><td>142</td></tr><tr><td>3</td><td>10,0</td><td>5,0</td><td>4,0</td><td>138</td></tr></table></div>
a) Thể tích khối gỗ là [[200|19|100]] cm³.
b) Khối lượng trung bình là [[140|142|420]] g.
c) Khối lượng riêng là [[0,7|1,43|0,07]] g/cm³ = [[700|70|7 000]] kg/m³.
@ l | Hoạt động 3. Khối lượng riêng của một lượng nước
de: Chọn từ thích hợp.
a) Dùng cân đo khối lượng ống đong [[khô, chưa có nước|đầy nước]] là m₁.
b) Rót nước vào ống đong, đọc thể tích V khi mắt đặt [[ngang đáy vòm nước|cao hơn mặt nước]].
c) Cân ống đong có nước được m₂. Khối lượng nước là m = [[m₂ − m₁|m₁ + m₂|m₁ − m₂]].
d) Với m₁ = 120 g, m₂ = 219 g, V = 100 mL thì D = [[0,99|2,19|1,2]] g/mL.
e) Kết quả lệch so với 1 g/mL là do [[sai số khi đo|nước bị phân hủy]].
@ b | Hoạt động 4. Vật có hình dạng bất kì
de: Dùng ống đong đo thể tích viên đá cuội.{{o}}
a) Mực nước trước khi thả đá là [[50|70|20]] mL, sau khi thả là [[70|50|120]] mL.
b) Thể tích viên đá là 70 − 50 = [[20|120|50]] cm³.
c) Viên đá nặng 52 g. Khối lượng riêng là [[2,6|0,38|32]] g/cm³.
d) Nếu viên đá to không lọt ống đong thì dùng [[bình tràn|nhiệt kế|lực kế]].
PHAN II. Luyện tập
@ b1 | Bài 1. Ảnh hưởng của sai sót
de: Chọn kết quả của mỗi sai sót.
a) Cân viên đá khi đá còn ướt: khối lượng đo được [[lớn hơn|nhỏ hơn]] thực tế, D tính ra [[lớn hơn|nhỏ hơn]] thực tế.
b) Viên đá chưa chìm hẳn trong nước: thể tích đo được [[nhỏ hơn|lớn hơn]] thực tế, D tính ra [[lớn hơn|nhỏ hơn]] thực tế.
c) Có bọt khí bám vào đá: thể tích đo được [[lớn hơn|nhỏ hơn]] thực tế.
@ b2 | Bài 2. Lập phương án
de: Lập phương án xác định khối lượng riêng của một cái chìa khóa.
mau: Dụng cụ: cân điện tử, ống đong nhỏ (độ chia 0,5 mL), nước, sợi chỉ.
mau: Lau khô chìa khóa, cân được m. Rót nước vào ống đong, đọc V₁. Buộc chỉ, thả nhẹ chìa khóa chìm hẳn, đọc V₂. Thể tích V = V₂ − V₁; D = m : V. Đo 3 lần, lấy trung bình.
mau: Vì thể tích chìa khóa nhỏ nên có thể thả 5 chìa giống nhau cùng lúc rồi chia để giảm sai số.
PHAN III. Vận dụng
@ vd | Bài 3. Khối lượng riêng của củ khoai tây
de: Nêu cách đo khối lượng riêng của một củ khoai tây bằng dụng cụ trong bếp: cân nhà bếp, ca chia độ, nồi.
mau: Cân củ khoai được m. Đặt ca trong khay, đổ nước đầy tới miệng ca, thả nhẹ khoai cho chìm hẳn, hứng nước tràn ra khay rồi đổ vào ca chia độ khác đo được V.
mau: Tính D = m : V. Khoai tây thường có D khoảng 1,08 g/cm³, lớn hơn nước nên chìm.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Để xác định khối lượng riêng của một khối gỗ hình hộp, cần
+ cân và thước
- cân và nhiệt kế
- lực kế và đồng hồ
- ống đong và nhiệt kế
> Thước đo kích thước để tính thể tích, cân đo khối lượng.
? Thể tích hình hộp chữ nhật có kích thước a, b, c là
+ a · b · c
- a + b + c
- 2 · (a + b) · c
- a · b + c
> V = dài · rộng · cao.
? Thể tích vật rắn không thấm nước, hình dạng bất kì đo bằng
+ ống đong có nước
- thước thẳng
- cân điện tử
- nhiệt kế
> Lấy mực nước sau trừ mực nước trước.
? Đo nhiều lần rồi lấy trung bình nhằm
+ giảm sai số
- tăng khối lượng của vật
- làm vật khô hơn
- thay đổi khối lượng riêng
> Các sai lệch ngẫu nhiên bù trừ bớt cho nhau.
? Trước khi cân bằng cân điện tử cần
+ đặt cân trên mặt phẳng ngang, chỉnh về 0
- đặt cân nghiêng
- để vật sẵn trên cân rồi bật
- rửa cân bằng nước
> Nếu không, kết quả bị lệch.
? Mực nước trong ống đong tăng từ 45 mL lên 60 mL khi thả vật. Thể tích vật là
+ 15 cm³
- 60 cm³
- 105 cm³
- 45 cm³
> 60 − 45 = 15 (mL) = 15 (cm³).
? Ống đong khô nặng 80 g, khi chứa 50 mL dầu nặng 120 g. Khối lượng riêng của dầu là
+ 0,8 g/mL
- 2,4 g/mL
- 1,6 g/mL
- 0,4 g/mL
> (120 − 80) : 50 = 0,8 (g/mL).
? Bình tràn dùng để
+ đo thể tích vật rắn to, không lọt ống đong
- đo khối lượng vật rắn
- đo nhiệt độ của nước
- đun nóng chất lỏng
> Thể tích nước tràn ra bằng thể tích vật.
? 1 mL bằng
+ 1 cm³
- 1 dm³
- 1 m³
- 10 cm³
> 1 L = 1 dm³ nên 1 mL = 1 cm³.
? Dùng ống đong đo thể tích muối ăn dạng viên bằng nước là không phù hợp vì
+ muối tan trong nước
- muối quá nặng
- muối nổi trên nước
- muối có màu trắng
> Nên dùng dầu ăn hoặc chất lỏng không hòa tan muối.
? Khối gỗ nặng 48 g, kích thước 4 cm × 4 cm × 5 cm. Khối lượng riêng là
+ 0,6 g/cm³
- 1,67 g/cm³
- 3,7 g/cm³
- 0,8 g/cm³
> V = 80 (cm³); 48 : 80 = 0,6.
? Khi đọc mực nước trong ống đong, đọc ở
+ đáy vòm của mặt nước
- mép nước bám vào thành
- miệng ống
- đáy ống
> Nước dính vào thành nên mặt nước lõm.
? Kết quả ba lần đo D là 2,68; 2,70; 2,72 g/cm³. Giá trị trung bình là
+ 2,70 g/cm³
- 2,72 g/cm³
- 8,10 g/cm³
- 2,68 g/cm³
> (2,68 + 2,70 + 2,72) : 3 = 2,70. Vật có thể làm bằng nhôm.
? Cần thả vật vào ống đong thật nhẹ để
+ nước không bắn ra, không vỡ ống
- vật nổi lên
- nước nóng lên
- vật nhẹ đi
> Nước bắn ra làm thể tích đo sai.
? Kết quả đo D của nước là 0,98 g/mL. Nhận xét đúng là
+ gần đúng với 1 g/mL, lệch do sai số đo
- nước này không phải là nước
- phép đo sai hoàn toàn, phải bỏ
- khối lượng riêng của nước luôn là 0,98 g/mL
> Lệch 2% là chấp nhận được trong phòng học.
? Dụng cụ nào cho kết quả chính xác nhất khi đo 8 mL nước?
+ Ống đong 10 mL, vạch chia 0,1 mL
- Ống đong 100 mL, vạch chia 1 mL
- Cốc 250 mL, vạch chia 50 mL
- Ống đong 50 mL, vạch chia 1 mL
> Giới hạn đo gần với giá trị cần đo và độ chia nhỏ.
T Quan sát hình đo thể tích viên đá.{{o}}
+ Mỗi vạch nhỏ ứng với 10 mL. | Giữa 0 và 20 có một vạch nhỏ.
+ Thể tích viên đá là 20 cm³. | 70 − 50 = 20.
- Nếu đá nặng 50 g thì D = 0,4 g/cm³. | 50 : 20 = 2,5 g/cm³.
- Nếu ban đầu có 60 mL nước thì thể tích viên đá đo được sẽ là 30 cm³. | Thể tích viên đá vẫn là 20 cm³, nước dâng đến 80 mL.
T Xét thí nghiệm đo khối lượng riêng của khối gỗ hình hộp.
+ Cần đo mỗi cạnh ít nhất ba lần. | Giảm sai số.
- Có thể tính thể tích bằng a + b + c. | V = a · b · c.
+ Sai số của thước ảnh hưởng đến kết quả D. | D tính từ V, V tính từ các cạnh.
- Khối gỗ to hơn thì D lớn hơn. | Cùng loại gỗ thì D như nhau.
T Xét việc đo khối lượng riêng của chất lỏng.
+ Phải cân ống đong khi khô và sạch. | Nước dính sẵn làm khối lượng ống bị sai.
+ Khối lượng chất lỏng bằng hiệu hai lần cân. | m₂ − m₁.
- Phải đun nóng chất lỏng trước khi đo. | Nóng lên làm thể tích thay đổi.
- Dùng càng ít chất lỏng kết quả càng chính xác. | Lượng quá ít làm sai số tương đối lớn.
E Trình bày các bước xác định khối lượng riêng của một khối sắt hình hộp chữ nhật.
> Đo dài a, rộng b, cao c, tính V = a · b · c. Cân khối lượng m. Tính D = m : V.
> Lặp lại 3 lần, lấy trung bình, so với 7,8 g/cm³.
E Một viên bi nặng 31,2 g thả vào ống đong chứa 30 mL nước, mực nước lên 34 mL. Tính D và đoán chất làm bi.
> V = 34 − 30 = 4 (cm³). D = 31,2 : 4 = 7,8 (g/cm³): bi sắt.
E Nêu ba nguyên nhân gây sai số và cách khắc phục khi đo thể tích bằng ống đong.
> Mắt đặt lệch: đặt mắt ngang đáy vòm. Bọt khí bám vật: gõ nhẹ, xoay vật. Nước bắn ra: thả vật nhẹ bằng chỉ. Ống đong quá lớn: chọn ống có độ chia nhỏ phù hợp.
=== vd | Bài tập vận dụng | Nâng cao | 35
? 20 viên bi giống nhau nặng 50 g, khi thả hết vào ống đong nước dâng thêm 20 mL. Khối lượng riêng của bi là
+ 2,5 g/cm³
- 0,125 g/cm³
- 0,4 g/cm³
- 50 g/cm³
> 50 : 20 = 2,5 (g/cm³), khoảng bằng thủy tinh. Đo nhiều viên cùng lúc giúp giảm sai số.
? Muốn đo thể tích một nút bấc nổi trên nước bằng ống đong, cần
+ buộc thêm vật nặng đã biết thể tích để nút chìm hẳn
- thả nút bấc cho nổi rồi đọc mực nước
- cắt nhỏ nút bấc thả lên mặt nước
- thay nước bằng mật ong
> Lấy thể tích nước dâng trừ thể tích vật nặng.
? Mực nước ban đầu 50 mL. Thả vật nặng chìm, nước lên 58 mL. Buộc thêm nút bấc rồi nhấn chìm, nước lên 70 mL. Thể tích nút bấc là
+ 12 cm³
- 20 cm³
- 8 cm³
- 70 cm³
> 70 − 58 = 12 (mL).
? Bình tràn đầy nước nặng 500 g. Thả vật 150 g chìm hẳn, 60 g nước tràn ra. Cân lại bình (có vật) được
+ 590 g
- 650 g
- 440 g
- 560 g
> 500 + 150 − 60 = 590 (g).
? Vẫn vật trên (150 g, nước tràn ra 60 g, tức 60 cm³). Khối lượng riêng của vật là
+ 2,5 g/cm³
- 0,4 g/cm³
- 9 g/cm³
- 1,5 g/cm³
> 150 : 60 = 2,5 (g/cm³).
? Một nhóm đo D của nhôm được 2,97 g/cm³, giá trị đúng 2,7 g/cm³. Sai lệch tương đối là
+ 10%
- 27%
- 0,27%
- 1%
> (2,97 − 2,7) : 2,7 = 0,1.
? Khi đo chiều dày của một tờ giấy bằng thước để tính D của giấy, nên
+ đo chiều dày 100 tờ rồi chia 100
- đo trực tiếp một tờ bằng thước kẻ
- đoán chiều dày
- đo chu vi tờ giấy
> Một tờ quá mỏng so với độ chia của thước.
? Một ram giấy 500 tờ khổ 21 cm × 30 cm nặng 2,52 kg, dày 5 cm. Khối lượng riêng của giấy là
+ 0,8 g/cm³
- 1,25 g/cm³
- 0,5 g/cm³
- 8 g/cm³
> V = 21 · 30 · 5 = 3 150 (cm³); 2 520 : 3 150 = 0,8 (g/cm³).
? Vì sao khi đo khối lượng riêng của gạo phải dùng nước đổ vào để lấp khe hở giữa các hạt?
+ Thể tích đọc ở ống đong gồm cả khoảng trống giữa các hạt
- Gạo nặng hơn khi ướt
- Nước làm gạo nở ra ngay
- Không khí làm gạo nổi lên
> Cần thể tích thật của hạt gạo, làm nhanh trước khi gạo hút nước.
T Hai nhóm đo D của cùng một loại đá: nhóm A được 2,61; 2,60; 2,62; nhóm B được 2,2; 2,6; 3,1 (g/cm³).
+ Các lần đo của nhóm A ít chênh lệch hơn. | Chênh lớn nhất 0,02 so với 0,9.
+ Giá trị trung bình của nhóm A là 2,61 g/cm³. | (2,61 + 2,60 + 2,62) : 3 = 2,61.
- Giá trị trung bình của nhóm B là 2,6 g/cm³ nên đo cẩn thận như nhóm A. | Trung bình khoảng 2,63 nhưng các lần lệch nhau nhiều.
+ Nhóm B nên kiểm tra lại cách đọc thể tích. | Số liệu phân tán do thao tác chưa ổn định.
T Ống đong có vạch chia 1 mL, cân có độ chia 0,1 g. Đo một vật được m = 27,0 g, V = 10 cm³.
+ D tính được là 2,7 g/cm³. | 27 : 10 = 2,7.
- Sai số chủ yếu do cân. | Sai số thể tích 1 trên 10 lớn hơn nhiều so với 0,1 trên 27.
+ Dùng ống đong có vạch 0,2 mL thì kết quả tốt hơn. | Giảm sai số thể tích.
- Thay nước bằng dầu thì D của vật thay đổi. | D của vật không phụ thuộc chất lỏng dùng để đo.
S Một vòng đeo nặng 42 g, thả vào ống đong nước từ 25 mL dâng lên 29 mL. Khối lượng riêng là bao nhiêu g/cm³?
= 10,5 | g/cm³ | 42/(29-25)
> 42 : 4 = 10,5 (g/cm³), bằng khối lượng riêng của bạc.
S Cốc rỗng nặng 150 g. Rót vào 250 mL sữa thì cân được 407,5 g. Khối lượng riêng của sữa là bao nhiêu g/mL?
= 1,03 | g/mL | (407.5-150)/250
> (407,5 − 150) : 250 = 1,03 (g/mL).
E Chỉ có cân điện tử, một chai nhỏ và nước, hãy nêu cách xác định khối lượng riêng của dầu ăn.
> Cân chai khô được m₀. Đổ đầy nước, cân được m₁. Khối lượng nước m₁ − m₀ (g) bằng số đo thể tích chai (mL) vì D nước là 1 g/mL.
> Đổ nước ra, làm khô, đổ đầy dầu, cân được m₂. D dầu = (m₂ − m₀) : (m₁ − m₀) (g/mL).
E Viết mẫu báo cáo thực hành xác định khối lượng riêng của viên đá cuội.
> Gồm: tên thí nghiệm, mục đích, dụng cụ, các bước, bảng số liệu (lần đo, m, V₁, V₂, V, D), giá trị trung bình, nhận xét.
> Nhận xét: so sánh với bảng khối lượng riêng (đá khoảng 2,6 g/cm³), nêu nguyên nhân sai số, cách cải tiến.
E Một nhóm đo D của nước muối được 1,03; 1,08; 1,13 g/mL sau ba lần cùng rót từ một bình chưa khuấy. Nguyên nhân có thể là gì? Nêu cách kiểm tra.
> Muối chưa tan đều nên phần dưới bình đặc hơn phần trên, D tăng dần khi rót tới đáy.
> Khuấy kĩ cho tan hết rồi đo lại 3 lần. Nếu kết quả gần nhau thì nguyên nhân đúng là do dung dịch chưa đồng nhất.
""", hinh=dict(o=_ong()))
