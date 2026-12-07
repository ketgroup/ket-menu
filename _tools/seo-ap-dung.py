#!/usr/bin/env python3
"""Áp SEO kỹ thuật cho các trang tĩnh của web menu Kết (t2305u).

Chạy lại bao nhiêu lần cũng được: khối SEO nằm giữa <!--seo:start--> và <!--seo:end-->,
mỗi lần chạy thay lại cả khối. Không đụng phần nội dung trang.
Nguồn tên/địa chỉ/giờ: js/venues.js (qua _tools/lay-quan.js). Đổi tên miền: sửa BASE.
"""
import json, re, subprocess, sys, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://ketgroup.github.io/ket-menu/"   # đổi khi có tên miền riêng
SITE = "Kết Group"

Q = json.loads(subprocess.check_output(["node", str(ROOT / "_tools" / "lay-quan.js")]))
V = Q["venues"]
TEL = "+84" + Q["hotline"]["phone"].lstrip("0")

# Giờ có cấu trúc cho JSON-LD — phải khớp chữ trong js/venues.js (script kiểm bên dưới).
GIO = {
    "k1": [("19:00", "02:30")],
    "k2": [("19:00", "02:30")],
    "k5": [("16:00", "22:30"), ("19:00", "02:30")],   # bếp & cà phê 16:00–22:30; cocktail 19:00–02:30
    "k9": [("19:00", "02:30")],
}
NGAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]  # quán không nghỉ ngày nào (Brain 12/11)

# Fanpage/Instagram/Tripadvisor: đúng như đang ghi trong privacy.html và js/venues.js
MXH = {
    "k1": ["https://www.facebook.com/ketbar9099", "https://www.instagram.com/info.ketbar1/"],
    "k2": ["https://www.facebook.com/profile.php?id=100093497124705", "https://www.instagram.com/info.kethigh/"],
    "k5": ["https://www.facebook.com/profile.php?id=61584188585423", "https://www.instagram.com/info.ketfai/"],
    "k9": ["https://www.facebook.com/profile.php?id=61590487478888", "https://www.instagram.com/info.ketunderground/"],
}
ANH_QUAN = {k: "img/%s-1.jpg" % k if k != "k5" else "img/k5-douong-1.jpg" for k in V}

def kiem_gio():
    for k, spans in GIO.items():
        txt = " ".join(V[k]["hours"]).replace(" ", "")
        for a, b in spans:
            if a.replace(" ", "") not in txt or b not in txt:
                sys.exit("Giờ JSON-LD của %s (%s–%s) không khớp js/venues.js: %s" % (k, a, b, V[k]["hours"]))

def dia_chi(k):
    a = V[k]["address"]
    a = re.sub(r",\s*Đà Nẵng$", "", a)
    d = {"@type": "PostalAddress", "streetAddress": a, "addressLocality": "Đà Nẵng", "addressCountry": "VN"}
    if V[k].get("addressRegion"):
        d["addressRegion"] = V[k]["addressRegion"]
    if V[k].get("postalCode"):
        d["postalCode"] = V[k]["postalCode"]
    return d

def quan_ld(k, day_du=True):
    v = V[k]
    d = {
        "@type": "BarOrPub",
        "@id": BASE + "#" + k,
        "name": v["title"],
        "alternateName": v["code"],
        "url": BASE + v["href"],
        "hasMenu": BASE + v["href"],
        "image": BASE + ANH_QUAN[k],
        "logo": BASE + v["logo"],
        "address": dia_chi(k),
        "telephone": TEL,
        "priceRange": "%s–%s VND" % (format(v["price"]["from"] * 1000, ",").replace(",", "."), format(v["price"]["to"] * 1000, ",").replace(",", ".")),
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": NGAY, "opens": a, "closes": b} for a, b in GIO[k]
        ],
        "parentOrganization": {"@id": BASE + "#ket-group"},
    }
    same = list(MXH[k])
    if v.get("tripadvisor"): same.append(v["tripadvisor"])
    if v.get("maps"): same.append(v["maps"])
    d["sameAs"] = same
    if v.get("maps"): d["hasMap"] = v["maps"]
    geo = v.get("geo") or {}
    if geo.get("lat") is not None and geo.get("lng") is not None:
        d["geo"] = {"@type": "GeoCoordinates", "latitude": geo["lat"], "longitude": geo["lng"]}
    d["servesCuisine"] = "Cocktails"
    # Không thêm aggregateRating (không tự khai điểm).
    return d

ORG = {
    "@type": "Organization", "@id": BASE + "#ket-group", "name": SITE, "url": BASE,
    "logo": BASE + "img/logos/ket-logo-mau.png",
    "description": "Chuỗi quán cocktail bar Kết tại Đà Nẵng: Kết Bar, Kết High, Kết Fai, Kết Underground.",
}

# ——— Cấu hình từng trang ———
P = {}
P["index.html"] = dict(
    title="Kết Group – Cocktail bar Đà Nẵng: menu 4 quán Kết",
    desc="Menu, giờ mở cửa, địa chỉ và sự kiện của 4 quán Kết ở Đà Nẵng: Kết Bar, Kết High, Kết Fai, Kết Underground. Happy Hour mỗi ngày 19:30–20:30.",
    path="", og="img/og/ket-group.jpg",
    ld=lambda: {"@context": "https://schema.org", "@graph": [dict(ORG, **{"sameAs": [u for k in V for u in MXH[k]]})] + [quan_ld(k) for k in V]
                 + [{"@type": "WebSite", "@id": BASE + "#web", "url": BASE, "name": SITE, "inLanguage": "vi", "publisher": {"@id": BASE + "#ket-group"}}]},
)
P["k1.html"] = dict(
    title="Menu Kết Bar (K1) – Cocktail bar Đà Nẵng, 04 Phan Kế Bính",
    desc="Menu Kết Bar (K1) tại 04 Phan Kế Bính, Hải Châu, Đà Nẵng: cocktail signature theo cảm xúc, đón khách từ 19:00, phục vụ đồ uống 19:30–02:30.",
    path="k1.html", og=ANH_QUAN["k1"], venue="k1")
P["k2.html"] = dict(
    title="Menu Kết High (K2) – Cocktail bar Đà Nẵng, 200 Bạch Đằng",
    desc="Menu Kết High (K2), tầng 3, 200 Bạch Đằng, Đà Nẵng: cocktail signature theo vùng miền Việt Nam, đón khách từ 19:00, phục vụ đồ uống 19:30–02:30.",
    path="k2.html", og=ANH_QUAN["k2"], venue="k2")
P["k5.html"] = dict(
    title="Menu Kết Fai (K5) – Cocktail bar & Café Đà Nẵng, 138 Đỗ Bá",
    desc="Menu Kết Fai (K5) tại 138 Đỗ Bá, Đà Nẵng: bếp và cà phê 16:00–22:30, cocktail 19:00–02:30, đêm nhảy Bachata, Salsa, Kizomba.",
    path="k5.html", og=ANH_QUAN["k5"], venue="k5")
P["k9.html"] = dict(
    title="Menu Kết Underground (K9) – Cocktail bar Đà Nẵng, Bạch Đằng",
    desc="Menu Kết Underground (K9) tại 106 Bạch Đằng – 04 Hùng Vương, Đà Nẵng: cocktail signature, DJ cuối tuần, đón khách từ 19:00, đồ uống 19:30–02:30.",
    path="k9.html", og=ANH_QUAN["k9"], venue="k9")
P["gioi-thieu.html"] = dict(
    title="Về Kết – Câu chuyện chuỗi cocktail bar Kết Đà Nẵng",
    desc="Kết hình thành ngày 2/11/2022 từ một kho hoa cũ và nhỏ. Tìm hiểu cách Kết làm việc và 4 quán Kết Bar, Kết High, Kết Fai, Kết Underground.",
    path="gioi-thieu.html", og="img/og/ket-group.jpg")
P["thanh-vien.html"] = dict(
    title="Thẻ thành viên Kết – Tích điểm, lên hạng, giảm đến 15%",
    desc="Thẻ thành viên Kết Group: tích điểm, lên hạng và giảm đến 15% tại cả 4 quán Kết ở Đà Nẵng. Hỏi nhân viên để làm thẻ.",
    path="thanh-vien.html", og="img/og/ket-group.jpg")
P["pre-order-k5.html"] = dict(
    title="Pre-order Social Dance Night – Kết Fai Đà Nẵng",
    desc="Đặt món trước cho đêm Social Dance tại Kết Fai (138 Đỗ Bá, Đà Nẵng). Quán gọi lại xác nhận đơn.",
    path="pre-order-k5.html", og=ANH_QUAN["k5"])
P["ung-tuyen.html"] = dict(
    title="Ứng tuyển làm việc tại Kết Group – Đà Nẵng",
    desc="Gửi hồ sơ ứng tuyển vào đội ngũ các quán Kết ở Đà Nẵng: Kết Bar, Kết High, Kết Fai, Kết Underground.",
    path="ung-tuyen.html", og="img/og/ket-group.jpg")
P["privacy.html"] = dict(
    title="Chính sách bảo mật – Privacy Policy – Kết Group",
    desc="Chính sách bảo mật của web menu Kết Group: dữ liệu thu thập, mục đích sử dụng và cách liên hệ qua fanpage các quán.",
    path="privacy.html", og="img/og/ket-group.jpg")

def khoi(cfg):
    url = BASE + cfg["path"]
    og = BASE + cfg["og"]
    e = html.escape
    L = [
        "<!--seo:start-->",
        '<meta name="description" content="%s">' % e(cfg["desc"], True),
        '<link rel="canonical" href="%s">' % url,
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="%s">' % SITE,
        '<meta property="og:locale" content="vi_VN">',
        '<meta property="og:title" content="%s">' % e(cfg["title"], True),
        '<meta property="og:description" content="%s">' % e(cfg["desc"], True),
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:image" content="%s">' % og,
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % e(cfg["title"], True),
        '<meta name="twitter:description" content="%s">' % e(cfg["desc"], True),
        '<meta name="twitter:image" content="%s">' % og,
    ]
    ld = None
    if "ld" in cfg: ld = cfg["ld"]()
    elif "venue" in cfg:
        ld = dict(quan_ld(cfg["venue"]), **{"@context": "https://schema.org"})
    if ld:
        L.append('<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    L.append("<!--seo:end-->")
    return "\n".join(L)

def ap(file, cfg):
    p = ROOT / file
    s = p.read_text(encoding="utf8")
    s = re.sub(r"\n?<!--seo:start-->.*?<!--seo:end-->", "", s, flags=re.S)
    s, n = re.subn(r"<title>.*?</title>", "<title>%s</title>" % html.escape(cfg["title"], False), s, count=1, flags=re.S)
    if n != 1: sys.exit("không thấy <title> trong " + file)
    if "</head>" not in s: sys.exit("không thấy </head> trong " + file)
    s = s.replace("</head>", khoi(cfg) + "\n</head>", 1)
    p.write_text(s, encoding="utf8")

def alt_menu():
    """Alt rõ nghĩa hơn cho ảnh trang menu: «Menu Kết Bar – trang 3» → «Menu Kết Bar (K1) Đà Nẵng – trang 3»."""
    for k in V:
        f = ROOT / V[k]["href"]
        s = f.read_text(encoding="utf8")
        ten = V[k]["title"]
        s2 = re.sub(r'alt="Menu %s – ([^"]*)"' % re.escape(ten), lambda m: 'alt="Menu %s (%s) Đà Nẵng – %s"' % (ten, V[k]["code"], m.group(1)), s)
        if s2 != s: f.write_text(s2, encoding="utf8")

if __name__ == "__main__":
    kiem_gio()
    for f, c in P.items(): ap(f, c)
    alt_menu()
    print("Đã áp SEO cho", len(P), "trang")
