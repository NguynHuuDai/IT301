# Phân tích và thiết kế: thẻ thành viên Highlands


## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) |       Kết quả in ra khi hợp lệ         | Thông báo trong các bẫy |
|-----------|---------------------|----------------------------------------|-------------------------|
|     1     | Không nhập          |  Điểm: <p> - Hạng: <hạng>              | Lịch sử rỗng            |
|     2     |      int            |  Đã thêm hóa đơn <tiền>. Điểm mới: <p>.| Số tiền ngoài 1.000–5.000.000
|           |                     |                                        | Không phải số nguyên               
|     3     |      int            | Có <k> hóa đơn từ <ngưỡng> trở lên     | Có 0 hóa đơn từ <ngưỡng> trở lên
|           |                     |                                        | Ngưỡng phải là số nguyên dương
|     4     | Không nhập          |     Hóa đơn lớn nhất: <tiền>           | largest() trả None, in Chưa 
|           |                     |                                        | có hóa đơn nào
|     5     | Không nhập          | Cảm ơn quý khách. Hẹn gặp lại!         | Không có Menu chính
|           |                     |                                        | Lựa chọn số từ 1 đến 5
## 2. Luồng chương trình
Khởi tạo danh sách hóa đơn ban đầu từ SAMPLE_BILLS.
Lặp vô hạn while True: in menu chính, đọc chuỗi lựa chọn của người dùng.
Nếu chọn 1: danh sách rỗng thì in Chưa có hóa đơn nào.; ngược lại in từng hóa đơn kèm STT, tính tổng điểm p = 
total_points(bills), in Điểm:  - Hạng: <tier(p)>.

Nếu chọn 2: kiểm tra số nguyên trong khoảng 1.000 đến 5.000.000. Sai báo lỗi Bẫy 3; đúng thì thêm vào cuối danh sách, in Đã thêm hóa đơn <tiền>. Điểm mới: ..

Nếu chọn 3: kiểm tra số nguyên dương (> 0). Sai báo lỗi Bẫy 3; đúng thì gọi count_big(bills, threshold), in Có  hóa đơn từ <ngưỡng> trở lên..

Nếu chọn 4: gọi m = largest(bills). Nếu là None thì in Chưa có hóa đơn nào.; ngược lại in Hóa đơn lớn nhất: đ.

Nếu chọn 5: in Cảm ơn quý khách. Hẹn gặp lại!. rồi thoát vòng lặp.
Nhập khác 1–5: in lỗi Bẫy 4 và lặp lại.
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | bills rỗng thì trả 0 | bills[0] // 10000 + total_points(bills[1:]) | Cắt bỏ phần tử đầu mỗi bước làm độ dài list giảm 1 nên chắc chắn về 0. |
| count_big | bills rỗng thì trả 0 | (1 nếu bills[0] >= threshold ngược lại 0) + count_big(bills[1:], threshold) | Độ dài list hữu hạn và giảm 1 sau mỗi lần gọi nên chắc chắn chạm rỗng. |
| largest | bills rỗng thì trả None | Tìm max_rest = largest(bills[1:]); trả về bills[0] nếu max_rest là None hoặc bills[0] > max_rest, ngược lại trả max_rest | Mỗi lần gọi giảm 1 phần tử qua bills[1:] cho tới khi list rỗng. |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

total_points([45000, 120000, 59000]) = 4 + total_points([120000, 59000])
total_points([120000, 59000]) = 12 + total_points([59000])
total_points([59000]) = 5 + total_points([])
total_points([]) = 0 (cơ sở) -> trả ngược: 5 + 0 = 5 -> 12 + 5 = 17 -> 4 + 17 = 21

## 4. Hội viên có 5.000 hóa đơn

Hiện tượng: Chương trình bị dừng đột ngột và báo lỗi RecursionError (vượt quá độ sâu đệ quy tối đa).
Nguyên nhân: Python giới hạn mặc định tối đa 1.000 tầng đệ quy. Với 5.000 hóa đơn, hàm tạo ra 5.001 lời gọi lồng nhau gây tràn ngăn xếp (Stack Overflow), đồng thời cắt list bills[1:] liên tục làm tốn RAM.
