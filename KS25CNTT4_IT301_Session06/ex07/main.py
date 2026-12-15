"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import MAX_ID, make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return

        match choice:
            case "1":
                try:
                    user_id = read_user_id("Mã người dùng: ")
                    add_turn(turns, str(user_id))
                except ValueError as error:
                    print("Lỗi: " + str(error))
                    continue
                print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")
            case "2":
                print("1. Giải pháp 1  2. Giải pháp 2")
                strategy = input("Chọn giải pháp: ").strip()
                if strategy == "1":
                    players = unique_v1(turns)
                elif strategy == "2":
                    players = unique_v2(turns)
                else:
                    print("Lựa chọn không hợp lệ.")
                    continue
                first_players = ", ".join(f"{user_id:06d}" for user_id in players[:10])
                print(f"{len(players)} người chơi: {first_players}")
            case "3":
                try:
                    user_id = read_user_id("Mã người dùng: ")
                except ValueError as error:
                    print("Lỗi: " + str(error))
                    continue
                print(f"{user_id:06d} đã lắc {count_turns(turns, user_id)} lượt.")
            case "4":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, v1_ms, v2_ms in benchmark(SIZES):
                    print(f"{n} | {v1_ms:.1f} | {v2_ms:.1f}")
            case "5":
                print("Đã khóa minigame. Tạm biệt!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


def read_user_id(prompt):
    """Đọc và kiểm tra mã người dùng dạng chuỗi từ 0 đến MAX_ID."""
    value = input(prompt).strip()
    if not value.isdigit():
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    user_id = int(value)
    if user_id > MAX_ID:
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    return user_id


if __name__ == "__main__":
    main()

