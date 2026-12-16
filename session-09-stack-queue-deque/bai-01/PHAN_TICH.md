# Phân tích lỗi: chồng thùng hàng trên kệ

## 1. Chạy tay kịch bản (mã hiện tại)

Đỉnh đang bị coi là đầu list (chỉ số 0).
| Thao tác                 | _items sau thao tác        | Trả về                              |
|--------------------------|----------------------------|-------------------------------------|
| shelf = BoxStack()       | []                         | None                                |
| push TH01, TH02, TH03    | ["TH01", "TH02", "TH03"]   | None                                |
| peek()                   | ["TH01", "TH02", "TH03"]   | "TH01"                              |
| pop()                    | ["TH02", "TH03"]           | "TH01"                              |
| peek()                   | ["TH02", "TH03"]           | "TH02"                              |
| pop() x2                 | []                         | "TH02", "TH03"                      |
| is_empty()               | []                         | True                                |
| peek()                   | []                         | IndexError: list index out of range |

## 2. Đỉnh ở đầu hay cuối list; push và pop

Mã hiện tại: đỉnh ở đầu list, push() thêm cuối list, pop() lấy đầu list -> không cùng một đầu.
Cùng một đầu mới ra LIFO; khác đầu thành FIFO.

## 3. Số tham chiếu dịch; Big-O trước và sau khi sửa

n thùng:
Trước sửa: pop(0) dịch tối đa n - 1 tham chiếu; lấy hết tốn n(n - 1)/2 lần dịch. Big-O: pop O(n), lấy hết O(n^2).
Sau sửa: pop() cuối dịch 0 tham chiếu. Big-O: pop O(1), lấy hết O(n).

## 4. peek trên chồng rỗng

Truy cập _items[0] khi rỗng gây IndexError: list index out of range. Sửa: kiểm tra rỗng, raise IndexError("ngăn xếp rỗng"), trả về _items[-1].

## 5. Các thứ tự lấy ra có thể với 3 thùng

TH03, TH02, TH01
TH02, TH03, TH01
TH02, TH01, TH03
TH01, TH03, TH02
TH01, TH02, TH03
TH01, TH02, TH03 có thể xảy ra khi push và pop xen kẽ từng thùng.

## 6. Bộ dữ liệu thử
| Dữ liệu                | Kết quả mong đợi                                         | Sau khi sửa |
|------------------------|----------------------------------------------------------|-------------|
| Chồng rỗng             | is_empty() True, size() 0; peek/pop báo "ngăn xếp rỗng"  | Đúng        |
| Chồng 1 thùng ("TH01") | peek/pop "TH01", size 1 -> rỗng                          | Đúng        |
| Push sau khi pop       | Đỉnh là thùng vừa push sau pop                           | Đúng        |
| Peek liên tiếp 2 lần   | Trả về cùng mã đỉnh, size không đổi                      | Đúng        |


## 7. Đổi sang chuỗi nút

Đặt đỉnh ở head để push và pop đều O(1). Máy quét không cần sửa nếu giữ nguyên tên lớp, phương thức và lỗi.
