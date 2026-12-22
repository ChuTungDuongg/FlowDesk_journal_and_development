# FlowDesk | Trao đổi với mentor

Bản nháp v0.1 · Chờ review · [Đề xuất dự án](FlowDesk-Project-Proposal.pdf)

## Mở đầu khoảng 20 giây

Một nhân viên báo lỗi máy tính lúc tám giờ sáng. Hai giờ chiều, máy mới dùng lại được. Nếu bộ phận IT hẹn xử lý trong tám tiếng thì họ đã giữ lời. Nhưng nếu lần tới chỉ hẹn bốn tiếng, có bao nhiêu việc như thế sẽ trễ?

## Phần trình bày tiếp theo

FlowDesk giúp người quản lý dịch vụ nội bộ cân nhắc câu hỏi đó. Thời hạn xử lý đã cam kết là một phần của thỏa thuận mức dịch vụ, thường gọi là SLA.

Trong buổi demo, tôi dự định cho chạy lại nhật ký để người quản lý xem ba phòng đang còn bao nhiêu việc. Khi thấy cảnh báo, họ có thể dừng lại, mở yêu cầu IT và xem lúc ấy bộ phận xử lý đã biết những gì.

Tiếp theo, người quản lý thử thời hạn mới trên một kỳ đã kết thúc. Để dễ hình dung, giả sử có sáu yêu cầu, trong đó một việc vẫn đang làm. Trong năm việc đã xong, bốn việc đạt hạn tám tiếng. Nếu áp dụng mốc bốn tiếng, chỉ còn hai việc đạt. Hai trường hợp đổi kết quả mất sáu và tám tiếng.

Người quản lý có thể hỏi Copilot vì sao tỷ lệ giảm rồi mở từng hồ sơ để kiểm tra. Tôi muốn thử xem khi cần tìm lý do, họ có mất ít thời gian hơn so với khi tra bảng tính không. Quyết định cuối cùng vẫn thuộc về người quản lý.

## Ba điều muốn xin ý kiến

1. Để minh họa, ta có thể tính cả thời gian chờ và dừng ở lúc giải quyết không?
2. Với cảnh báo IT, nên ưu tiên tránh bỏ sót hay tránh báo nhầm?
3. Quỹ 98 giờ trong 14 ngày và mốc chốt tính năng cuối ngày thứ mười có khả thi không?

## Khi mentor hỏi thêm

- **Công cụ khác đã làm được gì?** ServiceNow đã có chức năng phát lại SLA. Giá trị của việc đối chiếu cả kỳ rồi mở từng hồ sơ vẫn cần kiểm chứng. [Đối chiếu](01-proposal.md#nhu-cầu-và-các-công-cụ-gần-nhất) và [phạm vi](02-prd.md#mục-tiêu-và-phạm-vi).
- **Dữ liệu ở đâu?** Đã kiểm tra nhật ký IT ẩn danh của UCI. Nhân sự và hành chính sẽ dùng dữ liệu giả lập có nhãn. [Nguồn](03-architecture.md#dữ-liệu-và-nguồn-gốc) và [kiểm tra](05-test-and-ai-evaluation.md#dữ-liệu-đầu-vào).
- **Vì sao cần AI?** Quy tắc đủ để tính tỷ lệ. AI được đề xuất để cảnh báo sớm và giải thích theo bằng chứng. [Dự báo](03-architecture.md#dự-báo-it) và [đánh giá](05-test-and-ai-evaluation.md#đánh-giá-dự-báo).
- **Kết quả nói lên điều gì?** Cùng diễn biến, chỉ đổi cách đánh giá. Chưa thể suy ra năng suất sẽ tăng. [Quy tắc](02-prd.md#quy-tắc-tính) và [ca biên](05-test-and-ai-evaluation.md#tính-đúng-và-khả-năng-phục-hồi).
- **Mười bốn ngày có đủ không?** Đây là ước lượng cho một luồng Manager. Nếu trễ, cắt biểu đồ phụ rồi đến tùy chỉnh tốc độ. [Kế hoạch](04-implementation-plan.md) và [điều kiện demo](05-test-and-ai-evaluation.md#điều-kiện-trình-diễn).
