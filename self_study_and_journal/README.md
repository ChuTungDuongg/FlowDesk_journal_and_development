# Góc tự học và ghi chú

Mỗi chủ đề có bản Markdown để chỉnh sửa và PDF cùng tên để đọc. Nội dung là ghi chú học tập; các liên hệ với FlowDesk chỉ mô tả thiết kế dự kiến. Không bao gồm Cloud hoặc DevOps.

## Cách học để vấn đáp

Mỗi lượt học: kể tình huống đời thực → vẽ ASCII → gọi tên class và hợp đồng → trace self qua từng method → viết lại code trên giấy → chạy và đối chiếu output → thử một thay đổi yêu cầu.

Mười pattern giữ nguyên tên file. Mỗi bài có mã trước/sau trong `03_design_patterns/vi_du_python`, lời giải mở rộng trong `bai_tap_nang_cao`, Mermaid và ảnh UML. Các ví dụ thanh toán và LLM chỉ là mô phỏng, không dùng dịch vụ thật.

Chạy tất cả kiểm thử từ root repo:

```text
python self_study_and_journal/run_checks.py
```

Bộ kiểm tra gồm unit test, hồi quy bài nâng cao, code block chạy được và đối chiếu output thực tế. Test không thay thế việc tự giải thích UML và lựa chọn thiết kế.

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
- [Tier và Layer](06_architecture_and_code_structure/01_n_tier.md) · [PDF](06_architecture_and_code_structure/01_n_tier.pdf)
- [Clean Architecture — bổ sung](06_architecture_and_code_structure/02_clean_architecture.md) · [PDF](06_architecture_and_code_structure/02_clean_architecture.pdf)
- [Modular monolith](06_architecture_and_code_structure/03_modular_monolith.md) · [PDF](06_architecture_and_code_structure/03_modular_monolith.pdf)
- [Mô hình C4](07_architecture_document/01_c4_model.md) · [PDF](07_architecture_document/01_c4_model.pdf)
- [Sequence diagram](07_architecture_document/02_sequence_diagram.md) · [PDF](07_architecture_document/02_sequence_diagram.pdf)
- [ER diagram](07_architecture_document/03_er_diagram.md) · [PDF](07_architecture_document/03_er_diagram.pdf)
- [Tài liệu component frontend và backend](07_architecture_document/04_frontend_backend_components.md) · [PDF](07_architecture_document/04_frontend_backend_components.pdf)
- [State diagram](07_architecture_document/05_state_diagram.md) · [PDF](07_architecture_document/05_state_diagram.pdf)

## Thực hành OOP, SOLID và kiến trúc

- `02_solid/oop_co_ban.py`: Animal, Dog, Cat, Car và Engine; `oop_example.py` giữ lối chạy cũ.
- `02_solid/solid_1.py` đến `solid_5.py`: interface/OCP, SRP, LSP, ISP, DIP/DI. Mã và output được ghi ngay trong bài SOLID.
- `06_architecture_and_code_structure/01_n_tier.py`: Controller → Service → Repository, database giả bằng dictionary.
- `06_architecture_and_code_structure/03_modular_monolith.py`: bốn module trong một ứng dụng.
- Clean Architecture được giữ làm kiến thức bổ sung, khác Clean Code.

## Tạo lại PDF

Cần Pandoc, MiKTeX/pdfLaTeX (gói `vntex`, `babel-vietnamese`) và [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) trong PATH. Từ root repo chạy:

```text
python self_study_and_journal/build_pdfs.py
```

Mặc định render lại Mermaid và biên dịch PDF. `--reuse-images` chỉ dùng khi giữ nguyên Mermaid và sửa bố cục. Nếu cần chỉ định Chrome, đặt `MERMAID_PUPPETEER_CONFIG` tới cấu hình Puppeteer.
