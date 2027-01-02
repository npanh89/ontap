from thpt import bai
B = bai("sinh10", 16, "Chu kì tế bào và nguyên phân", "🔄", """
🔄 | Chu kì tế bào | Kì trung gian (G1, S, G2) và pha M
🚦 | Điểm kiểm soát | G1/S, G2/M và thoi phân bào
🧬 | Nguyên phân | Bốn kì, kết quả và ý nghĩa
🎗️ | Bệnh ung thư | Cơ sở khoa học, cách phòng tránh
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Chu kì tế bào
Quan sát sơ đồ chu kì tế bào ở sinh vật nhân thực.<br>{{chu_ki()}}
: a) Chu kì tế bào là khoảng thời gian từ khi tế bào [[được sinh ra, lớn lên đến khi phân chia thành hai tế bào con|bắt đầu nguyên phân đến khi kết thúc nguyên phân|được sinh ra đến khi chết đi]].
: b) Kì trung gian gồm ba pha theo thứ tự [[G1, S, G2|G1, G2, S|S, G1, G2]].
: c) Giai đoạn phân chia nhân và phân chia tế bào chất là pha [[M|S|G2]].
: d) Phần lớn thời gian của chu kì tế bào thuộc về [[kì trung gian|kì giữa|kì cuối]].
! chu kì tế bào gồm kì trung gian (G1, S, G2) và pha phân bào (M).
@ Hoạt động 2. Việc diễn ra ở từng pha
% G1 | S | G2 | M
* Tế bào sinh trưởng, tăng kích thước, hình thành thêm các bào quan :: G1
* DNA nhân đôi, nhiễm sắc thể từ dạng đơn thành dạng kép :: S
* Tổng hợp các protein tham gia hình thành thoi phân bào :: G2
* Phân chia nhân và phân chia tế bào chất :: M
! nhiễm sắc thể kép gồm hai chromatid (nhiễm sắc tử) chị em dính nhau ở tâm động.
@ Hoạt động 3. Ba điểm kiểm soát chính
% Điểm G1/S | Điểm G2/M | Điểm kiểm soát thoi phân bào
* Quyết định tế bào có nhân đôi DNA hay không :: Điểm G1/S
* Kiểm tra DNA đã nhân đôi xong, sai hỏng đã được sửa chưa :: Điểm G2/M
* Kiểm tra các nhiễm sắc thể đã gắn đủ với vi ống của thoi chưa :: Điểm kiểm soát thoi phân bào
! nhờ các điểm kiểm soát, tế bào chỉ bước sang giai đoạn sau khi giai đoạn trước đã hoàn tất đúng.
@ Hoạt động 4. Các kì của nguyên phân
Hình vẽ tế bào 2n = 4 ở bốn kì khác nhau.<br>{{cac_ki(("sau","Hình 1"),("dau","Hình 2"),("cuoi","Hình 3"),("giua","Hình 4"))}}
% Kì đầu | Kì giữa | Kì sau | Kì cuối
* Hình 1. Hai chromatid tách nhau, đi về hai cực :: Kì sau
* Hình 2. NST co xoắn, màng nhân tiêu biến dần :: Kì đầu
* Hình 3. Hai nhân mới hình thành :: Kì cuối
* Hình 4. NST co xoắn cực đại, xếp một hàng ở mặt phẳng xích đạo :: Kì giữa
! thứ tự đúng: kì đầu, kì giữa, kì sau, kì cuối.
@ Hoạt động 5. Phân chia tế bào chất và kết quả
: a) Ở tế bào thực vật, tế bào chất phân chia nhờ [[hình thành vách ngăn ở mặt phẳng xích đạo|màng tế bào co thắt ở giữa|tế bào mẹ nảy chồi]].
: b) Ở tế bào động vật, tế bào chất phân chia nhờ [[màng tế bào co thắt dần ở vùng giữa|hình thành vách ngăn cellulose|màng nhân phân đôi]].
: c) Từ một tế bào mẹ 2n, qua một lần nguyên phân tạo ra [[hai tế bào con 2n|hai tế bào con n|bốn tế bào con n]].
! hai tế bào con có bộ nhiễm sắc thể giống nhau và giống tế bào mẹ.
@@ II. Luyện tập
@ Bài 1. Số NST, số chromatid, số tâm động
Một tế bào sinh dưỡng của ruồi giấm (2n = 8) đang nguyên phân.
: a) Ở kì giữa, tế bào có [[8 NST kép|16 NST đơn|8 NST đơn]], [[16|8|0]] chromatid và [[8|16|4]] tâm động.
: b) Ở kì sau, tế bào có [[16 NST đơn|8 NST kép|8 NST đơn]], [[0|16|8]] chromatid và [[16|8|32]] tâm động.
! đếm số tâm động là biết số NST. NST đơn thì không còn tính chromatid.
@ Bài 2. Tính số tế bào con
: a) Một tế bào nguyên phân liên tiếp 4 lần tạo ra [[16|8|4|32]] tế bào con.
: b) 5 tế bào cùng nguyên phân 3 lần tạo ra [[40|15|30|80]] tế bào con.
! k lần nguyên phân từ a tế bào tạo ra a · 2ᵏ tế bào con.
@ Bài 3. U lành tính hay u ác tính?
% U lành tính | U ác tính
* Khối u nằm yên ở một vị trí, không phát tán :: U lành tính
* Tế bào tách khỏi vị trí ban đầu, di chuyển và tạo khối u mới :: U ác tính
* Còn gọi là ung thư :: U ác tính
@w Bài 4. Vì sao NST phải co xoắn trước khi phân chia và dãn xoắn sau khi phân chia xong?
Trả lời trong 3 đến 4 dòng.
> NST co xoắn giúp thu gọn chiều dài, nhờ đó khi di chuyển về hai cực chúng không bị rối và không bị đứt gãy. Sau khi phân chia, NST dãn xoắn để các enzyme tiếp cận được DNA, thực hiện phiên mã và nhân đôi DNA ở chu kì sau.
@@ III. Vận dụng
@w Bài 5. Phòng tránh ung thư
Nêu cơ sở khoa học của bệnh ung thư và bốn việc em cùng gia đình có thể làm để giảm nguy cơ mắc bệnh.
> Cơ sở: đột biến làm hỏng cơ chế điều hòa phân bào, tế bào phân chia mất kiểm soát tạo khối u; tế bào ác tính có thể di căn.<br>Ví dụ việc nên làm: không hút thuốc và tránh khói thuốc; không ăn thực phẩm mốc; hạn chế rượu bia; tập thể dục đều; che chắn khi trời nắng gắt; tiêm vaccine viêm gan B, HPV; khám sức khỏe định kì.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Chu kì tế bào ở sinh vật nhân thực gồm hai giai đoạn chính là
= kì trung gian và pha phân bào (M)
- pha G1 và pha G2
- kì đầu và kì cuối
- phân chia nhân và phân chia tế bào chất
> Kì trung gian lại gồm ba pha G1, S, G2.
? Trình tự các pha trong kì trung gian là
= G1 → S → G2
- S → G1 → G2
- G2 → S → G1
- G1 → G2 → S
> G1: sinh trưởng; S: nhân đôi DNA; G2: chuẩn bị phân bào.
? DNA và nhiễm sắc thể nhân đôi ở pha
= S
- G1
- G2
- M
> S là pha tổng hợp DNA (synthesis).
? Hoạt động chủ yếu của tế bào ở pha G1 là
= sinh trưởng, hình thành thêm các bào quan
- nhân đôi DNA và nhiễm sắc thể
- phân chia nhiễm sắc thể về hai cực
- phân chia tế bào chất tạo hai tế bào con
> G1 là pha tế bào tăng kích thước và tích lũy các chất.
? Trong nguyên phân, nhiễm sắc thể co xoắn cực đại và xếp thành một hàng ở mặt phẳng xích đạo vào
= kì giữa
- kì đầu
- kì sau
- kì cuối
> Kì giữa là lúc dễ quan sát hình thái NST nhất.
? Sự kiện đặc trưng của kì sau nguyên phân là
= hai chromatid chị em tách nhau, di chuyển về hai cực
- màng nhân và hạch nhân tiêu biến
- nhiễm sắc thể kép xếp một hàng ở mặt phẳng xích đạo
- nhiễm sắc thể dãn xoắn, màng nhân xuất hiện
> Sau khi tách, mỗi chromatid trở thành một NST đơn.
? Màng nhân và hạch nhân xuất hiện trở lại ở
= kì cuối
- kì đầu
- kì giữa
- kì sau
> Ở kì cuối hình thành hai nhân mới.
? Từ một tế bào mẹ, qua một lần nguyên phân tạo ra
= hai tế bào con có bộ NST giống tế bào mẹ
- hai tế bào con có bộ NST giảm một nửa
- bốn tế bào con có bộ NST giống tế bào mẹ
- bốn tế bào con có bộ NST giảm một nửa
> Nguyên phân còn gọi là phân bào nguyên nhiễm.
? Ở tế bào thực vật, tế bào chất phân chia bằng cách
= hình thành vách ngăn ở mặt phẳng xích đạo
- màng sinh chất co thắt từ ngoài vào
- nảy chồi ở một phía của tế bào
- màng nhân thắt lại ở giữa
> Thành tế bào cứng nên tế bào thực vật không co thắt được.
? Thoi phân bào có vai trò
= giúp nhiễm sắc thể di chuyển về hai cực
- cung cấp năng lượng cho tế bào
- nhân đôi nhiễm sắc thể
- tổng hợp protein cho tế bào
> Vi ống của thoi gắn vào tâm động và kéo NST.
? Nguyên phân xảy ra ở loại tế bào nào sau đây?
= Tế bào sinh dưỡng và tế bào sinh dục sơ khai
- Chỉ ở tế bào sinh dục chín
- Chỉ ở tế bào vi khuẩn
- Ở mọi tế bào đã biệt hóa hoàn toàn
> Tế bào sinh dục chín thực hiện giảm phân; vi khuẩn phân đôi.
? Điểm kiểm soát G1/S có vai trò
= quyết định tế bào có bước vào nhân đôi DNA hay không
- kiểm tra thoi phân bào đã gắn với tâm động chưa
- kiểm tra tế bào chất đã phân chia đều chưa
- kiểm tra màng nhân đã xuất hiện lại chưa
> Không đủ điều kiện thì tế bào không bước vào pha S.
? Bệnh ung thư là bệnh liên quan tới
= sự tăng sinh không kiểm soát của tế bào
- sự thiếu hụt tế bào hồng cầu
- sự nhiễm khuẩn cấp tính ở da
- sự giảm số lần phân bào của mọi tế bào
> Cơ chế điều hòa phân bào bị hỏng do đột biến gene.
? Hiện tượng tế bào ung thư tách khỏi khối u ban đầu, di chuyển và tạo khối u mới ở nơi khác gọi là
= di căn
- biệt hóa
- tái sinh
- nảy chồi
> Di căn là đặc điểm của u ác tính.
? Yếu tố nào sau đây KHÔNG phải tác nhân làm tăng nguy cơ ung thư?
= Tập thể dục đều đặn
- Khói thuốc lá
- Tia tử ngoại
- Độc tố trong thực phẩm mốc
> Rèn luyện thể dục giúp phòng bệnh.
?ds Xét chu kì tế bào ở sinh vật nhân thực.
+ Kì trung gian thường dài hơn pha M. > Tế bào cần thời gian sinh trưởng và nhân đôi DNA.
- Mọi loại tế bào trong một cơ thể đều có thời gian chu kì bằng nhau. > Thời gian chu kì khác nhau tùy loại tế bào.
+ Sau pha S, mỗi nhiễm sắc thể gồm hai chromatid chị em. > Hai chromatid dính nhau ở tâm động.
- Ở pha G2, nhiễm sắc thể ở trạng thái đơn. > NST đã nhân đôi ở pha S nên ở G2 là NST kép.
?ds Quan sát hình vẽ tế bào của một loài đang nguyên phân.<br>{{cac_ki(("giua","Tế bào X"),("sau","Tế bào Y"))}}
+ Tế bào X đang ở kì giữa. > NST kép xếp một hàng ở mặt phẳng xích đạo.
+ Tế bào Y đang ở kì sau. > Các NST đơn đang đi về hai cực.
- Bộ nhiễm sắc thể của loài là 2n = 8. > Tế bào X có 4 NST kép nên 2n = 4.
- Tế bào Y có 8 chromatid. > Ở kì sau chỉ còn NST đơn: 8 NST đơn, 0 chromatid.
?ds Xét ý nghĩa của nguyên phân.
+ Nguyên phân giúp cơ thể đa bào lớn lên. > Nhờ tăng số lượng tế bào.
+ Nguyên phân giúp thay thế các tế bào già, tế bào bị tổn thương. > Ví dụ da liền lại sau vết xước.
- Nguyên phân tạo ra các tế bào con đa dạng về di truyền. > Các tế bào con giống nhau và giống tế bào mẹ.
+ Nguyên phân là cơ sở của sinh sản vô tính ở sinh vật nhân thực. > Ví dụ giâm cành, sinh sản của nấm men.
?tl Trình bày diễn biến bốn kì của nguyên phân.
> Kì đầu: NST kép co xoắn, màng nhân và hạch nhân tiêu biến, thoi phân bào hình thành.<br>Kì giữa: NST kép co xoắn cực đại, xếp một hàng ở mặt phẳng xích đạo, vi ống gắn vào hai phía của tâm động.<br>Kì sau: hai chromatid của mỗi NST kép tách nhau thành hai NST đơn, di chuyển về hai cực.<br>Kì cuối: NST dãn xoắn, màng nhân và hạch nhân xuất hiện, thoi phân bào tiêu biến, tạo hai nhân mới.
?tl Phân chia tế bào chất ở tế bào động vật và tế bào thực vật khác nhau thế nào? Vì sao?
> Tế bào động vật: màng tế bào co thắt dần ở vùng giữa, chia tế bào thành hai. Tế bào thực vật: hình thành vách ngăn ở mặt phẳng xích đạo, phát triển ra phía thành tế bào.<br>Nguyên nhân: tế bào thực vật có thành cellulose cứng nên không co thắt được.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Ở loài có 2n = 46, số nhiễm sắc thể trong một tế bào ở kì sau của nguyên phân là
= 92 NST đơn
- 46 NST kép
- 46 NST đơn
- 92 NST kép
> Ở kì sau, 46 NST kép tách thành 46 · 2 = 92 NST đơn.
? Ở loài có 2n = 24, số chromatid trong một tế bào ở kì giữa nguyên phân là
= 48
- 24
- 12
- 0
> 24 NST kép, mỗi NST kép có 2 chromatid: 24 · 2 = 48.
? Một tế bào có hàm lượng DNA trong nhân ở pha G1 là 6 pg. Hàm lượng DNA trong nhân ở pha G2 là
= 12 pg
- 6 pg
- 3 pg
- 24 pg
> DNA nhân đôi ở pha S nên ở G2 gấp đôi G1.
? Chất colchicine ngăn cản sự hình thành thoi phân bào. Tế bào đang nguyên phân được xử lí colchicine sẽ
= không phân li được nhiễm sắc thể về hai cực
- không nhân đôi được nhiễm sắc thể
- không co xoắn được nhiễm sắc thể
- phân chia nhanh hơn bình thường
> Không có thoi, NST đã nhân đôi không về hai cực, có thể tạo tế bào 4n.
? Muốn quan sát và đếm số lượng, hình dạng nhiễm sắc thể rõ nhất, nên chọn tế bào đang ở
= kì giữa
- kì đầu
- kì cuối
- kì trung gian
> Lúc này NST co xoắn cực đại và xếp trên một mặt phẳng.
? Một tế bào không qua được điểm kiểm soát G2/M. Nguyên nhân phù hợp nhất là
= DNA chưa nhân đôi xong hoặc còn sai hỏng chưa sửa
- các NST đơn chưa về đến hai cực của tế bào
- màng nhân chưa xuất hiện trở lại ở hai cực
- tế bào vừa mới được sinh ra từ lần phân bào trước
> Điểm G2/M kiểm tra chất lượng nhân đôi DNA trước khi vào pha M.
? Trong cơ thể người trưởng thành, loại tế bào nào sau đây hầu như không phân chia?
= Tế bào thần kinh
- Tế bào biểu bì da
- Tế bào niêm mạc ruột
- Tế bào gốc tủy xương
> Tế bào thần kinh đã biệt hóa cao, hầu như không còn phân chia.
? Vì sao hai tế bào con sinh ra từ nguyên phân có vật chất di truyền trong nhân giống nhau?
= NST nhân đôi một lần rồi hai chromatid chị em phân li đồng đều
- NST không nhân đôi và được chia ngẫu nhiên cho hai tế bào
- Các cặp NST tương đồng trao đổi đoạn rồi tách nhau ra
- NST nhân đôi hai lần rồi chia cho hai tế bào con
> Hai chromatid chị em mang phân tử DNA giống nhau.
? Một tế bào sinh dưỡng của ngô (2n = 20) nguyên phân liên tiếp 3 lần. Tổng số NST trong các tế bào con khi kết thúc là
= 160
- 60
- 80
- 320
> 2³ = 8 tế bào con, mỗi tế bào có 20 NST: 8 · 20 = 160.
? Phát biểu nào về u lành tính là đúng?
= Các tế bào của khối u không di chuyển tới nơi khác trong cơ thể
- Các tế bào của khối u luôn di căn tới gan và phổi
- Khối u được hình thành mà không cần phân bào
- Khối u lành tính chính là giai đoạn cuối của ung thư
> U lành tính nằm yên ở một vị trí.
? Vì sao phần lớn trường hợp ung thư không di truyền cho đời con?
= Đột biến gây bệnh xảy ra ở tế bào cơ thể, không ở giao tử
- Gene đột biến luôn bị sửa chữa trước khi sinh con
- Tế bào ung thư không chứa vật chất di truyền
- Đời con luôn có sức đề kháng mạnh hơn bố mẹ
> Chỉ đột biến có ở giao tử mới truyền cho đời con.
? Trong nuôi cấy, tế bào động vật có thời gian pha G1 là 9 giờ, S là 7 giờ, G2 là 5 giờ, M là 1 giờ. Tỉ lệ thời gian của kì trung gian trong chu kì là khoảng
= 95,5%
- 75,0%
- 41,0%
- 4,5%
> Kì trung gian 21 giờ trên tổng 22 giờ: 21 : 22 ≈ 95,5%.
? Các loại ung thư có số ca mắc nhiều ở Việt Nam gồm
= ung thư gan, phổi, vú, dạ dày, đại trực tràng
- ung thư tim, lách, cơ, tóc, móng
- cúm, sởi, thủy đậu, quai bị, dại
- bướu cổ, còi xương, quáng gà, thiếu máu
> Theo thống kê ung thư thế giới (GLOBOCAN) những năm gần đây; thứ tự thay đổi theo năm.
?ds Một tế bào của loài có 2n = 14 nguyên phân liên tiếp 5 lần.
+ Số tế bào con tạo thành là 32. > 2⁵ = 32.
+ Tổng số NST đơn trong các tế bào con là 448. > 32 · 14 = 448.
- Môi trường cung cấp nguyên liệu tương đương 448 NST đơn. > Phải trừ 14 NST ban đầu: (32 − 1) · 14 = 434.
- Ở kì giữa của lần phân bào đầu tiên, tế bào có 28 NST kép. > Có 14 NST kép (28 chromatid).
?ds Bảng cho biết thời gian (giờ) các pha của hai loại tế bào người trong nuôi cấy (số liệu giả định).{{bang("Tế bào | G1 | S | G2 | M;;A | 11 | 8 | 4 | 1;;B | 2 | 8 | 4 | 1")}}
+ Chu kì của tế bào A dài 24 giờ. > 11 + 8 + 4 + 1 = 24.
+ Sự khác nhau về chu kì của hai loại tế bào là ở pha G1. > Các pha S, G2, M bằng nhau.
- Tế bào A phân chia nhanh hơn tế bào B. > Chu kì của B chỉ 15 giờ nên B phân chia nhanh hơn.
+ Trong 120 giờ, một tế bào B có thể phân chia 8 lần. > 120 : 15 = 8.
?so Một hợp tử của loài có 2n = 8 nguyên phân liên tiếp 6 lần. Tính số tế bào con được tạo ra. | 64 | tế bào
> 2⁶ = 64.
?so Một tế bào của loài có 2n = 38 nguyên phân 3 lần liên tiếp. Môi trường nội bào cung cấp nguyên liệu tương đương bao nhiêu NST đơn? | 266 | NST
> (2³ − 1) · 38 = 7 · 38 = 266.
?so Chu kì của một loại tế bào là 20 giờ. Từ 1 tế bào, sau 100 giờ nuôi cấy trong điều kiện tối ưu có bao nhiêu tế bào? | 32 | tế bào
> Số lần phân chia: 100 : 20 = 5. Số tế bào: 2⁵ = 32.
?so Một nhóm 10 tế bào cùng loại nguyên phân số lần như nhau, tạo ra tổng cộng 320 tế bào con. Mỗi tế bào đã nguyên phân mấy lần? | 5 | lần
> 320 : 10 = 32 = 2⁵ nên mỗi tế bào nguyên phân 5 lần.
?tl Nêu vai trò của ba điểm kiểm soát chu kì tế bào. Điều gì có thể xảy ra nếu điểm kiểm soát thoi phân bào bị hỏng?
> G1/S: quyết định có nhân đôi DNA hay không. G2/M: kiểm tra DNA đã nhân đôi xong và sai hỏng đã được sửa. Điểm thoi phân bào: kiểm tra mọi NST đã gắn với vi ống ở cả hai phía.<br>Nếu điểm thoi phân bào hỏng, tế bào vẫn chuyển sang kì sau khi có NST chưa gắn đủ vi ống, NST phân li không đều, tạo tế bào con thừa hoặc thiếu NST.
?tl Một tế bào của loài có 2n = 20. Lập bảng số NST, trạng thái NST, số chromatid, số tâm động của tế bào ở kì đầu, kì giữa, kì sau nguyên phân.
> Kì đầu: 20 NST kép, 40 chromatid, 20 tâm động.<br>Kì giữa: 20 NST kép, 40 chromatid, 20 tâm động.<br>Kì sau: 40 NST đơn, 0 chromatid, 40 tâm động.
# nc | Bài tập vận dụng | Nâng cao | 30
? Trên tiêu bản rễ hành có 500 tế bào, trong đó 450 tế bào ở kì trung gian, 30 ở kì đầu, 8 ở kì giữa, 4 ở kì sau, 8 ở kì cuối. Nếu chu kì tế bào dài 20 giờ thì kì sau kéo dài khoảng
= 0,16 giờ
- 0,40 giờ
- 0,80 giờ
- 1,60 giờ
> Số tế bào ở mỗi kì tỉ lệ với thời gian của kì đó: 4 : 500 · 20 = 0,16 giờ.
? Thuốc paclitaxel làm thoi phân bào không co rút, tiêu biến được. Vì sao thuốc này dùng để điều trị ung thư nhưng cũng gây rụng tóc?
= Thuốc chặn phân bào của mọi tế bào đang phân chia mạnh, kể cả tế bào nang tóc
- Thuốc chỉ tác động lên tế bào nang tóc, không tác động lên tế bào khối u
- Thuốc làm tế bào nang tóc biến đổi thành các tế bào ung thư mới
- Thuốc làm tế bào khối u và tế bào nang tóc phân chia nhanh hơn
> Hóa trị không phân biệt hoàn toàn tế bào ung thư và tế bào lành phân chia nhanh.
? Một tế bào 2n ở kì sau nguyên phân có một NST kép không phân li. Các tế bào con có bộ NST là
= 2n + 1 và 2n − 1
- 2n + 2 và 2n − 2
- n + 1 và n − 1
- 4n và 2n
> Cả hai chromatid của NST đó cùng về một cực: một tế bào thừa 1, một tế bào thiếu 1 NST.
? Thằn lằn bị đứt đuôi có thể mọc lại đuôi mới. Cơ chế chủ yếu là
= nguyên phân và biệt hóa tế bào
- giảm phân và thụ tinh
- phân đôi của vi khuẩn
- các tế bào còn lại to ra, không phân chia
> Nguyên phân tạo thêm tế bào, sau đó tế bào biệt hóa thành các mô của đuôi.
? Đo hàm lượng DNA trong nhân của các tế bào ở một mô đang phân chia, thấy có ba nhóm: 2 đơn vị, 4 đơn vị và từ 2 đến 4 đơn vị. Nhóm từ 2 đến 4 đơn vị gồm các tế bào đang ở
= pha S
- pha G1
- pha G2
- kì giữa
> DNA đang được nhân đôi nên hàm lượng nằm giữa G1 (2) và G2 (4).
? Ung thư vú ở người có thể liên quan tới gene BRCA1 đột biến nhận từ bố hoặc mẹ. Người mang gene này nên
= khám sàng lọc sớm và định kì theo tư vấn của bác sĩ
- không cần làm gì vì ung thư không bao giờ di truyền
- tự mua thuốc hóa trị uống để phòng bệnh
- tránh tiếp xúc với người khác để không lây bệnh
> Một tỉ lệ nhỏ ung thư có yếu tố di truyền; phát hiện sớm giúp điều trị hiệu quả.
?ds Một người hút thuốc lâu năm được phát hiện có khối u ở phổi, sau đó xuất hiện khối u ở xương có cùng loại tế bào với khối u phổi.
+ Khối u phổi là u ác tính. > Tế bào đã di chuyển và tạo khối u mới.
+ Khối u ở xương hình thành do di căn. > Tế bào ở đó có nguồn gốc từ phổi.
- Người thân sống cùng nhà sẽ bị lây ung thư phổi từ người bệnh. > Ung thư không lây, nhưng người thân hít khói thuốc thụ động cũng tăng nguy cơ.
+ Chất độc trong khói thuốc có thể gây đột biến gene điều hòa phân bào. > Đây là nguyên nhân bên ngoài gây ung thư.
?so Trên tiêu bản có 1 000 tế bào rễ hành, 920 tế bào ở kì trung gian. Chu kì tế bào dài 25 giờ. Pha M kéo dài khoảng bao nhiêu giờ? | 2 | giờ
> Số tế bào ở pha M: 1 000 − 920 = 80. Thời gian: 80 : 1 000 · 25 = 2 giờ.
?tl Giải thích vì sao người ta thường giâm cành, chiết cành để nhân giống cây ăn quả quý thay vì gieo hạt.
> Giâm, chiết cành dựa trên nguyên phân nên cây con có bộ NST và kiểu gene giống cây mẹ, giữ nguyên đặc tính quý, mau cho quả. Gieo hạt là sinh sản hữu tính, có giảm phân và thụ tinh nên cây con có thể khác cây mẹ.
?tl Hai bạn tranh luận. Bạn Nam: "Kì trung gian là lúc tế bào nghỉ ngơi." Bạn Lan: "Kì trung gian là lúc tế bào hoạt động mạnh." Em đồng ý với bạn nào? Giải thích.
> Đồng ý với Lan. Ở kì trung gian, tế bào tổng hợp protein, hình thành bào quan, tăng kích thước (G1), nhân đôi DNA (S), chuẩn bị protein cho thoi phân bào (G2). Tên "trung gian" chỉ vì lúc này chưa thấy NST rõ dưới kính hiển vi.
""")
