"""Nghiệp vụ quầy thuốc Long Châu: danh sách thuốc trên quầy lưu bằng mảng động tự cài.

Mỗi phần tử là một list [mã thuốc, tên thuốc, số hộp]. Lớp DrugArray dùng _data = [None] * capacity như vùng lưu trữ
có số ô cố định: chỉ đọc, gán theo chỉ số; đầy thì tạo vùng gấp đôi và chép sang (đếm vào copies).
"""

import re


class DrugArray:
    """Mảng động chứa thuốc trên quầy: capacity ban đầu 1, gấp đôi khi đầy, không thu gọn."""

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0                          # số phần tử đã chép khi đổi vùng lưu trữ
        self.checks = 0                          # số lần so sánh mã khi tìm

    def size(self):
        """Có sẵn. Số thuốc đang lưu."""
        return self._size

    def capacity(self):
        """Có sẵn. Số ô của vùng lưu trữ hiện tại."""
        return self._capacity

    def get(self, i):
        """Có sẵn. Phần tử tại chỉ số i (0 đến size() - 1); sai báo IndexError("Chỉ số ngoài phạm vi phần tử")."""
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def _resize(self, new_capacity):
        """Hàm phụ đổi vùng lưu trữ sang new_capacity và chép các phần tử hiện có theo chỉ số."""
        new_data = [None] * new_capacity
        # Chỉ sao chép các phần tử hợp lệ từ 0 đến _size - 1 bằng chỉ số
        for idx in range(self._size):
            new_data[idx] = self._data[idx]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        """Thêm item vào cuối; đầy thì gấp đôi số ô (dùng hàm phụ đổi vùng lưu trữ, đếm copies). Không dùng list.append trên _data."""
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        # Gán trực tiếp vào ô trống tiếp theo theo chỉ số
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        """Chỉ số đầu tiên của thuốc có mã code (không phân biệt hoa thường) hoặc None; mỗi lần so sánh mã tăng checks 1."""
        target = str(code).strip().upper()
        for idx in range(self._size):
            drug = self._data[idx]
            self.checks += 1
            if drug[0].upper() == target:
                return idx
        return None

    def items(self):
        """List các thuốc theo thứ tự (chỉ lấy size phần tử đầu, không lấy ô trống)."""
        result = [None] * self._size
        # Duyệt qua đúng _size phần tử đầu để bỏ qua vùng trống dư thừa
        for idx in range(self._size):
            result[idx] = self._data[idx]
        return result


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    """Có sẵn. DrugArray chứa 3 thuốc mẫu (đã đặt lại copies, checks về 0)."""
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = shelf.checks = 0
    return shelf


def _parse_positive_int(qty_text):
    """Kiểm tra và chuyển chuỗi/số lượng sang số nguyên dương; sai báo ValueError."""
    if type(qty_text) is bool:
        raise ValueError("Số hộp phải là số nguyên dương")
    if type(qty_text) is int:
        qty = qty_text
    elif type(qty_text) is str:
        cleaned = qty_text.strip()
        if not cleaned.isdigit():
            raise ValueError("Số hộp phải là số nguyên dương")
        qty = int(cleaned)
    else:
        raise ValueError("Số hộp phải là số nguyên dương")

    if qty <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    return qty


def _normalize_code(code):
    """Chuẩn hóa và kiểm tra mã thuốc có dạng LC và 3 chữ số."""
    if type(code) is not str:
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    normalized = code.strip().upper()
    if not re.fullmatch(r"LC\d{3}", normalized):
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    return normalized


def receive(shelf, code, name, qty_text):
    """Nhập thuốc: mã đã có thì cộng số hộp (bỏ qua tên), mã mới thì thêm vào cuối. Trả về ("cộng", thuốc) hoặc ("thêm", thuốc).
    Lỗi (quầy giữ nguyên): "Mã thuốc phải có dạng LC và 3 chữ số", "Số hộp phải là số nguyên dương", "Tên thuốc không được để trống"."""
    normalized_code = _normalize_code(code)
    qty = _parse_positive_int(qty_text)

    # Kiểm tra mã đã tồn tại trước khi yêu cầu tên thuốc mới
    existing_idx = shelf.find(normalized_code)
    if existing_idx is not None:
        drug = shelf.get(existing_idx)
        drug[2] += qty
        return ("cộng", drug)

    clean_name = name.strip() if type(name) is str else ""
    if not clean_name:
        raise ValueError("Tên thuốc không được để trống")

    new_drug = [normalized_code, clean_name, qty]
    shelf.append(new_drug)
    return ("thêm", new_drug)


def sell(shelf, code, qty_text):
    """Bán thuốc, trả về thuốc sau khi bán. Lỗi (quầy giữ nguyên): "Không có thuốc <MÃ>",
    "Số hộp phải là số nguyên dương", "Không đủ hàng: còn <n> hộp"."""
    normalized_code = _normalize_code(code)
    qty = _parse_positive_int(qty_text)

    idx = shelf.find(normalized_code)
    if idx is None:
        raise ValueError(f"Không có thuốc {normalized_code}")

    drug = shelf.get(idx)
    current_qty = drug[2]
    if qty > current_qty:
        raise ValueError(f"Không đủ hàng: còn {current_qty} hộp")

    drug[2] = current_qty - qty
    return drug