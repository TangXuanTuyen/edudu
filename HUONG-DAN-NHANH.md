# Cách làm ứng dụng nhỏ trên nhánh riêng

Nhánh **`main`** là bản đang chạy thật trên https://eduduvn.netlify.app.
Mỗi ứng dụng nhỏ được làm trên **một nhánh riêng**, thử xong mới gộp vào `main`.
Nhờ vậy trang thật không bị hỏng khi đang làm dở.

## Quy trình 4 bước

1. **Tạo nhánh** cho ứng dụng mới, đặt tên `app/ten-ung-dung`
   (chữ thường, không dấu, nối bằng gạch ngang). Ví dụ: `app/vong-quay`, `app/dong-ho-dem-nguoc`.
2. **Làm ứng dụng** trên nhánh đó. Mỗi ứng dụng nằm trong một thư mục riêng:
   `apps/ten-ung-dung/index.html` (kèm ảnh, âm thanh trong cùng thư mục).
3. **Mở yêu cầu gộp (Pull Request)** từ nhánh đó vào `main`.
   Netlify sẽ tự tạo một **trang xem thử** (Deploy Preview) để cô bấm thử trước.
4. **Gộp (Merge)** khi đã ưng ý. Khoảng 1 phút sau, ứng dụng xuất hiện trên trang thật tại
   `https://eduduvn.netlify.app/apps/ten-ung-dung/`.
   Sau đó có thể xoá nhánh cũ đi cho gọn.

## Quy ước nhỏ

- Không sửa trực tiếp trên `main`.
- Mỗi nhánh chỉ làm **một** ứng dụng, để gộp và kiểm tra dễ hơn.
- Nếu ứng dụng cần một nút trên trang chủ (`index.html`), thêm nút đó ngay trong cùng nhánh.

## Nhờ Claude làm

Chỉ cần nhắn, ví dụ: *"Làm ứng dụng vòng quay may mắn"*.
Claude sẽ tự tạo nhánh `app/vong-quay`, làm ứng dụng, mở Pull Request
và gửi đường dẫn trang xem thử. Cô xem, nếu ưng thì bảo *"gộp vào"*.
