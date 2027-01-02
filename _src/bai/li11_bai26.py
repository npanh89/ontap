from ly11 import bai
B = bai(26, "Thực hành: Đo suất điện động và điện trở trong của pin điện hóa", "🧪", """
🎯 | Mục đích | Xác định ℰ và r của pin
🔌 | Mạch đo | Vôn kế, ampe kế (đồng hồ đa năng), biến trở, khóa K
📈 | Xử lí số liệu | Vẽ đồ thị U theo I, tính sai số
""", r"""
@@ I. Cơ sở lí thuyết
@ Hoạt động 1. Nguyên tắc đo
{{mach_er("nt","R₀","R",von=True,ampe=True,khoa=True)}}
: a) Theo định luật Ohm, hiệu điện thế hai cực pin: U = [[ℰ − Ir|ℰ + Ir|Ir]].
: b) Thay đổi [[biến trở R|vôn kế|suất điện động]] để có nhiều cặp giá trị (I, U).
: c) Đồ thị U theo I là một đoạn thẳng [[đi xuống|đi lên|nằm ngang]] khi I tăng.
: d) Kéo dài đồ thị cắt trục tung (I = 0) tại U = [[ℰ|r|0]]; độ lớn hệ số góc của đồ thị bằng [[r|ℰ|R]].
@ Hoạt động 2. Vai trò của dụng cụ
% Bảo vệ, tránh đoản mạch pin | Thay đổi cường độ dòng điện | Đo cường độ dòng điện, mắc nối tiếp | Đo hiệu điện thế, mắc song song với pin | Đóng, ngắt mạch
* Điện trở bảo vệ R₀ :: Bảo vệ, tránh đoản mạch pin
* Biến trở R :: Thay đổi cường độ dòng điện
* Đồng hồ đa năng ở thang đo A (DCA) :: Đo cường độ dòng điện, mắc nối tiếp
* Đồng hồ đa năng ở thang đo V (DCV) :: Đo hiệu điện thế, mắc song song với pin
* Khóa K :: Đóng, ngắt mạch
@ Hoạt động 3. Tiến hành thí nghiệm
: a) Trước khi đóng khóa K, đặt biến trở ở giá trị [[lớn nhất|nhỏ nhất|bất kì]] để dòng điện ban đầu [[nhỏ|lớn]].
: b) Khi chưa biết cỡ giá trị cần đo, chọn thang đo [[lớn nhất rồi giảm dần|nhỏ nhất rồi tăng dần]].
: c) Đóng K, đọc đồng thời số chỉ của hai đồng hồ rồi [[ngắt K ngay|để K đóng suốt buổi]], để pin không bị [[nóng và yếu đi|nạp điện|tăng suất điện động]].
: d) Lặp lại với ít nhất [[5|1|2]] vị trí khác nhau của biến trở.
@@ II. Xử lí số liệu
@ Hoạt động 4. Từ bảng số liệu đến kết quả
Số liệu giả định của một nhóm:{{bang("Lần đo|1|2|3|4|5;;I (A)|0,05|0,10|0,15|0,20|0,25;;U (V)|1,45|1,40|1,35|1,30|1,25")}}{{dt([(DO,"",[(0,1.5),(.25,1.25)])],(0,.3,.05),(1,1.5,.1),"I (A)","U (V)",diem=[(.05,1.45,""),(.1,1.4,""),(.15,1.35,""),(.2,1.3,""),(.25,1.25,"")])}}
~ gan((1.45-1.25)/.2, 1)
: a) Khi I tăng 0,20 A (lần 1 đến lần 5), U giảm [[0,20 V|1,45 V|0,05 V]].
: b) Điện trở trong r = 0,20 : 0,20 = [[1 Ω|0,2 Ω|5 Ω]].
: c) Suất điện động ℰ = 1,45 + 0,05·1 = [[1,50 V|1,45 V|1,55 V]].
: d) Trên hình, gốc trục tung bắt đầu từ 1,0 V nên giao điểm của đồ thị với trục hoành [[không phải|chính là]] cường độ dòng đoản mạch.
@ Hoạt động 5. Sai số
Ba lần đo suất điện động cho 1,48 V; 1,50 V; 1,52 V.
~ gan((.02+0+.02)/3, .0133)
: a) Giá trị trung bình: [[1,50 V|1,48 V|1,52 V]].
: b) Sai số tuyệt đối trung bình: (0,02 + 0 + 0,02) : 3 ≈ [[0,01 V|0,02 V|0,04 V]].
: c) Viết kết quả (bỏ qua sai số dụng cụ): ℰ = [[1,50 ± 0,01 V|1,50 ± 0,04 V|1,5 ± 1 V]].
@w Bài 1. Viết báo cáo ngắn
Nêu ba nguyên nhân gây sai số trong thí nghiệm và cách hạn chế từng nguyên nhân.
> 1) Pin nóng lên, yếu đi khi phát dòng lâu: chỉ đóng K khi đọc số, đo nhanh.<br>2) Tiếp xúc ở các chốt nối không tốt: siết chặt, làm sạch đầu dây.<br>3) Sai số dụng cụ và chọn thang đo chưa hợp lí: chọn thang đo gần giá trị cần đo, đo nhiều lần rồi lấy trung bình hoặc vẽ đồ thị.
@@ III. Vận dụng
@w Bài 2. Pin mới, pin cũ
Một nhóm đo pin mới được ℰ = 1,58 V, r = 0,4 Ω; pin cũ được ℰ = 1,35 V, r = 5 Ω. Mắc mỗi pin với bóng đèn 2,5 Ω thì cường độ dòng điện mỗi trường hợp là bao nhiêu? Nhận xét.
~ gan(1.58/2.9, .545) and gan(1.35/7.5, .18)
> Pin mới: I = 1,58 : 2,9 ≈ 0,54 A. Pin cũ: I = 1,35 : 7,5 = 0,18 A.<br>Suất điện động giảm ít nhưng điện trở trong tăng nhiều làm dòng điện giảm khoảng 3 lần, đèn rất tối.
@w Bài 3. Pin từ trái chanh
Em hãy đề xuất cách làm một pin điện hóa từ quả chanh và cách đo suất điện động của nó.
> Cắm một lá đồng và một lá kẽm (đinh mạ kẽm) vào quả chanh, không để chạm nhau. Nối vôn kế (đồng hồ đa năng thang DCV 2 V) vào hai lá: cực dương là lá đồng. Số chỉ khoảng 0,9 V gần bằng suất điện động vì vôn kế có điện trở rất lớn. Điện trở trong của pin chanh rất lớn nên một quả không đủ thắp sáng bóng đèn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Mục đích của bài thực hành là xác định
= suất điện động và điện trở trong của pin
- điện trở của biến trở
- công suất của pin
- điện dung của pin
> Đúng tên bài.
? Cơ sở lí thuyết của phép đo là hệ thức
= $U = \mathcal{E} - Ir$
- $U = IR + Ir$
- $U = \mathcal{E} + Ir$
- $\mathcal{E} = U - Ir$
> Hiệu điện thế hai cực pin khi phát điện.
? Trong mạch đo, vôn kế được mắc
= song song với hai cực của pin
- nối tiếp với pin
- nối tiếp với biến trở
- song song với ampe kế
> Để đo hiệu điện thế hai cực.
? Trong mạch đo, ampe kế được mắc
= nối tiếp với biến trở
- song song với pin
- song song với biến trở
- song song với vôn kế
> Đo cường độ dòng điện mạch chính.
? Điện trở bảo vệ R₀ trong mạch có tác dụng
= tránh dòng điện quá lớn khi biến trở về giá trị nhỏ
- làm tăng suất điện động của pin
- làm tăng số chỉ ampe kế
- đo điện trở trong
> Tránh đoản mạch pin.
? Để đo hiệu điện thế một chiều cỡ 1,5 V bằng đồng hồ đa năng nên chọn thang đo
= DCV 2 V
- DCV 200 V
- ACV 200 V
- DCA 10 A
> Thang gần nhất và lớn hơn giá trị cần đo.
? Kí hiệu DCA trên đồng hồ đa năng dùng để đo
= cường độ dòng điện một chiều
- cường độ dòng điện xoay chiều
- hiệu điện thế một chiều
- điện trở
> DC là một chiều, A là ampe.
? Đồ thị U theo I của pin có dạng
= đoạn thẳng dốc xuống
- đoạn thẳng đi qua gốc tọa độ
- đường parabol
- đường thẳng nằm ngang
> U = ℰ − Ir là hàm bậc nhất, hệ số góc −r.
? Trên đồ thị U theo I, giao điểm với trục U (tại I = 0) cho biết
= suất điện động của pin
- điện trở trong của pin
- cường độ dòng đoản mạch
- điện trở biến trở
> I = 0 thì U = ℰ.
? Từ đồ thị U theo I, điện trở trong được tính bằng
= $r = \left|\dfrac{\Delta U}{\Delta I}\right|$
- $r = \left|\dfrac{\Delta I}{\Delta U}\right|$
- $r = \Delta U\cdot\Delta I$
- $r = \dfrac{U}{I}$
> Độ lớn hệ số góc.
? Trước khi đóng khóa K, biến trở nên đặt ở vị trí có điện trở
= lớn nhất
- nhỏ nhất
- bằng 0
- bằng điện trở trong của pin
> Dòng điện ban đầu nhỏ, an toàn cho pin và ampe kế.
? Chỉ nên đóng khóa K trong thời gian ngắn vì
= pin phát dòng lâu sẽ nóng, suất điện động và điện trở trong thay đổi
- vôn kế sẽ bị hết pin
- biến trở sẽ giảm điện trở về 0
- dây nối sẽ bị đứt
> Giữ điều kiện đo ổn định.
? Bộ dụng cụ nào đủ để đo ℰ và r của pin?
= Pin, biến trở, hai đồng hồ đa năng, khóa K, dây nối
- Pin, nhiệt kế, khóa K, dây nối
- Pin, lực kế, biến trở, dây nối
- Pin, đồng hồ bấm giây, dây nối
> Cần đo U, I và thay đổi được I.
? Nhóm học sinh đọc được U = 1,40 V khi I = 0,20 A, biết ℰ = 1,50 V. Điện trở trong là
= 0,5 Ω
- 7 Ω
- 0,1 Ω
- 7,5 Ω
> 0,10 : 0,20.
? Nếu mắc nhầm ampe kế trực tiếp vào hai cực của pin thì
= dòng điện rất lớn chạy qua, có thể làm hỏng ampe kế và pin
- ampe kế chỉ 0
- ampe kế đo được suất điện động
- không có ảnh hưởng gì
> Ampe kế có điện trở rất nhỏ nên pin bị đoản mạch.
?ds Khi tiến hành thí nghiệm đo ℰ và r.
+ Cần đo nhiều cặp giá trị (I, U). > Để vẽ đồ thị và giảm sai số.
- Có thể đổi thang đo của đồng hồ khi mạch đang có dòng điện. > Phải ngắt mạch trước khi đổi thang.
+ Kiểm tra mạch trước khi đóng khóa K. > Tránh mắc sai làm hỏng dụng cụ.
- Chốt dương của vôn kế nối với cực âm của pin. > Nối với cực dương.
?ds Một đồ thị U theo I của pin cắt trục U ở 1,6 V và qua điểm (0,4 A; 1,2 V).
+ Suất điện động là 1,6 V. > Tại I = 0.
+ Điện trở trong là 1 Ω. > 0,4 : 0,4.
- Khi I = 0,2 A thì U = 1,5 V. > 1,6 − 0,2 = 1,4 V.
+ Nếu pin đoản mạch thì I ≈ 1,6 A. > 1,6 : 1.
?ds Về đồng hồ đa năng.
+ Có thể đo được hiệu điện thế, cường độ dòng điện, điện trở. > Nhiều chức năng.
- Khi đo điện trở phải để mạch đang có dòng điện. > Phải ngắt nguồn.
+ Nếu màn hình hiện số 1 (hoặc OL) nghĩa là giá trị vượt quá thang đo. > Cần chuyển sang thang lớn hơn.
+ Que đo phải cắm đúng lỗ tương ứng với đại lượng cần đo. > Lỗ A và lỗ V khác nhau.
?so Khi I = 0,1 A thì U = 1,45 V; khi I = 0,3 A thì U = 1,35 V. Điện trở trong của pin là bao nhiêu? | .5 | Ω
> r = (1,45 − 1,35) : (0,3 − 0,1) = 0,5 Ω.
?so Với số liệu ở câu trên, suất điện động của pin là bao nhiêu? | 1.5 | V
> ℰ = 1,45 + 0,1·0,5 = 1,5 V.
?so Ba lần đo điện trở trong: 0,48 Ω; 0,50 Ω; 0,55 Ω. Giá trị trung bình là bao nhiêu ôm? | (.48+.5+.55)/3 | Ω
> (0,48 + 0,50 + 0,55) : 3 = 0,51 Ω.
# vd | Bài tập vận dụng | Trung bình | 40
? Đồ thị U theo I của pin như hình. Suất điện động và điện trở trong là{{dt([(DO,"",[(0,3),(.6,2.4)])],(0,.8,.2),(0,3,1),"I (A)","U (V)",diem=[(.6,2.4,"(0,6; 2,4)")])}}
= 3 V; 1 Ω
- 3 V; 4 Ω
- 2,4 V; 1 Ω
- 3 V; 0,6 Ω
> r = (3 − 2,4) : 0,6.
? Một nhóm lấy gốc trục tung từ 1,2 V, rồi kết luận giao điểm với trục I là dòng đoản mạch. Kết luận này
= sai, vì tại đó U = 1,2 V chứ không phải U = 0
- đúng, vì giao điểm luôn là dòng đoản mạch
- đúng, vì I lớn nhất
- sai, vì đồ thị phải đi qua gốc tọa độ
> Dòng đoản mạch ứng với U = 0.
? Vôn kế có điện trở không quá lớn mắc vào hai cực pin khi khóa K ngắt thì số chỉ
= nhỏ hơn suất điện động một chút
- lớn hơn suất điện động
- đúng bằng suất điện động
- bằng 0
> Vẫn có dòng nhỏ qua vôn kế, sụt thế Ir.
? Muốn đo điện trở trong rất nhỏ (cỡ 0,1 Ω) chính xác hơn, nên
= dùng dòng điện đủ lớn để độ sụt thế Ir đo được rõ
- dùng dòng điện thật nhỏ
- bỏ ampe kế ra khỏi mạch
- mắc thêm điện trở song song với vôn kế
> Ir phải lớn hơn độ chia của vôn kế, nhưng chỉ đóng mạch thật nhanh.
? Ngoài đồ thị U theo I, có thể vẽ đồ thị 1/I theo R với hệ thức
= $\dfrac{1}{I} = \dfrac{1}{\mathcal{E}}R + \dfrac{r}{\mathcal{E}}$
- $\dfrac{1}{I} = \mathcal{E}R + r$
- $\dfrac{1}{I} = \dfrac{R}{r} + \mathcal{E}$
- $\dfrac{1}{I} = \dfrac{\mathcal{E}}{R + r}$
> Từ I = ℰ : (R + r), R là điện trở mạch ngoài.
? Kết quả đo: r̄ = 0,82 Ω, sai số tuyệt đối 0,04 Ω. Sai số tương đối là
= 4,9%
- 4%
- 0,04%
- 20,5%
~ gan(.04/.82, .0488)
> 0,04 : 0,82.
? Trong phương án đo đúng hai lần với hai giá trị biến trở: (I₁, U₁), (I₂, U₂), điện trở trong bằng
= $r = \dfrac{U_1 - U_2}{I_2 - I_1}$
- $r = \dfrac{U_1 + U_2}{I_1 + I_2}$
- $r = \dfrac{U_1 - U_2}{I_1 - I_2}$
- $r = \dfrac{I_2 - I_1}{U_1 - U_2}$
> U₁ + I₁r = U₂ + I₂r.
? Hai pin giống nhau được mắc nối tiếp, đồ thị U theo I của bộ pin so với một pin
= cắt trục U ở giá trị gấp đôi và dốc gấp đôi
- cắt trục U ở giá trị gấp đôi, độ dốc như cũ
- cắt trục U ở cùng giá trị và dốc gấp đôi
- trùng với đồ thị của một pin
> ℰ và r đều tăng gấp đôi.
? Số chỉ của ampe kế không đổi khi di chuyển con chạy của biến trở, nguyên nhân có thể là
= biến trở bị mắc sai hai chốt cố định nên điện trở không đổi
- pin còn mới
- vôn kế bị hỏng
- suất điện động quá nhỏ
> Mắc hai chốt ở hai đầu cố định thì cả dây biến trở luôn tham gia.
? Để bảo vệ môi trường, pin sau khi thí nghiệm đã hết nên
= thu gom vào thùng đựng pin thải riêng
- vứt vào thùng rác thường
- đốt bỏ
- chôn trong vườn trường
> Pin chứa kim loại nặng độc hại.
?ds Bảng số liệu (giả định): I = 0,10; 0,20; 0,30; 0,40 A ứng với U = 2,90; 2,80; 2,70; 2,60 V.
+ Các điểm số liệu nằm trên một đường thẳng. > U giảm đều 0,10 V mỗi khi I tăng 0,10 A.
+ Điện trở trong bằng 1 Ω. > 0,10 : 0,10.
- Suất điện động bằng 2,90 V. > 2,90 + 0,10·1 = 3,00 V.
+ Khi I = 0,50 A, dự đoán U = 2,50 V. > 3 − 0,5.
?ds Xét sai số của phép đo.
+ Đo nhiều lần rồi lấy trung bình giúp giảm sai số ngẫu nhiên. > Đúng.
- Dùng dụng cụ tốt thì không còn sai số. > Mọi phép đo đều có sai số.
+ Chọn thang đo quá lớn so với giá trị cần đo làm sai số tương đối tăng. > Độ phân giải kém.
+ Điện trở tiếp xúc ở chốt nối pin có thể làm giá trị r đo được lớn hơn thực tế. > Nếu vôn kế nối phía ngoài chỗ tiếp xúc.
?so Khi R = 4 Ω thì I = 0,3 A; khi R = 6,5 Ω thì I = 0,2 A (R là toàn bộ điện trở mạch ngoài). Tính điện trở trong của pin. | 1 | Ω
> 0,3(4 + r) = 0,2(6,5 + r); 1,2 + 0,3r = 1,3 + 0,2r; r = 1 Ω.
?so Với số liệu câu trên, suất điện động của pin là bao nhiêu? | 1.5 | V
> ℰ = 0,3·5 = 1,5 V.
?so Ba lần đo suất điện động được 1,52; 1,56; 1,60 V. Sai số tuyệt đối trung bình là bao nhiêu vôn? (Làm tròn đến hàng phần trăm.) | .08/3 | V
> Trung bình 1,56 V; (0,04 + 0 + 0,04) : 3 ≈ 0,03 V.
?tl Một nhóm có bảng số liệu (giả định): I (A): 0,12; 0,24; 0,36; 0,48 và U (V): 1,44; 1,38; 1,32; 1,26. Hãy nêu cách vẽ đồ thị, rồi tính ℰ và r.
~ gan(.18/.36, .5) and gan(1.44+.06, 1.5)
> Trục hoành I, trục tung U, chọn tỉ lệ để các điểm trải rộng trên hình; đánh dấu 4 điểm, kẻ đường thẳng gần các điểm nhất, kéo dài cắt trục tung.<br>r = (1,44 − 1,26) : (0,48 − 0,12) = 0,5 Ω.<br>ℰ = 1,44 + 0,12·0,5 = 1,50 V.
?tl Một bạn chỉ đo một lần: mạch hở vôn kế chỉ 1,55 V; mạch kín I = 0,5 A, vôn kế chỉ 1,30 V. Tính r. So sánh ưu, nhược điểm của cách này với cách vẽ đồ thị.
> r = (1,55 − 1,30) : 0,5 = 0,5 Ω.<br>Ưu điểm: nhanh, ít thao tác. Nhược điểm: chỉ dựa vào một cặp số nên sai số ngẫu nhiên lớn, không phát hiện được số đo bất thường. Vẽ đồ thị dùng nhiều cặp số nên kết quả tin cậy hơn.
# nc | Bài tập nâng cao | Nâng cao | 30
? Trong mạch đo, nếu vôn kế mắc vào hai đầu cụm (pin nối tiếp ampe kế có điện trở R_A) thì giá trị điện trở trong thu được từ đồ thị bằng
= r + R_A
- r
- r − R_A
- rR_A/(r + R_A)
> U = ℰ − I(r + R_A).
? Để hạn chế ảnh hưởng của điện trở ampe kế đến phép đo r của pin, nên mắc vôn kế
= trực tiếp vào hai cực của pin
- vào hai đầu cụm pin và ampe kế
- vào hai đầu ampe kế
- nối tiếp với ampe kế
> Khi đó U đúng là hiệu điện thế hai cực pin.
? Vôn kế (điện trở R_V) mắc trực tiếp vào hai cực pin, ampe kế đo dòng qua biến trở. Giá trị điện trở trong thu được là
= $\dfrac{rR_V}{r + R_V}$, nhỏ hơn r một chút
- r + R_V
- r đúng tuyệt đối
- $\dfrac{r + R_V}{rR_V}$
> Ampe kế không đo dòng qua vôn kế: pin song song với vôn kế tương đương nguồn có điện trở trong r//R_V.
? Đồ thị 1/I theo R (Ω) là đường thẳng cắt trục tung tại 0,5 A⁻¹ và có hệ số góc 0,25 V⁻¹. Pin (hoặc bộ pin) có
= ℰ = 4 V, r = 2 Ω
- ℰ = 2 V, r = 4 Ω
- ℰ = 4 V, r = 0,5 Ω
- ℰ = 0,25 V, r = 2 Ω
> 1/ℰ = 0,25 nên ℰ = 4 V; r/ℰ = 0,5 nên r = 2 Ω.
?ds Nhóm A đo pin bằng vôn kế 5 kΩ, nhóm B dùng vôn kế 10 MΩ. Pin chanh có ℰ = 0,9 V, r = 5 kΩ.
+ Vôn kế nhóm A chỉ khoảng 0,45 V. > 0,9·5/(5 + 5).
+ Vôn kế nhóm B chỉ gần 0,9 V. > R_V rất lớn so với r.
- Nhóm A đo suất điện động chính xác hơn. > Nhóm B chính xác hơn.
+ Với nguồn có điện trở trong lớn phải dùng vôn kế có điện trở rất lớn. > Để Ir không đáng kể.
?so Một bộ pin có U = 4,2 V khi R = 7 Ω và U = 4,0 V khi R = 5 Ω. Tính điện trở trong của bộ pin. | 1 | Ω
> I₁ = 0,6 A, I₂ = 0,8 A; r = (4,2 − 4,0) : 0,2 = 1 Ω.
?so Pin có ℰ = 1,5 V, r = 0,5 Ω. Ampe kế chịu được tối đa 0,3 A. Điện trở nhỏ nhất của mạch ngoài (gồm cả R₀) phải là bao nhiêu? | 4.5 | Ω
> R + r ≥ 1,5 : 0,3 = 5 Ω nên R ≥ 4,5 Ω.
?tl Đề xuất phương án đo điện trở trong của pin khi chỉ có một vôn kế (điện trở rất lớn), một điện trở đã biết R = 5,0 Ω, khóa K và dây nối. Lập công thức tính r.
> Mạch: pin, khóa K và R nối tiếp; vôn kế mắc vào hai cực pin.<br>K ngắt: vôn kế chỉ U₀ ≈ ℰ. K đóng: vôn kế chỉ U = ℰR/(R + r).<br>Suy ra $r = R\left(\dfrac{U_0}{U} - 1\right)$.<br>Ví dụ: U₀ = 1,50 V, U = 1,25 V thì r = 5·(1,2 − 1) = 1,0 Ω.
?tl Kết quả đo được ℰ = 1,50 ± 0,02 V và r = 0,50 ± 0,03 Ω. Tính sai số tương đối của mỗi đại lượng, đại lượng nào đo chính xác hơn? Vì sao r thường khó đo chính xác hơn ℰ?
~ gan(.02/1.5, .0133) and gan(.03/.5, .06)
> δℰ = 0,02 : 1,50 ≈ 1,3%; δr = 0,03 : 0,50 = 6%. Suất điện động đo chính xác hơn.<br>r được tính từ hiệu hai số đo U gần bằng nhau, hiệu này nhỏ nên sai số tương đối lớn.
""")
