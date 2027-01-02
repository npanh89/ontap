from ly10 import bai
B = bai(3, "Thực hành tính sai số trong phép đo. Ghi kết quả đo", "📏", """
📏 | Phép đo | Trực tiếp và gián tiếp
🎯 | Sai số hệ thống, sai số ngẫu nhiên | Nguyên nhân và cách hạn chế
🧮 | Cách tính sai số | Giá trị trung bình, sai số tuyệt đối, sai số tỉ đối
✍️ | Ghi kết quả đo | A = Ā ± ΔA
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Phép đo trực tiếp và gián tiếp
% Trực tiếp | Gián tiếp
* Đo chiều dài bàn bằng thước :: Trực tiếp
* Đo thời gian bằng đồng hồ bấm giờ :: Trực tiếp
* Tính tốc độ từ quãng đường và thời gian đã đo :: Gián tiếp
* Cân khối lượng vật bằng cân điện tử :: Trực tiếp
* Tính khối lượng riêng từ khối lượng và thể tích :: Gián tiếp
@ Hoạt động 2. Hai loại sai số
% Sai số hệ thống | Sai số ngẫu nhiên
* Cân chưa chỉnh về 0 trước khi đo :: Sai số hệ thống
* Bấm đồng hồ lúc sớm, lúc muộn :: Sai số ngẫu nhiên
* Thước bị mòn một đầu :: Sai số hệ thống
* Gió thổi nhẹ lúc có lúc không khi đo thời gian rơi :: Sai số ngẫu nhiên
* Giới hạn độ chia nhỏ nhất của thước (sai số dụng cụ) :: Sai số hệ thống
! sai số ngẫu nhiên giảm được bằng cách đo nhiều lần rồi lấy trung bình; sai số hệ thống giảm bằng cách hiệu chỉnh, chọn dụng cụ tốt hơn.
@ Hoạt động 3. Các bước tính sai số của phép đo trực tiếp
Đo đại lượng A được n lần: A₁, A₂, …, Aₙ.
: a) Giá trị trung bình: $\overline A =$ [[(A₁ + A₂ + … + Aₙ)/n|A₁ + A₂ + … + Aₙ|(A₁ + Aₙ)/2]].
: b) Sai số tuyệt đối mỗi lần đo: $\Delta A_i =$ [[|Ā − Aᵢ| |Ā + Aᵢ|Ā·Aᵢ]].
: c) Sai số ngẫu nhiên $\overline{\Delta A}$ là [[trung bình cộng|tổng|giá trị lớn nhất]] của các sai số tuyệt đối mỗi lần đo.
: d) Sai số dụng cụ thường lấy bằng [[một nửa độ chia nhỏ nhất|hai lần độ chia nhỏ nhất|giới hạn đo]].
: e) Sai số tuyệt đối của phép đo bằng [[tổng|hiệu|tích]] sai số ngẫu nhiên và sai số dụng cụ.
: g) Sai số tỉ đối: $\delta A = \dfrac{\Delta A}{\overline A} \cdot 100\%$. Sai số tỉ đối càng nhỏ thì phép đo càng [[chính xác|kém chính xác]].
@ Hoạt động 4. Sai số của phép đo gián tiếp
: a) Sai số tuyệt đối của một tổng hay hiệu bằng [[tổng|hiệu|tích]] các sai số tuyệt đối.
: b) Sai số tỉ đối của một tích hay thương bằng [[tổng|hiệu|tích]] các sai số tỉ đối.
: c) Nếu $v = \dfrac{s}{t}$ thì δv = [[δs + δt|δs − δt|δs·δt]]. Nếu $S = \pi r^2$ thì δS = [[2δr|δr|δr²]] (bỏ qua sai số của π).
@@ II. Luyện tập
@ Hoạt động 5. Xử lí bảng số liệu
Đo thời gian rơi của một vật bằng đồng hồ có độ chia nhỏ nhất 0,01 s. {{bang("Lần đo|1|2|3|4|5;;t (s)|0,64|0,66|0,65|0,63|0,67")}}
: a) Giá trị trung bình là [[0,65 s|0,64 s|3,25 s]]. ~~ gan(sum([.64,.66,.65,.63,.67])/5,.65)
: b) Sai số tuyệt đối của lần đo 4 là [[0,02 s|0,01 s|0 s]].
: c) Sai số ngẫu nhiên (trung bình) là [[0,012 s|0,06 s|0,02 s]]. ~~ gan((.01+.01+0+.02+.02)/5,.012)
: d) Sai số dụng cụ lấy bằng nửa độ chia nhỏ nhất là [[0,005 s|0,01 s|0,05 s]].
: e) Sai số tuyệt đối của phép đo là [[0,017 s|0,007 s|0,012 s]], làm tròn 0,02 s. ~~ gan(.012+.005,.017)
: g) Kết quả: t = [[0,65 ± 0,02 (s)|0,650 ± 0,2 (s)|0,65 ± 0,2 (s)]].
@w Bài 1. Trình bày lời giải
Một vật chuyển động quãng đường $s = 1,20 \pm 0,01$ m trong thời gian $t = 2,0 \pm 0,1$ s. Tính tốc độ trung bình và viết kết quả.
> $\overline v = 1,20 : 2,0 = 0,60$ m/s.<br>δs = 0,01 : 1,20 ≈ 0,83%; δt = 0,1 : 2,0 = 5%; δv ≈ 5,83%.<br>Δv = 0,60 · 5,83% ≈ 0,035 m/s, làm tròn 0,04 m/s. Kết quả: $v = 0,60 \pm 0,04$ m/s. ~~ gan(.6*(.01/1.2+.05),.035)
@@ III. Vận dụng
@w Bài 2. Đo bề dày tờ giấy
Chỉ có một cây thước kẻ độ chia nhỏ nhất 1 mm, làm thế nào đo được bề dày một tờ giấy trong quyển vở?
> Ép chặt toàn bộ phần ruột quyển vở (ví dụ 100 tờ), đo bề dày D của cả xấp rồi chia cho số tờ. Ví dụ D = 9 mm, 100 tờ thì mỗi tờ dày khoảng 0,09 mm. Sai số 0,5 mm của thước cũng được chia cho 100 nên sai số của bề dày một tờ chỉ khoảng 0,005 mm.
""".replace("[[|Ā − Aᵢ| |Ā + Aᵢ|Ā·Aᵢ]]", "[[độ lớn của Ā − Aᵢ|Ā + Aᵢ|Ā·Aᵢ]]"), r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Phép đo nào là phép đo gián tiếp?
= Xác định khối lượng riêng của vật từ khối lượng và thể tích
- Đo nhiệt độ bằng nhiệt kế ;; Đo chiều dài bằng thước ;; Cân khối lượng bằng cân
> Dùng công thức ρ = m/V.
? Nguyên nhân gây sai số hệ thống là
= dụng cụ chưa hiệu chỉnh đúng vạch 0
- phản xạ bấm đồng hồ không đều ;; gió thổi bất chợt ;; người đọc lúc nhìn lệch trái, lúc lệch phải
> Làm kết quả lệch theo một chiều nhất định.
? Để giảm sai số ngẫu nhiên cần
= đo nhiều lần rồi lấy giá trị trung bình
- chỉ đo một lần thật nhanh ;; thay đổi đơn vị đo ;; bỏ bớt chữ số
> Các sai lệch hai phía bù trừ nhau.
? Sai số dụng cụ thường lấy bằng
= một nửa độ chia nhỏ nhất
- giới hạn đo ;; hai lần độ chia nhỏ nhất ;; giá trị trung bình
> Hoặc theo ghi chú của nhà sản xuất.
? Thước có độ chia nhỏ nhất 1 mm. Sai số dụng cụ (lấy nửa độ chia) là
= 0,5 mm ~~ 1/2
- 1 mm ;; 2 mm ;; 0,1 mm
> 1 : 2.
? Sai số tỉ đối được tính bằng
= $\dfrac{\Delta A}{\overline A} \cdot 100\%$
- $\dfrac{\overline A}{\Delta A} \cdot 100\%$ ;; $\overline A - \Delta A$ ;; $\overline A \cdot \Delta A$
> Cho biết mức độ chính xác của phép đo.
? Cách viết kết quả đo đúng là
= $A = \overline A \pm \Delta A$
- $A = \overline A \cdot \Delta A$ ;; $A = \overline A + \Delta A$ ;; $A = \Delta A \pm \overline A$
> Giá trị thật nằm trong khoảng từ Ā − ΔA đến Ā + ΔA.
? Kết quả $l = 25,0 \pm 0,5$ cm có sai số tỉ đối
= 2% ~~ .5/25*100
- 0,5% ;; 5% ;; 50%
> 0,5 : 25,0.
? Ba lần đo được 4,1 s; 4,3 s; 4,2 s. Giá trị trung bình là
= 4,2 s ~~ (4.1+4.3+4.2)/3
- 4,1 s ;; 4,3 s ;; 12,6 s
> 12,6 : 3.
? Với công thức $v = \dfrac{s}{t}$, sai số tỉ đối của v là
= δs + δt
- δs − δt ;; δs·δt ;; δs/δt
> Thương thì cộng sai số tỉ đối.
? Nếu F = x + y − z thì sai số tuyệt đối của F là
= Δx + Δy + Δz
- Δx + Δy − Δz ;; Δx·Δy·Δz ;; δx + δy + δz
> Luôn cộng, kể cả với phép trừ.
? Số chữ số có nghĩa của 0,0250 là
= 3
- 5 ;; 4 ;; 2
> Các chữ số 2, 5, 0 (chữ số 0 ở cuối có nghĩa, các số 0 ở đầu không tính).
? Phép đo nào chính xác hơn?
= Phép đo có sai số tỉ đối nhỏ hơn
- Phép đo có sai số tuyệt đối nhỏ hơn ;; Phép đo có giá trị trung bình lớn hơn ;; Phép đo dùng đơn vị nhỏ hơn
> Sai số tuyệt đối chưa phản ánh được độ lớn của đại lượng đo.
? Đặt mắt nhìn xiên khi đọc thước gây ra
= sai số khi đọc kết quả
- sai số của thước ;; không có sai số ;; thay đổi chiều dài vật
> Cần nhìn vuông góc với mặt thước.
? Khoảng giá trị ứng với kết quả $t = 2,50 \pm 0,05$ s là
= từ 2,45 s đến 2,55 s
- từ 2,50 s đến 2,55 s ;; từ 2,00 s đến 3,00 s ;; đúng bằng 2,50 s
> 2,50 − 0,05 và 2,50 + 0,05.
?ds Xét sai số.
+ Không có phép đo nào hoàn toàn chính xác. > Luôn có sai số.
- Đo càng nhiều lần thì sai số hệ thống càng giảm. > Chỉ giảm sai số ngẫu nhiên.
+ Sai số tỉ đối không có đơn vị. > Là tỉ số.
- Sai số tuyệt đối không có đơn vị. > Cùng đơn vị với đại lượng đo.
?ds Đo chiều dài bút được $l = 14,2 \pm 0,1$ cm, đo chiều dài lớp học được $L = 820 \pm 2$ cm.
+ Sai số tỉ đối của phép đo bút khoảng 0,7%. > 0,1 : 14,2. ~~ gan(.1/14.2*100,.704)
+ Sai số tỉ đối của phép đo lớp học khoảng 0,24%. > 2 : 820. ~~ gan(2/820*100,.244)
- Phép đo bút chính xác hơn vì sai số tuyệt đối nhỏ hơn. > So sánh sai số tỉ đối: phép đo lớp học chính xác hơn.
+ Chiều dài thật của bút nằm trong khoảng 14,1 cm đến 14,3 cm. > 14,2 ± 0,1.
?ds Dùng đồng hồ bấm giây đo thời gian chạy 100 m.
+ Phản xạ người bấm gây sai số ngẫu nhiên. > Lúc sớm, lúc muộn.
+ Nhiều người cùng bấm rồi lấy trung bình sẽ tốt hơn. > Giảm sai số ngẫu nhiên.
- Đồng hồ có độ chia 0,01 s thì sai số phép đo chắc chắn là 0,005 s. > Còn phải cộng sai số do phản xạ (khoảng 0,1–0,2 s).
+ Tốc độ tính từ thời gian và quãng đường là phép đo gián tiếp. > v = s/t.
?so Đo đường kính viên bi 4 lần: 8,1; 8,3; 8,2; 8,2 (mm). Tính giá trị trung bình. | 8.2 | mm
> 32,8 : 4 = 8,2 mm. ~~ gan((8.1+8.3+8.2+8.2)/4,8.2)
?so Kết quả đo $m = 250 \pm 5$ g. Tính sai số tỉ đối theo %. | 5/250*100 | %
> 5 : 250 = 2%.
?tl Phân biệt sai số hệ thống và sai số ngẫu nhiên, nêu cách khắc phục từng loại.
> Sai số hệ thống: có tính quy luật, lệch một chiều, do dụng cụ hoặc phương pháp; khắc phục bằng hiệu chỉnh dụng cụ, chọn dụng cụ có độ chính xác cao hơn.<br>Sai số ngẫu nhiên: không có nguyên nhân rõ ràng, lúc lớn lúc nhỏ, do thao tác, điều kiện bên ngoài; khắc phục bằng đo nhiều lần và lấy trung bình.
?tl Nêu các bước tính sai số và ghi kết quả của phép đo trực tiếp.
> 1. Tính giá trị trung bình Ā. 2. Tính sai số tuyệt đối từng lần đo ΔAᵢ = |Ā − Aᵢ|. 3. Tính trung bình các ΔAᵢ được sai số ngẫu nhiên. 4. Cộng sai số dụng cụ được ΔA. 5. Tính sai số tỉ đối nếu cần. 6. Ghi A = Ā ± ΔA, làm tròn Ā và ΔA đến cùng hàng thập phân.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đo quãng đường $s = 0,800 \pm 0,004$ m, thời gian $t = 0,400 \pm 0,006$ s. Sai số tỉ đối của tốc độ là
= 2% ~~ (.004/.8+.006/.4)*100
- 1% ;; 1,5% ;; 0,5%
> 0,5% + 1,5%.
? Với số liệu $s = 0,800 \pm 0,004$ m và $t = 0,400 \pm 0,006$ s, kết quả tốc độ viết đúng là
= $v = 2,00 \pm 0,04$ m/s ~~ .8/.4
- $v = 2,00 \pm 0,02$ m/s ;; $v = 2 \pm 2\%$ s/m ;; $v = 0,32 \pm 0,04$ m/s
> Δv = 2,00 · 2% = 0,04. ~~ gan(2*.02,.04)
? Cạnh hình lập phương có sai số tỉ đối 1%. Sai số tỉ đối của thể tích là
= 3%
- 1% ;; 9% ;; 0,33%
> V = a³ nên δV = 3δa.
? Chu vi sân hình chữ nhật: dài $a = 20,0 \pm 0,1$ m, rộng $b = 10,0 \pm 0,1$ m. Kết quả đo chu vi là
= $60,0 \pm 0,4$ m ~~ 60
- $60,0 \pm 0,2$ m ;; $60,0 \pm 0,1$ m ;; $30,0 \pm 0,2$ m
> C = 2(a + b); ΔC = 2(0,1 + 0,1).
? Kết quả tính $\overline A = 9,7832$, $\Delta A = 0,0461$. Khi lấy ΔA một chữ số có nghĩa, cách viết phù hợp là
= 9,78 ± 0,05
- 9,7832 ± 0,05 ;; 9,8 ± 0,05 ;; 9,783 ± 0,046
> Ā và ΔA làm tròn đến cùng hàng phần trăm.
? Người ta đo thời gian 20 dao động được $36,0 \pm 0,2$ s. Chu kì một dao động là
= $1,80 \pm 0,01$ s ~~ 36/20
- $1,80 \pm 0,2$ s ;; $1,8 \pm 0,1$ s ;; $0,56 \pm 0,01$ s
> Chia cả giá trị và sai số cho 20, nhờ đó giảm sai số.
? Số đo nào được ghi đúng khi dùng thước có độ chia nhỏ nhất 1 mm?
= 15,3 cm
- 15 cm ;; 15,327 cm ;; 0,2 m
> Đọc được đến hàng mm.
? Đo khối lượng $m = 54,0 \pm 0,2$ g, thể tích $V = 20,0 \pm 0,5$ cm³. Sai số tỉ đối của khối lượng riêng khoảng
= 2,9% ~~ (.2/54+.5/20)*100
- 2,5% ;; 0,37% ;; 0,7%
> 0,37% + 2,5%.
? Trong phép đo khối lượng riêng ở câu trên ($m = 54,0 \pm 0,2$ g, $V = 20,0 \pm 0,5$ cm³), muốn kết quả chính xác hơn nên ưu tiên
= cải thiện phép đo thể tích
- cải thiện phép đo khối lượng ;; đổi đơn vị sang kg/m³ ;; giảm khối lượng mẫu
> Sai số tỉ đối của V lớn hơn nhiều.
? Giá trị thật của g là 9,79 m/s². Nhóm A đo $9,8 \pm 0,1$, nhóm B đo $9,60 \pm 0,05$ (m/s²). Nhận xét đúng là
= kết quả của nhóm A phù hợp, nhóm B có thể mắc sai số hệ thống
- nhóm B tốt hơn vì sai số nhỏ hơn ;; cả hai đều không phù hợp ;; không thể so sánh được
> 9,79 nằm trong 9,7–9,9 nhưng ngoài 9,55–9,65.
?ds Đo chiều dài một cạnh bàn bằng thước có độ chia nhỏ nhất 1 mm, được: 120,1; 120,3; 120,2; 120,2; 120,2 (cm).
+ Giá trị trung bình là 120,2 cm. > 601 : 5. ~~ gan(601/5,120.2,.00001)
+ Sai số ngẫu nhiên là 0,04 cm. > (0,1 + 0,1 + 0 + 0 + 0) : 5. ~~ gan(.2/5,.04)
- Sai số dụng cụ (nửa độ chia) là 0,5 cm. > 0,5 mm = 0,05 cm.
+ Kết quả có thể ghi $120,2 \pm 0,1$ cm. > 0,04 + 0,05 = 0,09 ≈ 0,1.
?ds Đo g bằng công thức $g = \dfrac{2s}{t^2}$ với $s = 0,800 \pm 0,002$ m, $t = 0,404 \pm 0,004$ s.
+ Giá trị trung bình g khoảng 9,80 m/s². > 1,6 : 0,1632. ~~ gan(1.6/.404**2,9.80,.001)
- Sai số tỉ đối của g bằng δs + δt. > δg = δs + 2δt.
+ Sai số tỉ đối của g khoảng 2,2%. > 0,25% + 2 · 0,99%. ~~ gan((.002/.8+2*.004/.404)*100,2.23)
+ Kết quả có thể viết $g = 9,8 \pm 0,2$ m/s². > 9,80 · 2,2% ≈ 0,2. ~~ gan(9.8*.0223,.2185)
?so Đo $x = 12,0 \pm 0,3$ cm. Tính sai số tỉ đối theo %. | .3/12*100 | %
> 0,3 : 12,0 = 2,5%.
?so Cho δs = 1,2% và δt = 2,3%. Tính sai số tỉ đối của gia tốc a = 2s/t² theo %. | 1.2+4.6 | %
> 1,2 + 2 · 2,3 = 5,8%.
?so Đo lực F có giá trị trung bình 4,0 N, sai số tỉ đối 2,5%. Tính sai số tuyệt đối. | 4*.025 | N
> 4,0 · 0,025 = 0,1 N.
?so Xấp giấy 200 tờ dày 18 mm. Bề dày một tờ là bao nhiêu mm? | 18/200 | mm
> 18 : 200 = 0,09 mm.
?tl Đo thời gian xe đi quãng đường 0,5 m được: 0,252; 0,248; 0,250; 0,251; 0,249 (s), sai số dụng cụ 0,001 s. Biết $s = 0,500 \pm 0,001$ m. Tính và viết kết quả tốc độ.
> t̄ = 0,250 s; sai số ngẫu nhiên (0,002 + 0,002 + 0 + 0,001 + 0,001) : 5 = 0,0012 s; Δt = 0,0022 s ≈ 0,002 s.<br>v̄ = 2,00 m/s; δv = 0,2% + 0,0022 : 0,250 ≈ 1,1%; Δv ≈ 0,02 m/s.<br>$v = 2,00 \pm 0,02$ m/s. ~~ gan(2*(.002+.0022/.25),.0216)
?tl Một bạn ghi kết quả: "l = 15,2345 ± 0,1 cm". Chỉ ra chỗ chưa hợp lí và sửa lại.
> Sai số ở hàng phần mười nên các chữ số sau đó của giá trị trung bình không có ý nghĩa. Sửa: $l = 15,2 \pm 0,1$ cm.
# nc | Bài tập vận dụng | Nâng cao | 35
? Diện tích hình tròn tính từ đường kính $d = 20,0 \pm 0,2$ mm. Sai số tỉ đối của diện tích (bỏ qua sai số của π) là
= 2% ~~ 2*.2/20*100
- 1% ;; 4% ;; 0,5%
> S = πd²/4 nên δS = 2δd = 2 · 1%.
? Hiệu hai khoảng thời gian $t_1 = 5,0 \pm 0,1$ s và $t_2 = 4,6 \pm 0,1$ s có sai số tỉ đối là
= 50% ~~ .2/.4*100
- 2% ;; 4,2% ;; 25%
> Hiệu 0,4 s, sai số 0,2 s: trừ hai số gần bằng nhau cho kết quả rất kém chính xác.
? Đo bề dày tờ giấy bằng cách đo xấp 50 tờ được $5,0 \pm 0,5$ mm. Kết quả bề dày một tờ là
= $0,10 \pm 0,01$ mm ~~ 5/50
- $0,10 \pm 0,5$ mm ;; $0,1 \pm 0,1$ mm ;; $0,50 \pm 0,01$ mm
> Chia cả hai cho 50.
? Muốn sai số tỉ đối của chu kì con lắc nhỏ hơn 0,5% với sai số bấm giờ 0,2 s, chu kì khoảng 2 s thì cần đo ít nhất
= 20 dao động ~~ .2/.005/2
- 5 dao động ;; 10 dao động ;; 40 dao động
> Thời gian tổng ≥ 0,2 : 0,005 = 40 s.
?ds Xác định khối lượng riêng hình trụ: $\rho = \dfrac{4m}{\pi d^2 h}$, δm = 0,5%; δd = 1%; δh = 0,8% (bỏ qua sai số của π).
+ δρ = δm + 2δd + δh. > Lũy thừa nhân hệ số 2.
+ δρ = 3,3%. > 0,5 + 2 + 0,8. ~~ gan(.5+2+.8,3.3)
- Đại lượng đóng góp sai số lớn nhất là h. > 2δd = 2% lớn nhất.
+ Nếu giảm δd còn 0,5% thì δρ còn 2,3%. > 0,5 + 1 + 0,8. ~~ gan(.5+1+.8,2.3)
?so Đo hai cạnh hình chữ nhật $a = 10,0 \pm 0,1$ cm, $b = 5,0 \pm 0,1$ cm. Tính sai số tuyệt đối của diện tích. | 50*.03 | cm²
> δS = 1% + 2% = 3%; ΔS = 50 · 3% = 1,5 cm².
?so Đồng hồ chạy nhanh đều 3 s mỗi phút. Khi đồng hồ này chỉ 10,5 phút đã trôi qua thì thời gian thực là bao nhiêu phút? | 10.5*60/63 | phút
> Mỗi 60 s thực, đồng hồ chỉ 63 s; t = 10,5 · 60 : 63 = 10 phút. Đây là sai số hệ thống, có thể hiệu chỉnh.
?tl Thiết kế phép đo đường kính sợi dây đồng mảnh chỉ bằng bút chì và thước độ chia 1 mm. Ước lượng sai số.
> Quấn sát nhau N vòng dây (ví dụ 50 vòng) quanh bút chì, đo bề rộng L của cuộn; d = L/N. Với L = 20 mm, sai số dụng cụ 0,5 mm: d = 0,40 mm, Δd = 0,5 : 50 = 0,01 mm, sai số tỉ đối 2,5%. Quấn càng nhiều vòng, càng khít thì sai số càng nhỏ. ~~ gan(.5/20*100,2.5)
?tl Hai nhóm đo cùng một vật: nhóm 1 được $9,9 \pm 0,2$; nhóm 2 được $10,2 \pm 0,2$ (cùng đơn vị). Hai kết quả có mâu thuẫn không? Vì sao?
> Khoảng của nhóm 1 là 9,7–10,1; nhóm 2 là 10,0–10,4. Hai khoảng có phần chung 10,0–10,1 nên hai kết quả không mâu thuẫn trong phạm vi sai số. Muốn phân biệt rõ cần phép đo chính xác hơn.
""")
