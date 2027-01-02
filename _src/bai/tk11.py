# Bang tan so ghep nhom cho Toan 11 Bai 8, 9
def bang(ten, dau, h, ts, ts_ten="Tần số"):
    nh = [f"$[{dau + i * h};{dau + (i + 1) * h})$" for i in range(len(ts))]
    return ('<div class="tkwrap" style="position:relative"><table class="tk">' + f"<tr><th>{ten}</th>" + "".join(f"<td>{x}</td>" for x in nh) + "</tr>"
            + f"<tr><th>{ts_ten}</th>" + "".join(f"<td>{x}</td>" for x in ts) + "</tr></table></div>")
A = bang("Thời gian (phút)", 0, 20, [4, 8, 14, 10, 4], "Số học sinh")       # tb 51, mot 52, Q1 35, Q3 68
B = bang("Chiều cao (cm)", 150, 5, [4, 10, 16, 8, 2], "Số học sinh")       # tb 161,75; Q1 158; Me 161,875; Q3 165
D = bang("Điện (kWh)", 50, 50, [6, 12, 20, 8, 4], "Số hộ")                  # tb 167; mot 170; Me 167,5
V = bang("Tốc độ (km/h)", 40, 10, [10, 20, 35, 25, 10], "Số xe")            # tb 65,5; mot 66; Q1 57,5; Q3 74
