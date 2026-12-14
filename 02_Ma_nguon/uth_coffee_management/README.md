# UTH Coffee

UTH Coffee là module quản lý quán cà phê trên **Odoo Community 19**. Module phục vụ bán hàng tại quầy, gọi món bằng QR tại bàn, quản lý nguyên liệu theo công thức, mua hàng, hóa đơn và báo cáo. Phiên bản bàn giao là **19.0.3.1.0**.

## Công nghệ và môi trường

- Odoo Community **19.0-20261114**, Python **3.12.3** đi kèm bản cài Windows và PostgreSQL **16.14** đã dùng trong kiểm thử.
- Python/Odoo ORM cho nghiệp vụ kho, XML cho quyền và menu, Owl/QWeb/JavaScript và SCSS cho Self Order.
- Cài các phụ thuộc trong manifest: POS, Restaurant, Self Order, POS MRP, Kho, Mua hàng, Purchase Stock, MRP, Kế toán, Danh bạ và Sản phẩm.
- Kết xuất PDF đã được kiểm trên QA với wkhtmltopdf **0.12.6 patched Qt**. Cấu hình đường dẫn cho tài khoản chạy Odoo trên máy đích.

## Chức năng

| Phân hệ | Phạm vi |
|---|---|
| POS nhà hàng | Danh mục, giá, phiên thu ngân, đơn theo bàn, thanh toán tiền mặt, hủy nháp, hoàn và đối soát ca. |
| Self Order | Khách quét QR bàn, xem banner và menu, thêm món và gửi đơn. Thu ngân nhận đơn tại POS theo cấu hình bàn. |
| Kho và công thức | Theo dõi tồn nguyên liệu, định mức phantom cho các món được cấu hình và dịch chuyển khi bán/hoàn. |
| Mua và kế toán | Nhà cung cấp, đơn mua, phiếu nhập, hóa đơn nhà cung cấp và hóa đơn khách hàng. |
| Báo cáo và phân quyền | Doanh thu POS, tồn kho, menu tiếng Việt và vai trò nhân viên, quản lý. |

## Cấu trúc nguồn

```text
uth_coffee_management/
├── __init__.py           # Nạp models
├── __manifest__.py       # Phiên bản, phụ thuộc, dữ liệu, bundle frontend
├── models/              # Hook dịch chuyển kho và hoàn nguyên liệu
├── security/            # Nhóm người dùng, ACL và quy tắc bản ghi
├── views/               # Menu và template Self Order
└── static/src/          # Mã giao diện và banner đang dùng
```

`scripts/`, `qa_reports/` và `backups/` được lưu riêng tại `C:\odoo_project_archive\uth_coffee_management`, ngoài `addons_path`. Bộ bàn giao trên Desktop chứa hướng dẫn triển khai, minh chứng đã lọc và bản sao lưu được bảo vệ riêng. Khi chạy công cụ kỹ thuật được duyệt, dùng thư mục lưu trữ làm thư mục làm việc và kiểm tra đường dẫn QA trong hướng dẫn tại đó.

## Cài hoặc phục hồi hệ thống

1. Cài Odoo Community 19 và PostgreSQL tương thích. Đặt thư mục `uth_coffee_management` dưới thư mục custom addons. Thêm **thư mục cha** của module vào `addons_path` trong `odoo.conf`, bên cạnh đường dẫn addon chuẩn.
2. **Cài mới:** Khởi động môi trường thử, cập nhật danh sách Ứng dụng rồi cài Quản lý quán cà phê UTH. Chuẩn bị công ty, tài khoản nghiệp vụ, quầy, bàn, phương thức thanh toán, kho, danh mục, định mức và ảnh. Cài module riêng lẻ không tái tạo toàn bộ dữ liệu cấu hình.
3. **Phục hồi bản bàn giao:** Giải mã bản sao lưu riêng theo hướng dẫn bàn giao. Dùng `pg_restore` trên database **rỗng** tại máy đích, sau đó đặt thư mục `filestore/uth_coffee_test` từ cùng gói vào `data_dir` của dịch vụ Odoo. Không phục hồi đè lên database đang chạy. Bản sao lưu bàn giao đã kiểm tra toàn vẹn, chưa phục hồi thử.
4. Để giữ branding hiện tại, giữ tên `uth_coffee_test`, POS ID `1`, attachment ID `926–928` và filestore tương ứng. Đổi tên DB hoặc cài mới cần kiểm tra lại các tham chiếu này. Với bản sao thử, cô lập cổng và filestore, tắt cron, SMTP và thanh toán ngoài trước khi vận hành.
5. Khởi động dịch vụ Odoo hoặc chạy Python của Odoo với `odoo-bin -c <file-cấu-hình>`. Mở `http://localhost:8069/web/login` nếu giữ cổng mặc định. Dùng tài khoản được cấp riêng.

## Thao tác theo vai trò

- **Nhân viên:** Mở đúng quầy và phiên POS, nhập PIN nếu có. Chọn bàn hoặc tạo đơn, chọn món và số lượng, xác nhận tổng tiền rồi thanh toán. Theo dõi đơn QR từ bàn trong POS. Dùng luồng hoàn của POS để liên kết đơn gốc. Đối chiếu tiền đếm trước khi đóng ca.
- **Quản lý:** Dùng **Sản phẩm** để quản lý danh mục và giá, **Công thức pha chế** để xem định mức, **Kho** để xem tồn và kiểm kê. Trong **Mua hàng**, xác nhận đơn mua, mở phiếu nhập và kiểm tra số lượng thực nhận trước khi xác nhận. Đối chiếu hóa đơn nhà cung cấp với đơn mua và phiếu nhập trước khi ghi sổ. Xem hóa đơn khách và báo cáo doanh thu theo phiên trong các menu tương ứng.
- **Khách:** Quét QR do quán cấp, kiểm tra tên quán và bàn, chọn **Đặt hàng ngay**, thêm món và đối chiếu số lượng, tổng tiền trước khi gửi. Trong demo chỉ dùng bàn QA đã chuẩn bị.

Khi bán một món có định mức phantom thuộc phạm vi UTH, Odoo tách món thành các dịch chuyển nguyên liệu và module ghi dấu món gốc. Khi hoàn, module dùng các dịch chuyển gốc đã hoàn tất, quy đổi đơn vị và giới hạn theo lượng còn được hoàn. Đơn cũ thiếu dấu vết xuất thành phần không tự cộng lại nguyên liệu.

## Vận hành QR Self Order qua HTTPS cố định

- Bộ QR chính thức dùng `https://uth-coffee.tail69ef59.ts.net`. QA dùng cùng hostname tại cổng `8443`. Dùng cửa sổ trình duyệt riêng cho QA khi kiểm thử song song do cookie có thể dùng chung hostname.
- Sau khi bật laptop, kết nối Wi-Fi có Internet và chờ Odoo, Caddy và Tailscale khởi động. Mở thử một QR trước khi demo. Điện thoại khách dùng camera và trình duyệt thông thường. Giữ nguyên tên thiết bị `uth-coffee` và tên tailnet để giữ địa chỉ đã in.
- Quản trị Odoo và POS nhân viên tiếp tục dùng địa chỉ nội bộ. Funnel chỉ chuyển tới Caddy trên loopback. Caddy mặc định từ chối các tuyến ngoài Self Order và các tài nguyên cần thiết.
- Bộ QR mới trên Desktop có tên `UTH_Coffee_QR_Fixed`. Mở `index.html` để chọn mã. Các tệp PNG riêng dùng để in.
- Bàn trong nhà mang số 1–12, bàn ngoài trời mang số 13–24. Số ngoài trời trước đây là 101–112 theo cùng thứ tự. Đợt đổi số giữ nguyên vị trí, định danh bàn và URL QR. Các mã đã in theo hostname cố định vẫn quét được, nhưng cần thay nhãn in nếu còn số cũ.
- Sau khi đồng bộ ngày 04/12/2026, người dùng xác nhận trực tiếp trên POS MAIN rằng bàn ngoài trời hiển thị 13–24, bố cục và màu trạng thái bàn giữ nguyên. POS lấy các thay đổi theo `write_date`. Khi lần ghi trực tiếp không cập nhật trường này, Odoo ORM được dùng để làm mới đúng 12 bản ghi và phát đồng bộ tới phiên đang mở.

## Vận hành QR Self Order trong mạng nội bộ

- Ưu tiên đặt **DHCP reservation** cho máy Odoo trên router Wi-Fi hoặc dùng một tên DNS nội bộ ổn định mà điện thoại khách phân giải được. Dùng cùng địa chỉ đó trong `web.base.url` và trên QR in tại bàn. Giữ `web.base.url.freeze=True` để lần đăng nhập quản trị qua địa chỉ khác không tự đổi URL gốc.
- Khi đổi IP, sao lưu `web.base.url`, `web.base.url.freeze` và các bản ghi `link.tracker` liên quan. Đối chiếu mã rút gọn từng bàn rồi cập nhật phần host của đích `/pos-self/<POS ID>`. Giữ nguyên mã rút gọn, định danh bàn và token. Sau đó in lại mọi QR chứa IP cũ. Đổi đích trên Odoo chỉ giúp những lượt quét đã tới được máy chủ.
- Trên dịch vụ Odoo dành riêng cho quán, có thể đặt `dbfilter = ^uth_coffee_test$` trong `odoo.conf` để QR công khai vào đúng database khi trình duyệt chưa có cookie. Sao lưu cấu hình và khởi động lại dịch vụ trong thời gian phù hợp. Bộ lọc áp dụng cho mọi yêu cầu web tới dịch vụ đó. Dùng dịch vụ và cổng riêng cho QA nếu cần truy cập đồng thời.
- Sau khi đổi cấu hình, mở QR bằng cửa sổ riêng tư và kiểm tra màn hình Self Order hiển thị đúng bàn. Quét lại ít nhất một mã ở mỗi khu vực bằng điện thoại thật trên cùng Wi-Fi. Odoo trả chuyển hướng 301 cho đường dẫn rút gọn, nên dùng cửa sổ riêng tư nếu trình duyệt còn nhớ đích cũ.

## Trình diễn và kết quả

Trên QA, trình diễn danh mục và định mức, quét QR tới giỏ, tiếp nhận đơn tại POS, thanh toán và xem xuất nguyên liệu. Dùng chứng từ QA đã kiểm để minh họa mua, nhập, hoàn, đối soát ca và xuất PDF. Không thao tác lên phiên hoặc đơn đang phục vụ trên database chính.

Kết quả cuối **30 ca, 29 PASS và 1 NOT RUN**. Ca PHONE đạt theo xác nhận điện thoại thật trên QA qua Cloudflare. Ngày 03/12/2026, người dùng kiểm tra bổ sung trên Android thật qua Wi-Fi nội bộ của MAIN (`uth_coffee_test`, `192.168.161.16:8069`). Self Order mở trực tiếp, hiển thị banner dọc, các hình thức phục vụ và danh sách món có ảnh, giá. Giỏ hàng có 1 bánh croissant, tổng 27.500 ₫. Kiểm tra LAN dừng ở giỏ hàng, trước bước gửi đơn và thanh toán. Kết quả này bổ sung vào ca PHONE hiện có.

PDF hóa đơn và báo cáo đã kiểm trên QA; database chính đã kiểm giao diện báo cáo và JSON-RPC. INTEGRATION chưa chạy, gồm thanh toán thật, webhook/đối soát, email thật và vận hành tunnel production. Các trường hợp hoàn đồng thời và phần dư làm tròn được ghi nhận trong rà soát kỹ thuật, chưa xác minh bằng giao dịch chuyên biệt.

## Xử lý sự cố thường gặp

| Dấu hiệu | Kiểm tra |
|---|---|
| Không thấy module | Kiểm tra thư mục cha trong addons_path và việc cập nhật danh sách Ứng dụng. |
| Có dữ liệu nhưng thiếu ảnh | Kiểm tra filestore đúng database, quyền đọc của Odoo và các attachment/ID dùng cho banner. |
| QR qua proxy hiện “Oops!” | Xem Console và Network. Trên QA lỗi từng do GET /website/translations bị chặn. Dùng cấu hình proxy QA đã kiểm, giữ chặn đường quản trị và không công khai database chính. |
| PDF không xuất | Kiểm tra wkhtmltopdf và PATH/bin_path của tiến trình dịch vụ. |
| Màn hình quản trị báo KeyError: 76 | Ghi lại RPC và log Odoo để đối chiếu nhóm quyền. Lỗi lịch sử không tái hiện trong lần kiểm có xác thực sau khởi động lại. |
