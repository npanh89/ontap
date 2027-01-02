# Danh sach bai Toan 8 hoc theo bai: (so, ten bai, 3 dong tom tat cho khung ben phai). build.py doc file nay de dung trang va Menu.
DS = [
 (21, "Phân thức đại số", ("➗", "Phân thức đại số", "Nhận biết phân thức, tử thức và mẫu thức"), ("⚖️", "Hai phân thức bằng nhau", "Kiểm tra bằng cách so sánh hai tích A·D và B·C"), ("🔑", "Điều kiện xác định, giá trị", "Mẫu thức khác 0, thay số để tính giá trị")),
 (22, "Tính chất cơ bản của phân thức đại số", ("🟰", "Tính chất cơ bản", "Nhân, chia cả tử và mẫu; quy tắc đổi dấu"), ("✂️", "Rút gọn phân thức", "Phân tích thành nhân tử, chia cho nhân tử chung"), ("🔗", "Quy đồng mẫu thức", "Tìm mẫu thức chung và nhân tử phụ")),
 (23, "Phép cộng và phép trừ phân thức đại số", ("➕", "Cộng, trừ cùng mẫu thức", "Cộng, trừ các tử, giữ nguyên mẫu"), ("🔗", "Cộng, trừ khác mẫu thức", "Quy đồng mẫu thức rồi cộng, trừ"), ("🛶", "Bài toán thực tế", "Thời gian đi và về, làm chung công việc")),
]
def BAI(struct, **chung):
    mau = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)"]
    return [dict(chung, module=f"toan8_bai{so}", so=so, ten=ten, PANEL=struct([(i, c, t, d) for c, (i, t, d) in zip(mau, muc)])) for so, ten, *muc in DS]
