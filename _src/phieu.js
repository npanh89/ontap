/* ---- Phieu hoc tap (chi co o trang theo bai) ---- */
const PH = JSON.parse($("#phieuData").textContent), PKEY = "phieu_" + PH.key;
let ph = {}; try { ph = JSON.parse(localStorage.getItem(PKEY)) || {}; } catch (e) {}
const savePh = () => { try { localStorage.setItem(PKEY, JSON.stringify(ph)); } catch (e) {} };
function drawPhieu() {
  const R = $("#phieuRoot"); R.innerHTML = "";
  PH.muc.forEach(m => {
    if (m.phan) R.appendChild(el("div", "part-h", `<h3>${m.phan}</h3>`));
    const S = ph[m.id] = ph[m.id] || { v: [] }, box = el("div", "qcard ph");
    box.innerHTML = `<div class="qhead"><span class="qno">${m.ten}</span></div><div class="stem">${m.de}</div>`;
    if (m.thu) box.appendChild(machThu());
    const ver = el("div", "verdict"), sol = el("div", "sol hidden"), bar = el("div", "cta ph-bar");
    ver.setAttribute("role", "status");
    if (m.loai === "chon") {
      const b = el("div", "ph-body");
      b.innerHTML = m.html.replace(/\$[^$]*\$|\{(\d+)\}/g, (g, i) => i === undefined ? g : `<select class="ph-sel" data-i="${i}" aria-label="Ô trống ${+i + 1}"><option value="">Chọn…</option>${(Array.isArray(m.ngan[0]) ? m.ngan[i] : m.ngan).map(t => `<option>${esc(t)}</option>`).join("")}</select>`);
      box.appendChild(b); if (m.ghi) box.appendChild(el("div", "warnbox", m.ghi));
      const sels = $$(".ph-sel", b);
      const mark = () => sels.forEach(x => { x.classList.toggle("ok", x.value !== "" && x.value === m.dap[x.dataset.i]); x.classList.toggle("no", x.value !== "" && x.value !== m.dap[x.dataset.i]); });
      sels.forEach(x => { x.value = S.v[x.dataset.i] || ""; x.onchange = () => { S.v[x.dataset.i] = x.value; savePh(); x.classList.remove("ok", "no"); ver.className = "verdict"; }; });
      const c = el("button", "btn sm ok", "✔ Kiểm tra"), a = el("button", "btn sm", "💡 Xem đáp án"), l = el("button", "btn sm", "🔁 Làm lại");
      c.onclick = () => {
        const left = sels.filter(x => !x.value).length; if (left) return toast(`Em còn ${left} ô chưa chọn`);
        mark(); const r = sels.filter(x => x.classList.contains("ok")).length, all = r === sels.length;
        ver.className = "verdict " + (all ? "ok" : "no"); ver.textContent = all ? "✔ Đúng hết rồi, giỏi lắm!" : `Đúng ${r}/${sels.length} ô. Em sửa các ô màu đỏ rồi kiểm tra lại nhé.`;
        if (all && !S.xp && !S.xem) { S.xp = 1; savePh(); addXP(20); }
      };
      a.onclick = () => { S.xem = 1; sels.forEach(x => { x.value = m.dap[x.dataset.i]; S.v[x.dataset.i] = x.value; }); savePh(); mark(); ver.className = "verdict"; };
      l.onclick = () => { S.v = []; savePh(); sels.forEach(x => { x.value = ""; x.classList.remove("ok", "no"); }); ver.className = "verdict"; };
      bar.append(c, a, l);
    } else {
      if (m.o) { const t = el("textarea", "ph-ta"); t.rows = 5; t.maxLength = 3000; t.placeholder = "Viết câu trả lời của em…"; t.setAttribute("aria-label", m.ten); t.value = S.v[0] || ""; t.oninput = () => { S.v[0] = t.value; savePh(); }; box.appendChild(t); }
      sol.innerHTML = `<h5>${m.o ? "Gợi ý trả lời" : "Hình mẫu"}</h5>${m.mau}`;
      const a = el("button", "btn sm", "💡 " + (m.nut || "Xem gợi ý trả lời"));
      a.onclick = () => { if (m.o && !(S.v[0] || "").trim()) return toast("Em viết thử câu trả lời trước nhé"); sol.classList.toggle("hidden"); };
      bar.append(a);
    }
    box.append(bar, ver, sol); R.appendChild(box);
  });
}
function machThu() {
  const f = el("div", "fig"); let on = false;
  const ve = () => { f.innerHTML = `<button class="ph-mach" aria-pressed="${on}" aria-label="Công tắc đang ${on ? "đóng, đèn sáng" : "mở, đèn tắt"}. Bấm để đổi.">${on ? PH.thu[1] : PH.thu[0]}<span>${on ? "💡 Công tắc đóng: đèn sáng" : "Công tắc mở: đèn tắt"} · bấm để ${on ? "mở" : "đóng"}</span></button>`; $("button", f).onclick = () => { on = !on; ve(); $("button", f).focus(); }; };
  ve(); return f;
}
/* Nop ca phieu: cau chon gui kem ket qua may cham, cau viet gui nguyen van */
function baiPhieu() {
  return PH.muc.map(m => {
    const S = ph[m.id] || { v: [] }, de = m.ten + (m.loai === "chon" ? "" : (/[?.!]$/.test(m.ten) ? " " : ". ") + chuThuong(m.de));
    if (m.loai !== "chon") return m.o && (S.v[0] || "").trim() ? { id: m.id, de, tl: S.v[0].trim() } : null;
    if (!m.dap.some((_, i) => S.v[i])) return null;
    const dung = m.dap.filter((d, i) => S.v[i] === d).length;
    return { id: m.id, de, tl: m.dap.map((d, i) => `${i + 1}) ${S.v[i] || "(trống)"}${S.v[i] && S.v[i] !== d ? " ✘" : ""}`).join("\n"), may: `${dung}/${m.dap.length} ô đúng${S.xem ? ", có mở đáp án" : ""}` };
  }).filter(Boolean);
}
function drawNop() {
  if (!SHEET_URL) return;
  const box = el("div", "qcard ph", `<div class="qhead"><span class="qno">Nộp phiếu cho cô</span></div><div class="stem">Làm xong, em bấm nút bên dưới để cô xem và chấm. Sửa bài rồi thì em nộp lại được.</div>`);
  const b = el("button", "btn pri", "📤 Nộp cho cô"), x = el("p", "syncnote"), bar = el("div", "cta ph-bar"); x.setAttribute("role", "status");
  veNop = () => { const n = ph._nop; x.textContent = !n ? "" : docCho().some(k => k.ma === n.ma) ? `Phiếu em nộp lúc ${when(n.at)} đang chờ gửi, cô chưa nhận được.` : n.ok ? `✔ Đã nộp cho cô lúc ${when(n.at)}.` : ""; };
  const nop = async () => {
    b.disabled = true; x.textContent = "Đang nộp…";
    ghiCho(docCho().filter(k => !(k.set === PH.key && k.phan === "Phiếu học tập" && k.name === st.name && k.cls === st.cls))); // ban moi thay ban cu con cho
    const r = await nopBai({ set: PH.key, title: TEN_BAI, phan: "Phiếu học tập", cau: baiPhieu() });
    ph._nop = { ma: r.b.ma, at: r.b.at, ok: r.ok || r.giu }; savePh(); b.disabled = false; baoNop(x, r);
  };
  b.onclick = () => {
    if (!coTen("nộp")) return;
    if (!baiPhieu().length) return toast("Phiếu còn trống, em làm bài trước nhé");
    const co = baiPhieu().map(k => k.id), thieu = PH.muc.filter(m => (m.loai === "chon" || m.o) && !co.includes(m.id)).length;
    thieu ? modal("Nộp phiếu?", `Em còn ${thieu} phần chưa làm. Nộp luôn chứ?`, [["Làm tiếp", ""], ["Nộp cho cô", "pri", nop]]) : nop();
  };
  bar.append(b); box.append(bar, x); $("#phieuRoot").appendChild(box); veNop();
}
drawPhieu(); drawNop();
