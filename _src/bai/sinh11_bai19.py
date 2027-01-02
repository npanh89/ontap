from thpt import bai
B = bai("sinh11", 19, "Khái quát về sinh trưởng và phát triển ở sinh vật", "📏", """
📏 | Sinh trưởng | Tăng kích thước, khối lượng
🦋 | Phát triển | Sinh trưởng, phân hóa, phát sinh hình thái
🔄 | Vòng đời | Các giai đoạn lặp lại qua các thế hệ
⏳ | Tuổi thọ | Thời gian sống và các yếu tố ảnh hưởng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sinh trưởng và phát triển
: a) Sinh trưởng là sự tăng về [[kích thước và khối lượng|số loài|số nhiễm sắc thể]] của cơ thể do tăng số lượng và kích thước [[tế bào|nhiễm sắc thể|enzyme]].
: b) Phát triển gồm ba quá trình liên quan với nhau: sinh trưởng, [[phân hóa tế bào|đột biến|tiêu hóa]] và phát sinh hình thái cơ quan, cơ thể.
: c) Hạt nảy mầm thành cây con, cây con lớn lên rồi ra hoa, kết quả là ví dụ về [[phát triển|hô hấp|cảm ứng]].
! sinh trưởng là cơ sở của phát triển; phát triển lại thúc đẩy hoặc kìm hãm sinh trưởng.
@ Hoạt động 2. Nhận diện dấu hiệu
% Sinh trưởng | Phân hóa tế bào | Phát sinh hình thái
* Em bé tăng từ 3 kg lên 9 kg :: Sinh trưởng
* Tế bào phôi biến đổi thành tế bào cơ, tế bào thần kinh :: Phân hóa tế bào
* Chi trước của nòng nọc mọc ra :: Phát sinh hình thái
* Cây ngô cao thêm 20 cm :: Sinh trưởng
* Nụ hoa hình thành ở đầu cành :: Phát sinh hình thái
@ Hoạt động 3. Vòng đời và tuổi thọ
{{chu_trinh("Trứng > Nòng nọc > Ếch con > Ếch trưởng thành", giua="Vòng đời của ếch")}}
: a) Vòng đời là khoảng thời gian tính từ khi cơ thể được sinh ra, lớn lên, [[sinh sản|ngủ đông|di cư]] tạo cơ thể mới, già đi rồi chết.
: b) Tuổi thọ của một sinh vật là [[thời gian sống|số lần sinh sản|kích thước tối đa]] của sinh vật đó.
: c) Tuổi thọ trung bình của loài là [[trung bình thời gian sống của các cá thể|thời gian sống của cá thể già nhất|thời gian sống của cá thể chết sớm nhất]] trong loài.
! tuổi thọ của loài do kiểu gene quy định và chịu ảnh hưởng của môi trường.
@@ II. Luyện tập
@ Bài 1. Yếu tố ảnh hưởng đến tuổi thọ con người
% Yếu tố bên trong | Yếu tố bên ngoài
* Di truyền :: Yếu tố bên trong
* Chế độ ăn uống :: Yếu tố bên ngoài
* Mức độ luyện tập thể thao :: Yếu tố bên ngoài
* Không khí ô nhiễm :: Yếu tố bên ngoài
@ Bài 2. Ứng dụng hiểu biết về vòng đời
% Chăm sóc đúng giai đoạn | Thu hoạch đúng lúc | Diệt sinh vật gây hại
* Bón thúc cho lúa vào thời kì đẻ nhánh :: Chăm sóc đúng giai đoạn
* Xuất chuồng gà thịt khi tốc độ lớn bắt đầu chậm lại :: Thu hoạch đúng lúc
* Diệt bọ gậy trong chum, vại nước :: Diệt sinh vật gây hại
* Hái chè khi búp còn non :: Thu hoạch đúng lúc
@w Bài 3. Mối quan hệ
Lấy ví dụ ở cây đậu để giải thích mối quan hệ giữa sinh trưởng và phát triển.
> Hạt đậu nảy mầm, cây con tăng số lá, chiều cao (sinh trưởng). Khi đạt đến kích thước và tích lũy đủ chất nhất định, cây ra hoa (phát triển). Nếu cây còi cọc do sinh trưởng kém thì ra hoa ít hoặc muộn. Khi ra hoa, tạo quả thì sinh trưởng của thân, lá chậm lại. Như vậy hai quá trình liên quan mật thiết và xen kẽ nhau.
@@ III. Vận dụng
@w Bài 4. Sống khỏe, sống lâu
Đề xuất bốn biện pháp nâng cao tuổi thọ của con người, mỗi biện pháp nêu một lí do.
> Ăn uống cân đối, nhiều rau quả: đủ chất, giảm nguy cơ béo phì, tim mạch. Tập thể dục đều đặn: tăng sức bền của tim, phổi, xương. Không hút thuốc, hạn chế rượu bia: giảm nguy cơ ung thư, bệnh gan. Ngủ đủ, giảm căng thẳng: hệ thần kinh, miễn dịch phục hồi. Có thể thêm: khám sức khỏe định kì, giữ môi trường trong sạch.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Sinh trưởng ở sinh vật là
= sự tăng kích thước và khối lượng của cơ thể
- sự biến đổi chức năng của tế bào
- sự hình thành các cơ quan mới
- sự tạo ra các cá thể mới
> Sinh trưởng có cơ sở là tăng số lượng và kích thước tế bào.
? Phát triển ở sinh vật gồm
= sinh trưởng, phân hóa tế bào và phát sinh hình thái
- sinh trưởng, sinh sản và cảm ứng
- phân hóa tế bào, hô hấp và bài tiết
- phát sinh hình thái, tiêu hóa và vận động
> Đây là toàn bộ những biến đổi diễn ra trong đời sống cá thể.
? Cơ sở tế bào học của sự tăng số lượng tế bào trong sinh trưởng là
= nguyên phân
- giảm phân
- thụ tinh
- đột biến gene
> Nguyên phân tạo các tế bào con có bộ nhiễm sắc thể giống tế bào mẹ.
? Phân hóa tế bào là
= quá trình tế bào biến đổi thành các loại tế bào có cấu trúc, chức năng khác nhau
- quá trình tế bào tăng kích thước nhưng giữ nguyên chức năng
- quá trình tế bào già đi và chết
- quá trình tế bào nhân đôi nhiễm sắc thể
> Ví dụ từ tế bào phôi tạo nên tế bào cơ, hồng cầu, neuron.
? Hiện tượng nào là ví dụ về sinh trưởng?
= Chiều cao cây lúa tăng từ 30 cm lên 50 cm
- Cây lúa trổ bông
- Hạt lúa nảy mầm ra rễ mầm
- Tế bào mô phân sinh biến thành mạch gỗ
> Tăng chiều cao là thay đổi về kích thước. Trổ bông, ra rễ là phát triển; biến thành mạch gỗ là phân hóa.
? Vòng đời của sinh vật là
= các giai đoạn từ khi sinh ra, lớn lên, sinh sản, già rồi chết, lặp lại qua các thế hệ
- thời gian từ khi sinh ra đến khi trưởng thành
- thời gian giữa hai lần sinh sản liên tiếp
- thời gian cá thể có kích thước lớn nhất
> Vòng đời lặp lại ở các thế hệ nối tiếp nhau.
? Tuổi thọ của sinh vật là
= thời gian sống của sinh vật
- tuổi bắt đầu sinh sản
- số thế hệ trong một năm
- thời gian sinh trưởng nhanh nhất
> Tuổi thọ trung bình của loài tính từ các cá thể trong loài.
? Yếu tố bên trong quyết định tuổi thọ của loài là
= di truyền
- ánh sáng
- khí hậu
- thức ăn
> Ba yếu tố còn lại thuộc môi trường bên ngoài.
? Trong vòng đời của muỗi, biện pháp diệt muỗi hiệu quả và ít độc hại là tác động vào giai đoạn
= bọ gậy (ấu trùng) sống trong nước
- muỗi trưởng thành đang bay
- muỗi đực hút nhựa cây
- muỗi cái sau khi đẻ trứng
> Ấu trùng tập trung trong nước nên dễ tiêu diệt: thả cá, đậy kín, thay nước.
? Ở sinh vật sinh sản hữu tính, sự phát triển của cá thể bắt đầu từ
= hợp tử
- tinh trùng
- trứng chưa thụ tinh
- cơ thể trưởng thành
> Hợp tử nguyên phân, phân hóa tạo nên cơ thể.
? Trứng ếch sau khi thụ tinh phát triển theo thứ tự
= phôi, nòng nọc, ếch con, ếch trưởng thành
- nòng nọc, phôi, ếch con, ếch trưởng thành
- ếch con, nòng nọc, phôi, ếch trưởng thành
- phôi, ếch con, nòng nọc, ếch trưởng thành
> Nòng nọc mọc chân, tiêu biến đuôi thành ếch con.
? Hiểu biết về vòng đời của cây trồng giúp con người
= chăm sóc và thu hoạch đúng thời điểm
- làm cây không bao giờ già
- thay đổi loài cây này thành loài khác
- bỏ qua việc bón phân, tưới nước
> Mỗi giai đoạn cây cần nước, phân bón khác nhau.
? Loài nào sau đây có tuổi thọ trung bình cao nhất?
= Rùa cạn khổng lồ
- Chuột nhắt
- Gà
- Ruồi giấm
> Rùa khổng lồ có thể sống trên 100 năm; ruồi giấm chỉ vài tuần đến vài tháng.
? Nhận định đúng về mối quan hệ giữa sinh trưởng và phát triển là
= sinh trưởng và phát triển liên quan mật thiết, xen kẽ nhau
- hai quá trình hoàn toàn độc lập
- phát triển luôn kết thúc rồi sinh trưởng mới bắt đầu
- sinh trưởng chỉ có ở động vật, phát triển chỉ có ở thực vật
> Sinh trưởng là một thành phần của phát triển.
? Chỉ số nào thường dùng để theo dõi sinh trưởng của trẻ em?
= Chiều cao và cân nặng
- Nhóm máu
- Màu tóc
- Số lượng răng sữa đã rụng
> Hai chỉ số này phản ánh kích thước, khối lượng cơ thể.
?ds Xét khái niệm sinh trưởng và phát triển.
+ Tăng khối lượng cơ thể do lớn lên là sinh trưởng. > Khối lượng là một dấu hiệu của sinh trưởng.
+ Phát triển bao gồm cả sinh trưởng. > Phát triển gồm ba quá trình.
- Phân hóa tế bào không liên quan đến phát triển. > Phân hóa là một thành phần của phát triển.
- Cơ thể đơn bào không có sinh trưởng. > Tế bào đơn bào vẫn tăng kích thước trước khi phân chia.
?ds Xét vòng đời và tuổi thọ.
+ Vòng đời của các loài khác nhau có độ dài khác nhau. > Muỗi vài tuần, voi vài chục năm.
- Tuổi thọ của mọi cá thể cùng loài đều bằng nhau. > Còn tùy môi trường sống, sức khỏe và kiểu gene từng cá thể.
+ Chế độ ăn uống ảnh hưởng đến tuổi thọ của người. > Đây là yếu tố bên ngoài.
- Tuổi thọ con người chỉ do di truyền quyết định. > Còn phụ thuộc lối sống, môi trường, y tế.
?ds Xét ứng dụng hiểu biết về vòng đời.
+ Diệt sâu hại nên chọn giai đoạn dễ bị tác động nhất. > Hiệu quả cao, tiết kiệm.
+ Nuôi gà thịt nên xuất chuồng khi gà lớn chậm lại. > Nuôi thêm tốn thức ăn mà tăng khối lượng ít.
- Cây trồng cần lượng nước, phân như nhau ở mọi giai đoạn. > Nhu cầu thay đổi theo giai đoạn.
- Chỉ cần diệt bướm trưởng thành là hết sâu hại. > Trứng, sâu non, nhộng vẫn còn.
?tl Phân biệt sinh trưởng và phát triển. Cho ví dụ ở người.
> Sinh trưởng: tăng kích thước, khối lượng cơ thể, ví dụ trẻ cao thêm 7 cm trong một năm.<br>Phát triển: toàn bộ biến đổi gồm sinh trưởng, phân hóa tế bào, phát sinh hình thái, ví dụ từ hợp tử thành phôi, thai, trẻ em rồi dậy thì, trưởng thành.
?tl Vẽ (mô tả bằng mũi tên) vòng đời của bướm và chỉ ra giai đoạn gây hại cho cây trồng.
> Trứng → sâu bướm (ấu trùng) → nhộng → bướm trưởng thành → trứng. Giai đoạn sâu bướm gây hại nhất vì ăn lá rất nhiều.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Một người 25 tuổi tập thể hình, cơ bắp to ra. Cơ sở tế bào chủ yếu là
= tăng kích thước các sợi cơ
- tăng số loại tế bào trong cơ thể
- giảm phân ở tế bào cơ
- biến tế bào mỡ thành tế bào cơ
> Tế bào cơ tổng hợp thêm protein nên to ra, số sợi cơ hầu như không đổi.
? Khi nòng nọc biến thành ếch con, đuôi tiêu biến. Nhận định đúng là
= phát triển bao gồm cả sự tiêu biến một số bộ phận
- đây là hiện tượng thoái hóa bệnh lí
- đây là sinh trưởng vì khối lượng đuôi tăng
- ếch ngừng phát triển kể từ lúc này
> Các tế bào ở đuôi chết theo chương trình, là một phần của phát sinh hình thái.
? Nhận xét nào đúng về cây tre: sống hàng chục năm, ra hoa một lần rồi chết?
= Sinh sản kết thúc vòng đời của cây tre
- Cây tre không có giai đoạn sinh sản
- Cây tre không có vòng đời
- Cây tre chỉ sinh trưởng, không phát triển
> Tre là cây nhiều năm nhưng chỉ ra hoa một lần trong đời.
? Trong chăn nuôi lợn thịt, thời điểm xuất chuồng có lợi nhất thường là khi
= tốc độ tăng khối lượng bắt đầu giảm rõ
- lợn vừa cai sữa
- lợn đã ngừng lớn từ lâu
- lợn đạt tuổi thọ tối đa
> Lúc này chi phí thức ăn cho mỗi kg tăng trọng bắt đầu cao.
? Nếu mọi con muỗi trưởng thành trong nhà bị diệt nhưng vài ngày sau lại có nhiều muỗi, nguyên nhân hợp lí là
= bọ gậy trong nước đọng quanh nhà tiếp tục phát triển thành muỗi
- muỗi đã chết sống lại
- thuốc diệt muỗi làm muỗi sinh sản nhanh hơn
- muỗi không có vòng đời
> Phải tác động vào nhiều giai đoạn của vòng đời, nhất là bọ gậy.
? Hai cây cùng giống, cùng tuổi nhưng cây A cao 1,5 m đã ra hoa, cây B cao 0,6 m chưa ra hoa. Kết luận hợp lí là
= điều kiện sống ảnh hưởng đến cả sinh trưởng và phát triển
- cây A và B chắc chắn khác loài
- sinh trưởng không liên quan đến phát triển
- cây B đã già hơn cây A
> Cây B sinh trưởng kém nên phát triển chậm.
? Vì sao tuổi thọ trung bình của người Việt Nam tăng trong nhiều thập kỉ qua?
= Do cải thiện dinh dưỡng, y tế và điều kiện sống
- Do bộ gene của người Việt thay đổi hoàn toàn
- Do số nhiễm sắc thể tăng lên
- Do con người không còn mắc bệnh
> Trong vài chục năm, bộ gene hầu như không đổi, thay đổi chủ yếu đến từ môi trường sống.
? Hạt đậu ngâm nước phồng to gấp đôi trước khi nảy mầm. Đây
= chưa phải là sinh trưởng thực sự vì chủ yếu do hút nước
- là phát triển vì hạt đã ra hoa
- là sinh trưởng vì số tế bào đã tăng gấp đôi
- là phân hóa tế bào
> Hạt khô, hạt chết ngâm nước cũng phồng lên. Sinh trưởng gắn với tăng sinh khối và tế bào.
? Loài nào có giai đoạn ấu trùng dài hơn nhiều so với giai đoạn trưởng thành?
= Ve sầu
- Voi
- Gà
- Người
> Ấu trùng ve sống dưới đất nhiều năm, ve trưởng thành chỉ sống vài tuần.
? Thông tin nào cần biết đầu tiên khi muốn phòng trừ một loài côn trùng hại lúa?
= Các giai đoạn trong vòng đời và thời gian mỗi giai đoạn
- Màu sắc yêu thích của côn trùng
- Khối lượng của con trưởng thành
- Tuổi thọ của cây lúa
> Từ đó chọn thời điểm và biện pháp hiệu quả nhất.
?ds Một đàn gà thịt được cân hằng tuần (số liệu giả định): tuần 4: 0,6 kg; tuần 6: 1,4 kg; tuần 8: 2,2 kg; tuần 10: 2,6 kg; tuần 12: 2,8 kg.
+ Khối lượng gà tăng liên tục từ tuần 4 đến tuần 12. > 0,6 < 1,4 < 2,2 < 2,6 < 2,8.
- Tốc độ tăng khối lượng lớn nhất ở tuần 10 đến 12. > Giai đoạn này chỉ tăng 0,2 kg, thấp nhất.
+ Nên xuất chuồng vào khoảng tuần 8 đến 10. > Sau đó gà lớn chậm lại rõ rệt.
+ Từ tuần 4 đến tuần 8, mỗi tuần gà tăng trung bình 0,4 kg. > (2,2 − 0,6) : 4 = 0,4 (kg).
?ds Xét vòng đời của muỗi vằn: trứng 2–3 ngày, bọ gậy 6–8 ngày, nhộng 2–3 ngày, muỗi trưởng thành sống khoảng 1 tháng.
+ Bọ gậy và nhộng sống trong nước. > Vì thế cần loại bỏ nước đọng.
+ Từ trứng đến khi thành muỗi mất ít nhất khoảng 10 ngày. > 2 + 6 + 2 = 10 (ngày).
- Thay nước lọ hoa một tháng một lần là đủ để chặn vòng đời. > Muỗi đã nở trước đó. Nên thay ít nhất mỗi tuần một lần.
- Muỗi non nở từ trứng giống hệt muỗi trưởng thành. > Ấu trùng là bọ gậy, rất khác muỗi trưởng thành.
?so Một trẻ cao 50 cm khi mới sinh và 75 cm khi tròn 1 tuổi. Chiều cao tăng bao nhiêu phần trăm so với lúc mới sinh? | 50 | %
> (75 − 50) : 50 · 100% = 50%.
?so Một hợp tử nguyên phân liên tiếp 6 lần. Số tế bào tạo thành là bao nhiêu? | 64 | tế bào
> 2⁶ = 64 (tế bào).
?so Năm con chuột thí nghiệm sống lần lượt 22, 25, 27, 24, 22 tháng. Tuổi thọ trung bình là bao nhiêu tháng? | 24 | tháng
> (22 + 25 + 27 + 24 + 22) : 5 = 120 : 5 = 24 (tháng).
?tl Nêu ba ví dụ về ứng dụng hiểu biết vòng đời sinh vật trong trồng trọt, chăn nuôi và phòng bệnh.
> Trồng trọt: bón thúc đạm khi lúa đẻ nhánh, bón kali khi làm đòng; thu hoạch đúng độ chín.<br>Chăn nuôi: chia khẩu phần theo lứa tuổi, xuất chuồng khi vật nuôi lớn chậm lại.<br>Phòng bệnh: diệt bọ gậy để phòng sốt xuất huyết.
?tl Vì sao nói sinh trưởng và phát triển là hai quá trình khác nhau nhưng không tách rời?
> Khác nhau: sinh trưởng là biến đổi về lượng (kích thước, khối lượng), phát triển gồm cả biến đổi về chất (phân hóa, hình thành cơ quan). Không tách rời: phải sinh trưởng đến mức nhất định mới chuyển giai đoạn phát triển; khi chuyển giai đoạn, tốc độ sinh trưởng thay đổi (dậy thì lớn nhanh, cây ra hoa lớn chậm lại).
# nc | Bài tập vận dụng | Nâng cao | 25
? Cá thể có kiểu gene tốt về tốc độ lớn nhưng bị nuôi thiếu thức ăn. Kết quả có thể là
= lớn chậm vì sinh trưởng phụ thuộc cả gene và môi trường
- vẫn lớn nhanh nhất vì gene quyết định tất cả
- gene tốt biến đổi thành gene xấu
- con vật ngừng trao đổi chất
> Gene quy định tiềm năng, môi trường quyết định mức biểu hiện.
? Đường cong sinh trưởng của nhiều sinh vật có dạng chữ S. Giai đoạn đi ngang ở cuối đường cong biểu thị
= cơ thể gần đạt kích thước tối đa, sinh trưởng rất chậm hoặc dừng
- cơ thể lớn nhanh nhất
- cơ thể vừa được sinh ra
- cơ thể chuyển sang loài khác
> Lúc đầu chậm, sau nhanh, cuối cùng chậm lại và ổn định.
? Tuổi thọ của cá thể nuôi nhốt trong vườn thú thường cao hơn trong tự nhiên chủ yếu vì
= không bị săn mồi, đủ thức ăn và được chữa bệnh
- bộ gene thay đổi khi bị nuôi nhốt
- không có quá trình lão hóa
- không có vòng đời
> Môi trường thuận lợi giúp cá thể sống gần tới giới hạn tuổi thọ của loài.
?ds So sánh hai chiến lược sống: loài X vòng đời 3 tuần, đẻ 200 trứng mỗi lứa; loài Y vòng đời 20 năm, mỗi lần sinh 1 con và chăm sóc lâu dài.
+ Loài X có khả năng phục hồi số lượng nhanh. > Vòng đời ngắn, số con nhiều.
- Loài Y dễ phục hồi khi bị săn bắt quá mức. > Sinh sản chậm nên rất khó phục hồi.
+ Nếu là sinh vật gây hại, loài X khó kiểm soát hơn. > Chúng nhanh chóng tạo ra thế hệ mới và có thể kháng thuốc.
- Tỉ lệ sống sót của con non loài X cao hơn loài Y. > Loài X không chăm sóc con nên đa số con non chết.
?so Một loài ruồi có vòng đời 20 ngày. Nếu điều kiện thuận lợi quanh năm (365 ngày), loài này có tối đa bao nhiêu thế hệ trọn vẹn trong một năm? | 18 | thế hệ
> 365 : 20 = 18,25 nên có 18 thế hệ trọn vẹn.
?tl Một nông dân chỉ phun thuốc khi thấy nhiều bướm bay trên ruộng rau. Hãy nhận xét và đề xuất cách làm tốt hơn dựa vào vòng đời của bướm.
> Khi bướm bay nhiều, chúng có thể đã đẻ trứng; thuốc diệt bướm không diệt được trứng và gây hại côn trùng có ích. Nên theo dõi đồng ruộng, bẫy đèn để dự báo thời điểm trứng nở, xử lí khi sâu còn non (dễ diệt, ăn ít), ưu tiên biện pháp sinh học: ong mắt đỏ kí sinh trứng, chế phẩm vi khuẩn Bt, ngắt ổ trứng, luân canh cây trồng.
?tl Có người nói: "Tuổi thọ do gene quyết định nên giữ gìn sức khỏe cũng vô ích". Em hãy phản biện.
> Gene quy định giới hạn tuổi thọ của loài và một phần nguy cơ bệnh, nhưng tuổi thọ thực tế của mỗi người phụ thuộc nhiều vào môi trường và lối sống. Dẫn chứng: tuổi thọ trung bình tăng nhanh khi y tế, dinh dưỡng cải thiện; người hút thuốc có tuổi thọ trung bình thấp hơn người không hút. Vì vậy lối sống lành mạnh vừa kéo dài tuổi thọ vừa tăng chất lượng sống.
""")
