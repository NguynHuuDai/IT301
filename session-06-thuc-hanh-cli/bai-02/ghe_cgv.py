"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    if type(rows) is not int or type(cols) is not int:
        raise ValueError("Kích thước phòng không hợp lệ")
    if not (1 <= rows <= 26) or not (1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")

    # Tạo từng hàng riêng biệt để tránh dùng chung tham chiếu list giữa các hàng
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    if type(text) is not str:
        raise ValueError("Ghế không hợp lệ")

    cleaned = text.strip().upper()
    if len(cleaned) < 2 or not cleaned[0].isalpha() or not cleaned[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")

    row_idx = ord(cleaned[0]) - ord("A")
    col_idx = int(cleaned[1:]) - 1

    rows = len(hall)
    cols = len(hall[0]) if rows > 0 else 0
    if row_idx < 0 or row_idx >= rows or col_idx < 0 or col_idx >= cols:
        raise ValueError("Ghế ngoài phòng chiếu")

    return row_idx, col_idx


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row_idx, col_idx = parse_seat(hall, text)
    seat_code = f"{chr(65 + row_idx)}{col_idx + 1}"

    if hall[row_idx][col_idx] == "X":
        raise ValueError(f"Ghế {seat_code} đã có người đặt")

    hall[row_idx][col_idx] = "X"
    return seat_code


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row_idx, col_idx = parse_seat(hall, text)
    seat_code = f"{chr(65 + row_idx)}{col_idx + 1}"

    if hall[row_idx][col_idx] == ".":
        raise ValueError(f"Ghế {seat_code} chưa được đặt")

    hall[row_idx][col_idx] = "."
    return seat_code


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    empty_seats = 0
    total_seats = 0
    for row in hall:
        for seat in row:
            total_seats += 1
            if seat == ".":
                empty_seats += 1
    return empty_seats, total_seats


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if type(k) is not int or k <= 0:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    for row_idx, row in enumerate(hall):
        streak = 0
        row_label = chr(65 + row_idx)
        # Duyệt một lượt từ trái sang phải trên từng hàng
        for col_idx, seat in enumerate(row):
            if seat == ".":
                streak += 1
                if streak == k:
                    start_col = col_idx - k + 1
                    return f"{row_label}{start_col + 1}", f"{row_label}{col_idx + 1}"
            else:
                streak = 0

    return None