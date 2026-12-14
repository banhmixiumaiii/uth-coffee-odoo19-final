# Bàn giao UTH Coffee · MAIN 14/12/2026

Máy chủ cục bộ dùng http://localhost:8069/web/login với database `uth_coffee_test`. Quầy **Quán cà phê UTH** nằm tại http://localhost:8069/pos/ui/1. Không dùng địa chỉ quản trị qua kênh công khai. Chỉ sử dụng tài khoản và trình duyệt tin cậy.

## Chuẩn bị trước buổi demo

1. Chủ quán đăng nhập bằng coffee.test.admin. Mở quầy, vào màn hình bán hàng, chọn Tác vụ → Đổi PIN · Admin, nhập hai lần một mã khó đoán gồm 6–10 chữ số. Nên đặt mã do chủ quán tự giữ trước khi bàn giao thiết bị. Đổi mã không cần biết mã cũ, chỉ Admin có quyền. Mã khởi tạo lưu riêng bằng Windows DPAPI, chỉ giải mã được trong ngữ cảnh tài khoản Windows đã tạo. Không chuyển tệp này đi cùng tài liệu công khai.
2. Mỗi người đăng nhập bằng tài khoản riêng. Manager dùng coffee.test.manager, Staff dùng coffee.test.staff. Không dùng Leader trên MAIN. Trong Cài đặt → Người dùng, Admin chọn Mới, nhập tên và đăng nhập, chọn vai trò người dùng thông thường và nhóm Quán cà phê đúng chức năng. Kiểm tra POS tương ứng, không gán quản trị hệ thống cho quản lý. Lưu trữ tài khoản khi nghỉ việc.
3. Mở quầy bằng nút mở máy tính tiền, nhập số đầu ca. Không nhập PIN để vào POS. Nếu một người kiêm nhiều khâu, vẫn dùng chính tài khoản của người đó.
4. Dùng QR theo bàn, kiểm đúng số bàn tại POS. Trong Tác vụ chọn Phiếu chế biến. Cho phép mở cửa sổ xem trước trên máy quầy. Kiểm đủ món và phục vụ đúng bàn. Tác vụ → Hoá đơn ở màn hình gọi món dùng để in tạm tính trước thanh toán.
5. Khi khách yêu cầu, đọc lại món, lượng và tổng tiền. Nếu trả tiền mặt, chọn Tiền mặt, nhập số tiền nhận, kiểm tra tiền thừa rồi xác nhận bằng PIN chung. Không giao biên lai đã thanh toán nếu chưa có kết quả thành công.
6. Với Chuyển khoản ngân hàng, chọn In QR DEMO. Phiếu chỉ chứa nội dung minh họa. Sau khi đối chiếu khoản nhận trong tình huống demo, bấm Xác nhận → Đã nhận tiền. Nếu trả kết hợp, nhập số tiền mặt trước, chờ POS hiển thị số còn lại rồi thêm chuyển khoản. Kiểm tra số trên cả hai dòng trước khi xác nhận. Phần tiền mặt cần PIN.
7. Tác vụ → Mở két chỉ mô phỏng nếu không có thiết bị. Chỉ Manager hoặc Admin thực hiện hoàn từ đơn gốc trên POS và thu chi trong két. Mỗi nghiệp vụ cần xác nhận riêng. Không dùng lệnh hoàn ở giao diện quản trị để thay thế bước PIN.
8. Cuối ca, vào menu ☰ → Đóng máy tính tiền. Đếm tiền, đối chiếu từng phương thức. Staff được đóng ca khớp tiền. Khi có lệch, quản lý kiểm tra bằng tài khoản của mình. Xác nhận PIN trước khi đóng. Nút tải báo cáo tại màn hình đóng ca dùng phiếu phiên cho Staff và báo cáo đầy đủ cho quản lý.
9. Sau 5 lần sai trong 10 phút, ngừng thử, chờ các lần sai hết hạn và liên hệ chủ quán. Khi mất mạng, kiểm tra trạng thái đơn trên máy chủ trước khi thử lại. Chủ quán xem Cài đặt → Lịch sử xác thực POS.

## Mã nguồn và dữ liệu

Cần đủ ba thư mục module trong 02_Ma_nguon. Thứ tự phụ thuộc là uth_coffee_management → uth_coffee_checkout → uth_coffee_controls. Dùng cả ba khi chuyển máy. Thư mục addons trên máy hiện tại là C:\odoo_custom_addons. Không cài phần mở rộng mới vào QA. Odoo 19.0-20261114, PostgreSQL 16. Không bật đăng nhập POS bằng nhân viên cho quầy này.

| Bản sao trong 07_Database_Backup | SHA-256 |
|---|---|
| MAIN_before_shared_20261214_141243.zip | 6fd1e5c3e7283491dd6b4bba6b1488ae9eeb6122a367ce2130bd37f4841d02fa |
| MAIN_handover_20261214_145246.zip | f80a20efd3171d823ba5c19d38ec0c5d529ad2ffca1b315b6749e043306f3a1d |

Gói bàn giao đã gồm phiên kiểm thử #15 và 5 đơn mới. Không dùng gói trước triển khai để phục hồi bản cuối. Bản trước triển khai có 662 tệp filestore được tham chiếu, bản mới có 645 sau khi tạo lại tài nguyên giao diện. Kiểm tra đối chiếu theo SQL của từng bản.

Trước khi phục hồi, kiểm tra SHA-256, lưu dữ liệu phát sinh và xác nhận phiên bản module. Khôi phục bằng chức năng Restore của Odoo vào database trống trên máy đích có đủ mã nguồn. Đối chiếu tệp, số đơn, số phiên, quyền và QR trước khi đưa vào sử dụng. Không ghi đè MAIN đang chạy. Nếu cần quay lại bản trước triển khai, phải đối chiếu giao dịch sau mốc sao lưu và dùng mã tương ứng. Chưa thử khôi phục thực tế trong đợt này.

Thông tin đăng nhập trong thư mục 06 có cả dữ liệu QA và mục Leader từ lần bàn giao cũ. Không phát nguyên thư mục cho người nhận MAIN. Dùng kênh riêng để cấp mật khẩu và PIN. Không đưa backup, tài liệu chứa bí mật hay mã truy cập lên kho công khai.
