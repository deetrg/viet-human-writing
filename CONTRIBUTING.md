# Đóng góp

Cảm ơn bạn muốn góp. Skill sống nhờ những câu người Việt thật thấy "đọc là biết AI".

## Đề xuất một cụm mới

Cách nhanh: mở issue "Cụm mới" và điền form. Cách tự sửa: thêm một khối vào `data/phrases.yaml`, chạy `python3 scripts/build.py` rồi `python3 scripts/lint.py`, mở pull request.

Mỗi cụm cần:

1. Cụm từ hoặc kiểu câu (`phrase`). Dùng `...` cho chỗ trống: "không chỉ ... mà còn ...".
2. Vì sao nghe như AI (`why`): dịch từ cụm tiếng Anh nào, hay xuất hiện ở đâu, vì sao người Việt không nói vậy.
3. Câu thay tự nhiên (`replace`): ít nhất một cách viết lại.
4. Mức giọng bị lạc (`register`): `all`, `casual` (chat), `social` (bài đăng), `business` (email, công việc), `formal` (công văn).
5. Mức nghiêm trọng (`severity`): `high` gặp một lần là sửa; `medium` sửa khi có thêm dấu hiệu; `low` chỉ khi dày đặc.
6. Nguồn hoặc ví dụ (`source`): mã nguồn trong `references/sources.md`. Nguồn mới thì thêm một dòng vào đó (link bài báo, bài đăng công khai, ảnh chụp đã che tên). Quan sát cá nhân thì dùng `obs` và dán ví dụ vào mô tả PR.
7. Tùy chọn `match`: regex để `scripts/scan.py` bắt. Thử với vài câu người viết bình thường để chắc nó không bắt nhầm.

Ví dụ:

```yaml
- id: hy-vong-email
  phrase: "Tôi hy vọng email này đến với anh/chị trong tâm trạng tốt"
  match: "hy vọng (email|thư) này đến"
  category: mo-bai
  severity: high
  register: all
  why: "Dịch nguyên \"I hope this email finds you well\"; người Việt không mở thư như vậy."
  replace: "Bỏ. \"Chào anh Tuấn,\" rồi vào việc."
  source: obs
```

## Báo bắt nhầm

Skill sửa hỏng một câu vốn tự nhiên, hay máy quét bắt một câu người viết bình thường: mở issue "Bắt nhầm", dán câu gốc, bản skill sửa, và vì sao câu gốc ổn. Bắt nhầm quan trọng không kém bắt thiếu.

## Đề xuất mức giọng mới

Ví dụ: văn Zalo nhóm phụ huynh, livestream bán hàng, văn tuyển dụng, caption TikTok. Mở issue "Mức giọng mới" với 3 đoạn người thật viết (che tên) và 3 đoạn AI viết cùng đề.

## Quy ước

- Viết tiếng Việt có dấu, câu ngắn, không gạch ngang dài, không in đậm. Skill dạy gì thì repo viết đúng như vậy.
- Không đưa tin nhắn riêng, tên người thật, số điện thoại. Ví dụ tự soạn hoặc lấy từ nguồn công khai và che tên.
- Không thêm mẹo qua mặt máy dò AI, không mẹo cố tình viết sai.
- `references/phrases.md` sinh tự động; đừng sửa tay.
- CI chạy `scripts/lint.py`: YAML đúng định dạng, đủ trường, không trùng id hay cụm, regex chạy được, nguồn đã khai báo, `phrases.md` đã build lại.
