"""Đọc data/phrases.yaml (dạng YAML rút gọn) bằng thư viện chuẩn Python.

Chỉ hỗ trợ đúng định dạng mô tả ở đầu file phrases.yaml: một danh sách,
mỗi mục là các cặp `key: "chuỗi"` hoặc `key: giá-trị-không-ngoặc`.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "phrases.yaml")

KEYS = ["id", "phrase", "match", "category", "severity", "register", "why", "replace", "source"]
REQUIRED = ["id", "phrase", "category", "severity", "register", "why", "replace", "source"]
CATEGORIES = {
    "mo-bai": "Mở bài",
    "ket-bai": "Kết bài",
    "thoi-phong": "Thổi phồng, từ rỗng",
    "tu-noi": "Từ nối dày đặc",
    "rao-don": "Rào đón, né trả lời",
    "van-dich": "Văn dịch từ tiếng Anh",
    "cau-truc": "Kiểu câu",
    "dinh-dang": "Định dạng, dấu câu",
    "xung-ho": "Xưng hô, tiểu từ",
    "marketing": "Văn bán hàng",
}
SEVERITIES = ["high", "medium", "low"]
REGISTERS = ["all", "casual", "social", "business", "formal"]


class ParseError(Exception):
    pass


def _value(raw, lineno):
    raw = raw.strip()
    if raw.startswith('"'):
        if not raw.endswith('"') or len(raw) < 2:
            raise ParseError(f"dòng {lineno}: thiếu dấu \" đóng")
        try:
            return json.loads(raw)
        except json.JSONDecodeError as e:
            raise ParseError(f"dòng {lineno}: chuỗi lỗi ({e})")
    if raw == "":
        raise ParseError(f"dòng {lineno}: giá trị trống")
    return raw


def load(path=DATA):
    items, cur = [], None
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            s = line.rstrip("\n")
            if not s.strip() or s.lstrip().startswith("#"):
                continue
            m = re.match(r"^- id: (.*)$", s)
            if m:
                cur = {"id": _value(m.group(1), n), "_line": n}
                items.append(cur)
                continue
            m = re.match(r"^  ([a-z]+): (.*)$", s)
            if not m or cur is None:
                raise ParseError(f"dòng {n}: sai định dạng: {s[:60]}")
            key = m.group(1)
            if key not in KEYS:
                raise ParseError(f"dòng {n}: khóa lạ '{key}'")
            if key in cur:
                raise ParseError(f"dòng {n}: khóa '{key}' lặp trong mục {cur['id']}")
            cur[key] = _value(m.group(2), n)
    return items


def render_markdown(items):
    out = [
        "# Danh sách cụm từ nghe như AI",
        "",
        "File này sinh tự động từ `data/phrases.yaml` bằng `python3 scripts/build.py`. Đừng sửa tay; sửa file YAML rồi chạy lại.",
        "",
        "Mức: cao = gặp một lần là sửa; vừa = sửa khi có thêm dấu hiệu khác; thấp = chỉ sửa khi dày đặc. "
        "Giọng: mức giọng mà cụm này lạc tông (tất cả, thân mật, mạng xã hội, công việc, trang trọng).",
        "",
    ]
    sev = {"high": "cao", "medium": "vừa", "low": "thấp"}
    reg = {"all": "tất cả", "casual": "thân mật", "social": "mạng xã hội", "business": "công việc", "formal": "trang trọng"}
    for cat, title in CATEGORIES.items():
        rows = [i for i in items if i["category"] == cat]
        if not rows:
            continue
        out += [f"## {title}", "", "| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |", "|---|---|---|---|---|"]
        for i in rows:
            cells = [i["phrase"], i["why"], i["replace"], sev[i["severity"]], reg[i["register"]]]
            cells = [c.replace("|", "\\|") for c in cells]
            out.append("| " + " | ".join(cells) + " |")
        out.append("")
    out.append(f"Tổng: {len(items)} mục.")
    return "\n".join(out) + "\n"
