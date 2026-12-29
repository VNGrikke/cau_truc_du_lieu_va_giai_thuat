"""Xếp khách lên máy bay theo nhóm, hàng và chữ ghế."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Trả về hàng và chữ ghế."""
    text = text.strip().upper()
    if len(text) in (2, 3):
        row_text = text[:-1]
        letter = text[-1]
        if row_text.isascii() and row_text.isdigit() and letter in "ABCDEF":
            row = int(row_text)
            if 1 <= row <= 40:
                return row, letter
    raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")


def group_rank(name):
    """Trả về hạng nhóm, từ 0 đến 2."""
    name = name.strip().casefold()
    for i in range(len(GROUPS)):
        if GROUPS[i].casefold() == name:
            return i
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Kiểm tra rồi thêm khách vào cuối danh sách."""
    ticket = ticket.strip().upper()
    digits = ticket[2:]
    if (len(ticket) != 6 or ticket[:2] != "VJ"
            or not digits.isascii() or not digits.isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for person in passengers:
        if person[0].upper() == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    rank = group_rank(group)
    row, letter = parse_seat(seat)
    seat = f"{row}{letter}"
    for person in passengers:
        if parse_seat(person[2]) == (row, letter):
            raise ValueError(f"Ghế {seat} đã có người")

    passengers.append([ticket, GROUPS[rank], seat])
    return ticket


def _boarding_key(person):
    """Nhóm trước, hàng lớn trước, chữ ghế nhỏ trước."""
    row, letter = parse_seat(person[2])
    return group_rank(person[1]), -row, letter


def boarding_order(passengers):
    """Xếp trên list mới bằng Insertion sort."""
    result = passengers.copy()
    for i in range(1, len(result)):
        current = result[i]
        key = _boarding_key(current)
        j = i - 1
        while j >= 0 and _boarding_key(result[j]) > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu và xóa họ khỏi danh sách chờ."""
    message = f"Số khách phải từ 1 đến {len(passengers)}"
    k_text = k_text.strip()
    if k_text.startswith("+"):
        k_text = k_text[1:]
    if not k_text.isascii() or not k_text.isdigit():
        raise ValueError(message)
    try:
        k = int(k_text)
    except ValueError:
        raise ValueError(message) from None
    if not 1 <= k <= len(passengers):
        raise ValueError(message)

    ordered = boarding_order(passengers)
    invited = [person[0] for person in ordered[:k]]
    # Giữ thứ tự check-in của khách còn lại.
    passengers[:] = [person for person in passengers if person[0] not in invited]
    return invited
