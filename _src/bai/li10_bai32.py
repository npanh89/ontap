from ly10 import bai
B = bai(32, "Lực hướng tâm và gia tốc hướng tâm", "🎡", """
🎯 | Gia tốc hướng tâm | a = v²/r = ω²r
🪢 | Lực hướng tâm | F = mv²/r = mω²r, hướng vào tâm
🧩 | Lực nào đóng vai trò lực hướng tâm? | Lực căng, ma sát, hấp dẫn, hợp lực
🛣️ | Vận dụng | Xe vào cua, mặt đường nghiêng, vệ tinh
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Vì sao cần có lực hướng tâm?
Buộc hòn đá vào đầu dây và quay đều trong mặt phẳng ngang.
: a) Vận tốc của hòn đá luôn [[đổi hướng|không đổi]] nên hòn đá có [[gia tốc|khối lượng thay đổi]], do đó hợp lực tác dụng lên nó [[khác 0|bằng 0]].
: b) Lực giữ hòn đá chuyển động tròn hướng [[vào tâm quỹ đạo|ra xa tâm|theo phương tiếp tuyến]].
: c) Nếu dây đứt, ngay sau đó hòn đá văng theo phương [[tiếp tuyến|bán kính, ra xa tâm|bán kính, vào tâm]].
@ Hoạt động 2. Gia tốc hướng tâm
{{tron()}}
: a) Trong chuyển động tròn đều, gia tốc luôn hướng vào [[tâm|phía ngoài|hướng chuyển động]], gọi là gia tốc hướng tâm.
: b) Độ lớn: $a_{ht} = \dfrac{v^2}{r} =$ [[ω²r|ωr²|ω/r]].
: c) Gia tốc này chỉ làm thay đổi [[hướng|độ lớn]] của vận tốc, không làm thay đổi [[độ lớn|hướng]].
@ Hoạt động 3. Lực hướng tâm
: a) Lực (hoặc hợp lực) tác dụng lên vật chuyển động tròn đều, gây ra gia tốc hướng tâm gọi là lực hướng tâm: $F_{ht} = ma_{ht} = m\dfrac{v^2}{r} =$ [[mω²r|mωr|mω²/r]].
: b) Lực hướng tâm [[không phải là một loại lực mới|là một loại lực mới trong tự nhiên]].
: c) Lực hướng tâm [[không sinh công|sinh công dương|sinh công âm]] vì luôn vuông góc với vận tốc.
@ Hoạt động 4. Lực nào đóng vai trò lực hướng tâm?
% Lực hấp dẫn | Lực ma sát nghỉ | Lực căng dây | Hợp lực của trọng lực và phản lực
* Vệ tinh bay quanh Trái Đất :: Lực hấp dẫn
* Ô tô vào cua trên mặt đường nằm ngang :: Lực ma sát nghỉ
* Hòn đá buộc dây quay trên mặt bàn nằm ngang nhẵn :: Lực căng dây
* Tàu hỏa vào cua trên đường ray nghiêng (không có lực ngang của ray) :: Hợp lực của trọng lực và phản lực
@@ II. Luyện tập
@ Bài 1. Xe vào cua
Ô tô 1 200 kg vào cua bán kính 60 m với tốc độ 36 km/h trên mặt đường ngang.
: a) Gia tốc hướng tâm là [[1,67 m/s²|0,167 m/s²|21,6 m/s²]]. ~~ gan(100/60,1.67)
: b) Lực ma sát nghỉ đóng vai trò lực hướng tâm có độ lớn [[2 000 N|200 N|12 000 N]]. ~~ gan(1200*100/60,2000)
: c) Nếu tốc độ tăng gấp đôi thì lực cần thiết tăng [[4 lần|2 lần|8 lần]].
@w Bài 2. Trình bày lời giải
Vật 0,2 kg buộc vào dây dài 0,5 m, quay tròn đều trên mặt bàn nằm ngang nhẵn với tần số 2 vòng/s. Tính lực căng dây, lấy π² ≈ 10.
> ω = 2πf = 4π rad/s.<br>T = mω²r = 0,2 · 16π² · 0,5 = 0,2 · 160 · 0,5 = 16 N. ~~ gan(.2*160*.5,16)
@@ III. Vận dụng
@w Bài 3. Mặt đường nghiêng ở khúc cua
Vì sao ở các khúc cua của đường cao tốc, mặt đường thường được làm nghiêng về phía tâm cong?
> Khi mặt đường nghiêng, phản lực của mặt đường có thành phần nằm ngang hướng vào tâm, góp phần tạo lực hướng tâm. Nhờ đó xe không phải dựa hoàn toàn vào lực ma sát nghỉ, vốn giảm mạnh khi đường ướt, nên xe ít bị trượt ra ngoài và có thể qua cua với tốc độ cao hơn một cách an toàn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Gia tốc trong chuyển động tròn đều
= luôn hướng vào tâm quỹ đạo
- cùng hướng với vận tốc ;; bằng 0 ;; hướng ra xa tâm
> Gia tốc chỉ làm đổi hướng vận tốc.
? Công thức tính gia tốc hướng tâm là
= $a = \dfrac{v^2}{r}$
- $a = \dfrac{v}{r}$ ;; $a = v^2 r$ ;; $a = \dfrac{v^2}{2r}$
> Cũng bằng ω²r.
? Công thức nào <b>sai</b> khi tính lực hướng tâm?
= $F = m\omega r$
- $F = m\omega^2 r$ ;; $F = m\dfrac{v^2}{r}$ ;; $F = m a_{ht}$
> Phải là ω².
? Lực hướng tâm
= là lực hoặc hợp lực gây ra gia tốc hướng tâm
- là một loại lực mới bên cạnh các lực đã học ;; luôn là lực ma sát ;; có hướng trùng với vận tốc
> Bất kì lực nào cũng có thể đóng vai trò lực hướng tâm.
? Ô tô vào cua trên mặt đường nằm ngang, lực đóng vai trò lực hướng tâm là
= lực ma sát nghỉ giữa lốp và mặt đường
- trọng lực ;; phản lực của mặt đường ;; lực kéo của động cơ
> Ma sát nghỉ hướng vào tâm khúc cua.
? Lực giữ Mặt Trăng chuyển động quanh Trái Đất là
= lực hấp dẫn
- lực căng ;; lực ma sát ;; lực đẩy Archimedes
> Lực hấp dẫn của Trái Đất đóng vai trò lực hướng tâm.
? Vật chuyển động tròn đều với v = 4 m/s, r = 2 m. Gia tốc hướng tâm là
= 8 m/s² ~~ 16/2
- 2 m/s² ;; 32 m/s² ;; 4 m/s²
> 16 : 2 = 8.
? Vật 0,5 kg có gia tốc hướng tâm 6 m/s². Lực hướng tâm là
= 3 N ~~ .5*6
- 12 N ;; 6,5 N ;; 0,083 N
> F = ma.
? Tốc độ tăng gấp 3, bán kính không đổi thì lực hướng tâm
= tăng 9 lần
- tăng 3 lần ;; không đổi ;; giảm 3 lần
> F tỉ lệ với v².
? Dây đang giữ vật quay tròn bị đứt. Ngay sau đó (bỏ qua trọng lực) vật
= chuyển động thẳng theo phương tiếp tuyến
- tiếp tục chuyển động tròn ;; rơi vào tâm ;; bay ra theo phương bán kính
> Theo định luật 1 Newton.
? Vật có ω = 5 rad/s, r = 0,2 m. Gia tốc hướng tâm là
= 5 m/s² ~~ 25*.2
- 1 m/s² ;; 25 m/s² ;; 0,2 m/s²
> ω²r = 25 · 0,2.
? Công của lực hướng tâm trong chuyển động tròn đều
= bằng 0
- luôn dương ;; luôn âm ;; bằng F·2πr
> Lực vuông góc với vận tốc.
? Với cùng tốc độ góc, vật ở xa trục quay hơn thì gia tốc hướng tâm
= lớn hơn
- nhỏ hơn ;; bằng nhau ;; bằng 0
> a = ω²r.
? Với cùng tốc độ v, khúc cua có bán kính càng nhỏ thì lực hướng tâm cần thiết
= càng lớn
- càng nhỏ ;; không đổi ;; bằng 0
> F = mv²/r.
? Lồng máy giặt khi vắt quay rất nhanh. Nước văng ra khỏi quần áo qua các lỗ vì
= lực bám giữa nước và vải không đủ làm lực hướng tâm
- nước bị lực ma sát đẩy vào tâm ;; trọng lực của nước mất đi ;; nước nhẹ hơn vải
> Nước không đủ lực giữ nên chuyển động theo tiếp tuyến, thoát ra lỗ.
?ds Xét chuyển động tròn đều của một vật.
+ Hợp lực tác dụng lên vật hướng vào tâm. > Là lực hướng tâm.
- Các lực tác dụng lên vật cân bằng nhau. > Hợp lực khác 0.
+ Độ lớn lực hướng tâm không đổi. > m, v, r không đổi.
- Gia tốc hướng tâm là vectơ không đổi. > Hướng luôn thay đổi.
?ds Vật 2 kg chuyển động tròn đều, r = 0,5 m, v = 3 m/s.
+ Gia tốc hướng tâm là 18 m/s². > 9 : 0,5. ~~ 9/.5==18
+ Lực hướng tâm là 36 N. > 2 · 18. ~~ 2*18==36
- Tốc độ góc là 1,5 rad/s. > 3 : 0,5 = 6 rad/s. ~~ 3/.5==1.5
- Nếu giảm bán kính một nửa mà giữ nguyên v thì lực hướng tâm giảm một nửa. > Tăng gấp đôi.
?ds Người đi xe đạp vào cua nghiêng người về phía trong.
+ Lực ma sát nghỉ của mặt đường hướng về phía tâm cong. > Là lực hướng tâm.
+ Trời mưa nên đi chậm khi vào cua. > Ma sát nghỉ cực đại giảm.
- Đi càng nhanh thì càng ít bị trượt. > Lực hướng tâm cần thiết càng lớn.
+ Khi lực ma sát nghỉ cực đại nhỏ hơn mv²/r thì xe bị trượt ra ngoài. > Không đủ lực hướng tâm.
?so Vật 0,4 kg, r = 0,5 m, ω = 10 rad/s. Tính lực hướng tâm. | .4*100*.5 | N
> F = 0,4 · 100 · 0,5 = 20 N.
?so Xe chạy 20 m/s qua khúc cua bán kính 200 m. Tính gia tốc hướng tâm. | 400/200 | m/s²
> a = 400 : 200 = 2 m/s².
?tl Viết các công thức tính độ lớn gia tốc hướng tâm và lực hướng tâm theo v và theo ω, nêu đơn vị.
> $a_{ht} = \dfrac{v^2}{r} = \omega^2 r$ (m/s²); $F_{ht} = m\dfrac{v^2}{r} = m\omega^2 r$ (N), với m (kg), v (m/s), r (m), ω (rad/s).
?tl Kể ba ví dụ chuyển động tròn trong đời sống và chỉ rõ lực đóng vai trò lực hướng tâm.
> Ví dụ: xe vào cua trên đường ngang (ma sát nghỉ); quả tạ xích đang được vận động viên quay (lực căng dây xích); vệ tinh quanh Trái Đất (lực hấp dẫn); quần áo trong lồng máy giặt (phản lực của thành lồng).
# lt | Luyện tập tổng hợp | Trung bình | 40
? Hệ số ma sát nghỉ giữa lốp và đường là 0,5 (coi ma sát nghỉ cực đại bằng μN), g = 10 m/s². Tốc độ lớn nhất để ô tô không trượt khi qua cua ngang bán kính 80 m là
= 20 m/s ~~ sqrt(.5*10*80)
- 40 m/s ;; 28 m/s ;; 400 m/s
> v² = μgr = 400.
? Dây chịu lực căng tối đa 50 N, dài 1 m, buộc vật 0,5 kg quay tròn đều trên mặt bàn nhẵn nằm ngang. Tốc độ lớn nhất của vật là
= 10 m/s ~~ sqrt(50/.5)
- 100 m/s ;; 7,1 m/s ;; 5 m/s
> v² = Tr/m = 100.
? Xe 1 000 kg chạy qua đỉnh cầu vồng lên bán kính cong 50 m với tốc độ 10 m/s, g = 10 m/s². Phản lực của cầu lên xe là
= 8 000 N ~~ 10000-1000*100/50
- 12 000 N ;; 10 000 N ;; 2 000 N
> mg − N = mv²/r; N = 10 000 − 2 000.
? Cũng xe 1 000 kg, tốc độ 10 m/s đó qua điểm thấp nhất của cầu võng xuống bán kính 50 m, phản lực là
= 12 000 N ~~ 10000+2000
- 8 000 N ;; 10 000 N ;; 20 000 N
> N − mg = mv²/r.
? Vệ tinh bay tròn ở gần mặt đất, lực hướng tâm là trọng lực, g = 9,8 m/s², r = 6 400 km. Tốc độ của vệ tinh khoảng
= 7,9 km/s ~~ sqrt(9.8*6.4e6)/1000
- 11,2 km/s ;; 62,7 km/s ;; 0,79 km/s
> v = √(gr) ≈ 7 920 m/s.
? Hai vật A, B cùng khối lượng, cùng tần số quay, r<sub>A</sub> = 2r<sub>B</sub>. Tỉ số lực hướng tâm F<sub>A</sub> : F<sub>B</sub> là
= 2
- 4 ;; 0,5 ;; 1
> F = mω²r, ω như nhau.
? Hai xe cùng khối lượng, cùng tốc độ qua hai khúc cua bán kính r và 2r. Lực hướng tâm ở khúc cua r so với khúc cua 2r
= gấp 2 lần
- bằng một nửa ;; gấp 4 lần ;; bằng nhau
> F = mv²/r.
? Máy li tâm quay 3 000 vòng/phút, mẫu cách trục 10 cm. Gia tốc hướng tâm khoảng
= 9 870 m/s² ~~ (2*pi*50)**2*.1
- 31,4 m/s² ;; 987 m/s² ;; 2 500 m/s²
> ω = 100π rad/s; a = 98 696 · 0,1, gấp khoảng 1 000 lần g.
? Một xô nước quay trong mặt phẳng thẳng đứng bán kính 0,9 m, g = 10 m/s². Tốc độ nhỏ nhất ở điểm cao nhất để nước không đổ ra là
= 3 m/s ~~ sqrt(10*.9)
- 9 m/s ;; 4,2 m/s ;; 1 m/s
> mg = mv²/r, v = √(gr) = 3.
? Đồ thị lực hướng tâm theo bình phương tốc độ v² của vật chuyển động tròn bán kính 0,5 m như hình. Khối lượng của vật là
{{dt([("d","",[(0,0),(20,16)])],"v² (m²/s²)","F (N)",(0,20,5),(0,20,4))}}
= 0,4 kg ~~ 16/20*.5
- 0,8 kg ;; 1,6 kg ;; 0,2 kg
> F/v² = m/r = 16 : 20 = 0,8; m = 0,8 · 0,5.
?ds Con lắc đơn dài 1 m, vật 0,2 kg, tại vị trí thấp nhất có tốc độ 2 m/s, g = 10 m/s².
+ Gia tốc hướng tâm tại đó là 4 m/s². > 4 : 1. ~~ 4/1==4
- Lực căng dây bằng trọng lực 2 N. > Lực căng lớn hơn trọng lực.
+ Lực căng dây là 2,8 N. > T = mg + mv²/l = 2 + 0,8. ~~ gan(2+.2*4,2.8)
- Lực hướng tâm là lực căng dây. > Là hợp lực của lực căng dây và trọng lực.
?ds Con lắc côn: vật 0,1 kg treo bằng dây, quay tròn đều trong mặt phẳng ngang, dây lệch 45° so với phương thẳng đứng, g = 10 m/s².
+ Lực hướng tâm là hợp lực của trọng lực và lực căng. > Hợp lực nằm ngang, hướng vào tâm.
+ Lực hướng tâm có độ lớn 1 N. > F = mg tan 45°. ~~ gan(.1*10*td(45),1)
- Lực căng dây là 1 N. > T = mg/cos 45° ≈ 1,41 N. ~~ gan(1/cd(45),1)
+ Nếu quay nhanh hơn thì góc lệch tăng. > tan α = ω²r/g tăng.
?so Xe 1 500 kg qua cua bán kính 75 m với tốc độ 54 km/h. Tính lực hướng tâm. | 1500*225/75 | N
> v = 15 m/s; F = 1 500 · 225 : 75 = 4 500 N.
?so Vật 0,25 kg quay tròn đều bán kính 0,8 m, lực hướng tâm 5 N. Tính tốc độ của vật. | sqrt(5*.8/.25) | m/s
> v² = 5 · 0,8 : 0,25 = 16; v = 4 m/s.
?so Phi công chịu được gia tốc hướng tâm tối đa 80 m/s². Máy bay lượn vòng với tốc độ 200 m/s. Tính bán kính lượn nhỏ nhất. | 40000/80 | m
> r = 40 000 : 80 = 500 m.
?so Gia tốc hướng tâm của vật là 18 m/s², bán kính 2 m. Tính tốc độ góc. | 3 | rad/s
> ω² = 18 : 2 = 9; ω = 3 rad/s.
?tl Người ngồi trên đu quay thẳng đứng bán kính 8 m, quay đều với tốc độ 4 m/s, khối lượng 50 kg, g = 10 m/s². Tính lực của ghế lên người ở điểm cao nhất và thấp nhất. Nhận xét cảm giác của người.
> F<sub>ht</sub> = 50 · 16 : 8 = 100 N.<br>Cao nhất: N = mg − F<sub>ht</sub> = 400 N; thấp nhất: N = mg + F<sub>ht</sub> = 600 N.<br>Ở trên cao người cảm thấy nhẹ hơn, ở dưới thấp cảm thấy nặng hơn bình thường. ~~ 50*16/8==100
?tl Tính gia tốc hướng tâm của Mặt Trăng trên quỹ đạo quanh Trái Đất (T = 27,3 ngày, r = 384 000 km) và so sánh với g trên mặt đất.
> ω = 2π/(27,3 · 86 400) ≈ 2,66 · 10⁻⁶ rad/s; a = ω²r ≈ 2,7 · 10⁻³ m/s², nhỏ hơn g khoảng 3 600 lần, vì Mặt Trăng ở xa tâm Trái Đất gấp khoảng 60 lần bán kính Trái Đất và lực hấp dẫn giảm theo bình phương khoảng cách. ~~ gan((2*pi/(27.3*86400))**2*3.84e8,2.72e-3)
# nc | Bài tập vận dụng | Nâng cao | 35
? Mặt đường ở khúc cua bán kính 100 m nghiêng góc α để xe chạy 15 m/s không cần lực ma sát ngang, g = 10 m/s². tan α bằng
= 0,225 ~~ 225/1000
- 0,15 ;; 1,5 ;; 0,45
> tan α = v²/(gr).
? Vật nhỏ đặt trên đĩa quay cách trục 20 cm, hệ số ma sát nghỉ 0,32 (coi ma sát nghỉ cực đại bằng μN), g = 10 m/s². Vật bắt đầu trượt khi tốc độ góc vượt quá
= 4 rad/s ~~ sqrt(.32*10/.2)
- 16 rad/s ;; 0,8 rad/s ;; 1,6 rad/s
> μg = ω²r; ω² = 16.
? Trò chơi "thùng quay": người dựa lưng vào thành thùng bán kính 4 m, hệ số ma sát 0,4, g = 10 m/s². Tốc độ góc nhỏ nhất để người không tụt khi sàn hạ xuống là
= 2,5 rad/s ~~ sqrt(10/(.4*4))
- 6,25 rad/s ;; 1,6 rad/s ;; 1 rad/s
> μN = mg, N = mω²r nên ω² = g/(μr) = 6,25.
? Ô tô qua đỉnh cầu vồng bán kính 90 m. Xe bắt đầu rời mặt cầu khi tốc độ đạt (g = 10 m/s²)
= 30 m/s ~~ sqrt(900)
- 9 m/s ;; 90 m/s ;; 15 m/s
> N = 0 khi mg = mv²/r.
?ds Viên bi 50 g buộc dây dài 40 cm quay trong mặt phẳng thẳng đứng, tốc độ ở điểm cao nhất 3 m/s, g = 10 m/s², bỏ qua lực cản.
+ Lực căng ở điểm cao nhất là 0,625 N. > mv²/r − mg = 1,125 − 0,5. ~~ gan(.05*9/.4-.5,.625)
+ Tốc độ ở điểm thấp nhất là 5 m/s. > v² = 9 + 4 · 10 · 0,4 = 25. ~~ gan(sqrt(9+4*10*.4),5)
- Lực căng ở điểm thấp nhất là 3,125 N. > 3,125 + 0,5 = 3,625 N. ~~ gan(.05*25/.4+.5,3.125)
+ Chuyển động này không phải tròn đều. > Tốc độ thay đổi.
?so Trạm vũ trụ hình vành khuyên bán kính 40 m quay để tạo "trọng lực nhân tạo" 10 m/s² ở vành. Tính tốc độ góc. | sqrt(10/40) | rad/s
> ω² = 10 : 40 = 0,25; ω = 0,5 rad/s.
?so Tàu lượn vào vòng tròn bán kính 9 m, tốc độ ở đỉnh vòng 12 m/s, g = 10 m/s². Phản lực của ray lên người 50 kg ở đỉnh là bao nhiêu N? | 50*144/9-500 | N
> N + mg = mv²/r; N = 800 − 500 = 300 N.
?tl Một bạn nói: "Khi xe rẽ, có lực li tâm đẩy em ra phía ngoài." Đứng trong hệ quy chiếu gắn với mặt đường, hãy giải thích hiện tượng em nghiêng ra ngoài.
> Theo định luật 1 Newton, cơ thể có xu hướng giữ nguyên vận tốc, tức đi thẳng theo tiếp tuyến. Xe rẽ vào trong, ghế và dây an toàn tác dụng lên phần dưới cơ thể lực hướng vào tâm, còn phần trên theo quán tính tiếp tục đi thẳng nên so với xe thì bị nghiêng ra ngoài. Trong hệ quy chiếu mặt đường không có lực nào đẩy người ra ngoài.
?tl Đề xuất các biện pháp để xe qua một khúc cua nguy hiểm an toàn hơn, dựa vào công thức $F_{ht} = m\dfrac{v^2}{r}$.
> Giảm lực cần thiết: hạn chế tốc độ (biển báo, gờ giảm tốc), mở rộng bán kính cong, không chở quá tải làm trọng tâm cao.<br>Tăng lực hướng tâm có thể có: làm mặt đường nghiêng về phía tâm, tăng độ nhám mặt đường, thoát nước tốt, thay lốp đã mòn.
""")
