"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, trả (hàng, chữ); sai thì ValueError."""
    import re

    match = re.fullmatch(r"([0-9]{1,2})([A-F])", text.strip().upper())
    if match:
        row = int(match.group(1))
        if 1 <= row <= 40:
            return row, match.group(2)
    raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    normalized = name.strip().casefold()
    for rank, group in enumerate(GROUPS):
        if group.casefold() == normalized:
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    import re

    ticket = ticket.strip().upper()
    if not re.fullmatch(r"VJ[0-9]{4}", ticket):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    if any(person[0].upper() == ticket for person in passengers):
        raise ValueError(f"Hành khách đã check-in: {ticket}")
    rank = group_rank(group)
    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"
    if any(parse_seat(person[2]) == (row, letter) for person in passengers):
        raise ValueError(f"Ghế {normalized_seat} đã có người")
    # Chỉ cập nhật sau khi tất cả dữ liệu hợp lệ.
    passengers.append([ticket, GROUPS[rank], normalized_seat])
    return ticket


def _boarding_key(person):
    """Nhóm tăng, hàng giảm, chữ ghế tăng."""
    row, letter = parse_seat(person[2])
    return group_rank(person[1]), -row, letter


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = passengers.copy()
    for index in range(1, len(result)):
        current = result[index]
        current_key = _boarding_key(current)
        previous = index - 1
        # Dịch các khách có khóa lớn hơn sang phải.
        while previous >= 0 and _boarding_key(result[previous]) > current_key:
            result[previous + 1] = result[previous]
            previous -= 1
        result[previous + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay và xóa họ khỏi danh sách chờ."""
    message = f"Số khách phải từ 1 đến {len(passengers)}"
    value = k_text.strip()
    digits = value[1:] if value[:1] in ("+", "-") else value
    if not digits or any(char not in "0123456789" for char in digits):
        raise ValueError(message)
    try:
        count = int(value)
    except ValueError:
        raise ValueError(message) from None
    if not 1 <= count <= len(passengers):
        raise ValueError(message)
    invited = [person[0] for person in boarding_order(passengers)[:count]]
    invited_set = set(invited)
    # Giữ thứ tự check-in của những người còn chờ.
    passengers[:] = [person for person in passengers if person[0] not in invited_set]
    return invited
