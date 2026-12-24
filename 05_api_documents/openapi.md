# OpenAPI: hợp đồng cho REST API

OpenAPI mô tả endpoint, đầu vào, xác thực và phản hồi bằng YAML hoặc JSON. Hợp đồng giúp frontend, backend và người kiểm thử cùng thảo luận trên một ví dụ; bản đặc tả không chứng minh máy chủ đã triển khai đúng.

```yaml
openapi: 3.1.0
info:
  title: Example API
  version: 1.0.0
paths:
  /requests/{requestId}:
    get:
      parameters:
        - name: requestId
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Yêu cầu được tìm thấy
        '404':
          description: Không tìm thấy yêu cầu
```

Ví dụ cố ý tối giản. Khi xây hợp đồng thật, bổ sung schema phản hồi, ví dụ, bảo mật và mã lỗi. Dùng `operationId` duy nhất, mô tả trường bắt buộc, đơn vị, phân trang và điều kiện gây lỗi. Không đưa mật khẩu hoặc token thật vào ví dụ.

## Đọc và kiểm tra

Dùng endpoint ví dụ ở trên, bổ sung schema phản hồi, yêu cầu xác thực và mã lỗi. Đối chiếu tham số, quyền và ví dụ trước khi kiểm tra cả 401, 403 và 404 khi phù hợp. Kiểm tra schema xác nhận cấu trúc hợp đồng; kiểm thử tích hợp đối chiếu hành vi triển khai. Không mặc định mọi tương tác đều là REST.

## Ôn vấn đáp

Nhớ: hợp đồng mô tả lời hứa; kiểm thử xác nhận triển khai giữ lời hứa. Với endpoint xem đơn hàng, hãy nêu đầu vào, phản hồi thành công, lỗi không tìm thấy và yêu cầu xác thực. Trường nào bắt buộc, có đơn vị gì?
