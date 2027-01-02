from sinh12 import bai
B = bai(29, "Trao đổi vật chất và chuyển hoá năng lượng trong hệ sinh thái", "⚡", """
🔗 | Chuỗi và lưới thức ăn | Vật chất truyền qua quan hệ dinh dưỡng
🪜 | Bậc dinh dưỡng | Vị trí của loài trong chuỗi thức ăn
☀️ | Dòng năng lượng | Một chiều, hao hụt dần
🔺 | Tháp sinh thái | Số lượng, sinh khối, năng lượng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Chuỗi thức ăn
: a) Chuỗi thức ăn là dãy các loài có quan hệ [[dinh dưỡng|họ hàng|hỗ trợ]], mỗi loài là một mắt xích, vừa ăn mắt xích phía trước, vừa bị mắt xích phía sau ăn.
: b) Chuỗi "cỏ → châu chấu → ếch → rắn" bắt đầu bằng [[sinh vật sản xuất|sinh vật ăn mùn bã]].
: c) Chuỗi "mùn bã → giun đất → gà → cáo" mở đầu bằng [[chất hữu cơ phân huỷ và sinh vật ăn mùn bã|sinh vật tự dưỡng]].
@ Hoạt động 2. Lưới thức ăn và bậc dinh dưỡng
Quan sát lưới thức ăn.{{H.luoi("A:60,130,Cỏ;B:210,40,Thỏ;C:210,130,Chuột;D:210,220,Châu chấu;E:370,40,Cáo;F:370,130,Rắn;G:370,220,Ếch;I:500,130,Đại bàng","A>B A>C A>D B>E C>E C>F D>G G>F F>I E>I")}}
: a) Bậc dinh dưỡng cấp 1 là [[cỏ|thỏ, chuột, châu chấu|đại bàng]].
: b) Thỏ, chuột, châu chấu là sinh vật tiêu thụ bậc [[1|2|3]], thuộc bậc dinh dưỡng cấp [[2|1|3]].
: c) Lưới này có [[4|3|5]] chuỗi thức ăn.
: d) Rắn thuộc bậc dinh dưỡng [[cấp 3 và cấp 4|chỉ cấp 3|chỉ cấp 2]] vì ăn cả chuột và ếch.
! sinh vật tiêu thụ bậc n thuộc bậc dinh dưỡng cấp n + 1.
@ Hoạt động 3. Dòng năng lượng
: a) Năng lượng đi vào hầu hết hệ sinh thái ở dạng [[quang năng|nhiệt năng|điện năng]], nhờ sinh vật sản xuất chuyển thành [[hoá năng|nhiệt năng|cơ năng]] trong chất hữu cơ.
: b) Ở mỗi bậc dinh dưỡng, phần lớn năng lượng mất đi do [[hô hấp|quang hợp|sinh sản]] (toả nhiệt), chất thải, bộ phận rơi rụng.
: c) Năng lượng được truyền theo [[một chiều|vòng tuần hoàn]], còn vật chất được [[tuần hoàn|truyền một chiều]].
@ Hoạt động 4. Hiệu suất sinh thái
Biết năng lượng của cỏ là 1 000 000 kcal, của sâu là 100 000 kcal, của chim sâu là 12 000 kcal.
: a) Hiệu suất sinh thái giữa sâu và cỏ là [[10%|1%|12%]].
: b) Hiệu suất sinh thái giữa chim sâu và sâu là [[12%|1,2%|10%]].
: c) Trung bình chỉ khoảng [[10%|50%|90%]] năng lượng được truyền lên bậc dinh dưỡng kế tiếp.
! vì hao hụt lớn nên chuỗi thức ăn thường ngắn, khoảng 4 – 5 mắt xích trên cạn, 6 – 7 mắt xích dưới nước.
@ Hoạt động 5. Tháp sinh thái
% Tháp số lượng | Tháp sinh khối | Tháp năng lượng
* Xây dựng dễ nhưng ít giá trị vì kích thước cá thể các loài khác nhau :: Tháp số lượng
* Dựa trên khối lượng sinh vật trên một đơn vị diện tích, tại một thời điểm :: Tháp sinh khối
* Luôn có dạng đáy rộng, đỉnh hẹp :: Tháp năng lượng
* Hoàn thiện nhất, có tính tới thời gian :: Tháp năng lượng
@@ II. Luyện tập
@ Bài 1. Đọc tháp
Tháp sinh khối của một vùng biển (g/m²).{{H.thap(("Thực vật nổi",.35,"4"),("Động vật nổi",1,"21"))}}
: a) Tháp này có dạng [[ngược (đáy hẹp)|chuẩn (đáy rộng)]].
: b) Nguyên nhân: thực vật nổi có vòng đời [[ngắn, sinh sản rất nhanh|dài, sinh sản chậm]] nên sinh khối tại một thời điểm nhỏ nhưng sản lượng cả năm vẫn lớn.
: c) Nếu vẽ tháp năng lượng của vùng biển này, tháp sẽ có dạng [[chuẩn|ngược]].
@w Bài 2. Ăn gì tiết kiệm năng lượng hơn?
Với cùng một diện tích đất trồng ngô, nếu con người ăn trực tiếp ngô hoặc dùng ngô nuôi bò rồi ăn thịt bò thì cách nào nuôi được nhiều người hơn? Vì sao?
> Ăn trực tiếp ngô nuôi được nhiều người hơn, vì chuỗi "ngô → người" ngắn hơn chuỗi "ngô → bò → người". Khi qua bò, khoảng 90% năng lượng bị mất do hô hấp, chất thải nên phần đến người chỉ còn khoảng 1/10.
@@ III. Vận dụng
@w Bài 3. Nuôi cá trắm cỏ hay cá quả?
Vì sao trong thuỷ sản, người ta thường nuôi cá trắm cỏ, cá mè, cá rô phi với sản lượng lớn hơn nhiều so với cá quả (cá lóc)?
> Cá trắm cỏ, mè, rô phi ăn thực vật hoặc sinh vật nổi nên ở bậc dinh dưỡng thấp, gần nguồn năng lượng ban đầu, năng lượng hao hụt ít nên sản lượng cao, chi phí thức ăn thấp. Cá quả ăn thịt, ở bậc cao hơn, phải cho ăn cá tạp nên hao hụt nhiều, giá thành cao.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong chuỗi thức ăn: lúa → chuột → rắn → đại bàng, sinh vật tiêu thụ bậc 2 là
= rắn
- chuột
- đại bàng
- lúa
> Chuột là tiêu thụ bậc 1, rắn là bậc 2, đại bàng là bậc 3.
? Trong chuỗi thức ăn trên, chuột thuộc bậc dinh dưỡng
= cấp 2
- cấp 1
- cấp 3
- cấp 4
> Sinh vật sản xuất là cấp 1, sinh vật ăn trực tiếp nó là cấp 2.
? Lưới thức ăn là
= tập hợp các chuỗi thức ăn có chung nhiều mắt xích
- một chuỗi thức ăn rất dài
- tập hợp các loài động vật ăn thịt
- sơ đồ thể hiện số lượng cá thể mỗi loài
> Quần xã càng đa dạng, lưới thức ăn càng phức tạp.
? Trong hệ sinh thái, năng lượng được truyền
= một chiều từ sinh vật sản xuất qua các bậc dinh dưỡng rồi ra môi trường
- theo vòng tuần hoàn từ môi trường qua sinh vật rồi trở lại sinh vật
- từ sinh vật tiêu thụ bậc cao xuống sinh vật sản xuất
- hai chiều giữa các bậc dinh dưỡng
> Năng lượng cuối cùng thoát ra dưới dạng nhiệt và không được tái sử dụng.
? Phần lớn năng lượng ở mỗi bậc dinh dưỡng bị tiêu hao do
= hô hấp
- tích luỹ thành sinh khối
- rụng lông, rụng lá
- sinh sản
> Khoảng 70% tiêu hao qua hô hấp, toả nhiệt; khoảng 10% mất theo chất thải, bộ phận rơi rụng.
? Hiệu suất sinh thái là
= tỉ lệ % chuyển hoá năng lượng giữa các bậc dinh dưỡng
- tỉ lệ % số loài giữa các bậc dinh dưỡng
- tổng năng lượng của mọi sinh vật
- lượng ánh sáng chiếu xuống mặt đất
> Giữa hai bậc liền kề trung bình khoảng 10%.
? Loại tháp sinh thái luôn có dạng đáy rộng, đỉnh hẹp là
= tháp năng lượng
- tháp số lượng
- tháp sinh khối
- tháp tuổi
> Năng lượng bậc sau luôn nhỏ hơn bậc trước. Tháp tuổi không phải tháp sinh thái.
? Chuỗi thức ăn mở đầu bằng sinh vật ăn mùn bã hữu cơ là
= giun đất → gà → cáo
- cỏ → thỏ → cáo
- tảo → tôm → cá
- lúa → rầy → nhện
> Giun đất ăn mùn bã.
? Chuỗi thức ăn trong tự nhiên thường không quá dài vì
= năng lượng hao hụt lớn qua mỗi bậc dinh dưỡng
- số lượng loài trong tự nhiên quá ít
- động vật ăn thịt không săn được mồi lớn
- sinh vật sản xuất sinh trưởng quá nhanh
> Sau 4 – 5 bậc, năng lượng còn lại không đủ nuôi thêm một bậc.
? Tổng lượng chất hữu cơ tính theo khối lượng của mỗi bậc dinh dưỡng được thể hiện trên
= tháp sinh khối
- tháp số lượng
- tháp năng lượng
- tháp tuổi
> Đơn vị thường là g/m² hoặc g/m³.
? Sinh vật nào đóng vai trò đưa năng lượng mặt trời vào hệ sinh thái?
= Thực vật
- Nấm
- Động vật ăn cỏ
- Vi khuẩn hoại sinh
> Nhờ quang hợp.
? Chim sâu ăn sâu, sâu ăn lá cây. Chim sâu thuộc
= bậc dinh dưỡng cấp 3
- bậc dinh dưỡng cấp 2
- bậc dinh dưỡng cấp 1
- bậc dinh dưỡng cấp 4
> Lá cây cấp 1, sâu cấp 2, chim sâu cấp 3.
? Trong một lưới thức ăn, một loài
= có thể thuộc nhiều bậc dinh dưỡng khác nhau
- chỉ thuộc đúng một bậc dinh dưỡng
- chỉ tham gia đúng một chuỗi thức ăn
- luôn là sinh vật tiêu thụ bậc 1
> Ví dụ loài ăn tạp.
? Nhược điểm của tháp số lượng là
= không phản ánh sự khác nhau về kích thước cá thể giữa các loài
- rất khó xây dựng, tốn nhiều công sức
- luôn có dạng ngược
- phải đo năng lượng trong thời gian dài
> Một cây cổ thụ và một ngọn cỏ đều tính là 1 cá thể.
? Trong quần xã, nhóm sinh vật có tổng năng lượng lớn nhất là
= sinh vật sản xuất
- sinh vật tiêu thụ bậc 1
- sinh vật tiêu thụ bậc 2
- động vật ăn thịt đầu bảng
> Là bậc khởi đầu, chưa bị hao hụt qua các bậc.
?ds Xét chuỗi thức ăn: cỏ → thỏ → mèo rừng → hổ.
+ Chuỗi có 4 bậc dinh dưỡng. > Cỏ cấp 1 đến hổ cấp 4.
- Hổ là sinh vật tiêu thụ bậc 4. > Hổ là tiêu thụ bậc 3, thuộc bậc dinh dưỡng cấp 4.
+ Năng lượng tích luỹ ở thỏ lớn hơn ở mèo rừng. > Hao hụt qua mỗi bậc.
- Nếu thỏ giảm mạnh, mèo rừng chắc chắn tăng. > Mèo rừng mất thức ăn nên giảm.
?ds Xét dòng năng lượng và vật chất.
+ Vật chất trong hệ sinh thái được tuần hoàn nhờ sinh vật phân giải. > Chất khoáng trả lại môi trường.
+ Hệ sinh thái cần được cung cấp năng lượng liên tục. > Vì năng lượng mất đi dưới dạng nhiệt.
- Nhiệt toả ra từ hô hấp được thực vật dùng lại để quang hợp. > Quang hợp dùng ánh sáng, không dùng nhiệt.
- Toàn bộ năng lượng của con mồi được tích luỹ trong vật ăn thịt. > Chỉ khoảng 10%.
?ds Xét các loại tháp sinh thái.
+ Tháp số lượng có thể có dạng ngược. > Ví dụ một cây cổ thụ có hàng nghìn con sâu.
+ Tháp năng lượng là loại hoàn thiện nhất. > Phản ánh đúng sự chuyển hoá theo thời gian.
- Tháp sinh khối không bao giờ có dạng ngược. > Có thể ngược ở hệ sinh thái nước.
- Tháp sinh thái được xếp từ sinh vật tiêu thụ bậc cao ở đáy. > Đáy là sinh vật sản xuất.
?tl Phân biệt chuỗi thức ăn và lưới thức ăn. Cho ví dụ một chuỗi có 4 mắt xích.
> Chuỗi thức ăn: một dãy các loài có quan hệ dinh dưỡng nối tiếp. Lưới thức ăn: nhiều chuỗi trong quần xã nối với nhau qua các mắt xích chung.<br>Ví dụ: lá ngô → sâu đục thân → chim chích → diều hâu.
?tl Nêu ưu điểm, nhược điểm của ba loại tháp sinh thái.
> Số lượng: dễ xây dựng; ít giá trị vì kích thước, chất sống của cá thể khác nhau.<br>Sinh khối: giá trị hơn vì tính theo khối lượng; nhưng chưa xét thành phần hoá học và thời gian tích luỹ, có thể ngược.<br>Năng lượng: hoàn thiện nhất, luôn đáy rộng; nhưng phức tạp, tốn nhiều công sức, thời gian.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Trong một hệ sinh thái, năng lượng tích luỹ ở sinh vật sản xuất là 2 000 000 kcal, tiêu thụ bậc 1 là 180 000 kcal, tiêu thụ bậc 2 là 18 000 kcal. Hiệu suất sinh thái giữa tiêu thụ bậc 2 và tiêu thụ bậc 1 là
= 10%
- 9%
- 0,9%
- 11,1%
> 18 000 : 180 000 = 10%.
? Với số liệu trên, hiệu suất sinh thái giữa tiêu thụ bậc 1 và sinh vật sản xuất là
= 9%
- 10%
- 0,9%
- 90%
> 180 000 : 2 000 000 = 9%.
? Sản lượng sinh vật sơ cấp tinh là
= sản lượng sơ cấp thô trừ phần thực vật dùng cho hô hấp
- sản lượng sơ cấp thô cộng phần thực vật dùng cho hô hấp
- tổng sinh khối của động vật ăn cỏ
- phần năng lượng mất đi dưới dạng nhiệt
> Đây là phần cung cấp cho các sinh vật dị dưỡng.
? Năng lượng của các bậc dinh dưỡng A, B, C, D lần lượt là 500 kg, 6 000 kg, 5 000 000 kg, 50 000 kg (quy đổi cùng đơn vị). Chuỗi thức ăn hợp lí là
= C → D → B → A
- A → B → D → C
- C → B → D → A
- D → C → B → A
> Sắp xếp giảm dần: 5 000 000 → 50 000 → 6 000 → 500.
? Một chuỗi: tảo → giáp xác → cá nhỏ → cá thu. Thuốc trừ sâu DDT khó phân huỷ, tích tụ trong mô mỡ. Nồng độ DDT cao nhất ở
= cá thu
- tảo
- giáp xác
- cá nhỏ
> Khuếch đại sinh học: nồng độ tăng dần qua các bậc.
? Cho lưới thức ăn: thực vật → sâu, chuột, thỏ; sâu → chim ăn sâu; chuột → rắn; thỏ, chim ăn sâu, rắn → đại bàng. Nếu số lượng đại bàng giảm mạnh, tác động trực tiếp là
= rắn, thỏ và chim ăn sâu giảm áp lực bị ăn
- thực vật giảm mạnh ngay lập tức
- sâu tăng mạnh ngay lập tức
- chuột mất nguồn thức ăn
> Ba loài này là con mồi trực tiếp của đại bàng.
? Cùng lưới thức ăn trên, chuỗi có nhiều mắt xích nhất gồm
= 4 mắt xích
- 3 mắt xích
- 5 mắt xích
- 6 mắt xích
> Thực vật → sâu → chim → đại bàng; thực vật → chuột → rắn → đại bàng.
? Một tháp sinh thái có số liệu (cá thể/ha): cây sồi 20; sâu ăn lá 40 000; chim ăn sâu 90; diều hâu 1. Đây là tháp
= số lượng, đáy hẹp hơn bậc thứ hai
- số lượng, có dạng chuẩn
- năng lượng, có dạng ngược
- sinh khối, có dạng ngược
> Đơn vị cá thể/ha là tháp số lượng; 20 cây nuôi 40 000 con sâu.
? Chỉ khoảng 1% ánh sáng nhìn thấy tới mặt đất được sinh vật sản xuất dùng cho quang hợp. Điều này cho thấy
= phần lớn năng lượng mặt trời bị phản xạ, toả nhiệt, làm bay hơi nước
- cây xanh không cần ánh sáng
- năng lượng mặt trời không đủ cho sự sống
- quang hợp chỉ diễn ra 1% thời gian trong ngày
> Dù chỉ 1% nhưng đã tạo ra khoảng 150 tỉ tấn chất hữu cơ mỗi năm.
? Biện pháp nào làm tăng hiệu quả sử dụng năng lượng trong chăn nuôi lợn?
= Giữ chuồng ấm vào mùa đông, hạn chế lợn vận động nhiều
- Cho lợn chạy nhiều để tiêu hoá tốt
- Nuôi lợn thật lâu sau khi đã trưởng thành
- Để chuồng lạnh cho lợn ăn nhiều hơn
> Giảm năng lượng mất cho giữ ấm, vận động; xuất chuồng lúc tăng trọng nhanh kết thúc.
? Khi so sánh nuôi cá và nuôi gia súc, hiệu suất chuyển hoá thức ăn của cá thường cao hơn vì cá
= là động vật biến nhiệt, không tốn năng lượng giữ thân nhiệt
- là sinh vật sản xuất
- không hô hấp trong nước
- thuộc bậc dinh dưỡng cấp 1
> Động vật hằng nhiệt mất nhiều năng lượng để duy trì thân nhiệt.
?ds Một khu rừng có lưới thức ăn.{{H.luoi("A:60,130,Cây xanh;B:210,40,Hươu;C:210,130,Sâu ăn lá;D:210,220,Chuột;E:370,130,Chim sâu;F:370,220,Rắn;G:500,40,Hổ;I:500,180,Đại bàng","A>B A>C A>D B>G C>E D>F E>I F>I D>I")}}
+ Lưới có 4 chuỗi thức ăn. > Cây→hươu→hổ; cây→sâu→chim→đại bàng; cây→chuột→rắn→đại bàng; cây→chuột→đại bàng.
+ Đại bàng thuộc bậc dinh dưỡng cấp 3 và cấp 4. > Ăn chuột (cấp 3); ăn chim sâu, rắn (cấp 4).
- Hổ và đại bàng cạnh tranh thức ăn với nhau. > Hổ ăn hươu, đại bàng không ăn hươu.
- Hươu, sâu và chuột là sinh vật tiêu thụ bậc 2. > Là tiêu thụ bậc 1.
?ds Năng lượng (kcal/m²/năm) ở một hệ sinh thái: sản lượng sơ cấp thô 20 000; thực vật hô hấp 12 000; động vật ăn cỏ tích luỹ 640; động vật ăn thịt tích luỹ 64.
+ Sản lượng sơ cấp tinh là 8 000 kcal/m²/năm. > 20 000 − 12 000.
+ Động vật ăn cỏ tích luỹ 8% sản lượng sơ cấp tinh. > 640 : 8 000 = 8%.
- Hiệu suất sinh thái giữa động vật ăn thịt và động vật ăn cỏ là 1%. > 64 : 640 = 10%.
- Năng lượng thực vật hô hấp được động vật ăn cỏ sử dụng. > Phần này toả ra dưới dạng nhiệt.
?so Sản lượng cỏ của một đồng cỏ tương ứng 5 000 000 kcal. Hiệu suất sinh thái mỗi bậc là 10%. Năng lượng tích luỹ ở động vật ăn thịt bậc dinh dưỡng cấp 3 là bao nhiêu nghìn kcal? | 50 | nghìn kcal
> Cấp 2: 500 000; cấp 3: 50 000 kcal = 50 nghìn kcal.
?so Năng lượng tích luỹ ở tảo là 3 000 000 kcal, giáp xác 360 000 kcal, cá 28 800 kcal. Hiệu suất sinh thái giữa cá và giáp xác là bao nhiêu phần trăm? | 8 | %
> 28 800 : 360 000 = 8%.
?so Để một người tăng 1 kg, cần ăn 10 kg cá; để cá tăng 1 kg cần 10 kg tôm nhỏ; tôm tăng 1 kg cần 10 kg tảo. Cần bao nhiêu tấn tảo để tạo ra 50 kg khối lượng người theo chuỗi này? | 50 | tấn
> 50 · 10 · 10 · 10 = 50 000 kg = 50 tấn.
?so Lưới thức ăn có quan hệ: P→Q, P→R, P→S, Q→T, R→T, R→U, S→U, T→V, U→V. Có bao nhiêu chuỗi từ P đến V? | 4 | chuỗi
> P–Q–T–V; P–R–T–V; P–R–U–V; P–S–U–V. Có 4 chuỗi.
?tl Dựa vào sự chuyển hoá năng lượng, giải thích vì sao vật ăn thịt đầu bảng thường có số lượng ít và dễ bị tuyệt chủng.
> Qua mỗi bậc khoảng 90% năng lượng mất đi nên bậc cao nhất nhận được rất ít năng lượng, chỉ nuôi được ít cá thể và mỗi cá thể cần vùng kiếm ăn rộng. Khi môi trường bị thu hẹp hoặc con mồi giảm, chúng chịu ảnh hưởng trước. Chúng sinh sản chậm và tích tụ nhiều chất độc do khuếch đại sinh học.
?tl Cho các loài: lúa, rầy nâu, chuột, ếch, nhện, rắn, cú mèo. Lập lưới thức ăn có ít nhất 4 chuỗi và chỉ ra các mắt xích chung.
> Ví dụ: lúa → rầy nâu → ếch → rắn; lúa → rầy nâu → nhện → ếch → rắn; lúa → chuột → rắn; lúa → chuột → cú mèo; lúa → chuột → rắn → cú mèo.<br>Mắt xích chung: lúa, rầy nâu, chuột, ếch, rắn, cú mèo.
# nc | Bài tập vận dụng | Nâng cao | 35
? Ở biển, sinh khối thực vật nổi tại một thời điểm nhỏ hơn động vật nổi, nhưng động vật nổi vẫn đủ thức ăn. Giải thích đúng là
= thực vật nổi sinh sản rất nhanh nên bù đắp liên tục phần bị ăn
- động vật nổi tự quang hợp được một phần
- động vật nổi ngừng ăn khi thực vật nổi ít
- năng lượng ở biển được truyền tuần hoàn
> Sản lượng theo thời gian lớn dù sinh khối tức thời nhỏ.
? Nuôi 1 con bò ăn 8 000 kg cỏ tươi tăng 200 kg; nuôi 300 con thỏ ăn 8 000 kg cỏ tươi cũng tăng 200 kg, nhưng thỏ chỉ cần 30 ngày còn bò cần 120 ngày. Kết luận đúng là
= hiệu suất chuyển hoá như nhau, thỏ cho sản phẩm nhanh hơn
- thỏ có hiệu suất chuyển hoá cao gấp 4 lần bò
- bò có hiệu suất chuyển hoá cao hơn thỏ
- bò và thỏ thuộc hai bậc dinh dưỡng khác nhau
> Cùng lượng thức ăn tạo cùng khối lượng. Tốc độ trao đổi chất của động vật nhỏ nhanh hơn.
? Trong một ao có chuỗi: thực vật nổi → động vật nổi → cá mè hoa → cá quả. Muốn tăng sản lượng cá mè hoa, nên
= bắt bớt cá quả và bón phân để tăng thực vật nổi
- thả thêm nhiều cá quả vào ao
- diệt động vật nổi để nước trong
- che kín mặt ao bằng bèo
> Giảm vật ăn thịt, tăng nguồn thức ăn. Bón phân vừa phải tránh phú dưỡng.
? Ý nào đúng khi so sánh hiệu suất sinh thái thực tế ở các hệ sinh thái?
= Dao động khoảng 5 – 20% tuỳ loài và môi trường
- Luôn đúng bằng 10% ở mọi bậc dinh dưỡng
- Luôn tăng dần khi lên bậc dinh dưỡng cao
- Luôn lớn hơn 50% ở động vật hằng nhiệt
> 10% là giá trị trung bình để ước tính.
?ds Hàm lượng một chất độc khó phân huỷ (ppm): nước 0,00002; sinh vật nổi 0,04; cá nhỏ 0,5; cá lớn 2; chim ăn cá 25.
+ Nồng độ chất độc tăng dần qua các bậc dinh dưỡng. > Hiện tượng khuếch đại sinh học.
+ Nồng độ ở chim cao gấp 625 lần ở sinh vật nổi. > 25 : 0,04 = 625.
- Khi ngừng xả chất độc, nồng độ trong chim trở về 0 ngay. > Chất khó phân huỷ tồn tại rất lâu.
- Con người ăn cá nhỏ sẽ nhận nhiều chất độc hơn so với ăn cùng khối lượng cá lớn. > Cá lớn có nồng độ gấp 4 lần cá nhỏ.
?so Một hồ nhận 1 000 000 kcal/m²/ngày ánh sáng; tảo đồng hoá được 0,3%; giáp xác khai thác được 40% năng lượng tích luỹ trong tảo; cá khai thác được 0,15% năng lượng của giáp xác. Năng lượng tích luỹ trong cá là bao nhiêu kcal/m²/ngày? | 1.8 | kcal/m²/ngày
> Tảo: 3 000; giáp xác: 1 200; cá: 1 200 · 0,0015 = 1,8 kcal/m²/ngày.
?tl Một bạn đề nghị "bắt hết rắn để bảo vệ người dân làm ruộng". Dựa vào lưới thức ăn, phân tích hậu quả.
> Rắn ăn chuột. Bắt hết rắn làm chuột tăng nhanh, phá hoại mùa màng, truyền bệnh; đồng thời ếch và các con mồi khác của rắn cũng thay đổi số lượng, loài ăn rắn mất thức ăn. Người dân phải dùng nhiều thuốc diệt chuột, gây ô nhiễm. Nên phòng tránh rắn cắn bằng ủng, găng tay, phát quang lối đi thay vì tận diệt.
?tl Nêu ba biện pháp giúp tăng lượng năng lượng mà con người thu được từ một hệ sinh thái nông nghiệp, kèm giải thích.
> 1) Tăng năng lượng đầu vào quang hợp: chọn giống năng suất cao, mật độ hợp lí, trồng xen nhiều tầng.<br>2) Giảm thất thoát: diệt sâu, chuột, cỏ dại; bảo quản sau thu hoạch.<br>3) Rút ngắn chuỗi thức ăn hoặc nuôi loài ăn thực vật, ăn tạp, tận dụng phụ phẩm (trồng nấm trên rơm, nuôi trùn quế).
""")
