"""Hoa 10: bo sung cach viet tat truoc khi dua cho thpt.bai.
%rH %fH -> bien thien enthalpy chuan, enthalpy tao thanh chuan; «Mn:+7» so oxi hoa ghi tren ki hieu; «23/11 Na» ki hieu nguyen tu."""
import re, thpt
def tat(s):
    s = re.sub(r"%([rf])H", r"Δ<sub>\1</sub>H°<sub>298</sub>", s)
    s = re.sub(r"«(\d+)/(\d*) ?(\w+)²⁺»", r"$^{\1}_{\2}\\text{\3}^{2+}$", s)
    s = re.sub(r"«(\d+)/(\d*) ?(\w+)»", r"$^{\1}_{\2}\\text{\3}$", s)
    return re.sub(r"«(\w+):([^»]+)»", r"$\\overset{\2}{\\text{\1}}$", s)
def bai(so, ten, em, trong, phieu, baitap): return thpt.bai("hoa10", so, ten, em, trong, tat(phieu), tat(baitap))
