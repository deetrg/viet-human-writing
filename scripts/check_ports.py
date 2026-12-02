"""Kiểm tra mỗi khối ```text trong references/ports.md dưới 1.500 ký tự."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md = open(os.path.join(ROOT, "references", "ports.md"), encoding="utf-8").read()
blocks = re.findall(r"```text\n(.*?)\n```", md, re.S)
bad = [len(b) for b in blocks if len(b) > 1500]
print("Độ dài:", [len(b) for b in blocks])
if not blocks or bad:
    print("LỖI: có bản vượt 1.500 ký tự hoặc không tìm thấy bản nào")
    sys.exit(1)
