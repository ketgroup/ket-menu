/* Dữ liệu sự kiện trang chủ. K5 Latin Dance: một thẻ Thứ 4 & Thứ 6 (không tách Social / Latin). Thêm sự kiện: thêm 1 object vào mảng KET_EVENTS.
   thu: ngày trong tuần theo giờ VN (0=CN … 6=T7) hoặc "moi" = mỗi ngày, dùng cho khung HÔM NAY; ten: tên; quan: mã quán; lich: chữ hiện dòng 2; href: link khi bấm; icon: emoji; mau/rgb: màu quán. */
window.KET_EVENTS = [
  { thu: [3, 5], ten: "Latin Dance", quan: "Kết Fai", lich: "Thứ 4 & Thứ 6", href: "pre-order-k5.html", preorder: true, freeEntry: true, badgeRow: true, anh: "img/su-kien/latin-dance-k5.jpg", anhPos: "top", anhLoai: "poster", icon: "💃", mau: "#9A5F8C", rgb: "154,95,140" },
  { thu: [5], ten: "Ladies Night", quan: "Kết Underground", lich: "Thứ 6 · Mua 1 tặng 1 cocktail", href: "k9.html", anh: "img/journal/q-k9.webp", anhPos: "center", anhLoai: "tam", icon: "💋", mau: "#B4483A", rgb: "180,72,58" },
  { thu: [2], ten: "You Are Bartender", quan: "Kết Bar", lich: "Thứ 3 · Vào quầy tự pha, giảm 50% ly đó", href: "k1.html", anh: "img/journal/lab-dem.webp", anhPos: "center", anhLoai: "tam", icon: "🍸", mau: "#C4622D", rgb: "196,98,45" },
  { thu: [3], ten: "Extra Happy Hour", quan: "Kết High", lich: "Thứ 4 · Mua 1 tặng 1 tới 21:30 · DJ Minh", href: "k2.html", anh: "img/journal/dj.webp", anhPos: "center", anhLoai: "tam", icon: "🎧", mau: "#6E8B4B", rgb: "110,139,75" },
  { thu: [0], ten: "Extra Happy Hour", quan: "Kết Fai", lich: "Chủ nhật · Mua 1 tặng 1 tới 21:30 · DJ Minh", href: "k5.html", anh: "img/journal/q-k5.webp", anhPos: "center", anhLoai: "tam", icon: "🎧", mau: "#9A5F8C", rgb: "154,95,140" },
  { thu: [6], ten: "Extra Happy Hour", quan: "Kết Underground", lich: "Thứ 7 · Mua 1 tặng 1 tới 21:30 · DJ Minh", href: "k9.html", anh: "img/journal/lab-dj.webp", anhPos: "center", anhLoai: "tam", icon: "🎧", mau: "#B4483A", rgb: "180,72,58" },
  { thu: "moi", ten: "Happy Hour", quan: "Tất cả các quán", lich: "Mỗi ngày 19:30–20:30 · Buy 1 round get 1 round", href: "#venue-list-home-wrap", anh: "img/journal/c2.webp", anhPos: "center", anhLoai: "tam", icon: "🥂", mau: "#5B7A37", rgb: "91,122,55" },
  { thu: "moi", ten: "Giảm 15%", quan: "Tất cả các quán", lich: "Mỗi ngày · Phi công / tiếp viên / bartender (xuất trình ID hoặc trang cá nhân)", href: "#venue-list-home-wrap", icon: "✈️", mau: "#C4883A", rgb: "196,136,58", teaserOnly: true }
];
(function(){
  function esc(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;"); }
  function tagHtml(e){
    if (e.badgeRow && e.freeEntry && e.preorder) {
      return '<span class="event-badge-row">' +
        '<span class="event-tag event-tag--free">Free entry</span>' +
        '<span class="event-tag event-tag--po">Pre-order ›</span></span>';
    }
    var inner = "";
    if (e.freeEntry) inner += '<span class="event-tag event-tag--free">Free entry</span>';
    if (e.preorder) inner += '<span class="event-tag event-tag--po">Pre-order ›</span>';
    if (!inner) return "";
    return '<span class="event-tags">' + inner + "</span>";
  }
  function badgeCls(e){
    if (e.badgeRow) return " has-badge-row";
    return e.freeEntry || e.preorder ? " has-event-tags" : "";
  }
  function render(){
    var root=document.getElementById("event-strip"); if(!root) return;
    var stripEvs = window.KET_EVENTS.filter(function(e){ return !e.teaserOnly; });
    root.classList.toggle('one', stripEvs.length===1);
    root.innerHTML = window.KET_EVENTS.map(function(e,i){
      if (e.teaserOnly) return "";
      var tags = "";
      if (e.freeEntry) tags += '<span class="ec-tag ec-tag--free">Free entry</span>';
      if (e.preorder) tags += '<span class="ec-tag ec-tag--po">Pre-order ›</span>';
      var img = e.anh ? '<img class="ec-anh" src="'+esc(e.anh)+'" alt="'+esc(e.ten+" · "+e.quan)+'" loading="lazy" decoding="async" style="object-position:50% '+(e.anhPos==="top"?"0%":"50%")+'">' : '<span class="ec-anh ec-anh--trong" aria-hidden="true">'+esc(e.icon)+'</span>';
      return '<a data-ev="'+i+'" class="event-card" href="'+esc(e.href)+'" style="--c:'+esc(e.mau)+';--rgb:'+esc(e.rgb)+'">'+img+
        (tags?'<span class="ec-tags">'+tags+'</span>':'')+
        '<span class="ec-text"><small>'+esc(e.quan)+'</small><b>'+esc(e.ten)+'</b><em>'+esc(e.lich)+'</em></span></a>';
    }).join("");
  }
  if (document.readyState==="loading") document.addEventListener("DOMContentLoaded",render); else render();
})();
