"""Thanh tab chính 5 nút — Trang chủ, Thành viên, Blog, Về Kết, Ứng tuyển (t2323u)."""

ICON_HOME = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M5.5 10.5 12 5l6.5 5.5V19a1 1 0 01-1 1h-4.5v-5.5h-3V20H6.5a1 1 0 01-1-1v-8.5z"/>'
    "</svg>"
)
ICON_MEMBER = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<rect x="3.5" y="6" width="17" height="12" rx="2.5"/>'
    '<path d="M3.5 10.5h17M7 15h3"/>'
    "</svg>"
)
ICON_BLOG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 5.5c-1.6-1-3.5-1.5-5.5-1.5H4v14h2.5c2 0 3.9.5 5.5 1.5 1.6-1 3.5-1.5 5.5-1.5H20v-14h-2.5c-2 0-3.9.5-5.5 1.5z"/>'
    '<path d="M12 5.5v14"/>'
    "</svg>"
)
ICON_ABOUT = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 11.5a3 3 0 100-6 3 3 0 000 6z"/>'
    '<path d="M6.5 20v-.8a5.5 5.5 0 0111 0v.8"/>'
    "</svg>"
)
ICON_APPLY = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<rect x="4" y="3" width="16" height="18" rx="2"/>'
    '<path d="M8 8h8M8 12h8M8 16h5"/>'
    "</svg>"
)


def site_nav(up=""):
    """up: '' ở gốc repo, '../../' ở /blog/vi/, '../../../' ở trang bài."""

    def href(path):
        if path == "home":
            return up if up else "./"
        return up + path

    def item(tab, path, icon, label):
        return (
            '<a class="tab-item" href="%s" data-site-tab="%s">'
            '<span class="tab-icon" aria-hidden="true">%s</span>'
            '<span class="tab-label">%s</span></a>'
            % (href(path), tab, icon, label)
        )

    items = [
        item("home", "home", ICON_HOME, "Trang chủ"),
        item("member", "thanh-vien.html", ICON_MEMBER, "Thành viên"),
        item("blog", "blog/vi/", ICON_BLOG, "Blog"),
        item("about", "gioi-thieu.html", ICON_ABOUT, "Về Kết"),
        item("apply", "ung-tuyen.html", ICON_APPLY, "Ứng tuyển"),
    ]
    return (
        '<nav class="ios-tab-bar ios-tab-bar--site" aria-label="Điều hướng chính">'
        + "".join(items)
        + "</nav>"
    )
