# Nguồn và ghi công

Mã trong ngoặc là giá trị dùng ở trường `source` của `data/phrases.yaml`.

## Skill và tài liệu tiếng Anh (học cách làm, không chép nội dung)

- `humanizer`: blader/humanizer, https://github.com/blader/humanizer (MIT, Copyright (c) 2025 Siqi Chen). Cách chia nhóm dấu hiệu (dựng đối lập, câu chốt, bộ ba, thổi phồng, định dạng, lời chatbot còn sót), quy trình đánh dấu, viết lại, soát dữ kiện và mục "khi nào để yên" được học từ skill này rồi viết lại cho tiếng Việt.
- `wiki`: Wikipedia, "Signs of AI writing" (WikiProject AI Cleanup), https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing (CC BY-SA 4.0). Chỉ tham khảo ý, không dịch lại văn bản.
- `stop-slop`: hardikpandya/stop-slop, https://github.com/hardikpandya/stop-slop (MIT). Ý tưởng danh sách cụm cấm ngắn để dán vào ngữ cảnh.
- `avoid-ai-writing`: conorbronsdon/avoid-ai-writing, https://github.com/conorbronsdon/avoid-ai-writing (MIT). Ý tưởng chia mức nghiêm trọng (gặp một lần thì sửa, chỉ sửa khi dày đặc) và chế độ "chỉ soi".
- Định dạng Agent Skills: https://agentskills.io và https://github.com/anthropics/skills (thư mục có SKILL.md, frontmatter name/description, references/ đọc khi cần).

## Nguồn tiếng Việt về dấu hiệu văn AI

- `tanphat`: Tấn Phát Digital, "Check AI tiếng Việt", https://tanphatdigital.com/vi/tools/kiem-tra-van-ban-ai (danh sách cụm mở bài, đánh giá chung chung, kết bài, rào đón; thử trên 840 câu VnExpress, Tuổi Trẻ: 1,1% câu dính một cụm).
- `kttl`: Kiểm Tra Tài Liệu (Metis JSC), "Cách nhận biết văn bản do AI viết: 12 dấu hiệu và giới hạn", https://kiemtratailieu.vn/blog/cach-nhan-biet-van-ban-do-ai-viet-12-dau-hieu-va-gioi-han/ (11/2026).
- `brandsvn`: Brands Vietnam Help Desk, "Dấu hiệu nhận biết nội dung được viết bởi AI", https://help.brandsvietnam.com/vi/article/dau-hieu-nhan-biet-noi-dung-duoc-viet-boi-ai-3zy07d (2025).
- `ai-hay`: AI Hay, "Wikipedia dấu hiệu nhận biết văn bản do AI viết", https://ai-hay.vn/wikipedia-dau-hieu-nhan-biet-van-ban-do-ai-viet-pN1UmIbSv9C (2026).
- `vnexpress`: VnExpress, "ChatGPT khắc phục dấu gạch ngang dài", https://vnexpress.net/chatgpt-khac-phuc-dau-gach-ngang-dai-4964281.html (15/11/2025).
- `vodinhtri`: bài Facebook của TS. Võ Đình Trí về việc AI dùng dấu gạch ngang dài, https://www.facebook.com/TS.VoDinhTri/posts/4204157049720261.
- `x-bedao68`: bài X công khai than "đọc câu đầu là biết câu cuối kiểu gì cũng hỏi 'mọi người thấy sao'", https://x.com/i/status/2124086821554684168.
- `viet-nhu-nguoi`: anhnx000/viet-nhu-nguoi, https://github.com/anhnx000/viet-nhu-nguoi (MIT). Skill tiếng Việt cùng mục đích, có benchmark và máy quét; dùng để đối chiếu nhóm dấu hiệu (bị động kiểu dịch, danh hóa, động từ rỗng, xưng hô). Không chép câu chữ hay ví dụ.
- `obs`: quan sát của người đóng góp khi đọc và sửa văn tiếng Việt do ChatGPT, Gemini, Claude viết (2025-2026). Mục mang mã này chưa có nguồn công bố; ai có bài, bài báo, ảnh chụp minh họa thì gửi PR bổ sung.

## Skill tiếng Việt khác cùng hướng

Nếu cần máy quét có điểm số hoặc benchmark, xem thêm: anhnx000/viet-nhu-nguoi, longhang2004/vietnamese-humanizer, cuongducle/viet-humanize (đều MIT). Skill này khác ở chỗ: bảng chọn mức giọng, hướng dẫn xưng hô, danh sách cụm dạng dữ liệu để cộng đồng đóng góp, và bản rút gọn dưới 1.500 ký tự để dán vào ChatGPT, Gemini.

## Giới hạn

Người đọc không phân biệt được văn AI và văn người tốt hơn đoán mò nhiều (Clark và cộng sự, 2021, ACL; người đọc chưa huấn luyện đoán đúng văn GPT-3 khoảng 50%). Các dấu hiệu ở đây là thói quen viết sáo, người cũng mắc. Đừng dùng danh sách để kết luận ai đó dùng AI.
