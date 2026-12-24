# Tier và Layer: triển khai khác trách nhiệm

**Tier** là ranh giới triển khai hoặc tiến trình; **Layer** là phân chia trách nhiệm logic trong mã. Không suy số tier từ số folder.

- 1-tier: UI, xử lý và dữ liệu nằm cùng ứng dụng máy tính, chẳng hạn chương trình dùng dictionary.
- 2-tier: ứng dụng desktop gọi trực tiếp database server.
- 3-tier: frontend gọi backend qua HTTP, backend gọi database qua giao thức database.

```mermaid
flowchart LR
    F[Frontend] -->|HTTP request| B[Backend]
    B -->|SQL qua driver| D[(Database)]
    D -->|Rows| B
    B -->|HTTP response| F
```

Bên trong backend có thể chia layer Controller → Service → Repository. Ba class dưới đây chạy trong cùng tiến trình Python, dùng dictionary giả database; đây không phải mô phỏng ba kết nối mạng.

## Mã chạy được

```python
class TicketRepository:
    def __init__(self, database):
        self.database = database

    def get(self, ticket_id):
        return self.database.get(ticket_id)

class TicketService:
    def __init__(self, repository):
        self.repository = repository

    def get_title(self, ticket_id):
        ticket = self.repository.get(ticket_id)
        if ticket is None:
            raise KeyError(ticket_id)
        return ticket["title"]

class TicketController:
    def __init__(self, service):
        self.service = service

    def get(self, ticket_id):
        try:
            return {"status": 200, "title": self.service.get_title(ticket_id)}
        except KeyError:
            return {"status": 404, "error": "Ticket not found"}

def demo():
    database = {1: {"title": "Máy in hỏng"}}
    repository = TicketRepository(database)
    service = TicketService(repository)
    controller = TicketController(service)
    print(controller.get(1))
    print(controller.get(2))

if __name__ == "__main__":
    demo()
```

[File Python](01_n_tier.py).

## Output

```text
{'status': 200, 'title': 'Máy in hỏng'}
{'status': 404, 'error': 'Ticket not found'}
```

## Luồng đi xuống và trả về

```mermaid
sequenceDiagram
    participant C as TicketController
    participant S as TicketService
    participant R as TicketRepository
    C->>S: get_title(1), lời gọi Python
    S->>R: get(1)
    R-->>S: dictionary ticket
    S-->>C: title
```

Controller ánh xạ kết quả/lỗi; Service kiểm tra quy tắc; Repository đọc dữ liệu. Các method trả về qua call stack, không có HTTP nội bộ. Một web framework có thể biến dict kết quả thành HTTP response tại biên, nhưng ví dụ không dựng web server.

Đổi dictionary sang database thật: thay repository và wiring, giữ hành vi service. Đổi định dạng response: sửa controller. Đừng thêm tầng chỉ chuyển tiếp nếu chưa có trách nhiệm cần tách. Câu hỏi vấn đáp: ba class có phải ba tier không? HTTP nằm ở đâu trong sơ đồ?
