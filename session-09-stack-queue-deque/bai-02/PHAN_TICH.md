# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại

Mã hiện tại chỉ kiểm tra dấu mở thuộc "([{" và dấu đóng thuộc ")]}" độc lập nên matches("{", "]") vẫn trả về True.

Viết lại:
(open_ch, close_ch) in (("(", ")"), ("[", "]"), ("{", "}"))

## 2. Chạy tay mẫu thiếu dấu đóng

Mẫu: "Đơn (dự kiến {ngay}"

| Ký tự | Ngăn xếp sau ký tự |
|-------|--------------------|
| (     | ["("]              |
| {     | ["(", "{"]         |
| }     | ["("]              |

Khi hết chuỗi, ngăn xếp vẫn còn ["("], nhưng hàm lại trả về True vì chưa kiểm tra ngăn xếp rỗng ở cuối.

## 3. Chạy tay mẫu đóng thừa; cách sửa

Mẫu: "Hoàn tiền) cho đơn {ma_don}"
Gặp dấu ")" khi ngăn xếp đang rỗng, dòng top = stack.pop() gây lỗi IndexError làm dừng chương trình.

Cách sửa: kiểm tra if not stack: return False trước khi gọi stack.pop().

## 4. Ba kiểu sai và ba dòng xử lý

| Kiểu sai  | Dòng xử lý                            |
|-----------|---------------------------------------|
| Lệch cặp  | if not matches(top, ch): return False |
| Đóng thừa | if not stack: return False            |
| Mở thừa   | return len(stack) == 0                |

## 5. Số lần push, pop; Big-O

Với mẫu dài n ký tự: thực hiện nhiều nhất n/2 lần push và n/2 lần pop.
Thời gian chạy: O(n). Bộ nhớ phụ: O(n).

## 6. Bộ dữ liệu thử

| Dữ liệu                    | Kết quả mong đợi | Sau khi sửa |
|----------------------------|------------------|-------------|
| "" (chuỗi rỗng)            | True             | Đúng        |
| "([)]"                     | False            | Đúng        |
| ")("                       | False            | Đúng        |
| "{[()]}" (lồng sâu 3 tầng) | True             | Đúng        |
| "(([{" (chỉ có dấu mở)     | False            | Đúng        |

## 7. Đề xuất chỉ đếm số dấu mở và đóng

Cách chỉ đếm tổng số dấu mở bằng tổng số dấu đóng sẽ sai với mẫu "([)]" (có 2 dấu mở, 2 dấu đóng nhưng sai thứ tự lồng nhau).
