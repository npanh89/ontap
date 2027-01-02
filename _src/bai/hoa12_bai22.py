from thpt import bai
B = bai("hoa12", 22, "Sự ăn mòn kim loại", "🛡️", """
🟤 | Ăn mòn kim loại | Kim loại bị oxi hóa bởi môi trường
⚡ | Hai dạng ăn mòn | Ăn mòn hóa học và ăn mòn điện hóa
🛡️ | Chống ăn mòn | Phủ bề mặt, bảo vệ điện hóa
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm
: a) Ăn mòn kim loại là sự phá hủy [[kim loại hoặc hợp kim|chất dẻo|thủy tinh]] do tác dụng của các chất trong môi trường.
: b) Trong quá trình ăn mòn, kim loại bị [[oxi hóa|khử]]: M → Mⁿ⁺ + ne.
: c) Gỉ sắt có màu [[nâu đỏ|xanh lam|trắng]], thành phần chính là [[`Fe2O3`·nH₂O|`Fe3O4`|FeS]].
@ Hoạt động 2. Hai dạng ăn mòn
% Ăn mòn hóa học | Ăn mòn điện hóa
* Kim loại phản ứng trực tiếp với chất oxi hóa, không tạo dòng điện :: Ăn mòn hóa học
* Có dòng electron đi từ anode sang cathode :: Ăn mòn điện hóa
* Thép bị gỉ trong không khí ẩm :: Ăn mòn điện hóa
* Bộ phận lò đốt bằng sắt bị oxi hóa ở nhiệt độ cao :: Ăn mòn hóa học
@ Hoạt động 3. Cơ chế gỉ thép trong không khí ẩm
: a) Lớp nước mỏng trên bề mặt thép hòa tan `O2`, `CO2` tạo thành [[dung dịch chất điện li|chất khí|chất cách điện]].
: b) Sắt và carbon tạo thành vô số pin nhỏ: anode là [[sắt|carbon]], cathode là [[carbon|sắt]].
: c) Anode: `Fe -> Fe^2+ + 2e`. Cathode: `O2 + 2H2O + 4e ->` [[`4OH^-`|`4H^+`|`2H2`]].
: d) `Fe^2+` tiếp tục bị oxi hóa tạo thành gỉ sắt.
! ba điều kiện của ăn mòn điện hóa: hai điện cực khác nhau về bản chất; tiếp xúc trực tiếp hoặc qua dây dẫn; cùng tiếp xúc với dung dịch chất điện li.
@ Hoạt động 4. Chống ăn mòn
% Phương pháp phủ bề mặt | Phương pháp điện hóa
* Sơn cửa sắt :: Phương pháp phủ bề mặt
* Gắn tấm kẽm vào vỏ tàu thép :: Phương pháp điện hóa
* Tra dầu mỡ vào xích xe :: Phương pháp phủ bề mặt
* Tráng thiếc lên thép (sắt tây) :: Phương pháp phủ bề mặt
* Nối ống thép dẫn dầu với khối Mg :: Phương pháp điện hóa
@@ II. Luyện tập
@ Bài 1. Kim loại nào bị ăn mòn trước?
Hai kim loại tiếp xúc nhau và cùng nhúng trong dung dịch chất điện li.
% Fe | Zn | Al
* Cặp Fe–Cu :: Fe
* Cặp Zn–Fe :: Zn
* Cặp Fe–Sn :: Fe
* Cặp Al–Fe :: Al
@w Bài 2. Tôn và sắt tây
Tôn là thép tráng kẽm, sắt tây là thép tráng thiếc. Khi lớp mạ bị xước sâu tới thép, vật nào gỉ nhanh hơn? Giải thích.
> Sắt tây gỉ nhanh hơn. Trong cặp Fe–Sn, Fe là anode nên bị ăn mòn. Trong cặp Zn–Fe, Zn là anode nên Zn bị ăn mòn thay, thép vẫn được bảo vệ.
@@ III. Vận dụng
@w Bài 3. Bảo vệ xe đạp
Nêu ba việc em nên làm để khung, xích xe đạp lâu bị gỉ và giải thích.
> Giữ lớp sơn không bị trầy, dặm sơn chỗ tróc; lau khô xe sau khi đi mưa; tra dầu mỡ vào xích; để xe ở chỗ khô ráo. Các việc này ngăn kim loại tiếp xúc với nước và oxygen.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Ăn mòn kim loại là
= sự phá hủy kim loại, hợp kim do tác dụng của các chất trong môi trường
- sự nóng chảy của kim loại khi đun nóng
- sự biến dạng của kim loại khi bị bẻ cong
- sự khử ion kim loại thành kim loại
> Kim loại bị oxi hóa thành ion dương.
? Trong quá trình ăn mòn, kim loại là
= chất khử
- chất oxi hóa
- chất xúc tác
- dung môi
> M → Mⁿ⁺ + ne.
? Thành phần chính của gỉ sắt là
= `Fe2O3`·nH₂O
- FeO
- `FeCl3`
- `FeSO4`
> Gỉ sắt xốp, màu nâu đỏ, không bảo vệ được lớp sắt bên trong.
? Trong ăn mòn điện hóa thép ở không khí ẩm, ở anode xảy ra
= sự oxi hóa Fe
- sự khử Fe
- sự oxi hóa carbon
- sự khử `O2`
> `Fe -> Fe^2+ + 2e`.
? Điểm khác nhau cơ bản của ăn mòn điện hóa so với ăn mòn hóa học là
= có phát sinh dòng điện
- kim loại bị oxi hóa
- cần nhiệt độ cao
- không cần chất oxi hóa
> Ở cả hai dạng, kim loại đều bị oxi hóa.
? Trường hợp nào là ăn mòn hóa học?
= Sắt bị oxi hóa trong lò đốt ở nhiệt độ cao
- Vỏ tàu thép gỉ trong nước biển
- Cửa sắt gỉ trong không khí ẩm
- Dây đồng nối dây nhôm để ngoài trời mưa
> Không có dung dịch điện li, Fe phản ứng trực tiếp với `O2`.
? Trong cặp kim loại Zn–Cu cùng nhúng trong dung dịch HCl và nối bằng dây dẫn, kim loại bị ăn mòn là
= Zn
- Cu
- cả hai cùng bị ăn mòn nhanh
- không kim loại nào
> Zn có E° nhỏ hơn nên là anode.
? Để bảo vệ vỏ tàu biển bằng thép, người ta gắn vào phần chìm dưới nước các tấm
= Zn
- Cu
- Sn
- Ag
> Zn khử mạnh hơn Fe nên bị ăn mòn thay.
? Sắt tây là thép được phủ
= Sn
- Zn
- Cr
- Ni
> Thép phủ Zn gọi là tôn.
? Phương pháp nào là bảo vệ điện hóa?
= Nối ống thép ngầm với khối Mg
- Sơn phủ lên ống thép
- Bôi mỡ lên dao kéo
- Mạ vàng lên đồng hồ
> Mg là kim loại hi sinh.
? Yếu tố nào làm thép gỉ nhanh hơn?
= Nước có muối
- Không khí khô
- Môi trường chân không
- Dầu hỏa
> Muối làm dung dịch dẫn điện tốt, tăng tốc độ ăn mòn điện hóa.
? Đồ dùng bằng sắt để trong không khí khô hầu như không gỉ vì
= thiếu nước nên không có dung dịch điện li
- không khí khô không chứa oxygen
- sắt không tác dụng với oxygen
- không khí khô chứa nhiều nitrogen hơn
> Gỉ sắt cần cả `O2` và nước.
? Ở cathode trong quá trình gỉ thép trong không khí ẩm (môi trường trung tính) xảy ra
= `O2 + 2H2O + 4e -> 4OH^-`
- `Fe -> Fe^2+ + 2e`
- `Fe^3+ + 3e -> Fe`
- `C + O2 -> CO2`
> `O2` bị khử.
? Lớp gỉ của nhôm khác gỉ sắt ở chỗ
= mỏng, bền, bảo vệ kim loại bên trong
- xốp, dễ bong
- có màu nâu đỏ
- tan trong nước
> Nhờ vậy nhôm bền trong không khí.
? Để bảo quản dao sắt sau khi dùng, nên
= rửa sạch, lau khô, có thể thoa một lớp dầu ăn mỏng
- ngâm trong nước muối
- để ướt trong chậu rửa
- ngâm trong giấm qua đêm
> Lau khô loại bỏ nước, lớp dầu cách li không khí.
?ds Xét ăn mòn điện hóa.
+ Cần có hai điện cực khác nhau về bản chất. > Hai kim loại khác nhau, hoặc kim loại và phi kim.
+ Hai điện cực phải cùng tiếp xúc với dung dịch chất điện li. > Để ion di chuyển được.
- Kim loại có tính khử yếu hơn bị ăn mòn trước. > Kim loại mạnh hơn bị ăn mòn.
- Không có dòng electron. > Có dòng electron từ anode sang cathode.
?ds Xét các phương pháp chống ăn mòn.
+ Sơn ngăn kim loại tiếp xúc với nước và oxygen. > Thuộc phương pháp phủ bề mặt.
- Gắn Cu vào vỏ tàu thép giúp bảo vệ thép. > Cu làm thép bị ăn mòn nhanh hơn.
+ Tấm Zn gắn vào vỏ tàu phải được thay định kì. > Zn bị ăn mòn dần.
- Lớp thiếc bị xước vẫn bảo vệ thép tốt như lớp kẽm. > Thiếc khử yếu hơn sắt nên sắt bị ăn mòn.
?ds Cho bốn ống nghiệm đựng đinh thép sạch: (1) không khí khô; (2) nước cất đun sôi để nguội, phủ dầu; (3) nước cất, hở; (4) nước muối, hở.
+ Đinh ở ống (4) gỉ nhanh nhất. > Nước muối dẫn điện tốt.
- Đinh ở ống (2) gỉ nhanh hơn ống (3). > Ống (2) hầu như không có `O2`.
+ Đinh ở ống (1) hầu như không gỉ. > Thiếu nước.
+ Thí nghiệm cho thấy gỉ cần cả nước và oxygen. > So sánh ống (1), (2) với (3).
?tl Phân biệt ăn mòn hóa học và ăn mòn điện hóa về bản chất, điều kiện, ví dụ.
> Giống: kim loại bị oxi hóa. Ăn mòn hóa học: kim loại phản ứng trực tiếp với chất oxi hóa, không có dòng điện, thường ở nhiệt độ cao, khí khô; ví dụ sắt trong lò đốt. Ăn mòn điện hóa: hình thành pin điện, electron đi từ anode sang cathode, cần ba điều kiện (hai điện cực khác nhau, tiếp xúc nhau, cùng có dung dịch điện li); ví dụ thép gỉ trong không khí ẩm.
?tl Nêu hai nhóm phương pháp chống ăn mòn kim loại, mỗi nhóm hai ví dụ.
> Phủ bề mặt: sơn, bôi dầu mỡ, mạ Sn, Zn, Cr. Điện hóa: gắn Zn vào vỏ tàu thép, nối ống thép ngầm với Mg.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Trường hợp nào xảy ra ăn mòn điện hóa?
= Thả thanh Zn vào dung dịch `H2SO4` loãng có vài giọt `CuSO4`
- Thả thanh Zn vào dung dịch `H2SO4` loãng tinh khiết
- Đốt dây Fe trong khí `O2`
- Cho Cu vào dung dịch `FeCl3`
> Cu sinh ra bám lên Zn tạo cặp Zn–Cu trong dung dịch điện li.
? Khi nhỏ thêm vài giọt dung dịch `CuSO4` vào ống nghiệm chứa Zn và `H2SO4` loãng thì khí thoát ra
= nhanh hơn
- chậm hơn
- không đổi
- ngừng hẳn
> Hình thành pin Zn–Cu nên Zn tan nhanh, `H2` thoát ra ở Cu.
? Nối dây nhôm với dây đồng rồi để ngoài trời lâu ngày. Chỗ nối bị đứt là do
= dây nhôm bị ăn mòn điện hóa
- dây đồng bị ăn mòn điện hóa
- cả hai dây nóng chảy
- nhôm tác dụng với nitrogen
> Al có tính khử mạnh hơn nên là anode.
? Cho các hợp kim Fe–Cu, Fe–Zn, Fe–C, Fe–Sn để trong không khí ẩm. Số hợp kim mà Fe bị ăn mòn trước là
= 3
- 1
- 2
- 4
> Fe–Cu, Fe–C, Fe–Sn. Với Fe–Zn thì Zn bị ăn mòn trước.
? Kim loại nào <b>không</b> dùng làm vật hi sinh để bảo vệ thép?
= Ni
- Zn
- Mg
- Al
> Ni có E° (–0,257 V) lớn hơn Fe (–0,440 V).
? Một đinh thép quấn dây đồng, một đinh quấn dây kẽm, đặt trong nước muối. Sau vài ngày
= đinh quấn đồng gỉ nhiều, đinh quấn kẽm hầu như không gỉ
- đinh quấn kẽm gỉ nhiều hơn
- cả hai đinh gỉ như nhau
- cả hai đinh không gỉ
> Cu làm Fe thành anode; Zn bảo vệ Fe.
? Vì sao không để thép tiếp xúc trực tiếp với tấm đồng trong công trình ngoài trời?
= Vì thép sẽ bị ăn mòn điện hóa nhanh
- Vì đồng bị nóng chảy
- Vì thép làm đồng bị khử
- Vì tạo khí độc
> Cần đặt miếng đệm cách điện giữa hai kim loại.
? Phản ứng khi sắt bị oxygen ăn mòn ở nhiệt độ cao là
= `3Fe + 2O2 ->[t°] Fe3O4`
- `4Fe + 3O2 + 6H2O -> 4Fe(OH)3`
- `Fe + 2HCl -> FeCl2 + H2`
- `Fe + CuSO4 -> FeSO4 + Cu`
> Đây là ăn mòn hóa học.
? Thép trong bê tông ít gỉ vì
= môi trường bê tông có tính kiềm và ngăn không khí, nước
- bê tông hút hết oxygen trong thép
- bê tông dẫn điện tốt
- thép biến thành thép không gỉ
> Khi bê tông nứt, nước vào được thì cốt thép vẫn bị gỉ.
?ds Thí nghiệm: nhúng thanh Zn và thanh Cu vào dung dịch `H2SO4` loãng, nối hai thanh bằng dây dẫn.
+ Khí `H2` thoát ra chủ yếu ở thanh Cu. > `H^+` nhận electron trên bề mặt Cu (cathode).
- Thanh Cu tan dần. > Cu không bị oxi hóa.
+ Zn bị ăn mòn nhanh hơn khi chưa nối dây. > Do hình thành ăn mòn điện hóa.
- Electron đi từ Cu sang Zn qua dây dẫn. > Từ Zn sang Cu.
?ds Một bình nóng lạnh có thanh magnesium gắn trong lõi thép.
+ Thanh Mg bảo vệ lõi thép khỏi bị gỉ. > Mg là anode hi sinh.
+ Sau vài năm cần thay thanh Mg. > Mg bị ăn mòn dần.
- Thay thanh Mg bằng thanh Cu thì lõi thép được bảo vệ tốt hơn. > Cu làm thép bị ăn mòn nhanh.
- Ở thanh Mg xảy ra sự khử. > Xảy ra sự oxi hóa `Mg -> Mg^2+ + 2e`.
?so Một vật bằng sắt nguyên chất nặng 100 g bị gỉ một phần. Khi có 5,6 g Fe chuyển hết thành `Fe2O3`·H₂O (M = 178) thì khối lượng gỉ tạo ra là bao nhiêu gam? (Fe = 56) | 8.9 | g
> n(Fe) = 0,1 mol, n(gỉ) = 0,05 mol, m = 0,05·178 = 8,9 g.
?so Trong các cặp kim loại tiếp xúc nhau và nhúng trong nước biển: Fe–Zn, Fe–Cu, Fe–Ni, Fe–Mg, Fe–Ag, có bao nhiêu cặp mà Fe bị ăn mòn? | 3 |
> Fe–Cu, Fe–Ni, Fe–Ag: 3 cặp.
?so Một tấm Zn nặng 3,25 kg gắn ở vỏ tàu, trung bình mỗi ngày bị hòa tan 0,1 mol Zn (Zn = 65). Sau bao nhiêu ngày thì tấm Zn hết? | 500 | ngày
> n(Zn) = 3 250/65 = 50 mol; 50/0,1 = 500 ngày.
?tl Trình bày cơ chế gỉ của thép trong không khí ẩm, viết quá trình ở các điện cực và sự tạo thành gỉ.
> Lớp nước trên bề mặt thép hòa tan `O2`, `CO2` thành dung dịch điện li; Fe và C là hai điện cực. Anode: `Fe -> Fe^2+ + 2e`; cathode: `O2 + 2H2O + 4e -> 4OH^-`. Sau đó `Fe^2+ + 2OH^- -> Fe(OH)2`; `4Fe(OH)2 + O2 + 2H2O -> 4Fe(OH)3`, mất nước một phần tạo `Fe2O3`·nH₂O.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Để bảo vệ ống thép ngầm dài, ngoài nối với Mg, người ta có thể nối ống với cực âm của nguồn điện một chiều. Khi đó ống thép đóng vai trò là
= cathode nên Fe không bị oxi hóa
- anode nên Fe không bị oxi hóa
- chất điện li
- cầu muối
> Cách này gọi là bảo vệ cathode bằng dòng điện ngoài.
? Nước mưa có pH nhỏ làm tăng ăn mòn cầu thép vì
= `H^+` cũng nhận electron ở cathode và làm dung dịch dẫn điện tốt hơn
- `H^+` oxi hóa carbon trong thép
- acid tạo lớp bảo vệ
- làm giảm nồng độ `O2`
> Ở cathode có thêm quá trình `2H^+ + 2e -> H2`.
? Cho E°: `Fe^2+`/Fe –0,440 V; `Cr^3+`/Cr –0,74 V. Dù Cr khử mạnh hơn Fe, lớp mạ Cr vẫn bền vì
= Cr tạo lớp oxide mỏng, bền, kín
- Cr không tác dụng với oxygen
- Cr là phi kim
- Cr hút nước
> Lớp `Cr2O3` bảo vệ kim loại bên trong.
?ds Một đường ống thép được bảo vệ bằng anode Mg. Dòng bảo vệ trung bình 0,1 A (F = 96 500 C/mol, Mg = 24, 1 năm = 3,15·10⁷ giây, hiệu suất 100%).
+ Điện lượng trong 1 năm là 3,15·10⁶ C. > 0,1·3,15·10⁷.
+ Số mol electron khoảng 32,6 mol. > 3,15·10⁶/96 500 = 32,6.
- Khối lượng Mg bị hòa tan trong 1 năm khoảng 783 g. > n(Mg) = 16,3 mol, m ≈ 392 g.
+ Khối Mg 4 kg đủ dùng khoảng 10 năm. > 4 000/392 ≈ 10,2 năm.
?so Một mẫu thép 20 g ngâm trong nước muối, sau thời gian lấy ra làm sạch gỉ còn 19,16 g. Nếu chỉ Fe bị ăn mòn thành `Fe^2+` theo cơ chế điện hóa, số mol electron đã chuyển là bao nhiêu? (Fe = 56) | 0.03 | mol
> n(Fe) = 0,84/56 = 0,015 mol, n(e) = 0,03 mol.
?so Giả sử mỗi năm một quốc gia thiệt hại do ăn mòn khoảng 3% GDP. Nếu GDP là 450 tỉ USD thì mức thiệt hại là bao nhiêu tỉ USD? (số liệu giả định) | 13.5 | tỉ USD
> 450·0,03 = 13,5 tỉ USD.
?tl Một bạn dùng đinh thép để ghép các tấm đồng làm mái che ngoài trời. Dự đoán điều gì xảy ra với đinh và đề xuất cách khắc phục.
> Đinh thép và đồng tiếp xúc nhau, gặp nước mưa tạo ăn mòn điện hóa; Fe là anode nên đinh gỉ rất nhanh, mái có thể bung. Lại thêm diện tích đồng (cathode) lớn, đinh (anode) nhỏ nên ăn mòn càng nhanh. Khắc phục: dùng đinh đồng, hoặc lót vòng đệm cách điện và sơn phủ.
""")
