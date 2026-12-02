# Danh sách cụm từ nghe như AI

File này sinh tự động từ `data/phrases.yaml` bằng `python3 scripts/build.py`. Đừng sửa tay; sửa file YAML rồi chạy lại.

Mức: cao = gặp một lần là sửa; vừa = sửa khi có thêm dấu hiệu khác; thấp = chỉ sửa khi dày đặc. Giọng: mức giọng mà cụm này lạc tông (tất cả, thân mật, mạng xã hội, công việc, trang trọng).

## Mở bài

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| Chắc chắn rồi! / Tất nhiên rồi! / Dĩ nhiên! | Lời chatbot nhận lệnh, sót lại trong văn bản gửi người khác. | Xóa. Vào thẳng nội dung. | cao | tất cả |
| Câu hỏi hay! / Câu hỏi rất thú vị! | Khen người hỏi theo phản xạ chatbot. | Xóa. Trả lời luôn. | cao | tất cả |
| Dưới đây là... / Sau đây là một số... | Câu dẫn chatbot, người viết thật hiếm khi báo trước danh sách. | Đưa thẳng nội dung; cần dẫn thì nói cụ thể: "3 quán còn mở sau 10h:". | cao | tất cả |
| Trong thế giới ngày nay / Trong xã hội hiện đại ngày nay | Câu mở đặt được trước mọi đề tài, không mang thông tin. | Bỏ. Mở bằng sự việc, con số hoặc chuyện cụ thể. | cao | tất cả |
| Trong thời đại công nghệ số / Trong kỷ nguyên số / Trong thời đại 4.0 | Khuôn mở bài kiểu bài luận, AI dùng cho mọi chủ đề. | Bỏ, hoặc nêu đúng thay đổi đang nói tới ("Từ khi Zalo có thanh toán..."). | cao | tất cả |
| Trong bối cảnh ... ngày càng phát triển | Thay tên đề tài vào câu vẫn đúng, tức là câu rỗng. Báo chí cũng dùng nên chỉ sửa khi mở bài. | Nói thẳng bối cảnh cụ thể hoặc bỏ. | vừa | tất cả |
| Bạn đã bao giờ tự hỏi...? | Câu hỏi tu từ mở bài mẫu của content AI. | Nói luôn điều muốn nói. | cao | tất cả |
| Hãy cùng khám phá / Hãy cùng tìm hiểu / Cùng điểm qua | Lời dẫn chương trình dịch từ "let's explore/dive in". | Bỏ. Bắt đầu bằng ý thứ nhất. | cao | tất cả |
| Bài viết này sẽ giúp bạn... / Trong bài viết này, chúng ta sẽ... | Văn bản tự giới thiệu chính nó thay vì nói về đề tài. | Bỏ câu giới thiệu, đưa nội dung luôn. | cao | mạng xã hội |
| Không còn nghi ngờ gì nữa, ... / Không thể phủ nhận rằng... | Khẳng định rỗng để tạo trọng lượng. | Đưa bằng chứng; bỏ phần rào đầu câu. | cao | tất cả |
| Khi nói đến X, ... / Nhắc đến X, không thể không nhắc đến Y | Câu dẫn sáo kiểu văn mẫu, dịch từ "when it comes to". | "X thì..." hoặc vào thẳng. | vừa | tất cả |
| Tôi hy vọng email này đến với anh/chị trong tâm trạng tốt | Dịch nguyên "I hope this email finds you well"; người Việt không mở thư như vậy. | Bỏ. "Chào anh Tuấn," rồi vào việc. | cao | tất cả |
| Tôi viết email này nhằm/để thông báo rằng... | Dịch "I am writing to inform you"; nói về lá thư thay vì nói việc. | Nói việc luôn: "Báo cáo quý 4 em xin lùi sang thứ Sáu ạ." | cao | tất cả |

## Kết bài

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| Tóm lại, ... / Nói tóm lại / Kết luận lại | Nhắc lại ý vừa nói; trong tin nhắn hay bài ngắn thì lộ ngay. | Bỏ đoạn tóm tắt. Kết bằng dữ kiện cuối hoặc việc cần làm. | cao | thân mật |
| Nhìn chung, ... / Có thể thấy, ... / Như vậy, có thể thấy... | Câu tổng kết cuối đoạn theo khuôn mở-thân-kết. | Bỏ nếu chỉ nhắc lại. Giữ khi thật sự rút ra điều mới. | vừa | tất cả |
| Điều này cho thấy... / Điều đó chứng tỏ... | Câu giải thích lại ví dụ người đọc vừa thấy. | Bỏ, hoặc nối thẳng kết luận vào câu trước. | vừa | tất cả |
| Hy vọng bài viết/những thông tin trên hữu ích cho bạn | Câu đóng của chatbot. | Xóa. | cao | tất cả |
| Nếu bạn cần thêm thông tin, đừng ngần ngại liên hệ/hỏi nhé! | Lời mời tiếp tục chat của chatbot, dịch từ "don't hesitate to". | Xóa. Cần thì ghi cách liên hệ cụ thể: "Gọi 09xx nếu cần đổi lịch". | cao | tất cả |
| Bạn có muốn tôi... không? / Mình có thể giúp bạn thêm... | Lời chào mời của chatbot dán nhầm vào văn bản. | Xóa. | cao | tất cả |
| Chúc bạn thành công! / Chúc bạn có trải nghiệm tuyệt vời! | Lời chúc đóng khuôn ở cuối mọi bài hướng dẫn AI. | Bỏ, hoặc chúc cụ thể nếu hợp ("đi Đà Lạt vui nha"). | vừa | mạng xã hội |
| Bạn nghĩ sao? Hãy để lại bình luận bên dưới! / Mọi người thấy sao? | Câu kéo tương tác dán cuối mọi bài; người đọc đoán trước được. | Bỏ, hoặc hỏi câu cụ thể mà mình thật sự muốn biết. | vừa | mạng xã hội |
| Hãy nhớ rằng... / Suy cho cùng, ... / Rốt cuộc thì... | Câu châm ngôn khép bài, dịch từ "remember/ultimately". | Bỏ; nếu là lời khuyên thật thì nói thẳng lời khuyên. | vừa | tất cả |

## Thổi phồng, từ rỗng

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| đóng vai trò quan trọng / then chốt / chủ chốt | Cụm bị bắt nhiều nhất trong văn AI tiếng Việt; nói tầm quan trọng thay vì nói việc. | Nói nó làm gì: "Vitamin D giúp hấp thụ canxi" thay vì "đóng vai trò quan trọng trong...". | cao | tất cả |
| một phần không thể thiếu / không thể thiếu trong | Thổi phồng, không đo được. | Nói tần suất hoặc cách dùng thật: "ngày nào cũng dùng". | cao | tất cả |
| chìa khóa thành công / chìa khóa để... | Ẩn dụ mòn dịch từ "the key to". | "muốn X thì cần Y". | cao | tất cả |
| mang lại nhiều lợi ích / mang đến giá trị | Nói có lợi mà không nói lợi gì. | Kể ra lợi ích cụ thể, kèm số nếu có. | cao | tất cả |
| mở ra nhiều cơ hội / mở ra chương mới | Câu tương lai chung chung. | Nêu cơ hội cụ thể hoặc bỏ. | cao | tất cả |
| đa dạng và phong phú | Cặp từ đôi rỗng, gần như luôn đi cùng nhau trong văn AI và văn mẫu. | Đếm ra: "40 món, có cả đồ chay". | cao | tất cả |
| ngày càng trở nên phổ biến/quan trọng | Xu hướng không có số đo. | Đưa số hoặc mốc: "năm nay gấp đôi năm ngoái"; không có số thì bỏ. | vừa | tất cả |
| vô cùng / cực kỳ / hết sức (dày đặc) | Trạng từ tăng cấp rải đều mọi câu. | Bỏ phần lớn; giữ một chỗ cần nhấn. | vừa | tất cả |
| hành trình (nghĩa bóng) | "Hành trình phát triển", "hành trình chinh phục" là từ AI và content marketing dùng mòn, dịch từ "journey". | quá trình, mấy năm qua, chuyện, hoặc kể mốc cụ thể. | cao | tất cả |
| bí quyết / tuyệt chiêu / mẹo vàng | Tiêu đề câu view kiểu AI ("7 bí quyết...") cho lời khuyên bình thường. | cách, mẹo, kinh nghiệm; hoặc nói thẳng lời khuyên. | vừa | mạng xã hội |
| đột phá / mang tính cách mạng / thay đổi cuộc chơi | Từ quảng cáo dịch từ "groundbreaking/game-changer". | Nói nó khác cái cũ ở điểm nào. | cao | tất cả |
| toàn diện / đa chiều / tối ưu | Từ "đẹp" không đo được; hỏi "toàn diện ở mặt nào" là lộ. | Nói rõ mặt nào, bao nhiêu. | vừa | tất cả |
| nâng tầm / nâng cao trải nghiệm / tối ưu hóa trải nghiệm | Cụm marketing dịch từ "elevate/enhance the experience". | Nói cụ thể đổi gì: "giao trong 2 giờ". | cao | tất cả |
| mở khóa/khai phá/giải phóng tiềm năng | Dịch sát "unlock your potential". | Nói làm được gì sau khi dùng. | cao | tất cả |
| liền mạch / mượt mà / trơn tru (trải nghiệm) | Dịch từ "seamless". | Nói bớt được bước nào: "đăng nhập một lần là xong". | vừa | tất cả |
| là minh chứng cho / là bằng chứng sống cho | Dịch "is a testament to". | Nói thẳng sự việc; bỏ phần "minh chứng". | cao | tất cả |
| để lại dấu ấn sâu đậm / ghi dấu ấn | Thổi phồng ý nghĩa của một chi tiết thường ("indelible mark"). | Nói hệ quả cụ thể hoặc bỏ. | vừa | tất cả |
| lan tỏa giá trị / truyền cảm hứng / chạm đến trái tim | Cụm cảm xúc rỗng, dùng cho mọi thương hiệu. | Kể một phản hồi thật của khách, hoặc bỏ. | cao | mạng xã hội |
| kiến tạo / đồng hành cùng / sứ mệnh | Từ slogan doanh nghiệp, AI rải vào bài thường. | xây, làm cùng, mục tiêu; hoặc nói việc cụ thể. | vừa | mạng xã hội |
| bức tranh toàn cảnh / bức tranh đa sắc màu | Ẩn dụ mòn dịch từ "landscape/tapestry". | tình hình, thị trường, hoặc tên cụ thể. | vừa | tất cả |
| kỷ nguyên mới / bước ngoặt lịch sử / cột mốc quan trọng | Gán tầm vóc lịch sử cho việc bình thường. | Nói chuyện gì xảy ra, ngày nào. | vừa | tất cả |
| tương lai tươi sáng / còn nhiều điều thú vị phía trước | Đoạn kết lạc quan chung chung. | Bỏ; kết ở dữ kiện cuối hoặc kế hoạch có thật. | cao | tất cả |
| hệ sinh thái (nghĩa bóng, cho sản phẩm thường) | Từ báo cáo công nghệ AI hay dùng cho cả chuyện đời thường. | Nói rõ: "đồng bộ với MacBook, AirPods". | thấp | thân mật |
| nổi bật với / sở hữu / tự hào với (thay cho "có") | Tránh động từ "có", dịch từ "boasts/features". | "có". | vừa | tất cả |

## Từ nối dày đặc

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| Ngoài ra, / Bên cạnh đó, / Hơn nữa, / Thêm vào đó, (mở câu liên tiếp) | AI mở câu bằng từ nối dày đặc, dịch từ "Additionally/Moreover". | Bỏ phần lớn; nối bằng "còn", "với lại", hoặc chỉ xuống dòng. | vừa | tất cả |
| Đáng chú ý là / Điều đáng nói là / Điều thú vị là | Báo trước là sắp có ý hay thay vì nói luôn. | Bỏ, nói ý luôn. | vừa | tất cả |
| Không chỉ vậy, / Không dừng lại ở đó, / Quan trọng hơn cả, | Câu nối kiểu giới thiệu sản phẩm. | Bỏ; ý sau tự đứng được. | vừa | tất cả |

## Rào đón, né trả lời

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| Điều quan trọng là / Cần lưu ý rằng / Lưu ý quan trọng | Nhấn mạnh rỗng, dịch "It's important to note". | Bỏ phần đầu, giữ nội dung lưu ý. | vừa | tất cả |
| phụ thuộc vào nhiều yếu tố / tùy thuộc vào nhu cầu của bạn | Né trả lời. Người hỏi cần một khuyến nghị. | Nêu 1-2 yếu tố quyết định và chọn giúp: "dưới 15 triệu thì lấy A". | cao | tất cả |
| không có câu trả lời duy nhất / không có công thức chung | Rào đón trước khi trả lời chung chung. | Bỏ; đưa câu trả lời hay dùng nhất kèm ngoại lệ. | cao | tất cả |
| Có thể nói rằng / Ở một mức độ nào đó / Phần nào | Rào nhiều lớp làm câu nào cũng lưng chừng. | Bỏ khi không có lý do thật để dè dặt. | thấp | tất cả |

## Văn dịch từ tiếng Anh

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| được + động từ + bởi (ứng dụng được thiết kế bởi đội ngũ...) | Bị động kiểu tiếng Anh; tiếng Việt nói chủ động. | "đội ngũ ... thiết kế ứng dụng", "app do nhóm ... làm". | cao | tất cả |
| "nó" thay cho đồ vật, ứng dụng, ý tưởng | Dịch "it" máy móc; tiếng Việt hay bỏ chủ ngữ hoặc gọi tên. | Gọi lại tên ("app này", "cái máy") hoặc bỏ chủ ngữ. | vừa | tất cả |
| một cách + tính từ (một cách hiệu quả, một cách nhanh chóng) | Dịch "-ly"; tiếng Việt đặt tính từ thẳng sau động từ. | "làm nhanh", "học hiệu quả hơn", hoặc bỏ. | cao | tất cả |
| việc / sự / điều (danh hóa dày đặc: "việc sử dụng", "sự phát triển của") | Biến động từ thành danh từ theo khuôn tiếng Anh, câu nặng và xa. | Dùng động từ: "mua online tiện hơn" thay vì "việc mua sắm trực tuyến mang lại sự tiện lợi". | vừa | tất cả |
| Điều này... (mở câu liên tục) | Dịch "This..."; mở hai ba câu liền bằng "Điều này" là lộ. | Nối vào câu trước bằng "nên", "vì vậy", hoặc nói rõ "điều này" là gì. | vừa | tất cả |
| tiến hành / thực hiện / tiến hành thực hiện việc... | Động từ rỗng; trong chat và email thường nghe như công văn. | Dùng động từ chính: "rà soát", "gọi", "gửi". | cao | thân mật |
| đưa ra quyết định / đưa ra lựa chọn / đưa ra giải pháp | Dịch "make a decision". | "quyết", "chọn", "tính cách xử lý". | thấp | thân mật |
| "của bạn" sau mọi danh từ (sức khỏe của bạn, làn da của bạn) | Dịch "your"; tiếng Việt thường bỏ. | Bỏ: "giữ sức khỏe", "da khô". | vừa | tất cả |
| Với X, bạn có thể... / Để ..., bạn cần... | Khuôn câu "With X, you can" / "To..., you need". | "Có X thì...", "Muốn ... thì...". | vừa | tất cả |
| là một trong những ... hàng đầu | Dịch "one of the leading"; khen chung không kiểm được. | Nói xếp hạng có nguồn, hoặc bỏ. | vừa | tất cả |
| đi sâu vào / đào sâu vào (delve into) | Bản dịch của từ AI kinh điển "delve". | "nói kỹ", "xem kỹ", hoặc bỏ. | cao | tất cả |
| tận dụng / khai thác / tối đa hóa (leverage) | Từ báo cáo tiếng Anh dịch thẳng, lạc trong chat và bài đời thường. | "dùng", "xài", "lấy". | thấp | thân mật |
| điều hướng (navigate) những thách thức / vượt qua thách thức | Dịch "navigate challenges". | Nói khó khăn cụ thể và cách xử lý. | vừa | tất cả |
| góp phần vào / góp phần nâng cao / đóng góp vào sự phát triển | Đuôi câu -ing bám vào sự việc để làm nó sâu hơn (contributing to). | Giữ sự việc, bỏ đuôi; nếu có tác động thật thì nói số. | vừa | tất cả |
| chịu trách nhiệm cho việc... / đảm bảo rằng | Dịch "be responsible for / ensure that"; nặng trong văn thường. | "lo", "phụ trách", "để". | thấp | thân mật |
| ở trên cùng một trang / vào cuối ngày / phá vỡ băng | Dịch từng chữ thành ngữ tiếng Anh (on the same page, at the end of the day, break the ice). | "thống nhất", "rốt cuộc", "làm quen". | cao | tất cả |

## Kiểu câu

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| không chỉ ... mà còn ... | Khuôn nhấn hai vế, AI dùng lặp nhiều lần mỗi bài. | Nói hai ý bằng "và", "còn", hoặc tách hai câu. Giữ tối đa một lần cả bài khi thật cần. | cao | tất cả |
| không phải là X, mà là Y / X không chỉ là X, đó là Y | Phủ định một điều không ai nói để ý sau nghe lớn hơn. | Nói thẳng Y. | cao | tất cả |
| X là gì? Đó chính là Y. / Bí mật là gì? Rất đơn giản: ... | Tự hỏi tự đáp để tạo kịch tính. | Nói Y luôn. | cao | tất cả |
| liệt kê đúng ba ý (nhanh chóng, tiện lợi và hiệu quả) | Ý gom cho đủ ba để nghe tròn, ba ý thường trùng nghĩa. | Giữ ý thật, có thể là một hoặc hai; cho mỗi ý một chi tiết. | vừa | tất cả |
| tưởng chừng ... nhưng ... / dù là A hay B, ... | Khuôn tương phản bao trọn mọi đối tượng. | Nói với đúng một đối tượng. | vừa | tất cả |
| Từ X đến Y, ... (Từ sinh viên đến dân văn phòng) | Dịch "From X to Y", gợi phạm vi giả. | Nói rõ ai dùng. | vừa | mạng xã hội |
| Câu chốt một dòng sau mỗi đoạn ("Và đó chính là điều tạo nên khác biệt.") | Câu nhấn nhá nhắc lại đoạn trên, AI đặt sau gần như mọi đoạn. | Bỏ; giữ khi câu đó thêm dữ kiện mới. | cao | tất cả |
| đoạn nào cũng 3 câu dài bằng nhau | Nhịp đều tăm tắp, không có câu ngắn. | Xen câu ngắn, gộp hoặc tách đoạn theo ý. | thấp | tất cả |

## Định dạng, dấu câu

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| gạch ngang dài — hoặc – giữa câu | Bàn phím Việt không có sẵn; người Việt hầu như không gõ. Báo chí Việt gọi là "đặc sản của AI". | Dấu phẩy, dấu chấm, ngoặc đơn, hoặc gạch thường " - ". | cao | tất cả |
| in đậm nhiều cụm trong một đoạn | Nhấn mọi thứ thì không nhấn gì; dấu hiệu dán từ chatbot (còn sót **). | Bỏ hết, giữ tối đa một chỗ thật sự cần. | cao | tất cả |
| - **Nhãn:** câu giải thích (mọi dòng) | Danh sách nhãn in đậm kiểu chatbot. | Viết thành câu, hoặc danh sách gọn không nhãn. | cao | tất cả |
| emoji làm gạch đầu dòng (✅ 🚀 💡 👉) | Trang trí kiểu bài AI; người thật dùng emoji theo cảm xúc, không làm dấu đầu dòng. | Gạch "-" hoặc số; emoji tối đa 1-2 cả bài, ở cuối câu. | cao | tất cả |
| Tiêu Đề Viết Hoa Mọi Chữ Cái Đầu | Bắt chước Title Case tiếng Anh; tiếng Việt chỉ viết hoa chữ đầu và tên riêng. | "Cách chọn laptop cho sinh viên". | cao | tất cả |
| chia mục ## cho tin nhắn hay bài ngắn | Tin nhắn có tiêu đề, gạch đầu dòng là dấu chatbot. | Viết thành vài câu liền. | vừa | thân mật |
| dấu chấm than ở nhiều câu (!!) | Hào hứng giả, nhất là trong email và bài bán hàng. | Dấu chấm; giữ một chấm than nếu thật sự vui. | vừa | công việc |
| dấu hai chấm dẫn ý trong rất nhiều câu | Khuôn "Lý do rất đơn giản: ..." lặp lại. | Viết câu liền. | thấp | tất cả |
| dàn 5-10 hashtag chung chung cuối bài | Hashtag sinh tự động (#ThanhCong #DongLuc #CuocSong). | 0-2 hashtag có thật sự dùng. | vừa | mạng xã hội |
| dấu chấm cuối mỗi tin nhắn chat, câu đủ chủ vị như văn viết | Chat của người Việt thường không chấm cuối và lược chủ ngữ. | Bỏ dấu chấm cuối, câu ngắn, có tiểu từ. | thấp | thân mật |

## Xưng hô, tiểu từ

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| "bạn" với mọi người nhận (sếp, khách lớn tuổi, phụ huynh) | Mặc định của AI dịch từ "you"; với người trên nghe trống không, xa cách. | anh/chị/cô/chú, Quý khách, hoặc gọi tên + anh/chị. Xem references/xung-ho.md. | cao | công việc |
| "tôi" trong chat với bạn bè, người yêu | "tôi" trong chat thân nghe lạnh hoặc đang giận. | mình, tui, tớ, t, anh/em... theo quan hệ. | vừa | thân mật |
| "chúng ta" khi shop nói với khách | Gộp người bán người mua kiểu dịch "we". | shop/mình với khách, hoặc "anh chị". | vừa | mạng xã hội |
| đổi cặp xưng hô giữa bài (đầu "em" sau "tôi") | AI ghép nhiều đoạn, không giữ vai. | Chọn một cặp, giữ đến hết. | cao | tất cả |
| tin nhắn thân mật không có "nha, nhé, á, nè, ha, hen" | Câu đủ ý nhưng cứng như văn bản; người thật nói có ngữ khí. | Thêm tiểu từ chỗ người ta sẽ nói: "mai 7h nha". | vừa | thân mật |
| nhắn người trên (sếp, khách, thầy cô) không có "ạ/dạ" | Thiếu lễ trong văn hóa Việt dù câu đúng ngữ pháp. | "Dạ" mở câu trả lời, "ạ" cuối câu hỏi hoặc nhờ. | vừa | công việc |
| trộn từ Bắc và Nam trong một giọng ("nhé" lẫn "nha", "thế" lẫn "vậy") | AI trộn chuẩn Bắc với từ miền Nam; người thật giữ một giọng. | Chọn theo người viết: Bắc (nhé, thế, ạ, bố mẹ), Nam (nha, vậy, hen, ba má). | thấp | thân mật |

## Văn bán hàng

| Cụm / kiểu câu | Vì sao lộ | Thay bằng | Mức | Giọng |
|---|---|---|---|---|
| sự lựa chọn hoàn hảo / lựa chọn lý tưởng cho bạn | Khen chung kiểu "the perfect choice". | Nói hợp với ai, vì sao: "da dầu xài được, không bết". | cao | mạng xã hội |
| chất lượng hàng đầu / uy tín hàng đầu / đẳng cấp | Tự khen không kiểm chứng. | Đưa bằng chứng: số đơn, năm bán, đánh giá. | vừa | mạng xã hội |
| Đừng bỏ lỡ! / Nhanh tay sở hữu ngay! | Câu thúc mua chung chung. | Nói hạn thật: "giảm tới hết Chủ nhật". | vừa | mạng xã hội |
| tuyệt vời / hoàn hảo / tuyệt hảo (dày đặc) | Tính từ khen rỗng. | Tả cái cụ thể làm nó tốt. | vừa | tất cả |
| Sự hài lòng của Quý khách là ưu tiên hàng đầu của chúng tôi | Khẩu hiệu dán cuối thông báo, không thêm thông tin. | Bỏ, hoặc nói việc cụ thể sẽ làm cho khách. | vừa | tất cả |

Tổng: 99 mục.
