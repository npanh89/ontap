from li12 import bai
B = bai(16, "Từ thông. Hiện tượng cảm ứng điện từ", "⚡", """
📐 | Từ thông | Φ = B·S·cos α, đơn vị vêbe (Wb)
⚡ | Cảm ứng điện từ | Từ thông qua mạch kín biến thiên thì có dòng điện
🔄 | Định luật Lenz | Dòng điện cảm ứng chống lại sự biến thiên từ thông
🧮 | Định luật Faraday | e = −N·ΔΦ/Δt
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Từ thông
{{khung_day(50)}}
: a) Từ thông qua diện tích S đặt trong từ trường đều: Φ = [[B·S·cos α|B·S·sin α|B·S/cos α]], với α là góc giữa vectơ cảm ứng từ và [[vectơ pháp tuyến của mặt S|mặt phẳng S|cạnh của khung]].
: b) Đơn vị của từ thông là [[vêbe (Wb)|tesla (T)|vôn (V)]], 1 Wb = [[1 T·m²|1 T/m²|1 T·m]].
: c) Khi mặt khung vuông góc với đường sức từ thì α = [[0° (hoặc 180°)|90°]] và độ lớn từ thông [[lớn nhất|bằng 0]].
: d) Khi mặt khung song song với đường sức từ thì từ thông [[bằng 0|lớn nhất]].
: e) Khung có N vòng thì từ thông qua khung là [[N·B·S·cos α|B·S·cos α/N]].
@ Hoạt động 2. Hiện tượng cảm ứng điện từ
{{vong_nc(">")}}
: a) Đưa nam châm lại gần vòng dây kín, từ thông qua vòng dây [[tăng|giảm|không đổi]], trong vòng dây [[xuất hiện dòng điện|không có dòng điện]].
: b) Giữ nam châm đứng yên so với vòng dây thì trong vòng dây [[không có dòng điện|có dòng điện không đổi]].
: c) Dòng điện xuất hiện trong mạch kín khi [[từ thông qua mạch biến thiên|từ thông qua mạch lớn|mạch đặt trong từ trường]] gọi là dòng điện [[cảm ứng|không đổi|sơ cấp]].
@ Hoạt động 3. Định luật Lenz
: a) Dòng điện cảm ứng có chiều sao cho từ trường của nó [[chống lại sự biến thiên của từ thông ban đầu|cùng chiều từ trường ban đầu|luôn ngược chiều từ trường ban đầu]].
: b) Khi từ thông qua mạch tăng, từ trường cảm ứng [[ngược chiều|cùng chiều]] với từ trường ban đầu.
: c) Khi từ thông qua mạch giảm, từ trường cảm ứng [[cùng chiều|ngược chiều]] với từ trường ban đầu.
: d) Nam châm lại gần vòng dây thì vòng dây [[đẩy|hút]] nam châm, nam châm ra xa thì vòng dây [[hút|đẩy]] nam châm.
@ Hoạt động 4. Định luật Faraday
: a) Độ lớn suất điện động cảm ứng tỉ lệ với [[tốc độ biến thiên từ thông|độ lớn từ thông|thời gian biến thiên]].
: b) Với cuộn dây N vòng: [[e = −N·ΔΦ/Δt|e = −N·Δt/ΔΦ|e = N·ΔΦ·Δt]]. Dấu trừ thể hiện định luật [[Lenz|Ohm|Joule]].
: c) Từ thông qua một vòng dây giảm đều từ 0,06 Wb về 0 trong 0,2 s thì |e| = [[0,3 V|0,012 V|3,3 V]]. ## abs(.06/.2-.3)<1e-9
: d) Đoạn dây dài L chuyển động vuông góc với chính nó và với từ trường B, tốc độ v, có suất điện động cảm ứng |e| = [[B·L·v|B·L/v|B·v/L]].
! từ thông biến thiên càng nhanh thì suất điện động cảm ứng càng lớn.
@@ II. Vận dụng
@w Hoạt động 5. Xác định chiều dòng điện cảm ứng
Một vòng dây kín đặt trong mặt giấy, từ trường đều hướng vào trong mặt giấy và đang tăng. Xác định chiều dòng điện cảm ứng trong vòng dây.
> Từ thông hướng vào trong đang tăng, nên từ trường cảm ứng phải ngược lại, hướng ra ngoài mặt giấy. Theo quy tắc nắm tay phải, dòng điện cảm ứng chạy ngược chiều kim đồng hồ.
@w Hoạt động 6. Nam châm rơi trong ống đồng
Thả một nam châm nhỏ rơi dọc theo một ống đồng thẳng đứng thì nam châm rơi chậm hơn nhiều so với khi rơi trong ống nhựa. Giải thích.
> Khi nam châm rơi, từ thông qua từng phần của ống đồng biến thiên nên trong thành ống có dòng điện cảm ứng. Theo định luật Lenz, dòng điện này gây ra lực từ cản lại chuyển động của nam châm, nên nam châm rơi chậm. Ống nhựa không dẫn điện nên không có dòng điện cảm ứng và không có lực cản này.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Từ thông qua diện tích S đặt trong từ trường đều B, với α là góc giữa $\vec B$ và pháp tuyến của S, là
= $\Phi=BS\cos\alpha$.
- $\Phi=BS\sin\alpha$.
- $\Phi=\dfrac{B}{S}\cos\alpha$.
- $\Phi=BS\tan\alpha$.
> Đây là định nghĩa từ thông.
? Đơn vị của từ thông là
= vêbe (Wb).
- tesla (T).
- ampe (A).
- henry (H).
> 1 Wb = 1 T·m².
? Từ thông qua khung dây phẳng có độ lớn lớn nhất khi mặt phẳng khung
= vuông góc với đường sức từ.
- song song với đường sức từ.
- hợp với đường sức từ góc 45°.
- hợp với đường sức từ góc 30°.
> Khi đó pháp tuyến song song với $\vec B$, |cos α| = 1.
? Hiện tượng cảm ứng điện từ là hiện tượng
= xuất hiện suất điện động cảm ứng trong mạch kín khi từ thông qua mạch biến thiên.
- xuất hiện từ trường quanh dòng điện.
- nam châm hút các vật bằng sắt.
- dây dẫn nóng lên khi có dòng điện.
> Điều kiện cần là từ thông qua mạch biến thiên.
? Dòng điện cảm ứng xuất hiện trong vòng dây dẫn kín khi
= từ thông qua vòng dây biến thiên.
- vòng dây đặt trong từ trường mạnh, đứng yên.
- vòng dây chuyển động tịnh tiến trong từ trường đều.
- nam châm đặt đứng yên rất gần vòng dây.
> Trong từ trường đều, vòng dây tịnh tiến thì từ thông không đổi nên không có dòng điện cảm ứng.
? Định luật Lenz cho phép xác định
= chiều của dòng điện cảm ứng.
- độ lớn của suất điện động cảm ứng.
- cường độ dòng điện cảm ứng.
- điện trở của mạch.
> Độ lớn suất điện động cảm ứng được xác định theo định luật Faraday.
? Theo định luật Lenz, dòng điện cảm ứng có chiều sao cho từ trường của nó
= chống lại sự biến thiên của từ thông ban đầu qua mạch.
- luôn cùng chiều với từ trường ban đầu.
- luôn ngược chiều với từ trường ban đầu.
- làm từ thông qua mạch biến thiên nhanh hơn.
> Khi từ thông giảm, từ trường cảm ứng lại cùng chiều với từ trường ban đầu.
? Độ lớn suất điện động cảm ứng trong mạch kín tỉ lệ với
= tốc độ biến thiên của từ thông qua mạch.
- độ lớn của từ thông qua mạch.
- diện tích của mạch.
- điện trở của mạch.
> Định luật Faraday: $|e|=N\left|\dfrac{\Delta\Phi}{\Delta t}\right|$.
? Biểu thức của suất điện động cảm ứng trong cuộn dây có N vòng là
= $e=-N\dfrac{\Delta\Phi}{\Delta t}$.
- $e=-N\Delta\Phi\cdot\Delta t$.
- $e=-\dfrac{\Delta t}{N\Delta\Phi}$.
- $e=-\dfrac{1}{N}\dfrac{\Delta\Phi}{\Delta t}$.
> Mỗi vòng dây có suất điện động $-\dfrac{\Delta\Phi}{\Delta t}$, N vòng nối tiếp thì cộng lại.
? Một khung dây diện tích 200 cm² đặt vuông góc với từ trường đều B = 0,5 T. Từ thông qua khung có độ lớn là
= 0,01 Wb. ## .5*.02
- 100 Wb.
- 0,1 Wb.
- 0,001 Wb.
> S = 0,02 m²; Φ = 0,5 · 0,02 = 0,01 Wb.
? Từ thông qua một vòng dây tăng đều từ 0,02 Wb đến 0,08 Wb trong 0,3 s. Độ lớn suất điện động cảm ứng là
= 0,2 V. ## (.08-.02)/.3
- 0,27 V.
- 0,018 V.
- 2 V.
> |e| = 0,06 : 0,3 = 0,2 V.
? Cách nào sau đây KHÔNG làm từ thông qua một khung dây phẳng đặt trong từ trường đều thay đổi?
= Tịnh tiến khung trong từ trường đều.
- Thay đổi độ lớn cảm ứng từ.
- Bóp méo để thay đổi diện tích khung.
- Quay khung quanh một trục vuông góc với đường sức từ.
> Khi tịnh tiến, B, S và α đều không đổi.
? Trong hiện tượng cảm ứng điện từ khi đưa nam châm lại gần ống dây, năng lượng được biến đổi từ
= cơ năng thành điện năng.
- điện năng thành cơ năng.
- hóa năng thành điện năng.
- nhiệt năng thành điện năng.
> Ta phải tốn công thắng lực cản giữa nam châm và ống dây, công đó chuyển thành điện năng.
? Nhà bác học phát hiện ra hiện tượng cảm ứng điện từ là
= Faraday.
- Oersted.
- Coulomb.
- Newton.
> Michael Faraday công bố hiện tượng này năm 1831. Oersted phát hiện tác dụng từ của dòng điện.
?ds Một khung dây phẳng đặt trong từ trường đều.
+ Từ thông qua khung bằng 0 khi mặt phẳng khung song song với đường sức từ. > Khi đó α = 90°.
+ Từ thông có thể có giá trị âm. > Khi góc α tù thì cos α nhỏ hơn 0.
- Từ thông là đại lượng vectơ. > Từ thông là đại lượng vô hướng (có dấu).
- Tăng diện tích khung 2 lần thì từ thông tăng 4 lần. > Từ thông tỉ lệ thuận với S nên tăng 2 lần.
?ds Đưa một thanh nam châm lại gần rồi ra xa một cuộn dây nối với điện kế.
+ Khi nam châm chuyển động lại gần, kim điện kế lệch. > Từ thông qua cuộn dây biến thiên.
+ Khi nam châm ra xa, kim điện kế lệch theo chiều ngược lại. > Từ thông giảm nên dòng điện cảm ứng đổi chiều.
- Nam châm nằm yên trong lòng cuộn dây thì kim điện kế lệch nhiều nhất. > Từ thông không đổi nên không có dòng điện cảm ứng.
- Nam châm chuyển động càng chậm thì kim điện kế lệch càng nhiều. > Chuyển động càng nhanh thì từ thông biến thiên càng nhanh, kim lệch càng nhiều.
?ds Một cuộn dây 100 vòng, từ thông qua mỗi vòng giảm đều từ 0,005 Wb về 0 trong 0,1 s. Điện trở của cuộn dây (nối kín) là 2 Ω.
+ Độ lớn suất điện động cảm ứng là 5 V. > 100 · 0,005 : 0,1. ## abs(100*.005/.1-5)<1e-9
+ Cường độ dòng điện cảm ứng là 2,5 A. > 5 : 2. ## 5/2==2.5
- Từ trường của dòng điện cảm ứng ngược chiều từ trường ban đầu. > Từ thông giảm nên từ trường cảm ứng cùng chiều từ trường ban đầu.
- Nếu từ thông giảm trong 0,2 s thì suất điện động là 10 V. > Thời gian tăng gấp đôi nên suất điện động còn 2,5 V. ## abs(100*.005/.2-10)<1e-9
?tl Phát biểu định luật Lenz và định luật Faraday về cảm ứng điện từ.
> Định luật Lenz: dòng điện cảm ứng xuất hiện trong mạch kín có chiều sao cho từ trường do nó sinh ra chống lại sự biến thiên của từ thông ban đầu qua mạch. Định luật Faraday: độ lớn của suất điện động cảm ứng trong mạch kín tỉ lệ với tốc độ biến thiên từ thông qua mạch, $e=-N\dfrac{\Delta\Phi}{\Delta t}$.
?tl Nêu ba cách làm thay đổi từ thông qua một khung dây kín.
> Từ $\Phi=BS\cos\alpha$ có ba cách: (1) thay đổi B, ví dụ đưa nam châm lại gần hoặc ra xa, thay đổi dòng điện trong nam châm điện; (2) thay đổi S, ví dụ kéo giãn, bóp méo khung, cho thanh trượt trên hai ray; (3) thay đổi α, ví dụ quay khung trong từ trường.
# lt | Luyện tập: từ thông và suất điện động cảm ứng | Trung bình | 40
? Một khung dây hình vuông cạnh 10 cm đặt trong từ trường đều 0,2 T. Pháp tuyến của khung hợp với $\vec B$ góc 60°. Từ thông qua khung là
= 10⁻³ Wb. ## .2*.01*cos(60)
- 1,73·10⁻³ Wb.
- 2·10⁻³ Wb.
- 10⁻² Wb.
> Φ = 0,2 · 0,01 · cos 60° = 10⁻³ Wb.
? Mặt phẳng khung dây hợp với đường sức từ góc 30°. Góc α trong công thức từ thông bằng
= 60° (hoặc 120°).
- 30°.
- 90°.
- 0°.
> α là góc giữa $\vec B$ và pháp tuyến, nên α = 90° − 30° = 60° (nếu chọn pháp tuyến ngược lại thì α = 120°).
? Một cực Bắc nam châm tiến lại gần vòng dây như hình. Nhìn từ phía nam châm, dòng điện cảm ứng trong vòng dây có chiều{{vong_nc(">", "N")}}
= ngược chiều kim đồng hồ.
- cùng chiều kim đồng hồ.
- lúc đầu cùng chiều, sau ngược chiều kim đồng hồ.
- không có dòng điện cảm ứng.
> Mặt vòng dây phía nam châm phải là cực Bắc để đẩy cực Bắc đang lại gần. Nhìn vào mặt Bắc của vòng dây, dòng điện chạy ngược chiều kim đồng hồ.
? Nam châm chuyển động ra xa vòng dây kín như hình. Lực từ giữa vòng dây và nam châm{{vong_nc("<", "N")}}
= là lực hút.
- là lực đẩy.
- bằng không.
- có phương vuông góc với trục vòng dây.
> Dòng điện cảm ứng chống lại sự ra xa nên vòng dây hút nam châm.
? Trên hình, thanh MN trượt sang phải trên hai ray, từ trường hướng vào trong mặt giấy. Dòng điện cảm ứng trong thanh có chiều{{thanh_ray("phai", "vao")}}
= từ N đến M.
- từ M đến N.
- lúc đầu từ M đến N, sau đó ngược lại.
- không có dòng điện.
> Diện tích mạch tăng nên từ thông hướng vào tăng, từ trường cảm ứng hướng ra, dòng điện trong mạch ngược chiều kim đồng hồ: qua thanh MN theo chiều từ dưới lên, tức từ N đến M.
? Thanh dẫn dài 50 cm chuyển động với tốc độ 4 m/s, vuông góc với từ trường đều 0,1 T và vuông góc với chính thanh. Độ lớn suất điện động cảm ứng trong thanh là
= 0,2 V. ## .1*.5*4
- 2 V.
- 0,02 V.
- 0,8 V.
> |e| = BLv = 0,1 · 0,5 · 4 = 0,2 V.
? Đồ thị từ thông qua một vòng dây theo thời gian như hình. Suất điện động cảm ứng có độ lớn lớn nhất trong khoảng thời gian{{do_thi2([(XA, "", [(0, 0), (2, 4), (4, 4), (5, 0), (8, 0)])], "t (s)", "Φ (mWb)", (0, 8, 1), (0, 5, 1))}}
= từ 4 s đến 5 s.
- từ 0 đến 2 s.
- từ 2 s đến 4 s.
- từ 5 s đến 8 s.
> Độ dốc lớn nhất: từ 4 s đến 5 s từ thông giảm 4 mWb trong 1 s, |e| = 4 mV, còn từ 0 đến 2 s chỉ là 2 mV.
? Từ thông qua một vòng dây tăng đều từ 0 đến 4 mWb trong 2 s. Độ lớn suất điện động cảm ứng trong vòng dây là
= 2 mV. ## 4/2
- 4 mV.
- 8 mV.
- 0,5 mV.
> |e| = 4 mWb : 2 s = 2 mV.
? Khung dây 50 vòng, diện tích mỗi vòng 20 cm², đặt vuông góc với từ trường. Cảm ứng từ tăng đều từ 0 đến 0,6 T trong 0,05 s. Độ lớn suất điện động cảm ứng là
= 1,2 V. ## 50*20e-4*.6/.05
- 0,024 V.
- 12 V.
- 0,6 V.
> |e| = 50 · 20·10⁻⁴ · 0,6 : 0,05 = 1,2 V.
? Trong từ trường đều, khung dây phẳng quay đều quanh một trục nằm trong mặt phẳng khung và song song với đường sức từ. Trong khung
= không có suất điện động cảm ứng.
- có suất điện động xoay chiều.
- có suất điện động không đổi.
- có dòng điện tăng dần.
> Góc giữa pháp tuyến và $\vec B$ luôn bằng 90° (trục quay nằm trong mặt khung), từ thông luôn bằng 0 nên không biến thiên.
? Cho một vòng dây rơi thẳng đứng qua vùng từ trường đều nằm ngang có ranh giới rõ rệt, mặt phẳng vòng dây vuông góc với đường sức. Dòng điện cảm ứng xuất hiện khi vòng dây
= đang đi vào hoặc đang đi ra khỏi vùng từ trường.
- nằm hoàn toàn trong vùng từ trường.
- chưa chạm vùng từ trường.
- đã ra hẳn khỏi vùng từ trường.
> Chỉ khi đi vào hoặc đi ra, phần diện tích nằm trong từ trường mới thay đổi nên từ thông biến thiên.
? Đại lượng 1 Wb/s tương đương với
= 1 V.
- 1 A.
- 1 T.
- 1 Ω.
> |e| = ΔΦ/Δt nên Wb/s là đơn vị của suất điện động, tức vôn.
?ds Khung dây kín hình vuông cạnh 20 cm, điện trở 0,5 Ω đặt vuông góc với từ trường đều 0,3 T. Cảm ứng từ giảm đều về 0 trong 0,4 s.
+ Từ thông ban đầu qua khung là 0,012 Wb. > 0,3 · 0,04. ## abs(.3*.04-.012)<1e-9
+ Độ lớn suất điện động cảm ứng là 0,03 V. > 0,012 : 0,4. ## abs(.012/.4-.03)<1e-9
- Cường độ dòng điện cảm ứng là 0,015 A. > 0,03 : 0,5 = 0,06 A. ## abs(.03/.5-.015)<1e-9
+ Từ trường cảm ứng cùng chiều với từ trường ban đầu. > Từ thông giảm nên từ trường cảm ứng cùng chiều để chống lại sự giảm.
?ds Thanh MN dài 25 cm trượt đều với tốc độ 2 m/s trên hai ray nối với điện trở R = 0,5 Ω, từ trường đều 0,4 T vuông góc với mặt phẳng hai ray. Bỏ qua điện trở của thanh và ray.
+ Suất điện động cảm ứng có độ lớn 0,2 V. > 0,4 · 0,25 · 2. ## abs(.4*.25*2-.2)<1e-9
+ Dòng điện cảm ứng có cường độ 0,4 A. > 0,2 : 0,5. ## abs(.2/.5-.4)<1e-9
+ Lực từ tác dụng lên thanh ngược chiều chuyển động. > Theo định luật Lenz, lực từ cản trở chuyển động.
- Muốn thanh chuyển động đều thì không cần lực kéo. > Cần lực kéo cân bằng với lực từ F = BIL = 0,04 N.
?ds Hai vòng dây A (bằng đồng, kín) và B (bằng đồng, bị hở một khe nhỏ) treo bằng sợi chỉ. Đưa nam châm lại gần từng vòng.
+ Vòng A bị đẩy ra xa nam châm. > Vòng kín có dòng điện cảm ứng chống lại sự lại gần.
+ Trong vòng B có suất điện động cảm ứng nhưng không có dòng điện cảm ứng. > Mạch hở nên không có dòng điện.
- Vòng B bị đẩy mạnh hơn vòng A. > Vòng B không có dòng điện cảm ứng nên hầu như không bị đẩy.
- Nếu vòng A làm bằng nhựa thì cũng bị đẩy như cũ. > Nhựa cách điện nên không có dòng điện cảm ứng.
?so Từ thông qua khung dây diện tích 50 cm², đặt trong từ trường đều 0,8 T, pháp tuyến khung hợp với $\vec B$ góc 60°, bằng bao nhiêu mWb? | round(.8*50e-4*.5*1000,6) | mWb
> Φ = 0,8 · 50·10⁻⁴ · cos 60° = 2·10⁻³ Wb = 2 mWb.
?so Một cuộn dây 200 vòng, từ thông qua mỗi vòng biến thiên đều 3 mWb trong 0,15 s. Độ lớn suất điện động cảm ứng bằng bao nhiêu vôn? | round(200*.003/.15,6) | V
> |e| = 200 · 0,003 : 0,15 = 4 V.
?so Một khung dây tròn bán kính 10 cm, 20 vòng, đặt vuông góc với từ trường đều. Cảm ứng từ giảm đều 0,5 T trong 0,1 s. Độ lớn suất điện động cảm ứng bằng bao nhiêu vôn (làm tròn đến hàng phần mười, lấy π = 3,14)? | round(20*3.14*.01*.5/.1,1) | V
> S = 3,14 · 0,1² = 0,0314 m²; |e| = 20 · 0,0314 · 0,5 : 0,1 = 3,14 ≈ 3,1 V.
?so Máy bay có sải cánh 60 m bay ngang với tốc độ 250 m/s. Thành phần thẳng đứng của cảm ứng từ Trái Đất là 4·10⁻⁵ T. Độ lớn suất điện động cảm ứng giữa hai đầu cánh bằng bao nhiêu vôn? | round(4e-5*60*250,6) | V
> |e| = BLv = 4·10⁻⁵ · 60 · 250 = 0,6 V.
# vd | Vận dụng, nâng cao | Nâng cao | 35
? Một vòng dây kín rơi từ trên xuống, hướng về phía một nam châm thẳng đứng. So với rơi tự do, gia tốc của vòng dây khi lại gần nam châm
= nhỏ hơn g.
- lớn hơn g.
- bằng g.
- bằng 0.
> Dòng điện cảm ứng gây lực từ chống lại sự lại gần, tức là hướng lên, nên gia tốc nhỏ hơn g.
? Khi quay khung dây kín trong từ trường đều từ vị trí mặt khung vuông góc với $\vec B$ góc 90°, trong thời gian Δt, suất điện động cảm ứng trung bình có độ lớn (1 vòng, diện tích S) là
= $\dfrac{BS}{\Delta t}$.
- 0.
- $\dfrac{2BS}{\Delta t}$.
- $BS\Delta t$.
> Từ thông thay đổi từ BS về 0 nên |ΔΦ| = BS.
? Khung dây 1 vòng, diện tích S đặt vuông góc với từ trường đều B. Lật khung 180° trong thời gian Δt thì độ lớn suất điện động cảm ứng trung bình là
= $\dfrac{2BS}{\Delta t}$.
- $\dfrac{BS}{\Delta t}$.
- 0.
- $\dfrac{BS}{2\Delta t}$.
> Từ thông thay đổi từ BS thành −BS nên |ΔΦ| = 2BS.
? Điện lượng chạy qua tiết diện dây của khung kín (N vòng, điện trở R) khi từ thông qua mỗi vòng thay đổi ΔΦ
= bằng $\dfrac{N|\Delta\Phi|}{R}$, không phụ thuộc thời gian biến thiên.
- càng lớn khi từ thông biến thiên càng nhanh.
- bằng $N|\Delta\Phi|R$.
- bằng $\dfrac{N|\Delta\Phi|}{R\Delta t}$.
> $q=I\Delta t=\dfrac{|e|}{R}\Delta t=\dfrac{N|\Delta\Phi|}{R}$.
?ds Khung dây 100 vòng, diện tích 40 cm², điện trở 4 Ω, nối kín, đặt vuông góc với từ trường đều. Cảm ứng từ thay đổi theo thời gian như đồ thị.{{do_thi2([(XA, "B", [(0, 0), (0.1, 0.4), (0.3, 0.4), (0.5, 0)])], "t (s)", "B (T)", (0, 0.5, 0.1), (0, 0.5, 0.1))}}
+ Từ 0 đến 0,1 s, độ lớn suất điện động cảm ứng là 1,6 V. > 100 · 40·10⁻⁴ · 0,4 : 0,1. ## abs(100*40e-4*.4/.1-1.6)<1e-9
- Từ 0,1 s đến 0,3 s, dòng điện trong khung có cường độ 0,4 A. > B không đổi nên không có dòng điện cảm ứng.
+ Từ 0,3 s đến 0,5 s, cường độ dòng điện cảm ứng là 0,2 A. > |e| = 100 · 40·10⁻⁴ · 0,4 : 0,2 = 0,8 V; 0,8 : 4 = 0,2 A. ## abs(100*40e-4*.4/.2/4-.2)<1e-9
- Dòng điện cảm ứng trong giai đoạn đầu và giai đoạn cuối cùng chiều nhau. > Giai đoạn đầu từ thông tăng, giai đoạn cuối từ thông giảm nên hai dòng điện ngược chiều.
?ds Vòng nhôm kín được lồng vào một lõi sắt thẳng đứng của nam châm điện. Khi vừa đóng khóa K nối nam châm điện với nguồn một chiều, vòng nhôm nảy lên.
+ Khi đóng K, từ thông qua vòng nhôm tăng. > Dòng điện trong nam châm điện tăng từ 0.
+ Dòng điện cảm ứng trong vòng nhôm ngược chiều với dòng điện trong cuộn dây nam châm điện. > Để từ trường của nó chống lại sự tăng từ thông.
- Khi dòng điện trong nam châm điện đã ổn định, vòng nhôm vẫn bị đẩy lên. > Từ thông không đổi nên không còn dòng điện cảm ứng.
- Nếu vòng nhôm bị cắt hở thì nó nảy lên cao hơn. > Vòng hở không có dòng điện cảm ứng nên không nảy lên.
?so Khung dây 250 vòng, diện tích 30 cm², đặt vuông góc với từ trường đều 0,2 T. Quay khung 90° trong 0,05 s để mặt khung song song với đường sức. Độ lớn suất điện động cảm ứng trung bình bằng bao nhiêu vôn? | round(250*.2*30e-4/.05,6) | V
> |e| = 250 · 0,2 · 30·10⁻⁴ : 0,05 = 3 V.
?so Thanh dẫn dài 40 cm trượt trên hai ray song song nối với điện trở 2 Ω, trong từ trường đều 0,5 T vuông góc với mặt phẳng ray. Để dòng điện cảm ứng là 0,3 A, tốc độ của thanh phải bằng bao nhiêu m/s? | round(.3*2/(.5*.4),6) | m/s
> e = IR = 0,6 V; v = e : (BL) = 0,6 : (0,5 · 0,4) = 3 m/s.
?so Thanh dẫn dài 40 cm trượt đều trên hai ray, vuông góc với từ trường đều 0,5 T, dòng điện cảm ứng qua thanh là 0,3 A. Bỏ qua ma sát, lực kéo thanh bằng bao nhiêu niutơn? | round(.5*.3*.4,6) | N
> Lực kéo cân bằng lực từ: F = BIL = 0,5 · 0,3 · 0,4 = 0,06 N.
?so Cuộn dây 100 vòng, điện trở 5 Ω, nối kín. Từ thông qua mỗi vòng giảm 2 mWb. Điện lượng chuyển qua tiết diện dây bằng bao nhiêu mC? | round(100*.002/5*1000,6) | mC
> q = NΔΦ/R = 100 · 0,002 : 5 = 0,04 C = 40 mC.
?tl Khung dây kín 50 vòng, diện tích 100 cm², điện trở 2 Ω đặt vuông góc với từ trường đều 0,6 T. Cho cảm ứng từ giảm đều về 0,2 T trong 0,1 s. Tính độ lớn suất điện động cảm ứng, cường độ dòng điện và nhiệt lượng tỏa ra trong khung.
> |ΔΦ| (1 vòng) = (0,6 − 0,2) · 0,01 = 0,004 Wb. |e| = 50 · 0,004 : 0,1 = 2 V. I = 2 : 2 = 1 A. Q = I²Rt = 1² · 2 · 0,1 = 0,2 J.
?tl Dùng định luật bảo toàn năng lượng, giải thích vì sao dòng điện cảm ứng phải có chiều như định luật Lenz nêu.
> Khi đưa nam châm lại gần vòng dây kín, nếu dòng điện cảm ứng có chiều làm vòng dây hút nam châm thì nam châm tự tăng tốc, đồng thời mạch lại sinh ra điện năng. Như vậy cả động năng và điện năng đều tăng mà không tốn công, trái với định luật bảo toàn năng lượng. Vì vậy vòng dây phải đẩy nam châm: ta phải tốn công thắng lực đẩy đó, và công này chuyển hóa thành điện năng trong mạch.
""")
