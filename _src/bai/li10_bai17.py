from ly10 import bai
B = bai(17, "Trọng lực và lực căng", "🪢", """
🌍 | Trọng lực | Lực hút của Trái Đất, P = m·g
🎯 | Trọng tâm | Điểm đặt của trọng lực
⚖️ | Trọng lượng và khối lượng | Trọng lượng đổi theo nơi, khối lượng thì không
🪢 | Lực căng | Dọc theo dây, chống lại sự kéo dãn
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Trọng lực
! trọng lực là lực hấp dẫn do Trái Đất tác dụng lên vật, gây ra cho vật gia tốc rơi tự do.
: a) Trọng lực có phương [[thẳng đứng|nằm ngang|bất kì]], chiều [[hướng về phía tâm Trái Đất|hướng ra xa Trái Đất]], điểm đặt ở [[trọng tâm của vật|mép vật|mặt tiếp xúc]].
: b) Áp dụng định luật 2 Newton cho vật rơi tự do: $\vec P = m\vec g$. Độ lớn P = [[m·g|m/g|g/m]].
: c) Vật 2 kg ở nơi có g = 9,8 m/s² chịu trọng lực [[19,6 N|2 N|4,9 N]]. ~~ gan(2*9.8,19.6)
@ Hoạt động 2. Trọng lượng và khối lượng
% Trọng lượng | Khối lượng
* Độ lớn của trọng lực, đo bằng lực kế :: Trọng lượng
* Đơn vị kg :: Khối lượng
* Đơn vị N :: Trọng lượng
* Không đổi khi đem vật từ Hà Nội vào TPHCM :: Khối lượng
* Thay đổi theo gia tốc rơi tự do của từng nơi :: Trọng lượng
@ Hoạt động 3. Xác định trọng tâm của tấm bìa phẳng
: a) Treo tấm bìa bằng dây tại một điểm, khi cân bằng trọng tâm nằm trên [[đường kéo dài của dây treo|mép tấm bìa]]. Treo tại điểm thứ hai, [[giao điểm của hai đường|trung điểm của dây]] là trọng tâm.
: b) Vật phẳng, mỏng, đồng chất, có dạng hình học đối xứng thì trọng tâm nằm ở [[tâm đối xứng của hình|một đỉnh|một cạnh]].
: c) Với tam giác đều, trọng tâm là giao điểm của [[ba đường trung tuyến|hai cạnh]].
@ Hoạt động 4. Lực căng
{{vec("90,62,T,x 270,62,P,c",w=200,h=190)}}
: a) Khi dây bị kéo căng, lực căng xuất hiện tại [[mọi điểm trên dây|chỉ điểm giữa dây|chỉ đầu dây trên]].
: b) Lực căng có phương [[trùng với chính sợi dây|vuông góc sợi dây]], chiều [[ngược với chiều lực do vật kéo dãn dây|cùng chiều lực kéo dãn dây]].
: c) Vật treo đứng yên: T = [[P|2P|P/2]].
@@ II. Luyện tập
@ Bài 1. Bóng đèn treo
Bóng đèn 400 g treo thẳng đứng vào trần bằng dây, đang cân bằng. Dây chịu được lực căng tối đa 5 N. Lấy g = 10 m/s².
: a) Lực căng của dây là [[4 N|400 N|40 N]]. ~~ .4*10==4
: b) Dây [[không bị đứt|bị đứt]] vì lực căng [[nhỏ hơn|lớn hơn]] giới hạn.
@w Bài 2. Trình bày lời giải
Một vật có trọng lượng 29,4 N ở nơi có g = 9,80 m/s². Tính trọng lượng của vật khi đem đến nơi có g = 9,78 m/s² và khi lên Mặt Trăng (g ≈ 1,62 m/s²).
> m = 29,4 : 9,80 = 3 kg, không đổi.<br>P' = 3 · 9,78 = 29,34 N. Trên Mặt Trăng: 3 · 1,62 = 4,86 N. ~~ gan(29.4/9.8,3) and gan(3*9.78,29.34,1e-6) and gan(3*1.62,4.86)
@@ III. Vận dụng
@w Bài 3. Thợ xây và dây dọi
Giải thích vì sao thợ xây dùng dây dọi để kiểm tra tường có thẳng đứng không.
> Quả nặng treo ở đầu dây đứng yên khi lực căng cân bằng với trọng lực. Trọng lực có phương thẳng đứng nên dây cũng có phương thẳng đứng. Mép tường song song với dây dọi thì tường thẳng đứng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Trọng lực là
= lực hấp dẫn do Trái Đất tác dụng lên vật
- lực do vật tác dụng lên giá đỡ ;; lực đẩy của mặt bàn ;; lực cản của không khí
> Gây ra gia tốc rơi tự do.
? Công thức tính trọng lượng là
= $P = mg$
- $P = \dfrac{m}{g}$ ;; $P = \dfrac{g}{m}$ ;; $P = m + g$
> Từ định luật 2 Newton với a = g.
? Trọng lực có phương và chiều
= thẳng đứng, từ trên xuống
- thẳng đứng, từ dưới lên ;; nằm ngang ;; tùy vị trí đặt vật
> Hướng về phía tâm Trái Đất.
? Điểm đặt của trọng lực gọi là
= trọng tâm
- tâm đối xứng ;; điểm tựa ;; điểm treo
> Theo định nghĩa.
? Dụng cụ đo trọng lượng là
= lực kế
- cân đồng hồ ghi kg ;; thước ;; nhiệt kế
> Đơn vị trọng lượng là N.
? Khi đem một vật từ Trái Đất lên Mặt Trăng thì
= khối lượng không đổi, trọng lượng giảm
- khối lượng giảm, trọng lượng không đổi ;; cả hai đều giảm ;; cả hai đều không đổi
> g trên Mặt Trăng nhỏ hơn khoảng 6 lần.
? Vật 5 kg, g = 9,8 m/s², có trọng lượng
= 49 N ~~ 5*9.8
- 5 N ;; 0,51 N ;; 14,8 N
> P = mg.
? Vật có trọng lượng 196 N ở nơi g = 9,8 m/s². Khối lượng vật là
= 20 kg ~~ 196/9.8
- 196 kg ;; 1 921 kg ;; 2 kg
> m = P/g.
? Trọng tâm của tấm bìa hình chữ nhật mỏng, đồng chất nằm ở
= giao điểm hai đường chéo
- một đỉnh ;; trung điểm một cạnh ;; ngoài tấm bìa
> Tâm đối xứng.
? Vật nào có trọng tâm nằm ngoài phần vật chất của vật?
= Chiếc nhẫn tròn
- Viên bi đặc ;; Viên gạch đặc ;; Tấm bìa hình tròn
> Trọng tâm ở tâm vòng nhẫn.
? Lực căng của dây có phương
= trùng với sợi dây
- vuông góc với sợi dây ;; luôn thẳng đứng ;; luôn nằm ngang
> Dây chỉ kéo dọc theo dây.
? Lực căng xuất hiện khi dây
= bị kéo căng
- bị chùng ;; bị cắt đứt ;; đặt trên bàn
> Dây chống lại sự kéo dãn.
? Vật 0,3 kg treo đứng yên vào đầu dây, g = 10 m/s². Lực căng của dây là
= 3 N ~~ .3*10
- 0,3 N ;; 30 N ;; 6 N
> T = P.
? Dây treo vật bị kéo căng và vật đứng yên. Hai lực cân bằng tác dụng lên vật là
= trọng lực và lực căng
- trọng lực và lực vật kéo dây ;; lực căng và lực vật kéo dây ;; lực căng và lực dây kéo trần
> Cùng đặt lên vật.
? Một túi gạo ghi "Khối lượng tịnh 10 kg". Trọng lượng của gạo khoảng
= 98 N ~~ 10*9.8
- 10 N ;; 980 N ;; 1 N
> g ≈ 9,8 m/s².
?ds Xét trọng lực và trọng lượng.
+ Trọng lực là đại lượng vectơ. > Có phương, chiều.
- Khối lượng và trọng lượng là một. > Khác nhau về ý nghĩa và đơn vị.
+ Trọng lượng của một vật phụ thuộc vị trí địa lí. > Vì g thay đổi.
- Vật đang rơi tự do không chịu trọng lực. > Chính trọng lực làm vật rơi.
?ds Vật 1,5 kg treo vào lực kế, đứng yên, g = 9,8 m/s².
+ Lực kế chỉ 14,7 N. > 1,5 · 9,8. ~~ gan(1.5*9.8,14.7)
+ Vật chịu hai lực cân bằng. > Trọng lực và lực kéo của lò xo lực kế.
- Khối lượng vật là 14,7 kg. > Khối lượng 1,5 kg.
- Nếu đem lên Mặt Trăng, lực kế vẫn chỉ 14,7 N. > Chỉ khoảng 2,4 N.
?ds Xét lực căng của dây.
+ Dây tác dụng lực căng lên cả hai vật ở hai đầu dây. > Hướng vào giữa dây.
- Dây có thể đẩy vật ra xa. > Dây mềm chỉ kéo được.
+ Với dây nhẹ, không dãn, lực căng ở hai đầu dây có độ lớn bằng nhau. > Bỏ qua khối lượng dây.
- Lực căng luôn bằng trọng lượng vật. > Chỉ khi vật treo thẳng đứng và cân bằng.
?so Vật 250 g, g = 10 m/s². Tính trọng lượng. | 2.5 | N
> 0,25 · 10 = 2,5 N.
?so Lực kế treo một túi trái cây chỉ 24,5 N, g = 9,8 m/s². Tính khối lượng túi. | 2.5 | kg
> 24,5 : 9,8 = 2,5 kg.
?tl Nêu cách xác định trọng tâm của một tấm bìa mỏng có hình dạng bất kì.
> Đục hai lỗ ở mép bìa. Treo bìa bằng dây qua lỗ thứ nhất, chờ cân bằng, kẻ đường kéo dài của dây lên bìa. Làm tương tự với lỗ thứ hai. Giao điểm hai đường là trọng tâm. Kiểm tra: đặt đầu ngón tay tại đó, tấm bìa nằm cân bằng.
?tl Phân biệt khối lượng và trọng lượng.
> Khối lượng: lượng chất, mức quán tính của vật, vô hướng, đơn vị kg, không đổi theo nơi đo, đo bằng cân. Trọng lượng: độ lớn của trọng lực, đơn vị N, P = mg, thay đổi theo nơi đo, đo bằng lực kế.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đồ thị trọng lượng theo khối lượng tại một nơi như hình. Gia tốc rơi tự do ở đó là
{{dt([("d","",[(0,0),(4,39.2)])],"m (kg)","P (N)",(0,4,1),(0,50,10),diem="A:4,39.2")}}
= 9,8 m/s² ~~ 39.2/4
- 39,2 m/s² ;; 4,9 m/s² ;; 10,2 m/s²
> Điểm A: m = 4 kg, P = 39,2 N.
? Ở cùng một nơi, tỉ số trọng lượng hai vật là 3. Tỉ số khối lượng của chúng là
= 3 ~~ 3
- 9 ;; 1/3 ;; phụ thuộc g
> P tỉ lệ thuận với m.
? Một phi hành gia có trọng lượng 686 N trên Trái Đất (g = 9,8 m/s²). Trên Mặt Trăng (g = 1,62 m/s²) trọng lượng là
= 113 N ~~ 70*1.62
- 686 N ;; 423 N ;; 70 N
> m = 70 kg.
? Một gàu nước 12 kg được kéo lên đều bằng dây thẳng đứng, g = 10 m/s². Lực căng của dây là
= 120 N ~~ 120
- 12 N ;; 240 N ;; lớn hơn 120 N
> Chuyển động đều nên T = P.
? Gàu nước 12 kg được kéo lên với gia tốc 0,5 m/s² hướng lên, g = 10 m/s². Lực căng của dây là
= 126 N ~~ 12*10.5
- 120 N ;; 114 N ;; 6 N
> T − P = ma.
? Dây chịu lực căng tối đa 50 N. Kéo vật 4 kg thẳng đứng lên, g = 10 m/s². Gia tốc lớn nhất để dây không đứt là
= 2,5 m/s² ~~ 10/4
- 12,5 m/s² ;; 10 m/s² ;; 1,25 m/s²
> (50 − 40) : 4.
? Vật nặng 20 N treo bằng hai dây như nhau, mỗi dây hợp với phương thẳng đứng góc 30°. Lực căng mỗi dây là
= 11,5 N ~~ 20/(2*cd(30))
- 10 N ;; 20 N ;; 17,3 N
> 2T cos 30° = 20.
? Con khỉ nặng 60 N bám đứng yên vào giữa sợi dây, hai nửa dây cùng hợp với phương ngang góc 30°. Lực căng của dây là
= 60 N ~~ 60/(2*sd(30))
- 30 N ;; 34,6 N ;; 120 N
> 2T sin 30° = 60.
? Trong câu trên, nếu dây căng hơn (góc với phương ngang nhỏ hơn) thì lực căng
= lớn hơn
- nhỏ hơn ;; không đổi ;; bằng 0
> T = P/(2 sin α).
? Đèn A 2 N treo vào trần, dưới đèn A treo đèn B 3 N. Lực căng của dây trên cùng là
= 5 N ~~ 2+3
- 3 N ;; 2 N ;; 1 N
> Dây trên chịu cả hai đèn.
?ds Vật 2 kg treo ở đầu dây trong thang máy, g = 10 m/s².
+ Thang đứng yên: T = 20 N. > T = P.
+ Thang đi lên đều: T = 20 N. > Gia tốc bằng 0.
+ Thang bắt đầu đi lên với a = 1,5 m/s²: T = 23 N. > 2 · 11,5. ~~ 2*11.5==23
- Thang bắt đầu đi xuống với a = 1,5 m/s²: T = 23 N. > 2 · 8,5 = 17 N. ~~ 2*8.5==23
?ds Người diễn xiếc nặng 500 N đứng yên giữa dây, hai nửa dây cùng hợp phương ngang góc 10°.
+ Mỗi nửa dây có lực căng khoảng 1 440 N. > 500 : (2 sin 10°). ~~ gan(500/(2*sd(10)),1440)
+ Hợp của hai lực căng bằng 500 N, hướng lên. > Cân bằng với trọng lực.
- Lực căng mỗi nửa dây là 250 N. > Chỉ đúng khi dây thẳng đứng. ~~ gan(500/(2*sd(10)),250)
+ Nếu dây võng nhiều hơn thì lực căng giảm. > sin α tăng.
?so Vật 6 kg ở xích đạo (g = 9,78 m/s²) và ở cực (g = 9,83 m/s²). Trọng lượng chênh nhau bao nhiêu N? | 6*.05 | N
> 6 · 0,05 = 0,3 N.
?so Kéo thẳng đứng vật 5 kg lên nhanh dần với a = 2 m/s², g = 9,8 m/s². Tính lực căng của dây. | 59 | N
> 5 · 11,8 = 59 N.
?so Thả vật 3 kg đi xuống bằng dây với gia tốc 1 m/s² hướng xuống, g = 10 m/s². Tính lực căng. | 27 | N
> P − T = ma; T = 30 − 3 = 27 N.
?so Hai vật 2 kg và 5 kg treo nối tiếp, vật 5 kg ở dưới, g = 10 m/s². Tính lực căng của dây giữa hai vật. | 50 | N
> Dây giữa chỉ giữ vật dưới: 50 N.
?tl Bóng đèn 0,8 kg treo bằng dây chịu lực căng tối đa 10 N, g = 10 m/s². a) Nêu các lực tác dụng lên đèn, tính lực căng. b) Có nên dùng một dây này treo hai bóng đèn như vậy không?
> a) Trọng lực P = 8 N hướng xuống và lực căng T hướng lên, cân bằng: T = 8 N < 10 N, dây không đứt.<br>b) Hai đèn: 16 N > 10 N, dây sẽ đứt, không nên.
?tl Vì sao vật ở nơi càng cao so với mặt đất thì trọng lượng càng nhỏ, nhưng khi tính toán cho các vật gần mặt đất ta vẫn coi P không đổi?
> Lực hút của Trái Đất giảm khi vật ra xa Trái Đất nên g giảm theo độ cao. Nhưng với độ cao vài trăm mét, nhỏ hơn rất nhiều so với bán kính Trái Đất (khoảng 6 400 km), g thay đổi không đáng kể nên coi P = mg không đổi.
# nc | Bài tập vận dụng | Nâng cao | 30
? Hai vật 3 kg và 2 kg nối bằng dây nhẹ vắt qua ròng rọc nhẹ, không ma sát, g = 10 m/s². Gia tốc của hệ là
= 2 m/s² ~~ 10/5
- 10 m/s² ;; 5 m/s² ;; 1 m/s²
> (30 − 20) : 5.
? Lực căng của dây trong hệ ở câu trên là
= 24 N ~~ 3*(10-2)
- 30 N ;; 20 N ;; 25 N
> T = 3(10 − 2).
? Một người kéo mình lên bằng ghế treo qua ròng rọc cố định trên cao: người và ghế nặng 600 N, người giữ đầu dây bên kia. Để đứng yên, người phải kéo dây với lực
= 300 N ~~ 600/2
- 600 N ;; 1 200 N ;; 150 N
> Hai nhánh dây cùng nâng người và ghế.
? Thước AB đồng chất dài 1 m, nặng 1 N, gắn thêm vật 1 N ở đầu B. Trọng tâm của hệ cách A
= 0,75 m ~~ (.5+1)/2
- 0,5 m ;; 1 m ;; 0,6 m
> Nằm giữa trung điểm thước và B vì hai trọng lượng bằng nhau.
?ds Cân lò xo đặt trong thang máy, người 50 kg đứng trên cân, g = 10 m/s².
+ Thang đứng yên: cân chỉ tương ứng 500 N. > N = P.
+ Thang đi lên chậm dần với độ lớn gia tốc 1 m/s²: cân chỉ 450 N. > Gia tốc hướng xuống. ~~ 50*9==450
- Thang đi xuống chậm dần với độ lớn gia tốc 1 m/s²: cân chỉ 450 N. > Gia tốc hướng lên: 550 N. ~~ 50*11==450
+ Trọng lượng của người không đổi trong các trường hợp trên. > P = mg = 500 N.
?so Dây chịu tối đa 120 N. Dùng dây kéo vật thẳng đứng lên với a = 2 m/s², g = 10 m/s². Khối lượng lớn nhất của vật là bao nhiêu? | 10 | kg
> 120 : 12 = 10 kg.
?so Vật 4 kg treo ở hai dây vuông góc nhau, một dây hợp với phương ngang 30°, g = 10 m/s². Tính lực căng của dây kia (hợp với phương ngang 60°), làm tròn một chữ số thập phân. | round(40*cd(30),1) | N
> T = P · sin 60° = 40 · 0,866 ≈ 34,6 N.
?tl Giải thích vì sao tháp nghiêng vẫn đứng vững và vì sao xe chở hàng chất cao dễ lật khi vào đường nghiêng.
> Vật đứng vững khi đường thẳng đứng qua trọng tâm đi qua phần mặt chân đế. Tháp nghiêng nhưng đường này vẫn nằm trong chân đế. Xe chở hàng cao có trọng tâm cao, khi đường nghiêng, đường thẳng đứng qua trọng tâm dễ vượt ra ngoài hai bánh xe nên xe lật.
?tl Người ta kéo thuyền vào bờ bằng dây dài buộc ở cọc trên bờ cao. Vì sao nên dùng dây dài, và lực căng của dây có những tác dụng nào lên thuyền?
> Lực căng dọc theo dây, phân tích thành thành phần nằm ngang kéo thuyền vào bờ và thành phần thẳng đứng nâng mũi thuyền. Dây dài thì góc với phương ngang nhỏ, thành phần nằm ngang T cos α gần bằng T nên kéo hiệu quả hơn, mũi thuyền ít bị nhấc lên.
""")
