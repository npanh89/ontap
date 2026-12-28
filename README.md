# ontap — Ôn tập lớp học cô Trần Thy Trân, THPT Phước Kiển

Trang web: https://npanh89.github.io/ontap/ (Menu: chọn lớp → môn → đợt ôn tập)

Đợt ôn tập: `gk1` Giữa HK1 · `ck1` Cuối HK1 · `gk2` Giữa HK2 · `ck2` Cuối HK2 · `thpt` Thi tốt nghiệp THPT (lớp 12).

| Đường dẫn | Nội dung |
|---|---|
| `/` | Menu chính |
| `/lop8/khtn/ck1/` | KHTN 8 – Cuối HK1 |
| `/lop8/khtn/bai22/` | KHTN 8 – Bài 22 (phiếu học tập + bài tập) |
| `/lop8/toan/ck1/` | Toán 8 – Cuối HK1 |
| `/lop8/toan/bai21/` | Toán 8 – Bài 21 (phiếu học tập + bài tập) |
| `/lop10/toan/ck1/` | Toán 10 – Cuối HK1 (Đề 1–4) |
| `/lop11/toan/ck1/` | Toán 11 – Cuối HK1 (Đề 1–4) |
| `/lop12/toan/ck1/` | Toán 12 – Cuối HK1 (luyện theo dạng, làm riêng) |
| `/lop12/toan/ck1/de/` | Toán 12 – Cuối HK1 (Đề 1–4) |

- `/lop8/`, `/lop12/toan/` và repo `ontap-toan12` giữ lại để chuyển hướng các link cũ.
- Thêm trang cho đợt mới: thêm `{ url, mo }` vào mục `trang` của môn trong mảng `LOP` ở `index.html`.
- Bảng điểm Google Sheet: `config.js`, `apps-script/Code.gs`, hướng dẫn ở `HUONG-DAN-BANG-DIEM.md`.
- Mã nguồn dựng trang: `_src/` (chạy `python3 _src/build.py` để dựng lại Menu và các trang lớp 8, 10, 11; trang lớp 12 làm riêng). Bộ đề có thể có `sa` (trả lời ngắn: `{q, a: số, e, unit}`) và `w` (thang điểm từng phần, ví dụ `{mc: .25, tf: 1, sa: .5, es: 3}`)..
- Trang theo bài học: nội dung ở `_src/bai/<module>.py` (`PHIEU`, `BAI_TAP`), khai báo trong `BAI` của `_src/build.py`, thêm link vào `bai` của môn trong `_src/menu_tpl.html`. Hình mạch điện vẽ bằng `_src/mach.py`.
- Video bài giảng: thêm `video=["link YouTube"]` vào bài trong `BAI` của `_src/build.py` rồi dựng lại. Video để Công khai hoặc Không công khai (Unlisted) và cho phép nhúng; để Riêng tư thì không phát được. Bài chưa có `video` thì trang không hiện khung.
