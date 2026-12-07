# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|-----------|---------------------|--------------------------|-------------------------|
|     1     |        string       |    Danh sách đơn hàng    |     Không có                    |
|     2     |      string, number | Đã thêm đơn , hiện số lượng đơn hiện có | Lỗi thông báo <ValueError>, giữ nguyên danh sách |
|     3     | string              |     Tìm thấy hoặc không tìm thấy| Chuẩn hóa viết hoa, thường và không có thì so hết n mã|
|     4     | string              |  Số lượng đơn theo quận | Không phân biệt hoa, thường và không có đơn thì k = 0 |
|    Menu   | string              |   Đã lưu ca làm việc. Tạm biệt! | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại |

## 2. Luồng chương trình
Khởi tạo danh sách từ make_orders().
Vòng lặp: in menu cho đến khi người dùng chọn (5) thoát
  Chọn 1: in ra danh sách đơn và tổng tiền thu hộ
  Chọn 2:
    Yêu cầu người dùng nhập mã đơn (kiểm tra trùng mã, rỗng)
    Yêu cầu người dùng nhập tên người nhận (kiểm tra rỗng)
    Yêu cầu người dùng nhập quận (kiểm tra rỗng)
    Yêu cầu người dùng nhập tiền thu hộ (kiểm tra rỗng, số nguyên không âm)
    Thỏa mãn điều kiện thì thêm đơn mới vào cuối danh sách và in thông báo
  Chọn 3:
    Yêu cầu người dùng nhập mã đơn cần tra cứu
      Tìm thấy: in thông tin đơn và số lần so sánh
      Không tìm thấy: thông báo không tìm thấy và số lần so sánh
  Chọn 4:
    Yêu cầu người dùng nhập tên quận cần đếm
      In số lượng đơn thuộc quận đó (kể cả khi bằng 0)
  Chọn 5: in thông báo tạm biệt và thoát vòng lặp
  Khác 1-5: in thông báo lựa chọn không hợp lệ và hỏi lại

## 3. Số lần so sánh của tra cứu

| Trường hợp  | 5 đơn mẫu |             n đơn             |
| ------------|-----------|-------------------------------|
|  Mã ở đầu   |     1     | Tốt nhất 1 ( n>= 1; nếu n = 0)|
| Mã ở cuối   |     5     | Xấu nhất n                    |
| Mã không có |     5     | Xấu nhất n                    |

## 4. Big-O

| Chức năng |      Big-O thời gian    | Lý do |
|-----------|-------------------------|-------
|     1     |           O(n)          | Mỗi lần duyệt sẽ cần duyệt qua toàn bộ mảng để hiển thị
|     2     |           O(n)          | Mỗi lần thêm sẽ cần kiểm tra xem đã có mã đơn đó hay chưa để thêm dữ liệu mới khác
|     3     |           O(n)          | Mỗi lần tra cứu sẽ cần kiểm tra toàn bộ mảng xem mã đó có tồn tại hay không
|     4     |           O(n)          | Mỗi lần đếm sẽ cần duyệt qua toàn bộ mảng để kiểm tra quận và đếm số đơn khớp
