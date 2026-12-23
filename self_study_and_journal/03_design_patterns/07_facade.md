# Facade

## 1. Nhóm và định nghĩa

**Structural.** Cung cấp một điểm vào đơn giản cho một hệ thống nhiều thành phần.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Một nút xem phim điều phối TV, loa, đèn và máy phát. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
class TV:
    def turn_on(self):
        return "TV on"

class Speaker:
    def turn_on(self):
        return "Speaker on"

class Light:
    def turn_off(self):
        return "Light off"

class MoviePlayer:
    def play(self, movie):
        return f"Play {movie}"

tv = TV()
speaker = Speaker()
light = Light()
player = MoviePlayer()
# Client phải tự nhớ đúng thứ tự cho mỗi lần xem phim.
print(tv.turn_on())
print(speaker.turn_on())
print(light.turn_off())
print(player.play("Interstellar"))
```

[Mã trước chạy được](vi_du_python/07_facade_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class TV:
    def turn_on(self):
        return "TV on"

class Speaker:
    def turn_on(self):
        return "Speaker on"

class Light:
    def turn_off(self):
        return "Light off"

class MoviePlayer:
    def play(self, movie):
        return f"Play {movie}"

class HomeTheaterFacade:
    def __init__(self):
        self.tv = TV()
        self.speaker = Speaker()
        self.light = Light()
        self.player = MoviePlayer()

    def watch_movie(self, movie):
        return [self.tv.turn_on(), self.speaker.turn_on(),
                self.light.turn_off(), self.player.play(movie)]

def demo():
    theater = HomeTheaterFacade()
    for step in theater.watch_movie("Interstellar"):
        print(step)

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/07_facade.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/07_facade.py`.

## 6. Vai trò class và method

TV.turn_on, Speaker.turn_on, Light.turn_off và MoviePlayer.play là thao tác thiết bị. HomeTheaterFacade.watch_movie điều phối. Client chỉ gọi theater.watch_movie("Interstellar"). Facade gom quy trình nhiều bước; Adapter chuyển giao diện không tương thích.

## 7. Trace thực thi

Client tạo theater → watch_movie gọi TV.turn_on → Speaker.turn_on → Light.turn_off → MoviePlayer.play → trả danh sách; client chỉ in kết quả.

## 8. Output thực tế

```text
TV on
Speaker on
Light off
Play Interstellar
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class TV {
        +turn_on()
    }
    class Speaker {
        +turn_on()
    }
    class Light {
        +turn_off()
    }
    class MoviePlayer {
        +play(movie)
    }
    class HomeTheaterFacade {
        +tv
        +speaker
        +light
        +player
        +__init__()
        +watch_movie(movie)
    }
    HomeTheaterFacade --> TV
    HomeTheaterFacade --> Speaker
    HomeTheaterFacade --> Light
    HomeTheaterFacade --> MoviePlayer
```

[Hình UML đã render](hinh_minh_hoa/07_facade_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
HomeTheaterFacade --> TV
HomeTheaterFacade --> Speaker
HomeTheaterFacade --> Light
HomeTheaterFacade --> MoviePlayer
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm rèm: trước N client phải đổi chuỗi thao tác; sau thêm Curtain và sửa 1 facade, sửa 0 lời gọi watch_movie. SRP đặt điều phối ở facade và thao tác thiết bị ở thiết bị. Chỉ một thao tác đơn lẻ chưa cần facade. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

Django send_mail cung cấp hàm tiện dụng cho quy trình gửi email thay vì client tự phối hợp mọi chi tiết. [Tài liệu chính thức](https://docs.djangoproject.com/en/5.2/topics/email/). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/07_facade.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
Client gọi watch_movie
  -> HomeTheaterFacade điều phối
  -> TV on, Speaker on, Light off, MoviePlayer play
  -> Thêm bước: sửa facade, giữ client
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
