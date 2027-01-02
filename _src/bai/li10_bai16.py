from ly10 import bai
B = bai(16, "Định luật 3 Newton", "🤝", """
🤝 | Lực tương tác | Lực luôn xuất hiện thành từng cặp
3️⃣ | Định luật 3 Newton | Hai lực cùng độ lớn, ngược chiều
🆚 | Lực và phản lực | Đặt lên hai vật khác nhau nên không cân bằng
🚣 | Vận dụng | Đi bộ, chèo thuyền, tên lửa, kéo co
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Lực tương tác giữa hai vật
: a) Thanh nam châm và thanh sắt đặt trên hai miếng xốp nổi trên nước, khi lại gần nhau thì [[cả hai cùng chuyển động lại gần nhau|chỉ thanh sắt chuyển động|chỉ nam châm chuyển động]].
: b) Hai xe lăn ép một lò xo ở giữa và được buộc bằng dây. Đốt dây, hai xe chuyển động [[về hai phía ngược nhau|cùng một phía]].
: c) Vậy khi vật A tác dụng lực lên vật B thì vật B [[cũng tác dụng lực lên vật A|không tác dụng lại lên A]]: lực luôn xuất hiện [[thành từng cặp|đơn lẻ]].
@ Hoạt động 2. Định luật 3 Newton
! trong mọi trường hợp, khi vật A tác dụng lên vật B một lực thì đồng thời vật B cũng tác dụng trở lại vật A một lực; hai lực này cùng phương, ngược chiều, cùng độ lớn: $\vec F_{AB} = -\vec F_{BA}$.
: a) Một trong hai lực gọi là lực tác dụng, lực kia gọi là [[phản lực|hợp lực|trọng lực]].
: b) Tay đẩy tường bằng lực 50 N thì tường đẩy tay bằng lực [[50 N|0 N|nhỏ hơn 50 N]].
@ Hoạt động 3. Đặc điểm của lực và phản lực
% Cặp lực và phản lực | Hai lực cân bằng
* Đặt lên hai vật khác nhau :: Cặp lực và phản lực
* Cùng đặt lên một vật :: Hai lực cân bằng
* Luôn xuất hiện và mất đi đồng thời :: Cặp lực và phản lực
* Luôn cùng loại (cùng bản chất) :: Cặp lực và phản lực
* Có hợp lực bằng 0 tác dụng lên vật :: Hai lực cân bằng
@ Hoạt động 4. Quyển sách nằm trên bàn
Sách chịu trọng lực P và lực đẩy N của bàn.
: a) N và P là hai lực [[cân bằng|và phản lực]] vì [[cùng đặt lên quyển sách|đặt lên hai vật khác nhau]].
: b) Phản lực của N là [[lực sách ép lên bàn|trọng lực của sách|trọng lực của bàn]].
: c) Phản lực của trọng lực P là [[lực sách hút Trái Đất|lực bàn đẩy sách|lực sách ép lên bàn]].
@@ II. Luyện tập
@ Bài 1. Tìm phản lực
% Lực của đường lên xe | Lực của đinh lên búa | Lực của nước lên mái chèo | Lực của đất lên chân
* Búa đập vào đinh :: Lực của đinh lên búa
* Chân đạp vào đất khi đi bộ :: Lực của đất lên chân
* Mái chèo đẩy nước :: Lực của nước lên mái chèo
* Bánh xe phát động đẩy mặt đường về phía sau :: Lực của đường lên xe
@w Bài 2. Trình bày lời giải
Hai bạn đi giày trượt đứng yên trên sân băng, khối lượng 40 kg và 60 kg. Bạn thứ nhất đẩy bạn thứ hai bằng lực 120 N. Tính gia tốc của mỗi bạn lúc đó (bỏ qua ma sát).
> Theo định luật 3 Newton, mỗi bạn chịu lực 120 N, ngược chiều nhau.<br>a₁ = 120 : 40 = 3 m/s²; a₂ = 120 : 60 = 2 m/s². Hai bạn chuyển động về hai phía ngược nhau. ~~ 120/40==3 and 120/60==2
@@ III. Vận dụng
@w Bài 3. Ngựa kéo xe
Ngựa kéo xe một lực, xe kéo lại ngựa một lực có cùng độ lớn, ngược chiều. Vì sao ngựa và xe vẫn chuyển động được về phía trước?
> Hai lực này đặt lên hai vật khác nhau nên không cân bằng nhau. Xét riêng xe: lực kéo của ngựa lớn hơn lực cản lên xe nên xe tăng tốc. Xét riêng ngựa: chân ngựa đạp đất về phía sau, đất đẩy ngựa về phía trước một lực lớn hơn lực xe kéo lại, nên ngựa cũng tăng tốc.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Theo định luật 3 Newton, lực và phản lực
= cùng phương, ngược chiều, cùng độ lớn, đặt lên hai vật khác nhau
- cùng phương, cùng chiều, cùng độ lớn ;; cùng đặt lên một vật, ngược chiều ;; có độ lớn phụ thuộc khối lượng mỗi vật
> $\vec F_{AB} = -\vec F_{BA}$.
? Lực và phản lực <b>không</b> có đặc điểm nào?
= Cân bằng nhau
- Xuất hiện và mất đi đồng thời ;; Cùng loại ;; Cùng độ lớn
> Chúng đặt lên hai vật khác nhau.
? Búa đóng vào đinh một lực 200 N. Đinh tác dụng lên búa một lực
= 200 N, ngược chiều
- 200 N, cùng chiều ;; nhỏ hơn 200 N ;; bằng 0
> Định luật 3 Newton.
? Khi đi bộ, lực làm người tiến về phía trước là
= lực của mặt đất tác dụng lên chân
- lực của chân tác dụng lên mặt đất ;; trọng lực của người ;; lực đẩy của không khí
> Chân đẩy đất về phía sau, đất đẩy chân về phía trước.
? Quyển sách nằm yên trên bàn. Phản lực của lực sách ép lên bàn là
= lực bàn đẩy sách
- trọng lực của sách ;; trọng lực của bàn ;; lực Trái Đất hút bàn
> Tương tác giữa sách và bàn.
? Trái Đất hút quả táo bằng lực 2 N. Quả táo hút Trái Đất bằng lực
= 2 N ~~ 2
- 0 N ;; rất nhỏ so với 2 N ;; rất lớn so với 2 N
> Hai lực cùng độ lớn.
? Quả bóng đập vào tường rồi bật ra. So với lực bóng tác dụng lên tường, lực tường tác dụng lên bóng
= có cùng độ lớn
- lớn hơn ;; nhỏ hơn ;; bằng 0
> Cặp lực và phản lực.
? Một bạn ngồi trên thuyền nhỏ, dùng tay đẩy thuyền bên cạnh ra xa. Khi đó
= cả hai thuyền chuyển động ra xa nhau
- chỉ thuyền bên cạnh chuyển động ;; chỉ thuyền của bạn chuyển động ;; cả hai đứng yên
> Mỗi thuyền chịu một lực.
? Tên lửa bay lên được là nhờ
= khí phụt ra tác dụng phản lực đẩy tên lửa lên
- khí phụt đẩy vào mặt đất ;; không khí đỡ tên lửa ;; tên lửa nhẹ hơn không khí
> Tên lửa đẩy khí ra sau, khí đẩy tên lửa về trước, kể cả trong chân không.
? Cặp lực nào là lực và phản lực?
= Lực vợt tác dụng lên bóng và lực bóng tác dụng lên vợt
- Trọng lực và lực đẩy của bàn cùng đặt lên sách ;; Lực kéo và lực ma sát lên thùng hàng ;; Trọng lực của bóng và lực vợt lên bóng
> Tương tác giữa hai vật, đặt lên hai vật.
? Xe tải va vào xe máy. Độ lớn lực xe tải tác dụng lên xe máy so với lực xe máy tác dụng lên xe tải
= bằng nhau
- lớn hơn nhiều ;; nhỏ hơn ;; lớn hơn một chút
> Xe máy hư hại nhiều hơn vì khối lượng nhỏ, gia tốc lớn và kém bền hơn.
? Lực và phản lực cùng loại nghĩa là
= nếu lực tác dụng là lực ma sát thì phản lực cũng là lực ma sát
- lực và phản lực cùng đặt lên một vật ;; lực và phản lực có cùng chiều ;; lực và phản lực là hai lực cân bằng
> Cùng bản chất.
? Người nhảy từ thuyền lên bờ, thuyền lùi lại vì
= chân người đẩy thuyền một lực về phía sau
- gió thổi thuyền ;; nước đẩy thuyền ra ;; thuyền bị nhẹ đi
> Thuyền đẩy người về phía trước, người đẩy thuyền về phía sau.
? Hai lực kế móc vào nhau, hai bạn kéo về hai phía, hệ đứng yên. Lực kế thứ nhất chỉ 15 N thì lực kế thứ hai chỉ
= 15 N ~~ 15
- 30 N ;; 0 N ;; 7,5 N
> Hai lực kế tác dụng lên nhau các lực cùng độ lớn.
? Trong biểu thức $\vec F_{AB} = -\vec F_{BA}$, dấu trừ cho biết hai lực
= ngược chiều nhau
- có độ lớn âm ;; triệt tiêu nhau ;; vuông góc nhau
> Cùng phương, ngược chiều.
?ds Xét cặp lực và phản lực.
+ Xuất hiện đồng thời. > Luôn đi thành cặp.
- Cân bằng nhau vì cùng độ lớn, ngược chiều. > Đặt lên hai vật khác nhau.
+ Có cùng độ lớn kể cả khi hai vật đang chuyển động có gia tốc. > Định luật 3 đúng trong mọi trường hợp.
- Vật có khối lượng lớn tác dụng lực lớn hơn lên vật nhỏ. > Hai lực cùng độ lớn.
?ds Đèn treo đứng yên bằng dây vào trần nhà.
+ Trọng lực của đèn và lực dây kéo đèn là hai lực cân bằng. > Cùng đặt lên đèn.
+ Lực dây kéo đèn và lực đèn kéo dây là lực và phản lực. > Tương tác đèn – dây.
- Trọng lực của đèn và lực đèn kéo dây là lực và phản lực. > Phản lực của trọng lực là lực đèn hút Trái Đất.
+ Khi cắt dây, lực dây kéo đèn và lực đèn kéo dây mất đi cùng lúc. > Xuất hiện và mất đi đồng thời.
?ds Cầu thủ sút bóng với lực 500 N trong 0,01 s, bóng nặng 0,45 kg.
+ Bóng tác dụng lên chân lực 500 N. > Định luật 3.
- Lực của bóng lên chân và lực của chân lên bóng có hợp lực bằng 0 nên bóng không bay. > Hai lực đặt lên hai vật khác nhau.
+ Bóng thu gia tốc khoảng 1 111 m/s². > 500 : 0,45. ~~ gan(500/.45,1111)
+ Chân chỉ hơi chậm lại vì khối lượng chân lớn hơn bóng nhiều. > a = F/m.
?so Tay đẩy bàn lực 35 N. Bàn đẩy lại tay lực bao nhiêu? | 35 | N
> Theo định luật 3 Newton: 35 N.
?so Nam châm 0,2 kg hút thanh sắt 0,5 kg bằng lực 1 N. Tính gia tốc của nam châm khi được thả tự do trên mặt nhẵn. | 5 | m/s²
> Thanh sắt hút nam châm 1 N; a = 1 : 0,2 = 5 m/s².
?tl Phát biểu định luật 3 Newton và nêu các đặc điểm của cặp lực và phản lực.
> Khi A tác dụng lên B một lực thì B cũng tác dụng lại A một lực cùng phương, ngược chiều, cùng độ lớn. Đặc điểm: xuất hiện, mất đi đồng thời; cùng loại; đặt lên hai vật khác nhau nên không cân bằng nhau.
?tl So sánh cặp lực cân bằng với cặp lực và phản lực.
> Giống: cùng phương (cùng giá), ngược chiều, cùng độ lớn. Khác: lực cân bằng đặt lên cùng một vật, có thể khác loại, làm vật giữ nguyên vận tốc; lực và phản lực đặt lên hai vật tương tác, cùng loại, không triệt tiêu nhau.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Hai bạn khối lượng 45 kg và 60 kg đứng trên ván trượt, đẩy nhau. Gia tốc bạn 45 kg là 2 m/s². Gia tốc bạn kia có độ lớn
= 1,5 m/s² ~~ 45*2/60
- 2 m/s² ;; 2,67 m/s² ;; 0,67 m/s²
> Cùng lực 90 N.
? Xe A (m<sub>A</sub>) đang chạy 3 m/s đụng xe B đang đứng yên. Sau va chạm, xe A còn 1 m/s, xe B chạy 4 m/s cùng chiều. Tỉ số m<sub>A</sub> : m<sub>B</sub> là
= 2 ~~ 4/2
- 0,5 ;; 4 ;; 1
> m<sub>A</sub> · 2/Δt = m<sub>B</sub> · 4/Δt.
? Bóng 0,5 kg bay vuông góc tới tường 8 m/s, bật ngược lại 6 m/s, thời gian va chạm 0,05 s. Lực bóng tác dụng lên tường là
= 140 N ~~ .5*14/.05
- 20 N ;; 80 N ;; 60 N
> a = 14 : 0,05 = 280 m/s².
? Hai đội kéo co, đội A thắng. Bỏ qua khối lượng dây, lực đội A kéo dây so với lực đội B kéo dây
= bằng nhau, đội A thắng nhờ lực đạp đất lớn hơn
- lớn hơn nhiều ;; nhỏ hơn ;; lớn hơn đúng bằng trọng lượng đội A
> Lực quyết định thắng thua là lực của mặt đất lên chân mỗi đội.
? Một người nặng 600 N đứng trên cân trong thang máy đứng yên. Phản lực của lực cân đẩy người là
= lực người ép lên cân, 600 N
- trọng lực của người, 600 N ;; lực người hút Trái Đất, 600 N ;; trọng lực của cân
> Tương tác người – cân.
? Ô tô tăng tốc về phía trước nhờ
= lực mặt đường tác dụng lên bánh xe phát động
- lực bánh xe tác dụng lên mặt đường ;; lực động cơ đẩy vào thân xe ;; quán tính của xe
> Bánh xe đẩy đường về sau, đường đẩy xe về trước.
? Đầu tàu kéo toa tàu bằng lực F₁, toa tàu kéo lại đầu tàu bằng lực F₂. Khi đoàn tàu đang tăng tốc thì
= F₁ = F₂
- F₁ > F₂ ;; F₁ < F₂ ;; F₂ = 0
> Định luật 3 đúng cả khi chuyển động có gia tốc.
? Quả táo nặng 2 N rơi, Trái Đất có khối lượng rất lớn nên
= gia tốc của Trái Đất vô cùng nhỏ dù chịu lực 2 N
- Trái Đất không chịu lực nào ;; quả táo không hút Trái Đất ;; Trái Đất có cùng gia tốc với quả táo
> a = F/m.
? Xe 1 chạy tới va vào xe 2 đứng yên. Trong va chạm a₁ = −4 m/s², a₂ = 2 m/s². Nếu m₁ = 1 kg thì m₂ bằng
= 2 kg ~~ 4/2
- 0,5 kg ;; 8 kg ;; 1 kg
> m₁a₁ = m₂a₂ về độ lớn.
? Trong chân không, tên lửa vẫn tăng tốc được khi phụt khí vì
= khí bị tên lửa đẩy ra và tác dụng lực trở lại tên lửa
- khí đẩy vào không khí xung quanh ;; tên lửa không có khối lượng ;; không có trọng lực
> Không cần môi trường để đẩy.
?ds Người đứng yên trên sàn kéo dây buộc vào tường bằng lực 200 N.
+ Dây kéo người bằng lực 200 N. > Định luật 3.
+ Dây kéo tường bằng lực 200 N (dây nhẹ). > Dây cân bằng.
- Nếu hai người kéo hai đầu dây, mỗi người 200 N thì dây chịu lực căng 400 N. > Lực căng vẫn là 200 N.
+ Sàn tác dụng lên người một lực ngang 200 N. > Người đứng yên, các lực ngang cân bằng.
?ds Viên bi A (0,1 kg) va vào viên bi B (0,3 kg) đang đứng yên, lực tương tác trung bình 6 N trong 0,02 s.
+ Bi B thu gia tốc 20 m/s². > 6 : 0,3. ~~ gan(6/.3,20)
+ Bi A thu gia tốc có độ lớn 60 m/s². > 6 : 0,1. ~~ gan(6/.1,60)
- Vận tốc của bi B sau va chạm là 1,2 m/s. > 20 · 0,02 = 0,4 m/s. ~~ gan(20*.02,1.2)
+ Vận tốc của bi A thay đổi 1,2 m/s. > 60 · 0,02. ~~ gan(60*.02,1.2)
?so Người 50 kg đứng trên thuyền 150 kg, chạy lấy đà với gia tốc 1,5 m/s² so với bờ. Bỏ qua lực cản của nước, tính gia tốc của thuyền. | 50*1.5/150 | m/s²
> F = 75 N; a = 75 : 150 = 0,5 m/s².
?so Hai xe lăn bị lò xo đẩy ra, trong cùng thời gian đi được 0,6 m và 0,9 m sau khi rời nhau (đều). Xe thứ nhất 1,2 kg. Tính khối lượng xe thứ hai. | 1.2*.6/.9 | kg
> Tỉ lệ vận tốc 0,6 : 0,9; m₂ = 1,2 · 0,6 : 0,9 = 0,8 kg.
?so Quả bóng 0,06 kg bay 30 m/s đập vào vợt và bật ngược 30 m/s trong 0,01 s. Tính lực bóng tác dụng lên vợt. | .06*60/.01 | N
> a = 6 000 m/s²; F = 0,06 · 6 000 = 360 N.
?so Hai nam châm đặt gần nhau trên mặt nhẵn, khối lượng 0,1 kg và 0,25 kg. Khi thả ra, nam châm nhẹ có gia tốc 5 m/s². Tính gia tốc nam châm nặng. | 2 | m/s²
> F = 0,5 N; a = 0,5 : 0,25 = 2 m/s².
?tl Vì sao khi chèo thuyền phải quạt mái chèo về phía sau? Muốn thuyền lùi thì làm thế nào?
> Mái chèo đẩy nước về phía sau thì nước tác dụng phản lực lên mái chèo về phía trước, thuyền tiến. Muốn lùi, đẩy nước về phía trước để phản lực của nước hướng về phía sau.
?tl Thiết kế thí nghiệm dùng hai lực kế kiểm tra định luật 3 Newton cả khi hệ đứng yên và khi hệ chuyển động.
> Móc hai lực kế vào nhau, hai bạn kéo về hai phía: đọc hai số chỉ khi đứng yên. Sau đó một bạn kéo mạnh hơn để hệ dịch chuyển, quay video để đọc số chỉ cùng thời điểm. Kết quả: hai số chỉ luôn bằng nhau (trong phạm vi sai số và bỏ qua khối lượng của lực kế).
# nc | Bài tập vận dụng | Nâng cao | 25
? Hai khối A (2 kg) và B (3 kg) đặt sát nhau trên sàn nhẵn, đẩy A bằng lực ngang 20 N. Lực A tác dụng lên B là
= 12 N ~~ 20/5*3
- 20 N ;; 8 N ;; 10 N
> a = 4 m/s²; F = 3 · 4.
? Cũng hệ trên, nếu đẩy B bằng lực 20 N theo chiều ngược lại thì lực giữa A và B là
= 8 N ~~ 20/5*2
- 12 N ;; 20 N ;; 10 N
> Lực này gây gia tốc cho A.
? Người ngồi trong xe đẩy vào thành phía trước của xe. Xe không tăng tốc vì
= lực đẩy và phản lực là lực giữa các vật trong cùng hệ người và xe
- lực đẩy quá nhỏ ;; xe không chịu lực nào ;; định luật 3 không đúng trong xe
> Muốn hệ tăng tốc phải có lực từ bên ngoài.
? Thuyền buồm gắn quạt thổi vào chính cánh buồm của nó. Nếu toàn bộ gió bị buồm chặn lại (không bật ngược), thuyền
= gần như đứng yên
- chạy rất nhanh về phía trước ;; chạy nhanh về phía sau ;; quay tròn
> Lực không khí lên quạt và lên buồm gần như triệt tiêu đối với thuyền.
?ds Người 60 kg đứng trên xe ván 20 kg, cầm dây buộc vào tường và kéo với lực 40 N; bỏ qua ma sát giữa xe và sàn, người đứng yên so với xe.
+ Tường kéo người (qua dây) 40 N về phía tường. > Phản lực.
+ Gia tốc của người và xe là 0,5 m/s². > 40 : 80. ~~ 40/80==.5
+ Xe chịu lực của chân người 10 N theo hướng chuyển động. > 20 · 0,5. ~~ 20*.5==10
- Người không chuyển động vì lực và phản lực triệt tiêu. > Hai lực đặt lên hai vật khác nhau.
?so Xe 1 (2 kg) chạy 5 m/s đụng xe 2 (3 kg) đang đứng yên rồi dừng lại hẳn. Tính vận tốc của xe 2 sau va chạm. Làm tròn hai chữ số thập phân. | 3.33 | m/s
> 2 · 5/Δt = 3 · v/Δt nên v ≈ 3,33 m/s.
?so Người 70 kg bật nhảy, sàn đẩy người lực 1 050 N, trọng lượng người 700 N. Tính gia tốc lúc bật. | 5 | m/s²
> (1 050 − 700) : 70 = 5 m/s².
?tl Giải thích vì sao trên băng rất trơn người khó đi bộ và ô tô khó khởi hành. Đề xuất cách khắc phục.
> Để tiến lên, chân hoặc bánh xe phải đẩy mặt đường về phía sau bằng lực ma sát, mặt đường đẩy lại về phía trước. Băng trơn nên lực ma sát nhỏ, phản lực đẩy về phía trước cũng nhỏ. Khắc phục: rải cát, dùng giày đinh, quấn xích vào bánh xe.
?tl Một phi hành gia trôi lơ lửng cách tàu 10 m, không có dây, tay cầm túi dụng cụ. Làm thế nào để về tàu? Giải thích.
> Ném túi dụng cụ mạnh về phía ngược với tàu. Phi hành gia tác dụng lực lên túi, túi tác dụng phản lực đẩy phi hành gia về phía tàu. Sau đó không còn lực nào đáng kể nên phi hành gia trôi thẳng đều về tàu. Ném càng mạnh, túi càng nặng thì về càng nhanh.
""")
