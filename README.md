# Odoo Community UTH Coffee

 — [Hướng dẫn bàn giao và bản sao lưu](03_Huong_dan/BAN_GIAO_MAIN_20261214.md) · [Kết quả và ảnh kiểm thử MAIN](04_Kiem_thu/MAIN_FINAL_20261214/KET_QUA.md). Cần đủ ba module khi phục hồi. Các kết quả QA bên dưới là hồ sơ đợt trước.

Module quản lý quán cà phê tích hợp bán hàng POS, gọi món qua QR, quản lý nguyên vật liệu, mua hàng và báo cáo. Bản bàn giao **19.0.3.1.0** đã kiểm trên Odoo Community 19, PostgreSQL 16, Caddy 2.11.9 và Tailscale 1.106.4.

| Thư mục | Nội dung |
| --- | --- |
| `01_Bao_cao` | Báo cáo Word phiên bản MAIN và các phân tích lịch sử. |
| `02_Ma_nguon` | `uth_coffee_management`, `uth_coffee_checkout`, `uth_coffee_controls`. |
| `03_Huong_dan` | Cài đặt, sử dụng, vận hành QR, sao lưu, phục hồi và rollback. |
| `04_Kiem_thu` | 30 ca chính thức, hồ sơ QR cố định, đổi số bàn, đồng bộ POS, log và ảnh tham chiếu. |
| `05_QR_Code` | 24 PNG bàn và một PNG chung, HTML tổng hợp và danh sách đối chiếu. |

Bắt đầu với [cài đặt và phục hồi](03_Huong_dan/CAI_DAT_VA_PHUC_HOI.md). Xem [hướng dẫn theo vai trò](03_Huong_dan/SU_DUNG_THEO_VAI_TRO.md), [kết quả kiểm thử](04_Kiem_thu/TEST_RESULTS.md) và [bộ QR để sử dụng hoặc in](05_QR_Code/index.html). Các đường dẫn tới hình và log trong bản sao hồ sơ đã được cập nhật theo vị trí mới.

Thư mục 06 và 07 chứa dữ liệu nội bộ. Không chia sẻ công khai thông tin xác thực, bản sao database hoặc đường dẫn nội bộ.



