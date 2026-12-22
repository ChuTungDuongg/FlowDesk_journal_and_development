# Kế hoạch phát triển trong 14 ngày

Bản nháp v0.1 · Chờ review · Một người thực hiện, mỗi ngày có 7 giờ tập trung.

## Công suất và trình tự

Quỹ thời gian là 14 × 7 = 98 giờ. D01 đến D10 dùng 70 giờ để chốt thiết kế và tích hợp. D11 đến D13 dành 21 giờ cho kiểm thử, sửa lỗi và tài liệu. D14 có 2 giờ diễn tập và 5 giờ dự phòng. Tổng công việc dự kiến là 93 giờ trước dự phòng. Chưa có số đo tốc độ phát triển thực tế.

Mỗi ngày thực hiện các bước theo thứ tự ghi trong bảng, kể cả phần thử ngay sau khi có đầu ra. Có thể viết trước ví dụ kiểm thử, câu hỏi Copilot và hợp đồng giả từ D01 vì các phần này chỉ cần [PRD](02-prd.md) và [OpenAPI](api/openapi.yaml). Khởi động thử kho lịch sử từ D02 để phát hiện lỗi phụ thuộc trước khi làm giao diện.

### D01 đến D06 · Xác nhận dữ liệu và phép tính

| Ngày và yêu cầu | Đầu vào và công việc theo giờ | Bàn giao và nghiệm thu | Nếu thiếu giờ |
| --- | --- | --- | --- |
| D01 FR-01, FR-06 | PRD và bộ chuẩn. Chốt mẫu số 2h, rà quyền và API 3h, viết ca biên 2h. | Bảng quyết định và kết quả tay khớp TC-06, TC-07. | Giữ một kịch bản P8 và P4. |
| D02 NFR-01, FR-05 | Tệp UCI và ADR. Đối soát 2h, thử Compose và đọc snapshot 3h, kiểm tra mốc đặc trưng 2h. | Đọc lại đúng lô, nhận diện dòng có đáp án tương lai. | Thu nhỏ lô thử, giữ ca thiếu giờ. |
| D03 FR-01, FR-04 | Quy tắc nhập. Chuẩn hóa và ghi lịch sử 3h, tạo phiên và xác thực 2h, thử quyền và lỗi nhập 2h. | Phiên READY có đủ nguồn và từ chối sai quyền. | Dùng ít hồ sơ giả lập hơn. |
| D04 FR-02, NFR-01 | Lô đã chốt. Làm đồng hồ và lệnh 2h, nối outbox với Kafka 3h, thử lặp và Pause 2h. | Worker tiếp tục đúng vị trí sau khi dừng. | Giữ hệ số 1. |
| D05 FR-03, FR-04 | Sự kiện đã phát. Ghi trạng thái 2h, nối dashboard và lịch sử 3h, thử trùng và Reset 2h. | IT-003 chưa lộ kết quả ở giờ thứ năm. | Hoãn FR-09. |
| D06 FR-06, NFR-01 | Snapshot và bảng chuẩn. Viết quy tắc 2h, lưu và đọc so sánh 3h, kiểm tra dữ liệu rỗng và biên 2h. | TC-06, TC-07 đúng ở hai vị trí phát. | Dùng bảng kết quả đơn giản. |

<!-- page -->
### D07 đến D10 · Tích hợp và đóng phạm vi

| Ngày và yêu cầu | Đầu vào và công việc theo giờ | Bàn giao và nghiệm thu | Nếu thiếu giờ |
| --- | --- | --- | --- |
| D07 FR-05, NFR-05 | IT công khai. Chia tập và lập baseline 2h, huấn luyện và khóa ngưỡng 3h, nối worker và thử thiếu điểm 2h. | Một mô hình P8 có phiên bản, ba tập không giao mã. | Giảm số đặc trưng, giữ tập test kín. |
| D08 FR-07, NFR-02 | Kết quả D06 và D07. Nối công cụ đọc 2h, LLM và kiểm chứng số 3h, thử từ chối và lỗi 2h. | Câu trả lời có nguồn, yêu cầu ghi bị chặn. | Bỏ gợi ý câu hỏi trên màn hình. |
| D09 FR-02, FR-03, FR-04 | API trạng thái. Làm điều khiển 2h, danh sách và hồ sơ 3h, thử WebSocket và kết nối lại 2h. | Mở được cảnh báo từ dashboard và khôi phục sau ngắt mạng. | Bỏ biểu đồ phụ. |
| D10 FR-05, FR-06, FR-07 | Luồng D09. Hiển thị dự báo 2h, ghép so sánh và Copilot 3h, chạy thử từ đầu 2h. | Một lượt Manager đầy đủ. Đóng phạm vi cuối ngày. | Cắt FR-08 và FR-09 nếu còn. |

### D11 đến D14 · Nghiệm thu

| Ngày và yêu cầu | Đầu vào và công việc theo giờ | Bàn giao và nghiệm thu | Nếu thiếu giờ |
| --- | --- | --- | --- |
| D11 NFR-01, NFR-02 | Bản đã khóa. Thử lỗi kho và thứ tự 3h, thử quyền 2h, sửa và chạy lại 2h. | Bằng chứng phục hồi và cô lập phiên. | Ưu tiên lỗi sai số, sai quyền. |
| D12 NFR-03, NFR-04, NFR-05 | Mô hình đã khóa. Đánh giá test 2h, chạy bộ hỏi 2h, đo trễ 2h, tổng hợp 1h. | Báo cáo có mẫu số, phiên bản và chi phí quan sát được. | Giảm đo bổ sung, ghi rõ ca chưa chạy. |
| D13 FR-01 đến FR-07 | Báo cáo lỗi. Sửa 3h, hồi quy 2h, thử hướng dẫn từ máy sạch 2h. | Kịch bản lặp lại được, cập nhật trạng thái từng ca. | Chỉ sửa lỗi chặn demo. |
| D14 NFR-01, NFR-05 | Bản ứng viên. Diễn tập và đối chiếu 2h, dự phòng sửa và thử lại 5h. | Chốt danh sách đạt, chưa đạt và giới hạn trình bày. | Thu ngắn lời dẫn, giữ bằng chứng. |

<!-- page -->
## Khi tiến độ lệch kế hoạch

Nếu cuối D02 chưa đọc được snapshot hoặc D04 chưa phát lại được một hồ sơ, bỏ FR-09 trước, kế đến FR-08 và gợi ý câu hỏi. Các mục Should không có ngân sách riêng. Chỉ thực hiện khi công việc Must trong ngày đã đạt. Đến D06 nếu số tổng lệch thì sửa đường dữ liệu trước khi tích hợp AI.

Nếu cuối D10 vẫn thiếu một bước bắt buộc, ước lượng lại phần còn thiếu cùng số giờ sửa lỗi. Khi phần vượt quá 5 giờ dự phòng, mentor cần chọn kéo dài thời gian hay chấp nhận xem bản trình diễn chưa đạt MVP. Không tính một câu trả lời dựng sẵn là kết quả LLM. Giữ nguyên trạng thái NOT RUN ở phần chưa thử.

## Bài tập trong buổi review

Dành khoảng 15 phút để kiểm tra xem hai người có hiểu cùng một quy tắc hay không. Đầu vào là [sáu hồ sơ chuẩn](02-prd.md#bộ-chuẩn-demo-v1) đã gom theo mã và hai giới hạn tính bằng giây. Đề nghị viết một hàm thuần so sánh hai chính sách. Hàm trả số hợp lệ, số loại theo lý do, số đạt và tỷ lệ của từng mốc, chênh lệch điểm phần trăm cùng mã đổi kết quả. Hàm giữ nguyên đầu vào và không đọc đồng hồ hệ thống.

Trong 5 phút đầu, giải thích vì sao IT-002 và IT-004 nằm đúng ranh giới. Dùng 6 phút tiếp theo để viết hàm và 4 phút còn lại để kiểm thử. Đây là đặc tả bài tập cho buổi gặp.

| Ca thử đơn vị | Kết quả cần giải thích |
| --- | --- |
| Sáu hồ sơ chuẩn | 5 hợp lệ, 4 và 2 đạt, âm 40 điểm phần trăm, IT-003 và IT-004 đổi kết quả. |
| Chỉ IT-006 | Một unfinished, NO_DATA và tỷ lệ null. |
| 14.400 rồi 14.401 giây | Đúng 4 giờ vẫn đạt P4, thêm một giây chỉ đạt P8. |
| Đã giải quyết nhưng thiếu mốc hoặc khoảng âm | Mỗi hồ sơ tăng invalidTime một lần. |
| Đảo thứ tự đầu vào | Tổng và tập mã thay đổi giữ nguyên. |

Đối chiếu với [kế hoạch kiểm thử](05-test-and-ai-evaluation.md) trước khi xác nhận cách hiểu.
