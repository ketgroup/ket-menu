/* Khối số thành viên công khai trên trang Thành viên Kết.
   Chỉ hiện tổng và số theo hạng. JSON lỗi / thiếu thì ẩn khối, không vỡ trang. */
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

  function ve(d) {
    if (!hopLe(d)) { an(); return; }
    var soEl = document.getElementById("tv-ck-so");
    var hangEl = document.getElementById("tv-ck-hang");
    if (!soEl || !hangEl) { an(); return; }
    soEl.textContent = so(d.tong);
    hangEl.textContent = "";
    for (var i = 0; i < HANG.length; i++) {
      var k = HANG[i][0], tenHang = HANG[i][1];
      var li = document.createElement("li");
      li.setAttribute("data-hang", k);
      var lab = document.createElement("span");
      lab.textContent = tenHang;
      var b = document.createElement("b");
      b.textContent = so(d.theo_hang[k]);
      li.appendChild(lab);
      li.appendChild(b);
      hangEl.appendChild(li);
    }
    box.hidden = false;
  }

  fetch("data/thanh-vien-cong-khai.json", { cache: "no-store" }).then(function (r) {
    if (!r.ok) throw new Error("http");
    return r.json();
  }).then(ve).catch(function () { an(); });
})();
