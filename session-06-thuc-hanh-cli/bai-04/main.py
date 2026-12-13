"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    raw = input(prompt).strip()
    # Chấp nhận số nguyên âm/dương hợp lệ, loại chuỗi rỗng hoặc ký tự không phải số
    if not raw or (raw.startswith("-") and not raw[1:].isdigit()) or (not raw.startswith("-") and not raw.isdigit()):
        raise ValueError("Vị trí phải là số nguyên")
    return int(raw)


def _show_route(route):
    """In lộ trình theo dạng 1. A -> 2. B -> ..."""
    if not route:
        print("Lộ trình trống.")
        return
    parts = [f"{idx}. {stop}" for idx, stop in enumerate(route, start=1)]
    print(" -> ".join(parts))


def _arrange_menu(route):
    """Xử lý menu phụ chức năng 4."""
    print("1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k")
    sub_choice = input("Chọn thao tác: ").strip()
    if sub_choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
    elif sub_choice == "2":
        k = read_pos("Bắt đầu từ điểm thứ: ")
        swaps = rotate_route(route, k)
        print(f"Đã xoay ({swaps} lần đổi chỗ).")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _show_route(route)
        elif choice == "2":
            try:
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifted = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifted} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            try:
                pos = read_pos("Vị trí xóa: ")
                removed_name, shifted = remove_stop(route, pos)
                print(f"Đã xóa {removed_name} (dịch {shifted} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            try:
                _arrange_menu(route)
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()