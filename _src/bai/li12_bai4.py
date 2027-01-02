from li12 import bai
B = bai(4, "Nhiệt dung riêng", "♨️", """
🧮 | Hệ thức Q = mcΔT | Nhiệt lượng trong quá trình truyền nhiệt
💧 | Nhiệt dung riêng | Ý nghĩa, đơn vị J/(kg·K)
⚖️ | Cân bằng nhiệt | Q tỏa = Q thu
🔬 | Thực hành | Đo nhiệt dung riêng của nước
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nhiệt lượng phụ thuộc vào gì?
: a) Đun 1 kg nước và 2 kg nước cùng tăng 10 °C: nhiệt lượng cần cho 2 kg nước [[gấp đôi|bằng|bằng một nửa]] so với 1 kg nước. Vậy Q tỉ lệ thuận với [[khối lượng|màu sắc|áp suất]].
: b) Đun 1 kg nước tăng 10 °C và tăng 30 °C: nhiệt lượng gấp [[3|10|30]] lần. Vậy Q tỉ lệ thuận với [[độ tăng nhiệt độ|nhiệt độ ban đầu]].
: c) Đun 1 kg nước và 1 kg dầu cùng tăng 10 °C cần nhiệt lượng [[khác nhau|bằng nhau]]. Vậy Q còn phụ thuộc [[chất cấu tạo nên vật|hình dạng vật]].
@ Hoạt động 2. Nhiệt dung riêng
: a) Hệ thức: Q = [[mcΔT|mc/ΔT|mΔT/c]], trong đó c là [[nhiệt dung riêng|nhiệt độ|nhiệt nóng chảy riêng]] của chất.
: b) Nhiệt dung riêng của một chất là nhiệt lượng cần truyền cho [[1 kg|1 g|1 m³]] chất đó để nhiệt độ của nó tăng thêm [[1 K|100 K|273 K]]. Đơn vị: [[J/(kg·K)|J/kg|J·kg/K]].
: c) Nhiệt dung riêng của nước là 4200 J/(kg·K) nghĩa là muốn làm 1 kg nước nóng thêm 1 K cần [[4200 J|42 J|420 J]].
: d) Vật tỏa nhiệt (nguội đi) thì ΔT [[âm|dương]], Q [[âm|dương]].
@ Hoạt động 3. Cân bằng nhiệt
{{do_thi2([(DO, "", [(0, 80), (2, 55), (4, 44), (6, 40), (10, 40)]), (XA, "", [(0, 20), (2, 32), (4, 38), (6, 40), (10, 40)])], "thời gian (phút)", "t (°C)", (0, 10, 2), (0, 100, 20))}}
: a) Đồ thị cho biết nhiệt độ của vật nóng (đường trên) và vật lạnh (đường dưới) khi tiếp xúc nhau. Nhiệt độ cân bằng là [[40 °C|80 °C|20 °C|50 °C]].
: b) Nếu không mất nhiệt ra môi trường: nhiệt lượng vật nóng tỏa ra [[bằng|lớn hơn|nhỏ hơn]] nhiệt lượng vật lạnh thu vào.
: c) Vật nóng giảm [[40|20|60]] °C, vật lạnh tăng [[20|40|60]] °C. Vậy tích m·c của vật lạnh gấp [[2|4|0,5]] lần của vật nóng. ## 40/20==2
@ Hoạt động 4. Thực hành đo nhiệt dung riêng của nước
{{khoi("Biến áp nguồn", "Oát kế", "Nhiệt lượng kế (nước + dây đun)", "Nhiệt kế")}}
: a) Nhiệt lượng nước nhận được trong thời gian τ xấp xỉ [[Pτ|P/τ|U/I]], với P là công suất đo bằng [[oát kế|vôn kế|nhiệt kế]].
: b) Nhiệt dung riêng của nước: c = [[Pτ/(mΔT)|mΔT/(Pτ)|Pm/(τΔT)]].
: c) Cần khuấy nước liên tục để [[nhiệt độ nước đồng đều|nước sôi nhanh|nước bay hơi]].
: d) Kết quả thường [[lớn hơn|nhỏ hơn]] giá trị thật vì một phần nhiệt làm nóng bình và truyền ra môi trường.
! nước có nhiệt dung riêng lớn nên nóng lên chậm, nguội đi chậm; vì thế nước được dùng để làm mát động cơ và giữ ấm.
@@ II. Vận dụng
@w Hoạt động 5. Xử lí số liệu
Dùng dây đun công suất 16 W đun 0,15 kg nước trong 400 s thì nhiệt độ nước tăng từ 25,0 °C lên 35,0 °C. Tính nhiệt dung riêng của nước từ thí nghiệm này và so sánh với 4200 J/(kg·K).
> Q = 16 · 400 = 6400 J. c = 6400 : (0,15 · 10) ≈ 4267 J/(kg·K), lớn hơn 4200 khoảng 1,6%. Sai lệch do nhiệt làm nóng bình, dây đun và truyền ra ngoài, và do sai số dụng cụ.
@w Hoạt động 6. Gió biển
Vì sao ban ngày ở ven biển thường có gió thổi từ biển vào đất liền, ban đêm thì ngược lại?
> Nhiệt dung riêng của nước lớn hơn nhiều so với đất, cát. Ban ngày, đất nóng nhanh hơn, không khí trên đất liền nóng, bay lên, không khí mát từ biển thổi vào. Ban đêm, đất nguội nhanh hơn, không khí trên mặt biển ấm hơn bay lên, không khí từ đất liền thổi ra biển.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Nhiệt lượng cần cung cấp để vật khối lượng m, nhiệt dung riêng c tăng nhiệt độ thêm ΔT là
= $Q=mc\Delta T$.
- $Q=\dfrac{mc}{\Delta T}$.
- $Q=mc$.
- $Q=\dfrac{m\Delta T}{c}$.
> Q tỉ lệ thuận với cả m, c và ΔT.
? Đơn vị của nhiệt dung riêng là
= J/(kg·K).
- J/kg.
- J/K.
- J·kg/K.
> Suy ra từ c = Q/(mΔT).
? Nhiệt dung riêng của đồng là 380 J/(kg·K) cho biết
= để 1 kg đồng nóng thêm 1 K cần nhiệt lượng 380 J.
- để 1 kg đồng nóng chảy cần nhiệt lượng 380 J.
- để đồng nóng chảy cần nhiệt độ 380 K.
- 1 kg đồng chứa nhiệt lượng 380 J.
> Theo định nghĩa nhiệt dung riêng.
? Cùng khối lượng, cùng nhận nhiệt lượng như nhau, chất có nhiệt dung riêng lớn hơn thì
= nhiệt độ tăng ít hơn.
- nhiệt độ tăng nhiều hơn.
- nhiệt độ tăng như nhau.
- nhiệt độ giảm.
> ΔT = Q/(mc) tỉ lệ nghịch với c.
? Nhiệt lượng cần để đun 2 kg nước từ 20 °C đến 100 °C, với c = 4200 J/(kg·K), là
= 672 kJ. ## 2*4200*80/1000
- 840 kJ.
- 336 kJ.
- 67,2 kJ.
> Q = 2 · 4200 · 80 = 672 000 J.
? Nhiệt dung riêng của một chất phụ thuộc vào
= bản chất của chất.
- khối lượng của vật.
- nhiệt lượng vật nhận.
- độ tăng nhiệt độ.
> c đặc trưng cho chất (và thể của chất đó).
? Nước được dùng làm mát động cơ vì nước
= có nhiệt dung riêng lớn.
- có nhiệt độ sôi thấp.
- có khối lượng riêng nhỏ.
- dẫn điện tốt.
> Với cùng độ tăng nhiệt độ, nước mang đi nhiều nhiệt lượng.
? Khi hai vật trao đổi nhiệt với nhau trong một hệ cách nhiệt thì
= nhiệt lượng vật này tỏa ra bằng nhiệt lượng vật kia thu vào.
- độ giảm nhiệt độ vật này bằng độ tăng nhiệt độ vật kia.
- nội năng của mỗi vật không đổi.
- nhiệt lượng hai vật thu vào bằng nhau.
> Theo định luật bảo toàn năng lượng. Độ thay đổi nhiệt độ chỉ bằng nhau khi tích mc bằng nhau.
? Một vật khối lượng 0,5 kg nhận nhiệt lượng 4600 J thì nhiệt độ tăng thêm 20 K. Nhiệt dung riêng của chất làm vật là
= 460 J/(kg·K). ## 4600/(.5*20)
- 230 J/(kg·K).
- 920 J/(kg·K).
- 46 J/(kg·K).
> c = 4600 : (0,5 · 20) = 460 J/(kg·K), là sắt.
? Khi một vật tỏa nhiệt (không chuyển thể), trong công thức Q = mcΔT thì
= ΔT < 0 và Q < 0.
- ΔT > 0 và Q > 0.
- ΔT < 0 và Q > 0.
- c < 0.
> Nhiệt độ vật giảm và vật truyền nhiệt ra ngoài.
? Dụng cụ nào KHÔNG cần trong thí nghiệm đo nhiệt dung riêng của nước bằng dây đun điện?
= Lực kế.
- Oát kế.
- Nhiệt kế.
- Đồng hồ bấm giây.
> Cần đo công suất, thời gian, nhiệt độ và khối lượng nước (dùng cân).
? Biết c của nước 4200 J/(kg·K), của dầu 2100 J/(kg·K). Để 1 kg dầu và 1 kg nước cùng tăng 10 K, nhiệt lượng cần cho dầu so với nước là
= bằng một nửa.
- gấp đôi.
- bằng nhau.
- bằng một phần tư.
> Tỉ số bằng 2100 : 4200.
? Nhiệt lượng tỏa ra khi 200 g nhôm (c = 880 J/(kg·K)) nguội từ 120 °C xuống 20 °C là
= 17 600 J. ## .2*880*100
- 21 120 J.
- 176 000 J.
- 3520 J.
> 0,2 · 880 · 100 = 17 600 J.
? Trong thí nghiệm đo nhiệt dung riêng của nước, công thức tính c từ công suất P, thời gian τ, khối lượng m và độ tăng nhiệt độ ΔT là
= $c=\dfrac{P\tau}{m\Delta T}$.
- $c=\dfrac{m\Delta T}{P\tau}$.
- $c=\dfrac{P}{m\tau\Delta T}$.
- $c=\dfrac{Pm}{\tau\Delta T}$.
> Coi nhiệt lượng dây đun tỏa ra Pτ bằng nhiệt lượng nước thu vào mcΔT.
?ds Nói về nhiệt dung riêng.
+ Nhiệt dung riêng của nước lớn hơn của đất, cát. > Vì vậy khí hậu vùng ven biển ôn hòa hơn.
- Vật có khối lượng lớn hơn thì nhiệt dung riêng lớn hơn. > c không phụ thuộc khối lượng.
+ 1 J/(kg·K) bằng 1 J/(kg·°C) về số đo. > Vì độ biến thiên nhiệt độ của hai thang bằng nhau.
- Nước đá và nước lỏng có cùng nhiệt dung riêng. > Nước đá khoảng 2100, nước lỏng khoảng 4200 J/(kg·K).
?ds Đun 3 kg nước từ 25 °C đến 95 °C, c = 4200 J/(kg·K).
+ Độ tăng nhiệt độ là 70 K. > 95 − 25 = 70. ## 95-25==70
+ Nhiệt lượng nước nhận là 882 kJ. > 3 · 4200 · 70 = 882 000 J. ## 3*4200*70==882000
- Nếu đun 1,5 kg nước với cùng nhiệt lượng ấy thì nước nóng đến 165 °C ở áp suất thường. > Nước sôi ở 100 °C nên nhiệt độ không vượt quá 100 °C.
- Khi nguội lại từ 95 °C đến 25 °C, nước thu vào 882 kJ. > Nước tỏa ra 882 kJ.
?ds Thả thỏi đồng nóng vào cốc nước lạnh, coi hệ cách nhiệt.
+ Nhiệt lượng đồng tỏa ra bằng nhiệt lượng nước và cốc thu vào. > Bảo toàn năng lượng.
- Nhiệt độ cân bằng bằng trung bình cộng hai nhiệt độ ban đầu. > Chỉ đúng khi tích mc bằng nhau.
+ Nội năng của đồng giảm. > Đồng tỏa nhiệt.
- Khi cân bằng, đồng vẫn nóng hơn nước vì đồng dẫn nhiệt tốt. > Khi cân bằng nhiệt độ bằng nhau.
?tl Nêu định nghĩa nhiệt dung riêng, viết hệ thức tính nhiệt lượng và giải thích các đại lượng.
> Nhiệt dung riêng của một chất là nhiệt lượng cần truyền cho 1 kg chất đó để nhiệt độ của nó tăng thêm 1 K. Q = mcΔT, trong đó Q là nhiệt lượng vật trao đổi (J), m là khối lượng (kg), c là nhiệt dung riêng (J/(kg·K)), ΔT là độ biến thiên nhiệt độ (K).
?tl Trình bày các bước đo nhiệt dung riêng của nước bằng nhiệt lượng kế có dây đun và nêu hai cách giảm sai số.
> Bước 1: cân khối lượng nước m rồi đổ vào nhiệt lượng kế, đo nhiệt độ ban đầu. Bước 2: nối dây đun với nguồn qua oát kế, bật nguồn và bấm giờ. Bước 3: khuấy liên tục, sau mỗi khoảng thời gian ghi nhiệt độ và công suất. Bước 4: tính c = Pτ/(mΔT) và lấy trung bình. Giảm sai số: dùng bình cách nhiệt tốt, đậy nắp; khuấy đều; dùng lượng nước đủ lớn; đo nhiều lần.
# lt | Luyện tập: tính nhiệt lượng, cân bằng nhiệt | Trung bình | 45
? Một ấm nhôm 0,5 kg chứa 2 kg nước ở 25 °C. Nhiệt lượng cần để đun nước trong ấm đến 100 °C là bao nhiêu? Biết c nhôm 880, c nước 4200 J/(kg·K).
= 663 kJ. ## (.5*880+2*4200)*75/1000
- 630 kJ.
- 33 kJ.
- 884 kJ.
> Q = (0,5 · 880 + 2 · 4200) · 75 = 663 000 J.
? Trộn 2 kg nước ở 80 °C với 3 kg nước ở 20 °C. Bỏ qua mất nhiệt, nhiệt độ cân bằng là
= 44 °C. ## (2*80+3*20)/5
- 50 °C.
- 56 °C.
- 40 °C.
> t = (2 · 80 + 3 · 20) : 5 = 44 °C.
? Một ấm điện 1500 W đun 1,5 kg nước từ 20 °C đến 100 °C, hiệu suất 84%. Thời gian đun là
= 400 s. ## 1.5*4200*80/(1500*.84)
- 336 s.
- 282 s.
- 480 s.
> Q = 1,5 · 4200 · 80 = 504 000 J; τ = 504 000 : (0,84 · 1500) = 400 s.
? Thả miếng kim loại 0,4 kg ở 100 °C vào 0,5 kg nước ở 20 °C, nhiệt độ cân bằng 26 °C. Nhiệt dung riêng của kim loại gần bằng
= 426 J/(kg·K). ## .5*4200*6/(.4*74)
- 380 J/(kg·K).
- 880 J/(kg·K).
- 315 J/(kg·K).
> c = 0,5 · 4200 · 6 : (0,4 · 74) ≈ 426 J/(kg·K).
? Đồ thị nhiệt độ của hai vật X và Y cùng khối lượng, được đun bởi hai bếp giống nhau. Nhận xét đúng là{{do_thi2([(DO, "X", [(0, 20), (8, 100)]), (XA, "Y", [(0, 20), (8, 60)])], "thời gian (phút)", "t (°C)", (0, 10, 2), (0, 120, 20))}}
= nhiệt dung riêng của Y gấp đôi của X.
- nhiệt dung riêng của X gấp đôi của Y.
- nhiệt dung riêng của X bằng của Y.
- nhiệt dung riêng của Y gấp bốn lần của X.
> Sau 8 phút, cùng nhiệt lượng, X tăng 80 °C, Y tăng 40 °C nên c của Y gấp 2 lần.
? Nước làm mát một động cơ chảy qua với lưu lượng 0,1 kg/s, vào ở 30 °C, ra ở 70 °C. Công suất nhiệt nước mang đi là
= 16,8 kW. ## .1*4200*40/1000
- 29,4 kW.
- 12,6 kW.
- 1,68 kW.
> 0,1 · 4200 · 40 = 16 800 W.
? Bình nước nóng năng lượng mặt trời chứa 120 kg nước, mỗi giờ nước nhận 2,52 MJ. Mỗi giờ nhiệt độ nước tăng
= 5 °C. ## 2.52e6/(120*4200)
- 50 °C.
- 21 °C.
- 0,5 °C.
> 2,52·10⁶ : (120 · 4200) = 5 °C.
? Nhiệt độ của 0,2 kg chì tăng từ 25 °C đến 75 °C khi nhận 1260 J. Nhiệt dung riêng của chì là
= 126 J/(kg·K). ## 1260/(.2*50)
- 84 J/(kg·K).
- 252 J/(kg·K).
- 63 J/(kg·K).
> 1260 : (0,2 · 50) = 126 J/(kg·K).
? Để có 20 kg nước tắm 40 °C từ nước sôi 100 °C và nước lạnh 20 °C, cần khối lượng nước sôi là
= 5 kg. ## 20*20/80
- 4 kg.
- 8 kg.
- 10 kg.
> m(100 − 40) = (20 − m)(40 − 20), suy ra 80m = 400, m = 5 kg.
? Trong thí nghiệm đo nhiệt dung riêng của nước, nếu bỏ qua nhiệt lượng truyền cho bình thì giá trị c đo được
= lớn hơn giá trị thật.
- nhỏ hơn giá trị thật.
- đúng bằng giá trị thật.
- bằng 0.
> Pτ bao gồm cả nhiệt làm nóng bình nên khi gán hết cho nước, c tính được lớn hơn.
? Một khối sắt và một khối nhôm có cùng khối lượng, cùng nhiệt độ 100 °C, được thả vào hai cốc nước giống nhau. Biết c nhôm lớn hơn c sắt. Nước trong cốc
= thả nhôm nóng hơn.
- thả sắt nóng hơn.
- nào cũng nóng như nhau.
- nào cũng không đổi nhiệt độ.
> Nhôm có tích mc lớn hơn nên tỏa nhiều nhiệt hơn.
? Nhiệt dung riêng của rượu là 2500 J/(kg·K). Nhiệt lượng làm 1 kg nước nóng thêm 5 °C thì làm 2 kg rượu nóng thêm
= 4,2 °C. ## 4200*5/5000
- 8,4 °C.
- 2,1 °C.
- 10 °C.
> 4200 · 5 = 21 000 J; 21 000 : (2 · 2500) = 4,2 °C.
? Các máy biến áp lớn dùng dầu chứ không dùng nước để tản nhiệt, chủ yếu vì dầu
= cách điện và có nhiệt độ sôi cao hơn nước.
- có nhiệt dung riêng lớn hơn nước.
- nhẹ hơn nước nên không tỏa nhiệt.
- không nóng lên khi nhận nhiệt.
> Nhiệt dung riêng của dầu nhỏ hơn nước, nhưng dầu cách điện tốt, khó bay hơi nên an toàn hơn.
? Khi đo nhiệt dung riêng của nước (m = 0,15 kg, công suất trung bình 15,6 W), đồ thị nhiệt độ theo thời gian là đường thẳng đi qua M (100 s; 25,3 °C) và N (400 s; 32,7 °C). Giá trị c thu được gần bằng
= 4216 J/(kg·K). ## 15.6*300/(.15*7.4)
- 5622 J/(kg·K).
- 3900 J/(kg·K).
- 1272 J/(kg·K).
> c = 15,6 · (400 − 100) : [0,15 · (32,7 − 25,3)] ≈ 4216 J/(kg·K).
?ds Một học sinh đo nhiệt dung riêng của nước: m = 0,20 kg, P = 20 W. Nhiệt độ nước theo thời gian như đồ thị.{{do_thi2([(DO, "", [(0, 25), (420, 35)])], "τ (s)", "t (°C)", (0, 500, 100), (20, 40, 5))}}
+ Sau 420 s nhiệt độ nước tăng 10 °C. > Từ 25 °C lên 35 °C.
+ Nhiệt lượng dây đun tỏa ra trong thời gian đó là 8400 J. > 20 · 420 = 8400 J. ## 20*420==8400
- Nhiệt dung riêng tính được là 42 000 J/(kg·K). > 8400 : (0,20 · 10) = 4200 J/(kg·K). ## 8400/2==42000
- Nếu dùng 0,40 kg nước thì đường đồ thị dốc hơn. > Nhiệt độ tăng chậm hơn nên đường ít dốc hơn.
?ds Thả 0,3 kg đồng (c = 380 J/(kg·K)) ở 100 °C vào 0,2 kg nước (c = 4200 J/(kg·K)) ở 20 °C. Bỏ qua mất nhiệt.
+ Để giảm 1 °C, khối đồng tỏa ra 114 J. > 0,3 · 380 = 114 J. ## abs(.3*380-114)<1e-9
+ Để tăng 1 °C, lượng nước cần thu 840 J. > 0,2 · 4200 = 840 J. ## abs(.2*4200-840)<1e-9
+ Nhiệt độ cân bằng khoảng 29,6 °C. > t = (114 · 100 + 840 · 20) : 954 ≈ 29,6 °C. ## abs((11400+16800)/954-29.6)<.1
- Nhiệt độ của đồng và nước thay đổi một lượng như nhau. > Đồng giảm khoảng 70 °C, nước tăng khoảng 10 °C.
?ds Một bếp điện 1000 W đun 2 kg nước từ 20 °C đến 100 °C mất 14 phút.
+ Điện năng tiêu thụ là 840 kJ. > 1000 · 840 s = 840 000 J. ## 1000*14*60==840000
+ Nhiệt lượng nước nhận là 672 kJ. > 2 · 4200 · 80 = 672 000 J. ## 2*4200*80==672000
- Hiệu suất đun là 125%. > H = 672 : 840 = 80%. ## abs(672/840-1.25)<.01
- Nếu đậy nắp kín thì thời gian đun tăng lên. > Mất nhiệt ít hơn nên thời gian giảm.
?so Cần bao nhiêu kilôjun để làm nóng 5 kg sắt (c = 460 J/(kg·K)) từ 30 °C đến 230 °C? | 460 | kJ
> 5 · 460 · 200 = 460 000 J = 460 kJ.
?so Đổ 0,3 kg nước 90 °C vào 0,6 kg nước 30 °C, bỏ qua mất nhiệt. Nhiệt độ cân bằng bằng bao nhiêu độ C? | 50 | °C
> (0,3 · 90 + 0,6 · 30) : 0,9 = 50 °C.
?so Ấm siêu tốc 1800 W, hiệu suất 90%, đun 1,2 kg nước từ 28 °C đến 100 °C, c = 4200 J/(kg·K). Thời gian đun bao nhiêu giây? | 224 | s
> Q = 1,2 · 4200 · 72 = 362 880 J; τ = 362 880 : 1620 = 224 s.
?so Một dây đun 24 W làm 0,25 kg chất lỏng tăng 12 °C trong 5 phút. Bỏ qua mất nhiệt, nhiệt dung riêng của chất lỏng bằng bao nhiêu J/(kg·K)? | 2400 | J/(kg·K)
> 24 · 300 = 7200 J; 7200 : (0,25 · 12) = 2400 J/(kg·K).
# vd | Vận dụng, nâng cao | Nâng cao | 40
? Lần lượt múc từng ca nước nóng giống nhau đổ vào thùng chứa nước lạnh. Ca thứ nhất làm nước trong thùng tăng 20 °C, ca thứ hai làm tăng thêm
= ít hơn 20 °C.
- đúng 20 °C.
- nhiều hơn 20 °C.
- 40 °C.
> Nước trong thùng đã nóng hơn và nhiều hơn nên độ tăng nhiệt độ nhỏ hơn.
? Người ta dùng 1 kg nước nóng 90 °C để sưởi, nhiệt độ hạ còn 40 °C. Nếu thay bằng 1 kg cát (c = 800 J/(kg·K)) ở 90 °C và cũng hạ còn 40 °C thì nhiệt lượng tỏa ra
= giảm đi 5,25 lần. ## 4200/800
- tăng 5,25 lần.
- không đổi.
- giảm đi 2 lần.
> Tỉ số nhiệt lượng bằng tỉ số nhiệt dung riêng 4200 : 800 = 5,25.
? Một vận động viên 60 kg chạy bộ tỏa nhiệt 600 W. Nếu cơ thể không thải nhiệt được ra ngoài, c của cơ thể 3500 J/(kg·K), sau 7 phút thân nhiệt tăng thêm
= 1,2 °C. ## 600*420/(60*3500)
- 12 °C.
- 0,12 °C.
- 2,4 °C.
> 600 · 420 = 252 000 J; 252 000 : 210 000 = 1,2 °C. Việc đổ mồ hôi giúp tránh điều này.
? Hai khối chất lỏng A và B có khối lượng bằng nhau, nhiệt độ 60 °C và 20 °C. Khi trộn, nhiệt độ cân bằng là 30 °C. Tỉ số c của A so với c của B là
= 1/3.
- 3.
- 1/2.
- 2.
> c_A(60 − 30) = c_B(30 − 20) nên c_A : c_B = 1/3.
?ds Một bồn tắm chứa 80 kg nước ở 45 °C. Người dùng muốn hạ xuống 38 °C bằng cách thêm nước 24 °C. Bỏ qua mất nhiệt.
+ Cần thêm 40 kg nước. > 80 · 7 = m · 14 nên m = 40 kg. ## 80*7/14==40
- Nhiệt lượng nước nóng tỏa ra là 1,176 MJ. > 80 · 4200 · 7 = 2,352 MJ. ## abs(80*4200*7/1e6-1.176)<.01
+ Nếu thêm gấp đôi lượng nước cần thiết thì nhiệt độ cuối là 34,5 °C. > (80 · 45 + 80 · 24) : 160 = 34,5 °C. ## (80*45+80*24)/160==34.5
- Kết quả lượng nước cần thêm phụ thuộc giá trị c của nước. > Hai phần đều là nước nên c giản ước.
?ds Một nhóm làm thí nghiệm với nhiệt lượng kế có nhiệt dung (cả bình và que khuấy) là 50 J/K, chứa 0,2 kg nước ở 25 °C. Thả vào đó vật kim loại 0,15 kg ở 99 °C, nhiệt độ cân bằng 30 °C. Lấy c nước 4200 J/(kg·K).
+ Nhiệt lượng nước và bình thu vào là 4450 J. > (0,2 · 4200 + 50) · 5 = 4450 J. ## abs((840+50)*5-4450)<1e-6
+ Nhiệt dung riêng của kim loại khoảng 430 J/(kg·K). > 4450 : (0,15 · 69) ≈ 430. ## abs(4450/(.15*69)-430)<1
- Nếu bỏ qua bình thì kết quả lớn hơn. > Được 4200 : 10,35 ≈ 406, nhỏ hơn.
- Nếu vật mất nhiệt khi chuyển từ nồi nước sôi sang bình thì kết quả tính được lớn hơn giá trị thật. > Nhiệt độ thật của vật thấp hơn 99 °C, nước thu ít nhiệt hơn nên c tính ra nhỏ hơn.
?so Một máy nước nóng trực tiếp công suất 4,2 kW cho nước chảy qua với lưu lượng 3 lít/phút (3 kg/phút). Nước vào 25 °C, bỏ qua mất nhiệt. Nhiệt độ nước ra bằng bao nhiêu độ C? | 45 | °C
> Mỗi giây 0,05 kg nước; ΔT = 4200 : (0,05 · 4200) = 20 °C nên nước ra 45 °C.
?so Một hồ bơi chứa 200 m³ nước. Ban ngày nước nhận năng lượng mặt trời 3,36·10⁹ J. Nhiệt độ nước tăng bao nhiêu độ C? Lấy c = 4200 J/(kg·K), khối lượng riêng 1000 kg/m³. | 4 | °C
> m = 2·10⁵ kg; ΔT = 3,36·10⁹ : (2·10⁵ · 4200) = 4 °C.
?so Một ấm nhôm 0,4 kg (c = 880 J/(kg·K)) chứa 1,6 kg nước 20 °C được đun tới 100 °C bằng bếp gas. Mỗi kilôgam gas tỏa 44 MJ, hiệu suất 50%. Cần bao nhiêu gam gas (làm tròn đến hàng phần mười)? | round((.4*880+1.6*4200)*80/(.5*44e6)*1000,1) | g
> Q = (352 + 6720) · 80 = 565 760 J; năng lượng gas 1 131 520 J; khối lượng 1 131 520 : 44·10⁶ ≈ 0,0257 kg = 25,7 g.
?so Một búa 5 kg đập vào đinh thép 20 g với tốc độ 4 m/s. Nếu 46% động năng của búa chuyển thành nội năng của đinh thì sau 10 nhát đập đinh nóng thêm bao nhiêu độ C? c của thép 460 J/(kg·K), bỏ qua tỏa nhiệt. | 20 | °C
> Động năng mỗi nhát ½ · 5 · 16 = 40 J; 10 nhát: 400 J, đinh nhận 184 J; ΔT = 184 : (0,02 · 460) = 20 °C.
?tl Một thùng cách nhiệt chứa 4 kg nước 20 °C. Thả vào đó một khối sắt 1 kg ở 200 °C và một khối nhôm 0,5 kg ở 150 °C. Bỏ qua nước bay hơi, tính nhiệt độ cân bằng. Biết c nước 4200, c sắt 460, c nhôm 880 J/(kg·K).
> Tích mc: nước 16 800, sắt 460, nhôm 440 J/K. t = (16 800 · 20 + 460 · 200 + 440 · 150) : (16 800 + 460 + 440) = 494 000 : 17 700 ≈ 27,9 °C.
?tl Nêu một phương án đo nhiệt dung riêng của một viên bi kim loại với dụng cụ: cân, nhiệt kế, cốc xốp cách nhiệt, bếp, nồi nước. Viết công thức tính và nêu nguyên nhân sai số chính.
> Cân bi m₁ và nước m₂. Đun bi trong nước sôi vài phút để bi có nhiệt độ t₁ ≈ 100 °C. Đổ nước m₂ nhiệt độ t₂ vào cốc xốp. Gắp nhanh bi thả vào cốc, khuấy nhẹ, đo nhiệt độ cân bằng t. Tính c₁ = m₂c₂(t − t₂) : [m₁(t₁ − t)]. Sai số chính: bi mất nhiệt khi chuyển, nước nóng dính theo bi, cốc và nhiệt kế thu một phần nhiệt.
""")
