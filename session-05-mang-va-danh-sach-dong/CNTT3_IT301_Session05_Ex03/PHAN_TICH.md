# Phân tích lỗi: hàng chờ đặt xe tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

| Thao tác         | Nội dung hàng sau thao tác | Kết quả trả về                    |
|------------------|----------------------------|-----------------------------------|
| join YC01..YC04  | [YC01, YC02, YC03, YC04]   | None                              |
| serve() lần 1    | [YC01, YC02, YC03]         | YC04                              |
| serve() lần 2    | [YC01, YC02]               | YC03                              |
| position("YC04") | [YC01, YC02]               | ValueError: 'YC04' is not in list |

Thao tác làm sai thứ tự: serve() dùng self._items.pop() (LIFO thay vì FIFO).

## 2. serve đúng; Big-O; hàng 300 và 200.000 người
Rỗng trả None; có phần tử dùng self._items.pop(0), Big-O là O(n). 300 người: dịch tối đa 299 phần tử, vẫn nhanh. 200.000 người: dịch tối đa 199.999 phần tử, gọi nhiều lần sẽ chậm đáng kể.

## 3. position: vì sao nhỏ hơn một; mã không có
index() đếm từ 0 còn thứ tự đếm từ 1 nên thiếu 1 (cần + 1). Không có mã thì index() báo ValueError; cần kiểm tra trước để trả None.

## 4. cancel
remove(code) báo ValueError khi mã không có. Cần kiểm tra trước để trả False nếu không có, xóa và trả True nếu có.

## 5. Số phần tử phải xét trong trường hợp xấu nhất
Cả position và cancel đều xét tối đa n phần tử.

## 6. Bộ dữ liệu thử

| Dữ liệu                       | Kết quả mong đợi        | Sau khi sửa             |
|-------------------------------|-------------------------|-------------------------|
| Hàng rỗng: q.serve()          | None, size() = 0        | Đạt: None, size() = 0   |
| Hủy mã không có: cancel("YC99") | False, hàng giữ nguyên  | Đạt: False, giữ nguyên  |
| Mã đứng đầu: position("YC01") | 1                       | Đạt: 1                  |
| Mã đứng cuối: position("YC03")| 3                       | Đạt: 3                  |