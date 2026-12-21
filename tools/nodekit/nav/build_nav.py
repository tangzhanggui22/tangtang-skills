#!/usr/bin/env python3
"""nav.json -> 静态导航页 index.html（原创小脚本）。"""
import html, json
from pathlib import Path

HERE = Path(__file__).parent
data = json.loads((HERE / "nav.json").read_text(encoding="utf-8"))
parts = ["<!doctype html><html lang=\"zh\"><head><meta charset=\"utf-8\">",
         "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">",
         f"<title>{html.escape(data['title'])}</title>",
         "<style>body{font-family:system-ui,sans-serif;max-width:860px;margin:24px auto;padding:0 16px;line-height:1.6}"
         ".warn{background:#fff3cd;border:1px solid #e6c200;padding:10px;border-radius:8px}"
         ".verdict{color:#555}</style></head><body>",
         f"<h1>{html.escape(data['title'])}</h1>",
         f"<p class=\"warn\">{html.escape(data['warning'])}</p>"]
for cat in data["categories"]:
    parts.append(f"<h2>{html.escape(cat['name'])}</h2><ul>")
    for it in cat["items"]:
        parts.append(
            f"<li><a href=\"{html.escape(it['url'], quote=True)}\">{html.escape(it['name'])}</a>"
            f" — {html.escape(it['note'])}<br><span class=\"verdict\">结论：{html.escape(it['verdict'])}</span></li>")
    parts.append("</ul>")
parts.append("</body></html>")
(HERE / "index.html").write_text("\n".join(parts), encoding="utf-8")
print("wrote nav/index.html")
