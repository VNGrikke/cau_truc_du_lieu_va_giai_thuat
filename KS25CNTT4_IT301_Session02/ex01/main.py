"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""

from don_hang import (
    add_order,
    count_by_district,
    find_order,
    format_order,
    make_orders,
    money,
    total_cod,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """In từng đơn kèm số thứ tự và tổng số đơn, tổng COD."""
    for index, order in enumerate(orders, start=1):
        print(f"{index}. {format_order(order)}")
    order_count, cod_total = total_cod(orders)
    print(f"Tổng: {order_count} đơn, thu hộ {money(cod_total)}")


def add_menu(orders):
    """Hỏi dữ liệu và thêm một đơn; dữ liệu sai chỉ in lỗi."""
    code = input("Nhập mã đơn: ")
    name = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")
    try:
        order = add_order(orders, code, name, district, cod_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm đơn {order[0]}. Hiện có {len(orders)} đơn.")


def find_menu(orders):
    """Tra cứu mã đơn và in số lần so sánh."""
    code = input("Nhập mã đơn: ").strip().upper()
    order, comparisons = find_order(orders, code)
    if order is None:
        print(f"Không tìm thấy đơn {code} (đã so sánh {comparisons} mã).")
    else:
        print(f"Tìm thấy: {format_order(order)} (đã so sánh {comparisons} mã).")


def district_menu(orders):
    """Đếm đơn theo quận; báo lỗi nếu tên quận trống."""
    district = input("Nhập tên quận: ").strip()
    if not district:
        print("Lỗi: Quận không được để trống")
        return
    count = count_by_district(orders, district)
    print(f"Quận {district.lower()} có {count} đơn.")


def main():
    """Lặp menu đến khi người dùng chọn thoát."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            add_menu(orders)
        elif choice == "3":
            find_menu(orders)
        elif choice == "4":
            district_menu(orders)
        else:
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
