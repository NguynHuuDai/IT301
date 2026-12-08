# Phân tích lỗi: số tháng tiết kiệm "Heo đất"

## 1. Chạy tay ví dụ 5 tháng

Tầng | balance   | Gọi tiếp  | Giá trị trả về
   1 | 1.000.000 | 1.800.000 | None
   2 | 1.800.000 | 2.600.000 | None
   3 | 2.600.000 | 3.400.000 | None
   4 | 3.400.000 | 4.200.000 | None
   5 | 4.200.000 | 5.000.000 | None
   6 | 5.000.000 | Không     | 0
Tầng trả về None và lý do; vì sao lỗi là TypeError:

Tầng 6 trả về 0. Các tầng phía trên trả về None vì thiếu return. Khi thực hiện None + 1 sẽ gây lỗi TypeError.

## 2. Điều kiện balance == goal và cơ sở đúng
    Điều kiện balance == goal bỏ sót trường hợp số dư vượt mục tiêu. Sửa thành balance >= goal
## 3. Góp 0đ: kiểm tra cần thêm
    Thêm if monthly <= 0: return None ở đầu hàm để tránh đệ quy vô hạn
## 4. Số tầng với mục tiêu 100 triệu; vì sao vẫn RecursionError
    Cần 2.000 tháng, tương ứng 2.001 tầng đệ quy tính cả tầng cơ sở. Python mặc định giới hạn khoảng 1.000 tầng nên gây RecursionError
## 5. Cách vòng lặp; so sánh bộ nhớ phụ

Cách     | Bộ nhớ phụ
Đệ quy   | O(n)
Vòng lặp | O(1)

## 6. Vì sao không dùng sys.setrecursionlimit(100000)
Có thể gây tràn stack, tốn bộ nhớ và không giải quyết được vấn đề thiết kế. Dùng vòng lặp an toàn hơn