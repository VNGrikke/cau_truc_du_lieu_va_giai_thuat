"""Nghiệp vụ lịch suất chiếu Galaxy Cinema."""


def make_shows():
    """Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120],
            ["S3", "Mắt Biếc 2", "14:00", 5], ["S4", "Hoạt hình Tí Hon", "10:45", 0],
            ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    value = text.strip()
    message = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    if (len(value) != 5 or value[2] != ":"
            or any(char not in "0123456789" for char in value[:2] + value[3:])):
        raise ValueError(message)
    hour, minute = int(value[:2]), int(value[3:])
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(message)
    return value


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0].upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")


def _read_integer(text):
    """Đọc số nguyên thập phân, từ chối dấu phân cách và phần lẻ."""
    value = text.strip()
    digits = value[1:] if value[:1] in ("+", "-") else value
    if not digits or any(char not in "0123456789" for char in digits):
        raise ValueError
    return int(value)


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất sau khi kiểm tra đủ dữ liệu; trả mã suất."""
    code = code.strip().upper()
    if not code or any(show[0].upper() == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")
    film = film.strip()
    if not film:
        raise ValueError("Tên phim không được để trống")
    time_value = check_time(time_text)
    try:
        seats = _read_integer(seats_text)
    except ValueError:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200") from None
    if not 0 <= seats <= 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([code, film, time_value, seats])
    return code


def comes_before(first, second, mode):
    """So sánh hai suất, dùng mã làm khóa phụ."""
    if mode == "gio":
        if first[2] != second[2]:
            return first[2] < second[2]
    elif mode == "ghe":
        if first[3] != second[3]:
            return first[3] > second[3]
    else:
        raise ValueError("Chế độ xếp không hợp lệ")
    return first[0].upper() < second[0].upper()


def sort_shows(shows, mode):
    """Trả list mới và số lượt Bubble sort, với mode là gio hoặc ghe."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Chế độ xếp không hợp lệ")
    result = shows.copy()
    passes = 0
    # Sau mỗi lượt, phần tử cuối đoạn đang xét đã ở đúng vị trí.
    for end in range(len(result) - 1, -1, -1):
        swapped = False
        passes += 1
        for index in range(end):
            if comes_before(result[index + 1], result[index], mode):
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    try:
        qty = _read_integer(qty_text)
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 10") from None
    if not 1 <= qty <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
