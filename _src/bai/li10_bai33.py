from ly10 import bai
B = bai(33, "Biến dạng của vật rắn", "🪀", """
🪢 | Biến dạng kéo, biến dạng nén | Kích thước vật thay đổi khi chịu lực
↩️ | Giới hạn đàn hồi | Vật lấy lại hình dạng khi thôi tác dụng lực
📏 | Định luật Hooke | F = k·|Δl|
⚖️ | Vận dụng | Lực kế, cân lò xo, giảm xóc
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Biến dạng kéo và biến dạng nén
% Biến dạng kéo | Biến dạng nén
* Dây cáp treo cabin :: Biến dạng kéo
* Cột nhà chịu sức nặng của mái :: Biến dạng nén
* Dây chun đang bị giãn :: Biến dạng kéo
* Lò xo giảm xóc xe máy khi có người ngồi :: Biến dạng nén
* Chân ghế khi có người ngồi :: Biến dạng nén
! biến dạng kéo: cặp lực ngược chiều hướng ra ngoài vật, vật dài thêm; biến dạng nén: cặp lực hướng vào trong vật, vật ngắn lại.
@ Hoạt động 2. Biến dạng đàn hồi và giới hạn đàn hồi
: a) Khi thôi tác dụng lực mà vật lấy lại được hình dạng, kích thước ban đầu thì biến dạng đó là [[biến dạng đàn hồi|biến dạng dẻo]].
: b) Giới hạn mà trong đó vật rắn còn giữ được tính đàn hồi gọi là [[giới hạn đàn hồi|giới hạn bền|độ cứng]].
: c) Treo vật quá nặng vào lò xo, lò xo không co lại được như cũ vì đã [[vượt quá giới hạn đàn hồi|chưa đạt giới hạn đàn hồi]].
@ Hoạt động 3. Lực đàn hồi của lò xo
: a) Lực đàn hồi xuất hiện ở hai đầu lò xo, [[ngược|cùng]] hướng với ngoại lực làm lò xo biến dạng, có xu hướng [[chống lại nguyên nhân gây ra biến dạng|làm biến dạng tăng thêm]].
: b) Treo vật nặng đứng yên vào lò xo thì lực đàn hồi có độ lớn [[bằng|lớn hơn|nhỏ hơn]] trọng lượng của vật.
@ Hoạt động 4. Định luật Hooke
{{lo_xo([(60,"","20 cm"),(84,"2 N","24 cm"),(108,"4 N","28 cm")])}}Lò xo nhẹ có chiều dài tự nhiên 20 cm, treo lần lượt các vật nặng như hình.
: a) Độ biến dạng: Δl = l − l₀. Khi treo vật 2 N, Δl = [[4 cm|24 cm|2 cm]]; khi treo vật 4 N, Δl = [[8 cm|28 cm|4 cm]]. ~~ 24-20==4 and 28-20==8
: b) Lực đàn hồi [[tỉ lệ thuận|tỉ lệ nghịch]] với độ biến dạng của lò xo.
: c) Trong giới hạn đàn hồi: $F_{đh} = k|\Delta l|$; k gọi là [[độ cứng|độ giãn|khối lượng riêng]] của lò xo, đơn vị [[N/m|N·m|m/N]].
: d) Lò xo trong hình có độ cứng k = [[50 N/m|0,5 N/m|5 N/m]]. ~~ gan(2/.04,50)
@@ II. Luyện tập
@ Bài 1. Cân lò xo
Lò xo có k = 100 N/m, chiều dài tự nhiên 15 cm, treo thẳng đứng, g = 10 m/s².
: a) Treo vật 300 g, lò xo giãn [[3 cm|30 cm|0,3 cm]], dài [[18 cm|12 cm|45 cm]]. ~~ gan(3/100,.03)
: b) Khi lò xo dài 20 cm thì vật treo có khối lượng [[500 g|50 g|2 kg]]. ~~ gan(100*.05/10,.5)
: c) Nếu dùng lò xo này nén lại còn 11 cm thì lực đàn hồi là [[4 N|11 N|0,4 N]]. ~~ gan(100*.04,4)
@w Bài 2. Trình bày lời giải
Lò xo dài tự nhiên 30 cm. Khi treo vật 200 g thì dài 34 cm. Tính độ cứng lò xo và chiều dài khi treo thêm vật 300 g, g = 10 m/s².
> k = P/Δl = 2 : 0,04 = 50 N/m.<br>Treo tổng 500 g: P = 5 N, Δl = 5 : 50 = 0,1 m = 10 cm; l = 40 cm. ~~ gan(2/.04,50) and gan(5/50,.1)
@@ III. Vận dụng
@w Bài 3. Tự làm lực kế
Cho một lò xo, tấm bìa, bút, một hộp quả nặng loại 50 g. Hãy nêu cách làm một chiếc lực kế đơn giản.
> Treo lò xo trước tấm bìa, đánh dấu vị trí đầu dưới khi chưa treo vật là vạch 0. Treo lần lượt 1, 2, 3… quả nặng 50 g (trọng lượng 0,5 N mỗi quả, g ≈ 10 m/s²), đánh dấu các vạch 0,5 N; 1 N; 1,5 N… Vì lực tỉ lệ với độ giãn nên các vạch cách đều nhau, có thể chia nhỏ hơn. Ghi giới hạn đo, không treo quá nặng để không vượt giới hạn đàn hồi.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Biến dạng mà vật lấy lại được hình dạng, kích thước ban đầu khi ngừng tác dụng lực gọi là
= biến dạng đàn hồi
- biến dạng dẻo ;; biến dạng vĩnh viễn ;; biến dạng nhiệt
> Ví dụ lò xo, dây chun trong giới hạn đàn hồi.
? Vật nào chịu biến dạng nén?
= Cột chống đỡ trần nhà
- Dây cáp của cần cẩu ;; Dây đàn được lên căng ;; Dây phơi quần áo
> Cặp lực ép hướng vào trong cột.
? Biểu thức định luật Hooke là
= $F_{đh} = k|\Delta l|$
- $F_{đh} = \dfrac{k}{|\Delta l|}$ ;; $F_{đh} = k l$ ;; $F_{đh} = k\Delta l^2$
> Δl là độ biến dạng, không phải chiều dài.
? Đơn vị của độ cứng lò xo là
= N/m
- N·m ;; m/N ;; N
> k = F/|Δl|.
? Lực đàn hồi của lò xo có hướng
= ngược với hướng của ngoại lực gây biến dạng
- cùng hướng với ngoại lực gây biến dạng ;; luôn hướng xuống ;; luôn hướng lên
> Lực đàn hồi chống lại nguyên nhân gây biến dạng.
? Lò xo k = 200 N/m giãn 3 cm. Lực đàn hồi là
= 6 N ~~ 200*.03
- 600 N ;; 60 N ;; 0,6 N
> 200 · 0,03.
? Lò xo giãn 5 cm khi lực kéo là 10 N. Độ cứng của lò xo là
= 200 N/m ~~ 10/.05
- 2 N/m ;; 50 N/m ;; 500 N/m
> 10 : 0,05.
? Lò xo dài tự nhiên 12 cm, khi bị nén dài 9 cm. Độ biến dạng có độ lớn
= 3 cm
- 9 cm ;; 21 cm ;; 12 cm
> |9 − 12| = 3.
? Hai lò xo chịu cùng lực kéo, lò xo nào giãn ít hơn thì
= có độ cứng lớn hơn
- có độ cứng nhỏ hơn ;; có khối lượng nhỏ hơn ;; đã vượt giới hạn đàn hồi
> k = F/Δl.
? Định luật Hooke chỉ đúng khi
= biến dạng nằm trong giới hạn đàn hồi
- lò xo bị kéo giãn thật mạnh ;; lò xo làm bằng thép ;; lò xo treo thẳng đứng
> Vượt giới hạn, lực không còn tỉ lệ với độ biến dạng.
? Lực kế lò xo hoạt động dựa trên
= sự tỉ lệ giữa lực đàn hồi và độ giãn của lò xo
- sự nở vì nhiệt ;; định luật bảo toàn động lượng ;; lực ma sát
> Nhờ đó thang chia của lực kế đều.
? Vật nào sau đây có biến dạng chủ yếu là dẻo khi bị bóp?
= Đất nặn
- Quả bóng cao su ;; Lò xo bút bi ;; Dây chun
> Đất nặn không lấy lại hình dạng cũ.
? Vật nặng 5 N treo đứng yên vào lò xo. Lực đàn hồi của lò xo tác dụng lên vật là
= 5 N, hướng lên
- 5 N, hướng xuống ;; 10 N, hướng lên ;; 0 N
> Cân bằng với trọng lực.
? Đồ thị lực đàn hồi theo độ giãn của lò xo (trong giới hạn đàn hồi) là
= đoạn thẳng qua gốc tọa độ
- đường parabol ;; đường thẳng song song trục độ giãn ;; đường cong hypebol
> F tỉ lệ thuận với Δl.
? Kéo lò xo bằng hai lực ngược chiều, cùng độ lớn 4 N ở hai đầu. Lực đàn hồi của lò xo là
= 4 N
- 8 N ;; 0 N ;; 2 N
> Giống như một đầu cố định, đầu kia kéo 4 N.
?ds Xét biến dạng của vật rắn.
+ Mọi vật rắn đều biến dạng ít nhiều khi chịu lực. > Nhiều khi rất nhỏ, khó quan sát.
- Biến dạng đàn hồi là biến dạng không mất đi khi thôi tác dụng lực. > Đó là biến dạng dẻo.
+ Dây cáp cầu treo chịu biến dạng kéo. > Cặp lực kéo ở hai đầu.
- Lò xo thép dù kéo mạnh bao nhiêu cũng co lại như cũ. > Có giới hạn đàn hồi.
?ds Lò xo dài tự nhiên 25 cm, k = 80 N/m.
+ Khi lò xo dài 30 cm, lực đàn hồi là 4 N. > 80 · 0,05. ~~ gan(80*.05,4)
+ Khi lò xo dài 20 cm, lực đàn hồi cũng có độ lớn 4 N. > |Δl| = 5 cm.
- Khi lò xo dài 25 cm, lực đàn hồi là 20 N. > Δl = 0 nên lực bằng 0.
- Để lò xo giãn 10 cm cần lực 800 N. > 80 · 0,1 = 8 N. ~~ gan(80*.1,800)
?ds Xét định luật Hooke.
+ Độ cứng k phụ thuộc vào chất liệu và kích thước của lò xo. > k đặc trưng cho từng lò xo.
- Treo vật nặng gấp đôi thì độ cứng tăng gấp đôi. > Độ giãn tăng gấp đôi, k không đổi.
+ Trong giới hạn đàn hồi, lực tăng 3 lần thì độ giãn tăng 3 lần. > Tỉ lệ thuận.
- Chiều dài lò xo tỉ lệ thuận với lực. > Độ biến dạng mới tỉ lệ với lực.
?so Lò xo k = 120 N/m bị nén 5 cm. Tính lực đàn hồi. | 120*.05 | N
> F = 120 · 0,05 = 6 N.
?so Lò xo k = 40 N/m, treo vật 200 g, g = 10 m/s². Tính độ giãn theo cm. | 2/40*100 | cm
> Δl = 2 : 40 = 0,05 m = 5 cm.
?tl Phát biểu định luật Hooke, viết biểu thức và nêu điều kiện áp dụng.
> Trong giới hạn đàn hồi, độ lớn lực đàn hồi của lò xo tỉ lệ thuận với độ biến dạng của lò xo: $F_{đh} = k|\Delta l|$, k là độ cứng (N/m), Δl = l − l₀ (m).
?tl Thế nào là giới hạn đàn hồi? Vì sao trên lực kế luôn ghi giới hạn đo?
> Giới hạn đàn hồi là giới hạn trong đó vật rắn còn giữ được tính đàn hồi. Nếu kéo lực kế quá giới hạn đo, lò xo có thể vượt giới hạn đàn hồi, không co về chiều dài ban đầu, kim không về 0 và các số đo sau đó sai.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Lò xo treo vật 100 g dài 22 cm, treo vật 300 g dài 26 cm, g = 10 m/s². Chiều dài tự nhiên của lò xo là
= 20 cm ~~ 22-2
- 18 cm ;; 21 cm ;; 24 cm
> Thêm 200 g giãn thêm 4 cm nên 100 g giãn 2 cm.
? Độ cứng của lò xo đó (100 g dài 22 cm; 300 g dài 26 cm) là
= 50 N/m ~~ 2/.04
- 25 N/m ;; 100 N/m ;; 5 N/m
> ΔF/Δl = 2 : 0,04.
? Đồ thị lực đàn hồi theo độ giãn của hai lò xo như hình. Nhận xét đúng là
{{dt([("d","A",[(0,0),(4,8)]),("x","B",[(0,0),(8,8)])],"Δl (cm)","F (N)",(0,8,2),(0,10,2))}}
= Độ cứng của A gấp đôi của B
- Độ cứng của B gấp đôi của A ;; Hai lò xo cứng như nhau ;; Lò xo B có độ cứng 1 N/m
> A: 8 : 0,04 = 200 N/m; B: 8 : 0,08 = 100 N/m. ~~ gan(8/.04,2*8/.08)
? Lò xo k = 100 N/m, l₀ = 20 cm, một đầu gắn trần, treo vật 0,5 kg, g = 10 m/s². Khi vật cân bằng lò xo dài
= 25 cm ~~ 20+5/100*100
- 15 cm ;; 20,5 cm ;; 30 cm
> Δl = 5 : 100 = 5 cm.
? Kéo vật 1 kg trượt đều trên sàn ngang bằng lò xo nằm ngang k = 50 N/m, hệ số ma sát 0,2, g = 10 m/s². Lò xo giãn
= 4 cm ~~ 2/50*100
- 20 cm ;; 2 cm ;; 10 cm
> F = μmg = 2 N.
? Vẫn lò xo k = 50 N/m kéo vật 1 kg trên sàn nhẵn với gia tốc 1,5 m/s², lò xo giãn
= 3 cm ~~ 1.5/50*100
- 7,5 cm ;; 1,5 cm ;; 30 cm
> F = ma = 1,5 N.
? Hai lò xo k₁ = 60 N/m, k₂ = 40 N/m mắc song song cùng giãn 2 cm. Tổng lực đàn hồi là
= 2 N ~~ 100*.02
- 1 N ;; 0,48 N ;; 20 N
> (60 + 40) · 0,02.
? Hai lò xo k₁ = 60 N/m, k₂ = 30 N/m mắc nối tiếp, kéo bằng lực 6 N. Tổng độ giãn là
= 30 cm ~~ (6/60+6/30)*100
- 6,7 cm ;; 10 cm ;; 20 cm
> Mỗi lò xo đều chịu lực 6 N: 10 + 20 = 30 cm.
? Trong thang máy đi lên nhanh dần đều với a = 2 m/s², vật 0,5 kg treo vào lò xo k = 100 N/m, g = 10 m/s². Độ giãn là
= 6 cm ~~ .5*12/100*100
- 5 cm ;; 4 cm ;; 1 cm
> F = m(g + a) = 6 N.
? Một lò xo có giới hạn đàn hồi 12 cm (độ giãn lớn nhất), k = 80 N/m, g = 10 m/s². Khối lượng lớn nhất có thể treo là
= 0,96 kg ~~ 80*.12/10
- 9,6 kg ;; 1,2 kg ;; 0,67 kg
> F = 80 · 0,12 = 9,6 N.
?ds Bảng kết quả treo các quả nặng vào một lò xo:
{{bang("Lực kéo (N)|0|1|2|3|4;;Chiều dài (cm)|15,0|17,0|19,0|21,0|23,0")}}
+ Chiều dài tự nhiên của lò xo là 15 cm. > Khi lực bằng 0.
+ Độ cứng của lò xo là 50 N/m. > 1 : 0,02. ~~ gan(1/.02,50)
- Khi lực kéo 2,5 N, lò xo dài 19,5 cm. > 15 + 2,5 · 2 = 20 cm. ~~ gan(15+5,19.5)
+ Trong khoảng đo này lò xo tuân theo định luật Hooke. > Mỗi 1 N giãn thêm đúng 2 cm.
?ds Giảm xóc xe máy gồm 2 lò xo giống nhau, mỗi lò xo k = 15 000 N/m, đỡ thêm một người 60 kg (chia đều), g = 10 m/s².
+ Mỗi lò xo chịu thêm lực nén 300 N. > 600 : 2.
+ Mỗi lò xo bị nén thêm 2 cm. > 300 : 15 000. ~~ gan(300/15000,.02)
- Nếu chở thêm một người 60 kg nữa, lò xo nén thêm tổng cộng 8 cm. > 4 cm. ~~ gan(600/15000,.08)
+ Lò xo chịu biến dạng nén. > Sức nặng ép lò xo ngắn lại.
?so Lò xo l₀ = 18 cm, k = 150 N/m. Khi lò xo dài 22 cm, lực đàn hồi bằng bao nhiêu? | 150*.04 | N
> F = 150 · 0,04 = 6 N.
?so Treo vật 400 g lò xo giãn 2,5 cm, g = 10 m/s². Tính độ cứng. | 4/.025 | N/m
> k = 4 : 0,025 = 160 N/m.
?so Lò xo k = 250 N/m bị nén bởi lực 20 N, chiều dài tự nhiên 30 cm. Tính chiều dài khi nén theo cm. | 30-20/250*100 | cm
> Δl = 20 : 250 = 0,08 m; l = 30 − 8 = 22 cm.
?so Lò xo giãn 6 cm khi treo vật m. Treo thêm vật 200 g thì giãn 10 cm. Tính m theo gam. | 6*50 | g
> 200 g ứng với 4 cm nên 6 cm ứng với 300 g.
?tl Một lò xo treo thẳng đứng, khi treo vật m₁ = 150 g thì dài 33 cm, khi treo m₂ = 250 g thì dài 35 cm, g = 10 m/s². Tính k và l₀.
> Hiệu hai trạng thái: (2,5 − 1,5) = k(0,35 − 0,33), k = 1 : 0,02 = 50 N/m.<br>Δl₁ = 1,5 : 50 = 0,03 m; l₀ = 33 − 3 = 30 cm. ~~ gan(1/.02,50)
?tl Nêu phương án thí nghiệm kiểm tra định luật Hooke: dụng cụ, các bước, cách xử lí số liệu.
> Dụng cụ: giá đỡ, lò xo, thước, hộp quả nặng 50 g.<br>Bước: đo l₀; treo lần lượt 1, 2, 3, 4 quả nặng, chờ cân bằng, đo l; tính Δl; ghi bảng F, Δl.<br>Xử lí: tính tỉ số F/Δl hoặc vẽ đồ thị F theo Δl. Nếu các điểm nằm gần một đường thẳng qua gốc tọa độ thì định luật đúng; độ dốc là k. Không treo quá nặng để tránh vượt giới hạn đàn hồi.
# nc | Bài tập vận dụng | Nâng cao | 35
? Cắt lò xo k = 30 N/m thành ba đoạn bằng nhau. Độ cứng của mỗi đoạn là
= 90 N/m ~~ 30*3
- 10 N/m ;; 30 N/m ;; 60 N/m
> Cùng lực, mỗi đoạn giãn bằng 1/3.
? Vật 0,4 kg đặt trên mặt phẳng nghiêng nhẵn góc 30°, giữ bằng lò xo k = 50 N/m song song mặt nghiêng, g = 10 m/s². Lò xo giãn
= 4 cm ~~ .4*10*sd(30)/50*100
- 8 cm ;; 6,9 cm ;; 2 cm
> F = mg sin 30° = 2 N.
? Vật 0,2 kg buộc vào lò xo k = 100 N/m, l₀ = 20 cm, quay tròn đều trên mặt bàn nhẵn nằm ngang với ω = 10 rad/s. Lò xo giãn
= 5 cm ~~ .2*100*.2/(100-.2*100)*100
- 4 cm ;; 20 cm ;; 10 cm
> kΔl = mω²(l₀ + Δl): 100Δl = 20(0,2 + Δl) nên Δl = 4 : 80 = 0,05 m.
? Lò xo bị nén trong súng đồ chơi 5 cm với lực tăng đều từ 0 đến 20 N. Công thực hiện để nén là
= 0,5 J ~~ .5*20*.05
- 1 J ;; 100 J ;; 0,05 J
> Diện tích tam giác: ½ · 20 · 0,05.
?ds Đồ thị lực kéo F theo độ giãn Δl của một dây kim loại là đoạn thẳng từ gốc đến điểm P (2 mm; 400 N), sau đó cong đi.
+ Đến điểm P dây còn tuân theo định luật Hooke. > Phần đồ thị thẳng qua gốc.
+ Độ cứng của dây là 200 000 N/m. > 400 : 0,002. ~~ gan(400/.002,200000)
- Khi kéo giãn 1 mm cần lực 100 N. > 200 N. ~~ gan(200000*.001,100)
- Vượt quá P rất xa, khi thôi kéo dây vẫn chắc chắn trở về chiều dài ban đầu. > Có thể vượt giới hạn đàn hồi, dây bị giãn vĩnh viễn.
?so Hai lò xo giống nhau k = 200 N/m mắc song song, treo thẳng đứng một vật 2 kg, g = 10 m/s². Tính độ giãn theo cm. | 20/400*100 | cm
> Δl = 20 : 400 = 0,05 m = 5 cm.
?so Vật 1 kg đặt trên sàn, móc vào lò xo thẳng đứng k = 80 N/m phía trên. Kéo đầu trên lò xo để giãn 5 cm, vật chưa rời sàn, g = 10 m/s². Tính phản lực của sàn lên vật. | 10-4 | N
> N = mg − kΔl = 10 − 4 = 6 N.
?tl Dây nhảy bungee có độ cứng 50 N/m, dài tự nhiên 20 m, người 50 kg, g = 10 m/s². a) Khi người treo cân bằng, dây dài bao nhiêu? b) Vì sao dùng dây đàn hồi mà không dùng dây thép?
> a) Δl = 500 : 50 = 10 m; dây dài 30 m.<br>b) Dây đàn hồi giãn nhiều nên người dừng lại trong thời gian dài, lực tác dụng nhỏ theo F = Δp/Δt; dây thép gần như không giãn, lực giật rất lớn gây chấn thương. ~~ 500/50==10
?tl Vì sao khi xây cầu, người ta tính toán để ứng suất trong dây cáp và dầm luôn nhỏ hơn nhiều so với giới hạn đàn hồi của thép?
> Trong giới hạn đàn hồi, biến dạng do xe cộ, gió gây ra sẽ hết khi tải mất đi, cầu giữ nguyên hình dạng. Nếu vượt giới hạn, thép bị biến dạng dẻo, tích lũy dần qua nhiều lần chịu tải, cầu võng xuống hoặc gãy. Phải để dư hệ số an toàn cho quá tải, gió bão, thép mỏi và gỉ theo thời gian.
""")
