# Kết quả kiểm thử UTH Coffee · 02/12/2026

## Kiểm thử cuối trước bàn giao

Kết quả cập nhật gồm **29 PASS, 0 FAIL, 0 BLOCKED, 1 NOT RUN** trong 30 ca. Tỷ lệ PASS là **100% trên 29 ca đã thực hiện**, tương đương **96,7% trên toàn bộ danh sách**. PHONE đạt theo xác nhận của người dùng sau khi thử lại trên điện thoại thật. Lịch sử sự cố được giữ bên dưới. [Bảng kết quả cập nhật](test_results.csv)

| Ca tồn từ đợt đầu | Kết quả cuối |
|---|---|
| MAIN · Kiểm lại KeyError: 76 trên database chính | PASS. Edge xác thực tài khoản [quản trị viên] trên uth_coffee_test. Cả năm màn hình mở thành công và lỗi không tái hiện trong các yêu cầu đã kiểm tra. [Log](logs/final-main.txt) · JSON-RPC và đối chiếu trước/sau [lưu nội bộ] |
| PHONE · Quét QR bằng camera thật | PASS theo xác nhận của người dùng sau khi thử lại trên điện thoại thật. Lần đầu gặp lỗi 403. Ảnh và log bên dưới ghi lại lần tái hiện và thử lại bằng Edge mô phỏng Android. [Kiểm tra tunnel](logs/phone-tunnel-check.txt) |
| CLOSE · Đóng ca và đối soát | PASS. Chỉ đóng phiên QA #11. |
| INTEGRATION · Thanh toán trực tuyến, email, tunnel | NOT RUN. Chưa kiểm thử nhà cung cấp thanh toán thật, webhook/đối soát, gửi/nhận email thật hoặc vận hành tunnel công khai production. Quick Tunnel QA tạm chỉ phục vụ PHONE. |

### Kiểm tra MAIN trên database chính

JSON-RPC get_views trả kiến trúc hợp lệ cho danh mục POS (1264), trình Chi tiết bán hàng (1244), tồn kho (972) và công thức pha chế (1147). Truy vấn tồn kho NL001 cũng trả dữ liệu. POS mở tới màn hình khóa của phiên #10. Đối chiếu trước và sau qua RPC xác nhận phiên #10 vẫn mở, đơn #25 vẫn nháp và trạng thái, số tiền, bàn, thời điểm ghi của các đơn #25–#27 đều khớp.

[POS](final-main-pos.png) · [Danh mục POS](final-main-category.png) · [Chi tiết bán hàng](final-main-sales.png) · [Tồn kho](final-main-stock.png) · [Công thức](final-main-bom.png)

### Ca thu ngân và đối soát

Thu ngân dùng PIN của tài khoản QA để mở quầy và nhập **100.000 ₫** tiền đầu ca. URL QR bàn 1 tạo đơn Self Order **#36** qua RPC. Trên Edge, thu ngân chọn bàn, thấy đơn, chọn phương thức tiền mặt, xác nhận **27.500 ₫** và nhận biên lai. Trong màn hình đóng ca, tính năng điền số tiền dự kiến đưa số tiền đếm về **127.500 ₫**. Lần đầu phần nhập tự động chưa ghi giá trị và Odoo hiện cảnh báo chênh lệch. Lần kiểm tra lại ghi nhận **chênh lệch 0 ₫**, phiên #11 chuyển sang closed và bút toán POSS/2026/12/0004 đã ghi sổ. Database chính và bản sao QA đều giữ phiên #10 đang mở. Kết quả RPC [lưu nội bộ] · [Đối chiếu SQL QA](logs/final-qa-readonly.txt) · [Đối chiếu database chính](logs/final-primary-readonly.txt)

[Mở ca](final-pos-opening.png) · [Tiếp nhận đơn](final-pos-received.png) · [Thanh toán](final-pos-cash-payment.png) · Biên lai [lưu nội bộ] · [Đóng ca](final-pos-closing.png)

### PDF hóa đơn và báo cáo

Tài khoản quản lý QA tải ba PDF bằng điểm truy cập xuất báo cáo của Odoo. Mỗi phản hồi trả HTTP 200, loại application/pdf, tệp hợp lệ một trang. Kiểm tra nội dung xác nhận số hóa đơn khách hàng INV/2026/00001, số hóa đơn nhà cung cấp HÓA Đ/2026/12/0001 và tổng 27.500 ₫ của báo cáo phiên #11. Việc xuất lại trên dịch vụ Odoo chính chưa được xác nhận. [Log tải và kiểm tra](logs/final-pdf-complete.txt) · Hóa đơn khách hàng [lưu nội bộ] · Hóa đơn nhà cung cấp [lưu nội bộ] · Báo cáo ca [lưu nội bộ] · Ảnh xem trước hóa đơn [lưu nội bộ] · [Ảnh xem trước báo cáo](final-sales-report-preview.png)

### Kiểm tra bổ sung Android thật trên MAIN qua LAN · 03/12/2026

Người dùng xác nhận Android thật mở Self Order trực tiếp trên MAIN qua Wi-Fi nội bộ (uth_coffee_test, 192.168.161.16:8069), không cần đăng nhập hay chọn database. Banner dọc UTH Coffee, các hình thức phục vụ và danh sách món có ảnh, giá hiển thị đúng. Giỏ có 1 bánh croissant, tổng 27.500 ₫. Kiểm tra dừng ở giỏ hàng, trước bước gửi đơn và thanh toán.

Kết quả PHONE trước đó thuộc QA (uth_coffee_qa) qua Cloudflare. Ảnh phone-public là ảnh Edge mô phỏng Android từ lần kiểm tra QA. Bổ sung minh chứng vào ca PHONE hiện có. Tổng 30 ca, 29 PASS và 1 NOT RUN (INTEGRATION).

[Banner dọc](01_Trang_chao.png) · [Hình thức phục vụ](02_Hinh_thuc_phuc_vu.png) · [Danh sách món](03_Danh_sach_mon.png) · [Giỏ hàng](04_Gio_hang.png)

Đối chiếu chỉ đọc sau lần thử LAN xác nhận phiên POS #10 vẫn mở. Đơn #25 vẫn nháp (44.000 ₫), đơn #26 và #27 vẫn đã thanh toán (27.500 ₫/đơn). Nội dung đầy đủ của phiên và cả ba đơn khớp mốc trước khi sửa QR.

### Quét QR bằng điện thoại thật trên QA qua Cloudflare

Trên URL HTTPS, Edge mô phỏng Android tái hiện màn hình Oops. HTML, CSS và JS trả 200, còn GET /website/translations trả 403 trước khi Self Order tải dữ liệu. Qua localhost, giao diện đã hoạt động ở đợt trước. Caddy QA được cập nhật để cho phép GET/HEAD trên đúng tuyến bản dịch website và logo. Sau sửa, bản dịch, logo, RPC quan hệ và dữ liệu menu trả 200. Edge mới mô phỏng Android đã hiển thị banner, menu, thêm món và hiển thị tổng giỏ 27.500 ₫. Tải lại với cache bật cũng thành công. Favicon mặc định và ping của POS thu ngân vẫn bị chặn, không cản luồng thử. Quản trị database, đăng nhập, RPC quản trị và gửi đơn vẫn trả 403. [Log trước sửa](logs/phone-browser-before.txt) · [Log sau sửa](logs/phone-browser-final.txt) · [Ảnh lỗi](phone-public-error.png) · [Banner HTTPS](phone-public-banner.png) · [Giỏ HTTPS](phone-public-cart.png)

Đợt kiểm tra qua Wi-Fi hoặc 4G dùng mã QR công khai bàn 1 [lưu nội bộ]. Quét bằng camera, chụp thông báo nhận diện liên kết, mở trang UTH Coffee, chọn Đặt hàng ngay và thêm một món. Chụp giỏ thể hiện tên món, số lượng và giá rồi dừng ở giỏ. Ghi loại điện thoại và kết nối đã dùng. Tunnel chỉ phục vụ bước này.

Hướng dẫn dưới đây áp dụng khi dùng mã QR QA nội bộ thay cho tunnel.

1. Mở mã QR bàn QA trên máy tính [lưu nội bộ]. Mã dùng cổng 18071 của QA.
2. Bật camera điện thoại, hướng vào mã và xác nhận điện thoại hiện liên kết cổng 18071. Chụp ảnh màn hình có thông báo nhận diện QR.
3. Để mở được URL loopback trên Android thật, kết nối USB với máy QA, bật USB debugging, chấp nhận yêu cầu trên điện thoại, rồi chạy lệnh bên dưới từ máy QA có Android Platform Tools. Với iPhone, cần đường truy cập QA riêng đã được duyệt để mở trang trên điện thoại. [Hướng dẫn chuyển tiếp cổng qua USB của Android](https://developer.android.com/develop/ui/views/layout/webapps/access-local-server)

   ```powershell
   adb devices
   adb reverse tcp:18071 tcp:18071
   ```

4. Sau khi quét, bấm liên kết và xác nhận hiện trang UTH Coffee. Chọn **Đặt hàng ngay**, chọn phục vụ tại bàn nếu được hỏi, thêm một món và xác nhận tên, số lượng và giá trong giỏ. Chụp màn hình trang chào và giỏ. Dừng ở giỏ để tránh phát sinh đơn mới. Gửi lại ảnh và loại thiết bị để ghi nhận ca PHONE.
5. Trên Android, chạy `adb reverse --remove tcp:18071` khi hoàn tất để bỏ chuyển tiếp.

**Điều kiện nghiệm thu.** MAIN đã đạt trên database chính. Thu ngân và PDF đã đạt trên QA. Người dùng đã xác nhận PHONE trên điện thoại thật. Xuất PDF từ dịch vụ chính còn chờ xác minh. INTEGRATION chỉ cần chạy nếu thuộc tiêu chí bàn giao. [Rà soát kỹ thuật cuối](FINAL_HANDOVER_REVIEW.md)

## Kết quả đợt đầu

Trong 29 ca, **25 PASS, 0 FAIL, 1 BLOCKED, 3 NOT RUN**. Tỷ lệ PASS là **100% trên 25 ca đã thực hiện**, tương đương 86,2% trong danh sách 29 ca. Kết quả có 13 ảnh Edge. Các giao dịch thử chạy trên **uth_coffee_qa** tại **127.0.0.1:18071**. Kết quả đủ để trình diễn luồng nghiệp vụ cốt lõi trên QA. Cần xác nhận trên database chính và kiểm tra thao tác thu ngân trước khi ký nghiệm thu. [Kết quả từng ca](test_results.csv)

## Lỗi KeyError và gián đoạn dịch vụ

- Tài khoản quản lý QA gọi JSON-RPC get_views cho pos.category, pos.details.wizard, stock.quant và mrp.bom. Cả bốn phản hồi chứa kiến trúc view và không có trường error. Tài khoản nhân viên QA mở được ứng dụng POS đến màn hình khóa thu ngân và tải được đơn #28 qua RPC của POS. Chưa xác minh PIN hay thanh toán bằng thao tác bấm trên giao diện thu ngân. [RPC](logs/rpc-retest.txt) · [Ảnh POS](pos-staff.png) · [Wizard báo cáo](manager-report-wizard.png)
- Kết quả trên nguồn chính ở trạng thái BLOCKED vì phiên kiểm thử chưa có thông tin đăng nhập nghiệp vụ cho database này. Trích đoạn log sau khởi động không có lần tái hiện KeyError: 76 trong các yêu cầu đã quan sát. Lỗi trước đó thuộc tập định nghĩa nhóm quyền của tiến trình Odoo và tương ứng với nhóm demo ID 76. [Log Odoo chính](logs/odoo-primary-excerpt.txt)
- Odoo mất kết nối Bus vào khoảng 14:59:16. Windows ghi nhận tắt hệ điều hành lúc 14:59:23 và khởi động lúc 14:59:32. PostgreSQL nhận kết nối trở lại lúc 14:59:49. Các sự kiện cùng khoảng thời gian xác nhận gián đoạn gắn với lần khởi động lại máy. Chưa xác định được tác nhân khởi động lại. Thư mục log PostgreSQL chi tiết bị từ chối truy cập, nên kết luận sử dụng sự kiện PostgreSQL trong Windows Application và sự kiện Windows System. [Windows](logs/windows.txt) · [PostgreSQL](logs/postgres-events.txt)

## Chuỗi nghiệp vụ đã thực hiện

| Mốc | Chứng từ hoặc số liệu QA |
|---|---|
| Quản lý xác nhận mua 2 đơn vị NL001 | P00005, giá trước thuế 360.000 ₫ |
| Nhập kho | WH/IN/00005 hoàn tất. NL001 tăng từ 14,975 lên 16,975 |
| Hóa đơn nhà cung cấp | Ghi sổ 396.000 ₫ |
| Đặt qua đường dẫn QR bàn 1 | Odoo chuyển URL rút gọn sang Self Order, JSON-RPC tạo đơn #28 trị giá 27.500 ₫ |
| Nhân viên tiếp nhận và thu tiền mặt | Dữ liệu tải POS trả đơn #28. Đồng bộ thanh toán trên chính đơn này, đã thu 27.500 ₫ |
| Xuất nguyên liệu | WH/POS/00022 hoàn tất. NL001 giảm 0,025, NL002 giảm 0,030, NL010 giảm 0,150 |
| Ghi sổ hóa đơn khách hàng | INV/2026/00001, 27.500 ₫ |
| Đối chiếu báo cáo | report.pos.order trả 27.500 ₫ cho đơn #28. stock.quant trả 16,950 cho NL001 ở kho POS |
| Hủy đơn nháp | #32 chuyển cancel, không sinh phiếu kho và giữ nguyên số tồn |
| Hoàn nguyên liệu | Đơn hoàn #33, WH/POS/00023. Hoàn đúng ba lượng đã xuất. Ca này đối chiếu nguyên liệu, phần hoàn tiền được kiểm riêng trên đơn POS #34–#35 |

| Nguyên liệu | Trước mua | Sau nhập | Sau bán | Sau hoàn |
|---|---:|---:|---:|---:|
| NL001 | 14,975 | 16,975 | 16,950 | 16,975 |
| NL002 | 14,970 | 14,970 | 14,940 | 14,970 |
| NL010 | 59,850 | 59,850 | 59,700 | 59,850 |

[Log mua và nhập](logs/orm-before.txt) · [Log bán, báo cáo và hoàn](logs/orm-after.txt) · [Log nhận đơn](logs/rpc-retest.txt)

Ca giao dịch đầu dùng chế độ ghi sổ riêng để tách xuất PDF. Lần chạy đầu theo đường mặc định báo thiếu wkhtmltopdf vì tiến trình QA chưa có thư mục thirdparty trên PATH. Sau khi bổ sung PATH cho QA, đã xuất PDF của đơn #28 và thử lại đường tạo tài liệu tự động với đơn #34. Hóa đơn INV/2026/00002 có PDF 61.801 byte, đơn #35 hoàn đúng 25.000 ₫ đã thu ở đơn #34. PDF đơn #28 [lưu nội bộ] · [Log thử lại](logs/orm-native.txt)

## Cô lập và minh chứng

- Bản sao dữ liệu và mã nguồn ở thư mục ghi trong vị trí sao lưu [lưu nội bộ]. Đã khôi phục dump, kiểm tra SHA-256 và đối chiếu đủ 661/661 đường dẫn attachment của database chính. Kiểm tra bản sao [lưu nội bộ]
- QA chạy với filestore và addon riêng. Đã kiểm tra cổng loopback, 0 cron hoạt động, 0 máy chủ SMTP hoạt động và 0 cổng thanh toán bật. Luồng đã chạy không gửi email hoặc gọi thanh toán ngoài. Thay đổi điều kiện tên database Self Order chỉ ở QWeb và XML trên bản sao QA. Kiểm tra cô lập [lưu nội bộ]
- Phiên chính #10 vẫn mở. Đơn #25 vẫn nháp 44.000 ₫ và hai đơn #26, #27 vẫn đã thu 27.500 ₫ mỗi đơn. Cloudflare Tunnel giữ nguyên trạng thái dừng. Đối chiếu database chính [lưu nội bộ]
- Ảnh Edge ghi nhận màn hình chào, menu, giỏ hàng, POS nhân viên, danh mục POS, tồn kho, định mức, đơn mua, hóa đơn, phân tích đơn hàng và wizard chi tiết bán hàng. [Menu desktop](self-menu-desktop.png) · [Menu điện thoại](self-menu-mobile.png) · [Danh mục POS](manager-category.png) · [Tồn kho](manager-stock.png) · [Định mức](manager-bom.png) · [Đơn mua](manager-purchase.png) · Hóa đơn [lưu nội bộ] · [Báo cáo POS](manager-sales-report.png)
- Đã thêm một bánh croissant trên giao diện điện thoại mô phỏng và xác nhận giỏ hiển thị 1 món, tổng 27.500 ₫. Ca tạo đơn #28 chạy riêng bằng RPC từ URL QR. [Giỏ hàng](self-order-cart.png)

## Phạm vi bàn giao

Ca phân quyền xác nhận quản lý được ghi đơn mua, nhân viên được dùng POS nhưng bị từ chối đọc đơn mua và [demo chỉ đọc] được đọc nhưng bị từ chối ghi đơn mua. Chưa chạy ma trận quyền cho toàn bộ menu và model. Quét mã bằng camera thật, đóng ca và tích hợp bên ngoài nằm trong các ca chưa chạy. Các bước tự động đã đi qua ORM, JSON-RPC và Edge. Nhật ký thô ghi cả lần thử bị vướng selector, cấu hình QA và dữ liệu đầu vào. Bảng kết quả dùng lần xác minh cuối có đủ bằng chứng cho từng ca.
