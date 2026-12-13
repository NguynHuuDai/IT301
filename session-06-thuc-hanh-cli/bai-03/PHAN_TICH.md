# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Liệt kê từng đơn hàng (mã đơn, trạng thái, số tiền). | Danh sách rỗng hoặc 1 đơn: không báo lỗi. |
| 2 | code (str), amount (int) | Thông báo nhận đơn thành công theo docstring. | Mã đơn sai dạng, số tiền không phải số nguyên dương: báo lỗi theo docstring, giữ nguyên danh sách. |
| 3 | code (str) | Đã hủy <k> đơn hủy. (hoặc thông báo theo docstring). | Mã sai dạng, không có đơn "MOI" với mã đó: báo lỗi theo docstring, giữ nguyên danh sách. |
| 4 (Menu phụ 1) | Không có | Đã bỏ <k> đơn hủy. Còn <n> đơn. | Danh sách rỗng, không có đơn hủy, toàn đơn hủy: chạy 1 lượt, giữ thứ tự đơn còn lại. |
| 4 (Menu phụ 2) | Không có | Đã gộp <k> đơn trùng. Còn <n> đơn. | A, B, A không gộp vì không liền nhau; danh sách rỗng hoặc 1 đơn: không lỗi. |
| 4 (Menu phụ 3) | Không có | Đã đảo thứ tự danh sách. | Danh sách rỗng hoặc 1 đơn: giữ nguyên, không lỗi. |
| 5 | Không có | Thoát vòng lặp menu. | Không có. |
| Menu | choice (str) | Mở chức năng hoặc thao tác tương ứng. | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. (menu phụ sai: thông báo tương ứng). |

## 2. Luồng chương trình

1. Khởi tạo danh sách 9 đơn mẫu bằng make_orders() (có 2 đơn "HUY" và các đơn trùng liền nhau như PC1003, PC1005; các hàm nghiệp vụ trong don_thuoc.py không gọi input() hay print()).
2. Vòng lặp menu chính trong main.py in tiêu đề và 5 lựa chọn, đọc choice; nếu sai thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và lặp lại.
3. Chọn 1 (Xem danh sách đơn): duyệt và in từng đơn [mã đơn, trạng thái, số tiền].
4. Chọn 2 (Nhận đơn): đọc mã đơn (PC + 4 chữ số) và số tiền; kiểm tra hợp lệ, nếu sai thì in Lỗi: ... và giữ nguyên danh sách, nếu đúng thì thêm đơn trạng thái "MOI" vào cuối.
5. Chọn 3 (Hủy đơn): đọc mã đơn, chuyển mọi đơn có mã đó đang "MOI" sang "HUY", in thông báo theo docstring (hoặc báo lỗi nếu không có đơn "MOI" phù hợp).
6. Chọn 4 (Dọn danh sách): mở menu phụ (1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự). Thực hiện tại chỗ trong 1 lượt (không dùng pop, remove, insert; đảo thứ tự dùng hai chỉ số, không dùng reverse(), [::-1], reversed()), cắt đuôi bằng del orders[k:] khi cần, in kết quả.
7. Chọn 5 (Thoát): thoát vòng lặp và kết thúc chương trình.

## 3. Chạy tay compact

Với 9 đơn mẫu (ví dụ mã và trạng thái: PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)), con trỏ ghi write bắt đầu từ 0, đọc read chạy từ 0 đến 8, đếm số lần gán assigns:

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 0 -> 1 | [PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 1 |
| 1 | giữ 1 | [PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 1 |
| 2 | 1 -> 2 | [PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 2 |
| 3 | 2 -> 3 | [PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 3 |
| 4 | giữ 3 | [PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 3 |
| 5 | 3 -> 4 | [PC1001, PC1003, PC1003, PC1005, PC1004, PC1005, PC1005, PC1005, PC1006] | 4 |
| 6 | 4 -> 5 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006] | 5 |
| 7 | 5 -> 6 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006] | 6 |
| 8 | 6 -> 7 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1005, PC1006] | 7 |

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Tối đa khoảng n^2 / 2 lần dịch vì mỗi lần xóa lại dịch phần tử phía sau | O(n^2) |
| Dồn tại chỗ | Tối đa n lần gán trong 1 lượt duyệt qua danh sách | O(n) |

Vì sao del orders[k:] ở cuối chỉ chạy một lần là chấp nhận được: khi xóa đoạn cuối bằng del orders[k:], không có phần tử nào phía sau phải dịch chuyển sang trái, chỉ giải phóng phần dư ở đuôi 1 lần duy nhất sau khi dồn xong nên chi phí vẫn tuyến tính và không làm treo chương trình.