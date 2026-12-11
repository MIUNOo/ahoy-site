"""Regenerate index.md and zh-CN.md from the main repository's PRIVACY files.

Usage: python3 build.py /path/to/ahoy
"""
import re
import sys

src = sys.argv[1].rstrip("/") + "/"
base = "https://github.com/MIUNOo/ahoy/blob/master/"


def conv(name, out, permalink, lang, title, other_from, other_to, anchors):
    s = open(src + name, encoding="utf-8").read()
    s = s.replace("](" + other_from + ")", "](" + other_to + ")")
    for f in ("relay/README.md", "SECURITY.md"):
        s = s.replace("](" + f + ")", "](" + base + f + ")")
    # kramdown builds heading ids from ASCII only, so Chinese headings that are
    # link targets get explicit ids.
    for heading, anchor in anchors.items():
        assert "(#" + heading + ")" in s, heading
        s = s.replace("(#" + heading + ")", "(#" + anchor + ")")
        pattern = r"(?m)^## " + re.escape(heading) + "$"
        assert len(re.findall(pattern, s)) == 1, heading
        s = re.sub(pattern, "## " + heading + " {#" + anchor + "}", s)
    assert "TODO" not in s and "](PRIVACY" not in s
    front = f'---\nlayout: default\nlang: {lang}\ntitle: "{title}"\npermalink: {permalink}\n---\n\n'
    open(out, "w", encoding="utf-8").write(front + s)


conv("PRIVACY.md", "index.md", "/", "en", "Ahoy! privacy policy", "PRIVACY.zh-CN.md", "zh-CN/", {})
conv("PRIVACY.zh-CN.md", "zh-CN.md", "/zh-CN/", "zh-Hans", "Ahoy! 隐私政策", "PRIVACY.md", "../",
     {"推送中继": "push-relay", "会收到数据的其他方": "other-parties"})
