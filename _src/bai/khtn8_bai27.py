# KHTN 8 (KNTT) - Bai 27
from khtn8_lib import *
def do_thi(pts, xl, yl, xm, ym, xs, ys, w=380, h=230):
    """Do thi duong: pts [(x, y)], truc toi da xm, ym, vach chia xs, ys."""
    X = lambda v: round(50 + (w - 75) * v / xm, 1); Y = lambda v: round(h - 40 - (h - 70) * v / ym, 1)
    g = "".join(duong(f"M{X(v)} {Y(0)}V{Y(ym)}", "#cbd5e1", 1) + chu(X(v), h - 24, f"{v:g}", s=12) for v in xs) + "".join(duong(f"M{X(0)} {Y(v)}H{X(xm)}", "#cbd5e1", 1) + chu(44, Y(v) + 4, f"{v:g}", s=12, a="end") for v in ys)
    g += ten(50, h - 40, w - 12, h - 40) + ten(50, h - 40, 50, 14) + duong("M" + "L".join(f"{X(a)} {Y(b)}" for a, b in pts), "#dc2626", 2.5) + "".join(tron(X(a), Y(b), 3.5, "#dc2626", "#dc2626") for a, b in pts)
    return svg(w, h, g + chu(w - 10, h - 6, xl, s=12, a="end") + chu(58, 18, yl, s=12, a="start"))
def nlk():
    g = hcn(20, 20, 90, 60, "#e2e8f0", r=6) + chu(65, 42, "Nguồn", s=13) + chu(65, 60, "điện", s=13) + hcn(150, 20, 100, 60, "#dcfce7", r=6) + chu(200, 44, "1 260 J", "#166534", 17) + chu(200, 66, "joulemeter", s=12)
    g += duong("M110 35H150M110 65H150") + duong("M250 35H345V130M250 65H325V130") + '<rect x="284" y="135" width="112" height="75" fill="#bfdbfe"/>' + duong("M270 105V220H410V105", w=5) + duong("M284 112V210H396V112")
    g += duong("M325 130V165l5 -6 5 12 5 -12 5 6V130", "#dc2626", 2.5) + hcn(375, 60, 7, 120, "#fff", dw=1.5) + duong("M378.5 176V120", "#dc2626", 3) + duong("M300 90V190H312", w=3)
    return svg(460, 250, g + chu(340, 240, "nhiệt lượng kế", s=13) + chu(392, 76, "nhiệt kế", s=12, a="start") + chu(255, 128, "que khuấy", s=12, a="end") + duong("M258 124L298 118", w=1))
META, KEY, PHIEU, BAI_TAP = doc(27, r"""
TEN Thực hành đo năng lượng nhiệt bằng joulemeter | 🔥
IC 🧰 | Dụng cụ | Joulemeter, nhiệt lượng kế, nhiệt kế, cân
IC 📏 | Cách đo | Đọc số jun nước nhận được khi nóng lên
IC 🧮 | Xử lí số liệu | Tính năng lượng để đun nóng một lượng nước
PHAN I. Chuẩn bị
@ dc | Hoạt động 1. Dụng cụ thí nghiệm
de: Quan sát bộ thí nghiệm rồi ghép mỗi dụng cụ với công dụng.{{nlk}}
= Joulemeter => Đo năng lượng điện cung cấp cho dây nung
= Nhiệt lượng kế => Giữ nhiệt, hạn chế nhiệt truyền ra ngoài
= Dây nung => Biến điện năng thành năng lượng nhiệt
= Nhiệt kế => Đo nhiệt độ của nước
= Que khuấy => Làm nước nóng đều
= Cân điện tử => Đo khối lượng nước
@ cs | Hoạt động 2. Cơ sở của phép đo
de: Chọn cụm từ thích hợp.
a) Dòng điện chạy qua dây nung, điện năng chuyển hóa thành [[năng lượng nhiệt|hóa năng|quang năng]].
b) Năng lượng nhiệt này truyền cho nước làm nhiệt độ của nước [[tăng|giảm|không đổi]].
c) Nhiệt lượng kế có lớp vỏ cách nhiệt nên năng lượng nhiệt truyền ra ngoài [[không đáng kể|rất lớn]].
d) Do đó năng lượng nhiệt mà nước nhận được [[gần bằng|lớn hơn nhiều|nhỏ hơn nhiều]] số chỉ của joulemeter.
ghi: Ghi nhớ: joulemeter là dụng cụ đo năng lượng, số chỉ có đơn vị jun (J).
@ bt | Hoạt động 3. Các bước tiến hành
de: Chọn việc làm đúng thứ tự.
Bước 1: [[Cân và rót nước vào nhiệt lượng kế, đo nhiệt độ ban đầu|Bật nguồn điện khi chưa có nước|Đọc số jun cuối cùng]].
Bước 2: [[Chỉnh joulemeter về 0, nối dây nung, bật nguồn|Đổ nước ra ngoài|Ghi kết quả trung bình]].
Bước 3: [[Khuấy nhẹ, theo dõi nhiệt kế và joulemeter|Để yên, không khuấy|Mở nắp cho hơi nước thoát ra]].
Bước 4: [[Khi nhiệt độ tăng đủ, tắt nguồn, ghi số jun và nhiệt độ|Rút nhiệt kế ra trước khi đọc|Nhấc dây nung ra khi đang có điện]].
PHAN II. Xử lí số liệu
@ sl | Hoạt động 4. Bảng kết quả
de: Một nhóm đun 100 g nước và ghi được:<div class="tkwrap"><table class="tk"><tr><th>Độ tăng nhiệt độ (°C)</th><th>Số chỉ joulemeter (J)</th></tr><tr><td>1</td><td>420</td></tr><tr><td>2</td><td>840</td></tr><tr><td>3</td><td>1 260</td></tr><tr><td>5</td><td>2 100</td></tr></table></div>
a) Nhiệt độ tăng gấp đôi thì năng lượng nước nhận được tăng [[gấp đôi|gấp bốn|một nửa]].
b) Để 100 g nước nóng thêm 1 °C cần [[420|840|4 200]] J.
c) 1 kg nước gấp [[10|100|1 000]] lần 100 g nước.
d) Vậy để 1 kg nước nóng thêm 1 °C cần khoảng [[4 200|420|42 000]] J.
ghi: Ghi nhớ: năng lượng nhiệt nước nhận được tỉ lệ với khối lượng nước và với độ tăng nhiệt độ. Mỗi kilôgam nước nóng thêm 1 °C cần khoảng 4 200 J.
@ tt | Bài 1. Tính năng lượng đun nước
de: Biết 1 kg nước nóng thêm 1 °C cần 4 200 J. Đun 2 kg nước từ 20 °C tới 100 °C.
a) Độ tăng nhiệt độ của nước là 100 − 20 = [[80|100|120]] °C.
b) Để 2 kg nước nóng thêm 1 °C cần 2 · 4 200 = [[8 400|4 200|2 100]] J.
c) Để 2 kg nước nóng thêm 80 °C cần 8 400 · 80 = [[672 000|67 200|6 720 000]] J, tức là [[672|67,2|6 720]] kJ.
@ ss | Bài 2. Vì sao có sai số?
de: Nhóm bạn Vy đo được số jun lớn hơn giá trị tính bằng 4 200 J cho mỗi kg nước và mỗi độ. Nêu ít nhất hai nguyên nhân và cách khắc phục.
mau: 1. Một phần năng lượng nhiệt truyền cho vỏ, que khuấy, nhiệt kế và không khí. Khắc phục: đậy kín nắp nhiệt lượng kế, dùng loại cách nhiệt tốt.
mau: 2. Không khuấy đều nên nhiệt kế chỉ thấp hơn nhiệt độ thật của cả khối nước. Khắc phục: khuấy nhẹ liên tục.
mau: 3. Đọc số chưa chính xác, cân nước lệch. Khắc phục: đặt mắt ngang vạch nhiệt kế, chỉnh cân và joulemeter về 0, đo nhiều lần.
PHAN III. Vận dụng
@ vd | Bài 3. Tiết kiệm năng lượng khi đun nước
de: Nhà em mỗi sáng cần 0,5 lít nước sôi pha trà nhưng thường đun đầy ấm 1,5 lít. Dựa vào bài học, em hãy giải thích vì sao như vậy là lãng phí và đề xuất cách làm.
mau: Năng lượng cần để đun sôi tỉ lệ với khối lượng nước. Đun 1,5 lít cần năng lượng gấp 1,5 : 0,5 = 3 lần đun 0,5 lít, phần nước thừa nguội đi thì năng lượng bị mất ra không khí.
mau: Nên đun vừa đủ lượng nước cần dùng, đậy kín nắp khi đun, lau sạch cặn trong ấm, nước thừa rót vào phích giữ nhiệt.
=== cb | Bài tập cơ bản | Cơ bản | 30
? Joulemeter là dụng cụ dùng để đo
+ năng lượng
- nhiệt độ
- khối lượng
- hiệu điện thế
> Joulemeter đo năng lượng, số chỉ có đơn vị jun (J).
? Trong thí nghiệm, năng lượng nhiệt mà nước nhận được lấy từ
+ điện năng qua dây nung
- que khuấy
- nhiệt kế
- vỏ nhiệt lượng kế
> Dây nung biến điện năng thành năng lượng nhiệt rồi truyền cho nước.
? Vỏ nhiệt lượng kế được làm bằng vật liệu cách nhiệt để
+ hạn chế năng lượng nhiệt truyền ra ngoài
- nước nóng nhanh hơn nhờ vỏ tỏa nhiệt
- dễ cầm nắm
- đo được khối lượng nước
> Nhờ vậy năng lượng từ dây nung gần như chỉ truyền cho nước.
? Vì sao phải khuấy nước khi đun?
+ Để nhiệt độ của nước đồng đều
- Để nước bay hơi nhanh
- Để joulemeter chạy nhanh
- Để nước lạnh đi
> Nếu không khuấy, nước gần dây nung nóng hơn chỗ khác, nhiệt kế chỉ không đúng nhiệt độ của cả khối nước.
? Dụng cụ nào <b>không</b> cần trong bài thực hành đo năng lượng nhiệt bằng joulemeter?
+ Lực kế
- Nhiệt kế
- Cân
- Nhiệt lượng kế
> Lực kế dùng để đo lực, không dùng trong thí nghiệm này.
? Trước khi bật nguồn, joulemeter cần được
+ chỉnh về 0
- đổ đầy nước
- đun nóng
- nối với lực kế
> Chỉnh về 0 để số chỉ cuối cùng đúng bằng năng lượng đã cung cấp.
? Khi nước nhận năng lượng nhiệt thì nội năng của nước
+ tăng
- giảm
- không đổi
- bằng 0
> Phân tử nước chuyển động nhanh hơn, nhiệt độ và nội năng của nước tăng.
? Đun 100 g nước tăng thêm 1 °C thì joulemeter chỉ 420 J. Muốn 100 g nước tăng thêm 4 °C cần khoảng
+ 1 680 J
- 420 J
- 105 J
- 840 J
> 420 · 4 = 1 680 (J).
? Để 1 kg nước nóng thêm 1 °C cần 4 200 J. Để 3 kg nước nóng thêm 1 °C cần
+ 12 600 J
- 1 400 J
- 4 200 J
- 8 400 J
> 3 · 4 200 = 12 600 (J).
? Với cùng độ tăng nhiệt độ, lượng nước càng nhiều thì năng lượng cần cung cấp
+ càng lớn
- càng nhỏ
- không đổi
- bằng 0
> Năng lượng tỉ lệ với khối lượng nước.
? 8 400 J bằng
+ 8,4 kJ
- 84 kJ
- 0,84 kJ
- 840 kJ
> 8 400 : 1 000 = 8,4 (kJ).
? Việc nào sau đây <b>không</b> an toàn?
+ Bật nguồn khi dây nung chưa ngập trong nước
- Kiểm tra dây nối trước khi bật nguồn
- Tắt nguồn rồi mới tháo dây nung
- Dùng nguồn điện có hiệu điện thế nhỏ
> Dây nung để ngoài không khí sẽ nóng rất nhanh, có thể cháy hỏng hoặc gây bỏng.
T Xét bộ thí nghiệm trong hình.{{nlk}}
+ Joulemeter được nối giữa nguồn điện và dây nung. | Nhờ đó nó đo được năng lượng cung cấp cho dây nung.
+ Nhiệt kế dùng để xác định độ tăng nhiệt độ của nước. | Lấy nhiệt độ sau trừ nhiệt độ ban đầu.
- Số 1 260 J là nhiệt độ của nước. | Đó là năng lượng, đơn vị jun.
- Nếu thay nhiệt lượng kế bằng cốc thủy tinh không nắp thì kết quả chính xác hơn. | Khi đó năng lượng nhiệt truyền ra ngoài nhiều hơn, sai số lớn hơn.
T Một nhóm đun 200 g nước, nhiệt độ tăng từ 25 °C lên 30 °C, joulemeter chỉ 4 300 J.
+ Nhiệt độ của nước tăng 5 °C. | 30 − 25 = 5 (°C).
+ Cứ tăng 1 °C, số chỉ tăng trung bình 860 J. | 4 300 : 5 = 860 (J).
- Toàn bộ 4 300 J được truyền cho nước, không mất mát chút nào. | Một phần nhỏ truyền cho vỏ, que khuấy và không khí.
- Nếu đun 400 g nước, cũng tăng 5 °C thì số chỉ vẫn là 4 300 J. | Lượng nước gấp đôi cần năng lượng gần gấp đôi.
T Xét ý nghĩa của con số 4 200 J đối với nước.
+ Đó là năng lượng để 1 kg nước nóng thêm 1 °C. | Con số này tính cho mỗi kilôgam nước và mỗi độ.
- Đó là năng lượng để đun sôi 1 kg nước từ 20 °C. | Cần thêm 80 °C nên phải là 4 200 · 80 = 336 000 (J).
+ 1 kg nước nguội đi 1 °C thì tỏa ra 4 200 J. | Năng lượng tỏa ra khi nguội bằng năng lượng nhận vào khi nóng lên cùng số độ.
- Đó là khối lượng của nước. | Jun là đơn vị của năng lượng.
E Nêu công dụng của joulemeter và nhiệt lượng kế trong bài thực hành.
> Joulemeter đo năng lượng điện cung cấp cho dây nung, tính bằng jun.
> Nhiệt lượng kế chứa nước và cách nhiệt với bên ngoài, giúp năng lượng nhiệt từ dây nung truyền gần như hoàn toàn cho nước.
E Nêu các đại lượng cần đo để tính năng lượng nhiệt cần làm nóng 1 kg nước thêm 1 °C. Mỗi đại lượng đo bằng dụng cụ nào?
> Khối lượng nước: cân. Nhiệt độ trước và sau khi đun: nhiệt kế. Năng lượng cung cấp: joulemeter.
> Lấy số jun chia cho khối lượng nước (kg) rồi chia cho độ tăng nhiệt độ (°C).
=== vd | Tính toán và vận dụng | Nâng cao | 40
? Một nhóm đun 0,2 kg nước, nhiệt độ tăng 10 °C, joulemeter chỉ 8 600 J. Theo kết quả này, 1 kg nước nóng thêm 1 °C cần
+ 4 300 J
- 860 J
- 43 000 J
- 1 720 J
> 8 600 : 0,2 : 10 = 4 300 (J). Giá trị này gần với 4 200 J.
? Đồ thị biểu diễn năng lượng nhiệt Q mà nước nhận được theo độ tăng nhiệt độ. Lượng nước đã dùng là{{dt}}
+ 0,2 kg
- 0,1 kg
- 2 kg
- 0,5 kg
> Tăng 10 °C cần 8,4 kJ = 8 400 J nên tăng 1 °C cần 840 J. Lượng nước là 840 : 4 200 = 0,2 (kg).
? Dùng cùng một dây nung và nguồn điện, đun 100 g nước và 300 g nước để cùng tăng 10 °C. Thời gian đun 300 g nước
+ dài gấp khoảng 3 lần
- bằng nhau
- ngắn hơn 3 lần
- dài gấp khoảng 9 lần
> Năng lượng cần gấp 3 lần, dây nung cung cấp năng lượng đều đặn nên thời gian gấp khoảng 3 lần.
? Kết quả đo lớn hơn 4 200 J khá nhiều. Nguyên nhân nào hợp lí nhất?
+ Nắp nhiệt lượng kế không đậy kín
- Khuấy nước quá đều
- Nước quá tinh khiết
- Chỉnh joulemeter về 0 trước khi đo
> Nắp hở làm năng lượng nhiệt thoát ra ngoài, phải cung cấp nhiều năng lượng hơn.
? Bình nước nóng cần làm 30 lít nước (30 kg) nóng thêm 1 °C. Năng lượng cần là
+ 126 kJ
- 12,6 kJ
- 1 260 kJ
- 4,2 kJ
> 30 · 4 200 = 126 000 (J), tức là 126 kJ.
? Hai ấm điện giống nhau, ấm I đun 1 kg nước từ 20 °C, ấm II đun 1 kg nước từ 60 °C. Để nước sôi ở 100 °C, ấm I cần năng lượng
+ gấp 2 lần ấm II
- bằng ấm II
- gấp 3 lần ấm II
- bằng một nửa ấm II
> Ấm I tăng 80 °C, ấm II tăng 40 °C. Cùng khối lượng nước nên 80 : 40 = 2 lần.
? Cứ 1 kg dầu ăn nóng thêm 1 °C cần khoảng 1 900 J, với nước là 4 200 J. Cung cấp cùng một năng lượng cho 1 kg dầu và 1 kg nước thì
+ dầu nóng lên nhiều hơn
- nước nóng lên nhiều hơn
- hai chất nóng lên như nhau
- dầu không nóng lên
> Dầu cần ít năng lượng hơn cho mỗi độ nên với cùng năng lượng, nhiệt độ dầu tăng nhiều hơn.
? Joulemeter chỉ 2 100 J ở phút thứ 1 và 6 300 J ở phút thứ 3. Trung bình mỗi phút dây nung cung cấp
+ 2 100 J
- 4 200 J
- 6 300 J
- 8 400 J
> Từ phút 1 đến phút 3 là 2 phút: (6 300 − 2 100) : 2 = 2 100 (J).
T Nhóm của Tâm đun 150 g nước từ 24 °C lên 34 °C, joulemeter chỉ 6 500 J. Biết 1 kg nước nóng thêm 1 °C cần 4 200 J.
+ Theo lí thuyết, nước cần nhận 6 300 J. | 0,15 · 4 200 · 10 = 6 300 (J).
+ Khoảng 200 J đã truyền ra dụng cụ và môi trường. | 6 500 − 6 300 = 200 (J).
- Năng lượng hao phí chiếm hơn 10% năng lượng cung cấp. | 200 : 6 500 ≈ 0,031, tức là khoảng 3%.
- Muốn giảm hao phí, nên mở nắp nhiệt lượng kế. | Phải đậy kín nắp.
T Đồ thị dưới đây cho biết nhiệt độ của nước theo thời gian đun bằng dây nung cung cấp 2 100 J mỗi phút.{{d2}}
+ Nhiệt độ ban đầu của nước là 20 °C. | Điểm đầu của đồ thị, ứng với 0 phút.
+ Mỗi phút nhiệt độ của nước tăng 5 °C. | Sau 4 phút tăng từ 20 °C lên 40 °C: (40 − 20) : 4 = 5 (°C).
- Sau 4 phút, nước nhận 2 100 J. | 2 100 · 4 = 8 400 (J).
+ Khối lượng nước là 0,1 kg. | 2 100 J làm nước tăng 5 °C nên 1 °C cần 420 J, khối lượng 420 : 4 200 = 0,1 (kg).
S Biết 1 kg nước nóng thêm 1 °C cần 4 200 J. Tính năng lượng để 0,5 kg nước nóng từ 30 °C lên 50 °C, đơn vị kJ.
= 42 | kJ | 0.5*4200*20/1000
> Độ tăng nhiệt độ: 50 − 30 = 20 (°C).
> Năng lượng: 0,5 · 4 200 · 20 = 42 000 (J), tức là 42 kJ.
S Joulemeter chỉ 5 040 J khi đun 120 g nước. Bỏ qua hao phí, nhiệt độ của nước tăng bao nhiêu độ? Biết 1 kg nước nóng thêm 1 °C cần 4 200 J.
= 10 | °C | 5040/0.12/4200
> Để 0,12 kg nước nóng thêm 1 °C cần 0,12 · 4 200 = 504 (J).
> Độ tăng nhiệt độ: 5 040 : 504 = 10 (°C).
S Một dây nung cung cấp 50 J mỗi giây. Cần bao nhiêu giây để cung cấp 6 000 J?
= 120 | giây | 6000/50
> 6 000 : 50 = 120 (giây).
S Ba lần đo cho kết quả 4 250 J; 4 310 J; 4 340 J ứng với 1 kg nước nóng thêm 1 °C. Tính giá trị trung bình.
= 4300 | J | (4250+4310+4340)/3
> (4 250 + 4 310 + 4 340) : 3 = 4 300 (J).
E Một ấm điện đun sôi 1,5 kg nước từ 25 °C (nước sôi ở 100 °C). Biết 1 kg nước nóng thêm 1 °C cần 4 200 J và bỏ qua hao phí. a) Tính năng lượng nhiệt nước nhận được. b) Ấm cung cấp 1 500 J mỗi giây. Sau bao lâu nước sôi?
> a) Độ tăng nhiệt độ: 100 − 25 = 75 (°C). Năng lượng: 1,5 · 4 200 · 75 = 472 500 (J).
> b) Thời gian: 472 500 : 1 500 = 315 (giây), tức là 5 phút 15 giây.
E Một nhóm đo được: 250 g nước, nhiệt độ từ 26 °C lên 36 °C, số chỉ joulemeter từ 0 đến 10 800 J. a) Tính năng lượng để 1 kg nước nóng thêm 1 °C theo kết quả này. b) So với 4 200 J, sai lệch bao nhiêu? Nêu một cách giảm sai lệch.
> a) 10 800 : 0,25 : 10 = 4 320 (J).
> b) Sai lệch: 4 320 − 4 200 = 120 (J), do một phần năng lượng truyền cho dụng cụ và không khí. Cách giảm: đậy kín nắp, dùng nhiệt lượng kế cách nhiệt tốt, khuấy đều.
E Đề xuất phương án dùng bộ dụng cụ trong bài để so sánh năng lượng cần làm nóng nước và dầu ăn.
> Cân 200 g nước và 200 g dầu ăn cho vào hai nhiệt lượng kế giống nhau, đo nhiệt độ ban đầu.
> Dùng dây nung giống nhau, đun từng chất cho tới khi nhiệt độ tăng thêm đúng 5 °C, khuấy đều, ghi số chỉ joulemeter.
> So sánh hai số jun. Chất nào cần nhiều jun hơn thì khó nóng lên hơn. Mỗi chất nên đo ba lần rồi lấy trung bình. Nước cần nhiều năng lượng hơn dầu.
""", hinh=dict(nlk=nlk(), dt=do_thi([(0, 0), (5, 4.2), (10, 8.4), (15, 12.6)], "Độ tăng nhiệt độ (°C)", "Q (kJ)", 16, 14, [0, 5, 10, 15], [4.2, 8.4, 12.6]).replace(">4.2<", ">4,2<").replace(">8.4<", ">8,4<").replace(">12.6<", ">12,6<"),
    d2=do_thi([(0, 20), (1, 25), (2, 30), (3, 35), (4, 40)], "Thời gian (phút)", "Nhiệt độ (°C)", 4.5, 45, [0, 1, 2, 3, 4], [10, 20, 30, 40])))
