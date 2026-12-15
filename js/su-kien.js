/* Dữ liệu sự kiện trang chủ (t2154u 06/12/2026): 6 sự kiện có poster/ảnh thật do Bảo Trâm gửi nhóm MKT Tổng 01:05–01:17 06/12.
   Thêm sự kiện: thêm 1 object vào KET_EVENTS.
   thu: ngày trong tuần theo giờ VN (0=CN … 6=T7) hoặc "moi" = mỗi ngày (khung HÔM NAY); ten/quan/lich: CHỮ HIỂN THỊ — chỉ lấy đúng chữ trên poster hoặc chú thích;
   album: danh sách ảnh (ảnh đầu = bìa/poster, bấm thẻ xem cả album); href: link khi không có album; icon: emoji; mau/rgb: màu quán.
   Sự kiện không có album = thẻ chữ (chưa có ảnh thật, không dùng ảnh tạm). */
window.KET_EVENTS = [
  { thu: [2], ten: "You’re Bartender", quan: "Kết Bar", lich: "Thứ 3 hằng tuần · 20:30 – 22:30 · Giảm 50% cho khách tham gia vào quầy pha chế", href: "k1.html", venueHref: "k1.html",
    album: ["img/su-kien/you-re-bartender-k1/01.webp","img/su-kien/you-re-bartender-k1/02.webp","img/su-kien/you-re-bartender-k1/03.webp","img/su-kien/you-re-bartender-k1/04.webp"], icon: "🍸", mau: "#C4622D", rgb: "196,98,45" },
  { thu: [3], ten: "Wednesday Social", quan: "Kết Fai", lich: "Thứ 4 · Bachata, Salsa & Kizomba · Mua 1 cocktail tặng 1 ly vang", href: "pre-order-k5.html", venueHref: "k5.html", preorder: true, freeEntry: true,
    album: ["img/su-kien/wednesday-social-k5/01.webp","img/su-kien/wednesday-social-k5/03.webp"], icon: "💃", mau: "#9A5F8C", rgb: "154,95,140" },
  { thu: [3], luat: "Ly tặng chỉ là cocktail, khách tự chọn; ly đắt hơn thì bù phần chênh; mỗi người so với ly của mình · Hết giờ không tặng thêm · Mỗi bill chọn một: Mua 1 round tặng 1 round hoặc giảm 15%", ten: "Extra Happy Hour", quan: "Kết High", lich: "Thứ 4 · Mua 1 round tặng 1 round tới 21:30 · cả bàn mỗi người gọi 1 ly · DJ anh Minh", href: "k2.html", venueHref: "k2.html",
    album: ["img/su-kien/dj-minh-k2/01.webp","img/su-kien/dj-minh-k2/02.webp","img/su-kien/dj-minh-k2/03.webp","img/su-kien/dj-minh-k2/04.webp","img/su-kien/dj-minh-k2/05.webp","img/su-kien/dj-minh-k2/06.webp"], icon: "🎧", mau: "#6E8B4B", rgb: "110,139,75" },
  { thu: [5], ten: "Ladies Night", quan: "Kết Underground", lich: "Thứ 6 · 19:30 – 22:30 · Buy 1 get 1 for all ladies", href: "k9.html", venueHref: "k9.html",
    album: ["img/su-kien/ladies-night-k9/01.webp","img/su-kien/ladies-night-k9/02.webp","img/su-kien/ladies-night-k9/03.webp","img/su-kien/ladies-night-k9/04.webp","img/su-kien/ladies-night-k9/05.webp","img/su-kien/ladies-night-k9/06.webp"], icon: "💋", mau: "#B4483A", rgb: "180,72,58" },
  { thu: [5], ten: "Friday Sensual Night", quan: "Kết Fai", lich: "Thứ 6 · 21:30 – 23:30 · Bachata & Zouk · Vào cửa miễn phí · Mua 1 cocktail tặng 1 ly vang", href: "pre-order-k5.html", venueHref: "k5.html", preorder: true, freeEntry: true,
    album: ["img/su-kien/friday-sensual-k5/01.webp","img/su-kien/friday-sensual-k5/02.webp","img/su-kien/friday-sensual-k5/03.webp","img/su-kien/friday-sensual-k5/04.webp"], icon: "🌙", mau: "#9A5F8C", rgb: "154,95,140" },
  { thu: [6], luat: "Ly tặng chỉ là cocktail, khách tự chọn; ly đắt hơn thì bù phần chênh; mỗi người so với ly của mình · Hết giờ không tặng thêm · Mỗi bill chọn một: Mua 1 round tặng 1 round hoặc giảm 15%", ten: "Extra Happy Hour", quan: "Kết Underground", lich: "Thứ 7 · Mua 1 round tặng 1 round tới 21:30 · cả bàn mỗi người gọi 1 ly · DJ", href: "k9.html", venueHref: "k9.html",
    album: ["img/su-kien/dj-k9-thu7/01.webp","img/su-kien/dj-k9-thu7/02.webp","img/su-kien/dj-k9-thu7/03.webp","img/su-kien/dj-k9-thu7/04.webp","img/su-kien/dj-k9-thu7/05.webp"], icon: "🎧", mau: "#B4483A", rgb: "180,72,58" },
  { thu: "moi", luat: "Ly tặng chỉ là cocktail, khách tự chọn; ly đắt hơn thì bù phần chênh; mỗi người so với ly của mình · Hết giờ không tặng thêm · Mỗi bill chọn một: Mua 1 round tặng 1 round hoặc giảm 15%", ten: "Happy Hour", quan: "K1, K2, K9", lich: "Mỗi ngày 19:30–20:30 · Mua 1 round tặng 1 round · cả bàn mỗi người gọi 1 ly", href: "#venue-list-home-wrap", venueHref: "./",
    album: ["img/su-kien/happy-hour-4quan/01.webp","img/su-kien/happy-hour-4quan/02.webp","img/su-kien/happy-hour-4quan/03.webp","img/su-kien/happy-hour-4quan/04.webp","img/su-kien/happy-hour-4quan/05.webp","img/su-kien/happy-hour-4quan/06.webp","img/su-kien/happy-hour-4quan/07.webp","img/su-kien/happy-hour-4quan/08.webp","img/su-kien/happy-hour-4quan/09.webp","img/su-kien/happy-hour-4quan/11.webp","img/su-kien/happy-hour-4quan/12.webp","img/su-kien/happy-hour-4quan/13.webp","img/su-kien/happy-hour-4quan/14.webp","img/su-kien/happy-hour-4quan/15.webp","img/su-kien/happy-hour-4quan/16.webp","img/su-kien/happy-hour-4quan/17.webp","img/su-kien/happy-hour-4quan/18.webp","img/su-kien/happy-hour-4quan/19.webp","img/su-kien/happy-hour-4quan/20.webp","img/su-kien/happy-hour-4quan/22.webp","img/su-kien/happy-hour-4quan/23.webp","img/su-kien/happy-hour-4quan/24.webp","img/su-kien/happy-hour-4quan/25.webp","img/su-kien/happy-hour-4quan/26.webp","img/su-kien/happy-hour-4quan/27.webp","img/su-kien/happy-hour-4quan/28.webp","img/su-kien/happy-hour-4quan/29.webp","img/su-kien/happy-hour-4quan/30.webp","img/su-kien/happy-hour-4quan/31.webp","img/su-kien/happy-hour-4quan/32.webp","img/su-kien/happy-hour-4quan/33.webp","img/su-kien/happy-hour-4quan/34.webp","img/su-kien/happy-hour-4quan/35.webp","img/su-kien/happy-hour-4quan/36.webp"], icon: "🥂", mau: "#5B7A37", rgb: "91,122,55" },
  { thu: [0], ten: "Sunday Night Vibes", quan: "Kết Fai", lich: "Chủ nhật · Afro • R&B • Soul · DJ MINZ · 21:30 – 23:30 · Ket Fai Music Night", href: "k5.html", venueHref: "k5.html",
    album: ["img/su-kien/extra-hh-k5/01.webp","img/su-kien/extra-hh-k5/02.webp","img/su-kien/extra-hh-k5/03.webp","img/su-kien/extra-hh-k5/04.webp","img/su-kien/extra-hh-k5/05.webp","img/su-kien/extra-hh-k5/06.webp","img/su-kien/extra-hh-k5/07.webp"], icon: "🎧", mau: "#9A5F8C", rgb: "154,95,140" },
  { thu: "moi", ten: "Happy hour K5", quan: "Kết Fai", lich: "Thứ 3 đến chủ nhật · 18:30 – 20:30 · Lượt order đầu có cả đồ uống và đồ ăn được tặng 2 trứng, 1 bánh, 2 bắp", href: "k5.html", venueHref: "k5.html", icon: "🍸", mau: "#9A5F8C", rgb: "154,95,140" },
  { thu: [1], ten: "KET FAI'S SPECIAL MONDAY", quan: "Kết Fai", lich: "Thứ 2 · 19:00 – 23:59 · Giảm 5% toàn bộ menu · Phí dịch vụ 5% vẫn giữ nguyên · Không cộng dồn ưu đãi khác · Không có Happy hour", href: "k5.html", venueHref: "k5.html", icon: "✨", mau: "#9A5F8C", rgb: "154,95,140" },
  { thu: "moi", ten: "Giảm 15%", quan: "Tất cả các quán", lich: "Mỗi ngày · Phi công / tiếp viên / bartender (xuất trình ID hoặc trang cá nhân)", href: "#venue-list-home-wrap", icon: "✈️", mau: "#C4883A", rgb: "196,136,58", teaserOnly: true }
];
(function(){
  function esc(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;"); }
  function render(){
    var root=document.getElementById("event-strip"); if(!root) return;
    var evs = window.KET_EVENTS;
    var html = "", chu = "";
    evs.forEach(function(e,i){
      if (e.teaserOnly) return;
      var st = ' style="--c:'+esc(e.mau)+';--rgb:'+esc(e.rgb)+'"';
      if (e.album && e.album.length) {
        var tags = "";
        if (e.freeEntry) tags += '<span class="ec-tag ec-tag--free">Free entry</span>';
        if (e.preorder) tags += '<span class="ec-tag ec-tag--po">Pre-order</span>';
        html += '<button type="button" data-ev="'+i+'" class="event-card" aria-label="'+esc(e.ten+" · "+e.quan+": xem ảnh")+'"'+st+'>'+
          '<span class="ec-khung"><span class="ec-nen" style="background-image:url('+esc(e.album[0])+')"></span>'+
          '<img class="ec-anh" src="'+esc(e.album[0])+'" alt="'+esc(e.ten+" · "+e.quan)+'" loading="lazy" decoding="async">'+
          (tags?'<span class="ec-tags">'+tags+'</span>':'')+
          '<span class="ec-dem">'+e.album.length+' ảnh</span></span>'+
          '<span class="ec-text"><small>'+esc(e.quan)+'</small><b>'+esc(e.ten)+'</b><em>'+esc(e.lich)+'</em></span></button>';
      } else {
        chu += '<a data-ev="'+i+'" class="event-card event-card--chu" href="'+esc(e.href)+'"'+st+'><span class="ec-ic" aria-hidden="true">'+esc(e.icon)+'</span>'+
          '<span class="ec-text"><small>'+esc(e.quan)+'</small><b>'+esc(e.ten)+'</b><em>'+esc(e.lich)+'</em></span></a>';
      }
    });
    root.classList.remove('one');
    root.innerHTML = html + (chu ? '<div class="event-chu">'+chu+'</div>' : '');
  }

  /* ——— Xem album (bấm thẻ) ——— */
  var box = null, cur = null;
  function build(){
    if (box) return box;
    box = document.createElement("div");
    box.className = "alb"; box.hidden = true; box.setAttribute("role","dialog"); box.setAttribute("aria-modal","true");
    box.innerHTML = '<div class="alb-nen"></div><div class="alb-tren"><div class="alb-tit"></div><button type="button" class="alb-dong" aria-label="Đóng">✕</button></div>'+
      '<div class="alb-ray" tabindex="0"></div><div class="alb-duoi"><div class="alb-lich"></div><div class="alb-lich alb-luat" hidden></div><div class="alb-so"></div><div class="alb-nut"></div></div>';
    document.body.appendChild(box);
    box.querySelector(".alb-dong").addEventListener("click", dong);
    box.querySelector(".alb-nen").addEventListener("click", dong);
    document.addEventListener("keydown", function(ev){ if (box.hidden) return; if (ev.key==="Escape") dong(); if (ev.key==="ArrowRight") buoc(1); if (ev.key==="ArrowLeft") buoc(-1); });
    box.querySelector(".alb-ray").addEventListener("scroll", function(){
      var r = this; var n = Math.round(r.scrollLeft / r.clientWidth) + 1; box.querySelector(".alb-so").textContent = n + " / " + cur.album.length;
    }, { passive: true });
    return box;
  }
  function buoc(d){ var r = box.querySelector(".alb-ray"); r.scrollBy({ left: d*r.clientWidth, behavior: "smooth" }); }
  function mo(e){
    build(); cur = e;
    box.querySelector(".alb-tit").textContent = e.ten + " · " + e.quan;
    box.querySelector(".alb-lich").textContent = e.lich;
    var lu = box.querySelector(".alb-luat"); lu.textContent = e.luat || ""; lu.hidden = !e.luat;
    var ray = box.querySelector(".alb-ray");
    ray.innerHTML = e.album.map(function(u,i){ return '<figure class="alb-trang"><img src="'+esc(u)+'" alt="'+esc(e.ten+" · "+e.quan+" — ảnh "+(i+1))+'" decoding="async"'+(i>1?' loading="lazy"':'')+'></figure>'; }).join("");
    box.querySelector(".alb-so").textContent = "1 / " + e.album.length;
    var nut = '<a class="alb-btn" href="'+esc(e.venueHref||e.href)+'">Xem menu quán</a>';
    if (e.preorder) nut = '<a class="alb-btn alb-btn--po" href="'+esc(e.href)+'">Pre-order</a>' + nut;
    box.querySelector(".alb-nut").innerHTML = nut;
    box.hidden = false; document.documentElement.classList.add("alb-mo"); ray.scrollLeft = 0; ray.focus({ preventScroll: true });
  }
  function dong(){ if (!box) return; box.hidden = true; document.documentElement.classList.remove("alb-mo"); }
  document.addEventListener("click", function(ev){
    var c = ev.target.closest && ev.target.closest("button.event-card"); if (!c) return;
    var e = window.KET_EVENTS[+c.getAttribute("data-ev")]; if (e && e.album) mo(e);
  });

  if (document.readyState==="loading") document.addEventListener("DOMContentLoaded",render); else render();
})();
