"""Quét một file văn bản tiếng Việt, liệt kê cụm trong danh sách bị bắt.

    python3 scripts/scan.py bai.txt
    cat bai.txt | python3 scripts/scan.py -

Điểm chỉ là số dấu hiệu bề mặt có trọng số (cao 3, vừa 2, thấp 1),
không phải xác suất AI viết. Văn người viết cũng có thể dính vài chỗ."""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phrases_lib import load  # noqa: E402

WEIGHT = {"high": 3, "medium": 2, "low": 1}


def scan(text):
    text = unicodedata.normalize("NFC", text)
    hits = []
    for i in load():
        if "match" not in i:
            continue
        found = [m.group(0) for m in re.finditer(i["match"], text, re.IGNORECASE | re.MULTILINE)]
        if found:
            hits.append((i, found))
    return hits


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    src = sys.stdin.read() if sys.argv[1] == "-" else open(sys.argv[1], encoding="utf-8").read()
    hits = scan(src)
    score = sum(WEIGHT[i["severity"]] * len(f) for i, f in hits)
    words = len(src.split())
    for i, f in hits:
        print(f"[{i['severity']}] {i['id']}: {len(f)} lần, ví dụ \"{f[0].strip()}\" -> {i['replace']}")
    print(f"Tổng: {sum(len(f) for _, f in hits)} chỗ, điểm {score}, {words} chữ")


if __name__ == "__main__":
    main()
