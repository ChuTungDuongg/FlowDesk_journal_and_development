# FlowDesk

Bản nháp v0.1 · Chờ review · Dự án đang ở giai đoạn thiết kế

Một yêu cầu IT mất sáu tiếng để giải quyết. Với lời hẹn tám tiếng, nhân viên được hỗ trợ đúng hạn. Nếu rút lời hẹn xuống bốn tiếng, còn bao nhiêu yêu cầu từng được tính là đúng hạn sẽ chuyển thành trễ?

FlowDesk là trợ lý AI cho người quản lý dịch vụ nội bộ. Bản thử nghiệm dự kiến cho phép người quản lý theo dõi việc còn mở, xem cảnh báo IT và thử một thời hạn mới trên lịch sử đã chốt. Copilot dẫn lại dữ liệu để người quản lý tự kiểm tra và quyết định.

## Buổi trình diễn dự kiến

Một người phát triển trong 14 ngày cho một tổ chức giả lập. IT dùng nhật ký công khai đã ẩn danh. Nhân sự và hành chính dùng dữ liệu giả lập có nhãn. Cả ba phòng dùng một quy trình. Trong bốn vai trò, chỉ Manager đăng nhập để trình diễn.

Manager bắt đầu phát lại, dừng khi thấy cảnh báo, xem dòng thời gian rồi so sánh hai thời hạn trên cùng một kỳ. Ở ví dụ minh họa riêng, 5 trong 6 yêu cầu đã giải quyết. Tỷ lệ đạt giảm từ 80% xuống 40% vì hai hồ sơ đổi kết quả. Cách tính này chưa dự báo tác động đến năng suất.

## Thứ tự đọc

| Tài liệu | Câu hỏi chính | Bản in |
| --- | --- | --- |
| [Mở đầu buổi gặp](docs/00-mentor-review.md) | Trình bày trong hai phút và xin ý kiến gì? | [PDF](docs/pdf/00-mentor-review.pdf) |
| [Đề xuất dự án](docs/01-proposal.md) | Vì sao cần thử, đã có bằng chứng nào? | [PDF](docs/FlowDesk-Project-Proposal.pdf) |
| [Yêu cầu sản phẩm](docs/02-prd.md) | Ai được làm gì, cách tính và giới hạn MVP? | [PDF](docs/pdf/02-prd.pdf) |
| [Kiến trúc](docs/03-architecture.md) | Dữ liệu, dự báo và lời giải thích đến từ đâu? | [PDF](docs/pdf/03-architecture.pdf) |
| [Kế hoạch 14 ngày](docs/04-implementation-plan.md) | Mỗi ngày bàn giao gì, cắt phần nào nếu trễ? | [PDF](docs/pdf/04-implementation-plan.pdf) |
| [Kiểm thử và AI](docs/05-test-and-ai-evaluation.md) | Cần bằng chứng nào để nghiệm thu? | [PDF](docs/pdf/05-test-and-ai-evaluation.pdf) |
| [Triển khai dự kiến](docs/06-deployment.md) | Cách chuẩn bị và phục hồi môi trường máy đơn? | [PDF](docs/pdf/06-deployment.pdf) |
| [Quy ước phát triển](AGENTS.md) | Cập nhật mã và tài liệu thế nào? | [PDF](docs/pdf/AGENTS.pdf) |

Mở [hợp đồng REST OpenAPI 3.1](docs/api/openapi.yaml) khi đối chiếu ví dụ với PRD. Kênh WebSocket nằm trong [kiến trúc](docs/03-architecture.md#kênh-websocket). [Bản in trang tổng quan](docs/pdf/README.pdf).

## Chạy ứng dụng

Dự kiến, chưa chạy được ở phiên bản tài liệu. Hiện có thể đọc Markdown, sơ đồ Mermaid, PDF và hợp đồng API. Các ca kiểm thử phần mềm đều ở trạng thái NOT RUN.
