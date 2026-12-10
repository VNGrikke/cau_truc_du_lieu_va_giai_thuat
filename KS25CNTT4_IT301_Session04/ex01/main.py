"""Giao diện dòng lệnh Highlands Membership CLI."""

from tich_diem import count_big, largest, tier, total_points


SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]
MONEY_ERROR = "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
THRESHOLD_ERROR = "Lỗi: Ngưỡng phải là số nguyên dương"


def format_amount(amount):
    """Hiển thị số nguyên với dấu chấm phân cách hàng nghìn."""
    digits = str(amount)
    groups = []
    while digits:
        groups.append(digits[-3:])
        digits = digits[:-3]
    return ".".join(reversed(groups)) or "0"


def show_menu():
    """In menu chính."""
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def read_integer(prompt):
    """Đọc số nguyên; trả None nếu dữ liệu nhập không phải số nguyên."""
    raw_value = input(prompt).strip()
    try:
        return int(raw_value)
    except (ValueError, EOFError):
        return None


def main(initial_bills=None):
    bills = SAMPLE_BILLS.copy() if initial_bills is None else initial_bills.copy()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            if not bills:
                print("Chưa có hóa đơn nào.")
                continue
            for index, bill in enumerate(bills, start=1):
                print(str(index) + ". " + format_amount(bill) + "đ")
            points = total_points(bills)
            print("Điểm: " + str(points) + " - Hạng: " + tier(points))
        elif choice == "2":
            amount = read_integer("Số tiền hóa đơn (đồng): ")
            if amount is None or not 1000 <= amount <= 5000000:
                print(MONEY_ERROR)
                continue
            bills.append(amount)
            points = total_points(bills)
            print(
                "Đã thêm hóa đơn " + format_amount(amount)
                + "đ. Điểm mới: " + str(points) + "."
            )
        elif choice == "3":
            threshold = read_integer("Ngưỡng (đồng): ")
            if threshold is None or threshold <= 0:
                print(THRESHOLD_ERROR)
                continue
            count = count_big(bills, threshold)
            print(
                "Có " + str(count) + " hóa đơn từ "
                + format_amount(threshold) + "đ trở lên."
            )
        elif choice == "4":
            bill = largest(bills)
            if bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print("Hóa đơn lớn nhất: " + format_amount(bill) + "đ")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
