"""Sinh hoc 12: bai() goi thpt.bai voi ma "sinh12"; trong noi dung dung them duoc {{H.ham(...)}} tu _src/hinh_sinh12.py.
Kiem nhanh mot bai: python3 _src/sinh12.py N (so cau, ti le dap an dung dai nhat). Khong doi so: kiem tat ca."""
import os, sys
if __name__ == "__main__":
    sys.dont_write_bytecode = True; W = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [W, W + "/bai"]
import hinh9, hinh_sinh12, thpt
hinh9.H = hinh_sinh12
def bai(so, *a): return thpt.bai("sinh12", so, *a)
if __name__ == "__main__":
    import glob, importlib, re
    sys.modules["sinh12"] = sys.modules["__main__"]; tong = 0
    for n in sorted(int(x) for x in sys.argv[1:] or [re.search(r"bai(\d+)", f)[1] for f in glob.glob(W + "/bai/sinh12_bai*.py")]):
        b = importlib.import_module(f"sinh12_bai{n}").B; mc = [c for s in b["BAI_TAP"] for c in s["mc"]]
        dai = [c for c in mc if all(len(c["o"][c["a"]]) > 1.15 * len(x) for i, x in enumerate(c["o"]) if i != c["a"]) and len(c["o"][c["a"]]) > 12]
        d = [x["a"] for s in b["BAI_TAP"] for c in s["tf"] for x in c["s"]]; tong += thpt.dem(b)
        print(f"Bài {n}: {thpt.dem(b)} câu, {len(b['PHIEU'])} mục phiếu, đúng dài nhất {len(dai)}/{len(mc)}, Đ/S đúng {sum(d)}/{len(d)}", [len(s["mc"]) + len(s["tf"]) + len(s.get("sa", [])) + len(s["es"]) for s in b["BAI_TAP"]])
    print("Tổng", tong)
