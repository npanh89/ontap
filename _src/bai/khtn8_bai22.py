# KHTN 8 (KNTT) - Bai 22. Mach dien don gian: phieu hoc tap + bai tap
from mach import kh, mach, fig
KEY = "khtn8-bai22"

M_DAY_DU = mach(tren=[("den", 170, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 230, "K")], muiten=[(90, 45, "r"), (250, 45, "r"), (40, 105, "u"), (300, 105, "d")])
M_DANH_SO = mach(tren=[("den", 110, "(3)"), ("dientro", 230, "(4)")], duoi=[("pin", 110, "(1)"), ("ctmo", 230, "(2)")])
M_HO = mach(tren=[("den", 170, "Đ")], duoi=[("pin", 110, ""), ("ctmo", 230, "K")])
M_2DEN = mach(tren=[("den", 110, "Đ1"), ("den", 230, "Đ2")], duoi=[("ctdong", 110, "K"), ("pin-", 230, "")])
M_2DEN_MT = mach(tren=[("den", 110, "Đ1"), ("den", 230, "Đ2")], duoi=[("pin", 110, ""), ("ctdong", 230, "K")], muiten=[(170, 45, "r"), (40, 105, "u"), (300, 105, "d")])
M_2CT = mach(tren=[("den", 170, "Đ")], duoi=[("pin", 80, ""), ("ctmo", 170, "K1"), ("ctmo", 255, "K2")])

# ---------- PHIEU HOC TAP ----------
# loai "chon": rows/html co {0},{1}... la o chon; dap = dap an tung o; ngan = cac lua chon
KH_TEN = [("pin", "Nguồn điện (pin, acquy)"), ("den", "Bóng đèn"), ("ctmo", "Công tắc mở"), ("ctdong", "Công tắc đóng"), ("dientro", "Điện trở"),
          ("bientro", "Biến trở"), ("ampe", "Ampe kế"), ("von", "Vôn kế"), ("diot", "Đi-ốt"), ("led", "Đi-ốt phát quang (LED)")]
THU_TU = [3, 6, 0, 8, 4, 1, 9, 2, 7, 5]
CONG_DUNG = [("Cầu chì", "Tự đứt khi dòng điện quá lớn"), ("Cầu dao tự động", "Tự ngắt mạch, bật lại được"),
             ("Rơle", "Điều khiển đóng, ngắt mạch"), ("Chuông điện", "Phát ra âm thanh")]
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="kh", loai="chon", ten="Hoạt động 1. Kí hiệu các bộ phận của mạch điện",
      de="Chọn tên đúng cho mỗi kí hiệu.",
      html='<div class="kh-grid">' + "".join(f'<div class="kh-it">{kh(KH_TEN[k][0])}{{{i}}}</div>' for i, k in enumerate(THU_TU)) + "</div>",
      dap=[KH_TEN[k][1] for k in THU_TU], ngan=[t for _, t in KH_TEN],
      ghi=f'Ghi nhớ: ở kí hiệu nguồn điện, vạch <b>dài</b> là cực dương (+), vạch <b>ngắn</b> là cực âm (−). Chuông điện có kí hiệu {kh("chuong", 70)}.'),
 dict(id="md", loai="chon", ten="Hoạt động 2. Mạch điện và sơ đồ mạch điện", de="Bấm vào công tắc để đóng, mở mạch và quan sát bóng đèn. Sau đó chọn từ thích hợp cho mỗi chỗ trống.", thu=True,
      html="<p>a) Mạch điện đơn giản gồm {0} để cung cấp dòng điện, các dây nối, {1} để đóng, ngắt mạch và dụng cụ dùng điện như bóng đèn.</p>"
           "<p>b) Đèn chỉ sáng khi mạch điện {2}. Khi công tắc mở, mạch điện {3} nên đèn không sáng.</p>"
           "<p>c) Hình vẽ dùng các kí hiệu để biểu diễn một mạch điện gọi là {4}.</p>"
           "<p>d) Quy ước: chiều dòng điện là chiều từ cực {5} của nguồn điện, qua dây nối và các dụng cụ điện, tới cực {6} của nguồn điện.</p>"
           "<p>e) Dòng điện do pin, acquy cung cấp có chiều không đổi, gọi là dòng điện {7}.</p>",
      dap=["nguồn điện", "công tắc", "kín", "hở", "sơ đồ mạch điện", "dương", "âm", "một chiều"],
      ngan=["âm", "công tắc", "dương", "hở", "kín", "một chiều", "nguồn điện", "sơ đồ mạch điện"]),
 dict(id="cd", loai="chon", ten="Hoạt động 3. Công dụng của các thiết bị", de="Chọn công dụng đúng cho mỗi thiết bị.",
      html="".join(f'<div class="cd-row"><b>{t}</b>{{{i}}}</div>' for i, (t, _) in enumerate(CONG_DUNG)),
      dap=[c for _, c in CONG_DUNG], ngan=[CONG_DUNG[k][1] for k in (2, 0, 3, 1)],
      ghi="Ghi nhớ: cầu chì và cầu dao tự động đều ngắt mạch khi dòng điện tăng quá mức để bảo vệ thiết bị. Cầu chì đứt thì phải thay, cầu dao tự động thì bật lại được sau khi đã khắc phục sự cố."),
 dict(phan="II. Luyện tập", id="b1", loai="chon", ten="Bài 1. Đọc sơ đồ mạch điện", de="Gọi tên các bộ phận được đánh số trong sơ đồ.",
      html=fig(M_DANH_SO) + '<div class="cd-row"><b>(1)</b>{0}</div><div class="cd-row"><b>(2)</b>{1}</div><div class="cd-row"><b>(3)</b>{2}</div><div class="cd-row"><b>(4)</b>{3}</div><div class="cd-row"><b>Đèn có sáng không?</b>{4}</div>',
      dap=["Nguồn điện", "Công tắc mở", "Bóng đèn", "Điện trở", "Không sáng, vì mạch hở"],
      ngan=["Ampe kế", "Biến trở", "Bóng đèn", "Công tắc đóng", "Công tắc mở", "Điện trở", "Nguồn điện", "Có sáng, vì có nguồn điện", "Không sáng, vì mạch hở"]),
 dict(id="b2", loai="viet", ten="Bài 2. Vẽ sơ đồ mạch điện", de="Vẽ vào vở sơ đồ mạch điện gồm một pin, một công tắc đang đóng, một bóng đèn và dây nối. Dùng mũi tên chỉ chiều dòng điện trong mạch. Vẽ xong, em mở hình mẫu để đối chiếu.", nut="Xem hình mẫu", o=False,
      mau=fig(M_DAY_DU) + "Các bộ phận nối thành một vòng kín. Mũi tên đi từ cực dương (vạch dài), qua bóng đèn, công tắc, rồi về cực âm (vạch ngắn). Em đặt các bộ phận ở vị trí khác vẫn đúng, miễn là mạch kín và mũi tên đúng chiều."),
 dict(id="b3", loai="viet", ten="Bài 3. Tìm lỗi của mạch điện", de="Bạn Nam lắp mạch gồm pin, công tắc, bóng đèn và dây nối. Nam đã đóng công tắc nhưng đèn không sáng. Nêu ba nguyên nhân có thể xảy ra và cách khắc phục.", o=True,
      mau="Ba nguyên nhân thường gặp:<br>1. Pin hết điện hoặc lắp sai: thay pin mới, lắp lại cho đúng.<br>2. Bóng đèn bị đứt dây tóc: thay bóng đèn khác cùng loại.<br>3. Dây nối bị đứt hoặc các chỗ nối bị lỏng, làm mạch hở: siết chặt chỗ nối hoặc thay dây."),
 dict(phan="III. Vận dụng", id="vd", loai="viet", ten="Bài 4. Mạch điện quanh em", de="a) Kể tên các bộ phận chính của mạch điện trong chiếc đèn pin. Vì sao khi bật công tắc thì đèn sáng?<br>b) Nhà em dùng cầu chì hay cầu dao tự động? Thiết bị đó được lắp ở đâu, có công dụng gì?", o=True,
      mau="a) Mạch điện của đèn pin gồm pin, công tắc, bóng đèn và các dải kim loại làm dây nối. Bật công tắc thì mạch kín, có dòng điện chạy qua bóng đèn nên đèn sáng.<br>b) Tùy nhà em. Cầu dao tự động thường lắp ngay sau nơi đường điện vào nhà hoặc ở từng tầng. Cầu chì mắc trên đường dây dẫn điện tới thiết bị cần bảo vệ. Cả hai đều ngắt mạch khi dòng điện tăng quá mức, tránh hư hỏng thiết bị và cháy nổ.<br><b>An toàn:</b> em chỉ quan sát, không tự mở tủ điện hay chạm vào dây dẫn."),
]

# ---------- BAI TAP ----------
C, T = lambda q, o, a, e: dict(q=q, o=o, a=a, e=e), lambda t, a, e: dict(t=t, a=a, e=("Đúng. " if a else "Sai. ") + e)
NHO = lambda s: s.replace('width="340"', 'width="230"')
BAI_TAP = [
 dict(id="khtn8-bai22-cb", subj="khtn", title="Bài tập cơ bản", level="Cơ bản", time=20, note="12 trắc nghiệm · 2 Đúng/Sai · 2 tự luận, có lời giải từng câu",
  mc=[
   C("Trong mạch điện, bộ phận nào cung cấp dòng điện?", ["Công tắc", "Bóng đèn", "Pin", "Dây nối"], 2, "Pin là nguồn điện, cung cấp dòng điện cho mạch. Công tắc đóng, ngắt mạch; bóng đèn là dụng cụ dùng điện; dây nối dẫn điện."),
   C("Kí hiệu sau biểu diễn bộ phận nào của mạch điện?" + fig(kh("den", 130)), ["Điện trở", "Bóng đèn", "Ampe kế", "Công tắc"], 1, "Vòng tròn có dấu chéo bên trong là kí hiệu của bóng đèn."),
   C("Kí hiệu nào sau đây biểu diễn vôn kế?", [kh("ampe"), kh("dientro"), kh("den"), kh("von")], 3, "Vôn kế có kí hiệu là vòng tròn ghi chữ V. Vòng tròn ghi chữ A là ampe kế."),
   C("Kí hiệu sau biểu diễn bộ phận nào của mạch điện?" + fig(kh("bientro", 130)), ["Biến trở", "Điện trở", "Đi-ốt", "Công tắc mở"], 0, "Hình chữ nhật có mũi tên chéo là biến trở. Điện trở chỉ là hình chữ nhật, không có mũi tên."),
   C("Sơ đồ mạch điện là gì?", ["Ảnh chụp mạch điện thật", "Hình vẽ dùng các kí hiệu để biểu diễn mạch điện", "Bảng ghi giá tiền các thiết bị điện", "Hình vẽ chỉ có nguồn điện và dây nối"], 1, "Sơ đồ mạch điện dùng các kí hiệu quy ước để mô tả mạch điện, nhờ đó ta lắp được mạch đúng yêu cầu."),
   C("Theo quy ước, chiều dòng điện trong mạch là chiều", ["từ cực âm, qua dây nối và dụng cụ điện, tới cực dương của nguồn", "từ bóng đèn tới hai cực của nguồn", "từ công tắc tới hai cực của nguồn", "từ cực dương, qua dây nối và dụng cụ điện, tới cực âm của nguồn"], 3, "Đây là quy ước về chiều dòng điện: đi từ cực dương, qua dây nối và các dụng cụ điện, tới cực âm của nguồn điện."),
   C("Công tắc trong mạch điện dùng để", ["đóng, ngắt mạch điện", "cung cấp dòng điện", "phát ra ánh sáng", "phát ra âm thanh"], 0, "Đóng công tắc thì mạch kín, mở công tắc thì mạch hở."),
   C("Trong kí hiệu nguồn điện dưới đây, vạch dài cho biết điều gì?" + fig(kh("pin", 130)), ["Cực âm của nguồn", "Vị trí của công tắc", "Cực dương của nguồn", "Chỗ dây bị đứt"], 2, "Vạch dài là cực dương, vạch ngắn là cực âm."),
   C("Công dụng của cầu chì trong mạch điện là", ["làm đèn sáng hơn", "ngắt mạch khi dòng điện tăng quá mức để bảo vệ thiết bị", "cung cấp thêm dòng điện cho mạch", "phát ra âm thanh báo có khách"], 1, "Khi dòng điện tăng quá mức, dây chì nóng chảy và đứt, mạch bị ngắt nên các thiết bị khác được bảo vệ."),
   C("Thiết bị nào dùng để điều khiển việc đóng, ngắt mạch điện, có trong tủ lạnh và nhiều máy tự động?", ["Bóng đèn", "Chuông điện", "Pin", "Rơle"], 3, "Rơle điều khiển đóng, ngắt mạch điện."),
   C("Dòng điện do pin, acquy cung cấp có chiều không đổi. Dòng điện này gọi là", ["dòng điện xoay chiều", "dòng điện hai chiều", "dòng điện một chiều", "dòng điện ngược chiều"], 2, "Dòng điện có chiều không đổi gọi là dòng điện một chiều."),
   C("Đèn Đ trong sơ đồ sau có sáng không?" + fig(M_HO), ["Không sáng, vì công tắc K mở nên mạch hở", "Sáng, vì mạch có nguồn điện", "Sáng, vì đèn được nối với dây dẫn", "Không sáng, vì mạch thiếu nguồn điện"], 0, "Công tắc K đang mở nên mạch hở, không có dòng điện chạy qua đèn."),
  ],
  tf=[
   dict(q="Xét mạch điện đơn giản gồm pin, công tắc, bóng đèn và dây nối.", s=[
     T("Pin là nguồn điện của mạch.", True, "Pin cung cấp dòng điện cho mạch."), T("Khi công tắc mở, vẫn có dòng điện chạy qua bóng đèn.", False, "Công tắc mở thì mạch hở, không có dòng điện trong mạch."),
     T("Trong sơ đồ, bóng đèn được vẽ bằng vòng tròn có dấu chéo.", True, "Đó là kí hiệu quy ước của bóng đèn."), T("Chiều dòng điện được quy ước từ cực âm qua đèn tới cực dương của pin.", False, "Quy ước là từ cực dương, qua đèn, tới cực âm.")]),
   dict(q="Xét công dụng của các thiết bị điện.", s=[
     T("Chuông điện phát ra âm thanh khi có dòng điện chạy qua.", True, "Đó là công dụng của chuông điện."), T("Cầu dao tự động ngắt mạch khi dòng điện tăng quá mức.", True, "Nhờ đó các thiết bị điện không bị hỏng."),
     T("Cầu chì là nguồn điện dự phòng khi mất điện.", False, "Cầu chì không cung cấp điện, nó bảo vệ thiết bị."), T("Rơle dùng để đo dòng điện.", False, "Rơle điều khiển đóng, ngắt mạch điện.")])],
  es=[
   dict(q="Vẽ sơ đồ mạch điện gồm một pin, một công tắc đóng, một bóng đèn và dây nối. Vẽ mũi tên chỉ chiều dòng điện.", e=fig(M_DAY_DU) + "Mũi tên đi từ cực dương (vạch dài), qua bóng đèn và công tắc, tới cực âm (vạch ngắn)."),
   dict(q="Nêu một điểm giống nhau và một điểm khác nhau giữa cầu chì và cầu dao tự động.", e="Giống nhau: đều ngắt mạch khi dòng điện tăng quá mức để bảo vệ thiết bị.<br>Khác nhau: cầu chì đứt thì phải thay dây chì hoặc cầu chì mới; cầu dao tự động ngắt rồi thì đóng lại được sau khi đã khắc phục sự cố.")]),
 dict(id="khtn8-bai22-nc", subj="khtn", title="Bài tập vận dụng", level="Nâng cao", time=30, note="8 trắc nghiệm · 3 Đúng/Sai · 4 tự luận, có lời giải từng câu",
  mc=[
   C("Trong sơ đồ sau, dòng điện chạy qua bóng đèn Đ theo chiều nào?" + fig(mach(tren=[("den", 170, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 230, "K")])), ["Từ phải sang trái", "Không có dòng điện qua đèn", "Từ trái sang phải", "Lúc sang trái, lúc sang phải"], 2, "Cực dương ở bên trái của pin. Dòng điện ra khỏi cực dương, đi lên theo cạnh trái, qua đèn từ trái sang phải, rồi qua công tắc về cực âm."),
   C("Đèn trong mạch điện nào sau đây sáng? Biết pin còn điện và bóng đèn còn tốt.", [NHO(M_HO), NHO(mach(tren=[("den", 170, "Đ")], duoi=[("ctdong", 110, "K"), ("pin", 230, "")])), NHO(mach(tren=[("den", 170, "Đ")], duoi=[("ctdong", 170, "K")])), NHO(mach(tren=[("den", 170, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 230, "K")], dut=(300, 105)))], 1, "Mạch B kín và có pin nên đèn sáng. Mạch A có công tắc mở, mạch C không có nguồn điện, mạch D bị đứt dây ở bên phải."),
   C("Mạch gồm pin, công tắc, bóng đèn đã nối thành một vòng. Đóng công tắc nhưng đèn không sáng. Điều nào sau đây <b>không</b> thể là nguyên nhân?", ["Pin đã hết điện", "Dây tóc bóng đèn bị đứt", "Một chỗ nối dây bị lỏng", "Công tắc nằm sau bóng đèn tính theo chiều dòng điện"], 3, "Trong mạch một vòng, công tắc đặt trước hay sau bóng đèn đều đóng, ngắt được mạch. Ba trường hợp còn lại đều làm đèn không sáng."),
   C("Cầu chì trong nhà vừa bị đứt. Cách xử lí nào đúng?", ["Ngắt điện, tìm và khắc phục sự cố, rồi thay cầu chì đúng loại", "Thay bằng một đoạn dây đồng to cho khỏi đứt", "Nối tắt hai đầu cầu chì để dùng tạm", "Thay ngay cầu chì mới trong lúc vẫn có điện"], 0, "Dây đồng to hoặc nối tắt sẽ không tự ngắt khi dòng điện quá lớn, dễ gây cháy. Thay cầu chì khi còn điện có thể bị điện giật. Học sinh cần nhờ người lớn làm việc này."),
   C("Cầu dao tự động vừa ngắt. Bật lại thì nó ngắt tiếp ngay. Nhận định nào hợp lí nhất?", ["Nhà đang bị mất điện", "Cần giữ chặt cần gạt để nó không ngắt được", "Trong mạch có thể vẫn còn sự cố làm dòng điện quá lớn", "Bóng đèn trong nhà quá sáng"], 2, "Cầu dao tự động ngắt khi dòng điện tăng quá mức. Bật lại mà ngắt ngay thì nhiều khả năng sự cố vẫn còn, cần rút bớt thiết bị và nhờ người lớn hoặc thợ điện kiểm tra."),
   C("Nút nhấn của chuông cửa nên là loại nào để chuông chỉ kêu trong lúc khách đang nhấn?", ["Nút luôn đóng mạch", "Nút chỉ đóng mạch khi đang được nhấn", "Nút chỉ ngắt mạch khi đang được nhấn", "Nút không nối với mạch"], 1, "Khi nhấn, mạch kín, có dòng điện qua chuông nên chuông kêu. Khi thả tay, mạch hở nên chuông ngừng."),
   C("Một mạch gồm pin, công tắc đóng và bóng đèn dây tóc đang sáng. Nếu đảo ngược hai cực của pin thì", ["đèn không sáng, dòng điện mất", "đèn sáng gấp đôi", "đèn sáng, chiều dòng điện như cũ", "đèn vẫn sáng, dòng điện đổi chiều"], 3, "Mạch vẫn kín và vẫn có nguồn điện nên đèn dây tóc vẫn sáng. Hai cực đổi chỗ nên chiều dòng điện đổi ngược lại."),
   C("Tủ lạnh tự ngừng làm lạnh khi đủ lạnh và tự chạy lại khi nhiệt độ tăng. Việc đóng, ngắt mạch này do thiết bị nào thực hiện?", ["Rơle", "Cầu chì", "Chuông điện", "Vôn kế"], 0, "Rơle điều khiển đóng, ngắt mạch nhiều lần. Cầu chì chỉ đứt khi dòng điện quá lớn và phải thay mới."),
  ],
  tf=[
   dict(q="Cho sơ đồ mạch điện sau. Pin còn điện, hai bóng đèn còn tốt." + fig(M_2DEN), s=[
     T("Mạch gồm một nguồn điện, một công tắc và hai bóng đèn.", True, "Đúng như các kí hiệu trong sơ đồ."),
     T("Dòng điện chạy qua đèn Đ2 trước rồi tới đèn Đ1.", True, "Cực dương ở bên phải của pin, nên dòng điện đi lên theo cạnh phải, qua Đ2 rồi tới Đ1."),
     T("Tháo bóng đèn Đ1 ra khỏi mạch và để hở chỗ đó thì đèn Đ2 vẫn sáng.", False, "Mạch chỉ có một vòng. Hở ở vị trí Đ1 thì cả mạch hở, Đ2 cũng tắt."),
     T("Mở công tắc K thì cả hai đèn đều tắt.", True, "Mạch hở nên không có dòng điện qua đèn nào.")]),
   dict(q="Xét an toàn khi dùng điện trong gia đình.", s=[
     T("Có thể thay dây chì bị đứt bằng dây đồng to để không bị đứt nữa.", False, "Dây đồng to không đứt khi dòng điện quá lớn, thiết bị không còn được bảo vệ."),
     T("Cầu dao tự động thường lắp ngay sau nơi đường điện vào nhà.", True, "Lắp ở đó thì ngắt được điện của cả nhà khi có sự cố."),
     T("Trước khi thay cầu chì cần ngắt nguồn điện.", True, "Việc này tránh bị điện giật."),
     T("Đã có cầu dao tự động thì được chạm tay vào dây điện hở.", False, "Chạm vào dây điện hở rất nguy hiểm, dù mạch có thiết bị bảo vệ.")]),
   dict(q="Xét mạch điện của một chiếc đèn pin.", s=[
     T("Đèn pin có đủ nguồn điện, công tắc, bóng đèn và phần dẫn điện nối chúng.", True, "Đèn pin là một mạch điện đơn giản."),
     T("Dòng điện trong mạch đèn pin là dòng điện một chiều.", True, "Pin cung cấp dòng điện có chiều không đổi."),
     T("Bật công tắc đèn pin là làm cho mạch điện hở.", False, "Bật công tắc thì mạch kín nên đèn sáng."),
     T("Nếu các đầu tiếp xúc với pin bị gỉ, đèn có thể không sáng.", True, "Lớp gỉ dẫn điện kém, có thể làm mạch bị hở.")])],
  es=[
   dict(q="Vẽ sơ đồ mạch điện gồm một pin, một công tắc đóng và hai bóng đèn Đ1, Đ2 mắc liên tiếp trong cùng một vòng. Vẽ mũi tên chỉ chiều dòng điện.", e=fig(M_2DEN_MT) + "Dòng điện đi từ cực dương, lần lượt qua Đ1, Đ2, công tắc K rồi về cực âm. Em vẽ đổi vị trí các bộ phận vẫn đúng nếu mạch là một vòng kín và mũi tên đúng chiều."),
   dict(q="Một máy cắt giấy chỉ được hoạt động khi người dùng nhấn cùng lúc hai công tắc K1 và K2 bằng hai tay. Dùng một bóng đèn thay cho máy, em hãy vẽ sơ đồ mạch điện và giải thích.", e=fig(M_2CT) + "K1 và K2 nằm liên tiếp trong cùng một vòng với pin và đèn. Chỉ cần một công tắc mở thì mạch hở. Khi đóng cả hai, mạch mới kín và đèn sáng. Nhờ vậy hai tay người dùng luôn ở ngoài lưỡi cắt."),
   dict(q="Đèn bàn dùng pin của Lan không sáng. Lan có thêm một pin mới và một bóng đèn mới cùng loại. Hãy nêu các bước để Lan tìm ra bộ phận bị hỏng.", e="Bước 1: kiểm tra công tắc đã bật và các chỗ nối, chỗ tiếp xúc với pin đã chặt.<br>Bước 2: thay pin mới, giữ nguyên bóng. Đèn sáng thì pin cũ đã hết điện.<br>Bước 3: nếu vẫn không sáng, thay bóng mới. Đèn sáng thì bóng cũ đã hỏng.<br>Bước 4: nếu vẫn không sáng, có thể công tắc hoặc dây nối bị hỏng.<br>Mỗi lần chỉ thay một bộ phận để biết chính xác bộ phận nào hỏng."),
   dict(q="Vì sao nhiều nhà lắp cầu dao tự động riêng cho từng tầng, ngoài cầu dao tự động chung của cả nhà?", e="Khi một tầng có sự cố làm dòng điện tăng quá mức, cầu dao tự động của tầng đó ngắt mạch, các tầng khác vẫn có điện để dùng. Nhờ vậy cũng dễ biết sự cố nằm ở tầng nào. Khi cần sửa điện một tầng, chỉ phải ngắt điện tầng đó.")]),
]
