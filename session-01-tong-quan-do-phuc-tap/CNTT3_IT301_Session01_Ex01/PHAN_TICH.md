# Phân tích lỗi: tra cứu đơn hàng theo mã

## 1. Các giá trị của i với danh sách 4 đơn; đơn không bao giờ được xét
điều kiện hiện tại:

while i < len(orders) - 1:

với 4 đơn hàng thì i nhận giá trị 0,1,2
đơn hàng cuối cùng ở vị trí t3 sẽ ko được xét
## 2. Bảng chạy tay lần tra DH0903

| Lượt | i | checked | Đơn đang xét | Ghi chú |
|---   |---|---      |---           |---                    |
| 1    | 0 | 1       | vị trí 0     | xét đơn bình thường   |
| 2    | 1 | 1       | DH0902       |  đơn hủy gặp continue |
| 3    | 1 | 1       | DH0902       | lặp lại và không tăng i|

Vì sao vòng lặp không dừng: vì khi gặp đơn đã hủy thì continue bỏ qua i += 1 thì i sẽ luôn bằng 1 và vòng lặp sẽ chạy lặp vô hạn

## 3. Dòng lệnh bỏ qua i += 1 và cách viết lại thân vòng lặp
cách sửa:
while i < len(orders):
    checked += 1

    if orders[i]["status"] == "Đã hủy":
        i += 1
        continue

    if orders[i]["code"] == code:
        return i, checked

    i += 1
## 4. Đơn đã hủy có được cộng vào checked không
không, trong code cũ continue chạy trước checked += 1 nên đơn hủy ko dc tính
sau khi sửa thì checked += 1 được đặt trên đầu nên vòng lặp hủy cũng được tính
## 5. Tra mã DH0902 phải trả về gì
(None, 2)

vì DH0902 đã bị hủy nên được coi như không tồn tại, không được trả về vị trí 1
## 6. Số đơn đã xét trong trường hợp tốt nhất và xấu nhất
trường hợp tốt nhất khi mã cần tìm ở đơn đầu và chưa bị hủy thì số đơn đã xét = 1
trường hợp xấu nhất khi mã ở cuối danh sách hoặc không tồn tại thì số đơn đã xét = n
## 7. Ba bộ dữ liệu thử

Bộ    |	Dữ liệu |	Kết quả mong đợi	| Kết quả sau khi sửa
Mã có |	[DH0901, DH0903], cả hai chưa hủy |	(1, 2) |	(1, 2)
Mã không có |	[DH0901, DH0903], không có mã cần tìm | (None, 2) | (None, 2)
Danh sách rỗng |	[] |	(None, 0)	| (None, 0)