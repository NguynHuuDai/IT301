# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | str | Chuỗi hàng chờ và Đang chờ: <n> khách | Không có (rỗng in None và 0 khách) |
| 2. Lấy số | str | Đã cấp số <số>. Phía trước có <n-1> khách. | Không có |
| 3. Gọi khách tiếp theo | str | Mời khách số <số> đến quầy. | Không còn khách trong hàng chờ. |
| 4. Tra vị trí | str | <số> đang ở vị trí <k>, còn <k-1> khách phía trước. | Lỗi: Số thứ tự phải có dạng VP và 3 chữ số; Lỗi: Không có số <số> trong hàng chờ |
| 5. Khách bỏ về | str | Khách số <số> đã rời hàng chờ. | Lỗi: Số thứ tự phải có dạng VP và 3 chữ số; Lỗi: Không có số <số> trong hàng chờ |
| 6. Thoát | str | Bưu cục đóng cửa. Hẹn gặp lại! | Dừng chương trình |
| Nhập sai menu | str | Không có | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Khởi tạo hàng chờ mẫu qua make_line() (VP001 đến VP004).
2. Vòng lặp while True: in menu (show_menu) và đọc lựa chọn.
3. Rẽ nhánh 1-6:
   - 1: Gọi to_text() và count().
   - 2: Gọi take_ticket() thêm vào tail.
   - 3: Gọi call_next() xóa ở head (bắt IndexError nếu rỗng).
   - 4: Chuẩn hóa chuỗi và gọi position().
   - 5: Chuẩn hóa chuỗi và gọi leave().
   - 6: In lời chào và break.
   - Khác 1-6: Báo lỗi chọn sai menu.
4. Bắt ValueError ở các hàm nghiệp vụ và in Lỗi: <thông báo>.

## 3. Sơ đồ head, tail sau từng thao tác

Khởi tạo:
head -> [VP001] -> [VP002] -> [VP003] -> [VP004] (tail) -> None

Lấy số mới (add_last):
head -> [VP001] -> [VP002] -> [VP003] -> [VP004] -> [VP005] (tail) -> None

Gọi khách tiếp theo (remove_first):
head -> [VP002] -> [VP003] -> [VP004] -> [VP005] (tail) -> None

Khách cuối bỏ về (remove tail):
head -> [VP002] -> [VP003] -> [VP004] (tail) -> None

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| add_last | Hàng rỗng | head = tail = None | head = tail = Node mới |
| add_last | Thêm lại sau khi rỗng | head = tail = None | head = tail = Node mới |
| remove_first | Hàng rỗng | head = tail = None | Ném IndexError |
| remove_first | Còn 1 node | head = tail = Node(A) | Trả về A; head = tail = None |
| remove | Xóa head | head(A) -> B -> tail(C) | head = B, trả về True |
| remove | Xóa tail | head(A) -> B -> tail(C) | tail lùi về B, B.next = None, trả về True |
| remove | Xóa node duy nhất | head = tail = Node(A) | head = tail = None, trả về True |
| remove | Không tìm thấy / rỗng | head -> ... -> tail | Giữ nguyên, trả về False |
| normalize | Chữ thường, khoảng trắng | " vp003 " | "VP003" |
| normalize | Sai định dạng | "VP3", "VX003", "" | Ném ValueError |

## 5. Big-O

| Phương thức | Big-O | Lý do |
|---|---|---|
| add_last | O(1) | Nối thẳng vào tail, không duyệt danh sách. |
| remove_first | O(1) | Dời head sang head.next, không dời phần tử sau. |
| count | O(n) | Duyệt qua toàn bộ n node từ head. |
| find | O(n) | Duyệt tuần tự đến node cần tìm hoặc hết danh sách. |
| remove | O(n) | Duyệt tìm node cần xóa kèm con trỏ prev. |
| to_text | O(n) | Duyệt qua toàn bộ n node để nối chuỗi. |
