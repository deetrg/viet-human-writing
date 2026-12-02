"""Sinh references/phrases.md từ data/phrases.yaml."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phrases_lib import ROOT, load, render_markdown  # noqa: E402

items = load()
target = os.path.join(ROOT, "references", "phrases.md")
with open(target, "w", encoding="utf-8") as f:
    f.write(render_markdown(items))
print(f"Đã ghi {target} ({len(items)} mục)")
