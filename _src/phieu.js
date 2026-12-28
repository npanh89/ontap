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
      if (m.o) { const t = el("textarea", "ph-ta"); t.rows = 5; t.placeholder = "Viết câu trả lời của em…"; t.setAttribute("aria-label", m.ten); t.value = S.v[0] || ""; t.oninput = () => { S.v[0] = t.value; savePh(); }; box.appendChild(t); }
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
drawPhieu();
