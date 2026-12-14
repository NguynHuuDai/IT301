# Phân tích lỗi: danh sách phát Zing MP3

## 1. Danh sách sau từng lệnh add_last (mã hiện tại)

| Sau lệnh | Các node từ head | tail đang trỏ tới |
|---|---|---|
| `add_last("ZM001")` | ZM001 -> None | ZM001 |
| `add_last("ZM002")` | ZM001 -> ZM002 -> None | ZM001 |
| `add_last("ZM003")` | ZM001 -> ZM003 -> None | ZM001 |

Sau lệnh thứ hai (add_last("ZM002")), tail vẫn đang trỏ tới node ZM001.

## 2. Vì sao ZM002 biến mất?

Vì sau lệnh add_last("ZM002"), con trỏ self.tail không được cập nhật sang ZM002 mà vẫn giữ nguyên ở ZM001. Khi gọi add_last("ZM003"), câu lệnh self.tail.next = node đã gán trực tiếp ZM001.next thành ZM003, ghi đè lên liên kết cũ (ZM001 -> ZM002). Lúc này không còn node nào trỏ tới ZM002 nữa nên nó biến mất khỏi danh sách.

## 3. Dòng lệnh cần thêm trong add_last, và thêm ở nhánh nào

Cần thêm dòng lệnh self.tail = node vào cuối nhánh else (ngay sau dòng self.tail.next = node) để cập nhật con trỏ tail luôn trỏ tới node mới vừa thêm vào cuối.

## 4. head và tail của morning sau add_first("ZM010")

Sau khi chạy morning.add_first("ZM010"), head đang trỏ tới node ZM010, còn tail vẫn có giá trị là None.

## 5. Vì sao self.tail.next = node báo AttributeError?

Vì khi danh sách morning đang rỗng, gọi add_first("ZM010") chỉ cập nhật self.head mà không cập nhật self.tail, khiến self.tail vẫn mang giá trị None. Đến khi gọi morning.add_last("ZM011"), điều kiện if self.head is None sai nên chương trình chạy vào nhánh else và thực hiện self.tail.next = node, tức là truy cập thuộc tính .next trên đối tượng None, gây ra lỗi AttributeError: 'NoneType' object has no attribute 'next'.

## 6. add_first cần làm thêm gì khi danh sách đang rỗng?

Khi danh sách đang rỗng (tức là trước hoặc sau khi gán self.head = node, kiểm tra thấy self.tail is None), add_first cần gán thêm self.tail = node để cả head và tail cùng trỏ tới node đầu tiên duy nhất này.

## 7. Vì sao số bài là 3? Phương thức nào quên tăng size?

Số bài in ra là 3 (dù đã thêm tổng cộng 4 bài) vì phương thức add_first đã quên không tăng biến đếm self.size += 1 sau khi chèn node mới vào đầu danh sách.

## 8. Sau khi sửa, hai thao tác còn là O(1) không? Vì sao?

Sau khi sửa, cả hai thao tác add_first và add_last vẫn có độ phức tạp thời gian là O(1).

Với add_first: Chỉ tạo node mới, nối con trỏ next vào head cũ và cập nhật trực tiếp head (cùng tail nếu rỗng) với số bước cố định, không cần duyệt danh sách.

Với add_last: Nhờ có con trỏ self.tail luôn giữ sẵn địa chỉ của node cuối cùng, thuật toán có thể nối thẳng node mới vào self.tail.next và dời self.tail ngay lập tức mà không cần duyệt từ đầu đến cuối danh sách.
