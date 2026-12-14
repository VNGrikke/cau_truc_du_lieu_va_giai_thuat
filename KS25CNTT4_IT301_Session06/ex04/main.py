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
    value = input(prompt).strip()
    try:
        return int(value)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def main():
    route = make_route()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return

        match choice:
            case "1":
                if route:
                    display = " -> ".join(
                        f"{index}. {name}" for index, name in enumerate(route, start=1)
                    )
                    print(display)
                else:
                    print("Lộ trình trống.")
            case "2":
                try:
                    pos = read_pos("Vị trí chèn: ")
                    name = input("Tên điểm dừng: ")
                    shifted_count = insert_stop(route, pos, name)
                    print(f"Đã chèn vào vị trí {pos} (dịch {shifted_count} điểm).")
                except ValueError as error:
                    print("Lỗi: " + str(error))
            case "3":
                try:
                    pos = read_pos("Vị trí xóa: ")
                    name, shifted_count = remove_stop(route, pos)
                    print(f"Đã xóa {name} (dịch {shifted_count} điểm).")
                except ValueError as error:
                    print("Lỗi: " + str(error))
            case "4":
                print("1. Đảo ngược lộ trình")
                print("2. Bắt đầu từ điểm thứ k")
                try:
                    sub_choice = input("Chọn thao tác (1-2): ").strip()
                except EOFError:
                    return
                if sub_choice == "1":
                    swap_count = reverse_route(route)
                    print(f"Đã đảo ngược ({swap_count} lần đổi chỗ).")
                elif sub_choice == "2":
                    try:
                        pos = read_pos("Bắt đầu từ vị trí: ")
                        swap_count = rotate_route(route, pos)
                        print(f"Đã xoay ({swap_count} lần đổi chỗ).")
                    except ValueError as error:
                        print("Lỗi: " + str(error))
                else:
                    print("Lựa chọn không hợp lệ.")
            case "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()