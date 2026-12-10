# Phân tích lỗi: bảng giá cước theo km

## 1. last() với bảng 4 mức
Với bảng 4 mức (size() = 4), last() gọi self.get(4). Chỉ số 4 không hợp lệ vì chỉ số hợp lệ theo đặc tả là từ 0 đến size() - 1 (0 đến 3). Cần sửa last() thành self.get(self.size() - 1) (kèm kiểm tra bảng rỗng nếu cần).

## 2. Điều kiện trong _check; vì sao lỗi là list index out of range
Điều kiện i < 0 or i > self.size() cho qua các chỉ số từ 0 đến size(). Chỉ số i = size() (như 4) bị cho qua sai. Khi gọi last() trên bảng 4 mức, i = 4 vượt qua _check rồi thực thi self._data[4] trực tiếp trên list độ dài 4, dẫn đến IndexError: list index out of range của Python thay vì thông báo đặc tả.

| Chỉ số | Đặc tả                                          |               _check của mã hiện tại            |
|--------|-------------------------------------------------|-------------------------------------------------|
|   -1   | Báo IndexError("Chỉ số ngoài phạm vi bảng giá") | Báo IndexError("Chỉ số ngoài phạm vi bảng giá") |
|    3   |                       Hợp lệ                    |                 Hợp lệ                          |
|    4   | Báo IndexError("Chỉ số ngoài phạm vi bảng giá") |  Cho qua sai (hợp lệ theo điều kiện i > size()) |

## 3. _data và size() sau set(1, 11000)
Sau set(1, 11000) ở mã cũ: _data thành [12000, 11000, 10000, 9000, 8000] và size() thành 5. Nguyên nhân do dùng self._data.insert(i, value) thay vì gán tại chỗ self._data[i] = value. Với n = 4 và i = 1, thao tác dịch n - i = 3 tham chiếu sang phải; chi phí là O(n) (trường hợp xấu nhất O(n)).

## 4. Big-O sau khi sửa

| Thao tác | Big-O |
|----------|-------|
|    get   |  O(1) |
|    set   |  O(1) |
|    size  |  O(1) |
|    last  |  O(1) |

## 5. Vì sao không đọc thẳng _data
Đọc thẳng table._data[-1] phá vỡ tính đóng gói và đặc tả ADT, khiến mã bên ngoài phụ thuộc cấu trúc nội bộ _data. Khi đổi cách lưu trữ hoặc gặp bảng rỗng, mã gọi trực tiếp dễ lỗi hoặc không tuân theo hợp đồng của FareTable.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Bảng 1 mức [12000]: size(), get(0), last() | size() = 1, get(0) = 12000, last() = 12000 | Đạt (1, 12000, 12000) |
| Chỉ số bằng size(): get(4) trên bảng 4 mức | Báo IndexError("Chỉ số ngoài phạm vi bảng giá") | Đạt (báo đúng IndexError("Chỉ số ngoài phạm vi bảng giá")) |
| Chỉ số âm: get(-1) và set(-1, 5000) | Báo IndexError("Chỉ số ngoài phạm vi bảng giá") | Đạt (cả hai đều báo đúng IndexError) |
| Sửa giá mức cuối: set(3, 7500) trên bảng 4 mức | last() = 7500, size() = 4, các mức đầu giữ nguyên | Đạt (last() = 7500, size() = 4, [12000, 10000, 9000, 7500]) |