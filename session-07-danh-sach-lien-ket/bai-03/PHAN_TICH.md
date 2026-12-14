# Phân tích lỗi: bỏ bài hát khỏi danh sách phát

## 1. Sau remove("ZM003"), tail trỏ tới node nào? Node đó còn trong danh sách không?

Sau khi gọi remove("ZM003"), lệnh prev.next = prev.next.next đã cắt liên kết từ ZM002 sang ZM003 (biến ZM002.next thành None), nhưng con trỏ self.tail không được cập nhật. Do đó, self.tail vẫn đang trỏ tới node ZM003. Node ZM003 này không còn nằm trong danh sách phát nữa (duyệt từ head sẽ không tới được ZM003).

## 2. add_last("ZM004") nối vào node nào? Vì sao duyệt từ head không thấy ZM004?

Khi gọi add_last("ZM004"), phương thức thực hiện lệnh self.tail.next = node. Vì self.tail vẫn đang trỏ tới node ZM003 đã bị tách khỏi danh sách, nên ZM004 được nối vào sau ZM003 (tạo thành nhánh rời ZM003 -> ZM004 -> None).

Khi duyệt từ head, chuỗi liên kết đi từ ZM001 -> ZM002 -> None và kết thúc tại ZM002 nên hoàn toàn không đi qua ZM003 hay ZM004.

## 3. Lệnh cần thêm trong remove để tail đúng khi xóa node cuối

Trong vòng lặp của remove, ngay sau khi thực hiện prev.next = prev.next.next, cần kiểm tra xem node vừa bị xóa có phải là node cuối hay không (tức là kiểm tra prev.next is None):

if prev.next is None:
    self.tail = prev

## 4. Vì sao remove("ZM001") trả về False?

Vì trong mã hiện tại, vòng lặp bắt đầu kiểm tra từ node đứng sau head thông qua biểu thức if prev.next.value == code: (với prev = self.head). Thuật toán hoàn toàn bỏ qua việc kiểm tra chính giá trị của node đầu tiên (self.head.value). Do đó khi tìm "ZM001" nằm ngay tại head, vòng lặp duyệt đến cuối danh sách mà không khớp nên trả về False.

## 5. Đoạn mã xử lý trường hợp bài cần xóa nằm ở head

if self.head.value == code:
    self.head = self.head.next
    if self.head is None:
        self.tail = None
    self.size -= 1
    return True

## 6. remove_first còn thiếu gì khi xóa node duy nhất và khi cập nhật size?

Khi xóa node duy nhất của danh sách (sau lệnh self.head = self.head.next thì self.head trở thành None), remove_first thiếu bước đặt lại self.tail = None (nếu self.head is None: self.tail = None).

Ngoài ra, remove_first cũng thiếu lệnh giảm số lượng bài hát self.size -= 1 sau khi lấy bài đầu ra khỏi danh sách.

## 7. Vì sao remove_first() cuối cùng báo AttributeError? Cần kiểm tra gì, báo lỗi nào?

Sau hai lần gọi remove_first() trước đó, danh sách đã hết bài nên self.head mang giá trị None. Ở lần gọi remove_first() thứ ba, chương trình thực hiện lệnh code = self.head.value, tức là truy cập thuộc tính .value trên đối tượng None, gây ra lỗi AttributeError: 'NoneType' object has no attribute 'value'.

Ở đầu hàm remove_first, cần kiểm tra danh sách rỗng bằng điều kiện if self.head is None: và chủ động ném ra ngoại lệ raise IndexError("danh sách phát đang trống").

## 8. Gọi remove("ZM001") trên danh sách rỗng với mã hiện tại thì sao?

Trên danh sách rỗng, self.head có giá trị là None nên ban đầu biến prev = None. Ngay khi vào vòng lặp while prev.next is not None:, Python cố gắng truy cập thuộc tính .next của đối tượng None và chương trình sẽ bị sập với lỗi AttributeError: 'NoneType' object has no attribute 'next'. Để tránh lỗi này, cần thêm kiểm tra if self.head is None: return False ở đầu phương thức remove.

## Hình vẽ (nên có): danh sách trước và sau khi xóa node đầu, node giữa, node cuối

Trường hợp 1: Xóa node đầu (remove("ZM001"))

Trước khi xóa:
head                         tail
 |                            |
ZM001  ->  ZM002  ->  ZM003  ->  None

Sau khi xóa:
           head       tail
            |          |
           ZM002  ->  ZM003  ->  None


Trường hợp 2: Xóa node giữa (remove("ZM002"))

Trước khi xóa:
head                         tail
 |                            |
ZM001  ->  ZM002  ->  ZM003  ->  None

Sau khi xóa:
head                  tail
 |                     |
ZM001  ------------>  ZM003  ->  None


Trường hợp 3: Xóa node cuối (remove("ZM003"))

Trước khi xóa:
head                         tail
 |                            |
ZM001  ->  ZM002  ->  ZM003  ->  None

Sau khi xóa:
head       tail
 |          |
ZM001  ->  ZM002  ->  None
