# Kiểm thử bổ sung QR cố định · 04/12/2026

| Trạng thái | Nguồn | Ca kiểm thử |
| --- | --- | --- |
| PASS | Tự động | QA 24 QR bàn và QR chung, kiểm tra đúng bàn sau restart và phục hồi hai tiến trình QA. |
| PASS | Tự động | QA Chrome 390×844 xác minh banner, logo, ảnh, icon và giỏ 22.000 → 44.000 → 22.000 ₫. |
| PASS | Tự động | Đơn QA 260-1-000012 xuất hiện ở bàn 102, 22.000 ₫ trên màn hình thu ngân đang mở. Không tải lại trang. |
| PASS | So sánh HTTP | Bundle worker trả 200 từ Odoo QA nội bộ và 404 qua Funnel. Màn hình thu ngân nội bộ vẫn nhận đơn mới. Tuyến bus công khai giữ chặn. |
| PASS | Điện thoại thật do người dùng xác nhận | QA mở qua 4G, logo và icon hiển thị bình thường. |
| PASS | Tự động | MAIN 24 QR bàn và QR chung, đích HTTPS mặc định, đúng token/bàn/POS và là database uth_coffee_test. |
| PASS | Tự động | MAIN Chrome kiểm tra banner dọc, logo, danh sách món, ảnh và font. |
| PASS | Tự động | Cổng 443 và 8443 chặn các tuyến đăng nhập, quản trị, Database Manager và RPC quản trị đã kiểm tra. Lối đăng nhập Odoo và lối vào POS nội bộ MAIN trả phản hồi mong đợi. |
| NOT RUN | Thao tác có ảnh hưởng phiên làm việc | Đổi Wi-Fi laptop và restart Windows. Chưa xác minh truy cập trước khi đăng nhập Windows. |
| NOT RUN | Phạm vi MAIN | Đặt đơn, thanh toán, kiểm thử bằng điện thoại thật trên MAIN và kiểm thử phiên thu ngân MAIN đã xác thực. |

Minh chứng nằm trong `04_Kiem_thu` và `logs`. Các ảnh trình duyệt tự động được ghi riêng với các xác nhận từ điện thoại thật. Không sửa bộ kết quả chính thức 30 ca.
