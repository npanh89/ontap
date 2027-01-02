from t8 import doc
KEY, PHIEU, BAI_TAP = doc(25, r"""
== I. Hình thành kiến thức
# c pt Hoạt động 1. Phương trình một ẩn
Xét phương trình $2x+5=3(x-1)+2$.
| a) Ẩn của phương trình là [[x|2x|5]]. Vế trái là [[2x + 5|3(x − 1) + 2|x]].
| b) Khi $x=6$: vế trái bằng [[17|16|12]], vế phải bằng [[17|15|20]].
| c) Hai vế nhận cùng một giá trị nên $x=6$ [[là nghiệm|không là nghiệm]] của phương trình.
| d) Khi $x=2$: vế trái bằng 9, vế phải bằng 5 nên $x=2$ [[không là nghiệm|là nghiệm]] của phương trình.
! Ghi nhớ: số $x_0$ là nghiệm của phương trình $A(x)=B(x)$ nếu thay $x=x_0$ thì hai vế có giá trị bằng nhau. Tập hợp tất cả các nghiệm gọi là <b>tập nghiệm</b>, thường kí hiệu là $S$; ở ví dụ trên $S=\{6\}$. Giải phương trình là tìm tập nghiệm của nó.
# c bn Hoạt động 2. Phương trình bậc nhất một ẩn
Phương trình dạng $ax+b=0$, với $a$, $b$ là hai số đã cho và $a!=0$, gọi là phương trình bậc nhất một ẩn $x$.
- a) $3x-7=0$ :: [[Bậc nhất, a = 3, b = −7|Bậc nhất, a = 3, b = 7|Không phải bậc nhất]]
- b) $0x+4=0$ :: [[Không phải bậc nhất|Bậc nhất, a = 0, b = 4|Bậc nhất, a = 4, b = 0]]
- c) $5-2x=0$ :: [[Bậc nhất, a = −2, b = 5|Bậc nhất, a = 5, b = −2|Không phải bậc nhất]]
- d) $x^2-1=0$ :: [[Không phải bậc nhất|Bậc nhất, a = 1, b = −1]]
# c gi Hoạt động 3. Giải phương trình bậc nhất
Giải phương trình $4x-12=0$.
| Bước 1. Chuyển $-12$ sang vế phải và đổi dấu: $4x=$ [[12|−12|16]].
| Bước 2. Chia cả hai vế cho [[4|−4|12]]: $x=$ [[3|−3|8]].
| Bước 3. Kết luận: phương trình có nghiệm là $x=3$.
! Ghi nhớ: phương trình $ax+b=0$ ($a!=0$) luôn có một nghiệm duy nhất $x=-\f{b}{a}$. Khi chuyển một hạng tử từ vế này sang vế kia, em phải đổi dấu hạng tử đó.
# c dv Hoạt động 4. Phương trình đưa được về dạng bậc nhất
Giải phương trình $\f{x+1}{2}-\f{x-2}{3}=2$.
| Bước 1. Quy đồng, khử mẫu: nhân cả hai vế với [[6|5|3]], ta được $3(x+1)-2(x-2)=$ [[12|2|6]].
| Bước 2. Bỏ ngoặc: $3x+3-2x$ [[+ 4|− 4|− 2]] $=12$.
| Bước 3. Thu gọn: $x+7=12$, suy ra $x=$ [[5|19|−5]].
! Các bước: quy đồng và khử mẫu (nếu có), bỏ ngoặc, chuyển hạng tử chứa $x$ về một vế, hằng số về vế kia, thu gọn rồi giải.
== II. Luyện tập
# c b1 Bài 1. Giải phương trình
Em giải ra nháp rồi chọn nghiệm.
- a) $x+8=3$ :: [[x = −5|x = 5|x = 11]]
- b) $-2x+10=0$ :: [[x = 5|x = −5|x = 12]]
- c) $7x-4=3x+12$ :: [[x = 4|x = 2|x = 1,6]]
- d) $3(x-2)=x$ :: [[x = 3|x = 1|x = −3]]
- e) $\f{x}{4}=\f{x-1}{3}$ :: [[x = 4|x = −4|x = 1]]
# c b2 Bài 2. Số nghiệm của phương trình
Thu gọn rồi chọn kết luận đúng.
- a) $2x+1=2x+5$ :: [[Vô nghiệm|Có một nghiệm|Nghiệm đúng với mọi x]]
- b) $3(x+1)=3x+3$ :: [[Nghiệm đúng với mọi x|Vô nghiệm|Có một nghiệm]]
- c) $5x=2x$ :: [[Có một nghiệm|Vô nghiệm|Nghiệm đúng với mọi x]]
! Lưu ý: $5x=2x$ cho $3x=0$, nghiệm là $x=0$. Có nghiệm bằng 0 khác với vô nghiệm.
# v b3 Bài 3. Tìm chỗ sai
Bạn Khoa giải: $5-(x-3)=10$. Suy ra $5-x-3=10$, nên $2-x=10$, $x=-8$.<br>Khoa sai ở đâu? Em giải lại cho đúng.
> Khi bỏ ngoặc có dấu trừ đằng trước, phải đổi dấu mọi hạng tử: $-(x-3)=-x+3$.<br>Giải lại: $5-x+3=10$, suy ra $8-x=10$, $-x=2$, $x=-2$.<br>Thử lại: $5-(-2-3)=5+5=10$, đúng.
# v b4 Bài 4. Giải phương trình
Giải các phương trình:<br>a) $5x-(6-x)=12$; &nbsp; b) $\f{2x-1}{5}=\f{x+2}{4}$.
> a) $5x-6+x=12$, $6x=18$, $x=3$.<br>b) Nhân hai vế với 20: $4(2x-1)=5(x+2)$, $8x-4=5x+10$, $3x=14$, $x=\f{14}{3}$.
== III. Vận dụng
# v vd Bài 5. Gọi taxi
Một hãng taxi tính giá mở cửa 12 nghìn đồng (đã gồm 1 km đầu), từ km thứ hai trở đi tính 15 nghìn đồng mỗi km.<br>a) Viết biểu thức tính số tiền (nghìn đồng) khi đi $x$ km, với $x>1$.<br>b) Bác An trả 102 nghìn đồng. Hỏi bác đi bao nhiêu km?
> a) $12+15(x-1)$, thu gọn là $15x-3$ (nghìn đồng).<br>b) $15x-3=102$, $15x=105$, $x=7$. Bác An đi 7 km.
""", r"""
== cb 45
? Phương trình nào sau đây là phương trình bậc nhất một ẩn?
> $2x-3=0$ | $x^2+1=0$ | $0x+5=0$ | $\f{1}{x}=2$
= $2x-3=0$ có dạng $ax+b=0$ với $a=2!=0$. Ba phương trình còn lại không có dạng này.
? Hệ số $a$, $b$ của phương trình $-4x+9=0$ là
> $a=-4$; $b=9$ | $a=4$; $b=9$ | $a=9$; $b=-4$ | $a=-4$; $b=-9$
= So với dạng $ax+b=0$, ta có $a=-4$; $b=9$.
? Giá trị $x=2$ là nghiệm của phương trình nào?
> $3x-6=0$ | $x+2=0$ | $2x=1$ | $x-3=1$
= Thay $x=2$: $3*2-6=0$, đúng. Phương trình cần tìm là $3x-6=0$.
? Nghiệm của phương trình $5x+15=0$ là
> $x=-3$ | $x=3$ | $x=10$ | $x=-10$
= $5x=-15$ nên $x=-3$.
? Nghiệm của phương trình $x-9=-4$ là
> $x=5$ | $x=-13$ | $x=13$ | $x=-5$
= $x=-4+9$, vậy $x=5$.
? Chuyển hạng tử để giải phương trình $7x-2=4x+10$, ta được
> $7x-4x=10+2$ | $7x+4x=10+2$ | $7x-4x=10-2$ | $7x+4x=10-2$
= Chuyển $4x$ sang vế trái thành $-4x$, chuyển $-2$ sang vế phải thành $+2$: $7x-4x=10+2$.
? Nghiệm của phương trình $6-3x=0$ là
> $x=2$ | $x=-2$ | $x=3$ | $x=\f{1}{2}$
= $-3x=-6$ nên $x=2$.
? Nghiệm của phương trình $\f{x}{3}=4$ là
> $x=12$ | $x=\f{4}{3}$ | $x=7$ | $x=\f{3}{4}$
= Nhân hai vế với 3, ta được $x=12$.
? Nghiệm của phương trình $2(x+1)=10$ là
> $x=4$ | $x=5$ | $x=6$ | $x=4,5$
= $x+1=5$ nên $x=4$.
? Phương trình $4x=0$ có
> một nghiệm $x=0$ | vô số nghiệm | không có nghiệm | một nghiệm $x=-4$
= Chia hai vế cho 4, ta được $x=0$. Phương trình có đúng một nghiệm.
? Nghiệm của phương trình $3x+5=x-7$ là
> $x=-6$ | $x=6$ | $x=-1$ | $x=-3$
= $3x-x=-7-5$, $2x=-12$, $x=-6$.
? Điều kiện của $m$ để phương trình $(m-2)x+3=0$ là phương trình bậc nhất ẩn $x$ là
> $m!=2$ | $m!=0$ | $m=2$ | $m!=-2$
= Hệ số của $x$ phải khác 0: $m-2!=0$, tức là $m!=2$.
? Nghiệm của phương trình $0,5x-1,5=0$ là
> $x=3$ | $x=0,75$ | $x=1$ | $x=-3$
= $0,5x=1,5$ nên $x=3$.
? Gấp đôi một số rồi cộng thêm 7 thì được 25. Gọi số đó là $x$, phương trình đúng là
> $2x+7=25$ | $2(x+7)=25$ | $x+2+7=25$ | $2x=25+7$
= Gấp đôi số $x$ là $2x$, cộng thêm 7 được $2x+7$. Ta có $2x+7=25$.
?? Cho phương trình $5x-8=2x+7$.
- $x=1$ là nghiệm của phương trình. :: Thay $x=1$: vế trái $-3$, vế phải $9$, không bằng nhau.
+ Chuyển vế, ta được $5x-2x=7+8$. :: Đổi dấu các hạng tử khi chuyển vế.
+ Thu gọn, ta được $3x=15$. :: $5x-2x=3x$ và $7+8=15$.
+ Nghiệm của phương trình là $x=5$. :: $x=15:3=5$.
?? Mỗi khẳng định sau đúng hay sai?
+ Phương trình $ax+b=0$ với $a!=0$ luôn có một nghiệm duy nhất. :: Nghiệm đó là $x=-\f{b}{a}$.
- Phương trình $0x=5$ có nghiệm $x=0$. :: Với mọi $x$, vế trái bằng 0, khác 5, nên phương trình vô nghiệm.
- Phương trình $-x=4$ có nghiệm $x=4$. :: Chia hai vế cho $-1$ được $x=-4$.
+ Phương trình $3x-3=0$ và phương trình $x-1=0$ có cùng nghiệm. :: Cả hai đều có nghiệm $x=1$.
?= Giải phương trình $8x-20=4$. Nghiệm $x$ bằng bao nhiêu? :: 3
= $8x=24$, suy ra $x=3$.
?= Giải phương trình $9-2x=14$. Nghiệm $x$ bằng bao nhiêu? :: -2,5
= $-2x=5$, suy ra $x=-2,5$.
?= Giải phương trình $4x+3=6x-11$. Nghiệm $x$ bằng bao nhiêu? :: 7
= $4x-6x=-11-3$, $-2x=-14$, $x=7$.
?= Tìm $m$ để phương trình $3x+m=0$ có nghiệm $x=-4$. :: 12
= Thay $x=-4$: $-12+m=0$, suy ra $m=12$.
?! Giải các phương trình:<br>a) $7x+21=0$; &nbsp; b) $-3x+1=10$; &nbsp; c) $\f{2}{3}x-4=0$.
= a) $7x=-21$, $x=-3$.<br>b) $-3x=9$, $x=-3$.<br>c) $\f{2}{3}x=4$, $x=4:\f{2}{3}=6$.
?! Giải các phương trình:<br>a) $5x-9=3x+7$; &nbsp; b) $12-x=4x+2$; &nbsp; c) $2(x-3)=5x$.
= a) $5x-3x=7+9$, $2x=16$, $x=8$.<br>b) $-x-4x=2-12$, $-5x=-10$, $x=2$.<br>c) $2x-6=5x$, $2x-5x=6$, $-3x=6$, $x=-2$.
?! Một hình chữ nhật có chiều dài hơn chiều rộng 5 cm và chu vi 38 cm. Gọi chiều rộng là $x$ (cm).<br>a) Viết phương trình biểu thị chu vi của hình chữ nhật.<br>b) Giải phương trình để tìm chiều rộng và chiều dài.
= a) Chiều dài là $x+5$ (cm). Phương trình: $2(x+x+5)=38$.<br>b) $2x+5=19$, $2x=14$, $x=7$. Chiều rộng 7 cm, chiều dài 12 cm.
== lt 50
? Nghiệm của phương trình $3(x-1)-2(x+4)=1$ là
> $x=12$ | $x=-4$ | $x=6$ | $x=2$
= $3x-3-2x-8=1$, $x-11=1$, $x=12$.
? Nghiệm của phương trình $\f{x-3}{4}=\f{x}{5}$ là
> $x=15$ | $x=-15$ | $x=3$ | $x=5$
= Nhân hai vế với 20: $5(x-3)=4x$, $5x-15=4x$, $x=15$.
? Nghiệm của phương trình $\f{2x}{3}+\f{x}{6}=5$ là
> $x=6$ | $x=5$ | $x=15$ | $x=10$
= Nhân hai vế với 6: $4x+x=30$, $5x=30$, $x=6$.
? Phương trình $4(x+2)-x=3x+8$
> nghiệm đúng với mọi $x$ | vô nghiệm | có nghiệm duy nhất $x=0$ | có nghiệm duy nhất $x=8$
= Vế trái: $4x+8-x=3x+8$, luôn bằng vế phải nên phương trình nghiệm đúng với mọi $x$.
? Phương trình $2(3x-1)=6x+4$
> vô nghiệm | nghiệm đúng với mọi $x$ | có nghiệm duy nhất $x=0$ | có nghiệm duy nhất $x=6$
= $6x-2=6x+4$, suy ra $0x=6$, không có giá trị nào của $x$ thỏa mãn. Phương trình vô nghiệm.
? Nghiệm của phương trình $x-(2x-5)=3(x+7)$ là
> $x=-4$ | $x=4$ | $x=-6,5$ | $x=6,5$
= $-x+5=3x+21$, $-4x=16$, $x=-4$.
? Phương trình nào có cùng nghiệm với phương trình $2x-10=0$?
> $x+3=8$ | $x-3=8$ | $2x=-10$ | $5x=5$
= $2x-10=0$ có nghiệm $x=5$. Phương trình $x+3=8$ cũng có nghiệm $x=5$.
? Với giá trị nào của $x$ thì hai biểu thức $A=3x-4$ và $B=x+10$ có giá trị bằng nhau?
> $x=7$ | $x=3$ | $x=3,5$ | $x=-7$
= $3x-4=x+10$, $2x=14$, $x=7$.
? Nghiệm của phương trình $(x+2)^2=x^2+16$ là
> $x=3$ | $x=4$ | $x=2$ | $x=-3$
= $x^2+4x+4=x^2+16$, $4x=12$, $x=3$.
? Một chiếc áo giảm giá 20% còn 240 nghìn đồng. Gọi giá ban đầu là $x$ (nghìn đồng). Giá trị của $x$ là
> $300$ | $288$ | $260$ | $1200$
= Giá sau khi giảm là $0,8x$. Ta có $0,8x=240$, $x=300$.
?? Xét phương trình $\f{x+2}{3}-\f{x-1}{2}=1$.
+ Có thể khử mẫu bằng cách nhân hai vế với 6. :: 6 là BCNN của 3 và 2.
- Khử mẫu, ta được $2(x+2)-3(x-1)=1$. :: Phải nhân cả vế phải với 6: $2(x+2)-3(x-1)=6$.
+ Bỏ ngoặc và thu gọn vế trái, ta được $-x+7$. :: $2x+4-3x+3=-x+7$.
- Nghiệm của phương trình là $x=-1$. :: $-x+7=6$ nên $x=1$.
?? Cho phương trình $(m-1)x=m+3$ với $m$ là số đã cho.
+ Khi $m=2$, phương trình có nghiệm $x=5$. :: $(2-1)x=2+3$ nên $x=5$.
+ Khi $m=1$, phương trình vô nghiệm. :: $0x=4$ không có nghiệm.
- Khi $m=-3$, phương trình vô nghiệm. :: $-4x=0$ nên $x=0$ là nghiệm.
- Phương trình luôn có một nghiệm duy nhất với mọi $m$. :: Khi $m=1$ phương trình vô nghiệm.
?= Giải phương trình $5(x-2)=3(x+4)$. Nghiệm $x$ bằng bao nhiêu? :: 11
= $5x-10=3x+12$, $2x=22$, $x=11$.
?= Giải phương trình $\f{3x-2}{4}=\f{x+6}{2}$. Nghiệm $x$ bằng bao nhiêu? :: 14
= Nhân hai vế với 4: $3x-2=2(x+6)$, $3x-2=2x+12$, $x=14$.
?= Giải phương trình $0,3x+1,2=0,7x-0,8$. Nghiệm $x$ bằng bao nhiêu? :: 5
= Nhân hai vế với 10: $3x+12=7x-8$, $-4x=-20$, $x=5$.
?= Tìm $a$ để hai phương trình $2x-6=0$ và $ax-15=0$ có cùng nghiệm. :: 5
= Phương trình $2x-6=0$ có nghiệm $x=3$. Thay vào: $3a-15=0$, $a=5$.
?! Giải các phương trình:<br>a) $4(2x-3)-5(x-2)=7$; &nbsp; b) $(x-1)(x+1)=x(x+3)+5$; &nbsp; c) $7-(2x+4)=-(x+4)$.
= a) $8x-12-5x+10=7$, $3x-2=7$, $x=3$.<br>b) $x^2-1=x^2+3x+5$, $-3x=6$, $x=-2$.<br>c) $7-2x-4=-x-4$, $3-2x=-x-4$, $-x=-7$, $x=7$.
?! Giải các phương trình:<br>a) $\f{x-1}{2}+\f{x}{3}=\f{x+7}{6}$; &nbsp; b) $x-\f{2x-5}{3}=\f{x+6}{4}$.
= a) Nhân hai vế với 6: $3(x-1)+2x=x+7$, $5x-3=x+7$, $4x=10$, $x=2,5$.<br>b) Nhân hai vế với 12: $12x-4(2x-5)=3(x+6)$, $12x-8x+20=3x+18$, $4x+20=3x+18$, $x=-2$.
?! Nhiệt độ tính theo độ F và độ C liên hệ với nhau bởi công thức $F=1,8C+32$.<br>a) Nước sôi ở $100$ °C, tức là bao nhiêu độ F?<br>b) Một bạn nhỏ sốt $102,2$ °F. Nhiệt độ đó là bao nhiêu độ C?<br>c) Ở nhiệt độ nào thì số đo theo độ F và theo độ C bằng nhau?
= a) $F=1,8*100+32=212$ (°F).<br>b) $1,8C+32=102,2$, $1,8C=70,2$, $C=39$ (°C).<br>c) Gọi số đo chung là $x$: $x=1,8x+32$, $-0,8x=32$, $x=-40$. Ở $-40$ °C thì hai số đo bằng nhau.
== nc 55
? Nghiệm của phương trình $\f{x+1}{99}+\f{x+2}{98}=-2$ là
> $x=-100$ | $x=100$ | $x=-99$ | $x=0$
= Cộng 1 vào mỗi phân thức: $(\f{x+1}{99}+1)+(\f{x+2}{98}+1)=0$, tức là $\f{x+100}{99}+\f{x+100}{98}=0$. Suy ra $x+100=0$, $x=-100$.
? Giá trị của $m$ để phương trình $2(x-m)=5x+1$ có nghiệm $x=-3$ là
> $m=4$ | $m=-4$ | $m=10$ | $m=-10$
= Thay $x=-3$: $2(-3-m)=-14$, $-3-m=-7$, $m=4$.
? Phương trình $(m^2-4)x=m-2$ vô nghiệm khi
> $m=-2$ | $m=2$ | $m=2$ hoặc $m=-2$ | $m=0$
= Hệ số của $x$ bằng 0 khi $m=2$ hoặc $m=-2$. Với $m=2$: $0x=0$, nghiệm đúng với mọi $x$. Với $m=-2$: $0x=-4$, vô nghiệm. Vậy $m=-2$.
? Nghiệm của phương trình $(x-2)^3-x^2(x-6)=4$ là
> $x=1$ | $x=-1$ | $x=\f{1}{3}$ | $x=2$
= $x^3-6x^2+12x-8-x^3+6x^2=4$, $12x=12$, $x=1$.
? Ba số lẻ liên tiếp có tổng bằng 57. Số lớn nhất là
> $21$ | $19$ | $17$ | $23$
= Gọi số ở giữa là $x$: $(x-2)+x+(x+2)=57$, $3x=57$, $x=19$. Số lớn nhất là $21$.
? Một bể chứa 1200 lít nước, mỗi phút rút ra 25 lít. Bể thứ hai chứa 300 lít, mỗi phút chảy vào 20 lít. Sau bao nhiêu phút thì lượng nước hai bể bằng nhau?
> $20$ | $18$ | $180$ | $25$
= Sau $x$ phút: $1200-25x=300+20x$, $45x=900$, $x=20$.
? Phương trình $\f{2x+3}{5}-\f{x-4}{10}=\f{3x+10}{10}$
> nghiệm đúng với mọi $x$ | vô nghiệm | có nghiệm duy nhất $x=0$ | có nghiệm duy nhất $x=10$
= Nhân hai vế với 10: $2(2x+3)-(x-4)=3x+10$, $3x+10=3x+10$, nghiệm đúng với mọi $x$.
? Cân đĩa thăng bằng: đĩa trái có 3 quả táo và quả cân 100 g, đĩa phải có 1 quả táo và quả cân 500 g. Các quả táo nặng như nhau. Mỗi quả táo nặng (gam)
> $200$ | $150$ | $100$ | $300$
= $3x+100=x+500$, $2x=400$, $x=200$.
?? Gói cước A: phí thuê bao 50 nghìn đồng/tháng và 1 nghìn đồng mỗi phút gọi. Gói cước B: không có thuê bao, 1,5 nghìn đồng mỗi phút gọi. Gọi $x$ là số phút gọi trong tháng.
+ Tiền trả theo gói A là $50+x$ (nghìn đồng). :: Thuê bao 50 cộng với $1*x$.
- Gọi 60 phút thì gói A rẻ hơn. :: Gói A: $110$ nghìn đồng, gói B: $1,5*60=90$ nghìn đồng, gói B rẻ hơn.
+ Hai gói có số tiền bằng nhau khi gọi 100 phút. :: $50+x=1,5x$, $0,5x=50$, $x=100$.
+ Gọi 150 phút thì gói A rẻ hơn 25 nghìn đồng. :: Gói A: $200$; gói B: $1,5*150=225$; chênh lệch $25$ nghìn đồng.
?? Cho phương trình $a(x-2)=x+4$ (ẩn $x$, $a$ là số đã cho).
+ Viết lại được thành $(a-1)x=2a+4$. :: $ax-2a=x+4$ nên $(a-1)x=2a+4$.
+ Với $a=3$, nghiệm là $x=5$. :: $2x=10$, $x=5$.
- Với $a=1$, phương trình nghiệm đúng với mọi $x$. :: $0x=6$, vô nghiệm.
- Với $a=-2$, phương trình vô nghiệm. :: $-3x=0$, $x=0$ là nghiệm.
?= Giải phương trình $\f{x}{1*2}+\f{x}{2*3}+\f{x}{3*4}=6$. Nghiệm $x$ bằng bao nhiêu? :: 8
= $\f{1}{1*2}+\f{1}{2*3}+\f{1}{3*4}=1-\f{1}{4}=\f{3}{4}$. Ta có $\f{3}{4}x=6$, $x=8$.
?= Tìm số nguyên $m$ lớn nhất để phương trình $mx-12=0$ ($m!=0$) có nghiệm là số nguyên dương. :: 12
= $x=\f{12}{m}$ là số nguyên dương khi $m$ là ước dương của 12. Số lớn nhất là $m=12$.
?= Giải phương trình $(x+3)^2-(x-3)^2=6x+18$. Nghiệm $x$ bằng bao nhiêu? :: 3
= $(x+3)^2-(x-3)^2=12x$. Ta có $12x=6x+18$, $6x=18$, $x=3$.
?! Giải các phương trình:<br>a) $\f{x-5}{95}+\f{x-10}{90}=\f{x-20}{80}+\f{x-25}{75}$; &nbsp; b) $\f{3(x-1)}{4}-\f{2x+5}{6}=x-4$.
= a) Trừ 1 ở mỗi phân thức: $\f{x-100}{95}+\f{x-100}{90}=\f{x-100}{80}+\f{x-100}{75}$.<br>$(x-100)(\f{1}{95}+\f{1}{90}-\f{1}{80}-\f{1}{75})=0$. Vì biểu thức trong ngoặc thứ hai khác 0 nên $x=100$.<br>b) Nhân hai vế với 12: $9(x-1)-2(2x+5)=12(x-4)$, $5x-19=12x-48$, $-7x=-29$, $x=\f{29}{7}$.
?! Cho phương trình $(2m-1)x+3-m=0$ (ẩn $x$).<br>a) Với $m$ bằng bao nhiêu thì phương trình là phương trình bậc nhất một ẩn?<br>b) Giải phương trình khi $m=2$.<br>c) Tìm $m$ để phương trình có nghiệm $x=2$.
= a) $2m-1!=0$, tức là $m!=\f{1}{2}$.<br>b) Khi $m=2$: $3x+1=0$, $x=-\f{1}{3}$.<br>c) Thay $x=2$: $2(2m-1)+3-m=0$, $3m+1=0$, $m=-\f{1}{3}$.
?! Có hai cây nến. Cây thứ nhất dài 20 cm, mỗi giờ cháy ngắn đi 2 cm. Cây thứ hai dài 26 cm, mỗi giờ cháy ngắn đi 3,5 cm. Thắp hai cây cùng lúc.<br>a) Sau $x$ giờ, mỗi cây còn dài bao nhiêu?<br>b) Sau bao lâu thì hai cây dài bằng nhau? Khi đó mỗi cây dài bao nhiêu?
= a) Cây thứ nhất: $20-2x$ (cm); cây thứ hai: $26-3,5x$ (cm).<br>b) $20-2x=26-3,5x$, $1,5x=6$, $x=4$. Sau 4 giờ hai cây dài bằng nhau, mỗi cây dài $20-2*4=12$ (cm).
?! Bạn Mai đố bạn Nam: “Bạn nghĩ một số, nhân với 2, cộng 10, chia cho 2 rồi trừ đi số đã nghĩ. Kết quả là 5.”<br>a) Gọi số nghĩ ra là $x$. Chứng tỏ kết quả luôn là 5.<br>b) Mai đổi luật: nhân số đã nghĩ với 3, cộng 12, chia cho 2 rồi trừ đi số đã nghĩ. Nam được 13. Nam đã nghĩ số nào?
= a) $\f{2x+10}{2}-x=x+5-x=5$ với mọi $x$.<br>b) $\f{3x+12}{2}-x=13$, $3x+12-2x=26$, $x=14$. Nam đã nghĩ số 14.
""")
