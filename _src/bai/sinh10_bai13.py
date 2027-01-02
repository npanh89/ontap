from thpt import bai
B = bai("sinh10", 13, "Khái quát về chuyển hóa vật chất và năng lượng", "⚡", """
⚡ | Các dạng năng lượng | Động năng, thế năng, hóa năng
🔋 | ATP | "Đồng tiền" năng lượng của tế bào
🔑 | Enzyme | Cấu trúc, cơ chế, vai trò
📈 | Yếu tố ảnh hưởng | Nhiệt độ, pH, nồng độ, chất điều hòa
""", r"""
@@ I. Năng lượng và sự chuyển hóa năng lượng
@ Hoạt động 1. Các dạng năng lượng trong tế bào
% Hóa năng | Nhiệt năng | Cơ năng | Điện năng
* Năng lượng trong các liên kết của glucose, ATP :: Hóa năng
* Giữ ấm cho cơ thể :: Nhiệt năng
* Co cơ, chuyển động của roi :: Cơ năng
* Xung thần kinh :: Điện năng
! dạng năng lượng được tích lũy và sử dụng chủ yếu cho hoạt động sống là hóa năng.
@ Hoạt động 2. ATP
: a) Một phân tử ATP gồm: [[adenine|thymine|uracil]], đường [[ribose|deoxyribose|glucose]] và [[ba|hai|một]] gốc phosphate.
: b) Khi liên kết giữa các gốc phosphate ngoài cùng bị phá vỡ, năng lượng được [[giải phóng|tích lũy]] và tạo ra [[ADP và phosphate|glucose|nucleic acid]].
: c) ATP được tạo ra và sử dụng [[liên tục|một lần duy nhất]] trong tế bào.
% Tổng hợp chất | Vận chuyển chủ động | Sinh công cơ học
* Tạo protein từ amino acid :: Tổng hợp chất
* Bơm ion ngược chiều nồng độ :: Vận chuyển chủ động
* Co cơ :: Sinh công cơ học
@ Hoạt động 3. Chuyển hóa vật chất và năng lượng
% Tổng hợp (đồng hóa) | Phân giải (dị hóa)
* Tạo chất phức tạp từ chất đơn giản :: Tổng hợp (đồng hóa)
* Tiêu tốn năng lượng, tích lũy trong sản phẩm :: Tổng hợp (đồng hóa)
* Phân giải chất phức tạp thành chất đơn giản :: Phân giải (dị hóa)
* Giải phóng năng lượng :: Phân giải (dị hóa)
@@ II. Enzyme
@ Hoạt động 4. Khái niệm, cấu trúc và cơ chế
: a) Enzyme là chất [[xúc tác sinh học|dự trữ năng lượng|di truyền]], làm tăng tốc độ phản ứng và [[không bị biến đổi|bị tiêu hao]] sau phản ứng.
: b) Hầu hết enzyme có bản chất là [[protein|lipid|carbohydrate]]; một số cần thêm cofactor là ion kim loại hoặc vitamin.
: c) Vùng liên kết với cơ chất gọi là [[trung tâm hoạt động|cofactor|trung tâm phân bào]].
: d) Thứ tự: enzyme gắn cơ chất → [[phức hợp enzyme – cơ chất|sản phẩm tách ra]] → [[sản phẩm tách ra, enzyme trở lại như ban đầu|phức hợp enzyme – cơ chất]].
: e) Enzyme làm [[giảm|tăng]] năng lượng hoạt hóa của phản ứng.
@ Hoạt động 5. Các yếu tố ảnh hưởng đến hoạt tính enzyme
{{duong(["0,8 20,25 40,55 55,92 62,90 70,55 78,15 85,2"], "Nhiệt độ (°C)", "Hoạt tính", vx="0:0;28:20;55:40;85:60")}}
: a) Nhiệt độ tối ưu của enzyme trong hình khoảng [[40 °C|20 °C|60 °C]].
: b) Ở nhiệt độ quá cao, enzyme mất hoạt tính vì [[protein bị biến tính|cơ chất biến mất|ATP bị cạn]].
: c) Mỗi enzyme có một khoảng pH thích hợp, ví dụ pepsin của dạ dày là môi trường [[acid|kiềm|trung tính]].
: d) Chất làm giảm hoặc mất hoạt tính enzyme gọi là chất [[ức chế|hoạt hóa]].
@ Hoạt động 6. Điều hòa chuyển hóa
{{so_do("Chất A > Chất B > Chất C > Chất D", 76)}}
: Khi chất D quá nhiều, D ức chế enzyme xúc tác phản ứng [[A thành B|C thành D|D thành A]]. Đây là cơ chế [[ức chế ngược|hoạt hóa|biến tính]].
@@ III. Luyện tập và vận dụng
@w Bài 1. Cấu tạo phù hợp chức năng của ATP
Giải thích vì sao ATP được gọi là "đồng tiền" năng lượng.
> Các gốc phosphate mang điện âm đẩy nhau nên liên kết giữa chúng dễ bị phá vỡ, giải phóng năng lượng. ATP dễ dàng truyền gốc phosphate cho chất khác và trở thành ADP, sau đó ADP lại nhanh chóng gắn phosphate thành ATP. Mọi tế bào đều dùng ATP cho hầu hết các hoạt động cần năng lượng, giống như tiền được trao đổi trong xã hội.
@w Bài 2. Vì sao cơ thể cần đủ vitamin, khoáng vi lượng?
Trả lời ngắn gọn.
> Nhiều vitamin và ion khoáng là thành phần (cofactor) của enzyme. Thiếu chúng, enzyme không hoạt động được, chuyển hóa bị rối loạn, cơ thể chậm lớn, dễ mắc bệnh.
@w Bài 3. Sự xoang hóa của tế bào nhân thực
Việc tế bào nhân thực chia thành nhiều khoang có màng có lợi gì cho hoạt động của enzyme?
> Mỗi khoang có điều kiện (pH, nồng độ chất) phù hợp cho từng nhóm enzyme, enzyme và cơ chất tập trung nên phản ứng nhanh; các phản ứng trái ngược nhau diễn ra cùng lúc mà không cản trở nhau.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dạng năng lượng chủ yếu được tích lũy trong tế bào là
= hóa năng
- nhiệt năng
- cơ năng
- điện năng
> Nằm trong các liên kết hóa học của phân tử.
? ATP được cấu tạo từ
= adenine, ribose, ba gốc phosphate
- adenine, deoxyribose, ba gốc phosphate
- uracil, ribose, hai gốc phosphate
- thymine, ribose, một gốc phosphate
> ATP là viết tắt của adenosine triphosphate.
? Khi ATP giải phóng năng lượng, sản phẩm tạo thành là
= ADP và phosphate
- glucose và oxygen
- DNA và phosphate
- amino acid và ribose
> ADP sẽ được tái tạo thành ATP.
? Hoạt động nào sau đây KHÔNG cần ATP?
= `O2` khuếch tán qua màng
- Co cơ
- Tổng hợp protein
- Bơm `Na^+` – `K^+`
> Khuếch tán là vận chuyển thụ động.
? Chuyển hóa vật chất là
= tập hợp các phản ứng hóa học diễn ra trong tế bào
- sự di chuyển của tế bào
- sự trao đổi khí ở phổi
- quá trình lớn lên của cơ thể
> Luôn đi kèm với chuyển hóa năng lượng.
? Quá trình tổng hợp các chất (đồng hóa) có đặc điểm là
= tạo chất phức tạp từ chất đơn giản, tiêu tốn năng lượng
- tạo chất đơn giản từ chất phức tạp, giải phóng năng lượng
- tạo chất phức tạp từ chất đơn giản, giải phóng năng lượng
- không liên quan đến năng lượng
> Ngược lại với phân giải (dị hóa).
? Enzyme là
= chất xúc tác sinh học
- chất dự trữ năng lượng
- vật chất di truyền
- thành phần chính của màng
> Làm tăng tốc độ phản ứng trong điều kiện sinh lí của tế bào.
? Vùng của enzyme liên kết đặc hiệu với cơ chất là
= trung tâm hoạt động
- nhóm phosphate
- hạch nhân
- cofactor
> Có cấu hình không gian phù hợp với cơ chất.
? Enzyme làm tăng tốc độ phản ứng bằng cách
= làm giảm năng lượng hoạt hóa
- làm tăng năng lượng hoạt hóa
- cung cấp thêm ATP
- làm tăng nhiệt độ của tế bào
> Nhờ đó phản ứng dễ xảy ra hơn.
? Chất mà enzyme tác động lên gọi là
= cơ chất
- sản phẩm
- chất ức chế
- cofactor
> Cơ chất biến đổi thành sản phẩm.
? Sau khi xúc tác phản ứng, enzyme
= trở lại trạng thái ban đầu và tiếp tục xúc tác
- bị phân giải hoàn toàn
- biến thành sản phẩm
- mất trung tâm hoạt động
> Vì vậy cần lượng enzyme rất nhỏ.
? Amylase chỉ phân giải tinh bột mà không phân giải protein. Đây là tính
= đặc hiệu của enzyme
- bền nhiệt của enzyme
- biến tính của enzyme
- tự điều chỉnh của enzyme
> Trung tâm hoạt động chỉ phù hợp với cơ chất nhất định.
? Khi nhiệt độ tăng cao hơn nhiều so với nhiệt độ tối ưu, enzyme mất hoạt tính do
= cấu trúc không gian của protein bị biến đổi
- lượng cơ chất tăng quá nhiều
- enzyme chuyển thành lipid
- pH môi trường trở về trung tính
> Trung tâm hoạt động không còn phù hợp với cơ chất.
? Cơ chế sản phẩm cuối của chuỗi phản ứng ức chế enzyme ở đầu chuỗi gọi là
= ức chế ngược
- hoạt hóa
- biến tính
- thủy phân
> Giúp tế bào không tạo dư thừa sản phẩm.
? Cofactor của enzyme có thể là
= ion kim loại, vitamin
- tinh bột, cellulose
- phospholipid, cholesterol
- DNA, RNA
> Nhiều nguyên tố vi lượng là cofactor.
?ds Xét phân tử ATP.
+ ATP được tổng hợp và sử dụng liên tục trong tế bào. > Tế bào chỉ dự trữ lượng ATP rất nhỏ.
- ATP là chất dự trữ năng lượng lâu dài như mỡ. > ATP chỉ cung cấp năng lượng ngắn hạn.
+ Liên kết giữa các gốc phosphate dễ bị phá vỡ. > Do các gốc phosphate mang điện âm đẩy nhau.
- Chỉ tế bào động vật mới dùng ATP. > Mọi tế bào sống đều dùng ATP.
?ds Xét enzyme.
+ Hầu hết enzyme có bản chất là protein. > Một số có thêm cofactor.
- Enzyme chỉ hoạt động ở nhiệt độ rất cao. > Hoạt động trong điều kiện sinh lí bình thường.
+ Mỗi enzyme có pH thích hợp riêng. > Ví dụ pepsin cần môi trường acid, trypsin cần môi trường kiềm nhẹ.
- Enzyme bị tiêu hao hết sau mỗi phản ứng. > Enzyme được sử dụng lại nhiều lần.
?ds Xét chuyển hóa vật chất và năng lượng.
+ Phân giải chất giải phóng năng lượng. > Một phần tích lũy trong ATP, phần còn lại là nhiệt.
+ Tổng hợp protein từ amino acid tiêu tốn năng lượng. > Là quá trình đồng hóa.
- Chuyển hóa vật chất có thể tách rời chuyển hóa năng lượng. > Hai quá trình luôn đi kèm nhau.
- Năng lượng được tế bào tự tạo ra từ không có gì. > Năng lượng chỉ chuyển từ dạng này sang dạng khác.
?tl Trình bày cấu trúc và cơ chế tác động của enzyme.
> Cấu trúc: protein hoặc protein kết hợp cofactor; có trung tâm hoạt động có cấu hình không gian phù hợp với cơ chất. Cơ chế: enzyme liên kết cơ chất tạo phức hợp enzyme – cơ chất; enzyme xúc tác biến cơ chất thành sản phẩm; sản phẩm tách ra, enzyme trở về trạng thái ban đầu.
?tl Kể tên các yếu tố ảnh hưởng đến hoạt tính enzyme và cách ảnh hưởng.
> Nhiệt độ: mỗi enzyme có nhiệt độ tối ưu, quá cao thì biến tính. pH: có khoảng thích hợp, lệch nhiều thì giảm hoặc mất hoạt tính. Nồng độ cơ chất, nồng độ enzyme: tăng thì tốc độ phản ứng tăng đến một ngưỡng (khi yếu tố còn lại có giới hạn). Chất hoạt hóa làm tăng, chất ức chế làm giảm hoạt tính.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Lượng enzyme không đổi, tăng dần nồng độ cơ chất thì tốc độ phản ứng
= tăng đến một mức rồi không tăng nữa
- tăng mãi không giới hạn
- giảm dần về 0
- không thay đổi
> Khi mọi trung tâm hoạt động đều đã có cơ chất, tốc độ đạt tối đa.
? Khi sốt trên 41 °C kéo dài, cơ thể nguy hiểm chủ yếu vì
= nhiều enzyme giảm hoặc mất hoạt tính
- ATP không còn gốc phosphate
- hồng cầu phân chia quá nhanh
- glucose đông đặc trong máu
> Chuyển hóa trong tế bào bị rối loạn.
? Để rau quả trong ngăn mát tủ lạnh lâu hỏng hơn vì nhiệt độ thấp làm
= enzyme trong rau quả và vi sinh vật hoạt động chậm
- enzyme trong rau quả bị biến tính hoàn toàn
- rau quả tăng cường quang hợp
- nước trong rau quả bị mất hết
> Nhiệt độ thấp làm giảm hoạt tính nhưng thường không phá hủy enzyme.
? Nhai bánh mì lâu thấy có vị ngọt, nhưng nhai thịt lâu không thấy ngọt vì
= amylase chỉ phân giải tinh bột, không phân giải protein
- nước bọt không tiếp xúc với thịt
- thịt chứa nhiều glucose hơn bánh mì
- bánh mì chứa sẵn amylase
> Tính đặc hiệu của enzyme.
? Chất ức chế có cấu hình giống cơ chất, gắn vào trung tâm hoạt động. Kết quả là
= cơ chất khó gắn vào enzyme, tốc độ phản ứng giảm
- enzyme tạo ra nhiều sản phẩm hơn
- cơ chất biến đổi nhanh hơn
- năng lượng hoạt hóa giảm thêm
> Chất ức chế chiếm chỗ của cơ chất.
? Trong chuỗi A → B → C → D, enzyme xúc tác B → C bị hỏng. Hậu quả là
= B tích tụ, thiếu C và D
- A và D tích tụ, thiếu B
- D tăng, thiếu A
- mọi chất giữ nguyên lượng
> Nhiều bệnh rối loạn chuyển hóa do thiếu một enzyme.
? Tế bào cơ có lượng ATP rất nhỏ nhưng vẫn co liên tục vì
= ATP được tái tạo liên tục từ ADP và phosphate
- ATP không bị phân giải khi co cơ
- cơ dùng trực tiếp ánh sáng
- cơ dùng năng lượng của nước
> Năng lượng để tái tạo ATP lấy từ phân giải chất hữu cơ.
? Khi bảo quản hạt giống, cần phơi khô và giữ ở nơi mát để
= hạn chế hoạt động của enzyme trong hạt
- tăng lượng ATP trong hạt
- làm biến tính enzyme của hạt
- tăng tốc độ hô hấp
> Ít nước và nhiệt độ thấp làm chuyển hóa chậm lại, hạt giữ được sức sống.
?ds Đo hoạt tính hai enzyme X và Y ở các pH (đơn vị tương đối, số liệu giả định).{{bang("pH | 2 | 4 | 6 | 7 | 8 | 10;;X | 95 | 50 | 8 | 2 | 0 | 0;;Y | 0 | 5 | 50 | 80 | 98 | 30")}}
+ X phù hợp với môi trường dạ dày. > Hoạt tính cao nhất ở pH 2.
+ Trong các pH đã đo, Y hoạt động mạnh nhất ở pH 8. > 98.
- Ở pH 7, X hoạt động mạnh hơn Y. > 2 so với 80.
- Mọi enzyme đều có pH thích hợp là 7. > Mỗi enzyme có pH thích hợp riêng.
?ds Ba ống nghiệm đều có hồ tinh bột: ống 1 thêm amylase ở 37 °C; ống 2 thêm amylase đã đun sôi, ở 37 °C; ống 3 thêm nước cất, ở 37 °C. Sau 20 phút thử iodine.
+ Ống 1 không còn màu xanh tím hoặc rất nhạt. > Tinh bột đã bị phân giải.
+ Ống 2 có màu xanh tím. > Amylase đã bị biến tính.
- Ống 3 không có màu xanh tím. > Không có enzyme nên tinh bột còn nguyên.
+ Ống 3 là ống đối chứng. > Cho biết tinh bột không tự phân giải trong thời gian thí nghiệm.
?so Một phân tử enzyme catalase phân giải 2 000 phân tử `H2O2` trong 1 giây (số liệu giả định). Trong 1 phút, 5 phân tử enzyme phân giải bao nhiêu nghìn phân tử? | 600 | nghìn
> 2 000 · 60 · 5 = 600 000, tức 600 nghìn phân tử.
?so Phân giải một lượng glucose giải phóng 2 800 kJ, trong đó 1 120 kJ được tích lũy trong ATP. Tỉ lệ năng lượng tích lũy là bao nhiêu phần trăm? | 40 | %
> 1 120 : 2 800 · 100% = 40%. Phần còn lại tỏa ra dưới dạng nhiệt.
?tl Giải thích vì sao chuyển hóa vật chất luôn đi kèm chuyển hóa năng lượng. Cho ví dụ.
> Khi liên kết hóa học được hình thành hay phá vỡ, năng lượng được tích lũy hay giải phóng. Ví dụ: tổng hợp glycogen từ glucose tiêu tốn ATP và tích lũy năng lượng trong glycogen; phân giải glucose giải phóng năng lượng, một phần tích lũy trong ATP, một phần thành nhiệt.
?tl Tế bào điều hòa chuyển hóa thông qua enzyme bằng những cách nào?
> Dùng chất hoạt hóa, chất ức chế để tăng, giảm hoạt tính enzyme; ức chế ngược khi sản phẩm cuối dư thừa; bố trí enzyme trong các bào quan có điều kiện phù hợp. Nhờ vậy tế bào tạo đủ sản phẩm, tiết kiệm nguyên liệu và năng lượng.
# nc | Bài tập vận dụng | Nâng cao | 20
? Người không tiêu hóa được lactose bị đầy bụng khi uống sữa. Cách xử lí dựa vào hiểu biết về enzyme là
= dùng sữa đã xử lí bằng enzyme lactase
- uống sữa thật nóng để tăng lactase của cơ thể
- uống nhiều sữa hơn để tập quen ngay
- thêm muối vào sữa để phân giải lactose
> Lactase phân giải lactose thành glucose và galactose dễ hấp thu.
? Chuỗi phản ứng A → B → C, từ C tạo hai sản phẩm D và E theo hai nhánh. Khi D dư thừa, cách điều hòa hợp lí để E vẫn được tạo ra là
= D ức chế enzyme xúc tác C → D
- D ức chế enzyme xúc tác A → B hoàn toàn
- D ức chế enzyme xúc tác B → C hoàn toàn
- D ức chế enzyme xúc tác C → E
> Chỉ nhánh tạo D bị dừng, nhánh tạo E vẫn hoạt động.
?ds Đồ thị hoạt tính của hai enzyme theo nhiệt độ: enzyme của người (tối ưu 37 °C), enzyme của vi khuẩn suối nước nóng (tối ưu 75 °C).
+ Ở 75 °C, enzyme của người hầu như mất hoạt tính. > Bị biến tính.
- Ở 37 °C, enzyme của vi khuẩn suối nước nóng hoạt động mạnh nhất. > Mạnh nhất ở 75 °C.
+ Enzyme của vi khuẩn này có thể dùng trong bột giặt dùng nước nóng. > Chịu được nhiệt độ cao.
- Enzyme của người khi đã đun 75 °C rồi để nguội luôn phục hồi hoàn toàn hoạt tính. > Biến tính do nhiệt cao thường không phục hồi.
?so Ở 20 °C, một phản ứng có enzyme tạo ra 6 mg sản phẩm trong 1 phút. Cứ tăng 10 °C tốc độ tăng gấp đôi (khi chưa vượt nhiệt độ tối ưu 40 °C). Ở 40 °C, mỗi phút tạo ra bao nhiêu mg sản phẩm? | 24 | mg
> 6 · 2 · 2 = 24 mg.
?tl Vì sao thịt ướp với nước ép dứa (thơm) hoặc đu đủ xanh mềm nhanh hơn? Nếu dùng dứa đã nấu chín thì sao?
> Dứa, đu đủ xanh chứa enzyme phân giải protein, cắt bớt các sợi protein trong thịt nên thịt mềm. Dứa nấu chín có enzyme đã bị biến tính do nhiệt nên không còn tác dụng làm mềm.
""")
