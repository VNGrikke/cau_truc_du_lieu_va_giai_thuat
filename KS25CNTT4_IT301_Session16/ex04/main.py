"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets = make_show()
    scanned = set()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                seat = scan(tickets, scanned, input("Mã vé: "))
                print(f"Mời vào, ghế {seat}.")
            elif choice == "2":
                seat = refund(tickets, scanned, input("Mã vé: "))
                print(f"Đã hoàn vé, ghế {seat} được mở bán lại.")
            elif choice == "3":
                print("1. Số khách đã vào  2. Vé chưa vào")
                sub_choice = input("Chọn: ").strip()
                if sub_choice == "1":
                    print(arrived_line(tickets, scanned))
                elif sub_choice == "2":
                    pending = not_arrived(tickets, scanned)
                    print("Chưa vào: " + (", ".join(pending) if pending else "không có"))
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "4":
                print(arrived_line(tickets, scanned) + ". Đóng cửa phòng chiếu!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            print(arrived_line(tickets, scanned) + ". Đóng cửa phòng chiếu!")
            break


if __name__ == "__main__":
    main()
