from ly11 import bai
B = bai(10, "Thực hành: Đo tần số của sóng âm", "📟", """
📟 | Dao động kí | Hiện đồ thị tín hiệu theo thời gian
🎤 | Micro | Biến dao động âm thành tín hiệu điện
🎵 | Âm thoa | Nguồn âm có tần số xác định
🧮 | Xử lí số liệu | f = 1/T và sai số
""", r"""
@@ I. Cơ sở lí thuyết và dụng cụ
@ Hoạt động 1. Dụng cụ thí nghiệm
% Âm thoa và búa cao su | Micro | Bộ khuếch đại tín hiệu | Dao động kí điện tử
* Tạo ra âm có tần số xác định :: Âm thoa và búa cao su
* Biến dao động âm thành dao động điện :: Micro
* Làm tín hiệu điện mạnh lên :: Bộ khuếch đại tín hiệu
* Hiển thị đồ thị tín hiệu điện theo thời gian :: Dao động kí điện tử
@ Hoạt động 2. Nguyên tắc đo
: a) Dao động điện từ micro có [[cùng tần số|tần số gấp đôi|tần số bằng nửa]] với âm do âm thoa phát ra.
: b) Trục ngang trên màn hình dao động kí biểu diễn [[thời gian|điện áp|tần số]], trục đứng biểu diễn [[điện áp của tín hiệu|thời gian|quãng đường]].
: c) Chu kì T = (số ô của một chu kì theo phương ngang) [[×|:|+]] (giá trị mỗi ô), tần số f = [[1/T|T|2π/T]].
@ Hoạt động 3. Đọc màn hình
Nút TIME/DIV đặt ở 1 ms/ô.
{{ddk(4,2)}}
: a) Một chu kì chiếm [[4 ô|2 ô|8 ô]].
: b) T = [[4 ms|2 ms|0,25 ms]]; f = [[250 Hz|500 Hz|4 Hz]].
: c) Muốn hình trải rộng hơn theo phương ngang để dễ đọc, ta chỉnh nút [[TIME/DIV|VOLTS/DIV]].
: d) Muốn hình cao hơn theo phương đứng, ta chỉnh nút [[VOLTS/DIV|TIME/DIV]].
@ Hoạt động 4. Tiến hành thí nghiệm
Chọn thứ tự đúng của mỗi bước.
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Nối micro với bộ khuếch đại, nối tín hiệu ra vào dao động kí, bật nguồn :: Bước 1
* Gõ búa cao su vào một nhánh âm thoa, đặt âm thoa gần micro :: Bước 2
* Chỉnh dao động kí để hình ổn định và dừng hình, đọc số ô của một chu kì :: Bước 3
* Ghi số liệu, làm lại nhiều lần rồi tính T, f và sai số :: Bước 4
! làm thí nghiệm ở nơi yên tĩnh, đặt micro gần âm thoa để giảm nhiễu do các âm khác.
@@ II. Xử lí số liệu
@ Hoạt động 5. Từ bảng số liệu đến kết quả
Một nhóm đo chu kì âm thoa ghi 440 Hz (số liệu giả định).
{{bang("Lần đo|1|2|3;;T (ms)|2,26|2,28|2,30")}}
~ gan((2.26+2.28+2.30)/3, 2.28, 1e-6) and gan(1000/2.28, 438.6) and gan((.02+0+.02)/3, .0133)
: a) Chu kì trung bình: [[2,28 ms|2,26 ms|2,30 ms]].
: b) Tần số trung bình: [[439 Hz|440 Hz|456 Hz]] (làm tròn đến hàng đơn vị).
: c) Sai số tuyệt đối trung bình của T: khoảng [[0,013 ms|0,13 ms|0,04 ms]].
: d) Sai số tỉ đối của T khoảng [[0,6%|6%|13%]], cũng là sai số tỉ đối của f.
: e) So với giá trị ghi trên âm thoa, kết quả đo [[phù hợp|sai lệch rất lớn]].
@w Bài 1. Viết kết quả đo
Từ số liệu trên, viết kết quả f ± Δf và nêu hai nguyên nhân gây sai số.
~ gan(438.6*.0133/2.28, 2.56)
> f ≈ 439 Hz; Δf = f·ΔT/T ≈ 439·0,58% ≈ 3 Hz. Kết quả: f = 439 ± 3 Hz (chưa kể sai số dụng cụ).<br>Nguyên nhân: đọc số ô không chính xác do nét vẽ dày; tiếng ồn xung quanh lẫn vào tín hiệu; hình chưa ổn định khi đọc.
@@ III. Vận dụng
@w Bài 2. Giảm sai số khi đọc
Vì sao nên đo độ dài của nhiều chu kì (ví dụ 4 chu kì) rồi chia cho số chu kì thay vì đo một chu kì?
> Sai số khi đọc vị trí trên màn hình gần như không đổi. Khi đo n chu kì, sai số này được chia cho n nên sai số của một chu kì giảm.
@w Bài 3. Lên dây đàn
Người ta có thể dùng âm thoa hoặc ứng dụng điện thoại để lên dây đàn. Điện thoại đo tần số dây đàn dựa vào bộ phận nào và nguyên tắc nào?
> Micro của điện thoại biến âm thành tín hiệu điện có cùng tần số; phần mềm phân tích tín hiệu theo thời gian để tìm chu kì, tần số rồi so với tần số chuẩn của nốt nhạc.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dụng cụ biến dao động âm thành dao động điện là
= micro
- âm thoa
- loa
- dao động kí
> Micro đưa tín hiệu điện tới dao động kí.
? Dao động kí điện tử dùng để
= hiển thị đồ thị của tín hiệu điện theo thời gian
- tạo ra âm có tần số xác định
- đo trực tiếp bước sóng của âm
- làm âm to lên
> Trục ngang là thời gian, trục đứng là điện áp.
? Âm thoa khi bị gõ phát ra âm có
= tần số xác định ghi trên âm thoa
- tần số phụ thuộc lực gõ
- tần số tăng dần
- mọi tần số
> Gõ mạnh chỉ làm âm to hơn.
? Trục ngang của màn hình dao động kí biểu diễn
= thời gian
- điện áp
- tần số
- bước sóng
> Giá trị mỗi ô do nút TIME/DIV đặt.
? Trên màn hình, một chu kì tín hiệu chiếm 5 ô, mỗi ô 1 ms. Chu kì là
= 5 ms
- 0,2 ms
- 1 ms
- 10 ms
> 5·1 ms.
? Tần số ứng với chu kì 2 ms là
= 500 Hz
- 50 Hz
- 2 000 Hz
- 200 Hz
> 1 : 0,002.
? Nên dùng búa cao su để gõ âm thoa vì
= tránh tạo tạp âm và không làm hỏng âm thoa
- làm âm thoa phát tần số cao hơn
- làm âm kéo dài mãi
- cao su dẫn điện
> Búa cứng dễ gây tiếng ồn khác.
? Để giảm nhiễu khi đo tần số âm cần
= làm thí nghiệm ở nơi yên tĩnh, đặt micro gần âm thoa
- mở nhạc nền
- đặt micro thật xa âm thoa
- bỏ bộ khuếch đại và micro
> Tín hiệu chính phải mạnh hơn tạp âm.
? Nếu tín hiệu quá thấp theo phương đứng thì chỉnh núm
= VOLTS/DIV
- TIME/DIV
- nút nguồn
- dây đo
> Giảm số vôn mỗi ô để hình cao hơn.
? Gõ âm thoa mạnh hơn thì hình trên dao động kí
= cao hơn, chu kì không đổi
- chu kì ngắn hơn
- chu kì dài hơn
- không thay đổi gì
> Biên độ tăng, tần số không đổi.
? Chu kì đo được trong ba lần: 2,0 ms; 2,1 ms; 1,9 ms. Chu kì trung bình là
= 2,0 ms
- 2,1 ms
- 6,0 ms
- 1,9 ms
> Tổng chia 3.
? Màn hình dao động kí như hình, mỗi ô 0,5 ms. Chu kì tín hiệu là{{ddk(4,2)}}
= 2 ms
- 4 ms
- 8 ms
- 0,5 ms
> 4 ô × 0,5 ms.
? Công thức tính sai số tuyệt đối trung bình của 3 lần đo là
= $\overline{\Delta T} = \dfrac{\Delta T_1+\Delta T_2+\Delta T_3}{3}$
- $\overline{\Delta T} = \Delta T_1+\Delta T_2+\Delta T_3$
- $\overline{\Delta T} = \dfrac{T_1+T_2+T_3}{3}$
- $\overline{\Delta T} = T_1 - T_3$
> Với ΔTᵢ là độ lệch của mỗi lần đo so với giá trị trung bình.
? Vai trò của bộ khuếch đại trong thí nghiệm là
= làm tín hiệu điện từ micro mạnh lên
- làm âm thoa kêu to hơn
- thay đổi tần số âm
- đo thời gian
> Tín hiệu từ micro thường rất yếu.
? Đại lượng đọc trực tiếp từ màn hình để tính tần số âm là
= chu kì
- bước sóng
- tốc độ truyền âm
- cường độ âm
> f = 1/T.
?ds Về thí nghiệm đo tần số âm thoa bằng dao động kí.
+ Tần số tín hiệu điện bằng tần số âm. > Micro chuyển đổi trung thực theo thời gian.
- Phải biết tốc độ truyền âm mới tính được tần số. > Chỉ cần chu kì.
+ Nên đo nhiều lần rồi lấy trung bình. > Giảm sai số ngẫu nhiên.
- Gõ âm thoa càng mạnh thì tần số đo được càng lớn. > Chỉ biên độ tăng.
?ds Màn hình dao động kí đặt 1 ms/ô như hình.{{ddk(2.5,2)}}
+ Hai chu kì chiếm 5 ô. > Trên 10 ô có 4 chu kì.
+ Chu kì là 2,5 ms. > 5 ms : 2.
+ Tần số là 400 Hz. > 1 : 0,0025.
- Nếu đặt 0,5 ms/ô thì mỗi chu kì chiếm 1,25 ô. > Chiếm 5 ô.
?ds Kết quả đo tần số âm thoa là f = 512 ± 4 Hz.
+ Giá trị trung bình là 512 Hz. > Theo cách viết kết quả.
+ Sai số tuyệt đối là 4 Hz. > Phần sau dấu ±.
- Sai số tỉ đối khoảng 4%. > 4 : 512 ≈ 0,8%.
+ Giá trị 510 Hz nằm trong khoảng kết quả đo. > Từ 508 đến 516 Hz.
?so Một chu kì chiếm 2 ô, mỗi ô 2 ms. Tần số âm là bao nhiêu? | 250 | Hz
> T = 4 ms, f = 1 : 0,004 = 250 Hz.
?so Ba lần đo tần số: 436 Hz; 441 Hz; 445 Hz. Giá trị trung bình làm tròn đến hàng phần mười là bao nhiêu? | 440.7 | Hz
~ gan((436+441+445)/3, 440.667)
> (436 + 441 + 445) : 3 ≈ 440,7 Hz.
?so Âm thoa 256 Hz. Chu kì của âm là bao nhiêu mili giây (làm tròn đến phần trăm)? | 3.91 | ms
~ gan(1000/256, 3.906)
> T = 1 : 256 ≈ 3,91·10⁻³ s = 3,91 ms.
# vd | Bài tập vận dụng | Trung bình | 40
? Trên màn hình đặt 2 ms/ô, quan sát 5 chu kì chiếm đúng 10 ô. Tần số tín hiệu là
= 250 Hz
- 500 Hz
- 100 Hz
- 50 Hz
> 5T = 20 ms, T = 4 ms.
? Âm thoa 500 Hz, dao động kí đặt 0,5 ms/ô. Một chu kì chiếm
= 4 ô
- 2 ô
- 1 ô
- 8 ô
> T = 2 ms.
? Muốn thấy khoảng 5 chu kì của âm 1000 Hz trên màn rộng 10 ô, nên đặt TIME/DIV là
= 0,5 ms/ô
- 5 ms/ô
- 0,05 ms/ô
- 2 ms/ô
> 5 ms trải trên 10 ô.
? Người đọc có thể sai 0,1 ô khi đọc. Đo một chu kì dài 4 ô thì sai số tỉ đối là 2,5%. Đo 2 chu kì (8 ô) thì sai số tỉ đối còn
= 1,25%
- 5%
- 2,5%
- 0,25%
> 0,1 : 8.
? Hai hình dưới là tín hiệu của âm thoa X (trái) và Y (phải) với cùng TIME/DIV. So sánh đúng là{{ddk(5,2)}}{{ddk(2.5,2)}}
= tần số Y gấp đôi tần số X
- tần số X gấp đôi tần số Y
- hai tần số bằng nhau
- Y to gấp đôi X
> Chu kì Y bằng nửa chu kì X.
? Kết quả đo T = 2,00 ± 0,04 ms. Sai số tỉ đối của tần số là
= 2%
- 4%
- 0,04%
- 0,5%
> δf = δT = 0,04 : 2,00.
? Với T = 2,00 ± 0,04 ms, kết quả đo tần số là
= 500 ± 10 Hz
- 500 ± 0,04 Hz
- 500 ± 20 Hz
- 50 ± 1 Hz
> Δf = 500·2%.
? Nhóm học sinh đo âm thoa 440 Hz được 436 Hz. Sai lệch tỉ đối so với giá trị ghi trên âm thoa khoảng
= 0,9%
- 4%
- 9%
- 0,1%
~ gan(4/440, .00909)
> 4 : 440.
? Hình trên màn hình chạy liên tục, không đứng yên để đọc. Cách xử lí hợp lí là
= chỉnh đồng bộ (TRIGGER) hoặc dùng chức năng dừng hình
- gõ âm thoa nhẹ hơn
- tắt micro
- tăng khoảng cách từ âm thoa đến micro
> Cần đồng bộ để hình ổn định.
? Để kiểm tra micro và dao động kí hoạt động tốt trước khi đo, nên
= dùng một âm đã biết tần số và so kết quả đo
- đo ngay âm chưa biết
- tháo micro
- chỉ nhìn bằng mắt
> So với nguồn chuẩn.
?ds Bảng số liệu đo chu kì (giả định): 3,8 ms; 3,9 ms; 4,0 ms; 3,9 ms.
+ Giá trị trung bình là 3,9 ms. > 15,6 : 4.
+ Sai số tuyệt đối trung bình là 0,05 ms. > (0,1 + 0 + 0,1 + 0) : 4.
+ Tần số khoảng 256 Hz. > 1 : 0,0039.
- Sai số tỉ đối khoảng 5%. > 0,05 : 3,9 ≈ 1,3%.
~ gan(1/.0039, 256.4)
?ds Đo tần số một nốt đàn bằng dao động kí, đặt 1 ms/ô, 3 chu kì chiếm 9,1 ô.
+ Chu kì khoảng 3,03 ms. > 9,1 : 3.
+ Tần số khoảng 330 Hz. > 1 : 0,00303.
- Gảy nốt này mạnh hơn thì 3 chu kì chiếm ít ô hơn. > Chu kì không đổi.
- Chuyển sang 2 ms/ô thì 3 chu kì chiếm 18,2 ô. > Chiếm 4,55 ô.
~ gan(3000/9.1, 329.7)
?so Dao động kí đặt 0,2 ms/ô, 4 chu kì chiếm 8 ô. Tần số là bao nhiêu? | 2500 | Hz
> 4T = 1,6 ms, T = 0,4 ms, f = 2500 Hz.
?so Trên màn 10 ô đặt 1 ms/ô, tín hiệu 800 Hz hiện được bao nhiêu chu kì? | 8 | chu kì
> T = 1,25 ms; 10 : 1,25 = 8 chu kì.
?so Đo được T = 1,25 ms với sai số 0,01 ms. Sai số tuyệt đối của tần số là bao nhiêu? | 800*.01/1.25 | Hz
> f = 800 Hz; Δf = 800·0,01 : 1,25 = 6,4 Hz.
?tl Lập bảng kế hoạch thí nghiệm đo tần số âm thoa: mục đích, dụng cụ, các bước, bảng số liệu cần ghi.
> Mục đích: đo tần số âm do âm thoa phát ra.<br>Dụng cụ: âm thoa, búa cao su, micro, bộ khuếch đại, dao động kí, dây nối, nguồn điện.<br>Các bước: nối micro – khuếch đại – dao động kí; bật nguồn, chỉnh TIME/DIV và VOLTS/DIV; gõ âm thoa gần micro; dừng hình, đọc số ô của n chu kì; lặp lại ít nhất 3 lần.<br>Bảng: lần đo, TIME/DIV, số chu kì n, số ô, T, f, giá trị trung bình, sai số.
?tl Một học sinh ghi số liệu: TIME/DIV = 0,5 ms/ô; 4 chu kì chiếm lần lượt 18,1; 18,2; 18,3 ô trong ba lần đo (giả định). Tính chu kì, tần số trung bình và sai số tuyệt đối trung bình của chu kì.
~ gan(18.2*.5/4, 2.275) and gan(1000/2.275, 439.6) and gan(.2/3*.5/4, .00833)
> Số ô trung bình 18,2; T = 18,2·0,5 : 4 = 2,275 ms; f = 1 : T ≈ 440 Hz.<br>Sai số trung bình của số ô: (0,1 + 0 + 0,1) : 3 ≈ 0,067 ô, suy ra ΔT ≈ 0,067·0,5 : 4 ≈ 0,008 ms.
# nc | Bài tập nâng cao | Nâng cao | 35
? Dùng điện thoại quay chậm 240 hình/giây thay cho dao động kí để đo tần số âm thoa 440 Hz thì không phù hợp vì
= mỗi chu kì âm thoa chỉ khoảng 2,3 ms, ngắn hơn thời gian giữa hai hình
- điện thoại không quay được vật nhỏ
- âm thoa không dao động
- điện thoại không có micro
~ gan(1000/240, 4.17)
> Hai hình cách nhau khoảng 4,2 ms.
? Một phần mềm ghi âm lấy 44 100 mẫu mỗi giây. Trong một chu kì của âm 441 Hz có
= 100 mẫu
- 441 mẫu
- 44 100 mẫu
- 10 mẫu
> 44 100 : 441.
? Hai âm thoa 440 Hz và 400 Hz hiện trên hai màn cùng TIME/DIV. Trong cùng bề rộng chứa 11 chu kì của âm 440 Hz có bao nhiêu chu kì của âm 400 Hz?
= 10
- 11
- 12,1
- 9
> Số chu kì tỉ lệ với tần số.
? TIME/DIV của dao động kí bị lệch: giá trị thật lớn hơn giá trị ghi 2%. Tần số tính được theo giá trị ghi
= lớn hơn giá trị thật khoảng 2%
- nhỏ hơn giá trị thật khoảng 2%
- đúng bằng giá trị thật
- lớn hơn khoảng 4%
> T tính được nhỏ hơn thật nên f lớn hơn. Đây là sai số hệ thống.
?ds Hai nhóm đo cùng một âm thoa 512 Hz. Nhóm 1: 511 ± 3 Hz; nhóm 2: 505 ± 2 Hz.
+ Kết quả nhóm 1 phù hợp với giá trị ghi trên âm thoa. > 512 nằm trong khoảng 508 đến 514.
- Kết quả nhóm 2 phù hợp với giá trị ghi trên âm thoa. > 512 nằm ngoài khoảng 503 đến 507.
+ Nhóm 2 có thể mắc sai số hệ thống. > Các lần đo gần nhau nhưng lệch khỏi giá trị chuẩn.
- Sai số nhỏ hơn thì kết quả chắc chắn đúng hơn. > Sai số ngẫu nhiên nhỏ không loại được sai số hệ thống.
?so Đo 20 chu kì tín hiệu được 39,2 ms. Tần số là bao nhiêu (làm tròn đến hàng đơn vị)? | 510 | Hz
~ gan(20/.0392, 510.2)
> T = 1,96 ms, f = 1 : 0,00196 ≈ 510 Hz.
?so Người đọc sai tối đa 0,1 ô. Mỗi chu kì dài 2,5 ô. Cần đo ít nhất bao nhiêu chu kì để sai số tỉ đối không quá 1%? | 4 | chu kì
> 0,1 : (2,5n) ≤ 0,01 nên n ≥ 4.
?tl Chỉ có một điện thoại cài phần mềm ghi âm hiện đồ thị và một âm thoa chưa biết tần số. Trình bày cách đo tần số và cách đánh giá kết quả.
> Gõ âm thoa gần micro điện thoại ở nơi yên tĩnh, ghi âm vài giây. Phóng to đồ thị theo thời gian, chọn một đoạn có n chu kì (n khoảng 10 đến 20), đọc thời điểm đầu và cuối, T = Δt/n, f = 1/T.<br>Lặp lại ít nhất 3 lần ở các đoạn khác nhau, tính trung bình và sai số. Kiểm tra cách làm bằng một âm đã biết tần số (ví dụ phần mềm phát âm 440 Hz).
?tl Giải thích vì sao tín hiệu trên dao động kí khi gõ âm thoa nhỏ dần theo thời gian nhưng chu kì hầu như không đổi.
> Dao động của âm thoa là dao động tắt dần: năng lượng mất dần do phát âm và ma sát trong kim loại nên biên độ giảm, hình thấp dần.<br>Chu kì phụ thuộc cấu tạo của âm thoa (kích thước, vật liệu), không phụ thuộc biên độ nên hầu như không đổi.
""")
