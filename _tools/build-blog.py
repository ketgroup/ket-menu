#!/usr/bin/env python3
"""Dựng Blog tĩnh cho web menu Kết (t2305u). Không cần thư viện ngoài (có Pillow thì tạo ảnh OG jpg).

  python3 _tools/build-blog.py                  # chỉ bài trang_thai: xuat-ban  → blog/, sitemap.xml
  python3 _tools/build-blog.py --nhap THU_MUC   # thêm bài nháp từ THU_MUC (chỉ để xem thử, trang noindex)

Nguồn bài: _noi-dung/blog/<ngon-ngu>/*.md  (đầu file giữa hai dòng --- :
  tieu_de, slug, mo_ta, tu_khoa, ngay, cap_nhat, trang_thai (xuat-ban | nhap), anh, anh_alt, nhom)
Đa ngôn ngữ: mỗi ngôn ngữ một thư mục /blog/<lang>/ ; bài cùng `nhom` ở các ngôn ngữ khác sẽ được nối bằng hreflang.
Thêm ngôn ngữ: điền LANGS + UI cho ngôn ngữ đó rồi tạo _noi-dung/blog/<lang>/. Hiện chỉ có «vi» (mặc định).
"""
import argparse, html, json, pathlib, re, shutil, subprocess, sys
from thanh_tab_site import site_nav

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://ketgroup.github.io/ket-menu/"   # đổi khi có tên miền riêng (đồng bộ với seo-ap-dung.py)
SITE = "Kết Group"
DEFAULT = "vi"
LANGS = {
    "vi": dict(hreflang="vi", og="vi_VN"),
    "en": dict(hreflang="en", og="en_US"),   # chưa viết bài — đã dựng sẵn cấu trúc
    "ko": dict(hreflang="ko", og="ko_KR"),
    "zh": dict(hreflang="zh", og="zh_CN"),
    "ru": dict(hreflang="ru", og="ru_RU"),
    "hi": dict(hreflang="hi", og="hi_IN"),
}
UI = {
    "vi": dict(
        home="Menu Kết", blog="Blog", blog_title="Blog Kết – Gợi ý quán cocktail và đồ uống ở Đà Nẵng",
        blog_desc="Bài viết từ Kết Group: gợi ý quán cocktail ở Đà Nẵng, ly signature, sự kiện và cách chọn quán hợp với buổi tối của bạn.",
        blog_h1="Blog Kết", blog_sub="Gợi ý quán cocktail và đồ uống ở Đà Nẵng",
        empty="Các bài viết đầu tiên sắp ra mắt. Trong lúc chờ, mời bạn xem menu 4 quán Kết.",
        read="Đọc bài", draft="BẢN NHÁP – chưa công khai", published="Đăng ngày",
        cta_h="Xem menu và đặt bàn", cta_p="Chọn quán, xem menu và giờ mở cửa. Đặt bàn qua hotline hoặc Zalo (cùng một số). Giá chưa gồm 5% phí dịch vụ.",
        cta_menu="Xem menu", cta_call="Gọi đặt bàn", cta_zalo="Nhắn Zalo đặt bàn", hours="Giờ", addr="Địa chỉ",
        crumb_home="Trang chủ", footer="Chính sách bảo mật / Privacy Policy", months=None,
    ),
}

def rd(p): return pathlib.Path(p).read_text(encoding="utf8")
Q = json.loads(subprocess.check_output(["node", str(ROOT / "_tools" / "lay-quan.js")]))
V, ORDER, HOT = Q["venues"], Q["order"], Q["hotline"]
CSS_V = "20261207d"

def esc(s): return html.escape(s, quote=True)

# ——— Markdown tối giản ———
def parse_front(txt):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
    if not m: raise SystemExit("thiếu đầu file --- ---")
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1); fm[k.strip()] = v.strip()
    return fm, m.group(2).strip()

def img_size(rel):
    try:
        from PIL import Image
        with Image.open(ROOT / rel) as im: return im.size
    except Exception:
        return (None, None)

def inline(s, up):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    def link(m):
        u = m.group(2).replace("&amp;", "&")
        if not re.match(r"^(https?:|tel:|mailto:|#)", u): u = up + u
        return '<a href="%s">%s</a>' % (esc(u), m.group(1))
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)

def md2html(body, up):
    out, para, lst = [], [], []
    h1 = None; faq = []; cur_q = None; in_faq = False
    def flush_p():
        nonlocal para
        if para: out.append("<p>%s</p>" % inline(" ".join(para), up)); para = []
    def flush_l():
        nonlocal lst
        if lst: out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x, up) for x in lst)); lst = []
    for line in body.splitlines():
        t = line.rstrip()
        if not t.strip(): flush_p(); flush_l(); continue
        m = re.match(r"^(#{1,3})\s+(.*)$", t)
        if m:
            flush_p(); flush_l()
            n, txt = len(m.group(1)), m.group(2).strip()
            if n == 1:
                h1 = txt; out.append("<h1>%s</h1>" % inline(txt, up))
            else:
                out.append("<h%d>%s</h%d>" % (n, inline(txt, up), n))
            continue
        m = re.match(r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)$', t.strip())
        if m:
            flush_p(); flush_l()
            alt, src, cap = m.group(1), m.group(2), m.group(3)
            w, h = img_size(src)
            wh = ' width="%d" height="%d"' % (w, h) if w else ""
            out.append('<figure><img src="%s" alt="%s"%s loading="lazy" decoding="async">%s</figure>' % (esc(up + src), esc(alt), wh, ("<figcaption>%s</figcaption>" % esc(cap)) if cap else ""))
            continue
        m = re.match(r"^[-*]\s+(.*)$", t)
        if m: flush_p(); lst.append(m.group(1)); continue
        para.append(t.strip())
    flush_p(); flush_l()
    return "\n".join(out), h1

# ——— Dựng trang ———
def hreflangs(group_posts, cur):
    L = []
    if len(group_posts) > 1 or True:
        for lg, p in sorted(group_posts.items()):
            L.append('<link rel="alternate" hreflang="%s" href="%s">' % (LANGS[lg]["hreflang"], BASE + p))
        if DEFAULT in group_posts:
            L.append('<link rel="alternate" hreflang="x-default" href="%s">' % (BASE + group_posts[DEFAULT]))
    return L

def head(lang, title, desc, canon_path, og_img, robots, extra=(), og_type="website"):
    u = UI[lang]
    L = ['<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
         "<title>%s</title>" % esc(title), '<meta name="description" content="%s">' % esc(desc),
         '<link rel="canonical" href="%s">' % (BASE + canon_path)]
    if robots: L.append('<meta name="robots" content="%s">' % robots)
    L += ['<meta name="theme-color" content="#faf5e8">',
          '<link rel="icon" type="image/png" href="%simg/logos/favicon.png">' % "{UP}",
          '<link rel="apple-touch-icon" href="%simg/logos/apple-touch-icon.png">' % "{UP}",
          '<meta property="og:type" content="%s">' % og_type, '<meta property="og:site_name" content="%s">' % SITE,
          '<meta property="og:locale" content="%s">' % LANGS[lang]["og"],
          '<meta property="og:title" content="%s">' % esc(title), '<meta property="og:description" content="%s">' % esc(desc),
          '<meta property="og:url" content="%s">' % (BASE + canon_path), '<meta property="og:image" content="%s">' % og_img,
          '<meta name="twitter:card" content="summary_large_image">', '<meta name="twitter:title" content="%s">' % esc(title),
          '<meta name="twitter:description" content="%s">' % esc(desc), '<meta name="twitter:image" content="%s">' % og_img]
    L += list(extra)
    L += ['<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
          '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&family=Playfair+Display:wght@600;700&display=swap&subset=vietnamese">',
          '<link rel="stylesheet" href="%scss/app.css?v=20261207d">' % "{UP}",
          '<link rel="stylesheet" href="%scss/thien-nhien.css?v=20261207d">' % "{UP}",
          '<link rel="stylesheet" href="%scss/blog.css?v=%s">' % ("{UP}", CSS_V),
          '<script src="%sjs/i18n.js?v=20261207d"></script>' % "{UP}"]
    return "\n".join(L)

def ld(obj): return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

def cta(lang, up):
    u = UI[lang]; tel = HOT["phone"]
    cards = []
    for k in ORDER:
        v = V[k]
        cards.append('<a class="bl-quan" href="%s%s"><img src="%s%s" alt="Logo %s" width="44" height="44"><span><b>%s</b><small>%s</small><small>%s</small></span><em>%s</em></a>' % (
            up, v["href"], up, v["logo"], esc(v["title"]), esc(v["title"]), esc(v["address"]), esc(" · ".join(v["hours"])), esc(u["cta_menu"])))
    return ('<section class="bl-cta" aria-labelledby="bl-cta-h"><h2 id="bl-cta-h">%s</h2><p>%s</p><div class="bl-quans">%s</div>'
            '<div class="bl-nut"><a class="bl-btn bl-btn--chinh" href="tel:%s">%s %s</a><a class="bl-btn" href="https://zalo.me/%s" rel="noopener noreferrer" target="_blank">%s</a></div></section>') % (
        esc(u["cta_h"]), esc(u["cta_p"]), "".join(cards), tel, esc(u["cta_call"]), esc(HOT["phoneDisplay"]), tel, esc(u["cta_zalo"]))

def shell(lang, up, head_html, inner, draft=False):
    u = UI[lang]
    banner = '<div class="bl-nhap">%s</div>' % esc(u["draft"]) if draft else ""
    return ('<!doctype html>\n<html lang="%s">\n<head>\n%s\n</head>\n<body class="bl" data-site-tab="blog">%s\n'
            '<header class="bl-nav"><a class="bl-back" href="%s">← %s</a><a class="bl-blog" href="%sblog/%s/">%s</a></header>\n'
            '<main class="bl-main">\n%s\n</main>\n'
            '<footer class="bl-foot"><a href="%sprivacy.html">%s</a></footer>\n'
            '%s\n<script src="%sjs/app.js?v=20261124a" defer></script>\n</body>\n</html>\n') % (
        lang, head_html.replace("{UP}", up), banner, up, esc(u["home"]), up, lang, esc(u["blog"]), inner, up, esc(u["footer"]), site_nav(up), up)

def og_jpg(slug, rel):
    """Ảnh OG jpg 1200×630 từ ảnh bài (webp → jpg cho Facebook/Zalo/Google)."""
    try:
        from PIL import Image
    except Exception:
        return BASE + rel
    with Image.open(ROOT / rel) as im:
        im = im.convert("RGB"); W, H = 1200, 630
        r = max(W / im.width, H / im.height); im = im.resize((int(im.width * r + .5), int(im.height * r + .5)))
        x, y = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((x, y, x + W, y + H))
        d = ROOT / "blog" / "img"; d.mkdir(parents=True, exist_ok=True)
        im.save(d / (slug + ".jpg"), quality=84)
    return BASE + "blog/img/%s.jpg" % slug

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--nhap", help="thư mục chứa bài nháp để xem thử (noindex)")
    a = ap.parse_args()
    src_dirs = [ROOT / "_noi-dung" / "blog"]
    posts = {}   # lang -> list
    def nap(dirp, force_draft):
        for lang in LANGS:
            d = dirp / lang
            if not d.is_dir(): continue
            for f in sorted(d.glob("*.md")):
                fm, body = parse_front(rd(f))
                st = fm.get("trang_thai", "nhap")
                if force_draft: st = "nhap"
                if st != "xuat-ban" and not a.nhap: continue
                for req in ("tieu_de", "slug", "mo_ta", "ngay", "anh"):
                    if not fm.get(req): sys.exit("%s thiếu %s" % (f.name, req))
                posts.setdefault(lang, []).append(dict(fm=fm, body=body, st=st, lang=lang, file=f))
    for d in src_dirs: nap(d, False)
    miss = [l for l in posts if l not in UI]
    if miss: sys.exit('Chưa có chuỗi giao diện UI cho ngôn ngữ: %s (thêm vào UI trong build-blog.py)' % ', '.join(miss))
    if a.nhap: nap(pathlib.Path(a.nhap), True)

    # xoá bản dựng cũ của blog/ (toàn bộ là file sinh ra)
    bd = ROOT / "blog"
    if bd.exists(): shutil.rmtree(bd)
    # bài theo nhóm để hreflang
    by_group = {}
    for lg, L in posts.items():
        for p in L:
            p["path"] = "blog/%s/%s/" % (lg, p["fm"]["slug"])
            by_group.setdefault(p["fm"].get("nhom") or (lg + ":" + p["fm"]["slug"]), {})[lg] = p
    pub_langs = {lg for lg, L in posts.items() if any(p["st"] == "xuat-ban" for p in L)}

    for lg in sorted(set(posts) | {DEFAULT}):
        u = UI[lg]; L = sorted(posts.get(lg, []), key=lambda p: p["fm"]["ngay"], reverse=True)
        for p in L:
            fm = p["fm"]; up = "../../../"
            html_body, h1 = md2html(p["body"], up)
            og = og_jpg(fm["slug"], fm["anh"])
            canon = p["path"]; draft = p["st"] != "xuat-ban"
            grp = {l: q["path"] for l, q in by_group[fm.get("nhom") or (lg + ":" + fm["slug"])].items() if q["st"] == "xuat-ban"}
            extra = hreflangs(grp, lg) if (not draft and grp) else []
            art = {"@context": "https://schema.org", "@type": "Article", "headline": fm["tieu_de"], "description": fm["mo_ta"],
                   "image": [og], "datePublished": fm["ngay"], "dateModified": fm.get("cap_nhat", fm["ngay"]), "inLanguage": LANGS[lg]["hreflang"],
                   "author": {"@type": "Organization", "name": SITE, "url": BASE}, "publisher": {"@type": "Organization", "name": SITE, "url": BASE, "logo": {"@type": "ImageObject", "url": BASE + "img/logos/ket-logo-mau.png"}},
                   "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + canon}}
            if fm.get("tu_khoa"): art["keywords"] = fm["tu_khoa"]
            bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": u["crumb_home"], "item": BASE},
                {"@type": "ListItem", "position": 2, "name": u["blog"], "item": BASE + "blog/%s/" % lg},
                {"@type": "ListItem", "position": 3, "name": fm["tieu_de"], "item": BASE + canon}]}
            extra += [ld(art), ld(bc)]
            hd = head(lg, fm["tieu_de"], fm["mo_ta"], canon, og, "noindex,nofollow" if draft else None, extra, "article")
            meta = '<p class="bl-ngay">%s %s</p>' % (esc(u["published"]), esc(fm["ngay"].split("-")[2] + "/" + fm["ngay"].split("-")[1] + "/" + fm["ngay"].split("-")[0]))
            # đặt dòng ngày ngay sau H1
            html_body = html_body.replace("</h1>", "</h1>\n" + meta, 1)
            inner = '<article class="bl-bai">\n%s\n</article>\n%s' % (html_body, cta(lg, up))
            outp = ROOT / p["path"]; outp.mkdir(parents=True, exist_ok=True)
            (outp / "index.html").write_text(shell(lg, up, hd, inner, draft), encoding="utf8")

        # trang danh sách
        up = "../../"
        pubs = [p for p in L if p["st"] == "xuat-ban"]
        shown = L
        cards = []
        for p in shown:
            fm = p["fm"]
            cards.append('<a class="bl-the" href="%s/"><img src="%s%s" alt="%s" loading="lazy"><span class="bl-the-txt"><b>%s</b><span>%s</span><em>%s%s</em></span></a>' % (
                esc(fm["slug"]), up, esc(fm["anh"]), esc(fm.get("anh_alt", "")), esc(fm["tieu_de"]), esc(fm["mo_ta"]), esc(u["read"]), (" · " + esc(u["draft"])) if p["st"] != "xuat-ban" else ""))
        listing = '<div class="bl-ds">%s</div>' % "".join(cards) if cards else '<p class="bl-trong">%s</p>' % esc(u["empty"])
        inner = '<div class="bl-dau"><h1>%s</h1><p>%s</p></div>\n%s\n%s' % (esc(u["blog_h1"]), esc(u["blog_sub"]), listing, cta(lg, up) if not cards else "")
        robots = None if pubs else "noindex,follow"
        extra = []
        if pubs:
            extra += [('<link rel="alternate" hreflang="%s" href="%sblog/%s/">' % (LANGS[l]["hreflang"], BASE, l)) for l in sorted(pub_langs)]
            if DEFAULT in pub_langs: extra.append('<link rel="alternate" hreflang="x-default" href="%sblog/%s/">' % (BASE, DEFAULT))
            extra.append(ld({"@context": "https://schema.org", "@type": "Blog", "name": u["blog_h1"], "url": BASE + "blog/%s/" % lg, "inLanguage": LANGS[lg]["hreflang"],
                             "publisher": {"@type": "Organization", "name": SITE, "url": BASE}}))
        hd = head(lg, u["blog_title"], u["blog_desc"], "blog/%s/" % lg, BASE + "img/og/ket-group.jpg", robots, extra)
        outp = ROOT / "blog" / lg; outp.mkdir(parents=True, exist_ok=True)
        (outp / "index.html").write_text(shell(lg, up, hd, inner, False), encoding="utf8")

    # /blog/ → ngôn ngữ mặc định
    (ROOT / "blog").mkdir(exist_ok=True)
    (ROOT / "blog" / "index.html").write_text(
        '<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="robots" content="noindex,follow">'
        '<link rel="canonical" href="%sblog/%s/"><meta http-equiv="refresh" content="0; url=%s/"><title>Blog Kết</title>'
        '<script>location.replace("%s/");</script></head><body><a href="%s/">Blog Kết</a></body></html>\n' % (BASE, DEFAULT, DEFAULT, DEFAULT, DEFAULT), encoding="utf8")

    # liên kết «Blog» ở chân trang chủ: chỉ hiện khi có bài công khai
    ix = ROOT / "index.html"; s = rd(ix)
    if "<!--blog-link:start-->" not in s:
        s = s.replace('<footer class="site-footer">', '<footer class="site-footer"><!--blog-link:start--><!--blog-link:end-->', 1)
    lk = ('<a href="blog/%s/">%s</a> · ' % (DEFAULT, UI[DEFAULT]["blog"])) if DEFAULT in pub_langs else ""
    s = re.sub(r"<!--blog-link:start-->.*?<!--blog-link:end-->", "<!--blog-link:start-->%s<!--blog-link:end-->" % lk, s, flags=re.S)
    ix.write_text(s, encoding="utf8")

    # sitemap.xml — chỉ trang công khai
    urls = [(BASE, None, [])]
    for f in ("k1.html", "k2.html", "k5.html", "k9.html", "gioi-thieu.html", "thanh-vien.html", "pre-order-k5.html", "ung-tuyen.html", "privacy.html"):
        urls.append((BASE + f, None, []))
    for lg in sorted(pub_langs):
        urls.append((BASE + "blog/%s/" % lg, None, []))
    for grp in by_group.values():
        pubg = {l: q for l, q in grp.items() if q["st"] == "xuat-ban"}
        for l, q in sorted(pubg.items()):
            alts = [(LANGS[x]["hreflang"], BASE + y["path"]) for x, y in sorted(pubg.items())]
            if DEFAULT in pubg: alts.append(("x-default", BASE + pubg[DEFAULT]["path"]))
            urls.append((BASE + q["path"], q["fm"].get("cap_nhat", q["fm"]["ngay"]), alts if len(pubg) > 1 else []))
    X = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for loc, lm, alts in urls:
        X.append("<url><loc>%s</loc>%s%s</url>" % (esc(loc), ("<lastmod>%s</lastmod>" % lm) if lm else "",
                 "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (h, esc(hr)) for h, hr in alts)))
    X.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(X) + "\n", encoding="utf8")
    n = sum(1 for L in posts.values() for p in L)
    print("Đã dựng: %d bài (%d công khai), %d ngôn ngữ có bài" % (n, sum(1 for L in posts.values() for p in L if p["st"] == "xuat-ban"), len(posts)))

if __name__ == "__main__":
    main()
