# Luyện Design Patterns cho bài thi code giấy

Có **30 bài điền chỗ trống**, gồm **10 pattern × 3 tình huống**. Mỗi bài có hợp đồng, quan hệ giữa lớp, hàm còn thiếu và output mong đợi. Viết tay trước, sau đó mới gõ và chạy.

## Bắt đầu

1. In [de_in.pdf](de_in.pdf) hoặc đọc [DE_BAI.md](DE_BAI.md).
2. Chọn file trong thư mục pattern. Mỗi dấu ... có TODO B1, B2... là chỗ cần thay.
3. Hoàn thiện bài rồi chạy bằng Run Python File hoặc F5.
4. Đối chiếu output trong đề. Xem [GOI_Y.md](GOI_Y.md) khi cần và mở dap_an sau cùng.

[PDF đáp án ở root repo](../../DAP_AN.pdf) chứa đáp án từng ô và output của cả 30 bài. Mã hoàn chỉnh vẫn nằm riêng trong dap_an.

File chưa điền có thể báo lỗi hoặc chưa chạy được. Đó là phần còn thiếu của đề.

| Pattern | Bài 1 | Bài 2 | Bài 3 |
|---|---|---|---|
| Strategy | Thanh toán | Giảm giá | Phí giao hàng |
| Factory Method | Vận chuyển | Đọc tài liệu | Thông báo |
| Abstract Factory | Giao diện | Thực đơn | Bộ báo cáo |
| Builder | Bữa ăn | Báo cáo | Máy tính |
| Adapter | Máy in | Đơn vị nhiệt độ | Dạng dữ liệu |
| Decorator | Cà phê | Định dạng chữ | Nhãn và chân trang |
| Facade | Rạp phim | Đơn hàng | Xuất tài liệu |
| Observer | Tin tức | Thời tiết | Giá sản phẩm |
| State | Tài liệu | Cửa | Tác vụ |
| Command | Văn bản | Bộ đếm | Đèn giả lập |

## Cách ôn sát thi giấy

Mỗi bài khoảng 10–15 phút: 2 phút đọc và vẽ vai trò, 5–8 phút điền tay, phần còn lại trace output và giải thích. Luân phiên ba bối cảnh của cùng pattern rồi trộn các pattern dễ nhầm.

Tự trả lời: ai sở hữu đối tượng, ai chọn thuật toán hoặc chuyển trạng thái, khi thêm loại mới phải sửa đâu? Phân biệt Strategy với State, Factory Method với Abstract Factory, Adapter với Facade và Decorator với kế thừa.

## IntelliSense trong VS Code

Workspace bật gợi ý biến/hàm, kiểu dữ liệu, auto-import và chữ ký hàm với Python, Pylance và Ruff.

- Ctrl+Space: mở danh sách gợi ý.
- Ctrl+Shift+Space: xem tham số hàm.
- F12: tới định nghĩa.
- F5: chạy file hiện tại bằng Python debugger.
- [00_intellisense.py](00_intellisense.py): thử gợi ý với biến sample.

Các ví dụ chỉ dùng thư viện chuẩn Python, không gọi API hoặc dịch vụ trả phí.

## Đáp án và bản in

Đáp án Python nằm trong dap_an với cùng đường dẫn bài. Chạy python dap_an/verify_answers.py để kiểm lời giải tham khảo; công cụ không ghi đè bài của bạn.

Đề PDF được dựng bằng pdfLaTeX. Công cụ dựng tại dap_an/build_paper.py, nhận --pdflatex nếu executable chưa có trên PATH.

Công cụ dap_an/build_answers.py dựng DAP_AN.pdf tại root repo từ cùng dữ liệu bài tập. Hai bản đề và đáp án dùng chung thứ tự bài, tên tình huống và mã ô B1, B2...
