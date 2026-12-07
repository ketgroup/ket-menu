/* Khối số thành viên công khai trên trang Thành viên Kết.
   Chỉ hiện tổng và số theo hạng. Số đếm chạy khi mở trang, tôn trọng prefers-reduced-motion.
   JSON lỗi / thiếu thì ẩn khối, không vỡ trang. */
(function () {
  var box = document.getElementById("tv-cong-khai");
  if (!box) return;
  var HANG = [
    ["thuong", "Thành viên"],
    ["bac", "Bạc"],
    ["vang", "Vàng"],
    ["kim_cuong", "Kim Cương"]
  ];

  function an() { box.hidden = true; }

  function hopLe(d) {
    if (!d || d.phien !== 1) return false;
    if (typeof d.tong !== "number" || d.tong < 1 || !isFinite(d.tong)) return false;
    var th = d.theo_hang;
    if (!th || typeof th !== "object") return false;
    var tongHang = 0;
    for (var i = 0; i < HANG.length; i++) {
      var n = th[HANG[i][0]];
      if (typeof n !== "number" || n < 0 || !isFinite(n)) return false;
      tongHang += n;
    }
    if (tongHang !== d.tong) return false;
    return true;
  }

  function so(n) {
    try { return Number(n).toLocaleString("vi-VN"); } catch (e) { return String(n); }
  }

  function giamChuyenDong() {
    return window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  }

  function demLen(el, dich, ms) {
    if (!el) return;
    dich = Math.round(Number(dich) || 0);
    if (giamChuyenDong() || dich < 1) {
      el.textContent = so(dich);
      return;
    }
    var t0 = null;
    function tick(now) {
      if (t0 == null) t0 = now;
      var p = Math.min(1, (now - t0) / ms);
      var e = 1 - Math.pow(1 - p, 3);
      el.textContent = so(Math.round(dich * e));
      if (p < 1) requestAnimationFrame(tick);
    }
    el.textContent = so(0);
    requestAnimationFrame(tick);
  }

  function ve(d) {
    if (!hopLe(d)) { an(); return; }
    var soEl = document.getElementById("tv-ck-so");
    var hangEl = document.getElementById("tv-ck-hang");
    if (!soEl || !hangEl) { an(); return; }
    hangEl.textContent = "";
    var nut = [];
    for (var i = 0; i < HANG.length; i++) {
      var k = HANG[i][0], tenHang = HANG[i][1];
      var li = document.createElement("li");
      li.setAttribute("data-hang", k);
      var lab = document.createElement("span");
      lab.textContent = tenHang;
      var b = document.createElement("b");
      b.textContent = so(0);
      li.appendChild(lab);
      li.appendChild(b);
      hangEl.appendChild(li);
      nut.push({ el: b, n: d.theo_hang[k] });
    }
    box.hidden = false;
    demLen(soEl, d.tong, 900);
    for (var j = 0; j < nut.length; j++) demLen(nut[j].el, nut[j].n, 900);
  }

  fetch("data/thanh-vien-cong-khai.json", { cache: "no-store" }).then(function (r) {
    if (!r.ok) throw new Error("http");
    return r.json();
  }).then(ve).catch(function () { an(); });
})();
