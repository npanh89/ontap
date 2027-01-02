# KHTN 8 (KNTT) - Bai 12
from khtn8_lib import *
META, KEY, PHIEU, BAI_TAP = doc(12, r"""
TEN Phân bón hóa học | 🌾
IC 🌱 | Vai trò | Cung cấp nguyên tố dinh dưỡng cho cây
IC 🧪 | Các loại phân bón | Đạm, lân, kali, NPK
IC 🌾 | Sử dụng hợp lí | Bốn đúng, giảm ô nhiễm
PHAN I. Hình thành kiến thức
@ vt | Hoạt động 1. Nguyên tố dinh dưỡng
de: Cây cần các nguyên tố với lượng khác nhau. Xếp mỗi nguyên tố vào nhóm.
= N, P, K => Đa lượng
= Ca, Mg, S => Trung lượng
= Zn, Cu, B, Mn => Vi lượng
ghi: Phân bón hóa học là hóa chất chứa nguyên tố dinh dưỡng, được bón cho cây nhằm nâng cao năng suất.
@ lo | Hoạt động 2. Các loại phân bón
de: Ghép phân bón với nhóm phân.
= Urea CO(NH₂)₂ => Phân đạm
= Ammonium nitrate NH₄NO₃ => Phân đạm
= Superphosphate (chứa Ca(H₂PO₄)₂) => Phân lân
= Phân lân nung chảy => Phân lân
= Potassium chloride KCl => Phân kali
= Phân có ghi 16-16-8 => Phân NPK
@ td | Hoạt động 3. Tác dụng của từng nguyên tố
de: Chọn vai trò chính.
= Đạm (N) => Kích thích cây, lá phát triển nhanh, xanh tốt
= Lân (P) => Kích thích phát triển rễ, đẻ nhánh, ra hoa, quả sớm
= Kali (K) => Tăng chống chịu, tăng lượng đường, tinh bột
ghi: Phân superphosphate đơn và kép có Ca(H₂PO₄)₂ tan được trong nước nên cây dễ hấp thụ. Phân lân nung chảy không tan trong nước nhưng tan dần trong đất chua, vì vậy thích hợp với đất chua.
@ np | Hoạt động 4. Đọc nhãn phân NPK
de: Trên bao phân ghi NPK 20-10-15, khối lượng 50 kg. Các số lần lượt là phần trăm khối lượng của N, P₂O₅, K₂O.
a) Khối lượng N trong bao là 50 · 20 : 100 = [[10|20|5]] kg.
b) Khối lượng P₂O₅ là [[5|10|15]] kg, K₂O là [[7,5|15|5]] kg.
c) Cây cần ra nhiều lá, nên chọn loại phân có số [[đầu tiên|thứ hai|thứ ba]] lớn.
@ sd | Hoạt động 5. Bón phân đúng cách
de: Nên hay không nên?
= Bón đúng liều, đúng loại, đúng lúc, đúng nơi => Nên làm
= Bón thật nhiều đạm ngay trước khi thu hoạch rau => Không nên làm
= Bón phân rồi lấp đất, tưới nước => Nên làm
= Bón phân đạm ammonium trộn cùng vôi => Không nên làm
= Kết hợp phân hữu cơ đã ủ hoai => Nên làm
= Bón phân lúc trời sắp mưa to => Không nên làm
PHAN II. Luyện tập
@ b1 | Bài 1. So sánh hàm lượng đạm
de: Phần trăm khối lượng N = tổng khối lượng N trong phân tử chia khối lượng phân tử (N = 14, H = 1, O = 16, C = 12, S = 32).
a) Urea CO(NH₂)₂: M = 60, %N = 28 : 60 ≈ [[46,7|28|60]] %.
b) NH₄NO₃: M = [[80|66|94]], %N = [[35|17,5|28]] %.
c) (NH₄)₂SO₄: M = [[132|114|80]], %N ≈ [[21,2|10,6|28]] %.
d) Loại có hàm lượng đạm cao nhất là [[urea|ammonium nitrate|ammonium sulfate]].
@ b2 | Bài 2. Giải thích
de: Vì sao không trộn phân đạm ammonium (NH₄NO₃, (NH₄)₂SO₄) với vôi khi bón ruộng?
mau: Vôi có tính base, tác dụng với muối ammonium giải phóng khí ammonia làm mất đạm: 2NH₄NO₃ + Ca(OH)₂ → Ca(NO₃)₂ + 2NH₃ + 2H₂O.
mau: Nên bón vôi trước để khử chua, ít nhất sau 1–2 tuần mới bón phân đạm.
PHAN III. Vận dụng
@ vd | Bài 3. Phân bón và môi trường
de: Bón dư phân hóa học gây tác hại gì cho đất, nước, người? Đề xuất bốn biện pháp giảm thiểu.
mau: Tác hại: đất chua, chai cứng; phân trôi xuống sông hồ làm tảo nở hoa, cá chết; rau dư nitrate có hại cho sức khỏe; phân bón phân hủy sinh ra khí ammonia, các oxide của nitrogen làm ô nhiễm không khí.
mau: Biện pháp: bón theo bốn đúng; tăng phân hữu cơ, vi sinh; luân canh, trồng cây họ đậu; phân tích đất trước khi bón; dùng phân tan chậm; để dải cây bên bờ nước.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Phân bón hóa học được dùng để
+ cung cấp nguyên tố dinh dưỡng cho cây
- diệt sâu, bệnh hại cây trồng
- diệt cỏ dại trong ruộng
- làm đất mất hết vi sinh vật
> Giúp cây phát triển tốt, tăng năng suất.
? Ba nguyên tố đa lượng cây lấy chủ yếu từ phân bón là
+ N, P, K
- Ca, Mg, S
- Zn, Cu, Mn
- C, H, O
> C, H, O cây lấy từ CO₂ và nước.
? Nguyên tố trung lượng là
+ Ca, Mg, S
- N, P, K
- B, Zn, Cu
- Fe, Mo, Mn
> Cây cần lượng vừa phải.
? Nguyên tố vi lượng cây cần
+ rất ít nhưng không thể thiếu
- nhiều nhất
- không cần cũng được
- bằng lượng nước
> Ví dụ: thiếu B cây rụng hoa, thiếu Zn lá nhỏ.
? Phân đạm cung cấp nguyên tố
+ N
- P
- K
- Ca
> Dưới dạng ion NO₃⁻, NH₄⁺.
? Phân lân cung cấp nguyên tố
+ P
- N
- K
- S
> Dưới dạng ion phosphate.
? Phân kali thường dùng có công thức
+ KCl
- NaCl
- CaCl₂
- NH₄Cl
> Ngoài ra còn có K₂SO₄.
? Urea có công thức là
+ CO(NH₂)₂
- NH₄NO₃
- (NH₄)₂SO₄
- Ca(H₂PO₄)₂
> Phân đạm được dùng phổ biến, dễ tan.
? Muốn cây lúa giai đoạn đẻ nhánh xanh tốt nhanh, cần bón
+ phân đạm
- phân kali
- vôi
- phân vi lượng
> Đạm kích thích thân, lá phát triển.
? Muốn tăng độ ngọt của quả, khả năng chống chịu, nên bón
+ phân kali
- phân đạm
- vôi
- muối ăn
> Kali tăng tổng hợp và vận chuyển đường.
? Phân lân nung chảy thích hợp nhất với loại đất nào?
+ Đất chua
- Đất mặn có pH cao
- Đất kiềm
- Cát khô không có nước
> Phân này không tan trong nước nhưng tan dần trong đất chua.
? “Bốn đúng” khi bón phân là
+ đúng liều, đúng loại, đúng lúc, đúng nơi
- đúng người, đúng chỗ, đúng giá, đúng màu
- đúng loại, đúng giá, đúng nơi bán, đúng bao
- đúng giờ, đúng ngày, đúng tháng, đúng năm
> Giúp cây hấp thụ tốt, ít lãng phí, ít ô nhiễm.
? Bón dư phân đạm cho rau ăn lá có thể làm
+ dư lượng nitrate trong rau cao
- rau ngọt và an toàn hơn
- rau không cần tưới nước
- đất giàu phosphorus hơn
> Ăn lâu dài có hại cho sức khỏe.
? Phân hữu cơ có ưu điểm là
+ làm đất tơi xốp, tốt cho vi sinh vật đất
- tác dụng ngay lập tức
- hàm lượng đạm rất cao
- không cần ủ trước khi bón
> Phân hữu cơ cần ủ hoai để diệt mầm bệnh.
? Phân bón chảy xuống hồ gây ra
+ tảo phát triển quá mức, nước thiếu oxygen
- nước hồ trong hơn
- cá phát triển tốt hơn
- nước hồ ngọt hơn
> Hiện tượng phú dưỡng.
? Dùng kali chloride bón cho cây, cây hấp thụ nguyên tố kali dưới dạng
+ ion K⁺
- kim loại K
- oxide K₂O
- base KOH
> Ion tan trong nước được rễ hút.
T Xét bao phân NPK 16-16-8, khối lượng 25 kg.
+ Khối lượng N là 4 kg. | 25 · 0,16 = 4.
- Khối lượng P₂O₅ là 16 kg. | 25 · 0,16 = 4 kg.
+ Khối lượng K₂O là 2 kg. | 25 · 0,08 = 2.
- Toàn bộ 25 kg đều là chất dinh dưỡng. | N, P₂O₅, K₂O chỉ chiếm 40%, còn lại là chất khác.
T Xét vai trò của các nguyên tố.
+ Thiếu đạm, lá vàng, cây còi cọc. | N cần để tạo protein, diệp lục.
- Kali là nguyên tố vi lượng. | Kali là đa lượng.
+ Lân cần nhiều ở giai đoạn cây con, ra rễ. | P kích thích rễ phát triển.
- Nguyên tố vi lượng bón càng nhiều càng tốt. | Dư vi lượng gây độc.
T Xét cách bảo quản và dùng phân bón.
+ Cất phân nơi khô ráo, xa thức ăn, xa trẻ em. | Phân dễ hút ẩm, một số loại độc, dễ cháy.
+ Đeo găng tay, khẩu trang khi bón phân. | Tránh tiếp xúc trực tiếp.
- Rửa bao phân bón ở kênh, hồ nuôi cá. | Gây ô nhiễm nước, hại cá.
- Trộn đạm ammonium với tro bếp rồi bón ngay. | Tro có tính base làm thoát NH₃, mất đạm.
E Nêu tên, công thức hóa học và tác dụng của ba loại phân bón đơn.
> Phân đạm: urea CO(NH₂)₂, giúp cây xanh tốt, nhiều protein.
> Phân lân: superphosphate chứa Ca(H₂PO₄)₂, giúp rễ phát triển, ra hoa.
> Phân kali: KCl, tăng chống chịu, tăng đường, bột trong củ, quả.
E Một thửa ruộng cần 12 kg N. Nếu dùng urea chứa 46% N thì cần khoảng bao nhiêu kilôgam?
> 12 : 0,46 ≈ 26,1 (kg).
E Trình bày cách làm phân hữu cơ từ rác nhà bếp.
> Nhặt vỏ rau, củ, quả, lá khô, bã trà cắt nhỏ; không cho xương, dầu mỡ, nylon.
> Xếp lớp rác xanh xen lớp lá khô hoặc đất vào thùng có lỗ thoáng, rắc men vi sinh, giữ ẩm vừa phải, đảo 1–2 lần mỗi tuần.
> Sau 1–3 tháng, phân tơi, màu nâu, không mùi hôi là dùng được.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Để cung cấp 7 kg N, khối lượng NH₄NO₃ (35% N) cần dùng là
+ 20 kg
- 2,45 kg
- 35 kg
- 14 kg
> 7 : 0,35 = 20 (kg).
? Phần trăm khối lượng K trong KCl (K = 39, Cl = 35,5) khoảng
+ 52,3%
- 47,7%
- 39%
- 60%
> 39 : 74,5 ≈ 0,523.
? Giá urea (46% N) là 11 500 đồng/kg, ammonium sulfate (21% N) là 6 300 đồng/kg. Tính theo 1 kg N thì
+ urea rẻ hơn
- ammonium sulfate rẻ hơn
- hai loại bằng giá
- không so sánh được
> Urea: 11 500 : 0,46 = 25 000 (đồng). Ammonium sulfate: 6 300 : 0,21 = 30 000 (đồng).
? Một vườn cần 6 kg N, 3 kg P₂O₅, 3 kg K₂O. Loại phân NPK đúng tỉ lệ là
+ 20-10-10
- 16-16-8
- 15-15-15
- 10-20-10
> Tỉ lệ 2 : 1 : 1. Cần 6 : 0,2 = 30 (kg).
? Trời sắp mưa rào, không nên bón đạm vì
+ đạm tan, bị rửa trôi, gây lãng phí và ô nhiễm
- đạm không tan trong nước mưa
- nước mưa làm đạm biến thành lân
- cây không hút nước khi mưa
> Nên bón khi trời mát, đất ẩm vừa.
? Trồng cây họ đậu xen canh giúp giảm lượng phân đạm vì
+ vi khuẩn ở nốt sần cố định nitrogen từ không khí
- lá đậu hút hết phân đạm
- cây đậu không cần nước
- rễ đậu tạo ra kali
> Đất giàu đạm hơn sau vụ đậu.
? Nhận biết ba loại phân KCl, NH₄NO₃, superphosphate bằng cách cho tác dụng với Ca(OH)₂, hiện tượng của NH₄NO₃ là
+ có khí mùi khai
- có kết tủa trắng
- không có hiện tượng
- dung dịch hóa xanh lam
> 2NH₄NO₃ + Ca(OH)₂ → Ca(NO₃)₂ + 2NH₃ + 2H₂O. Superphosphate cho kết tủa trắng; KCl không hiện tượng.
? Phân superphosphate được dùng phổ biến vì chứa Ca(H₂PO₄)₂ là chất
+ tan được trong nước nên cây dễ hấp thụ
- không tan trong nước và trong đất
- chứa nhiều đạm nhất trong các loại phân
- làm tăng mạnh pH của đất
> Rễ cây hấp thụ chất dinh dưỡng dưới dạng hòa tan.
? Bón 200 kg phân lân chứa 16% P₂O₅ cung cấp cho đất bao nhiêu P₂O₅?
+ 32 kg
- 16 kg
- 12,5 kg
- 3,2 kg
> 200 · 0,16 = 32 (kg).
T Thí nghiệm trồng cải ở 4 ô, lượng đạm bón 0; 50; 100; 200 kg/ha; năng suất 12; 20; 26; 23 tấn/ha.
+ Bón 100 kg/ha cho năng suất cao nhất trong các ô. | 26 tấn/ha.
- Bón càng nhiều đạm năng suất càng cao. | Ở 200 kg/ha năng suất giảm còn 23 tấn.
+ So với không bón, ô 100 kg/ha tăng 14 tấn/ha. | 26 − 12 = 14.
+ Bón 200 kg/ha vừa lãng phí vừa dễ gây ô nhiễm. | Cây không dùng hết phần đạm dư.
T Một nông dân dùng 40 kg urea chứa 46% N cho ruộng, cây chỉ hấp thụ được 50% lượng đạm.
+ Lượng N trong phân là 18,4 kg. | 40 · 0,46 = 18,4.
+ Lượng N cây hấp thụ là 9,2 kg. | 18,4 : 2 = 9,2.
- Phần N còn lại đều nằm yên trong đất mãi mãi. | Bị rửa trôi, bay hơi dưới dạng khí.
- Chia nhỏ lượng bón thành nhiều lần làm cây hấp thụ kém hơn. | Chia nhiều lần giúp cây hấp thụ tốt hơn.
S Bao phân NPK 25 kg có ghi 20-20-15. Tổng khối lượng N, P₂O₅ và K₂O là bao nhiêu?
= 13,75 | kg | 25*(20+20+15)/100
> 25 · (20 + 20 + 15) : 100 = 13,75 (kg).
S Ruộng 2 500 m² cần bón 80 kg urea cho 1 ha. Cần bao nhiêu kilôgam urea?
= 20 | kg | 2500/10000*80
> 2 500 m² = 0,25 ha; 0,25 · 80 = 20 (kg).
E Bác Tư cần bón cho 1 ha ngô 92 kg N, 60 kg P₂O₅, 60 kg K₂O từ urea (46% N), superphosphate (15% P₂O₅), KCl (60% K₂O). Tính khối lượng mỗi loại.
> Urea: 92 : 0,46 = 200 (kg).
> Superphosphate: 60 : 0,15 = 400 (kg).
> KCl: 60 : 0,6 = 100 (kg).
E Một gia đình tưới nước tiểu pha loãng cho rau. Cơ sở khoa học của việc này là gì? Có nên dùng ngay cho rau sống không?
> Nước tiểu chứa urea, muối khoáng có N, P, K nên cung cấp dinh dưỡng cho cây. Phải pha loãng vì đặc quá làm rễ mất nước, cháy lá.
> Không nên tưới cho rau ăn sống vì có thể mang mầm bệnh. Nên ủ kĩ, tưới vào gốc, ngừng tưới trước khi thu hoạch nhiều ngày.
E So sánh phân hóa học và phân hữu cơ. Theo em nên dùng thế nào?
> Phân hóa học: hàm lượng dinh dưỡng cao, tác dụng nhanh, dễ dùng nhưng bón nhiều làm đất chai, ô nhiễm nước.
> Phân hữu cơ: đủ nhiều nguyên tố, cải tạo đất, an toàn nhưng hàm lượng thấp, tác dụng chậm, cần ủ.
> Nên kết hợp: bón lót phân hữu cơ, bón thúc phân hóa học theo bốn đúng, giảm dần lượng phân hóa học.
""")
