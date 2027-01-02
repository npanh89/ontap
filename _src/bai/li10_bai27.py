from ly10 import bai
B = bai(27, "Hiệu suất", "⚙️", """
♻️ | Năng lượng có ích | Phần năng lượng dùng đúng mục đích
🔥 | Năng lượng hao phí | Phần chuyển thành dạng không mong muốn
📐 | Hiệu suất | H = W có ích / W toàn phần
💡 | Vận dụng | Động cơ, máy bơm, đèn, pin mặt trời
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Năng lượng có ích và năng lượng hao phí
% Có ích | Hao phí
* Quạt điện: cơ năng làm quay cánh quạt :: Có ích
* Quạt điện: nhiệt làm nóng động cơ :: Hao phí
* Đèn LED: quang năng :: Có ích
* Đèn LED: nhiệt làm nóng đui đèn :: Hao phí
* Nồi cơm điện: nhiệt làm chín cơm :: Có ích
* Ô tô: nhiệt theo khí thải ra ngoài :: Hao phí
! cùng là nhiệt nhưng ở nồi cơm là có ích, ở quạt là hao phí: phải xét mục đích sử dụng.
@ Hoạt động 2. Bảo toàn năng lượng trong máy
: a) Năng lượng toàn phần cung cấp cho máy bằng [[tổng|hiệu|tích]] năng lượng có ích và năng lượng hao phí.
: b) Vì luôn có hao phí nên năng lượng có ích luôn [[nhỏ hơn|lớn hơn|bằng]] năng lượng toàn phần.
@ Hoạt động 3. Hiệu suất
: a) Hiệu suất là tỉ số giữa năng lượng [[có ích|hao phí|toàn phần]] và năng lượng [[toàn phần|có ích|hao phí]]: $H = \dfrac{W_{ci}}{W_{tp}} \cdot 100\%$.
: b) Tính theo công suất: $H = \dfrac{\mathcal P_{ci}}{\mathcal P_{tp}} \cdot 100\%$, đúng vì hai năng lượng được xét trong [[cùng một thời gian|cùng một quãng đường|hai thời gian khác nhau]].
: c) Hiệu suất đánh giá [[tỉ lệ năng lượng được dùng có ích|tốc độ làm việc|độ lớn của lực]] của máy. Hiệu suất của máy thực luôn [[nhỏ hơn 100%|lớn hơn 100%|bằng 100%]].
: d) Hiệu suất [[không có đơn vị|có đơn vị J|có đơn vị W]].
@@ II. Luyện tập
@ Bài 1. Động cơ nâng hàng
Động cơ điện tiêu thụ 50 kJ điện năng để nâng kiện hàng 200 kg lên cao 20 m, g = 10 m/s².
: a) Năng lượng có ích là [[40 kJ|50 kJ|10 kJ]]. ~~ 200*10*20==40000
: b) Năng lượng hao phí là [[10 kJ|40 kJ|90 kJ]]. ~~ 50-40==10
: c) Hiệu suất của động cơ là [[80%|20%|125%]]. ~~ 40/50==.8
@ Bài 2. So sánh hai bóng đèn
Để cùng phát ra 6 W quang năng, đèn sợi đốt tiêu thụ 60 W, đèn LED tiêu thụ 15 W.
: a) Hiệu suất của đèn sợi đốt là [[10%|40%|90%]], của đèn LED là [[40%|10%|60%]]. ~~ 6/60==.1 and 6/15==.4
: b) Mỗi giờ đèn sợi đốt tỏa ra môi trường lượng nhiệt [[194,4 kJ|54 kJ|21,6 kJ]]. ~~ gan(54*3600/1000,194.4)
@w Bài 3. Trình bày lời giải
Máy bơm có công suất điện 800 W, hiệu suất 75%, bơm nước lên cao 12 m. Tính khối lượng nước bơm được trong 10 phút, g = 10 m/s².
> Công suất có ích: 800 · 0,75 = 600 W.<br>Công có ích trong 600 s: 600 · 600 = 360 000 J.<br>m = A : (gh) = 360 000 : 120 = 3 000 kg, tức 3 m³ nước. ~~ 800*.75*600/120==3000
@@ III. Vận dụng
@w Bài 4. Tiết kiệm năng lượng ở nhà
Nêu ba biện pháp nâng cao hiệu suất sử dụng năng lượng trong gia đình em và giải thích ngắn gọn.
> Ví dụ: thay đèn sợi đốt bằng đèn LED (phần điện năng thành quang năng cao hơn); đun nước đậy nắp, chọn nồi vừa bếp (giảm nhiệt mất ra môi trường); vệ sinh lưới lọc điều hòa, tra dầu quạt (giảm ma sát và cản gió); đóng kín cửa phòng khi bật điều hòa.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Hiệu suất của máy được tính bằng
= tỉ số giữa năng lượng có ích và năng lượng toàn phần
- tỉ số giữa năng lượng hao phí và năng lượng toàn phần ;; tích năng lượng có ích và toàn phần ;; tỉ số giữa năng lượng toàn phần và năng lượng có ích
> $H = \dfrac{W_{ci}}{W_{tp}} \cdot 100\%$.
? Công thức nào <b>sai</b>?
= $H = \dfrac{W_{tp}}{W_{ci}} \cdot 100\%$
- $H = \dfrac{\mathcal P_{ci}}{\mathcal P_{tp}} \cdot 100\%$ ;; $H = \dfrac{W_{ci}}{W_{tp}} \cdot 100\%$ ;; $H = \left(1 - \dfrac{W_{hp}}{W_{tp}}\right) \cdot 100\%$
> Công thức bị đảo ngược, cho kết quả lớn hơn 100%.
? Hiệu suất của một động cơ thực
= luôn nhỏ hơn 1
- luôn lớn hơn 1 ;; luôn bằng 1 ;; có thể lớn hơn 1 nếu máy tốt
> Luôn có năng lượng hao phí.
? Máy nhận 500 J, thực hiện công có ích 350 J. Hiệu suất là
= 70% ~~ 350/5
- 30% ;; 143% ;; 35%
> 350 : 500 = 0,7.
? Cũng dữ kiện máy nhận 500 J, công có ích 350 J thì năng lượng hao phí là
= 150 J ~~ 500-350
- 350 J ;; 850 J ;; 500 J
> 500 − 350 = 150 J.
? Ở quạt điện, năng lượng có ích là
= cơ năng của cánh quạt
- nhiệt tỏa ra ở động cơ ;; âm thanh phát ra ;; điện năng tiêu thụ
> Mục đích của quạt là tạo chuyển động của không khí.
? Ở bàn là điện, nhiệt năng tỏa ra ở đế bàn là là
= năng lượng có ích
- năng lượng hao phí ;; năng lượng toàn phần ;; cơ năng
> Bàn là dùng nhiệt để là quần áo.
? Hiệu suất có đơn vị là
= không có đơn vị (thường viết theo %)
- J ;; W ;; J/s
> Là tỉ số của hai đại lượng cùng loại.
? Động cơ có hiệu suất 90%, công suất tiêu thụ 2 kW. Công suất có ích là
= 1,8 kW ~~ 2*.9
- 0,2 kW ;; 2,2 kW ;; 1,1 kW
> 2 · 0,9 = 1,8 kW.
? Nguyên nhân chủ yếu gây hao phí trong các máy cơ học là
= ma sát
- trọng lực ;; quán tính ;; lực đàn hồi
> Ma sát biến cơ năng thành nhiệt.
? Biện pháp nào làm tăng hiệu suất của máy cơ học?
= Tra dầu mỡ vào các ổ trục
- Làm nhám các bề mặt trượt ;; Tăng tải vượt mức cho phép ;; Bỏ bớt ổ bi
> Giảm ma sát nên giảm hao phí.
? Pin mặt trời nhận 1 000 J năng lượng ánh sáng, tạo ra 180 J điện năng. Hiệu suất là
= 18% ~~ 180/10
- 82% ;; 1,8% ;; 5,6%
> 180 : 1 000 = 0,18.
? Khi nói một động cơ nhiệt có hiệu suất 30%, nghĩa là
= 30% nhiệt lượng nhiên liệu tỏa ra được chuyển thành công có ích
- 30% nhiệt lượng nhiên liệu bị hao phí ;; động cơ chỉ chạy 30% thời gian ;; động cơ có công suất 30 W
> Phần còn lại 70% thải ra môi trường.
? Máy A có hiệu suất 60%, máy B có hiệu suất 80%. Để thực hiện cùng công có ích
= máy A tiêu thụ nhiều năng lượng hơn
- máy B tiêu thụ nhiều năng lượng hơn ;; hai máy tiêu thụ như nhau ;; máy A làm việc nhanh hơn
> W<sub>tp</sub> = W<sub>ci</sub>/H.
? Công có ích 1 200 J, hiệu suất 75%. Năng lượng toàn phần là
= 1 600 J ~~ 1200/.75
- 900 J ;; 1 275 J ;; 1 500 J
> 1 200 : 0,75 = 1 600 J.
?ds Xét hiệu suất.
+ Hiệu suất càng cao thì tỉ lệ hao phí càng nhỏ. > Tỉ lệ hao phí bằng 100% − H.
- Máy có công suất lớn thì hiệu suất lớn. > Công suất và hiệu suất là hai đại lượng khác nhau.
+ Có thể tính hiệu suất theo công suất. > Vì cùng thời gian.
- Nếu hiệu suất 40% thì năng lượng hao phí nhỏ hơn năng lượng có ích. > Hao phí 60% > 40%.
?ds Bếp điện tiêu thụ 600 kJ, nước nhận được 480 kJ nhiệt.
+ Hiệu suất của bếp là 80%. > 480 : 600. ~~ 480/600==.8
+ Nhiệt hao phí là 120 kJ. > 600 − 480. ~~ 600-480==120
- Hao phí là do điện năng bị mất đi, không chuyển thành dạng nào. > Chuyển thành nhiệt làm nóng ấm và không khí.
+ Đậy nắp ấm làm hiệu suất tăng. > Giảm nhiệt thoát ra và giảm bay hơi.
?ds Động cơ điện công suất 1 500 W (điện), hiệu suất 80%.
+ Công suất có ích là 1 200 W. > 1 500 · 0,8. ~~ 1500*.8==1200
+ Mỗi giây có 300 J chuyển thành nhiệt và các dạng hao phí khác. > 1 500 − 1 200.
- Trong 1 phút động cơ thực hiện công có ích 90 kJ. > 1 200 · 60 = 72 kJ. ~~ 1200*60==90000
- Muốn công suất có ích 1 500 W thì động cơ cần tiêu thụ 1 800 W. > 1 500 : 0,8 = 1 875 W. ~~ gan(1500/.8,1800)
?so Máy nhận 2 400 J, hao phí 600 J. Tính hiệu suất theo %. | 1800/2400*100 | %
> W<sub>ci</sub> = 1 800 J; H = 1 800 : 2 400 = 75%.
?so Động cơ có công suất có ích 540 W, hiệu suất 90%. Tính công suất tiêu thụ. | 540/.9 | W
> 540 : 0,9 = 600 W.
?tl Định nghĩa hiệu suất, viết công thức theo năng lượng và theo công suất. Vì sao hiệu suất của máy luôn nhỏ hơn 100%?
> Hiệu suất là tỉ số giữa năng lượng có ích và năng lượng toàn phần: $H = \dfrac{W_{ci}}{W_{tp}} \cdot 100\% = \dfrac{\mathcal P_{ci}}{\mathcal P_{tp}} \cdot 100\%$.<br>Khi máy hoạt động luôn có ma sát, tỏa nhiệt, tiếng ồn… nên một phần năng lượng thành hao phí, W<sub>ci</sub> < W<sub>tp</sub>.
?tl Nêu năng lượng có ích và năng lượng hao phí khi dùng: máy giặt, tivi, ô tô.
> Máy giặt: có ích là cơ năng quay lồng giặt (và nhiệt nếu giặt nước nóng); hao phí là nhiệt ở động cơ, tiếng ồn.<br>Tivi: có ích là quang năng, năng lượng âm; hao phí là nhiệt.<br>Ô tô: có ích là cơ năng của xe; hao phí là nhiệt theo khí thải, nước làm mát, ma sát, tiếng ồn.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Động cơ công suất tiêu thụ 5 kW nâng vật 800 kg lên cao 15 m trong 30 s, g = 10 m/s². Hiệu suất của động cơ là
= 80% ~~ 8000*15/30/5000*100
- 75% ;; 60% ;; 125%
> 𝒫<sub>ci</sub> = 120 000 : 30 = 4 000 W.
? Kéo vật 50 kg lên cao 2 m bằng mặt phẳng nghiêng dài 5 m với lực kéo 250 N, g = 10 m/s². Hiệu suất của mặt phẳng nghiêng là
= 80% ~~ 1000/1250*100
- 40% ;; 50% ;; 125%
> A<sub>ci</sub> = 1 000 J; A<sub>tp</sub> = 1 250 J.
? Nhà máy thủy điện có mỗi giây 100 m³ nước đổ từ độ cao 50 m, hiệu suất 85%, D = 1 000 kg/m³, g = 10 m/s². Công suất phát điện là
= 42,5 MW ~~ 1e5*10*50*.85/1e6
- 50 MW ;; 58,8 MW ;; 4,25 MW
> Công suất nước 50 MW; 50 · 0,85 = 42,5 MW.
? Động cơ xăng hiệu suất 25%, mỗi lít xăng tỏa 32 MJ. Công có ích từ 1 lít xăng là
= 8 MJ ~~ 32*.25
- 24 MJ ;; 128 MJ ;; 32 MJ
> 32 · 0,25 = 8 MJ.
? Ô tô chạy đều với lực cản 500 N, đi 100 km, hiệu suất động cơ 25%, xăng tỏa 32 MJ mỗi lít. Lượng xăng tiêu thụ là
= 6,25 lít ~~ 500*1e5/.25/32e6
- 1,56 lít ;; 25 lít ;; 12,5 lít
> A = 50 MJ; W<sub>tp</sub> = 200 MJ; 200 : 32 = 6,25 lít.
? Hai máy ghép nối tiếp có hiệu suất 80% và 90% (đầu ra máy một là đầu vào máy hai). Hiệu suất chung là
= 72% ~~ .8*.9*100
- 85% ;; 170% ;; 80%
> 0,8 · 0,9 = 0,72.
? Nhìn bảng, thiết bị có hiệu suất lớn nhất là
{{bang("Thiết bị|Công suất toàn phần (W)|Công suất có ích (W);;Máy 1|200|150;;Máy 2|500|400;;Máy 3|1 000|700;;Máy 4|80|56")}}
= máy 2
- máy 1 ;; máy 3 ;; máy 4
> Lần lượt 75%, 80%, 70%, 70%. ~~ 400/500>150/200>700/1000
? Ròng rọc dùng kéo vật nặng 300 N lên cao 4 m với lực kéo 200 N, dây kéo đi 8 m. Hiệu suất là
= 75% ~~ 1200/1600*100
- 67% ;; 150% ;; 50%
> A<sub>ci</sub> = 1 200 J; A<sub>tp</sub> = 1 600 J.
? Cơ thể người khi đạp xe có hiệu suất khoảng 20%. Để tạo công suất cơ học 100 W, cơ thể cần chuyển hóa năng lượng với công suất
= 500 W ~~ 100/.2
- 20 W ;; 120 W ;; 2 000 W
> 100 : 0,2 = 500 W, phần lớn thành nhiệt nên người nóng lên.
? Một động cơ thang máy hiệu suất 75% đưa 600 kg lên đều với tốc độ 2 m/s, g = 10 m/s². Công suất điện cần cung cấp là
= 16 kW ~~ 6000*2/.75/1000
- 12 kW ;; 9 kW ;; 15 kW
> 𝒫<sub>ci</sub> = 12 kW; 12 : 0,75 = 16 kW.
?ds Máy bơm công suất điện 1,5 kW, bơm 18 m³ nước lên bể cao 20 m trong 1 giờ, g = 10 m/s², D = 1 000 kg/m³.
+ Công có ích là 3,6 MJ. > 18 000 · 10 · 20 = 3 600 000 J. ~~ 18000*200==3600000
+ Công suất có ích là 1 000 W. > 3 600 000 : 3 600. ~~ 3600000/3600==1000
- Hiệu suất của máy là 75%. > 1 000 : 1 500 ≈ 66,7%. ~~ gan(1000/1500,.75)
+ Điện năng tiêu thụ là 1,5 kWh. > 1,5 kW · 1 h.
?ds Dùng đèn LED 10 W (hiệu suất 40%) thay đèn sợi đốt 50 W (hiệu suất 8%).
+ Hai đèn phát ra quang năng như nhau. > 10 · 0,4 = 4 W; 50 · 0,08 = 4 W. ~~ gan(4,50*.08)
+ Mỗi giờ tiết kiệm 0,04 kWh. > 40 W · 1 h. ~~ gan(.04,(50-10)/1000)
- Công suất hao phí của đèn LED là 4 W. > 10 − 4 = 6 W. ~~ 10-4==4
+ Thắp 5 giờ mỗi ngày, 30 ngày tiết kiệm 6 kWh. > 0,04 · 150. ~~ gan(.04*150,6)
?so Cần cẩu hiệu suất 80% nâng vật 1 000 kg lên cao 8 m, g = 10 m/s². Tính năng lượng toàn phần theo kJ. | 1000*10*8/.8/1000 | kJ
> W<sub>ci</sub> = 80 kJ; 80 : 0,8 = 100 kJ.
?so Tấm pin mặt trời 2 m² nhận công suất ánh sáng 900 W mỗi m², hiệu suất 20%. Tính công suất điện. | 2*900*.2 | W
> 1 800 · 0,2 = 360 W.
?so Đưa vật 60 kg lên cao 1,5 m bằng ván nghiêng dài 4 m, hiệu suất 90%, g = 10 m/s². Tính lực kéo song song ván. | 600*1.5/.9/4 | N
> A<sub>tp</sub> = 900 : 0,9 = 1 000 J; F = 1 000 : 4 = 250 N.
?so Bếp gas truyền cho nước 630 kJ, hiệu suất 45%. Gas tỏa bao nhiêu kJ? | 630/.45 | kJ
> 630 : 0,45 = 1 400 kJ.
?tl Kéo đều thùng 40 kg lên ván nghiêng dài 3 m, cao 1,2 m, hệ số ma sát trượt 0,1, g = 10 m/s². Tính lực kéo (song song ván) và hiệu suất.
> sin α = 0,4; cos α = √(1 − 0,16) ≈ 0,917.<br>F = mg(sin α + μ cos α) = 400 · (0,4 + 0,0917) ≈ 196,7 N.<br>A<sub>tp</sub> = 196,7 · 3 ≈ 590 J; A<sub>ci</sub> = 400 · 1,2 = 480 J; H ≈ 81,4%. ~~ gan(480/(3*400*(.4+.1*sqrt(.84))),.814)
?tl Một gia đình dùng máy bơm 600 W, hiệu suất 70% để bơm 2 m³ nước lên bể cao 10,5 m, g = 10 m/s². Tính thời gian bơm và điện năng tiêu thụ theo kWh.
> A<sub>ci</sub> = 2 000 · 10 · 10,5 = 210 000 J; 𝒫<sub>ci</sub> = 420 W; t = 500 s (8 phút 20 giây).<br>Điện năng: 600 · 500 = 300 000 J ≈ 0,083 kWh. ~~ 210000/420==500 and gan(300000/3.6e6,.083,.02)
# nc | Bài tập vận dụng | Nâng cao | 35
? Thả quả bóng từ 2 m, bóng nảy lên 1,5 m. Coi năng lượng có ích là cơ năng còn lại sau va chạm, hiệu suất của một lần nảy là
= 75% ~~ 1.5/2*100
- 25% ;; 133% ;; 87%
> mgh'/mgh = 1,5 : 2.
? Một xe điện có hiệu suất chung 80%, một xe xăng 20%. Cùng đi một quãng đường với lực cản như nhau, năng lượng xe xăng tiêu thụ so với xe điện gấp
= 4 lần ~~ .8/.2
- 1,6 lần ;; 0,25 lần ;; 6 lần
> W<sub>tp</sub> tỉ lệ nghịch với H.
? Hiệu suất của mặt phẳng nghiêng góc α, hệ số ma sát trượt μ (kéo đều song song mặt nghiêng) là
= $\dfrac{1}{1 + \mu\cot\alpha}$
- $1 - \mu$ ;; $\dfrac{1}{1 + \mu\tan\alpha}$ ;; $\dfrac{\sin\alpha}{\mu}$
> H = mg sin α : (mg sin α + μmg cos α). Chia tử và mẫu cho sin α.
? Tàu điện công suất kéo 300 kW từ động cơ hiệu suất 90%, đường dây truyền tải hiệu suất 95%. Công suất điện phải cấp vào đầu đường dây là
= 351 kW ~~ 300/.9/.95
- 316 kW ;; 257 kW ;; 333 kW
> 300 : (0,9 · 0,95) ≈ 350,9 kW.
?ds Ô tô chạy 72 km/h trên đường ngang, lực cản 700 N, tiêu thụ 7 lít xăng mỗi 100 km; 1 lít xăng tỏa 32 MJ.
+ Công suất có ích là 14 kW. > 700 · 20. ~~ 700*20==14000
+ Công thắng lực cản trên 100 km là 70 MJ. > 700 · 100 000. ~~ 700*100000==70000000
- Hiệu suất của xe khoảng 40%. > 70 : 224 ≈ 31%. ~~ gan(70/224,.4)
+ Mỗi 100 km có khoảng 154 MJ hao phí. > 224 − 70. ~~ 7*32-70==154
?so Một máy tời hiệu suất 60% dùng động cơ 2 kW kéo đều vật 300 kg lên thẳng đứng, g = 10 m/s². Tính tốc độ kéo theo m/s. | 2000*.6/3000 | m/s
> v = 1 200 : 3 000 = 0,4 m/s.
?so Xe máy 120 kg (cả người) tăng tốc từ nghỉ đến 10 m/s, động cơ tiêu thụ nhiên liệu tỏa 30 kJ. Tính hiệu suất theo % (năng lượng có ích là động năng của xe). | .5*120*100/30000*100 | %
> W<sub>đ</sub> = 6 000 J; 6 : 30 = 20%.
?tl Trên nhãn một máy bơm ghi "1 HP, đẩy cao 30 m, lưu lượng tối đa 50 lít/phút". Tính công suất có ích nếu máy bơm đúng 50 lít mỗi phút lên 30 m và hiệu suất tương ứng (1 HP = 746 W, g = 10 m/s²). Nhận xét.
> Mỗi phút nâng 50 kg lên 30 m: A = 15 000 J; 𝒫<sub>ci</sub> = 250 W; H = 250 : 746 ≈ 33,5%.<br>Nhận xét: hiệu suất không cao do hao phí ở động cơ, ma sát nước trong ống; thực tế lưu lượng tối đa và độ cao tối đa thường không đạt được cùng lúc nên hiệu suất thực còn thấp hơn. ~~ gan(250/746,.335)
?tl Có người quảng cáo một "động cơ vĩnh cửu" chạy mãi không cần cung cấp năng lượng mà vẫn sinh công. Dùng kiến thức của bài để phản bác.
> Theo định luật bảo toàn năng lượng, máy không thể tạo ra công mà không nhận năng lượng. Mọi máy thực đều có ma sát và tỏa nhiệt nên H < 100%; nếu không được cấp thêm năng lượng thì cơ năng của máy giảm dần và máy dừng. Vì vậy động cơ như quảng cáo không thể tồn tại.
""")
