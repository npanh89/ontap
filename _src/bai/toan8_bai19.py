from t8 import doc
KEY, PHIEU, BAI_TAP = doc(19, r"""
== I. Hình thành kiến thức
# c chon Hoạt động 1. Chọn biểu đồ phù hợp
Mỗi loại biểu đồ có một thế mạnh riêng. Chọn biểu đồ phù hợp nhất cho mỗi mục đích.
- a) So sánh số học sinh của bốn khối lớp :: [[Biểu đồ cột|Biểu đồ đoạn thẳng|Biểu đồ hình quạt tròn]]
- b) Cho thấy sự thay đổi nhiệt độ theo giờ trong ngày :: [[Biểu đồ đoạn thẳng|Biểu đồ hình quạt tròn|Biểu đồ tranh]]
- c) Cho thấy tỉ lệ từng khoản trong tổng chi tiêu :: [[Biểu đồ hình quạt tròn|Biểu đồ đoạn thẳng|Biểu đồ cột kép]]
- d) So sánh số bạn nam và nữ ở từng lớp :: [[Biểu đồ cột kép|Biểu đồ hình quạt tròn|Biểu đồ đoạn thẳng]]
! Biểu đồ <b>tranh, cột</b>: so sánh số lượng. Biểu đồ <b>cột kép</b>: so sánh hai bộ dữ liệu cùng loại. Biểu đồ <b>đoạn thẳng</b>: biểu diễn sự thay đổi theo thời gian. Biểu đồ <b>hình quạt tròn</b>: so sánh từng phần với toàn thể.
# c doc Hoạt động 2. Từ bảng sang biểu đồ cột
Số sách quyên góp của bốn lớp.@bang("Lớp|8A|8B|8C|8D","Số quyển|40|55|30|45")@@cot(["8A","8B","8C","8D"],[40,55,30,45],60,10,"Số quyển")@
| a) Trục ngang ghi [[tên lớp|số quyển]], trục đứng ghi [[số quyển|tên lớp]].
| b) Cột cao nhất là lớp [[8B|8A|8D]], cột thấp nhất là lớp [[8C|8A|8D]].
| c) Cả bốn lớp góp [[170|160|180]] quyển.
# c quat Hoạt động 3. Vẽ biểu đồ hình quạt tròn
Một lớp 40 bạn chọn câu lạc bộ: Thể thao 20, Âm nhạc 10, Mĩ thuật 6, Tiếng Anh 4.@quat(["Thể thao","Âm nhạc","Mĩ thuật","Tiếng Anh"],[50,25,15,10])@
- a) Thể thao chiếm :: [[50%|20%|40%]]
- b) Góc ở tâm của phần Thể thao :: [[180°|50°|90°]]
- c) Góc ở tâm của phần Âm nhạc :: [[90°|25°|100°]]
- d) Góc ở tâm của phần Mĩ thuật :: [[54°|15°|60°]]
! Cả hình tròn là 100%, ứng với 360°. Mỗi 1% ứng với góc <b>3,6°</b>.
== II. Luyện tập
# c b1 Bài 1. Tính số đo góc
Tính góc ở tâm của hình quạt biểu diễn mỗi tỉ lệ.
- a) 20% :: [[72°|20°|36°]]
- b) 35% :: [[126°|35°|70°]]
- c) 12,5% :: [[45°|12,5°|54°]]
- d) 5% :: [[18°|5°|36°]]
# v b2 Bài 2. Lập bảng và chọn biểu đồ
Nhiệt độ (°C) lúc 6 giờ, 9 giờ, 12 giờ, 15 giờ, 18 giờ lần lượt là 24, 28, 33, 32, 27.<br>a) Lập bảng thống kê.<br>b) Nên chọn biểu đồ nào để thấy rõ sự thay đổi? Nêu cách vẽ.
> a) Bảng hai dòng: Giờ (6; 9; 12; 15; 18) và Nhiệt độ (24; 28; 33; 32; 27).<br>b) Biểu đồ đoạn thẳng. Trục ngang ghi các mốc giờ, trục đứng ghi nhiệt độ. Chấm các điểm ứng với từng giờ rồi nối các điểm liên tiếp bằng đoạn thẳng, ghi tên biểu đồ.
# v b3 Bài 3. Từ biểu đồ quạt về bảng
Khảo sát 80 bạn: 40% đi xe đạp, 25% đi bộ, 20% được chở, còn lại đi xe buýt. Lập bảng số bạn theo từng cách.
> Xe đạp: $80*40%=32$; đi bộ: $80*25%=20$; được chở: $80*20%=16$; xe buýt: $80*15%=12$.<br>Kiểm tra: $32+20+16+12=80$.
== III. Vận dụng
# v vd Bài 4. Chi tiêu gia đình
Một gia đình mỗi tháng chi 20 triệu đồng: ăn uống 8 triệu, học hành 5 triệu, đi lại 3 triệu, tiết kiệm 2 triệu, khoản khác 2 triệu.<br>a) Tính tỉ lệ phần trăm và góc ở tâm của từng khoản.<br>b) Vì sao chọn biểu đồ hình quạt tròn?
> a) Ăn uống 40% (144°); học hành 25% (90°); đi lại 15% (54°); tiết kiệm 10% (36°); khoản khác 10% (36°). Tổng 100%, 360°.<br>b) Vì cần thấy mỗi khoản chiếm bao nhiêu phần trong tổng chi tiêu.
""", r"""
== cb 35
? Để biểu diễn sự thay đổi dân số qua các năm, nên dùng
> biểu đồ đoạn thẳng | biểu đồ hình quạt tròn | biểu đồ tranh | bảng tên
= Sự thay đổi theo thời gian: biểu đồ đoạn thẳng.
? Để biểu diễn tỉ lệ các loại quả bán được trong tổng số, nên dùng
> biểu đồ hình quạt tròn | biểu đồ đoạn thẳng | biểu đồ cột kép | trục số
= So sánh phần với toàn thể: biểu đồ hình quạt tròn.
? Để so sánh số huy chương vàng và bạc của từng đoàn, nên dùng
> biểu đồ cột kép | biểu đồ hình quạt tròn | biểu đồ đoạn thẳng | biểu đồ tranh một hàng
= Mỗi đoàn có hai số liệu cùng loại: biểu đồ cột kép.
? Trong biểu đồ hình quạt tròn, 1% ứng với góc ở tâm
> 3,6° | 1° | 36° | 10°
= $360°:100=3,6°$.
? Hình quạt biểu diễn 30% có góc ở tâm
> 108° | 30° | 90° | 120°
= $30*3,6°=108°$.
? Hình quạt có góc ở tâm 90° biểu diễn tỉ lệ
> 25% | 90% | 40% | 9%
= $90:3,6=25$ nên là 25%.
? Biểu đồ cho biết số bạn thích bóng đá nhiều hơn số bạn thích cầu lông là@cot(["Bóng đá","Cầu lông","Bơi","Cờ vua"],[14,9,11,6],16,2,"Số bạn")@
> 5 | 9 | 3 | 14
= $14-9=5$.
? Theo biểu đồ tranh, số quả táo bán trong ngày thứ Ba là@tranh([("Thứ Hai",4),("Thứ Ba",6),("Thứ Tư",3)],"10 quả táo","🍎")@
> 60 | 6 | 40 | 30
= $6*10=60$.
? Theo biểu đồ, nhiệt độ cao nhất vào lúc@doan(["6h","9h","12h","15h","18h"],[22,26,31,30,25],35,5,"°C")@
> 12h | 15h | 9h | 18h
= Điểm cao nhất là 31 °C, lúc 12h.
? Theo biểu đồ hình quạt, tỉ lệ học sinh thích môn Toán là@quat(["Toán","Văn","Anh","Môn khác"],[35,25,30,10],[0])@
> 35% | 30% | 25% | 45%
= $100%-25%-30%-10%=35%$.
? Tổng tỉ lệ phần trăm các phần trong biểu đồ hình quạt tròn là
> 100% | 360% | 50% | tuỳ số phần
= Cả hình tròn biểu diễn toàn thể: 100%.
? Một biểu đồ tranh dùng mỗi biểu tượng cho 5 bạn. Để biểu diễn 35 bạn cần số biểu tượng là
> 7 | 5 | 35 | 6
= $35:5=7$.
? Trong biểu đồ cột, chiều cao của cột biểu diễn
> số liệu của đối tượng | tên đối tượng | thứ tự đối tượng | tỉ lệ với 360°
= Cột càng cao thì số liệu của đối tượng càng lớn.
? Lớp có 40 bạn, 10 bạn đeo kính. Trên biểu đồ hình quạt, phần đeo kính có góc ở tâm
> 90° | 10° | 40° | 25°
= $\f{10}{40}*360°=90°$.
?? Lượng mưa bốn tháng được cho trong biểu đồ.@cot(["T5","T6","T7","T8"],[120,180,210,150],250,50,"mm")@
+ Tháng 7 mưa nhiều nhất. :: 210 mm.
+ Tổng lượng mưa là 660 mm. :: $120+180+210+150=660$.
- Tháng 6 mưa ít hơn tháng 8. :: 180 > 150.
- Trung bình mỗi tháng 155 mm. :: $660:4=165$.
?? Chọn biểu đồ.
+ Biểu đồ đoạn thẳng phù hợp với dữ liệu theo thời gian. :: Thấy rõ tăng, giảm.
+ Biểu đồ hình quạt tròn cho thấy tỉ lệ từng phần. :: So với toàn thể.
- Biểu đồ cột kép dùng khi chỉ có một bộ dữ liệu. :: Dùng cho hai bộ dữ liệu cùng loại.
- Một bộ dữ liệu chỉ vẽ được một loại biểu đồ. :: Có thể vẽ nhiều loại tuỳ mục đích.
?= Hình quạt biểu diễn 45% có góc ở tâm bao nhiêu độ? :: 162
= $45*3,6=162$.
?= Hình quạt có góc ở tâm 54° biểu diễn bao nhiêu phần trăm? :: 15 :: %
= $54:3,6=15$.
?= Khảo sát 120 bạn, 30% thích đọc truyện. Có bao nhiêu bạn thích đọc truyện? :: 36
= $120*30%=36$.
?= Biểu đồ hình quạt có bốn phần, ba phần là 20%, 35%, 18%. Phần còn lại chiếm bao nhiêu phần trăm? :: 27 :: %
= $100-20-35-18=27$.
?! Số học sinh khối 6, 7, 8, 9 là 180, 160, 200, 140.<br>a) Lập bảng thống kê.<br>b) Nên dùng biểu đồ nào để so sánh số học sinh giữa các khối? Nêu các bước vẽ.
= a)@bang("Khối|6|7|8|9","Số học sinh|180|160|200|140")@b) Biểu đồ cột. Vẽ trục ngang ghi khối lớp, trục đứng ghi số học sinh chia vạch mỗi 20 hoặc 50; vẽ bốn cột rộng bằng nhau, cao đúng số liệu; ghi tên biểu đồ.
?! Lớp 8B có 50 bạn: 20 bạn đạt loại Tốt, 18 Khá, 10 Đạt, 2 Chưa đạt. Tính tỉ lệ phần trăm và góc ở tâm để vẽ biểu đồ hình quạt tròn.
= Tốt: 40%, 144°. Khá: 36%, 129,6°. Đạt: 20%, 72°. Chưa đạt: 4%, 14,4°. Tổng 100%, 360°.
?! Biểu đồ cho biết số khách của một quán trong năm ngày.@doan(["T2","T3","T4","T5","T6"],[30,45,40,55,70],80,20,"Số khách")@Lập bảng số liệu và tính số khách trung bình mỗi ngày.
= @bang("Ngày|T2|T3|T4|T5|T6","Số khách|30|45|40|55|70")@Trung bình: $(30+45+40+55+70):5=48$ (khách).
== lt 45
? Doanh thu hai cửa hàng trong ba tháng.@cot(["T1","T2","T3"],[[40,50,45],[35,55,60]],70,10,"triệu đồng",["Cửa hàng A","Cửa hàng B"])@Tổng doanh thu cửa hàng B hơn cửa hàng A là
> 15 triệu | 10 triệu | 20 triệu | 5 triệu
= $B=150$, $A=135$: hơn 15 triệu.
? Trên biểu đồ hình quạt, góc ở tâm của bốn phần tỉ lệ với 1; 2; 3; 4. Phần lớn nhất chiếm
> 40% | 144% | 25% | 30%
= $\f{4}{10}=40%$.
? Để biểu diễn lượng khách quốc tế <b>và</b> trong nước qua 6 tháng, thấy rõ xu hướng, nên dùng
> biểu đồ có hai đường gấp khúc | một biểu đồ hình quạt tròn | biểu đồ tranh một hàng | bảng tên
= Hai dãy số liệu theo thời gian: biểu đồ có hai đường gấp khúc.
? Biểu đồ hình quạt: 28% ứng với 42 bạn. Số bạn được khảo sát là
> 150 | 118 | 120 | 168
= $42:28%=150$.
? Trong biểu đồ tranh, một biểu tượng ứng với 20 xe, hàng thứ nhất có 4 biểu tượng rưỡi. Số xe là
> 90 | 80 | 85 | 100
= $4,5*20=90$.
? Bảng cho số học sinh nam, nữ bốn lớp. Khi vẽ biểu đồ cột kép, số cột cần vẽ là
> 8 | 4 | 2 | 6
= $4*2=8$ cột.
? Trục đứng của biểu đồ cột bắt đầu từ 90 thay vì 0, hai cột có giá trị 95 và 100. Chiều cao cột thứ hai gấp cột thứ nhất
> 2 lần | 1,05 lần | 10 lần | 5 lần
= $\f{100-90}{95-90}=2$ lần, dễ gây hiểu nhầm.
? Khảo sát 60 bạn, góc ở tâm của phần “thích bơi” là 126°. Số bạn thích bơi là
> 21 | 35 | 24 | 18
= $60*\f{126}{360}=21$.
? Dữ liệu nào <b>không</b> nên biểu diễn bằng biểu đồ hình quạt tròn?
> Nhiệt độ các giờ trong ngày | Tỉ lệ các loại rác thải | Cơ cấu dân số theo độ tuổi | Tỉ lệ phiếu bầu
= Nhiệt độ các giờ trong ngày không phải là các phần của một tổng thể.
? Một vườn có 45% cam, 30% bưởi, còn lại là chanh; có 50 cây chanh. Số cây cam là
> 90 | 60 | 45 | 100
= Chanh 25% nên có 200 cây; cam $200*45%=90$.
?? Số xe bán được của hai hãng trong bốn quý.@doan(["Q1","Q2","Q3","Q4"],[[20,30,25,45],[35,30,20,15]],50,10,"nghìn xe",["Hãng X","Hãng Y"])@
+ Quý 2 hai hãng bán bằng nhau. :: Cùng 30 nghìn xe.
+ Hãng X bán cả năm 120 nghìn xe. :: $20+30+25+45=120$.
- Hãng Y tăng liên tục. :: Giảm liên tục từ 35 xuống 15.
- Quý 4 hãng X bán gấp đôi hãng Y. :: $45:15=3$ lần.
?? Một cửa hàng có cơ cấu doanh thu như biểu đồ, tổng 400 triệu đồng.@quat(["Điện thoại","Máy tính","Phụ kiện","Sửa chữa"],[45,30,15,10])@
+ Điện thoại mang về 180 triệu. :: $400*45%=180$.
+ Góc ở tâm phần phụ kiện là 54°. :: $15*3,6=54$.
- Máy tính nhiều hơn sửa chữa 20 triệu. :: $400*20%=80$ triệu.
+ Phụ kiện và máy tính cộng lại bằng điện thoại. :: $30%+15%=45%$.
?= Biểu đồ hình quạt biểu diễn 90 bạn. Phần có góc ở tâm 100° ứng với bao nhiêu bạn? :: 25
= $90*\f{100}{360}=25$.
?= Trong 250 cây, phần “sao” chiếm 36%, phần “phượng” có góc ở tâm 72°. Hai loại này có tất cả bao nhiêu cây? :: 140
= $250*36%+250*20%=90+50=140$.
?= Trung bình số sách mượn của 5 ngày là 46, bốn ngày đầu là 40, 52, 38, 45. Ngày thứ năm mượn bao nhiêu quyển? :: 55
= $46*5-175=230-175=55$.
?= Ba phần của biểu đồ hình quạt có tỉ lệ $x%$, $2x%$, $(x+20)%$. Tính $x$. :: 20
= $4x+20=100$, $x=20$.
?! Số lượt thích của hai bài đăng trong bốn ngày: bài A: 20, 35, 50, 60; bài B: 50, 45, 40, 30.<br>a) Lập bảng thống kê.<br>b) Chọn biểu đồ phù hợp để so sánh sự thay đổi của hai bài, giải thích.
= a)@bang("Ngày|1|2|3|4","Bài A|20|35|50|60","Bài B|50|45|40|30")@b) Biểu đồ đoạn thẳng có hai đường gấp khúc, vì dữ liệu theo thời gian: thấy rõ bài A tăng, bài B giảm. Cũng có thể dùng cột kép nếu chỉ cần so sánh từng ngày.
?! Trong 300 bạn, số bạn thích xanh, đỏ, vàng, trắng tỉ lệ với 5; 4; 2; 1.<br>a) Tính số bạn mỗi loại.<br>b) Tính góc ở tâm của từng phần trong biểu đồ hình quạt tròn.
= a) Mỗi phần $300:12=25$ bạn: 125, 100, 50, 25.<br>b) Mỗi phần $360°:12=30°$: 150°, 120°, 60°, 30°.
?! Lượng điện tiêu thụ (kWh) của một gia đình: tháng 1: 180; tháng 2: 160; tháng 3: 210; tháng 4: 250.<br>a) Vẽ biểu đồ đoạn thẳng.<br>b) Tháng 4 tăng bao nhiêu phần trăm so với tháng 3 (làm tròn đến hàng phần mười)?
= a)@doan(["T1","T2","T3","T4"],[180,160,210,250],300,50,"kWh")@b) $\f{250-210}{210}≈19,0%$.
== nc 45
? Hai biểu đồ hình quạt: trường A (400 học sinh) có 30% thích bơi; trường B (600 học sinh) có 25% thích bơi. Khẳng định đúng là
> Trường B có nhiều học sinh thích bơi hơn | Trường A có nhiều học sinh thích bơi hơn | Hai trường bằng nhau | Không so sánh được
= A: 120; B: 150. Trường B có nhiều học sinh thích bơi hơn.
? Gộp học sinh hai trường trên (A: 120 trong 400, B: 150 trong 600). Tỉ lệ thích bơi chung là
> 27% | 27,5% | 55% | 28%
= $\f{270}{1000}=27%$.
? Một biểu đồ hình quạt có phần A gấp đôi phần B, phần C bằng tổng A và B. Góc ở tâm của phần B là
> 60° | 90° | 120° | 45°
= $A=2B$, $C=3B$, tổng $6B=360°$ nên $B=60°$.
? Doanh thu năm sau bằng 125% năm trước. Năm trước phần “sách” chiếm 40%, năm sau chiếm 36%. Doanh thu sách
> tăng 12,5% | giảm 4% | giảm 10% | tăng 25%
= $\f{125*36%}{100*40%}=\f{45}{40}=1,125$: tăng 12,5%.
? Điều nào làm biểu đồ cột gây hiểu nhầm nhất?
> Trục đứng không bắt đầu từ 0 mà không ghi chú | Các cột rộng bằng nhau | Ghi số trên đầu cột | Có tên biểu đồ
= Khi trục đứng không bắt đầu từ 0, chênh lệch nhỏ trông như rất lớn.
? Khi bớt đi phần “khác” chiếm 20%, phần “Toán” vốn chiếm 36% sẽ chiếm trong phần còn lại
> 45% | 56% | 36% | 40%
= $36:80=45%$.
? Biểu đồ cột kép: lớp 8A có 18 nam, 22 nữ; lớp 8B có 21 nam, 19 nữ. Tỉ lệ nữ cả hai lớp là
> 51,25% | 50% | 55% | 47,5%
= $\f{41}{80}=51,25%$.
? Nhiệt độ tăng đều từ 20 °C lúc 6h đến 32 °C lúc 12h. Trên biểu đồ đoạn thẳng, nhiệt độ ước lượng lúc 9h là
> 26 °C | 24 °C | 28 °C | 29 °C
= 9h là chính giữa: $(20+32):2=26$ °C.
?? Hai năm của một cửa hàng: năm 1 doanh thu 500 triệu (đồ chơi 40%), năm 2 doanh thu 800 triệu (đồ chơi 30%).
+ Doanh thu đồ chơi năm 2 nhiều hơn năm 1. :: $240>200$ (triệu).
- Doanh thu đồ chơi giảm 10 triệu. :: Tăng 40 triệu.
+ Góc ở tâm của phần đồ chơi giảm 36°. :: Từ 144° xuống 108°.
- Tổng doanh thu tăng 30%. :: $\f{300}{500}=60%$.
?? Một báo cáo vẽ cột 52% và 48%, trục đứng bắt đầu từ 46%.
+ Cột thứ nhất trông cao gấp 3 lần cột thứ hai. :: $(52-46):(48-46)=3$.
- Số liệu thật của cột thứ nhất gấp 3 lần cột thứ hai. :: $52:48≈1,08$.
+ Nên vẽ trục đứng từ 0 hoặc ghi chú rõ. :: Tránh hiểu nhầm.
+ Nếu hai phần tạo thành toàn thể thì có thể dùng biểu đồ hình quạt tròn. :: $52%+48%=100%$.
?= Biểu đồ hình quạt: phần A có góc 90°, phần B hơn phần C 30°, chỉ có ba phần. Tính góc của phần B (độ). :: 150
= $B+C=270°$, $B-C=30°$ nên $B=150°$.
?= Một trường có 35% học sinh khối 6, 25% khối 7, 22% khối 8; khối 9 có 144 bạn. Tính số học sinh toàn trường. :: 800
= Khối 9 chiếm 18%: $144:18%=800$.
?= Trong 200 bạn, 60% là nữ; 25% số nữ và 40% số nam thích cờ vua. Có bao nhiêu phần trăm số bạn thích cờ vua? :: 31 :: %
= $120*25%+80*40%=30+32=62$; $62:200=31%$.
?! Một quán bán ba loại nước. Biểu đồ hình quạt cho biết trà chiếm 50%, nước cam có góc ở tâm 108°, còn lại là sữa. Số li trà hơn số li sữa là 90.<br>a) Tính tỉ lệ nước cam và sữa.<br>b) Tính số li mỗi loại.
= a) Nước cam: $108:3,6=30%$; sữa 20%.<br>b) Trà hơn sữa 30% ứng với 90 li nên tổng 300 li. Trà 150, cam 90, sữa 60.
?! Bạn An vẽ biểu đồ hình quạt với các tỉ lệ 30%, 25%, 35%, 20%.<br>a) An sai ở đâu?<br>b) Biết An khảo sát 80 bạn, số bạn thật là 24, 20, 28 và phần cuối An tính nhầm. Tìm tỉ lệ đúng của phần cuối và góc ở tâm.
= a) Tổng bằng 110%, lớn hơn 100%.<br>b) Số bạn phần cuối: $80-24-20-28=8$, chiếm 10%, góc 36°.
?! Số lượt khách (nghìn) của hai khu du lịch.@doan(["2021","2022","2023","2024"],[[10,20,35,50],[40,42,45,46]],60,10,"nghìn lượt",["Khu A","Khu B"])@a) Mô tả xu hướng của mỗi khu.<br>b) Tính mức tăng trung bình mỗi năm của mỗi khu.<br>c) Khu A vượt khu B từ năm nào?
= a) Khu A tăng nhanh, khu B tăng chậm.<br>b) Khu A: $(50-10):3≈13,3$ nghìn lượt; khu B: $(46-40):3=2$ nghìn lượt.<br>c) Từ năm 2024 ($50>46$).
?! Ba lớp thu gom giấy vụn: lớp 8A thu 30% tổng số; lớp 8B thu gấp rưỡi lớp 8A; lớp 8C thu 50 kg.<br>a) Tính tổng khối lượng giấy.<br>b) Tính góc ở tâm của mỗi phần trong biểu đồ hình quạt tròn.
= a) 8B: 45%; 8C: 25% ứng với 50 kg nên tổng là 200 kg.<br>b) 8A: 108°; 8B: 162°; 8C: 90°.
""")
