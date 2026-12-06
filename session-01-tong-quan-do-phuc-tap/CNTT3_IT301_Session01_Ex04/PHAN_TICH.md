# Phân tích lỗi: báo cáo bảng giá

## 1. Dòng lệnh làm đổi thứ tự niêm yết; cách sửa; bộ nhớ phụ

prices.sort(reverse=True) làm thay đổi trực tiếp thứ tự giá niêm yết
cách sửa: dùng sorted(prices, reverse=True) để tạo list mới không sửa list gốc
bộ nhớ phụ sau khi sửa = O(n)
## 2. Chuyện gì xảy ra với ranked = prices.sort(reverse=True)
prices.sort() sắp xếp trực tiếp list và trả về None
vì thế biến ranked không nhận được danh sách đã sắp xếp như mong muốn dẫn đến lỗi thi thực hiện return ranked[:k]
## 3. Bản sao trong average_price

việc dùng copy = prices[:] tạo ra một list mới có cùng kích thước với danh sách gốc — nghĩa là 100000 sản phẩm thì phát sinh thêm 100.000 phần tử trong bộ nhớ. Ta có thể duyệt trực tiếp prices mà không cần tạo bản sao giúp đưa độ phức tạp bộ nhớ phụ từ O(n) về O(1)
## 4. ZeroDivisionError và cách sửa

lỗi xảy ra vì average_price([]) thực hiện phép chia cho 0

cách sửa: kiểm tra danh sách rỗng trước khi tính trung bình nếu rỗng thì trả về none
## 5. discounted = prices có tạo list mới không; lệnh làm giảm giá niêm yết
không tạo list mới, biến discounted và prices cùng tham chiếu đến một list

dòng discounted[i] = discounted[i] * (100 - percent) // 100 làm thay đổi giá niêm yết ban đầu
## 6. Cách viết cheapest_after_discount với bộ nhớ phụ O(1)
 không tạo list giá sau giảm, dùng một biến để lưu giá thấp nhất và một biến để tính giá sau giảm của từng sản phẩm

 duyệt lần lượt giá và tìm giá thấp nhất


## 7. Bảng độ phức tạp sau khi sửa

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `top_prices` | O(n log n) | O(n) |
| `average_price` | O(n) | O(1) |
| `cheapest_after_discount` | O(n) | O(1) |
