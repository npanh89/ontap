from ly10 import bai
B = bai(23, "Năng lượng. Công cơ học", "💪", """
🔋 | Năng lượng | Các dạng năng lượng, sự chuyển hóa và truyền năng lượng
🏋️ | Công cơ học | A = F·s·cosα
➕ | Công phát động, công cản | Dấu của công phụ thuộc góc α
🛷 | Vận dụng | Kéo vật trên sàn, trên dốc, nâng vật
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Năng lượng
: a) Năng lượng tồn tại ở nhiều dạng; nó có thể [[chuyển hóa từ dạng này sang dạng khác hoặc truyền từ vật này sang vật khác|tự sinh ra|tự mất đi]].
: b) Định luật bảo toàn năng lượng: năng lượng không tự sinh ra và cũng không tự [[mất đi|chuyển hóa|truyền đi]].
: c) Trong hệ SI, đơn vị của năng lượng là [[joule (J)|watt (W)|newton (N)]]. Ngoài ra còn dùng calo: 1 cal = [[4,184 J|1 000 J|3 600 J]].
! 1 kcal = 1 000 cal = 4 184 J; 1 kWh = 3 600 000 J. ~~ gan(1000*3600, 3600000)
@ Hoạt động 2. Nhận ra sự chuyển hóa năng lượng chủ yếu
% Điện năng thành nhiệt năng | Điện năng thành cơ năng | Hóa năng thành cơ năng | Quang năng thành điện năng
* Bếp điện đang đun nước :: Điện năng thành nhiệt năng
* Quạt điện đang quay :: Điện năng thành cơ năng
* Vận động viên đang chạy :: Hóa năng thành cơ năng
* Tấm pin mặt trời đang hoạt động :: Quang năng thành điện năng
@ Hoạt động 3. Thực hiện công là một cách truyền năng lượng
Một người đẩy xe hàng đang đứng yên làm xe chuyển động.
: a) Người đã [[thực hiện công|truyền nhiệt]] lên xe, xe nhận thêm [[động năng|hóa năng|quang năng]].
: b) Công là số đo phần năng lượng được [[truyền hoặc chuyển hóa|tạo ra từ không có gì|biến mất]] khi có lực tác dụng làm vật dịch chuyển.
@ Hoạt động 4. Công thức tính công
{{vat("35,95,F",v="d")}}Lực F không đổi, hợp với hướng dịch chuyển góc α, vật đi được quãng đường s theo đường thẳng.
: a) Chỉ thành phần của lực theo phương [[dịch chuyển|vuông góc với dịch chuyển]] sinh công, thành phần này có độ lớn [[F·cosα|F·sinα|F·tanα]].
: b) Công thức: $A = F \cdot s \cdot \cos\alpha$, trong đó F tính bằng N, s tính bằng [[m|km|cm]], A tính bằng [[J|N|W]].
: c) 1 J = [[1 N·m|1 N/m|1 kg·m/s]].
@ Hoạt động 5. Dấu của công
% Công dương | Công âm | Công bằng 0
* 0° ≤ α < 90° :: Công dương
* α = 90° :: Công bằng 0
* 90° < α ≤ 180° :: Công âm
* Lực ma sát trượt tác dụng lên vật trượt trên sàn đứng yên :: Công âm
* Phản lực vuông góc của sàn lên vật trượt trên sàn :: Công bằng 0
* Trọng lực khi vật rơi xuống :: Công dương
! công dương gọi là công phát động, công âm gọi là công cản.
@@ II. Luyện tập
@ Bài 1. Kéo thùng hàng
Thùng hàng được kéo trên sàn ngang bằng lực 150 N, dây kéo hợp với phương ngang góc 60°. Thùng đi được 10 m, lực ma sát trượt có độ lớn 40 N.
: a) Công của lực kéo: $A = 150 \cdot 10 \cdot \cos 60^\circ =$ [[750 J|1 500 J|1 299 J]]. ~~ gan(150*10*cd(60), 750)
: b) Công của lực ma sát là [[−400 J|400 J|0 J]].
: c) Công của trọng lực là [[0 J|750 J|−400 J]].
@w Bài 2. Trình bày lời giải
Một cần cẩu nâng đều một thùng hàng khối lượng 500 kg lên cao 8 m. Lấy g = 10 m/s². Tính công của lực nâng và công của trọng lực.
> Nâng đều nên F = P = mg = 500 · 10 = 5 000 N.<br>Công của lực nâng: $A = F s \cos 0^\circ = 5\,000 \cdot 8 = 40\,000$ J.<br>Công của trọng lực: $A_P = P s \cos 180^\circ = -40\,000$ J.
@@ III. Vận dụng
@w Bài 3. Xách cặp đi học
Bạn Nam xách cặp đi đều trên đường nằm ngang. Bạn nói: "Em mỏi tay, vậy lực xách cặp của em đã thực hiện công." Nói như vậy đúng theo nghĩa vật lí không? Vì sao?
> Không đúng. Lực xách cặp hướng thẳng đứng lên trên, vuông góc với độ dịch chuyển nằm ngang nên công của lực này bằng 0. Cảm giác mỏi là do cơ bắp phải co để duy trì lực, tiêu tốn hóa năng trong cơ thể và chuyển thành nhiệt, không phải do lực sinh công lên chiếc cặp.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Năng lượng <b>không</b> có tính chất nào sau đây?
= Là đại lượng vectơ
- Có thể chuyển hóa từ dạng này sang dạng khác ;; Có thể truyền từ vật này sang vật khác ;; Tồn tại ở nhiều dạng khác nhau
> Năng lượng là đại lượng vô hướng.
? Trong hệ SI, đơn vị của công là
= joule (J)
- watt (W) ;; newton (N) ;; mã lực (HP)
> Công có cùng đơn vị với năng lượng.
? Lực F không đổi, hợp với hướng dịch chuyển góc α, làm vật dịch chuyển thẳng đoạn s. Công của lực là
= $A = Fs\cos\alpha$
- $A = Fs\sin\alpha$ ;; $A = Fs$ với mọi góc α ;; $A = \dfrac{F}{s}\cos\alpha$
> Chỉ thành phần $F\cos\alpha$ dọc theo hướng dịch chuyển sinh công.
? Lực thực hiện công âm khi góc giữa lực và hướng dịch chuyển là
= 120°
- 0° ;; 60° ;; 90°
> cos 120° = −0,5 nên công âm. ~~ cd(120) < 0
? Lực vuông góc với hướng dịch chuyển thì công của lực
= bằng 0
- có giá trị lớn nhất ;; luôn âm ;; bằng F·s
> cos 90° = 0.
? Một lực 20 N kéo vật đi 5 m theo đúng hướng của lực. Công của lực là
= 100 J ~~ 20*5
- 4 J ;; 25 J ;; 50 J
> A = 20 · 5 · cos 0° = 100 J.
? 1 J bằng
= 1 N·m
- 1 N/m ;; 1 kg·m/s² ;; 1 N·s
> Lực 1 N làm vật dịch chuyển 1 m theo hướng của lực thì sinh công 1 J.
? 1 kWh bằng bao nhiêu joule?
= 3 600 000 J ~~ 1000*3600
- 3 600 J ;; 1 000 J ;; 36 000 J
> 1 kWh = 1 000 W · 3 600 s = 3 600 000 J.
? Khi đun nước bằng ấm điện, điện năng chuyển hóa chủ yếu thành
= nhiệt năng
- cơ năng ;; hóa năng ;; quang năng
> Dòng điện làm dây đốt nóng lên, truyền nhiệt cho nước.
? Trường hợp nào người <b>không</b> thực hiện công cơ học lên vật?
= Người đứng yên giữ tạ trên cao
- Người đẩy xe máy chuyển động ;; Người nâng bao gạo từ đất lên vai ;; Người kéo gàu nước từ giếng lên
> Tạ đứng yên nên s = 0, công bằng 0.
? Ô tô phanh gấp và trượt trên đường. Công của lực ma sát tác dụng lên ô tô là
= công cản (công âm)
- công phát động (công dương) ;; bằng 0 ;; dương rồi chuyển thành âm
> Lực ma sát ngược hướng chuyển động, α = 180°.
? Một vật khối lượng 2 kg rơi từ độ cao 5 m xuống đất, lấy g = 10 m/s². Công của trọng lực là
= 100 J ~~ 2*10*5
- −100 J ;; 10 J ;; 50 J
> A = mgh = 2 · 10 · 5 = 100 J.
? Vật trượt trên mặt sàn nằm ngang. Lực nào chắc chắn <b>không</b> sinh công?
= Trọng lực
- Lực kéo theo phương ngang ;; Lực ma sát trượt ;; Lực kéo xiên góc 30° so với phương ngang
> Trọng lực vuông góc với độ dịch chuyển.
? Với cùng độ lớn lực và cùng quãng đường, công của lực lớn nhất khi góc α bằng
= 0°
- 45° ;; 90° ;; 180°
> cos α lớn nhất bằng 1 khi α = 0°.
? Một gói bánh ghi 200 kcal. Năng lượng này bằng khoảng
= 837 kJ ~~ 200*4.184
- 47,8 kJ ;; 200 kJ ;; 837 J
> 200 · 4,184 = 836,8 kJ ≈ 837 kJ.
?ds Xét công của một lực không đổi.
- Công là đại lượng vectơ vì lực là vectơ. > Công là đại lượng vô hướng.
+ Công có thể âm, dương hoặc bằng 0. > Tùy theo góc α.
+ Vật không dịch chuyển thì lực không sinh công. > s = 0 nên A = 0.
- Lực ma sát luôn sinh công dương. > Lực ma sát trượt tác dụng lên vật trượt trên mặt đứng yên sinh công âm.
?ds Một người kéo vali trên sàn ngang bằng lực 40 N xiên góc 60° so với phương ngang, đi được 50 m.
+ Công của lực kéo bằng 1 000 J. > 40 · 50 · cos 60° = 1 000 J. ~~ gan(40*50*cd(60),1000)
+ Thành phần nằm ngang của lực kéo bằng 20 N. > 40 · cos 60° = 20 N. ~~ gan(40*cd(60),20)
- Thành phần thẳng đứng của lực kéo cũng sinh công dương. > Thành phần này vuông góc với độ dịch chuyển nên không sinh công.
+ Công của trọng lực tác dụng lên vali bằng 0. > Trọng lực vuông góc với độ dịch chuyển.
?ds Xét các quá trình chuyển hóa năng lượng.
+ Pin đang thắp đèn: hóa năng chuyển thành điện năng rồi thành quang năng và nhiệt năng. > Đúng thứ tự chuyển hóa trong mạch đèn pin.
- Khi phanh xe, động năng của xe mất đi hoàn toàn, không chuyển thành dạng nào. > Động năng chuyển thành nhiệt năng ở má phanh, lốp và mặt đường.
+ Cây xanh quang hợp chuyển quang năng thành hóa năng. > Hóa năng dự trữ trong chất hữu cơ.
- Máy phát điện chuyển điện năng thành cơ năng. > Ngược lại, máy phát điện chuyển cơ năng thành điện năng.
?so Lực 60 N kéo vật đi 12 m, hướng lực hợp với hướng dịch chuyển góc 60°. Tính công của lực. | 60*12*.5 | J
> A = 60 · 12 · cos 60° = 360 J.
?so Người ta nâng đều vật 30 kg lên cao 2 m, lấy g = 10 m/s². Tính công của lực nâng. | 30*10*2 | J
> A = 30 · 10 · 2 = 600 J.
?tl Viết công thức tính công của lực không đổi trong trường hợp tổng quát, nêu tên và đơn vị các đại lượng. Khi nào công dương, âm, bằng 0?
> $A = Fs\cos\alpha$: F là độ lớn lực (N), s là quãng đường dịch chuyển (m), α là góc giữa lực và hướng dịch chuyển, A là công (J).<br>0° ≤ α < 90°: A dương. α = 90°: A = 0. 90° < α ≤ 180°: A âm.
?tl Nêu một ví dụ cho thấy năng lượng được truyền từ vật này sang vật khác bằng cách thực hiện công và một ví dụ truyền năng lượng bằng cách truyền nhiệt.
> Thực hiện công: chân đá vào quả bóng, lực của chân sinh công làm bóng có động năng.<br>Truyền nhiệt: thả miếng kim loại nóng vào nước, năng lượng nhiệt truyền từ kim loại sang nước.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Một vật 3 kg trượt đều trên sàn ngang nhờ lực kéo ngang F. Hệ số ma sát trượt 0,2, g = 10 m/s². Công của lực kéo trên quãng đường 5 m là
= 30 J ~~ .2*3*10*5
- 150 J ;; 6 J ;; 60 J
> Trượt đều: F = μmg = 6 N; A = 6 · 5 = 30 J.
? Lực F = 50 N sinh công 200 J khi vật dịch chuyển 8 m. Góc giữa lực và hướng dịch chuyển là
= 60° ~~ degrees(acos(200/(50*8)))
- 30° ;; 45° ;; 90°
> cos α = 200 : (50 · 8) = 0,5.
? Một vật 5 kg trượt từ đỉnh xuống chân dốc dài 4 m, nghiêng 30°, g = 10 m/s². Công của trọng lực là
{{nghieng(30,"270,62,P,c",h="h",chu="s = 4 m")}}
= 100 J ~~ 5*10*4*sd(30)
- 200 J ;; 173 J ;; 50 J
> h = 4 · sin 30° = 2 m; A = 50 · 2 = 100 J.
? Lực cản có độ lớn 15 N, luôn ngược hướng chuyển động thẳng của vật. Công của lực này trên đoạn 6 m là
= −90 J ~~ -15*6
- 90 J ;; 0 J ;; −2,5 J
> cos 180° = −1.
? Hai lực cùng độ lớn F tác dụng lên vật đi trên cùng quãng đường. Lực thứ nhất cùng hướng dịch chuyển, lực thứ hai lệch 60°. Tỉ số công $\dfrac{A_1}{A_2}$ bằng
= 2 ~~ 1/cd(60)
- 0,5 ;; 1 ;; 1,73
> A₁ = Fs, A₂ = 0,5Fs.
? Một vật được kéo thẳng đứng lên cao nhanh dần đều. Nhận xét nào đúng?
= Công của lực kéo dương, công của trọng lực âm
- Cả hai công đều dương ;; Cả hai công đều âm ;; Công của lực kéo bằng 0
> Lực kéo cùng hướng, trọng lực ngược hướng với độ dịch chuyển.
? Thang máy 800 kg đi lên đều 15 m, g = 9,8 m/s². Công của lực kéo là
= 117 600 J ~~ 800*9.8*15
- 120 000 J ;; 12 000 J ;; 11 760 J
> A = 800 · 9,8 · 15 = 117 600 J.
? Một người chạy bộ tiêu thụ 300 kcal. Nếu dùng toàn bộ năng lượng đó để nâng vật 100 kg (g = 10 m/s²) thì nâng được độ cao khoảng
= 1 255 m ~~ 300*4184/1000
- 300 m ;; 12,6 m ;; 125,5 m
> 300 · 4 184 = 1 255 200 J; h = 1 255 200 : 1 000 ≈ 1 255 m.
? Mặt Trăng chuyển động gần như tròn đều quanh Trái Đất. Công của lực hấp dẫn của Trái Đất lên Mặt Trăng xấp xỉ bằng 0 vì lực này
= luôn vuông góc với vận tốc của Mặt Trăng
- có độ lớn rất nhỏ ;; cân bằng với lực khác ;; ngược hướng với vận tốc
> Lực hướng vào tâm, vận tốc theo phương tiếp tuyến.
? Đồ thị bên cho biết lực kéo F (cùng hướng chuyển động) theo độ dịch chuyển d. Công của lực trên 6 m là
{{dt([("d","F",[(0,20),(4,20),(4,10),(6,10)])],"d (m)","F (N)",(0,6,1),(0,30,10))}}
= 100 J ~~ 20*4+10*2
- 120 J ;; 60 J ;; 90 J
> A = 20 · 4 + 10 · 2 = 100 J (bằng diện tích dưới đồ thị).
?ds Một thùng 20 kg được kéo trên sàn ngang 10 m bằng lực F = 100 N xiên lên góc 30°, lực ma sát trượt 32 N, g = 10 m/s². Lấy cos 30° ≈ 0,866.
+ Công của lực kéo khoảng 866 J. > 100 · 10 · 0,866. ~~ gan(1000*cd(30),866)
+ Công của lực ma sát là −320 J. > −32 · 10. ~~ -32*10==-320
- Phản lực của sàn bằng 200 N. > N = mg − F sin 30° = 200 − 50 = 150 N. ~~ gan(200-100*sd(30),200)
+ Tổng công các lực tác dụng lên thùng khoảng 546 J. > 866 − 320 = 546 J. ~~ gan(1000*cd(30)-320,546)
?ds Vật 2 kg được ném thẳng đứng lên cao 5 m rồi rơi trở lại chỗ ném, bỏ qua lực cản không khí, g = 10 m/s².
+ Khi đi lên, trọng lực sinh công −100 J. > −20 · 5. ~~ -2*10*5==-100
+ Khi rơi xuống, trọng lực sinh công 100 J. > 20 · 5.
- Công của trọng lực trong cả quá trình là 200 J. > −100 + 100 = 0.
+ Nếu có lực cản không khí, lực cản sinh công âm cả khi lên và khi xuống. > Lực cản luôn ngược hướng chuyển động.
?so Một vật được kéo trên sàn bằng lực 80 N, xiên góc 60°, với tốc độ không đổi 2 m/s trong 30 s. Tính công của lực kéo. | 80*.5*60 | J
> s = 2 · 30 = 60 m; A = 80 · 60 · 0,5 = 2 400 J.
?so Vật 10 kg trượt đều xuống dốc dài 6 m, nghiêng 30°, g = 10 m/s². Công của lực ma sát bằng bao nhiêu J? (Nhập số âm nếu công âm) | -10*10*6*.5 | J
> Trượt đều nên F<sub>ms</sub> = mg sin 30° = 50 N; A = −50 · 6 = −300 J, tức −300 J.
?so Người ta dùng lực 250 N đẩy tủ đi 3,2 m theo hướng của lực. Tính công của lực đẩy. | 250*3.2 | J
> A = 250 · 3,2 = 800 J.
?so Một suất ăn cung cấp 500 kcal. Đổi ra kJ. | 500*4.184 | kJ
> 500 · 4,184 = 2 092 kJ.
?tl Một xe 1 200 kg đang chạy trên đường ngang thì phanh, trượt thêm 20 m rồi dừng. Hệ số ma sát trượt 0,6, g = 10 m/s². Tính công của lực ma sát và cho biết năng lượng của xe đã chuyển thành dạng nào.
> F<sub>ms</sub> = μmg = 0,6 · 12 000 = 7 200 N.<br>A = −7 200 · 20 = −144 000 J.<br>Động năng của xe chuyển thành nhiệt năng làm nóng lốp xe, mặt đường và một phần năng lượng âm. ~~ gan(.6*12000*20,144000)
?tl Một người kéo thùng hàng 40 kg lên sàn xe cao 1,2 m bằng tấm ván dài 3 m, lực kéo song song tấm ván, bỏ qua ma sát, kéo đều, g = 10 m/s². a) Tính lực kéo và công của lực kéo. b) So với nâng thẳng đứng thì có lợi về công không?
> a) sin α = 1,2 : 3 = 0,4; F = mg sin α = 400 · 0,4 = 160 N; A = 160 · 3 = 480 J.<br>b) Nâng thẳng: A = 400 · 1,2 = 480 J. Hai công bằng nhau: được lợi về lực (160 N so với 400 N) nhưng không được lợi về công. ~~ gan(400*.4*3,480)
# nc | Bài tập vận dụng | Nâng cao | 35
? Vật 4 kg được kéo thẳng đứng lên từ trạng thái nghỉ với gia tốc 2 m/s², g = 10 m/s². Công của lực kéo trong 3 giây đầu là
= 432 J ~~ 4*12*(.5*2*9)
- 360 J ;; 72 J ;; 144 J
> F = m(g + a) = 48 N; s = ½ · 2 · 9 = 9 m; A = 48 · 9 = 432 J.
? Lực kéo tăng đều từ 0 đến 40 N khi vật dịch chuyển từ 0 đến 5 m (lực cùng hướng dịch chuyển). Công của lực bằng
= 100 J ~~ .5*40*5
- 200 J ;; 8 J ;; 50 J
> Diện tích tam giác dưới đồ thị: ½ · 40 · 5 = 100 J.
? Vật trượt trên sàn ngang chịu lực kéo F không đổi, xiên góc α. Để kéo vật đi cùng quãng đường mà công của lực kéo không đổi, khi tăng α từ 0° lên 60° thì độ lớn lực phải
= tăng gấp 2 lần
- giảm một nửa ;; giữ nguyên ;; tăng gấp 4 lần
> F·cos α không đổi; cos 60° = 0,5 nên F gấp đôi.
? Người leo cầu thang lên tầng 5 có công của trọng lực là −9 000 J, khối lượng người 60 kg, g = 10 m/s². Độ cao đã lên là
= 15 m ~~ 9000/600
- 150 m ;; 9 m ;; 18 m
> h = 9 000 : 600 = 15 m.
?ds Vật 1 kg trượt từ đỉnh dốc cao 3 m, dài 5 m; hệ số ma sát trượt 0,25; g = 10 m/s².
+ Công của trọng lực là 30 J. > mgh = 10 · 3. ~~ 10*3==30
+ Phản lực của mặt dốc bằng 8 N. > cos α = 4/5; N = 10 · 0,8. ~~ gan(10*sqrt(1-.36),8)
- Công của lực ma sát là −12,5 J. > F<sub>ms</sub> = 0,25 · 8 = 2 N; A = −2 · 5 = −10 J. ~~ gan(.25*8*5,12.5)
+ Tổng công các lực là 20 J. > 30 − 10 = 20 J.
?so Vật 2 kg đứng yên trên sàn ngang nhẵn, chịu lực kéo ngang 6 N. Tính công của lực kéo trong 4 s đầu. | 6*.5*3*16 | J
> a = 3 m/s²; s = ½ · 3 · 16 = 24 m; A = 6 · 24 = 144 J.
?so Kéo đều một khối gỗ trên sàn ngang 8 m bằng lực ngang, công của lực kéo là 96 J. Khối gỗ có khối lượng 4 kg, g = 10 m/s². Tính hệ số ma sát trượt. | 96/8/40 | 
> F = 96 : 8 = 12 N; μ = 12 : 40 = 0,3.
?tl Một người đẩy thùng 50 kg chuyển động đều trên sàn ngang 6 m bằng lực F chếch xuống dưới góc 30° so với phương ngang. Hệ số ma sát trượt 0,2, g = 10 m/s². Tính F và công của lực đẩy.
> Theo phương ngang: F cos 30° = μN; theo phương thẳng đứng: N = mg + F sin 30°.<br>$F = \dfrac{\mu mg}{\cos 30^\circ - \mu \sin 30^\circ} = \dfrac{100}{0,866 - 0,1} \approx 130,5$ N.<br>A = F s cos 30° = 130,5 · 6 · 0,866 ≈ 678 J. ~~ gan(100/(cd(30)-.1)*6*cd(30),678)
?tl Vì sao đường lên núi thường được làm ngoằn ngoèo, dài ra chứ không làm thẳng lên đỉnh, dù công của trọng lực khi xe lên đến đỉnh vẫn như nhau?
> Công của trọng lực chỉ phụ thuộc độ cao nên không đổi. Đường dài hơn thì độ dốc nhỏ, lực kéo cần thiết (mg sin α cộng lực ma sát) nhỏ hơn, động cơ dễ kéo xe lên, bánh xe khó bị trượt; khi xuống dốc xe cũng dễ kiểm soát và phanh an toàn hơn. Đổi lại xe phải đi quãng đường dài hơn.
""")
