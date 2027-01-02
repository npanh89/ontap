from li12 import bai
B = bai(18, "Ứng dụng hiện tượng cảm ứng điện từ", "🔋", """
🔁 | Máy biến áp | U₁/U₂ = N₁/N₂, tăng hoặc giảm điện áp xoay chiều
🗼 | Truyền tải điện năng | Tăng điện áp để giảm hao phí
🎸 | Đàn ghi ta điện | Dây thép dao động, cuộn cảm ứng phát tín hiệu
🍳 | Dòng điện Foucault | Bếp từ, phanh điện từ
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Máy biến áp
: a) Máy biến áp là thiết bị biến đổi [[điện áp xoay chiều|điện áp một chiều|tần số dòng điện]] mà không làm thay đổi [[tần số|điện áp|cường độ dòng điện]].
: b) Cấu tạo gồm hai cuộn dây có số vòng [[khác nhau|bằng nhau]] quấn trên cùng một lõi [[sắt (thép) kín|nhôm|nhựa]].
: c) Cuộn nối với nguồn điện là cuộn [[sơ cấp|thứ cấp]], cuộn nối với tải tiêu thụ là cuộn [[thứ cấp|sơ cấp]].
: d) Dòng điện xoay chiều ở cuộn sơ cấp tạo ra [[từ thông biến thiên|từ thông không đổi]] trong lõi, làm xuất hiện suất điện động cảm ứng ở cuộn thứ cấp.
@ Hoạt động 2. Công thức máy biến áp lí tưởng
: a) Tỉ số điện áp hiệu dụng: U₁/U₂ = [[N₁/N₂|N₂/N₁|N₁·N₂]].
: b) Bỏ qua hao phí thì công suất hai cuộn [[bằng nhau|khác nhau]], suy ra I₁/I₂ = [[N₂/N₁|N₁/N₂]] (với tải điện trở).
: c) N₁ = 1000 vòng, N₂ = 50 vòng, U₁ = 220 V thì U₂ = [[11 V|4400 V|22 V]], đây là máy [[hạ áp|tăng áp]]. ## 220*50/1000==11
: d) Nếu nối cuộn sơ cấp với nguồn điện không đổi thì điện áp ở cuộn thứ cấp (khi dòng điện đã ổn định) bằng [[0|U₁·N₂/N₁]].
@ Hoạt động 3. Truyền tải điện năng
: a) Công suất hao phí do tỏa nhiệt trên đường dây: [[ΔP = I²·R|ΔP = U·R|ΔP = I/R]].
: b) Với cùng công suất truyền đi P, tăng điện áp thì cường độ dòng điện trên dây [[giảm|tăng|không đổi]], nên hao phí [[giảm|tăng]].
: c) Tăng điện áp nơi truyền đi 10 lần thì hao phí trên dây giảm [[100 lần|10 lần|20 lần]].
: d) Ở đầu đường dây dùng máy [[tăng áp|hạ áp]], ở nơi tiêu thụ dùng máy [[hạ áp|tăng áp]].
@ Hoạt động 4. Một số ứng dụng khác
% cảm ứng trong cuộn dây do dây thép dao động | dòng điện Foucault làm nóng đáy nồi | dòng điện Foucault sinh lực cản | cảm ứng giữa hai cuộn dây đặt gần nhau
* Đàn ghi ta điện :: cảm ứng trong cuộn dây do dây thép dao động
* Bếp từ :: dòng điện Foucault làm nóng đáy nồi
* Phanh điện từ :: dòng điện Foucault sinh lực cản
* Sạc điện không dây :: cảm ứng giữa hai cuộn dây đặt gần nhau
! dòng điện Foucault (dòng điện xoáy) là dòng điện cảm ứng xuất hiện trong khối kim loại khi từ thông qua khối đó biến thiên.
@@ II. Vận dụng
@w Hoạt động 5. Đàn ghi ta điện
Dưới mỗi dây đàn ghi ta điện có một cuộn dây quấn quanh nam châm. Giải thích vì sao dây đàn phải làm bằng thép và vì sao gảy mạnh thì âm to hơn.
> Dây thép là vật liệu từ nên bị nam châm từ hóa. Khi dây dao động, từ thông qua cuộn dây biến thiên cùng tần số với dao động, tạo ra suất điện động cảm ứng, tín hiệu này được khuếch đại rồi đưa ra loa. Dây nylon không bị từ hóa nên không tạo ra tín hiệu. Gảy mạnh thì biên độ dao động lớn, từ thông biến thiên nhiều và nhanh hơn, suất điện động lớn hơn nên âm to hơn.
@w Hoạt động 6. Lõi máy biến áp
Vì sao lõi máy biến áp được ghép từ nhiều lá thép mỏng cách điện với nhau chứ không phải một khối thép đặc?
> Từ thông trong lõi biến thiên nên trong lõi xuất hiện dòng điện Foucault, làm lõi nóng lên và hao phí điện năng. Ghép lõi từ các lá thép mỏng cách điện, đặt song song với đường sức từ, làm tăng điện trở trên đường đi của dòng điện Foucault, nên dòng điện này nhỏ đi và giảm hao phí.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Máy biến áp hoạt động dựa trên hiện tượng
= cảm ứng điện từ.
- cộng hưởng điện.
- phát xạ nhiệt electron.
- nhiễm điện do hưởng ứng.
> Dòng điện xoay chiều ở cuộn sơ cấp tạo từ thông biến thiên qua cuộn thứ cấp.
? Máy biến áp là thiết bị dùng để
= biến đổi điện áp xoay chiều mà không làm thay đổi tần số.
- biến đổi dòng điện xoay chiều thành dòng điện một chiều.
- biến đổi điện áp của nguồn điện không đổi.
- biến đổi tần số của dòng điện xoay chiều.
> Tần số ở hai cuộn bằng nhau.
? Với máy biến áp lí tưởng, hệ thức đúng là
= $\dfrac{U_1}{U_2}=\dfrac{N_1}{N_2}$.
- $\dfrac{U_1}{U_2}=\dfrac{N_2}{N_1}$.
- $U_1U_2=N_1N_2$.
- $\dfrac{U_1}{U_2}=\sqrt{\dfrac{N_1}{N_2}}$.
> Từ thông qua mỗi vòng dây của hai cuộn như nhau, nên điện áp tỉ lệ với số vòng.
? Máy biến áp có số vòng cuộn thứ cấp lớn hơn số vòng cuộn sơ cấp là máy
= tăng áp.
- hạ áp.
- chỉnh lưu.
- phát điện.
> N₂ lớn hơn N₁ thì U₂ lớn hơn U₁.
? Nối cuộn sơ cấp của máy biến áp với acquy. Khi dòng điện đã ổn định, điện áp hai đầu cuộn thứ cấp để hở
= bằng 0.
- bằng điện áp của acquy.
- lớn hơn điện áp của acquy.
- nhỏ hơn điện áp của acquy nhưng khác 0.
> Dòng điện không đổi tạo từ thông không đổi nên không có suất điện động cảm ứng.
? Dòng điện Foucault là
= dòng điện cảm ứng xuất hiện trong khối kim loại khi từ thông qua nó biến thiên.
- dòng điện chạy trong cuộn sơ cấp của máy biến áp.
- dòng điện một chiều do pin tạo ra.
- dòng các ion trong chất điện phân.
> Còn gọi là dòng điện xoáy.
? Lõi máy biến áp gồm nhiều lá thép mỏng ghép cách điện với nhau để
= giảm hao phí do dòng điện Foucault.
- tăng khối lượng máy.
- tăng điện trở của các cuộn dây.
- thay đổi tần số dòng điện.
> Các lớp cách điện cản trở dòng điện xoáy.
? Thiết bị nào sau đây KHÔNG hoạt động dựa trên hiện tượng cảm ứng điện từ?
= Bàn là dùng dây điện trở.
- Bếp từ.
- Máy biến áp.
- Sạc điện không dây.
> Bàn là dùng tác dụng nhiệt của dòng điện.
? Bếp từ làm nóng thức ăn là nhờ
= dòng điện Foucault chạy trong đáy nồi.
- mặt kính của bếp nóng lên rồi truyền nhiệt cho nồi.
- tia hồng ngoại phát ra từ cuộn dây.
- ngọn lửa bên dưới mặt kính.
> Cuộn dây dưới mặt bếp tạo từ trường biến thiên, gây dòng điện xoáy trong đáy nồi bằng vật liệu từ.
? Khi truyền tải điện năng đi xa, biện pháp hiệu quả nhất để giảm hao phí trên đường dây là
= tăng điện áp trước khi truyền tải.
- giảm điện áp trước khi truyền tải.
- tăng tiết diện dây lên thật lớn.
- giảm chiều dài đường dây.
> Hao phí tỉ lệ nghịch với bình phương điện áp. Tăng tiết diện dây tốn nhiều kim loại.
? Dây đàn ghi ta điện thường làm bằng
= thép.
- nylon.
- đồng nguyên chất.
- nhựa.
> Dây phải là vật liệu từ để bị nam châm từ hóa và làm từ thông qua cuộn dây biến thiên.
? Micrô điện động biến đổi
= dao động âm thành dao động điện.
- dao động điện thành dao động âm.
- điện năng thành nhiệt năng.
- quang năng thành điện năng.
> Màng rung làm cuộn dây dao động trong từ trường, xuất hiện suất điện động cảm ứng. Loa làm ngược lại.
? Một máy biến áp có N₁ = 2200 vòng, N₂ = 120 vòng, điện áp sơ cấp 220 V. Điện áp thứ cấp khi để hở là
= 12 V. ## 220*120/2200
- 24 V.
- 4033 V.
- 6 V.
> U₂ = 220 · 120 : 2200 = 12 V.
? Phanh điện từ dùng ở tàu hỏa, xe tải hoạt động dựa vào
= lực từ tác dụng lên dòng điện Foucault trong đĩa kim loại, chống lại chuyển động quay.
- lực ma sát giữa má phanh và vành bánh xe.
- lực đẩy của khí nén.
- lực hút của nam châm lên đĩa sắt đứng yên.
> Theo định luật Lenz, dòng điện cảm ứng chống lại chuyển động đã sinh ra nó.
?ds Xét một máy biến áp lí tưởng hạ áp.
+ Số vòng cuộn sơ cấp lớn hơn số vòng cuộn thứ cấp. > U₁ lớn hơn U₂.
+ Tần số điện áp hai cuộn bằng nhau. > Từ thông biến thiên với cùng tần số.
- Cường độ dòng điện trong cuộn thứ cấp nhỏ hơn trong cuộn sơ cấp khi có tải điện trở. > Hạ áp bao nhiêu lần thì cường độ tăng bấy nhiêu lần.
- Máy dùng được để hạ điện áp của acquy 12 V xuống 6 V. > Máy biến áp không hoạt động với nguồn điện không đổi.
?ds Xét bếp từ.
+ Dòng điện trong cuộn dây của bếp là dòng điện xoay chiều tần số cao. > Để từ trường biến thiên nhanh.
+ Nồi dùng với bếp từ cần có đáy bằng vật liệu từ như thép từ tính, gang. > Để có dòng điện xoáy và hiện tượng từ trễ mạnh.
- Nồi đất nấu được trên bếp từ như nồi thép. > Nồi đất cách điện, không có dòng điện Foucault.
- Khi nấu, mặt kính tự sinh nhiệt rồi truyền cho nồi. > Đáy nồi tự nóng lên, mặt kính nóng do nhận nhiệt từ nồi.
?ds Các tác dụng của dòng điện Foucault.
+ Trong lõi máy biến áp, dòng điện Foucault là có hại. > Nó làm nóng lõi, hao phí điện năng.
+ Trong phanh điện từ, dòng điện Foucault là có lợi. > Nó tạo lực cản.
- Dòng điện Foucault chỉ xuất hiện trong sắt. > Xuất hiện trong mọi khối kim loại dẫn điện, ví dụ nhôm, đồng.
- Xẻ rãnh trên khối kim loại làm dòng điện Foucault mạnh lên. > Xẻ rãnh làm tăng điện trở nên dòng điện Foucault yếu đi.
?tl Trình bày cấu tạo và nguyên tắc hoạt động của máy biến áp.
> Cấu tạo: hai cuộn dây có số vòng khác nhau, quấn trên một lõi thép kín ghép từ các lá mỏng cách điện. Hoạt động: đặt điện áp xoay chiều vào cuộn sơ cấp, dòng điện xoay chiều tạo ra từ thông biến thiên trong lõi. Từ thông này qua cuộn thứ cấp làm xuất hiện suất điện động cảm ứng xoay chiều cùng tần số. Với máy lí tưởng, U₁/U₂ = N₁/N₂.
?tl Nêu ba ứng dụng của hiện tượng cảm ứng điện từ trong đời sống và cho biết mỗi thiết bị dùng hiện tượng này như thế nào.
> Ví dụ: (1) Máy phát điện: rôto quay làm từ thông qua cuộn dây biến thiên, sinh ra điện. (2) Bếp từ: từ trường biến thiên gây dòng điện Foucault làm nóng đáy nồi. (3) Sạc không dây: cuộn dây trong đế sạc tạo từ trường biến thiên, gây dòng điện cảm ứng trong cuộn dây của điện thoại.
# lt | Luyện tập: máy biến áp và truyền tải điện | Trung bình | 40
? Máy biến áp lí tưởng có U₁ = 220 V, U₂ = 5 V. Tỉ số N₁/N₂ bằng
= 44. ## 220/5
- 1/44.
- 1100.
- 22.
> N₁/N₂ = U₁/U₂ = 44.
? Máy biến áp lí tưởng có N₁ = 500 vòng, N₂ = 2500 vòng, cường độ hiệu dụng ở cuộn sơ cấp 10 A (tải điện trở). Cường độ hiệu dụng ở cuộn thứ cấp là
= 2 A. ## 10*500/2500
- 50 A.
- 10 A.
- 5 A.
> I₂ = I₁N₁/N₂ = 10 · 500 : 2500 = 2 A.
? Truyền công suất 100 kW dưới điện áp 10 kV trên đường dây điện trở 20 Ω (coi hệ số công suất bằng 1). Công suất hao phí là
= 2 kW. ## (1e5/1e4)**2*20/1000
- 200 W.
- 20 kW.
- 4 kW.
> I = 100 000 : 10 000 = 10 A; ΔP = 10² · 20 = 2000 W = 2 kW.
? Muốn giảm hao phí trên đường dây 25 lần (giữ nguyên công suất truyền đi và dây dẫn), điện áp truyền đi phải
= tăng 5 lần.
- tăng 25 lần.
- giảm 5 lần.
- tăng 12,5 lần.
> ΔP tỉ lệ nghịch với U².
? Máy biến áp có hiệu suất 95%, công suất cuộn sơ cấp nhận là 2 kW. Công suất cuộn thứ cấp cung cấp là
= 1,9 kW. ## 2*.95
- 2,1 kW.
- 1,05 kW.
- 2 kW.
> P₂ = 0,95 · 2 = 1,9 kW.
? Cuộn thứ cấp của máy biến áp lí tưởng nối với bóng đèn 12 V – 24 W thì đèn sáng bình thường. Cuộn sơ cấp nối vào điện áp 240 V. Cường độ dòng điện trong cuộn sơ cấp là
= 0,1 A. ## 24/240
- 2 A.
- 1 A.
- 0,2 A.
> P₁ = P₂ = 24 W; I₁ = 24 : 240 = 0,1 A.
? Đặt một cục sạc điện thoại không dây lên đế sạc. Tín hiệu điện trong cuộn dây của đế sạc phải là
= dòng điện xoay chiều tần số cao.
- dòng điện không đổi.
- dòng điện một chiều có cường độ rất lớn.
- không cần có dòng điện.
> Phải có từ trường biến thiên thì mới có cảm ứng điện từ ở cuộn dây trong điện thoại.
? Thả một tấm nhôm đặc dao động như con lắc giữa hai cực nam châm mạnh thì tấm nhôm dừng lại nhanh. Nếu tấm nhôm được xẻ nhiều rãnh thì
= dao động lâu hơn, vì dòng điện Foucault yếu đi.
- dừng nhanh hơn, vì nhẹ hơn.
- dao động như cũ.
- bị nam châm hút dính lại.
> Các rãnh cản trở dòng điện xoáy nên lực cản từ giảm.
? Một dây đàn ghi ta điện dao động với tần số 440 Hz. Suất điện động cảm ứng trong cuộn dây của bộ thu có tần số
= 440 Hz.
- 220 Hz.
- 880 Hz.
- 50 Hz.
> Từ thông biến thiên theo dao động của dây nên suất điện động có cùng tần số với dây.
? Ở nhà máy điện, điện áp 11 kV được tăng lên 220 kV để truyền đi. Máy biến áp lí tưởng đó có N₂/N₁ bằng
= 20. ## 220/11
- 1/20.
- 200.
- 2420.
> N₂/N₁ = U₂/U₁ = 20.
? Một lõi sắt có hai cuộn dây. Cuộn 1 có dòng điện không đổi, đứng yên. Muốn cuộn 2 có suất điện động cảm ứng, cách làm nào KHÔNG được?
= Giữ nguyên mọi thứ và chờ lâu hơn.
- Đóng, ngắt khóa K của cuộn 1 liên tục.
- Thay nguồn điện không đổi bằng nguồn điện xoay chiều.
- Di chuyển con chạy biến trở nối tiếp với cuộn 1.
> Nếu không có gì thay đổi, từ thông không đổi nên không có suất điện động cảm ứng.
? Trong đồng hồ đo điện cũ, đĩa nhôm quay giữa hai cực nam châm vĩnh cửu để
= tạo lực cản điện từ giúp đĩa quay ổn định và dừng khi không dùng điện.
- hút đĩa nhôm dính vào nam châm.
- phát ra điện cho gia đình dùng.
- làm nóng đĩa.
> Dòng điện Foucault trong đĩa gây lực cản tỉ lệ với tốc độ quay.
?ds Máy biến áp lí tưởng có N₁ = 1100 vòng, N₂ = 60 vòng, U₁ = 220 V. Cuộn thứ cấp nối với điện trở 4 Ω.
+ Điện áp thứ cấp là 12 V. > 220 · 60 : 1100. ## 220*60/1100==12
+ Cường độ dòng điện thứ cấp là 3 A. > 12 : 4. ## 12/4==3
- Cường độ dòng điện sơ cấp là 55 A. > I₁ = 36 : 220, khoảng 0,16 A. ## 36/220==55
+ Công suất tiêu thụ ở điện trở là 36 W. > 12 · 3. ## 12*3==36
?ds Truyền tải công suất 2 MW bằng đường dây có tổng điện trở 10 Ω, hệ số công suất bằng 1.
+ Với điện áp 20 kV, cường độ dòng điện trên dây là 100 A. > 2·10⁶ : 2·10⁴. ## 2e6/2e4==100
+ Với điện áp 20 kV, công suất hao phí là 100 kW. > 100² · 10. ## 100**2*10==1e5
+ Hiệu suất truyền tải khi đó là 95%. > 1 − 0,1/2. ## abs(1-.1/2-.95)<1e-9
- Nếu tăng điện áp lên 200 kV thì hao phí còn 10 kW. > Hao phí giảm 100 lần, còn 1 kW. ## 1e5/100==1e4
?ds So sánh các thiết bị dùng hiện tượng cảm ứng điện từ.
+ Micrô điện động và máy phát điện đều biến cơ năng thành điện năng. > Màng micrô rung, rôto quay đều làm từ thông biến thiên.
- Loa điện động hoạt động theo hiện tượng cảm ứng điện từ là chủ yếu. > Loa chủ yếu dùng lực từ tác dụng lên cuộn dây có dòng điện.
+ Máy dò kim loại phát hiện kim loại nhờ dòng điện Foucault trong vật kim loại. > Dòng điện này tạo từ trường làm thay đổi tín hiệu ở cuộn dây của máy.
- Máy biến áp làm tăng cả điện áp lẫn công suất. > Công suất ra không thể lớn hơn công suất vào.
?so Máy biến áp lí tưởng có N₁ = 1320 vòng, U₁ = 220 V, U₂ = 15 V. Số vòng cuộn thứ cấp là bao nhiêu? | 1320*15/220 | vòng
> N₂ = 1320 · 15 : 220 = 90 vòng.
?so Truyền công suất 500 kW với điện áp 25 kV, điện trở đường dây 15 Ω, hệ số công suất bằng 1. Công suất hao phí bằng bao nhiêu kW? | (500/25)**2*15/1000 | kW
> I = 500 : 25 = 20 A; ΔP = 20² · 15 = 6000 W = 6 kW.
?so Máy biến áp có công suất vào 800 W, công suất ra 760 W. Hiệu suất bằng bao nhiêu phần trăm? | 760/8 | %
> H = 760 : 800 = 0,95 = 95%.
?so Máy biến áp lí tưởng nối với mạng điện 220 V cung cấp cho 10 bóng đèn 12 V – 11 W sáng bình thường. Cường độ dòng điện trong cuộn sơ cấp bằng bao nhiêu ampe? | 110/220 | A
> P = 10 · 11 = 110 W; I₁ = 110 : 220 = 0,5 A.
# vd | Vận dụng, nâng cao | Nâng cao | 35
? Vì sao mạng điện quốc gia dùng dòng điện xoay chiều thay cho dòng điện một chiều từ thời kì đầu?
= Vì dễ thay đổi điện áp bằng máy biến áp để truyền tải đi xa.
- Vì dòng điện xoay chiều không gây giật.
- Vì dòng điện xoay chiều không gây hao phí trên dây.
- Vì dòng điện xoay chiều truyền nhanh hơn ánh sáng.
> Tăng áp khi truyền đi và hạ áp khi sử dụng đều dễ thực hiện với máy biến áp.
? Một máy biến áp lí tưởng, cuộn thứ cấp để hở. Nếu tăng đồng thời số vòng cả hai cuộn lên gấp đôi (giữ U₁) thì U₂
= không đổi.
- tăng gấp đôi.
- tăng gấp bốn.
- giảm một nửa.
> Tỉ số N₂/N₁ không đổi.
? Đường dây có hiệu suất truyền tải 90% khi điện áp nơi phát là U. Giữ công suất phát không đổi, tăng điện áp lên 2U thì hiệu suất truyền tải là
= 97,5%. ## 100-10/4
- 95%.
- 92,5%.
- 99%.
> Hao phí giảm 4 lần: 10% còn 2,5%.
? Một cuộn thứ cấp bị quấn ngược một số vòng. Khi N₁ = 1000 vòng, U₁ = 200 V, cuộn thứ cấp có tổng 100 vòng nhưng U₂ đo được là 16 V. Số vòng bị quấn ngược là
= 10 vòng. ## (100-16*1000/200)/2
- 20 vòng.
- 80 vòng.
- 16 vòng.
> Số vòng có tác dụng là 16 · 1000 : 200 = 80 = 100 − 2n nên n = 10.
?ds Một trạm phát 1 MW truyền điện đến khu dân cư bằng đường dây 8 Ω, hệ số công suất bằng 1. Ở nơi phát, điện áp 2 kV được tăng lên 40 kV.
+ Máy tăng áp có tỉ số N₂/N₁ = 20. > 40 : 2. ## 40/2==20
+ Cường độ dòng điện trên đường dây là 25 A. > 10⁶ : 4·10⁴. ## 1e6/4e4==25
+ Công suất hao phí là 5 kW. > 25² · 8. ## 25**2*8==5000
- Nếu truyền đi ở 2 kV thì hao phí chỉ gấp 20 lần. > Hao phí gấp 20² = 400 lần, lúc đó lớn hơn cả công suất phát nên không thể truyền được.
?ds Bộ thu của đàn ghi ta điện gồm nam châm và cuộn dây 5000 vòng. Khi một dây thép dao động, từ thông qua mỗi vòng thay đổi 2·10⁻⁸ Wb trong 0,5 ms.
+ Suất điện động cảm ứng trung bình có độ lớn 0,2 V. > 5000 · 2·10⁻⁸ : 5·10⁻⁴. ## abs(5000*2e-8/5e-4-.2)<1e-9
- Nếu dây đàn làm bằng nylon, suất điện động vẫn như cũ. > Nylon không bị từ hóa nên hầu như không có tín hiệu.
+ Gảy mạnh hơn thì tín hiệu lớn hơn. > Biên độ dao động lớn, từ thông biến thiên nhanh hơn.
- Đàn ghi ta điện phải có thùng rỗng mới phát ra âm qua loa. > Tín hiệu điện được khuếch đại nên không cần thùng đàn cộng hưởng.
?so Một trạm điện truyền công suất 400 kW, hao phí trên đường dây là 8%. Công suất nơi tiêu thụ nhận được là bao nhiêu kW? | 400*.92 | kW
> 400 · (1 − 0,08) = 368 kW.
?so Đường dây truyền tải có điện trở 12 Ω, cường độ dòng điện 50 A. Độ giảm điện áp trên đường dây bằng bao nhiêu vôn? | 600 | V
> ΔU = IR = 50 · 12 = 600 V.
?so Sạc không dây: cuộn dây trong điện thoại có 40 vòng, diện tích 12 cm², từ trường qua cuộn có biểu thức $B=0,001\cos(6\cdot10^5t)$ (T), vuông góc với mặt cuộn dây. Suất điện động cực đại bằng bao nhiêu vôn? | round(40*12e-4*.001*6e5,6) | V
> E₀ = NB₀Sω = 40 · 0,001 · 12·10⁻⁴ · 6·10⁵ = 28,8 V.
?so Một khu dân cư cần công suất 190 kW. Đường dây có hao phí 10 kW, điện áp nơi phát là 10 kV, hệ số công suất bằng 1. Điện trở đường dây bằng bao nhiêu ôm? | 10000/(200/10)**2 | Ω
> P phát = 200 kW; I = 200 : 10 = 20 A; R = 10 000 : 20² = 25 Ω.
?tl Một nhà máy phát công suất 600 kW với điện áp 6 kV, đường dây có điện trở 6 Ω, hệ số công suất bằng 1. Tính công suất hao phí, hiệu suất truyền tải. Nếu dùng máy biến áp nâng điện áp lên 60 kV thì hiệu suất là bao nhiêu?
> I = 600 : 6 = 100 A; ΔP = 100² · 6 = 60 kW; H = (600 − 60) : 600 = 90%. Khi điện áp 60 kV: I = 10 A; ΔP = 10² · 6 = 600 W = 0,6 kW; H = 599,4 : 600 = 99,9%.
?tl Giải thích vì sao tàu đệm từ hoặc tàu lượn siêu tốc dùng phanh điện từ vẫn cần thêm phanh cơ để dừng hẳn.
> Lực cản của phanh điện từ do dòng điện Foucault sinh ra, chỉ có khi có chuyển động tương đối giữa nam châm và thanh kim loại. Tốc độ càng nhỏ, từ thông biến thiên càng chậm, dòng điện Foucault càng yếu nên lực cản càng nhỏ và bằng 0 khi tàu đứng yên. Vì vậy cần phanh cơ để dừng hẳn và giữ tàu đứng yên.
""")
