from hoa11 import bai
B = bai(13, "Cấu tạo hóa học hợp chất hữu cơ", "🧩", """
📜 | Thuyết cấu tạo hóa học | Ba luận điểm chính
✏️ | Công thức cấu tạo | Đầy đủ, thu gọn, khung phân tử
🔀 | Đồng phân | Cùng công thức phân tử, khác cấu tạo
🪜 | Đồng đẳng | Hơn kém nhau nhóm CH₂, tính chất tương tự
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thuyết cấu tạo hóa học
{{bang("Chất|Ethanol|Dimethyl ether;;Công thức cấu tạo|CH₃–CH₂–OH|CH₃–O–CH₃;;Nhiệt độ sôi|78,3 °C|–24,9 °C;;Tan trong nước|Vô hạn|Ít tan;;Tác dụng với Na|Giải phóng H₂|Không phản ứng")}}
: a) Hai chất trên có [[cùng|khác]] công thức phân tử nhưng tính chất khác nhau vì [[thứ tự liên kết|số nguyên tử|phân tử khối]] khác nhau.
: b) Trong phân tử, các nguyên tử liên kết với nhau theo đúng [[hóa trị|khối lượng|màu sắc]] và theo một thứ tự nhất định.
: c) Trong hợp chất hữu cơ, carbon có hóa trị [[IV|II|VI]]. Các nguyên tử carbon có thể liên kết với nhau tạo thành mạch carbon.
: d) Tính chất của các chất phụ thuộc vào [[thành phần phân tử và cấu tạo hóa học|chỉ phân tử khối|chỉ số nguyên tử C]].
@ Hoạt động 2. Các loại mạch carbon
% Mạch hở không phân nhánh | Mạch hở phân nhánh | Mạch vòng
* {{zig(5,"","","")}} :: Mạch hở không phân nhánh
* {{zig(4,"","2:","")}} :: Mạch hở phân nhánh
* {{benz("","",False)}} :: Mạch vòng
@ Hoạt động 3. Cách biểu diễn công thức cấu tạo
Propan-1-ol: dạng thu gọn `CH3–CH2–CH2–OH`, dạng khung phân tử:
{{zig(3,"","3:OH","")}}
: a) Trong công thức khung phân tử, mỗi đầu đoạn thẳng hoặc điểm gấp khúc là một nguyên tử [[carbon|hydrogen|oxygen]].
: b) Phân tử trong hình có [[3|2|4]] nguyên tử carbon và công thức phân tử là [[`C3H8O`|`C3H6O`|`C2H6O`]].
@ Hoạt động 4. Đồng phân
: a) Những hợp chất khác nhau nhưng có cùng [[công thức phân tử|công thức cấu tạo|nhiệt độ sôi]] là đồng phân của nhau.
% Đồng phân mạch carbon | Đồng phân loại nhóm chức | Đồng phân vị trí nhóm chức
* `CH3CH2CH2CH3` và `(CH3)2CHCH3` :: Đồng phân mạch carbon
* `CH3CH2OH` và `CH3OCH3` :: Đồng phân loại nhóm chức
* `CH3CH2CH2OH` và `CH3CH(OH)CH3` :: Đồng phân vị trí nhóm chức
@ Hoạt động 5. Đồng đẳng
: a) Các chất `CH4`, `C2H6`, `C3H8`, `C4H10` hơn kém nhau một hay nhiều nhóm [[`CH2`|`CH3`|CH]].
: b) Chúng có tính chất hóa học [[tương tự|khác hẳn]] nhau nên là các chất [[đồng đẳng|đồng phân]].
: c) Công thức chung của dãy đồng đẳng methane (alkane) là [[`C_{n}H_{2n+2}`|`C_{n}H_{2n}`|`C_{n}H_{2n-2}`]].
! đồng phân: cùng công thức phân tử, khác cấu tạo. Đồng đẳng: khác nhau một hay nhiều nhóm `CH2`, tính chất hóa học tương tự.
@@ II. Luyện tập
@ Bài 1. Đồng phân hay đồng đẳng?
% Đồng phân | Đồng đẳng | Không thuộc hai loại trên
* `CH3OH` và `CH3CH2OH` :: Đồng đẳng
* `CH3CHO` và `CH3CH2OH` :: Không thuộc hai loại trên
* `CH3COOH` và `HCOOCH3` :: Đồng phân
* `CH2=CH2` và `CH2=CH–CH3` :: Đồng đẳng
@w Bài 2. Viết công thức cấu tạo
Viết công thức cấu tạo các đồng phân có công thức phân tử `C3H8O` và `C5H12`.
> `C3H8O`: `CH3–CH2–CH2–OH`; `CH3–CH(OH)–CH3`; `CH3–O–CH2–CH3`.<br>`C5H12`: `CH3–CH2–CH2–CH2–CH3`; `(CH3)2CH–CH2–CH3`; `C(CH3)4`.
@@ III. Vận dụng
@w Bài 3. Vì sao có nhiều hợp chất hữu cơ?
Công thức `C10H22` có tới 75 đồng phân cấu tạo. Dùng thuyết cấu tạo hóa học giải thích vì sao số lượng hợp chất hữu cơ nhiều hơn hẳn hợp chất vô cơ.
> Carbon có hóa trị IV, các nguyên tử C liên kết được với nhau tạo mạch hở, mạch nhánh, mạch vòng và liên kết với nguyên tố khác. Cùng một công thức phân tử có thể có nhiều thứ tự liên kết, mỗi thứ tự là một chất. Số nguyên tử C càng lớn thì số đồng phân càng nhiều.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Theo thuyết cấu tạo hóa học, trong phân tử hợp chất hữu cơ, các nguyên tử liên kết với nhau
= theo đúng hóa trị và theo một thứ tự nhất định
- theo thứ tự bất kì
- bằng liên kết ion
- không theo hóa trị
> Thay đổi thứ tự liên kết sẽ tạo ra chất khác.
? Trong hợp chất hữu cơ, carbon luôn có hóa trị
= IV
- II
- III
- VI
> Mỗi nguyên tử C tạo bốn liên kết cộng hóa trị (tính cả liên kết trong liên kết bội).
? Đồng phân là những hợp chất khác nhau nhưng có cùng
= công thức phân tử
- công thức cấu tạo
- tính chất hóa học
- nhiệt độ sôi
> Cấu tạo khác nhau nên tính chất khác nhau.
? Cặp chất nào là đồng phân của nhau?
= `CH3CH2OH` và `CH3OCH3`
- `CH3OH` và `C2H5OH`
- `CH4` và `C2H6`
- `C2H4` và `C2H2`
> Cùng công thức phân tử `C2H6O`.
? Cặp chất nào là đồng đẳng của nhau?
= `CH3OH` và `CH3CH2OH`
- `CH3OH` và `CH3OCH3`
- `CH3CH2OH` và `CH3OCH3`
- `C2H6` và `C2H4`
> Hơn kém một nhóm `CH2` và cùng nhóm –OH.
? Hai chất trong một dãy đồng đẳng, đứng kế tiếp nhau, có phân tử khối hơn kém nhau
= 14
- 12
- 16
- 28
> Khối lượng một nhóm `CH2` là 14.
? Công thức nào sau đây viết đúng hóa trị của các nguyên tố?
= `CH3–CH2–OH`
- `CH3–CH3–OH`
- `CH2–CH2–OH`
- `CH3–CH–OH`
> Kiểm tra: mỗi C có 4 liên kết, O có 2, H có 1.
? Đồng phân mạch hở, có nhánh của `C4H10` là
= `(CH3)2CH–CH3`
- `CH3–CH2–CH2–CH3`
- `CH3–CH2–CH3`
- `(CH3)4C`
> Còn gọi là isobutane (2-methylpropane).
? Số đồng phân cấu tạo của `C5H12` là
= 3
- 2
- 4
- 5
> Mạch thẳng, một nhánh, hai nhánh.
? Mạch carbon của cyclohexane thuộc loại
= mạch vòng
- mạch hở không phân nhánh
- mạch hở phân nhánh
- không có mạch carbon
> Sáu nguyên tử C tạo thành vòng kín.
? Công thức khung phân tử {{zig(4,"","","")}} biểu diễn phân tử nào?
= `CH3CH2CH2CH3`
- `CH3CH2CH3`
- `CH3CH2CH2CH2CH3`
- `CH2=CHCH=CH2`
> Hai đầu mút và hai điểm gấp khúc là bốn nguyên tử C.
? Hai chất `CH3CH2CH2OH` và `CH3CH(OH)CH3` là đồng phân về
= vị trí nhóm chức
- loại nhóm chức
- mạch carbon
- hình học
> Cùng nhóm –OH nhưng gắn vào C khác nhau.
? Chất nào thuộc dãy đồng đẳng của ethylene `C2H4`?
= `C3H6` có một liên kết đôi
- `C2H6`
- `C2H2`
- `C3H8`
> Dãy alkene có công thức chung `C_{n}H_{2n}`.
? Công thức cấu tạo cho biết
= thứ tự và cách liên kết giữa các nguyên tử
- chỉ số nguyên tử của mỗi nguyên tố
- khối lượng riêng
- màu sắc của chất
> Từ công thức cấu tạo dự đoán được nhóm chức và tính chất.
? `CH4` là chất khí dễ cháy, `CCl4` là chất lỏng không cháy. Sự khác nhau này do
= thành phần phân tử khác nhau
- cùng công thức phân tử
- nhiệt độ phòng khác nhau
- số nguyên tử trong phân tử khác nhau
> Tính chất phụ thuộc vào thành phần phân tử (bản chất, số lượng nguyên tử) và cấu tạo.
? Các chất đồng đẳng của nhau có tính chất hóa học tương tự vì
= có cấu tạo hóa học tương tự nhau
- có cùng phân tử khối
- có cùng nhiệt độ sôi
- có cùng công thức phân tử
> Ví dụ methanol, ethanol đều có nhóm –OH.
?ds Cho các chất: `CH3CH2CH2CH3` (X), `(CH3)3CH` (Y), `CH3CH2CH3` (Z).
+ X và Y là đồng phân mạch carbon. > Cùng `C4H10`.
+ X và Z thuộc cùng dãy đồng đẳng. > Hơn kém một nhóm `CH2`.
- X và Y có cùng nhiệt độ sôi. > X sôi ở –0,5 °C, Y sôi thấp hơn (–11,7 °C).
- Z có đồng phân cấu tạo mạch nhánh. > `C3H8` chỉ có một cấu tạo.
?ds Xét công thức phân tử `C2H6O`.
+ Có 2 đồng phân cấu tạo. > `CH3CH2OH` và `CH3OCH3`.
+ Chỉ một đồng phân tác dụng với sodium. > Là `CH3CH2OH`.
- Hai đồng phân có cùng nhiệt độ sôi. > 78,3 °C và –24,9 °C.
- Hai đồng phân khác nhau về phân tử khối. > Đều là 46.
?ds Xét thuyết cấu tạo hóa học.
+ Tính chất của chất phụ thuộc vào thành phần phân tử và cấu tạo hóa học. > Luận điểm của thuyết.
- Thay đổi thứ tự liên kết giữa các nguyên tử không tạo ra chất mới. > Tạo ra chất khác.
+ Các nguyên tử C có thể liên kết với nhau tạo mạch carbon. > Mạch hở, mạch nhánh, mạch vòng.
- Mạch carbon luôn là mạch thẳng. > Có cả mạch nhánh, mạch vòng.
?tl Viết công thức cấu tạo thu gọn các đồng phân alcohol có công thức `C4H10O`.
> `CH3CH2CH2CH2OH`; `CH3CH2CH(OH)CH3`; `(CH3)2CHCH2OH`; `(CH3)3COH`.
?tl Phân biệt đồng phân và đồng đẳng. Mỗi loại lấy một ví dụ.
> Đồng phân: cùng công thức phân tử, khác cấu tạo, tính chất khác nhau. Ví dụ `CH3CH2OH` và `CH3OCH3`.<br>Đồng đẳng: thành phần hơn kém nhau một hay nhiều nhóm `CH2`, cấu tạo và tính chất hóa học tương tự. Ví dụ `CH3OH` và `C2H5OH`.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Số đồng phân cấu tạo có công thức `C3H8O` là
= 3
- 2
- 4
- 1
> Hai alcohol và một ether.
? Số đồng phân cấu tạo có công thức `C4H10O` là
= 7
- 4
- 3
- 6
> Bốn alcohol và ba ether.
? Số đồng phân alkene mạch hở (chỉ tính đồng phân cấu tạo) của `C4H8` là
= 3
- 2
- 4
- 5
> `CH2=CHCH2CH3`; `CH3CH=CHCH3`; `CH2=C(CH3)2`.
? Số công thức cấu tạo của `C3H7Cl` là
= 2
- 1
- 3
- 4
> `CH3CH2CH2Cl` và `CH3CHClCH3`.
? Trong các chất `CH3COOH`, `HCOOCH3`, `C2H5OH`, `CH3OCH3`, `CH3CHO`, số cặp chất là đồng phân của nhau là
= 2
- 1
- 3
- 4
> (`CH3COOH`, `HCOOCH3`) và (`C2H5OH`, `CH3OCH3`).
? Chất tiếp theo của `CH3CHO` trong dãy đồng đẳng có công thức là
= `CH3CH2CHO`
- `CH3COCH3`
- `CH3CH2OH`
- `CH2=CHCHO`
> Thêm một nhóm `CH2`, vẫn có nhóm –CHO.
? Công thức khung phân tử sau ứng với chất nào? {{zig(4,"","2:OH","")}}
= `CH3CH(OH)CH2CH3`
- `CH3CH2CH2CH2OH`
- `(CH3)2CHOH`
- `(CH3)3COH`
> Bốn C mạch chính, nhóm –OH ở C số 2.
? Chất X có công thức `C2H4O2`, tác dụng được với `NaHCO3` giải phóng `CO2`. Công thức cấu tạo của X là
= `CH3COOH`
- `HCOOCH3`
- `HOCH2CHO`
- `HOCH=CHOH`
> Chỉ acid tác dụng với `NaHCO3` tạo `CO2`.
? Dãy nào gồm các chất thuộc cùng một dãy đồng đẳng?
= `HCOOH`, `CH3COOH`, `C2H5COOH`
- `CH4`, `C2H4`, `C3H6`
- `CH3OH`, `C2H5OH`, `CH3OCH3`
- `C2H2`, `C3H6`, `C4H6`
> Đều có một nhóm –COOH, hơn kém nhau `CH2`.
? Chất X là đồng đẳng của methane, phân tử khối 72. Công thức phân tử của X là
= `C5H12`
- `C4H10`
- `C5H10`
- `C6H14`
> 14n + 2 = 72 nên n = 5.
? Hai đồng phân của nhau <b>không</b> thể khác nhau về
= phân tử khối
- nhiệt độ sôi
- nhóm chức
- mạch carbon
> Cùng công thức phân tử nên cùng phân tử khối.
? Hợp chất mạch hở `C3H4` có một liên kết ba. Công thức cấu tạo là
= CH≡C–CH₃
- CH₂=C=CH₂
- CH₂=CH–CH₃
- CH₃–CH₂–CH₃
> CH₂=C=CH₂ có hai liên kết đôi, không phải liên kết ba.
?ds Cho các chất: (1) `CH3CH2CHO`, (2) `CH3COCH3`, (3) `CH2=CHCH2OH`, (4) `CH3CHO`.
+ (1), (2), (3) là đồng phân của nhau. > Cùng công thức `C3H6O`.
+ (1) và (4) là đồng đẳng. > Cùng nhóm –CHO, hơn kém một `CH2`.
- (2) và (4) là đồng đẳng. > Khác nhóm chức: ketone và aldehyde.
- (1) và (3) có cùng nhóm chức. > Aldehyde và alcohol không no.
?ds Hợp chất X có công thức `C4H10O`.
+ X có thể là alcohol hoặc ether. > Có 4 alcohol và 3 ether.
- X có thể là aldehyde. > Aldehyde no 4 C là `C4H8O`.
+ Nếu X tác dụng với sodium giải phóng `H2` thì X là alcohol. > Ether không phản ứng với Na.
- Có 3 cấu tạo ứng với X là alcohol. > Có 4.
?so Ứng với công thức `C4H10` có bao nhiêu đồng phân cấu tạo? | 2 |
> Butane và 2-methylpropane: 2.
?so Alkyne mạch hở `C5H8` (một liên kết ba) có bao nhiêu đồng phân cấu tạo? | 3 |
> Pent-1-yne, pent-2-yne, 3-methylbut-1-yne: 3.
?so Chất Y là đồng đẳng của ethylene, phân tử khối 56. Số nguyên tử C trong phân tử Y là bao nhiêu? | 4 |
> 14n = 56 nên n = 4.
?so Phân tử có khung `(CH3)2CHCH2CH3` có bao nhiêu nguyên tử C bậc một (chỉ liên kết với một nguyên tử C khác)? | 3 |
> Hai nhóm `CH3` ở nhánh và một nhóm `CH3` cuối mạch: 3.
?tl Chất X có công thức `C3H6O2`, làm quỳ tím hóa đỏ; chất Y là đồng phân của X, không làm đổi màu quỳ tím và thuộc loại ester. Viết công thức cấu tạo có thể có của X và Y.
> X là carboxylic acid: `CH3CH2COOH`.<br>Y là ester: `HCOOCH2CH3` hoặc `CH3COOCH3`.
?tl Viết công thức cấu tạo các alkyne từ 3 đến 4 nguyên tử carbon và cho biết chất nào là đồng phân, chất nào là đồng đẳng của nhau.
> C₃: CH≡C–CH₃.<br>C₄: CH≡C–CH₂–CH₃ và CH₃–C≡C–CH₃.<br>Hai chất `C4H6` là đồng phân của nhau (vị trí liên kết ba). Các chất `C3H4` và `C4H6` là đồng đẳng, đều thuộc dãy đồng đẳng của acetylene.
# nc | Bài tập vận dụng | Nâng cao | 35
? Alkane X có công thức `C5H12`, trong phân tử có một nguyên tử C liên kết với bốn nguyên tử C khác. X là
= `C(CH3)4`
- `CH3CH2CH2CH2CH3`
- `(CH3)2CHCH2CH3`
- `(CH3)3CCH2CH3`
> Nguyên tử C trung tâm liên kết với bốn nhóm `CH3`. Chất cuối có 6 C.
? Số đồng phân cấu tạo của `C6H14` là
= 5
- 4
- 3
- 6
> Hexane; 2-methylpentane; 3-methylpentane; 2,2-dimethylbutane; 2,3-dimethylbutane.
? Chất X có công thức `C3H6O`, phổ IR có tín hiệu ở 1 715 `cm^-1`, không có tín hiệu quanh 2 720 và 2 820 `cm^-1`, không có tín hiệu O–H. X là
= `CH3COCH3`
- `CH3CH2CHO`
- `CH2=CHCH2OH`
- `CH2=CH–O–CH3`
> Có C=O nhưng không có nhóm –CHO nên là ketone.
? Chất X mạch hở, chứa C, H, O; phân tử khối 60, tác dụng với Na giải phóng `H2` nhưng không có liên kết C=O và C=C. Số cấu tạo thỏa mãn (mỗi C gắn tối đa một nhóm –OH, chỉ có một nguyên tử O) là
= 2
- 1
- 3
- 4
> Một O: còn 44 là `C3H8`, X là `C3H8O`, alcohol: `CH3CH2CH2OH` và `CH3CH(OH)CH3`.
?ds Hợp chất X chứa 64,86% C; 13,51% H; 21,63% O, phổ MS có `[M^+]` với m/z = 74, phổ IR có tín hiệu rộng ở khoảng 3 350 `cm^-1`.
+ Công thức phân tử của X là `C4H10O`. > 5,405 : 13,51 : 1,352 = 4 : 10 : 1.
- X có 7 công thức cấu tạo phù hợp. > Có O–H nên là alcohol: 4 cấu tạo.
+ X tác dụng với sodium giải phóng `H2`. > Do có nhóm –OH.
- X là đồng đẳng của dimethyl ether. > X là alcohol, khác nhóm chức.
?so Hợp chất `C3H9N` là amine, trong đó N liên kết với 1, 2 hoặc 3 nhóm alkyl. Có bao nhiêu đồng phân cấu tạo? | 4 |
> `CH3CH2CH2NH2`; `(CH3)2CHNH2`; `CH3NHCH2CH3`; `(CH3)3N`: 4.
?so Chất X là đồng đẳng của ethanol. Đốt cháy hoàn toàn 0,1 mol X thu được 0,4 mol `CO2`. Phân tử khối của X là bao nhiêu? | 74 |
> X có 4 C: `C4H10O`, phân tử khối 74.
?tl Ba chất A, B, C mạch hở cùng có công thức `C3H6O`. A có nhóm –OH; B có nhóm –CHO; C có nhóm C=O liên kết với hai nhóm `CH3`. Viết công thức cấu tạo và cho biết dùng phổ IR phân biệt A với B, C thế nào.
> A: `CH2=CH–CH2–OH`; B: `CH3–CH2–CHO`; C: `CH3–CO–CH3`.<br>A có tín hiệu rộng của O–H ở 3 500 – 3 200 `cm^-1`, không có C=O. B và C có tín hiệu C=O khoảng 1 700 `cm^-1`, không có O–H; B còn có hai tín hiệu C–H của –CHO ở 2 900 – 2 700 `cm^-1`.
?tl Hợp chất X chứa 82,76% C và 17,24% H, phổ MS có `[M^+]` với m/z = 58. Lập công thức phân tử, viết công thức cấu tạo các đồng phân và cho biết chất kế tiếp trong dãy đồng đẳng.
> x : y = 82,76/12 : 17,24/1 = 6,897 : 17,24 = 2 : 5. `(C2H5)_{n}`: 29n = 58, n = 2: `C4H10`.<br>Đồng phân: `CH3CH2CH2CH3` và `(CH3)2CHCH3`.<br>Chất kế tiếp trong dãy đồng đẳng: `C5H12`.
""")
