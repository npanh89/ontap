from thpt import bai
B = bai("sinh10", 14, "Phân giải và tổng hợp các chất trong tế bào", "🍃", """
🔥 | Hô hấp tế bào | Đường phân, Krebs, chuỗi truyền electron
🍶 | Lên men | Lactate và ethanol
🍃 | Quang hợp | Pha sáng và chu trình Calvin
🧫 | Hóa tổng hợp, quang khử | Ở vi khuẩn
""", r"""
@@ I. Phân giải các chất và giải phóng năng lượng
@ Hoạt động 1. Khái niệm phân giải
: a) Phân giải là quá trình [[phá vỡ|hình thành]] các liên kết trong phân tử sinh học, tạo ra phân tử [[nhỏ hơn|lớn hơn]] và [[giải phóng|tiêu tốn]] năng lượng.
: b) Năng lượng giải phóng một phần tích lũy trong [[ATP|DNA|nước]], phần còn lại thành [[nhiệt|ánh sáng|âm thanh]].
@ Hoạt động 2. Ba giai đoạn của hô hấp tế bào
: Phương trình tổng quát: `C6H12O6` + 6`O2` → 6[[`CO2`|CO|`C2H5OH`]] + 6`H2O` + năng lượng (ATP và nhiệt).
% Đường phân | Chu trình Krebs | Chuỗi truyền electron
* Xảy ra ở tế bào chất, không cần `O2` :: Đường phân
* Một glucose tạo 2 pyruvate, 2 ATP, 2 NADH :: Đường phân
* Xảy ra ở chất nền ti thể, giải phóng `CO2` :: Chu trình Krebs
* Xảy ra ở màng trong ti thể, tạo nhiều ATP nhất :: Chuỗi truyền electron
* `O2` nhận electron cuối cùng, tạo ra nước :: Chuỗi truyền electron
! trước khi vào chu trình Krebs, mỗi pyruvate được biến đổi thành acetyl-CoA, giải phóng 1 phân tử `CO2`.
@ Hoạt động 3. Lên men
% Lên men lactate | Lên men ethanol
* Sản phẩm là lactate :: Lên men lactate
* Sản phẩm là ethanol và `CO2` :: Lên men ethanol
* Xảy ra ở tế bào cơ khi thiếu `O2`, làm sữa chua :: Lên men lactate
* Nấm men làm rượu, bánh mì :: Lên men ethanol
: a) Lên men diễn ra ở [[tế bào chất|ti thể|lục lạp]], [[không có|có]] chuỗi truyền electron.
: b) Từ một phân tử glucose, lên men chỉ tạo [[2|30 – 32|10]] ATP, ít hơn nhiều so với hô hấp hiếu khí.
@@ II. Tổng hợp các chất và tích lũy năng lượng
@ Hoạt động 4. Khái niệm tổng hợp
: Tổng hợp là quá trình tạo chất [[phức tạp từ chất đơn giản|đơn giản từ chất phức tạp]], [[tiêu tốn|giải phóng]] năng lượng; năng lượng được tích lũy trong các liên kết hóa học.
% Amino acid | Glucose | Nucleotide | Glycerol và acid béo
* Protein được tổng hợp từ :: Amino acid
* Tinh bột được tổng hợp từ :: Glucose
* Nucleic acid được tổng hợp từ :: Nucleotide
* Dầu, mỡ được tổng hợp từ :: Glycerol và acid béo
@ Hoạt động 5. Hai pha của quang hợp
% Pha sáng | Chu trình Calvin (pha tối)
* Xảy ra ở màng thylakoid, cần ánh sáng :: Pha sáng
* Phân li nước, giải phóng `O2` :: Pha sáng
* Tạo ra ATP và NADPH :: Pha sáng
* Xảy ra ở chất nền lục lạp, cố định `CO2` :: Chu trình Calvin (pha tối)
* Dùng ATP, NADPH để tạo carbohydrate :: Chu trình Calvin (pha tối)
! chu trình Calvin không cần ánh sáng trực tiếp nhưng phụ thuộc ATP, NADPH của pha sáng.
@ Hoạt động 6. Quang hợp, quang khử, hóa tổng hợp
% Quang hợp ở thực vật | Quang khử ở vi khuẩn | Hóa tổng hợp ở vi khuẩn
* Dùng ánh sáng, lấy electron từ nước, giải phóng `O2` :: Quang hợp ở thực vật
* Dùng ánh sáng, lấy electron từ `H2S`, `H2`…, không giải phóng `O2` :: Quang khử ở vi khuẩn
* Dùng năng lượng từ oxi hóa chất vô cơ :: Hóa tổng hợp ở vi khuẩn
@ Hoạt động 7. Mối quan hệ giữa tổng hợp và phân giải
: a) Tổng hợp tạo ra [[nguyên liệu|enzyme]] cho quá trình phân giải.
: b) Phân giải cung cấp [[năng lượng và chất trung gian|ánh sáng]] cho quá trình tổng hợp.
! hai quá trình trái ngược nhau nhưng thống nhất trong tế bào.
@@ III. Luyện tập và vận dụng
@w Bài 1. Bảng tổng kết hô hấp tế bào
Kẻ bảng gồm nơi diễn ra, nguyên liệu, sản phẩm của ba giai đoạn (tính cho 1 glucose).
> Đường phân: tế bào chất; glucose; 2 pyruvate, 2 ATP, 2 NADH. Oxi hóa pyruvate và chu trình Krebs: chất nền ti thể; 2 pyruvate; 6 `CO2`, 2 ATP, 8 NADH, 2 `FADH2`. Chuỗi truyền electron: màng trong ti thể; NADH, `FADH2`, `O2`; nước và khoảng 26 đến 28 ATP.
@w Bài 2. Đau mỏi cơ
Vì sao khi vận động quá sức ta thấy mỏi cơ? Nêu cách phòng tránh.
> Vận động quá mạnh làm cơ không đủ `O2`, tế bào cơ lên men lactate, lactic acid tích tụ gây mỏi và ít ATP. Phòng tránh: khởi động kĩ, tập tăng dần, hít thở đúng cách, nghỉ giữa các hiệp, uống đủ nước.
@w Bài 3. Chứng minh
Dùng quang hợp và hô hấp để chứng minh chuyển hóa vật chất luôn đi kèm chuyển hóa năng lượng.
> Quang hợp biến `CO2`, nước thành chất hữu cơ, đồng thời chuyển quang năng thành hóa năng tích lũy trong chất hữu cơ. Hô hấp phân giải chất hữu cơ thành `CO2`, nước, đồng thời chuyển hóa năng đó thành ATP và nhiệt.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Hô hấp hiếu khí phân giải hoàn toàn glucose thành
= `CO2` và `H2O`
- lactate
- ethanol và `CO2`
- pyruvate
> Đồng thời giải phóng nhiều năng lượng.
? Giai đoạn đường phân diễn ra ở
= tế bào chất
- chất nền ti thể
- màng trong ti thể
- lục lạp
> Không cần `O2`.
? Đường phân một phân tử glucose tạo ra
= 2 pyruvate, 2 ATP, 2 NADH
- 1 pyruvate, 2 ATP, 2 NADH
- 2 pyruvate, 38 ATP
- 6 `CO2`, 2 ATP
> Là số ATP thực thu.
? Chu trình Krebs diễn ra ở
= chất nền ti thể
- tế bào chất
- màng trong ti thể
- màng thylakoid
> Acetyl-CoA được phân giải giải phóng `CO2`.
? Giai đoạn tạo ra nhiều ATP nhất trong hô hấp hiếu khí là
= chuỗi truyền electron
- đường phân
- chu trình Krebs
- oxi hóa pyruvate
> Ở màng trong ti thể.
? Trong hô hấp hiếu khí, chất nhận electron cuối cùng là
= `O2`
- `CO2`
- pyruvate
- NADH
> Tạo thành nước.
? Lên men một phân tử glucose thu được
= 2 ATP
- 4 ATP
- 10 ATP
- 30 – 32 ATP
> Chỉ tạo ATP ở đường phân.
? Sản phẩm của lên men ethanol là
= ethanol và `CO2`
- lactate
- pyruvate và `O2`
- acid béo
> Nấm men dùng trong làm bánh mì, rượu.
? Pha sáng của quang hợp diễn ra ở
= màng thylakoid
- chất nền lục lạp
- chất nền ti thể
- tế bào chất
> Nơi chứa hệ sắc tố và chuỗi truyền electron.
? `O2` sinh ra trong quang hợp có nguồn gốc từ
= `H2O`
- `CO2`
- glucose
- ATP
> Do nước bị phân li ở pha sáng.
? Sản phẩm của pha sáng dùng cho chu trình Calvin là
= ATP và NADPH
- ATP và `O2`
- glucose và NADPH
- `CO2` và ATP
> `O2` được thải ra ngoài.
? Chu trình Calvin có vai trò
= cố định `CO2`, tạo carbohydrate
- phân li nước, tạo `O2`
- hấp thụ ánh sáng
- tạo ATP và NADPH
> Diễn ra ở chất nền lục lạp.
? Quang khử ở vi khuẩn khác quang hợp ở thực vật là
= không dùng nước làm nguồn electron, không giải phóng `O2`
- không dùng ánh sáng
- không dùng `CO2`
- không tạo chất hữu cơ
> Dùng `H2S`, `H2`, S… thay cho nước.
? Hóa tổng hợp dùng năng lượng từ
= phản ứng oxi hóa chất vô cơ
- ánh sáng mặt trời
- phân giải glucose
- nhiệt của môi trường
> Gặp ở một số nhóm vi khuẩn như vi khuẩn nitrate hóa.
? Ví dụ về quá trình tổng hợp là
= tạo protein từ amino acid
- đường phân glucose
- tiêu hóa tinh bột
- lên men lactate
> Ba ý còn lại là phân giải.
?ds Xét hô hấp hiếu khí và lên men.
+ Cả hai đều bắt đầu bằng đường phân. > Glucose thành pyruvate.
- Lên men diễn ra ở ti thể. > Ở tế bào chất.
+ Hô hấp hiếu khí tạo nhiều ATP hơn. > Glucose được phân giải hoàn toàn.
- Lên men cần `O2` để tạo lactate. > Không cần `O2`.
?ds Xét quang hợp.
+ Pha sáng chuyển quang năng thành hóa năng trong ATP, NADPH. > Nhờ hệ sắc tố quang hợp.
- Chu trình Calvin giải phóng `O2`. > `O2` sinh ra ở pha sáng.
+ Quang hợp cung cấp chất hữu cơ cho hầu hết sinh vật. > Sinh vật dị dưỡng phụ thuộc sinh vật tự dưỡng.
- Mọi tế bào thực vật đều quang hợp. > Chỉ tế bào có lục lạp, được chiếu sáng.
?ds Xét mối quan hệ giữa tổng hợp và phân giải.
+ Phân giải cung cấp năng lượng cho tổng hợp. > Thông qua ATP.
+ Tổng hợp tạo chất hữu cơ làm nguyên liệu cho phân giải. > Ví dụ glycogen, tinh bột.
- Hai quá trình không thể cùng xảy ra trong một tế bào. > Cả hai diễn ra đồng thời.
- Năng lượng từ phân giải chuyển hết vào ATP. > Một phần thoát ra dưới dạng nhiệt.
?tl Trình bày ba giai đoạn của hô hấp tế bào (nơi diễn ra, sản phẩm chính).
> Đường phân (tế bào chất): glucose thành 2 pyruvate, 2 ATP, 2 NADH. Oxi hóa pyruvate và chu trình Krebs (chất nền ti thể): tạo `CO2`, NADH, `FADH2`, ATP. Chuỗi truyền electron (màng trong ti thể): electron từ NADH, `FADH2` truyền đến `O2` tạo nước và phần lớn ATP.
?tl Trình bày hai pha của quang hợp và mối quan hệ giữa chúng.
> Pha sáng (màng thylakoid): dùng ánh sáng, nước, tạo ATP, NADPH và `O2`. Chu trình Calvin (chất nền): dùng ATP, NADPH để biến `CO2` thành carbohydrate, trả lại ADP, NADP⁺. Pha sáng cung cấp năng lượng cho chu trình Calvin; chu trình Calvin cung cấp ADP, NADP⁺ cho pha sáng.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Cho bột nở (nấm men) vào bột bánh, bột phồng lên do
= nấm men lên men tạo khí `CO2`
- nấm men quang hợp tạo `O2`
- nấm men tạo ra lactate
- bột hút nước từ không khí
> Ethanol tạo ra sẽ bay hơi khi nướng.
? Khi che tối hoàn toàn một cây xanh, chu trình Calvin sớm dừng lại vì
= thiếu ATP và NADPH từ pha sáng
- thiếu `O2` từ pha sáng
- `CO2` không vào được lá
- enzyme của chu trình bị biến tính
> Hai pha có quan hệ chặt chẽ.
? Một chất độc ức chế chuỗi truyền electron ở màng trong ti thể. Hậu quả nặng nhất là
= lượng ATP giảm mạnh
- glucose tăng mạnh trong lục lạp
- tế bào không thể đường phân nữa ngay lập tức
- tế bào thải ra nhiều `O2`
> Phần lớn ATP được tạo ra ở giai đoạn này.
? So với hô hấp hiếu khí, sản phẩm của lên men còn nhiều năng lượng vì
= glucose chưa được phân giải hoàn toàn
- glucose được tổng hợp thêm
- ethanol, lactate chứa ATP
- lên men không có đường phân
> Lactate, ethanol vẫn là chất hữu cơ giàu năng lượng.
? Vi khuẩn lấy năng lượng từ phản ứng oxi hóa `NH3` để đồng hóa `CO2`. Kiểu chuyển hóa này là
= hóa tổng hợp
- quang hợp
- quang khử
- lên men
> Nguồn năng lượng là chất vô cơ.
? Khi làm việc nặng, ta thở nhanh hơn và cơ thể nóng lên vì
= hô hấp tế bào tăng, cần nhiều `O2`, tỏa nhiều nhiệt
- quang hợp tăng, cần nhiều `CO2`
- lên men ethanol trong cơ tăng
- cơ thể tổng hợp nhiều glycogen
> Chỉ một phần năng lượng được tích lũy trong ATP.
? Các chất trung gian của chu trình Krebs được tế bào dùng làm nguyên liệu tổng hợp amino acid. Điều này cho thấy
= phân giải cung cấp nguyên liệu cho tổng hợp
- tổng hợp và phân giải độc lập với nhau
- phân giải không tạo ra năng lượng
- tổng hợp không cần năng lượng
> Hai quá trình thống nhất với nhau.
?ds So sánh ba kiểu dùng năng lượng của sinh vật.{{bang("Tiêu chí | X | Y | Z;;Nguồn năng lượng | Ánh sáng | Ánh sáng | Oxi hóa chất vô cơ;;Giải phóng `O2` | Có | Không | Không")}}
+ X là quang hợp ở thực vật. > Lấy electron từ nước, giải phóng `O2`.
+ Y là quang khử. > Dùng ánh sáng nhưng không thải `O2`.
- Z là hô hấp hiếu khí. > Là hóa tổng hợp.
- Cả ba đều không tạo chất hữu cơ. > Cả ba đều tổng hợp chất hữu cơ từ `CO2`.
?ds Hai bình kín có cùng lượng nấm men và đường glucose: bình 1 sục `O2`, bình 2 không có `O2`.
+ Bình 2 tạo ra ethanol. > Nấm men lên men.
+ Nấm men ở bình 1 sinh trưởng nhanh hơn. > Hô hấp hiếu khí cho nhiều ATP hơn.
- Bình 1 không tạo ra `CO2`. > Hô hấp hiếu khí cũng tạo `CO2`.
- Để có lượng ATP bằng nhau, bình 2 dùng ít glucose hơn. > Bình 2 phải dùng nhiều glucose hơn.
?so Phân giải 5 phân tử glucose bằng lên men thu được bao nhiêu ATP? | 10 | ATP
> 5 · 2 = 10 ATP.
?so Coi hô hấp hiếu khí một phân tử glucose thu được 32 ATP, lên men thu được 2 ATP. Hiệu quả của hô hấp hiếu khí gấp bao nhiêu lần lên men? | 16 | lần
> 32 : 2 = 16.
?so Theo phương trình tổng quát của hô hấp hiếu khí, phân giải 3 phân tử glucose cần bao nhiêu phân tử `O2`? | 18 | phân tử
> Mỗi glucose cần 6 `O2`: 3 · 6 = 18.
?tl So sánh hô hấp hiếu khí và lên men.
> Giống: đều phân giải glucose, giải phóng năng lượng, đều có đường phân. Khác: hô hấp hiếu khí cần `O2`, diễn ra ở tế bào chất và ti thể, có chuỗi truyền electron, sản phẩm `CO2` và nước, nhiều ATP. Lên men không cần `O2`, diễn ra ở tế bào chất, không có chuỗi truyền electron, sản phẩm là lactate hoặc ethanol và `CO2`, chỉ 2 ATP.
?tl Vì sao nói quang hợp có vai trò quyết định đối với sự sống trên Trái Đất?
> Quang hợp biến quang năng thành hóa năng trong chất hữu cơ, là nguồn thức ăn và năng lượng cho hầu hết sinh vật; cung cấp `O2` cho hô hấp; hấp thụ `CO2`, góp phần điều hòa khí hậu.
# nc | Bài tập vận dụng | Nâng cao | 20
? Hồng cầu người trưởng thành không có ti thể. Chúng tạo ATP bằng
= đường phân và lên men lactate
- chu trình Krebs
- chuỗi truyền electron
- quang hợp
> Không có ti thể nên không có Krebs, chuỗi truyền electron ở ti thể.
? Chiếu sáng cho rong sống trong nước, trong đó nguyên tử oxygen của `H2O` được đánh dấu. Nguyên tử đánh dấu sẽ xuất hiện đầu tiên ở
= khí `O2` thoát ra
- glucose
- ATP
- `CO2`
> `O2` sinh ra từ phân li nước.
?ds Đo khí của một cây trong bình kín: ngoài sáng, mỗi giờ lượng `CO2` trong bình giảm 30 mg; trong tối, mỗi giờ tăng 10 mg. Coi hô hấp ở hai điều kiện như nhau.
+ Trong tối, cây chỉ hô hấp, không quang hợp. > `CO2` tăng do hô hấp.
+ Ngoài sáng, cây vừa quang hợp vừa hô hấp. > Hô hấp diễn ra cả ngày và đêm.
- Lượng `CO2` cây hấp thụ cho quang hợp mỗi giờ là 30 mg. > Là 30 + 10 = 40 mg vì còn dùng `CO2` do hô hấp tạo ra.
- Ngoài sáng, cây ngừng hô hấp. > Hô hấp vẫn diễn ra.
?so Cây trên được chiếu sáng 12 giờ và để tối 12 giờ. Lượng `CO2` trong bình giảm 30 mg mỗi giờ khi sáng, tăng 10 mg mỗi giờ khi tối. Sau 24 giờ lượng `CO2` giảm bao nhiêu mg? | 240 | mg
> 12 · 30 − 12 · 10 = 240 mg.
?tl Vì sao bảo quản nông sản cần hạn chế hô hấp? Nêu ba biện pháp và cơ sở khoa học.
> Hô hấp tiêu hao chất hữu cơ, sinh nhiệt và hơi nước làm nông sản giảm chất lượng, dễ mốc. Bảo quản lạnh: enzyme hoạt động chậm. Phơi, sấy khô (hạt): thiếu nước, enzyme hoạt động yếu. Tăng `CO2`, giảm `O2` (túi kín, kho kín): hạn chế hô hấp hiếu khí.
""")
