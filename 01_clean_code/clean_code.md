# Clean Code: tám cách làm mã dễ đọc

Clean Code nói về cách viết mã; Clean Architecture nói về hướng phụ thuộc giữa các phần. Chất lượng mã không được đo chỉ bằng số lớp hoặc số dòng.

## Meaningful Naming

**Trước:**

```python
def f(x):
    return x * 1000
```

**Sau:**

```python
def seconds_to_ms(seconds):
    return seconds * 1000
```

Tên diễn đạt ý định và đơn vị, giảm nhầm khi truyền dữ liệu.

## DRY

**Trước:**

```python
def tax_a(price):
    return price * 0.1
def tax_b(price):
    return price * 0.1
```

**Sau:**

```python
TAX_RATE = 0.1
def tax(price):
    return price * TAX_RATE
```

Một quy tắc có một nguồn sửa; chỉ gộp khi hai đoạn thực sự cùng ý nghĩa.

## KISS

**Trước:**

```python
def is_even(number):
    return str(number)[-1] in ["0", "2", "4", "6", "8"]
```

**Sau:**

```python
def is_even(number):
    return number % 2 == 0
```

Chọn cách đơn giản thể hiện trực tiếp phép kiểm tra; ít bước trung gian để giải thích.

## YAGNI

**Trước:**

```python
class ReportFactory:
    def make(self):
        return "report"
```

**Sau:**

```python
def make_report():
    return "report"
```

Không tạo factory và plugin cho nhu cầu chưa tồn tại; thêm khi có biến thể được chứng minh.

## Single Responsibility

**Trước:**

```python
def total_and_display(prices):
    print(sum(prices))
```

**Sau:**

```python
def total(prices):
    return sum(prices)

def display(value):
    print(value)
```

Tính toán tách hiển thị, đổi UI không sửa phép tính; dễ test giá trị trả về.

## Avoid Magic Numbers

**Trước:**

```python
def shipping(price):
    return 0 if price >= 500 else 20
```

**Sau:**

```python
FREE_SHIPPING_MIN = 500
SHIPPING_FEE = 20
def shipping(price):
    if price >= FREE_SHIPPING_MIN:
        return 0
    return SHIPPING_FEE
```

Tên hằng diễn đạt quy tắc và nơi thay đổi. Giá ở đây cùng đơn vị nghìn đồng.

## Error Handling

**Trước:**

```python
def average(values):
    return sum(values) / len(values)
```

**Sau:**

```python
def average(values):
    if not values:
        raise ValueError("At least one value required")
    return sum(values) / len(values)
```

Báo đầu vào không hợp lệ bằng lỗi có ý nghĩa; không nuốt mọi exception rồi trả 0 gây hiểu nhầm.

## Meaningful Comments

**Trước:**

```python
# Add one
def next_attempt(count):
    return count + 1
```

**Sau:**

```python
# Số lần thử đầu tiên được đánh số 1 để trùng với nhật ký hỗ trợ.
def next_attempt(count):
    return count + 1
```

Comment giải thích lý do nghiệp vụ; tên và mã đã mô tả phép cộng.

[Mã Python](clean_code_example.py). Chạy cho kết quả `2000`, `0`, `3.0` trên ba dòng. Nhớ: **tên rõ – quy tắc một nguồn – đơn giản – đủ dùng – một trách nhiệm – hằng có tên – lỗi rõ – comment lý do**. Tự hỏi: thay phí vận chuyển cần sửa ở đâu? Test lỗi đầu vào rỗng có ý nghĩa gì?
