# Thay đổi bổ sung · Số bàn 1–24

- Bàn trong nhà 1–12 giữ nguyên. Bàn ngoài trời 101–112 đổi thành 13–24 theo đúng thứ tự, tức lấy số cũ trừ 88.
- Chỉ cập nhật trường table_number của 12 bàn mỗi database. So sánh trước/sau xác nhận ID, định danh, khu vực, vị trí, kích thước và các trường bàn còn lại khớp. 25 URL đích, short code và token mỗi môi trường giữ nguyên.
- Đơn POS tham chiếu bàn bằng ID. Giao diện và báo cáo tra nhãn bàn hiện hành có thể hiển thị số mới cho đơn lịch sử. Tên đơn dạng Self-Order T 101 và chứng từ/ảnh đã xuất giữ nguyên. Không sửa đơn hoặc phiên POS.
- Kiểm thử HTTPS và API Self Order: MAIN 25/25, QA 25/25, đúng ID và số bàn sau đổi. Không gửi đơn trong đợt đánh số.
- PNG ngoài trời được đổi tên, dữ liệu ảnh và URL QR giữ nguyên. HTML chia hai khu vực, QR chung ở mục riêng. Các bản in chứa hostname cố định vẫn quét được. Thay nhãn in cũ để nhân viên và khách dùng cùng cách đánh số.
- Nếu POS đang mở trước khi đổi, hoàn tất thao tác chưa đồng bộ rồi tải lại giao diện để nhận sơ đồ mới. Không cần đóng phiên POS.
- Sao lưu riêng trước thay đổi tại C:/odoo_project_archive/uth_coffee_management/table-renumber-1-24. Khi rollback, chỉ hoàn tác theo đúng ID và số mới đã ghi trong tệp mapping. Không phục hồi đè database nếu đã phát sinh giao dịch.
- Bộ kết quả chính thức 30 ca và hồ sơ kiểm thử trước đó được giữ nguyên.

Sơ đồ hai khu vực đã được đối chiếu trên giao diện thu ngân QA.

### Xác nhận trực tiếp trên POS MAIN · PASS

Người dùng xác nhận trên giao diện thu ngân `localhost:8069`: toàn bộ 12 bàn ngoài trời hiển thị 13–24, bố cục và màu trạng thái giữ nguyên. Nguồn kết quả là thao tác trực tiếp của người dùng. [Ảnh nghiệm thu thực tế](MAIN-POS-outdoor-13-24.png). Ảnh người dùng gửi, khớp từng pixel với ảnh gốc Screenshot 2026-12-04 173615.png. Log kỹ thuật là [main-pos-table-sync.log](logs/main-pos-table-sync.log).

### Nguyên nhân và xử lý đồng bộ

Lần đánh số trước ghi trực tiếp `table_number` và không cập nhật `write_date`. Odoo POS đã tải 101–112 vào bộ nhớ cục bộ. Khi tải gia tăng, Odoo lọc các bản ghi theo `write_date > pos_last_server_date`, nên 12 bàn bị bỏ qua dù tải đầy đủ đã trả 13–24. Thử tải gia tăng trước khi sửa trả 0/12 bàn.

Ghi lại giá trị hiện hành qua Odoo ORM trên đúng 12 ID ngoài trời. ORM cập nhật `write_date`; tải gia tăng sau đó trả 12/12. Phát `SYNCHRONISATION` với dữ liệu tĩnh `restaurant.table` tới phiên POS MAIN số 10 đang mở. Không reset IndexedDB, đóng phiên hoặc sửa đơn. Kiểm tra lại 25/25 URL QR MAIN và ghi nhận xác nhận thực tế từ thu ngân.
