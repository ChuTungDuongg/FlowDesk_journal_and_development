# Modular Monolith: nhiều phòng trong một tòa nhà

Hãy hình dung một doanh nghiệp: các phòng có trách nhiệm và cửa giao tiếp riêng nhưng cùng một tòa nhà. Modular monolith tương tự: một đơn vị triển khai, các module có ranh giới rõ.

| Kiểu | Ranh giới | Chi phí đổi và vận hành |
| --- | --- | --- |
| Traditional monolith | Có thể chia lớp nhưng phụ thuộc chéo khó kiểm soát | Dễ bắt đầu; thay đổi dễ lan rộng nếu thiếu kỷ luật |
| Modular monolith | API module và quyền sở hữu dữ liệu rõ, triển khai chung | Kiểm thử từng module; phát hành đồng bộ |
| Microservices | Dịch vụ triển khai độc lập, giao tiếp qua mạng | Tự chủ phát hành; thêm lỗi mạng và nhất quán phân tán |

Monolith truyền thống không mặc định là mã xấu; mức độ ranh giới mới quyết định khả năng bảo trì.

## Mã chạy được

```python
class TicketModule:
    def list_titles(self):
        return ["Máy in hỏng", "Quên mật khẩu"]

class PredictionModule:
    def predict(self, titles):
        return len(titles)  # Chỉ là phép đếm minh họa, không phải mô hình ML.

class SimulationModule:
    def __init__(self, tickets, prediction):
        self.tickets = tickets
        self.prediction = prediction

    def run(self):
        return self.prediction.predict(self.tickets.list_titles())

class ReportingModule:
    def show(self, count):
        return f"Requests: {count}"

def demo():
    simulation = SimulationModule(TicketModule(), PredictionModule())
    print(ReportingModule().show(simulation.run()))

if __name__ == "__main__":
    demo()
```

[File Python](03_modular_monolith.py).

## Output

```text
Requests: 2
```

## Ranh giới và tổ chức thư mục

```mermaid
flowchart LR
    S[SimulationModule] --> T[TicketModule]
    S --> P[PredictionModule]
    C[Client] --> S
    C --> R[ReportingModule]
```

Chia ngang: `controllers/`, `services/`, `repositories/` gom theo loại kỹ thuật. Chia dọc: mỗi module chứa các layer của nghiệp vụ đó.

```text
app/
  tickets/      # api.py, service.py, repository.py
  prediction/   # api.py, service.py
  simulation/   # api.py, service.py
  reporting/    # api.py, service.py
  main.py       # kết nối module, một đơn vị triển khai
```

Ví dụ gộp class trong một file để học; cấu trúc trên là cách tách thật khi dự án lớn. Simulation chỉ gọi API công khai, không sửa dictionary nội bộ của TicketModule. Đổi cách dự báo chỉ sửa PredictionModule nếu hợp đồng predict giữ nguyên.

Với MVP 14 ngày, một người có thể kiểm thử và phát hành chung, tránh chi phí giao thức mạng giữa dịch vụ. Đổi lại, ranh giới cần được kiểm soát bằng review và test, lỗi hoặc tải một module vẫn ảnh hưởng toàn ứng dụng. Đây là minh họa học tập, không triển khai hay đổi kiến trúc FlowDesk.

Câu hỏi: chia folder đã đủ tạo modular monolith chưa? Khi nào lợi ích triển khai độc lập bù được chi phí microservices?
