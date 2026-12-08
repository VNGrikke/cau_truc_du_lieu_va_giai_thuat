

def discounted_price(price, percent):
    """Trả về giá sau khi giảm percent%: làm tròn xuống đến nghìn đồng, không thấp hơn 1.000đ (xem đề, mục 2.1)."""
    # Kiểm tra ở đầu hàm để mọi lần tính giá đều áp dụng cùng một quy tắc.
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    discounted = price * (100 - percent) // 100
    rounded_down = (discounted // 1000) * 1000
    return max(1000, rounded_down)


def apply_discount_in_place(prices, percent):
    """Giảm giá ngay trên list prices, không tạo list mới, không trả về gì (xem đề, mục 2.2)."""
    # Gán từng phần tử theo chỉ số để không cấp phát một list chứa n giá mới.
    for index in range(len(prices)):
        prices[index] = discounted_price(prices[index], percent)
    # Không có return: hàm sửa list hiện có và trả về None.


def discounted_copy(prices, percent):
    """Trả về list mới chứa giá sau giảm; list prices giữ nguyên (xem đề, mục 2.3)."""
    # List comprehension tạo đúng một list kết quả, giữ thứ tự phần tử.
    return [discounted_price(price, percent) for price in prices]


def total_after_discount(prices, percent):
    """Trả về tổng tiền nếu mua mỗi sản phẩm một cái sau khi giảm, không tạo list nào (xem đề, mục 2.4)."""
    total = 0
    # Cộng dồn từng giá; không tạo list trung gian.
    for price in prices:
        total += discounted_price(price, percent)
    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]
    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))
    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "\ngiá gốc:", prices)
    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))
    print("Áp dụng tại chỗ trả về:", apply_discount_in_place(prices, 15))
    print("Giá sau khi áp dụng:", prices)
    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))
    try:
        discounted_copy(prices, 95)
    except ValueError as error:
        print("Giảm 95%:", error)
