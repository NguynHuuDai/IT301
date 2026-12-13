# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Sơ đồ ghế các hàng và dòng Còn trống <a>/<n> ghế | Chỉ duyệt đúng các ô trong phòng, giữ nguyên sơ đồ nếu có lỗi |
| 2 | seat_code (str) | Đã đặt ghế <ghế>. | 5B, CC5, rỗng: Lỗi: Ghế không hợp lệ; F1, A11, A0: Lỗi: Ghế ngoài phòng chiếu; ghế đã đặt: Lỗi: Ghế <ghế> đã có người đặt; giữ nguyên sơ đồ |
| 3 | seat_code (str) | Đã hủy ghế <ghế>. | 5B, CC5, rỗng: Lỗi: Ghế không hợp lệ; F1, A11, A0: Lỗi: Ghế ngoài phòng chiếu; ghế đang trống: Lỗi: Ghế <ghế> chưa được đặt; giữ nguyên sơ đồ |
| 4 | k (int hoặc str số 1-10) | Gợi ý: <ghế đầu> đến <ghế cuối> hoặc Không còn đủ ghế liền nhau. | Số người ngoài 1-10 hoặc không hợp lệ: Lỗi: Số người phải là số nguyên từ 1 đến 10; giữ nguyên sơ đồ |
| 5 | Không có | Thoát vòng lặp menu | Không có |
| Menu | choice (str) | Mở chức năng 1 đến 5 | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo phòng chiếu mẫu bằng make_sample_hall() (5 hàng A-E x 10 ghế, đặt sẵn A3, A4, C5, C6, C7, E1; các hàm trong ghe_cgv.py không gọi input() hay print()).
2. Vòng lặp menu trong main.py in tiêu đề và 5 lựa chọn, đọc choice; nếu không phải 1-5 thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và lặp lại.
3. Chọn 1 (Xem sơ đồ ghế): gọi hàm vẽ sơ đồ rồi in Còn trống <a>/<n> ghế qua free_count(hall).
4. Chọn 2 (Đặt ghế): đọc tên ghế, gọi parse_seat và book; nếu hợp lệ thì đánh dấu "X" và in Đã đặt ghế <ghế>., nếu sai thì in Lỗi: ... và giữ nguyên sơ đồ.
5. Chọn 3 (Hủy ghế): đọc tên ghế, gọi parse_seat và cancel; nếu hợp lệ thì đánh dấu "." và in Đã hủy ghế <ghế>., nếu sai thì in Lỗi: ... và giữ nguyên sơ đồ.
6. Chọn 4 (Tìm ghế ngồi cùng nhau): đọc k (1-10), gọi find_block duyệt từng hàng từ trên xuống, mỗi hàng duyệt một lượt từ trái sang phải tìm đoạn k ô "." liên tiếp; in Gợi ý: <ghế đầu> đến <ghế cuối> hoặc Không còn đủ ghế liền nhau., nếu sai k thì in Lỗi: Số người phải là số nguyên từ 1 đến 10.
7. Chọn 5 (Thoát): thoát vòng lặp và kết thúc chương trình.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

Cách sai [["."] * 3] * 2:
- hall là list ngoài gồm 2 phần tử hall[0] và hall[1].
- Cả hall[0] và hall[1] cùng trỏ tới chung một list con gồm 3 phần tử ".".
- Kiểm chứng: hall[0] is hall[1] là True; đổi một ô ở hàng này sẽ làm đổi cả hàng kia.

Cách đúng tạo từng hàng riêng biệt:
- hall là list ngoài gồm R phần tử.
- Mỗi hall[r] là một list riêng biệt gồm C phần tử "." (hoặc "X"), không dùng chung tham chiếu list giữa các hàng.
- Kiểm chứng: hall[0] is hall[1] là False.

## 4. Công thức chỉ số và Big-O

Công thức đổi tên ghế (ví dụ C5) thành chỉ số:
- Chỉ số hàng: ord(chu_cai_hang.upper()) - ord("A") (với C là 2).
- Chỉ số cột: int(so_ghe) - 1 (với 5 là 4).

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (book) | O(1) | Đổi chỉ số hàng, cột trực tiếp và gán hall[r][c] trong thời gian hằng số |
| Hủy ghế (cancel) | O(1) | Đổi chỉ số hàng, cột trực tiếp và gán hall[r][c] trong thời gian hằng số |
| Đếm ghế trống (free_count) | O(R * C) | Duyệt qua toàn bộ R hàng và C ghế để đếm số ô "." |
| Tìm khối ghế (find_block) | O(R * C) | Duyệt qua tối đa R hàng, mỗi hàng duyệt một lượt qua C ghế tìm k ô "." liền nhau |