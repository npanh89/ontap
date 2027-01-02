from li12 import bai
B = bai(1, "Cấu trúc của chất. Sự chuyển thể", "🧊", """
⚛️ | Mô hình động học phân tử | Ba nội dung về cấu tạo của chất
🧊 | Chất rắn, lỏng, khí | Khoảng cách, chuyển động, lực tương tác phân tử
🔄 | Sự chuyển thể | Nóng chảy, hóa hơi, ngưng tụ, đông đặc, thăng hoa
🌡️ | Nóng chảy và sôi | Nhiệt độ không đổi trong khi chuyển thể
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Mô hình động học phân tử
: a) Các chất được cấu tạo từ các hạt riêng biệt gọi chung là [[phân tử|tế bào|electron]].
: b) Các phân tử [[chuyển động không ngừng|luôn đứng yên|chỉ chuyển động khi bị nung nóng]]. Nhiệt độ của vật càng cao thì các phân tử chuyển động [[càng nhanh|càng chậm]].
: c) Giữa các phân tử có [[lực hút và lực đẩy|chỉ lực hút|chỉ lực đẩy]], gọi chung là lực tương tác phân tử.
: d) Chuyển động Brown là chuyển động [[hỗn loạn, không ngừng|thẳng đều|tròn đều]] của các hạt rất nhỏ trong chất lỏng, chất khí, do các phân tử [[va chạm vào hạt từ mọi phía|hút hạt về một phía]].
@ Hoạt động 2. Cấu trúc của chất rắn, lỏng, khí
{{the_ba()}}
: a) Hình (1) là mô hình chất [[rắn|lỏng|khí]], hình (2) là chất [[lỏng|rắn|khí]], hình (3) là chất [[khí|rắn|lỏng]].
: b) Ở thể rắn, các phân tử [[dao động quanh vị trí cân bằng cố định|chuyển động hỗn loạn tự do|đứng yên hoàn toàn]].
: c) Ở thể lỏng, các phân tử dao động quanh vị trí cân bằng [[có thể di chuyển|cố định]], nên chất lỏng có thể tích xác định nhưng [[không có hình dạng riêng|có hình dạng riêng]].
: d) Ở thể khí, khoảng cách giữa các phân tử [[rất lớn so với kích thước phân tử|rất nhỏ]], lực tương tác [[rất yếu|rất mạnh]], nên chất khí [[luôn chiếm toàn bộ thể tích bình chứa|có thể tích xác định]].
@ Hoạt động 3. Các quá trình chuyển thể
% rắn → lỏng | lỏng → rắn | lỏng → khí | khí → lỏng | rắn → khí
* Nóng chảy :: rắn → lỏng
* Đông đặc :: lỏng → rắn
* Hóa hơi :: lỏng → khí
* Ngưng tụ :: khí → lỏng
* Thăng hoa :: rắn → khí
@ Hoạt động 4. Đường nóng chảy của chất rắn kết tinh
{{do_thi2([(XA, "", [(0, -20), (2, 0), (7, 0), (12, 40)])], "thời gian (phút)", "t (°C)", (0, 14, 2), (-40, 60, 20))}}
: a) Đồ thị mô tả sự thay đổi nhiệt độ của nước đá khi được đun. Nước đá bắt đầu nóng chảy ở phút thứ [[2|0|7]] và nóng chảy xong ở phút thứ [[7|2|12]].
: b) Trong khi nóng chảy, nhiệt độ của nước đá [[không thay đổi|tăng đều|giảm]] dù vẫn nhận nhiệt lượng.
: c) Năng lượng nhận được trong giai đoạn này dùng để [[phá vỡ liên kết giữa các phân tử|tăng động năng phân tử|làm nóng bình chứa]].
: d) Chất rắn kết tinh có [[nhiệt độ nóng chảy xác định|nhiệt độ nóng chảy không xác định]], chất rắn vô định hình (thủy tinh, nhựa) thì [[không có nhiệt độ nóng chảy xác định|có nhiệt độ nóng chảy xác định]].
! sự sôi xảy ra ở nhiệt độ xác định, cả trong lòng và trên mặt thoáng chất lỏng; sự bay hơi xảy ra ở mọi nhiệt độ, chỉ trên mặt thoáng.
@@ II. Vận dụng
@w Hoạt động 5. Giải thích hiện tượng
Vì sao khi xịt nước hoa ở góc phòng, một lúc sau cả phòng đều có mùi thơm, và trời nóng thì mùi lan nhanh hơn?
> Các phân tử nước hoa bay hơi rồi chuyển động hỗn loạn không ngừng, va chạm với các phân tử không khí và dần lan ra khắp phòng (khuếch tán). Khi trời nóng, các phân tử chuyển động nhanh hơn nên mùi lan nhanh hơn.
@w Hoạt động 6. Bay hơi làm mát
Giải thích vì sao sau khi tắm xong, nếu đứng trước quạt thì ta cảm thấy lạnh.
> Nước trên da bay hơi. Các phân tử có động năng lớn thoát ra khỏi chất lỏng, phần nước còn lại có động năng trung bình của phân tử giảm nên lạnh đi và lấy nhiệt từ cơ thể. Quạt thổi lớp hơi nước sát da đi nên nước bay hơi nhanh hơn, cơ thể mất nhiệt nhanh hơn.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Nội dung nào sau đây KHÔNG thuộc mô hình động học phân tử?
= Các phân tử chỉ chuyển động khi có lực bên ngoài tác dụng.
- Các chất được cấu tạo từ các phân tử.
- Các phân tử chuyển động không ngừng.
- Giữa các phân tử có lực hút và lực đẩy.
> Các phân tử luôn chuyển động không ngừng, không cần lực bên ngoài duy trì.
? Khi nhiệt độ của vật tăng thì các phân tử cấu tạo nên vật
= chuyển động nhanh hơn.
- chuyển động chậm hơn.
- có kích thước lớn hơn.
- có khối lượng lớn hơn.
> Nhiệt độ càng cao thì tốc độ chuyển động trung bình của phân tử càng lớn.
? Chuyển động Brown là chuyển động
= hỗn loạn của các hạt rất nhỏ lơ lửng trong chất lỏng hoặc chất khí.
- của các phân tử chất rắn quanh vị trí cân bằng.
- của dòng chất lỏng trong ống.
- của các electron trong kim loại.
> Các hạt bị phân tử chất lỏng, chất khí va chạm không đều từ mọi phía. Brown quan sát với hạt phấn hoa trong nước.
? Ở thể rắn, các phân tử
= dao động quanh các vị trí cân bằng cố định.
- đứng yên tại các nút mạng.
- chuyển động hỗn loạn về mọi phía.
- trượt tự do lên nhau.
> Vì vậy vật rắn có thể tích và hình dạng riêng xác định.
? Chất lỏng có đặc điểm
= có thể tích xác định nhưng không có hình dạng riêng.
- có thể tích và hình dạng xác định.
- không có thể tích và hình dạng xác định.
- có hình dạng xác định nhưng thể tích thay đổi.
> Chất lỏng có hình dạng của phần bình chứa nó.
? So với chất rắn và chất lỏng, chất khí dễ nén hơn vì
= khoảng cách giữa các phân tử khí rất lớn.
- phân tử khí mềm hơn.
- phân tử khí có kích thước nhỏ hơn.
- giữa các phân tử khí không có khoảng trống.
> Khi nén, khoảng cách giữa các phân tử giảm dễ dàng.
? Quá trình chuyển từ thể rắn trực tiếp sang thể khí gọi là
= thăng hoa.
- nóng chảy.
- hóa hơi.
- ngưng tụ.
> Ví dụ: đá khô (CO₂ rắn), long não.
? Quá trình chuyển từ thể khí sang thể lỏng gọi là
= ngưng tụ.
- đông đặc.
- hóa hơi.
- nóng chảy.
> Ví dụ giọt nước bám bên ngoài cốc nước lạnh.
? Trong suốt thời gian nóng chảy của một khối chất rắn kết tinh ở áp suất không đổi, nhiệt độ của nó
= không đổi.
- tăng dần.
- giảm dần.
- tăng rồi giảm.
> Nhiệt lượng nhận vào dùng để phá vỡ cấu trúc mạng tinh thể.
? Chất nào sau đây là chất rắn vô định hình?
= Thủy tinh.
- Muối ăn.
- Nước đá.
- Sắt.
> Thủy tinh không có cấu trúc tinh thể nên mềm dần khi nung, không có nhiệt độ nóng chảy xác định.
? Sự bay hơi của chất lỏng
= xảy ra ở mọi nhiệt độ và chỉ trên mặt thoáng.
- chỉ xảy ra ở nhiệt độ sôi.
- xảy ra cả trong lòng chất lỏng.
- không phụ thuộc diện tích mặt thoáng.
> Tốc độ bay hơi tăng khi nhiệt độ tăng, mặt thoáng rộng, có gió.
? Sự sôi khác sự bay hơi ở chỗ
= sự sôi xảy ra ở nhiệt độ xác định, cả trong lòng và trên mặt thoáng chất lỏng.
- sự sôi chỉ xảy ra trên mặt thoáng.
- sự sôi xảy ra ở mọi nhiệt độ.
- sự sôi không cần cung cấp nhiệt.
> Nhiệt độ sôi phụ thuộc áp suất trên mặt thoáng và bản chất chất lỏng.
? Lực tương tác giữa các phân tử mạnh nhất ở
= thể rắn.
- thể lỏng.
- thể khí.
- cả ba thể như nhau.
> Phân tử ở thể rắn gần nhau nhất và liên kết mạnh nhất.
? Hiện tượng nào chứng tỏ các phân tử chuyển động không ngừng?
= Giọt mực loang dần trong cốc nước để yên.
- Nước chảy từ cao xuống thấp.
- Quả bóng lăn trên sàn.
- Gió thổi lá cây.
> Đó là hiện tượng khuếch tán. Các chuyển động còn lại là của cả vật.
?ds Xét sơ đồ cấu trúc phân tử của ba thể.{{the_ba()}}
+ Hình (1) ứng với chất rắn kết tinh. > Phân tử xếp trật tự, sát nhau.
+ Hình (3) ứng với chất có thể nén dễ dàng. > Là chất khí, khoảng cách phân tử lớn.
- Khi chuyển từ (2) sang (3), khối lượng mỗi phân tử giảm. > Khối lượng phân tử không đổi, chỉ thay đổi khoảng cách và lực tương tác.
- Phân tử ở hình (1) hoàn toàn đứng yên. > Chúng dao động quanh vị trí cân bằng.
?ds Xét quá trình đun nước đá đến khi sôi ở áp suất 1 atm.
+ Nước đá nóng chảy ở 0 °C. > Nhiệt độ nóng chảy của nước đá ở 1 atm.
- Trong lúc nước đang sôi, nhiệt độ tiếp tục tăng lên trên 100 °C. > Nhiệt độ không đổi ở 100 °C khi đang sôi.
+ Trong lúc nóng chảy, hỗn hợp nước và nước đá có nhiệt độ 0 °C. > Khi còn đá đang tan, nhiệt độ giữ ở 0 °C.
- Khi nước sôi, bọt khí chứa không khí từ bên ngoài đi vào. > Bọt chứa chủ yếu hơi nước sinh ra trong lòng chất lỏng.
?ds Xét sự bay hơi.
+ Quần áo ướt trải rộng khô nhanh hơn khi để gấp. > Diện tích mặt thoáng lớn hơn.
+ Chất lỏng bay hơi thì phần còn lại lạnh đi nếu không được cung cấp nhiệt. > Các phân tử nhanh thoát ra, động năng trung bình giảm.
- Nước ở 20 °C không bay hơi. > Sự bay hơi xảy ra ở mọi nhiệt độ.
- Độ ẩm không khí càng cao thì nước bay hơi càng nhanh. > Độ ẩm cao làm bay hơi chậm lại.
?tl Nêu ba nội dung chính của mô hình động học phân tử về cấu tạo chất.
> (1) Các chất được cấu tạo từ các hạt riêng biệt gọi là phân tử. (2) Các phân tử chuyển động không ngừng; nhiệt độ của vật càng cao thì tốc độ chuyển động của các phân tử càng lớn. (3) Giữa các phân tử có lực hút và lực đẩy, gọi chung là lực liên kết phân tử.
?tl So sánh chất rắn, chất lỏng, chất khí về khoảng cách phân tử, chuyển động phân tử, thể tích và hình dạng.
> {{bang(" | Rắn | Lỏng | Khí;;Khoảng cách phân tử | Rất gần | Gần | Rất xa;;Chuyển động | Dao động quanh vị trí cân bằng cố định | Dao động quanh vị trí cân bằng có thể di chuyển | Hỗn loạn về mọi phía;;Thể tích | Xác định | Xác định | Bằng thể tích bình chứa;;Hình dạng | Xác định | Theo phần bình chứa | Theo bình chứa")}}
# lt | Luyện tập: giải thích và đọc đồ thị | Trung bình | 35
? Khi khoảng cách giữa hai phân tử nhỏ hơn khoảng cách cân bằng thì
= lực đẩy mạnh hơn lực hút.
- lực hút mạnh hơn lực đẩy.
- chỉ có lực hút.
- không có lực tương tác.
> Vì thế rất khó nén chất rắn, chất lỏng.
? Đồ thị biểu diễn nhiệt độ của một chất rắn kết tinh khi đun nóng đều như hình. Nhiệt độ nóng chảy của chất là{{do_thi2([(DO, "", [(0, 20), (4, 80), (10, 80), (14, 120)])], "thời gian (phút)", "t (°C)", (0, 14, 2), (0, 140, 20))}}
= 80 °C.
- 20 °C.
- 120 °C.
- 100 °C.
> Đoạn nằm ngang ứng với quá trình nóng chảy ở 80 °C.
? Một chất rắn được đun nóng đều, nhiệt độ tăng từ 20 °C đến 80 °C trong 4 phút đầu, giữ 80 °C từ phút 4 đến phút 10, rồi lại tăng. Thời gian nóng chảy là
= 6 phút. ## 10-4
- 10 phút.
- 4 phút.
- 14 phút.
> Từ phút 4 đến phút 10.
? Nước đá, nước và hơi nước ở cùng 1 kg. Phát biểu đúng là
= số phân tử nước trong ba trường hợp bằng nhau.
- hơi nước có nhiều phân tử nhất.
- nước đá có nhiều phân tử nhất.
- nước lỏng có nhiều phân tử nhất.
> Cùng chất, cùng khối lượng thì cùng số phân tử.
? Khi trộn 50 ml rượu với 50 ml nước, thể tích hỗn hợp nhỏ hơn 100 ml vì
= giữa các phân tử có khoảng trống, các phân tử xen vào nhau.
- rượu bay hơi hết một phần lớn.
- khối lượng hỗn hợp giảm.
- phân tử rượu bị nước phá hủy.
> Khối lượng không đổi, chỉ có sự sắp xếp lại các phân tử.
? Mở nắp lọ nước hoa trong phòng kín không có gió, mùi lan đi chậm dù tốc độ phân tử cỡ hàng trăm mét trên giây vì
= các phân tử va chạm liên tục với phân tử không khí nên đường đi gấp khúc.
- phân tử nước hoa quá nặng nên rơi xuống đất.
- phân tử nước hoa bị không khí hút giữ lại.
- mũi người phản ứng chậm.
> Chuyển động hỗn loạn nên quãng đường dịch chuyển thực tế nhỏ.
? Săm xe đạp bơm căng, để lâu ngày vẫn bị xẹp dù không thủng vì
= các phân tử khí lọt qua khoảng trống giữa các phân tử cao su ra ngoài.
- không khí trong săm biến thành chất lỏng.
- phân tử khí co lại.
- cao su hút không khí vào trong.
> Giữa các phân tử cao su có khoảng trống, các phân tử khí chuyển động không ngừng nên thoát dần ra.
? Ở vùng núi cao, nước sôi ở nhiệt độ thấp hơn 100 °C là do
= áp suất khí quyển ở đó thấp hơn.
- nhiệt độ không khí ở đó thấp hơn.
- nước ở đó tinh khiết hơn.
- trọng lực ở đó lớn hơn.
> Nhiệt độ sôi giảm khi áp suất trên mặt thoáng giảm.
? Nồi áp suất nấu thức ăn nhanh mềm hơn là vì
= áp suất trong nồi cao nên nước sôi ở nhiệt độ cao hơn 100 °C.
- áp suất cao làm nước không sôi được.
- nồi giữ nhiệt độ nước đúng 100 °C.
- áp suất cao làm giảm nhiệt độ sôi.
> Ở áp suất khoảng 2 atm nước sôi ở khoảng 120 °C.
? Cốc nước đá để trong phòng, bên ngoài thành cốc xuất hiện giọt nước là do
= hơi nước trong không khí gặp lạnh ngưng tụ.
- nước thấm qua thành cốc.
- nước đá bay hơi ra ngoài rồi đọng lại.
- thành cốc nóng chảy.
> Đó là sự ngưng tụ.
? Trong quá trình đông đặc của một chất kết tinh, chất đó
= tỏa nhiệt và nhiệt độ không đổi.
- thu nhiệt và nhiệt độ không đổi.
- tỏa nhiệt và nhiệt độ giảm.
- thu nhiệt và nhiệt độ tăng.
> Đông đặc là quá trình ngược với nóng chảy.
? Khi nước lỏng hóa hơi ở 100 °C, thế năng tương tác giữa các phân tử
= tăng, còn động năng trung bình của phân tử không đổi.
- giảm, còn động năng trung bình tăng.
- không đổi, động năng trung bình tăng.
- và động năng trung bình đều giảm.
> Nhiệt độ không đổi nên động năng trung bình không đổi, năng lượng nhận vào làm các phân tử tách xa nhau.
?ds Đồ thị nhiệt độ – thời gian khi để nguội một chất lỏng kết tinh.{{do_thi2([(XA, "", [(0, 100), (3, 60), (8, 60), (12, 20)])], "thời gian (phút)", "t (°C)", (0, 14, 2), (0, 120, 20))}}
+ Nhiệt độ đông đặc của chất là 60 °C. > Đoạn nằm ngang ở 60 °C.
+ Từ phút 3 đến phút 8 chất tồn tại cả thể lỏng và thể rắn. > Đang đông đặc.
- Từ phút 3 đến phút 8 chất không tỏa nhiệt. > Chất vẫn tỏa nhiệt ra môi trường, nhiệt này lấy từ quá trình đông đặc.
- Ở phút thứ 10 chất ở thể lỏng. > Ở thể rắn vì đã đông đặc xong từ phút thứ 8.
?ds Quan sát hạt khói trong không khí qua kính hiển vi.
+ Các hạt khói chuyển động hỗn loạn không ngừng. > Chuyển động Brown.
+ Nhiệt độ càng cao, hạt khói chuyển động càng nhanh. > Phân tử không khí chuyển động nhanh hơn.
- Ta đang nhìn thấy trực tiếp các phân tử không khí. > Ta chỉ thấy hạt khói, phân tử quá nhỏ.
- Hạt khói càng to thì chuyển động Brown càng rõ. > Hạt càng nhỏ thì chuyển động càng rõ, vì va chạm từ các phía ít cân bằng hơn.
?ds So sánh chất rắn kết tinh và chất rắn vô định hình.
+ Chất rắn kết tinh có cấu trúc mạng tinh thể. > Các hạt xếp có trật tự, tuần hoàn.
- Nhựa đường có nhiệt độ nóng chảy xác định. > Nhựa đường là chất vô định hình, mềm dần khi nóng lên.
+ Kim loại là chất rắn kết tinh. > Thường là đa tinh thể.
- Khi nung thủy tinh, đồ thị nhiệt độ – thời gian có đoạn nằm ngang rõ rệt. > Nhiệt độ tăng liên tục, thủy tinh mềm dần.
?so Một khối chất rắn kết tinh được đun nóng đều. Nhiệt độ bắt đầu không đổi ở phút 5, bắt đầu tăng lại ở phút 17. Thời gian nóng chảy là bao nhiêu phút? | 12 | phút
> 17 − 5 = 12 phút.
?so Số phân tử trong 9 g nước bằng x·10²³. Tìm x, biết khối lượng mol của nước 18 g/mol, N_A = 6,02·10²³ mol⁻¹. | 3.01 |
> 9/18 = 0,5 mol; N = 0,5 · 6,02·10²³ = 3,01·10²³.
?so Khối lượng riêng của nước là 1 g/cm³, của hơi nước ở 100 °C, 1 atm là 0,0006 g/cm³. Khi 1 cm³ nước hóa hơi hết thì thể tích hơi khoảng bao nhiêu cm³ (làm tròn đến hàng đơn vị)? | round(1/.0006) | cm³
> V = 1 : 0,0006 ≈ 1667 cm³.
?so Hơi nước chiếm thể tích gấp 1 728 lần so với nước lỏng cùng khối lượng. Khoảng cách trung bình giữa các phân tử hơi gấp bao nhiêu lần ở thể lỏng? | 12 | lần
> Khoảng cách tỉ lệ với căn bậc ba của thể tích mỗi phân tử chiếm: ∛1728 = 12 lần.
# vd | Vận dụng thực tế | Nâng cao | 30
? Khi đúc tượng đồng, người ta nung đồng đến nóng chảy rồi rót vào khuôn. Các quá trình chuyển thể lần lượt là
= nóng chảy rồi đông đặc.
- đông đặc rồi nóng chảy.
- hóa hơi rồi ngưng tụ.
- thăng hoa rồi ngưng tụ.
> Đồng rắn thành lỏng rồi nguội đi thành rắn.
? Ở vùng băng giá, người ta rắc muối lên mặt đường phủ băng vì
= muối làm giảm nhiệt độ đông đặc của nước, băng tan ở dưới 0 °C.
- muối tỏa nhiệt rất lớn làm băng sôi.
- muối làm tăng nhiệt độ nóng chảy của băng.
- muối làm băng cứng hơn.
> Nước muối đông đặc ở nhiệt độ thấp hơn 0 °C.
? Đậy vung khi đun nước giúp nước sôi nhanh hơn chủ yếu vì
= hạn chế nước bay hơi mang nhiệt đi và hạn chế tỏa nhiệt ra không khí.
- làm giảm nhiệt độ sôi của nước xuống nhiều.
- làm tăng khối lượng nước.
- làm bếp tỏa nhiệt nhiều hơn.
> Nước bay hơi lấy đi nhiều năng lượng.
? Sấy thăng hoa (đông khô) để bảo quản trái cây dựa trên việc
= làm đông lạnh rồi cho nước đá trong trái cây thăng hoa ở áp suất thấp.
- đun sôi trái cây ở áp suất cao.
- nén trái cây cho nước chảy ra.
- phơi trái cây ngoài nắng.
> Nước đá chuyển thẳng thành hơi nên trái cây giữ được hình dạng, màu sắc và nhiều chất dinh dưỡng.
?ds Một nhóm học sinh đun nước đá từ −10 °C bằng bếp có công suất không đổi và đo nhiệt độ theo thời gian.
+ Đồ thị có hai đoạn nằm ngang nếu đun đến khi nước sôi một lúc. > Một đoạn ở 0 °C và một đoạn ở nhiệt độ sôi.
- Khi nước đá đang tan, nếu tăng lửa thì nhiệt độ hỗn hợp tăng lên trên 0 °C ngay. > Đá tan nhanh hơn nhưng nhiệt độ vẫn 0 °C (khi khuấy đều).
+ Nên khuấy đều khi đo để nhiệt độ đồng đều. > Giảm sai số.
- Đoạn nằm ngang chứng tỏ nước đá không nhận nhiệt. > Vẫn nhận nhiệt để chuyển thể.
?ds Giải thích hiện tượng trong đời sống theo mô hình động học phân tử.
+ Đường tan nhanh hơn trong nước nóng vì phân tử chuyển động nhanh hơn. > Khuếch tán nhanh hơn.
+ Hai tấm kính phẳng, sạch, ướt áp vào nhau khó tách ra vì lực hút phân tử. > Nước lấp khoảng trống, các phân tử đủ gần để hút nhau.
- Viên phấn bẻ gãy không dính lại được vì giữa các phân tử phấn không có lực hút. > Có lực hút, nhưng khoảng cách ở chỗ gãy quá lớn so với tầm tác dụng của lực.
- Chất khí có thể nén được vô hạn vì phân tử khí không có thể tích. > Phân tử có kích thước, khi đủ gần lực đẩy rất mạnh và khí có thể hóa lỏng.
?so Một phòng kín có 50 m³ không khí. Nếu thả vào phòng một lượng chất thơm gồm 5·10²⁰ phân tử và chúng khuếch tán đều thì mỗi xentimét khối không khí chứa x·10¹² phân tử chất thơm. Tìm x. | 5e20/(50*1e6)/1e12 |
> 50 m³ = 5·10⁷ cm³; 5·10²⁰ : 5·10⁷ = 10¹³ = 10·10¹² nên x = 10.
?so Một cốc đựng 180 g nước bay hơi hết sau 10 ngày. Trung bình mỗi giây có x·10¹⁸ phân tử nước thoát ra. Tìm x (làm tròn đến hàng phần mười), N_A = 6,02·10²³ mol⁻¹. | round(10*6.02e23/864000/1e18,1) |
> 180 g = 10 mol = 6,02·10²⁴ phân tử; 10 ngày = 864 000 s; 6,02·10²⁴ : 864 000 ≈ 6,97·10¹⁸ nên x ≈ 7 (làm tròn đến hàng phần mười là 7,0).
?tl Giải thích bằng mô hình động học phân tử vì sao khi nóng chảy nhiệt độ của chất kết tinh không đổi, dù vẫn nhận nhiệt.
> Khi tới nhiệt độ nóng chảy, các phân tử dao động mạnh đến mức bắt đầu rời khỏi vị trí cân bằng trong mạng tinh thể. Nhiệt lượng cung cấp dùng để thắng lực liên kết, phá vỡ mạng tinh thể, tức là làm tăng thế năng tương tác phân tử. Động năng trung bình của phân tử không tăng nên nhiệt độ không đổi cho đến khi nóng chảy hết.
?tl Bình chứa khí gas hóa lỏng khi mở van cho gas thoát ra nhanh thì vỏ bình lạnh và có thể đọng sương. Giải thích.
> Khi gas thoát ra, áp suất trong bình giảm, gas lỏng hóa hơi nhanh. Hóa hơi cần thu nhiệt, nhiệt này lấy từ phần gas lỏng còn lại và vỏ bình nên vỏ bình lạnh đi. Hơi nước trong không khí gặp vỏ bình lạnh thì ngưng tụ thành giọt sương.
""")
