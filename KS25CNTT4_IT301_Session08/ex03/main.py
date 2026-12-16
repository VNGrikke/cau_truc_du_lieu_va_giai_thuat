"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page, check_code


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    customers = make_list()
    try:
        while True:
            show_menu()
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                print("1. Toàn bộ  2. Một trang 3 khách")
                view = input("Chọn cách xem: ").strip()
                if view == "1":
                    print(customers.to_text())
                    print(f"Tổng: {customers.count()} khách")
                elif view == "2":
                    result = page(customers, input("Từ vị trí: "))
                    if isinstance(result, str):
                        print(f"Lỗi: {result}")
                    else:
                        for position, code in result:
                            print(f"{position}. {code}")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "2":
                result = deposit(customers, input("Mã khách: "))
                if isinstance(result, str):
                    print(f"Lỗi: {result}")
                else:
                    code, position = result
                    print(f"Đã nhận cọc của {code}, vị trí {position}.")
            elif choice == "3":
                code, error = check_code(customers, input("Mã khách: "))
                if error:
                    print(f"Lỗi: {error}")
                    continue
                result = prioritize(customers, code, input("Vị trí chèn: "))
                if isinstance(result, str):
                    print(f"Lỗi: {result}")
                else:
                    code, position = result
                    print(f"Đã chèn {code} vào vị trí {position}.")
            elif choice == "4":
                if customers.head is None:
                    print("Lỗi: Danh sách đặt cọc đang trống")
                    continue
                result = cancel_at(customers, input("Vị trí hủy: "))
                if isinstance(result, str):
                    print(f"Lỗi: {result}")
                else:
                    code, position = result
                    print(f"Đã hủy suất của {code} (vị trí {position}).")
            elif choice == "5":
                print("Đã lưu danh sách đặt cọc. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    except EOFError:
        return


if __name__ == "__main__":
    main()
