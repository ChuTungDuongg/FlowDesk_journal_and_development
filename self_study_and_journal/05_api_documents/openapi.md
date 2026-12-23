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

Mở `docs/api/openapi.yaml` của FlowDesk để xem hợp đồng dự thảo. Chọn một endpoint, đối chiếu tham số, quyền, schema và ví dụ với PRD; sau đó kiểm tra cả 401, 403 và 404 khi phù hợp. Trình xác thực schema chỉ kiểm tra cấu trúc hợp đồng, còn kiểm thử tích hợp mới đối chiếu hành vi triển khai. WebSocket cần được mô tả riêng theo cách phù hợp; không mặc định mọi tương tác là REST.

## Ôn vấn đáp

Nhớ: hợp đồng mô tả lời hứa; kiểm thử xác nhận triển khai giữ lời hứa. Với endpoint xem đơn hàng, hãy nêu đầu vào, phản hồi thành công, lỗi không tìm thấy và yêu cầu xác thực. Trường nào bắt buộc, có đơn vị gì?
