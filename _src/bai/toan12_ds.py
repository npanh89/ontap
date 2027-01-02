# Danh sach trang theo bai cua Toan 12 soan bang soan12.py (Bai 8, 9, 11, 12 khai bao san trong build.py)
def _b(so, ten, *rows):
    mau = ("rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)", "rgba(251,191,36,.2)")
    return dict(module=f"toan12_bai{so}", so=so, ten=ten, rows=[(i, c, t, d) for (i, t, d), c in zip(rows, mau)])
DS = [
 _b(13, "Ứng dụng hình học của tích phân", ("📐", "Diện tích hình phẳng", "Giới hạn bởi trục hoành hoặc bởi hai đồ thị"), ("🧊", "Thể tích vật thể", "Tính từ diện tích mặt cắt S(x)"), ("🏺", "Khối tròn xoay", "Quay hình phẳng quanh trục Ox")),
]
