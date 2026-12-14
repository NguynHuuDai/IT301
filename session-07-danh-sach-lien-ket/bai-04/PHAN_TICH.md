# Phân tích lỗi: lịch sử nghe nhạc

## 1. Sau bốn lệnh add_last, prev của ZM004 và của ZM002 là gì?

Sau bốn lệnh add_last của mã hiện tại, thuộc tính prev của node ZM004 đang là None và prev của node ZM002 cũng đang là None (do thuộc tính prev mặc định là None khi khởi tạo và chưa từng được gán lại).

## 2. Vì sao duyệt xuôi đủ bốn bài, duyệt ngược chỉ được một bài?

Khi duyệt xuôi (to_text), thuật toán xuất phát từ head và đi theo con trỏ next. Vì add_last đã gán đúng chiều thuận (self.tail.next = node), chuỗi liên kết ZM001 -> ZM002 -> ZM003 -> ZM004 -> None hoàn chỉnh nên vẫn đi qua đủ bốn bài.

Khi duyệt ngược (to_text_backward), thuật toán xuất phát từ tail (ZM004) và đi lùi theo con trỏ prev. Do add_last không cập nhật con trỏ prev nên ZM004.prev mang giá trị None, khiến vòng lặp dừng ngay sau khi lấy được bài đầu tiên là ZM004.

## 3. Dòng lệnh cần thêm trong add_last: ở nhánh nào, trước hay sau self.tail = node, vì sao?

Cần thêm dòng lệnh node.prev = self.tail vào nhánh else của phương thức add_last.

Dòng lệnh này bắt buộc phải đứng trước dòng self.tail = node. Lý do là nếu đặt sau dòng self.tail = node thì self.tail lúc đó đã trỏ tới chính node mới, khiến node.prev tự trỏ vào chính nó (tạo vòng lặp vô tận) thay vì trỏ về node cuối cũ.

## 4. Sau khi sửa add_last, dòng "Bài đứng trước bài cũ nhất" in ra gì? Vì sao?

Sau khi sửa add_last, dòng "Bài đứng trước bài cũ nhất" sẽ in ra địa chỉ đối tượng của node ZM001 (dạng <__main__.Node object at 0x...>).

Lý do là khi thêm bài vào, ZM002.prev đã được nối trỏ về ZM001. Đến khi gọi remove_first(), phương thức chỉ dời self.head sang ZM002 mà quên không ngắt liên kết ngược (ZM002.prev = None), nên history.head.prev vẫn trỏ tới node ZM001 đã bị loại bỏ.

## 5. Lệnh cần thêm trong remove_first để head mới không còn liên kết về node đã bỏ

Sau khi dời self.head = self.head.next, nếu danh sách vẫn còn phần tử (tức là self.head is not None), cần thêm lệnh:

self.head.prev = None

## 6. Lịch sử một bài: sau remove_first thì head, tail là gì? Sửa thế nào?

Với lịch sử chỉ có một bài (head và tail cùng trỏ tới ZM010), sau lệnh remove_first() của mã hiện tại thì self.head trở thành None, còn self.tail vẫn trỏ tới node ZM010.

Cần sửa bằng cách kiểm tra trường hợp danh sách trở nên rỗng sau khi xóa: nếu self.head is None thì gán self.tail = None (ngược lại thì gán self.head.prev = None).

## 7. remove_first trên lịch sử trống: vì sao AttributeError? Kiểm tra gì, báo lỗi nào?

Trên lịch sử trống, self.head có giá trị là None. Khi gọi remove_first(), chương trình thực hiện lệnh code = self.head.value, tức là truy cập thuộc tính .value trên đối tượng None, dẫn tới lỗi AttributeError: 'NoneType' object has no attribute 'value'.

Ở đầu phương thức remove_first, cần kiểm tra if self.head is None: và ném ra ngoại lệ raise IndexError("lịch sử nghe đang trống").

## 8. Vì sao không báo lỗi mà kết quả vẫn sai? Phát hiện loại lỗi này bằng cách nào?

Chương trình không báo lỗi vì về mặt cú pháp và kiểu dữ liệu, mọi câu lệnh đều hợp lệ (không có hành vi truy cập thuộc tính trên None trong kịch bản trên), nhưng bị sai lệch về mặt cấu trúc liên kết con trỏ (lỗi logic / sai bất biến dữ liệu).

Loại lỗi này nên được phát hiện bằng cách viết các bộ kiểm thử tự động (unit test với pytest) để kiểm tra chặt chẽ giá trị trả về, kết quả duyệt cả hai chiều (xuôi và ngược), cũng như trạng thái của các con trỏ head, tail, prev, next và size sau mỗi thao tác.
