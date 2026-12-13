"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ mọi đơn đã hủy khỏi orders (list các bộ (mã, trạng thái)), giữ thứ tự đơn còn lại; trả về số đơn đã xóa."""
    write_index = 0
    original_length = len(orders)

    # Đọc từng phần tử một lần; ghi đè về phía đầu nên các phần tử chưa đọc
    # không bị ảnh hưởng. Mỗi đơn được kiểm tra đúng một lần: thời gian O(n).
    for read_index in range(original_length):
        order = orders[read_index]
        if not is_cancelled(order[1]):
            if write_index != read_index:
                orders[write_index] = order
            write_index += 1

    # Cắt phần đuôi một lần thay vì xóa từng phần tử gây dịch chuyển lặp lại.
    removed_count = original_length - write_index
    del orders[write_index:]
    return removed_count


def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất (cuối list) tại chỗ, theo đúng thứ tự; trả về số đơn đã bỏ."""
    original_length = len(orders)
    keep_count = max(0, min(k, original_length))
    dropped_count = original_length - keep_count

    # Dời từ trái sang phải trong đoạn nguồn: đích luôn <= nguồn, nên không
    # ghi đè phần tử cuối chưa đọc. Mỗi đơn được chép nhiều nhất một lần.
    start_index = original_length - keep_count
    for read_index in range(start_index, original_length):
        write_index = read_index - start_index
        if write_index != read_index:
            orders[write_index] = orders[read_index]

    # Xóa phần đuôi còn thừa trong một lần, giữ nguyên identity của list.
    del orders[keep_count:]
    return dropped_count


def cleanup_message(orders, k):
    """Dọn đơn đã hủy rồi giữ k đơn mới nhất; trả về dòng thông báo."""
    cancelled_count = remove_cancelled(orders)
    dropped_count = keep_last(orders, k)
    return (
        f"Đã xóa {cancelled_count} đơn hủy, "
        f"bỏ {dropped_count} đơn cũ, còn {len(orders)} đơn."
    )


if __name__ == "__main__":
    orders = [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"),
              ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")]
    same = orders
    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)
    big = [(f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE") for k in range(200000)]
    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])

