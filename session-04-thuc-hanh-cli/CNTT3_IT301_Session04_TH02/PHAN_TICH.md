# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | int, float | Đã lưu: gửi <tiền>, lãi <lãi_suất>%/năm. | Bẫy 4: Lỗi: <thông báo> |
| 2 | int | Sau <n> tháng: <tiền> | Chưa nhập 1: Chưa nhập tiền gửi và lãi suất (chức năng 1).; Bẫy 4: Lỗi: <thông báo> |
| 3 | int | Cần <k> tháng để đạt <tiền>. | Chưa nhập 1: Chưa nhập tiền gửi và lãi suất (chức năng 1).; Bẫy 1: Số dư không tăng, không bao giờ đạt mục tiêu; Bẫy 2: Cần hơn 600 tháng để đạt mục tiêu; Bẫy 3: 0 tháng; Bẫy 4: Lỗi: <thông báo> |
| 4 | int | Năm <i>: <tiền> | Chưa nhập 1: Chưa nhập tiền gửi và lãi suất (chức năng 1).; Bẫy 4: Lỗi: <thông báo> |
| 5 | Không nhập | In lời chào và thoát | Không có |
| Menu | str / int | Vào chức năng tương ứng | Bẫy 4: Lỗi: <thông báo> |

## 2. Luồng chương trình

1. Khởi tạo principal = None, rate_bps = None.
2. Lặp vô hạn while True: in menu chính, đọc lựa chọn choice.
3. Chọn 1: kiểm tra tiền gửi và lãi suất qua parse_money, parse_rate; đúng thì lưu và in xác nhận, sai in Lỗi: <thông báo>.
4. Chọn 2, 3, 4: nếu chưa nhập mục 1 thì in Chưa nhập tiền gửi và lãi suất (chức năng 1). và quay lại menu.
5. Chọn 2: đọc n (1–600), gọi balance_after và in kết quả (sai in Lỗi: <thông báo>).
6. Chọn 3: đọc mục tiêu, gọi months_to_reach và in số tháng (bắt bẫy 1, 2, 3, 4 in lỗi tương ứng).
7. Chọn 4: đọc số năm (1–50), gọi yearly_table và in từng năm (sai in Lỗi: <thông báo>).
8. Chọn 5: in lời chào và break; nhập khác 1–5: in lỗi và lặp lại.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | months == 0 trả về balance | balance_after(balance + balance * rate_bps // 120000, rate_bps, months - 1) | Mỗi bước giảm months đi 1 nên chắc chắn về 0. |
| months_to_reach | balance >= target trả về months; lãi == 0 báo lỗi; months >= 600 báo lỗi | months_to_reach(balance + lãi_tháng, rate_bps, target, months + 1) | Lãi = 0 dừng ngay; lãi > 0 thì balance tăng ít nhất 1đ/tháng và months tăng 1 nên chắc chắn đạt target hoặc chạm trần 600. |
| yearly_table | years == 0 trả về [] | prev = yearly_table(balance, rate_bps, years - 1), tính tiếp 12 tháng từ cuối prev bằng balance_after rồi nối vào prev | Mỗi bước giảm years đi 1 nên chắc chắn về 0. |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

Số tầng gọi tối đa: 601 tầng (từ months = 0 đến months = 600).
Lý do: Python giới hạn mặc định tối đa 1.000 tầng đệ quy (RecursionError). Chặn trần ở 600 tháng giúp ngăn xếp lời gọi luôn dưới 1.000 tầng và không bao giờ tràn bộ nhớ.
