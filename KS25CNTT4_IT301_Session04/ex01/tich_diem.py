"""Các phép tính điểm và thống kê hóa đơn hội viên."""


def total_points(bills):
    """Tính tổng điểm; mỗi hóa đơn đóng góp số tiền // 10.000."""
    # Trường hợp cơ sở: không còn hóa đơn thì không cộng thêm điểm.
    if not bills:
        return 0
    # Tính điểm hóa đơn đầu rồi cộng kết quả đệ quy của phần còn lại.
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn có số tiền lớn hơn hoặc bằng ngưỡng."""
    # Trường hợp cơ sở: list rỗng không có hóa đơn nào đạt ngưỡng.
    if not bills:
        return 0
    # Cộng 1 nếu phần tử đầu đạt ngưỡng, rồi đếm phần còn lại.
    first_matches = 1 if bills[0] >= threshold else 0
    return first_matches + count_big(bills[1:], threshold)


def largest(bills):
    """Trả về hóa đơn lớn nhất, hoặc None nếu lịch sử rỗng."""
    # Trường hợp cơ sở: lịch sử rỗng không có giá trị lớn nhất.
    if not bills:
        return None
    if len(bills) == 1:
        return bills[0]
    # So sánh phần tử đầu với hóa đơn lớn nhất của phần còn lại.
    largest_in_tail = largest(bills[1:])
    return bills[0] if bills[0] > largest_in_tail else largest_in_tail


def tier(points):
    """Trả hạng hội viên theo tổng điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
