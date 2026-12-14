# Vận hành QR Self Order cố định

| Môi trường | Địa chỉ | Đường tới Odoo |
| --- | --- | --- |
| MAIN | https://uth-coffee.tail69ef59.ts.net | Funnel 443 → Caddy loopback 18073 → Odoo 8069 |
| QA | https://uth-coffee.tail69ef59.ts.net:8443 | Funnel 8443 → Caddy loopback 18072 → Odoo QA 18071 |

Caddy mặc định từ chối tuyến ngoài Self Order. Cho phép đúng short code, tài nguyên giao diện, logo công ty, bốn tệp font và RPC Self Order cần dùng. Giao diện thu ngân, Database Manager, đăng nhập và API quản trị chỉ truy cập trong mạng nội bộ. Worker WebSocket của Odoo được cung cấp trực tiếp cho POS nội bộ. Không thiết lập chuyển tiếp cổng 8069 trên Tailscale hoặc router. Windows Service Odoo MAIN giữ nguyên cấu hình listener.

## Hằng ngày

1. Bật laptop, kết nối Internet và chờ dịch vụ tự khởi động. Tailscale chạy unattended.
2. Mở một mã trong [05_QR_Code/index.html](../05_QR_Code/index.html) để kiểm tra. Nếu máy dùng Wi-Fi có trang đăng nhập, hoàn tất đăng nhập mạng trước khi demo.
3. Vận hành POS từ địa chỉ nội bộ như trước. Khách dùng QR HTTPS và trình duyệt điện thoại. Dùng profile hoặc tab riêng tư cho QA khi chạy song song.
4. Giữ tên máy Tailscale và tên tailnet ổn định. Chuyển máy hoặc đăng ký lại tailnet cần đối chiếu hostname trước khi in lại.

Quyền quản trị Windows dùng để kiểm tra dịch vụ và listener. Chạy `tailscale funnel status` để xác nhận hai tuyến nêu trên. QA và Caddy dùng các dịch vụ `uth-coffee-odoo-qa` và `uth-coffee-proxy-qa`. Cùng một dịch vụ Caddy phục vụ hai listener loopback. Dịch vụ Odoo MAIN và PostgreSQL giữ nguyên.

## Khôi phục

1. Tắt công bố MAIN bằng `tailscale funnel --https=443 off`. Cổng 8443 của QA vẫn phục vụ.
2. Bản sao riêng nằm trong `C:\odoo_project_archive\uth_coffee_management\funnel-main-preflight`. Đối chiếu 25 tracker ID và giá trị cũ trong `main-targets-private.json`. Qua Odoo ORM trên đúng database MAIN, chỉ hoàn tác các URL hiện còn trỏ hostname đã triển khai và tham số `web.base.url`. Giữ nguyên token và mọi giao dịch.
3. Gọi `env.registry.clear_cache('stable')` và `env.registry.signal_changes()` sau khi commit. Khôi phục `Caddyfile.before-main` vào vị trí cấu hình dịch vụ Caddy rồi khởi động lại Caddy. Kiểm tra lại QA và truy cập nội bộ. Dump/filestore là phương án khôi phục cuối cùng, chỉ dùng sau khi đánh giá các giao dịch phát sinh.
4. Bản bàn giao này không chứa bản sao cơ sở dữ liệu hay khóa. Người phụ trách hệ thống lưu dữ liệu khôi phục ở khu vực riêng.

## Đánh số bàn 1–24

Trong nhà 1–12, ngoài trời 13–24. QR giữ nguyên liên kết HTTPS. Xem [hồ sơ đổi số bàn](../04_Kiem_thu/QR_TABLE_RENUMBER.md) để biết kết quả và tác động đến nhãn lịch sử.

## Đồng bộ khi chỉ đổi số bàn

Dùng Odoo ORM để ghi số bàn trên đúng ID cần đổi, để `write_date` phản ánh thay đổi và POS nhận được bản ghi trong lần tải gia tăng. Xác minh payload `restaurant.table` theo phiên đang mở. Có thể dùng thông báo `SYNCHRONISATION` chuẩn của Odoo để gửi bản ghi tĩnh tới máy thu ngân đang kết nối. Không thay đổi dấu thời gian cấu hình toàn bộ POS hoặc reset IndexedDB để xử lý đổi nhãn bàn.

Tài liệu nhà cung cấp: [Tailscale Funnel](https://tailscale.com/docs/features/tailscale-funnel) · [Run unattended trên Windows](https://tailscale.com/docs/how-to/run-unattended) · [Caddy reverse proxy](https://caddyserver.com/docs/caddyfile/directives/reverse_proxy) · [Caddy request matchers](https://caddyserver.com/docs/caddyfile/matchers).
