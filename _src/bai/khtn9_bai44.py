from k9 import bai
B = bai(44, "Nhiễm sắc thể giới tính và cơ chế xác định giới tính", "⚥", """
🧬 | NST giới tính | Khác nhau giữa giới đực và giới cái
👶 | Cơ chế xác định | Vì sao tỉ lệ nam : nữ xấp xỉ 1 : 1
🌡️ | Yếu tố ảnh hưởng | Nhiệt độ, hormone, ánh sáng
🐄 | Ứng dụng | Điều chỉnh tỉ lệ đực, cái trong sản xuất
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nhiễm sắc thể giới tính
: a) Ở người, tế bào lưỡng bội có [[22|23|44]] cặp NST thường và [[1|2|22]] cặp NST giới tính.
: b) Nữ có cặp NST giới tính [[XX|XY|XO]], nam có cặp [[XY|XX|YY]].
: c) NST giới tính mang gene quy định [[giới tính và cả một số tính trạng khác|chỉ riêng giới tính|mọi tính trạng của cơ thể]].
! NST thường tồn tại thành cặp tương đồng giống nhau ở hai giới; cặp NST giới tính khác nhau giữa giới đực và giới cái.
@ Hoạt động 2. Các kiểu NST giới tính
Chọn kiểu NST giới tính của mỗi trường hợp.
% XX | XY | ZW | ZZ | XO
* Con gà mái :: ZW
* Con gà trống :: ZZ
* Con ruồi giấm đực :: XY
* Con bò cái :: XX
* Con châu chấu đực :: XO
! ở người, động vật có vú, ruồi giấm: cái XX, đực XY. Ở chim, bướm: cái ZW, đực ZZ.
@ Hoạt động 3. Cơ chế xác định giới tính ở người
Sơ đồ: P: mẹ 44A + XX, bố 44A + XY.{{bang("Giao tử | 22A + X (tinh trùng) | 22A + Y (tinh trùng);;22A + X (trứng) | 44A + XX | 44A + XY")}}
: a) Mẹ cho [[một|hai|bốn]] loại trứng, bố cho [[hai|một|bốn]] loại tinh trùng về NST giới tính.
: b) Trứng thụ tinh với tinh trùng mang X tạo hợp tử phát triển thành [[con gái|con trai]].
: c) Trứng thụ tinh với tinh trùng mang Y tạo hợp tử phát triển thành [[con trai|con gái]].
: d) Giới tính của con được xác định khi [[thụ tinh|trứng chín|sinh ra]].
! hai loại tinh trùng có số lượng ngang nhau và khả năng thụ tinh như nhau nên tỉ lệ con trai : con gái xấp xỉ 1 : 1.
@ Hoạt động 4. Yếu tố ảnh hưởng đến sự phân hóa giới tính
% Yếu tố bên trong | Yếu tố bên ngoài
* Hormone sinh dục :: Yếu tố bên trong
* Nhiệt độ ấp trứng rùa :: Yếu tố bên ngoài
* Cường độ ánh sáng khi trồng cây :: Yếu tố bên ngoài
* Hun khói cho cây dưa chuột để tăng số hoa cái :: Yếu tố bên ngoài
* NST giới tính :: Yếu tố bên trong
! hiểu cơ chế xác định giới tính giúp điều chỉnh tỉ lệ đực, cái ở vật nuôi, cây trồng theo mục đích sản xuất.
@@ II. Luyện tập
@ Bài 1. Đúng hay sai?
% Đúng | Sai
* Giới tính của con do trứng của mẹ quyết định :: Sai
* Tinh trùng của người mang NST X hoặc NST Y :: Đúng
* NST giới tính chỉ có ở tế bào sinh dục :: Sai
* Ở gà, con mái cho hai loại trứng :: Đúng
@ Bài 2. Điền số
: a) Tế bào da của nam có [[44|46|22]] NST thường và [[2|1|46]] NST giới tính.
: b) Trứng của người có [[22|44|23]] NST thường và [[1|2|0]] NST X.
@w Bài 3. Sơ đồ lai
Viết sơ đồ giải thích vì sao ở gà, tỉ lệ trống : mái xấp xỉ 1 : 1.
> P: mái ZW × trống ZZ. Gà mái cho hai loại trứng Z và W với tỉ lệ bằng nhau, gà trống cho một loại tinh trùng Z. F<sub>1</sub>: 1 ZZ (trống) : 1 ZW (mái).
@@ III. Vận dụng
@w Bài 4. Quan niệm đúng hay sai?
Có người cho rằng "sinh con gái là do người mẹ". Em hãy dùng kiến thức di truyền để nhận xét.
> Quan niệm sai. Mẹ (XX) chỉ cho một loại trứng mang X. Bố (XY) cho hai loại tinh trùng mang X hoặc Y. Con là trai hay gái tùy trứng thụ tinh với tinh trùng mang Y hay mang X, và sự kết hợp này là ngẫu nhiên. Không được đổ lỗi cho mẹ hay phân biệt con trai, con gái.
@w Bài 5. Rùa biển và khí hậu
Trứng rùa biển ấp ở nhiệt độ cao nở ra nhiều con cái. Trái Đất nóng lên ảnh hưởng thế nào tới quần thể rùa?
> Nhiệt độ cát tăng làm phần lớn rùa con là rùa cái, tỉ lệ đực quá thấp. Về lâu dài khó ghép đôi, số trứng được thụ tinh giảm, đa dạng di truyền giảm, loài dễ bị đe dọa tuyệt chủng. Có thể che mát bãi đẻ, chuyển trứng đến nơi ấp thích hợp.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Cặp NST giới tính của nữ giới là
= XX
- XY
- YY
- XO
> Nữ có hai NST X tương đồng.
? Bộ NST của nam giới bình thường được viết là
= 44A + XY
- 44A + XX
- 22A + XY
- 46A + XY
> Gồm 44 NST thường và cặp XY, tổng cộng 46.
? NST giới tính khác NST thường ở điểm nào?
= Khác nhau giữa giới đực và giới cái
- Không mang gene
- Không nhân đôi khi phân bào
- Có rất nhiều cặp trong tế bào
> Trong tế bào lưỡng bội thường có một cặp NST giới tính, có thể tương đồng (XX) hoặc không tương đồng hoàn toàn (XY).
? Loài nào sau đây con cái có cặp NST giới tính ZW?
= Gà
- Bò
- Ruồi giấm
- Người
> Chim, bướm tằm: cái ZW, đực ZZ.
? Tinh trùng của người có bộ NST là
= 22A + X hoặc 22A + Y
- 44A + XY
- chỉ 22A + X
- chỉ 22A + Y
> Bố XY giảm phân cho hai loại tinh trùng với tỉ lệ ngang nhau.
? Trứng của người có bộ NST là
= 22A + X
- 22A + Y
- 44A + XX
- 22A + XX
> Mẹ XX chỉ cho một loại trứng về NST giới tính.
? Ở người, giới tính của con được xác định vào lúc
= trứng được thụ tinh
- trứng rụng
- thai được 3 tháng
- em bé ra đời
> Phụ thuộc trứng kết hợp với tinh trùng mang X hay mang Y.
? Hợp tử 44A + XX được tạo thành khi trứng thụ tinh với tinh trùng
= 22A + X
- 22A + Y
- 44A + XY
- 22A + XY
> Trứng 22A + X kết hợp tinh trùng 22A + X.
? Tỉ lệ con trai : con gái khi sinh xấp xỉ
= 1 : 1
- 2 : 1
- 3 : 1
- 1 : 2
> Do bố cho hai loại tinh trùng X và Y với tỉ lệ bằng nhau.
? Yếu tố nào là yếu tố môi trường ngoài ảnh hưởng đến sự phân hóa giới tính?
= Nhiệt độ
- NST Y
- Hormone sinh dục trong máu
- Gene trên NST X
> Ví dụ nhiệt độ ấp trứng quyết định tỉ lệ đực, cái ở nhiều loài rùa.
? Ở nhiều loài rùa, nhiệt độ ấp trứng cao thường làm nở ra
= nhiều con cái
- nhiều con đực
- toàn con lưỡng tính
- số đực, cái luôn bằng nhau
> Nhiệt độ thấp hơn cho nhiều con đực.
? Người ta cho cá rô phi bột ăn thức ăn có hormone sinh dục đực nhằm
= tạo đàn cá gần như toàn cá đực
- tạo đàn cá gần như toàn cá cái
- thay đổi số NST của cá
- làm cá ngừng lớn
> Cá rô phi đực lớn nhanh hơn cá cái.
? Gene nằm trên NST giới tính
= có thể quy định cả tính trạng không liên quan đến giới tính
- chỉ quy định các đặc điểm về giới tính
- không được di truyền cho đời con
- chỉ có ở giới đực của các loài
> Ví dụ gene gây bệnh mù màu, máu khó đông nằm trên NST X.
? Nhóm động vật nào có con đực mang cặp XY?
= Động vật có vú
- Chim
- Bướm
- Gà, vịt
> Người, trâu, bò, chó, mèo đều có con đực XY.
? Trong nuôi lấy sữa, người ta mong muốn điều chỉnh để có nhiều
= bê cái
- bê đực
- bê đực và bê cái bằng nhau
- bê đực đã thiến
> Chỉ bò cái cho sữa.
?ds Xét NST giới tính ở người.
+ Tế bào sinh dưỡng của nữ có hai NST X. > Cặp XX.
- Tế bào gan của nam không có NST giới tính. > Mọi tế bào sinh dưỡng có nhân đều có cặp NST giới tính.
+ NST Y mang gene quy định sự phát triển thành nam. > Có gene SRY trên NST Y.
- Một tinh trùng bình thường mang cả X và Y. > Mỗi tinh trùng chỉ mang X hoặc Y.
?ds Xét các kiểu xác định giới tính ở động vật.
+ Ở gà, trứng mang Z hoặc W. > Gà mái ZW cho hai loại trứng.
+ Ở ruồi giấm, con đực là XY. > Giống ở người về kí hiệu.
- Mọi loài động vật đều có con đực XY. > Chim, bướm có con đực ZZ.
- Ở bướm, tinh trùng quyết định giới tính của con. > Bướm cái ZW nên trứng quyết định.
?ds Xét sự phân hóa giới tính.
+ Có thể chịu ảnh hưởng của hormone sinh dục. > Ví dụ dùng hormone ở cá rô phi.
+ Có thể chịu ảnh hưởng của nhiệt độ. > Ví dụ ở rùa, cá sấu.
- Nhiệt độ ấp làm thay đổi NST của rùa con. > Nhiệt độ ảnh hưởng đến sự biểu hiện gene, không đổi bộ NST.
+ Hiểu biết này giúp tăng hiệu quả chăn nuôi. > Chủ động tỉ lệ đực, cái.
?tl Phân biệt NST thường và NST giới tính.
> NST thường: có nhiều cặp, luôn tồn tại thành cặp tương đồng, giống nhau ở hai giới, mang gene quy định tính trạng thường.<br>NST giới tính: thường chỉ có một cặp, có thể tương đồng hoặc không tương đồng, khác nhau giữa hai giới, mang gene quy định giới tính và một số tính trạng khác.
?tl Viết sơ đồ cơ chế xác định giới tính ở người.
> P: 44A + XX × 44A + XY<br>Giao tử: 22A + X ; 22A + X và 22A + Y<br>F<sub>1</sub>: 1 (44A + XX) : 1 (44A + XY), tức 1 con gái : 1 con trai.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Một gia đình đã có hai con gái. Xác suất để người con tiếp theo là con trai là
= 50%
- 75%
- 25%
- 100%
> Mỗi lần sinh độc lập với các lần trước.
? Xác suất để một cặp vợ chồng sinh hai con đều là con trai là
= 25%
- 50%
- 75%
- 12,5%
> 1/2 · 1/2 = 1/4 = 25%.
? Xác suất để một gia đình hai con có một trai và một gái (không kể thứ tự) là
= 50%
- 25%
- 75%
- 100%
> Có hai thứ tự: trai trước hoặc gái trước, mỗi thứ tự 1/4, tổng 1/2.
? Một người con trai nhận NST X từ
= mẹ
- bố
- cả bố và mẹ
- ông nội
> Bố cho con trai NST Y, mẹ cho NST X.
? NST Y của người con trai có nguồn gốc từ
= ông nội
- ông ngoại
- bà nội
- bà ngoại
> Y truyền thẳng từ ông nội sang bố rồi sang cháu trai.
? Người con gái nhận NST X của bố. NST X đó của bố có nguồn gốc từ
= bà nội
- ông nội
- bà ngoại
- ông ngoại
> Bố nhận X từ mẹ của mình, tức bà nội.
? Loài ruồi giấm có 2n = 8. Tế bào sinh dưỡng của ruồi đực có
= 6 NST thường, 1 NST X, 1 NST Y
- 8 NST thường, 1 NST X, 1 NST Y
- 6 NST thường, 2 NST X
- 4 NST thường, 2 NST X, 2 NST Y
> 3 cặp NST thường và một cặp XY.
? Châu chấu cái có 2n = 24, con đực là XO. Tế bào sinh dưỡng của châu chấu đực có số NST là
= 23
- 24
- 22
- 12
> Con đực chỉ có một NST giới tính X nên ít hơn 1 NST.
? Ở gà (2n = 78), trứng gà có
= 38 NST thường và 1 NST Z hoặc W
- 76 NST thường và 2 NST Z
- 39 NST thường và 1 NST W
- 38 NST thường và cặp ZW
> Bộ n = 39 gồm 38 NST thường và 1 NST giới tính.
? Dâu tằm: tằm đực cho nhiều tơ hơn tằm cái. Người nuôi muốn lấy tơ nên
= chọn nuôi nhiều tằm đực
- chọn nuôi toàn tằm cái
- nuôi tỉ lệ 1 đực : 3 cái
- không cần quan tâm giới tính
> Điều chỉnh tỉ lệ giới tính theo mục tiêu sản xuất.
? Ở người, việc lựa chọn giới tính thai nhi
= bị pháp luật nghiêm cấm vì gây mất cân bằng giới tính
- được khuyến khích ở mọi gia đình
- không gây hậu quả nào cho xã hội
- là cách tốt để tăng dân số
> Pháp luật Việt Nam nghiêm cấm lựa chọn giới tính thai nhi dưới mọi hình thức.
? Ở ong mật, trứng không thụ tinh nở thành ong đực (n = 16). Số NST trong tế bào sinh dưỡng của ong thợ là
= 32
- 16
- 8
- 64
> Ong thợ phát triển từ trứng đã thụ tinh nên có 2n = 32.
?ds Xét sơ đồ xác định giới tính ở người.
+ Bố quyết định loại NST giới tính khác nhau truyền cho con. > Bố cho X hoặc Y.
- Người mẹ cho hai loại trứng X và Y. > Mẹ chỉ cho trứng X.
+ Con trai luôn nhận NST Y từ bố. > Mẹ không có NST Y.
- Ba người con đầu đều là trai thì con thứ tư chắc chắn là gái. > Xác suất vẫn là 50%.
?ds Một quần thể rùa: ấp ở 28 °C cho phần lớn con đực, ở 32 °C cho phần lớn con cái.
+ Nhiệt độ môi trường ảnh hưởng đến giới tính của rùa. > Kết quả khác nhau theo nhiệt độ.
- Rùa ấp ở 32 °C có số NST nhiều hơn. > Bộ NST không đổi.
+ Muốn có nhiều rùa cái nên ấp ở nhiệt độ cao. > Theo số liệu đề bài.
+ Trái Đất nóng lên có thể làm mất cân bằng giới tính ở rùa. > Tỉ lệ cái tăng.
?so Một tế bào sinh dưỡng của nữ có bao nhiêu NST thường? | 44 | NST
> 22 cặp nên có 44 NST thường.
?so Một gia đình dự định sinh ba con. Tính xác suất (theo %) để cả ba đều là con gái. | 12.5 | %
> 1/2 · 1/2 · 1/2 = 1/8 = 12,5%.
?so Ấp 400 quả trứng gà đã thụ tinh, tỉ lệ nở 90%. Theo lí thuyết, số gà mái con là bao nhiêu? | 180 | con
> 400 · 90% = 360 con nở; một nửa là gà mái: 180 con.
?so Một tỉnh có 1 050 trẻ sơ sinh trong một tháng, tỉ số giới tính là 110 bé trai trên 100 bé gái. Tính số bé trai. | 550 | bé
> 1 050 : (110 + 100) = 5; số bé trai là 5 · 110 = 550.
?tl Vì sao trong quần thể lớn tỉ lệ nam : nữ xấp xỉ 1 : 1, nhưng trong từng gia đình có thể rất khác?
> Tỉ lệ 1 : 1 dựa trên xác suất: bố cho hai loại tinh trùng bằng nhau, thụ tinh ngẫu nhiên, số lượng lớn. Mỗi gia đình chỉ có vài con, số lần thử quá ít nên kết quả có thể lệch xa tỉ lệ lí thuyết.
?tl Vì sao cá rô phi bột được xử lí bằng hormone đực? Nêu cơ sở khoa học và một lưu ý khi áp dụng.
> Cá rô phi đực lớn nhanh, không tốn năng lượng sinh sản nên năng suất cao. Cơ sở: hormone sinh dục tác động vào giai đoạn sớm làm thay đổi sự phân hóa giới tính, cá mang NST của cá cái vẫn phát triển thành cá đực. Lưu ý: dùng đúng loại, liều, thời điểm, có thời gian ngừng trước thu hoạch và tuân thủ quy định an toàn thực phẩm.
# nc | Bài tập vận dụng | Nâng cao | 35
? Người trồng dưa chuột hun khói cho cây ở giai đoạn thích hợp nhằm
= tăng tỉ lệ hoa cái để có nhiều quả
- tăng tỉ lệ hoa đực để có nhiều quả
- làm thay đổi bộ NST của cây
- làm quả chín nhanh hơn
> Các khí trong khói là yếu tố môi trường ảnh hưởng đến sự phân hóa giới tính của hoa.
? Cá vàng cái được xử lí hormone sinh dục đực (methyltestosterone) từ giai đoạn sớm có thể phát triển thành cá đực về kiểu hình. Điều này cho thấy
= hormone ảnh hưởng đến sự phân hóa giới tính
- hormone làm thay đổi cặp NST giới tính
- giới tính không liên quan đến NST
- cá vàng không có NST giới tính
> Bộ NST của cá không đổi, chỉ kiểu hình giới tính thay đổi.
? Ở châu chấu, con cái XX, con đực XO. Giới tính của con được quyết định bởi
= tinh trùng có mang hay không mang NST X
- trứng có mang hay không mang NST X
- số NST thường của trứng
- kích thước của tinh trùng
> Con đực cho hai loại tinh trùng: có X và không có X; con cái chỉ cho trứng mang X.
? Ở gà, người ta có thể phân biệt trống, mái từ lúc mới nở nhờ màu lông do gene nằm trên
= NST giới tính Z
- NST thường số 1
- DNA của ti thể
- NST Y
> Gene trên Z biểu hiện khác nhau ở con ZZ và ZW nếu chọn cặp bố mẹ thích hợp.
?ds Ở gà, con trống có cặp NST giới tính ZZ, con mái ZW.
+ Gà trống chỉ cho một loại tinh trùng mang Z. > Vì có cặp ZZ.
+ Trứng mang W được thụ tinh sẽ phát triển thành gà mái. > Hợp tử ZW.
- Giới tính của gà con do tinh trùng quyết định. > Do loại trứng (Z hay W) quyết định.
+ Theo lí thuyết, tỉ lệ trống : mái ở đời con là 1 : 1. > Hai loại trứng có tỉ lệ bằng nhau.
?so Một trại nuôi bò sữa có 200 bò cái, mỗi con sinh một bê. Dùng tinh trùng đã phân loại giới tính, 90% bê sinh ra là bê cái. So với tinh thường (50%), số bê cái tăng thêm bao nhiêu con? | 80 | con
> 200 · 90% − 200 · 50% = 180 − 100 = 80.
?tl Ở một số nơi, tỉ số giới tính khi sinh lên tới trên 112 bé trai/100 bé gái. Nêu nguyên nhân, hậu quả và hai biện pháp khắc phục.
> Nguyên nhân: tâm lí trọng nam khinh nữ, lạm dụng kĩ thuật để lựa chọn giới tính thai nhi.<br>Hậu quả: thừa nam thiếu nữ ở độ tuổi kết hôn, tăng nguy cơ bất bình đẳng giới, buôn bán phụ nữ, mất ổn định xã hội.<br>Biện pháp: tuyên truyền bình đẳng giới; xử lí nghiêm hành vi lựa chọn giới tính thai nhi; nâng cao chính sách an sinh cho người già.
?tl Một cặp song sinh gồm một trai và một gái. Hai em này là song sinh cùng trứng hay khác trứng? Giải thích.
> Khác trứng. Song sinh cùng trứng phát triển từ một hợp tử nên có cùng bộ NST, cùng giới tính. Một trai, một gái chứng tỏ hai trứng khác nhau được thụ tinh với hai tinh trùng khác nhau, một mang X và một mang Y.
""")
