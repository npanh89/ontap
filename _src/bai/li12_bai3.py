from li12 import bai
B = bai(3, "Nhiệt độ. Thang nhiệt độ – Nhiệt kế", "🌡️", """
🤝 | Cân bằng nhiệt | Nhiệt độ cho biết chiều truyền nhiệt
📏 | Thang Celsius và Kelvin | T(K) = t(°C) + 273
❄️ | Độ không tuyệt đối | 0 K, nhiệt độ thấp nhất
🌡️ | Nhiệt kế | Nguyên lí, phạm vi đo, độ chia nhỏ nhất
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nhiệt độ và chiều truyền nhiệt
: a) Khi hai vật tiếp xúc nhau, nhiệt tự truyền từ vật có nhiệt độ [[cao hơn|thấp hơn]] sang vật có nhiệt độ [[thấp hơn|cao hơn]].
: b) Khi hai vật có nhiệt độ [[bằng nhau|khác nhau]] thì không còn truyền nhiệt, ta nói hai vật ở trạng thái [[cân bằng nhiệt|chuyển thể|nóng chảy]].
: c) Nhiệt độ liên quan đến [[động năng trung bình của chuyển động nhiệt|khối lượng|số lượng]] của các phân tử cấu tạo nên vật.
: d) Thả thìa bạc 20 °C vào cốc nước 80 °C: [[nước|thìa]] truyền nhiệt cho [[thìa|nước]] cho đến khi hai vật có cùng nhiệt độ.
@ Hoạt động 2. Hai thang nhiệt độ
% Celsius | Kelvin
* Mốc là nhiệt độ nước đá đang tan (0) và nước sôi (100) ở 1 atm :: Celsius
* Mốc là độ không tuyệt đối và nhiệt độ điểm ba của nước :: Kelvin
* Có giá trị âm :: Celsius
* Là thang nhiệt độ của hệ SI, không có giá trị âm :: Kelvin
: a) Nước có thể tồn tại đồng thời ba thể rắn, lỏng, hơi ở 273,16 K, tức là [[0,01 °C|100 °C|−273,15 °C]].
: b) Độ không tuyệt đối 0 K ứng với [[−273,15 °C|0 °C|273,15 °C]]. Ở nhiệt độ này, động năng chuyển động nhiệt của các phân tử [[nhỏ nhất|lớn nhất]].
@ Hoạt động 3. Chuyển đổi nhiệt độ
: a) Công thức (làm tròn): T(K) = t(°C) + [[273|100|32]].
: b) 27 °C = [[300|246|327]] K ## 27+273==300
: c) 400 K = [[127|673|100]] °C ## 400-273==127
: d) Nhiệt độ tăng thêm 15 °C tức là tăng thêm [[15 K|288 K|−258 K]], vì một độ chia của hai thang [[bằng nhau|khác nhau]].
@ Hoạt động 4. Nhiệt kế
{{nhiet_ke(40)}}
: a) Nhiệt kế trong hình đang chỉ [[40 °C|45 °C|30 °C]], tức là [[313 K|233 K|340 K]]. ## 40+273==313
: b) Nhiệt kế thủy ngân, nhiệt kế rượu hoạt động dựa vào [[sự nở vì nhiệt của chất lỏng|sự thay đổi điện trở|bức xạ hồng ngoại]].
: c) Nhiệt kế điện trở dựa vào sự phụ thuộc của [[điện trở|khối lượng|thể tích]] vào nhiệt độ. Nhiệt kế hồng ngoại dựa vào [[bức xạ nhiệt của vật|sự nở của kim loại]].
: d) Không dùng nhiệt kế rượu (rượu sôi ở 78 °C) để đo nhiệt độ nước [[đang sôi|đá đang tan]].
! nhiệt kế chỉ nhiệt độ của chính nó; phải chờ nhiệt kế cân bằng nhiệt với vật rồi mới đọc.
@@ II. Vận dụng
@w Hoạt động 5. Chia độ cho nhiệt kế
Cột thủy ngân của một nhiệt kế chưa chia độ dài 4 cm khi nhúng trong nước đá đang tan và 24 cm khi ở trong hơi nước đang sôi (1 atm). Khi nhúng vào cốc nước, cột thủy ngân dài 11 cm. Tính nhiệt độ của nước.
> Từ 0 °C đến 100 °C cột thủy ngân dài thêm 20 cm, vậy mỗi 1 °C ứng với 0,2 cm. Trong cốc nước, cột dài thêm 11 − 4 = 7 cm nên nhiệt độ là 7 : 0,2 = 35 °C.
@w Hoạt động 6. Chọn nhiệt kế
Cần đo: (1) thân nhiệt của em bé đang ngủ, (2) nhiệt độ lò nung khoảng 1000 °C, (3) nhiệt độ ngoài trời ở nơi −50 °C. Nên chọn loại nhiệt kế nào? Vì sao?
> (1) Nhiệt kế hồng ngoại vì đo nhanh, không cần chạm vào da. (2) Nhiệt kế cặp nhiệt điện hoặc nhiệt kế hồng ngoại công nghiệp vì có phạm vi đo cao, không thể dùng nhiệt kế chất lỏng. (3) Nhiệt kế rượu vì rượu đông đặc ở khoảng −114 °C, trong khi thủy ngân đông đặc ở khoảng −39 °C.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Hai vật ở trạng thái cân bằng nhiệt khi chúng có cùng
= nhiệt độ.
- nội năng.
- khối lượng.
- nhiệt lượng.
> Khi cùng nhiệt độ thì không có truyền nhiệt giữa hai vật.
? Nhiệt độ thấp nhất trong thang Kelvin là
= 0 K.
- −273 K.
- 273 K.
- −100 K.
> Đó là độ không tuyệt đối, không có nhiệt độ thấp hơn.
? Hệ thức đổi từ thang Celsius sang thang Kelvin (làm tròn) là
= $T(K)=t(^\circ C)+273$.
- $T(K)=t(^\circ C)-273$.
- $T(K)=273-t(^\circ C)$.
- $T(K)=1,8t(^\circ C)+32$.
> Chính xác hơn là cộng 273,15.
? Nhiệt độ 37 °C ứng với
= 310 K. ## 37+273
- 236 K.
- 300 K.
- 337 K.
> 37 + 273 = 310 K.
? Nhiệt độ 77 K (nitơ lỏng) ứng với
= −196 °C. ## 77-273
- 350 °C.
- −173 °C.
- 196 °C.
> 77 − 273 = −196 °C.
? Trong thang Celsius, ở áp suất 1 atm, nhiệt độ nước đá đang tan và nước đang sôi lần lượt là
= 0 °C và 100 °C.
- 32 °C và 212 °C.
- 0 °C và 273 °C.
- −273 °C và 100 °C.
> Hai mốc của thang Celsius, khoảng giữa chia 100 phần bằng nhau.
? Nhiệt độ của vật tăng thêm 20 °C thì trong thang Kelvin nhiệt độ tăng thêm
= 20 K.
- 293 K.
- 253 K.
- 2 K.
> Độ chia của hai thang bằng nhau: ΔT = Δt.
? Nhiệt kế thủy ngân hoạt động dựa vào
= sự nở vì nhiệt của thủy ngân.
- sự bay hơi của thủy ngân.
- sự thay đổi khối lượng của thủy ngân.
- sự thay đổi màu của thủy ngân.
> Chiều dài cột thủy ngân thay đổi theo nhiệt độ.
? Ở độ không tuyệt đối, theo mô hình động học phân tử thì
= động năng chuyển động nhiệt của các phân tử bằng 0 và thế năng của chúng nhỏ nhất.
- khối lượng các phân tử bằng 0.
- các phân tử biến mất.
- lực tương tác giữa các phân tử bằng 0.
> Đây là trạng thái nội năng nhỏ nhất của vật.
? Đơn vị nhiệt độ trong hệ SI là
= kenvin (K).
- độ Celsius (°C).
- độ Fahrenheit (°F).
- jun (J).
> Kenvin là một trong bảy đơn vị cơ bản của SI.
? Để đo nhiệt độ cơ thể không cần tiếp xúc, người ta dùng
= nhiệt kế hồng ngoại.
- nhiệt kế rượu.
- nhiệt kế thủy ngân.
- nhiệt kế kim loại.
> Nhiệt kế hồng ngoại đo bức xạ nhiệt phát ra từ cơ thể.
? Thả một viên bi sắt 100 °C vào cốc nước 25 °C. Khi cân bằng nhiệt, nhiệt độ của bi
= bằng nhiệt độ của nước và ở giữa 25 °C và 100 °C.
- bằng 25 °C.
- cao hơn nhiệt độ của nước.
- bằng 100 °C.
> Bi tỏa nhiệt nên lạnh đi, nước thu nhiệt nên nóng lên đến khi nhiệt độ bằng nhau.
? Nhiệt kế trong hình chỉ giá trị{{nhiet_ke(70)}}
= 70 °C.
- 75 °C.
- 60 °C.
- 7 °C.
> Mỗi vạch ứng với 10 °C.
? Sắp xếp nào theo thứ tự nhiệt độ tăng dần là đúng?
= 100 K; −100 °C; 200 K; 0 °C.
- −100 °C; 100 K; 200 K; 0 °C.
- −100 °C; 0 °C; 100 K; 200 K.
- 100 K; 200 K; −100 °C; 0 °C.
> −100 °C = 173 K, 0 °C = 273 K. Vậy 100 K, 173 K, 200 K, 273 K.
?ds Xét hai thang nhiệt độ Celsius và Kelvin.
+ Nhiệt độ trong thang Kelvin không có giá trị âm. > 0 K là nhiệt độ thấp nhất.
- Khi nhiệt độ tăng từ 10 °C lên 20 °C thì nhiệt độ tuyệt đối tăng gấp đôi. > Từ 283 K lên 293 K, chỉ tăng khoảng 3,5%.
+ Mỗi độ chia của thang Celsius bằng mỗi độ chia của thang Kelvin. > Độ biến thiên nhiệt độ trong hai thang bằng nhau về số.
- 0 °C là nhiệt độ thấp nhất trong tự nhiên. > Nhiệt độ thấp nhất là −273,15 °C.
?ds Cho hai vật tiếp xúc nhau: A là khối nước lớn 30 °C, B là viên bi nhỏ 90 °C.
+ Nhiệt truyền từ B sang A. > Từ vật nóng hơn sang vật lạnh hơn.
- Vì A có khối lượng lớn hơn nên nhiệt truyền từ A sang B. > Chiều truyền nhiệt do nhiệt độ quyết định.
+ Khi cân bằng nhiệt, A và B có cùng nhiệt độ. > Điều kiện cân bằng nhiệt.
- Khi cân bằng nhiệt, A và B có cùng nội năng. > Nội năng còn phụ thuộc khối lượng và chất.
?ds Xét các loại nhiệt kế.
+ Nhiệt kế rượu đo được nhiệt độ −50 °C. > Rượu đông đặc ở khoảng −114 °C.
- Nhiệt kế thủy ngân đo được nhiệt độ −50 °C. > Thủy ngân đông đặc ở khoảng −39 °C.
+ Nhiệt kế điện tử có thể dùng điện trở thay đổi theo nhiệt độ làm cảm biến. > Cảm biến là điện trở nhiệt.
- Mọi nhiệt kế đều có cùng phạm vi đo. > Phạm vi đo phụ thuộc loại nhiệt kế.
?tl Trình bày các mốc của thang Celsius và thang Kelvin, viết hệ thức liên hệ giữa hai thang.
> Thang Celsius: mốc 0 °C là nhiệt độ nước đá tinh khiết đang tan, mốc 100 °C là nhiệt độ nước tinh khiết đang sôi, đều ở áp suất 1 atm. Thang Kelvin: mốc 0 K là độ không tuyệt đối, mốc thứ hai là nhiệt độ điểm ba của nước 273,16 K. Hệ thức: T(K) = t(°C) + 273,15, thường làm tròn thành T = t + 273.
?tl Vì sao khi đo nhiệt độ của nước trong cốc bằng nhiệt kế thủy ngân phải nhúng bầu nhiệt kế ngập trong nước và chờ một lúc mới đọc?
> Nhiệt kế chỉ nhiệt độ của bầu thủy ngân. Cần nhúng ngập bầu để nó trao đổi nhiệt tốt với nước và chờ đến khi cân bằng nhiệt (cột thủy ngân đứng yên), lúc đó nhiệt độ của nhiệt kế bằng nhiệt độ của nước.
# lt | Luyện tập: đổi thang đo và dùng nhiệt kế | Trung bình | 40
? Một vật được làm lạnh từ 25 °C xuống −5 °C. Trong thang Kelvin, nhiệt độ của vật giảm
= 30 K. ## 25+5
- 303 K.
- 20 K.
- 243 K.
> ΔT = 25 − (−5) = 30 K.
? Nhiệt độ sôi của heli lỏng là 4,2 K, ứng với
= −268,8 °C. ## 4.2-273
- −277,2 °C.
- 268,8 °C.
- 4,2 °C.
> 4,2 − 273 = −268,8 °C.
? Thang Fahrenheit liên hệ với thang Celsius bởi t(°F) = 1,8·t(°C) + 32. Nhiệt độ 35 °C ứng với
= 95 °F. ## 1.8*35+32
- 67 °F.
- 63 °F.
- 308 °F.
> 1,8 · 35 + 32 = 95 °F.
? Biết t(°F) = 1,8·t(°C) + 32. Nhiệt độ cơ thể đo được 100,4 °F ứng với
= 38 °C. ## (100.4-32)/1.8
- 37 °C.
- 39 °C.
- 40 °C.
> (100,4 − 32) : 1,8 = 38 °C, người này bị sốt.
? Nhiệt độ khí trong bình tăng từ 27 °C lên 327 °C. Nhiệt độ tuyệt đối tăng gấp
= 2 lần. ## 600/300
- 12,1 lần.
- 300 lần.
- 1,1 lần.
> 300 K lên 600 K.
? Cột thủy ngân dài 2 cm ở 0 °C và 22 cm ở 100 °C. Khi cột dài 7 cm thì nhiệt độ là
= 25 °C. ## (7-2)/20*100
- 35 °C.
- 5 °C.
- 31,8 °C.
> Mỗi 1 °C ứng với 0,2 cm; (7 − 2) : 0,2 = 25 °C.
? Một nhiệt kế y tế có thang đo từ 35 °C đến 42 °C là vì
= thân nhiệt người chỉ thay đổi trong khoảng này.
- thủy ngân không nở ngoài khoảng này.
- thủy tinh vỡ ở trên 42 °C.
- đây là khoảng nhiệt độ phòng.
> Phạm vi đo hẹp cho phép chia độ nhỏ đến 0,1 °C.
? Dùng nhiệt kế rất lớn để đo nhiệt độ một giọt nước nóng. Số chỉ nhiệt kế sẽ
= thấp hơn nhiều so với nhiệt độ ban đầu của giọt nước.
- đúng bằng nhiệt độ ban đầu của giọt nước.
- cao hơn nhiệt độ ban đầu của giọt nước.
- bằng 0 °C.
> Giọt nước truyền nhiệt cho nhiệt kế và nguội đi đáng kể, nên phép đo làm thay đổi nhiệt độ cần đo.
? Nhiệt độ của ba vật: X ở 300 K, Y ở 30 °C, Z ở 77 °F (25 °C). Cho chúng tiếp xúc từng đôi, nhiệt truyền
= từ Y sang X và từ X sang Z.
- từ X sang Y và từ Y sang Z.
- từ Z sang X và từ X sang Y.
- từ X sang Y và từ X sang Z.
> X: 27 °C, Y: 30 °C, Z: 25 °C nên Y nóng nhất, Z lạnh nhất.
? Khoảng nhiệt độ từ nước đá đang tan đến nước sôi ở 1 atm trong thang Kelvin là
= từ 273 K đến 373 K.
- từ 0 K đến 100 K.
- từ 273 K đến 100 K.
- từ 173 K đến 273 K.
> 0 + 273 và 100 + 273.
? Nhúng nhiệt kế vào nước nóng, mực thủy ngân lúc đầu hơi tụt xuống rồi mới dâng lên vì
= vỏ thủy tinh nóng lên và nở ra trước thủy ngân.
- thủy ngân co lại khi nóng lên.
- thủy ngân bay hơi.
- áp suất nước đẩy thủy ngân xuống.
> Sau đó thủy ngân nóng lên, nở nhiều hơn thủy tinh nên dâng lên.
? Hai phòng có nhiệt độ 15 °C và 30 °C. Nói "phòng thứ hai nóng gấp đôi phòng thứ nhất" là
= không đúng, vì tỉ số nhiệt độ tuyệt đối chỉ khoảng 1,05.
- đúng, vì 30 gấp đôi 15.
- đúng, vì động năng phân tử gấp đôi.
- không đúng, vì tỉ số nhiệt độ tuyệt đối là 15.
> 303 : 288 ≈ 1,05. Giá trị 0 °C chỉ là mốc quy ước.
?ds Một nhiệt kế chưa chia độ có chiều dài cột chất lỏng 3 cm ở 0 °C và 18 cm ở 100 °C. Coi chiều dài thay đổi đều theo nhiệt độ.
+ Cứ tăng 20 °C thì cột chất lỏng dài thêm 3 cm. > 15 cm ứng với 100 °C. ## abs(15*.2-3)<1e-9
+ Khi cột dài 12 cm, nhiệt độ là 60 °C. > (12 − 3) : 0,15. ## abs(9/.15-60)<1e-9
- Ở 40 °C cột chất lỏng dài 6 cm. > 3 + 0,15 · 40 = 9 cm. ## abs(3+.15*40-6)<1e-9
- Nhiệt kế này đo được mọi nhiệt độ. > Bị giới hạn bởi chiều dài ống và nhiệt độ đông đặc, sôi của chất lỏng.
?ds Nhiệt độ ban ngày trên Mặt Trăng có thể tới 127 °C, ban đêm có thể xuống −173 °C.
+ Nhiệt độ ban ngày là 400 K. > 127 + 273 = 400. ## 127+273==400
+ Nhiệt độ ban đêm là 100 K. > −173 + 273 = 100. ## -173+273==100
- Độ chênh lệch nhiệt độ là 573 K. > Chênh lệch là 300 °C, tức 300 K. ## 127+173==573
- Nhiệt kế thủy ngân đo được cả hai nhiệt độ này. > Thủy ngân đông đặc ở khoảng −39 °C.
?ds Một nhiệt kế điện trở có điện trở phụ thuộc nhiệt độ: R = 100 + 0,4·t (R tính bằng Ω, t tính bằng °C).
+ Ở 0 °C điện trở là 100 Ω. > Thay t = 0.
+ Khi R = 130 Ω thì nhiệt độ là 75 °C. > 30 : 0,4. ## abs(30/.4-75)<1e-9
- Khi nhiệt độ tăng thì điện trở giảm. > Hệ số 0,4 dương nên điện trở tăng.
- Ở 50 °C điện trở là 150 Ω. > 100 + 0,4 · 50 = 120 Ω. ## abs(100+.4*50-150)<1e-9
?so Nhiệt độ nóng chảy của vàng là 1064 °C, bằng bao nhiêu kenvin? Lấy T = t + 273. | 1337 | K
> 1064 + 273 = 1337 K.
?so Một phản ứng cần nhiệt độ 650 K, bằng bao nhiêu độ Celsius? Lấy T = t + 273. | 377 | °C
> 650 − 273 = 377 °C.
?so Thang X có 0 °C ứng với 20 °X và 100 °C ứng với 170 °X, chia đều. Nhiệt độ 50 °X bằng bao nhiêu độ C? | 20 | °C
> Mỗi 1 °C ứng với 1,5 °X; (50 − 20) : 1,5 = 20 °C.
?so Ở nhiệt độ bao nhiêu thì số đo theo thang Celsius và theo thang Fahrenheit bằng nhau? Biết t(°F) = 1,8·t(°C) + 32. | -40 | °C
> x = 1,8x + 32, suy ra x = −40.
# vd | Vận dụng, nâng cao | Nâng cao | 30
? Một nhiệt kế sai, chỉ 2 °C trong nước đá đang tan và 102 °C trong hơi nước sôi (1 atm). Khi nó chỉ 27 °C thì nhiệt độ đúng là
= 25 °C. ## 27-2
- 29 °C.
- 27 °C.
- 24,5 °C.
> Khoảng chia vẫn là 100 độ, chỉ lệch thêm 2 °C.
? Một nhiệt kế sai, chỉ 1 °C trong nước đá đang tan và 96 °C trong hơi nước sôi (1 atm), chia độ đều. Khi nó chỉ 39 °C thì nhiệt độ đúng là
= 40 °C. ## 38/95*100
- 38 °C.
- 39 °C.
- 41 °C.
> 95 vạch ứng với 100 °C: (39 − 1) · 100 : 95 = 40 °C.
? Mô hình phòng lạnh bảo quản vắc-xin yêu cầu −70 °C ± 10 °C. Trong thang Kelvin khoảng này là
= từ 193 K đến 213 K.
- từ 203 K đến 223 K.
- từ 333 K đến 353 K.
- từ 183 K đến 203 K.
> −80 + 273 = 193 K; −60 + 273 = 213 K.
? Nhiệt kế chất lỏng có độ nhạy cao (cột chất lỏng dài thêm nhiều khi tăng 1 °C) cần có
= bầu lớn và ống rất nhỏ.
- bầu nhỏ và ống to.
- bầu nhỏ và ống ngắn.
- thành thủy tinh thật dày.
> Bầu lớn thì thể tích tăng thêm nhiều, tiết diện ống nhỏ thì cột chất lỏng dâng cao.
?ds Hai nhiệt kế A và B cùng phạm vi 0 – 100 °C, cùng loại chất lỏng. Nhiệt kế A có chiều dài 1 °C là 1 mm, nhiệt kế B là 2,5 mm.
+ Dùng B đọc chính xác hơn. > Các vạch cách xa nhau, có thể chia nhỏ hơn.
+ Phần thang đo của B dài 25 cm. > 100 · 2,5 mm = 250 mm. ## 100*2.5==250
- A và B chỉ khác nhau về màu chất lỏng. > Chúng khác nhau về thể tích bầu hoặc tiết diện ống.
- Nếu hai nhiệt kế có bầu như nhau thì ống của B to hơn ống của A. > Ống của B phải nhỏ hơn để cột chất lỏng dâng cao hơn.
?ds Một cặp nhiệt điện có suất điện động tỉ lệ với hiệu nhiệt độ hai mối hàn: E = 0,05·(t₁ − t₂), E tính bằng mV. Mối hàn lạnh đặt trong nước đá đang tan.
+ Khi mối hàn nóng ở 200 °C, suất điện động là 10 mV. > 0,05 · 200. ## abs(.05*200-10)<1e-9
+ Khi E = 42 mV, nhiệt độ mối hàn nóng là 840 °C. > 42 : 0,05. ## abs(42/.05-840)<1e-6
- Nếu mối hàn lạnh đặt trong không khí 30 °C mà vẫn tính như ở 0 °C thì kết quả cao hơn thực tế. > Hiệu nhiệt độ nhỏ đi nên E nhỏ, kết quả tính được thấp hơn thực tế 30 °C.
- Cặp nhiệt điện không dùng được ở nhiệt độ trên 100 °C. > Có loại đo được trên 1000 °C.
?so Một điện trở nhiệt có R = 50 Ω ở 0 °C và 71 Ω ở 100 °C, tăng đều theo nhiệt độ. Khi R = 62,6 Ω thì nhiệt độ bằng bao nhiêu độ C? | 60 | °C
> Mỗi 1 °C tăng 0,21 Ω; (62,6 − 50) : 0,21 = 60 °C.
?so Cứ lên cao 1 km thì nhiệt độ không khí giảm trung bình 6,5 °C. Nếu mặt đất là 28 °C thì ở độ cao 10 km nhiệt độ bằng bao nhiêu kenvin? | 236 | K
> 28 − 65 = −37 °C; −37 + 273 = 236 K.
?so Trong một thí nghiệm, nhiệt độ của chất siêu dẫn tăng từ 4 K đến 92 K. Nhiệt độ tăng thêm bao nhiêu độ Celsius? | 88 | °C
> ΔT = 92 − 4 = 88 K, bằng 88 °C.
?tl Một nhiệt kế thủy ngân có bầu chứa 0,2 cm³ thủy ngân, ống có tiết diện 0,01 mm². Hệ số nở biểu kiến của thủy ngân trong thủy tinh là 1,6·10⁻⁴ K⁻¹. Tính độ dài một độ chia 1 °C.
> Thể tích dâng thêm khi tăng 1 °C: ΔV = 0,2 · 1,6·10⁻⁴ = 3,2·10⁻⁵ cm³ = 0,032 mm³. Độ dài: ΔV : S = 0,032 : 0,01 = 3,2 mm.
?tl Nêu các bước chia độ cho một nhiệt kế chất lỏng theo thang Celsius với dụng cụ là nước đá, nước sôi và thước. Nêu một nguyên nhân gây sai số.
> (1) Nhúng bầu nhiệt kế vào nước đá đang tan, chờ ổn định, đánh dấu 0. (2) Đặt bầu nhiệt kế trong hơi nước đang sôi ở 1 atm, chờ ổn định, đánh dấu 100. (3) Đo khoảng cách hai vạch, chia thành 100 phần bằng nhau. Sai số: áp suất khí quyển khác 1 atm làm nhiệt độ sôi khác 100 °C, ống không đều, nước không tinh khiết, đọc vạch lệch.
""")
