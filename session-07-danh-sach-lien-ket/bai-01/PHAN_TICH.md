# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

| Vòng lặp | current trước vòng | total sau vòng | current sau vòng |
|---|---|---|---|
| 1 | ZM001 | 1 | ZM002 |
| 2 | ZM002 | 2 | ZM003 |
| 3 | ZM003 | 3 | ZM004 |

Vòng lặp dừng khi current ở node ZM004 (vì lúc này current.next là None nên điều kiện current.next is not None sai). Node ZM004 này chưa được đếm.

## 2. Điều kiện đúng của vòng while trong count

while current is not None:

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

Với danh sách mới tạo (empty), self.head là None nên ban đầu current mang giá trị None. Khi chạy dòng while current.next is not None:, Python cố gắng truy cập thuộc tính .next trên đối tượng None, gây ra lỗi AttributeError: 'NoneType' object has no attribute 'next'.

Sau khi sửa điều kiện thành while current is not None:, lỗi này không còn nữa vì biểu thức current is not None sẽ đánh giá là False ngay lập tức (không đụng tới .next), vòng lặp kết thúc và hàm trả về 0.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

Biến bị dời đi sau mỗi vòng lặp là self.head (do lệnh self.head = self.head.next).

Sau khi gọi find("ZM003"), vòng lặp dừng lại ngay khi tìm thấy "ZM003", nên self.head đang trỏ tới node ZM003.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

Do danh sách liên kết đơn chỉ nối một chiều từ trước ra sau (next), khi self.head dời sang ZM003 thì không còn bất kỳ biến hay tham chiếu nào trỏ tới ZM001 và ZM002 nữa.

Vì không còn đường dẫn nào đi tới chúng nên chương trình không thể truy cập lại hai node này, và bộ thu gom rác (Garbage Collector) của Python sẽ giải phóng chúng khỏi bộ nhớ.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

Trước khi gọi find("ZM999"), danh sách chỉ còn lại 2 node tính từ self.head là ZM003 và ZM004 (do lần gọi find("ZM003") trước đó đã làm mất 2 node đầu). Vòng lặp duyệt qua cả 2 node này, không tìm thấy "ZM999" nên tăng position lên 2, sau đó self.head thành None và thoát vòng lặp. Ở cuối hàm, câu lệnh return position đã trả về giá trị 2 này.

Khi không tìm thấy bài hát, find phải trả về None.

## 7. Vòng lặp của find viết lại với biến current

position = 0
current = self.head
while current is not None:
    if current.value == code:
        return position
    current = current.next
    position += 1
return None

## 8. Big-O thời gian của count và find, kèm lý do

Cả count và find đều có độ phức tạp thời gian là O(n) (với n là số bài hát trong danh sách).

Với count: Danh sách liên kết đơn không lưu sẵn số lượng phần tử nên thuật toán buộc phải duyệt tuần tự từ head đến hết tail qua toàn bộ n node.

Với find: Trong trường hợp xấu nhất (bài cần tìm nằm ở cuối danh sách hoặc không có trong danh sách), biến current phải kiểm tra lần lượt qua toàn bộ n node.
