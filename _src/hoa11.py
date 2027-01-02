"""Hoa hoc 11: boc quanh thpt.bai (cu phap xem _src/bai/k9.py), them `<=>` mui ten hai chieu, `C_{n}H_{2n+2}` chi so chu,
hinh {{ham(...)}} lay tu _src/hinh_hoa11.py. Moi file bai:  from hoa11 import bai; B = bai(so, ten, emoji, trong, phieu, baitap)"""
import re
import hinh_hoa11, thpt
_SB = str.maketrans("0123456789+-nmxa()", "₀₁₂₃₄₅₆₇₈₉₊₋ₙₘₓₐ₍₎")
def _ct(m):
    s = re.sub(r"_\{([^}]+)\}", lambda m: m[1].translate(_SB), m[0])
    return re.sub(r"<=>\[([^\]]*)\]", r"⇌ (\1)", s).replace("<=>", "⇌")
def _doi(s):
    s = re.sub(r"\{\{(.+?)\}\}(?!\})", lambda m: str(eval(m[1], vars(hinh_hoa11))), s, flags=re.S)
    return re.sub(r"`[^`]+`", _ct, s)
def bai(so, ten, em, trong, phieu, baitap): return thpt.bai("hoa11", so, ten, em, trong, _doi(phieu), _doi(baitap))
