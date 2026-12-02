"""Kiểm tra data/phrases.yaml: đúng định dạng, đủ khóa, giá trị hợp lệ,
không trùng id hay cụm, regex chạy được, nguồn có trong sources.md,
và references/phrases.md đã được build lại. Thoát mã 1 nếu có lỗi."""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phrases_lib import CATEGORIES, REGISTERS, REQUIRED, ROOT, SEVERITIES, ParseError, load, render_markdown  # noqa: E402

errors = []
try:
    items = load()
except ParseError as e:
    print("LỖI:", e)
    sys.exit(1)

sources_md = open(os.path.join(ROOT, "references", "sources.md"), encoding="utf-8").read()
known_sources = set(re.findall(r"`([a-z0-9-]+)`", sources_md))

seen_id, seen_phrase = {}, {}
for i in items:
    where = f"{i.get('id')} (dòng {i['_line']})"
    for k in REQUIRED:
        if k not in i:
            errors.append(f"{where}: thiếu '{k}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", i["id"]):
        errors.append(f"{where}: id chỉ dùng chữ thường không dấu, số, gạch nối")
    if i["id"] in seen_id:
        errors.append(f"{where}: trùng id với dòng {seen_id[i['id']]}")
    seen_id[i["id"]] = i["_line"]
    key = unicodedata.normalize("NFC", i.get("phrase", "")).lower().strip()
    if key in seen_phrase:
        errors.append(f"{where}: trùng cụm với dòng {seen_phrase[key]}")
    seen_phrase[key] = i["_line"]
    if i.get("category") not in CATEGORIES:
        errors.append(f"{where}: category '{i.get('category')}' không hợp lệ")
    if i.get("severity") not in SEVERITIES:
        errors.append(f"{where}: severity '{i.get('severity')}' không hợp lệ")
    if i.get("register") not in REGISTERS:
        errors.append(f"{where}: register '{i.get('register')}' không hợp lệ")
    if "match" in i:
        try:
            re.compile(i["match"], re.IGNORECASE)
        except re.error as e:
            errors.append(f"{where}: regex lỗi: {e}")
    for s in [x.strip() for x in i.get("source", "").split(",") if x.strip()]:
        if s not in known_sources:
            errors.append(f"{where}: nguồn '{s}' chưa khai báo trong references/sources.md")

built = os.path.join(ROOT, "references", "phrases.md")
if not errors:
    current = open(built, encoding="utf-8").read() if os.path.exists(built) else ""
    if current != render_markdown(items):
        errors.append("references/phrases.md chưa khớp data/phrases.yaml: chạy python3 scripts/build.py")

if errors:
    print("\n".join("LỖI: " + e for e in errors))
    sys.exit(1)
print(f"OK: {len(items)} mục, {len(CATEGORIES)} nhóm, không trùng, phrases.md đã đồng bộ")
