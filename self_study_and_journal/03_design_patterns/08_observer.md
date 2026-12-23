# Observer

## 1. Nhóm và định nghĩa

**Behavioral.** Quản lý đăng ký và thông báo thay đổi tới nhiều đối tượng nhận.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

YouTuber đăng video và thông báo tới từng người đang đăng ký. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
def upload_video(video):
    return [f"Dương: {video}", f"Nam: {video}"]
print(upload_video("OOP"))
```

[Mã trước chạy được](vi_du_python/08_observer_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, video):
        pass

class Subscriber(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, video):
        return f"{self.name}: {video}"

class Channel:
    def __init__(self):
        self.observers = []

    def subscribe(self, observer):
        if observer not in self.observers:
            self.observers.append(observer)

    def unsubscribe(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self, video):
        messages = []
        for observer in list(self.observers):
            messages.append(observer.update(video))
        return messages

    def upload_video(self, video):
        return self.notify(video)

def demo():
    channel = Channel()
    duong = Subscriber("Dương")
    nam = Subscriber("Nam")
    channel.subscribe(duong)
    channel.subscribe(nam)
    for message in channel.upload_video("Học OOP"):
        print(message)
    channel.unsubscribe(nam)
    for message in channel.upload_video("Học SOLID"):
        print(message)

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/08_observer.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/08_observer.py`.

## 6. Vai trò class và method

Observer.update là hợp đồng nhận. Subscriber giữ name. Channel quản lý danh sách observers, đăng ký/hủy, notify duyệt danh sách, upload_video phát thông báo.

## 7. Trace thực thi

Client đăng ký Dương rồi Nam → upload_video → notify sao chép danh sách → vòng for lấy từng observer, gọi update(video), thu kết quả theo thứ tự. Hủy Nam chỉ bỏ tham chiếu khỏi danh sách. Ví dụ đồng bộ: lỗi callback lan ra và dừng vòng lặp; không có hàng đợi bền vững.

## 8. Output thực tế

```text
Dương: Học OOP
Nam: Học OOP
Dương: Học SOLID
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class Observer {
        <<abstract>>
        +update(video)
    }
    class Subscriber {
        +name
        +__init__(name)
        +update(video)
    }
    class Channel {
        +observers
        +__init__()
        +subscribe(observer)
        +unsubscribe(observer)
        +notify(video)
        +upload_video(video)
    }
    Observer <|-- Subscriber
    Channel o--> Observer : observers
```

[Hình UML đã render](hinh_minh_hoa/08_observer_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
Observer <|-- Subscriber
Channel o--> Observer : observers
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm người nhận: trước sửa hàm upload; sau tạo Subscriber và subscribe, sửa 0 method Channel. Thêm kiểu nhận mới thì thêm 1 subclass Observer. OCP tách publisher khỏi receiver; ISP chỉ yêu cầu update. Với một bên nhận cố định, gọi trực tiếp dễ theo dõi hơn. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

Django signals đăng ký receiver và gửi tín hiệu tới chúng; cần quy định rõ lỗi và tránh che khuất luồng điều khiển. [Tài liệu chính thức](https://docs.djangoproject.com/en/5.2/topics/signals/). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/08_observer.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
Channel giữ danh sách Observer
  -> subscribe / unsubscribe
  -> upload_video gọi notify
  -> for từng Subscriber: update(video)
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
