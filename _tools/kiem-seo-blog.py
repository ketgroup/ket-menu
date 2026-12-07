#!/usr/bin/env python3
"""Kiểm chuẩn SEO bài blog Kết (bộ chuẩn: ket-brain/mkt/CHUAN-SEO-BLOG.md).
  python3 _tools/kiem-seo-blog.py            # kiểm các bài có dòng  chuan: seo-v1
  python3 _tools/kiem-seo-blog.py --tat-ca   # kiểm mọi bài
Thoát mã 1 nếu có lỗi. Lỗi = phải sửa trước khi mở PR; cảnh báo = nên xem lại."""
import pathlib, re, sys, unicodedata
ROOT = pathlib.Path(__file__).resolve().parent.parent
TAT = "--tat-ca" in sys.argv
CAM = ["Round 2 miễn phí", "Round 2 free", "mua 1 tặng 1 round", "Buy 1 get 1 round", "DJ Minh", "Bảo Trâm", "Gia Bảo", "Hải Nguyễn", "anh Tín", "chị Quyên"]
def bo_dau(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
def front(p):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", p.read_text(encoding="utf8"), re.S)
    fm = {}
    for l in m.group(1).splitlines():
        if ":" in l: k, v = l.split(":", 1); fm[k.strip()] = v.strip()
    return fm, m.group(2).strip()
posts = []
for f in sorted((ROOT / "_noi-dung" / "blog").glob("*/*.md")):
    fm, body = front(f); posts.append((f, f.parent.name, fm, body))
loi = canh = 0; kw_seen = {}
for f, lg, fm, body in posts:
    if fm.get("trang_thai") != "xuat-ban": continue
    if not TAT and fm.get("chuan") != "seo-v1": continue
    E, W = [], []
    ten = "%s/%s" % (lg, f.name)
    kws = [k.strip() for k in fm.get("tu_khoa", "").split(",") if k.strip()]
    main = kws[0] if kws else ""
    if not (3 <= len(kws) <= 4): E.append("từ khoá: cần 1 chính + 2–3 phụ (đang %d)" % len(kws))
    t = fm["tieu_de"]
    if len(t) > 60: E.append("title %d ký tự (>60)" % len(t))
    if main and not bo_dau(t).startswith(bo_dau(main)): E.append("title phải mở đầu bằng từ khoá chính «%s»" % main)
    d = fm["mo_ta"]
    if not 140 <= len(d) <= 160: E.append("meta description %d ký tự (cần 140–160)" % len(d))
    if main and bo_dau(main) not in bo_dau(d): W.append("meta description không chứa từ khoá chính")
    s = fm["slug"]
    if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", s) or len(s) > 45: E.append("slug phải ASCII không dấu, ≤45 ký tự")
    if main and not all(w in s for w in []): pass
    h1 = re.findall(r"^# (.+)$", body, re.M)
    if len(h1) != 1 or h1[0].strip() != t: E.append("cần đúng 1 H1 trùng title")
    h2 = re.findall(r"^## (.+)$", body, re.M)
    if len(h2) < 4: E.append("cần ≥4 mục H2 (đang %d)" % len(h2))
    faq = re.findall(r"^### (.+)$", body.split("\n## ")[-1], re.M)
    if len(faq) < 2: E.append("mục cuối phải là Câu hỏi thường gặp với ≥2 câu ###")
    txt = re.sub(r"[#*\[\]()!]", " ", re.sub(r"\(([^)]*)\)", " ", body)) if False else re.sub(r"[#*\[\]()!]", " ", body)
    n = len(re.findall(r"\w+", txt))
    if not 800 <= n <= 1500: E.append("%d chữ (cần 800–1500)" % n)
    after_h1 = body.split("\n", 1)[1] if "\n" in body else body
    first100 = " ".join(re.findall(r"\S+", re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", after_h1))[:100])
    if main and bo_dau(main) not in bo_dau(first100): E.append("từ khoá chính chưa xuất hiện trong 100 chữ đầu")
    c = bo_dau(body).count(bo_dau(main)) if main else 0
    if c < 2: W.append("từ khoá chính chỉ %d lần" % c)
    if c > 10 or (n and c * len(main.split()) / n > 0.03): E.append("nhồi từ khoá chính (%d lần)" % c)
    imgs = re.findall(r"!\[([^\]]*)\]\(([^)\s]+)", body)
    if not imgs: E.append("thiếu ảnh")
    if main and not any(bo_dau(main) in bo_dau(a) for a, _ in imgs): E.append("không ảnh nào có alt chứa từ khoá chính")
    for a, src in imgs:
        p = ROOT / src
        if not p.exists(): E.append("ảnh không tồn tại: " + src)
        elif p.suffix != ".webp": E.append("ảnh không phải webp: " + src)
        elif p.stat().st_size > 120_000: W.append("ảnh >120KB: %s" % src)
    if not fm.get("anh_alt") or not (ROOT / fm["anh"]).exists(): E.append("thiếu anh/anh_alt")
    elif main and bo_dau(main) not in bo_dau(fm["anh_alt"]): W.append("anh_alt không chứa từ khoá chính")
    links = re.findall(r"\]\(([^)\s]+)\)", body)
    if not any(re.match(r"^k[1259]\.html$", l) for l in links): E.append("thiếu link tới trang menu quán (k1/k2/k5/k9.html)")
    bl = [l for l in links if l.startswith("blog/")]
    if len(set(bl)) < 2: E.append("cần ≥2 link nội bộ tới bài blog khác (đang %d)" % len(set(bl)))
    lq = [x.strip() for x in fm.get("lien_quan", "").split(",") if x.strip()]
    if len(lq) < 2: E.append("front matter lien_quan cần ≥2 slug")
    if not fm.get("quan"): E.append("front matter quan (k1,k2,k5,k9) để có nút chỉ đường + JSON-LD BarOrPub")
    for x in CAM:
        if x.lower() in body.lower() or x.lower() in d.lower(): E.append("chữ cấm: " + x)
    if re.search(r"(?<!\d)(0\d{9}|\+84\d{9})(?!\d)", body.replace(" ", "")) or re.search(r"\b0\d{2}[ .]?\d{7}\b", body): E.append("có số điện thoại trong bài")
    if main:
        k = (lg, bo_dau(main))
        if k in kw_seen: E.append("trùng từ khoá chính với %s" % kw_seen[k])
        kw_seen[k] = ten
    nh = fm.get("nhom")
    if nh and TAT is False:
        pass
    print("%s %s  (%d chữ, kw «%s»)" % ("✗" if E else "✓", ten, n, main))
    for e in E: print("    LỖI:", e)
    for w in W: print("    cảnh báo:", w)
    loi += len(E); canh += len(W)
# kiểm cặp vi/en trong nhóm
nhom = {}
for f, lg, fm, body in posts:
    if fm.get("chuan") == "seo-v1" or TAT: nhom.setdefault(fm.get("nhom"), set()).add(lg)
for g, ls in nhom.items():
    if g and not {"vi", "en"} <= ls: print("cảnh báo: nhóm %s thiếu cặp vi/en (có %s)" % (g, ",".join(sorted(ls)))); canh += 1
print("Tổng: %d lỗi, %d cảnh báo" % (loi, canh)); sys.exit(1 if loi else 0)
