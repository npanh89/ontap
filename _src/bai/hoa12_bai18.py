from thpt import bai
B = bai("hoa12", 18, "Cấu tạo và liên kết trong tinh thể kim loại", "🧊", """
⚛️ | Nguyên tử kim loại | Ít electron hóa trị, bán kính lớn, độ âm điện nhỏ
🧊 | Tinh thể kim loại | Lập phương tâm khối, tâm mặt, lục phương chặt khít
🔗 | Liên kết kim loại | Electron tự do và ion dương ở nút mạng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cấu tạo nguyên tử kim loại
{{bang('Nguyên tử (chu kì 3)|Na|Mg|Al|S|Cl;;Số electron hóa trị|1|2|3|6|7;;Bán kính (pm)|186|160|143|102|99;;Độ âm điện|0,93|1,31|1,61|2,58|3,16')}}
: a) Kim loại trong bảng là [[Na, Mg, Al|S, Cl|Al, S]].
: b) Trong cùng chu kì, so với nguyên tử phi kim, nguyên tử kim loại có bán kính [[lớn hơn|nhỏ hơn]] và điện tích hạt nhân [[nhỏ hơn|lớn hơn]].
: c) Vì vậy nguyên tử kim loại dễ [[nhường|nhận]] electron hóa trị và có độ âm điện [[nhỏ hơn|lớn hơn]] phi kim.
: d) Hầu hết nguyên tử kim loại có [[1, 2 hoặc 3|5, 6 hoặc 7|8]] electron ở lớp ngoài cùng.
@ Hoạt động 2. Tinh thể kim loại
{{mang('tk','tm')}}
: a) Ở nhiệt độ thường, các kim loại đều ở thể rắn, trừ [[thủy ngân|vàng|sodium]] ở thể lỏng.
: b) Ở nút mạng tinh thể là [[các ion dương kim loại|các electron|các phân tử kim loại]].
: c) Ô mạng có một hạt ở tâm khối lập phương thuộc kiểu [[lập phương tâm khối|lập phương tâm mặt|lục phương chặt khít]].
: d) Hai kiểu mạng đặc khít nhất (74%) là lập phương tâm mặt và [[lục phương chặt khít|lập phương tâm khối]].
! độ đặc khít: lập phương tâm khối 68%; lập phương tâm mặt và lục phương chặt khít 74%.
@ Hoạt động 3. Liên kết kim loại
: a) Trong tinh thể, các electron hóa trị liên kết yếu với hạt nhân nên [[chuyển động tự do|đứng yên|thoát khỏi kim loại]] trong toàn mạng.
: b) Liên kết kim loại được hình thành do lực hút [[tĩnh điện|hấp dẫn|từ]] giữa các electron hóa trị tự do và các ion dương kim loại ở nút mạng.
@@ II. Luyện tập
@ Bài 1. Kiểu mạng tinh thể
% Lập phương tâm khối | Lập phương tâm mặt | Lục phương chặt khít
* Na, K (kim loại kiềm) :: Lập phương tâm khối
* Cu, Ca :: Lập phương tâm mặt
* Mg, Be :: Lục phương chặt khít
@ Bài 2. Nhận ra loại liên kết
% Liên kết kim loại | Liên kết ion | Liên kết cộng hóa trị
* Thanh đồng :: Liên kết kim loại
* Tinh thể NaCl :: Liên kết ion
* Phân tử `H2O` :: Liên kết cộng hóa trị
* Lá nhôm :: Liên kết kim loại
@w Bài 3. So sánh
So sánh liên kết kim loại với liên kết ion (hạt tham gia, bản chất lực hút).
> Giống: đều là lực hút tĩnh điện giữa các hạt mang điện trái dấu. Khác: liên kết kim loại là lực hút giữa electron tự do và ion dương kim loại; liên kết ion là lực hút giữa cation và anion.
@@ III. Vận dụng
@w Bài 4. Dát vàng
Vàng dát được thành lá rất mỏng mà không vỡ, còn tinh thể muối ăn đập nhẹ là vỡ. Dùng cấu tạo tinh thể để giải thích.
> Khi dát vàng, các lớp ion dương trượt lên nhau nhưng các electron tự do vẫn giữ chúng liên kết với nhau. Khi đập muối ăn, các lớp ion lệch đi làm các ion cùng dấu đối diện nhau, đẩy nhau nên tinh thể vỡ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Trong cùng một chu kì, so với nguyên tử phi kim, nguyên tử kim loại có
= bán kính lớn hơn, điện tích hạt nhân nhỏ hơn
- bán kính nhỏ hơn, điện tích hạt nhân lớn hơn
- bán kính lớn hơn, điện tích hạt nhân lớn hơn
- bán kính nhỏ hơn, điện tích hạt nhân nhỏ hơn
> Trong một chu kì, kim loại đứng trước phi kim.
? Đa số nguyên tử kim loại có số electron lớp ngoài cùng là
= 1, 2 hoặc 3
- 4, 5 hoặc 6
- 6 hoặc 7
- 8
> Ít electron lớp ngoài cùng nên dễ nhường.
? Ở điều kiện thường, kim loại nào ở thể lỏng?
= Hg
- Na
- Cs
- Pb
> Thủy ngân nóng chảy ở khoảng –39 °C.
? Trong tinh thể kim loại, ở các nút mạng là
= ion dương kim loại
- electron tự do
- ion âm
- phân tử kim loại
> Electron hóa trị chuyển động tự do giữa các nút mạng.
? Liên kết kim loại hình thành do
= lực hút tĩnh điện giữa electron hóa trị tự do và ion dương kim loại
- sự góp chung cặp electron giữa hai nguyên tử
- lực hút giữa cation và anion
- lực hút giữa các phân tử
> Đây là định nghĩa liên kết kim loại.
? Kiểu mạng tinh thể <b>không</b> phổ biến ở kim loại là
= mạng tinh thể phân tử
- lập phương tâm khối
- lập phương tâm mặt
- lục phương chặt khít
> Ba kiểu còn lại là ba kiểu mạng phổ biến của kim loại.
? Các kim loại kiềm (Li, Na, K) có kiểu mạng tinh thể
= lập phương tâm khối
- lập phương tâm mặt
- lục phương chặt khít
- tứ diện
> Kiểu mạng này kém đặc khít nên kim loại kiềm nhẹ và mềm.
? Kiểu mạng có độ đặc khít nhỏ nhất trong ba kiểu là
= lập phương tâm khối (68%)
- lập phương tâm mặt (74%)
- lục phương chặt khít (74%)
- cả ba bằng nhau
> Hai kiểu còn lại đều 74%.
? Cấu hình electron nào là của nguyên tử kim loại?
= [Ne]3s²
- [Ne]3s²3p⁵
- [Ne]3s²3p⁴
- [He]2s²2p³
> [Ne]3s² là Mg. Ba cấu hình còn lại là Cl, S, N.
? Nguyên tử Na (Z = 11) có số electron hóa trị là
= 1
- 2
- 11
- 8
> Cấu hình [Ne]3s¹.
? Hạt nào chuyển động tự do trong mạng tinh thể kim loại?
= Electron hóa trị
- Proton
- Ion dương
- Neutron
> Các electron này liên kết yếu với hạt nhân.
? Kim loại nào có mạng tinh thể lập phương tâm mặt?
= Cu
- Na
- Mg
- K
> Na, K là lập phương tâm khối; Mg là lục phương chặt khít.
? Trong bảng tuần hoàn, phần lớn các nguyên tố là
= kim loại
- phi kim
- khí hiếm
- á kim
> Hơn 80% số nguyên tố là kim loại.
? Nguyên tử kim loại có xu hướng
= nhường electron tạo ion dương
- nhận electron tạo ion âm
- góp chung electron tạo phân tử
- không thay đổi electron
> Vì có ít electron hóa trị và độ âm điện nhỏ.
? Số nguyên tử láng giềng gần nhất của mỗi nguyên tử trong mạng lập phương tâm khối là
= 8
- 12
- 6
- 4
> Số này gọi là số phối trí. Hai kiểu mạng đặc khít có số phối trí 12.
?ds Xét nguyên tử kim loại.
+ Dễ nhường electron hóa trị. > Nên kim loại có tính khử.
- Có độ âm điện lớn hơn phi kim cùng chu kì. > Nhỏ hơn.
+ Nguyên tố nhóm IA và IIA (trừ H) đều là kim loại. > Chúng có 1 hoặc 2 electron lớp ngoài cùng.
- Mọi nguyên tố có 2 electron lớp ngoài cùng đều là kim loại. > Helium có 2 electron lớp ngoài cùng nhưng là khí hiếm.
?ds Xét tinh thể kim loại.
+ Electron tự do gắn kết các ion dương. > Tạo nên liên kết kim loại.
- Tất cả kim loại có cùng một kiểu mạng. > Có ba kiểu phổ biến.
- Độ đặc khít 74% nghĩa là các ion chiếm 26% thể tích. > Các ion chiếm 74%, khoảng trống 26%.
+ Mg có mạng lục phương chặt khít. > Be cũng vậy.
?tl Nêu ba kiểu mạng tinh thể kim loại phổ biến, mỗi kiểu cho một ví dụ.
> Lập phương tâm khối (Na); lập phương tâm mặt (Cu); lục phương chặt khít (Mg).
?tl Liên kết kim loại là gì? Vì sao kim loại dẫn được điện?
> Liên kết kim loại là lực hút tĩnh điện giữa các electron hóa trị tự do và các ion dương kim loại ở nút mạng. Khi đặt hiệu điện thế, các electron tự do chuyển động có hướng tạo thành dòng điện.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Nguyên tử X có cấu hình electron [Ar]3d⁶4s². Phát biểu đúng là
= X là kim loại nhóm B
- X là phi kim nhóm VIIIA
- X có 2 electron hóa trị ở phân lớp 3d
- X là khí hiếm
> X là Fe (Z = 26), nhóm VIIIB.
? Dãy gồm toàn nguyên tử kim loại (theo Z) là
= Z = 12, 19, 26
- Z = 11, 17, 20
- Z = 8, 13, 29
- Z = 12, 16, 30
> 12 là Mg, 19 là K, 26 là Fe. Các dãy khác có Cl, O hoặc S.
? Bán kính nguyên tử của Na, Mg, Al xếp theo chiều giảm dần là
= Na, Mg, Al
- Al, Mg, Na
- Mg, Na, Al
- Na, Al, Mg
> Trong một chu kì, bán kính giảm khi điện tích hạt nhân tăng.
? Điểm giống nhau của liên kết kim loại và liên kết ion là
= đều do lực hút tĩnh điện
- đều có electron tự do
- đều có anion
- đều do dùng chung electron
> Khác nhau ở loại hạt mang điện.
? Mật độ electron tự do của Al lớn hơn Na là một nguyên nhân khiến
= Al cứng hơn và nóng chảy ở nhiệt độ cao hơn Na
- Al mềm hơn Na
- Al không dẫn điện
- Al dễ nhường electron hơn Na
> Al có 3 electron hóa trị và ion `Al^3+` nhỏ, liên kết kim loại bền hơn.
? Trong mạng lập phương tâm khối, phần không gian trống chiếm khoảng
= 32% thể tích
- 26% thể tích
- 68% thể tích
- 74% thể tích
> Các ion kim loại chiếm 68%, phần trống là 100% – 68% = 32%.
? Ở điều kiện thường, kim loại có mạng tinh thể lục phương chặt khít là
= Mg
- Na
- Cu
- K
> Be, Mg: lục phương chặt khít; Na, K: lập phương tâm khối; Cu: lập phương tâm mặt.
? Tính chất nào của kim loại do electron tự do gây ra?
= Dẫn điện, dẫn nhiệt, ánh kim, tính dẻo
- Khối lượng riêng lớn
- Nhiệt độ nóng chảy cao
- Độ cứng lớn
> Ba tính chất còn lại phụ thuộc nhiều vào khối lượng ion, kiểu mạng, độ bền liên kết.
?ds Nguyên tử M có 20 proton.
+ M là kim loại nhóm IIA. > [Ar]4s², là Ca.
+ M dễ tạo ion `M^2+`. > Nhường 2 electron.
- M có bán kính nhỏ hơn nguyên tử Br cùng chu kì. > Lớn hơn vì Ca đứng trước Br.
+ M có mạng tinh thể lập phương tâm mặt. > Theo bảng kiểu mạng của SGK.
?ds So sánh tinh thể Cu và tinh thể NaCl.
+ Đều dẫn điện khi nóng chảy. > Cu nhờ electron, NaCl nhờ ion.
- Đều dẫn điện ở thể rắn. > NaCl rắn không dẫn điện.
+ Ở nút mạng của NaCl có cả ion dương và ion âm. > Còn ở Cu chỉ có ion dương.
- Đều có tính dẻo. > NaCl giòn.
?so Số electron hóa trị của nguyên tử Al (Z = 13) là bao nhiêu? | 3 |
> [Ne]3s²3p¹ nên có 3 electron hóa trị.
?so Trong các nguyên tử có Z = 3, 7, 11, 13, 17, 20, 29, có bao nhiêu nguyên tử kim loại? | 5 |
> Li, Na, Al, Ca, Cu là 5 kim loại; N và Cl là phi kim.
?so Kim loại có mạng lập phương tâm mặt. Các ion chiếm 74% thể tích tinh thể. Một khối kim loại có thể tích 50 cm³ thì khoảng trống là bao nhiêu cm³? | 13 | cm³
> 26%·50 = 13 cm³.
?tl Giải thích vì sao kim loại kiềm mềm, nhẹ, dễ nóng chảy dựa vào cấu tạo tinh thể.
> Kim loại kiềm có mạng lập phương tâm khối kém đặc khít nên khối lượng riêng nhỏ. Mỗi nguyên tử chỉ góp 1 electron hóa trị và bán kính lớn nên liên kết kim loại yếu, do đó mềm và nhiệt độ nóng chảy thấp.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Tổng số electron ở phân lớp p của nguyên tử M là 6 và M thuộc chu kì 3, có 1 electron lớp ngoài cùng. M là
= Na
- Al
- K
- Li
> 1s²2s²2p⁶3s¹, Z = 11.
? Ion `M^2+` có cấu hình electron [Ar]3d⁵. Nguyên tử M là
= Mn (Z = 25)
- Fe (Z = 26)
- Cr (Z = 24)
- Co (Z = 27)
> M có 18 + 5 + 2 = 25 electron.
? Dãy gồm các nguyên tố đều thuộc khối d là
= Sc (Z = 21), Ti (Z = 22), Fe (Z = 26)
- Na (Z = 11), Mg (Z = 12), Al (Z = 13)
- K (Z = 19), Ca (Z = 20), Sc (Z = 21)
- Al (Z = 13), Ti (Z = 22), Cu (Z = 29)
> Na, Mg, K, Ca thuộc khối s; Al thuộc khối p; Sc, Ti, Fe, Cu thuộc khối d.
? Hai kim loại cùng khối lượng mol, bán kính nguyên tử như nhau. Kim loại nào có khối lượng riêng lớn hơn?
= Kim loại có mạng lập phương tâm mặt
- Kim loại có mạng lập phương tâm khối
- Hai kim loại bằng nhau
- Không so sánh được vì thiếu số electron hóa trị
> Mạng đặc khít hơn (74% so với 68%) thì cùng thể tích chứa nhiều nguyên tử hơn.
?ds Tinh thể sodium có mạng lập phương tâm khối.
+ Các ion `Na^+` nằm ở nút mạng. > Electron hóa trị 3s tách ra, chuyển động tự do trong mạng.
- Mạng này đặc khít hơn mạng lập phương tâm mặt. > Lập phương tâm khối 68%, lập phương tâm mặt 74%.
+ Mỗi nguyên tử có 8 nguyên tử gần nhất. > Nguyên tử ở tâm tiếp giáp 8 nguyên tử ở đỉnh.
+ Khoảng trống chiếm 32% thể tích. > 100% – 68% = 32%.
?so Tổng số hạt proton, neutron, electron của nguyên tử kim loại X là 34, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là 10. Số hiệu nguyên tử của X là bao nhiêu? | 11 |
> 2Z + N = 34, 2Z – N = 10 nên 4Z = 44, Z = 11 (Na).
?so Nguyên tử Ti (Z = 22) có bao nhiêu electron hóa trị? | 4 |
> Cấu hình [Ar]3d²4s², electron hóa trị gồm 2 electron 3d và 2 electron 4s, tổng là 4.
?tl Viết cấu hình electron của Na (Z = 11), Ca (Z = 20), Sc (Z = 21), Ti (Z = 22). Cho biết mỗi nguyên tố thuộc khối nào và có bao nhiêu electron hóa trị.
> Na: [Ne]3s¹, khối s, 1 electron hóa trị. Ca: [Ar]4s², khối s, 2 electron hóa trị. Sc: [Ar]3d¹4s², khối d, 3 electron hóa trị. Ti: [Ar]3d²4s², khối d, 4 electron hóa trị.
""")
