from t8 import doc
KEY, PHIEU, BAI_TAP = doc(24, r"""
== I. Hình thành kiến thức
# c nh Hoạt động 1. Nhân hai phân thức
Nhân hai phân thức giống như nhân hai phân số: $\f{2}{3}*\f{5}{7}=\f{10}{21}$.
| a) $\f{x}{y}*\f{3}{x+1}$ có tử thức là [[3x|x + 3|3]] và mẫu thức là [[y(x + 1)|x + y + 1|y + 1]].
| b) $\f{4x^2}{5y}*\f{15y^2}{8x}=\f{60x^2y^2}{40xy}$. Rút gọn được [[3xy/2|3x/2|2xy/3]].
| c) $\f{x+2}{x-1}*\f{x^2-1}{x+2}$. Phân tích $x^2-1$ thành [[(x − 1)(x + 1)|(x − 1)²|x(x − 1)]] rồi rút gọn, kết quả là [[x + 1|x − 1|x + 2]].
! Ghi nhớ: $\f{A}{B}*\f{C}{D}=\f{A*C}{B*D}$. Nên phân tích tử và mẫu thành nhân tử trước để rút gọn cho nhanh.
# c ng Hoạt động 2. Phân thức nghịch đảo
Hai phân thức gọi là nghịch đảo của nhau nếu tích của chúng bằng 1.
- a) Nghịch đảo của $\f{x}{x+5}$ :: [[(x + 5)/x|−x/(x + 5)|x/(x − 5)]]
- b) Nghịch đảo của $\f{1}{x-3}$ :: [[x − 3|3 − x|1/(3 − x)]]
- c) Nghịch đảo của $x+2$ :: [[1/(x + 2)|−x − 2|1/x + 1/2]]
! Lưu ý: nghịch đảo khác với đối. Phân thức đối của $\f{A}{B}$ là $-\f{A}{B}$, còn phân thức nghịch đảo là $\f{B}{A}$ (khi $A$ khác đa thức 0).
# c ch Hoạt động 3. Chia hai phân thức
Tính $\f{x^2-4}{3x}:\f{x-2}{6x^2}$.
| Bước 1. Chuyển phép chia thành phép nhân với phân thức [[nghịch đảo|đối]] của phân thức chia, đó là [[6x²/(x − 2)|(x − 2)/(6x²)|−(x − 2)/(6x²)]].
| Bước 2. Phân tích $x^2-4=$ [[(x − 2)(x + 2)|(x − 2)²|x(x − 4)]].
| Bước 3. Rút gọn: nhân tử chung là $x-2$ và [[3x|6x|x²]]. Kết quả là [[2x(x + 2)|2x(x − 2)|2(x + 2)]].
! Ghi nhớ: $\f{A}{B}:\f{C}{D}=\f{A}{B}*\f{D}{C}$ (với $\f{C}{D}$ khác 0).
# c tc Hoạt động 4. Tính chất của phép nhân
Dùng tính chất phân phối để tính $\f{x}{x+1}*\f{5}{x-4}+\f{1}{x+1}*\f{5}{x-4}$.
| a) Nhân tử chung của hai tích là [[5/(x − 4)|x/(x + 1)|1/(x + 1)]].
| b) Trong ngoặc còn lại $\f{x}{x+1}+\f{1}{x+1}=$ [[1|x/(x + 1)|2]].
| c) Kết quả là [[5/(x − 4)|10/(x − 4)|5x/(x − 4)]].
== II. Luyện tập
# c b1 Bài 1. Nhân hai phân thức
Chọn kết quả đã rút gọn.
- a) $\f{3x}{4}*\f{8}{9x^2}$ :: [[2/(3x)|2x/3|24/(36x)]]
- b) $\f{x-5}{2}*\f{4}{5-x}$ :: [[−2|2|4]]
- c) $\f{x^2+x}{7}*\f{14}{x+1}$ :: [[2x|2(x + 1)|x/2]]
- d) $(x+3)*\f{x}{x^2-9}$ :: [[x/(x − 3)|x/(x + 3)|x(x + 3)]]
# c b2 Bài 2. Chia hai phân thức
Chọn kết quả đã rút gọn.
- a) $\f{5x}{6}:\f{x}{3}$ :: [[5/2|5x²/18|2/5]]
- b) $\f{x+1}{x}:\f{x+1}{4}$ :: [[4/x|x/4|(x + 1)²/(4x)]]
- c) $\f{x^2-1}{x}:(x-1)$ :: [[(x + 1)/x|(x − 1)/x|x + 1]]
- d) $\f{2}{x-y}:\f{4}{x^2-y^2}$ :: [[(x + y)/2|2/(x + y)|(x − y)/2]]
# v b3 Bài 3. Tìm chỗ sai
Bạn Hà tính: $\f{x}{x+2}:\f{3}{x}=\f{x+2}{x}*\f{3}{x}=\f{3(x+2)}{x^2}$.<br>Hà sai ở bước nào? Em tính lại cho đúng.
> Hà đã lấy nghịch đảo của phân thức bị chia. Phải giữ nguyên phân thức bị chia và lấy nghịch đảo của phân thức chia.<br>$\f{x}{x+2}:\f{3}{x}=\f{x}{x+2}*\f{x}{3}=\f{x^2}{3(x+2)}$.
# v b4 Bài 4. Tính có nhiều phép toán
Thực hiện phép tính $(\f{1}{x}+\f{1}{x-2}):\f{x-1}{x}$.
> Làm trong ngoặc trước: $\f{1}{x}+\f{1}{x-2}=\f{x-2+x}{x(x-2)}=\f{2(x-1)}{x(x-2)}$.<br>Sau đó chia: $\f{2(x-1)}{x(x-2)}*\f{x}{x-1}=\f{2}{x-2}$.
== III. Vận dụng
# v vd Bài 5. Mảnh vườn hình chữ nhật
Một mảnh vườn hình chữ nhật có diện tích $\f{x^2+10x}{2}$ (m²), chiều rộng $\f{x}{2}$ (m), với $x>0$.<br>a) Viết phân thức biểu thị chiều dài và rút gọn.<br>b) Khi $x=16$, chiều dài và chiều rộng của vườn là bao nhiêu?
> a) Chiều dài là $\f{x^2+10x}{2}:\f{x}{2}=\f{x(x+10)}{2}*\f{2}{x}=x+10$ (m).<br>b) Khi $x=16$: chiều dài $26$ m, chiều rộng $\f{16}{2}=8$ m.
""", r"""
== cb 45
? Kết quả của phép nhân $\f{x}{3}*\f{2}{y}$ là
> $\f{2x}{3y}$ | $\f{x+2}{3+y}$ | $\f{xy}{6}$ | $\f{2y}{3x}$
= Nhân tử với tử, mẫu với mẫu: $\f{x}{3}*\f{2}{y}=\f{2x}{3y}$.
? Phân thức nghịch đảo của $\f{x-1}{x+4}$ là
> $\f{x+4}{x-1}$ | $\f{1-x}{x+4}$ | $\f{x+1}{x-4}$ | $-\f{x-1}{x+4}$
= Đổi chỗ tử và mẫu, được $\f{x+4}{x-1}$.
? Kết quả của phép chia $\f{x}{2}:\f{x}{6}$ là
> $3$ | $\f{x^2}{12}$ | $\f{1}{3}$ | $3x$
= $\f{x}{2}*\f{6}{x}=\f{6x}{2x}=3$.
? Công thức nào sau đây đúng (các phân thức đều có nghĩa và $C$ khác đa thức 0)?
> $\f{A}{B}:\f{C}{D}=\f{A*D}{B*C}$ | $\f{A}{B}:\f{C}{D}=\f{A*C}{B*D}$ | $\f{A}{B}:\f{C}{D}=\f{B*C}{A*D}$ | $\f{A}{B}:\f{C}{D}=\f{A-C}{B-D}$
= Muốn chia, ta nhân với phân thức nghịch đảo: $\f{A}{B}:\f{C}{D}=\f{A}{B}*\f{D}{C}=\f{A*D}{B*C}$.
? Kết quả của phép nhân $\f{5x^2}{y}*\f{y^2}{10x}$ là
> $\f{xy}{2}$ | $2xy$ | $\f{x}{2y}$ | $\f{x^2y}{2}$
= $\f{5x^2y^2}{10xy}=\f{xy}{2}$.
? Kết quả của phép nhân $\f{x+2}{x}*\f{x^2}{x+2}$ là
> $x$ | $\f{1}{x}$ | $x^2$ | $x+2$
= Rút gọn nhân tử $x+2$ và $x$: $\f{(x+2)x^2}{x(x+2)}=x$.
? Kết quả của phép chia $\f{4}{x-3}:\f{2}{x-3}$ là
> $2$ | $\f{8}{(x-3)^2}$ | $\f{1}{2}$ | $2(x-3)$
= $\f{4}{x-3}*\f{x-3}{2}=\f{4}{2}=2$.
? Kết quả của phép nhân $6x*\f{1}{3x^2}$ là
> $\f{2}{x}$ | $2x$ | $\f{2}{x^2}$ | $18x^3$
= $\f{6x}{3x^2}=\f{2}{x}$.
? Kết quả của phép chia $\f{x^2}{5}:x$ là
> $\f{x}{5}$ | $\f{x^3}{5}$ | $\f{5}{x}$ | $5x$
= $\f{x^2}{5}*\f{1}{x}=\f{x}{5}$.
? Tích của hai phân thức nghịch đảo của nhau bằng
> $1$ | $0$ | $-1$ | $2$
= Theo định nghĩa, $\f{A}{B}*\f{B}{A}=1$.
? Kết quả của phép nhân $\f{x-y}{4}*\f{8}{y-x}$ là
> $-2$ | $2$ | $-32$ | $\f{1}{2}$
= $y-x=-(x-y)$ nên $\f{8(x-y)}{-4(x-y)}=-2$.
? Kết quả của phép nhân $\f{x^2-9}{x}*\f{1}{x+3}$ là
> $\f{x-3}{x}$ | $\f{x+3}{x}$ | $x-3$ | $\f{x-9}{x}$
= $\f{(x-3)(x+3)}{x(x+3)}=\f{x-3}{x}$.
? Hình chữ nhật có hai cạnh là $\f{3}{x}$ (m) và $\f{x}{6}$ (m). Diện tích (m²) là
> $\f{1}{2}$ | $\f{18}{x^2}$ | $2$ | $\f{x+3}{x+6}$
= Diện tích là $\f{3}{x}*\f{x}{6}=\f{3}{6}=\f{1}{2}$.
? Kết quả của phép chia $\f{x+1}{y}:\f{x+1}{y^2}$ là
> $y$ | $\f{1}{y}$ | $\f{(x+1)^2}{y^3}$ | $y^3$
= $\f{x+1}{y}*\f{y^2}{x+1}=y$.
?? Cho hai phân thức $A=\f{x}{x-4}$ và $B=\f{x+4}{x}$ (với $x$ thỏa mãn điều kiện để các phép tính có nghĩa).
+ Phân thức nghịch đảo của $A$ là $\f{x-4}{x}$. :: Đổi chỗ tử và mẫu của $A$.
+ $A*B=\f{x+4}{x-4}$. :: $\f{x(x+4)}{(x-4)x}=\f{x+4}{x-4}$.
- $A:B=\f{x^2}{x^2+16}$. :: $A:B=\f{x}{x-4}*\f{x}{x+4}=\f{x^2}{x^2-16}$.
- $A$ và $B$ là hai phân thức nghịch đảo của nhau. :: $A*B$ không bằng 1.
?? Mỗi kết quả sau đúng hay sai?
+ $\f{2x}{3}*\f{9}{4x}=\f{3}{2}$. :: $\f{18x}{12x}=\f{3}{2}$.
- $\f{x}{5}:\f{5}{x}=1$. :: $\f{x}{5}:\f{5}{x}=\f{x}{5}*\f{x}{5}=\f{x^2}{25}$.
- $\f{1}{x}*\f{1}{y}=\f{1}{x+y}$. :: $\f{1}{x}*\f{1}{y}=\f{1}{xy}$.
+ $\f{x+7}{x}:(x+7)=\f{1}{x}$. :: $\f{x+7}{x}*\f{1}{x+7}=\f{1}{x}$.
?= Giá trị của $\f{7x}{x+2}*\f{2x+4}{x}$ (với $x!=0$, $x!=-2$) bằng bao nhiêu? :: 14
= $\f{7x}{x+2}*\f{2(x+2)}{x}=14$.
?= Tính giá trị của $\f{x^2-1}{5}:\f{x+1}{10}$ tại $x=6$. :: 10
= $\f{(x-1)(x+1)}{5}*\f{10}{x+1}=2(x-1)$. Tại $x=6$, giá trị là $2*5=10$.
?= Giá trị của $\f{x-8}{3}:\f{8-x}{12}$ (với $x!=8$) bằng bao nhiêu? :: −4
= $\f{x-8}{3}*\f{12}{-(x-8)}=-4$.
?= Tính giá trị của $\f{12x^3}{5y}:\f{6x}{5y}$ tại $x=5$, $y=7$. :: 50
= $\f{12x^3}{5y}*\f{5y}{6x}=2x^2$. Tại $x=5$, giá trị là $2*25=50$.
?! Thực hiện phép nhân:<br>a) $\f{6x^3}{7y^4}*\f{35y^2}{24x}$; &nbsp; b) $\f{x+3}{x^2-4}*\f{x-2}{2x+6}$; &nbsp; c) $(x^2-25)*\f{3}{x+5}$.
= a) $\f{6*35x^3y^2}{7*24xy^4}=\f{5x^2}{4y^2}$.<br>b) $\f{(x+3)(x-2)}{(x-2)(x+2)*2(x+3)}=\f{1}{2(x+2)}$.<br>c) $\f{3(x-5)(x+5)}{x+5}=3(x-5)$.
?! Thực hiện phép chia:<br>a) $\f{9x}{4y}:\f{3x^2}{8y}$; &nbsp; b) $\f{x^2-2x}{x+1}:\f{x-2}{x+1}$; &nbsp; c) $\f{4x+12}{x-1}:(x+3)$.
= a) $\f{9x}{4y}*\f{8y}{3x^2}=\f{72xy}{12x^2y}=\f{6}{x}$.<br>b) $\f{x(x-2)}{x+1}*\f{x+1}{x-2}=x$.<br>c) $\f{4(x+3)}{x-1}*\f{1}{x+3}=\f{4}{x-1}$.
?! Một người thợ làm xong một công việc trong $x$ giờ, nên mỗi giờ làm được $\f{1}{x}$ công việc.<br>a) Viết phân thức biểu thị phần công việc người đó làm được trong $\f{x}{4}$ giờ, rồi rút gọn.<br>b) Cần bao nhiêu giờ để làm được $\f{2}{3}$ công việc? Tính khi $x=9$.
= a) $\f{1}{x}*\f{x}{4}=\f{1}{4}$ (công việc).<br>b) $\f{2}{3}:\f{1}{x}=\f{2x}{3}$ (giờ). Khi $x=9$: $\f{2*9}{3}=6$ (giờ).
== lt 50
? Kết quả của phép nhân $\f{x^2-4x+4}{x+3}*\f{2x+6}{x-2}$ là
> $2(x-2)$ | $x-2$ | $2(x+2)$ | $\f{2}{x-2}$
= $\f{(x-2)^2*2(x+3)}{(x+3)(x-2)}=2(x-2)$.
? Kết quả của phép chia $\f{x^2-y^2}{6x^2y}:\f{x+y}{3xy}$ là
> $\f{x-y}{2x}$ | $\f{x+y}{2x}$ | $\f{x-y}{2y}$ | $\f{2x}{x-y}$
= $\f{(x-y)(x+y)}{6x^2y}*\f{3xy}{x+y}=\f{x-y}{2x}$.
? Kết quả của phép nhân $\f{x^3-1}{x}*\f{x^2}{x^2+x+1}$ là
> $x(x-1)$ | $x-1$ | $x(x+1)$ | $x^2-1$
= $x^3-1=(x-1)(x^2+x+1)$ nên kết quả là $x(x-1)$.
? Phân thức $P$ thỏa mãn $P*\f{x}{x+1}=\f{x^2}{x^2-1}$ là
> $\f{x}{x-1}$ | $\f{x}{x+1}$ | $\f{x-1}{x}$ | $\f{x^3}{x^2-1}$
= $P=\f{x^2}{x^2-1}:\f{x}{x+1}=\f{x^2}{(x-1)(x+1)}*\f{x+1}{x}=\f{x}{x-1}$.
? Phân thức $Q$ thỏa mãn $\f{x^2-16}{5}:Q=x+4$ là
> $\f{x-4}{5}$ | $\f{5}{x-4}$ | $\f{x+4}{5}$ | $5(x-4)$
= $Q=\f{x^2-16}{5}:(x+4)=\f{(x-4)(x+4)}{5(x+4)}=\f{x-4}{5}$.
? Kết quả của phép tính $\f{x}{y}:\f{y}{x}:\f{x}{y}$ là
> $\f{x}{y}$ | $\f{y}{x}$ | $\f{x^3}{y^3}$ | $1$
= Làm từ trái sang phải: $\f{x}{y}*\f{x}{y}*\f{y}{x}=\f{x}{y}$.
? Kết quả của phép tính $(1+\f{1}{x}):\f{x+1}{3}$ là
> $\f{3}{x}$ | $\f{x}{3}$ | $3x$ | $\f{(x+1)^2}{3x}$
= $\f{x+1}{x}*\f{3}{x+1}=\f{3}{x}$.
? Kết quả của phép tính $\f{3x-6}{x+1}*\f{x^2-1}{x^2-4}$ là
> $\f{3(x-1)}{x+2}$ | $\f{3(x+1)}{x+2}$ | $\f{3(x-1)}{x-2}$ | $\f{x-1}{x+2}$
= $\f{3(x-2)(x-1)(x+1)}{(x+1)(x-2)(x+2)}=\f{3(x-1)}{x+2}$.
? Xe thứ nhất đi 80 km hết $x$ giờ, xe thứ hai đi 60 km hết $x+1$ giờ. Tỉ số giữa tốc độ xe thứ nhất và tốc độ xe thứ hai là
> $\f{4(x+1)}{3x}$ | $\f{4x}{3(x+1)}$ | $\f{3x}{4(x+1)}$ | $\f{4800}{x(x+1)}$
= $\f{80}{x}:\f{60}{x+1}=\f{80(x+1)}{60x}=\f{4(x+1)}{3x}$.
? Kết quả của phép tính $\f{x}{x+5}*\f{x-1}{x}+\f{6}{x+5}$ là
> $1$ | $\f{x+6}{x+5}$ | $x+5$ | $\f{x-7}{x+5}$
= $\f{x-1}{x+5}+\f{6}{x+5}=\f{x+5}{x+5}=1$.
?? Cho biểu thức $M=\f{x^2-6x+9}{x^2-3x}:\f{x-3}{5x}$.
+ Tử thức của phân thức bị chia bằng $(x-3)^2$. :: $x^2-6x+9=(x-3)^2$.
- Phép chia này bằng phép nhân với $\f{x-3}{5x}$. :: Phải nhân với nghịch đảo $\f{5x}{x-3}$.
+ Rút gọn $M$ ta được $5$. :: $\f{(x-3)^2}{x(x-3)}*\f{5x}{x-3}=5$.
- $M$ xác định tại $x=3$. :: Tại $x=3$ các mẫu $x^2-3x$ và $x-3$ bằng 0.
?? Cho $A=\f{x-2}{x}$, $B=\f{x}{x+2}$, $C=\f{2}{x+2}$.
+ $B+C=1$. :: $\f{x+2}{x+2}=1$.
+ $A*B+A*C=\f{x-2}{x}$. :: $A*(B+C)=A*1=A$.
- $A*B=\f{x+2}{x-2}$. :: $A*B=\f{x-2}{x+2}$.
- $B:C=\f{2}{x}$. :: $B:C=\f{x}{x+2}*\f{x+2}{2}=\f{x}{2}$.
?= Tính giá trị của $\f{x^2-10x+25}{x+5}:\f{x-5}{x^2-25}$ tại $x=9$. :: 16
= $\f{(x-5)^2}{x+5}*\f{(x-5)(x+5)}{x-5}=(x-5)^2$. Tại $x=9$, giá trị là $4^2=16$.
?= Biết $\f{6x^2}{y}*\f{y^3}{ax}=2xy^2$. Số $a$ bằng bao nhiêu? :: 3
= $\f{6x^2y^3}{axy}=\f{6}{a}*xy^2$, suy ra $\f{6}{a}=2$, vậy $a=3$.
?= Giá trị của $(\f{1}{x-1}-\f{1}{x+1})*(x^2-1)$ (với $x!=1$, $x!=-1$) bằng bao nhiêu? :: 2
= $\f{x+1-(x-1)}{x^2-1}*(x^2-1)=2$.
?= Tính $\f{x+1}{x+2}*\f{x+2}{x+3}*\f{x+3}{x+4}$ tại $x=16$. :: 0,85
= Rút gọn được $\f{x+1}{x+4}$. Tại $x=16$: $\f{17}{20}=0,85$.
?! Thực hiện phép tính:<br>a) $\f{x^2+2x+1}{x^2-x}*\f{x-1}{x+1}$; &nbsp; b) $\f{x^2-36}{2x+10}*\f{x+5}{6-x}$; &nbsp; c) $\f{x^3+8}{x^2-1}:\f{x+2}{x-1}$.
= a) $\f{(x+1)^2(x-1)}{x(x-1)(x+1)}=\f{x+1}{x}$.<br>b) $\f{(x-6)(x+6)}{2(x+5)}*\f{x+5}{-(x-6)}=-\f{x+6}{2}$.<br>c) $\f{(x+2)(x^2-2x+4)}{(x-1)(x+1)}*\f{x-1}{x+2}=\f{x^2-2x+4}{x+1}$.
?! Tính hợp lí:<br>a) $\f{x}{x+8}*\f{3x-1}{x^2+1}-\f{x}{x+8}*\f{2x-9}{x^2+1}$; &nbsp; b) $\f{x^2+5}{x-4}*\f{x}{x+1}*\f{x-4}{x^2+5}$.
= a) $\f{x}{x+8}*\f{3x-1-2x+9}{x^2+1}=\f{x}{x+8}*\f{x+8}{x^2+1}=\f{x}{x^2+1}$.<br>b) Nhóm phân thức thứ nhất với phân thức thứ ba, tích của chúng bằng 1, nên kết quả là $\f{x}{x+1}$.
?! Cho $P=(\f{x}{x-2}-\f{4}{x^2-2x}):\f{x+2}{x}$.<br>a) Viết điều kiện để $P$ có nghĩa.<br>b) Rút gọn $P$.<br>c) Tính $P$ tại $x=5$.
= a) $x!=0$; $x!=2$; $x!=-2$ (để phân thức chia khác 0).<br>b) $P=\f{x^2-4}{x(x-2)}*\f{x}{x+2}=\f{(x-2)(x+2)}{x(x-2)}*\f{x}{x+2}=1$.<br>c) $x=5$ thỏa mãn điều kiện, $P=1$.
== nc 55
? Kết quả của phép tính $\f{x^2-5x+6}{x^2-9}:\f{x-2}{x+3}$ là
> $1$ | $\f{x-2}{x-3}$ | $x-3$ | $\f{(x-2)^2}{(x+3)^2}$
= $x^2-5x+6=(x-2)(x-3)$ nên $\f{(x-2)(x-3)}{(x-3)(x+3)}*\f{x+3}{x-2}=1$.
? Kết quả của phép tính $(\f{x}{y}-\f{y}{x}):\f{x-y}{xy}$ là
> $x+y$ | $x-y$ | $\f{1}{x+y}$ | $xy$
= $\f{x^2-y^2}{xy}*\f{xy}{x-y}=x+y$.
? Cho $x+\f{1}{x}=4$. Giá trị của $x^2+\f{1}{x^2}$ là
> $14$ | $16$ | $18$ | $12$
= $(x+\f{1}{x})^2=x^2+2+\f{1}{x^2}$ nên $x^2+\f{1}{x^2}=16-2=14$.
? Có bao nhiêu số nguyên $x$ để $\f{x^2-1}{x^2+x}:\f{x-1}{6}$ có giá trị là số nguyên?
> $6$ | $8$ | $7$ | $4$
= Rút gọn được $\f{x-1}{x}*\f{6}{x-1}=\f{6}{x}$, điều kiện $x!=0$, $x!=1$, $x!=-1$. Ước của 6 là $±1;±2;±3;±6$, bỏ $1$ và $-1$ còn $6$ giá trị.
? Một bể có hai vòi. Vòi thứ nhất chảy một mình đầy bể trong $x$ giờ, vòi thứ hai trong $x+4$ giờ. Thời gian (giờ) để cả hai vòi cùng chảy đầy bể là
> $\f{x(x+4)}{2x+4}$ | $\f{2x+4}{x(x+4)}$ | $2x+4$ | $x+2$
= Mỗi giờ hai vòi chảy được $\f{1}{x}+\f{1}{x+4}=\f{2x+4}{x(x+4)}$ bể. Thời gian đầy bể là $1:\f{2x+4}{x(x+4)}=\f{x(x+4)}{2x+4}$.
? Kết quả của phép tính $(1-\f{1}{x+1})(1-\f{1}{x+2})(1-\f{1}{x+3})$ là
> $\f{x}{x+3}$ | $\f{1}{x+3}$ | $\f{x+3}{x}$ | $\f{x}{x+1}$
= $\f{x}{x+1}*\f{x+1}{x+2}*\f{x+2}{x+3}=\f{x}{x+3}$.
? Biết $A=\f{x-1}{x+2}$. Biểu thức $\f{1+A}{1-A}$ rút gọn được
> $\f{2x+1}{3}$ | $\f{3}{2x+1}$ | $2x+1$ | $\f{2x+3}{3}$
= $1+A=\f{2x+1}{x+2}$, $1-A=\f{3}{x+2}$. Thương là $\f{2x+1}{x+2}*\f{x+2}{3}=\f{2x+1}{3}$.
? Một hình hộp chữ nhật có thể tích $\f{x^3-4x}{3}$ (cm³), đáy có hai cạnh $x$ (cm) và $\f{x+2}{3}$ (cm), với $x>2$. Chiều cao (cm) là
> $x-2$ | $x+2$ | $\f{x-2}{3}$ | $3(x-2)$
= Diện tích đáy là $\f{x(x+2)}{3}$. Chiều cao: $\f{x(x-2)(x+2)}{3}*\f{3}{x(x+2)}=x-2$.
?? Cho $P=(\f{1}{x-1}+\f{1}{x+1}):\f{2x}{x-1}$.
- Điều kiện để $P$ có nghĩa chỉ là $x!=1$ và $x!=-1$. :: Còn phải có $x!=0$ để phân thức chia $\f{2x}{x-1}$ khác 0.
+ $\f{1}{x-1}+\f{1}{x+1}=\f{2x}{x^2-1}$. :: Tử thức là $x+1+x-1=2x$.
+ Rút gọn $P$ ta được $\f{1}{x+1}$. :: $\f{2x}{(x-1)(x+1)}*\f{x-1}{2x}=\f{1}{x+1}$.
- $P$ có giá trị bằng 1 khi $x=0$. :: $x=0$ không thỏa mãn điều kiện.
?? Một ô tô đi quãng đường AB dài $s$ km với tốc độ $v$ km/h, rồi quay về với tốc độ $2v$ km/h.
+ Thời gian về bằng một nửa thời gian đi. :: $\f{s}{2v}:\f{s}{v}=\f{s}{2v}*\f{v}{s}=\f{1}{2}$.
+ Tổng thời gian đi và về là $\f{3s}{2v}$ giờ. :: $\f{s}{v}+\f{s}{2v}=\f{3s}{2v}$.
- Tốc độ trung bình cả đi và về là $\f{3v}{2}$ km/h. :: Phải lấy tổng quãng đường chia tổng thời gian: $2s:\f{3s}{2v}=\f{4v}{3}$.
- Tốc độ trung bình phụ thuộc vào độ dài quãng đường AB. :: Kết quả $\f{4v}{3}$ không chứa $s$.
?= Cho $x-\f{1}{x}=3$. Tính $x^2+\f{1}{x^2}$. :: 11
= $(x-\f{1}{x})^2=x^2-2+\f{1}{x^2}$ nên $x^2+\f{1}{x^2}=9+2=11$.
?= Tính tích $(1-\f{1}{4})(1-\f{1}{9})(1-\f{1}{16})(1-\f{1}{25})$. :: 0,6
= $\f{1*3}{2*2}*\f{2*4}{3*3}*\f{3*5}{4*4}*\f{4*6}{5*5}=\f{1}{5}*\f{6}{2}=\f{3}{5}=0,6$.
?= Tìm số nguyên $x$ lớn nhất để $\f{x^2+3x}{x-2}:\f{x+3}{x-2}*\f{10}{x^2}$ có giá trị là số nguyên. :: 10
= Rút gọn: $\f{x(x+3)}{x-2}*\f{x-2}{x+3}*\f{10}{x^2}=\f{10}{x}$ (với $x!=0;2;-3$). Giá trị nguyên khi $x$ là ước của 10, số lớn nhất là $x=10$.
?! Rút gọn: a) $(\f{x+1}{x-1}-\f{x-1}{x+1}):\f{4x}{3x-3}$; &nbsp; b) $(\f{1}{x^2+x}-\f{2-x}{x+1}):(\f{1}{x}+x-2)$.
= a) $\f{(x+1)^2-(x-1)^2}{(x-1)(x+1)}=\f{4x}{(x-1)(x+1)}$. Kết quả: $\f{4x}{(x-1)(x+1)}*\f{3(x-1)}{4x}=\f{3}{x+1}$.<br>b) $\f{1}{x(x+1)}-\f{2-x}{x+1}=\f{1-2x+x^2}{x(x+1)}=\f{(x-1)^2}{x(x+1)}$; &nbsp; $\f{1}{x}+x-2=\f{1+x^2-2x}{x}=\f{(x-1)^2}{x}$.<br>Kết quả: $\f{(x-1)^2}{x(x+1)}*\f{x}{(x-1)^2}=\f{1}{x+1}$.
?! Cho $P=(\f{x}{x+3}+\f{3}{x-3}+\f{9-x^2}{x^2-9}):\f{9}{x+3}$.<br>a) Tìm điều kiện để $P$ có nghĩa và rút gọn $P$.<br>b) Tìm số nguyên $x$ để $P$ có giá trị là số nguyên.
= a) Điều kiện $x!=3$, $x!=-3$.<br>Trong ngoặc: $\f{x(x-3)+3(x+3)+9-x^2}{(x-3)(x+3)}=\f{18}{(x-3)(x+3)}$.<br>$P=\f{18}{(x-3)(x+3)}*\f{x+3}{9}=\f{2}{x-3}$.<br>b) $x-3$ là ước của 2: $x-3=1;-1;2;-2$, suy ra $x=4;2;5;1$. Cả bốn giá trị đều thỏa mãn điều kiện.
?! Hai tổ cùng trồng cây. Nếu làm một mình, tổ I xong trong $x$ giờ, tổ II xong trong $x+3$ giờ ($x>0$).<br>a) Viết phân thức biểu thị thời gian hai tổ cùng làm xong công việc.<br>b) Khi $x=3$, hai tổ cùng làm thì xong trong bao lâu? Nhanh hơn tổ I làm một mình bao nhiêu giờ?
= a) Mỗi giờ hai tổ làm được $\f{1}{x}+\f{1}{x+3}=\f{2x+3}{x(x+3)}$ công việc. Thời gian: $1:\f{2x+3}{x(x+3)}=\f{x(x+3)}{2x+3}$ (giờ).<br>b) Khi $x=3$: $\f{3*6}{9}=2$ (giờ), nhanh hơn tổ I làm một mình $3-2=1$ (giờ).
?! Chứng minh với $x$ thỏa mãn điều kiện xác định thì giá trị của biểu thức sau không phụ thuộc vào $x$:<br>$A=(\f{x+2}{x-2}-\f{x-2}{x+2})*\f{x^2-4}{8x}$.
= $\f{(x+2)^2-(x-2)^2}{(x-2)(x+2)}=\f{8x}{x^2-4}$.<br>Do đó $A=\f{8x}{x^2-4}*\f{x^2-4}{8x}=1$ với mọi $x$ khác $0$; $2$; $-2$. Vậy giá trị của $A$ không phụ thuộc vào $x$.
""")
