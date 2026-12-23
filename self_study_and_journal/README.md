# Góc tự học và ghi chú

Mỗi chủ đề có bản Markdown để chỉnh sửa và PDF cùng tên để đọc. Nội dung là ghi chú học tập; các liên hệ với FlowDesk chỉ mô tả thiết kế dự kiến. Không bao gồm Cloud hoặc DevOps.

## Bắt đầu

Đọc OOP và SOLID, sau đó chọn một pattern và chạy ví dụ. Python 3 là đủ; các ví dụ dùng `unittest` trong thư viện chuẩn. Bài nâng cao có lời giải tham khảo trong `03_design_patterns/bai_tap_nang_cao`.

## Danh mục

- [Clean code: viết để người khác đọc được](01_clean_code/clean_code.md) · [PDF](01_clean_code/clean_code.pdf)
- [Ôn OOP bằng Python](02_solid/oop_co_ban.md) · [PDF](02_solid/oop_co_ban.pdf)
- [SOLID: năm cách nhìn về thiết kế](02_solid/solid.md) · [PDF](02_solid/solid.pdf)
- [Strategy](03_design_patterns/01_strategy.md) · [PDF](03_design_patterns/01_strategy.pdf)
- [Factory Method](03_design_patterns/02_factory_method.md) · [PDF](03_design_patterns/02_factory_method.pdf)
- [Abstract Factory](03_design_patterns/03_abstract_factory.md) · [PDF](03_design_patterns/03_abstract_factory.pdf)
- [Builder](03_design_patterns/04_builder.md) · [PDF](03_design_patterns/04_builder.pdf)
- [Adapter](03_design_patterns/05_adapter.md) · [PDF](03_design_patterns/05_adapter.pdf)
- [Decorator](03_design_patterns/06_decorator.md) · [PDF](03_design_patterns/06_decorator.pdf)
- [Facade](03_design_patterns/07_facade.md) · [PDF](03_design_patterns/07_facade.pdf)
- [Observer](03_design_patterns/08_observer.md) · [PDF](03_design_patterns/08_observer.pdf)
- [State](03_design_patterns/09_state.md) · [PDF](03_design_patterns/09_state.pdf)
- [Command](03_design_patterns/10_command.md) · [PDF](03_design_patterns/10_command.pdf)
- [Chuẩn hóa dữ liệu](04_database_design/01_normalization.md) · [PDF](04_database_design/01_normalization.pdf)
- [Phi chuẩn hóa có kiểm soát](04_database_design/02_denormalization.md) · [PDF](04_database_design/02_denormalization.pdf)
- [Bảng fact và dimension](04_database_design/03_fact_and_dimensions.md) · [PDF](04_database_design/03_fact_and_dimensions.pdf)
- [OpenAPI: hợp đồng cho REST API](05_api_documents/openapi.md) · [PDF](05_api_documents/openapi.pdf)
- [Kiến trúc nhiều tầng](06_architecture_and_code_structure/01_n_tier.md) · [PDF](06_architecture_and_code_structure/01_n_tier.pdf)
- [Clean Architecture và cấu trúc mã](06_architecture_and_code_structure/02_clean_architecture.md) · [PDF](06_architecture_and_code_structure/02_clean_architecture.pdf)
- [Modular monolith](06_architecture_and_code_structure/03_modular_monolith.md) · [PDF](06_architecture_and_code_structure/03_modular_monolith.pdf)
- [Mô hình C4](07_architecture_document/01_c4_model.md) · [PDF](07_architecture_document/01_c4_model.pdf)
- [Sequence diagram](07_architecture_document/02_sequence_diagram.md) · [PDF](07_architecture_document/02_sequence_diagram.pdf)
- [ER diagram](07_architecture_document/03_er_diagram.md) · [PDF](07_architecture_document/03_er_diagram.pdf)
- [Tài liệu component frontend và backend](07_architecture_document/04_frontend_backend_components.md) · [PDF](07_architecture_document/04_frontend_backend_components.pdf)
- [State diagram](07_architecture_document/05_state_diagram.md) · [PDF](07_architecture_document/05_state_diagram.pdf)

## Tạo lại PDF

Cần Pandoc, MiKTeX `pdflatex`, Mermaid CLI (`mmdc`), cùng các gói tiếng Việt `vntex`, `babel-vietnamese`. Cài Mermaid CLI theo hướng dẫn chính thức tại https://github.com/mermaid-js/mermaid-cli. Đưa các lệnh vào PATH; nếu cần cấu hình trình duyệt, đặt biến `MERMAID_PUPPETEER_CONFIG` tới file cấu hình Puppeteer. Từ thư mục gốc repo, chạy `python self_study_and_journal/build_pdfs.py`. Script render khối Mermaid thành ảnh, dùng Pandoc chuyển Markdown và gọi pdfLaTeX; nếu MiKTeX báo thiếu gói, cho phép cài gói cần thiết.

Các sơ đồ nhỏ trong mục design patterns là minh họa cho bài học; không phải sơ đồ triển khai của dự án.
