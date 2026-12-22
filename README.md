# ontap — Ôn tập lớp học cô Trần Thy Trân, THPT Phước Kiển

Trang web: https://npanh89.github.io/ontap/ (Menu: chọn lớp → môn → đợt ôn tập)

Đợt ôn tập: `gk1` Giữa HK1 · `ck1` Cuối HK1 · `gk2` Giữa HK2 · `ck2` Cuối HK2 · `thpt` Thi tốt nghiệp THPT (lớp 12).

| Đường dẫn | Nội dung |
|---|---|
| `/` | Menu chính |
| `/lop8/khtn/ck1/` | KHTN 8 – Cuối HK1 |
| `/lop8/toan/ck1/` | Toán 8 – Cuối HK1 |
| `/lop10/toan/ck1/` | Toán 10 – Cuối HK1 (Đề 1–4) |
| `/lop11/toan/ck1/` | Toán 11 – Cuối HK1 (Đề 1–4) |
| `/lop12/toan/ck1/` | Toán 12 – Cuối HK1 (luyện theo dạng, làm riêng) |
| `/lop12/toan/ck1/de/` | Toán 12 – Cuối HK1 (Đề 1–4) |

- `/lop8/`, `/lop12/toan/` và repo `ontap-toan12` giữ lại để chuyển hướng các link cũ.
- Thêm trang cho đợt mới: thêm `{ url, mo }` vào mục `trang` của môn trong mảng `LOP` ở `index.html`.
- Bảng điểm Google Sheet: `config.js`, `apps-script/Code.gs`, hướng dẫn ở `HUONG-DAN-BANG-DIEM.md`.
- Mã nguồn dựng trang: `_src/` (chạy `python3 _src/build.py` để dựng lại Menu và các trang lớp 8, 10, 11; trang lớp 12 làm riêng). Bộ đề có thể có `sa` (trả lời ngắn: `{q, a: số, e, unit}`) và `w` (thang điểm từng phần, ví dụ `{mc: .25, tf: 1, sa: .5, es: 3}`)..
