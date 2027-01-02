"""KHTN 9: gom moi file _src/bai/khtn9_bai*.py thanh trang va muc luc Menu. Them bai chi can them file."""
import glob, json, importlib, os, types
D = os.path.dirname(os.path.abspath(__file__))
LN = ["Tân binh", "Nhà thám hiểm", "Thợ săn năng lượng", "Bậc thầy ánh sáng", "Hiệp sĩ mạch điện", "Cao thủ kim loại", "Chuyên gia hữu cơ", "Thám tử gene", "Nhà khoa học trẻ", "Huyền thoại lớp 9"]
MAU = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)", "rgba(251,191,36,.2)"]
BAI = sorted((importlib.import_module(os.path.basename(f)[:-3]).B for f in glob.glob(D + "/bai/khtn9_bai*.py")), key=lambda b: b["SO"])
def ds(struct):
    return [dict(module=types.SimpleNamespace(**b), lop="9", mon="khtn", so=b["SO"], ten=b["TEN"], MON_NAME="Khoa học tự nhiên 9", MON_SHORT="KHTN 9", MON_EMOJI=b["EM"], LN=LN,
                 PANEL=struct([(i, MAU[k % 4], t, d) for k, (i, t, d) in enumerate(b["TRONG"])])) for b in BAI]
def menu():
    return json.dumps([dict(url=f"lop9/khtn/bai{b['SO']}/", ten=f"Bài {b['SO']}. {b['TEN']}", mo=f"Phiếu học tập · {sum(len(s['mc']) + len(s['tf']) + len(s.get('sa', [])) + len(s['es']) for s in b['BAI_TAP'])} câu có lời giải") for b in BAI], ensure_ascii=False)
