"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục GHTK.

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn: trả về bản sao danh sách đơn mẫu."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Định dạng một đơn thành một dòng mô tả."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về (số đơn, tổng tiền thu hộ)."""
    total = 0
    for order in orders:
        total += order[3]
    return len(orders), total

print(total_cod(SAMPLE_ORDERS))

def find_order(orders, code):
    """Tìm tuần tự, trả về (đơn hoặc None, số mã đã so sánh)."""
    normalized_code = str(code).strip().upper()
    comparisons = 0
    for order in orders:
        comparisons += 1
        if order[0].strip().upper() == normalized_code:
            return order, comparisons
    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """Kiểm tra và thêm đơn vào cuối danh sách.

    Báo ValueError với thông báo cụ thể nếu dữ liệu không hợp lệ.
    """
    normalized_code = str(code).strip().upper()
    normalized_name = str(name).strip()
    normalized_district = str(district).strip()

    if not normalized_code:
        raise ValueError("Mã đơn không được để trống")
    if any(order[0].strip().upper() == normalized_code for order in orders):
        raise ValueError(f"Mã đơn {normalized_code} đã tồn tại")
    if not normalized_name:
        raise ValueError("Người nhận không được để trống")
    if not normalized_district:
        raise ValueError("Quận không được để trống")

    try:
        cod = int(str(cod_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm") from None
    if cod < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    new_order = [normalized_code, normalized_name, normalized_district, cod]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Đếm đơn theo quận, bỏ khoảng trắng hai đầu và không phân biệt hoa thường."""
    normalized_district = str(district).strip().casefold()
    return sum(
        1 for order in orders
        if order[2].strip().casefold() == normalized_district
    )
