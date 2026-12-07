/* Khối số thành viên công khai trên trang Thành viên Kết.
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
  var LEN = { bac: "lên Bạc", vang: "lên Vàng", kim_cuong: "lên Kim Cương" };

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
    if (d.dai != null && !Array.isArray(d.dai)) return false;
    return true;
  }

  function so(n) {
    try { return Number(n).toLocaleString("vi-VN"); } catch (e) { return String(n); }
  }

  function ve(d) {
    if (!hopLe(d)) { an(); return; }
    var soEl = document.getElementById("tv-ck-so");
    var hangEl = document.getElementById("tv-ck-hang");
    var daiWrap = document.getElementById("tv-ck-dai");
    var chay = document.getElementById("tv-ck-chay");
    if (!soEl || !hangEl) { an(); return; }
    soEl.textContent = so(d.tong);
    hangEl.textContent = "";
    for (var i = 0; i < HANG.length; i++) {
      var k = HANG[i][0], ten = HANG[i][1];
      var li = document.createElement("li");
      li.setAttribute("data-hang", k);
      var lab = document.createElement("span");
      lab.textContent = ten;
      var b = document.createElement("b");
      b.textContent = so(d.theo_hang[k]);
      li.appendChild(lab);
      li.appendChild(b);
      hangEl.appendChild(li);
    }
    var muc = [];
    var ds = Array.isArray(d.dai) ? d.dai : [];
    for (var j = 0; j < ds.length; j++) {
      var it = ds[j];
      if (!it || typeof it.ten !== "string" || !it.ten) continue;
      if (!/^[^\s].* [A-ZÀ-Ỵ]\.$/u.test(it.ten)) continue;
      if (["K1", "K2", "K5", "K9"].indexOf(it.quan) < 0) continue;
      var su;
      if (it.su_kien === "len_hang" && LEN[it.hang]) su = LEN[it.hang];
      else if (it.su_kien === "the_moi") su = "vừa có thẻ";
      else continue;
      muc.push({ ten: it.ten, su: su, quan: it.quan });
    }
    if (daiWrap && chay && muc.length) {
      chay.textContent = "";
      function them(it) {
        var sp = document.createElement("span");
        sp.className = "tv-ck-item";
        var a = document.createElement("span"); a.textContent = it.ten;
        var g1 = document.createTextNode(" · ");
        var b = document.createElement("span"); b.textContent = it.su;
        var g2 = document.createTextNode(" · ");
        var c = document.createElement("span"); c.textContent = it.quan;
        sp.appendChild(a); sp.appendChild(g1); sp.appendChild(b); sp.appendChild(g2); sp.appendChild(c);
        chay.appendChild(sp);
      }
      for (var x = 0; x < muc.length; x++) them(muc[x]);
      if (muc.length >= 4) {
        for (var y = 0; y < muc.length; y++) them(muc[y]);
        chay.style.animationDuration = Math.max(24, muc.length * 3) + "s";
      } else {
        chay.style.animation = "none";
      }
      daiWrap.hidden = false;
    } else if (daiWrap) {
      daiWrap.hidden = true;
    }
    box.hidden = false;
  }

  var url = "data/thanh-vien-cong-khai.json";
  fetch(url, { cache: "no-store" }).then(function (r) {
    if (!r.ok) throw new Error("http");
    return r.json();
  }).then(ve).catch(function () { an(); });
})();
