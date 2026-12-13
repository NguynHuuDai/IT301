"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    drugs = shelf.items()
    for index, drug in enumerate(drugs, start=1):
        code, name, qty = drug
        print(f"{index}. {code} | {name} | {qty} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def _handle_receive(shelf):
    """Chức năng 2: nhập thuốc."""
    code = input("Mã thuốc: ")
    name = input("Tên thuốc: ")
    qty_text = input("Số hộp: ")

    try:
        action, drug = receive(shelf, code, name, qty_text)
        drug_code, _, qty = drug
        if action == "cộng":
            print(f"Đã cộng thêm {drug_code}: còn {qty} hộp.")
        else:
            print(f"Đã thêm mới {drug_code}: còn {qty} hộp.")
    except ValueError as exc:
        print(f"Lỗi: {exc}")


def _handle_lookup(shelf):
    """Chức năng 3: tra cứu thuốc theo mã."""
    code = input("Mã thuốc: ")
    before_checks = shelf.checks

    try:
        idx = shelf.find(code)
    except ValueError as exc:
        print(f"Lỗi: {exc}")
        return

    checks = shelf.checks - before_checks
    if idx is not None:
        _, name, qty = shelf.get(idx)
        print(f"Vị trí {idx + 1}: {name}, còn {qty} hộp (so sánh {checks} mã).")
    else:
        print(f"Không có thuốc này (so sánh {checks} mã).")


def _handle_sell(shelf):
    """Chức năng 4: bán thuốc."""
    code = input("Mã thuốc: ")
    qty_text = input("Số hộp bán: ")

    try:
        drug = sell(shelf, code, qty_text)
        drug_code, _, qty = drug
        print(f"Đã bán {drug_code}: còn {qty} hộp.")
    except ValueError as exc:
        print(f"Lỗi: {exc}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            _handle_receive(shelf)
        elif choice == "3":
            _handle_lookup(shelf)
        elif choice == "4":
            _handle_sell(shelf)
        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()