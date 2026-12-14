# Cài đặt, triển khai và phục hồi UTH Coffee

## Môi trường đã kiểm

Odoo Community 19.0-20261114 trên Windows, Python 3.12.3 đi kèm, PostgreSQL 16.14, Caddy 2.11.9 và Tailscale 1.106.4. Module phiên bản 19.0.3.1.0. Luồng PDF trên QA dùng wkhtmltopdf 0.12.6 patched Qt.

## Cài module

1. Cài Odoo Community 19 và PostgreSQL tương thích. Cấp tài khoản dịch vụ SQL riêng, với quyền phù hợp. Chuẩn bị database và cấu hình riêng cho QA.
2. Chép nguyên thư mục [uth_coffee_management](../02_Ma_nguon/uth_coffee_management) vào vùng custom addons. Giữ các đường dẫn addon mặc định rồi thêm thư mục cha của module vào `addons_path`.
3. Khởi động lại dịch vụ Odoo của môi trường đích khi được phép. Trong Apps, cập nhật danh sách ứng dụng, tìm UTH Coffee và cài module. Kiểm tra phụ thuộc theo [manifest](../02_Ma_nguon/uth_coffee_management/__manifest__.py).
4. Cấu hình đơn vị tiền VND, kho, POS, khu vực bàn, phương thức thanh toán và quyền người dùng. Cài mới cần tự chuẩn bị dữ liệu và cấu hình demo. Bản phục hồi đầy đủ giữ tên database `uth_coffee_test`, POS ID 1, các attachment 926/927/928 dùng cho nhận diện và banner.

## Cấu hình và kiểm tra vận hành

- Dùng Windows Services để theo dõi Odoo, PostgreSQL, Caddy và Tailscale. Lối quản trị và thu ngân trên máy triển khai dùng `http://localhost:8069` hoặc địa chỉ nội bộ được cấp. Không mở cổng 8069 trực tiếp ra Internet.
- Kiểm tra `addons_path`, `data_dir`, log, PostgreSQL, `dbfilter` và quyền trên thư mục. Khi dùng bản sao kiểm thử, cô lập SMTP, cron và các cổng thanh toán ngoài trước khi chạy.
- Xem [vận hành QR, cấu hình proxy và rollback](VAN_HANH_QR_CO_DINH.md) và [hướng dẫn theo vai trò](SU_DUNG_THEO_VAI_TRO.md).

## Sao lưu và phục hồi

1. Sao lưu cấu hình dịch vụ, database và filestore vào vùng lưu trữ riêng có kiểm soát. Dùng `pg_dump -Fc` cho database và phối hợp mốc sao lưu filestore tương ứng. Tách thông tin xác thực khỏi gói chia sẻ.
2. Dùng `pg_restore --list` để kiểm tra cấu trúc archive. Để phục hồi, xác minh cụm PostgreSQL, tạo database đích rỗng theo kế hoạch và chạy `pg_restore --no-owner --no-privileges --exit-on-error -d <database_dich> <ban_dump>`. Không phục hồi đè môi trường đang phục vụ.
3. Khôi phục filestore cùng mốc vào `data_dir/filestore/<database_dich>`, giữ cấu trúc tệp và quyền dịch vụ. Kiểm tra addon, dữ liệu mẫu, phiên POS và thiết lập tích hợp trước khi mở truy cập.
4. Xác minh đăng nhập, menu, hàng hóa, báo cáo và QR trên bản sao trước khi dùng chính thức. Bộ bàn giao này không kèm bản sao dữ liệu hoặc khóa phục hồi.

[Triển khai Odoo 19](https://www.odoo.com/documentation/19.0/administration/on_premise/deploy.html) · [pg_dump 16](https://www.postgresql.org/docs/16/app-pgdump.html) · [pg_restore 16](https://www.postgresql.org/docs/16/app-pgrestore.html)
