# Danh sach cac bai Toan 11 soan bang t11.py: so bai, ten, 3 muc "Trong bai nay". build.py doc BAI o day
_MAU = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)"]
DS = [
 (19, "Lôgarit", [("🔎", "Khái niệm lôgarit", "Định nghĩa, tính giá trị"), ("🧮", "Tính chất", "Lôgarit của tích, thương, lũy thừa; đổi cơ số"), ("🧪", "Ứng dụng", "Độ pH, mức cường độ âm, độ Richter")]),
 (20, "Hàm số mũ và hàm số lôgarit", [("📈", "Hàm số mũ", "Tập xác định, tính đồng biến, đồ thị"), ("📉", "Hàm số lôgarit", "Tập xác định, tính đồng biến, đồ thị"), ("🏙️", "Ứng dụng", "Dân số, lãi kép, phóng xạ, nhiệt độ")]),
 (21, "Phương trình, bất phương trình mũ và lôgarit", [("🟰", "Phương trình mũ, lôgarit", "Đưa về cùng cơ số, đặt ẩn phụ"), ("⚖️", "Bất phương trình mũ, lôgarit", "Chú ý cơ số và điều kiện"), ("🏦", "Bài toán thực tế", "Tìm thời gian gửi tiền, phân rã, nguội dần")]),
]
def bai(struct, LN, note):
    note = note.replace("mỗi câu trắc nghiệm và mỗi câu Đúng/Sai", "mỗi câu trắc nghiệm, Đúng/Sai và trả lời ngắn")
    return [dict(module=f"toan11_bai{so}", lop="11", mon="toan", so=so, ten=ten, MON_NAME="Toán 11", MON_SHORT="Toán 11", MON_EMOJI="∞", LN=LN, SCORE_NOTE=note,
                 PANEL=struct([(i, c, t, d) for (i, t, d), c in zip(muc, _MAU)])) for so, ten, muc in DS]
