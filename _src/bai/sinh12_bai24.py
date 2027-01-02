from sinh12 import bai
B = bai(24, "Sinh thái học quần thể", "🐘", """
🐘 | Quần thể sinh vật | Khái niệm, quan hệ hỗ trợ và cạnh tranh
📊 | Các đặc trưng cơ bản | Mật độ, kích thước, phân bố, giới tính, tuổi
📈 | Tăng trưởng | Đường cong chữ J và chữ S
🔁 | Biến động số lượng | Theo chu kì và không theo chu kì
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm quần thể
: a) Quần thể sinh vật là tập hợp các cá thể [[cùng loài|khác loài]], cùng sống trong một khoảng không gian và thời gian xác định, có khả năng [[sinh sản tạo thế hệ mới|ăn thịt lẫn nhau|biến đổi thành loài khác]].
: b) Tập hợp các con cá trong một hồ [[không phải|là]] một quần thể vì gồm nhiều loài khác nhau.
: c) Tập hợp các cây thông ba lá trên một quả đồi ở Đà Lạt [[là|không phải]] một quần thể.
@ Hoạt động 2. Quan hệ giữa các cá thể trong quần thể
% Quan hệ hỗ trợ | Quan hệ cạnh tranh
* Hai cây thông liền rễ trao đổi nước và khoáng :: Quan hệ hỗ trợ
* Các cây con chen chúc, nhiều cây chết vì thiếu ánh sáng :: Quan hệ cạnh tranh
* Chim bồ nông xếp thành hàng để bắt cá :: Quan hệ hỗ trợ
* Hươu đực húc nhau giành con cái :: Quan hệ cạnh tranh
* Cây tre mọc thành bụi chống gió bão :: Quan hệ hỗ trợ
! hỗ trợ tạo hiệu quả nhóm, giúp quần thể tồn tại ổn định. Cạnh tranh giúp duy trì số lượng, mật độ cá thể ở mức phù hợp với nguồn sống.
@ Hoạt động 3. Các đặc trưng của quần thể
: a) Số cá thể trên một đơn vị diện tích hoặc thể tích gọi là [[mật độ|kích thước|tỉ lệ giới tính]] quần thể.
: b) Kích thước quần thể là [[số lượng cá thể (hoặc khối lượng, năng lượng)|diện tích sống|chiều cao trung bình]] của quần thể trong khu phân bố.
: c) Số cá thể ít nhất mà quần thể cần có để duy trì và phát triển là kích thước [[tối thiểu|tối đa|trung bình]].
: d) Kiểu phân bố phổ biến nhất trong tự nhiên là phân bố [[theo nhóm|đều|ngẫu nhiên]], gặp khi điều kiện sống phân bố không đều.
: e) Phân bố [[đều|theo nhóm|ngẫu nhiên]] gặp khi điều kiện sống đồng đều và cạnh tranh giữa các cá thể gay gắt.
@ Hoạt động 4. Tháp tuổi
Quan sát ba tháp tuổi.{{H.thap_tuoi(("Quần thể A",[78,48,18]),("Quần thể B",[56,52,24]),("Quần thể C",[30,50,34]))}}
: a) Quần thể A có dạng [[phát triển|ổn định|suy thoái]] vì nhóm tuổi trước sinh sản chiếm tỉ lệ lớn.
: b) Quần thể B có dạng [[ổn định|phát triển|suy thoái]].
: c) Quần thể C có dạng [[suy thoái|phát triển|ổn định]], số lượng cá thể có xu hướng [[giảm|tăng|không đổi]].
@ Hoạt động 5. Tăng trưởng quần thể
Quan sát hai đường cong.{{H.chu_s()}}
: a) Đường (1) là tăng trưởng theo [[tiềm năng sinh học|môi trường có giới hạn]], có dạng chữ [[J|S]].
: b) Đường (2) là tăng trưởng trong [[môi trường có giới hạn|điều kiện lí tưởng]], có dạng chữ [[S|J]].
: c) Ở đường (2), tốc độ tăng trưởng lớn nhất khi số lượng cá thể bằng khoảng [[một nửa|toàn bộ|một phần mười]] sức chứa của môi trường (điểm uốn).
: d) Bốn nhân tố làm thay đổi kích thước quần thể: mức sinh sản và mức [[nhập cư|cạnh tranh|xuất cư]] làm tăng; mức tử vong và mức [[xuất cư|nhập cư|sinh sản]] làm giảm.
! kích thước quần thể ở thời điểm t: Nₜ = N₀ + B − D + I − E (sinh, tử, nhập cư, xuất cư).
@@ II. Luyện tập
@ Bài 1. Kiểu biến động số lượng
% Theo chu kì | Không theo chu kì
* Muỗi tăng nhiều vào mùa mưa hằng năm :: Theo chu kì
* Tràm giảm mạnh sau vụ cháy rừng U Minh Thượng năm 2002 :: Không theo chu kì
* Mèo rừng và thỏ ở Canada biến động 9 – 10 năm một lần :: Theo chu kì
* Cá chết hàng loạt do chất thải công nghiệp :: Không theo chu kì
@ Bài 2. Tính toán
Một khu rừng 250 ha có 1 000 con chim sẻ. Trong một năm có 300 con mới nở sống sót, 220 con chết, 40 con bay tới, 20 con bay đi.
: a) Mật độ ban đầu là [[4 con/ha|0,25 con/ha|40 con/ha]].
: b) Sau một năm, kích thước quần thể là [[1 100 con|1 080 con|1 060 con]].
: c) Trong năm đó quần thể đã [[tăng 10%|giảm 10%|tăng 30%]].
@w Bài 3. Kích thước tối thiểu
Vì sao khi kích thước quần thể giảm xuống dưới mức tối thiểu, quần thể dễ rơi vào tuyệt chủng?
> Số cá thể quá ít nên: hỗ trợ giữa các cá thể giảm, khả năng chống chọi với môi trường kém; đực, cái khó gặp nhau, tỉ lệ sinh giảm; giao phối cận huyết tăng, allele lặn có hại biểu hiện; đa dạng di truyền thấp và dễ bị tác động ngẫu nhiên (thiên tai, dịch bệnh) xoá sổ.
@@ III. Vận dụng
@w Bài 4. Khai thác cá
Ở một hồ, mẻ lưới thu được chủ yếu là cá con. Em nhận xét gì về tình trạng khai thác và nên khuyên người dân làm gì?
> Cá con chiếm đa số, cá lớn rất ít chứng tỏ hồ đã bị khai thác quá mức. Nên tạm dừng hoặc hạn chế đánh bắt, dùng lưới mắt to để cá nhỏ thoát ra, cấm đánh bắt vào mùa sinh sản, không dùng điện, chất nổ, và có thể thả bổ sung cá giống.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Tập hợp nào sau đây là một quần thể sinh vật?
= Các cây tràm ở rừng U Minh Thượng
- Các con cá trong Hồ Tây
- Các cây cỏ trên đồng cỏ
- Các con chim trong vườn quốc gia
> Chỉ tập hợp cây tràm gồm các cá thể cùng loài. "Cá", "cỏ", "chim" gồm nhiều loài.
? Đặc trưng nào sau đây KHÔNG phải của quần thể?
= Độ đa dạng về loài
- Mật độ cá thể
- Tỉ lệ giới tính
- Nhóm tuổi
> Độ đa dạng loài là đặc trưng của quần xã.
? Các cây thông liền rễ trong rừng sinh trưởng nhanh và chịu hạn tốt hơn cây sống riêng rẽ. Đây là quan hệ
= hỗ trợ cùng loài
- cạnh tranh cùng loài
- cộng sinh
- hội sinh
> Cộng sinh và hội sinh là quan hệ khác loài.
? Cạnh tranh giữa các cá thể cùng loài xuất hiện khi
= mật độ tăng cao, nguồn sống không đủ
- mật độ rất thấp
- nguồn sống dư thừa
- các cá thể thuộc các loài khác nhau
> Khi đó các cá thể tranh giành thức ăn, nơi ở, ánh sáng, bạn tình.
? Hiện tượng tự tỉa thưa ở thực vật là biểu hiện của
= cạnh tranh cùng loài
- hỗ trợ cùng loài
- kí sinh
- ức chế – cảm nhiễm
> Cây mọc dày cạnh tranh ánh sáng, nước, khoáng làm nhiều cây yếu chết.
? Kiểu phân bố nào giúp các cá thể hỗ trợ nhau chống lại điều kiện bất lợi?
= Phân bố theo nhóm
- Phân bố đều
- Phân bố ngẫu nhiên
- Phân bố theo tầng
> Phân bố theo tầng là cấu trúc của quần xã.
? Phân bố đều xảy ra khi
= điều kiện sống đồng đều, các cá thể cạnh tranh gay gắt
- điều kiện sống đồng đều, các cá thể không cạnh tranh gay gắt
- nguồn sống tập trung ở từng khu vực
- các cá thể sống thành bầy đàn
> Ví dụ chim cánh cụt, chim hải âu làm tổ cách đều nhau.
? Kích thước tối đa của quần thể là
= số lượng cá thể lớn nhất phù hợp với sức chứa của môi trường
- số lượng cá thể ít nhất để quần thể tồn tại
- diện tích lớn nhất mà quần thể chiếm giữ
- số lượng cá thể sinh ra nhiều nhất trong một năm
> Vượt quá giới hạn này, cạnh tranh, ô nhiễm, bệnh tật tăng làm số lượng giảm.
? Quần thể có tháp tuổi đáy rộng, đỉnh nhọn là quần thể
= đang phát triển
- ổn định
- suy thoái
- sắp tuyệt chủng
> Nhóm trước sinh sản chiếm tỉ lệ cao.
? Đường cong tăng trưởng theo tiềm năng sinh học có dạng chữ
= J
- S
- U
- L
> Khi nguồn sống không giới hạn, số lượng tăng theo hàm mũ.
? Đường cong tăng trưởng trong môi trường có giới hạn có dạng chữ
= S
- J
- V
- C
> Tăng chậm, tăng nhanh, rồi chậm lại và ổn định quanh sức chứa môi trường.
? Nhân tố nào làm tăng kích thước quần thể?
= Mức nhập cư
- Mức tử vong
- Mức xuất cư
- Mật độ quá cao
> Mức sinh sản và nhập cư làm tăng; tử vong và xuất cư làm giảm.
? Biến động nào sau đây là biến động theo chu kì mùa?
= Ếch nhái xuất hiện nhiều vào mùa mưa
- Thỏ giảm mạnh do nhiễm virus
- Cây rừng chết hàng loạt do cháy
- Bò sát giảm do đợt rét bất thường
> Mùa mưa lặp lại hằng năm.
? Đặc trưng nào của quần thể ảnh hưởng đến mức độ sử dụng nguồn sống, mức sinh sản và mức tử vong nên được coi là rất quan trọng?
= Mật độ cá thể
- Kiểu phân bố
- Tỉ lệ giới tính
- Màu sắc cá thể
> Mật độ quá cao gây cạnh tranh gay gắt; quá thấp giảm hỗ trợ và khả năng sinh sản.
? Trong chăn nuôi gà lấy trứng thương phẩm, người ta điều chỉnh tỉ lệ giới tính theo hướng
= nuôi chủ yếu gà mái
- nuôi chủ yếu gà trống
- giữ trống : mái bằng 1 : 1
- không quan tâm giới tính
> Chỉ gà mái đẻ trứng; không cần trứng có phôi nên hầu như không nuôi gà trống.
?ds Xét quan hệ cạnh tranh cùng loài.
+ Giúp duy trì mật độ phù hợp với sức chứa của môi trường. > Làm tăng tử vong, xuất cư, giảm sinh sản khi mật độ cao.
+ Cá thể có sức cạnh tranh tốt sống sót nhiều hơn. > Là cơ sở cho chọn lọc tự nhiên.
- Luôn dẫn đến diệt vong của quần thể. > Thường có lợi cho sự tồn tại của quần thể.
- Càng giảm khi mật độ càng tăng. > Mật độ tăng thì cạnh tranh tăng.
?ds Xét kích thước quần thể.
+ Loài có kích thước cơ thể lớn thường có kích thước quần thể nhỏ. > Ví dụ voi so với kiến: nhu cầu nguồn sống mỗi cá thể lớn.
- Kích thước quần thể luôn không thay đổi. > Thay đổi theo sinh, tử, nhập cư, xuất cư.
+ Khi dưới mức tối thiểu, quần thể dễ suy giảm tới diệt vong. > Do giảm hỗ trợ, giao phối cận huyết.
- Kích thước tối đa là số cá thể cần để quần thể duy trì nòi giống. > Đó là kích thước tối thiểu.
?ds Xét tăng trưởng của quần thể người.
+ Dân số thế giới tăng nhanh từ thế kỉ XVIII tới nay. > Nhờ tiến bộ về y tế, lương thực, công nghiệp.
+ Tốc độ tăng dân số thế giới đã giảm so với thập niên 1960. > Đỉnh khoảng 2,2% mỗi năm, sau đó giảm dần.
- Dân số tăng nhanh không ảnh hưởng đến môi trường. > Gây cạn kiệt tài nguyên, ô nhiễm.
- Dân số loài người không chịu giới hạn nào của môi trường. > Trái Đất có tài nguyên và sức chứa hữu hạn.
?tl Phân biệt tăng trưởng theo tiềm năng sinh học và tăng trưởng trong môi trường có giới hạn (điều kiện, đặc điểm, dạng đồ thị).
> Theo tiềm năng sinh học: nguồn sống dồi dào, không gian không giới hạn; số lượng tăng theo hàm mũ; đường cong chữ J.<br>Trong môi trường có giới hạn: nguồn sống có hạn; ban đầu tăng chậm, sau tăng nhanh tới điểm uốn, rồi chậm dần và ổn định quanh sức chứa môi trường; đường cong chữ S. Trong tự nhiên hầu hết quần thể tăng trưởng theo kiểu này.
?tl Nêu ba kiểu phân bố cá thể trong quần thể, điều kiện xuất hiện và ví dụ.
> Theo nhóm: điều kiện sống không đồng đều, cá thể sống bầy đàn; ví dụ đàn trâu rừng, bụi tre.<br>Đều: điều kiện đồng đều, cạnh tranh gay gắt; ví dụ chim hải âu làm tổ.<br>Ngẫu nhiên: điều kiện đồng đều, không cạnh tranh gay gắt; ví dụ cây gỗ trong rừng nhiệt đới, sò sống trong phù sa.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Một quần thể có 1 200 cá thể. Trong một năm tỉ lệ sinh 12%, tử vong 8%, xuất cư 2%, không có nhập cư. Sau một năm, quần thể có
= 1 224 cá thể
- 1 248 cá thể
- 1 176 cá thể
- 1 344 cá thể
> Tỉ lệ tăng: 12 − 8 − 2 = 2%. 1 200 · 1,02 = 1 224.
? Ở một quần thể cá, tỉ lệ nhóm tuổi trước sinh sản : đang sinh sản : sau sinh sản là 15% : 50% : 35%. Quần thể này
= đang suy giảm số lượng
- đang tăng trưởng nhanh
- ở trạng thái ổn định
- chưa khai thác hết tiềm năng sinh sản
> Ít cá con nên không đủ thay thế cá già.
? Khi khảo sát một đồng cỏ 100 ha, người ta đặt 20 ô tiêu chuẩn 10 m² và đếm được tổng 160 cây hoa cúc dại. Mật độ cây là
= 0,8 cây/m²
- 8 cây/m²
- 1,6 cây/m²
- 0,16 cây/m²
> 160 : (20 · 10) = 0,8 cây/m².
? Tại điểm uốn của đường cong chữ S thì
= tốc độ tăng trưởng của quần thể đạt lớn nhất
- số lượng cá thể đạt lớn nhất
- mức sinh sản bằng mức tử vong
- nguồn sống đã cạn kiệt hoàn toàn
> Sau điểm uốn, tốc độ tăng giảm dần; khi sinh bằng tử thì số lượng ổn định quanh K.
? Muốn khai thác lâu dài một quần thể cá với sản lượng cao, nên giữ số lượng cá ở mức
= khoảng một nửa sức chứa của môi trường
- bằng đúng sức chứa của môi trường
- ngay dưới kích thước tối thiểu
- càng thấp càng tốt
> Ở mức K/2, quần thể bù đắp lượng bị khai thác nhanh nhất.
? Nguyên nhân chính làm số lượng thỏ và mèo rừng Canada biến động theo chu kì 9 – 10 năm là
= quan hệ giữa vật ăn thịt và con mồi cùng nguồn thức ăn của thỏ
- hoạt động săn bắn bất thường của con người
- các trận cháy rừng xảy ra ngẫu nhiên
- hiện tượng ngày đêm dài ngắn khác nhau
> Thỏ tăng kéo theo mèo rừng tăng, sau đó thỏ giảm kéo theo mèo rừng giảm.
? Nhân tố nào thường tác động KHÔNG phụ thuộc mật độ quần thể?
= Nhiệt độ, lũ lụt
- Cạnh tranh thức ăn
- Dịch bệnh truyền nhiễm
- Vật ăn thịt
> Nhân tố vô sinh thường tác động như nhau dù quần thể đông hay thưa.
? Nuôi tôm với mật độ quá dày thường làm
= tôm chậm lớn, dễ nhiễm bệnh, tỉ lệ chết tăng
- tôm lớn nhanh vì hỗ trợ nhau tìm thức ăn
- nước ao sạch hơn nhờ nhiều tôm
- sức chứa của ao tăng lên
> Mật độ vượt mức thích hợp gây thiếu oxygen, ô nhiễm nước, cạnh tranh.
? Ở một loài cá biển sâu, cá đực rất nhỏ, sống bám và hút chất dinh dưỡng từ cá cái. Hiện tượng "kí sinh cùng loài" này có ý nghĩa
= giảm nhu cầu thức ăn mà vẫn đảm bảo sinh sản
- làm tăng cạnh tranh giữa các con cái
- tiêu diệt các cá thể cái yếu
- tăng kích thước quần thể vượt sức chứa
> Nguồn thức ăn ở biển sâu rất khan hiếm.
? Một loài chim có 50 con, sống trên đảo nhỏ. Để cứu loài, biện pháp ít phù hợp nhất là
= bắt toàn bộ con đực đưa đi trưng bày
- bảo vệ nơi làm tổ trong mùa sinh sản
- nhân nuôi rồi thả bổ sung cá thể
- kiểm soát chuột ăn trứng chim
> Mất con đực thì quần thể không sinh sản được.
? Quần thể vi khuẩn E. coli nhân đôi 20 phút một lần trong điều kiện lí tưởng. Từ 1 tế bào, sau 3 giờ có
= 512 tế bào
- 9 tế bào
- 18 tế bào
- 1 024 tế bào
> 3 giờ = 180 phút = 9 lần phân chia: 2⁹ = 512.
?ds Theo dõi một quần thể hươu trên đảo: năm 0 thả 20 con; năm 5: 120 con; năm 10: 600 con; năm 12: 900 con; năm 15: 300 con; năm 20: 280 con; năm 25: 295 con.
+ Giai đoạn đầu quần thể tăng nhanh vì nguồn sống dồi dào. > Từ 20 lên 900 con sau 12 năm.
+ Sau năm 12, số lượng giảm mạnh có thể do thức ăn cạn kiệt. > Quần thể vượt quá sức chứa của đảo.
- Sức chứa hiện tại của đảo khoảng 900 con. > Số lượng ổn định quanh 300 con nên sức chứa khoảng 300.
+ Từ năm 15 đến năm 25, mức sinh sản gần bằng mức tử vong. > Số lượng dao động rất ít quanh 290 con.
?ds Hai tháp tuổi của quần thể người: nước P có 42% dân số dưới 15 tuổi, 4% trên 65 tuổi; nước Q có 13% dưới 15 tuổi, 28% trên 65 tuổi.
+ Nước P có tháp tuổi dạng phát triển. > Nhóm trẻ chiếm tỉ lệ rất cao.
- Nước Q có nguy cơ bùng nổ dân số trong thời gian tới. > Q có dân số già, xu hướng giảm.
+ Nước P cần đầu tư nhiều trường học, y tế cho trẻ em. > Tỉ lệ trẻ em lớn.
+ Nước Q có nguy cơ thiếu lao động. > Ít người trẻ thay thế người về hưu.
?so Một rừng keo rộng 500 ha có 2 quần thể: đầu năm khảo sát một loài chim được mật độ 0,4 cá thể/ha; cuối năm mật độ là 0,46 cá thể/ha. Số cá thể tăng thêm trong năm là bao nhiêu? | 30 | cá thể
> (0,46 − 0,4) · 500 = 30 cá thể.
?so Quần thể cò đầu năm có 500 con, cuối năm có 520 con. Trong năm có 90 con chết, 15 con nhập cư, 25 con xuất cư. Có bao nhiêu con được sinh ra? | 120 | con
> 520 = 500 + B − 90 + 15 − 25, suy ra B = 120.
?so Phương pháp bắt – đánh dấu – thả lại: lần 1 bắt và đánh dấu 60 con ốc rồi thả; lần 2 bắt 80 con, có 12 con mang dấu. Ước tính quần thể có bao nhiêu con? | 400 | con
> N = 60 · 80 : 12 = 400.
?so Dân số một tỉnh là 1 500 000 người, tỉ lệ tăng tự nhiên 1%/năm, không có di cư. Sau 2 năm dân số là bao nhiêu nghìn người (làm tròn đến hàng phần mười)? | 1530.2 | nghìn người
> 1 500 · 1,01² = 1 530,15, làm tròn 1530,2 (nghìn người).
?tl Trình bày cơ chế điều chỉnh số lượng cá thể của quần thể về trạng thái cân bằng.
> Khi mật độ thấp, nguồn sống dồi dào: sức sinh sản tăng, tử vong giảm, nhập cư tăng nên số lượng tăng.<br>Khi mật độ quá cao: thiếu thức ăn, nơi ở; cạnh tranh, dịch bệnh, kẻ thù tăng, làm tử vong và xuất cư tăng, sinh sản giảm nên số lượng giảm.<br>Nhờ đó số lượng dao động quanh mức cân bằng phù hợp với sức chứa của môi trường.
?tl Nêu ba ứng dụng hiểu biết về quần thể trong trồng trọt, chăn nuôi, bảo tồn.
> Trồng trọt: gieo cấy đúng mật độ, trồng thẳng hàng (phân bố đều) để giảm cạnh tranh ánh sáng, dinh dưỡng.<br>Chăn nuôi: nuôi mật độ hợp lí; chọn tỉ lệ đực, cái theo mục đích.<br>Bảo tồn: xác định kích thước tối thiểu, tỉ lệ giới tính, nhóm tuổi để đánh giá nguy cơ; quy định mùa vụ, kích thước khai thác.
# nc | Bài tập vận dụng | Nâng cao | 35
? Hai loài: loài R đẻ nhiều con nhỏ, vòng đời ngắn; loài K đẻ ít con, chăm sóc con lâu, tuổi thọ cao. Khi cả hai cùng bị săn bắt với tỉ lệ 30% mỗi năm, dự đoán đúng là
= loài K dễ bị suy kiệt hơn vì phục hồi chậm
- loài R dễ bị suy kiệt hơn vì cơ thể nhỏ
- cả hai loài phục hồi nhanh như nhau
- loài K phục hồi nhanh hơn vì chăm sóc con tốt
> Các loài thú lớn, cá mập… thuộc nhóm phục hồi chậm.
? Một quần thể tăng trưởng theo chữ S với sức chứa K = 1 000. Tốc độ tăng trưởng lớn nhất khi N bằng
= 500
- 100
- 900
- 1 000
> Tốc độ tăng tỉ lệ với N(K − N)/K, lớn nhất khi N = K/2.
? Ở loài ruồi giấm nuôi trong lọ kín thức ăn có hạn không bổ sung, sau khi đạt cực đại, số lượng giảm về 0. Nguyên nhân đúng nhất là
= nguồn sống cạn kiệt, chất thải tích tụ
- quần thể đạt kích thước tối thiểu
- xuất cư ra khỏi lọ
- tháp tuổi chuyển sang dạng phát triển
> Lọ kín không có sự bù đắp nguồn sống nên sức chứa giảm dần về 0.
? Dùng phương pháp bắt – đánh dấu – thả lại với chim hải âu, một số con bị rơi mất dấu trước lần bắt thứ hai. Kết quả ước lượng kích thước quần thể sẽ
= lớn hơn thực tế
- nhỏ hơn thực tế
- đúng bằng thực tế
- không tính được
> Số con có dấu bắt lại (mẫu số) giảm nên N tính ra tăng.
?ds Một hồ có 8 000 con cá thuộc một loài; sức chứa K = 10 000. Tốc độ tăng trưởng mỗi năm tính theo công thức ΔN = r·N·(K − N)/K với r = 0,5.
+ Năm đầu quần thể tăng 800 con. > 0,5 · 8 000 · 2 000/10 000 = 800.
- Nếu N = 5 000 thì quần thể tăng ít hơn so với N = 8 000. > 0,5 · 5 000 · 0,5 = 1 250 con, nhiều hơn.
+ Đánh bắt 1 250 con mỗi năm khi N = 5 000 giữ cho quần thể ổn định. > Lượng đánh bắt bằng lượng tăng thêm.
- Đánh bắt 1 500 con mỗi năm vẫn bền vững. > Vượt mức tăng lớn nhất 1 250 nên quần thể sẽ giảm dần.
?so Một quần thể chuột có 50 đực và 50 cái. Mỗi năm mỗi con cái trung bình sinh 8 con sống sót, tỉ lệ đực : cái ở con là 1 : 1; chưa có tử vong, con sinh ra năm sau mới sinh sản. Sau 2 năm quần thể có bao nhiêu con? | 2500 | con
> Năm 1: 100 + 50 · 8 = 500 (250 cái). Năm 2: 500 + 250 · 8 = 2500 con.
?tl Voi châu Á ở Việt Nam chỉ còn các đàn nhỏ, phân tán. Dựa vào đặc trưng của quần thể, hãy phân tích nguy cơ và đề xuất biện pháp bảo tồn.
> Nguy cơ: kích thước mỗi đàn có thể dưới mức tối thiểu; tỉ lệ giới tính lệch (voi đực bị săn lấy ngà); voi sinh sản chậm, mỗi lứa một con; giao phối cận huyết; rừng bị chia cắt ngăn dòng gene; xung đột với người.<br>Biện pháp: bảo vệ và nối liền sinh cảnh bằng hành lang sinh thái; chống săn bắt; theo dõi số lượng, giới tính, tuổi; trao đổi cá thể giữa các đàn khi cần; hỗ trợ sinh sản; giảm xung đột voi – người.
?tl Ruộng lúa cấy với các mật độ khác nhau cho kết quả: 25 khóm/m²: 52 tạ/ha; 40 khóm/m²: 65 tạ/ha; 55 khóm/m²: 60 tạ/ha; 70 khóm/m²: 48 tạ/ha. Nhận xét và giải thích.
> Năng suất tăng khi mật độ tăng từ 25 đến 40 khóm/m², sau đó giảm. Mật độ thấp chưa tận dụng hết đất, ánh sáng, ít bông trên đơn vị diện tích; mật độ quá cao làm cạnh tranh ánh sáng, dinh dưỡng, sâu bệnh tăng, bông nhỏ. Trong các mức đã thử, 40 khóm/m² là thích hợp nhất; muốn chính xác hơn có thể thử thêm các mức quanh 40.
""")
