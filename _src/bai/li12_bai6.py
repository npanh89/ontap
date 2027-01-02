from li12 import bai
B = bai(6, "Nhiệt hóa hơi riêng", "💨", """
🧮 | Hệ thức Q = Lm | Nhiệt lượng làm chất lỏng hóa hơi hoàn toàn
💧 | Nhiệt hóa hơi riêng | Ý nghĩa, đơn vị J/kg
🏃 | Ứng dụng | Đổ mồ hôi, nồi hấp, máy lạnh
🔬 | Thực hành | Đo nhiệt hóa hơi riêng của nước
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm nhiệt hóa hơi riêng
: a) Khi nước đang sôi, nước vẫn nhận nhiệt nhưng nhiệt độ [[không đổi|tăng|giảm]]. Nhiệt lượng này dùng để [[chuyển nước từ thể lỏng sang thể hơi|tăng động năng trung bình của phân tử nước]].
: b) Hệ thức: Q = [[Lm|L/m|λm]], trong đó L là [[nhiệt hóa hơi riêng|nhiệt nóng chảy riêng|nhiệt dung riêng]].
: c) Nhiệt hóa hơi riêng của một chất lỏng là nhiệt lượng cần để làm [[1 kg|1 lít|1 g]] chất lỏng đó hóa hơi hoàn toàn ở [[nhiệt độ xác định|nhiệt độ bất kì]].
: d) Đơn vị của L là [[J/kg|J/(kg·K)|W/kg]].
@ Hoạt động 2. Hiểu số liệu
: a) Nước ở 100 °C có L = 2,26·10⁶ J/kg: làm 1 kg nước ở 100 °C hóa hơi hoàn toàn cần [[2,26·10⁶ J|2,26·10³ J|4200 J]].
: b) Nhiệt lượng này gấp khoảng [[5,4|54|0,54]] lần nhiệt lượng làm 1 kg nước nóng từ 0 °C lên 100 °C. ## abs(2.26e6/4.2e5-5.4)<.05
: c) Khi 1 kg hơi nước 100 °C ngưng tụ thành nước 100 °C, nó [[tỏa ra|thu vào]] nhiệt lượng [[2,26·10⁶ J|4,2·10⁵ J|3,34·10⁵ J]].
@ Hoạt động 3. Các giai đoạn đun nước đá thành hơi
{{do_thi2([(DO, "", [(0, -20), (1, 0), (3, 0), (5, 100), (9, 100), (10, 120)])], "thời gian", "t (°C)", (0, 10, 2), (-40, 140, 20))}}
% Q = mcΔT | Q = λm | Q = Lm
* Nước đá nóng từ −20 °C lên 0 °C :: Q = mcΔT
* Nước đá tan ở 0 °C :: Q = λm
* Nước nóng từ 0 °C lên 100 °C :: Q = mcΔT
* Nước sôi, hóa hơi ở 100 °C :: Q = Lm
@ Hoạt động 4. Thực hành đo nhiệt hóa hơi riêng của nước
{{do_thi2([(DO, "", [(0, 120), (100, 119.3), (700, 115.1)])], "τ (s)", "m (g)", (0, 800, 100), (114, 121, 1), diem=[(200, 118.6, "P"), (600, 115.8, "Q")])}}
: a) Đặt nhiệt lượng kế có dây điện trở lên cân, đun cho nước sôi, không đậy nắp. Khối lượng nước [[giảm dần|tăng dần|không đổi]] theo thời gian vì nước [[hóa hơi|ngưng tụ|đông đặc]].
: b) Chọn hai điểm P, Q trên đường thẳng: L = P̄(τ_Q − τ_P) chia cho [[m_P − m_Q|m_P + m_Q|τ_Q]], với P̄ là công suất trung bình.
: c) Theo đồ thị, từ 200 s đến 600 s khối lượng nước giảm [[2,8 g|4,9 g|118,6 g]]. ## abs(118.6-115.8-2.8)<1e-9
: d) Nếu P̄ = 16 W thì L ≈ [[2,29·10⁶ J/kg|2,29·10³ J/kg|1,31·10⁶ J/kg]]. ## abs(16*400/2.8e-3-2.29e6)<1e4
! nhiệt hóa hơi riêng của nước rất lớn, nên nước bay hơi mang theo rất nhiều nhiệt; hơi nước 100 °C gây bỏng nặng hơn nước sôi 100 °C.
@@ II. Vận dụng
@w Hoạt động 5. Mồ hôi của vận động viên
Một vận động viên chạy marathon tiêu hao năng lượng 11 000 kJ, trong đó khoảng 80% chuyển thành nhiệt và được thải ra nhờ bay hơi mồ hôi. Ở nhiệt độ cơ thể, nhiệt hóa hơi riêng của nước là 2,45·10⁶ J/kg. Ước tính khối lượng nước cơ thể mất đi.
> Nhiệt thải ra: 0,8 · 11 000 = 8800 kJ = 8,8·10⁶ J. Khối lượng nước bay hơi: 8,8·10⁶ : 2,45·10⁶ ≈ 3,6 kg, tức khoảng 3,6 lít. Vì vậy vận động viên phải uống bù nước.
@w Hoạt động 6. Bỏng hơi nước
So sánh nhiệt lượng tỏa ra khi 10 g hơi nước 100 °C và 10 g nước 100 °C cùng nguội đến 37 °C trên da. Rút ra lưu ý an toàn.
> Nước: 0,01 · 4200 · 63 = 2646 J. Hơi nước: thêm phần ngưng tụ 0,01 · 2,26·10⁶ = 22 600 J, tổng 25 246 J, gấp khoảng 9,5 lần. Vì vậy cần tránh hơi nước khi mở nắp nồi, mở van nồi áp suất.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Nhiệt lượng cần để làm khối lượng m chất lỏng hóa hơi hoàn toàn ở nhiệt độ sôi là
= $Q=Lm$.
- $Q=\dfrac{L}{m}$.
- $Q=mc\Delta T$.
- $Q=\lambda m$.
> L là nhiệt hóa hơi riêng của chất lỏng.
? Đơn vị của nhiệt hóa hơi riêng là
= J/kg.
- J/(kg·K).
- J·kg.
- J/s.
> L = Q/m.
? Nhiệt hóa hơi riêng của nước ở 100 °C là 2,26·10⁶ J/kg có nghĩa là
= 1 kg nước ở 100 °C cần 2,26·10⁶ J để hóa hơi hoàn toàn.
- 1 kg nước cần 2,26·10⁶ J để nóng lên đến 100 °C.
- 1 kg nước tỏa 2,26·10⁶ J khi hóa hơi.
- mỗi kilôgam nước chứa 2,26·10⁶ J.
> Hóa hơi là quá trình thu nhiệt.
? Nhiệt lượng làm 0,2 kg nước ở 100 °C hóa hơi hoàn toàn (L = 2,26·10⁶ J/kg) là
= 452 kJ. ## .2*2260
- 2260 kJ.
- 84 kJ.
- 11 300 kJ.
> 0,2 · 2,26·10⁶ = 4,52·10⁵ J.
? Khi chất lỏng đang sôi ở áp suất không đổi, nhiệt lượng cung cấp cho nó
= làm tăng thế năng tương tác giữa các phân tử, không làm tăng nhiệt độ.
- làm tăng động năng trung bình của phân tử.
- không có tác dụng gì.
- làm giảm nội năng của chất.
> Năng lượng dùng để thắng lực hút phân tử và cho hơi dãn nở.
? Khi hơi nước ngưng tụ thành nước ở cùng nhiệt độ thì
= tỏa nhiệt lượng Lm.
- thu nhiệt lượng Lm.
- không trao đổi nhiệt.
- tỏa nhiệt lượng λm.
> Quá trình ngược của hóa hơi.
? Cồn xoa lên da gây cảm giác mát vì
= cồn bay hơi nhanh và thu nhiệt từ da.
- cồn có nhiệt độ thấp hơn da nhiều.
- cồn phản ứng với da.
- cồn đông đặc trên da.
> Hóa hơi cần thu nhiệt.
? Nhiệt hóa hơi riêng của một chất lỏng phụ thuộc vào
= bản chất của chất và nhiệt độ hóa hơi.
- khối lượng chất lỏng.
- thể tích bình chứa.
- thời gian đun.
> Ví dụ nước ở 37 °C có L khoảng 2,4·10⁶ J/kg, lớn hơn ở 100 °C.
? Trong thí nghiệm đo nhiệt hóa hơi riêng của nước, nhiệt lượng cung cấp cho nước được tính bằng
= tích của công suất dây điện trở và thời gian.
- tích của khối lượng và nhiệt độ.
- tích của nhiệt dung riêng và khối lượng.
- số chỉ của cân.
> Q = P̄·Δτ.
? Trong thí nghiệm đo nhiệt hóa hơi riêng của nước, khối lượng nước hóa hơi được xác định bằng
= độ giảm số chỉ của cân.
- thể tích hơi bay lên.
- độ tăng nhiệt độ của nước.
- số chỉ của oát kế.
> Nhiệt lượng kế đặt trên cân, không đậy nắp để hơi thoát ra.
? 3 kg chất lỏng ở nhiệt độ sôi hóa hơi hết khi nhận 2,7·10⁶ J. Nhiệt hóa hơi riêng của chất là
= 0,9·10⁶ J/kg. ## 2.7e6/3
- 8,1·10⁶ J/kg.
- 2,7·10⁶ J/kg.
- 1,1·10⁶ J/kg.
> 2,7·10⁶ : 3 = 0,9·10⁶ J/kg.
? Nhiệt lượng để 1 kg nước 100 °C hóa hơi hết so với nhiệt lượng để 1 kg nước đá 0 °C tan hết thì
= lớn hơn khoảng 6,8 lần. ## 2.26e6/3.34e5
- bằng nhau.
- nhỏ hơn khoảng 6,8 lần.
- lớn hơn khoảng 2 lần.
> 2,26·10⁶ : 3,34·10⁵ ≈ 6,8.
? Nhiệt lượng để biến m kilôgam nước ở nhiệt độ t thành hơi ở 100 °C là
= $Q=mc(100-t)+Lm$.
- $Q=mc(100-t)$.
- $Q=Lm$.
- $Q=mc(100-t)-Lm$.
> Gồm đun nóng nước đến 100 °C và hóa hơi.
? Nồi hấp tiệt trùng dụng cụ y tế dùng hơi nước nóng vì hơi nước
= khi ngưng tụ trên dụng cụ sẽ truyền cho dụng cụ nhiệt lượng lớn.
- có nhiệt độ rất thấp.
- không truyền nhiệt.
- thu nhiệt khi ngưng tụ.
> Nhiệt ngưng tụ lớn cùng nhiệt độ cao (trên 120 °C ở áp suất cao) tiêu diệt vi khuẩn.
?ds Xét 0,5 kg nước ở 100 °C, L = 2,26·10⁶ J/kg.
+ Cần 1,13 MJ để nước hóa hơi hoàn toàn. > 0,5 · 2,26 = 1,13 MJ. ## abs(.5*2.26-1.13)<1e-9
- Khi cung cấp 452 kJ thì một nửa lượng nước hóa hơi. > 452 : 2260 = 0,2 kg, chưa đến một nửa. ## 452/2260==.25
+ Trong khi sôi, nhiệt độ của nước giữ ở 100 °C (áp suất 1 atm). > Nhiệt độ không đổi khi sôi.
- Hơi nước ở 100 °C có nội năng nhỏ hơn cùng khối lượng nước ở 100 °C. > Hơi có nội năng lớn hơn do đã thu nhiệt.
?ds Xét sự bay hơi của mồ hôi.
+ Mồ hôi bay hơi lấy nhiệt từ cơ thể. > Giúp giữ thân nhiệt ổn định.
- Trời càng ẩm thì mồ hôi bay hơi càng nhanh. > Độ ẩm cao làm bay hơi chậm, ta thấy oi bức.
+ Ở 37 °C nước vẫn hóa hơi được. > Bay hơi xảy ra ở mọi nhiệt độ.
- Nước phải đạt 100 °C mới thu nhiệt để hóa hơi. > Bay hơi ở nhiệt độ nào cũng thu nhiệt.
?ds So sánh ba quá trình của 1 kg nước: (1) nước đá 0 °C tan hết, (2) nước nóng từ 0 °C lên 100 °C, (3) nước 100 °C hóa hơi hết.
+ Quá trình (3) cần nhiều nhiệt lượng nhất. > 2260 kJ.
+ Quá trình (2) cần 420 kJ. > 4200 · 100 = 420 000 J. ## 4200*100==420000
- Quá trình (1) cần nhiều nhiệt lượng hơn quá trình (2). > 334 kJ nhỏ hơn 420 kJ. ## 334>420
- Trong cả ba quá trình nhiệt độ đều tăng. > Chỉ quá trình (2) nhiệt độ tăng.
?tl Nêu định nghĩa nhiệt hóa hơi riêng, đơn vị và công thức tính nhiệt lượng làm hóa hơi hoàn toàn chất lỏng.
> Nhiệt hóa hơi riêng L của một chất lỏng là nhiệt lượng cần để làm 1 kg chất lỏng đó hóa hơi hoàn toàn ở nhiệt độ xác định. Đơn vị J/kg. Q = Lm, với m là khối lượng chất lỏng hóa hơi (kg).
?tl Trình bày các bước đo nhiệt hóa hơi riêng của nước bằng nhiệt lượng kế có dây điện trở đặt trên cân và cách xử lí số liệu.
> Đổ nước nóng vào nhiệt lượng kế sao cho dây điện trở ngập, đặt lên cân, mở nắp, nối dây điện trở với nguồn qua oát kế. Đun đến khi nước sôi, bắt đầu ghi khối lượng m, thời gian τ và công suất P sau mỗi khoảng thời gian bằng nhau. Vẽ đồ thị m theo τ, được đường gần thẳng đi xuống. Chọn hai điểm P, Q trên đường, tính L = P̄(τ_Q − τ_P) : (m_P − m_Q). Lưu ý an toàn điện và tránh bỏng do nước sôi, hơi nước.
# lt | Luyện tập: tính nhiệt lượng hóa hơi | Trung bình | 45
? Nhiệt lượng làm 10 kg nước ở 25 °C chuyển thành hơi ở 100 °C (c = 4200 J/(kg·K), L = 2,26·10⁶ J/kg) là
= 25,75 MJ. ## (10*4200*75+22.6e6)/1e6
- 22,60 MJ.
- 3,15 MJ.
- 19,45 MJ.
> 10 · 4200 · 75 + 10 · 2,26·10⁶ = 3,15·10⁶ + 22,6·10⁶ = 25,75·10⁶ J.
? Ấm điện 1500 W đang đun nước sôi, toàn bộ nhiệt dùng để hóa hơi nước. Sau 113 s khối lượng nước giảm
= 75 g. ## 1500*113/2.26e6*1000
- 113 g.
- 150 g.
- 7,5 g.
> 1500 · 113 : 2,26·10⁶ = 0,075 kg.
? Trong thí nghiệm đo L: P̄ = 15,2 W, sau 500 s khối lượng nước giảm 3,4 g. Giá trị L đo được gần bằng
= 2,24·10⁶ J/kg. ## 15.2*500/3.4e-3
- 2,24·10³ J/kg.
- 2,58·10⁶ J/kg.
- 4,47·10⁶ J/kg.
> 15,2 · 500 : 0,0034 ≈ 2,24·10⁶ J/kg.
? Trong thí nghiệm đo L, nếu một phần nhiệt của dây điện trở truyền ra môi trường mà không tính đến thì giá trị L thu được
= lớn hơn giá trị thật.
- nhỏ hơn giá trị thật.
- đúng bằng giá trị thật.
- không xác định được.
> Khối lượng hóa hơi ít hơn nên tỉ số P̄Δτ/Δm lớn hơn.
? Dẫn 50 g hơi nước 100 °C vào bình nước lạnh, hơi ngưng tụ rồi nguội đến 40 °C. Nhiệt lượng hơi nước tỏa ra là
= 125,6 kJ. ## (.05*2.26e6+.05*4200*60)/1000
- 113,0 kJ.
- 12,6 kJ.
- 100,4 kJ.
> 0,05 · 2,26·10⁶ + 0,05 · 4200 · 60 = 113 000 + 12 600 = 125 600 J.
? Dẫn hơi nước 100 °C vào 2 kg nước 20 °C để nước nóng lên 50 °C. Khối lượng hơi cần dùng gần bằng
= 0,102 kg. ## 2*4200*30/(2.26e6+4200*50)
- 0,112 kg.
- 0,250 kg.
- 0,060 kg.
> m(2,26·10⁶ + 4200 · 50) = 2 · 4200 · 30 nên m = 252 000 : 2 470 000 ≈ 0,102 kg.
? Nhiệt hóa hơi riêng của rượu là 0,9·10⁶ J/kg. Với nhiệt lượng làm 1 kg nước 100 °C hóa hơi hết, khối lượng rượu ở nhiệt độ sôi hóa hơi được là
= 2,5 kg. ## 2.26/.9
- 0,4 kg.
- 1,0 kg.
- 2,0 kg.
> 2,26 : 0,9 ≈ 2,5 kg.
? Hai nồi nước giống nhau đang sôi trên hai bếp, bếp A có công suất gấp đôi bếp B. Nhận xét đúng là
= nhiệt độ nước trong hai nồi như nhau, nước ở nồi A cạn nhanh gấp đôi.
- nước ở nồi A nóng gấp đôi nồi B.
- nước ở hai nồi cạn như nhau.
- nước ở nồi A nóng hơn nhưng cạn chậm hơn.
> Tốc độ hóa hơi P/L tỉ lệ với công suất, nhiệt độ sôi như nhau. Vì vậy khi nước đã sôi nên giảm lửa.
? Chưng cất rượu (sôi ở 78 °C) ra khỏi nước dựa trên
= nhiệt độ sôi của rượu thấp hơn của nước nên rượu hóa hơi trước, sau đó ngưng tụ lại.
- rượu có nhiệt nóng chảy riêng lớn hơn nước.
- rượu nặng hơn nước.
- rượu không hóa hơi.
> Hơi thoát ra chứa nhiều rượu, qua ống làm lạnh thì ngưng tụ.
? Trong máy lạnh, chất làm lạnh lấy nhiệt từ phòng khi nó
= hóa hơi ở dàn lạnh.
- ngưng tụ ở dàn lạnh.
- hóa hơi ở dàn nóng.
- đông đặc ở dàn lạnh.
> Hóa hơi thu nhiệt trong phòng, sau đó ngưng tụ tỏa nhiệt ở dàn nóng ngoài trời.
? Đồ thị khối lượng nước đang sôi theo thời gian như hình. Công suất hữu ích làm nước hóa hơi là{{do_thi2([(XA, "", [(0, 500), (600, 380)])], "τ (s)", "m (g)", (0, 700, 100), (300, 540, 40))}}
= 452 W. ## .12*2.26e6/600
- 226 W.
- 904 W.
- 120 W.
> Mỗi 600 s hóa hơi 120 g: P = 0,12 · 2,26·10⁶ : 600 = 452 W.
? Một người tiết mồ hôi, mỗi giờ 0,3 kg nước bay hơi khỏi da, L = 2,42·10⁶ J/kg. Công suất tỏa nhiệt nhờ bay hơi là
= 202 W. ## .3*2.42e6/3600
- 726 W.
- 80 W.
- 121 W.
> 0,3 · 2,42·10⁶ : 3600 ≈ 202 W.
?ds Một nhóm đo nhiệt hóa hơi riêng của nước, kết quả như đồ thị, công suất trung bình 18 W.{{do_thi2([(DO, "", [(0, 150), (800, 143.6)])], "τ (s)", "m (g)", (0, 900, 100), (142, 151, 1))}}
+ Sau 800 s có 6,4 g nước hóa hơi. > 150 − 143,6 = 6,4. ## abs(150-143.6-6.4)<1e-9
+ Nhiệt lượng cung cấp trong 800 s là 14,4 kJ. > 18 · 800 = 14 400 J. ## 18*800==14400
- Giá trị đo được là 2,00·10⁶ J/kg. > 14 400 : 0,0064 = 2,25·10⁶ J/kg. ## abs(14400/.0064-2e6)<1e4
- Nên đậy kín nắp bình để giảm hao phí nhiệt. > Nếu đậy kín, hơi không thoát ra nên không đo được khối lượng hóa hơi.
?ds Đun 1 kg nước từ 20 °C bằng bếp có công suất có ích 800 W.
+ Thời gian đun đến sôi là 420 s. > 1 · 4200 · 80 : 800 = 420 s. ## 4200*80/800==420
+ Sau khi sôi, mỗi phút có khoảng 21 g nước hóa hơi. > 800 · 60 : 2,26·10⁶ ≈ 0,0212 kg. ## abs(48000/2.26e6*1000-21.2)<.1
- Để nước cạn hết cần thêm 420 s. > Cần 2,26·10⁶ : 800 = 2825 s. ## 2.26e6/800==420
- Sau khi sôi, nhiệt độ nước tiếp tục tăng đều. > Giữ ở 100 °C.
?ds Phun sương làm mát ngoài trời: mỗi phút phun 0,2 kg nước và nước bay hơi hết, L = 2,43·10⁶ J/kg.
+ Mỗi phút nước lấy đi 486 kJ. > 0,2 · 2430 = 486. ## abs(.2*2430-486)<1e-9
+ Công suất làm mát là 8,1 kW. > 486 000 : 60 = 8100 W. ## 486000/60==8100
- Trời càng ẩm, hệ thống càng hiệu quả. > Độ ẩm cao thì nước khó bay hơi.
- Không khí được làm mát vì nước ngưng tụ thu nhiệt. > Vì nước bay hơi thu nhiệt; ngưng tụ thì tỏa nhiệt.
?so Cần bao nhiêu kilôjun để làm 150 g nước ở 100 °C hóa hơi hoàn toàn? Lấy L = 2,26·10⁶ J/kg. | 339 | kJ
> 0,15 · 2,26·10⁶ = 339 000 J = 339 kJ.
?so Một nồi chứa 2 kg nước 30 °C. Cần bao nhiêu megajun để đun sôi và làm hóa hơi 0,5 kg nước? c = 4200 J/(kg·K), L = 2,26·10⁶ J/kg (làm tròn đến hàng phần trăm). | round((2*4200*70+.5*2.26e6)/1e6,2) | MJ
> 2 · 4200 · 70 + 0,5 · 2,26·10⁶ = 588 000 + 1 130 000 = 1 718 000 J ≈ 1,72 MJ.
?so Nước đang sôi nhận công suất 565 W. Sau 20 phút, bao nhiêu gam nước hóa hơi? L = 2,26·10⁶ J/kg. | 300 | g
> 565 · 1200 : 2,26·10⁶ = 0,3 kg = 300 g.
?so 20 g hơi nước ở 100 °C ngưng tụ hoàn toàn thành nước ở 100 °C. Nhiệt lượng tỏa ra bao nhiêu kilôjun? | 45.2 | kJ
> 0,02 · 2,26·10⁶ = 45 200 J = 45,2 kJ.
# vd | Vận dụng, nâng cao | Nâng cao | 40
? Quá trình biến 1 kg nước đá −10 °C thành hơi nước 100 °C cần nhiệt lượng (c nước đá 2100, c nước 4200 J/(kg·K), λ = 3,34·10⁵, L = 2,26·10⁶ J/kg)
= 3,035 MJ. ## (21000+3.34e5+4.2e5+2.26e6)/1e6
- 2,594 MJ.
- 2,680 MJ.
- 2,701 MJ.
> 0,021 + 0,334 + 0,420 + 2,260 = 3,035 MJ.
? Khi 1 kg nước hóa hơi ở 100 °C và 1 atm, hơi chiếm 1,67 m³. Phần nhiệt lượng dùng để thực hiện công đẩy không khí xung quanh chiếm khoảng
= 7,5%. ## 1.013e5*1.67/2.26e6*100
- 50%.
- 92,5%.
- 0,75%.
> Công: 1,013·10⁵ · 1,67 ≈ 1,69·10⁵ J; chia cho 2,26·10⁶ J được khoảng 7,5%. Phần còn lại làm tăng nội năng.
? Nhà máy nhiệt điện dùng tháp làm mát, mỗi giây cần thải 226 MJ nhiệt bằng cách cho nước ở 100 °C hóa hơi. Khối lượng nước hóa hơi mỗi giây là
= 100 kg. ## 226/2.26
- 10 kg.
- 226 kg.
- 51 kg.
> 226·10⁶ : 2,26·10⁶ = 100 kg.
? Nồi hơi dùng hơi nước 100 °C để sưởi, nước ngưng quay về ở 80 °C. So với hệ thống dùng nước nóng 100 °C quay về ở 80 °C, mỗi kilôgam tỏa nhiệt nhiều hơn khoảng
= 28 lần. ## (2.26e6+84000)/84000
- 5,4 lần.
- 2 lần.
- 100 lần.
> Nước: 4200 · 20 = 84 kJ. Hơi: 2260 + 84 = 2344 kJ. Tỉ số khoảng 28.
?ds Một bếp cung cấp nhiệt đều. Đun 1 kg nước đá ở 0 °C, sau 6 phút thì tan hết.
+ Công suất có ích khoảng 928 W. > 334 000 : 360 ≈ 928. ## abs(334000/360-928)<1
+ Cần khoảng 7,5 phút nữa để nước đạt 100 °C. > 420 000 : 928 ≈ 453 s. ## abs(420000/928/60-7.5)<.1
- Cần thêm 6 phút nữa để nước sôi hóa hơi hết. > 2,26·10⁶ : 928 ≈ 2435 s, khoảng 41 phút. ## abs(2.26e6/928/60-6)<1
- Nhiệt độ trong bình tăng suốt quá trình từ đầu đến khi cạn. > Không đổi khi tan và khi sôi.
?ds Cho 20 g hơi nước 100 °C vào bình cách nhiệt chứa 200 g nước đá 0 °C. λ = 3,34·10⁵ J/kg, L = 2,26·10⁶ J/kg, c = 4200 J/(kg·K).
+ Nếu ngưng tụ và nguội đến 0 °C, hơi nước tỏa ra 53,6 kJ. > 0,02 · 2,26·10⁶ + 0,02 · 4200 · 100 = 45 200 + 8400. ## abs(45200+8400-53600)<1e-6
- Nước đá tan hết. > Để tan hết cần 66,8 kJ, lớn hơn 53,6 kJ. ## 53.6>66.8
+ Nhiệt độ cuối là 0 °C. > Vẫn còn nước đá.
- Khối lượng nước lỏng cuối cùng khoảng 160 g. > Nước đá tan 53 600 : 334 000 ≈ 0,160 kg, cộng 20 g hơi ngưng tụ là khoảng 180 g. ## abs(53600/334+20-160)<5
?so Cho 0,03 kg hơi nước 100 °C ngưng tụ trong 0,8 kg nước 20 °C. Bỏ qua mất nhiệt, nhiệt độ cuối bằng bao nhiêu độ C (làm tròn đến hàng phần mười)? L = 2,26·10⁶ J/kg, c = 4200 J/(kg·K). | round((.03*2.26e6+.03*4200*100+.8*4200*20)/(.83*4200),1) | °C
> 0,03 · 2,26·10⁶ + 0,03 · 4200(100 − t) = 0,8 · 4200(t − 20), suy ra 3486t = 147 600, t ≈ 42,3 °C.
?so Một nồi áp suất điện 900 W, hiệu suất 80%. Quên tắt khi nước đang sôi, trong nồi có 0,6 kg nước và van xả hơi mở. Sau bao nhiêu phút nước cạn hết (làm tròn đến hàng đơn vị)? L = 2,26·10⁶ J/kg. | round(.6*2.26e6/720/60) | phút
> Công suất có ích 720 W; thời gian 1 356 000 : 720 ≈ 1883 s ≈ 31 phút.
?so Cây xanh thoát hơi nước 120 kg mỗi ngày, L = 2,45·10⁶ J/kg. Một máy lạnh có công suất làm lạnh 3,5 kW chạy liên tục bao nhiêu giờ thì lấy đi nhiệt lượng bằng như vậy (làm tròn đến hàng phần mười)? | round(120*2.45e6/3500/3600,1) | giờ
> 120 · 2,45·10⁶ = 2,94·10⁸ J; 2,94·10⁸ : 3500 = 84 000 s ≈ 23,3 giờ.
?tl Ấm điện 1000 W đun 300 g nước từ 20 °C. Bỏ qua mất nhiệt. a) Sau bao lâu nước sôi? b) Nếu để nước sôi tiếp 2 phút thì còn lại bao nhiêu nước? c = 4200 J/(kg·K), L = 2,26·10⁶ J/kg.
> a) Q = 0,3 · 4200 · 80 = 100 800 J, thời gian 100,8 s. b) Nhiệt lượng trong 2 phút: 1000 · 120 = 120 000 J, làm hóa hơi 120 000 : 2,26·10⁶ ≈ 0,053 kg. Còn lại khoảng 0,247 kg nước. Thực tế thời gian đun lâu hơn vì có nhiệt làm nóng ấm và truyền ra môi trường.
?tl Đề xuất một phương án đơn giản tại nhà để ước lượng nhiệt hóa hơi riêng của nước bằng ấm điện đã biết công suất và cân nhà bếp. Nêu nguyên nhân sai số chính.
> Đổ nước vào ấm, đun đến sôi, mở nắp để ấm không tự ngắt (có người lớn giám sát). Cân nhanh cả ấm và nước được m₁, bật đun sôi tiếp trong thời gian Δτ rồi cân lại được m₂. Tính L = PΔτ : (m₁ − m₂). Sai số: nhiệt truyền ra môi trường, công suất thực khác công suất ghi trên ấm, hơi nước ngưng tụ trở lại, giọt nước bắn ra ngoài, sai số của cân.
""")
