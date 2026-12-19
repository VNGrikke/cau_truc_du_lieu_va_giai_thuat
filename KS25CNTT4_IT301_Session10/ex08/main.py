"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
try:
    from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark
except ImportError:
    from KS25CNTT4_IT301_Session10.ex08.cong_thuc import (
        Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark
    )

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def handle_view_prices(shop):
    """Chức năng 1: In công thức hiện tại và bảng giá khuyến mãi."""
    print(f"Công thức: {shop.formula}")
    for code, name, orig_price, promo_price in promo_prices(shop):
        print(f"{code} | {name} | {money(orig_price)} -> {money(promo_price)}")


def handle_set_formula(shop):
    """Chức năng 2: Nhập và áp dụng công thức mới; giữ công thức cũ nếu lỗi."""
    text = input("Công thức: ")
    try:
        applied = set_formula(shop, text)
        print(f"Đã áp dụng: {applied}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_test_formula():
    """Chức năng 3: Menu phụ chọn giải pháp 1 hoặc 2 để thử công thức với một giá."""
    print("Chọn giải pháp:")
    print("1. Giải pháp 1")
    print("2. Giải pháp 2")
    sub_choice = input("Chọn giải pháp (1-2): ").strip()
    if sub_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    text = input("Công thức: ")
    price_text = input("Giá gốc: ").strip()
    try:
        price = int(price_text)
    except ValueError:
        print("Lỗi: Giá gốc phải là số nguyên")
        return

    evaluator = eval_v1 if sub_choice == "1" else eval_v2
    try:
        result = evaluator(text, price)
        print(f"Kết quả: {money(result)}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_benchmark():
    """Chức năng 4: Đo và in bảng so sánh hai giải pháp."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms_v1, ms_v2 in benchmark(SIZES):
        print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return

        match choice:
            case "1":
                handle_view_prices(shop)
            case "2":
                handle_set_formula(shop)
            case "3":
                handle_test_formula()
            case "4":
                handle_benchmark()
            case "5":
                print("Đã lưu công thức. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
