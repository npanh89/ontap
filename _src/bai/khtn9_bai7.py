from k9 import bai
B = bai(7, "Lăng kính", "🌈", """
🔺 | Lăng kính | Khối trong suốt, tiết diện tam giác
🌈 | Tán sắc ánh sáng | Ánh sáng trắng tách thành dải màu
🎨 | Màu sắc của vật | Do phản xạ và hấp thụ ánh sáng
☔ | Cầu vồng | Sự tán sắc trong giọt nước
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Đường truyền của tia sáng qua lăng kính
Tia sáng đỏ truyền qua lăng kính đặt trong không khí.{{lang_kinh(False)}}
: a) Lăng kính là khối [[trong suốt|không trong suốt|kim loại]], thường có dạng [[lăng trụ tam giác|hình cầu|hình hộp]].
: b) Tia sáng bị khúc xạ [[hai lần|một lần|ba lần]], tại hai mặt bên của lăng kính.
: c) Tia ló bị lệch về phía [[đáy|đỉnh]] của lăng kính so với tia tới.
@ Hoạt động 2. Tán sắc ánh sáng trắng
Chiếu ánh sáng trắng hẹp qua lăng kính, trên màn thu được dải màu.{{lang_kinh()}}
: a) Ở vị trí (1), lệch ít nhất là màu [[đỏ|tím|lục]]; ở vị trí (2), lệch nhiều nhất là màu [[tím|đỏ|vàng]].
: b) Thứ tự bảy màu: đỏ, cam, vàng, [[lục, lam, chàm, tím|tím, chàm, lam, lục|lam, lục, tím, chàm]].
: c) Nguyên nhân: chiết suất của thủy tinh đối với các màu khác nhau thì [[khác nhau|như nhau]], lớn nhất với ánh sáng [[tím|đỏ]].
! ánh sáng trắng là hỗn hợp của nhiều ánh sáng đơn sắc có màu biến thiên liên tục từ đỏ đến tím. Ánh sáng đơn sắc là ánh sáng không bị tán sắc khi qua lăng kính.
@ Hoạt động 3. Ánh sáng đơn sắc hay không?
% Ánh sáng đơn sắc | Hỗn hợp nhiều màu
* Ánh sáng Mặt Trời :: Hỗn hợp nhiều màu
* Ánh sáng đèn laser đỏ :: Ánh sáng đơn sắc
* Ánh sáng đèn LED trắng :: Hỗn hợp nhiều màu
@ Hoạt động 4. Màu sắc của vật
Chiếu ánh sáng trắng vào các vật.
% Phản xạ mạnh ánh sáng đỏ | Phản xạ mạnh ánh sáng lục | Phản xạ hầu hết các màu | Hấp thụ hầu hết các màu
* Quả ớt chín đỏ :: Phản xạ mạnh ánh sáng đỏ
* Lá cây xanh :: Phản xạ mạnh ánh sáng lục
* Tờ giấy trắng :: Phản xạ hầu hết các màu
* Áo đen :: Hấp thụ hầu hết các màu
! chiếu ánh sáng đơn sắc đỏ vào lá cây xanh, lá cây trông gần như đen vì hấp thụ ánh sáng đỏ.
@@ II. Luyện tập
@ Bài 1. Dưới ánh sáng đỏ, vật có màu gì?
% Đỏ | Đen (tối)
* Tờ giấy trắng :: Đỏ
* Bông hoa đỏ :: Đỏ
* Chiếc lá xanh lục :: Đen (tối)
* Chiếc mũ đen :: Đen (tối)
@w Bài 2. Giải thích cầu vồng
Vì sao sau cơn mưa, khi có nắng ta có thể thấy cầu vồng?
> Trong không khí còn nhiều giọt nước nhỏ. Ánh sáng Mặt Trời khúc xạ vào giọt nước, bị tán sắc, phản xạ ở mặt trong rồi khúc xạ ra ngoài. Các màu ló ra theo các hướng khác nhau nên ta thấy dải màu, khi đứng quay lưng về phía Mặt Trời.
@@ III. Vận dụng
@w Bài 3. Chọn màu áo
Trời nắng nóng nên mặc áo màu sáng hay màu tối? Giải thích bằng sự phản xạ, hấp thụ ánh sáng.
> Nên mặc áo sáng màu. Vật màu sáng phản xạ phần lớn ánh sáng nên hấp thụ ít năng lượng, mát hơn. Vật màu tối hấp thụ hầu hết ánh sáng chiếu tới nên nóng lên nhanh.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Lăng kính là
= khối chất trong suốt, đồng chất, thường có dạng lăng trụ tam giác
- tấm kính phẳng hai mặt song song
- khối thủy tinh có hai mặt cầu lồi
- gương có mặt phản xạ cong
> Hai mặt bên không song song với nhau.
? Khi qua lăng kính (đặt trong không khí), tia ló bị lệch về phía
= đáy lăng kính
- đỉnh lăng kính
- song song với tia tới
- ngược trở lại tia tới
> Do khúc xạ tại hai mặt bên.
? Hiện tượng ánh sáng trắng qua lăng kính tách thành dải nhiều màu gọi là
= tán sắc ánh sáng
- phản xạ ánh sáng
- phản xạ toàn phần
- truyền thẳng ánh sáng
> Newton đã làm thí nghiệm này năm 1666.
? Trong dải màu thu được sau lăng kính, màu bị lệch nhiều nhất là
= tím
- đỏ
- vàng
- lục
> Chiết suất của thủy tinh đối với ánh sáng tím lớn nhất.
? Ánh sáng đơn sắc là ánh sáng
= có một màu nhất định, không bị tán sắc khi qua lăng kính
- có nhiều màu trộn với nhau
- luôn có màu trắng
- bị tán sắc mạnh nhất khi qua lăng kính
> Ví dụ ánh sáng laser đỏ.
? Ánh sáng trắng là
= hỗn hợp của nhiều ánh sáng đơn sắc từ đỏ đến tím
- ánh sáng đơn sắc có màu trắng
- ánh sáng chỉ gồm hai màu đỏ và tím
- ánh sáng không có màu nào
> Khi trộn lại các màu ta được ánh sáng trắng.
? Vật có màu đỏ dưới ánh sáng trắng vì
= phản xạ mạnh ánh sáng đỏ, hấp thụ các màu khác
- hấp thụ mạnh ánh sáng đỏ
- tự phát ra ánh sáng đỏ
- truyền qua toàn bộ ánh sáng
> Ánh sáng đỏ phản xạ tới mắt ta.
? Vật màu đen
= hấp thụ hầu hết các ánh sáng màu
- phản xạ hầu hết các ánh sáng màu
- phản xạ ánh sáng đen
- phát ra ánh sáng đen
> Không có ánh sáng phản xạ tới mắt nên thấy đen.
? Hiện tượng nào do tán sắc ánh sáng?
= Cầu vồng
- Nhật thực
- Bóng nắng dưới tán cây
- Ảnh trong gương phẳng
> Ánh sáng tán sắc trong các giọt nước.
? Chiếu chùm laser màu lục qua lăng kính, chùm tia ló
= vẫn màu lục, bị lệch về phía đáy
- tách thành bảy màu
- có màu trắng
- không bị lệch
> Ánh sáng đơn sắc không bị tán sắc.
? Nguyên nhân của tán sắc ánh sáng là
= chiết suất của lăng kính khác nhau đối với các ánh sáng màu khác nhau
- lăng kính nhuộm màu cho ánh sáng trắng khi ánh sáng đi qua
- màn chắn có nhiều màu sắc khác nhau
- ánh sáng trắng bị phản xạ nhiều lần
> Mỗi màu bị khúc xạ với góc khác nhau.
? Trong hình, tại vị trí (1) trên màn ta thấy màu{{lang_kinh()}}
= đỏ
- tím
- lam
- trắng
> Ánh sáng đỏ lệch ít nhất.
? Nhìn lá cây xanh dưới ánh sáng đỏ trong phòng tối, lá có màu
= gần như đen
- xanh lục
- đỏ tươi
- trắng
> Lá hấp thụ ánh sáng đỏ, không có ánh sáng lục để phản xạ.
? Tờ giấy trắng đặt dưới ánh sáng lam có màu
= lam
- trắng
- đen
- đỏ
> Giấy trắng phản xạ mọi màu chiếu tới.
? Kính lọc màu đỏ cho ánh sáng trắng đi qua thì ánh sáng ló ra có màu
= đỏ
- lục
- trắng
- tím
> Tấm lọc đỏ cho ánh sáng đỏ đi qua, hấp thụ các màu khác.
?ds Xét sự tán sắc ánh sáng qua lăng kính.
+ Ánh sáng trắng bị tách thành dải màu liên tục. > Từ đỏ đến tím.
- Lăng kính đã nhuộm màu cho ánh sáng. > Các màu có sẵn trong ánh sáng trắng.
+ Chiếu riêng ánh sáng vàng đơn sắc thì không thu được dải màu. > Ánh sáng đơn sắc.
- Ánh sáng đỏ bị lệch nhiều hơn ánh sáng lục. > Lệch ít hơn.
?ds Xét màu sắc của vật.
+ Màu của vật phụ thuộc vào ánh sáng chiếu tới. > Ví dụ lá cây dưới đèn đỏ.
+ Vật màu trắng phản xạ tốt mọi ánh sáng màu. > Nên có màu của ánh sáng chiếu tới.
- Trong bóng tối hoàn toàn vẫn thấy màu đỏ của bông hoa. > Không có ánh sáng thì không thấy vật.
+ Vật màu đen nóng nhanh khi phơi nắng. > Hấp thụ nhiều năng lượng ánh sáng.
?ds Xét đường truyền tia đơn sắc qua lăng kính trong không khí.
+ Tia sáng khúc xạ tại mặt bên thứ nhất và mặt bên thứ hai. > Hai lần khúc xạ.
- Tia ló luôn song song với tia tới. > Đó là tấm kính hai mặt song song.
+ Góc lệch là góc giữa phương tia tới và phương tia ló. > Định nghĩa.
- Khi tới vuông góc với mặt bên, tia sáng bị gãy tại mặt đó. > Truyền thẳng qua mặt đó.
?tl Mô tả thí nghiệm tán sắc ánh sáng trắng của Newton và giải thích.
> Chiếu chùm ánh sáng trắng hẹp vào mặt bên lăng kính, đặt màn phía sau thấy dải màu đỏ, cam, vàng, lục, lam, chàm, tím; đỏ lệch ít nhất, tím lệch nhiều nhất.<br>Giải thích: ánh sáng trắng là hỗn hợp nhiều ánh sáng đơn sắc; chiết suất của lăng kính với mỗi màu khác nhau nên góc khúc xạ khác nhau, các màu tách rời nhau.
?tl Giải thích vì sao quả cà chua chín có màu đỏ, còn tờ giấy có màu trắng dưới ánh nắng.
> Ánh nắng là ánh sáng trắng. Quả cà chua hấp thụ hầu hết các màu, phản xạ mạnh ánh sáng đỏ tới mắt nên ta thấy đỏ. Tờ giấy trắng phản xạ hầu như tất cả các màu, các màu trộn lại cho cảm giác trắng.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Lăng kính thủy tinh có chiết suất với ánh sáng đỏ 1,51, với ánh sáng tím 1,53. Trong thủy tinh, tốc độ ánh sáng tím
= nhỏ hơn tốc độ ánh sáng đỏ
- lớn hơn tốc độ ánh sáng đỏ
- bằng tốc độ ánh sáng đỏ
- bằng tốc độ ánh sáng trong chân không
> v = c : n, n lớn hơn thì v nhỏ hơn.
? Chiếu ánh sáng gồm màu đỏ và lam qua lăng kính, sau lăng kính thu được
= hai vệt màu đỏ và lam tách rời, lam lệch nhiều hơn
- một vệt màu tím
- dải bảy màu liên tục
- hai vệt đỏ và lam, đỏ lệch nhiều hơn
> Chùm chỉ chứa hai màu.
? Một chiếc áo có màu vàng dưới ánh nắng. Dưới ánh sáng lam đơn sắc, áo trông
= gần như đen
- vàng
- trắng
- lam tươi
> Áo vàng hấp thụ ánh sáng lam.
? Muốn biết ánh sáng đèn có phải đơn sắc hay không, ta
= cho qua lăng kính xem có bị tách màu không
- cho phản xạ trên gương phẳng
- đo nhiệt độ của đèn
- nhìn trực tiếp vào đèn
> Đơn sắc thì không bị tán sắc.
? Mặt ghi đĩa CD cho nhiều màu dưới ánh sáng trắng. Điều này cho thấy
= ánh sáng trắng chứa nhiều ánh sáng màu
- đĩa CD tự phát sáng
- đĩa CD được sơn bảy màu
- ánh sáng trắng là ánh sáng đơn sắc
> Ánh sáng trắng bị phân tích thành các màu.
? Đặt hai lăng kính giống nhau ngược chiều nhau, chùm ánh sáng trắng qua cả hai sẽ cho
= chùm sáng trắng trở lại
- dải màu rộng gấp đôi
- bóng tối
- chỉ còn màu đỏ
> Lăng kính thứ hai tổng hợp các màu.
? Khi quay nhanh đĩa tròn có bảy màu (đĩa Newton), ta thấy đĩa có màu
= gần như trắng
- đen
- đỏ
- lục
> Mắt tổng hợp các màu lại.
? Cắm hoa trắng vào phòng thắp đèn màu hồng, hoa trông
= màu hồng
- màu trắng
- màu đen
- màu xanh
> Vật trắng phản xạ màu của ánh sáng chiếu tới.
? Cầu vồng thường quan sát được khi
= Mặt Trời ở sau lưng và trước mặt có mưa
- Mặt Trời ở trước mặt và trời quang
- trời tối hẳn
- Mặt Trời ở ngay đỉnh đầu và không có mưa
> Ánh sáng phản xạ trong giọt nước quay trở lại phía người quan sát.
? Tấm pin Mặt Trời thường có màu sẫm để
= hấp thụ nhiều ánh sáng
- phản xạ nhiều ánh sáng
- trông đẹp hơn
- chống gỉ
> Vật màu tối hấp thụ ánh sáng tốt.
? Lăng kính có góc chiết quang 30°, n = 1,5. Tia tới vuông góc mặt bên thứ nhất, tới mặt thứ hai với góc tới 30°. Góc ló là
= 48,6°
- 30°
- 19,5°
- 60°
> sin r = 1,5 · sin 30° = 0,75.
? Tia sáng tới vuông góc mặt bên thứ nhất của lăng kính, tới mặt thứ hai với góc 30° và ló ra với góc 48,6°. Góc lệch của tia sáng là
= 18,6°
- 48,6°
- 78,6°
- 30°
> 48,6° − 30°.
?ds Chiếu ánh sáng trắng vào tấm lọc lục rồi cho tia ló qua lăng kính.
+ Tia ló khỏi tấm lọc có màu lục. > Tấm lọc hấp thụ các màu khác.
- Sau lăng kính thu được đủ bảy màu. > Chỉ còn vùng màu lục.
+ Nếu ghép thêm tấm lọc đỏ thì gần như không còn ánh sáng. > Lọc đỏ hấp thụ ánh sáng lục.
+ Lá cây dưới ánh sáng ló này có màu xanh lục. > Lá phản xạ ánh sáng lục.
?ds Ba tấm vải đỏ, trắng, đen được đặt dưới ánh nắng.
+ Vải đen nóng lên nhanh nhất. > Hấp thụ nhiều nhất.
+ Vải trắng phản xạ nhiều ánh sáng nhất. > Mọi màu đều bị phản xạ.
- Dưới ánh sáng đỏ, vải đỏ trông đen. > Vẫn đỏ.
- Dưới ánh sáng lục, ba tấm vải có ba màu khác nhau rõ rệt. > Vải đỏ và vải đen đều tối.
?so Tốc độ ánh sáng đỏ trong một loại thủy tinh là 200 000 km/s. Tính chiết suất của thủy tinh đó đối với ánh sáng đỏ (c = 300 000 km/s). | 1.5 | 
> 300 000 : 200 000 = 1,5.
?so Lăng kính có tiết diện là tam giác đều. Góc ở đỉnh bằng bao nhiêu độ? | 60 | độ
> 180 : 3 = 60.
?so Tia tới hợp với pháp tuyến góc 30° tại mặt bên lăng kính có n = 1,6. Tính sin góc khúc xạ. (làm tròn 2 chữ số thập phân) | 0.31 | 
> 0,5 : 1,6 = 0,3125 ≈ 0,31.
?tl Chiếu tia sáng đơn sắc vuông góc vào một cạnh góc vuông của lăng kính có tiết diện là tam giác vuông cân, n = 1,5. Mô tả đường đi của tia sáng.
> Tia đi thẳng qua cạnh thứ nhất, tới cạnh huyền với góc tới 45°. Góc tới hạn là 41,8° nên tia bị phản xạ toàn phần, đổi hướng 90°, đi vuông góc ra khỏi cạnh góc vuông kia. Lăng kính này dùng thay gương trong kính tiềm vọng.
?tl Sân khấu muốn một chiếc váy trắng đổi màu liên tục và một chiếc váy đỏ bất ngờ biến thành đen. Em sẽ thiết kế ánh sáng thế nào?
> Chiếu đèn màu lần lượt (đỏ, lam, lục, vàng) vào váy trắng: váy trắng phản xạ mọi màu nên có màu của đèn. Với váy đỏ, tắt đèn trắng, chỉ bật đèn lam hoặc lục: váy đỏ hấp thụ ánh sáng đó nên trông đen.
# nc | Bài tập vận dụng | Nâng cao | 35
? Chiết suất của thủy tinh làm lăng kính với ánh sáng đỏ là 1,50, với ánh sáng tím là 1,54. Vì vậy khi chiếu ánh sáng trắng qua lăng kính thì
= tia tím bị lệch nhiều hơn tia đỏ
- tia đỏ bị lệch nhiều hơn tia tím
- hai tia bị lệch như nhau
- chỉ có tia tím ló ra khỏi lăng kính
> Chiết suất càng lớn, tia sáng càng bị khúc xạ mạnh nên lệch nhiều hơn.
? Thấu kính của máy ảnh rẻ tiền tạo viền màu quanh ảnh do
= tán sắc ánh sáng khi qua thấu kính
- cảm biến bị bụi bẩn
- ánh sáng phản xạ toàn phần
- vật được chụp có nhiều màu
> Mỗi màu hội tụ ở vị trí hơi khác nhau.
? Mực in màu dùng vàng, xanh lơ, đỏ sẫm. In chồng vàng và xanh lơ được màu lục vì
= vàng hấp thụ ánh sáng lam, xanh lơ hấp thụ ánh sáng đỏ, còn lại lục phản xạ
- mực vàng và xanh lơ phát ra ánh sáng lục khi khô
- mắt người không phân biệt được màu vàng và màu xanh
- ánh sáng trắng không chứa màu vàng và xanh lơ
> Trộn mực là trừ bớt màu, khác với trộn ánh sáng.
? Một lăng kính đặt trong chất lỏng có chiết suất đúng bằng chiết suất của nó thì tia sáng
= truyền thẳng, không bị lệch
- lệch về phía đáy mạnh hơn
- bị phản xạ toàn phần
- lệch về phía đỉnh
> Không có khúc xạ khi hai chiết suất bằng nhau.
?ds Lăng kính có góc chiết quang A = 45°, n = 1,5, tia đơn sắc tới vuông góc mặt bên thứ nhất.
+ Góc tới ở mặt thứ hai là 45°. > Bằng góc chiết quang A.
+ Tia bị phản xạ toàn phần ở mặt thứ hai. > 45° lớn hơn 41,8°.
- Tia ló ra khỏi mặt thứ hai với góc 60°. > Không có tia ló ở mặt này.
+ Nếu lăng kính đặt trong nước (n = 1,33), có tia khúc xạ ở mặt thứ hai. > Góc tới hạn là 62,5°.
?so Chiếu tia sáng đơn sắc từ không khí tới mặt bên của một lăng kính có n = √2 với góc tới 45°. Góc khúc xạ tại mặt bên đó là bao nhiêu độ? | 30 | độ
> sin r = sin 45° : √2 = 0,5 nên r = 30°.
?tl Thiết kế một "máy quang phổ" đơn giản bằng hộp giấy và đĩa CD để quan sát ánh sáng đèn. Nêu cách làm và cách so sánh đèn sợi đốt, đèn LED trắng, đèn laser.
> Dùng hộp giấy kín, rạch khe hẹp ở một đầu, đặt mảnh đĩa CD nghiêng ở đầu kia, khoét lỗ nhìn. Hướng khe về phía đèn, nhìn dải màu trên đĩa.<br>Đèn sợi đốt: dải màu liên tục. Đèn LED trắng: có dải màu, vùng lam thường nổi bật. Laser: chỉ một màu. Không nhìn thẳng vào Mặt Trời hay tia laser, với laser chỉ quan sát ánh sáng hắt từ giấy.
?tl Vì sao đèn tín hiệu dừng xe và đèn cảnh báo thường dùng màu đỏ?
> Ánh sáng đỏ ít bị tán xạ bởi sương mù, bụi, khói hơn các màu khác nên truyền được xa; màu đỏ nổi bật, dễ gây chú ý. Nhờ vậy người lái xe nhận biết sớm.
""")
