from django import template
from django.utils.html import format_html, escape

register = template.Library()


@register.simple_tag
def avatar(user, size=44, extra_style='', badge=False, badge_border='#2a3544'):
    """
    Renders a circular avatar for `user`.
    - Shows profile picture if uploaded.
    - Falls back to first initial on missing picture or broken image.
    - `size`         : diameter in px
    - `extra_style`  : extra CSS applied to the outer element
    - `badge`        : if True, renders a small blue dot (online-style indicator)
    - `badge_border` : background colour of the border ring around the badge dot
    """
    username  = escape(user.username)
    initial   = escape(user.username[:1].upper())
    font_size = max(12, size // 2)

    try:
        pic = user.profile.profile_picture
        pic_url = escape(pic.url) if pic and pic.name else None
    except Exception:
        pic_url = None

    base_style = (
        f'width:{size}px;height:{size}px;border-radius:50%;'
        f'display:flex;align-items:center;justify-content:center;'
        f'overflow:hidden;flex-shrink:0;position:relative;'
        f'font-weight:700;font-size:{font_size}px;color:white;'
        f'background:#4b5563;user-select:none;'
    )
    if extra_style:
        base_style += extra_style

    badge_html = ''
    if badge:
        badge_html = (
            f'<div style="position:absolute;bottom:2px;right:2px;'
            f'width:{max(10,size//5)}px;height:{max(10,size//5)}px;'
            f'background:#3b82f6;border-radius:50%;'
            f'border:3px solid {badge_border};"></div>'
        )

    if pic_url:
        inner = (
            f'<img src="{pic_url}" alt="{username}" '
            f'style="width:100%;height:100%;object-fit:cover;" '
            f'onerror="this.style.display=\'none\';'
            f'this.parentElement.querySelector(\'.avatar-initial\').style.display=\'flex\';">'
            f'<span class="avatar-initial" '
            f'style="display:none;width:100%;height:100%;align-items:center;'
            f'justify-content:center;">{initial}</span>'
        )
    else:
        inner = f'<span class="avatar-initial">{initial}</span>'

    return format_html(
        '<div style="{}">{}{}</div>',
        base_style,
        format_html(inner),
        format_html(badge_html),
    )
