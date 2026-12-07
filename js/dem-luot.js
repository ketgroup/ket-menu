/* Bộ đếm lượt xem web menu Kết. Không gửi SĐT, tên, IP, user-agent.
   Nguồn lấy từ ?src= (hoặc utm_source/ref), giữ trong phiên để biết khách vào từ đâu. */
(function () {
  var SRC_RE = /^[a-z0-9-]{1,40}$/;
  var SK = 'ket_menu_src';
  var PK = 'ket_menu_phien';
  var HOST_OK = /ketgroup\.github\.io$/i;

  function qs() {
    try { return new URLSearchParams(location.search); } catch (e) { return new URLSearchParams(); }
  }
  function cleanSrc(v) {
    v = String(v || '').trim().toLowerCase();
    return SRC_RE.test(v) ? v : '';
  }
  function fromQuery() {
    var q = qs();
    return cleanSrc(q.get('src') || q.get('utm_source') || q.get('ref') || q.get('source'));
  }
  function fromRef(ref) {
    try { var h = new URL(ref).hostname.replace(/^www\./, '').toLowerCase(); }
    catch (e) { return ''; }
    if (/instagram\.com$|\.cdninstagram\.|ig\.me$/.test(h)) return 'instagram';
    if (/tiktok\.com$|tiktokv\.com$/.test(h)) return 'tiktok';
    if (/messenger\.com$|m\.me$/.test(h)) return 'messenger';
    if (/facebook\.com$|fb\.com$|fb\.me$/.test(h)) return 'facebook';
    if (/zalo\.me$|zaloapp\.com$|zalo\.cloud$/.test(h)) return 'zalo';
    if (/(^|\.)google\.|googleusercontent\.com$|\.g\.page$/.test(h)) return 'google';
    if (/tripadvisor\./.test(h)) return 'tripadvisor';
    if (/(^|\.)(t\.co|twitter\.com|x\.com)$/.test(h)) return 'x';
    if (/naver\.com$|blog\.naver\./.test(h)) return 'naver';
    if (/xiaohongshu\.com$|xhslink\.com$/.test(h)) return 'xiaohongshu';
    if (/note\.com$/.test(h)) return 'note';
    if (/(dzen\.ru|zen\.yandex)$/.test(h)) return 'dzen';
    return '';
  }
  function getSrc() {
    var s = fromQuery();
    if (s) {
      try { sessionStorage.setItem(SK, s); } catch (e) {}
      return s;
    }
    try { s = cleanSrc(sessionStorage.getItem(SK) || ''); if (s) return s; } catch (e) {}
    return fromRef(document.referrer) || '';
  }
  function phien() {
    var id = '';
    try { id = sessionStorage.getItem(PK) || ''; } catch (e) {}
    if (!id) {
      id = 'p' + Math.random().toString(36).slice(2, 10) + Date.now().toString(36);
      try { sessionStorage.setItem(PK, id); } catch (e) {}
    }
    return id.slice(0, 40);
  }
  function pathOf() {
    var p = location.pathname || '/';
    p = p.replace(/^\/ket-menu/, '') || '/';
    if (p.length > 1 && p.slice(-1) === '/') p = p.slice(0, -1);
    return p || '/';
  }
  function thietBi() {
    var w = window.innerWidth || 0;
    if (w && w < 768) return 'mobile';
    if (w && w < 1024) return 'tablet';
    return 'desktop';
  }
  function keepSrcInUrl(src) {
    if (!src || !history.replaceState) return;
    try {
      var u = new URL(location.href);
      if (u.searchParams.get('src')) return;
      u.searchParams.set('src', src);
      history.replaceState(null, '', u.pathname + u.search + u.hash);
    } catch (e) {}
  }
  function loadEndpoint(cb) {
    if (window.KET_FORM_ENDPOINT) return cb();
    var s = document.createElement('script');
    s.src = '/ket-menu/js/form-endpoint.js?v=20261207k';
    s.onload = function () { cb(); };
    s.onerror = function () { cb(); };
    document.head.appendChild(s);
  }
  function gui(payload) {
    var url = window.KET_FORM_ENDPOINT;
    if (!url) return;
    var body = JSON.stringify(payload);
    try {
      if (navigator.sendBeacon) {
        var blob = new Blob([body], { type: 'text/plain' });
        if (navigator.sendBeacon(url, blob)) return;
      }
    } catch (e) {}
    try {
      fetch(url, { method: 'POST', mode: 'no-cors', keepalive: true, body: body, headers: { 'Content-Type': 'text/plain' } });
    } catch (e2) {}
  }
  function chay() {
    if (location.protocol === 'file:') return;
    if (location.hostname !== 'localhost' && location.hostname !== '127.0.0.1' && !HOST_OK.test(location.hostname)) return;
    if (qs().get('dem') === '0') return;
    var src = getSrc();
    if (src) keepSrcInUrl(src);
    var payload = {
      form: 'luot-xem',
      path: pathOf(),
      src: src,
      referrer: (document.referrer || '').slice(0, 300),
      phien: phien(),
      ngon_ngu: (document.documentElement.lang || navigator.language || '').slice(0, 16),
      thiet_bi: thietBi()
    };
    loadEndpoint(function () { gui(payload); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', chay);
  else chay();
})();
