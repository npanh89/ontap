"""Hinh cho Sinh hoc 10-12 (thpt.py tu nap, dung trong {{...}}). Them ham moi o cuoi file, khong doi ham dang dung."""
import math
from hinh9 import *
MAU_S = ["#dcfce7", "#e0f2fe", "#fef3c7", "#fce7f3", "#ede9fe", "#ffedd5"]
def _cat(s, n=15):
    """Ngat dong nhan dai thanh nhieu dong, moi dong toi da n ki tu; '/' la ngat dong tu chon."""
    out = []
    for p in s.split("/"):
        d = ""
        for w in p.split():
            if d and len(d) + 1 + len(w) > n: out.append(d); d = w
            else: d = (d + " " + w).strip()
        out.append(d)
    return out
def chuoi(s, cot=3, w=126):
    """So do khoi noi tiep: cac khoi cach nhau '>', tu xuong hang (di ziczac) sau moi 'cot' khoi."""
    K = [_cat(x.strip()) for x in s.split(">")]; h = max(len(k) for k in K) * 17 + 16; g = 26; b = ""; P = []
    for i, k in enumerate(K):
        r, c = divmod(i, cot); c = c if r % 2 == 0 else cot - 1 - c; x, y = 6 + c * (w + g), 6 + r * (h + g); P.append((x, y, r))
        b += o(x, y, w, h, "/".join(k), MAU_S[i % len(MAU_S)], fs=13)
    for (x1, y1, r1), (x2, y2, r2) in zip(P, P[1:]):
        b += mt(x1 + w / 2, y1 + h, x2 + w / 2, y2 - 1) if r1 != r2 else mt(x1 + w, y1 + h / 2, x2 - 1, y2 + h / 2) if x2 > x1 else mt(x1, y1 + h / 2, x2 + w + 1, y2 + h / 2)
    n = len(K); return svg(12 + min(n, cot) * (w + g) - g, 12 + math.ceil(n / cot) * (h + g) - g, b)
def chu_trinh(s, w=118, rx=128, ry=92, giua=""):
    """So do vong: cac khoi cach nhau '>', di theo chieu kim dong ho tu dinh."""
    K = [_cat(x.strip(), 14) for x in s.split(">")]; n = len(K); h = max(len(k) for k in K) * 17 + 14; W, H = 2 * rx + w + 12, 2 * ry + h + 12; b = ""
    C = [(W / 2 + rx * math.sin(2 * math.pi * i / n), H / 2 - ry * math.cos(2 * math.pi * i / n)) for i in range(n)]
    def mep(p, q):
        dx, dy = q[0] - p[0], q[1] - p[1]; k = min((w / 2 + 2) / abs(dx) if dx else 9, (h / 2 + 2) / abs(dy) if dy else 9); return p[0] + dx * k, p[1] + dy * k
    for i in range(n): p, q = C[i], C[(i + 1) % n]; b += mt(*mep(p, q), *mep(q, p))
    for i, (x, y) in enumerate(C): b += o(x - w / 2, y - h / 2, w, h, "/".join(K[i]), MAU_S[i % len(MAU_S)], fs=13)
    for i, d in enumerate(_cat(giua, 16) if giua else []): b += t(W / 2, H / 2 + 5 + i * 17, d, f=13)
    return svg(W, H, b)
def dien_the():
    """Do thi dien the hoat dong: truc dung -80..+40 mV, truc ngang 0..6 ms."""
    X = lambda ms: 58 + ms * 44; Y = lambda mv: 150 - mv * 1.15; b = ""
    for v in (-70, -50, 0, 30): b += ln(58, Y(v), 322, Y(v), "#e2e8f0", 1) + t(52, Y(v) + 4, str(v).replace("-", "−") if v <= 0 else f"+{v}", a="end", f=12, b=500)
    for i in range(7): b += ln(X(i), Y(-85) - 3, X(i), Y(-85) + 3, M, 1) + t(X(i), Y(-85) + 17, str(i), f=12, b=500)
    b += mt(58, Y(-85), 344, Y(-85)) + mt(58, Y(-85), 58, 92) + t(344, Y(-85) + 32, "Thời gian (ms)", a="end", f=12) + t(8, 84, "Điện thế màng (mV)", a="start", f=12)
    b += f'<path d="M{X(0)} {Y(-70)}H{X(1)}L{X(1.5)} {Y(-50)}L{X(2)} {Y(30)}L{X(2.8)} {Y(-78)}Q{X(3.2)} {Y(-80)} {X(3.8)} {Y(-70)}H{X(6)}" fill="none" stroke="#dc2626" stroke-width="2.5"/>'
    b += t(X(1.62), Y(5), "1", "#2563eb", a="end") + t(X(2.1), Y(32), "2", "#2563eb", a="start") + t(X(2.6), Y(-20), "3", "#2563eb", a="start")
    return f'<div class="fig"><svg viewBox="0 70 350 220" width="350" style="background:#fff;border-radius:10px;max-width:100%">{b}</svg></div>'
