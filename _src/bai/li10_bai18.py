from ly10 import bai
B = bai(18, "Lực ma sát", "🛷", """
🧍 | Lực ma sát nghỉ | Giữ vật chưa trượt khi có lực tác dụng
🛷 | Lực ma sát trượt | Cản trở chuyển động trượt
🔢 | Hệ số ma sát trượt | Lực ma sát trượt bằng μ nhân áp lực
🛞 | Trong đời sống | Có lúc cần tăng, có lúc cần giảm ma sát
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Lực ma sát nghỉ
Dùng lực kế kéo khối gỗ nằm trên bàn theo phương ngang, tăng dần lực kéo.
: a) Khi lực kéo còn nhỏ, vật [[vẫn đứng yên|trượt ngay]] vì có lực ma sát nghỉ [[cân bằng với lực kéo|lớn hơn lực kéo|bằng trọng lực]].
: b) Lực kéo tăng thì lực ma sát nghỉ [[tăng theo|không đổi|giảm]], nhưng chỉ tới một giá trị [[lớn nhất|bằng 0]].
: c) Khi lực kéo vượt qua ma sát nghỉ cực đại, vật bắt đầu [[trượt|dừng]]. Khi vật đã trượt, lực cần để giữ vật trượt đều [[nhỏ hơn một chút|lớn hơn nhiều]] so với lực để vật bắt đầu trượt.
@ Hoạt động 2. Lực ma sát trượt phụ thuộc vào gì?
Kéo khối gỗ trượt đều, số chỉ lực kế bằng độ lớn lực ma sát trượt.
% Có phụ thuộc | Không phụ thuộc
* Vật liệu và tình trạng hai mặt tiếp xúc :: Có phụ thuộc
* Độ lớn áp lực lên mặt tiếp xúc :: Có phụ thuộc
* Diện tích mặt tiếp xúc :: Không phụ thuộc
* Tốc độ của vật (trong bài này) :: Không phụ thuộc
@ Hoạt động 3. Công thức
{{vat("90,58,N,x 270,58,P,c 0,70,F,d 180,56,Fₘₛ,l",v="v")}}
: a) Lực ma sát trượt: F<sub>ms</sub> = [[μ·N|μ/N|N/μ]], μ là [[hệ số ma sát trượt|khối lượng|gia tốc]], N là độ lớn [[áp lực lên mặt tiếp xúc|lực kéo|lực ma sát]].
: b) Lực ma sát trượt ngược chiều với [[chuyển động trượt của vật|trọng lực]], có phương [[song song mặt tiếp xúc|vuông góc mặt tiếp xúc]].
: c) μ [[không có đơn vị|có đơn vị N|có đơn vị kg]].
@ Hoạt động 4. Ma sát có lợi, ma sát có hại
% Cần ma sát | Cần giảm ma sát
* Lốp xe có khía rãnh để bám đường :: Cần ma sát
* Xoa phấn vào tay trước khi nâng tạ :: Cần ma sát
* Tra dầu mỡ vào xích xe :: Cần giảm ma sát
* Dùng ổ bi ở trục quay :: Cần giảm ma sát
* Rải cát lên đường trơn :: Cần ma sát
@@ II. Luyện tập
@ Bài 1. Hai người đẩy tủ
Cần lực ít nhất 300 N để tủ bắt đầu trượt. Người thứ nhất đẩy 35 N, người thứ hai đẩy 250 N cùng chiều.
: a) Tổng lực đẩy là [[285 N|215 N|300 N]]. ~~ 35+250==285
: b) Tủ [[không dịch chuyển|trượt nhanh dần]], lực ma sát nghỉ bằng [[285 N|300 N|15 N]].
@w Bài 2. Trình bày lời giải
Thùng 30 kg trượt trên sàn ngang nhờ lực kéo ngang 120 N, hệ số ma sát trượt 0,25, g = 10 m/s². Tính lực ma sát trượt và gia tốc của thùng.
> N = P = 300 N. F<sub>ms</sub> = 0,25 · 300 = 75 N. a = (120 − 75) : 30 = 1,5 m/s². ~~ (120-.25*300)/30==1.5
@@ III. Vận dụng
@w Bài 3. Đi trên đường trơn
Kể các cách làm tăng ma sát và giảm ma sát mà em gặp khi đi xe đạp. Vì sao trời mưa phải chạy xe chậm?
> Tăng: lốp có gai, bơm lốp vừa đủ, má phanh nhám. Giảm: tra dầu xích, ổ bi ở trục bánh và trục giữa.<br>Trời mưa, lớp nước làm hệ số ma sát giữa lốp và đường giảm, lực hãm tối đa giảm nên quãng đường phanh dài hơn, dễ trượt khi vào cua; phải chạy chậm và phanh từ từ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Lực ma sát nghỉ xuất hiện khi
= vật có xu hướng chuyển động nhưng chưa chuyển động
- vật trượt trên bề mặt khác ;; vật rơi tự do ;; vật lơ lửng trong nước
> Nó cân bằng với lực làm vật có xu hướng trượt.
? Phát biểu nào <b>sai</b> về lực ma sát nghỉ?
= Lực ma sát nghỉ luôn có độ lớn không đổi
- Có thể thay đổi theo lực tác dụng ;; Có giá trị cực đại ;; Có phương song song mặt tiếp xúc
> Độ lớn thay đổi theo lực kéo, đến khi đạt cực đại.
? Công thức tính lực ma sát trượt là
= F<sub>ms</sub> = μN
- F<sub>ms</sub> = μ/N ;; F<sub>ms</sub> = N/μ ;; F<sub>ms</sub> = μ + N
> N là độ lớn áp lực.
? Hệ số ma sát trượt phụ thuộc vào
= vật liệu và tình trạng bề mặt tiếp xúc
- diện tích tiếp xúc ;; trọng lượng vật ;; lực kéo vật
> μ không có đơn vị.
? Khi áp lực lên mặt tiếp xúc tăng gấp đôi, lực ma sát trượt
= tăng gấp đôi
- không đổi ;; giảm một nửa ;; tăng gấp 4
> F<sub>ms</sub> tỉ lệ thuận với N.
? Đặt viên gạch nằm rồi dựng đứng lên và kéo trượt trên cùng mặt bàn. Lực ma sát trượt
= như nhau
- lớn hơn khi nằm ;; lớn hơn khi đứng ;; bằng 0 khi đứng
> Không phụ thuộc diện tích tiếp xúc.
? Vật 4 kg trượt trên sàn ngang, μ = 0,2, g = 10 m/s². Lực ma sát trượt là
= 8 N ~~ .2*40
- 0,8 N ;; 40 N ;; 20 N
> 0,2 · 40.
? Kéo đều khối gỗ nặng 5 N trên bàn bằng lực ngang 1,5 N. Hệ số ma sát trượt là
= 0,3 ~~ 1.5/5
- 3,33 ;; 7,5 ;; 0,15
> μ = F/N.
? Trường hợp nào xuất hiện lực ma sát nghỉ?
= Vali nằm yên trên băng chuyền nghiêng đang chạy
- Trượt tuyết trên dốc ;; Xoa hai tay vào nhau ;; Má phanh ép lên vành bánh xe đang quay
> Vali không trượt so với băng chuyền.
? Lực làm người đi bộ không bị trượt chân là
= lực ma sát nghỉ giữa giày và mặt đường
- lực ma sát trượt ;; trọng lực ;; lực cản không khí
> Khi bước bình thường, đế giày không trượt trên đường.
? Ổ bi trong các trục quay dùng để
= giảm ma sát
- tăng ma sát ;; tăng trọng lượng ;; giữ cho trục đứng yên
> Thay trượt bằng lăn.
? Lực ma sát trượt tác dụng lên vật có chiều
= ngược với chiều chuyển động trượt của vật so với mặt tiếp xúc
- cùng chiều chuyển động ;; hướng thẳng đứng xuống ;; vuông góc với mặt tiếp xúc
> Cản trở chuyển động trượt.
? Đẩy tủ bằng lực ngang 100 N mà tủ vẫn đứng yên. Lực ma sát nghỉ tác dụng lên tủ là
= 100 N ~~ 100
- 0 N ;; lớn hơn 100 N ;; bằng trọng lượng tủ
> Cân bằng với lực đẩy.
? Vận động viên thể dục dụng cụ xoa bột vào tay để
= tăng ma sát giữa tay và dụng cụ
- giảm ma sát ;; làm mát tay ;; tăng trọng lượng
> Bột hút mồ hôi, tay không bị trượt.
? Khi bôi trơn hai mặt tiếp xúc, hệ số ma sát trượt
= giảm
- tăng ;; không đổi ;; bằng 1
> Vì vậy tra dầu mỡ vào các bộ phận chuyển động.
?ds Kéo khối gỗ nặng 20 N trên sàn ngang, lực kéo ngang F tăng dần; ma sát nghỉ cực đại 9 N; khi trượt lực ma sát là 8 N.
+ F = 5 N: lực ma sát bằng 5 N. > Vật đứng yên.
- F = 7 N: vật trượt đều. > Chưa vượt 9 N nên vật đứng yên.
+ Hệ số ma sát trượt là 0,4. > 8 : 20. ~~ 8/20==.4
+ Khi đã trượt, kéo bằng lực 8 N thì vật trượt đều. > Hợp lực bằng 0.
?ds Xét lực ma sát.
- Lực ma sát luôn có hại. > Nhờ ma sát ta đi lại, cầm nắm được.
+ Lốp xe mòn làm giảm độ bám đường. > Nhất là khi đường ướt.
+ Lực ma sát trượt thường nhỏ hơn lực ma sát nghỉ cực đại. > Khó khởi động hơn khó duy trì.
- Lực ma sát trượt tăng khi tăng diện tích tiếp xúc. > Không phụ thuộc diện tích.
?ds Xe đạp đang chạy, bóp phanh để dừng.
+ Giữa má phanh và vành bánh có ma sát trượt. > Hai bề mặt trượt lên nhau.
- Bóp phanh mạnh làm giảm áp lực lên vành. > Tăng áp lực, nên tăng ma sát.
+ Nếu vành bánh dính dầu thì phanh kém. > μ giảm.
+ Khi bánh bị khóa cứng và lết trên đường thì lốp và đường có ma sát trượt. > Lốp trượt trên mặt đường.
?so Thùng nặng 400 N trượt trên sàn ngang, μ = 0,35. Tính lực ma sát trượt. | 140 | N
> 0,35 · 400 = 140 N.
?so Kéo đều vật 2 kg trên bàn ngang bằng lực 6 N, g = 10 m/s². Tính hệ số ma sát trượt. | .3 | 
> 6 : 20 = 0,3.
?tl Nêu các đặc điểm của lực ma sát trượt và viết công thức.
> Xuất hiện ở mặt tiếp xúc khi vật trượt; ngược chiều chuyển động trượt; không phụ thuộc diện tích tiếp xúc và tốc độ; phụ thuộc vật liệu, tình trạng bề mặt; tỉ lệ với áp lực: F<sub>ms</sub> = μN.
?tl Hãy nêu cách dùng lực kế để chứng tỏ lực ma sát trượt tỉ lệ với áp lực.
> Kéo đều khối gỗ trên bàn ngang bằng lực kế nằm ngang, đọc số chỉ F. Đặt thêm lần lượt 1, 2, 3 quả nặng lên khối gỗ, mỗi lần kéo đều và đọc F. Lập bảng N, F; vẽ đồ thị F theo N được đường thẳng qua gốc.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Xe 1 200 kg đang chạy 15 m/s trên đường ngang thì phanh, bánh bị khóa và trượt, μ = 0,5, g = 10 m/s². Quãng đường trượt là
= 22,5 m ~~ 225/10
- 45 m ;; 11,25 m ;; 30 m
> a = μg = 5 m/s².
? Cũng xe ở câu trên chở thêm 300 kg hàng, cùng tốc độ và μ, quãng đường trượt
= không đổi
- dài hơn 1,25 lần ;; ngắn hơn ;; dài gấp đôi
> a = μg không phụ thuộc khối lượng.
? Đồ thị lực ma sát theo áp lực của một cặp bề mặt như hình. Hệ số ma sát trượt là
{{dt([("l","",[(0,0),(40,16)])],"N (N)","Fₘₛ (N)",(0,40,10),(0,20,4),diem="A:30,12")}}
= 0,4 ~~ 12/30
- 2,5 ;; 0,25 ;; 4
> 12 : 30.
? Vật 5 kg chịu lực kéo ngang 25 N trên sàn có μ = 0,3, g = 10 m/s². Gia tốc của vật là
= 2 m/s² ~~ (25-15)/5
- 5 m/s² ;; 3 m/s² ;; 8 m/s²
> (25 − 15) : 5.
? Kéo vật 10 kg bằng lực 40 N xiên lên góc 30°, g = 10 m/s². Áp lực của vật lên sàn là
= 80 N ~~ 100-40*sd(30)
- 100 N ;; 120 N ;; 65,4 N
> N = P − F sin 30°.
? Với vật ở câu trên, hệ số ma sát trượt 0,2. Lực ma sát trượt là
= 16 N ~~ .2*80
- 20 N ;; 24 N ;; 8 N
> 0,2 · 80.
? Ép quyển sách nặng 10 N vào tường thẳng đứng bằng lực ngang 50 N, sách đứng yên. Lực ma sát nghỉ tác dụng lên sách là
= 10 N, hướng lên
- 50 N, hướng lên ;; 10 N, hướng xuống ;; 0 N
> Cân bằng với trọng lực.
? Khúc côn cầu trượt trên băng với vận tốc đầu 10 m/s, dừng sau 50 m, g = 10 m/s². Hệ số ma sát trượt là
= 0,1 ~~ 100/100/10
- 0,2 ;; 0,05 ;; 1
> a = 1 m/s².
? Đẩy thùng nặng 200 N bằng lực chếch xuống, thành phần thẳng đứng của lực là 50 N, μ = 0,2. Lực ma sát trượt là
= 50 N ~~ .2*250
- 40 N ;; 30 N ;; 10 N
> N = 250 N.
? Muốn kéo thùng hàng nặng dễ hơn trên sàn, cách nào <b>không</b> làm giảm lực ma sát?
= Dựng thùng lên cho diện tích tiếp xúc nhỏ hơn
- Kéo dây chếch lên ;; Kê con lăn phía dưới ;; Đổ chất bôi trơn lên sàn
> Ma sát trượt không phụ thuộc diện tích.
?ds Vật 3 kg trượt trên sàn ngang với vận tốc đầu 6 m/s, chỉ chịu lực ma sát trượt, μ = 0,2, g = 10 m/s².
+ Lực ma sát là 6 N. > 0,2 · 30.
+ Gia tốc có độ lớn 2 m/s². > 6 : 3.
- Vật dừng sau 6 s. > 6 : 2 = 3 s. ~~ 6/2==6
+ Quãng đường trượt được là 9 m. > 36 : 4. ~~ 36/4==9
?ds So sánh đẩy và kéo một chiếc vali nặng 150 N, lực 40 N hợp với phương ngang góc 30°, μ = 0,1.
+ Khi kéo chếch lên, áp lực lên sàn là 130 N. > 150 − 20. ~~ gan(150-40*sd(30),130)
+ Khi đẩy chếch xuống, áp lực là 170 N. > 150 + 20. ~~ gan(150+40*sd(30),170)
- Lực ma sát trượt trong hai trường hợp bằng nhau. > 13 N và 17 N.
+ Kéo lợi hơn đẩy. > Ma sát nhỏ hơn.
?so Kéo vật 8 kg bằng lực ngang 30 N, vật có gia tốc 1,25 m/s². Tính lực ma sát trượt. | 20 | N
> 30 − 8 · 1,25 = 20 N.
?so Với vật ở câu trên, g = 10 m/s². Tính hệ số ma sát trượt. | .25 | 
> 20 : 80 = 0,25.
?so Ma sát nghỉ cực đại giữa thùng hàng 50 kg và sàn xe tải là 200 N. Tính gia tốc lớn nhất của xe để thùng không trượt. | 4 | m/s²
> 200 : 50 = 4 m/s².
?so Một xe chạy 20 m/s phanh trượt trên đường ướt μ = 0,4, g = 10 m/s². Tính quãng đường trượt. | 50 | m
> 400 : (2 · 4) = 50 m.
?tl Kéo thùng 20 kg bằng lực ngang 90 N từ nghỉ trên sàn ngang, μ = 0,3, g = 10 m/s². a) Tính gia tốc. b) Sau 4 s thôi kéo, thùng trượt thêm bao xa?
> a) F<sub>ms</sub> = 60 N; a = 30 : 20 = 1,5 m/s².<br>b) v = 6 m/s; a' = −3 m/s²; s = 36 : 6 = 6 m. ~~ (90-60)/20==1.5 and 36/6==6
?tl Giải thích vì sao khi phanh xe máy trên đường trơn không nên bóp phanh quá gấp làm bánh bị khóa cứng.
> Khi bánh còn lăn, lốp và đường có ma sát nghỉ, cực đại lớn hơn ma sát trượt. Khi bánh bị khóa, lốp trượt trên đường, ma sát trượt nhỏ hơn nên quãng đường phanh dài hơn, xe còn mất lái vì bánh không giữ được hướng. Hệ thống ABS nhả và bóp phanh liên tục để tránh khóa bánh.
# nc | Bài tập vận dụng | Nâng cao | 30
? Vật nằm trên tấm ván, nâng dần một đầu ván. Khi góc nghiêng 20° thì vật trượt đều. Hệ số ma sát trượt là
= 0,36 ~~ td(20)
- 0,34 ;; 0,94 ;; 0,20
> μ = tan α.
? Vật 2 kg bị ép vào tường đứng bằng lực ngang F, hệ số ma sát (coi ma sát nghỉ cực đại bằng ma sát trượt) 0,4, g = 10 m/s². Lực F nhỏ nhất để vật không rơi là
= 50 N ~~ 20/.4
- 20 N ;; 8 N ;; 80 N
> μF ≥ P.
? Để kéo thùng trượt đều với lực nhỏ nhất, góc chếch lên của dây kéo thỏa mãn tan α = μ. Với μ = 0,2, góc đó khoảng
= 11,3° ~~ degrees(atan(.2))
- 20° ;; 45° ;; 0°
> Chếch lên vừa phải làm giảm áp lực.
? Khăn trải bàn bị giật nhanh, chiếc ly 0,3 kg trên khăn chịu ma sát trượt 0,6 N trong 0,1 s. Tốc độ ly đạt được là
= 0,2 m/s ~~ .6/.3*.1
- 2 m/s ;; 0,02 m/s ;; 0,6 m/s
> a = 2 m/s², nhỏ nên ly gần như đứng yên.
?ds Khối A 1 kg đặt trên khối B 3 kg, B đặt trên sàn nhẵn. Kéo B bằng lực ngang 8 N, A không trượt trên B.
+ Gia tốc của hệ là 2 m/s². > 8 : 4.
+ Lực làm A chuyển động là ma sát nghỉ do B tác dụng. > Hướng cùng chiều chuyển động.
+ Lực ma sát nghỉ lên A là 2 N. > 1 · 2.
- Lực ma sát luôn ngược chiều chuyển động của vật nên A phải chuyển động ngược B. > Ma sát nghỉ ở đây kéo A đi theo B.
?so Xe chạy vòng qua đường trơn; lực ma sát nghỉ cực đại của lốp chỉ bằng 0,3 trọng lượng. Gia tốc phanh lớn nhất là bao nhiêu? Lấy g = 10 m/s². | 3 | m/s²
> 0,3 · 10 = 3 m/s².
?so Kéo vật 10 kg trượt đều trên sàn ngang bằng dây chếch lên 30°, μ = 0,2, g = 9,8 m/s². Tính lực kéo, làm tròn một chữ số thập phân. | round(.2*98/(cd(30)+.2*sd(30)),1) | N
> F = μmg : (cos 30° + μ sin 30°) = 19,6 : 0,966 ≈ 20,3 N.
?tl Đề xuất cách đo hệ số ma sát trượt giữa đế giày và sàn gỗ, chỉ dùng lực kế hoặc chỉ dùng tấm ván và thước.
> Cách 1: móc lực kế đo trọng lượng P của giày, rồi kéo giày trượt đều trên sàn ngang, đọc F. μ = F/P.<br>Cách 2: đặt giày trên tấm ván gỗ, nâng dần đến khi giày (được chạm nhẹ) trượt đều xuống; đo độ cao h và cạnh đáy b. μ = tan α = h/b.
?tl Hai vật giống hệt nhau cùng trượt trên sàn với vận tốc đầu v và 2v. So sánh thời gian và quãng đường trượt đến khi dừng. Rút ra bài học về tốc độ xe.
> a = μg như nhau. Thời gian t = v/a: gấp 2 lần. Quãng đường s = v²/(2a): gấp 4 lần. Vì vậy tăng tốc độ gấp đôi thì quãng đường phanh tăng gấp 4, nguy cơ tai nạn tăng rất nhanh theo tốc độ.
""")
