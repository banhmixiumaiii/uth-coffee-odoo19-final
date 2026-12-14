# Checklist bàn giao UTH Coffee

## Đã thực hiện

- [x] MAIN database and filestore packaged as Odoo ZIP; SHA-256 and archive integrity recorded in `07_Database_Backup/BACKUP_INFO.md`.
- [ ] QA database and filestore ZIP: pending QA data_dir/filestore access; see `07_Database_Backup/BACKUP_INFO.md`.
- [ ] Isolated restore verification: not run; requires a new isolated environment and separate confirmation.
- [x] Chạy QA trên loopback, tắt cron, SMTP và cổng thanh toán bên ngoài.
- [x] Đối chiếu phiên #10 và đơn #25–#27 trên database chính.
- [x] Kiểm tra RPC của quản lý và tải đơn Self Order bằng tài khoản nhân viên QA.
- [x] Chạy chuỗi mua, nhập, đặt theo URL QR, nhận đơn, thanh toán, trừ nguyên liệu và đối chiếu.
- [x] Ghi sổ hóa đơn hai chiều, xuất PDF, hủy nháp và hoàn nguyên liệu trong QA.
- [x] Lưu nhật ký Windows và PostgreSQL tại thời điểm gián đoạn.
- [x] Mở khóa bằng PIN, tiếp nhận đơn QR, thanh toán tiền mặt, đối soát và đóng phiên QA #11. Chênh lệch 0 ₫, bút toán đã ghi sổ.
- [x] Tải và kiểm tra PDF hóa đơn khách hàng, hóa đơn nhà cung cấp và báo cáo bán hàng phiên QA #11.
- [x] Kiểm tra lại phiên chính #10 vẫn mở, đơn #25 vẫn nháp và giao dịch #26–#27 giữ nguyên.
- [x] MAIN đạt trên uth_coffee_test. Mở POS, danh mục POS, Chi tiết bán hàng, tồn kho và công thức bằng Edge. Xác nhận bốn phản hồi JSON-RPC hợp lệ và lưu năm ảnh. Kết quả kiểm tra [lưu nội bộ]
- [x] Người dùng xác nhận PHONE đạt trên điện thoại thật ở QA qua Cloudflare. Giữ log lỗi 403 và kiểm tra sau sửa. [Báo cáo](TEST_RESULTS.md)
- [x] Rà soát quyền qua ORM QA với tài khoản nhân viên và quản lý trong giao dịch chỉ đọc. [Log](logs/handover-acl-readonly.txt)

- [x] Ghi nhận Android thật trên MAIN qua LAN đến giỏ, gồm 1 bánh croissant và tổng 27.500 ₫. Kiểm tra dừng ở giỏ hàng, trước bước gửi đơn và thanh toán. [Báo cáo và ảnh](TEST_RESULTS.md)
- [x] Đối chiếu chỉ đọc sau lần thử LAN xác nhận phiên POS #10 vẫn mở. Đơn #25 vẫn nháp (44.000 ₫), đơn #26 và #27 vẫn đã thanh toán (27.500 ₫/đơn). Nội dung đầy đủ của phiên và cả ba đơn khớp mốc trước khi sửa QR.

## Trước khi ký nghiệm thu

- [ ] Chốt phạm vi INTEGRATION nếu cần thanh toán trực tuyến, email thật hoặc tunnel production. Không công khai database chính qua tunnel demo.
- [ ] Đối chiếu xuất PDF từ dịch vụ Odoo chính và xác nhận môi trường chạy có wkhtmltopdf.
- [ ] Xác nhận phạm vi kiểm tra thanh toán và thông báo bên ngoài theo tiêu chí ký nghiệm thu.
- [ ] Lưu bản sao dữ liệu theo quyền truy cập nội bộ.
- [ ] Khi đóng gói, tách module vận hành và hồ sơ kỹ thuật. Giữ banner, XML, JS và SCSS đang dùng. Loại cache, backup cũ và log tạm khỏi gói. Đối chiếu tên database, POS ID và các attachment khi phục hồi. [Rà soát triển khai](FINAL_HANDOVER_REVIEW.md)

## QR Self Order cố định

- [x] QA gửi đơn và POS thu ngân nhận đơn không tải lại.
- [x] Kiểm tra 25 URL MAIN, tài nguyên giao diện và chặn quản trị qua Funnel.
- [x] Bàn giao 25 PNG, HTML, hướng dẫn và minh chứng bổ sung.
- [ ] Đổi Wi-Fi laptop và restart Windows theo lịch sử dụng.
- Kết quả 30 ca chính thức giữ nguyên.

## Đánh số bàn 1–24

Trong nhà 1–12, ngoài trời 13–24. QR giữ nguyên liên kết HTTPS. Xem QR_TABLE_RENUMBER.md để biết kết quả và tác động đến nhãn lịch sử.

## Đối soát cuối ngày 04/12/2026

- [x] Thu ngân MAIN xác nhận trực tiếp ngoài trời 13–24, bố cục và màu trạng thái giữ nguyên.
- [x] Lưu log tải gia tăng trước/sau, nguyên nhân `write_date` và phương pháp xử lý bằng ORM.
- [x] Giữ nguyên 30 ca chính thức, 25 URL QR và bố cục bàn trong bản bàn giao.
- [x] Lưu [ảnh nghiệm thu POS MAIN](MAIN-POS-outdoor-13-24.png) cùng kết quả PASS đã xác nhận trực tiếp.
- [ ] Đổi Wi-Fi laptop và khởi động lại Windows. Các ca này vẫn NOT RUN.
