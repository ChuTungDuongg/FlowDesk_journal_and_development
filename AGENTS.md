# Quy ước phát triển FlowDesk

Bản nháp v0.1 · Chờ review

## Trước khi sửa

Đọc yêu cầu hiện hành, [README](README.md), [PRD](docs/02-prd.md), [kiến trúc](docs/03-architecture.md), [hợp đồng REST](docs/api/openapi.yaml) và [ca kiểm thử](docs/05-test-and-ai-evaluation.md) liên quan. Đối chiếu [kế hoạch](docs/04-implementation-plan.md) và [triển khai](docs/06-deployment.md) khi thay đổi phụ thuộc. Nếu tài liệu mâu thuẫn, ghi quyết định và cập nhật nguồn chính cùng lượt.

Giữ phạm vi một tổ chức giả lập, ba phòng, một luồng Manager và bốn vai trò cố định. Tách phát lại khỏi chấm lịch sử. P8 và P4 dùng cùng tập hồ sơ. AI chỉ đọc, mọi số có nguồn. Chỉ triển khai phần được giao trong lượt phát triển hiện tại.

## Khi phát triển

- Identity kiểm tra quyền. Simulation sở hữu lần chạy. Requests quản lý hồ sơ. Policy tính SLA. Intelligence tổng hợp và dự báo. Copilot chỉ gọi công cụ đã cho phép.
- Dùng kiểu rõ ràng, tên miền thống nhất, UTC và đơn vị trong tên trường. Kiểm tra đầu vào tại biên. Tách I/O khỏi phép tính, ghi lỗi có mã truy vết. Dùng giao diện nhỏ và chỉ áp dụng mẫu thiết kế khi có lý do cụ thể.
- Khi đổi hành vi, sửa FR, AC, schema, ví dụ, operationId và TC liên quan. Cập nhật sơ đồ, biên dịch lại PDF bằng pdfLaTeX, render Mermaid và mở kiểm tra dấu, liên kết, ngắt trang.
- Đọc lại mã do AI đề xuất, kiểm tra phụ thuộc và thử ca lỗi. Giữ secret, tệp nguồn, dữ liệu cá nhân, bộ dữ liệu và log thô ngoài Git. Ghi nguồn, giấy phép, phiên bản và nhãn giả lập.

## Kiểm tra và bàn giao

Các lệnh Git khả dụng tại thư mục gốc gồm `git status --short --branch`, `git diff --check`, `git diff --cached --check` và `git diff --cached --stat`. Kiểm tra riêng tệp mới. Khi có openapi-spec-validator trong môi trường tạm, chạy `python -m openapi_spec_validator docs/api/openapi.yaml`. Công cụ này chưa được đóng gói trong repo.

Lệnh chạy ứng dụng và kiểm thử tự động là dự kiến. Chỉ dùng khi mã, cấu hình và phụ thuộc tương ứng đã có. Báo NOT RUN cho phần chưa chạy. Một thay đổi hoàn thành khi đã kiểm tra ca chính, ca lỗi, tương thích dữ liệu cũ và tài liệu liên quan, hoặc nêu rõ phần còn bị chặn.

Kiểm tra remote, nhánh và HEAD trước khi sửa. Giữ thay đổi có sẵn của người khác, chỉ stage đúng phạm vi. Dùng commit ngắn mô tả mục đích và tuân theo chỉ dẫn Git của từng nhiệm vụ. Báo tệp đã sửa, kiểm tra thực tế, giới hạn và quyết định còn mở.
