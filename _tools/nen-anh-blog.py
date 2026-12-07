#!/usr/bin/env python3
"""Nén ảnh có sẵn của web thành webp nhẹ cho bài blog (img/blog/<ten>.webp).
  python3 _tools/nen-anh-blog.py img/su-kien/happy-hour-4quan/25.webp ten-moi [canh_dai_nhat=1000]
Chỉ dùng ảnh thật đã có trong repo. Mục tiêu dưới ~90 KB mỗi ảnh."""
import sys, pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
src, name = sys.argv[1], sys.argv[2]; mx = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
im = Image.open(ROOT / src).convert("RGB"); im.thumbnail((mx, mx), Image.LANCZOS)
out = ROOT / "img" / "blog" / (name + ".webp")
for q in (76, 70, 64, 58, 50):
    im.save(out, "WEBP", quality=q, method=6)
    if out.stat().st_size <= 95_000: break
print(out.relative_to(ROOT), im.size, out.stat().st_size // 1024, "KB")
