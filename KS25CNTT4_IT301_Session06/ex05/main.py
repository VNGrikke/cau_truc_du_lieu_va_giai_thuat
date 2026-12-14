"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def read_pos(prompt):
    value = input(prompt).strip()
    try:
        return int(value)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def main():
    txs = make_txs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return

        match choice:
            case "1":
                try:
                    k = int(input("Số giao dịch: ").strip())
                    if k < 0:
                        raise ValueError
                except ValueError:
                    print("Lỗi: Số giao dịch phải là số nguyên không âm")
                    continue

                for transaction in latest_first(txs, k):
                    print(
                        f"{transaction[0]} | {transaction[1]} | "
                        f"{money(transaction[2])}"
                    )
            case "2":
                content = input("Nội dung: ")
                amount_text = input("Số tiền (âm là tiền ra): ")
                try:
                    transaction = add_tx(txs, content, amount_text)
                except ValueError as error:
                    print("Lỗi: " + str(error))
                    continue
                print(f"Đã ghi {transaction[0]}: {money(transaction[2])}.")
            case "3":
                try:
                    n = int(input("Số phần tử (1-100): ").strip())
                    if not 1 <= n <= 100:
                        raise ValueError
                except ValueError:
                    print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                    continue

                print("số phần tử | getsizeof (byte)")
                for count, size in capacity_steps(n):
                    print(f"{count} | {size}")
            case "4":
                print("n | insert(0) (ms) | đọc từ cuối (ms)")
                for n, old_ms, new_ms in benchmark(SIZES):
                    print(f"{n} | {old_ms:.2f} | {new_ms:.2f}")
            case "5":
                print("Cảm ơn quý khách đã sử dụng MB Bank!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()
