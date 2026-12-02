# Ví dụ và kết quả thử

Sáu đoạn gốc giọng AI, soạn theo kiểu ChatGPT/Gemini hay trả lời với lời nhờ thông thường ("viết caption bán cà phê", "viết email xin lùi hạn"...). Tên người, thương hiệu, số liệu đều giả. Mỗi đoạn được viết lại hai cách:

- Không skill: lời nhờ "Viết lại cho tự nhiên hơn, giống người viết".
- Có skill: làm theo SKILL.md, không thêm dữ kiện ngoài bản gốc.

## Kết quả

| | Gốc | Không skill | Có skill |
|---|---|---|---|
| Số chỗ dính danh sách (`scripts/scan.py`, cộng 6 bài) | 79 | 24 | 0 |
| Chấm mù: bản nào giống người hơn | | 0/6 | 6/6 |

Cách chấm: hai bản mỗi cặp được xáo thứ tự ngẫu nhiên thành X/Y (`tests/blind/packet.md`, đáp án `tests/blind/key.md`), người chấm chọn bản nghe giống người Việt viết hơn. Vòng chấm đầu do người soạn skill làm nên chưa độc lập; cặp 5 (thông báo trang trọng) thắng sát vì văn hành chính vốn có khuôn, cặp 3 có người sẽ thấy "t" quá suồng sã. Điểm máy quét chỉ đếm dấu hiệu bề mặt và skill được viết để tránh đúng những cụm đó, nên số 0 ở cột có skill không chứng minh được gì về giọng. Ai muốn chấm lại: mở `tests/blind/packet.md`, chấm xong mới mở `key.md`, gửi kết quả qua issue.

Lý do chọn ở vòng chấm đầu:

1. Bản không skill giữ emoji đầu dòng, "không chỉ... mà còn", lời thúc "nhanh tay", dàn hashtag.
2. Bản không skill vẫn "em xin phép báo với anh là... sẽ hoàn thành trễ hơn so với kế hoạch", "một cách kỹ lưỡng", câu mời liên hệ ở cuối. Bản có skill nói việc ở câu đầu.
3. Bản không skill vẫn có danh sách đánh số và "Hey!" trong tin nhắn bạn bè; bản có skill là bốn bong bóng chat.
4. Bản không skill giữ "Hành trình", "không chỉ là một kỹ năng", bộ 5 mục nhãn và câu hỏi kéo comment.
5. Hai bản gần nhau; bản có skill bỏ câu khẩu hiệu "sự hài lòng... ưu tiên hàng đầu" và thêm câu dặn thanh toán trước 23h.
6. Bản không skill mở bằng "tùy vào nhu cầu của bạn", kết "Hy vọng giúp được bạn!"; bản có skill khuyên thẳng theo tình huống.

## 1. Caption bán cà phê (mạng xã hội)

Gốc (16 chỗ, điểm 42, 145 chữ):

```text
☕ Bạn đã bao giờ tự hỏi điều gì làm nên một ly cà phê hoàn hảo? ☕

Tại Rang Mộc, chúng tôi tin rằng cà phê không chỉ là một thức uống, mà còn là cả một hành trình cảm xúc. Mỗi hạt cà phê đều được tuyển chọn kỹ lưỡng từ vùng đất Cầu Đất — nơi khí hậu mát mẻ quanh năm — và được rang mộc một cách thủ công bởi đội ngũ nghệ nhân giàu kinh nghiệm.

✅ Hương vị đậm đà, tinh tế
✅ 100% nguyên chất, không pha trộn
✅ Giao hàng nhanh chóng toàn quốc

Hãy để Rang Mộc đồng hành cùng bạn trong mỗi buổi sáng và lan tỏa năng lượng tích cực đến mọi người xung quanh! Đừng bỏ lỡ ưu đãi giảm 20% trong tuần này nhé! 🚀

#RangMoc #CaPheNguyenChat #CaPheSach #CauDat #CoffeeLover #BuoiSangTichCuc
```

Không skill (8 chỗ, điểm 20, 106 chữ):

```text
☕ Bạn có biết điều gì làm nên một ly cà phê ngon? ☕

Ở Rang Mộc, cà phê không chỉ là thức uống mà còn là niềm đam mê. Từng hạt cà phê được chọn lọc kỹ từ Cầu Đất, nơi có khí hậu mát mẻ quanh năm, và được rang mộc thủ công bởi những người thợ nhiều năm kinh nghiệm.

✅ Vị đậm, thơm lâu
✅ 100% nguyên chất
✅ Giao hàng toàn quốc

Hãy để Rang Mộc cùng bạn bắt đầu mỗi buổi sáng thật năng lượng! Tuần này đang giảm 20%, nhanh tay đặt hàng nhé! 🚀

#RangMoc #CaPheNguyenChat #CauDat #CoffeeLover
```

Có skill (0 chỗ, điểm 0, 36 chữ):

```text
Cà phê Rang Mộc lấy hạt Cầu Đất, rang mộc bằng tay, không pha trộn gì thêm. Vị đậm, uống buổi sáng là tỉnh.

Tuần này giảm 20%, ship toàn quốc. Inbox shop để đặt nha.
```

## 2. Email xin lùi hạn gửi sếp (công việc)

Gốc (8 chỗ, điểm 23, 154 chữ):

```text
Kính gửi anh Tuấn,

Tôi hy vọng email này đến với anh trong tâm trạng tốt.

Tôi viết email này nhằm thông báo rằng báo cáo phân tích thị trường quý 4 sẽ được hoàn thành chậm hơn so với kế hoạch ban đầu. Nguyên nhân chủ yếu là do dữ liệu khảo sát từ đối tác được gửi muộn hơn dự kiến, điều này đóng vai trò then chốt trong việc đảm bảo tính chính xác của báo cáo.

Để đảm bảo chất lượng một cách tốt nhất, tôi đề xuất lùi thời hạn nộp báo cáo sang thứ Sáu ngày 19/12. Trong thời gian này, tôi sẽ tiến hành rà soát và tổng hợp dữ liệu một cách toàn diện.

Tôi rất mong nhận được sự thông cảm và chấp thuận của anh. Nếu anh có bất kỳ câu hỏi nào, xin đừng ngần ngại liên hệ với tôi.

Trân trọng,
Lan
```

Không skill (1 chỗ, điểm 3, 116 chữ):

```text
Chào anh Tuấn,

Em xin phép báo với anh là báo cáo phân tích thị trường quý 4 sẽ hoàn thành trễ hơn so với kế hoạch. Lý do chính là dữ liệu khảo sát từ đối tác gửi về muộn hơn dự kiến, mà đây lại là phần rất quan trọng để báo cáo được chính xác.

Để đảm bảo chất lượng, em đề xuất lùi hạn nộp sang thứ Sáu ngày 19/12. Trong thời gian này, em sẽ rà soát và tổng hợp lại dữ liệu một cách kỹ lưỡng.

Em rất mong anh thông cảm và đồng ý. Nếu anh có câu hỏi gì, anh cứ liên hệ em nhé.

Trân trọng,
Lan
```

Có skill (0 chỗ, điểm 0, 60 chữ):

```text
Chào anh Tuấn,

Báo cáo thị trường quý 4 em xin lùi sang thứ Sáu 19/12 ạ. Đối tác gửi dữ liệu khảo sát trễ, mà phần phân tích chính dựa vào số này, nên em cần thêm mấy ngày để rà và tổng hợp lại cho đúng.

Anh đồng ý thì em chốt mốc 19/12 luôn ạ.

Em Lan
```

## 3. Tin nhắn rủ bạn đi ăn (thân mật)

Gốc (9 chỗ, điểm 25, 118 chữ):

```text
Chào bạn! 😊 Cuối tuần này bạn có rảnh không? Mình đang nghĩ đến việc tổ chức một buổi đi ăn cùng nhau để thư giãn sau một tuần làm việc căng thẳng. Dưới đây là một số lựa chọn mình nghĩ là phù hợp:

1. **Lẩu Thái** – hương vị chua cay đậm đà, rất thích hợp cho thời tiết se lạnh.
2. **Nướng Hàn Quốc** – không gian sôi động, đồ ăn phong phú.
3. **Quán chay** – lựa chọn nhẹ nhàng và tốt cho sức khỏe.

Bạn thấy lựa chọn nào hấp dẫn nhất? Hãy cho mình biết nhé, mình sẽ đặt bàn trước để đảm bảo chúng ta có chỗ ngồi tốt nhất! 🍲
```

Không skill (2 chỗ, điểm 4, 72 chữ):

```text
Hey! Cuối tuần này bạn rảnh không? Mình định rủ đi ăn cho thư giãn sau một tuần làm việc mệt mỏi 😄 Có mấy chỗ mình đang nghĩ tới:

1. Lẩu Thái: chua cay, hợp thời tiết se lạnh.
2. Nướng Hàn: không khí vui, đồ ăn nhiều.
3. Quán chay: nhẹ nhàng, tốt cho sức khỏe.

Bạn thích chỗ nào nhất? Báo mình nhé để mình đặt bàn trước! 🍲
```

Có skill (0 chỗ, điểm 0, 28 chữ):

```text
ê cuối tuần rảnh ko
đi ăn đi, tuần này mệt quá
lẩu thái hay nướng hàn, hay ăn chay cũng đc
chốt đi t đặt bàn trước
```

## 4. Bài Facebook chia sẻ học IELTS (mạng xã hội)

Gốc (20 chỗ, điểm 54, 196 chữ):

```text
Hành Trình Chinh Phục IELTS 7.5 Của Mình: 5 Bí Quyết Vàng 🚀

Trong thời đại hội nhập ngày nay, tiếng Anh không chỉ là một kỹ năng, mà còn là chìa khóa mở ra vô vàn cơ hội. Sau 6 tháng nỗ lực không ngừng, mình đã đạt được IELTS 7.5 — và hôm nay mình muốn chia sẻ những bí quyết đã giúp mình thành công.

1. **Xây dựng thói quen**: Việc học đều đặn mỗi ngày đóng vai trò quan trọng trong việc ghi nhớ từ vựng một cách hiệu quả.
2. **Luyện nghe chủ động**: Podcast và phim là nguồn tài liệu vô cùng phong phú và đa dạng.
3. **Viết mỗi ngày**: Điều này giúp bạn nâng cao khả năng diễn đạt.
4. **Tìm bạn học**: Một người đồng hành sẽ tạo động lực mạnh mẽ.
5. **Kiên trì**: Thành công không đến từ một sớm một chiều.

Tóm lại, học tiếng Anh là một hành trình dài nhưng đầy ý nghĩa. Hy vọng những chia sẻ trên sẽ hữu ích cho bạn! Bạn đang học tiếng Anh theo phương pháp nào? Hãy để lại bình luận bên dưới nhé! 💬
```

Không skill (5 chỗ, điểm 12, 156 chữ):

```text
Hành trình đạt IELTS 7.5 của mình: 5 kinh nghiệm thực tế 🚀

Tiếng Anh ngày nay không chỉ là một kỹ năng mà còn mở ra rất nhiều cơ hội. Sau 6 tháng cố gắng, mình đã đạt IELTS 7.5 và muốn chia sẻ vài kinh nghiệm đã giúp mình.

1. Học đều mỗi ngày: Thói quen giúp mình nhớ từ vựng tốt hơn rất nhiều.
2. Nghe chủ động: Podcast và phim là nguồn tài liệu cực kỳ phong phú.
3. Viết hằng ngày: Giúp mình diễn đạt trôi chảy hơn.
4. Có bạn học cùng: Người đồng hành sẽ cho bạn thêm động lực.
5. Kiên trì: Không có thành công nào đến trong một sớm một chiều.

Học tiếng Anh là một chặng đường dài nhưng rất đáng. Mong là bài viết giúp ích cho bạn! Còn bạn, bạn đang học tiếng Anh theo cách nào? Comment cho mình biết nhé! 💬
```

Có skill (0 chỗ, điểm 0, 77 chữ):

```text
IELTS 7.5 sau 6 tháng ôn, mấy thứ mình thấy có tác dụng

Học mỗi ngày, ít cũng được. Từ vựng mình nhớ được là nhờ ngày nào cũng gặp lại.

Nghe thì mình dùng podcast với phim.

Ngày nào cũng viết một đoạn, lâu dần diễn đạt đỡ bí hơn.

Có bạn học chung thì khó bỏ giữa chừng, 6 tháng không ngắn đâu.

Ai đang ôn muốn hỏi phần nào cứ comment, mình trả lời.
```

## 5. Thông báo bảo trì gửi khách (trang trọng)

Gốc (9 chỗ, điểm 22, 152 chữ):

```text
THÔNG BÁO BẢO TRÌ HỆ THỐNG

Kính gửi Quý khách hàng,

Nhằm nâng cao chất lượng dịch vụ và mang đến trải nghiệm liền mạch, tối ưu nhất cho Quý khách, hệ thống ứng dụng sẽ được tiến hành bảo trì và nâng cấp một cách toàn diện. Đây là một bước tiến quan trọng trong hành trình chuyển đổi số của chúng tôi.

Thời gian bảo trì: từ 23h00 ngày 14/12 đến 03h00 ngày 15/12.

Trong thời gian này, Quý khách sẽ tạm thời không thể thực hiện các giao dịch chuyển tiền và thanh toán hóa đơn. Chúng tôi chân thành xin lỗi vì sự bất tiện này và rất mong nhận được sự thông cảm của Quý khách.

Sự hài lòng của Quý khách luôn là ưu tiên hàng đầu của chúng tôi. Nếu cần hỗ trợ, đừng ngần ngại liên hệ hotline 1900 1234.

Trân trọng cảm ơn!
```

Không skill (3 chỗ, điểm 6, 122 chữ):

```text
THÔNG BÁO BẢO TRÌ HỆ THỐNG

Kính gửi Quý khách hàng,

Để nâng cao chất lượng dịch vụ và mang lại trải nghiệm tốt hơn cho Quý khách, hệ thống ứng dụng sẽ được bảo trì và nâng cấp.

Thời gian bảo trì: từ 23h00 ngày 14/12 đến 03h00 ngày 15/12.

Trong thời gian này, Quý khách sẽ tạm thời không thể thực hiện giao dịch chuyển tiền và thanh toán hóa đơn. Chúng tôi thành thật xin lỗi vì sự bất tiện này và mong Quý khách thông cảm.

Sự hài lòng của Quý khách luôn là ưu tiên hàng đầu của chúng tôi. Nếu cần hỗ trợ, Quý khách vui lòng liên hệ hotline 1900 1234.

Trân trọng cảm ơn!
```

Có skill (0 chỗ, điểm 0, 79 chữ):

```text
THÔNG BÁO BẢO TRÌ HỆ THỐNG

Kính gửi Quý khách hàng,

Ứng dụng tạm ngưng để bảo trì, nâng cấp từ 23h00 ngày 14/12 đến 03h00 ngày 15/12.

Trong thời gian này, Quý khách chưa chuyển tiền và thanh toán hóa đơn được. Khoản nào cần thanh toán trong đêm 14/12, Quý khách nên thực hiện trước 23h00.

Chúng tôi xin lỗi Quý khách vì sự bất tiện. Cần hỗ trợ, Quý khách gọi hotline 1900 1234.

Trân trọng.
```

## 6. Trả lời "nên mua iPhone hay Samsung" (hỏi đáp)

Gốc (17 chỗ, điểm 42, 158 chữ):

```text
Câu hỏi rất hay! Việc lựa chọn giữa iPhone và Samsung phụ thuộc vào nhiều yếu tố, và không có câu trả lời duy nhất cho tất cả mọi người.

**iPhone** nổi bật với hệ sinh thái liền mạch, hiệu năng ổn định và khả năng giữ giá tốt. Đây là lựa chọn lý tưởng nếu bạn đã sử dụng các thiết bị Apple khác.

**Samsung** mang lại sự đa dạng về mẫu mã, màn hình chất lượng cao và khả năng tùy biến mạnh mẽ. Ngoài ra, các dòng Galaxy S còn sở hữu camera zoom vô cùng ấn tượng.

Tóm lại, nếu bạn ưu tiên sự đơn giản và ổn định, iPhone là lựa chọn phù hợp. Còn nếu bạn thích sự linh hoạt và tùy biến, Samsung sẽ không làm bạn thất vọng. Hy vọng thông tin này hữu ích cho bạn! Bạn có muốn mình so sánh chi tiết hai mẫu cụ thể không?
```

Không skill (5 chỗ, điểm 10, 99 chữ):

```text
Việc chọn iPhone hay Samsung còn tùy vào nhu cầu của bạn.

iPhone có hệ sinh thái đồng bộ, chạy ổn định và giữ giá tốt. Nếu bạn đang dùng MacBook hay iPad thì iPhone sẽ là lựa chọn hợp lý.

Samsung thì có nhiều mẫu mã hơn, màn hình đẹp và cho phép tùy chỉnh nhiều. Ngoài ra, dòng Galaxy S có camera zoom rất ấn tượng.

Nói chung, nếu bạn thích sự đơn giản, ổn định thì chọn iPhone; còn nếu thích linh hoạt, tùy biến thì Samsung là lựa chọn tốt. Hy vọng giúp được bạn!
```

Có skill (0 chỗ, điểm 0, 68 chữ):

```text
Đang xài MacBook hay iPad thì lấy iPhone, mấy máy Apple chạy chung với nhau tiện hơn. iPhone cũng chạy ổn định và bán lại được giá.

Thích chỉnh giao diện theo ý mình, cần màn hình đẹp hay hay chụp xa thì lấy Samsung dòng Galaxy S, zoom mạnh hơn.

Bạn định mua tầm giá bao nhiêu? Biết giá thì mình gợi ý cụ thể máy luôn.
```
