from h10 import bai
B = bai(6, "Xu hướng biến đổi một số tính chất của nguyên tử các nguyên tố trong một chu kì và trong một nhóm", "📶", """
🔁 | Cấu hình electron | Lặp lại tuần hoàn qua các chu kì
⚪ | Bán kính nguyên tử | Giảm trong chu kì, tăng trong nhóm A
🧲 | Độ âm điện | Khả năng hút electron khi tạo liên kết
🔩 | Tính kim loại, tính phi kim | So sánh và giải thích
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cấu hình electron lớp ngoài cùng
: a) Trong một chu kì, theo chiều tăng Z, số electron lớp ngoài cùng của các nguyên tố nhóm A [[tăng từ 1 đến 8|giảm từ 8 đến 1|không đổi]] (trừ chu kì 1).
: b) Ở các chu kì sau, sự biến đổi này [[lặp lại|không lặp lại]], gọi là biến đổi [[tuần hoàn|ngẫu nhiên]].
: c) Sự biến đổi tuần hoàn cấu hình electron lớp ngoài cùng là nguyên nhân của sự biến đổi tuần hoàn [[tính chất|khối lượng|số neutron]] của các nguyên tố.
@ Hoạt động 2. Bán kính nguyên tử
{{bang("Chu kì 3|Na|Mg|Al|Si|P|S|Cl;;Bán kính (pm)|186|160|143|118|110|103|99")}}
: a) Trong chu kì 3, từ Na đến Cl bán kính nguyên tử [[giảm dần|tăng dần|không đổi]].
: b) Nguyên nhân: số lớp electron [[không đổi|tăng]], điện tích hạt nhân [[tăng|giảm]] nên lực hút của hạt nhân với electron lớp ngoài cùng [[tăng|giảm]].
: c) Trong một nhóm A, theo chiều tăng Z, số lớp electron [[tăng|giảm]] nên bán kính nguyên tử [[tăng dần|giảm dần]].
@ Hoạt động 3. Độ âm điện
{{bang("Nguyên tố|F|O|Cl|N|S|C|H|Al|Na|K;;Độ âm điện|3,98|3,44|3,16|3,04|2,58|2,55|2,20|1,61|0,93|0,82")}}
: a) Độ âm điện đặc trưng cho khả năng [[hút electron|nhường electron|đẩy proton]] của nguyên tử khi tạo liên kết hóa học.
: b) Trong một chu kì, theo chiều tăng Z, độ âm điện [[tăng dần|giảm dần]].
: c) Trong một nhóm A, theo chiều tăng Z, độ âm điện [[giảm dần|tăng dần]].
: d) Nguyên tố có độ âm điện lớn nhất là [[F|O|Cl]].
@ Hoạt động 4. Tính kim loại, tính phi kim
: a) Tính kim loại là khả năng nguyên tử [[nhường|nhận]] electron, tính phi kim là khả năng nguyên tử [[nhận|nhường]] electron.
: b) Trong một chu kì: tính kim loại [[giảm|tăng]], tính phi kim [[tăng|giảm]].
: c) Trong một nhóm A: tính kim loại [[tăng|giảm]], tính phi kim [[giảm|tăng]].
: d) Thả mẩu Na vào nước lạnh phản ứng rất mạnh, còn Mg hầu như không phản ứng, chứng tỏ tính kim loại của Na [[mạnh hơn|yếu hơn]] Mg.
: e) Nhỏ nước chlorine vào dung dịch KI, dung dịch chuyển màu nâu do có iodine sinh ra, chứng tỏ tính phi kim của Cl [[mạnh hơn|yếu hơn]] I.
! mẹo nhớ: bán kính và tính kim loại đi cùng chiều; độ âm điện và tính phi kim đi cùng chiều, ngược với bán kính.
@@ II. Luyện tập
@ Bài 1. So sánh nhanh
: a) Bán kính nguyên tử: Na [[lớn hơn|nhỏ hơn]] Mg; Na [[nhỏ hơn|lớn hơn]] K.
: b) Độ âm điện: O [[lớn hơn|nhỏ hơn]] S; O [[lớn hơn|nhỏ hơn]] N.
: c) Tính kim loại: Mg [[mạnh hơn|yếu hơn]] Al; K [[mạnh hơn|yếu hơn]] Na.
: d) Tính phi kim: Cl [[mạnh hơn|yếu hơn]] Br; F [[mạnh hơn|yếu hơn]] O.
@w Bài 2. Sắp xếp và giải thích
Sắp xếp Na (Z = 11), K (Z = 19), Al (Z = 13) theo chiều tính kim loại giảm dần và giải thích.
> Na và Al cùng chu kì 3, tính kim loại giảm theo chiều tăng Z nên Na mạnh hơn Al.<br>Na và K cùng nhóm IA, tính kim loại tăng theo chiều tăng Z nên K mạnh hơn Na.<br>Thứ tự giảm dần: K, Na, Al.
@@ III. Vận dụng
@w Bài 3. Chọn kim loại cho tế bào quang điện
Cs (Z = 55, nhóm IA, chu kì 6) được dùng làm tế bào quang điện vì rất dễ mất electron khi được chiếu sáng. Dựa vào vị trí trong bảng tuần hoàn, hãy giải thích.
> Cs nằm ở cuối nhóm IA (trừ Fr phóng xạ), có 6 lớp electron nên bán kính rất lớn, electron lớp ngoài cùng ở xa hạt nhân, bị hút yếu. Chỉ cần năng lượng nhỏ của ánh sáng cũng làm electron bật ra.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong một chu kì, theo chiều tăng của điện tích hạt nhân, bán kính nguyên tử
= giảm dần
- tăng dần
- không đổi
- tăng rồi giảm
> Số lớp electron không đổi, lực hút của hạt nhân tăng.
? Trong một nhóm A, theo chiều tăng của điện tích hạt nhân, bán kính nguyên tử
= tăng dần
- giảm dần
- không đổi
- giảm rồi tăng
> Số lớp electron tăng dần.
? Nguyên tố có độ âm điện lớn nhất là
= fluorine
- oxygen
- chlorine
- caesium
> Độ âm điện của F là 3,98.
? Độ âm điện của nguyên tử đặc trưng cho khả năng
= hút electron của nguyên tử khi tạo liên kết
- nhường proton của nguyên tử
- nhường electron tạo thành ion dương
- hút neutron vào hạt nhân
> Độ âm điện càng lớn, khả năng hút electron càng mạnh.
? Tính kim loại là tính chất của nguyên tố mà nguyên tử dễ
= nhường electron
- nhận electron
- nhường proton
- nhận neutron
> Nhường electron tạo thành ion dương.
? Trong chu kì 3, nguyên tố có tính kim loại mạnh nhất là
= Na
- Mg
- Al
- Si
> Na đứng đầu chu kì.
? Trong nhóm VIIA, nguyên tố có tính phi kim mạnh nhất là
= F
- Cl
- Br
- I
> Tính phi kim giảm dần từ trên xuống.
? Nguyên tử nào có bán kính lớn nhất?
= K (Z = 19)
- Na (Z = 11)
- Li (Z = 3)
- H (Z = 1)
> Cùng nhóm IA, K có nhiều lớp electron nhất trong dãy.
? Sự biến đổi tuần hoàn tính chất của các nguyên tố là do sự biến đổi tuần hoàn của
= cấu hình electron lớp ngoài cùng
- nguyên tử khối
- số neutron
- điện tích hạt nhân
> Điện tích hạt nhân tăng liên tục, không tuần hoàn.
? Trong một chu kì, từ trái sang phải, tính phi kim
= tăng dần
- giảm dần
- không đổi
- giảm rồi tăng
> Bán kính giảm, khả năng nhận electron tăng (không xét khí hiếm).
? So sánh độ âm điện của N (Z = 7), O (Z = 8), F (Z = 9):
= N nhỏ nhất, F lớn nhất
- F nhỏ nhất, N lớn nhất
- O lớn nhất, N nhỏ nhất
- ba nguyên tố bằng nhau
> Cùng chu kì 2, độ âm điện tăng dần.
? Trong các kim loại kiềm Li, Na, K, Rb, kim loại phản ứng với nước mãnh liệt nhất là
= Rb
- Li
- Na
- K
> Tính kim loại tăng dần theo chiều tăng Z.
? Nguyên tử các nguyên tố nhóm IA có bán kính lớn nhất trong mỗi chu kì vì
= điện tích hạt nhân nhỏ nhất so với các nguyên tố cùng chu kì
- có nhiều lớp electron nhất
- có nhiều electron lớp ngoài cùng nhất
- có độ âm điện lớn nhất
> Cùng số lớp electron, Z nhỏ nhất nên lực hút electron yếu nhất.
? Dãy nào xếp đúng theo chiều tăng dần tính kim loại?
= Al, Mg, Na
- Na, Mg, Al
- Mg, Al, Na
- Al, Na, Mg
> Trong chu kì 3, tính kim loại giảm từ Na đến Al.
? Nguyên tử sulfur dễ
= nhận thêm 2 electron
- nhường 2 electron
- nhận thêm 1 electron
- nhường 6 electron
> S có 6 electron lớp ngoài cùng.
?ds Xét các nguyên tố chu kì 2 từ Li đến F.
+ Bán kính nguyên tử giảm dần. > Z tăng, số lớp không đổi.
+ Độ âm điện tăng dần. > Từ 0,98 đến 3,98.
- Tính kim loại tăng dần. > Giảm dần.
- Số lớp electron tăng dần. > Đều có 2 lớp.
?ds Xét các nguyên tố Be, Mg, Ca cùng nhóm IIA.
+ Ca có tính kim loại mạnh nhất. > Z lớn nhất trong dãy.
- Be có bán kính nguyên tử lớn nhất. > Be có ít lớp electron nhất nên bán kính nhỏ nhất.
+ Nguyên tử của cả ba đều có 2 electron lớp ngoài cùng. > Cùng nhóm IIA.
- Độ âm điện tăng dần từ Be đến Ca. > Giảm dần.
?tl Giải thích vì sao trong một chu kì, bán kính nguyên tử giảm dần theo chiều tăng điện tích hạt nhân.
> Các nguyên tử trong một chu kì có cùng số lớp electron. Khi điện tích hạt nhân tăng, lực hút giữa hạt nhân và các electron lớp ngoài cùng tăng nên các electron bị kéo lại gần hạt nhân hơn, bán kính giảm.
?tl Viết phương trình hóa học chứng tỏ tính kim loại của Na mạnh hơn Mg (dựa vào phản ứng với nước).
> `2Na + 2H2O -> 2NaOH + H2` xảy ra mãnh liệt ngay ở nhiệt độ thường.<br>Mg phản ứng rất chậm với nước lạnh, phản ứng nhanh hơn khi đun nóng: `Mg + 2H2O ->[t°] Mg(OH)2 + H2`.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho X (Z = 9), Y (Z = 16), T (Z = 17). Thứ tự tính phi kim tăng dần là
= Y, T, X
- X, Y, T
- T, Y, X
- X, T, Y
> S và Cl cùng chu kì 3: S yếu hơn Cl; Cl và F cùng nhóm VIIA: Cl yếu hơn F.
? Thứ tự tăng dần bán kính nguyên tử của Li (Z = 3), O (Z = 8), F (Z = 9), Na (Z = 11) là
= F, O, Li, Na
- F, Na, O, Li
- F, Li, O, Na
- Li, Na, O, F
> Chu kì 2: F nhỏ hơn O nhỏ hơn Li; Na cùng nhóm với Li, lớn hơn Li.
? Cho Mg (Z = 12), Al (Z = 13), K (Z = 19), Ca (Z = 20). Thứ tự tính kim loại tăng dần là
= Al, Mg, Ca, K
- K, Ca, Mg, Al
- Al, Mg, K, Ca
- Mg, Al, Ca, K
> Al yếu hơn Mg (chu kì 3); Mg yếu hơn Ca (nhóm IIA); Ca yếu hơn K (chu kì 4).
? Nguyên tử X có cấu hình 3s², Y có cấu hình 3s²3p⁵. Nhận xét đúng là
= bán kính nguyên tử X lớn hơn Y
- độ âm điện X lớn hơn Y
- tính phi kim X mạnh hơn Y
- X và Y cùng nhóm
> Cùng chu kì 3, X (Mg) đứng trước Y (Cl).
? Hợp kim almelec dùng làm dây dẫn điện, chứa Al (Z = 13), Mg (Z = 12), Si (Z = 14). Thứ tự bán kính nguyên tử tăng dần là
= Si, Al, Mg
- Mg, Al, Si
- Al, Mg, Si
- Si, Mg, Al
> Cùng chu kì 3, bán kính giảm dần theo chiều tăng Z.
? Cho Ca (Z = 20) và Se (Z = 34) cùng thuộc chu kì 4. Nhận xét nào đúng?
= Bán kính nguyên tử Ca lớn hơn Se
- Bán kính nguyên tử Se lớn hơn Ca
- Độ âm điện của Ca lớn hơn Se
- Hai nguyên tử có bán kính bằng nhau
> Trong một chu kì, Z càng lớn bán kính càng nhỏ.
? Thứ tự độ âm điện tăng dần của Ca (Z = 20), Mg (Z = 12), P (Z = 15), S (Z = 16) là
= Ca, Mg, P, S
- Mg, Ca, P, S
- S, P, Mg, Ca
- Ca, P, Mg, S
> Mg, P, S cùng chu kì 3 tăng dần; Ca ở dưới Mg trong nhóm IIA nên nhỏ hơn Mg.
? Dãy gồm Mg, Ca, Sr, Ba cùng nhóm IIA. Kim loại có tính kim loại mạnh nhất trong dãy là
= Ba
- Mg
- Ca
- Sr
> Trong một nhóm A, tính kim loại tăng theo chiều tăng Z.
? Nguyên tố thuộc chu kì 3, nhóm VIIA có độ âm điện
= lớn nhất trong chu kì 3 (không xét khí hiếm)
- nhỏ nhất trong chu kì 3
- lớn nhất trong nhóm VIIA
- nhỏ nhất trong nhóm VIIA
> Trong nhóm VIIA, F có độ âm điện lớn hơn Cl, còn Br, I nhỏ hơn Cl.
? Ba nguyên tố X, Y, T có cấu hình lớp ngoài cùng 2s¹, 3s¹, 4s¹. Nhận xét nào đúng?
= Tính kim loại tăng dần theo thứ tự X, Y, T
- Bán kính nguyên tử giảm dần theo thứ tự X, Y, T
- Độ âm điện tăng dần theo thứ tự X, Y, T
- Cả ba thuộc cùng một chu kì
> Li, Na, K cùng nhóm IA.
? Nguyên tố nào sau đây có độ âm điện nhỏ nhất?
= K
- Na
- Mg
- Cl
> K đứng dưới Na trong nhóm IA; Na nhỏ hơn Mg, Cl.
? Dãy nào gồm các nguyên tố xếp theo chiều tăng dần độ âm điện?
= Si, P, S, Cl
- Cl, S, P, Si
- F, Cl, Br, I
- O, N, C, B
> Cùng chu kì 3, độ âm điện tăng theo chiều tăng Z.
?ds Cho bốn nguyên tố: Na (Z = 11), Al (Z = 13), Cl (Z = 17), K (Z = 19).
+ K có bán kính nguyên tử lớn nhất. > K có 4 lớp electron và đứng đầu chu kì 4.
+ Cl có độ âm điện lớn nhất. > Phi kim mạnh trong dãy.
- Al có tính kim loại mạnh hơn Na. > Cùng chu kì, Na mạnh hơn.
- Khi tạo ion, cả bốn nguyên tử đều nhường electron. > Cl nhận 1 electron.
?ds Cho thí nghiệm: (1) Na vào nước có phenolphthalein; (2) Mg vào nước nóng có phenolphthalein; (3) Al (đánh sạch) vào nước.
+ Ở (1) dung dịch chuyển hồng nhanh, khí thoát ra mạnh. > Tạo NaOH và `H2`.
- Ở (3) phản ứng mãnh liệt nhất. > Al có lớp `Al2O3`, `Al(OH)3` bảo vệ, hầu như không phản ứng với nước.
+ Thí nghiệm cho thấy tính kim loại giảm từ Na đến Al. > Mức độ phản ứng giảm dần.
- Nếu thay Na bằng K thì phản ứng (1) yếu hơn. > K phản ứng mạnh hơn Na.
?so Trong các nguyên tố Li, Be, B, C, N, O, F có bao nhiêu nguyên tố có độ âm điện lớn hơn C? | 3 |
> Cùng chu kì 2, độ âm điện tăng dần nên có 3 nguyên tố: N, O, F.
?so Cho 2,3 g Na vào nước dư thu được bao nhiêu lít khí `H2` ở đkc (làm tròn đến hàng phần trăm)? | 1.24 | L
> n(Na) = 0,1 mol; n(`H2`) = 0,05 mol; V = 0,05 · 24,79 ≈ 1,24 (L).
?so Cho Z của các nguyên tố: 4, 5, 12, 13, 14, 20. Có bao nhiêu nguyên tố có tính kim loại mạnh hơn nguyên tố Z = 12? | 1 |
> Chỉ có 1 nguyên tố: Ca (Z = 20, cùng nhóm IIA, ở dưới Mg). Be, B, Al, Si đều yếu hơn.
?so Cho 7,8 g kim loại kiềm M tác dụng với nước dư thu được 0,1 mol `H2`. Tính nguyên tử khối của M. | 39 |
> n(M) = 2 · 0,1 = 0,2 mol; M = 7,8 : 0,2 = 39 (K).
?tl Không dùng bảng số liệu, hãy so sánh và giải thích bán kính nguyên tử của Mg (Z = 12), Ca (Z = 20), S (Z = 16).
> Mg và S cùng chu kì 3, S có Z lớn hơn nên bán kính S nhỏ hơn Mg.<br>Mg và Ca cùng nhóm IIA, Ca có nhiều lớp electron hơn nên bán kính Ca lớn hơn Mg.<br>Thứ tự tăng dần: S, Mg, Ca.
?tl X ở chu kì 3, nhóm IA; Y ở chu kì 3, nhóm VIIA; T ở chu kì 2, nhóm VIIA. So sánh độ âm điện của X, Y, T.
> X và Y cùng chu kì 3, Y đứng sau nên độ âm điện Y lớn hơn X. Y và T cùng nhóm VIIA, T đứng trên nên độ âm điện T lớn hơn Y. Thứ tự tăng dần: X (Na), Y (Cl), T (F).
# nc | Bài tập vận dụng | Nâng cao | 40
? X, Y, T là ba nguyên tố chu kì 3. Hydroxide của X là base mạnh, Y có 3 electron lớp ngoài cùng, T là phi kim mạnh nhất chu kì. Thứ tự bán kính nguyên tử giảm dần là
= X, Y, T
- T, Y, X
- Y, X, T
- X, T, Y
> X là Na (Z = 11), Y là Al (Z = 13), T là Cl (Z = 17).
? Hòa tan 3,1 g hỗn hợp hai kim loại kiềm ở hai chu kì liên tiếp vào nước dư thu được 1,2395 L khí `H2` (đkc). Hai kim loại là
= Na và K
- Li và Na
- K và Rb
- Rb và Cs
> n(`H2`) = 0,05 mol; n(hỗn hợp) = 0,1 mol; M trung bình = 31: giữa 23 và 39.
? Năng lượng để tách một electron lớp ngoài cùng ra khỏi nguyên tử càng nhỏ thì
= tính kim loại càng mạnh
- tính phi kim càng mạnh
- độ âm điện càng lớn
- bán kính nguyên tử càng nhỏ
> Electron càng dễ tách, nguyên tử càng dễ nhường electron.
?ds Cho bán kính nguyên tử (pm): X 186, Y 231, T 99. Ba nguyên tố là Na, K, Cl.
+ Y là K. > K có bán kính lớn nhất.
+ T là Cl. > Cl nhỏ nhất, đứng cuối chu kì 3.
- X có độ âm điện lớn hơn T. > X là Na, độ âm điện nhỏ hơn Cl.
- X và Y cùng chu kì. > Na chu kì 3, K chu kì 4, cùng nhóm IA.
?so Cho 1,2 g kim loại M nhóm IIA tác dụng hết với dung dịch HCl dư thu được 0,05 mol `H2`. Tính nguyên tử khối của M. | 24 |
> `M + 2HCl -> MCl2 + H2`; n(M) = 0,05 mol; M = 1,2 : 0,05 = 24 (Mg).
?so Cho 8,5 g hỗn hợp Na và K vào nước dư thu được 0,15 mol `H2`. Tính khối lượng Na trong hỗn hợp (gam). | 4.6 | g
> x + y = 0,3; 23x + 39y = 8,5 nên y = (8,5 − 6,9) : 16 = 0,1; x = 0,2; m(Na) = 4,6 (g).
?tl Vì sao trong tự nhiên không gặp các kim loại kiềm ở dạng đơn chất và phải bảo quản Na trong dầu hỏa?
> Kim loại kiềm có 1 electron lớp ngoài cùng, bán kính lớn nhất trong mỗi chu kì nên rất dễ nhường electron, tính kim loại rất mạnh. Chúng phản ứng ngay với oxygen, hơi nước nên chỉ tồn tại ở dạng hợp chất.<br>Ngâm Na trong dầu hỏa để cách li với không khí và hơi nước vì Na không phản ứng với dầu hỏa.
?tl Dự đoán: nguyên tố Fr (Z = 87) và F (Z = 9), nguyên tố nào có tính kim loại mạnh nhất, tính phi kim mạnh nhất trong bảng tuần hoàn? Giải thích bằng quy luật biến đổi.
> Tính kim loại giảm từ trái sang phải và tăng từ trên xuống nên mạnh nhất ở góc dưới bên trái: Fr (Fr phóng xạ, hiếm; trong thực tế thường xét Cs).<br>Tính phi kim tăng từ trái sang phải và giảm từ trên xuống nên mạnh nhất ở góc trên bên phải (trừ khí hiếm): F.
""")
