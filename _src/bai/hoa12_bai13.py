from thpt import bai
B = bai("hoa12", 13, "Vật liệu polymer", "🧵", """
🛍️ | Chất dẻo | PE, PP, PVC, PS, PMMA, PPF và rác thải nhựa
🛶 | Vật liệu composite | Vật liệu cốt và vật liệu nền
🧵 | Tơ | Tự nhiên, tổng hợp, bán tổng hợp
🛞 | Cao su và keo dán | Lưu hóa, cao su tổng hợp, keo epoxy
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Chất dẻo
: a) Chất dẻo là vật liệu polymer có tính [[dẻo|đàn hồi|dẫn điện]]. Ngoài polymer còn có chất độn, chất [[hóa dẻo|oxi hóa|lưu hóa]], chất tạo màu.
% PE | PVC | PS | Poly(methyl methacrylate)
* Túi nylon, màng bọc thực phẩm :: PE
* Ống nước, vỏ dây điện, vải giả da :: PVC
* Hộp xốp, vật liệu cách nhiệt :: PS
* Kính máy bay, bể cá (thủy tinh hữu cơ) :: Poly(methyl methacrylate)
: b) Poly(phenol formaldehyde) được điều chế bằng phản ứng [[trùng ngưng|trùng hợp]] giữa phenol và formaldehyde.
@ Hoạt động 2. Vật liệu composite
: a) Composite gồm vật liệu [[cốt|dẻo]] giúp đảm bảo tính cơ học và vật liệu [[nền|cốt]] liên kết các phần cốt với nhau.
: b) Vỏ tàu thuyền bằng composite thường có cốt là sợi [[thủy tinh|bông|đồng]] và nền là nhựa polymer.
@ Hoạt động 3. Phân loại tơ
% Tơ tự nhiên | Tơ tổng hợp | Tơ bán tổng hợp
* Bông, len, tơ tằm :: Tơ tự nhiên
* Nylon-6,6, capron :: Tơ tổng hợp
* Nitron (olon) :: Tơ tổng hợp
* Visco, cellulose acetate :: Tơ bán tổng hợp
@ Hoạt động 4. Cao su
: a) Cao su tự nhiên là polymer của [[isoprene|buta-1,3-diene|styrene]], các liên kết đôi đều ở dạng [[cis|trans]].
: b) Lưu hóa cao su tạo cầu nối [[disulfide|peptide|glycoside]] giữa các mạch, tạo mạng không gian nên cao su [[bền, đàn hồi hơn|mềm, dễ chảy hơn]].
: c) Cao su buna-S được tổng hợp từ buta-1,3-diene và [[styrene|acrylonitrile|sulfur]]; cao su buna-N từ buta-1,3-diene và [[acrylonitrile|styrene|nitrogen]].
@ Hoạt động 5. Keo dán
% Nhựa vá săm | Keo epoxy | Keo poly(urea-formaldehyde)
* Cao su hòa tan trong dung môi hữu cơ, vá săm xe :: Nhựa vá săm
* Gồm hai thành phần, chất đóng rắn là amine :: Keo epoxy
* Sản xuất gỗ ván ép :: Keo poly(urea-formaldehyde)
@@ II. Luyện tập
@w Bài 1. Viết phương trình
Viết phương trình điều chế: a) nylon-6,6; b) tơ nitron; c) capron từ caprolactam.
> a) n`H2N[CH2]6NH2` + n`HOOC[CH2]4COOH` → (–NH–[CH₂]₆–NH–CO–[CH₂]₄–CO–)ₙ + 2n`H2O`<br>b) n`CH2=CHCN` → (–CH₂–CH(CN)–)ₙ<br>c) Trùng hợp mở vòng: n caprolactam → (–NH–[CH₂]₅–CO–)ₙ
@w Bài 2. Giải thích
Vì sao PVC được dùng làm vỏ bọc dây điện?
> PVC cách điện tốt, bền với môi trường, khá dẻo khi thêm chất hóa dẻo và khó cháy.
@@ III. Vận dụng
@w Bài 3. Giảm rác thải nhựa
Nêu tác hại của rác thải nhựa và bốn việc gia đình em có thể làm.
> Nhựa phân hủy hàng trăm năm, làm ô nhiễm đất, nước, đốt sinh khí độc, tạo vi nhựa. Việc nên làm: mang túi vải khi đi chợ, dùng bình nước cá nhân, không dùng ống hút và hộp xốp một lần, phân loại rác và thu gom nhựa để tái chế.
@w Bài 4. Chọn vải
Nên chọn vải cotton hay vải nylon cho đồng phục thể dục mùa hè? Vì sao?
> Cotton (cellulose) có nhiều nhóm –OH nên thấm hút mồ hôi tốt, thoáng. Nylon bền, mau khô nhưng ít thấm nước nên mặc nóng. Có thể dùng vải pha để vừa thoáng vừa bền.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Chất dẻo là vật liệu polymer có tính
= dẻo
- đàn hồi
- dẫn điện
- từ tính
> Giữ được biến dạng khi thôi tác dụng lực.
? Chất dẻo làm ống nước, vỏ dây điện, có chứa chlorine là
= PVC
- PE
- PP
- PS
> Poly(vinyl chloride).
? Polymer dùng làm thủy tinh hữu cơ là
= poly(methyl methacrylate)
- polystyrene
- polyethylene
- poly(vinyl chloride)
> Trong suốt, nhẹ, khó vỡ.
? Poly(phenol formaldehyde) được điều chế từ
= phenol và formaldehyde
- phenol và acetic acid
- benzene và methanol
- aniline và formaldehyde
> Phản ứng trùng ngưng, xúc tác acid.
? Trong vật liệu composite, vật liệu nền có vai trò
= liên kết các phần cốt với nhau
- tạo màu cho vật liệu
- làm vật liệu dẫn điện
- làm vật liệu dễ phân hủy
> Vật liệu cốt đảm bảo tính cơ học.
? Loại tơ nào là tơ tự nhiên?
= Tơ tằm
- Nylon-6,6
- Tơ visco
- Tơ nitron
> Do con tằm tiết ra, có thành phần chính là protein.
? Tơ nào là tơ bán tổng hợp?
= Tơ visco
- Tơ capron
- Len
- Nylon-6,6
> Chế biến hóa học từ cellulose.
? Thành phần chính của sợi bông là
= cellulose
- protein
- polyamide
- polyester
> Thấm hút mồ hôi tốt.
? Nylon-6,6 được tổng hợp từ adipic acid và
= hexamethylenediamine
- caprolactam
- acrylonitrile
- styrene
> Cả hai chất đều có 6 nguyên tử C.
? Tơ nitron (olon) được tổng hợp từ
= acrylonitrile
- caprolactam
- vinyl chloride
- isoprene
> `CH2=CHCN`, còn gọi là vinyl cyanide.
? Monomer tạo nên cao su tự nhiên là
= isoprene
- buta-1,3-diene
- styrene
- chloroprene
> `CH2=C(CH3)CH=CH2`.
? Cao su buna-S được tổng hợp từ
= `CH2=CHCH=CH2` và `C6H5CH=CH2`
- `CH2=CHCH=CH2` và S
- `CH2=CHCH=CH2` và `CH2=CHCN`
- `CH2=CHCl` và `C6H5CH=CH2`
> S là chữ cái đầu của styrene.
? Mục đích của việc lưu hóa cao su là
= tăng độ bền và tính đàn hồi
- làm cao su dễ tan trong xăng
- làm giảm khối lượng
- làm cao su trong suốt
> Tạo cầu disulfide giữa các mạch.
? Chất đóng rắn của keo epoxy thường là
= amine
- acetic acid
- ethanol
- xăng
> Nhóm amine phản ứng với nhóm epoxy tạo mạng không gian.
? Keo dán dùng trong sản xuất gỗ ván ép là
= poly(urea-formaldehyde)
- nhựa vá săm
- hồ tinh bột
- keo 502
> Khi dùng thêm chất đóng rắn có tính acid.
? Vật liệu nào <b>không</b> thuộc loại chất dẻo?
= Cao su lưu hóa
- PE
- PP
- PS
> Cao su có tính đàn hồi.
? Cao su chloroprene được điều chế bằng phản ứng trùng hợp monomer nào?
= `CH2=CCl-CH=CH2`
- `CH2=CHCl`
- `CH2=C(CH3)-CH=CH2`
- `CH2=CH-CN`
> Chloroprene là 2-chlorobuta-1,3-diene. Các chất còn lại lần lượt là vinyl chloride, isoprene, acrylonitrile.
?ds Xét các chất dẻo thông dụng.
+ PE, PP, PVC, PS đều được điều chế bằng phản ứng trùng hợp. > Từ monomer có C=C.
- PVC an toàn khi đốt. > Cháy sinh khí HCl và chất độc.
+ PP dùng làm hộp đựng thực phẩm. > Chịu nhiệt khá tốt.
- Túi PE phân hủy trong đất sau vài tháng. > Mất hàng trăm năm.
?ds Xét các loại tơ.
+ Len có thành phần chính là protein. > Lấy từ lông cừu.
- Tơ cellulose acetate là tơ tổng hợp. > Là tơ bán tổng hợp.
+ Nylon-6,6 thuộc loại polyamide. > Có nhóm –CO–NH–.
+ Tơ nitron giữ nhiệt tốt, dùng may quần áo ấm. > Có thể thay len.
?ds Xét cao su.
+ Cao su tự nhiên không tan trong nước. > Tan trong xăng, benzene.
+ Cao su tự nhiên có thể cộng `H2`, `Cl2`, HCl. > Mạch còn liên kết đôi C=C.
- Cao su tự nhiên gồm các mắt xích có cấu hình trans. > Cấu hình cis.
- Cao su buna-N có chứa sulfur trong monomer. > N là acrylonitrile.
?tl Nêu thành phần và ứng dụng của vật liệu composite nền nhựa, cốt sợi thủy tinh. Vì sao vật liệu này được dùng làm vỏ tàu thuyền?
> Gồm nền là nhựa polymer (ví dụ polyester), cốt là sợi thủy tinh. Nhẹ, bền, chịu lực tốt, không bị nước biển ăn mòn, dễ tạo hình nên thích hợp làm vỏ tàu thuyền, bồn chứa, ống dẫn.
?tl So sánh tơ visco và nylon-6,6 về nguồn gốc, loại tơ và khả năng hút ẩm.
> Visco: từ cellulose qua chế biến hóa học, tơ bán tổng hợp, có nhiều nhóm –OH nên hút ẩm tốt, thoáng. Nylon-6,6: từ hexamethylenediamine và adipic acid, tơ tổng hợp loại polyamide, hút ẩm kém, bền, mau khô.
?tl Viết phương trình điều chế: a) cao su buna; b) cao su buna-S; c) cao su buna-N; d) cao su chloroprene; e) poly(phenol formaldehyde) mạch không phân nhánh từ phenol và formaldehyde.
> a) n`CH2=CH-CH=CH2` → (–CH₂–CH=CH–CH₂–)ₙ<br>b) n`CH2=CH-CH=CH2` + n`C6H5CH=CH2` → (–CH₂–CH=CH–CH₂–CH(C₆H₅)–CH₂–)ₙ<br>c) n`CH2=CH-CH=CH2` + n`CH2=CHCN` → (–CH₂–CH=CH–CH₂–CH₂–CH(CN)–)ₙ<br>d) n`CH2=CCl-CH=CH2` → (–CH₂–CCl=CH–CH₂–)ₙ<br>e) n`C6H5OH` + n`HCHO` → (–C₆H₃(OH)–CH₂–)ₙ + n`H2O`<br>Các phản ứng a, b, c, d là trùng hợp (b, c còn gọi là đồng trùng hợp); e là trùng ngưng.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho các tơ: bông, capron, visco, nylon-6,6, tơ tằm, cellulose acetate. Số tơ tổng hợp là
= 2
- 3
- 4
- 1
> Capron và nylon-6,6.
? Cho các polymer: PE, PVC, nylon-6,6, polyisoprene, PPF. Số polymer được điều chế bằng trùng ngưng là
= 2
- 1
- 3
- 4
> Nylon-6,6 và PPF.
? Vì sao không nên giặt đồ len, lụa bằng xà phòng có độ kiềm cao?
= Liên kết amide của protein bị thủy phân trong kiềm
- Cellulose tan trong kiềm
- Kiềm làm bay hơi nước
- Len, lụa phản ứng với nước cứng
> Len và lụa là protein.
? Một đoạn mạch nylon-6,6 có phân tử khối 27 120. Số mắt xích trong đoạn mạch là
= 120
- 113
- 240
- 150
> M mắt xích = 226; 27 120/226 = 120.
? Một đoạn mạch capron có phân tử khối 17 176. Số mắt xích là
= 152
- 76
- 121
- 131
> M mắt xích 113; 17 176/113 = 152.
? Từ 4,2 tấn propylene, hiệu suất 85%, sản xuất được khối lượng PP là
= 3,57 tấn
- 4,2 tấn
- 4,94 tấn
- 3,15 tấn
> 4,2·0,85 = 3,57 tấn.
? Để sản xuất 1,06 tấn tơ nitron cần bao nhiêu tấn acrylonitrile, hiệu suất 80%?
= 1,325 tấn
- 0,848 tấn
- 1,06 tấn
- 1,272 tấn
> 1,06/0,8 = 1,325 tấn.
? Nhận định nào đúng về cao su lưu hóa so với cao su tự nhiên chưa lưu hóa?
= Có cấu trúc mạng không gian, khó tan trong dung môi hữu cơ hơn
- Có mạch không phân nhánh, tan tốt trong xăng
- Kém đàn hồi, dễ chảy nhão
- Không chứa nguyên tố S
> Các mạch nối bằng cầu disulfide.
? Cách phân biệt vải sợi bông và vải tơ tằm là
= đốt thử, tơ tằm cháy có mùi khét như tóc cháy
- cho vào nước lạnh, tơ tằm tan
- cho vào ethanol, sợi bông tan
- dùng nam châm
> Tơ tằm là protein, sợi bông là cellulose.
? Keo epoxy gồm hai tuýp, khi dùng phải trộn đều vì
= chất đóng rắn phản ứng với nhóm epoxy tạo mạng không gian
- cần làm bay hơi nước
- một tuýp là chất tạo màu
- cần thủy phân polymer
> Hai đầu nhóm epoxy phản ứng với amine.
?ds Cho quy trình làm tơ visco: bột gỗ → cellulose → dung dịch nhớt → kéo sợi.
+ Nguyên liệu gốc là polymer thiên nhiên. > Cellulose.
+ Tơ thu được là tơ bán tổng hợp. > Có chế biến hóa học.
- Thành phần chính của sợi visco là protein. > Cấu trúc giống cellulose.
+ Vải visco thấm mồ hôi tốt. > Nhiều nhóm –OH.
?ds Một gia đình dùng trung bình 5 túi nylon mỗi ngày, mỗi túi nặng 6 g.
+ Mỗi năm (365 ngày) gia đình thải khoảng 10,95 kg túi nylon. > 5·6·365 = 10 950 g.
- Chôn lấp túi nylon làm đất tơi xốp hơn. > Cản trở thấm nước, giảm vi sinh vật có lợi.
+ Mang túi vải đi chợ giúp giảm rác thải nhựa. > Tái sử dụng nhiều lần.
- Đốt túi nylon tại nhà là cách xử lí tốt. > Sinh khí độc, khí nhà kính.
?so Trùng ngưng 29,2 tấn adipic acid với hexamethylenediamine dư, hiệu suất 75% tính theo adipic acid, thu được bao nhiêu tấn nylon-6,6? | 33.9 | tấn
> 29,2/146 = 0,2; 0,2·226·0,75 = 33,9 tấn.
?so Cao su buna có mắt xích –CH₂–CH=CH–CH₂–. Một mạch cao su buna có phân tử khối 270 000 có bao nhiêu mắt xích? | 5000 | mắt xích
> 270 000/54 = 5000.
?so Một loại cao su buna-S có tỉ lệ mắt xích butadiene : styrene là 3 : 1. Phần trăm khối lượng styrene trong cao su là bao nhiêu? (làm tròn đến hàng phần mười) | 39.1 | %
> 104/(3·54 + 104) = 104/266 = 39,1%.
?tl Nêu vai trò của từng thành phần trong chất dẻo: polymer, chất hóa dẻo, chất độn, chất tạo màu.
> Polymer là thành phần chính, quyết định tính dẻo. Chất hóa dẻo giúp tăng tính dẻo, dễ gia công. Chất độn cải thiện một số tính chất (bền, cứng) và giảm giá thành. Chất tạo màu tạo màu sắc.
# nc | Vận dụng, nâng cao | Nâng cao | 25
? Cho 5,28 g cao su buna-S phản ứng vừa đủ với 6,4 g `Br2` trong dung môi `CCl4`. Tỉ lệ mắt xích butadiene : styrene là
= 4 : 3
- 3 : 4
- 2 : 1
- 1 : 1
> n(butadiene) = n(`Br2`) = 0,04 mol = 2,16 g; n(styrene) = 3,12/104 = 0,03 mol; tỉ lệ 4 : 3.
? Bán kính trung bình của hạt vi nhựa càng nhỏ thì nguy cơ càng lớn vì
= dễ xâm nhập vào cơ thể sinh vật và chuỗi thức ăn
- dễ tan trong nước
- dễ phân hủy thành `CO2`
- dễ bay hơi
> Vi nhựa tích tụ trong sinh vật, theo chuỗi thức ăn tới con người.
?ds Nhựa vá săm là dung dịch cao su trong dung môi hữu cơ.
+ Khi dán cần để dung môi bay hơi bớt. > Để lớp cao su bám dính.
+ Cần làm nhám và sạch bề mặt trước khi dán. > Tăng độ bám.
- Dung môi của keo là nước. > Xăng, toluene, xylene.
- Có thể dùng keo gần ngọn lửa. > Dung môi dễ cháy.
?so Người ta điều chế poly(vinyl chloride) từ ethylene qua hai giai đoạn: tạo vinyl chloride (hiệu suất 80%), rồi trùng hợp (hiệu suất 90%). Từ 28 tấn ethylene thu được bao nhiêu tấn PVC? | 45 | tấn
> 28/28·62,5·0,8·0,9 = 45 tấn.
?tl Đề xuất một kế hoạch "trường học giảm nhựa" gồm ba việc, nêu cơ sở hóa học.
> Ví dụ: lắp bình nước thay chai PET dùng một lần; căng tin bỏ hộp xốp PS, dùng khay inox; đặt thùng phân loại để gom PE, PP, PET vì đây là polymer nhiệt dẻo, nấu chảy tái chế được. Cơ sở: mạch C–C của nhựa bền với nước và vi sinh vật nên phân hủy rất chậm.
""")
