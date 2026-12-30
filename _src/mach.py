# Ve ki hieu va so do mach dien (SVG) dung chung cho cac bai Dien - KHTN 8.
# Quy uoc: vach dai manh = cuc duong, vach ngan dam = cuc am.
S = 'stroke="#0f172a" stroke-width="2" fill="none" stroke-linecap="round"'

def _sym(k):
    lead = lambda a: f'<path d="M-26 0H-{a}M{a} 0H26" {S}/>'
    dot = '<circle cx="-14" cy="0" r="3" fill="#0f172a"/><circle cx="14" cy="0" r="3" fill="#0f172a"/>'
    tron = lead(14) + f'<circle r="14" {S}/>'
    chu = lambda c: tron + f'<text y="6" font-size="17" font-weight="700" text-anchor="middle" fill="#0f172a" font-family="Arial">{c}</text>'
    diot = f'<path d="M-26 0H26M-9 -10V10L9 0ZM9 -10V10" {S}/>'
    muiten = lambda x: f'<path d="M{x} -12l8 -9m-6 1l6 -1l0 6" {S}/>'
    return {
        "pin": f'<path d="M-26 0H-4M4 0H26M-4 -15V15" {S}/><path d="M4 -8V8" stroke="#0f172a" stroke-width="5"/>',
        "den": tron + f'<path d="M-9.9 -9.9L9.9 9.9M-9.9 9.9L9.9 -9.9" {S}/>',
        "ctmo": lead(14) + dot + f'<path d="M-14 0L10 -14" {S}/>',
        "ctdong": lead(14) + dot + f'<path d="M-14 0H14" {S}/>',
        "dientro": lead(18) + f'<rect x="-18" y="-7" width="36" height="14" {S}/>',
        "bientro": lead(18) + f'<rect x="-18" y="-7" width="36" height="14" {S}/><path d="M-13 15L13 -15m-8 2l8 -2l-1 8" {S}/>',
        "ampe": chu("A"), "von": chu("V"), "diot": diot, "led": diot + muiten(-2) + muiten(7),
        "chuong": f'<path d="M-26 0H-5V-7M26 0H5V-7M-13 -7A13 13 0 0 1 13 -7Z" {S}/>',
    }[k]

def kh(k, w=92):
    """Mot ki hieu dung rieng, nen trang."""
    return f'<svg viewBox="-32 -25 64 50" width="{w}" style="background:#fff;border-radius:8px;vertical-align:middle" role="img">{_sym(k)}</svg>'

def mach(tren=(), duoi=(), phai=(), muiten=(), dut=None, w=340, nhan=(), kin=True):
    """Mach mot vong. tren/duoi: [(ki hieu, x, nhan)], phai: [(ki hieu, y, nhan)].
    ki hieu 'pin' co cuc duong ben trai, 'pin-' co cuc duong ben phai.
    "led", "diot" cho dong dien di tu trai sang phai; them "-" ("led-") thi nguoc lai.
    muiten: [(x, y, 'r'|'l'|'u'|'d')], dut: (x, y) cho day bi dut."""
    X0, X1, Y0, Y1 = 40, 300, 45, 165
    g = f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" {S}/>'
    txt = lambda x, y, t: f'<text x="{x}" y="{y}" font-size="14" font-weight="600" text-anchor="middle" fill="#0f172a" font-family="Arial">{t}</text>'
    def dat(k, x, y, t, doc=False):
        q = "" if k == "" else f'<rect x="-25" y="-4" width="50" height="8" fill="#fff"/>' + _sym(k.rstrip("-"))
        r = 90 if doc else 180 if k.endswith("-") else 0
        s = f'<g transform="translate({x} {y}) rotate({r})">{q}</g>'
        if k.startswith("pin"):
            a, b = ("+", "−") if k == "pin" else ("−", "+")
            s += txt(x - 15, y - 9, a) + txt(x + 15, y - 9, b)
        if t: s += txt(x + 32, y + 5, t) if doc else txt(x, y + 33 if y > 100 else y + 27 if k == "led" else y - 21, t)
        return s
    for k, x, t in tren: g += dat(k, x, Y0, t)
    for k, x, t in duoi: g += dat(k, x, Y1, t)
    for k, y, t in phai: g += dat(k, X1, y, t, True)
    for x, y, d in muiten:
        g += f'<path transform="translate({x} {y}) rotate({dict(r=0, d=90, l=180, u=270)[d]})" d="M-7 -6L7 0L-7 6Z" fill="#dc2626"/>'
    if dut: g += f'<rect x="{dut[0]-9}" y="{dut[1]-9}" width="18" height="18" fill="#fff"/>'
    return f'<svg viewBox="0 0 350 210" width="{w}" style="background:#fff;border-radius:10px;max-width:100%;height:auto" role="img">{g}</svg>'

def fig(s): return f'<div class="fig">{s}</div>'
