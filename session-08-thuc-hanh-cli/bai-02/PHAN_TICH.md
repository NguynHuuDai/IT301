# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | str | Chuỗi danh sách và Có <n> chương trình | Không có (rỗng in None và Có 0 chương trình) |
| 2. Mở một chương trình | str | Đang xem: <tên>. (vượt 5 in thêm Đã bỏ chương trình cũ nhất: <tên>.) | Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự |
| 3. Xem tiếp | str | Tiếp tục xem: <tên> | Danh sách xem tiếp trống. |
| 4. Đánh dấu đã xem xong | str | Đã xem xong <tên>. | Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự; Lỗi: Không có <tên> trong danh sách xem tiếp |
| 5. Thoát | str | Hẹn gặp lại trên FPT Play! | Dừng chương trình |
| Nhập sai menu | str | Không có | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu qua make_list() gồm 4 chương trình.
2. Vòng lặp while True: in menu (show_menu) và đọc lựa chọn 1-5.
3. Rẽ nhánh xử lý:
   - 1: Gọi to_text() và count().
   - 2: Kiểm tra tên bằng check_title(), gọi watch() đưa lên head, xóa tail nếu vượt 5.
   - 3: Gọi next_show() lấy giá trị ở head.
   - 4: Gọi finish() xóa chương trình đã xem xong.
   - 5: In lời chào và break.
   - Khác 1-5: Báo lỗi chọn sai menu.
4. Bắt ValueError ở các hàm nghiệp vụ và in Lỗi: <thông báo>.

## 3. Sơ đồ head, tail

Khởi tạo (make_list):
head -> [Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] -> [Phim tối thứ Bảy] (tail) -> None

Mở lại chương trình ở cuối (watch "Phim tối thứ Bảy"):
head -> [Phim tối thứ Bảy] -> [Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] (tail) -> None

Mở chương trình thứ sáu (watch "A" rồi watch "B", bỏ tail cũ):
head -> [B] -> [A] -> [Phim tối thứ Bảy] -> [Cà phê sáng] -> [V-League vòng 5] (tail) -> None

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| add_first | Danh sách rỗng | head = tail = None | head = tail = Node mới |
| add_first | Danh sách có phần tử | head(B) -> tail(C) | head(A) -> B -> tail(C) |
| remove | Danh sách rỗng / không thấy | head -> ... -> tail | Giữ nguyên, trả về False |
| remove | Xóa node duy nhất | head = tail = Node(A) | head = tail = None, trả về True |
| remove | Xóa trúng head (nhiều node) | head(A) -> B -> tail(C) | head dời sang B, trả về True |
| remove | Xóa trúng tail | head(A) -> B -> tail(C) | B.next = None, tail lùi về B, trả về True |
| watch | Mở lại chương trình ở head | head(A) -> B -> tail(C) | Không trùng lặp, giữ nguyên thứ tự và count |
| watch | Vượt tối đa 5 chương trình | Đã có 5 node | Thêm head, xóa tail cũ, trả về tên node bị bỏ |

## 5. Big-O

Với n là số chương trình hiện có trong danh sách (tối đa MAX_SHOWS = 5):

- watch(shows, text): O(n) thời gian, O(1) không gian (hoặc O(1) nếu xét n bị chặn bởi hằng số MAX_SHOWS = 5).
- Lý do: Các bước remove(title), count() và remove(dropped) đều cần duyệt tuần tự từ head qua tối đa n node (mỗi bước O(n)), còn add_first(title) thực hiện trong O(1).
