from html import unescape

import mistune
from django import template
from django.utils.html import strip_tags
from django.utils.safestring import mark_safe

register = template.Library()
render_markdown = mistune.create_markdown(
    escape=True,
    hard_wrap=True,
    plugins=["mark"],
)


@register.filter
def post_markdown(text):
    return mark_safe(render_markdown(text))


@register.filter
def post_plain_text(text):
    return unescape(strip_tags(render_markdown(text)))