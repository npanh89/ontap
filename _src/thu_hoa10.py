"""python3 _src/thu_hoa10.py N... : doc thu cac bai Hoa 10, in so cau."""
import sys, importlib, pathlib
W = str(pathlib.Path(__file__).parent); sys.dont_write_bytecode = True; sys.path[:0] = [W, W + "/bai"]
import thpt
for n in sys.argv[1:]:
    b = importlib.import_module(f"hoa10_bai{n}").B; print(n, b["TEN"], "phieu", len(b["PHIEU"]), "cau", thpt.dem(b), [s["note"] for s in b["BAI_TAP"]])
