# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Liệt kê từng dòng thuốc. Đang lưu    | Chỉ in lần size thuốc đầu, bỏ qua ô trống dư thừa;
|   |          | <size>/<capacity> ô, đã chép <copies>|  giữ nguyên quầy nếu lỗi                            |
| 2 | code (str), name (str), qty (int) | Đã cộng thêm <mã>: còn <n> hộp. hoặc Đã thêm mới <mã>: còn <n> hộp. | Mã sai dạng, số hộp không nguyên dương, tên trống với mã mới: thông báo theo docstring, giữ nguyên quầy |
| 3 | code (str) | Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã). hoặc Không có thuốc này (so sánh <k> mã). | Mã sai dạng hoặc không có: thông báo theo docstring |
| 4 | code (str), qty (int) | Thông báo bán thành công và số hộp còn lại theo docstring | Mã không có, số hộp không hợp lệ, bán quá số hộp đang có: thông báo theo docstring, giữ nguyên quầy |
| 5 | Không có | Thoát vòng lặp menu | Không có |
| Menu | choice (str hoặc int) | Mở chức năng 1 đến 5 | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo quầy bằng make_shelf() với DrugArray có capacity ban đầu là 1, size = 0, copies = 0, checks = 0, thêm 3 thuốc LC101, LC102, LC103 bằng append.
2. Vòng lặp menu trong main.py in tiêu đề và 5 lựa chọn, đọc choice; nếu ngoài 1..5 thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và lặp lại.
3. Chọn 1 (Xem quầy thuốc): lấy danh sách qua items() (chỉ duyệt size phần tử đầu, chỉ đọc/gán theo chỉ số), in từng dòng thuốc rồi in Đang lưu <size>/<capacity> ô, đã chép <copies> lần.
4. Chọn 2 (Nhập thuốc): đọc mã, tên, số hộp; kiểm tra hợp lệ. Nếu mã đã có thì cộng dồn số hộp; nếu mã mới thì gọi append (nếu size == capacity thì gọi hàm phụ đổi vùng lưu trữ gấp đôi capacity, chép size phần tử theo chỉ số, cập nhật copies).
5. Chọn 3 (Tra cứu thuốc): đọc mã, gọi find duyệt tìm và đếm số lần so sánh k, in Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã). hoặc Không có thuốc này (so sánh <k> mã).
6. Chọn 4 (Bán thuốc): đọc mã và số hộp bán, kiểm tra mã tồn tại, số hộp hợp lệ và không vượt quá số hộp đang có; trừ số hộp nếu hợp lệ, ngược lại giữ nguyên quầy và in thông báo theo docstring.
7. Chọn 5 (Thoát): thoát vòng lặp và kết thúc chương trình.

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 7 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 15 |
| 7 | 7 | 8 | 15 |
| 8 | 8 | 8 | 15 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc: khoảng nhỏ hơn 2n (tổng các lần nhân đôi 1 + 2 + 4 + 8 + ... trước khi thêm phần tử thứ n, ví dụ thêm 9 thuốc thì 1 + 2 + 4 + 8 = 15 lần chép trước khi ghi phần tử thứ 9). Thêm vào cuối vẫn nhanh tính trung bình vì các lần đổi vùng chép mảng chỉ xảy ra thưa thớt khi đầy, đa số lần thêm chỉ ghi trực tiếp vào chỉ số trống trong O(1), chia đều cho n lần thêm được chi phí trung bình O(1) khấu hao.

## 4. Tìm theo mã và Big-O

Số lần so sánh của find:
- Mã ở đầu danh sách: 1 lần so sánh.
- Mã ở cuối danh sách: n lần so sánh (với n là số thuốc đang có).
- Mã không có trong danh sách: n lần so sánh.

| Thao tác | Big-O | Lý do |
|---|---|---|
| append (không đổi vùng) | O(1) | Ghi trực tiếp vào ô theo chỉ số và tăng size, không cần chép phần tử |
| append (có đổi vùng) | O(n) | Tạo vùng mới gấp đôi capacity và chép n phần tử theo chỉ số; tính trung bình khấu hao là O(1) |
| find | O(n) | Duyệt tuần tự qua các thuốc từ đầu đến tối đa n phần tử để so sánh mã |
| items | O(n) | Duyệt qua size phần tử hợp lệ để lấy danh sách thuốc, bỏ qua các ô trống |