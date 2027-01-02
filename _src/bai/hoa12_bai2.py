from thpt import bai
B = bai("hoa12", 2, "Xà phòng và chất giặt rửa", "🧼", """
🧼 | Khái niệm | Xà phòng, chất giặt rửa tổng hợp và tự nhiên
🧲 | Cấu tạo | Đầu ưa nước, đuôi kị nước
🫧 | Cơ chế giặt rửa | Kéo vết dầu mỡ vào nước
🏭 | Sản xuất và sử dụng | Xà phòng hóa chất béo, dùng với nước cứng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm
: a) Xà phòng là hỗn hợp muối [[sodium hoặc potassium|calcium|magnesium]] của [[acid béo|acetic acid|hydrochloric acid]] và các chất phụ gia.
: b) Chất giặt rửa tổng hợp có tác dụng giặt rửa như xà phòng nhưng [[không phải|là]] muối của acid béo. Ví dụ sodium alkylbenzene [[sulfonate|carboxylate|chloride]].
: c) Chất giặt rửa tự nhiên có trong quả [[bồ kết, bồ hòn|cam, táo|dừa, mía]].
@ Hoạt động 2. Cấu tạo phân tử
% Phần ưa nước (phân cực) | Phần kị nước (không phân cực)
* Nhóm `-COONa` của `C17H35COONa` :: Phần ưa nước (phân cực)
* Gốc `C17H35-` :: Phần kị nước (không phân cực)
* Nhóm `-OSO3Na` của `C12H25OSO3Na` :: Phần ưa nước (phân cực)
* Gốc `C12H25-` :: Phần kị nước (không phân cực)
@ Hoạt động 3. Cơ chế giặt rửa
: a) Xà phòng làm [[giảm|tăng]] sức căng bề mặt của nước, giúp vải dễ thấm ướt.
: b) Đuôi [[kị nước|ưa nước]] thâm nhập vào vết dầu mỡ, đầu [[ưa nước|kị nước]] hướng ra ngoài phía nước.
: c) Vết bẩn bị chia thành các hạt rất nhỏ, [[phân tán|kết tủa|bay hơi]] vào nước và bị rửa trôi.
@ Hoạt động 4. Xà phòng và nước cứng
: a) Trong nước cứng, xà phòng tạo muối [[calcium, magnesium|sodium, potassium]] của acid béo không tan, làm [[giảm|tăng]] tác dụng giặt rửa.
: b) Chất giặt rửa tổng hợp [[vẫn dùng được|không dùng được]] với nước cứng vì muối calcium của sulfonate, sulfate [[tan tốt hơn|không tan]].
! xà phòng dễ phân hủy sinh học, còn một số chất giặt rửa tổng hợp khó bị phân hủy, gây ô nhiễm nguồn nước.
@@ II. Luyện tập
@ Bài 1. Phân loại
% Xà phòng | Chất giặt rửa tổng hợp | Không phải chất giặt rửa
* `C15H31COONa` :: Xà phòng
* `C12H25-C6H4-SO3Na` :: Chất giặt rửa tổng hợp
* `C12H25OSO3Na` :: Chất giặt rửa tổng hợp
* `C17H33COOK` :: Xà phòng
* `CH3COONa` :: Không phải chất giặt rửa
@w Bài 2. Sản xuất xà phòng
Viết phương trình điều chế xà phòng từ tripalmitin `(C15H31COO)3C3H5`. Vì sao sau phản ứng người ta thêm NaCl bão hòa?
> `(C15H31COO)3C3H5 + 3NaOH ->[t°] 3C15H31COONa + C3H5(OH)3`. Muối ăn làm giảm độ tan của xà phòng, làm tăng khối lượng riêng của phần dung dịch, nên xà phòng tách ra và nổi lên trên.
@@ III. Vận dụng
@w Bài 3. Làm xà phòng từ dầu ăn đã dùng
Khi làm xà phòng thủ công từ dầu ăn đã qua sử dụng, cần chú ý những gì về an toàn và chất lượng?
> Lọc sạch cặn dầu; đeo găng tay, kính; cho NaOH vào nước từ từ (không đổ nước vào NaOH) ở chỗ thoáng, tránh để NaOH bắn vào da; tính đúng lượng NaOH để không dư kiềm; để xà phòng ủ vài tuần cho phản ứng hoàn toàn, kiểm tra pH khoảng 8–10 trước khi dùng; chỉ nên dùng để giặt, rửa đồ vật, không rửa mặt.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Xà phòng có thành phần chính là
= muối sodium hoặc potassium của acid béo
- muối calcium của acid béo
- ester của acid béo với glycerol
- sodium acetate
> Ví dụ `C17H35COONa`, `C15H31COONa`.
? Chất nào là thành phần của xà phòng?
= `C17H35COONa`
- `C12H25OSO3Na`
- `(C17H35COO)3C3H5`
- `CH3COONa`
> Sodium stearate.
? Chất nào dùng làm chất giặt rửa tổng hợp?
= `CH3[CH2]11-C6H4-SO3Na`
- `CH3[CH2]16COONa`
- `C2H5ONa`
- `CH3COONa`
> Sodium dodecylbenzene sulfonate.
? Phần kị nước trong phân tử xà phòng là
= gốc hydrocarbon mạch dài
- nhóm `-COONa`
- ion `Na^+`
- nhóm `-OH`
> Phần này không phân cực, tan trong dầu mỡ.
? Nguyên liệu chính để sản xuất xà phòng bằng phương pháp xà phòng hóa là
= chất béo và dung dịch kiềm
- tinh bột và acid
- đá vôi và muối ăn
- ethanol và acetic acid
> Dầu thực vật, mỡ động vật đun với NaOH, KOH.
? Sản phẩm phụ có ích khi sản xuất xà phòng từ chất béo là
= glycerol
- ethanol
- glucose
- methanol
> Glycerol dùng trong mĩ phẩm, dược phẩm.
? Chất giặt rửa có nguồn gốc tự nhiên là
= nước quả bồ kết
- bột giặt
- nước rửa chén
- xà phòng bánh
> Bồ kết chứa saponin.
? Khi dùng xà phòng với nước cứng, hiện tượng thường gặp là
= ít bọt, có cặn bám trên vải
- nhiều bọt hơn bình thường
- dung dịch đổi màu xanh
- có khí thoát ra
> Tạo muối calcium, magnesium không tan.
? Xà phòng làm sạch vết dầu mỡ nhờ
= đuôi kị nước thâm nhập vào dầu mỡ, đầu ưa nước kéo vào nước
- phản ứng cháy với dầu mỡ
- làm dầu mỡ bay hơi
- thủy phân dầu mỡ thành glucose
> Vết bẩn bị phân tán thành hạt nhỏ.
? Dung dịch xà phòng trong nước thường có môi trường
= base yếu
- acid mạnh
- trung tính tuyệt đối
- acid yếu
> Ion `RCOO^-` nhận proton của nước.
? Muối `C17H35COOK` (xà phòng potassium) có trong
= xà phòng mềm, kem cạo râu
- muối ăn
- nước chanh
- baking soda
> Xà phòng potassium mềm hơn xà phòng sodium.
? Ưu điểm của chất giặt rửa tổng hợp so với xà phòng là
= dùng được với nước cứng
- luôn phân hủy sinh học hoàn toàn
- làm từ quả bồ kết
- không cần nước
> Muối calcium của chúng tan tốt hơn trong nước.
? Trong quy trình nấu xà phòng, cần khuấy liên tục hỗn hợp để
= chất béo và dung dịch kiềm tiếp xúc tốt với nhau
- làm nguội hỗn hợp
- hòa tan khí `CO2`
- tạo màu cho xà phòng
> Chất béo không tan trong nước nên phải khuấy đều.
? Chất nào <b>không</b> phải là chất phụ gia có trong bánh xà phòng?
= Calcium carbonate dạng đá tảng
- Chất tạo màu
- Chất tạo hương
- Chất diệt khuẩn
> Ba loại còn lại thường được thêm vào.
? Nguyên liệu ban đầu để sản xuất phần lớn chất giặt rửa tổng hợp là
= dầu mỏ
- đá vôi
- cellulose
- quặng bauxite
> Sản phẩm từ dầu mỏ được chuyển hóa thành muối sulfonate hoặc sulfate có mạch carbon dài.
?ds Xét xà phòng.
+ Là muối của acid béo với Na hoặc K. > Theo định nghĩa.
+ Được điều chế bằng phản ứng xà phòng hóa chất béo. > Đun chất béo với NaOH, KOH.
- Dùng rất tốt trong nước cứng. > Bị kết tủa, giảm tác dụng.
- Xà phòng luôn gây hại hơn chất giặt rửa tổng hợp cho môi trường. > Xà phòng dễ phân hủy sinh học hơn.
?ds Xét sodium dodecyl sulfate `C12H25OSO3Na`.
+ Là chất giặt rửa tổng hợp. > Không phải muối của acid béo.
- Phần kị nước là `-OSO3Na`. > Đó là phần ưa nước.
+ Dùng được với nước cứng. > Muối calcium tan tốt.
- Phân tử tan hoàn toàn trong dầu vì không có phần phân cực. > Có cả phần phân cực và không phân cực.
?tl Nêu điểm giống và khác nhau về cấu tạo và tính chất giữa xà phòng và chất giặt rửa tổng hợp.
> Giống: phân tử gồm đầu phân cực ưa nước và đuôi hydrocarbon kị nước, đều làm giảm sức căng bề mặt. Khác: đầu ưa nước của xà phòng là nhóm –COONa (–COOK), của chất giặt rửa tổng hợp là nhóm sulfonate hoặc sulfate; xà phòng bị kết tủa trong nước cứng, chất giặt rửa tổng hợp thì không; xà phòng dễ phân hủy sinh học hơn.
?tl Trình bày cơ chế giặt rửa của xà phòng với vết dầu mỡ trên vải.
> Xà phòng làm giảm sức căng bề mặt, nước dễ thấm vào vải. Đuôi kị nước tan vào vết dầu, đầu ưa nước quay ra nước. Khi chà xát, vết dầu bị chia nhỏ thành hạt được bao quanh bởi các ion xà phòng, phân tán vào nước rồi bị rửa trôi.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Xà phòng hóa 44,5 g tristearin (M = 890) bằng NaOH dư, khối lượng sodium stearate (M = 306) thu được là
= 45,9 g
- 15,3 g
- 44,5 g
- 91,8 g
> n = 0,05 mol, m = 0,15·306 = 45,9 g.
? Khi cho xà phòng vào nước chứa `CaCl2`, phương trình tạo cặn là
= `2C17H35COONa + CaCl2 -> (C17H35COO)2Ca + 2NaCl`
- `C17H35COONa + CaCl2 -> C17H35COOCa + NaCl2`
- `2C17H35COONa + CaCl2 -> 2C17H35COOH + CaCO3`
- `C17H35COOH + CaCl2 -> (C17H35COO)Ca + 2HCl`
> Muối calcium stearate không tan.
? Cho xà phòng vào dung dịch acid mạnh thì
= tác dụng giặt rửa giảm vì tạo acid béo ít tan
- tác dụng giặt rửa tăng mạnh
- tạo khí `H2`
- tạo glycerol
> `C17H35COONa + HCl -> C17H35COOH + NaCl`.
? Để xà phòng thủ công không còn dư kiềm, khi làm cần
= điều chỉnh lượng NaOH vừa đủ và ủ đủ thời gian
- thêm thật nhiều NaOH
- thêm nước vôi
- đun với muối ăn khan
> Kiềm dư gây hại da tay.
? Nước thải giặt giũ chứa nhiều phosphate (từ một số bột giặt) gây ra hiện tượng
= phú dưỡng, tảo phát triển mạnh
- nước trở nên sạch hơn
- nước bị đóng băng
- tăng oxygen hòa tan lâu dài
> Tảo chết phân hủy, làm giảm oxygen, cá chết.
? Cho các chất: `C17H33COONa`, `C15H31COOK`, `C12H25C6H4SO3Na`, `CH3COOC2H5`. Số chất có tính giặt rửa là
= 3
- 1
- 2
- 4
> Trừ ethyl acetate.
? Phát biểu nào <b>sai</b>?
= Xà phòng và chất giặt rửa tổng hợp đều là muối của acid béo
- Chúng đều có phần ưa nước và phần kị nước
- Chúng đều làm giảm sức căng bề mặt của nước
- Xà phòng có thể sản xuất từ chất béo
> Chất giặt rửa tổng hợp không phải muối của acid béo.
? Từ 1 tấn chất béo chứa 89% tristearin, xà phòng hóa hiệu suất 90%, khối lượng glycerol thu được là
= 82,8 kg
- 92,0 kg
- 248,4 kg
- 100 kg
> m(tristearin) = 890 kg = 1 kmol; glycerol 92·0,9 = 82,8 kg.
?ds Nấu xà phòng từ 890 g tristearin và 130 g NaOH rắn pha dung dịch.
+ NaOH dư. > 1 mol tristearin cần 3 mol = 120 g, dư 10 g.
- Khối lượng xà phòng tính theo lí thuyết là 306 g. > 3·306 = 918 g.
+ Glycerol thu được tối đa 92 g. > 1 mol.
- Nên rửa tay bằng xà phòng vừa nấu xong. > Kiềm còn dư, phải ủ.
?ds So sánh hai mẫu nước rửa: A chứa xà phòng, B chứa chất giặt rửa tổng hợp, thử với nước cứng.
+ Mẫu A ít bọt hơn mẫu B. > A bị kết tủa.
+ Trong mẫu A có cặn trắng. > Muối calcium, magnesium của acid béo.
- Mẫu B không tác dụng vì nước cứng chứa `Na^+`. > B vẫn giặt rửa được; nước cứng chứa `Ca^2+`, `Mg^2+`.
+ Làm mềm nước trước khi dùng A sẽ tiết kiệm xà phòng. > Giảm lượng `Ca^2+`, `Mg^2+`.
?so Để sản xuất 1 530 kg xà phòng có 60% sodium stearate (M = 306) cần bao nhiêu kg tristearin (M = 890), hiệu suất 100%? | 890 | kg
> m(muối) = 918 kg = 3 kmol, cần 1 kmol tristearin = 890 kg.
?so Cho 27,8 g sodium palmitate (M = 278) tác dụng với dung dịch `CaCl2` dư. Khối lượng kết tủa (M = 550) là bao nhiêu gam? | 27.5 | g
> n = 0,1 mol tạo 0,05 mol, m = 27,5 g.
?so Xà phòng hóa chất béo X cần 0,12 mol NaOH. Khối lượng glycerol thu được là bao nhiêu gam? (`C3H8O3` = 92) | 3.68 | g
> n(glycerol) = 0,12/3 = 0,04 mol, m = 3,68 g.
?tl Một loại mỡ có chứa 50% triolein (M = 884), 30% tripalmitin (M = 806), 20% tristearin (M = 890) về khối lượng. Tính khối lượng NaOH cần để xà phòng hóa 1 tấn mỡ.
> Số kmol: triolein 500/884 = 0,566; tripalmitin 300/806 = 0,372; tristearin 200/890 = 0,225; tổng 1,163 kmol. n(NaOH) = 3·1,163 = 3,489 kmol, m ≈ 139,5 kg.
# nc | Vận dụng, nâng cao | Nâng cao | 25
? Một số chất giặt rửa tổng hợp có gốc R phân nhánh gây ô nhiễm nặng hơn vì
= vi sinh vật khó phân hủy mạch phân nhánh
- mạch phân nhánh tan hoàn toàn trong nước
- mạch phân nhánh tạo kết tủa với `Na^+`
- mạch phân nhánh không có phần kị nước
> Hiện nay người ta dùng gốc mạch thẳng dễ phân hủy hơn.
? Xà phòng rửa tay thường có chỉ số pH khoảng 9–10. Da người có pH khoảng 5,5. Vì vậy không nên
= rửa tay bằng xà phòng quá nhiều lần mà không dưỡng ẩm
- rửa tay trước khi ăn
- dùng xà phòng sau khi đi vệ sinh
- dùng nước sạch để tráng tay
> Kiềm yếu làm mất lớp dầu bảo vệ da.
?ds Nhóm học sinh nấu xà phòng từ 100 g dầu dừa (chỉ số xà phòng hóa 250, tức 250 mg KOH cho 1 g dầu; KOH = 56, NaOH = 40).
+ Lượng KOH cần cho 100 g dầu là 25 g. > 100·250 mg.
+ Nếu dùng NaOH thì cần khoảng 17,9 g. > 25·40/56 = 17,86.
- Nếu dùng 25 g NaOH thì vừa đủ. > Dư khoảng 7,1 g NaOH, nguy hiểm cho da.
+ Nên giảm khoảng 5% lượng NaOH để dư một ít dầu, bảo vệ da. > Xà phòng thủ công thường làm như vậy.
?so Xà phòng hóa hoàn toàn 17,24 g một chất béo cần vừa đủ 0,06 mol NaOH. Khối lượng muối thu được là bao nhiêu gam? (NaOH = 40, glycerol = 92) | 17.8 | g
> Bảo toàn khối lượng: 17,24 + 2,4 – 0,02·92 = 17,8 g.
?tl Đề xuất thí nghiệm so sánh khả năng giặt rửa của xà phòng trong nước mềm và nước cứng. Nêu biến cần giữ không đổi và cách đánh giá.
> Lấy hai cốc: nước cất và nước chứa `CaCl2` loãng, cùng thể tích, cùng nhiệt độ. Cho cùng lượng dung dịch xà phòng, lắc cùng số lần, đo chiều cao cột bọt; cho hai mảnh vải giống nhau có vết dầu như nhau vào giặt cùng thời gian, so sánh độ sạch. Giữ không đổi: lượng xà phòng, thể tích nước, thời gian, cách lắc, loại vải.
""")
