# KHTN 8 (KNTT) - Bai 24
from khtn8_lib import *
from mach import S, mach, kh
import math
def dongho(chu_, vmax, buoc, nho, gt, w=230):
    """Mat dong ho do: thang 0..vmax, vach lon moi `buoc`, moi khoang lon chia `nho` phan, kim chi `gt`."""
    P = lambda v, r: (120 - r * math.cos(math.pi * (.1 + .8 * v / vmax)), 125 - r * math.sin(math.pi * (.1 + .8 * v / vmax)))
    g = hcn(5, 5, 230, 140, "#f8fafc", r=10); n = round(vmax / buoc * nho)
    for i in range(n + 1):
        v = vmax * i / n; a, b = P(v, 88), P(v, 72 if i % nho == 0 else 80)
        g += duong("M%.1f %.1fL%.1f %.1f" % (*a, *b), w=2 if i % nho == 0 else 1)
        if i % nho == 0: x, y = P(v, 101); g += chu(round(x, 1), round(y + 4, 1), f"{round(v, 2):g}".replace(".", ","), s=12)
    x, y = P(gt, 76); return svg(240, 150, g + duong(f"M120 125L{x:.1f} {y:.1f}", "#dc2626", 2.5) + tron(120, 125, 5) + chu(120, 100, chu_, s=18), w)
def machV(trong, o, w=340):
    """Mach pin + cong tac + den, them von ke: o='den' mac vao hai dau den, o='pin' mac vao hai cuc pin."""
    s = mach(tren=[("ampe", 90, ""), ("den", 220, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 235, "K")], w=w) if trong else ""
    x1, x2, y, yv = (180, 260, 45, 95) if o == "den" else (70, 150, 165, 112)
    v = duong(f"M{x1} {y}V{yv}H{(x1+x2)//2-14}M{(x1+x2)//2+14} {yv}H{x2}V{y}") + tron((x1 + x2) // 2, yv, 14, "#fff") + chu((x1 + x2) // 2, yv + 6, "V", s=17) + tron(x1, y, 3) + tron(x2, y, 3)
    return s.replace("</svg>", v + "</svg>")
META, KEY, PHIEU, BAI_TAP = doc(24, r"""
TEN Cường độ dòng điện và hiệu điện thế | ⚡
IC 🧭 | Cường độ dòng điện | Dòng điện mạnh hay yếu, đơn vị ampe (A)
IC 🔋 | Hiệu điện thế | Khả năng sinh ra dòng điện của nguồn, đơn vị vôn (V)
IC 🔧 | Ampe kế và vôn kế | Cách mắc, chọn thang đo và đọc số chỉ
PHAN I. Hình thành kiến thức
@ cd | Hoạt động 1. Cường độ dòng điện
de: Mạch điện gồm pin, biến trở, ampe kế, bóng đèn và công tắc đóng. Di chuyển con chạy của biến trở để đèn sáng mạnh dần, đồng thời đọc số chỉ của ampe kế.{{m1}}
a) Khi đèn sáng mạnh hơn, số chỉ của ampe kế [[lớn hơn|nhỏ hơn|không đổi]].
b) Số chỉ của ampe kế cho biết mức độ [[mạnh, yếu|nóng, lạnh|dài, ngắn]] của dòng điện. Đó là giá trị của [[cường độ dòng điện|hiệu điện thế|khối lượng dây dẫn]].
c) Cường độ dòng điện kí hiệu là [[I|U|A]], đơn vị là [[ampe (A)|vôn (V)|jun (J)]].
d) Đổi đơn vị: 1 A = [[1 000|100|10]] mA; 250 mA = [[0,25|2,5|25]] A.
ghi: Ghi nhớ: dòng điện càng mạnh thì cường độ dòng điện càng lớn. Dụng cụ đo cường độ dòng điện là ampe kế.
@ ak | Hoạt động 2. Mắc ampe kế
de: Quan sát lại mạch điện ở Hoạt động 1 rồi chọn cụm từ thích hợp.
a) Ampe kế được mắc [[nối tiếp với đèn|vào hai cực của pin|song song với đèn]] để dòng điện qua đèn cũng đi qua ampe kế.
b) Dòng điện đi vào ampe kế ở chốt [[dương (+)|âm (−)]] và đi ra ở chốt [[âm (−)|dương (+)]].
c) Trước khi đo, cần chọn ampe kế có thang đo [[lớn hơn giá trị cần đo|nhỏ hơn giá trị cần đo|tùy ý]].
d) Không được nối thẳng ampe kế vào hai cực của nguồn điện vì dòng điện sẽ [[rất lớn, làm hỏng ampe kế|rất nhỏ, không đo được|đổi chiều liên tục]].
@ hd | Hoạt động 3. Hiệu điện thế
de: Lần lượt dùng nguồn 1,5 V; 3 V; 4,5 V để thắp sáng cùng một bóng đèn (loại 6 V), các bộ phận khác giữ nguyên.
a) Nguồn có số vôn càng lớn thì đèn sáng càng [[mạnh|yếu]], cường độ dòng điện trong mạch càng [[lớn|nhỏ]].
b) Khả năng sinh ra dòng điện của nguồn điện được đo bằng [[hiệu điện thế|cường độ dòng điện|nhiệt độ]] giữa hai cực của nguồn.
c) Hiệu điện thế kí hiệu là [[U|I|V]], đơn vị là [[vôn (V)|ampe (A)|niutơn (N)]].
d) Đổi đơn vị: 1 kV = [[1 000|100|10 000]] V; 1 V = [[1 000|0,001|100]] mV.
ghi: Ghi nhớ: số vôn ghi trên pin còn mới cho biết hiệu điện thế giữa hai cực của pin khi chưa mắc vào mạch.
@ vk | Hoạt động 4. Mắc vôn kế
de: Trong mạch sau, vôn kế đo hiệu điện thế giữa hai đầu bóng đèn.{{m2}}
a) Vôn kế được mắc [[song song với đèn|nối tiếp với đèn|thay chỗ cho đèn]].
b) Chốt dương của vôn kế nối về phía cực [[dương|âm]] của nguồn điện.
c) Muốn đo hiệu điện thế của pin, ta nối hai chốt của vôn kế với [[hai cực của pin|hai đầu công tắc đóng|một cực của pin]].
d) Khác với ampe kế, vôn kế [[được phép|không được phép]] nối thẳng vào hai cực của pin.
PHAN II. Luyện tập
@ b1 | Bài 1. Dụng cụ nào, đại lượng nào?
de: Ghép mỗi nội dung với đại lượng tương ứng.
= Cho biết dòng điện mạnh hay yếu => Cường độ dòng điện
= Đo bằng vôn kế => Hiệu điện thế
= Có đơn vị là ampe => Cường độ dòng điện
= Số 220 V ghi trên ổ điện nói về => Hiệu điện thế
= Đo bằng ampe kế => Cường độ dòng điện
= Cho biết khả năng sinh ra dòng điện của pin => Hiệu điện thế
@ b2 | Bài 2. Đổi đơn vị
de: Chọn kết quả đúng.
a) 0,35 A = [[350|35|3,5]] mA
b) 1 200 mA = [[1,2|12|0,12]] A
c) 6 kV = [[6 000|600|60]] V
d) 450 mV = [[0,45|4,5|45]] V
e) 0,02 A = [[20|2|200]] mA
@ b3 | Bài 3. Đọc số chỉ
de: Đọc số chỉ của hai dụng cụ đo dưới đây.{{dA}}{{dV}}
a) Dụng cụ thứ nhất là [[ampe kế|vôn kế]], giới hạn đo là [[1 A|0,1 A|5 A]], độ chia nhỏ nhất là [[0,05 A|0,2 A|0,1 A]], kim chỉ [[0,65 A|0,6 A|0,7 A]].
b) Dụng cụ thứ hai là [[vôn kế|ampe kế]], giới hạn đo là [[6 V|3 V|1 V]], độ chia nhỏ nhất là [[0,2 V|1 V|0,5 V]], kim chỉ [[4,4 V|4,2 V|4,8 V]].
ghi: Cách làm: độ chia nhỏ nhất bằng khoảng cách giữa hai vạch lớn chia cho số khoảng nhỏ. Khi đọc, mắt nhìn vuông góc với mặt đồng hồ.
@ b4 | Bài 4. Tìm lỗi sai
de: Bạn Khôi muốn đo cường độ dòng điện qua đèn. Khôi nối hai chốt của ampe kế vào hai đầu bóng đèn rồi đóng công tắc. Khôi sai ở đâu? Hậu quả là gì? Sửa thế nào?
mau: Khôi mắc ampe kế song song với đèn là sai. Ampe kế hầu như không cản trở dòng điện nên dòng điện đi qua ampe kế rất lớn, đèn có thể không sáng, ampe kế và pin dễ hỏng.
mau: Sửa lại: ngắt công tắc, mắc ampe kế nối tiếp với đèn, chốt dương của ampe kế nối về phía cực dương của nguồn điện.
PHAN III. Vận dụng
@ vd | Bài 5. Chọn nguồn điện an toàn
de: Một bóng đèn có ghi 3 V. Em có các nguồn điện 1,5 V; 3 V; 12 V. Em chọn nguồn nào để đèn sáng bình thường? Chuyện gì xảy ra nếu dùng hai nguồn còn lại?
mau: Chọn nguồn 3 V vì số vôn ghi trên đèn cho biết hiệu điện thế cần đặt vào hai đầu đèn để đèn sáng bình thường.
mau: Dùng nguồn 1,5 V thì đèn sáng yếu hoặc không sáng. Dùng nguồn 12 V thì cường độ dòng điện quá lớn, dây tóc nóng quá mức và đứt (đèn cháy).
=== cb | Bài tập cơ bản | Cơ bản | 35
? Cường độ dòng điện cho biết điều gì?
+ Mức độ mạnh, yếu của dòng điện
- Chiều dài của dây dẫn trong mạch
- Chiều chuyển động của electron
- Khối lượng của nguồn điện
> Dòng điện càng mạnh thì cường độ dòng điện càng lớn.
? Đơn vị đo cường độ dòng điện là
+ ampe (A)
- vôn (V)
- niutơn (N)
- paxcan (Pa)
> Ampe (A) là đơn vị đo cường độ dòng điện. Vôn là đơn vị đo hiệu điện thế, niutơn đo lực, paxcan đo áp suất.
? Dụng cụ nào dùng để đo hiệu điện thế?
+ Vôn kế
- Ampe kế
- Lực kế
- Nhiệt kế
> Vôn kế đo hiệu điện thế. Trên mặt đồng hồ của vôn kế có ghi chữ V hoặc mV.
? Kí hiệu nào sau đây biểu diễn ampe kế trong sơ đồ mạch điện?
+ {{kA}}
- {{kV}}
- {{kD}}
- {{kR}}
> Ampe kế được kí hiệu bằng vòng tròn có chữ A bên trong.
? Đổi 0,5 A ra miliampe ta được
+ 500 mA
- 50 mA
- 5 mA
- 5 000 mA
> 1 A = 1 000 mA nên 0,5 · 1 000 = 500 (mA).
? Hiệu điện thế 1 500 V bằng
+ 1,5 kV
- 15 kV
- 0,15 kV
- 150 kV
> 1 kV = 1 000 V nên 1 500 : 1 000 = 1,5 (kV).
? Muốn đo cường độ dòng điện chạy qua một bóng đèn, ta mắc ampe kế
+ nối tiếp với bóng đèn
- song song với bóng đèn
- vào hai cực của nguồn điện
- ở bên ngoài mạch điện
> Mắc nối tiếp thì dòng điện qua đèn cũng chính là dòng điện qua ampe kế.
? Khi dùng vôn kế đo hiệu điện thế giữa hai đầu bóng đèn, cần mắc vôn kế
+ song song với bóng đèn
- nối tiếp với bóng đèn
- thay cho bóng đèn
- thay cho công tắc
> Hai chốt của vôn kế nối với hai đầu bóng đèn, tức là mắc song song với đèn.
? Trên một viên pin còn mới có ghi 1,5 V. Số đó cho biết
+ hiệu điện thế giữa hai cực của pin khi chưa mắc vào mạch
- cường độ dòng điện do pin tạo ra trong mọi mạch điện
- thời gian sử dụng của pin tính bằng giờ
- khối lượng của chất có trong pin
> Số vôn trên nguồn điện là hiệu điện thế giữa hai cực của nguồn khi chưa mắc vào mạch.
? Trong cùng một mạch điện, khi đèn sáng mạnh hơn thì số chỉ của ampe kế
+ tăng lên
- giảm đi
- không đổi
- bằng 0
> Dòng điện mạnh hơn làm đèn sáng mạnh hơn, số chỉ ampe kế lớn hơn.
? Một học sinh đo được số chỉ 0,3 A. Học sinh đó đã đo
+ cường độ dòng điện
- hiệu điện thế
- nhiệt độ của đèn
- thời gian thắp sáng
> A (ampe) là đơn vị của cường độ dòng điện.
? Cần đo dòng điện có cường độ khoảng 0,25 A. Nên chọn ampe kế có giới hạn đo nào?
+ 0,5 A
- 0,1 A
- 10 mA
- 100 A
> Giới hạn đo phải lớn hơn 0,25 A. Ampe kế 100 A cũng đo được trị số này nhưng vạch chia quá thô nên kém chính xác.
? Dòng điện đi vào ampe kế ở chốt nào?
+ Chốt dương (+)
- Chốt âm (−)
- Chốt nào cũng được
- Không đi qua chốt nào
> Chốt dương của ampe kế nối về phía cực dương của nguồn điện, dòng điện đi vào ở chốt dương và đi ra ở chốt âm.
? Khi chưa mắc vào mạch, hiệu điện thế giữa hai cực của một viên pin còn mới
+ khác 0
- luôn bằng 0
- bằng 0 vì chưa có dòng điện
- luôn bằng 220 V
> Giữa hai cực của nguồn điện luôn có một hiệu điện thế, kể cả khi chưa có dòng điện.
? Hiệu điện thế của mạng điện dùng trong các gia đình ở Việt Nam là
+ 220 V
- 22 V
- 1,5 V
- 12 V
> Mạng điện gia đình ở Việt Nam có hiệu điện thế 220 V, rất nguy hiểm khi chạm phải.
? Nối lần lượt cùng một bóng đèn 6 V với các nguồn 1,5 V; 3 V; 4,5 V; 6 V. Đèn sáng mạnh nhất với nguồn
+ 6 V
- 4,5 V
- 3 V
- 1,5 V
> Hiệu điện thế càng lớn thì dòng điện qua đèn càng mạnh. Nguồn 6 V đúng bằng số vôn ghi trên đèn nên đèn sáng bình thường.
T Xét mạch điện sau, các đèn và dụng cụ còn tốt.{{m2}}
+ Ampe kế được mắc nối tiếp với đèn Đ. | Ampe kế và đèn nằm trên cùng một vòng mạch.
+ Vôn kế được mắc song song với đèn Đ. | Hai chốt của vôn kế nối với hai đầu đèn.
- Số chỉ của vôn kế là cường độ dòng điện qua đèn. | Vôn kế cho biết hiệu điện thế giữa hai đầu đèn.
- Khi mở công tắc K, ampe kế vẫn chỉ như cũ. | Mạch hở thì không có dòng điện, ampe kế chỉ số 0.
T Xét các phát biểu về đơn vị đo.
+ 1 A = 1 000 mA. | Mili nghĩa là một phần nghìn.
- 25 mA = 0,25 A. | 25 : 1 000 = 0,025 (A).
+ 0,4 kV = 400 V. | 0,4 · 1 000 = 400 (V).
- Vôn là đơn vị đo cường độ dòng điện. | Vôn là đơn vị đo hiệu điện thế.
T Xét nguồn điện và hiệu điện thế.
+ Nguồn điện tạo ra hiệu điện thế giữa hai cực của nó. | Nhờ hiệu điện thế này mà có dòng điện trong mạch kín.
+ Số vôn của nguồn càng lớn thì khả năng sinh ra dòng điện càng mạnh. | Vì thế với cùng một đèn, nguồn có số vôn lớn hơn làm đèn sáng mạnh hơn.
- Giữa hai đầu bóng đèn chưa mắc vào mạch có hiệu điện thế 3 V nếu đèn ghi 3 V. | Đèn không phải nguồn điện. Khi chưa mắc vào mạch, hiệu điện thế giữa hai đầu đèn bằng 0.
- Muốn đo hiệu điện thế của pin phải dùng ampe kế. | Phải dùng vôn kế. Nối ampe kế thẳng vào pin sẽ làm hỏng ampe kế.
E Nêu kí hiệu, đơn vị và dụng cụ đo của cường độ dòng điện và hiệu điện thế.
> Cường độ dòng điện: kí hiệu I, đơn vị ampe (A), đo bằng ampe kế.
> Hiệu điện thế: kí hiệu U, đơn vị vôn (V), đo bằng vôn kế.
E Đổi đơn vị: a) 0,08 A = ? mA; b) 2 500 mA = ? A; c) 35 kV = ? V; d) 90 mV = ? V.
> a) 0,08 · 1 000 = 80 (mA).
> b) 2 500 : 1 000 = 2,5 (A).
> c) 35 · 1 000 = 35 000 (V).
> d) 90 : 1 000 = 0,09 (V).
E Nêu hai điểm khác nhau khi mắc ampe kế và vôn kế vào mạch điện có một bóng đèn.
> Ampe kế mắc nối tiếp với đèn, vôn kế mắc song song với đèn.
> Ampe kế không được nối thẳng vào hai cực của nguồn điện, còn vôn kế thì được.
> Điểm giống nhau là chốt dương của cả hai dụng cụ đều nối về phía cực dương của nguồn điện.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Kim của ampe kế trong hình chỉ giá trị nào?{{dA}}
+ 0,65 A
- 0,6 A
- 0,63 A
- 6,5 A
> Từ 0,6 đến 0,8 có 4 khoảng nhỏ nên mỗi khoảng là 0,2 : 4 = 0,05 (A). Kim chỉ sau vạch 0,6 một khoảng nhỏ: 0,6 + 0,05 = 0,65 (A).
? Kim của vôn kế trong hình chỉ giá trị nào?{{dV}}
+ 4,4 V
- 4,2 V
- 4,1 V
- 44 V
> Mỗi vạch lớn cách nhau 1 V và được chia 5 khoảng nên mỗi khoảng là 1 : 5 = 0,2 (V). Kim ở vạch nhỏ thứ hai sau vạch số 4. Kết quả là 4 + 2 · 0,2 = 4,4 (V).
? Trong sơ đồ nào vôn kế đo hiệu điện thế giữa hai cực của pin khi mạch kín?
+ {{vp}}
- {{vd}}
- {{k1}}
- {{k2}}
> Hai chốt của vôn kế phải nối với hai cực của pin. Ở sơ đồ còn lại có vôn kế, vôn kế nối vào hai đầu đèn. Hai sơ đồ khác không có vôn kế.
? Trên ampe kế có hai thang đo 0,6 A và 3 A. Để đo dòng điện khoảng 0,8 A, em chọn
+ thang 3 A
- thang 0,6 A
- thang nào cũng được
- không thang nào dùng được
> Dòng 0,8 A lớn hơn 0,6 A nên thang 0,6 A không đủ. Thang 3 A đo được.
? Chưa biết độ lớn dòng điện cần đo, ampe kế có nhiều thang. Nên làm thế nào?
+ Bắt đầu từ thang lớn nhất rồi giảm dần
- Bắt đầu từ thang nhỏ nhất rồi tăng dần
- Nối ampe kế vào hai cực pin để thử
- Bỏ qua thang đo, chỉ cần đọc kim
> Bắt đầu từ thang lớn nhất để dòng điện không vượt quá giới hạn đo, tránh hỏng ampe kế.
? Dòng điện 70 mA trở lên đi qua tim người có thể làm tim ngừng đập. Dòng điện nào sau đây đã vượt mức đó?
+ 0,1 A
- 0,01 A
- 0,05 A
- 50 mA
> 0,1 A = 100 mA, lớn hơn 70 mA. Các giá trị còn lại là 10 mA, 50 mA và 50 mA.
? Một đèn LED hoạt động bình thường với dòng điện không quá 20 mA. Đo được dòng qua đèn là 0,018 A. Nhận xét nào đúng?
+ Đèn an toàn vì 18 mA nhỏ hơn 20 mA
- Đèn sẽ hỏng vì 180 mA lớn hơn 20 mA
- Đèn sẽ hỏng vì 0,018 A lớn hơn 20 mA
- Không so sánh được vì khác đơn vị
> 0,018 · 1 000 = 18 (mA), nhỏ hơn 20 mA nên đèn hoạt động an toàn.
? Kim của một ampe kế chưa mắc vào mạch chỉ 0,1 A. Trước khi đo cần
+ chỉnh kim về vạch số 0
- cộng thêm 0,1 A vào kết quả
- mắc ampe kế song song với đèn
- đổi chốt dương và chốt âm
> Kim phải chỉ đúng số 0 khi chưa có dòng điện, nếu không kết quả đo bị sai lệch.
? Mắc ampe kế vào mạch kín, kim quay ngược về bên trái vạch số 0. Nguyên nhân là
+ mắc nhầm chốt dương và chốt âm
- dòng điện quá yếu
- dây dẫn quá dài
- đèn bị đứt dây tóc
> Dòng điện đi vào ở chốt âm nên kim quay ngược. Cần đổi lại hai chốt.
? Một bóng đèn ghi 12 V được nối với nguồn 6 V. Kết quả là
+ đèn sáng yếu hơn bình thường
- đèn sáng bình thường
- đèn bị cháy ngay
- đèn sáng mạnh hơn bình thường
> Hiệu điện thế nhỏ hơn số vôn ghi trên đèn nên dòng điện qua đèn nhỏ, đèn sáng yếu.
? Bảng số liệu đo với cùng một đèn: U = 1,5 V thì I = 0,15 A; U = 3 V thì I = 0,25 A; U = 4,5 V thì I = 0,32 A. Nhận xét nào đúng?
+ U tăng thì I tăng
- U tăng thì I giảm
- I không phụ thuộc vào U
- U gấp đôi thì I cũng gấp đôi
> Cường độ dòng điện tăng theo hiệu điện thế. Khi U từ 1,5 V lên 3 V (gấp đôi), I chỉ tăng từ 0,15 A lên 0,25 A, chưa gấp đôi.
? Một chiếc điều khiển ti vi dùng hai pin 1,5 V nối tiếp (cực dương pin này nối cực âm pin kia). Hiệu điện thế của bộ pin là
+ 3 V
- 1,5 V
- 0,75 V
- 2,25 V
> Hai pin nối tiếp: 1,5 + 1,5 = 3 (V).
T Bạn Ngân đo dòng điện qua một bóng đèn bằng ampe kế có giới hạn đo 1 A, độ chia nhỏ nhất 0,05 A.
+ Ngân có thể đo được dòng điện 0,45 A. | 0,45 A nhỏ hơn 1 A và trùng với một vạch chia (9 vạch).
- Ngân có thể đo chính xác dòng điện 1,4 A. | 1,4 A vượt quá giới hạn đo.
+ Khi kim lệch 7 vạch nhỏ tính từ số 0, dòng điện là 0,35 A. | 7 · 0,05 = 0,35 (A).
- Kết quả 0,72 A đọc được đúng bằng một vạch chia của ampe kế này. | Các vạch gần nhất là 0,70 A và 0,75 A.
T Ba bạn đo hiệu điện thế của ba viên pin loại 1,5 V: pin X được 1,52 V; pin Y được 1,48 V; pin Z được 0,9 V.
+ Pin Z đã dùng lâu hoặc sắp hết điện. | Hiệu điện thế của pin Z thấp hơn nhiều so với 1,5 V.
+ Pin X và Y còn dùng tốt. | Hai số đo xấp xỉ 1,5 V.
- Ba bạn đã dùng ampe kế để đo. | Kết quả có đơn vị vôn nên dụng cụ đo là vôn kế.
- Dùng pin Z thì đèn sáng mạnh hơn pin X. | Hiệu điện thế nhỏ hơn thì dòng điện yếu hơn, đèn sáng yếu hơn.
T Xét an toàn khi chọn nguồn điện.
+ Học sinh chỉ nên làm thí nghiệm với nguồn điện có hiệu điện thế nhỏ, ví dụ pin. | Hiệu điện thế dưới 40 V ít nguy hiểm hơn, pin trong lớp học thường chỉ vài vôn.
- Cắm thiết bị ghi 110 V vào ổ 220 V thì thiết bị chạy bình thường. | Hiệu điện thế gấp đôi mức cho phép, thiết bị dễ cháy hỏng.
- Có thể cắm vôn kế loại 15 V vào ổ điện 220 V để đo. | 220 V vượt xa giới hạn đo, rất nguy hiểm.
+ Cần đọc số vôn ghi trên thiết bị trước khi nối với nguồn. | Để chọn nguồn phù hợp, tránh làm hỏng thiết bị.
S Đổi 0,125 A ra miliampe.
= 125 | mA | 0.125*1000
> 0,125 · 1 000 = 125 (mA).
S Một vôn kế có giới hạn đo 15 V, từ 0 đến 15 V chia đều thành 30 khoảng nhỏ. Độ chia nhỏ nhất của vôn kế là bao nhiêu vôn?
= 0,5 | V | 15/30
> 15 : 30 = 0,5 (V).
S Một vôn kế có độ chia nhỏ nhất 0,5 V, kim lệch 17 khoảng nhỏ so với vạch 0. Hiệu điện thế đo được là bao nhiêu?
= 8,5 | V | 17*0.5
> 17 · 0,5 = 8,5 (V).
S Một đèn pin dùng 4 pin 1,5 V mắc nối tiếp. Hiệu điện thế của bộ pin là bao nhiêu?
= 6 | V | 4*1.5
> 4 · 1,5 = 6 (V).
E Vẽ sơ đồ mạch điện gồm pin, công tắc đóng, bóng đèn, ampe kế đo dòng điện qua đèn và vôn kế đo hiệu điện thế giữa hai đầu đèn.
> {{m2}}Ampe kế nối tiếp với đèn, vôn kế nối vào hai đầu đèn. Chốt dương của hai dụng cụ nối về phía cực dương của pin.
E Có một viên pin không rõ còn dùng được hay không, một vôn kế và dây nối. Em kiểm tra viên pin bằng cách nào?
> Đọc số vôn ghi trên vỏ pin, ví dụ 1,5 V. Chọn vôn kế có giới hạn đo lớn hơn số đó.
> Nối chốt dương của vôn kế với cực dương, chốt âm với cực âm của pin rồi đọc số chỉ.
> Số chỉ xấp xỉ 1,5 V: pin còn tốt. Số chỉ thấp hơn nhiều: pin yếu, nên thay.
E Trên bóng đèn nhà Mai ghi 220 V, trên đèn pin của Mai ghi 3 V. Mai định lắp bóng đèn pin vào ổ điện trong nhà "cho sáng hơn". Em hãy khuyên Mai.
> Không được làm như vậy. Hiệu điện thế 220 V lớn gấp hơn 70 lần mức 3 V của bóng đèn pin nên dòng điện qua đèn rất lớn, đèn cháy, nổ ngay và có thể gây bỏng, điện giật, chập điện.
> Cần dùng thiết bị đúng với hiệu điện thế ghi trên nó.
E Một bạn mắc mạch gồm pin 3 V, công tắc và bóng đèn 3 V. Khi công tắc mở, bạn đo hiệu điện thế giữa hai cực của pin được 3 V và giữa hai đầu đèn được 0 V. Hãy giải thích.
> Giữa hai cực của pin luôn có hiệu điện thế dù mạch hở, nên vôn kế chỉ 3 V.
> Công tắc mở thì mạch hở, không có dòng điện chạy qua đèn. Đèn không phải nguồn điện nên hiệu điện thế giữa hai đầu đèn bằng 0.
""", hinh=dict(m1=mach(tren=[("ampe", 100, ""), ("den", 220, "Đ")], duoi=[("pin", 90, "3 V"), ("bientro", 170, "biến trở"), ("ctdong", 250, "K")]),
    m2=machV(1, "den"), vp=machV(1, "pin", 230), vd=machV(1, "den", 230), k1=mach(tren=[("ampe", 90, ""), ("den", 220, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 235, "K")], w=230),
    k2=mach(tren=[("den", 170, "Đ")], duoi=[("pin", 110, ""), ("ampe", 235, "")], w=230),
    dA=dongho("A", 1, .2, 4, .65), dV=dongho("V", 6, 1, 5, 4.4), kA=kh("ampe"), kV=kh("von"), kD=kh("den"), kR=kh("dientro")))
