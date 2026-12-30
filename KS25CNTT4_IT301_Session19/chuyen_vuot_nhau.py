"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""


def count_overtakes_v1(arrivals):
    """Duyệt mọi cặp i < j, đếm khi giờ i muộn hơn giờ j.

    Thời gian O(n²), bộ nhớ phụ O(1). Không sửa arrivals.
    """
    count = 0
    n = len(arrivals)
    for i in range(n):
        for j in range(i + 1, n):
            if arrivals[i] > arrivals[j]:
                count += 1
    return count


def _count_and_merge(values):
    """Chia đôi và trộn dãy con, trả về dãy tăng dần cùng số nghịch thế.

    Thời gian O(n log n), bộ nhớ phụ O(n) tính cả ngăn xếp đệ quy.
    """
    if len(values) < 2:
        return values, 0

    mid = len(values) // 2
    left, left_count = _count_and_merge(values[:mid])
    right, right_count = _count_and_merge(values[mid:])
    count = left_count + right_count
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            count += len(left) - i
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, count


def count_overtakes_v2(arrivals):
    """Đếm nghịch thế khi trộn hai nửa đã xếp theo giờ đến.

    Thời gian O(n log n), bộ nhớ phụ O(n). Không sửa arrivals.
    """
    _, count = _count_and_merge(list(arrivals))
    return count


def overtake_report(arrivals):
    """Tạo dòng báo cáo bằng bản trộn; O(n log n) thời gian, O(n) bộ nhớ.

    Giờ HH:MM có độ dài cố định nên có thể so sánh trực tiếp.
    """
    n = len(arrivals)
    if n == 0:
        return "Không có chuyến"
    count = count_overtakes_v2(arrivals)
    if count == 0:
        return "Không có cặp chuyến nào vượt nhau"
    total_pairs = n * (n - 1) // 2
    return f"Số cặp chuyến vượt nhau: {count} trên {total_pairs} cặp"


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
