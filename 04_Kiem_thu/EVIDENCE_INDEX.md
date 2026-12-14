# Minh chứng chia sẻ

Ảnh đủ điều kiện được kiểm tra nội dung hiển thị và chỉ sao chép pixel. Các bản gốc nội bộ được giữ nguyên. Kết quả PHONE dựa trên xác nhận người dùng trên máy thật; các ảnh phone-public là mô phỏng Edge qua HTTPS. PDF kiểm trên QA, dữ liệu PDF gốc không đưa vào ZIP.

Minh chứng Android thật trên MAIN qua Wi-Fi LAN gồm bốn ảnh trong `04_Kiem_thu (ảnh LAN)`. Ảnh đã cắt khu vực thanh trình duyệt và thanh hệ thống. Kiểm tra dừng ở giỏ hàng, trước bước gửi đơn và thanh toán. Kết quả PHONE trước đó thuộc QA (uth_coffee_qa) qua Cloudflare. Ảnh phone-public là ảnh Edge mô phỏng Android từ lần kiểm tra QA.

Ảnh giữ nội bộ và lý do:

- phone-qa-table-1-qr.png — QR chứa thông tin truy cập và địa chỉ tunnel QA.
- final-pos-receipt.png — Biên lai có QR và đường dẫn tra cứu.
- final-pos-debug.png — Cảnh báo thử sai có biên lai và QR nằm phía sau.
- final-invoice-preview.png — Ảnh chứa chi tiết hóa đơn và trường khách hàng mẫu.
- manager-invoice.png — Ảnh chứa trường tên khách hàng trên danh sách hóa đơn.

Log trong ZIP là trích đoạn theo danh sách cho phép. Có bằng chứng thay thế cho thanh toán, PDF, lỗi khởi tạo, quyền và phiên POS.

## Bổ sung · POS MAIN sau đồng bộ số bàn

- [Phiếu kết quả](QR_TABLE_RENUMBER.md) ghi PASS do người dùng xác nhận trực tiếp tại quầy.
- [Log đồng bộ](logs/main-pos-table-sync.log) ghi tải gia tăng 0/12 trước sửa và 12/12 sau khi ghi qua ORM.
- [Ảnh thực tế sơ đồ POS MAIN](MAIN-POS-outdoor-13-24.png). Ảnh thực tế do người dùng cung cấp: POS MAIN tại localhost:8069, khu vực ngoài trời hiển thị đủ bàn 13–24, bố cục và màu trạng thái được giữ nguyên theo xác nhận tại quầy. Ảnh sơ đồ QA và ảnh Self Order trong cùng thư mục giữ nguyên nhãn môi trường.
