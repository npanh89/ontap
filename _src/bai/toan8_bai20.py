from t8 import doc
KEY, PHIEU, BAI_TAP = doc(20, r"""
== I. Hình thành kiến thức
# c xh Hoạt động 1. Phát hiện xu hướng
Số lượt mượn sách ở thư viện trong 6 tháng.@doan(["T1","T2","T3","T4","T5","T6"],[120,140,155,180,170,210],250,50,"Số lượt")@
- a) Tháng có nhiều lượt mượn nhất :: [[Tháng 6|Tháng 4|Tháng 5]]
- b) Tháng duy nhất giảm so với tháng trước :: [[Tháng 5|Tháng 3|Tháng 6]]
- c) Hai tháng liền nhau tăng nhiều nhất :: [[Từ tháng 5 đến tháng 6|Từ tháng 3 đến tháng 4|Từ tháng 1 đến tháng 2]]
- d) Xu hướng chung :: [[Tăng|Giảm|Không đổi]]
! Phân tích biểu đồ: đọc số liệu, so sánh, tìm điểm nổi bật và xu hướng, từ đó đưa ra nhận định và giải quyết vấn đề.
# c ss Hoạt động 2. So sánh hai bộ dữ liệu
Số bạn đạt điểm giỏi của bốn lớp ở hai học kì.@cot(["8A","8B","8C","8D"],[[12,10,8,15],[16,9,14,15]],20,5,"Số bạn",["Học kì 1","Học kì 2"])@
| a) Lớp tiến bộ nhiều nhất là [[8C|8A|8D]], tăng [[6|4|8]] bạn.
| b) Lớp có số bạn giỏi giảm là [[8B|8A|8D]]; lớp không thay đổi là [[8D|8A|8C]].
| c) Cả bốn lớp: học kì 1 có [[45|54|40]] bạn, học kì 2 có [[54|45|60]] bạn, tăng [[20%|9%|54%]].
# c cn Hoạt động 3. Cẩn thận với biểu đồ
Một quảng cáo vẽ hai cột 90 và 96, trục đứng bắt đầu từ 88.
| a) Cột thứ nhất cao [[2|90|6]] đơn vị, cột thứ hai cao [[8|96|6]] đơn vị.
| b) Nhìn hình, cột thứ hai cao gấp [[4|2|8]] lần cột thứ nhất, nhưng số liệu thật chỉ hơn khoảng [[6,7%|4 lần|96%]].
! Trước khi kết luận, xem trục đứng có bắt đầu từ 0 không, đơn vị là gì và các khoảng chia có đều nhau không.
== II. Luyện tập
# c b1 Bài 1. Đọc biểu đồ hình quạt
Một khu rừng có 2000 cây.@quat(["Keo","Thông","Bạch đàn","Loại khác"],[45,25,20,10])@
- a) Số cây keo :: [[900|450|800]]
- b) Số cây thông nhiều hơn bạch đàn :: [[100|5|200]]
- c) Keo gấp mấy lần “loại khác”? :: [[4,5|35|4]]
- d) Hai loại nào cộng lại bằng keo? :: [[Thông và bạch đàn|Thông và loại khác|Bạch đàn và loại khác]]
# v b2 Bài 2. Nhận xét và đề xuất
Số li nước bán trong tuần: T2: 40; T3: 42; T4: 45; T5: 44; T6: 60; T7: 95; CN: 110. Nêu hai nhận xét và một đề xuất cho chủ quán.
> Nhận xét: các ngày đầu tuần bán đều, khoảng 40 đến 45 li; cuối tuần tăng mạnh, Chủ nhật gấp 2,75 lần thứ Hai.<br>Đề xuất: chuẩn bị thêm nguyên liệu và người phục vụ vào thứ Bảy, Chủ nhật, có thể giảm giá đầu tuần để thu hút khách.
# v b3 Bài 3. Tính phần trăm thay đổi
Giá một món hàng qua bốn tháng: 200, 220, 209, 230 (nghìn đồng). Tính phần trăm tăng, giảm của mỗi tháng so với tháng trước (làm tròn đến hàng phần mười).
> Tháng 2: $\f{20}{200}=10%$ (tăng).<br>Tháng 3: $\f{11}{220}=5%$ (giảm).<br>Tháng 4: $\f{21}{209}≈10,0%$ (tăng).
== III. Vận dụng
# v vd Bài 4. Tiết kiệm nước
Lượng nước một gia đình dùng trong 4 tháng là 18, 19, 27, 20 (m³).<br>a) Tháng nào bất thường?<br>b) Nêu một nguyên nhân có thể và việc nên làm.
> a) Tháng thứ ba, dùng 27 m³, cao hơn hẳn các tháng khác (khoảng 18 đến 20 m³).<br>b) Có thể do rò rỉ đường ống, nhà có khách hoặc trời nắng nóng. Nên kiểm tra đồng hồ nước khi khoá hết vòi, xem lại việc tưới cây, giặt giũ.
""", r"""
== cb 35
? Biểu đồ cho biết số cây trồng được của bốn lớp.@cot(["8A","8B","8C","8D"],[25,40,30,35],50,10,"Số cây")@Lớp trồng nhiều nhất hơn lớp trồng ít nhất
> 15 cây | 10 cây | 5 cây | 20 cây
= $40-25=15$ cây.
? Theo biểu đồ cây trồng: 8A 25, 8B 40, 8C 30, 8D 35. Trung bình mỗi lớp trồng
> 32,5 cây | 30 cây | 35 cây | 130 cây
= $130:4=32,5$ cây.
? Trên biểu đồ đoạn thẳng, đoạn nối hai điểm đi xuống (từ trái sang phải) cho biết số liệu
> giảm | tăng | không đổi | bằng 0
= Điểm sau thấp hơn điểm trước nên số liệu giảm.
? Biểu đồ nhiệt độ một ngày.@doan(["6h","9h","12h","15h","18h","21h"],[20,24,30,32,27,23],35,5,"°C")@Nhiệt độ bắt đầu giảm sau lúc
> 15h | 12h | 18h | 9h
= Cao nhất 32 °C lúc 15h, sau đó giảm.
? Với biểu đồ nhiệt độ 6h: 20; 9h: 24; 12h: 30; 15h: 32; 18h: 27; 21h: 23, khoảng thời gian tăng nhanh nhất là
> 9h đến 12h | 6h đến 9h | 12h đến 15h | 15h đến 18h
= Từ 9h đến 12h tăng 6 °C, nhiều nhất.
? Biểu đồ hình quạt chi tiêu một tháng 15 triệu đồng.@quat(["Ăn uống","Học tập","Đi lại","Khác"],[40,30,10,20])@Số tiền học tập là
> 4,5 triệu | 6 triệu | 3 triệu | 1,5 triệu
= $15*30%=4,5$ triệu.
? Sản lượng tăng từ 80 tấn lên 100 tấn. Tỉ lệ tăng là
> 25% | 20% | 80% | 125%
= $\f{20}{80}=25%$.
? Số vụ tai nạn giảm từ 50 xuống 40. Tỉ lệ giảm là
> 20% | 25% | 10% | 80%
= $\f{10}{50}=20%$.
? Biểu đồ cột kép cho biết số nam, nữ: 8A: 20 và 22; 8B: 24 và 18; 8C: 19 và 21. Lớp có số nam nhiều hơn nữ là
> 8B | 8A | 8C | không có
= 8B có $24>18$.
? Muốn biết phần nào chiếm hơn một nửa, trên biểu đồ hình quạt tìm phần có góc ở tâm
> lớn hơn 180° | bằng 90° | nhỏ hơn 180° | lớn hơn 50°
= 50% ứng với 180° nên góc phải lớn hơn 180°.
? Số khách năm 2022, 2023, 2024 là 100, 150, 225 (nghìn). Mỗi năm số khách tăng
> 50% | 50 nghìn | 75 nghìn | 25%
= $\f{150}{100}=\f{225}{150}=1,5$: tăng 50%.
? Hai cột trên biểu đồ bằng nhau cho biết
> hai số liệu bằng nhau | hai đối tượng giống hệt nhau | tổng bằng 100% | vẽ sai
= Chiều cao cột bằng nhau thì hai số liệu bằng nhau.
? Trong 60 học sinh, 24 bạn thích bóng đá. Tỉ lệ này là
> 40% | 24% | 60% | 36%
= $24:60=40%$.
? Lượng mưa các tháng: 20, 25, 180, 200, 30 (mm). Các tháng mùa mưa là hai tháng có lượng mưa
> 180 và 200 mm | 20 và 25 mm | 25 và 180 mm | 200 và 30 mm
= Hai tháng có lượng mưa cao vượt trội: 180 và 200 mm.
?? Số điểm 10 của lớp trong bốn tuần.@cot(["Tuần 1","Tuần 2","Tuần 3","Tuần 4"],[10,16,14,20],25,5,"Điểm 10")@
+ Cả bốn tuần có 60 điểm 10. :: $10+16+14+20=60$.
+ Tuần 4 gấp đôi tuần 1. :: $20:10=2$.
- Số điểm 10 tăng liên tục. :: Tuần 3 giảm so với tuần 2.
- Tuần 2 chiếm 16% tổng số. :: $16:60≈26,7%$.
?? Biểu đồ hình quạt về 500 người được hỏi cách đi làm: xe máy 60%, ô tô 15%, xe buýt 15%, đi bộ 10%.
+ Có 300 người đi xe máy. :: $500*60%=300$.
+ Số người đi ô tô bằng số người đi xe buýt. :: Cùng 15%.
- Số người đi bộ là 10. :: $500*10%=50$.
+ Hơn một nửa đi xe máy. :: $60%>50%$.
?= Số học sinh tham gia câu lạc bộ tăng từ 125 lên 150. Tỉ lệ tăng là bao nhiêu phần trăm? :: 20 :: %
= $\f{25}{125}=20%$.
?= Biểu đồ hình quạt của 360 bạn có phần “thích vẽ” góc ở tâm 50°. Có bao nhiêu bạn thích vẽ? :: 50
= $360*\f{50}{360}=50$.
?= Doanh thu 5 tháng: 30, 35, 28, 42, 45 (triệu). Tính doanh thu trung bình mỗi tháng. :: 36 :: triệu đồng
= $180:5=36$.
?= Dân số một xã 8000 người, năm sau tăng 1,5%. Dân số tăng thêm bao nhiêu người? :: 120 :: người
= $8000*1,5%=120$.
?! Biểu đồ cho biết số sản phẩm của một tổ.@doan(["T2","T3","T4","T5","T6"],[50,55,65,60,75],90,10,"Sản phẩm")@a) Ngày nào làm được nhiều nhất, ít nhất?<br>b) Ngày nào giảm so với hôm trước?<br>c) Nhận xét xu hướng.
= a) Nhiều nhất thứ Sáu (75), ít nhất thứ Hai (50).<br>b) Thứ Năm (60, giảm 5).<br>c) Xu hướng chung là tăng.
?! Khảo sát 200 khách về món ăn: phở 45%, bún 25%, cơm 20%, món khác 10%.<br>a) Tính số khách chọn mỗi món.<br>b) Nhà hàng nên ưu tiên chuẩn bị món nào?
= a) 90, 50, 40, 20 khách.<br>b) Phở, vì gần một nửa số khách chọn món này.
?! Số giờ tự học mỗi tuần của An: 10, 12, 9, 14; của Bình: 11, 11, 12, 12 (bốn tuần).<br>a) Tính trung bình của mỗi bạn.<br>b) Ai tự học đều hơn?
= a) An: $45:4=11,25$ giờ. Bình: $46:4=11,5$ giờ.<br>b) Bình đều hơn, các tuần chỉ chênh nhau 1 giờ, còn An chênh tới 5 giờ.
== lt 45
? Xuất khẩu và nhập khẩu (tỉ USD) của một nước.@cot(["2021","2022","2023"],[[50,62,70],[55,60,62]],80,10,"tỉ USD",["Xuất khẩu","Nhập khẩu"])@Năm đầu tiên xuất khẩu lớn hơn nhập khẩu là
> 2022 | 2021 | 2023 | không có
= Năm 2022: $62>60$.
? Với số liệu trên (2023: xuất 70, nhập 62; 2021: xuất 50, nhập 55), xuất khẩu năm 2023 so với năm 2021 tăng
> 40% | 20% | 28,6% | 70%
= $\f{70-50}{50}=40%$.
? Một cột cao 120 và một cột cao 126, trục đứng bắt đầu từ 118. Cột thứ hai trông cao gấp cột thứ nhất
> 4 lần | 1,05 lần | 2 lần | 6 lần
= $\f{126-118}{120-118}=4$ lần.
? Giá tăng 20% rồi giảm 20%. So với ban đầu, giá
> giảm 4% | không đổi | tăng 4% | giảm 2%
= $1,2*0,8=0,96$: giảm 4%.
? Trong biểu đồ hình quạt năm trước “nhà ở” chiếm 30% của 10 triệu, năm nay chiếm 25% của 14 triệu. Số tiền nhà ở
> tăng 0,5 triệu | giảm 5% | giảm 0,5 triệu | không đổi
= $3,5-3=0,5$ triệu: tăng.
? Số lượng ba loại A, B, C trên biểu đồ cột là 24, 36, 60. Khi chuyển sang biểu đồ hình quạt, góc của phần B là
> 108° | 36° | 120° | 72°
= $\f{36}{120}*360°=108°$.
? Số học sinh cận thị: khối 6: 18%, khối 9: 42% (mỗi khối 200 bạn). Nhận định hợp lí là
> tỉ lệ cận thị ở khối lớn cao hơn khối nhỏ | học sinh lớp 9 đều cận thị | lớp 6 không cần khám mắt | cận thị chỉ do học nhiều
= Số liệu chỉ cho thấy tỉ lệ cận thị ở khối lớn cao hơn khối nhỏ, không đủ để kết luận nguyên nhân.
? Doanh thu quý 1, 2, 3 là 40, 50, 60 triệu. Để trung bình bốn quý đạt 55 triệu, quý 4 cần
> 70 triệu | 65 triệu | 60 triệu | 55 triệu
= $55*4-150=70$ triệu.
? Biểu đồ đoạn thẳng của A đi từ 10 lên 30, của B đi từ 50 lên 70 trong cùng thời gian. Khẳng định đúng là
> A và B tăng cùng một lượng | A tăng ít hơn B | B tăng theo tỉ lệ phần trăm nhiều hơn | A vượt B
= Cả hai cùng tăng 20 đơn vị.
? Với A tăng từ 10 lên 30 và B tăng từ 50 lên 70, tỉ lệ tăng của A và B lần lượt là
> 200% và 40% | 20% và 20% | 300% và 140% | 40% và 200%
= $\f{20}{10}=200%$; $\f{20}{50}=40%$.
?? Số ca sốt xuất huyết ở hai phường trong bốn tháng.@doan(["T6","T7","T8","T9"],[[20,35,60,40],[30,32,35,33]],70,10,"Số ca",["Phường A","Phường B"])@
+ Phường A tăng mạnh nhất từ tháng 7 đến tháng 8. :: Tăng 25 ca.
+ Từ tháng 7, phường A có nhiều ca hơn phường B. :: $35>32$, $60>35$, $40>33$.
- Tổng số ca phường B nhiều hơn phường A. :: A: 155, B: 130.
+ Phường B tương đối ổn định. :: Chỉ từ 30 đến 35 ca.
?? Lượng rác mỗi ngày của một trường 250 kg: hữu cơ 50%, giấy 24%, nhựa 16%, khác 10%.
+ Lượng rác nhựa là 40 kg. :: $250*16%=40$.
- Giấy nhiều hơn nhựa 8 kg. :: $250*8%=20$ kg.
+ Góc ở tâm của phần hữu cơ là 180°. :: $50*3,6=180$.
+ Nếu tái chế hết giấy và nhựa thì giảm được 100 kg rác mỗi ngày. :: $250*40%=100$.
?= Số khách tháng 1 là 400, tháng 2 tăng 25%, tháng 3 giảm 10% so với tháng 2. Tính số khách tháng 3. :: 450
= $400*1,25=500$; $500*0,9=450$.
?= Biểu đồ hình quạt: phần “rất hài lòng” 35%, “hài lòng” 45%; 40 người “chưa hài lòng” là phần còn lại. Có bao nhiêu người được hỏi? :: 200
= Phần còn lại 20%: $40:20%=200$.
?= Số học sinh giỏi ba năm: 48, 60, 75. Nếu tiếp tục tăng với tỉ lệ như vậy thì năm thứ tư có khoảng bao nhiêu bạn (làm tròn đến hàng đơn vị)? :: 94
= Mỗi năm tăng 25%; $75*1,25=93,75≈94$.
?= Hai lớp có tỉ lệ bạn đạt: 8A (40 bạn) 90%, 8B (35 bạn) 80%. Cả hai lớp có bao nhiêu bạn đạt? :: 64
= $36+28=64$.
?! Lượng khách của hai rạp chiếu phim trong 4 tuần: rạp A: 300, 320, 310, 330; rạp B: 150, 210, 280, 360.<br>a) Nên dùng biểu đồ nào?<br>b) Tính tổng khách của mỗi rạp.<br>c) Nêu nhận xét về xu hướng.
= a) Biểu đồ đoạn thẳng có hai đường gấp khúc.<br>b) Rạp A: 1260; rạp B: 1000.<br>c) Rạp A ổn định; rạp B tăng nhanh và đã vượt rạp A ở tuần 4.
?! Một công ty nói “doanh số tăng vọt” kèm biểu đồ cột có trục đứng bắt đầu từ 990, hai cột 1000 và 1030.<br>a) Nhìn hình, cột sau cao gấp mấy lần cột trước?<br>b) Thực tế doanh số tăng bao nhiêu phần trăm?<br>c) Nên vẽ lại thế nào?
= a) $\f{1030-990}{1000-990}=4$ lần.<br>b) $\f{30}{1000}=3%$.<br>c) Cho trục đứng bắt đầu từ 0, hoặc ghi rõ dấu ngắt trục và số liệu trên đầu cột.
?! Khảo sát 400 học sinh về thời gian ngủ: dưới 6 giờ: 20%; từ 6 đến dưới 8 giờ: 50%; từ 8 giờ trở lên: 30%.<br>a) Có bao nhiêu bạn ngủ dưới 8 giờ?<br>b) Biết nên ngủ từ 8 giờ trở lên, hãy nêu nhận xét và một đề xuất.
= a) $400*70%=280$ (bạn).<br>b) Phần lớn (70%) chưa ngủ đủ. Đề xuất: giảm dùng điện thoại buổi tối, sắp xếp học bài sớm, đi ngủ trước 22 giờ.
== nc 45
? Hai bệnh viện: A chữa khỏi 180 trong 200 ca, B chữa khỏi 80 trong 100 ca. Gộp lại, tỉ lệ khỏi là
> 86,7% | 85% | 90% | 80%
= $\f{260}{300}≈86,7%$.
? Số liệu cho thấy tháng bán nhiều kem cũng là tháng có nhiều người đi bơi. Kết luận hợp lí là
> cả hai cùng tăng khi trời nóng | ăn kem làm người ta đi bơi | đi bơi làm tăng giá kem | số liệu sai
= Hai số liệu cùng tăng không có nghĩa là cái này gây ra cái kia; nguyên nhân chung là trời nóng.
? Doanh thu tăng 10% mỗi năm trong hai năm. Sau hai năm tăng
> 21% | 20% | 22% | 11%
= $1,1*1,1=1,21$: tăng 21%.
? Một cửa hàng có lãi bằng 20% doanh thu. Doanh thu tăng 50%, tỉ lệ lãi còn 15%. Tiền lãi
> tăng 12,5% | giảm 5% | giảm 25% | tăng 45%
= $\f{1,5*15%}{20%}=1,125$: tăng 12,5%.
? Điểm trung bình 20 bạn nữ là 7,8; 30 bạn nam là 7,3. Điểm trung bình cả lớp là
> 7,5 | 7,55 | 7,6 | 7,4
= $(20*7,8+30*7,3):50=375:50=7,5$.
? Biểu đồ cho biết tỉ lệ đỗ trường X 95%, trường Y 88%. Thông tin còn thiếu để biết trường nào có nhiều học sinh đỗ hơn là
> số học sinh dự thi của mỗi trường | tên hiệu trưởng | màu của biểu đồ | điểm của một học sinh
= Số đỗ bằng tỉ lệ nhân với số học sinh dự thi của mỗi trường.
? Khi trục ngang của biểu đồ đoạn thẳng ghi 2010, 2015, 2020, 2021 với khoảng cách bằng nhau, người đọc dễ hiểu nhầm về
> tốc độ thay đổi | giá trị từng năm | đơn vị đo | tên biểu đồ
= Khoảng thời gian không đều mà vẽ đều thì độ dốc không phản ánh đúng tốc độ thay đổi.
? Từ biểu đồ: năm 2020 có 500 cửa hàng, mỗi năm tăng 40 cửa hàng. Dự đoán năm 2026 có
> 740 | 700 | 780 | 240
= $500+6*40=740$.
?? Lợi nhuận (triệu đồng) của hai cửa hàng.@cot(["Q1","Q2","Q3","Q4"],[[20,24,30,36],[40,38,35,31]],50,10,"triệu đồng",["Cửa hàng A","Cửa hàng B"])@
+ Cả năm, cửa hàng B lãi nhiều hơn cửa hàng A. :: $144>110$.
+ Khoảng cách giữa hai cửa hàng thu hẹp dần trong ba quý đầu. :: 20, 14, 5.
+ Quý 4 cửa hàng A vượt cửa hàng B. :: $36>31$.
- Cửa hàng A tăng cả năm 100%. :: Từ 20 lên 36: tăng 80%.
?? Trung bình cộng thu nhập của 5 người là 20 triệu đồng, trong đó một người 64 triệu, bốn người còn lại bằng nhau.
+ Mỗi người còn lại có thu nhập 9 triệu. :: $(100-64):4=9$.
- Đa số có thu nhập khoảng 20 triệu. :: Bốn trong năm người chỉ 9 triệu.
+ Một giá trị quá lớn làm số trung bình tăng mạnh. :: 64 triệu khác xa các giá trị còn lại.
+ Nên trình bày từng số liệu bằng biểu đồ cột để người đọc không hiểu nhầm. :: Thấy rõ sự chênh lệch.
?= Giá một mặt hàng tăng 25%. Cần giảm bao nhiêu phần trăm để trở về giá cũ? :: 20 :: %
= $1:1,25=0,8$ nên giảm 20%.
?= Một trường có 45% nam. 20% số nam và 10% số nữ học bơi, tổng cộng 145 bạn. Trường có bao nhiêu học sinh? :: 1000
= $45%*20%+55%*10%=9%+5,5%=14,5%$; $145:14,5%=1000$.
?= Số khách bốn quý tỉ lệ với 2; 3; 4; 3, quý 3 hơn quý 1 là 500 khách. Tính tổng khách cả năm. :: 3000
= Một phần $500:2=250$; tổng $250*12=3000$.
?! Biểu đồ cho biết số vụ tai nạn (A) và số người đội mũ bảo hiểm theo phần trăm (B) của một địa phương.@bang("Năm|2020|2021|2022|2023","Số vụ A|80|68|50|40","Tỉ lệ B (%)|60|70|85|92")@a) Nhận xét xu hướng của A và B.<br>b) Tính tỉ lệ giảm số vụ tai nạn cả giai đoạn.<br>c) Có thể khẳng định chắc chắn đội mũ bảo hiểm là nguyên nhân duy nhất làm giảm số vụ không?
= a) A giảm liên tục, B tăng liên tục.<br>b) $\f{80-40}{80}=50%$.<br>c) Không. Số liệu chỉ cho thấy hai đại lượng thay đổi cùng lúc; còn có thể do đường tốt hơn, kiểm tra nghiêm hơn. Mũ bảo hiểm chủ yếu làm giảm chấn thương.
?! Hai lớp thi cùng một đề.@bang("|Nam đạt|Nam dự thi|Nữ đạt|Nữ dự thi","8A|18|20|15|20","8B|8|10|21|30")@a) Tính tỉ lệ đạt của nam, của nữ ở mỗi lớp.<br>b) Tính tỉ lệ đạt chung của mỗi lớp.<br>c) Nhận xét.
= a) 8A: nam 90%, nữ 75%. 8B: nam 80%, nữ 70%.<br>b) 8A: $\f{33}{40}=82,5%$; 8B: $\f{29}{40}=72,5%$.<br>c) Lớp 8A có tỉ lệ đạt cao hơn ở cả nam, nữ và tính chung.
?! Một quán cà phê bán trung bình 120 li mỗi ngày từ thứ Hai đến thứ Sáu và 200 li mỗi ngày cuối tuần, lãi 12 nghìn đồng mỗi li.<br>a) Tính tiền lãi một tuần.<br>b) Quán định nghỉ một ngày trong tuần. Nên nghỉ ngày nào để giảm lãi ít nhất, và lãi giảm bao nhiêu phần trăm?
= a) Số li: $5*120+2*200=1000$; lãi $1000*12=12000$ (nghìn đồng), tức là 12 triệu đồng.<br>b) Nên nghỉ một ngày trong khoảng thứ Hai đến thứ Sáu: giảm 120 li, tức là $\f{120}{1000}=12%$.
?! Bạn Lan tiết kiệm được 200, 230, 260, 290 (nghìn đồng) trong bốn tháng.<br>a) Nhận xét quy luật.<br>b) Nếu giữ quy luật đó, sau bao nhiêu tháng (tính từ tháng đầu) Lan có ít nhất 2 triệu đồng?
= a) Mỗi tháng tăng thêm 30 nghìn đồng.<br>b) Các tháng tiếp theo: 320, 350, 380. Tổng dồn: 980 (4 tháng), 1300, 1650, 2030 (7 tháng). Vậy sau 7 tháng.
""")
