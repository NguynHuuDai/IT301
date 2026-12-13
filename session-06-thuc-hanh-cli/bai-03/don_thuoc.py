"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

import re

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def _parse_code(code):
    """Kiểm tra và chuẩn hóa mã đơn dạng PC + 4 chữ số."""
    if type(code) is not str:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    normalized = code.strip().upper()
    if not re.fullmatch(r"PC\d{4}", normalized):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    return normalized


def _parse_positive_amount(amount_text):
    """Kiểm tra và chuyển số tiền thành số nguyên dương."""
    if type(amount_text) is bool:
        raise ValueError("Số tiền phải là số nguyên dương")
    if type(amount_text) is int:
        amount = amount_text
    elif type(amount_text) is str:
        cleaned = amount_text.strip()
        if not cleaned.isdigit():
            raise ValueError("Số tiền phải là số nguyên dương")
        amount = int(cleaned)
    else:
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    return amount


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    normalized_code = _parse_code(code)
    amount = _parse_positive_amount(amount_text)
    new_order = [normalized_code, "MOI", amount]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    normalized_code = _parse_code(code)
    cancelled_count = 0

    for order in orders:
        if order[0].upper() == normalized_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1

    if cancelled_count == 0:
        raise ValueError(f"Không có đơn {normalized_code} đang chờ")

    return cancelled_count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    write_idx = 0
    assign_count = 0
    cancelled_orders = []

    # Một lượt duyệt: dồn đơn MOI lên đầu tại chỗ và giữ lại đơn HUY để đặt vào phần cuối
    for read_idx in range(len(orders)):
        current = orders[read_idx]
        if current[1] == "MOI":
            orders[write_idx] = current
            write_idx += 1
            assign_count += 1
        else:
            cancelled_orders.append(current)

    kept_count = write_idx
    for item in cancelled_orders:
        orders[write_idx] = item
        write_idx += 1
        assign_count += 1

    return kept_count, assign_count


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    total_before = len(orders)
    kept_count, _ = compact(orders)
    # Cắt bỏ toàn bộ phần đuôi chứa đơn HUY trong một thao tác
    del orders[kept_count:]
    return total_before - kept_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    if not orders:
        return 0

    total_before = len(orders)
    write_idx = 1

    # Một lượt duyệt từ phần tử thứ 2: chỉ giữ nếu mã khác đơn đứng ngay trước đó
    for read_idx in range(1, len(orders)):
        if orders[read_idx][0] != orders[write_idx - 1][0]:
            orders[write_idx] = orders[read_idx]
            write_idx += 1

    del orders[write_idx:]
    return total_before - write_idx


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left_idx = 0
    right_idx = len(orders) - 1

    while left_idx < right_idx:
        orders[left_idx], orders[right_idx] = orders[right_idx], orders[left_idx]
        left_idx += 1
        right_idx -= 1