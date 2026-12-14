# Kiến trúc và chức năng

Addon mở rộng Odoo chuẩn bằng XML menu/quyền, QWeb, patch Owl và SCSS cho Self Order, cùng hook ORM kho. Không triển khai controller đặt hàng riêng.

- **POS và Self Order** quản lý quầy, phiên, bàn, giá, đơn QR, thanh toán và đối soát. Người dùng tại bàn chọn món, Odoo chuyển đơn cho POS nhà hàng.
- **Kho và MRP** dùng định mức phantom để tách món thành nguyên liệu. Hook truy dấu thành phần xuất theo món và hỗ trợ hoàn theo dịch chuyển gốc.
- **Mua hàng và kế toán** đi từ nhà cung cấp, đơn mua, phiếu nhập đến hóa đơn nhà cung cấp. POS sử dụng hóa đơn khách và báo cáo bán hàng chuẩn Odoo.
- **Quản lý** có menu tiếng Việt, vai trò nhân viên và quản lý, cùng quyền trên dữ liệu mua, kho và hóa đơn. Báo cáo tồn, doanh số và công thức đã được kiểm tra.

Các tham chiếu DB, quầy và ảnh, cùng giới hạn hoàn kho và phụ thuộc, được phân tích trong 04_Testing/FINAL_HANDOVER_REVIEW.md.
