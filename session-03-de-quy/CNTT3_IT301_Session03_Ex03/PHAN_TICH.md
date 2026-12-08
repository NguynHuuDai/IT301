# Phân tích lỗi: trò chơi "Mã may mắn"

## 1. Chạy tay reverse_code("ABC")

|       Lời gọi       |      Gọi tiếp       | Giá trị trả về |
|---------------------|---------------------|----------------|
| reverse_code("ABC") |  reverse_code("BC") |       "CBA"    |
| reverse_code("BC")  |  reverse_code("C")  |       "CB"     |
| reverse_code("C")   |  reverse_code("")   |       "C"      |
| reverse_code("")    |        Không        |       ""       |
Cách sửa phần ghép:
Đổi code[0] + reverse_code(code[1:]) thành reverse_code(code[1:]) + code[0] để ký tự đầu được đưa xuống cuối chuỗi

## 2. Chạy tay is_symmetric("7887")

| Lời gọi | Chuỗi |          Ghi chú          |
|---------|-------|---------------------------|
| 1       | "7887"| So sánh 7 và 7, bằng nhau |
| 2       | "88"  | So sánh 8 và 8, bằng nhau |
| 3       | ""    | Chuỗi rỗng, trả về True
## 3. Vì sao "121" vẫn đúng; mã độ dài lẻ thử thêm
Vì sau khi bỏ hai ký tự đầu và cuối, chuỗi còn lại là "2" nên chuỗi một ký tự luôn đối xứng

Thử thêm "12321":
 So sánh 1 và 1.
 So sánh 2 và 2.
 Còn "3" nên trả về True.
## 4. Cơ sở mới; kiểm tra với "", "11", "12"
Chuỗi rỗng luôn trả về True
1 đối xứng với 1 cũng là True
1 không đối xứng với 2 là False
## 5. Ba câu hỏi kiểm tra sau khi sửa
Trường hợp cơ sở là gì? Chuỗi rỗng và chuỗi một ký tự
Mỗi bước đệ quy có tiến đến trường hợp cơ sở không? Có, chuỗi được rút ngắn dần
Phần ghép kết quả đã đúng chưa? Có, ký tự đầu được ghép sau kết quả đệ quy
## 6. Số lời gọi với mã dài k ký tự; mã 5.000 ký tự
reverse_code: Có k + 1 lời gọi hàm (tính cả lời gọi chuỗi rỗng)
is_symmetric: Tối đa khoảng k/2 + 1 lời gọi

Với mã 5.000 ký tự:
 reverse_code: 5.001 lời gọi
 is_symmetric: Tối đa 2.501 lời gọi