# Hướng dẫn theo vai trò

**Khách tại bàn.** Quét QR được cung cấp, kiểm tra tên quán và bàn, chọn món và số lượng, xem tổng giỏ rồi gửi đơn khi đang ở môi trường được phép. Trong demo dùng bàn QA.

**Thu ngân.** Đăng nhập bằng tài khoản được cấp riêng, mở đúng quầy và nhập PIN. Kiểm tra tiền đầu ca, vào bàn cần xử lý, đối chiếu món và nhập thanh toán. Dùng luồng hủy nháp hoặc hoàn của POS và liên kết đơn gốc khi hoàn. Cuối ca kiểm đếm và đối chiếu chênh lệch trước khi đóng.

**Quản lý.** Quản lý danh mục, giá, tồn và định mức. Tạo đơn mua, xác nhận nhập qua phiếu kho, đối chiếu lượng và hóa đơn nhà cung cấp trước khi ghi sổ. Kiểm tra doanh số và phiên từ báo cáo POS. Chỉ xác nhận xuất PDF trên những môi trường đã kiểm renderer.

**Leader hoặc người xem.** Dùng tài khoản có quyền đọc riêng. Kiểm thử demo xác nhận đọc được đơn mua mẫu và bị từ chối ghi. Những menu hoặc đối tượng khác tuân theo phạm vi quyền được cấp.
