# viet-human-writing

Make AI write Vietnamese that reads like a Vietnamese person wrote it.

An [Agent Skill](https://agentskills.io) plus copy-paste prompts for ChatGPT and Gemini. It stops the patterns Vietnamese readers spot as "văn AI": stock openers ("Trong thời đại số ngày nay"), empty closers ("Hy vọng bài viết hữu ích"), "không chỉ... mà còn", "đóng vai trò quan trọng", translated-from-English grammar, "bạn" for every reader, em dashes, bold and emoji bullets. It also picks the right register and pronouns (xưng hô) for the reader: casual chat, social post, work email or formal notice.

Written in Vietnamese. Inspired by [blader/humanizer](https://github.com/blader/humanizer) and Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). MIT licensed. Not a tool for beating AI detectors.

## Tiếng Việt

Skill giúp AI viết tiếng Việt cho ra giọng người: bỏ câu sáo, bỏ văn dịch, xưng hô đúng vai, dấu câu và định dạng kiểu người Việt. Có:

- `SKILL.md`: quy trình, bảng chọn mức giọng, 14 luật, danh sách tự kiểm.
- `references/phrases.md`: 99 cụm và kiểu câu lộ giọng AI, kèm lý do và câu thay (sinh từ `data/phrases.yaml`).
- `references/rewrite-rules.md`, `xung-ho.md`, `format.md`: luật viết lại kèm ví dụ trước → sau, xưng hô và tiểu từ, dấu câu.
- `references/ports.md`: bản dưới 1.500 ký tự cho ChatGPT, Gemini, system prompt.
- `examples.md`: 6 cặp thử có và không có skill.
- `scripts/scan.py`: quét một file, liệt kê cụm bị bắt.

## Cài đặt

Claude Code:

```bash
git clone https://github.com/deetrg/viet-human-writing ~/.claude/skills/viet-human-writing
```

Mở cuộc trò chuyện mới, gõ `/viet-human-writing` hoặc nhờ "viết email xin sếp lùi hạn, bớt giọng AI".

Claude.ai (web, app): tải `viet-human-writing.zip` ở mục Releases, vào Settings > Capabilities > Skills > Upload skill. Gói Free chưa có Skills thì dán `references/ports.md` (bản system prompt) vào Project instructions.

Codex, Cursor, Gemini CLI và agent khác đọc được SKILL.md: chép cả thư mục vào thư mục skill của agent đó (ví dụ `~/.codex/skills/`, `~/.gemini/skills/`), hoặc dùng `npx skills add deetrg/viet-human-writing`.

ChatGPT: Cài đặt > Cá nhân hóa > Hướng dẫn tùy chỉnh, dán bản ChatGPT trong `references/ports.md` (1.445 ký tự). Hoặc tạo GPT riêng, dán vào Instructions và tải `references/phrases.md` lên Knowledge.

Gemini: Gems > Tạo Gem, dán bản Gemini trong `references/ports.md`, tải `references/phrases.md` lên mục Kiến thức.

## Ví dụ

Email xin lùi hạn, trước:

> Tôi hy vọng email này đến với anh trong tâm trạng tốt. Tôi viết email này nhằm thông báo rằng báo cáo phân tích thị trường quý 4 sẽ được hoàn thành chậm hơn so với kế hoạch ban đầu... Nếu anh có bất kỳ câu hỏi nào, xin đừng ngần ngại liên hệ với tôi.

Sau:

> Báo cáo thị trường quý 4 em xin phép lùi sang thứ Sáu 19/12 ạ. Đối tác gửi dữ liệu khảo sát trễ, mà phần phân tích chính dựa vào số này, nên em cần thêm mấy ngày để rà và tổng hợp lại cho đúng. Em xin lỗi anh vì trễ hẹn ạ.
>
> Anh xem giúp em mốc 19/12 có ổn không ạ.
>
> Em cảm ơn anh ạ.
> Lan

Tin nhắn rủ bạn, trước:

> Chào bạn! 😊 Cuối tuần này bạn có rảnh không? Mình đang nghĩ đến việc tổ chức một buổi đi ăn cùng nhau... Dưới đây là một số lựa chọn mình nghĩ là phù hợp: 1. **Lẩu Thái** – ...

Sau:

> ê cuối tuần rảnh ko
> đi ăn đi, tuần này mệt quá
> lẩu thái hay nướng hàn, hay ăn chay cũng đc

Thêm 4 cặp ở `examples.md`. Chấm mù độc lập: bản có skill thắng 6/6 (`tests/blind/judge-opus.md`).

## Quét một file

```bash
python3 scripts/scan.py bai-viet.txt
```

Chỉ dùng thư viện chuẩn Python. Điểm là số dấu hiệu bề mặt, không phải xác suất AI viết. Văn người viết cũng có thể dính vài chỗ; đừng dùng để kết luận ai đó dùng AI.

## Đóng góp

Thấy một câu AI tiếng Việt chưa có trong danh sách, hay skill sửa hỏng một câu vốn tự nhiên: xem [CONTRIBUTING.md](CONTRIBUTING.md). Danh sách nằm ở `data/phrases.yaml`, mỗi mục một khối nhỏ, sửa ngay trên GitHub được.

## Skill tiếng Việt khác

Cùng hướng, đáng xem: [anhnx000/viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) (có benchmark, máy quét chấm điểm), [longhang2004/vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer), [cuongducle/viet-humanize](https://github.com/cuongducle/viet-humanize). Nguồn và ghi công: `references/sources.md`.

## License

MIT. See [LICENSE](LICENSE).
