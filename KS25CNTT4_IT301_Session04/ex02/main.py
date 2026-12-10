"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    raw_value = input(prompt).strip()
    if not raw_value.isdigit():
        raise ValueError(message)
    value = int(raw_value)
    if not low <= value <= high:
        raise ValueError(message)
    return value


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return

        if choice == "1":
            try:
                new_principal = parse_money(input("Tiền gửi (đồng): "))
                new_rate_bp = parse_rate(input("Lãi suất (%/năm): "))
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            principal = new_principal
            rate_bp = new_rate_bp
            print(
                "Đã lưu: gửi " + money(principal)
                + ", lãi " + format_rate(rate_bp) + "%/năm."
            )
        elif choice in {"2", "3", "4"}:
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue
            if choice == "2":
                try:
                    months = read_count(
                        "Số tháng: ", 1, 600,
                        "Số tháng phải là số nguyên từ 1 đến 600",
                    )
                    result = balance_after(principal, rate_bp, months)
                except ValueError as error:
                    print("Lỗi: " + str(error))
                    continue
                print("Sau " + str(months) + " tháng: " + money(result))
            elif choice == "3":
                try:
                    target = parse_money(input("Mục tiêu (đồng): "))
                    months = months_to_reach(principal, rate_bp, target)
                except ValueError as error:
                    print("Lỗi: " + str(error))
                    continue
                print("Cần " + str(months) + " tháng để đạt " + money(target) + ".")
            else:
                try:
                    years = read_count(
                        "Số năm: ", 1, 50,
                        "Số năm phải là số nguyên từ 1 đến 50",
                    )
                except ValueError as error:
                    print("Lỗi: " + str(error))
                    continue
                balances = yearly_table(principal, rate_bp, years)
                print_yearly_table(balances)
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


def format_rate(rate_bp):
    """Đổi điểm cơ bản thành phần trăm với hai chữ số thập phân."""
    whole = rate_bp // 100
    fraction = str(rate_bp % 100).zfill(2)
    return str(whole) + "." + fraction


def print_yearly_table(balances):
    """In danh sách số dư cuối năm đã được tính bởi hàm nghiệp vụ."""
    for year, balance in enumerate(balances, start=1):
        print("Năm " + str(year) + ": " + money(balance))


if __name__ == "__main__":
    main()

