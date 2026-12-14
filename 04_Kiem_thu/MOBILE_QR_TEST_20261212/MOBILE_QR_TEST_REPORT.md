# UTH Coffee | Kiểm thử QR ngày 12/12/2026

**POS QA đã nhận đúng S13–S15 và tự hiển thị S16 sau 712 ms. Nhân viên tải được S16 vào màn hình bán hàng.** Hai luồng có thông tin khách gặp hộp thoại che xác nhận sau khi gửi. Khách có thể tưởng đơn chưa được nhận.

120 PASS · 6 FAIL · 0 BLOCKED · 3 NOT RUN. Đơn vị đếm là dòng trong [TEST_RESULTS.xlsx](TEST_RESULTS.xlsx), gồm các bước chức năng và kiểm tra UX riêng. [BUG_REPORT.xlsx](BUG_REPORT.xlsx) có 6 vấn đề, chưa sửa.

## Phạm vi và QR

- Playwright mô phỏng Pixel 5 bằng Chromium và iPhone 13 bằng WebKit, ngôn ngữ vi-VN. Chưa thử camera, bàn phím ảo, Safari hoặc mạng di động trên máy thật.
- [QR.csv](QR.csv) ghi kết quả đọc trực tiếp 25 PNG bằng ZXing-C++. QR gốc mở MAIN uth_coffee_test. Chỉ xem trang và menu, không tạo giỏ hay gửi đơn MAIN. QA dùng cùng đường dẫn ngắn qua cổng QA, đích HTTPS :8443. Trước khi gửi kiểm tra cả origin và db uth_coffee_qa trong trang.
- 50/50 lượt mở đạt kiểm tra HTTP 200, HTTPS, db, ba banner và tùy chọn tại chỗ. 48/48 lượt bàn khớp số trong currentTable của ứng dụng. Số bàn không nổi bật trên màn hình giỏ. QR chung không gán bàn và chỉ có Mang đi, Giao hàng. Không có bước chọn bàn từ QR chung trong lần thử.
- 50/50 lượt xác nhận bàn, 9 món, logo và ảnh. WebKit tải ảnh cuối khi cuộn xuống. Có 25 ảnh Scroll_ kiểm tra bổ sung. Dữ liệu [main.jsonl](main.jsonl), [isolated.jsonl](isolated.jsonl). Phiên đã chọn hình thức có thể đi thẳng vào menu nên kiểm tra menu dùng phiên riêng cho từng QR.
- Hai nhóm gồm bánh croissant và 8 đồ uống. Xem [banner](Android/MAIN_Ban_001.png), [lựa chọn](iPhone/shipmode.png), [thực đơn](Android/loaded.png), [cuối danh sách](iPhone/scroll.png).

## Đơn QA và đối chiếu

| Mã / ID | Luồng | Món | SL | Giá cơ sở | Giá hiển thị | Tổng ₫ | Trạng thái |
|---|---|---|---:|---:|---:|---:|---|
| [S13](Android/S13.png) / 41 | Android, bàn 1 | Cà phê đen | 2 | 20.000 | 22.000 | 44.000 | draft |
| [S14](iPhone/S14.png) / 42 | iPhone, giao hàng | Trà đào | 1 | 35.000 | 38.500 | 38.500 | draft |
| [S15](Android/S15.png) / 43 | Android, mang đi 18h ngày 12/12 | Bạc xỉu | 1 | 29.000 | 31.900 | 31.900 | draft |
| [S16](Android/RT_confirmation.png) / 44 | Android, bàn 2 | Trà vải | 1 | 35.000 | 38.500 | 38.500 | draft |

Giá cơ sở là price_unit. Tổng gồm thuế theo price_subtotal_incl khớp số lượng nhân giá khách thấy. Chưa thanh toán. Đơn thử được giữ nguyên trên QA.

- S13 không yêu cầu tên. Đã tăng 1 → 2, giảm còn 1 rồi tăng lại 2. [Giỏ](Android/cart.png) và [giảm](Android/minus.png). Sau tải lại vẫn hiện S13. [Đối chiếu bàn](POS/table.json) cho thấy table_id thông thường là false, self_ordering_table_id bằng 2 khớp ID bàn số 1.
- S14 gắn QA UTH 1212, +84900000000. Đã nhập qa1212@example.invalid, 12 Đường Thử nghiệm, TP Hồ Chí Minh, 70000. S15 gắn QA Mang Di 1212, +84900000001, đã nhập qa.take@example.invalid. Chưa kiểm tra email và địa chỉ lưu trong giao diện quản trị. Không thấy ô ghi chú tại món và giỏ đã thử.
- [S13](POS/S13.json), [S14](POS/S14.json), [S15](POS/S15.json) là trích xuất mô hình pos.order phía khách sau khi gửi. S14, S15 có phản hồi process-order/mobile HTTP 200 với ID 42, 43 và dòng hàng 45, 46. Yêu cầu send_self_order_receipt sau đó trả 404 ở cả hai. [Android](Android/takeResult.png) và [iPhone](iPhone/after.png) hiện Connection restored. Đóng thông báo để thấy mã, tránh đặt lại. Không kết luận email đã được gửi.
## Kết thúc kiểm thử POS QA • 12/12/2026

**Q7 PASS.** Đã xác minh phiên uth_coffee_qa, mở [Quán cà phê UTH](POS/01_dashboard.png) và [danh sách đang hoạt động](POS/04_orders.png). POS dùng mã tham chiếu khác mã khách. Đối chiếu qua [dữ liệu phiên POS](POS/RT.json) và ảnh chi tiết cho thấy toàn bộ món, số lượng, giá và tổng trong bảng trên đều khớp.

- [S13 • 260-1-000013](POS/POS_S13.png) dùng tại chỗ bàn 1, thuế 4.000 ₫.
- [S14 • 260-1-000014](POS/POS_S14.png) giao hàng, không gắn bàn, đúng tên QA UTH 1212 và địa chỉ hiển thị, thuế 3.500 ₫.
- [S15 • 260-1-000015](POS/POS_S15.png) mang đi lúc 18h, không gắn bàn, đúng tên QA Mang Di 1212, thuế 2.900 ₫.
- [S16 • 260-1-000016](POS/POS_S16.png) dùng tại chỗ bàn 2, thuế 3.500 ₫. Nhân viên chọn “Tải đơn hàng” và [mở thành công trên màn hình bán hàng](POS/RT_staff.png). Chưa thanh toán hoặc chuyển trạng thái hoàn tất.

**Q8 PASS.** Giữ nguyên [POS trước khi gửi với 6 đơn](POS/RT_before.png). Dùng Chromium mô phỏng Pixel 5 trên QA, chọn [phục vụ tại bàn](Android/RT_mode.png), [Trà vải](Android/RT_item.png), kiểm tra [giỏ](Android/RT_cart.png) và gửi đúng một lần. Khách nhận [S16](Android/RT_confirmation.png). [POS sau gửi](POS/RT_after.png) tự tăng lên 7 đơn. Đo từ sự kiện nhấp gửi đến khi mã 260-1-000016 xuất hiện trong DOM của POS bằng MutationObserver, chênh lệch 712 ms trên cùng máy. performance.timeOrigin giữ nguyên. Đây là một lần đo, không đại diện cho mọi thiết bị hoặc điều kiện mạng.

Hai ca chuyển từ BLOCKED sang PASS trong tổng số 129 ca. Không phát hiện lỗi mới trong hai ca. B01–B06 vẫn giữ nguyên. Kết thúc đợt kiểm thử.

## Vì sao nút Chọn bị mờ?

Nút có lớp disabled khi điều kiện chung chưa đạt. Khi hợp lệ, nhãn chuyển thành **Tiếp tục**. Không đủ dữ liệu để biết chính xác trường bị thiếu trên điện thoại ban đầu. Đã tái hiện nhiều cách với số +84 hợp lệ.

1. **Mang đi** cần chọn một khung giờ khả dụng, tên và email hợp lệ. Dòng ngày chỉ là tiêu đề. [Thiếu giờ](Android/takeNoTime.png) và [đã chọn 18h](Android/takeTime.png). Điện thoại có thể [để trống](Android/takeEmpty2.png). Nếu nhập thì phải hợp lệ.
2. **Giao hàng** cần tên, email hợp lệ, điện thoại, quốc gia, đường và số, mã bưu chính, thành phố và tỉnh nếu quốc gia có danh sách tỉnh. Không yêu cầu khung giờ trong ca này. Bỏ riêng từng ô văn bản đều làm nút mờ. Trường quốc gia và tỉnh có giá trị sẵn, điều kiện của chúng được đối chiếu trong mã Odoo. [Thiếu mã bưu chính](iPhone/empty4.png) chỉ thấy chữ M ở ô bên phải địa chỉ. [Điền đủ](iPhone/verified.png) cho phép tiếp tục. Kiểm tra tỉnh mặc định vì ứng dụng cho qua cả khi Lai Châu đi với thành phố Hồ Chí Minh.
3. **Điện thoại** bỏ khoảng trắng, dấu chấm, gạch nối và ngoặc đơn trước khi kiểm tra dấu + và 8–18 chữ số. +84 riêng lẻ và 0900000000 bị chặn. +84 900-000-000 hợp lệ. +840900000000 cũng qua kiểm tra giao diện dù thừa số 0 sau mã nước. Dùng dạng +84900000000. Email sai như qa cũng khóa nút.
4. Căn cứ gồm thử từng trường trên QA và đọc preset_info_popup.js, self_order_service.js (isValidSelection) cùng point_of_sale/utils.js (isValidPhone) của Odoo đang cài. Kết luận áp dụng cho khách mới trong cấu hình này.

Ưu tiên hiển thị lỗi ngay dưới từng trường, giữ nhãn rõ khi đã nhập, mở rộng ô mã bưu chính, yêu cầu chọn tỉnh và giữ mã đơn luôn hiển thị khi gửi biên nhận lỗi. Các đề xuất chưa được áp dụng.
