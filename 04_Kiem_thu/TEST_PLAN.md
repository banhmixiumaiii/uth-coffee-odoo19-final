# Kế hoạch kiểm thử nghiệm thu UTH Coffee

Ngày 02/12/2026, giờ Việt Nam. Odoo Community 19.0-20261114, module 19.0.3.1.0.

## Môi trường

- Trên uth_coffee_test, chỉ đối chiếu trạng thái và nhật ký. Bảo toàn phiên #10 và đơn #25–#27.
- Sao lưu database, filestore và mã nguồn trước khi khôi phục uth_coffee_qa. Dùng Odoo QA riêng tại 127.0.0.1:18071 với bộ lọc tên database, filestore và bản sao addon riêng.
- Tắt cron, máy chủ email và cổng thanh toán bên ngoài. Giới hạn kết nối Python vào loopback. Dùng mật khẩu riêng của QA cho bản sao tài khoản nhân viên, quản lý và [demo chỉ đọc].
- Sửa điều kiện tên database của Self Order trong XML và bản ghi QWeb trên QA. Giữ tunnel dừng.

## Ca kiểm thử và điều kiện đạt

| Mã | Tiêu chí |
|---|---|
| MAIN | Xác minh giao diện và JSON-RPC với tài khoản nghiệp vụ trên database chính. |
| RESTART | Đối chiếu lỗi Bus với sự kiện Windows và PostgreSQL khởi động lại. |
| ISOLATE / PROTECT | Khôi phục QA, kiểm tra filestore, cổng và cấu hình. Phiên và đơn chính giữ nguyên. |
| VIEWS / BACKUI / POSUI | Tải kiến trúc view qua JSON-RPC và mở giao diện quản trị, POS bằng Edge. |
| CAT | Tạo sản phẩm, gán danh mục và kiểm tra giá lưu sau cập nhật. |
| PO / RCV / BILL | Xác nhận đơn mua, nhập lô, đối chiếu tăng tồn và ghi sổ hóa đơn nhà cung cấp. |
| QRCFG / QR | Theo URL bàn do Odoo sinh và gửi đơn bằng JSON-RPC công khai. |
| RECEIVE / SALE | Nhân viên tải được đơn QR và thanh toán trên cùng đơn. |
| BOM / RPT | Xuất đúng từng dòng định mức, đối chiếu tiền đơn với báo cáo và tồn với stock.quant. |
| CANCEL / REFUND | Đơn nháp hủy giữ nguyên tồn. Đơn hoàn tạo chứng từ nhập đúng lượng đã xuất. |
| INV / PDF / NATIVEINV | Ghi sổ hóa đơn khách hàng, xuất PDF và thử đường xuất tự động của POS. |
| ACL | Xác minh quyền POS, quyền mua hàng và giới hạn ghi của [demo chỉ đọc]. |
| DESKTOP / MOBILE | Mở màn hình chào và menu ở kích thước desktop và điện thoại mô phỏng. |
| CARTUI | Thêm món từ menu trên điện thoại mô phỏng và kiểm tra giỏ hàng, số lượng và giá. |
| PHONE / CLOSE / INTEGRATION | Quét bằng camera thật, đối soát đóng ca và tích hợp ngoài. Tích hợp ngoài nằm ngoài phạm vi QA nội bộ. |

PASS yêu cầu thực thi và đạt điều kiện xác nhận. FAIL là sai khác đã quan sát. BLOCKED là ca thiếu điều kiện hoàn thành. NOT RUN là ca chưa thực hiện. Nhật ký giữ cả các lần chạy thử bộ automation.
