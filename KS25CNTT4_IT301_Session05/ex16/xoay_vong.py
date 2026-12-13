"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers."""
    if not drivers:
        return []

    shift = k % len(drivers)
    rotated = drivers.copy()
    # Mỗi pop(0) dồn các tham chiếu còn lại; thời gian O(n * shift), bộ nhớ O(n).
    for _ in range(shift):
        first_driver = rotated.pop(0)
        rotated.append(first_driver)
    return rotated


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai."""
    if not drivers:
        return []

    shift = k % len(drivers)
    # Cắt hai đoạn rồi nối thành list mới: O(n) thời gian và O(n) bộ nhớ phụ.
    return drivers[shift:] + drivers[:shift]


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn."""
    if not drivers:
        return "Chưa có tài xế nào trong hàng."

    rotated = rotate_v2(drivers, k)
    next_drivers = ", ".join(rotated[1:3])
    return (
        f"Sau {k} lượt, tài xế ưu tiên: {rotated[0]}, "
        f"tiếp theo: {next_drivers}"
    )


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])

