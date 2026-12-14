# Rà soát cuối trước bàn giao UTH Coffee

**Kết luận.** Có thể chuẩn bị bàn giao theo hiện trạng bằng bản sao database và filestore đồng bộ cùng phiên bản module. Chưa có lý do để refactor nghiệp vụ kho hoặc thay quyền theo kết quả rà soát này. Nếu cần cài mới hoặc đổi tên database, cần xử lý các phụ thuộc môi trường nêu dưới đây. Giai đoạn này chỉ đọc và ghi tài liệu. Không chạy thử giao dịch hoặc thay đổi dữ liệu QA.

## Kết quả kiểm thử

- **29 PASS, 0 FAIL, 0 BLOCKED, 1 NOT RUN.** PHONE đạt theo xác nhận thử lại của người dùng trên điện thoại thật. Log vẫn chứa lần đầu lỗi 403 ở tuyến bản dịch và lần kiểm tra lại bằng trình duyệt mô phỏng.
- **Bổ sung PHONE trên MAIN qua LAN (03/12/2026).** Android thật kiểm tra đến giỏ hàng, 1 bánh croissant tổng 27.500 ₫. Ca PHONE trước đó trên QA qua Cloudflare đã có kết quả riêng. [Minh chứng và phạm vi](TEST_RESULTS.md#kiểm-tra-bổ-sung-android-thật-trên-main-qua-lan--03122026)
- **INTEGRATION chưa chạy.** Phạm vi còn lại là thanh toán trực tuyến với nhà cung cấp thật, webhook và đối soát, gửi nhận email thật và vận hành tunnel công khai production. Tunnel QA cho PHONE chỉ chứng minh truy cập Self Order trong phạm vi ca đó.
- **PDF đã đạt trên QA.** Đã xuất hóa đơn khách hàng, hóa đơn nhà cung cấp và báo cáo phiên QA #11. **Database chính chưa xác minh xuất PDF.** MAIN trên database chính đã xác minh màn hình báo cáo và phản hồi JSON-RPC.

## Khả năng triển khai

| Vị trí | Hiện trạng và điều kiện giữ nguyên | Phương án tối thiểu khi cần chuyển môi trường |
|---|---|---|
| views/self_order_index.xml dòng 5 | Lớp branding chỉ gắn trên uth_coffee_test với pos.config ID 1. Phục hồi toàn bộ DB và filestore dưới cùng tên, giữ đúng ID quầy và phiên bản module. QA từng phải đổi điều kiện ngay trên bản sao. | Dùng một tham chiếu ổn định được cấu hình cho quầy, hoặc cờ bật branding trên pos.config nếu phải hỗ trợ nhiều bản cài. Tránh bỏ cả hai điều kiện và áp branding cho mọi POS trong cùng database. Phương án này đòi hỏi cập nhật cấu hình và kiểm thử lại QWeb, route và bundle. |
| static/src/self_order/landing_page.js dòng 6–10 | 926, 927, 928 trỏ tới ba ảnh dọc trong module. ID ảnh từ dữ liệu Self Order phải khớp với DB phục hồi. Giữ cả filestore ảnh gốc và các WebP. | Thay bảng ánh xạ ID số bằng tham chiếu ảnh ổn định cấu hình theo POS, chẳng hạn XML ID trên bản ghi attachment đã được gắn định danh và bảng ánh xạ xuất từ server. Giữ fallback ảnh gốc. Tránh dùng vị trí ảnh trong carousel vì đổi thứ tự sẽ ghép nhầm ảnh. |
| scripts/quick_tunnel.ps1 và Caddyfile demo | Ghi cứng thư mục Odoo Windows và đường dẫn tới python, odoo-bin, odoo.conf, thư mục công cụ dưới backups, database/filter, cặp cổng 18069/18070 và tuyến /pos-self/1. Kiểm tra cả đăng nhập backend qua URL công khai. | Giữ như tài liệu kỹ thuật nội bộ. Nếu cần dùng lại, tham số hóa thư mục cài, đường dẫn cấu hình QA và binary, DB, cổng, POS ID, thư mục log/state. Dùng proxy danh sách cho phép Self Order QA, giữ chặn quản trị. Không dùng cấu hình demo với database chính làm production công khai. |

Nếu phục hồi trên máy khác, kiểm tra đường dẫn addons và PDF renderer, tên DB, công ty VND, POS ID 1, sàn/bàn, phương thức tiền mặt, quyền người dùng, định mức và tập banner. Phục hồi DB cùng filestore tại cùng mốc và chạy smoke test trong bản sao trước khi bàn giao. Cài mới từ module không tự tái tạo toàn bộ các bản ghi cấu hình.

## Logic hoàn nguyên liệu

- **Mẫu số bằng 0.** Dòng 67–69 chỉ chạy phép chia khi có dịch chuyển xuất đã hoàn tất, gắn đúng món trên đơn gốc. Nếu đơn gốc vẫn có ít nhất một dòng cùng món với số lượng dương thì sold_qty dương theo cách lọc hiện tại. Với đơn thiếu xuất lịch sử hoặc dòng âm không liên kết, luồng hiện hành không tạo hoàn thành phần từ đó. Tuy nhiên, điều kiện có dịch chuyển xuất chưa tự bảo đảm còn dòng bán dương nếu dữ liệu lịch sử đã bị nhập hoặc sửa lệch. Khi đó có thể chia cho 0. Chưa có tái hiện trên chứng từ QA đã kiểm. Nếu xuất hiện dữ liệu lệch, ưu tiên kiểm tra mẫu số và báo lỗi nghiệp vụ rõ ràng, tránh bỏ qua âm thầm một lượt hoàn.
- **Hoàn từng phần nhiều lần.** Mã trừ các dịch chuyển hoàn chưa hủy trước khi giới hạn phần còn lại, sau đó quy đổi UoM với round=False và làm tròn lượng mới. Odoo đang dùng độ chính xác Product Unit 3 chữ số. Làm tròn theo từng lượt có thể mất phần dư, chẳng hạn chia 0,100 thành ba lượt bằng nhau có thể cho 0,033 mỗi lượt và cộng thành 0,099. Giới hạn còn lại ngăn cộng vượt trong điều kiện tuần tự có số dự trữ biểu diễn được ở độ chính xác đó. Ca QA hoàn đơn đã chạy và script kỹ thuật có ca hoàn một phần và đồng bộ lại cùng UUID. Chưa chạy hoàn nối tiếp đến khi đủ toàn bộ và chưa xác minh trường hợp phần dư chia lẻ trên chứng từ thật.
- **Nhiều dòng cùng món.** Mẫu số gộp tất cả dòng dương của cùng món trong đơn gốc và phân bổ theo tỷ lệ trên các dịch chuyển gốc. Cách tính hợp lý khi các dòng cùng SKU có cùng công thức. Nếu hạch toán cần truy về từng dòng với lượng xuất khác nhau, phép phân bổ theo món không đủ chi tiết. Chưa tái hiện tình huống đó trên dữ liệu hiện có.
- **Hoàn đồng thời.** Module đọc phần còn lại trước khi tạo dịch chuyển mới và không có khóa rõ ràng quanh đoạn đọc/tính/tạo. Hai giao dịch có thể cùng nhìn thấy một mức còn lại. Core POS có kiểm tra số lượng hoàn, song đoạn đã rà soát chưa chứng minh toàn bộ chu kỳ hoàn thành phần được tuần tự hóa. Không kết luận có lỗi sản xuất từ phân tích tĩnh. Chỉ chạy ca song song trên bản QA sau khi được duyệt. Nếu tái hiện, khóa phạm vi nhỏ trên dòng/dịch chuyển gốc và đọc lại lượng đã hoàn trước khi ghi.
- **RECIPE_CODES.** Tám mã trong mã nguồn khớp tám định mức phantom UTH tìm thấy ở QA. Giữ nguyên phạm vi. Mỗi món mới cần đối chiếu mã định mức, POS và hành vi hoàn dữ liệu lịch sử trước khi đưa vào tập.

## Quyền ORM trên QA

Thực hiện bằng tài khoản nhân viên và quản lý thực tế của QA, đều có superuser=False, không sudo. Đọc trường thật qua ORM và gọi check_access cùng kiểm tra quyền trường cho thao tác ghi trong giao dịch PostgreSQL READ ONLY. Quyền ghi dưới đây là kết quả ACL, record rule và quyền trường trên bản ghi được chọn. Trạng thái chứng từ đã ghi sổ và các kiểm tra của phương thức nghiệp vụ có thể áp thêm ràng buộc. Không gửi lệnh write.

| Phạm vi | Nhân viên đọc / ghi | Quản lý đọc / ghi |
|---|---|---|
| Giá bán mẫu trên product.template và product.product | Có / Không | Có / Có |
| Định mức và dòng nguyên liệu | Có / Không | Có / Có |
| Số lượng kiểm kê trên stock.quant | Có / Không | Có / Có |
| Phiếu nhập và dịch chuyển của đơn mua | Không / Không | Có / Có |
| Phiếu xuất phát sinh từ POS | Có / Có | Có / Có |
| Đơn mua và dòng đơn mua | Không / Không | Có / Có |
| Hóa đơn nhà cung cấp và dòng hóa đơn | Không / Không | Có / Có |

Quyền ghi phiếu POS hiện có phù hợp với luồng tổ hợp Stock/POS đã triển khai, nhưng phép thử chỉ phản ánh bản ghi và trường đã chọn. Giữ quyền hiện tại. Nếu muốn giới hạn chỉnh tay phiếu POS, cần xác định thao tác cụ thể và chứng minh bán/hoàn vẫn hoạt động dưới tài khoản nhân viên trước khi đổi rule. [Log ORM](logs/handover-acl-readonly.txt) · Script kiểm tra [lưu nội bộ]

## Danh sách đề xuất và mức độ cần thiết

| Đề xuất | Lý do | Rủi ro và mức độ |
|---|---|---|
| Đóng gói runtime theo danh sách tệp được phép | Tách addon vận hành khỏi công cụ seed, verify, tunnel và hồ sơ QA. Giữ toàn bộ static đang dùng. | **Cần khi đóng gói.** Có thể bỏ .gitkeep trong bản sao đóng gói. Loại cache, .pyc, backup cũ, log tạm, dữ liệu nhạy cảm. Giữ script và QA trong hồ sơ kỹ thuật có kiểm soát. |
| Giữ branding hiện tại khi bàn giao bản phục hồi | Tránh thêm thay đổi trước nghiệm thu. | **Giữ theo điều kiện triển khai.** Nếu đổi tên DB hoặc cài mới, các tham chiếu branding cần được xử lý và kiểm thử. |
| Thay hardcode branding bằng cấu hình ổn định | Hỗ trợ cài mới, chuyển DB hoặc nhiều quầy. | **Có điều kiện.** Thay context hoặc dữ liệu cấu hình ảnh có thể làm mất branding hoặc gắn nhầm. Chỉ cần nếu mô hình bàn giao đòi hỏi. |
| Đưa tunnel demo vào hồ sơ kỹ thuật, không dùng với database chính | Script công khai trang login và gắn với máy hiện tại. | **Cần về phạm vi vận hành.** Nếu tái dùng cho QA, tham số hóa và xác nhận danh sách tuyến được mở. |
| Kiểm tra hồi quy hoàn lặp, làm tròn, nhiều dòng và đồng thời trước mọi bản vá kho | Phân biệt nguy cơ đọc từ mã và lỗi đã tái hiện. | **Chỉ triển khai thay đổi khi có lỗi hoặc yêu cầu rõ.** Guard, đổi công thức làm tròn hoặc thêm khóa đều có thể đổi kết quả hoàn. Giữ RECIPE_CODES hiện tại. |
| Giữ hai mục phiếu nhập | Kho → Phiếu nhập và Mua hàng → Phiếu nhập kho cùng mở stock.action_picking_tree_incoming cho quản lý. Hai đường vào phù hợp ngữ cảnh tồn kho và mua hàng, cùng một nghiệp vụ. | **Giữ nguyên.** Chỉ bỏ một lối nếu người dùng xác nhận dư thừa. Cả hai hiện mở cùng danh sách, không giới hạn riêng phiếu mua. |
| Giữ dependencies khai báo | POS/Restaurant/Self Order và POS/MRP/Stock phục vụ bán và hoàn. Purchase/Purchase Stock phục vụ nhận hàng. Account, Contacts, Product và MRP phục vụ menu, nhóm, đối tượng và công thức. | **Giữ nguyên.** Có phụ thuộc được kéo gián tiếp, nhưng giảm danh sách có thể làm thay đổi thứ tự cài, làm thiếu XML ID hoặc hành vi. Chỉ cân nhắc sau cài sạch và kiểm thử hồi quy trên QA được duyệt. |

Rà soát này chưa tạo gói runtime mới và chưa áp dụng thay đổi nghiệp vụ. Gói Code Review đã gửi là bản chụp tại thời điểm review, còn số liệu mới nhất nằm trong hồ sơ QA.
