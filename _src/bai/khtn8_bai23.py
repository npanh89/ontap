# KHTN 8 (KNTT) - Bai 23. Tac dung cua dong dien: phieu hoc tap + bai tap
from mach import S, _sym, kh, mach, fig
KEY = "khtn8-bai23"

def _them(s, g): return s.replace("</svg>", g + "</svg>")
_chu = lambda x, y, t, c="#0f172a": f'<text x="{x}" y="{y}" font-size="14" font-weight="600" text-anchor="middle" fill="{c}" font-family="Arial">{t}</text>'
# TN tac dung nhiet: day sat AB vat cac manh giay
M_NHIET = _them(mach(duoi=[("pin", 90, "9 V"), ("ctdong", 170, "K"), ("dientro", 250, "R")]),
    '<path d="M100 45H240" stroke="#64748b" stroke-width="5"/>' + "".join(f'<path d="M{x} 42h16v30h-16z" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/>' for x in (122, 162, 202))
    + _chu(100, 32, "A") + _chu(240, 32, "B") + _chu(170, 92, "mảnh giấy", "#92400e"))
def led(pin="pin", ct="ctdong", den="led", w=340):
    return mach(tren=[(den, 110, "LED"), ("dientro", 230, "R")], duoi=[(pin, 110, ""), (ct, 230, "K")], w=w)
M_LED_T, M_LED_N = led(), led("pin-")
M_2LED = mach(tren=[("led", 110, "Đ1"), ("led-", 230, "Đ2")], duoi=[("pin", 80, ""), ("dientro", 170, "R"), ("ctdong", 260, "K")])
def binh(pin="pin", a="M", b="N", dd="dung dịch CuSO₄", w=340):
    """Dong dien chay qua dung dich: hai thoi a (trai), b (phai) nhung trong binh."""
    g = f'<path d="M130 105V80H50V40H300V80H220V105" {S}/>'
    for k, x, t in ((pin, 100, ""), ("ctdong", 175, "K"), ("den", 250, "Đ")):
        g += f'<g transform="translate({x} 40) rotate({180 if k == "pin-" else 0})"><rect x="-25" y="-4" width="50" height="8" fill="#fff"/>{_sym(k.rstrip("-"))}</g>' + (_chu(x, 18, t) if t else "")
    p, q = ("+", "−") if pin == "pin" else ("−", "+")
    g += _chu(85, 31, p) + _chu(115, 31, q)
    g += '<path d="M91 135H259V199H91Z" fill="#bfdbfe"/>' + f'<path d="M90 112V200H260V112" {S}/>'
    g += "".join(f'<rect x="{x}" y="103" width="14" height="80" fill="#475569"/>' for x in (123, 213)) + _chu(108, 128, a) + _chu(243, 128, b)
    return f'<svg viewBox="0 0 350 225" width="{w}" style="background:#fff;border-radius:10px;max-width:100%;height:auto" role="img">{g}{_chu(175, 218, dd)}</svg>'

hang = lambda rows: "".join(f'<div class="cd-row"><b>{t}</b>{{{i}}}</div>' for i, (t, _) in enumerate(rows))
N, P, H, L = "Tác dụng nhiệt", "Tác dụng phát sáng", "Tác dụng hóa học", "Tác dụng sinh lí"
CO, KHONG = "Có ích", "Không mong muốn"

# ---------- PHIEU HOC TAP ----------
PL = [("Ấm điện đun sôi nước", N), ("Đèn LED báo nguồn của ti vi", P), ("Mạ bạc cho chiếc thìa", H), ("Châm cứu bằng điện (điện châm)", L),
      ("Máy sấy tóc thổi ra khí nóng", N), ("Máy sốc điện cấp cứu tim", L), ("Tách đồng ra khỏi dung dịch copper(II) sulfate", H), ("Màn hình quảng cáo ghép từ các đèn LED", P)]
CI = [("Nồi cơm điện nóng lên khi nấu", CO), ("Quạt điện nóng lên khi chạy lâu", KHONG), ("Bàn là nóng lên khi cắm điện", CO), ("Máy khoan nóng lên khi khoan", KHONG), ("Dây dẫn nóng lên khi cắm nhiều thiết bị", KHONG)]
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="nh", loai="chon", ten="Hoạt động 1. Tác dụng nhiệt",
      de="Trong thí nghiệm sau, vài mảnh giấy nhỏ được vắt lên dây sắt AB. Đóng công tắc K một lúc. Chọn cụm từ thích hợp cho mỗi chỗ trống." + fig(M_NHIET),
      html="<p>a) Các mảnh giấy {0}.</p><p>b) Điều đó chứng tỏ khi có dòng điện chạy qua, dây sắt AB {1}.</p><p>c) Vậy dòng điện có tác dụng {2}.</p>"
           "<p>d) Bàn là, ấm điện, quạt sưởi hoạt động dựa trên tác dụng này. Đèn sợi đốt sáng được vì dây tóc {3}.</p>",
      dap=["ngả màu đen rồi cháy đứt", "nóng lên", "nhiệt", "nóng tới mức phát sáng"],
      ngan=[["ướt dần", "ngả màu đen rồi cháy đứt", "không thay đổi"], ["nóng lên", "lạnh đi", "dài ra rồi co lại"], ["hóa học", "sinh lí", "nhiệt"], ["được phủ một lớp sơn", "nóng tới mức phát sáng", "bị lạnh đi"]],
      ghi="Ghi nhớ: dòng điện chạy qua vật dẫn thông thường đều làm vật dẫn nóng lên. <b>An toàn:</b> thí nghiệm này có thể gây bỏng, cháy, em chỉ làm khi có thầy cô hướng dẫn."),
 dict(id="ps", loai="chon", ten="Hoạt động 2. Tác dụng phát sáng",
      de="Hai mạch điện dưới đây dùng cùng một đèn LED còn tốt, chỉ khác cách nối nguồn điện. Trong kí hiệu LED, hình tam giác chỉ chiều dòng điện đi qua được." + fig("<b>Mạch 1</b><br>" + M_LED_T) + fig("<b>Mạch 2</b><br>" + M_LED_N),
      html="<p>a) Ở mạch 1, đèn LED {0}.</p><p>b) Ở mạch 2, đèn LED {1}.</p><p>c) Đèn LED chỉ cho dòng điện đi qua theo {2}.</p>"
           "<p>d) Khi sáng, đèn LED ít nóng hơn đèn sợi đốt nên {3} điện hơn.</p>",
      dap=["sáng", "không sáng", "một chiều", "tiết kiệm"], ngan=[["không sáng", "sáng"], ["không sáng", "sáng"], ["cả hai chiều", "một chiều"], ["tốn", "tiết kiệm"]],
      ghi="Ghi nhớ: dòng điện có tác dụng phát sáng. Điện trở R mắc trong mạch để đèn LED không bị hỏng vì dòng điện quá lớn."),
 dict(id="hh", loai="chon", ten="Hoạt động 3. Tác dụng hóa học",
      de="Hai thỏi than M, N được nhúng vào dung dịch copper(II) sulfate rồi nối vào mạch điện như hình. Đóng công tắc K, vài phút sau nhấc hai thỏi than ra quan sát." + fig(binh()),
      html="<p>a) Bóng đèn Đ {0}, chứng tỏ dung dịch copper(II) sulfate {1}.</p><p>b) Thỏi than {2} nối với cực âm của nguồn điện. Thỏi than này được phủ một lớp màu {3}, đó là {4}.</p>"
           "<p>c) Dòng điện đã tách đồng ra khỏi dung dịch, vậy dòng điện có tác dụng {5}.</p>",
      dap=["sáng", "dẫn điện", "N", "đỏ gạch", "đồng", "hóa học"],
      ngan=[["sáng", "không sáng"], ["dẫn điện", "không dẫn điện"], ["M", "N"], ["xanh lam", "trắng bạc", "đỏ gạch"], ["than", "đồng", "sắt"], ["nhiệt", "hóa học", "sinh lí"]],
      ghi="Ghi nhớ: tác dụng hóa học của dòng điện được dùng để mạ kim loại. Vật cần mạ nối với cực âm của nguồn điện."),
 dict(id="sl", loai="chon", ten="Hoạt động 4. Tác dụng sinh lí", de="Chọn cụm từ thích hợp cho mỗi chỗ trống.",
      html="<p>a) Cơ thể người {0} nên chạm vào nguồn điện trong nhà thì có dòng điện chạy qua người.</p><p>b) Dòng điện đi qua cơ thể có thể làm các cơ {1}, tim {2}, gây ngạt thở và {3}.</p>"
           "<p>c) Trong y học, dòng điện {4} được dùng để chữa một số bệnh, ví dụ {5}.</p>",
      dap=["dẫn điện", "co giật", "ngừng đập", "tê liệt thần kinh", "thích hợp", "điện châm"],
      ngan=[["dẫn điện", "không dẫn điện"], ["to khỏe hơn", "co giật"], ["ngừng đập", "khỏe hơn"], ["tê liệt thần kinh", "tăng chiều cao"], ["càng lớn càng tốt", "thích hợp"], ["điện châm", "mạ điện"]],
      ghi="Ghi nhớ: dòng điện có tác dụng sinh lí. Không được tự thử dòng điện lên cơ thể mình hoặc người khác."),
 dict(phan="II. Luyện tập", id="b1", loai="chon", ten="Bài 1. Đó là tác dụng nào?", de="Mỗi trường hợp sau chủ yếu dựa trên tác dụng nào của dòng điện?", html=hang(PL), dap=[d for _, d in PL], ngan=[N, P, H, L]),
 dict(id="b2", loai="chon", ten="Bài 2. Tác dụng nhiệt có ích hay không mong muốn?", de="Trong mỗi trường hợp, sự nóng lên do dòng điện là có ích hay không mong muốn?", html=hang(CI), dap=[d for _, d in CI], ngan=[CO, KHONG],
      ghi="Lưu ý: khi sự nóng lên không phải là mục đích sử dụng, một phần điện năng bị hao phí và thiết bị dễ hỏng."),
 dict(id="b3", loai="viet", ten="Bài 3. Đèn LED và đèn sợi đốt", de="Vì sao hiện nay người ta thường dùng đèn LED thay cho đèn sợi đốt để thắp sáng? Nêu ít nhất hai lí do.", o=True,
      mau="1. Đèn sợi đốt phải nóng lên rất nhiều mới phát sáng, phần lớn điện năng biến thành nhiệt nên bị hao phí. Đèn LED ít nóng hơn nên với cùng độ sáng thì tốn ít điện hơn.<br>2. Đèn LED bền, dùng được lâu hơn đèn sợi đốt.<br>3. Đèn LED ít tỏa nhiệt nên phòng đỡ nóng, giảm nguy cơ bỏng khi chạm phải."),
 dict(id="b4", loai="viet", ten="Bài 4. Mạ đồng cho chìa khóa", de="Bạn Hà muốn mạ một lớp đồng lên chiếc chìa khóa bằng sắt. Hà có nguồn điện một chiều, một thanh đồng, dây nối và bình đựng dung dịch copper(II) sulfate. Theo em, chìa khóa và thanh đồng được nối với cực nào của nguồn điện? Đồng sẽ bám vào đâu?", o=True,
      mau="Chìa khóa là vật cần mạ nên nối với cực âm, thanh đồng nối với cực dương. Cả hai được nhúng trong dung dịch, không chạm nhau. Khi có dòng điện chạy qua, đồng bám lên chìa khóa thành một lớp màu đỏ gạch."),
 dict(phan="III. Vận dụng", id="vd", loai="viet", ten="Bài 5. An toàn điện quanh em", de="a) Vì sao khi trời mưa bão, em không được đến gần dây điện bị đứt rơi xuống đường?<br>b) Nêu ba việc em cần làm để dùng điện an toàn ở nhà.", o=True,
      mau="a) Dây điện đứt có thể vẫn còn điện. Nước mưa và mặt đất ướt dẫn điện nên dòng điện có thể truyền tới người đứng gần, gây điện giật rất nguy hiểm. Em cần tránh xa, báo cho mọi người và nhờ người lớn gọi cơ quan điện lực.<br>b) Ví dụ: không chạm vào ổ điện, thiết bị điện khi tay ướt; không dùng dây điện bị hở, báo người lớn thay; không cắm nhiều thiết bị vào cùng một ổ; rút phích cắm khi lau chùi thiết bị; không vừa dùng vừa sạc điện thoại."),
]

# ---------- BAI TAP ----------
C, T = lambda q, o, a, e: dict(q=q, o=o, a=a, e=e), lambda t, a, e: dict(t=t, a=a, e=("Đúng. " if a else "Sai. ") + e)
W = 230
BAI_TAP = [
 dict(id="khtn8-bai23-cb", subj="khtn", title="Bài tập cơ bản", level="Cơ bản", time=30, note="16 trắc nghiệm · 3 Đúng/Sai · 3 tự luận, có lời giải từng câu",
  mc=[
   C("Khi bàn là được cắm điện, mặt bàn là nóng lên. Đó là nhờ tác dụng nào của dòng điện?", ["Tác dụng hóa học", "Tác dụng nhiệt", "Tác dụng sinh lí", "Tác dụng phát sáng"], 1, "Dòng điện chạy qua dây đốt nóng của bàn là làm nó nóng lên. Đó là tác dụng nhiệt."),
   C("Thiết bị nào sau đây hoạt động chủ yếu dựa trên tác dụng nhiệt của dòng điện?", ["Quạt sưởi", "Đèn LED", "Chuông điện", "Máy tính cầm tay"], 0, "Quạt sưởi có dây đốt nóng. Dòng điện làm dây nóng lên, quạt thổi khí nóng ra phòng."),
   C("Bóng đèn sợi đốt phát sáng khi có dòng điện chạy qua vì", ["khí trong bóng đèn bị cháy", "vỏ thủy tinh tự phát ra ánh sáng", "dây tóc bị nóng chảy", "dây tóc nóng tới nhiệt độ rất cao nên phát sáng"], 3, "Dòng điện làm dây tóc nóng lên tới nhiệt độ rất cao. Khi đó dây tóc phát sáng nhưng không nóng chảy."),
   C("Đèn LED có đặc điểm nào sau đây?", ["Sáng dù nối với nguồn điện theo chiều nào", "Chỉ sáng khi được đun nóng", "Chỉ cho dòng điện đi qua theo một chiều", "Tự sáng khi không có dòng điện"], 2, "Đèn LED là đi-ốt phát quang, chỉ cho dòng điện đi qua theo một chiều. Mắc ngược chiều thì đèn không sáng."),
   C("Kí hiệu nào sau đây biểu diễn đèn LED?", [kh("den"), kh("led"), kh("diot"), kh("dientro")], 1, "Kí hiệu LED giống kí hiệu đi-ốt, có thêm hai mũi tên chỉ ánh sáng phát ra."),
   C("Cho dòng điện chạy qua dung dịch copper(II) sulfate bằng hai thỏi than. Sau vài phút, thỏi than nối với cực âm được phủ một lớp", ["màu xanh lam", "màu trắng bạc", "màu vàng", "màu đỏ gạch"], 3, "Dòng điện tách đồng ra khỏi dung dịch, đồng bám vào thỏi than nối với cực âm tạo thành lớp màu đỏ gạch."),
   C("Hiện tượng đồng được tách ra khỏi dung dịch copper(II) sulfate khi có dòng điện chạy qua chứng tỏ dòng điện có", ["tác dụng hóa học", "tác dụng sinh lí", "tác dụng phát sáng", "tác dụng nhiệt"], 0, "Có chất mới được tạo ra (đồng) nên đây là tác dụng hóa học."),
   C("Ứng dụng nào sau đây dựa trên tác dụng hóa học của dòng điện?", ["Đun nước bằng ấm điện", "Thắp sáng bằng đèn LED", "Mạ vàng cho đồ trang sức", "Chữa bệnh bằng điện châm"], 2, "Mạ điện dùng dòng điện để tách kim loại ra khỏi dung dịch và phủ lên vật cần mạ."),
   C("Dòng điện chạy qua cơ thể người làm các cơ co giật. Đó là", ["tác dụng nhiệt", "tác dụng sinh lí", "tác dụng phát sáng", "tác dụng hóa học"], 1, "Tác dụng của dòng điện lên cơ thể người và động vật gọi là tác dụng sinh lí."),
   C("Việc nào sau đây ứng dụng tác dụng sinh lí của dòng điện?", ["Nấu cơm bằng nồi cơm điện", "Sấy tóc bằng máy sấy", "Mạ kẽm cho ống thép", "Dùng máy sốc điện để cấp cứu tim"], 3, "Máy sốc điện cho dòng điện thích hợp chạy qua cơ thể trong thời gian rất ngắn để giúp tim đập lại bình thường."),
   C("Trong thí nghiệm sau, đóng công tắc K một lúc thì các mảnh giấy vắt trên dây sắt AB sẽ" + fig(M_NHIET), ["ngả màu đen rồi cháy đứt", "sáng lên như đèn LED", "bị phủ một lớp đồng", "không có gì thay đổi"], 0, "Dòng điện làm dây sắt nóng lên, giấy tiếp xúc với dây nên bị nóng, ngả màu đen rồi cháy đứt."),
   C("Trường hợp nào sau đây tác dụng nhiệt của dòng điện là <b>không</b> mong muốn?", ["Bếp điện nóng lên", "Lò nướng điện nóng lên", "Động cơ quạt điện nóng lên", "Nồi cơm điện nóng lên"], 2, "Quạt điện dùng để tạo gió. Động cơ nóng lên làm hao phí điện năng và dễ hỏng quạt."),
   C("Đèn báo nguồn nhỏ màu đỏ trên ti vi thường là", ["đèn sợi đốt", "đèn LED", "dây đốt nóng", "cầu chì"], 1, "Đèn báo nguồn thường dùng đèn LED vì nhỏ, bền và tốn ít điện."),
   C("Muốn mạ bạc cho một chiếc thìa, chiếc thìa phải được nối với", ["cực dương của nguồn điện", "cả hai cực của nguồn điện", "không cực nào", "cực âm của nguồn điện"], 3, "Kim loại tách ra từ dung dịch bám vào vật nối với cực âm, nên vật cần mạ được nối với cực âm."),
   C("Việc làm nào sau đây an toàn khi sử dụng điện?", ["Rút phích cắm trước khi lau quạt điện", "Cắm phích điện khi tay còn ướt", "Phơi quần áo lên dây dẫn điện", "Chạm vào dây điện bị hở để thử có điện không"], 0, "Rút phích cắm thì thiết bị không còn nối với nguồn điện nên lau chùi an toàn. Ba việc còn lại đều có thể gây điện giật."),
   C("Bài học nêu bốn tác dụng của dòng điện là", ["nhiệt, phát sáng, phát âm, sinh lí", "nhiệt, hóa học, bay hơi, sinh lí", "nhiệt, phát sáng, hóa học, sinh lí", "phát sáng, hóa học, nóng chảy, sinh lí"], 2, "Bốn tác dụng đã học trong bài là tác dụng nhiệt, phát sáng, hóa học và sinh lí."),
  ],
  tf=[
   dict(q="Xét tác dụng nhiệt của dòng điện.", s=[
     T("Dòng điện chạy qua dây dẫn thông thường làm dây dẫn nóng lên.", True, "Đó là tác dụng nhiệt của dòng điện."), T("Tác dụng nhiệt của dòng điện lúc nào cũng có ích.", False, "Ở quạt điện, máy khoan, sự nóng lên gây hao phí điện năng."),
     T("Ấm điện, bàn là, nồi cơm điện đều dựa trên tác dụng nhiệt.", True, "Cả ba đều có bộ phận đốt nóng bằng dòng điện."), T("Dây tóc bóng đèn sợi đốt phát sáng khi còn nguội.", False, "Dây tóc phải nóng tới nhiệt độ rất cao mới phát sáng.")]),
   dict(q="Xét thí nghiệm cho dòng điện chạy qua dung dịch copper(II) sulfate." + fig(binh()), s=[
     T("Bóng đèn sáng chứng tỏ dung dịch dẫn điện.", True, "Đèn sáng nghĩa là có dòng điện chạy trong toàn mạch, kể cả qua dung dịch."), T("Thỏi than M nối với cực dương của nguồn điện.", True, "M ở phía bên trái, nối với cực có dấu +."),
     T("Đồng bám vào thỏi than M.", False, "Đồng bám vào thỏi than nối với cực âm, là thỏi N."), T("Lớp đồng bám trên thỏi than có màu đỏ gạch.", True, "Đó là màu của đồng.")]),
   dict(q="Xét tác dụng sinh lí của dòng điện.", s=[
     T("Dòng điện chạy qua cơ thể có thể làm tim ngừng đập.", True, "Vì thế điện giật rất nguy hiểm."), T("Cơ thể người không dẫn điện.", False, "Cơ thể người dẫn điện nên mới bị điện giật."),
     T("Mọi dòng điện chạy qua cơ thể đều chữa được bệnh.", False, "Chỉ dòng điện thích hợp, do người có chuyên môn thực hiện, mới dùng để chữa bệnh."), T("Điện châm là ứng dụng tác dụng sinh lí của dòng điện.", True, "Dòng điện nhỏ, thích hợp tác động lên các huyệt trên cơ thể.")])],
  es=[
   dict(q="Kể tên bốn tác dụng của dòng điện đã học trong bài. Với mỗi tác dụng, nêu một ứng dụng.", e="– Tác dụng nhiệt: ấm điện, bàn là.<br>– Tác dụng phát sáng: đèn LED chiếu sáng, đèn báo.<br>– Tác dụng hóa học: mạ kim loại.<br>– Tác dụng sinh lí: điện châm, máy sốc điện cấp cứu tim.<br>Em nêu ứng dụng khác vẫn đúng nếu phù hợp với từng tác dụng."),
   dict(q="Nêu hai thiết bị điện mà tác dụng nhiệt là có ích và hai thiết bị mà tác dụng nhiệt là không mong muốn.", e="Có ích: nồi cơm điện, bàn là (hoặc ấm điện, lò nướng, quạt sưởi).<br>Không mong muốn: quạt điện, máy khoan (hoặc máy tính, ti vi, điện thoại). Các thiết bị này nóng lên làm hao phí điện năng."),
   dict(q="Bạn An lắp mạch gồm pin, công tắc, điện trở và đèn LED. Các chỗ nối đều chắc chắn, pin và đèn còn tốt. An đóng công tắc nhưng đèn không sáng. Vì sao? An cần làm gì?", e="Có thể An đã mắc đèn LED ngược chiều. Đèn LED chỉ cho dòng điện đi qua theo một chiều nên khi mắc ngược thì không có dòng điện chạy qua và đèn không sáng. An cần đảo lại hai chân của đèn LED, hoặc đảo hai cực của pin.")]),
 dict(id="khtn8-bai23-ud", subj="khtn", title="Ứng dụng và an toàn điện", level="Cơ bản", time=30, note="14 trắc nghiệm · 3 Đúng/Sai · 3 tự luận, có lời giải từng câu",
  mc=[
   C("Dãy thiết bị nào sau đây đều hoạt động dựa trên tác dụng nhiệt của dòng điện?", ["Ấm điện, quạt điện, đèn LED", "Bàn là, điện thoại, máy bơm nước", "Nồi cơm điện, bàn là, máy nước nóng", "Quạt sưởi, tủ lạnh, ti vi"], 2, "Nồi cơm điện, bàn là, máy nước nóng đều cần dòng điện làm nóng một bộ phận của thiết bị."),
   C("Máy sấy tóc vừa có dây đốt nóng vừa có quạt. Luồng khí thổi ra nóng là nhờ", ["tác dụng nhiệt của dòng điện trong dây đốt nóng", "quạt quay nhanh làm không khí tự nóng", "tác dụng hóa học của dòng điện", "tác dụng sinh lí của dòng điện"], 0, "Dòng điện làm dây đốt nóng lên, quạt thổi không khí đi qua dây nên khí thổi ra nóng."),
   C("Khi dòng điện tăng quá mức, dây chì trong cầu chì nóng chảy và đứt, ngắt mạch điện. Cầu chì hoạt động dựa trên", ["tác dụng phát sáng", "tác dụng hóa học", "tác dụng sinh lí", "tác dụng nhiệt"], 3, "Dòng điện làm dây chì nóng lên. Dòng điện quá lớn thì dây nóng tới mức chảy ra và đứt."),
   C("Khi sạc acquy, dòng điện làm các chất trong acquy biến đổi thành chất khác. Đây là tác dụng nào của dòng điện?", ["Tác dụng phát sáng", "Tác dụng hóa học", "Tác dụng sinh lí", "Tác dụng nhiệt"], 1, "Có sự biến đổi chất này thành chất khác nên đó là tác dụng hóa học."),
   C("Người ta mạ crom cho vành xe đạp nhằm mục đích chính nào?", ["Giúp vành xe dẫn điện", "Làm xe nặng hơn", "Chống gỉ và làm đẹp", "Làm vành xe nóng lên khi chạy"], 2, "Lớp mạ ngăn vành xe tiếp xúc với không khí và nước nên lâu gỉ, đồng thời sáng đẹp."),
   C("Vì sao đèn LED tiết kiệm điện hơn đèn sợi đốt khi sáng như nhau?", ["Đèn LED tỏa nhiệt ít hơn nên hao phí ít hơn", "Đèn LED không cần dòng điện", "Đèn LED có vỏ to hơn", "Đèn LED nóng hơn nên sáng hơn"], 0, "Ở đèn sợi đốt, phần lớn điện năng biến thành nhiệt. Đèn LED tỏa nhiệt ít hơn nên cần ít điện năng hơn."),
   C("Thấy một người đang bị điện giật do chạm vào dây điện hở, việc <b>đầu tiên</b> cần làm là", ["dùng tay kéo người đó ra ngay", "tạt nước vào người đó", "chờ người đó tự buông tay", "ngắt nguồn điện"], 3, "Phải ngắt nguồn điện trước. Kéo bằng tay không thì người cứu cũng bị điện giật, còn nước làm tăng nguy hiểm."),
   C("Không ngắt được nguồn điện, muốn tách dây điện hở ra khỏi người bị nạn thì nên dùng", ["thanh sắt", "cây gậy gỗ khô", "cành cây còn ướt", "tay không"], 1, "Gỗ khô là vật cách điện. Thanh sắt, cành cây ướt và tay người đều dẫn điện. Em nên gọi người lớn hỗ trợ ngay."),
   C("Vì sao không nên bật công tắc điện khi tay đang ướt?", ["Nước làm công tắc bị lạnh", "Nước làm đèn sáng yếu", "Nước bẩn dẫn điện nên dễ bị điện giật", "Nước làm hết điện trong mạch"], 2, "Nước dùng hằng ngày và mồ hôi có lẫn các chất tan nên dẫn điện. Nước lọt vào công tắc có thể truyền điện sang tay."),
   C("Cắm bếp điện, ấm điện, lò nướng vào cùng một ổ cắm kéo dài có thể gây cháy vì", ["dây dẫn của ổ cắm nóng lên quá mức", "các thiết bị phát sáng quá mạnh", "dây dẫn bị phủ một lớp kim loại", "các thiết bị bị mất điện"], 0, "Dòng điện trong dây của ổ cắm rất lớn. Do tác dụng nhiệt, dây nóng lên quá mức, vỏ nhựa có thể chảy và gây cháy."),
   C("Các đèn trong cột đèn giao thông hiện nay phần lớn là đèn LED. Lí do nào sau đây <b>không</b> đúng?", ["Đèn LED bền", "Đèn LED tốn ít điện", "Đèn LED sáng rõ, có nhiều màu", "Đèn LED sáng được khi không có dòng điện"], 3, "Đèn LED chỉ sáng khi có dòng điện chạy qua đúng chiều. Ba lí do còn lại đều đúng."),
   C("Dây điện trong nhà được bọc nhựa bên ngoài lõi đồng để", ["dây sáng hơn", "ngăn dòng điện truyền sang người chạm vào dây", "dòng điện chạy nhanh hơn", "lõi đồng nóng hơn"], 1, "Nhựa là chất cách điện. Vỏ nhựa bị nứt, hở thì phải thay dây để tránh điện giật."),
   C("Thiết bị nào sau đây dùng dòng điện để làm chín thức ăn nhờ dây đốt nóng?", ["Tủ lạnh", "Máy xay sinh tố", "Máy đánh trứng", "Lò nướng điện"], 3, "Dây đốt nóng của lò nướng nóng đỏ khi có dòng điện chạy qua, làm chín thức ăn."),
   C("Hành động nào sau đây đúng khi thấy dây điện đứt rơi xuống đường ngập nước?", ["Lội qua thật nhanh", "Nhặt dây điện bỏ sang bên đường", "Đứng xa, cảnh báo mọi người và báo điện lực", "Lấy cây sắt gạt dây điện đi"], 2, "Dây có thể vẫn còn điện, nước ngập dẫn điện nên vùng xung quanh rất nguy hiểm. Phải đứng xa và báo người có trách nhiệm."),
  ],
  tf=[
   dict(q="Xét việc mạ đồng cho một chiếc thìa sắt.", s=[
     T("Chiếc thìa được nối với cực âm của nguồn điện.", True, "Kim loại bám vào vật nối với cực âm."), T("Thìa và thanh đồng được nhúng trong dung dịch muối của đồng, ví dụ copper(II) sulfate.", True, "Muốn mạ kim loại nào thì dùng dung dịch muối của kim loại đó."),
     T("Mạ điện là ứng dụng của tác dụng sinh lí.", False, "Đó là ứng dụng của tác dụng hóa học."), T("Không cần dòng điện chạy qua dung dịch thì việc mạ điện vẫn diễn ra.", False, "Mạ điện cần dòng điện để đưa kim loại từ dung dịch bám vào thìa.")]),
   dict(q="Xét an toàn điện trong gia đình có em nhỏ.", s=[
     T("Nên dùng nắp che ổ điện ở vị trí thấp.", True, "Trẻ nhỏ không thể đưa tay hoặc vật kim loại vào ổ điện."), T("Có thể dùng băng giấy để quấn chỗ dây điện bị hở.", False, "Giấy dễ rách, dễ cháy và dẫn điện khi ẩm. Phải thay dây hoặc dùng băng cách điện."),
     T("Nên rút phích cắm bằng cách cầm vào phích, không giật dây.", True, "Giật dây dễ làm dây đứt, hở lõi đồng."), T("Vừa sạc điện thoại vừa dùng là hoàn toàn an toàn.", False, "Máy và bộ sạc có thể nóng lên nhiều. Bộ sạc kém chất lượng có thể gây điện giật, cháy nổ.")]),
   dict(q="Xét đèn sợi đốt và đèn LED cùng dùng để thắp sáng.", s=[
     T("Cả hai loại đèn đều cần có dòng điện chạy qua mới sáng.", True, "Không có dòng điện thì cả hai đều tắt."), T("Chạm vào đèn sợi đốt đang sáng dễ bị bỏng.", True, "Đèn sợi đốt tỏa nhiều nhiệt."),
     T("Dây tóc của đèn LED nóng đỏ khi đèn sáng.", False, "Đèn LED không có dây tóc."), T("Thay đèn sợi đốt bằng đèn LED có cùng độ sáng thì giảm được tiền điện.", True, "Đèn LED tốn ít điện năng hơn.")])],
  es=[
   dict(q="Trong một tháng (30 ngày), mỗi ngày nhà Bình thắp một bóng đèn 5 giờ. Mỗi giờ đèn sợi đốt tiêu thụ 0,06 kWh, đèn LED sáng tương đương tiêu thụ 0,009 kWh. Giả sử giá điện là 2 500 đồng/kWh. Thay đèn sợi đốt bằng đèn LED thì mỗi tháng nhà Bình bớt được bao nhiêu tiền điện?",
        e="Thời gian thắp đèn: 30 · 5 = 150 (giờ).<br>Đèn sợi đốt tiêu thụ: 150 · 0,06 = 9 (kWh).<br>Đèn LED tiêu thụ: 150 · 0,009 = 1,35 (kWh).<br>Điện năng tiết kiệm được: 9 − 1,35 = 7,65 (kWh).<br>Số tiền bớt được: 7,65 · 2 500 = 19 125 (đồng)."),
   dict(q="Nêu các bước em cần làm khi phát hiện một bạn bị điện giật ở lớp học.", e="Bước 1: hô to gọi thầy cô, người lớn tới giúp.<br>Bước 2: ngắt cầu dao hoặc rút phích cắm. Không chạm tay vào người bị nạn khi chưa ngắt điện.<br>Bước 3: nếu không ngắt được điện, người lớn đứng ở chỗ khô, dùng vật cách điện khô như gậy gỗ, ống nhựa để gạt dây điện ra.<br>Bước 4: gọi cấp cứu 115. Nếu nạn nhân ngừng thở, ngừng tim, người biết cách sơ cứu tiến hành hô hấp nhân tạo, ép tim trong lúc chờ."),
   dict(q="Vì sao dây đốt nóng của bếp điện rất nóng, còn dây dẫn nối bếp với ổ điện thì chỉ hơi ấm, dù cùng có dòng điện chạy qua?", e="Dây đốt nóng làm bằng vật liệu cản trở dòng điện nhiều nên khi có dòng điện chạy qua, nó tỏa ra rất nhiều nhiệt. Dây dẫn có lõi đồng, dẫn điện tốt, ít cản trở dòng điện nên tỏa ít nhiệt. Nhờ vậy nhiệt tập trung ở bếp, còn dây dẫn không bị nóng quá mức.")]),
 dict(id="khtn8-bai23-nc", subj="khtn", title="Bài tập vận dụng", level="Nâng cao", time=35, note="10 trắc nghiệm · 3 Đúng/Sai · 5 tự luận, có lời giải từng câu",
  mc=[
   C("Đèn LED trong mạch điện nào sau đây sáng? Biết pin và đèn còn tốt.", [led(den="led-", w=W), led("pin-", w=W), led(w=W), led(ct="ctmo", w=W)], 2, "Ở mạch C, công tắc đóng và dòng điện từ cực dương đi qua LED từ trái sang phải, đúng chiều tam giác. Mạch A và B có LED mắc ngược so với chiều dòng điện, mạch D có công tắc mở."),
   C("Trong hình sau, sau vài phút đóng công tắc K, đồng bám vào thỏi than nào?" + fig(binh("pin-")), ["Thỏi N", "Cả hai thỏi", "Không thỏi nào", "Thỏi M"], 3, "Cực âm của nguồn ở bên trái nên thỏi M nối với cực âm. Đồng bám vào thỏi nối với cực âm."),
   C("Nhiệt độ nóng chảy của một số kim loại: chì 327 °C, đồng 1 085 °C, sắt 1 538 °C, vonfram 3 422 °C. Khi sáng, dây tóc đèn sợi đốt nóng khoảng 2 500 °C. Kim loại nào dùng làm được dây tóc?", ["Đồng", "Vonfram", "Chì", "Sắt"], 1, "Chỉ vonfram có nhiệt độ nóng chảy cao hơn 2 500 °C. Ba kim loại còn lại đều bị chảy trước khi đạt nhiệt độ này."),
   C("Vẫn dùng số liệu nhiệt độ nóng chảy: chì 327 °C, đồng 1 085 °C, sắt 1 538 °C, vonfram 3 422 °C. Vì sao dây chảy của cầu chì có thể làm bằng chì mà không làm bằng vonfram?", ["Chì nóng chảy ở nhiệt độ thấp nên đứt sớm khi dòng điện quá lớn", "Chì không dẫn điện nên ngăn được dòng điện quá lớn chạy qua", "Vonfram không bị nóng lên khi có dòng điện lớn chạy qua", "Chì phát sáng mạnh hơn vonfram nên dễ nhận ra sự cố"], 0, "Cầu chì cần đứt nhanh khi dòng điện tăng quá mức. Chì nóng chảy ở nhiệt độ thấp nên phù hợp."),
   C("Bạn Minh nhúng hai đầu dây nối với pin vào một cốc chất lỏng. Mạch có một đèn nhỏ mắc cùng vòng. Đèn không sáng khi cốc chứa nước cất, nhưng sáng khi hòa nhiều muối ăn vào. Kết luận nào đúng?", ["Nước cất dẫn điện tốt hơn dung dịch muối ăn trong cốc", "Muối ăn là nguồn điện, làm cho pin có thêm điện để đèn sáng", "Đèn sáng do tác dụng sinh lí của dòng điện lên nước muối", "Dung dịch muối ăn dẫn điện tốt, nước cất hầu như không dẫn điện"], 3, "Đèn sáng khi mạch có dòng điện đủ lớn. Hòa muối vào thì chất lỏng trong cốc dẫn điện tốt nên đèn sáng."),
   C("Trong mạch có đèn sợi đốt và đèn LED cùng sáng, bạn Hoa đảo hai cực của pin. Hai đèn nằm trên hai mạch riêng, mỗi mạch một pin. Hiện tượng nào xảy ra?", ["Cả hai đèn đều tắt", "Cả hai đèn vẫn sáng", "Đèn sợi đốt vẫn sáng, đèn LED tắt", "Đèn sợi đốt tắt, đèn LED vẫn sáng"], 2, "Dây tóc nóng lên khi có dòng điện theo chiều nào cũng được nên đèn sợi đốt vẫn sáng. Đèn LED chỉ cho dòng điện đi theo một chiều nên tắt."),
   C("Khi điện thoại đang sạc, bộ sạc và pin điện thoại nóng lên. Nhận xét nào đúng?", ["Có tác dụng nhiệt không mong muốn, kèm theo tác dụng hóa học trong pin", "Có tác dụng sinh lí có ích, kèm theo tác dụng phát sáng trong pin", "Dòng điện chỉ làm pin nóng lên, không gây ra tác dụng nào khác", "Chỉ có tác dụng phát sáng của màn hình điện thoại"], 0, "Các chất trong pin biến đổi khi sạc (tác dụng hóa học). Sự nóng lên là tác dụng nhiệt, làm hao phí điện năng."),
   C("Muốn lớp đồng mạ trên một chiếc móc khóa dày hơn, cách nào hợp lí?", ["Đổi móc khóa sang cực dương", "Kéo dài thời gian mạ", "Mở công tắc sớm hơn", "Thay dung dịch bằng nước cất"], 1, "Dòng điện chạy càng lâu thì lượng đồng bám vào móc khóa càng nhiều. Đổi sang cực dương thì đồng không bám vào móc khóa."),
   C("Khi thợ điện sửa đường dây, họ đi ủng cao su và đeo găng cách điện. Việc này nhằm", ["làm dây điện nguội đi", "tăng dòng điện trong dây", "giữ ấm cho tay chân", "ngăn dòng điện chạy qua cơ thể"], 3, "Cao su cách điện. Không có dòng điện chạy qua cơ thể thì không xảy ra tác dụng sinh lí nguy hiểm."),
   C("Một chiếc quạt điện đang chạy thì bị kẹt cánh, động cơ nóng lên rất nhanh và có mùi khét. Cách xử lí đúng là", ["tăng tốc độ quạt cho cánh quay lại", "dùng tay đẩy cánh quạt khi còn cắm điện", "tắt quạt, rút phích cắm rồi nhờ người lớn kiểm tra", "đổ nước vào động cơ cho nguội"], 2, "Động cơ nóng quá mức có thể gây cháy. Cần ngắt điện trước khi làm bất cứ việc gì khác, và không đổ nước vào thiết bị điện."),
  ],
  tf=[
   dict(q="Cho mạch điện sau. Pin đủ mạnh, hai đèn LED còn tốt." + fig(M_2LED), s=[
     T("Đèn Đ1 được mắc đúng chiều dòng điện.", True, "Dòng điện do pin tạo ra có chiều đi từ trái sang phải ở nhánh trên, đúng chiều tam giác của Đ1."),
     T("Khi K đóng, đèn Đ1 sáng còn Đ2 tắt.", False, "Hai đèn nằm trên cùng một vòng. Đ2 mắc ngược nên chặn dòng điện, cả hai đèn đều tắt."),
     T("Đảo hai cực của pin thì cả hai đèn vẫn tắt.", True, "Khi đó Đ2 đúng chiều nhưng Đ1 lại bị ngược."),
     T("Giữ nguyên pin, đảo hai chân của Đ2 thì cả hai đèn đều sáng.", True, "Lúc này cả hai đèn đều cho dòng điện đi qua.")]),
   dict(q="Một nhóm học sinh cho dòng điện chạy qua dung dịch copper(II) sulfate và cân thỏi than nối với cực âm (đã làm khô): lúc đầu 25,0 g; sau 10 phút 25,2 g; sau 20 phút 25,4 g; sau 30 phút 25,6 g.", s=[
     T("Khối lượng thỏi than tăng vì có đồng bám vào.", True, "Đồng tách ra khỏi dung dịch bám vào thỏi than nối với cực âm."), T("Trong 30 phút, có 0,6 g đồng bám vào thỏi than.", True, "25,6 − 25,0 = 0,6 (g)."),
     T("Mỗi 10 phút, khối lượng thỏi than tăng 0,4 g.", False, "Mỗi 10 phút khối lượng tăng 0,2 g."), T("Nếu khối lượng tiếp tục tăng đều thì sau 50 phút, thỏi than nặng 26,0 g.", True, "Sau 50 phút tăng 5 · 0,2 = 1,0 (g), thỏi than nặng 25,0 + 1,0 = 26,0 (g).")]),
   dict(q="Xét các tác dụng của dòng điện trong đời sống.", s=[
     T("Một dòng điện có thể gây ra nhiều tác dụng cùng lúc.", True, "Ví dụ dòng điện qua đèn sợi đốt vừa làm dây tóc nóng lên vừa làm đèn phát sáng."), T("Bác sĩ có thể dùng dòng điện lớn tùy ý để chữa bệnh.", False, "Dòng điện phải thích hợp, nếu không sẽ gây nguy hiểm cho người bệnh."),
     T("Ấm điện cạn nước mà vẫn cắm điện thì có thể bị cháy hỏng.", True, "Không còn nước nhận nhiệt nên dây đốt nóng tăng nhiệt độ quá cao."), T("Để giảm hao phí do tỏa nhiệt trên dây dẫn, nên dùng dây dẫn điện kém.", False, "Nên dùng dây dẫn điện tốt như đồng, nhôm để dây ít nóng.")])],
  es=[
   dict(q="Một acquy bị mất dấu, không rõ đâu là cực dương, đâu là cực âm. Em có hai thỏi than, dây nối, công tắc và bình đựng dung dịch copper(II) sulfate. Hãy nêu cách xác định hai cực của acquy.", e="Nối mỗi thỏi than với một cực của acquy qua công tắc rồi nhúng hai thỏi than vào dung dịch, không để chúng chạm nhau. Đóng công tắc trong vài phút rồi nhấc hai thỏi than ra.<br>Thỏi than có lớp đồng màu đỏ gạch bám vào được nối với cực âm. Cực còn lại là cực dương.<br>Em chỉ làm khi có thầy cô hướng dẫn."),
   dict(q="Em có một đèn LED (mắc sẵn với điện trở bảo vệ) biết rõ chiều cho dòng điện đi qua. Làm thế nào để dùng đèn này xác định cực dương của một viên pin bị mờ dấu?", e="Nối đèn LED và điện trở với hai cực của pin thành mạch kín.<br>Nếu đèn sáng, dòng điện đi qua đèn đúng chiều. Cực của pin nối với đầu dòng điện đi vào đèn là cực dương.<br>Nếu đèn không sáng, đảo hai đầu nối rồi quan sát lại. Khi đèn sáng thì xác định cực dương như trên.<br>Nếu cả hai cách đều không sáng, có thể pin đã hết điện hoặc không đủ mạnh."),
   dict(q="Vẽ sơ đồ mạch điện gồm một pin, một công tắc đóng, một điện trở và một đèn LED đang sáng. Vẽ mũi tên chỉ chiều dòng điện.", e=fig(mach(tren=[("led", 110, "LED"), ("dientro", 230, "R")], duoi=[("pin", 110, ""), ("ctdong", 230, "K")], muiten=[(170, 45, "r"), (40, 105, "u"), (300, 105, "d")])) + "Dòng điện đi từ cực dương, qua LED theo chiều tam giác, qua điện trở, công tắc rồi về cực âm. Em đặt các bộ phận ở vị trí khác vẫn đúng nếu mạch kín và LED đúng chiều."),
   dict(q="Bạn Tú nói: “Cứ có dòng điện chạy qua là vật dẫn nóng lên, nên thiết bị điện nào nóng lên cũng tốt.” Em có đồng ý không? Giải thích và nêu ví dụ.", e="Ý đầu đúng: dòng điện chạy qua vật dẫn thông thường làm vật dẫn nóng lên.<br>Ý sau sai: sự nóng lên chỉ có ích khi ta cần nhiệt, ví dụ ở bàn là, ấm điện. Ở quạt điện, máy tính, máy khoan, sự nóng lên làm hao phí điện năng, làm giảm tuổi thọ thiết bị và có thể gây cháy. Vì vậy máy tính thường có quạt tản nhiệt."),
   dict(q="Nhà bà của Lan có một ổ cắm kéo dài đang nối với bếp điện, ấm điện và nồi cơm điện. Lan sờ thấy dây của ổ cắm nóng. Hãy giải thích nguyên nhân, nêu nguy cơ và đề xuất cách khắc phục.", e="Nguyên nhân: ba thiết bị cùng hoạt động nên dòng điện trong dây của ổ cắm rất lớn. Do tác dụng nhiệt, dây nóng lên.<br>Nguy cơ: vỏ nhựa chảy, dây bị hở gây điện giật, thậm chí gây cháy.<br>Khắc phục: tắt và rút bớt thiết bị ngay; cắm mỗi thiết bị có dây đốt nóng vào một ổ riêng trên tường; dùng dây và ổ cắm phù hợp; nhờ người lớn kiểm tra, thay dây đã bị nóng chảy; lắp cầu dao tự động để ngắt mạch khi dòng điện quá lớn.")]),
]
