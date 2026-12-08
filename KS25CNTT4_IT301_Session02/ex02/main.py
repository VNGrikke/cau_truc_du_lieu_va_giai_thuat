"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""

from kho_sach import (
    add_book,
    add_stock,
    find_book,
    format_book,
    make_books,
    money,
    sell_book,
    stock_summary,
    top_stock,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """In từng đầu sách, tổng số lượng và tổng giá trị tồn kho."""
    if not books:
        print("Kho sách đang trống.")
        return
    for index, book in enumerate(books, start=1):
        print(f"{index}. {format_book(book)}")
    book_count, quantity_total, value_total = stock_summary(books)
    print(
        f"Tổng: {book_count} đầu sách, {quantity_total} cuốn, "
        f"trị giá {money(value_total)}"
    )


def receive_menu(books):
    """Nhập thêm đầu sách đã có hoặc tạo đầu sách mới."""
    code = input("Mã sách: ").strip().upper()
    book = find_book(books, code)
    try:
        if book is not None:
            print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
            quantity_text = input("Số lượng nhập thêm: ")
            new_quantity = add_stock(book, quantity_text)
            print(f"Đã cộng thêm sách. Tồn mới: {new_quantity}.")
            return

        title = input("Tên sách: ")
        price_text = input("Giá bán (đồng): ")
        quantity_text = input("Số lượng nhập: ")
        new_book = add_book(books, code, title, price_text, quantity_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm sách mới {new_book[0]}. Kho có {len(books)} đầu sách.")


def sell_menu(books):
    """Bán sách, báo số tồn mới hoặc lỗi nghiệp vụ."""
    code = input("Mã sách: ").strip().upper()
    quantity_text = input("Số lượng bán: ")
    try:
        book = sell_book(books, code, quantity_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")


def top_menu(books):
    """In top 3 sách tồn nhiều; không thay đổi thứ tự kho."""
    if not books:
        print("Kho sách đang trống.")
        return
    print("Top 3 sách tồn nhiều nhất:")
    for index, book in enumerate(top_stock(books, 3), start=1):
        print(f"{index}. {format_book(book)}")


def main():
    """Lặp menu đến khi người dùng chọn thoát."""
    books = make_books()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        if choice == "1":
            show_books(books)
        elif choice == "2":
            receive_menu(books)
        elif choice == "3":
            sell_menu(books)
        elif choice == "4":
            top_menu(books)
        else:
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break


if __name__ == "__main__":
    main()
