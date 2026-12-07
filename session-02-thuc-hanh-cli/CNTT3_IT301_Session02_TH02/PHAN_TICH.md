# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy

1 | Không có | Danh sách kho và tổng | Không có
2 | str, str, int, int | Cộng dồn hoặc thêm sách | Dữ liệu trống hoặc số không hợp lệ
3 | str, int | Trừ tồn kho | Mã không tồn tại hoặc không đủ sách
4 | Không có | Top 3 sách tồn nhiều nhất | Không có
Menu | int | Thực hiện chức năng | Lựa chọn không hợp lệ

## 2. Luồng chương trình

Bước 1 Khởi tạo danh sách kho bằng hàm make_books()

Bước 2 Hiển thị menu và nhận lựa chọn

Bước 3 Kiểm tra lựa chọn và thực hiện chức năng tương ứng
    Chọn 1 thì hiển thị kho và tính tổng
    Chọn 2 thì kiểm tra mã và nhập sách
    Chọn 3 thì kiểm tra mã và bán sách
    Chọn 4 thì tìm Top 3 sách tồn nhiều nhất
    Chọn 5 thì đóng chương trình

Bước 4 Nếu dữ liệu không hợp lệ thì thông báo lỗi và tiếp tục chương trình

Bước 5 Lặp lại menu đến khi chọn 5

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Không dùng sort() trực tiếp trên kho vì làm thay đổi thứ tự ban đầu

Duyệt kho một lần và chỉ lưu tối đa 3 sách có số lượng tồn lớn nhất

Khi tồn bằng nhau thì giữ sách xuất hiện trước

Bộ nhớ phụ O(1)

## 4. Big-O

Chức năng | Big-O thời gian | Lý do
Xem kho | O(n) | Duyệt toàn bộ kho
Nhập sách | O(n) | Tìm mã sách
Bán sách | O(n) | Tìm mã sách
Top 3 | O(n) ||Duyệt kho một lần
