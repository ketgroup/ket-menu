// In ra JSON thông tin 4 quán từ js/venues.js (MỘT NGUỒN: tên, địa chỉ, giờ, hotline, link mạng).
const fs = require("fs"), path = require("path");
global.window = {}; global.document = { documentElement: { getAttribute: () => "vi" } };
eval(fs.readFileSync(path.join(__dirname, "..", "js", "venues.js"), "utf8"));
const W = global.window;
const out = { hotline: W.KET_HOTLINE, order: W.KET_VENUE_ORDER, venues: {} };
W.KET_VENUE_ORDER.forEach(function (k) {
  const v = W.KET_VENUES[k];
  out.venues[k] = { id: v.id, code: v.code, title: v.title, tagline: v.tagline, href: v.href, logo: v.logo, address: v.address, hours: v.hours, price: v.price, tripadvisor: v.tripadvisor || null, maps: v.maps || null, placeId: v.placeId || null, reviewUrl: v.reviewUrl || null, geo: v.geo || null, addressRegion: v.addressRegion || null, postalCode: v.postalCode || null };
});
process.stdout.write(JSON.stringify(out));
