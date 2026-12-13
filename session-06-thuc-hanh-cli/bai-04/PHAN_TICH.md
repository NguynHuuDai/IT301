# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Lộ trình dạng 1. A -> 2. B -> ... (hoặc thông báo rỗng nếu không có điểm dừng) | Lộ trình rỗng hoặc 1 điểm: hiển thị an toàn, không báo lỗi |
| 2 | pos (int/str số), name (str) | Đã chèn vào vị trí <i> (dịch <k> điểm). | Vị trí ngoài 1..n+1 hoặc không phải số nguyên: báo lỗi phạm vi vị trí; tên trống: báo lỗi tên trống; giữ nguyên lộ trình |
| 3 | pos (int/str số) | Đã xóa <tên> (dịch <k> điểm). | Lộ trình rỗng hoặc vị trí ngoài 1..n hoặc không phải số nguyên: báo lỗi tương ứng; giữ nguyên lộ trình |
| 4 (Menu phụ 1) | Không có | Đảo ngược lộ trình và in số lần đổi chỗ | Lộ trình rỗng hoặc 1 điểm: 0 lần đổi chỗ, giữ nguyên |
| 4 (Menu phụ 2) | k (int/str số) | Xoay bắt đầu từ điểm thứ k và in số lần đổi chỗ | k ngoài phạm vi hoặc không phải số nguyên: báo lỗi theo quy tắc; k = 1 giữ nguyên; k = n đưa điểm cuối lên đầu |
| 5 | Không có | Thoát vòng lặp menu | Không có |
| Menu | choice (str) | Mở chức năng 1 đến 5 hoặc thao tác phụ | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. (menu phụ sai: thông báo tương ứng) |

## 2. Luồng chương trình

1. Khởi tạo lộ trình mẫu 5 điểm bằng make_route(); các hàm trong lo_trinh.py không gọi input() hay print().
2. Vòng lặp menu chính trong main.py in tiêu đề và 5 lựa chọn, đọc choice; nếu không phải 1-5 thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và lặp lại.
3. Chọn 1 (Xem lộ trình): in các điểm theo dạng 1. <tên> -> 2. <tên> -> ...
4. Chọn 2 (Chèn điểm dừng): đọc vị trí (1..n+1) và tên điểm; kiểm tra hợp lệ và gọi insert_stop dịch các phần tử từ cuối về vị trí chèn (đi ngược chiều để tránh ghi đè mất dữ liệu), in Đã chèn vào vị trí <i> (dịch <k> điểm).
5. Chọn 3 (Xóa điểm dừng): đọc vị trí (1..n); kiểm tra hợp lệ và gọi remove_stop dịch các phần tử từ vị trí xóa + 1 lên trước (đi xuôi chiều để không ghi đè mất dữ liệu), in Đã xóa <tên> (dịch <k> điểm).
6. Chọn 4 (Sắp lại lộ trình): mở menu phụ (1 đảo ngược, 2 bắt đầu từ điểm thứ k), thực hiện tại chỗ bằng reverse_range / reverse_route / rotate_route không dùng insert, pop(i), reverse(), [::-1], reversed(), cắt lát hay tạo list mới; in số lần đổi chỗ.
7. Chọn 5 (Thoát): thoát vòng lặp và kết thúc chương trình.

## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n điểm | n - (i - 1) điểm (với vị trí chèn i từ 1..n+1) | 0 điểm | O(n) |
| Xóa | n - 1 điểm | n - i điểm (với vị trí xóa i từ 1..n) | 0 điểm | O(n) |

## 4. Xoay bằng ba lần đảo

Giả sử lộ trình ban đầu gồm 5 điểm [D1, D2, D3, D4, D5], bắt đầu từ điểm thứ k = 3 (tức chỉ số 2, đoạn sau gồm D3..D5 chuyển lên đầu, đoạn đầu D1..D2 chuyển xuống cuối):

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu | [D2, D1, D3, D4, D5] |
| Đảo đoạn sau | [D2, D1, D5, D4, D3] |
| Đảo cả list | [D3, D4, D5, D1, D2] |

Số lần đổi chỗ, bộ nhớ phụ:
- Vì sao ba lần đảo cho đúng kết quả: đảo riêng từng nửa làm đảo ngược thứ tự bên trong mỗi nửa; khi đảo toàn bộ danh sách thêm một lần nữa, thứ tự hai nửa đổi chỗ cho nhau đồng thời thứ tự bên trong từng nửa được khôi phục lại đúng chiều ban đầu.
- Số lần đổi chỗ theo n: tổng cộng khoảng n lần đổi chỗ (xấp xỉ floor((k-1)/2) + floor((n-k+1)/2) + floor(n/2), tối đa khoảng n phép hoán đổi), chạy trong O(n).
- Bộ nhớ phụ: O(1) bộ nhớ phụ vì đổi chỗ trực tiếp trên list hiện có bằng hai chỉ số, không tạo list mới hay cắt lát như cách nối lát cắt tốn O(n) bộ nhớ phụ.