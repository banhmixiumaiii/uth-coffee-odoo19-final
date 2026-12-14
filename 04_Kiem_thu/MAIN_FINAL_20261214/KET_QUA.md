# Nghiệm thu có trọng điểm trên MAIN · 14/12/2026

Odoo Community 19, uth_coffee_test, quầy Quán cà phê UTH #1. Bảng này bổ sung kết quả MAIN, không thay thế hồ sơ QA. Tên tệp ảnh theo thư mục hiện tại. PASS chỉ áp dụng cho phạm vi mô tả.

| Mã | Kết quả | Quan sát và minh chứng |
|---|---|---|
| A01 | PASS | Ba tài khoản Admin, Manager, Staff đăng nhập qua Odoo. Chỉ còn 3 người dùng hoạt động. Leader MAIN ngừng, QA vẫn hoạt động. 02-ba-tai-khoan.png |
| A02 | PASS | Admin mở form có POS và Quán cà phê. Dùng ORM qua phiên web Admin tạo Staff #9, Manager #10, đăng nhập từng tài khoản và kiểm tra nhóm kế thừa 54/57 và 54/55/57/58. Đã lưu trữ cả hai, không xóa. 03 và 04. |
| A03 | PASS | Hai vai trò nghiệp vụ không có quyền tạo/ghi res.users, res.groups qua kiểm tra ACL. Staff xem 0 dòng báo cáo tổng hợp, Manager thấy 18 dòng sau áp dụng quy tắc. Không thử thay đổi vai trò trên tài khoản thật. |
| P01 | PASS | Mở POS và nhập số đầu ca không yêu cầu PIN. Nút mở/tiếp tục máy tính tiền vẫn thuộc giao diện Odoo. 05-mo-ca.png |
| P02 | PASS | Hủy hộp nhập giữ màn hình thanh toán. PIN sai nhận thông báo từ chối. Sau khi nhập đúng, chỉ một lần thu cho đơn #30. 12-pin.png |
| P03 | PASS | Lần sai thứ 6 trong cửa sổ 10 phút bị chặn, ghi sự kiện locked. Đã thử với Admin lúc kiểm thử. |
| P04 | PASS | Staff có PIN vẫn bị từ chối yêu cầu hoàn. Manager và Staff bị từ chối đổi PIN. Admin đổi và xác nhận mã trước đó mất hiệu lực trong giao dịch rollback. |
| P05 | PASS | Từ chối lệnh trực tiếp không có xác nhận hợp lệ cho thu tiền, mở két, điều chỉnh, ghi số đếm và đóng ca. Từ chối dùng lại xác nhận mở két. Không phải đánh giá bảo mật toàn diện. |
| P06 | PASS | Gửi hai lần cùng UUID qua sync_from_ui chỉ ghi một đơn và một dòng thanh toán trong giao dịch hoàn tác. |
| QR01 | PASS | Mở liên kết theo mã của bàn 15 bằng Edge mô phỏng màn hình 390 × 844 qua host nội bộ. Đơn #31 xuất hiện trên bản đồ POS không tải lại. 07-gio-hang.png, 07-don-qr.png, 08-pos-realtime.png |
| QR02 | NOT RUN | Chưa quét bằng camera thật, chưa thử lại từ Internet qua Funnel trong đợt này. Không đổi HTTPS, DNS hoặc cấu hình kênh. |
| F01 | PASS | In thử ở mức xem trước. Phiếu chế biến #30 có bàn 14, thời gian, món, lượng. Phiếu tạm tính #31 có món và tổng. 10-che-bien.png, 11-tam-tinh.png |
| F02 | BLOCKED | Không có thiết bị để xác nhận mở két thật hay in giấy. |
| F03 | PASS | Manager xác nhận lệnh mở két mô phỏng. Xác nhận chỉ dùng một lần. |
| C01 | PASS | #30 tiền mặt đúng 27.500 đồng. #32 khách đưa 50.000, dòng trả lại −22.500, thu ròng 27.500. 13-tien-mat.png |
| C02 | PASS | #31 in QR DEMO chỉ chứa nội dung minh họa. Sau in, đơn vẫn draft, amount_paid = 0. Bấm xác nhận đã nhận tiền ghi 27.500 qua phương thức mới #4, không hỏi PIN. 14, 15, 16. |
| C03 | PASS | #33 gồm tiền mặt 10.000 và chuyển khoản 17.500. Đã xác nhận khoản chuyển và PIN. 17-mixed.png |
| C04 | PASS | Manager hoàn #30 qua POS. Đơn #34 ghi −27.500, liên kết dòng gốc. 18-hoan-tien.png |
| C05 | PASS | Manager thu rồi chi 10.000 mỗi lần, số dự kiến 805.000 → 815.000 → 805.000 tại thời điểm thử. |
| C06 | PASS | Staff đóng #15 trên giao diện. Đầu ca 750.000, thu ròng 82.500 gồm 37.500 tiền mặt, 45.000 chuyển khoản. Kết ca 787.500, lệch 0. Phiên đã đóng, bút toán #16. 19 và 20. |
| C07 | PASS | Staff bị từ chối đóng lệch 1 đồng trong thử nghiệm hoàn tác. Chạy lại ca khớp với thuế sản phẩm đầy đủ đóng thành công. |
| C08 | NOT RUN | Không ghi chênh lệch thật lên MAIN để kiểm tra xử lý của quản lý. |
| S01 | PASS | Kho nội bộ trước → sau. Bột cà phê 14,900 → 14,825. Sữa đặc 14,940 → 14,850. Đá viên 59,400 → 58,950. Ba ly bán ròng. |
| R01 | PASS | Manager tải báo cáo phiên #15 đã đóng, HTTP 200 và đúng đầu/cuối PDF. Bản báo cáo chi tiết của Odoo trả 403 cho Staff do account.payment. Giữ giới hạn này. Bản đối soát riêng uth_coffee_checkout.shift/15 cho Staff trả PDF 200, 24.222 byte. |
| R02 | PASS | PDF hóa đơn nhà cung cấp có sẵn #7 trả 200. Hóa đơn khách hàng thử tạo từ đơn mới #32, ghi sổ và sinh PDF 285.284 byte bằng ORM. Đã hoàn tác giao dịch, không để lại hóa đơn mới. |
| B01 | PASS | So với SQL bản trước triển khai, toàn bộ 12 đơn, 13 dòng món, 9 thanh toán, 5 phiên, 25 bàn, 50 mã link vẫn trùng từng dòng. Có 3 link tăng lượt truy cập và thời gian ghi, URL không đổi. |
| B02 | PASS | ZIP bàn giao đọc lại CRC toàn bộ, so dump và đối chiếu SHA-1 645 tệp được tham chiếu. |
| B03 | NOT RUN | Chưa khôi phục thật. Không tạo thêm môi trường hoặc ghi đè MAIN/QA. |

## Các lần thử phải làm lại

- Phiếu chế biến ban đầu thiếu số bàn từ Self Order. Đã bổ sung và kiểm tra lại ở bàn 14.
- Bộ nhập số ban đầu xung đột đọc mã vạch. Đã thay bằng trường mật khẩu và kiểm tra lại trước khi nhập PIN thật.
- Lần thử hỗn hợp đầu tiên nhập quá nhanh làm dòng chuyển khoản bằng 0. Không hoàn tất lần đó. Đã kiểm tra lại đủ hai dòng trên #33.
- Sau đóng ca, POS tự tạo màn hình mở ca #16. Đã hủy qua chức năng chuẩn khi phiên này chưa mở và không có đơn. Không xử lý phiên cũ.
- Dữ liệu thử ORM ban đầu thiếu thuế dẫn tới bút toán không cân, Odoo hoàn tác giao dịch. Đã lấy đúng thuế dòng mẫu và thử lại thành công.
- Ảnh mới là ảnh màn hình thực từ Edge. Ảnh biên lai ẩn khối QR tra cứu hóa đơn. Bộ ảnh không bao gồm mật khẩu hoặc giá trị PIN. Chỉ dùng ảnh được nêu trong bảng làm minh chứng.
